"""Сборка статического сайта Refresh space.

Общие шапка, подвал, меню и кнопка записи описаны один раз здесь,
страницы собираются в корень репозитория:  python _build/build.py
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = Path(__file__).resolve().parent / "icons"

SITE_URL = "https://rsspa.ru/"
YC = "https://n1883916.yclients.ru"
YC_CERT = "https://o15645.yclients.ru/certificates"
PHONE = "+7 916 424-17-80"
TEL = "tel:+79164241780"
WA = "https://wa.me/79164241780"
TG = "https://t.me/RSmassage"
TG_CHANNEL = "https://t.me/refresh_space_massage"
VK = "https://vk.ru/refreshspace"
MAX = "https://max.ru/u/f9LHodD0cOKJupJFIPkvGeSRdREbFgHrbXflv4PgPNnf5ol2GS7g9ZqokNQ"
EMAIL = "RS.SPA@yandex.ru"
ADDR_SHORT = "2-я Владимирская ул., 12 к2"
ADDR_FULL = "Москва, 2-я Владимирская ул., д. 12, корп. 2"
MAP_URL = "https://yandex.ru/maps/?text=" + "Москва, 2-я Владимирская улица, 12к2".replace(" ", "%20")
MAP_ROUTE = "https://yandex.ru/maps/?rtext=~" + "Москва, 2-я Владимирская улица, 12к2".replace(" ", "%20")
MAP_EMBED = "https://yandex.ru/map-widget/v1/?text=" + "Москва%2C%202-я%20Владимирская%20улица%2C%2012к2" + "&z=16"
BLINK = "https://блинк.site"

# Приветственный экран при первом визите на главную. Выключить: WELCOME = False и пересобрать.
WELCOME = False

NAV = [
    ("index.html", "Главная"),
    ("programmy.html", "Услуги"),
    ("sertifikaty.html", "Сертификаты"),
    ("abonementy.html", "Абонементы"),
    ("o-studii.html", "О студии"),
    ("kontakty.html", "Контакты"),
]
EXT = 'target="_blank" rel="noopener"'


def path_icon(name):
    return (ICONS / f"{name}.path").read_text(encoding="utf8").strip()


SVG = {
    "tg": f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="{path_icon("telegram")}"/></svg>',
    "wa": f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="{path_icon("whatsapp")}"/></svg>',
    "vk": f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="{path_icon("vk")}"/></svg>',
    # Max: открытого знака нет — «облачко» с буквой M (буква вырезана, fill-rule evenodd)
    "max": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor" fill-rule="evenodd">'
           '<path d="M5 2.5h14A3 3 0 0 1 22 5.5v10a3 3 0 0 1-3 3h-7.6L6 22v-3.5H5a3 3 0 0 1-3-3v-10a3 3 0 0 1 3-3z'
           'M7.4 14.4V6.6h1.9l2.7 3.4 2.7-3.4h1.9v7.8h-1.8V9.6L12 12.7 9.2 9.6v4.8z"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" '
             'stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 '
             '19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 '
             '0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
    "tbank": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.5 1.5h19v11c0 4.6-4.2 7.8-9.5 10-5.3-2.2-9.5-5.4-9.5-10z" '
             'fill="#FFDD2D"/><path d="M7 6.6h10v2.5h-3.75v8.4h-2.5V9.1H7z" fill="#1A1A1A"/></svg>',
}

# размеры исходников (для width/height и пропорций)
DIMS = {
    "hands": (2000, 3000), "room": (2000, 1125), "window": (2000, 3000), "steam": (2000, 1334),
    "oil": (2000, 1333), "towels": (2000, 3000), "bottle": (2000, 3000), "amber": (2000, 3053),
    "stones": (2000, 2667), "forearm": (2000, 3000), "touch": (2000, 3000), "ritual": (2000, 1334),
    "jar": (2000, 1330), "flowers": (2000, 1333), "face": (2000, 1294),
    # фото от заказчика (Word 01.12)
    "c-hero": (1219, 804), "c-duo": (1070, 805), "c-self": (1084, 872), "c-face": (1082, 883),
    "c-proc": (1093, 880), "c-tea": (1093, 873), "c-back": (1083, 872),
    # настоящие фото студии (02.12)
    "r-barrel": (683, 1003),
    # сертификаты (07.12)
    "k-self": (868, 1166), "k-nominal": (493, 686), "k-duo": (944, 1160), "r-room": (493, 686), "r-room2": (689, 834), "r-room3": (686, 968), "r-room4": (533, 864),
}


def srcset(name):
    w0 = DIMS[name][0]
    ws = [w for w in (720, 1200, 1800) if (ROOT / f"img/{name}-{w}.webp").exists()]
    return ", ".join(f"img/{name}-{w}.webp {min(w, w0)}w" for w in ws)


def img(name, alt, sizes="100vw", eager=False, pos=None):
    w, h = DIMS[name]
    w2, h2 = 1200, round(1200 * h / w)
    style = f' style="object-position:{pos}"' if pos else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="img/{name}-1200.webp" srcset="{srcset(name)}" sizes="{sizes}" '
            f'width="{w2}" height="{h2}" alt="{escape(alt)}" {load} decoding="async"{style}>')


def ph(name, alt, ratio="r45", sizes="100vw", cls="", eager=False, pos=None):
    classes = " ".join(c for c in ("ph", ratio, cls) if c)
    return f'<div class="{classes}">{img(name, alt, sizes, eager, pos)}</div>'


def soc_links(extra_cls=""):
    return (f'<ul class="soc {extra_cls}">'
            f'<li><a href="{TG}" {EXT} aria-label="Telegram @RSmassage" title="Telegram">{SVG["tg"]}</a></li>'
            f'<li><a href="{WA}" {EXT} aria-label="WhatsApp {PHONE}" title="WhatsApp">{SVG["wa"]}</a></li>'
            f'<li><a href="{MAX}" {EXT} aria-label="Max" title="Max">{SVG["max"]}</a></li>'
            f'</ul>')


LINE_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" '
             'stroke-linecap="round" stroke-linejoin="round">{}</svg>')
SVG["pin"] = LINE_ICON.format('<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>')
SVG["clock"] = LINE_ICON.format('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>')
SVG["mail"] = LINE_ICON.format('<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3.6 6.2 12 13l8.4-6.8"/>')


def header(cur):
    cur_attr = ' aria-current="page"'
    nav = "".join(f'<a href="{href}"{cur_attr if href == cur else ""}>{label}</a>' for href, label in NAV)
    return f'''<a class="skip" href="#main">К содержанию</a>
<header class="hdr">
  <div class="hdr-top"><div class="wrap hdr-top-in">
    <a class="hdr-addr" href="{MAP_URL}" {EXT}><span class="d-only">м. Перово,&nbsp;</span>2-я Владимирская<span class="d-only">&nbsp;ул.</span>, 12&nbsp;к2</a><span class="sep" aria-hidden="true"></span>
    <span class="hdr-hours"><span class="d-only">Ежедневно&nbsp;</span>09:00–23:00</span><span class="sep d-only" aria-hidden="true"></span>
    <a class="num d-only" href="{TEL}">{PHONE}</a>
    {soc_links()}
  </div></div>
  <div class="hdr-main"><div class="wrap hdr-in">
    <a class="brand" href="index.html" aria-label="Refresh space — на главную">
      <img src="img/logo-disc.png" width="48" height="48" alt="">
      <span class="brand-t"><span class="brand-n">Refresh space</span><span class="brand-s">спа-студия</span></span>
    </a>
    <nav class="nav" aria-label="Основное меню">{nav}</nav>
    <a class="btn btn-gold hdr-cta" href="{YC}" {EXT}>Выбрать программу</a>
    <a class="hdr-tel" href="{TEL}" aria-label="Позвонить: {PHONE}">{SVG["phone"]}</a>
    <button class="hdr-menu" type="button" aria-expanded="false" aria-controls="menu">
      <span class="hdr-menu-t">Меню</span><span class="burger" aria-hidden="true"></span>
    </button>
  </div></div>
</header>
<div class="menu" id="menu" aria-hidden="true">
  <div class="wrap">
    <nav class="menu-nav" aria-label="Меню">{nav}</nav>
    <a class="btn btn-gold" href="{YC}" {EXT}>Выбрать программу</a>
    <div class="menu-info">
      <a class="num" href="{TEL}">{PHONE}</a>
      <span>м. Перово, {ADDR_SHORT}</span>
      <span>Ежедневно 09:00–23:00</span>
    </div>
    <div class="menu-msg">
      <a href="{TG}" {EXT}>{SVG["tg"]}Telegram</a>
      <a href="{WA}" {EXT}>{SVG["wa"]}WhatsApp</a>
      <a href="{MAX}" {EXT}>{SVG["max"]}Max</a>
    </div>
  </div>
</div>'''


def footer():
    # как в ТЗ: три пары пунктов (Главная/Галерея, Сертификаты/Программы, О нас/Контакты),
    # рядом — «Политика конфиденциальности» и значки мессенджеров
    order = [h for h, _ in NAV]  # в одну строку, в том же порядке, что в шапке
    labels = dict(NAV)
    links = "".join(f'<a href="{h}">{labels[h]}</a>' for h in order)
    return f'''<footer class="ftr">
  <div class="wrap">
    <div class="ftr-grid">
      <a class="ftr-brand" href="index.html">
        <img src="img/logo-disc.png" width="64" height="64" alt="" loading="lazy">
        <span class="brand-t"><span class="brand-n">Refresh space</span><span class="brand-s">спа-студия</span></span>
      </a>
      <nav class="ftr-nav" aria-label="Меню в подвале">{links}</nav>
      <div class="ftr-side">
        <a href="politika.html">Политика конфиденциальности</a>
        {soc_links()}
      </div>
    </div>
  </div>
</footer>
<a class="fab" href="{YC}" {EXT} aria-label="Онлайн-запись"><span>Онлайн<br>запись</span></a>'''


def lead_form(fid, title, sub, cert_box=True, purpose="", cls=""):
    """Форма заявки: без сервера, по кнопке открывает WhatsApp с готовым текстом."""
    cert = ('<label class="check"><input type="checkbox" name="cert"> У меня есть подарочный сертификат</label>'
            if cert_box else "")
    return f'''<form class="form-box js-lead {cls}" id="{fid}" novalidate data-purpose="{escape(purpose)}" aria-labelledby="{fid}-h">
  <h2 class="h3" id="{fid}-h">{title}</h2>
  <p class="small">{sub}</p>
  <div class="field"><label for="{fid}-name">Ваше имя</label>
    <input id="{fid}-name" name="name" type="text" autocomplete="name" required placeholder="Как к вам обращаться"></div>
  <div class="field"><label for="{fid}-phone">Телефон</label>
    <input id="{fid}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="+7 (000) 000-00-00"></div>
  {cert}
  <p class="form-err" role="alert" aria-live="polite"></p>
  <button class="btn btn-gold" type="submit">Оставить заявку</button>
  <p class="form-note">Нажимая на кнопку, вы соглашаетесь с <a href="politika.html">политикой конфиденциальности</a>. Заявка откроется в WhatsApp с готовым текстом — останется нажать «Отправить». Удобнее позвонить? <a class="num nowrap" href="{TEL}">{PHONE}</a></p>
</form>'''


SCHEMA = {
    "@context": "https://schema.org",
    "@type": "HealthAndBeautyBusiness",
    "name": "Refresh space",
    "description": "Спа-студия у метро Перово: классический, расслабляющий, спортивный, лимфодренажный массаж, массаж лица и спа-программы для одного и для двоих.",
    "url": SITE_URL,
    "logo": SITE_URL + "img/logo-512.png",
    "image": SITE_URL + "img/og-2.jpg",
    "telephone": "+7-916-424-17-80",
    "email": EMAIL,
    "priceRange": "1 500–15 500 ₽",
    "currenciesAccepted": "RUB",
    "paymentAccepted": "Наличные, перевод, СБП",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "2-я Владимирская ул., д. 12, корп. 2",
        "addressLocality": "Москва",
        "addressRegion": "Москва",
        "addressCountry": "RU",
    },
    "geo": {"@type": "GeoCoordinates", "latitude": 55.759248, "longitude": 37.776924},
    "hasMap": "https://yandex.ru/maps/?pt=37.776924,55.759248&z=17",
    "areaServed": "Перово, Москва",
    "openingHoursSpecification": [{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
        "opens": "09:00", "closes": "23:00",
    }],
    "sameAs": [VK, TG_CHANNEL],
    "potentialAction": {"@type": "ReserveAction", "target": YC},
}


# показываем экран один раз: отметка ставится сразу, до отрисовки страницы
WELCOME_HEAD = ('<script>try{if(!localStorage.getItem("rs-welcome")&&!/nowelcome/.test(location.search))'
                '{document.documentElement.classList.add("wl");localStorage.setItem("rs-welcome","1")}}catch(e){}</script>\n')


def yc_widget(html):
    """Ссылкам на YCLIENTS добавляем класс ms_booking и data-url — их подхватывает виджет записи."""
    import re

    def fix(m):
        tag = m.group(0)
        url = re.search(r'href="([^"]+)"', tag).group(1)
        if 'class="' in tag:
            tag = tag.replace('class="', 'class="ms_booking ', 1)
        else:
            tag = tag.replace('<a ', '<a class="ms_booking" ', 1)
        return tag.replace('href=', f'data-url="{url}" href=', 1)
    return re.sub(r'<a [^>]*href="https://(?:n1883916|o15645)\.yclients\.ru[^"]*"[^>]*>', fix, html)


def ver(rel):
    """Метка версии файла: после правок браузер сразу берёт свежий файл, а не старый из кэша."""
    import hashlib
    return hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]


def page(file, title, desc, body, schema=False):
    show_welcome = WELCOME and file == "index.html"
    ld = ""
    if schema:
        ld = '<script type="application/ld+json">' + json.dumps(SCHEMA, ensure_ascii=False) + "</script>\n"
    html = f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{'<meta name="robots" content="noindex">' if file == "404.html" else f'<link rel="canonical" href="{SITE_URL}{"" if file == "index.html" else file}">'}
<meta name="theme-color" content="#3B6451">
<!-- сайт всегда светлый: просим браузер телефона не перекрашивать его в тёмную тему -->
<meta name="color-scheme" content="only light">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:site_name" content="Refresh space">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE_URL}img/og-2.jpg">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,400;1,500&family=Jost:wght@400;500&display=swap">
<link rel="stylesheet" href="css/style.css?v={ver("css/style.css")}">
{WELCOME_HEAD if show_welcome else ""}{ld}<!-- Yandex.Metrika counter -->
<script type="text/javascript">
(function(m,e,t,r,i,k,a){{
m[i]=m[i]||function(){{(m[i].a=m[i].a||[]).push(arguments)}};
m[i].l=1*new Date();
for (var j = 0; j < document.scripts.length; j++) {{if (document.scripts[j].src === r) {{ return; }}}}
k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
}})(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=114938261', 'ym');
ym(114938261, 'init', {{ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true}});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/114938261" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->
</head>
<body>
{welcome_block() if show_welcome else ""}{header(file)}
<main id="main">
{body}
</main>
{footer()}
<div class="cookie" id="cookie" role="region" aria-label="Уведомление о cookie" hidden>
  <p>Сайт использует файлы cookie. <a href="politika.html">Подробнее</a></p>
  <button class="btn btn-gold" type="button">Хорошо</button>
</div>
<script>var yWidgetSettings = {{ buttonAutoShow: false, formPosition: "right" }};</script>
<script src="https://w1883916.yclients.com/widgetJS" charset="UTF-8" defer></script>
<script src="js/main.js?v={ver("js/main.js")}" defer></script>
</body>
</html>
'''
    (ROOT / file).write_text(yc_widget(html), encoding="utf8", newline="\n")


def phead(it, h1, lead=""):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f'''<section class="phead"><div class="wrap">
  <p class="it">{it}</p>
  <div class="phead-row"><h1 class="h1">{h1}</h1>{lead_html}</div>
  <hr class="rule">
</div></section>'''


def price_rows(rows):
    out = []
    for name, desc, dur, price in rows:
        d = f'<p class="price-d">{desc}</p>' if desc else ""
        du = f'<span class="price-dur">{dur}</span>' if dur else ""
        out.append(f'<li class="price-row"><div><h3 class="price-t">{name}</h3>{d}</div>'
                   f'<div class="price-meta"><span class="price-v">{price}</span>{du}</div></li>')
    return '<ul class="price">' + "".join(out) + "</ul>"


# ---------------------------------------------------------------- данные из YCLIENTS (ноябрь 2026)
GROUPS = [
    ("body", "Массаж тела", "", [
        ("Классический массаж", "Шейно-воротниковая зона или спина на выбор. Снимает усталость и напряжение.", "30 мин", "2 000 ₽"),
        ("Классический массаж", "Спина и шейно-воротниковая зона.", "45 мин", "2 800 ₽"),
        ("Классический массаж", "Снимает усталость и напряжение.", "60 мин", "3 500 ₽"),
        ("Классический массаж", "Снимает усталость и напряжение.", "90 мин", "5 000 ₽"),
        ("Расслабляющий массаж", "Снимает физическое и нервное напряжение. Масло виноградной косточки без запаха, по желанию — ароматическое.", "60 мин", "3 500 ₽"),
        ("Антицеллюлитный массаж", "Проработка проблемных зон. Подтягивает кожу и уменьшает объём.", "60 мин", "3 500 ₽"),
        ("Антицеллюлитный массаж", "Проработка проблемных зон. Подтягивает кожу и уменьшает объём.", "90 мин", "5 000 ₽"),
        ("Лимфодренажный массаж", "", "90 мин", "5 000 ₽"),
        ("Лимфодренажный массаж", "", "120 мин", "6 200 ₽"),
        ("Спортивный массаж", "Восстановление после тренировок: спина, руки и грудные мышцы или спина и ноги.", "60 мин", "4 000 ₽"),
        ("Спортивный массаж", "Восстановление после тренировок, общий.", "90 мин", "5 500 ₽"),
        ("Медовый массаж", "Повышает тонус, улучшает кровообращение и обмен веществ.", "30 мин", "2 500 ₽"),
    ]),
    ("face", "Массаж лица", "", [
        ("Классический массаж лица", "", "30 мин", "2 000 ₽"),
        ("Скульптурный массаж лица", "", "50 мин", "3 500 ₽"),
        ("Anti-age массаж лица", "Комплексное мануальное омоложение лица.", "50 мин", "3 500 ₽"),
        ("Буккальные техники", "Дополнение к скульптурному и омолаживающему массажу: проработка мышц с внутренней стороны щёк, подтяжка овала лица.", "+10 мин", "500 ₽"),
    ]),
    ("combo", "Тело и лицо", "", [
        ("Массаж спины и скульптурный массаж лица", "Массаж спины 30 минут и скульптурный массаж лица 50 минут.", "80 мин", "5 000 ₽"),
        ("Классический массаж тела и лица", "Классический массаж тела 60 минут и массаж лица 30 минут.", "90 мин", "5 000 ₽"),
    ]),
    ("spa", "СПА для себя", "", [
        ("Экспресс-восстановление", "Фитобочка, скрабирование тела, массаж тела 60 минут, парафиновое обёртывание рук и ног, крем, ароматерапия.", "2 ч", "7 000 ₽"),
        ("Сияние", "Фитобочка, скрабирование тела, массаж тела 60 минут, обёртывание тела, парафиновое обёртывание рук.", "2 ч", "7 200 ₽"),
        ("Нежность", "Массаж тела 60 минут, массаж лица 30 минут, обёртывание тела, тканевая маска, парафиновое обёртывание рук и ног, ароматерапия.", "2 ч", "8 400 ₽"),
        ("Полное преображение", "Фитобочка, скрабирование тела, массаж тела 60 минут, обёртывание тела, парафиновое обёртывание рук и ног, массаж лица 30 минут, тканевая маска, ароматерапия.", "2 ч 50 мин", "9 600 ₽"),
    ]),
    ("duo", "СПА для двоих", "Цена указана за одного гостя. После сеанса — тёплый чай.", [
        ("Релакс", "Массаж для двоих с аромамаслом.", "60 мин", "3 500 ₽"),
        ("Классический массаж для двоих", "", "60 мин", "3 500 ₽"),
        ("Классический массаж для двоих", "", "90 мин", "5 000 ₽"),
        ("Баланс", "Для неё: фитобочка, скраб, массаж тела 60 минут. Для него: фитобочка, массаж тела 90 минут.", "2 ч", "5 400 ₽"),
        ("Гармония", "Для неё: фитобочка, скраб, массаж тела 60 минут, парафиновое обёртывание рук и ног. Для него: массаж 90 минут.", "2 ч", "5 750 ₽"),
        ("Экспресс-восстановление", "Одна программа на двоих: фитобочка, скраб, массаж тела 60 минут, парафиновое обёртывание рук и ног, крем, ароматерапия.", "2 ч 20 мин", "7 000 ₽"),
    ]),
    ("wrap", "Обёртывания и скрабы", "", [
        ("Обёртывание «Лемонграсс»", "Охлаждающее: успокаивает и увлажняет кожу, снимает отёки.", "20 мин", "1 500 ₽"),
        ("Обёртывание «Цитрус»", "Разогревающее: глубокий прогрев, уменьшает объёмы, укрепляет кожу.", "20 мин", "1 500 ₽"),
        ("Обёртывание «Манго»", "Питает, делает кожу упругой, мягкой и бархатистой.", "20 мин", "1 500 ₽"),
        ("Солевое скрабирование", "Скраб на выбор.", "20 мин", "1 500 ₽"),
    ]),
    ("extra", "Дополнения", "", [
        ("Фитобочка", "Паровая мини-сауна: улучшает кровообращение, снимает стресс.", "15 мин", "800 ₽"),
        ("Парафиновое обёртывание рук", "", "15 мин", "400 ₽"),
        ("Парафиновое обёртывание ног", "", "15 мин", "400 ₽"),
        ("Маска для лица", "", "", "200 ₽"),
        ("Массажный крем ELLEVON", "Корейский профессиональный крем с коллагеном.", "", "200 ₽"),
        ("Ароматерапия", "Эфирные масла для расслабления.", "", "100 ₽"),
        ("Аромамасло", "Увлажняет и питает кожу, оставляет приятный аромат.", "", "100 ₽"),
        ("Антицеллюлитное масло «Ананас»", "", "", "100 ₽"),
    ]),
    ("morning", "Утро будней", "Для женщин: понедельник — четверг, 10:00–14:00. Скидки и акции не суммируются.", [
        ("Классический массаж", "Шейно-воротниковая зона или спина на выбор.", "30 мин", "1 600 ₽"),
        ("Классический массаж", "Спина и шейно-воротниковая зона.", "45 мин", "2 400 ₽"),
        ("Классический массаж", "", "60 мин", "3 000 ₽"),
        ("Расслабляющий массаж", "", "60 мин", "3 000 ₽"),
    ]),
]


# Отзывы: только настоящие, с разрешения клиента. Формат: ("Текст отзыва", "Имя, источник").
# Пока список пуст — блок на сайте не показывается.
REVIEWS = []


def reviews_block():
    if not REVIEWS:
        return ""
    items = "".join(f'<li class="rev"><p class="rev-t">«{escape(t)}»</p><p class="rev-a">{escape(a)}</p></li>' for t, a in REVIEWS)
    return f'''
<section class="sec reviews" aria-labelledby="rev-h">
  <div class="wrap"><p class="it">Отзывы</p><h2 class="h2" id="rev-h">Что говорят гости</h2>
    <ul class="revs">{items}</ul></div>
</section>'''


def welcome_block():
    return f'''<div class="welcome" id="welcome" role="dialog" aria-modal="true" aria-label="Добро пожаловать в Refresh space">
  <div class="welcome-ph" aria-hidden="true">{img("room", "", "100vw")}</div>
  <div class="welcome-in">
    <img class="welcome-logo" src="img/logo-disc.png" width="96" height="96" alt="">
    <p class="welcome-n">Refresh space</p>
    <p class="welcome-s">Место, где можно выдохнуть</p>
    <button class="btn btn-gold welcome-go" type="button">Войти</button>
    <a class="welcome-book" href="{YC}" {EXT}>Сразу к онлайн-записи</a>
  </div>
</div>
'''


YC_SUBS = "https://o15645.yclients.ru/subscriptions"

ABOUT_TEXT = [
    "Мы помогаем перезагрузиться, снять напряжение и вернуть телу лёгкость с помощью расслабляющего массажа, спа-программ и бережного ухода за кожей.",
    "Вас ждут внимательные и опытные мастера, комфортные массажные столы, мягкие махровые полотенца и приятный тёплый свет. Вы можете регулировать освещение, создавать атмосферу под своё настроение и выбрать музыку.",
    "Мы позаботились об уюте и расслабляющей обстановке, чтобы вы могли отдохнуть душой и телом. Запишитесь на первый сеанс, чтобы замедлиться и позаботиться о себе.",
]

# страницы направлений: (файл, заголовок, фото, курсив, разделы прейскуранта)
CATEGORY_PAGES = [
    ("spa-dlya-sebya.html", "СПА для себя", "c-self", "Время только для себя", ["spa"]),
    ("spa-dlya-dvoih.html", "СПА для двоих", "c-duo", "Вдвоём", ["duo"]),
    ("massazh-lica.html", "Массаж лица", "c-face", "Уход и лифтинг", ["face", "combo"]),
    ("spa-procedury.html", "СПА-процедуры", "c-proc", "Обёртывания, скрабы и дополнения", ["wrap", "extra"]),
    ("massazh.html", "Массаж", "c-back", "Классический, расслабляющий, спортивный", ["body"]),
]


def build_home():
    tiles = [
        ("programmy.html#spa-dlya-sebya", "c-self", "Спа — для себя", False),
        ("programmy.html#spa-dlya-dvoih", "c-duo", "Спа — для двоих", False),
        ("programmy.html#massazh-lica", "c-face", "Массаж лица", False),
        ("programmy.html#spa-procedury", "c-proc", "СПА-процедуры", False),
        ("programmy.html#massazh", "c-back", "Массаж", False),
        (YC, "c-tea", "Собери свою программу", True),
    ]
    tiles_html = "".join(
        f'''<li class="ses"><a href="{href}"{(" " + EXT) if ext else ""}>
  <span class="ph ses-ph">{img(pic, title, "(min-width: 1024px) 30vw, 50vw")}</span>
  <span class="ses-t">{title}</span>
</a></li>''' for href, pic, title, ext in tiles)
    about = "".join(f"<p>{t}</p>" for t in ABOUT_TEXT)
    body = f'''<section class="hero hero--photo" aria-label="Refresh space">
  <picture class="hero-ph">
    {img("c-hero", "Массаж в спокойной обстановке с тёплым светом свечей", "100vw", eager=True, pos="55% 8%")}
  </picture>
</section>

<section class="buy" aria-label="Сертификаты и абонементы">
  <div class="wrap buy-in">
    <a class="btn btn-gold btn-wide" href="{YC_CERT}" {EXT}>Купить сертификат</a>
    <a class="btn btn-gold btn-wide" href="{YC_SUBS}" {EXT}>Купить абонемент</a>
  </div>
</section>

<section class="sec about-home" aria-labelledby="about-h">
  <div class="wrap about-home-in">
    <div class="about-card fold on-dark">
      <p class="it">Refresh space</p>
      <h1 class="sr" id="about-h">Спа-студия Refresh space у метро Перово</h1>
      <div class="award">
        <img class="award-badge" src="img/award-yandex-2026.png" width="150" height="240" alt="Знак «Хорошее место 2026» Яндекса">
        <div><p class="award-t">Хорошее место 2026</p><p class="award-s">Выбор пользователей Яндекса</p></div>
      </div>
    </div>
    <div class="about-home-txt">{about}</div>
  </div>
</section>

<section class="sec sessions" style="padding-top:0" aria-labelledby="ses-h">
  <div class="wrap">
    <h2 class="h2 ses-h" id="ses-h">Какой сеанс выберешь ты?</h2>
    <ul class="sess">{tiles_html}</ul>
  </div>
</section>

<section class="sec visit" aria-labelledby="visit-h">
  <div class="wrap visit-in">
    <div class="visit-l">
      <p class="it">Ждём вас</p>
      <h2 class="h2" id="visit-h">Как нас найти</h2>
      <p class="visit-txt">Спа-студия у метро Перово. Работаем каждый день с&nbsp;9 утра до&nbsp;11 вечера.</p>
      <a class="tlink caps" href="kontakty.html">Все контакты</a>
    </div>
    <ul class="visit-r">
      <li><span class="clabel">Адрес</span><a href="{MAP_URL}" {EXT}>м. Перово, 2-я Владимирская ул., 12&nbsp;к2</a></li>
      <li><span class="clabel">Режим работы</span><span>Ежедневно <span class="nowrap">09:00–23:00</span></span></li>
      <li><span class="clabel">Телефон</span><a class="num" href="{TEL}">{PHONE}</a></li>
      <li><span class="clabel">Онлайн-запись</span><a href="{YC}" {EXT}>Выбрать время</a></li>
    </ul>
  </div>
</section>{reviews_block()}'''
    page("index.html", "Массаж у метро Перово — спа-студия Refresh space, Москва",
         "Спа-студия Refresh space у м. Перово: массаж, массаж лица, спа-программы для себя и для двоих. Ежедневно 09:00–23:00. Онлайн-запись.",
         body, schema=True)


def build_categories():
    # отдельные страницы направлений заменены вкладками на странице «Услуги»:
    # старые адреса оставляем, чтобы ссылки не ломались, — они сразу переводят на нужную вкладку
    tab_of = {"spa-dlya-sebya.html": "spa-dlya-sebya", "spa-dlya-dvoih.html": "spa-dlya-dvoih",
              "massazh-lica.html": "massazh-lica", "spa-procedury.html": "spa-procedury", "massazh.html": "massazh"}
    for file, title, *_ in CATEGORY_PAGES:
        target = f"programmy.html#{tab_of[file]}"
        html = f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{target}">
<title>{escape(title)} — Refresh space</title></head>
<body><p><a href="{target}">{escape(title)}</a></p>
<script>location.replace("{target}")</script></body></html>
'''
        (ROOT / file).write_text(html, encoding="utf8", newline="\n")


# ---------------------------------------------------------------- страница «Услуги»
# Вкладки → карточки услуг → варианты по длительности. Пока данные из YCLIENTS;
# тексты и фото заказчика заменяют здесь (desc у варианта, pic у вкладки или услуги).
# ---------------------------------------------------------------- тексты и фото заказчика (Word 05.12)
# Формат: вкладка → список услуг; у услуги варианты по длительности: d — длительность, p — цена, t — описание, img — фото.
_CLASSIC = "Снимает усталость, мышечное напряжение и спазмы."
_CELL = ("Интенсивная проработка проблемных зон для улучшения состояния кожи и снятия застойных явлений.\n"
         "Длительность курса: стандартно 10–15 сеансов; при начальных проявлениях иногда хватает 5–8 сеансов; "
         "при выраженных изменениях может потребоваться 15 и более.\n"
         "Частота сеансов: оптимально 2–3 раза в неделю.")
_LYMPH_FULL = ("Общий массаж тела — выбирают для детальной проработки нескольких участков, при выраженных отёках "
               "или комплексных программах коррекции фигуры.\n"
               "Длительность курса: чаще всего 8–12 сеансов, иногда до 15.\n"
               "Частота сеансов: обычно 2–3 раза в неделю (с перерывом в 1–2 дня, чтобы не перегружать лимфатическую систему).")
_SPORT = "Интенсивная проработка мышц для повышения выносливости и восстановления после тренировок."
_FACE_COURSE = "Для выраженного результата потребуется курс из 8–12 процедур, с периодичностью раз в неделю."


def _v(d, p, t, img):
    return {"d": d, "p": p, "t": t, "img": f"img/{img}.webp"}


CLIENT_SERVICES = {
    "massazh": [
        {"name": "Релакс", "v": [
            _v("60 мин", "3 500 ₽", "Расслабляющий массаж помогает снять усталость, стресс, улучшить сон за счёт плавных, спокойных движений с умеренным давлением.", "s-56-1"),
            _v("90 мин", "5 000 ₽", "Расслабляющий массаж помогает снять усталость, стресс, улучшить сон за счёт плавных, спокойных движений с умеренным давлением.", "s-56-1"),
        ]},
        {"name": "Классический массаж", "v": [
            _v("30 мин", "2 000 ₽", "Массаж шейно-воротниковой зоны / массаж спины.\n" + _CLASSIC, "s-56-2"),
            _v("45 мин", "2 800 ₽", "Массаж спины и воротниковой зоны / массаж задней поверхности тела.\n" + _CLASSIC, "s-56-3"),
            _v("60 мин", "3 500 ₽", "Массаж всего тела (спина, шея, руки, живот, ноги и стопы).\n" + _CLASSIC, "s-56-3"),
            _v("90 мин", "5 000 ₽", "Массаж всего тела (голова, шея, спина, руки, живот, ноги и стопы).\n" + _CLASSIC, "s-56-3"),
        ]},
        {"name": "Антицеллюлитный массаж", "v": [
            _v("45 мин", "3 000 ₽", "Бёдра, ягодицы.\n" + _CELL, "s-56-4"),
            _v("60 мин", "3 500 ₽", "Бёдра, ягодицы, живот и бока.\n" + _CELL, "s-56-5"),
            _v("90 мин", "5 000 ₽", "Все проблемные зоны тела.\n" + _CELL, "s-56-5"),
        ]},
        {"name": "Лимфодренажный массаж", "v": [
            _v("60 мин", "3 500 ₽", "Локальные зоны: ноги и живот (без проработки всего тела).\nПомогает снять локальные отёки, тяжесть, вывести застой жидкости. Подходит при вечерних отёках ног и тяжести.", "s-56-6"),
            _v("90 мин", "5 000 ₽", _LYMPH_FULL, "s-56-7"),
            _v("120 мин", "6 200 ₽", _LYMPH_FULL, "s-56-6"),
        ]},
        {"name": "Спортивный массаж", "v": [
            _v("60 мин", "4 000 ₽", "Восстановительный (спина и ноги) — ускоряет снятие усталости, улучшает кровообращение и лимфоток после интенсивных нагрузок.\n" + _SPORT, "s-56-8"),
            _v("90 мин", "5 500 ₽", "Восстановительный общий — ускоряет снятие усталости, улучшает кровообращение и лимфоток после интенсивных нагрузок.\n" + _SPORT, "s-56-8"),
        ]},
        {"name": "Медовый массаж", "v": [
            _v("60 мин", "4 000 ₽",
               "Состояние кожи: работает как деликатный пилинг, удаляет ороговевшие частички, делает кожу более гладкой и упругой.\n"
               "Кровоток и отёки: усиливает местное кровообращение и лимфоотток, помогает уменьшить отёчность и застойные явления.\n"
               "Мышцы и расслабление: помогает снять мышечный гипертонус и напряжение, а также снизить уровень стресса и усталости.\n"
               "Коррекция фигуры: часто применяется как вспомогательная мера при борьбе с целлюлитом, в комплексе с питанием и движением.", "s-56-9"),
        ]},
        {"name": "Массаж головы", "v": [
            _v("15 мин", "800 ₽", "Помогает снять напряжение, расслабить мышцы головы и подарить приятное ощущение лёгкости.\nПрекрасное дополнение к основному массажу, чтобы уделить себе немного больше внимания и заботы.", "s-56-10"),
        ]},
        {"name": "Массаж стоп", "v": [
            _v("30 мин", "2 000 ₽", "Снятие напряжения и отёков: уменьшает тяжесть в ногах после ходьбы или долгого сидения и поддерживает отток лимфы.\nРасслабление: помогает снизить уровень стресса, улучшить сон и восстановить силы.", "s-56-11"),
        ]},
    ],
    "massazh-lica": [
        {"name": "Классический массаж лица", "v": [
            _v("30 мин", "2 000 ₽", "Расслабляющий массаж лица — мягкая мануальная техника, направленная на снятие напряжения, улучшение микроциркуляции и восстановление свежего вида кожи.\nВо время процедуры вы избавляетесь от напряжения, и лицо выглядит более отдохнувшим, свежим и ухоженным.\nИдеально для восстановления после стресса, снятия усталости и приятного расслабления.", "s-37-1"),
        ]},
        {"name": "Скульптурный массаж лица", "v": [
            _v("50 мин", "3 500 ₽", "Скульптурный массаж лица — интенсивная глубокая техника, направленная на улучшение тонуса кожи, уменьшение отёчности и моделирование овала лица (включая проработку шеи и воротниковой зоны).\nУже после первой процедуры лицо выглядит более свежим, контур — чётким, а кожа — подтянутой.\n" + _FACE_COURSE, "s-37-2"),
        ]},
        {"name": "Французский скульптурный массаж лица", "v": [
            _v("50 мин", "3 500 ₽", "Французский скульптурный массаж лица — интенсивная мягкая техника, направленная на улучшение тонуса кожи, уменьшение отёчности и моделирование овала лица.\nРабота всегда начинается с шейно-воротниковой зоны, зоны декольте и лёгких поглаживаний, чтобы подготовить сосуды и лимфоузлы.\nУже после первой процедуры лицо выглядит более свежим, контур — чётким, а кожа — подтянутой.\n" + _FACE_COURSE, "s-37-3"),
        ]},
        {"name": "Омолаживающий массаж лица", "v": [
            _v("50 мин", "3 500 ₽", "Омолаживающий массаж лица — интенсивная комплексная мануальная техника, направленная на улучшение кровообращения и лимфотока. Снимает мышечные зажимы, устраняет мелкие морщины, уменьшает отёки и помогает подтянуть контуры лица (включая проработку шеи и воротниковой зоны).\nУже после первой процедуры лицо выглядит свежим, кожа — подтянутой, а взгляд — открытым.\n" + _FACE_COURSE, "s-37-4"),
        ]},
        {"name": "Миофасциальный массаж лица", "v": [
            _v("50 мин", "3 500 ₽", "Миофасциальный массаж лица — ручная техника глубокой проработки мышц и соединительнотканных оболочек (фасций) лица.\nСнимает глубокие мышечные зажимы и спазмы, уменьшает чувство тяжести, способствует расслаблению челюстно-лицевых мышц, уменьшает отёчность и помогает сделать контур лица более чётким.\nУже после первой процедуры лицо выглядит свежим, кожа — подтянутой, а взгляд — открытым.\nДля стойкого эффекта потребуется курс из 5–10 процедур, с периодичностью раз в неделю.", "s-37-5"),
        ]},
    ],
    "spa-procedury": [
        {"name": "Ароматерапия", "v": [_v("", "100 ₽", "Процедура с использованием эфирных масел для расслабления, снятия стресса и улучшения настроения. Способствует гармонизации состояния, повышает общий тонус и придаёт энергию. Идеально дополняет массаж и СПА-уход.", "s-59-1")]},
        {"name": "Аромамасло к сеансу", "v": [_v("", "100 ₽", "Натуральное средство, обогащённое эфирными маслами, для глубокого расслабления и ухода за кожей. Улучшает настроение, увлажняет и питает кожу, оставляя приятный аромат. Идеально дополняет процедуры массажа и обёртывания.", "s-59-2")]},
        {"name": "Крем", "v": [_v("", "200 ₽", "Массаж с использованием специального крема для глубокого увлажнения и питания кожи. Делает её более мягкой, гладкой и нежной, усиливает приятные ощущения во время массажа. Идеально для расслабления и полноценного СПА-ухода.", "s-59-3")]},
        {"name": "Маска на лицо", "v": [_v("", "200 ₽", "Тканевая маска интенсивно увлажняет, освежает и придаёт лицу сияющий, отдохнувший вид. Кожа становится мягкой, гладкой и нежной на ощупь. Идеальное завершение массажа, чтобы вы вышли из СПА ещё более красивой и сияющей.", "s-59-4")]},
        {"name": "Скрабирование на выбор", "v": [_v("", "1 500 ₽", "Скрабирование мягко удаляет ороговевшие клетки, делая кожу гладкой, нежной и шелковистой. Идеальное дополнение к массажу для красивой и ухоженной кожи.", "s-59-5")]},
        {"name": "Обёртывание на выбор", "v": [_v("", "1 500 ₽", "Обёртывание интенсивно питает и увлажняет кожу, делая её более гладкой, мягкой и упругой. Идеальное дополнение к массажу для полноценного ухода за телом.", "s-59-6")]},
        {"name": "Парафиновое обёртывание рук", "v": [_v("", "350 ₽", "Процедура с использованием тёплого парафина для глубокого увлажнения и питания кожи рук. Помогает смягчить сухость, делает кожу более гладкой, нежной и ухоженной. Дарит приятное тепло и ощущение комфорта. Идеальное дополнение к массажу и СПА-уходу.", "s-59-7")]},
        {"name": "Парафиновое обёртывание ног", "v": [_v("", "350 ₽", "Процедура с использованием тёплого парафина для интенсивного увлажнения и смягчения кожи стоп. Помогает уменьшить сухость, делает кожу более гладкой и нежной, дарит ощущение тепла и комфорта. Идеальное дополнение к массажу и СПА-уходу.", "s-59-8")]},
        {"name": "Фитобочка", "v": [_v("15 мин", "900 ₽", "Фитобочка — это прогревание тела в натуральной кедровой бочке с помощью пара. Помогает раскрыть поры, усиливает потоотделение и подготавливает кожу к дальнейшим СПА-процедурам. Отличное дополнение к массажу, скрабированию и обёртыванию для полноценного ухода за телом.", "s-59-9")]},
    ],
}



# «Спа для себя» (Word 06.12, 10:21)
def _prog(*items):
    return "В программу входит:\n" + "\n".join("— " + x for x in items)


CLIENT_SERVICES["spa-dlya-sebya"] = [
    {"name": "Поток спокойствия", "v": [_v("90 мин", "4 200 ₽", _prog(
        "распаривание в кедровой бочке", "60 минут массажа (классический или релакс)", "аромамасло", "чайный ритуал"), "s-92-1")]},
    {"name": "Дыхание тишины", "v": [_v("120 мин", "6 000 ₽", _prog(
        "распаривание в кедровой бочке", "60 минут массажа (классический)", "30 минут массажа стоп", "ароматерапия", "чайный ритуал"), "s-92-2")]},
    {"name": "Перезагрузка", "v": [_v("90 мин", "5 200 ₽", _prog(
        "60 минут массажа всего тела (классический или релакс)", "30 минут массажа лица (классический)", "чайный ритуал"), "s-92-3")]},
    {"name": "Шёлковый прилив", "v": [_v("120 мин", "5 600 ₽", _prog(
        "распаривание в кедровой бочке", "60 минут массажа всего тела (классический)", "скрабирование", "ароматерапия", "чайный ритуал"), "s-92-4")]},
    {"name": "Время для мужчин", "v": [_v("120 мин", "6 000 ₽", _prog(
        "распаривание в кедровой бочке", "60 минут массажа всего тела (классический)", "скрабирование",
        "парафиновое обёртывание ног", "чайный ритуал"), "s-men-1")]},
    {"name": "Мужской формат", "v": [_v("130 мин", "6 200 ₽", _prog(
        "распаривание в кедровой бочке", "90 минут массажа (спортивный)", "ароматерапия", "чайный ритуал"), "s-men-2")]},
    {"name": "Экспресс-восстановление", "v": [_v("150 мин", "7 000 ₽", _prog(
        "распаривание в кедровой бочке", "60 минут массажа всего тела (классический)", "скрабирование",
        "парафиновое обёртывание рук", "парафиновое обёртывание ног", "ароматерапия", "чайный ритуал"), "s-92-5")]},
    {"name": "Сияние", "v": [_v("120 мин", "7 000 ₽", _prog(
        "распаривание в кедровой бочке", "60 минут массажа всего тела (классический)", "скрабирование", "обёртывание тела", "чайный ритуал"), "s-92-2")]},
    {"name": "Нежность", "v": [_v("120 мин", "8 400 ₽", _prog(
        "60 минут массажа всего тела (классический)", "30 минут массажа лица (классический)", "обёртывание тела",
        "маска на лицо", "парафиновое обёртывание рук", "парафиновое обёртывание ног", "ароматерапия", "чайный ритуал"), "s-92-6")]},
    {"name": "Полное преображение", "v": [_v("170 мин", "9 600 ₽", _prog(
        "распаривание в кедровой бочке", "60 минут массажа всего тела (классический)", "скрабирование", "обёртывание тела",
        "парафиновое обёртывание рук", "парафиновое обёртывание ног", "30 минут массажа лица (классический)",
        "маска на лицо (тканевая)", "ароматерапия", "чайный ритуал"), "s-92-4")]},
]


# «Спа для двоих» (Word 07.12, 11:35)
def _duo(*items, both=True):
    return ("Одна программа для двоих\n" if both else "") + _prog(*items)


def _duo2(her, him):
    return ("В программу входит:\nДля неё:\n" + "\n".join("— " + x for x in her)
            + "\nДля него:\n" + "\n".join("— " + x for x in him))


CLIENT_SERVICES["spa-dlya-dvoih"] = [
    {"name": "Парный массаж 60 мин", "v": [_v("80 мин", "7 000 ₽", _prog(
        "60 минут массажа всего тела (классический или релакс)", "чайный ритуал"), "s-duo-1")]},
    {"name": "Парный массаж 90 мин", "v": [_v("110 мин", "10 000 ₽", _prog(
        "90 минут массажа всего тела (классический или релакс)", "чайный ритуал"), "s-duo-1")]},
    {"name": "Общий ритм", "v": [_v("150 мин", "14 200 ₽", _duo(
        "60 минут массажа всего тела (классический или релакс)", "30 минут массажа лица (классический)",
        "30 минут массажа стоп", "чайный ритуал"), "s-duo-2")]},
    {"name": "Лёгкость бытия", "v": [_v("170 мин", "14 000 ₽", _duo(
        "распаривание в кедровой бочке", "скрабирование", "60 минут массажа всего тела (классический)",
        "парафиновое обёртывание рук", "парафиновое обёртывание ног", "ароматерапия", "чайный ритуал"), "s-duo-2")]},
    {"name": "Мужской экспресс", "v": [_v("120 мин", "12 000 ₽", _duo(
        "распаривание в кедровой бочке", "60 минут массажа всего тела (классический)", "скрабирование",
        "парафиновое обёртывание ног", "чайный ритуал"), "s-men-3")]},
    {"name": "Свежий старт", "v": [_v("160 мин", "15 500 ₽", _duo(
        "распаривание в кедровой бочке", "скрабирование", "60 минут массажа всего тела (классический или релакс)",
        "обёртывание тела", "парафиновое обёртывание рук", "парафиновое обёртывание ног", "чайный ритуал"), "s-duo-2")]},
    {"name": "Девичник", "v": [_v("160 мин", "14 000 ₽", _duo(
        "распаривание в кедровой бочке", "60 минут массажа всего тела (классический)",
        "парафиновое обёртывание рук", "парафиновое обёртывание ног", "30 минут массажа лица (классический)",
        "маска (тканевая)", "ароматерапия", "чайный ритуал"), "s-duo-3")]},
    {"name": "Хороший день", "v": [_v("150 мин", "11 500 ₽", _duo2(
        ["распаривание в кедровой бочке", "скрабирование", "60 минут массажа всего тела (классический)", "ароматерапия", "чайный ритуал"],
        ["распаривание в кедровой бочке", "90 минут массажа всего тела (классический)", "ароматерапия", "чайный ритуал"]), "s-duo-5")]},
    {"name": "Время вместе", "v": [_v("150 мин", "12 500 ₽", _duo2(
        ["распаривание в кедровой бочке", "60 минут массажа всего тела (классический)", "30 минут массажа лица (классический)", "ароматерапия", "чайный ритуал"],
        ["распаривание в кедровой бочке", "60 минут массажа всего тела (классический)", "30 минут массажа стоп", "ароматерапия", "чайный ритуал"]), "s-duo-5")]},
]


SERVICE_TABS = [
    ("massazh", "Массаж", "c-back", ["body"]),
    ("massazh-lica", "Массаж лица", "c-face", ["face", "combo"]),
    ("spa-dlya-sebya", "Спа — для себя", "c-self", ["spa"]),
    ("spa-dlya-dvoih", "Спа — для двоих", "c-duo", ["duo"]),
    ("spa-procedury", "Спа — процедуры", "c-proc", ["wrap", "extra"]),
]


def services_of(gids):
    """Строки прейскуранта → услуги с вариантами (одна услуга = одно название, разные длительности)."""
    groups = {gid: rows for gid, _, _, rows in GROUPS}
    out = []
    for gid in gids:
        for name, desc, dur, price in groups[gid]:
            if out and out[-1]["name"] == name:
                out[-1]["v"].append({"d": dur, "p": price, "t": desc})
            else:
                out.append({"name": name, "v": [{"d": dur, "p": price, "t": desc}]})
    return out


def svc_img(v, pic, alt):
    if v.get("img"):
        return f'<img src="{v["img"]}" alt="{escape(alt)}" loading="lazy" decoding="async">'
    return img(pic, alt, "(min-width: 1024px) 30vw, 100vw")


def service_card(svc, pic, idx):
    v0 = svc["v"][0]
    multi = len(svc["v"]) > 1
    data = escape(json.dumps(svc["v"], ensure_ascii=False))
    durs = ""
    if multi:
        durs = '<div class="svc-durs" role="group" aria-label="Длительность">' + "".join(
            f'<button type="button" class="svc-dur{" is-on" if i == 0 else ""}" data-i="{i}" aria-pressed="{"true" if i == 0 else "false"}">{escape(v["d"])}</button>'
            for i, v in enumerate(svc["v"])) + "</div>"
    dur_line = f'<p class="svc-len">Длительность процедуры: <span class="svc-len-v">{escape(v0["d"])}</span></p>' if v0["d"] else '<p class="svc-len" hidden>Длительность процедуры: <span class="svc-len-v"></span></p>'
    title_dur = ""  # 07.12: время в названии сеанса убрано (оно есть на кнопках)
    return f'''<article class="svc" data-v="{data}">
  <div class="svc-ph">{svc_img(v0, pic, svc["name"])}</div>
  <div class="svc-main">
    {durs}
    <h3 class="svc-t">{escape(svc["name"])}{title_dur}</h3>
    <p class="svc-d"{"" if v0["t"] else " hidden"}>{escape(v0["t"])}</p>
    {dur_line}
    <p class="svc-p">{escape(v0["p"])}</p>
    <div class="svc-btns">
      <a class="btn svc-book" href="{YC}" {EXT}>Записаться</a>
      <a class="btn svc-gift" href="{YC_CERT}" {EXT}>Подарить</a>
    </div>
  </div>
</article>'''


def build_programs():
    tabs = "".join(
        f'<button type="button" class="tab{" is-on" if i == 0 else ""}" role="tab" id="t-{tid}" aria-controls="p-{tid}" aria-selected="{"true" if i == 0 else "false"}" data-tab="{tid}">{title}</button>'
        for i, (tid, title, _, _) in enumerate(SERVICE_TABS))
    panels = []
    for i, (tid, title, pic, gids) in enumerate(SERVICE_TABS):
        items = CLIENT_SERVICES.get(tid) or services_of(gids)

        cards = "".join(service_card(s, pic, k) for k, s in enumerate(items))
        panels.append(f'<div class="tabpanel" role="tabpanel" id="p-{tid}" aria-labelledby="t-{tid}"{"" if i == 0 else " hidden"}>{cards}</div>')
    body = phead("Массаж и СПА", "Услуги") + f'''
<section class="sec services" style="padding-top:0" aria-label="Услуги и цены">
  <div class="wrap">
    <div class="tabs" role="tablist" aria-label="Разделы услуг">{tabs}</div>
    {"".join(panels)}
  </div>
</section>'''
    page("programmy.html", "Услуги и цены — спа-студия Refresh space, Перово",
         "Массаж, массаж лица, спа-программы для себя и для двоих, спа-процедуры у м. Перово: длительность и цены. Онлайн-запись.",
         body)


CERT_TEXT = ("Подарочный сертификат в СПА — это прекрасный и полезный подарок на все случаи жизни. "
             "Сертификат можно подарить любимым, подругам, родственникам и коллегам.")


def build_certs():
    formats = [
        ("k-self", "Свеча в тёплом свете", "СПА для себя",
         "Программы «Сияние», «Нежность», «Полное преображение», «Экспресс-восстановление»", "от 7 000 ₽", None),
        ("k-nominal", "Кабинет студии с двумя кушетками", "Номинал",
         "На сумму — гость сам выберет массаж или программу", "3 000 — 15 000 ₽", None),
        ("k-duo", "Свеча, камни и полотенца", "СПА для двоих",
         "Парный массаж и программы для двоих", "от 7 000 ₽", None),
    ]
    cols = "".join(f'''<article class="format">
  <h2 class="format-t">{t}</h2>
  <div class="ph r45 fold">{img(n, alt, "(min-width: 700px) 33vw, 100vw", pos=pos)}</div>
  <a class="btn btn-pine format-btn" href="{YC_CERT}" {EXT}>Выбрать сертификат</a>
</article>''' for n, alt, t, d, p, pos in formats)
    terms = [
        "подарочный сертификат в СПА-студию действителен в течение 6 (шести) месяцев с даты покупки;",
        "подарочный сертификат не подлежит возврату и обмену на денежные средства;",
        "при реализации подарочного сертификата общей стоимостью ниже его номинала разница в денежном эквиваленте не компенсируется;",
        "при выборе услуги на сумму, большую номинала, владелец сертификата должен доплатить разницу;",
        "бронирование времени для прохождения процедур по подарочному сертификату происходит по предварительной записи, по контактному телефону студии;",
        "действие сертификата не распространяется на услуги по акциям и скидкам.",
    ]
    order_form = lead_form("order", "Заявка на бумажный сертификат", "Перезвоним, поможем выбрать формат и номинал.",
                           cert_box=False, purpose="Хочу заказать бумажный подарочный СПА-сертификат.")
    body = phead("Удобные форматы", "Подарочные сертификаты в&nbsp;СПА", CERT_TEXT) + f'''
<section class="sec" style="padding-top:0" aria-label="Форматы сертификатов">
  <div class="wrap">
    <div class="formats">{cols}</div>
  </div>
</section>
<section class="sec" style="padding-top:0" aria-labelledby="paper-h">
  <div class="wrap">
    <div class="paper fold">
      <div>
        <p class="it">На память</p>
        <h2 class="h2" id="paper-h">Бумажный сертификат</h2>
      </div>
      <div>
        <p class="txt">Заказать бумажный подарочный СПА-сертификат можно, позвонив по телефону студии или оставив заявку.</p>
        <div class="actions">
          <a class="btn btn-pine" href="kontakty.html#form" data-open="order-dlg">Оставить заявку</a>
          <a class="btn btn-line num" href="{TEL}">{PHONE}</a>
        </div>
      </div>
    </div>
  </div>
</section>
<section class="sec on-dark" aria-labelledby="terms-h">
  <div class="wrap">
    <h2 class="h2" id="terms-h">Условия действия <span class="nowrap">подарочного</span> сертификата</h2>
    <ul class="terms">{"".join(f"<li>{t}</li>" for t in terms)}</ul>
  </div>
</section>
<dialog class="dlg" id="order-dlg" aria-label="Заявка на бумажный сертификат">
  <button class="dlg-x" type="button" aria-label="Закрыть">✕</button>
  {order_form}
</dialog>'''
    page("sertifikaty.html", "Подарочный сертификат на массаж и СПА — Refresh space, Перово",
         "Подарочные сертификаты в СПА у м. Перово: СПА для себя, для двоих и на сумму от 3 000 ₽. Электронный и бумажный сертификат.",
         body)




def redirect_page(file, target, title):
    html = f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{target}">
<title>{escape(title)} — Refresh space</title></head>
<body><p><a href="{target}">{escape(title)}</a></p>
<script>location.replace("{target}")</script></body></html>
'''
    (ROOT / file).write_text(html, encoding="utf8", newline="\n")


# мастера студии (Word 06.12): имя, фото, опыт, специализация, пункты
MASTERS = [
    ("Михаил", "m-mikhail-2", "Опыт работы — 4 года", "Мастер массажа тела и лица", [
        "Обладает комплексным подходом к работе с телом.",
        "Владеет ручными и функциональными техниками.",
        "Уделяя особое внимание проблемным зонам, помогает справиться со скованностью, мышечными зажимами и дискомфортом в спине, шее и плечах.",
    ]),
    ("Ольга", "m-olga", "Опыт работы — 8 лет", "Мастер массажа тела и лица", [
        "Владеет всеми основными видами массажа, включая медицинский.",
        "Снимает мышечное напряжение и дискомфорт в спине, шее и плечах.",
        "Помогает улучшить состояние кожи и вернуть телу ощущение лёгкости.",
    ]),
]


def build_about():
    redirect_page("o-nas.html", "o-studii.html", "О студии")


PANO_URL = ("https://yandex.ru/map-widget/v1/?l=stv%2Csta&amp;ll=37.776924%2C55.759248"
            "&amp;panorama%5Bdirection%5D=194.384883%2C-8&amp;panorama%5Bfull%5D=true"
            "&amp;panorama%5Bpoint%5D=37.777120%2C55.759205&amp;panorama%5Bspan%5D=130%2C100&amp;z=18.84")


def build_gallery():
    redirect_page("galereya.html", "o-studii.html", "О студии")
    masters = "".join(f'''<article class="master">
  <div class="master-ph"><img src="img/{pic}.webp" alt="{escape(name)}, мастер Refresh space" loading="lazy" decoding="async"></div>
  <div class="master-body">
    <h3 class="master-n">{name}</h3>
    <p class="master-role">{role}</p>
    <p class="master-exp">{exp}</p>
    <ul class="master-list">{"".join(f"<li>{escape(x)}</li>" for x in points)}</ul>
  </div>
</article>''' for name, pic, exp, role, points in MASTERS)
    items = [
        ("r-room", "Кабинет: две кушетки и фитобочка", "w6"),
        ("r-barrel", "Фитобочка", "w6"),
        ("r-room2", "Кабинет", "w4"),
        ("r-room3", "Кушетки для парных сеансов", "w4"),
        ("r-room4", "Кабинет", "w4"),
    ]
    figs = []
    for n, alt, w in items:
        figs.append(f'''<figure class="{w}"><button type="button" data-full="img/{n}-1200.webp" aria-label="Открыть фото: {escape(alt)}">
  {ph(n, alt, "r45", "(min-width: 700px) 50vw, 100vw")}</button><figcaption class="cap">{alt}</figcaption></figure>''')
    body = phead("Refresh space", "О студии") + f'''
<section class="sec masters-sec" style="padding-top:0" aria-labelledby="masters-h">
  <div class="wrap">
    <h2 class="h2" id="masters-h">Специалисты студии</h2>
    <p class="masters-lead">Каждый из наших сотрудников — настоящий мастер своего дела!</p>
    <div class="masters">{masters}</div>
  </div>
</section>
<section class="sec" style="padding-top:0" aria-labelledby="cab-h">
  <div class="wrap">
    <h2 class="h2" id="cab-h" style="margin-bottom:clamp(24px,3vw,40px)">Кабинет</h2>
    <figure class="pano">
      <iframe src="{PANO_URL}" title="Панорама 360° кабинета Refresh space" loading="lazy" allowfullscreen></iframe>
      <figcaption class="cap">Панорама 360° — потяните, чтобы осмотреться</figcaption>
    </figure>
    <div class="gal">{"".join(figs)}</div>
  </div>
</section>
<dialog class="lb" id="lb" aria-label="Просмотр фото">
  <img alt="">
  <button class="lb-x" type="button" aria-label="Закрыть">✕</button>
  <button class="lb-nav lb-prev" type="button" aria-label="Предыдущее фото">‹</button>
  <button class="lb-nav lb-next" type="button" aria-label="Следующее фото">›</button>
</dialog>'''
    page("o-studii.html", "О студии — мастера и кабинет спа-студии Refresh space, Перово",
         "Мастера спа-студии Refresh space у м. Перово: Михаил и Ольга, массаж тела и лица. Фото кабинета.", body)


# Абонементы (Word 07.12, 19:57): макет как в «Услугах», без вкладок; кнопки — количество визитов
SUBS_TEXT = ("Это не просто выгодное предложение, это забота о себе в долгосрочной перспективе. "
             "Курс из нескольких процедур позволяет не только достичь выраженного результата, но и закрепить его. "
             "Ваша спина скажет спасибо, мышцы расслабятся, а кожа станет упругой и эластичной. "
             "И всё это по выгодной цене и в удобное для вас время.")


def _ab(n, price, months):
    word = "визита" if n in (2, 3, 4) else "визитов"
    mword = "месяц" if months == 1 else ("месяца" if months in (2, 3, 4) else "месяцев")
    return {"d": f"{n} {word}", "p": price, "len": f"{months} {mword} с даты приобретения"}


# 07.12, 20:25: кнопки — длительность сеанса, внутри — пакеты визитов
SUBS = [
    ("Массаж лица", "s-ab-1", [
        ("50 мин", "На выбор: скульптурный, омолаживающий, миофасциальный, французский скульптурный.", "s-ab-1",
         [_ab(5, "15 500 ₽", 2), _ab(10, "29 000 ₽", 3)]),
    ]),
    ("Классический массаж", "s-ab-2", [
        ("30 мин", "Массаж шейно-воротниковой зоны / массаж спины.", "s-ab-2",
         [_ab(4, "7 200 ₽", 2), _ab(8, "13 600 ₽", 3), _ab(12, "19 200 ₽", 4)]),
        ("45 мин", "Массаж спины и воротниковой зоны / массаж задней поверхности тела.", "s-ab-3",
         [_ab(4, "10 000 ₽", 2), _ab(8, "19 000 ₽", 3), _ab(12, "26 900 ₽", 4)]),
        ("60 мин", "Массаж всего тела (спина, шея, руки, живот, ноги и стопы).", "s-ab-3",
         [_ab(4, "12 800 ₽", 2), _ab(8, "24 000 ₽", 4), _ab(12, "33 600 ₽", 6)]),
        ("90 мин", "Массаж всего тела (голова, шея, спина, руки, живот, ноги и стопы).", "s-ab-3",
         [_ab(4, "18 000 ₽", 2), _ab(8, "35 200 ₽", 4), _ab(12, "50 400 ₽", 6)]),
    ]),
    ("Антицеллюлитный массаж", "s-ab-4", [
        ("45 мин", "Бёдра, ягодицы.", "s-ab-4",
         [_ab(4, "10 800 ₽", 2), _ab(8, "20 400 ₽", 3), _ab(12, "28 800 ₽", 4)]),
        ("60 мин", "Бёдра, ягодицы, живот и бока.", "s-ab-5",
         [_ab(4, "12 800 ₽", 2), _ab(8, "24 000 ₽", 3), _ab(12, "33 600 ₽", 4)]),
        ("90 мин", "Общий массаж тела.", "s-ab-5",
         [_ab(4, "18 400 ₽", 2), _ab(8, "35 200 ₽", 3), _ab(12, "50 400 ₽", 4)]),
    ]),
    ("Спортивный массаж", "s-ab-6", [
        ("60 мин", "Восстановительный (спина и ноги).", "s-ab-6",
         [_ab(4, "14 400 ₽", 2), _ab(8, "27 200 ₽", 4), _ab(12, "38 400 ₽", 6)]),
        ("90 мин", "Восстановительный общий.", "s-ab-6",
         [_ab(4, "19 800 ₽", 2), _ab(8, "39 200 ₽", 4), _ab(12, "56 400 ₽", 6)]),
    ]),
]
SUBS_NOTES = [
    "Абонемент не привязывается к конкретному покупателю, что позволяет пользоваться абонементом не только вам, "
    "но и мужу/жене/ребёнку/подруге и т.д.",
    "При возврате и истечении срока действия абонемента стоимость использованных посещений пересчитывается "
    "по розничным тарифам без скидки и вычитается из суммы, уплаченной за абонемент.",
]


def ab_rows(rows):
    return "".join(
        f'<li><button type="button" class="ab-row{" is-on" if i == 0 else ""}" data-i="{i}" aria-pressed="{"true" if i == 0 else "false"}">'
        f'<span class="ab-n">{escape(r["d"])}<small>срок действия — {escape(r["len"])}</small></span>'
        f'<span class="ab-p">{escape(r["p"])}</span></button></li>'
        for i, r in enumerate(rows))


def sub_card(name, pic, durs):
    vs = [{"d": d, "t": t, "img": f"img/{im}.webp", "rows": rows} for d, t, im, rows in durs]
    data = escape(json.dumps(vs, ensure_ascii=False))
    v0 = vs[0]
    btns = '<div class="svc-durs" role="group" aria-label="Длительность сеанса">' + "".join(
        f'<button type="button" class="svc-dur{" is-on" if i == 0 else ""}" data-i="{i}" aria-pressed="{"true" if i == 0 else "false"}">{escape(v["d"])}</button>'
        for i, v in enumerate(vs)) + "</div>"
    return f'''<article class="svc svc--ab" data-v="{data}" data-name="{escape(name)}">
  <div class="svc-ph"><img src="{v0["img"]}" alt="{escape(name)}" loading="lazy" decoding="async"></div>
  <div class="svc-main">
    {btns}
    <h3 class="svc-t">{escape(name)}</h3>
    <p class="svc-d">{escape(v0["t"])}</p>
    <ul class="ab-rows" aria-label="Количество визитов">{ab_rows(v0["rows"])}</ul>
    <div class="svc-btns">
      <a class="btn svc-book svc-buy" href="kontakty.html" data-open="buy-dlg">Купить</a>
      <a class="btn svc-gift" href="{YC_SUBS}" {EXT}>Подарить</a>
    </div>
  </div>
</article>'''


def build_subs():
    cards = "".join(sub_card(*x) for x in SUBS)
    notes = "".join(f"<li>{escape(t)}</li>" for t in SUBS_NOTES)
    body = phead("Забота о себе на регулярной основе", "Абонементы", SUBS_TEXT) + f'''
<section class="sec services subs-list" style="padding-top:0" aria-label="Абонементы и цены">
  <div class="wrap">
    <div class="tabpanel">{cards}</div>
    <ul class="subs-notes">{notes}</ul>
  </div>
</section>
<dialog class="dlg" id="buy-dlg" aria-label="Купить абонемент">
  <button class="dlg-x" type="button" aria-label="Закрыть">✕</button>
  <div class="form-box buy-box">
    <h2 class="h3">Купить абонемент</h2>
    <p class="buy-what"></p>
    <p class="buy-lead">Напишите нам в удобный мессенджер — ответим и оформим абонемент.</p>
    <ul class="buy-links">
      <li><a class="buy-wa" href="{WA}" {EXT}>{SVG["wa"]}<span>WhatsApp</span></a></li>
      <li><a href="{TG}" {EXT}>{SVG["tg"]}<span>Telegram</span></a></li>
      <li><a href="{MAX}" {EXT}>{SVG["max"]}<span>Max</span></a></li>
    </ul>
  </div>
</dialog>'''
    page("abonementy.html", "Абонементы на массаж — Refresh space, Перово",
         "Абонементы на массаж лица, классический, антицеллюлитный и спортивный массаж у м. Перово: 4, 8 и 12 визитов.", body)


def build_contacts():
    def row(icon, label, value):
        lab = f'<span class="clabel">{label}</span>' if label else ""
        cls = "crow" if label else "crow crow--name"
        return (f'<li class="{cls}"><span class="cico">{SVG[icon]}</span>'
                f'<div>{lab}<span class="cval">{value}</span></div></li>')
    rows = "".join([
        row("pin", "Адрес", f'<a href="{MAP_URL}" {EXT}>г. Москва, 2-я Владимирская ул., д.&nbsp;12, корп.&nbsp;2</a><span class="muted"> · м. Перово</span>'),
        row("clock", "Режим работы", "Ежедневно с 09:00 до 23:00"),
        row("phone", "Телефон", f'<a class="num" href="{TEL}">{PHONE}</a>'),
        row("wa", "", f'<a href="{WA}" {EXT}>WhatsApp</a>'),
        row("tg", "", f'<a href="{TG}" {EXT}>Telegram</a>'),
        row("max", "", f'<a href="{MAX}" {EXT}>Max</a>'),
        row("mail", "Почта", f'<a href="mailto:{EMAIL}">{EMAIL}</a>'),
    ])
    body = phead("Удобным способом или оставьте заявку", "Контакты студии") + f'''
<section class="sec" style="padding-top:0" aria-label="Контакты и заявка">
  <div class="wrap contact-grid">
    <div class="cpanel">
      <p class="clabel">Социальные сети</p>
      <ul class="csoc">
        <li><a href="{VK}" {EXT} aria-label="ВКонтакте" title="ВКонтакте">{SVG["vk"]}</a></li>
        <li><a href="{TG_CHANNEL}" {EXT} aria-label="Telegram-канал" title="Telegram-канал">{SVG["tg"]}</a></li>
      </ul>
      <ul class="clist">{rows}</ul>
    </div>
    {lead_form("form", "Оставить заявку", "Перезвоним и подберём удобное время.", cls="fold")}
  </div>
</section>
<section class="sec-tight on-dark" aria-labelledby="pay-h">
  <div class="wrap">
    <h2 class="h3" id="pay-h" style="margin-bottom:28px">Способ оплаты</h2>
    <ul class="pay">
      <li><b>Наличными</b>в студии</li>
      <li><b>Переводом</b>по номеру телефона</li>
      <li><b>СБП</b>через систему быстрых платежей по QR-коду</li>
      <li><b>Т-Банк</b><span class="tb">{SVG["tbank"]}перевод и СБП</span></li>
    </ul>
  </div>
</section>
<section class="sec" aria-labelledby="map-h">
  <div class="wrap">
    <div class="sec-head" style="margin-bottom:0"><h2 class="h2" id="map-h">Как нас найти</h2>
      <div class="actions"><a class="btn btn-pine" href="{MAP_ROUTE}" {EXT}>Построить маршрут</a></div></div>
    <div class="map">
      <iframe src="{MAP_EMBED}" title="Refresh space на Яндекс Картах" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      <button class="map-shield" type="button" aria-label="Включить управление картой"><span>Нажмите, чтобы двигать карту</span></button>
    </div>
  </div>
</section>'''
    page("kontakty.html", "Контакты — массаж у метро Перово, Refresh space",
         f"Refresh space: {ADDR_FULL}, м. Перово. Телефон и WhatsApp {PHONE}. Ежедневно 09:00–23:00. Оплата наличными, переводом, СБП.",
         body, schema=True)


def build_policy():
    body = phead("Документы", "Политика конфиден&shy;циальности") + f'''
<section class="sec" style="padding-top:0"><div class="wrap prose">
  <p>Настоящая политика описывает, как спа-студия Refresh space ({ADDR_FULL}; e-mail {EMAIL}) обрабатывает персональные данные посетителей сайта.</p>
  <h2>Какие данные мы получаем</h2>
  <p>Имя и номер телефона, которые вы сами указываете в форме заявки или сообщаете при звонке и переписке в мессенджерах.</p>
  <h2>Зачем</h2>
  <ul><li>чтобы связаться с вами и записать на услугу;</li><li>чтобы оформить подарочный сертификат;</li><li>чтобы ответить на ваш вопрос.</li></ul>
  <h2>Как обрабатываются данные</h2>
  <p>Форма на сайте не хранит данные на сервере: при отправке открывается WhatsApp с готовым сообщением, и вы сами решаете, отправлять ли его. Онлайн-запись проходит в сервисе YCLIENTS по его правилам.</p>
  <p>Мы не передаём ваши данные третьим лицам, кроме случаев, предусмотренных законодательством Российской Федерации.</p>
  <h2>Сроки хранения</h2>
  <p>Данные хранятся столько, сколько нужно для записи и обслуживания, а затем удаляются. Вы можете попросить удалить их раньше.</p>
  <h2>Файлы cookie</h2>
  <p>Cookie — небольшие файлы, которые браузер сохраняет на вашем устройстве. Мы используем их, чтобы сайт работал корректно (например, чтобы запомнить, что вы закрыли уведомление о cookie), и для обезличенной статистики посещений с помощью сервиса Яндекс Метрика: какие страницы смотрят, с каких устройств, сколько времени проводят на сайте. По этим данным нельзя установить вашу личность.</p>
  <p>Продолжая пользоваться сайтом, вы соглашаетесь с использованием cookie. Вы можете отключить или удалить cookie в настройках браузера — сайт продолжит работать.</p>
  <h2>Ваши права</h2>
  <p>Вы можете в любой момент отозвать согласие на обработку персональных данных и попросить удалить их, написав на {EMAIL} или позвонив по телефону {PHONE}.</p>
  <h2>Изменения политики</h2>
  <p>Мы можем обновлять эту политику. Актуальная версия всегда находится на этой странице.</p>
  <p class="muted small" style="margin-top:32px">Редакция от 30 ноября 2026 года.</p>
</div></section>'''
    page("politika.html", "Политика конфиденциальности — Refresh space",
         "Политика обработки персональных данных спа-студии Refresh space.", body)


def build_404():
    body = phead("Страница не найдена", "Такой страницы нет") + f'''
<section class="sec" style="padding-top:0"><div class="wrap actions">
  <a class="btn btn-pine" href="index.html">На главную</a>
  <a class="btn btn-line" href="{YC}" {EXT}>Онлайн-запись</a>
</div></section>'''
    page("404.html", "Страница не найдена — Refresh space", "Страница не найдена.", body)


if __name__ == "__main__":
    build_home(); build_categories(); build_programs(); build_certs(); build_about(); build_gallery(); build_subs(); build_contacts(); build_policy(); build_404()
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf8", newline="\n")
    pages = ["", "programmy.html", "sertifikaty.html", "abonementy.html", "o-studii.html", "kontakty.html", "politika.html"]
    sm = "".join(f"  <url><loc>{SITE_URL}{u}</loc><priority>{'1.0' if not u else '0.8'}</priority></url>\n" for u in pages)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + sm + "</urlset>\n", encoding="utf8", newline="\n")
    (ROOT / "CNAME").write_text("rsspa.ru\n", encoding="utf8", newline="\n")
    (ROOT / ".nojekyll").write_text("", encoding="utf8")
    print("ok")
