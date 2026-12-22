/* Genus Tech Solutions – site interactions */
(function () {
  document.documentElement.classList.add('js');
  var yr = document.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();

  // mobile menu
  var tg = document.querySelector('.menu-toggle'), nav = document.querySelector('nav.main');
  if (tg && nav) tg.addEventListener('click', function () { var o = nav.classList.toggle('open'); tg.setAttribute('aria-expanded', o); });

  // sticky header + back-to-top
  var hdr = document.querySelector('header.site'), top = document.querySelector('.totop');
  function onScroll() { var y = window.scrollY; hdr && hdr.classList.toggle('shrink', y > 40); top && top.classList.toggle('show', y > 600); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  top && top.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });

  // hero slider
  var slides = document.querySelectorAll('.slide'), dots = document.querySelectorAll('.dot'), cur = 0, timer;
  function go(i) { slides[cur].classList.remove('on'); dots[cur] && dots[cur].classList.remove('on'); cur = (i + slides.length) % slides.length; slides[cur].classList.add('on'); dots[cur] && dots[cur].classList.add('on'); }
  function auto() { clearInterval(timer); timer = setInterval(function () { go(cur + 1); }, 6500); }
  if (slides.length > 1) { dots.forEach(function (d, i) { d.addEventListener('click', function () { go(i); auto(); }); }); auto(); }

  // reveal on scroll + number count-up
  function count(el) {
    var raw = el.textContent.trim(), m = raw.match(/^(\d+)(.*)$/); if (!m) return;
    var n = +m[1], suf = m[2], t0 = null;
    (function step(t) { t0 = t0 || t; var p = Math.min((t - t0) / 1300, 1), e = 1 - Math.pow(1 - p, 3); el.textContent = Math.round(n * e) + suf; if (p < 1) requestAnimationFrame(step); })(performance.now());
  }
  var els = document.querySelectorAll('.reveal,[data-count]');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (!e.isIntersecting) return; e.target.classList.add('in'); if (e.target.hasAttribute('data-count')) count(e.target); io.unobserve(e.target); });
    }, { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else els.forEach(function (el) { el.classList.add('in'); });

  // OEM filter tabs
  var tabs = document.querySelectorAll('.tab');
  tabs.forEach(function (t) {
    t.addEventListener('click', function () {
      tabs.forEach(function (x) { x.classList.remove('on'); }); t.classList.add('on');
      var f = t.dataset.f;
      document.querySelectorAll('#oemGrid .oem').forEach(function (o) { o.classList.toggle('hide', f !== 'all' && o.dataset.cat !== f); });
    });
  });

  // pre-select service in enquiry form from ?service=
  var sel = document.getElementById('service'), q = new URLSearchParams(location.search).get('service');
  if (sel && q) for (var i = 0; i < sel.options.length; i++) if (sel.options[i].text === q) { sel.selectedIndex = i; break; }
})();
