import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { runInNewContext } from 'node:vm';

const script = readFileSync(new URL('../skills/verify-ui/scripts/interaction.js', import.meta.url), 'utf8');
const key = Symbol.for('verify-ui.interaction');

function page() {
  let now = 0;
  let tick, expire;
  const listeners = new Map();
  const target = {
    addEventListener(type, callback, { signal }) {
      listeners.set(type, callback);
      signal.addEventListener('abort', () => listeners.delete(type));
    },
  };
  const node = {
    checkVisibility() { return !this.hidden; },
    getClientRects: () => [{}],
    getBoundingClientRect() { return { height: 80, top: 0, bottom: 80, left: 0, right: 200, ...this.rect }; },
  };
  const nodes = { panel: { ...node }, button: node, rows: { ...node }, skeleton: { ...node, hidden: true } };
  const arm = runInNewContext(script, {
    AbortController, window: target, document: {
      ...target,
      querySelector: selector => nodes[selector],
      querySelectorAll: selector => Object.values(nodes).filter(node => node.match === selector),
    },
    performance: { now: () => now }, innerWidth: 390, innerHeight: 844,
    getComputedStyle: node => ({ overflowX: 'visible', overflowY: 'visible', ...node.style }),
    requestAnimationFrame(callback) { tick = callback; },
    cancelAnimationFrame() { tick = null; },
    setTimeout(callback) { expire = callback; },
    clearTimeout() { expire = null; },
  });
  const options = { view: 'panel', trigger: 'button', content: 'rows', placeholder: 'skeleton' };
  return {
    nodes, listeners, arm: watch => arm({ ...options, watch }), read: stop => target[key](stop),
    input: (isTrusted, button = node) => listeners.get('click')({ isTrusted, type: 'click', composedPath: () => [button] }),
    frame(ms) { now = ms; tick(); },
    expire() { expire(); },
  };
}

test('a transient placeholder and height jump survive identical endpoints', () => {
  const p = page();
  p.arm();
  assert.throws(p.arm, /previous/);
  p.input(false);
  p.input(true, p.nodes.rows);
  assert.equal(p.read().status, 'armed');
  p.input(true);
  p.nodes.rows.hidden = true;
  p.nodes.skeleton.hidden = false;
  p.nodes.panel.rect = { height: 60, top: 0 };
  p.frame(16);
  p.nodes.rows.hidden = false;
  p.nodes.skeleton.hidden = true;
  delete p.nodes.panel.rect;
  p.frame(1500);
  const trace = p.read();
  assert.equal(trace.status, 'recorded');
  assert.equal(trace.inputs.length, 1);
  for (const field of ['missingMs', 'placeholderMs', 'heightChangesMs']) assert.deepEqual([...trace[field]], [16]);
  assert.equal(p.listeners.size, 0);
});

test('a stale row can flash under a new heading while content stays visible', () => {
  const p = page();
  p.nodes.rows.match = 'prior';
  p.nodes.hiddenCopy = { ...p.nodes.rows, hidden: true };
  p.arm(['prior', 'next', 'action']);
  p.input(true);
  p.nodes.rows.match = 'next';
  p.frame(16);
  p.nodes.late = { ...p.nodes.rows, match: 'prior' };
  p.nodes.action = { ...p.nodes.rows, match: 'action' };
  p.frame(32);
  delete p.nodes.late;
  p.frame(1500);
  const trace = p.read();
  assert.equal(trace.missingMs.length, 0);
  assert.deepEqual(Array.from(trace.frames, frame => [...frame.watched]), [
    [true, false, false], [false, true, false], [true, true, true], [false, true, true],
  ]);
  assert.equal(JSON.stringify(trace).includes('prior'), false);
});

test('clipped content and offscreen regions cannot prove visibility', () => {
  const p = page();
  p.arm();
  p.input(true);
  p.nodes.rows.rect = { left: 201, right: 300 };
  p.frame(16);
  p.nodes.rows.rect = { top: 41 };
  p.nodes.rows.parentElement = { ...p.nodes.panel, rect: { bottom: 40 }, style: { overflowY: 'hidden' } };
  p.frame(32);
  p.nodes.panel.rect = p.nodes.rows.rect = { left: 391, right: 510 };
  p.frame(48);
  delete p.nodes.rows.rect;
  delete p.nodes.panel.rect;
  p.frame(1500);
  assert.deepEqual([...p.read().missingMs], [16, 32, 48]);
});

test('motion samples keep pointer position through release and invalidate on resize', () => {
  const p = page();
  p.arm();
  p.input(true);
  const move = { isTrusted: true, type: 'pointermove', clientX: 250, clientY: 20, buttons: 1 };
  p.listeners.get('pointermove')(move);
  p.frame(10);
  p.listeners.get('pointerup')({ ...move, type: 'pointerup', clientX: 40, buttons: 0 });
  p.frame(1500);
  const trace = p.read();
  assert.deepEqual([...trace.frames[1].pointer], [250, 20, 1]);
  assert.deepEqual([...trace.frames[2].pointer], [40, 20, 0]);
  p.arm();
  p.listeners.get('resize')();
  assert.equal(p.read().status, 'interrupted');
});

test('no trusted input, suspended frames and early stops never report a recording', () => {
  const p = page();
  p.arm();
  p.expire();
  assert.equal(p.read().status, 'no input');
  p.arm();
  p.input(true);
  p.frame(1500);
  assert.equal(p.read().status, 'incomplete');
  p.arm();
  p.input(true);
  p.expire();
  assert.equal(p.read().status, 'incomplete');
  p.arm();
  assert.equal(p.read(true).status, 'interrupted');
  assert.equal(p.listeners.size, 0);
});
