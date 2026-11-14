// Red/green guard for regenerateFrom's continuation walk-back.
//
// Incident (2026-11-12, the "mem0ry dump" session): clicking Regenerate on
// the memory-index dump — a msg-continuation tail bubble — walked back PAST
// the turn's own user message and landed on the main bubble of the 09:45 PM
// turn. The orphan guard only checks for intervening AI bubbles, so it
// passed, and the confirm dialog offered to delete "14 messages" (DOM
// bubbles, not DB rows). Confirming would have kept through the 09:45 PM
// user row: 5 DB rows gone, and the WRONG prompt re-sent.
//
// This test extracts regenerateFrom from static/js/chat.js and runs it
// against a fake DOM reproducing that exact shape:
//   index 60: user  ebdb4447  "ma'am, llm_dump.full.log"   (04:45 PM)
//   index 62: ai    82b0ecda  main bubble, earlier turn     (09:51 PM)
//   index 63: user  be878722  "tweak the way logs"          (04:59 PM)
//   index 74: user  be0014da  the 05:16 message
//   index 76: ai    b4beca0a  THE DUMP (msg-continuation)
//
// Green contract:
//   1. walk-back refuses rather than crossing a user-message turn boundary
//   2. extraCount counts DB rows (unique stamped dbIds), not DOM bubbles
//   3. legit multi-round tail regens still work (walk-back finds the main
//      bubble inside the same turn)

import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';

const SRC = new URL('../../static/js/chat.js', import.meta.url).pathname;
const src = readFileSync(SRC, 'utf8');

function extractFunction(source, signature) {
  const start = source.indexOf(signature);
  assert(start >= 0, `signature not found in chat.js: ${signature}`);
  const bodyStart = source.indexOf('{', start);
  let depth = 0;
  for (let i = bodyStart; i < source.length; i++) {
    if (source[i] === '{') depth++;
    else if (source[i] === '}') {
      depth--;
      if (depth === 0) return source.slice(start, i + 1);
    }
  }
  throw new Error('unbalanced braces while extracting regenerateFrom');
}

const fnSrc = extractFunction(src, 'export async function regenerateFrom').replace(/^export /, '');

// --- fake DOM -------------------------------------------------------------

function B(classes, dbId, text = '') {
  return {
    classList: { contains: c => classes.split(' ').includes(c) },
    dataset: { dbId: dbId ?? undefined, raw: text },
    textContent: text,
    querySelector: () => null,
    querySelectorAll: () => [],
  };
}

// The exact incident shape (77 bubbles, decision-relevant indices only).
function mem0ryDom() {
  const b = [];
  for (let i = 0; i < 60; i++) b.push(B('msg msg-ai msg-continuation', null)); // filler render artifacts
  b.push(B('msg msg-user', 'ebdb4447-1f07-4011-9b39-eb3dad1a0df9', "ma'am, llm_dump.full.log")); // 60
  b.push(B('msg msg-ai msg-continuation', null)); // 61
  b.push(B('msg msg-ai', '82b0ecda-517c-4cfb-82bf-e4f5c22dce2f', 'earlier turn main bubble')); // 62
  b.push(B('msg msg-user', 'be878722-3e5b-427b-b4ec-0b4edb33bd64', 'tweak the way logs get logged')); // 63
  for (let i = 64; i <= 73; i++) b.push(B('msg msg-ai msg-continuation', null)); // 64-73
  b.push(B('msg msg-user', 'be0014da-bebc-4c97-be0f-0603acdfc6ae', 'the 05:16 message')); // 74
  b.push(B('msg msg-ai msg-continuation', null)); // 75
  b.push(B('msg msg-ai msg-continuation', 'b4beca0a-bc53-4991-a110-176510834769', 'Memory: 296 saved entries')); // 76
  return b;
}

function makeHarness(bubbles) {
  const calls = { confirm: [], errors: [], fetch: 0, thrown: null };
  const document = { getElementById: () => ({ querySelectorAll: () => bubbles }) };
  const uiModule = { el: () => ({ disabled: false }), showError: m => calls.errors.push(m) };
  const _confirmTruncateIfDestructive = async n => {
    calls.confirm.push(n);
    return 'proceed';
  };
  const fetch = async () => {
    calls.fetch++;
    throw new Error('sentinel: reached network');
  };
  const factory = new Function(
    'document', 'uiModule', '_confirmTruncateIfDestructive', 'fetch', 'API_BASE',
    'sessionModule', '_pendingRegenAttachments', '_pendingVariants', '_pendingVariantLabel',
    `${fnSrc}\n;return regenerateFrom;`,
  );
  const regenerateFrom = factory(
    document, uiModule, _confirmTruncateIfDestructive, fetch, '',
    { getCurrentSessionId: () => 'sess-1' }, null, null, '',
  );
  return {
    calls,
    run: el => regenerateFrom(el).catch(e => { calls.thrown = e.message; }),
  };
}

// --- 1. the incident shape: walk-back must refuse -------------------------

{
  const dom = mem0ryDom(); // ONE instance: the clicked bubble must be in the harness's array
  const { calls, run } = makeHarness(dom);
  await run(dom[76]);
  await new Promise(r => setImmediate(r));
  assert.equal(calls.confirm.length, 0,
    `walk-back crossed a turn boundary and reached the destructive confirm (extraCount=${calls.confirm[0]}, thrown=${calls.thrown})`);
  assert.ok(calls.errors.some(m => /main bubble|user message/i.test(m)),
    `expected a refusal error, got: ${JSON.stringify({ errors: calls.errors, confirm: calls.confirm, thrown: calls.thrown })}`);
  console.log('ok  1  incident shape: walk-back refuses at the user boundary');
}

// --- 2. legit multi-round tail regen still works --------------------------

{
  const bubbles = [
    B('msg msg-user', 'u-1', 'prompt'),
    B('msg msg-ai', 'a-main', 'response main'),
    B('msg msg-ai msg-continuation', null),
    B('msg msg-ai msg-continuation', null), // tail bubble being clicked
  ];
  const { calls, run } = makeHarness(bubbles);
  await run(bubbles[3]);
  await new Promise(r => setImmediate(r));
  assert.deepEqual(calls.confirm, [0], `expected a silent proceed (0 rows after the main bubble), got ${calls.confirm}`);
  assert.equal(calls.fetch, 1, 'regen should proceed to the truncate call');
  assert.ok(!calls.errors.some(m => /Can't regenerate|main bubble/i.test(m)),
    `unexpected refusal: ${JSON.stringify(calls.errors)}`);
  console.log('ok  2  legit multi-round tail regen: walk-back finds main, proceeds silently');
}

// --- 3. extraCount is row-honest, not bubble-honest -----------------------

{
  const bubbles = [
    B('msg msg-user', 'u-1', 'first prompt'),
    B('msg msg-ai', 'a-1', 'first response'),
    B('msg msg-ai msg-continuation', null), // render artifact, NOT a DB row
    B('msg msg-user', 'u-2', 'second prompt'),
    B('msg msg-ai', 'a-2', 'second response'),
  ];
  const { calls, run } = makeHarness(bubbles);
  await run(bubbles[1]);
  await new Promise(r => setImmediate(r));
  assert.deepEqual(calls.confirm, [2],
    `extraCount must count DB rows after the clicked response (2: u-2, a-2), got ${calls.confirm}`);
  console.log('ok  3  extraCount counts DB rows (2), ignoring the render artifact');
}

// --- 4. plain single-response regen stays silent ---------------------------

{
  const bubbles = [
    B('msg msg-user', 'u-1', 'prompt'),
    B('msg msg-ai', 'a-1', 'response'),
  ];
  const { calls, run } = makeHarness(bubbles);
  await run(bubbles[1]);
  await new Promise(r => setImmediate(r));
  assert.deepEqual(calls.confirm, [0], `expected silent proceed, got ${calls.confirm}`);
  assert.equal(calls.fetch, 1, 'regen should proceed');
  console.log('ok  4  single-response regen: silent, proceeds');
}

// --- 5. the original orphan guard still fires ------------------------------

{
  const bubbles = [
    B('msg msg-user', 'u-1', 'prompt'),
    B('msg msg-ai', 'a-1', 'response one'),
    B('msg msg-ai', 'a-2', 'orphaned response two'),
  ];
  const { calls, run } = makeHarness(bubbles);
  await run(bubbles[2]);
  await new Promise(r => setImmediate(r));
  assert.equal(calls.confirm.length, 0, 'orphaned regen must not reach the confirm');
  assert.ok(calls.errors.some(m => /user message for this response was deleted/i.test(m)),
    `expected the orphan error, got: ${JSON.stringify(calls.errors)}`);
  console.log('ok  5  orphan guard (Finding B) still fires');
}

console.log('\nall regen walk-back guards green');
