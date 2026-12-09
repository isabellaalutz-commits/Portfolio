// Isabella Lutz — portfolio interactions (no dependencies)
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  // Live clock (Argentina)
  const clocks = document.querySelectorAll('[data-clock]');
  const tick = () => {
    const t = new Intl.DateTimeFormat('en-US', { hour: '2-digit', minute: '2-digit', hour12: true, timeZone: 'America/Argentina/Buenos_Aires' }).format(new Date());
    clocks.forEach(el => { el.textContent = (el.dataset.clock || '') + t + '  ART'; });
  };
  if (clocks.length) { tick(); setInterval(tick, 30000); }

  // Dots mark
  document.querySelectorAll('.dots').forEach(d => {
    if (d.children.length) return;
    [[0, 12], [8, 12], [16, 12], [16, 4], [16, 20], [22, 8], [22, 16], [28, 12], [16, -4]].forEach(([x, y]) => {
      const i = document.createElement('i'); i.style.left = x + 'px'; i.style.top = (y + 6) + 'px'; d.appendChild(i);
    });
  });

  // Process icons (dot grids)
  document.querySelectorAll('.pcard__icon').forEach((box, idx) => {
    const pts = [[30, 20], [44, 20], [58, 27], [37, 34], [51, 34], [44, 48], [30, 48], [58, 48], [44, 62], [37, 76], [65, 34], [23, 34]];
    pts.forEach(([x, y], k) => { const i = document.createElement('i'); i.style.left = x + 'px'; i.style.top = y + 'px'; if (k === idx + 2) i.className = 'on'; box.appendChild(i); });
  });

  // Reveal on scroll
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
  }, { threshold: 0.15, rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('[data-reveal], .line-mask').forEach(el => reduce ? el.classList.add('is-in') : io.observe(el));

  // Sticky header: hides on scroll down, comes back on scroll up
  const navEl = document.querySelector('.nav');
  if (navEl) {
    let last = scrollY, nt = false;
    const upd = () => {
      nt = false; const y = scrollY;
      if (y < 80) { navEl.classList.remove('is-hidden', 'is-pinned'); }
      else if (y > last + 4) { navEl.classList.add('is-hidden'); }
      else if (y < last - 4) { navEl.classList.remove('is-hidden'); navEl.classList.add('is-pinned'); }
      last = y;
    };
    addEventListener('scroll', () => { if (!nt) { nt = true; requestAnimationFrame(upd); } }, { passive: true });
  }

  // Casa Aurelia: colour band opens on hover / tap; type families open on click
  document.querySelectorAll('[data-band]').forEach(band => {
    const sws = [...band.querySelectorAll('.swatch')];
    const open = sw => sws.forEach(s => { const on = s === sw; s.classList.toggle('is-open', on); s.setAttribute('aria-expanded', on); });
    sws.forEach(sw => { sw.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') open(sw); }); sw.addEventListener('click', () => open(sw)); sw.addEventListener('focus', () => open(sw)); });
  });
  document.querySelectorAll('[data-typelist] .tl__row').forEach(btn => {
    btn.addEventListener('click', () => { const f = btn.parentElement; const on = !f.classList.contains('is-open'); f.classList.toggle('is-open', on); btn.setAttribute('aria-expanded', on); });
  });

  // About statement: words fill with colour as you scroll
  const statement = document.querySelector('[data-words]');
  if (statement) {
    const ws = [...statement.querySelectorAll('.w')];
    let ticking = false;
    const paint = () => {
      ticking = false;
      const r = statement.getBoundingClientRect(); const vh = innerHeight;
      const p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.35)));
      const n = Math.round(p * ws.length);
      ws.forEach((w, i) => w.classList.toggle('on', i < n));
    };
    if (reduce) ws.forEach(w => w.classList.add('on'));
    else { addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(paint); } }, { passive: true }); paint(); }
  }

  // Skill pills: fall into a heap (like letters dropped on a table)
  const heap = document.querySelector('[data-heap]');
  if (heap) {
    const tags = [...heap.querySelectorAll('.tag')];
    let seed = 7; const rnd = () => { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; };
    let placed = null;
    const layout = () => {
      seed = 7;
      const W = heap.clientWidth, H = heap.clientHeight, pad = Math.max(12, W * 0.02), small = W < 600, ts = small ? .45 : 1, step = small ? 1.05 : .9;
      const order = tags.map((t, i) => [t, rnd()]).sort((a, b) => a[1] - b[1]).map(a => a[0]);
      const out = []; let x = pad + rnd() * 30, row = 0, y = H - pad;
      order.forEach(t => {
        t.style.transform = 'none';
        const w = t.offsetWidth, h = t.offsetHeight;
        if (x + w > W - pad) { row++; x = pad + rnd() * 60; }
        const yy = H - pad - h - row * h * step - (row ? rnd() * 6 : 0);
        const tilt = (row === 0 ? (rnd() - .5) * 6 : (rnd() - .5) * (row > 1 ? 34 : 20)) * ts;
        out.push({ t, x, y: yy, r: tilt });
        x += w + (small ? 4 + rnd() * 8 : rnd() * 18 - 4);
      });
      return out;
    };
    const drop = (animate) => {
      placed = layout();
      placed.forEach(({ t, x, y, r }, i) => {
        t.style.left = x + 'px'; t.style.top = y + 'px';
        const end = `rotate(${r}deg)`;
        t.classList.add('is-set');
        if (!animate || reduce || !t.animate) { t.style.transform = end; return; }
        const fall = -(y + t.offsetHeight + 80);
        t.style.transform = end;
        t.animate([
          { transform: `translateY(${fall}px) rotate(${r * 3 + (i % 2 ? 40 : -40)}deg)`, opacity: 1 },
          { transform: `translateY(0) rotate(${r}deg)`, offset: .62, easing: 'ease-out' },
          { transform: `translateY(-${14 + (i % 3) * 6}px) rotate(${r * 0.6}deg)`, offset: .8, easing: 'ease-in' },
          { transform: end }
        ], { duration: 1100 + (i % 4) * 90, delay: i * 70, easing: 'cubic-bezier(.55,0,.75,.4)', fill: 'backwards' });
      });
    };
    tags.forEach(t => {
      t.addEventListener('pointerenter', () => { if (!placed || !t.animate) return; const p = placed.find(o => o.t === t); t.animate([{ transform: `rotate(${p.r}deg)` }, { transform: `translateY(-14px) rotate(${-p.r * .5}deg)` }, { transform: `rotate(${p.r}deg)` }], { duration: 520, easing: 'cubic-bezier(.2,.7,.2,1)' }); });
    });
    let done = false;
    const hio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting && !done) { done = true; drop(true); hio.disconnect(); } }), { threshold: 0.35 });
    hio.observe(heap);
    let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { if (done) drop(false); }, 200); });
    heap.addEventListener('click', () => { if (done) drop(true); });
  }

  // Skills: image follows the hovered row
  const sk = document.querySelector('[data-skills]');
  if (sk) {
    const media = sk.querySelector('.skills__media'); const img = media && media.querySelector('img');
    sk.querySelectorAll('.skills__list li').forEach(li => {
      li.addEventListener('pointerenter', () => {
        if (!img) return;
        if (!img.src.endsWith(li.dataset.img)) img.src = li.dataset.img;
        const y = li.getBoundingClientRect().top - media.getBoundingClientRect().top - 60;
        img.style.setProperty('--y', Math.max(0, y) + 'px'); media.classList.add('is-on');
      });
    });
    sk.querySelector('.skills__list').addEventListener('pointerleave', () => media && media.classList.remove('is-on'));
  }

  if (reduce || !fine) return;

  // Custom cursor (difference blend)
  const cursor = document.createElement('div'); cursor.className = 'cursor'; document.body.appendChild(cursor);
  document.documentElement.classList.add('has-cursor');
  let cx = innerWidth / 2, cy = innerHeight / 2, tx = cx, ty = cy;
  addEventListener('pointermove', e => { tx = e.clientX; ty = e.clientY; }, { passive: true });
  const loop = () => { cx += (tx - cx) * 0.25; cy += (ty - cy) * 0.25; cursor.style.transform = `translate(${cx}px, ${cy}px)`; requestAnimationFrame(loop); };
  cursor.style.left = '0'; cursor.style.top = '0'; loop();
  document.querySelectorAll('a, button').forEach(el => {
    el.addEventListener('pointerenter', () => cursor.classList.add('is-big'));
    el.addEventListener('pointerleave', () => cursor.classList.remove('is-big'));
  });
  document.querySelectorAll('[data-words], .hero__title, .footer__word').forEach(el => {
    el.addEventListener('pointerenter', () => cursor.classList.add('is-huge'));
    el.addEventListener('pointerleave', () => cursor.classList.remove('is-huge'));
  });

  // Magnetic circles
  document.querySelectorAll('[data-magnetic]').forEach(el => {
    el.addEventListener('pointermove', e => {
      const r = el.getBoundingClientRect(); const x = e.clientX - (r.left + r.width / 2); const y = e.clientY - (r.top + r.height / 2);
      el.style.transform = `translate(${x * 0.25}px, ${y * 0.25}px)`;
    });
    el.addEventListener('pointerleave', () => { el.style.transition = 'transform .6s cubic-bezier(.2,.7,.2,1)'; el.style.transform = ''; setTimeout(() => { el.style.transition = ''; }, 600); });
  });

  // Case cards: "Full Case" bubble follows the cursor
  const bubble = document.createElement('div'); bubble.className = 'case-bubble'; bubble.textContent = 'Full Case ↗'; document.body.appendChild(bubble);
  document.querySelectorAll('.case-card').forEach(card => {
    card.addEventListener('pointerenter', () => { bubble.classList.add('is-on'); cursor.style.opacity = '0'; });
    card.addEventListener('pointerleave', () => { bubble.classList.remove('is-on'); cursor.style.opacity = ''; });
    card.addEventListener('pointermove', e => { bubble.style.left = e.clientX + 'px'; bubble.style.top = e.clientY + 'px'; });
  });
})();

// Contact form: open the visitor's mail app with the message pre-filled (no backend needed)
(() => {
  const form = document.querySelector('[data-mailto-form]');
  if (!form) return;
  form.addEventListener('submit', e => {
    e.preventDefault();
    const d = new FormData(form); const note = form.querySelector('.form__note');
    if (!d.get('name') || !d.get('email')) { note.textContent = 'Please add your name and email.'; return; }
    const subject = encodeURIComponent('Portfolio — message from ' + d.get('name'));
    const body = encodeURIComponent(`${d.get('message') || ''}\n\n— ${d.get('name')} (${d.get('email')})`);
    location.href = `mailto:${form.dataset.to}?subject=${subject}&body=${body}`;
    note.textContent = 'Opening your email app…';
  });
})();
