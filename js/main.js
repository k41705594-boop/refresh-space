/* Refresh space — небольшие интерактивные детали, без зависимостей */
(function () {
  'use strict';
  var body = document.body;

  /* ---- мобильное меню ---- */
  var btn = document.querySelector('.hdr-menu');
  var menu = document.getElementById('menu');
  var main = document.getElementById('main');
  var ftr = document.querySelector('.ftr');
  function setMenu(open) {
    if (!btn || !menu) return;
    btn.setAttribute('aria-expanded', String(open));
    btn.querySelector('.hdr-menu-t').textContent = open ? 'Закрыть' : 'Меню';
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
    window.matchMedia('(min-width: 1180px)').addEventListener('change', function (m) { if (m.matches) setMenu(false); });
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

  /* ---- форма заявки: отправка в WhatsApp с готовым текстом ---- */
  var form = document.getElementById('form');
  if (form) {
    var cert = form.querySelector('[name="cert"]');
    if (cert && /(^|[?&])cert=1/.test(location.search)) cert.checked = true;
    var phone = form.querySelector('[name="phone"]');
    phone.addEventListener('input', function () {
      var d = phone.value.replace(/\D/g, '');
      if (d.charAt(0) === '8') d = '7' + d.slice(1);
      if (d && d.charAt(0) !== '7') d = '7' + d;
      d = d.slice(0, 11);
      var p = '+7';
      if (d.length > 1) p += ' ' + d.slice(1, 4);
      if (d.length > 4) p += ' ' + d.slice(4, 7);
      if (d.length > 7) p += '-' + d.slice(7, 9);
      if (d.length > 9) p += '-' + d.slice(9, 11);
      phone.value = d ? p : '';
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var err = form.querySelector('.form-err');
      var name = form.querySelector('[name="name"]').value.trim();
      var digits = phone.value.replace(/\D/g, '');
      var agree = form.querySelector('[name="agree"]').checked;
      var msg = '';
      if (!name) msg = 'Напишите, как к вам обращаться.';
      else if (digits.length !== 11) msg = 'Проверьте номер телефона: нужно 10 цифр после +7.';
      else if (!agree) msg = 'Нужно согласие на обработку персональных данных.';
      err.textContent = msg;
      if (msg) return;
      var text = 'Здравствуйте! Заявка с сайта Refresh space.\nИмя: ' + name + '\nТелефон: ' + phone.value +
        (cert && cert.checked ? '\nУ меня есть подарочный сертификат.' : '');
      window.open('https://wa.me/79164241780?text=' + encodeURIComponent(text), '_blank', 'noopener');
    });
  }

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
