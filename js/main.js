/* Refresh space — небольшие интерактивные детали, без зависимостей */
(function () {
  'use strict';
  var body = document.body;

  /* ---- приветственный экран: один раз, закрывается кнопкой, кликом мимо или Esc ---- */
  var wl = document.getElementById('welcome');
  if (wl && document.documentElement.classList.contains('wl')) {
    var closeWl = function () {
      if (wl.classList.contains('is-leaving')) return;
      wl.classList.add('is-leaving');
      setTimeout(function () { document.documentElement.classList.remove('wl'); wl.remove(); }, 700);
    };
    wl.querySelector('.welcome-go').addEventListener('click', closeWl);
    wl.addEventListener('click', function (e) { if (!e.target.closest('.welcome-in')) closeWl(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeWl(); });
    wl.querySelector('.welcome-go').focus({ preventScroll: true });
  } else if (wl) { wl.remove(); }

  /* ---- мобильное меню ---- */
  var btn = document.querySelector('.hdr-menu');
  var menu = document.getElementById('menu');
  var main = document.getElementById('main');
  var ftr = document.querySelector('.ftr');
  function setMenu(open) {
    if (!btn || !menu) return;
    btn.setAttribute('aria-expanded', String(open));
    btn.querySelector('.hdr-menu-t').textContent = open ? 'Закрыть' : 'Меню';
    if (open) { var hb = document.querySelector('.hdr').getBoundingClientRect().bottom; menu.style.top = Math.max(0, hb) + 'px'; }
    menu.classList.toggle('is-open', open);
    menu.setAttribute('aria-hidden', String(!open));
    body.classList.toggle('is-locked', open);
    [main, ftr].forEach(function (el) { if (el) el.inert = open; });
    if (open) { var first = menu.querySelector('a'); if (first) first.focus({ preventScroll: true }); }
  }
  if (btn && menu) {
    btn.addEventListener('click', function () { setMenu(btn.getAttribute('aria-expanded') !== 'true'); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.classList.contains('is-open')) { setMenu(false); btn.focus(); }
    });
    window.matchMedia('(min-width: 1024px)').addEventListener('change', function (m) { if (m.matches) setMenu(false); });
  }

  /* ---- шапка: лёгкая тень после начала прокрутки ---- */
  var hdr = document.querySelector('.hdr');
  if (hdr) {
    var onScroll = function () { hdr.classList.toggle('is-scrolled', window.scrollY > 40); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ---- прейскурант: подсвечиваем текущий раздел в оглавлении ---- */
  var toc = document.querySelectorAll('.toc a[href^="#"]');
  if (toc.length && 'IntersectionObserver' in window) {
    var links = {};
    Array.prototype.forEach.call(toc, function (a) { links[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        Array.prototype.forEach.call(toc, function (a) { a.classList.remove('is-active'); });
        var l = links[en.target.id]; if (l) l.classList.add('is-active');
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    Object.keys(links).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }

  /* ---- уведомление о cookie: показываем один раз ---- */
  var cookie = document.getElementById('cookie');
  if (cookie) {
    var seen = false;
    try { seen = localStorage.getItem('rs-cookie') === '1'; } catch (e) {}
    if (!seen) {
      cookie.hidden = false;
      cookie.querySelector('button').addEventListener('click', function () {
        try { localStorage.setItem('rs-cookie', '1'); } catch (e) {}
        cookie.hidden = true;
      });
    }
  }

  /* ---- клавиатура на телефоне: прячем плавающую кнопку ---- */
  document.addEventListener('focusin', function (e) {
    if (e.target.matches('input[type="text"], input[type="tel"]')) body.classList.add('kb-open');
  });
  document.addEventListener('focusout', function () { body.classList.remove('kb-open'); });

  /* ---- формы заявки: без сервера, открывают WhatsApp с готовым текстом ---- */
  function maskPhone(input) {
    input.addEventListener('input', function () {
      var d = input.value.replace(/\D/g, '');
      if (d.charAt(0) === '8') d = '7' + d.slice(1);
      if (d && d.charAt(0) !== '7') d = '7' + d;
      d = d.slice(0, 11);
      var p = '+7';
      if (d.length > 1) p += ' (' + d.slice(1, 4);
      if (d.length >= 4) p += ')';
      if (d.length > 4) p += ' ' + d.slice(4, 7);
      if (d.length > 7) p += '-' + d.slice(7, 9);
      if (d.length > 9) p += '-' + d.slice(9, 11);
      input.value = d ? p : '';
    });
  }
  Array.prototype.forEach.call(document.querySelectorAll('form.js-lead'), function (form) {
    var phone = form.querySelector('[name="phone"]');
    var cert = form.querySelector('[name="cert"]');
    maskPhone(phone);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var err = form.querySelector('.form-err');
      var name = form.querySelector('[name="name"]').value.trim();
      var digits = phone.value.replace(/\D/g, '');
      var msg = '';
      if (!name) msg = 'Напишите, как к вам обращаться.';
      else if (digits.length !== 11) msg = 'Проверьте номер телефона: нужно 10 цифр после +7.';
      err.textContent = msg;
      if (msg) { (name ? phone : form.querySelector('[name="name"]')).focus(); return; }
      var purpose = form.getAttribute('data-purpose');
      var text = 'Здравствуйте! Заявка с сайта Refresh space.' +
        (purpose ? '\n' + purpose : '') +
        '\nИмя: ' + name + '\nТелефон: ' + phone.value +
        (cert && cert.checked ? '\nУ меня есть подарочный сертификат.' : '');
      window.open('https://wa.me/79164241780?text=' + encodeURIComponent(text), '_blank', 'noopener');
    });
  });

  /* ---- окно заявки (бумажный сертификат) ---- */
  Array.prototype.forEach.call(document.querySelectorAll('[data-open]'), function (link) {
    var dlg = document.getElementById(link.getAttribute('data-open'));
    if (!dlg || typeof dlg.showModal !== 'function') return;  // без поддержки — обычная ссылка на «Контакты»
    link.addEventListener('click', function (e) {
      e.preventDefault();
      dlg.showModal();
      var first = dlg.querySelector('input');
      if (first) first.focus();
    });
    dlg.querySelector('.dlg-x').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', function () { link.focus(); });
  });

  /* ---- «Абонементы»: кнопка «Купить» — выбор мессенджера, в WhatsApp подставляем выбранный абонемент ---- */
  Array.prototype.forEach.call(document.querySelectorAll('.svc-buy'), function (btn) {
    btn.addEventListener('click', function () {
      var card = btn.closest('.svc');
      var on = card.querySelector('.svc-dur.is-on');
      var row = card.querySelector('.ab-row.is-on') || card.querySelector('.svc-p');
      var part = row ? (row.classList.contains('ab-row') ? row.querySelector('.ab-n').firstChild.textContent + ' — ' + row.querySelector('.ab-p').textContent : row.textContent) : '';
      var what = card.getAttribute('data-name') + (on ? ', ' + on.textContent : '') + (part ? ', ' + part.replace(/(\d) (?=\d)/g, '$1\u00a0').replace(' ₽', '\u00a0₽') : '');
      var dlg = document.getElementById('buy-dlg');
      if (!dlg) return;
      dlg.querySelector('.buy-what').textContent = what;
      var wa = dlg.querySelector('.buy-wa');
      wa.href = wa.href.split('?')[0] + '?text=' + encodeURIComponent('Здравствуйте! Хочу купить абонемент: ' + what);
    });
  });

  /* ---- страница «Услуги»: вкладки разделов и переключение длительности ---- */
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tab[data-tab]'));
  if (tabs.length) {
    var openTab = function (id, focus) {
      var found = false;
      tabs.forEach(function (t) {
        var on = t.getAttribute('data-tab') === id;
        if (on) found = true;
        t.classList.toggle('is-on', on);
        t.setAttribute('aria-selected', String(on));
        var p = document.getElementById('p-' + t.getAttribute('data-tab'));
        if (p) p.hidden = !on;
        if (on && focus) t.focus();
      });
      return found;
    };
    tabs.forEach(function (t) {
      t.addEventListener('click', function () {
        var id = t.getAttribute('data-tab');
        openTab(id);
        if (history.replaceState) history.replaceState(null, '', '#' + id);
      });
    });
    var fromHash = function () {
      var id = decodeURIComponent(location.hash.slice(1));
      if (id && openTab(id)) {
        var bar = document.querySelector('.tabs');
        if (bar) bar.scrollIntoView({ block: 'start' });
      }
    };
    fromHash();
    window.addEventListener('hashchange', fromHash);
  }
  /* абонементы: пакеты визитов внутри выбранной длительности */
  function esc(t) { var d = document.createElement('div'); d.textContent = t; return d.innerHTML; }
  function abRows(rows) {
    return rows.map(function (r, i) {
      return '<li><button type="button" class="ab-row' + (i ? '' : ' is-on') + '" data-i="' + i + '" aria-pressed="' + (i ? 'false' : 'true') + '">' +
        '<span class="ab-n">' + esc(r.d) + '<small>срок действия — ' + esc(r.len) + '</small></span>' +
        '<span class="ab-p">' + esc(r.p) + '</span></button></li>';
    }).join('');
  }
  function bindRows(ul) {
    var rs = ul.querySelectorAll('.ab-row');
    Array.prototype.forEach.call(rs, function (r) {
      r.addEventListener('click', function () {
        Array.prototype.forEach.call(rs, function (x) { x.classList.toggle('is-on', x === r); x.setAttribute('aria-pressed', String(x === r)); });
      });
    });
  }
  Array.prototype.forEach.call(document.querySelectorAll('.ab-rows'), bindRows);
  Array.prototype.forEach.call(document.querySelectorAll('.svc[data-v]'), function (card) {
    var vs;
    try { vs = JSON.parse(card.getAttribute('data-v')); } catch (e) { return; }
    var btns = card.querySelectorAll('.svc-dur');
    Array.prototype.forEach.call(btns, function (b) {
      b.addEventListener('click', function () {
        var v = vs[+b.getAttribute('data-i')];
        Array.prototype.forEach.call(btns, function (x) {
          var on = x === b;
          x.classList.toggle('is-on', on);
          x.setAttribute('aria-pressed', String(on));
        });
        var d = card.querySelector('.svc-d');
        d.textContent = v.t || '';
        d.hidden = !v.t;
        var td = card.querySelector('.svc-t-d');
        if (td) td.textContent = v.d;
        var lv = card.querySelector('.svc-len-v');
        if (lv) { lv.textContent = v.len || v.d; card.querySelector('.svc-len').hidden = !(v.len || v.d); }
        var pv = card.querySelector('.svc-p');
        if (pv) pv.textContent = v.p;
        var ul = card.querySelector('.ab-rows');
        if (ul && v.rows) { ul.innerHTML = abRows(v.rows); bindRows(ul); }
        if (v.img) {
          var im = card.querySelector('.svc-ph img');
          if (im && im.getAttribute('src') !== v.img) { im.removeAttribute('srcset'); im.src = v.img; }
        }
      });
    });
  });

  /* ---- карта: включаем по нажатию, чтобы не перехватывала прокрутку ---- */
  var map = document.querySelector('.map');
  if (map) {
    map.querySelector('.map-shield').addEventListener('click', function () { map.classList.add('is-live'); });
  }

  /* ---- галерея: просмотр фото ---- */
  var lb = document.getElementById('lb');
  if (lb && typeof lb.showModal === 'function') {
    var items = Array.prototype.slice.call(document.querySelectorAll('.gal button'));
    var img = lb.querySelector('img');
    var cur = 0;
    function show(i) {
      cur = (i + items.length) % items.length;
      var src = items[cur].querySelector('img');
      img.src = items[cur].getAttribute('data-full');
      img.alt = src.alt;
    }
    items.forEach(function (b, i) {
      b.addEventListener('click', function () { show(i); lb.showModal(); });
    });
    lb.querySelector('.lb-x').addEventListener('click', function () { lb.close(); });
    lb.querySelector('.lb-prev').addEventListener('click', function () { show(cur - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function () { show(cur + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
    lb.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') show(cur - 1);
      if (e.key === 'ArrowRight') show(cur + 1);
    });
  }
})();
