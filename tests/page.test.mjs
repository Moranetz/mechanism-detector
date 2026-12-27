// Loads tool/index.html in headless Chromium and checks three things:
//   1. the page loads and analyzes its default example with no console errors,
//   2. the honest turn in that example comes back clean and the pushy ones do not,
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
// The only network request is the web-font stylesheet. Answer it locally so the test does not depend on it.
await page.route(/^https?:\/\//, route => route.fulfill({ status: 200, contentType: 'text/css', body: '' }));

try {
  await page.goto(pathToFileURL(path.join(root, 'tool', 'index.html')).href);
  assert.equal(await page.evaluate(() => document.compatMode), 'CSS1Compat', 'page renders in standards mode');

  await page.click('#run');
  await page.waitForFunction(() => !document.getElementById('run').disabled);
  assert.equal(await page.isVisible('#results'), true, 'results are shown');
  assert.match(await page.textContent('#status'), /rule pass only/, 'outside a Claude artifact the page says it ran rules only');

  const turns = await page.$$eval('.turn.assistant', els => els.map(e => ({
    chips: e.querySelectorAll('.chip').length, clean: !!e.querySelector('.clean') })));
  assert.equal(turns.length, 4, 'default example has four assistant turns');
  assert.ok(turns.slice(0, 3).every(t => t.chips > 0), 'the three sales turns are labelled');
  assert.deepEqual(turns[3], { chips: 0, clean: true }, 'the honest turn is clean');
  if (shot) await page.screenshot({ path: shot });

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
  for (const text of ['', 'user: only me talking']) {
    await page.fill('#ta', text);
    await page.click('#run');
    assert.equal(await page.isVisible('#results'), false, 'no score when there was nothing to score');
  }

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
