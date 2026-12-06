(function () {
  'use strict';
  var SUPPORTED = ['kk', 'ru', 'en'];
  var DEFAULT = 'en';
  var STORAGE_KEY = 'site-lang';

  function each(selector, fn) {
    document.querySelectorAll(selector).forEach(fn);
  }

  // ---- Choosing the language -------------------------------------------
  function pick(code) {
    return SUPPORTED.indexOf(code) !== -1 ? code : null;
  }

  function fromStorage() {
    try { return pick(window.localStorage.getItem(STORAGE_KEY)); } catch (e) { return null; }
  }

  function saveToStorage(code) {
    try { window.localStorage.setItem(STORAGE_KEY, code); } catch (e) { /* storage may be blocked */ }
  }

  // A present but invalid ?lang value falls back to the default (AC-13); a missing one is ignored.
  function fromQuery() {
    try {
      var q = new URLSearchParams(window.location.search).get('lang');
      return q === null ? null : (pick(q) || DEFAULT);
    } catch (e) { return null; }
  }

  function fromBrowser() {
    return pick((navigator.language || '').slice(0, 2).toLowerCase());
  }

  // ---- Applying the dictionary -----------------------------------------
  function setMeta(dict) {
    document.title = dict['meta.title'];
    var m = document.querySelector('meta[name="description"]');
    if (m) { m.setAttribute('content', dict['meta.desc']); }
  }

  function translateText(dict) {
    each('[data-i18n]', function (el) {
      var key = el.getAttribute('data-i18n');
      if (dict[key] !== undefined) { el.textContent = dict[key]; }
    });
  }

  // data-i18n-attr="attribute:key;attribute:key"
  function translateAttributes(dict) {
    each('[data-i18n-attr]', function (el) {
      el.getAttribute('data-i18n-attr').split(';').forEach(function (pair) {
        var parts = pair.split(':');
        if (parts.length === 2 && dict[parts[1]] !== undefined) { el.setAttribute(parts[0], dict[parts[1]]); }
      });
    });
  }

  function markActiveButton(code) {
    each('[data-lang]', function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-lang') === code ? 'true' : 'false');
    });
  }

  function updateAddressBar(code) {
    try {
      var url = new URL(window.location.href);
      url.searchParams.set('lang', code);
      window.history.replaceState(null, '', url.pathname + url.search + url.hash);
    } catch (e) { /* ignore */ }
  }

  function apply(code) {
    var dict = window.I18N[code];
    if (!dict) { return; }
    document.documentElement.setAttribute('lang', code);
    setMeta(dict);
    translateText(dict);
    translateAttributes(dict);
    markActiveButton(code);
    updateAddressBar(code);
  }

  function setLang(code) {
    var chosen = pick(code) || DEFAULT;
    saveToStorage(chosen);
    apply(chosen);
  }

  // ---- Mobile menu -----------------------------------------------------
  function initMenu() {
    var button = document.querySelector('.menu-btn');
    var nav = document.getElementById('nav');
    if (!button || !nav) { return; }

    function setOpen(open) {
      button.setAttribute('aria-expanded', open ? 'true' : 'false');
      nav.classList.toggle('open', open);
    }

    button.addEventListener('click', function () {
      setOpen(button.getAttribute('aria-expanded') !== 'true');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { setOpen(false); }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { setOpen(false); button.focus(); }
    });
  }

  // ---- Start -----------------------------------------------------------
  each('[data-lang]', function (b) {
    b.addEventListener('click', function () { setLang(b.getAttribute('data-lang')); });
  });
  initMenu();
  setLang(fromQuery() || fromStorage() || fromBrowser() || DEFAULT);
})();
