(() => {
  'use strict';
  const live = location.origin === 'https://cedrumo.com';
  const {dataset} = document.body;
  if ('router' in dataset) {
    const links = [...document.querySelectorAll('main a[lang]')];
    const lang = (navigator.languages || [navigator.language])
      .map(value => value.toLowerCase().split('-')[0])
      .find(code => links.some(link => link.lang === code)) || 'en';
    const target = new URL(links.find(link => link.lang === lang).href);
    target.search = location.search;
    target.hash = location.hash;
    location.replace(dataset.store || target.href);
    return;
  }
  if (live) {
    const p = window.plausible = window.plausible || function () { (p.q = p.q || []).push(arguments); };
    p.init = p.init || function (options) { p.o = options || {}; };
    p.init();
    const script = document.createElement('script');
    script.async = true;
    script.src = 'https://plausible.io/js/pa-OkKCp-6LZZtvZIi8NyVnz.js';
    document.head.append(script);
  }
  function track(action) {
    if (live && action) window.plausible('MOLA ' + action);
  }
  const menu = document.getElementById('menu');
  const nav = document.getElementById('nav');
  const langs = document.querySelector('details');
  const form = document.querySelector('form');
  function toggle(open) {
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
  }
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { toggle(false); langs.open = false; }
  });
  document.addEventListener('click', e => {
    if (!langs.contains(e.target)) langs.open = false;
    toggle(menu.contains(e.target) && !nav.classList.contains('open'));
    const link = e.target.closest('a');
    if (!link) return;
    if (link.hreflang && location.hash && document.getElementById(location.hash.slice(1))) link.hash = location.hash;
    if (link.dataset.format && form) form.elements.format.value = link.dataset.format;
    track(link.dataset.event);
  });
  if (!form) return;
  const btn = form.querySelector('button');
  const result = form.querySelector('output');
  if (!live) btn.textContent = form.dataset.test;
  btn.disabled = false;
  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (btn.disabled) return;
    if ([...form.querySelectorAll('[required]')].some(el => !el.value.trim())) {
      result.textContent = form.dataset.error;
      return;
    }
    if (!live) { result.textContent = form.dataset.checked; return; }
    btn.disabled = true;
    result.textContent = '…';
    const body = Object.fromEntries(new FormData(form));
    body.lang = document.documentElement.lang;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 15000);
    try {
      const response = await fetch(form.action, {
        method:'POST', headers:{'Content-Type':'application/json'},
        body:JSON.stringify(body), credentials:'omit', redirect:'error', signal:controller.signal
      });
      if (!response.ok || (await response.json()).sent !== true) throw Error();
      result.textContent = form.dataset.ok;
      form.reset();
      track('sent');
    } catch { result.textContent = form.dataset.error; }
    finally { clearTimeout(timer); btn.disabled = false; }
  });
})();
