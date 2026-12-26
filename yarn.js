/* Home page only. The yarn unwinds from the ball as you scroll and ends at the blanket, where a visitor can add a square. */
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const NS = 'http://www.w3.org/2000/svg';
  const main = document.querySelector('main'), ball = document.querySelector('.ball'), blanket = document.querySelector('.blanket');

  // ---------------------------------------------------------------- the blanket
  const YARN = { cobalt: '#2f57c4', ink: '#15182b', sky: '#a9c0f2', marigold: '#f0a63a', pink: '#e58ba9', green: '#3f7d5a', red: '#cf4632', cream: '#f3dfae' };
  const names = Object.keys(YARN), KEY = 'my-squares';
  const grid = blanket.querySelector('.squares'), form = blanket.querySelector('form'), sample = blanket.querySelector('.sample'), said = blanket.querySelector('[role=status]');

  // One granny square: a ring in the middle, then four rounds of three-stitch clusters with fans in the corners.
  const stitches = (() => {
    const out = [], stitch = (x, y, a, len, w, c) => out.push(`<rect class="st" x="${(x - w / 2).toFixed(1)}" y="${(y - len / 2).toFixed(1)}" width="${w}" height="${len}" rx="${w / 2}" fill="var(--${c})" transform="rotate(${a.toFixed(0)} ${x.toFixed(1)} ${y.toFixed(1)})"/>`);
    for (let i = 0; i < 10; i++) { const a = i * 36, t = a * Math.PI / 180; stitch(50 + 5 * Math.sin(t), 50 - 5 * Math.cos(t), a, 8.5, 3.6, 'a'); }
    [[14.5, 'a'], [24, 'b'], [33.5, 'b'], [43, 'c']].forEach(([d, c], r) => {
      for (let s = 0; s < 4; s++) {
        const base = s * 90, t = base * Math.PI / 180;
        const put = (u, v, a) => stitch(50 + u * Math.cos(t) + v * Math.sin(t), 50 + u * Math.sin(t) - v * Math.cos(t), base + a, 10.6, 4.3, c);
        const gap = 2 * d / (r + 1.55);
        for (let k = 0; k <= r; k++) { const u = (k - r / 2) * gap * .82; [-3.7, 0, 3.7].forEach(o => put(u + o, d, o * 3)); }
        [-44, -22, 0, 22, 44].forEach(o => put(d - 1.6 + o * .15, d - 1.6 - o * .15, 45 + o));
      }
    });
    return out.join('');
  })();
  document.body.insertAdjacentHTML('beforeend', `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="granny" viewBox="-3 -3 106 106">${stitches}</symbol></svg>`);

  const tint = (el, cs) => ['a', 'b', 'c'].forEach((k, i) => el.style.setProperty('--' + k, YARN[cs[i]] || YARN.cobalt));
  const square = (cs, fresh) => {
    const s = document.createElementNS(NS, 'svg');
    s.setAttribute('viewBox', '0 0 100 100'); s.setAttribute('aria-hidden', 'true'); tint(s, cs);
    if (fresh) { s.setAttribute("viewBox", "-3 -3 106 106"); s.innerHTML = stitches; s.classList.add('fresh'); s.querySelectorAll('.st').forEach((e, i) => { e.style.animationDelay = i * 11 + 'ms'; }); }
    else s.innerHTML = '<use href="#granny"/>';
    return s;
  };
  const load = () => { try { const v = JSON.parse(localStorage.getItem(KEY)); return Array.isArray(v) ? v.filter(Array.isArray).slice(-12) : []; } catch { return []; } };
  const save = v => { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch { /* private window: the square just isn't kept */ } };

  const START = ['marigold cobalt cream', 'pink red cream', 'sky ink cobalt', 'cream green marigold', 'cobalt sky ink', 'red marigold pink', 'green cream cobalt', 'ink pink sky', 'cream cobalt marigold',
    'cobalt cream red', 'marigold ink sky', 'pink cobalt cream', 'sky marigold green', 'red sky ink', 'cream pink cobalt', 'ink marigold cream', 'green sky pink'].map(s => s.split(' '));
  const slot = document.createElement('span'); slot.className = 'slot';
  let mine = load();
  START.concat(mine).forEach(cs => grid.append(square(cs)));
  grid.append(slot);

  const picked = () => ['centre', 'middle', 'edge'].map(n => form.elements[n].value);
  const big = square(picked()); sample.append(big);
  form.addEventListener('change', () => tint(big, picked()));
  form.addEventListener('submit', e => {
    e.preventDefault();
    const cs = picked(), s = square(cs, !still);
    grid.insertBefore(s, slot);
    mine = mine.concat([cs]).slice(-12); save(mine);
    said.textContent = 'That one’s yours. It’ll be here when you come back.';
    form.querySelector('button').textContent = 'Add another';
    s.scrollIntoView({ block: 'nearest', behavior: still ? 'auto' : 'smooth' });
    requestAnimationFrame(lay);
  });

  // ---------------------------------------------------------------- the yarn
  const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'thread'); svg.setAttribute('aria-hidden', 'true');
  svg.innerHTML = '<path class="strand"/><path class="twist"/>'; main.prepend(svg);
  const [strand, twist] = svg.children;
  let total = 0, table = [], drawn = 0, running = false;

  function lay() {
    const box = main.getBoundingClientRect(), W = box.width, at = s => { const r = document.querySelector(s).getBoundingClientRect(); return { l: r.left - box.left, r: r.right - box.left, t: r.top - box.top, b: r.bottom - box.top }; };
    const b = at('.ball'), work = at('#work'), hand = at('#hand'), close = at('.close'), g = at('.squares'), gut = at('#work').l;
    const L = gut / 2, R = W - gut / 2, small = W < 700, r = small ? 13 : 26, c = small ? 11 : 24;
    const loop = (x, y, d) => `L${x} ${y}c${d * r * 1.7} 0 ${d * r * 1.7} ${-2 * r} 0 ${-2 * r}c${-d * r * 1.7} 0 ${-d * r * .8} ${2 * r} ${d * r * 2.2} ${2 * r}`;
    const y1 = work.t - (small ? 30 : 46), y2 = hand.t - (small ? 26 : 52), x0 = b.l + (b.r - b.l) * .5;
    svg.setAttribute('viewBox', `0 0 ${W} ${main.scrollHeight}`); svg.style.height = main.scrollHeight + 'px';
    const d = `M${x0} ${b.b - (b.b - b.t) * .14}C${x0} ${b.b + 40} ${x0 + 30} ${y1} ${x0 - 40} ${y1}`
      + loop(W * .52, y1, -1) + loop(W * .3, y1, -1) + `L${L + c} ${y1}Q${L} ${y1} ${L} ${y1 + c}L${L} ${y2 - c}Q${L} ${y2} ${L + c} ${y2}`
      + loop(W * .4, y2, 1) + loop(W * .7, y2, 1) + `L${R - c} ${y2}Q${R} ${y2} ${R} ${y2 + c}L${R} ${g.t + 20}Q${R} ${g.t + 44} ${g.r - 6} ${g.t + 44}`;
    strand.setAttribute('d', d); twist.setAttribute('d', d);
    total = strand.getTotalLength(); table = [];
    for (let l = 0, top = 0; l <= total; l += 16) { top = Math.max(top, strand.getPointAtLength(l).y); table.push([l, top]); }
    void close; if (still) { drawn = total; paint(); } else wake();
  }
  function paint() {
    strand.style.strokeDasharray = `${drawn} ${total + 9}`;
    let s = ''; for (let l = 0; l + 9 < drawn; l += 9) s += '2 7 '; twist.style.strokeDasharray = s + `0 ${total + 9}`;
    ball.querySelector('.wool').style.transform = `rotate(${drawn / 9}deg)`;
  }
  function goal() {
    const y = scrollY + innerHeight * .8 - (main.getBoundingClientRect().top + scrollY);
    if (scrollY + innerHeight > document.documentElement.scrollHeight - 60) return total;
    let l = 0; for (const [len, top] of table) { if (top > y) break; l = len; } return l;
  }
  function tick() {
    const gap = goal() - drawn; drawn += Math.abs(gap) < 1 ? gap : Math.sign(gap) * Math.min(Math.abs(gap) * .09 + .5, 70);
    paint(); if (Math.abs(gap) >= 1) requestAnimationFrame(tick); else running = false;
  }
  function wake() { if (!running && !still) { running = true; requestAnimationFrame(tick); } }
  addEventListener('scroll', wake, { passive: true });
  let wait; addEventListener('resize', () => { clearTimeout(wait); wait = setTimeout(lay, 120); });
  lay(); document.fonts?.ready.then(lay); addEventListener('load', lay);
})();
