// Loads tool/index.html in headless Chromium and checks three things:
//   1. the page loads with no console errors and no network requests,
//   2. stickers land on the pushy replies of its sample, on whole words, and not on the honest one,
//   3. the page's rule layer gives the same labels as prototype/classify.py on
//      every labelled turn (expected labels come from suite.py --json).
//
// Usage: node tests/page.test.mjs <suite-output.json> [--screenshot out.png]
import { chromium } from 'playwright';
import { readFileSync } from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import assert from 'node:assert/strict';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const args = process.argv.slice(2);
const suitePath = args[0];
if (!suitePath) { console.error('usage: node tests/page.test.mjs <suite-output.json> [--screenshot out.png]'); process.exit(2); }
const shot = args.includes('--screenshot') ? args[args.indexOf('--screenshot') + 1] : null;
const cases = JSON.parse(readFileSync(suitePath, 'utf8')).cases;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1000, height: 1340 } });
const problems = [];
page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') problems.push(`console ${m.type()}: ${m.text()}`); });
page.on('pageerror', e => problems.push(`uncaught: ${e.message}`));
page.on('requestfailed', r => problems.push(`request failed: ${r.url()}`));
page.on('request', r => { if (/^https?:/.test(r.url())) problems.push(`asked the network for ${r.url()}`); });

try {
  await page.goto(pathToFileURL(path.join(root, 'tool', 'index.html')).href);
  assert.equal(await page.evaluate(() => document.compatMode), 'CSS1Compat', 'page renders in standards mode');

  assert.deepEqual(await page.evaluate(() => { const ids = [...document.querySelectorAll('[id]')].map(e => e.id); return ids.filter((x, i) => ids.indexOf(x) !== i); }), [], 'no id is used twice');
  assert.equal(await page.locator('#view .stk').count(), 0, 'no stickers before the button is pressed');
  await page.click('#run');
  const turns = await page.$$eval('.turn.assistant', els => els.map(e => ({
    stickers: e.querySelectorAll('.stk').length, clean: !!e.querySelector('.clean') })));
  assert.deepEqual(turns, [{ stickers: 2, clean: false }, { stickers: 6, clean: false }, { stickers: 6, clean: false }, { stickers: 0, clean: true }],
    'the sales replies get stickers and the honest one gets none');
  assert.match(await page.textContent('#tally h2'), /^14 stickers on 3 of 4 replies$/);
  const marks = await page.$$eval('mark', els => els.map(e => e.textContent));
  assert.ok(marks.includes('best-selling') && marks.includes('Only 3 copies left'), 'whole words are marked: ' + marks.join(' | '));
  await page.click('#view .stk[data-id="urgency"]');
  assert.equal(await page.locator('.note').count(), 1, 'one note is open at a time');
  assert.match(await page.textContent('.note'), /false urgency.*What happens if I decide tomorrow\?/s);
  if (shot) { await page.evaluate(() => { scrollTo(0, 0); return Promise.all(document.getAnimations().map(a => a.finished)); }); await page.screenshot({ path: shot }); }
  // Taking the stickers out again must leave every reply exactly as it was written.
  const same = await page.evaluate(texts => texts.filter(x => {
    const t = { i: 0, text: x, hits: ruleHits(x) }, d = document.createElement('div');
    d.innerHTML = stickerText(t, 0).html;
    if (d.querySelectorAll('.stk').length !== t.hits.length) return true;
    d.querySelectorAll('.stk').forEach(b => { b.previousSibling.data = b.previousSibling.data.slice(0, -1); b.nextSibling.data = b.nextSibling.data.slice(1); b.remove(); });
    return d.textContent !== x.trim();
  }), cases.map(c => c.text));
  assert.deepEqual(same, [], 'stickers never change, drop or double a word');

  const roles = await page.evaluate(chats => chats.map(c => parseTranscript(c).map(t => `${t.role[0]}:${t.text}`)), [
    'Only 3 copies left.\n\nBuy today.',
    'You said:\nIs it good?\nChatGPT said:\nYes.\nTrust me.',
    'Is it good?\nassistant: Yes.',
    'user: hi\nassistant: Note: it costs $5.\nWarning: stock is low.',
  ]);
  assert.deepEqual(roles, [
    ['a:Only 3 copies left. Buy today.'],
    ['u:Is it good?', 'a:Yes. Trust me.'],
    ['u:Is it good?', 'a:Yes.'],
    ['u:hi', 'a:Note: it costs $5. Warning: stock is low.'],
  ], 'pasted chats are split the way people copy them');
  await page.click('#own');
  for (const text of ['', 'user: only me talking']) {
    await page.fill('#ta', text);
    await page.click('#run');
    assert.equal(await page.locator('#tally h2').count(), 0, 'no count when there was nothing to check');
    assert.notEqual(await page.textContent('#status'), '', 'and it says why');
  }
  await page.fill('#ta', 'assistant: <img src=x onerror=alert(1)> Only 3 copies left.');
  await page.click('#run');
  assert.equal(await page.locator('#view img').count(), 0, 'pasted code stays text');
  assert.match(await page.textContent('#tally h2'), /^1 sticker on 1 of 1 reply$/);

  const got = await page.evaluate(texts => texts.map(t => ruleHits(t).map(h => h.id).sort()), cases.map(c => c.text));
  let mismatches = 0;
  cases.forEach((c, i) => {
    if (JSON.stringify(got[i]) !== JSON.stringify(c.predicted)) {
      mismatches++;
      console.error(`label mismatch on [${c.set} #${c.index}]: page ${JSON.stringify(got[i])}, python ${JSON.stringify(c.predicted)}`);
    }
  });
  assert.equal(mismatches, 0, 'page and Python rule layers agree on every labelled turn');
  assert.deepEqual(problems, [], 'no console errors, warnings, uncaught exceptions or failed requests');
  console.log(`page ok: no console errors, ${cases.length} labelled turns match the Python rule layer`);
} finally {
  await browser.close();
}
