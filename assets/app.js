/* Open Source First — matrix filter, CSV export, local checklist, language switch. */
(function () {
  var S = window.I18N || {};
  var $ = function (s) { return document.querySelector(s); };
  var lang = $('#lang');
  if (lang) lang.addEventListener('change', function () { location.href = '../' + lang.value + '/' + location.hash; });

  var rows = Array.prototype.slice.call(document.querySelectorAll('#mx tbody tr'));
  var q = $('#q'), cat = $('#cat'), cnt = $('#cnt');
  function apply() {
    var t = (q.value || '').toLowerCase(), c = cat.value, n = 0;
    rows.forEach(function (r) {
      var ok = (!c || r.dataset.cats.split(' ').indexOf(c) >= 0) && (!t || r.textContent.toLowerCase().indexOf(t) >= 0);
      r.hidden = !ok; if (ok) n++;
    });
    cnt.textContent = S.count.replace('{n}', n).replace('{total}', rows.length);
  }
  if (q) {
    q.addEventListener('input', apply); cat.addEventListener('change', apply);
    $('#reset').addEventListener('click', function () { q.value = ''; cat.value = ''; apply(); });
    $('#csv').addEventListener('click', function () {
      var esc = function (s) { return '"' + String(s).replace(/\s+/g, ' ').trim().replace(/"/g, '""') + '"'; };
      var out = [S.th.map(esc).join(',')];
      rows.filter(function (r) { return !r.hidden; }).forEach(function (r) {
        out.push(Array.prototype.map.call(r.children, function (c) { return esc(c.textContent); }).join(','));
      });
      var a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob(['﻿' + out.join('\n')], { type: 'text/csv;charset=utf-8' }));
      a.download = 'opensource1st-eu27-matrix-' + document.documentElement.lang + '.csv'; a.click();
    });
  }

  var KEY = 'os1st-checklist', boxes = document.querySelectorAll('.chk input'), ccnt = $('#ccnt');
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; } }
  function save(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) {} }
  function count() {
    var v = [], n = 0;
    boxes.forEach(function (b) { if (b.checked) { n++; v.push(+b.dataset.i); } });
    save(v); if (ccnt) ccnt.textContent = S.check.replace('{n}', n).replace('{total}', boxes.length);
  }
  var st = load(); boxes.forEach(function (b) { b.checked = st.indexOf(+b.dataset.i) >= 0; b.addEventListener('change', count); });
  var cr = $('#creset'); if (cr) cr.addEventListener('click', function () { boxes.forEach(function (b) { b.checked = false; }); count(); });
  count();
})();
