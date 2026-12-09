/* Small helpers for the workshop pages. No network, no tracking.
   - Copy buttons for prompts and commands
   - Tick boxes and notes are saved in this browser (localStorage)
   - The Pages menu closes with Escape or a click outside */
(function () {
  'use strict';

  var store = null;
  try {
    var probe = '__bobws_probe__';
    window.localStorage.setItem(probe, '1');
    window.localStorage.removeItem(probe);
    store = window.localStorage;
  } catch (e) { store = null; }

  var page = document.body.getAttribute('data-page') || 'page';
  function key(id) { return 'bobws:' + page + ':' + id; }

  /* Tick boxes */
  var ticks = Array.prototype.slice.call(document.querySelectorAll('input[data-tick]'));
  var progress = document.getElementById('progress');
  function stepTicks() {
    return ticks.filter(function (t) { return t.closest('label.done'); });
  }
  function updateProgress() {
    if (!progress) { return; }
    var list = stepTicks();
    var total = list.length;
    var done = list.filter(function (t) { return t.checked; }).length;
    if (!total) { progress.hidden = true; return; }
    progress.hidden = false;
    progress.textContent = done + ' of ' + total + ' done';
  }
  ticks.forEach(function (t) {
    var id = t.getAttribute('data-tick');
    if (store && store.getItem(key(id)) === '1') { t.checked = true; }
    t.addEventListener('change', function () {
      if (store) { store.setItem(key(id), t.checked ? '1' : '0'); }
      updateProgress();
    });
  });
  updateProgress();

  /* Notes (small text boxes) */
  Array.prototype.forEach.call(document.querySelectorAll('input[data-note]'), function (n) {
    var id = n.getAttribute('data-note');
    if (store) {
      var saved = store.getItem(key(id));
      if (saved !== null) { n.value = saved; }
    }
    n.addEventListener('input', function () { if (store) { store.setItem(key(id), n.value); } });
  });

  /* Copy buttons */
  function fallbackCopy(text) {
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      var ok = false;
      try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
      document.body.removeChild(ta);
      if (ok) { resolve(); } else { reject(new Error('copy failed')); }
    });
  }
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).catch(function () { return fallbackCopy(text); });
    }
    return fallbackCopy(text);
  }
  Array.prototype.forEach.call(document.querySelectorAll('button.copy'), function (btn) {
    var source = btn.closest('[data-copy]');
    var label = btn.textContent;
    btn.addEventListener('click', function () {
      var node = source ? source.querySelector('[data-copy-text]') : null;
      if (!node) { return; }
      copyText(node.textContent.replace(/\s+$/, '')).then(function () {
        btn.textContent = 'Copied';
        btn.classList.add('is-done');
      }, function () {
        btn.textContent = 'Select and copy';
      }).then(function () {
        window.setTimeout(function () { btn.textContent = label; btn.classList.remove('is-done'); }, 1800);
      });
    });
  });

  /* Reset button */
  var reset = document.getElementById('reset-page');
  if (reset) {
    reset.addEventListener('click', function () {
      if (!window.confirm('Clear all ticks and notes on this page?')) { return; }
      ticks.forEach(function (t) { t.checked = false; if (store) { store.removeItem(key(t.getAttribute('data-tick'))); } });
      Array.prototype.forEach.call(document.querySelectorAll('input[data-note]'), function (n) {
        n.value = ''; if (store) { store.removeItem(key(n.getAttribute('data-note'))); }
      });
      updateProgress();
    });
  }


  /* Print button */
  var printBtn = document.getElementById('print-page');
  if (printBtn) { printBtn.addEventListener('click', function () { window.print(); }); }


  /* Print: open the help boxes so they appear on paper, then put them back */
  var closedBeforePrint = [];
  window.addEventListener('beforeprint', function () {
    closedBeforePrint = Array.prototype.filter.call(document.querySelectorAll('details.stuck, details.sources'), function (d) { return !d.open; });
    closedBeforePrint.forEach(function (d) { d.open = true; });
  });
  window.addEventListener('afterprint', function () {
    closedBeforePrint.forEach(function (d) { d.open = false; });
    closedBeforePrint = [];
  });

  /* Pages menu */
  var menu = document.querySelector('details.menu');
  if (menu) {
    document.addEventListener('click', function (e) { if (menu.open && !menu.contains(e.target)) { menu.open = false; } });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); }
    });
  }
})();
