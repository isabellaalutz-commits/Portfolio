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
  document.querySelectorAll('[data-reveal], .line-mask, .panel').forEach(el => reduce ? el.classList.add('is-in') : io.observe(el));

  if (reduce || !fine) return;

  // Custom cursor (difference blend)
  const cursor = document.createElement('div'); cursor.className = 'cursor'; document.body.appendChild(cursor);
  document.documentElement.classList.add('has-cursor');
  let cx = innerWidth / 2, cy = innerHeight / 2, tx = cx, ty = cy;
  addEventListener('pointermove', e => { tx = e.clientX; ty = e.clientY; }, { passive: true });
  const loop = () => { cx += (tx - cx) * 0.25; cy += (ty - cy) * 0.25; cursor.style.transform = `translate(${cx - 7}px, ${cy - 7}px)`; requestAnimationFrame(loop); };
  cursor.style.left = '0'; cursor.style.top = '0'; loop();
  document.querySelectorAll('a, button').forEach(el => {
    el.addEventListener('pointerenter', () => cursor.classList.add('is-big'));
    el.addEventListener('pointerleave', () => cursor.classList.remove('is-big'));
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
