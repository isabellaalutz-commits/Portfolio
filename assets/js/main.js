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

  const panel = document.querySelector('[data-panel]');
  if (panel) {
    panel.querySelectorAll('.tag').forEach((t, i) => t.style.setProperty('--f', (5 + (i % 5) * 0.8).toFixed(1) + 's'));
    reduce ? panel.classList.add('is-in') : io.observe(panel);
  }

  // My Work filters
  const wf = document.querySelectorAll('[data-filter]');
  wf.forEach(b => b.addEventListener('click', () => {
    wf.forEach(x => x.classList.toggle('is-on', x === b));
    let n = 0;
    document.querySelectorAll('.wcard').forEach(c => { const on = b.dataset.filter === 'all' || c.dataset.cat.split(' ').includes(b.dataset.filter); c.classList.toggle('is-hidden', !on); if (on) { n++; c.classList.add('is-in'); } });
    const cnt = document.querySelector('[data-count]'); if (cnt) cnt.textContent = String(n).padStart(2, '0');
  }));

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
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const d = new FormData(form); const note = form.querySelector('.form__note'); const btn = form.querySelector('button[type=submit]');
    if (!d.get('name') || !d.get('email')) { note.textContent = 'Please add your name and email.'; return; }
    if (d.get('botcheck')) return;
    const subject = 'Portfolio — message from ' + d.get('name');
    if (!form.dataset.key) {
      const body = encodeURIComponent(`${d.get('message') || ''}\n\n— ${d.get('name')} (${d.get('email')})`);
      location.href = `mailto:${form.dataset.to}?subject=${encodeURIComponent(subject)}&body=${body}`; return;
    }
    btn.disabled = true; note.textContent = 'Sending…';
    try {
      const r = await fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ access_key: form.dataset.key, subject, from_name: 'Portfolio', name: d.get('name'), email: d.get('email'), replyto: d.get('email'), message: d.get('message') || '' }) });
      const j = await r.json();
      if (!j.success) throw new Error(j.message);
      form.reset(); form.classList.add('is-sent'); note.textContent = 'Thanks — your message is on its way. I’ll get back to you soon.';
    } catch (err) {
      note.innerHTML = `Something went wrong. You can write to me directly at <a class="u-link" href="mailto:${form.dataset.to}">${form.dataset.to}</a>.`;
    } finally { btn.disabled = false; }
  });
})();
