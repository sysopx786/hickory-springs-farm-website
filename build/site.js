{
  // Mobile menu
  const btn = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (btn && nav) btn.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
  });
  // Dropdowns: click/tap/keyboard, not hover-only
  const dds = document.querySelectorAll('.nav button.dd');
  dds.forEach(b => {
    const sub = document.getElementById(b.getAttribute('aria-controls'));
    b.addEventListener('click', e => {
      e.stopPropagation();
      const open = !sub.classList.contains('open');
      document.querySelectorAll('.nav .sub.open').forEach(s => s.classList.remove('open'));
      dds.forEach(x => x.setAttribute('aria-expanded', 'false'));
      sub.classList.toggle('open', open);
      b.setAttribute('aria-expanded', open);
    });
  });
  document.addEventListener('click', e => {
    if (!e.target.closest('.nav')) {
      document.querySelectorAll('.nav .sub.open').forEach(s => s.classList.remove('open'));
      dds.forEach(x => x.setAttribute('aria-expanded', 'false'));
    }
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') {
      document.querySelectorAll('.nav .sub.open').forEach(s => s.classList.remove('open'));
      dds.forEach(x => x.setAttribute('aria-expanded', 'false'));
      if (nav && nav.classList.contains('open')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus(); }
    }
  });
  // Photo fallback: if a hosted photo can't load, show a labelled placeholder instead of a broken image
  const fail = img => { const f = img.closest('figure.ph'); if (f) f.classList.add('noimg'); };
  document.querySelectorAll('figure.ph img').forEach(img => {
    if (img.complete && !img.naturalWidth) fail(img);
    img.addEventListener('error', () => fail(img));
  });
  // Back to top
  const top = document.querySelector('.totop');
  if (top) {
    const onScroll = () => top.classList.toggle('show', window.scrollY > 900);
    window.addEventListener('scroll', onScroll, { passive: true });
    top.addEventListener('click', () => window.scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }));
  }
  // Instagram embed: load Instagram's script only when the video scrolls near view
  const ig = document.querySelector('blockquote.instagram-media');
  if (ig) {
    const load = () => { if (window.__igl) return; window.__igl = 1; const s = document.createElement('script'); s.async = true; s.src = 'https://www.instagram.com/embed.js'; document.body.appendChild(s); };
    if ('IntersectionObserver' in window) { const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); load(); } }, { rootMargin: '400px' }); io.observe(ig); } else load();
  }
}
