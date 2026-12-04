(function () {
  'use strict';
  var SUPPORTED = ['kk', 'ru', 'en'];
  var DEFAULT = 'en';
  var KEY = 'site-lang';

  function pick(code) {
    return SUPPORTED.indexOf(code) !== -1 ? code : null;
  }

  function stored() {
    try { return pick(window.localStorage.getItem(KEY)); } catch (e) { return null; }
  }

  function save(code) {
    try { window.localStorage.setItem(KEY, code); } catch (e) { /* storage may be blocked */ }
  }

  function fromQuery() {
    try { return pick(new URLSearchParams(window.location.search).get('lang')); } catch (e) { return null; }
  }

  function fromBrowser() {
    var l = (navigator.language || '').slice(0, 2).toLowerCase();
    return pick(l);
  }

  function setMeta(dict) {
    document.title = dict['meta.title'];
    var m = document.querySelector('meta[name="description"]');
    if (m) { m.setAttribute('content', dict['meta.desc']); }
  }

  function apply(code) {
    var dict = window.I18N[code];
    if (!dict) { return; }
    document.documentElement.setAttribute('lang', code);
    setMeta(dict);
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var k = el.getAttribute('data-i18n');
      if (dict[k] !== undefined) { el.textContent = dict[k]; }
    });
    document.querySelectorAll('[data-i18n-attr]').forEach(function (el) {
      el.getAttribute('data-i18n-attr').split(';').forEach(function (pair) {
        var p = pair.split(':');
        if (p.length === 2 && dict[p[1]] !== undefined) { el.setAttribute(p[0], dict[p[1]]); }
      });
    });
    document.querySelectorAll('[data-lang]').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-lang') === code ? 'true' : 'false');
    });
    try {
      var url = new URL(window.location.href);
      url.searchParams.set('lang', code);
      window.history.replaceState(null, '', url.pathname + url.search + url.hash);
    } catch (e) { /* ignore */ }
  }

  function setLang(code) {
    var c = pick(code) || DEFAULT;
    save(c);
    apply(c);
  }

  var menuBtn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  function closeMenu() {
    if (!menuBtn) { return; }
    menuBtn.setAttribute('aria-expanded', 'false');
    nav.classList.remove('open');
  }

  document.querySelectorAll('[data-lang]').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.getAttribute('data-lang')); });
  });
  if (menuBtn) {
    menuBtn.addEventListener('click', function () {
      var open = menuBtn.getAttribute('aria-expanded') === 'true';
      menuBtn.setAttribute('aria-expanded', open ? 'false' : 'true');
      nav.classList.toggle('open', !open);
    });
    nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') { closeMenu(); } });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closeMenu(); } });
  }

  setLang(fromQuery() || stored() || fromBrowser() || DEFAULT);
})();
