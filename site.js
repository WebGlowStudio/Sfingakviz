(function () {
  'use strict';
  var d = document;
  d.documentElement.classList.add('js');

  /* mobilni meni */
  var toggle = d.querySelector('.nav-toggle');
  var nav = d.getElementById('glavni-meni');
  function closeNav() { if (!toggle) return; toggle.setAttribute('aria-expanded', 'false'); d.body.classList.remove('nav-open'); }
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open));
      d.body.classList.toggle('nav-open', open);
    });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) closeNav(); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeNav(); });
    window.addEventListener('resize', function () { if (window.innerWidth > 960) closeNav(); });
  }

  /* header senka pri skrolu */
  var header = d.querySelector('.site-header');
  function onScroll() { if (header) header.classList.toggle('scrolled', window.scrollY > 24); }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* termini: prošli / sledeći */
  var items = [].slice.call(d.querySelectorAll('.event[data-start]'));
  var now = Date.now();
  var next = null;
  items.forEach(function (el) {
    var t = Date.parse(el.getAttribute('data-start'));
    var badge = el.querySelector('.event-badge');
    if (t + 3 * 3600 * 1000 < now) {
      el.classList.add('is-past');
      if (badge) badge.textContent = 'Održano';
    } else if (!next) {
      next = el;
    }
  });
  if (next) {
    items.forEach(function (el) { var b = el.querySelector('.event-badge'); if (b && !el.classList.contains('is-past')) b.textContent = ''; });
    next.classList.add('is-next');
    var nb = next.querySelector('.event-badge'); if (nb) nb.textContent = 'Sledeći';
    var map = { '[data-next-date]': 'data-date-label', '[data-next-name]': 'data-name' };
    Object.keys(map).forEach(function (sel) {
      d.querySelectorAll(sel).forEach(function (n) { n.textContent = next.getAttribute(map[sel]); });
    });
    var sel = d.getElementById('kviz');
    if (sel) sel.value = next.getAttribute('data-id');
  }
  d.querySelectorAll('.event .btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var s = d.getElementById('kviz');
      var ev = b.closest('.event');
      if (s && ev) s.value = ev.getAttribute('data-id');
    });
  });

  /* forma za prijavu (demo, bez servera) */
  var form = d.getElementById('prijava-forma');
  var ok = d.getElementById('prijava-ok');
  if (form && ok) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var team = form.elements['ekipa'].value.trim();
      ok.querySelector('[data-team]').textContent = team;
      form.hidden = true;
      ok.hidden = false;
      ok.focus();
    });
    var again = d.getElementById('prijava-nova');
    if (again) again.addEventListener('click', function () { form.reset(); ok.hidden = true; form.hidden = false; form.elements['ekipa'].focus(); });
  }

  /* pojavljivanje sekcija */
  var rev = [].slice.call(d.querySelectorAll('.reveal'));
  if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rev.forEach(function (n) { io.observe(n); });
    setTimeout(function () { rev.forEach(function (n) { n.classList.add('in'); }); }, 4500);
  } else {
    rev.forEach(function (n) { n.classList.add('in'); });
  }
})();
