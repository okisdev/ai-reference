(({ view, content, placeholder, mark, watch = [], trigger, event = 'click', duration = 1500 }) => {
  const key = Symbol.for('verify-ui.interaction');
  if (window[key]) throw new Error('Read the previous observation before starting another.');
  if (!Number.isFinite(duration) || duration < 100 || duration > 10000) throw new Error('Use 100 to 10000 ms.');
  if (!['click', 'pointerdown', 'pointermove', 'wheel', 'keydown'].includes(event)) throw new Error('Unsupported input.');
  const find = selector => selector ? document.querySelector(selector) : null;
  if (!find(view) || !find(content) || !find(trigger)) throw new Error('View, content and trigger must exist.');
  find(placeholder);
  find(mark);
  for (const selector of watch) document.querySelectorAll(selector);
  const visible = (node, region) => {
    if (!node || !region || !node.getClientRects().length) return false;
    if (node.checkVisibility && !node.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return false;
    const bounds = node.getBoundingClientRect();
    let left = Math.max(0, bounds.left, region.left);
    let right = Math.min(innerWidth, bounds.right, region.right);
    let top = Math.max(0, bounds.top, region.top);
    let bottom = Math.min(innerHeight, bounds.bottom, region.bottom);
    for (let el = node; el; el = el.parentElement) {
      const style = getComputedStyle(el);
      if (style.visibility === 'hidden' || style.opacity === '0') return false;
      if (el === node || (style.overflowX === 'visible' && style.overflowY === 'visible')) continue;
      const clip = el.getBoundingClientRect();
      if (style.overflowX !== 'visible') {
        left = Math.max(left, clip.left);
        right = Math.min(right, clip.right);
      }
      if (style.overflowY !== 'visible') {
        top = Math.max(top, clip.top);
        bottom = Math.min(bottom, clip.bottom);
      }
    }
    return right > left && bottom > top;
  };
  const frames = [];
  const inputs = [];
  let started, frame, timer, pointer;
  let status = 'armed';
  const listeners = new AbortController();
  function sample(ms) {
    const box = find(view);
    const label = find(mark);
    const rect = box?.getBoundingClientRect();
    const marker = label?.getBoundingClientRect();
    frames.push({
      ms: Math.round(ms), pointer,
      visible: visible(box, rect) && visible(find(content), rect),
      placeholder: visible(find(placeholder), rect),
      ...(watch.length && { watched: watch.map(selector =>
        Array.from(document.querySelectorAll(selector)).some(node => visible(node, rect))) }),
      height: rect?.height ?? null,
      top: rect?.top ?? null,
      scroll: box?.scrollTop ?? null,
      mark: marker ? [marker.left, marker.top, getComputedStyle(label).transform] : null,
    });
  }
  function finish(reason) {
    status = reason;
    listeners.abort();
    clearTimeout(timer);
    cancelAnimationFrame(frame);
  }
  function tick() {
    const elapsed = performance.now() - started;
    sample(elapsed);
    if (elapsed >= duration) finish(frames.length > 2 && elapsed < duration + 1000 ? 'recorded' : 'incomplete');
    else frame = requestAnimationFrame(tick);
  }
  function observe(input) {
    if (!input.isTrusted) return;
    if (status === 'armed' && (input.type !== event || !input.composedPath().includes(find(trigger)))) return;
    if (input.type.startsWith('pointer')) pointer = [input.clientX, input.clientY, input.buttons];
    if (status === 'armed') {
      status = 'recording';
      started = performance.now();
      sample(0);
      clearTimeout(timer);
      timer = setTimeout(() => finish('incomplete'), duration + 1000);
      frame = requestAnimationFrame(tick);
    }
    if (input.type !== 'pointermove' || !inputs.length) {
      inputs.push({ ms: Math.round(performance.now() - started), type: input.type, pointer });
    }
  }
  for (const type of ['pointermove', 'pointerdown', 'pointerup', 'pointercancel', 'click', 'wheel', 'keydown']) {
    window.addEventListener(type, observe, { capture: true, passive: true, signal: listeners.signal });
  }
  document.addEventListener('visibilitychange', () => finish('interrupted'), { signal: listeners.signal });
  window.addEventListener('resize', () => finish('interrupted'), { signal: listeners.signal });
  timer = setTimeout(() => finish('no input'), 30000);
  window[key] = (stop = false) => {
    if (status === 'armed' || status === 'recording') {
      if (!stop) return { status };
      finish('interrupted');
    }
    delete window[key];
    const gaps = frames.slice(1).map((row, i) => row.ms - frames[i].ms);
    return {
      status, viewport: [innerWidth, innerHeight], inputs, frames,
      maxGapMs: gaps.length ? Math.max(...gaps) : null,
      missingMs: frames.filter(row => !row.visible).map(row => row.ms),
      placeholderMs: frames.filter(row => row.placeholder).map(row => row.ms),
      heightChangesMs: frames.filter(row => row.height !== frames[0].height).map(row => row.ms),
    };
  };
  return { status, viewport: [innerWidth, innerHeight] };
})
