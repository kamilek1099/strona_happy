#!/usr/bin/env python3
"""Składa strony we wszystkich językach z tool/site_texts.py.

    python3 tool/build_site.py

Nadpisuje web/index.html, web/<język>/…, podstrony „O aplikacji” i sitemap.xml.
Wygląd jest w web/site.css, skrypty w web/site.js. Nie edytować tych HTML-i ręcznie.
"""
import datetime
import html
import json
import re
from pathlib import Path

from site_texts import TEXTS

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
SITE = "https://behappyeveryday365.com"
APPLE = "https://apps.apple.com/app/id6787756499"
PLAY = "https://play.google.com/store/apps/details?id=com.kamilmisztal.behappyeveryday"
e = html.escape

APPLE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.8-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M13 3.5c.73-.83 1.94-1.46 2.94-1.5.13 1.17-.34 2.35-1.04 3.19-.69.85-1.83 1.51-2.95 1.42-.15-1.15.41-2.35 1.05-3.11z"/></svg>'
PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#EA4335" d="M3.18 1.34C2.95 1.57 2.83 1.92 2.83 2.38v19.24c0 .46.12.81.35 1.04l.06.06 10.78-10.78v-.25L3.24 1.28l-.06.06z"/><path fill="#FBBC05" d="M17.6 15.6l-3.59-3.6v-.25l3.59-3.59.08.05 4.26 2.42c1.22.69 1.22 1.82 0 2.51L17.6 15.6z"/><path fill="#34A853" d="M17.68 15.55L14.02 11.9 3.18 22.74c.4.42 1.06.47 1.8.05l12.7-7.24"/><path fill="#4285F4" d="M17.68 8.45L4.98 1.21C4.24.79 3.58.84 3.18 1.26L14.02 12.1l3.66-3.65z"/></svg>'

SWATCHES = [
    ("matcha", "#D8E8D0", "Matcha", "🍵"), ("ocean", "#A8D0E8", "Ocean Blue", "🌊"),
    ("coconut", "#E8D5B8", "Coconut", "🥥"), ("jasmine", "#FAF0E3", "Jasmine Tea", "🍃"),
    ("forest", "#B8D4C0", "Tropical Forest", "🌳"), ("mango", "#FFE8B0", "Mango", "🥭"),
    ("cherry", "#FFE5F0", "Cherry Blossom", "🌸"), ("lavender", "#DDD5EE", "Lavender", "🪻"),
]
FEAT_ICONS = ["🔔", "📱", "🌍", "↗"]


def ld_json(t):
    data = {
        "@context": "https://schema.org", "@type": "MobileApplication",
        "name": "Be Happy Everyday", "url": SITE + "/", "description": t["desc"],
        "applicationCategory": "LifestyleApplication", "operatingSystem": "iOS, Android",
        "image": SITE + "/og-image.png", "inLanguage": ["en", "pl", "de", "es", "it", "zh"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD",
                   "description": "Free download with a 7-day free trial, then a subscription"},
        "sameAs": [APPLE, PLAY, "https://www.instagram.com/be_happy_everyday_365/"],
    }
    return '  <script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=2) + "\n  </script>\n"


def head(t, page, title, desc):
    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{o["lang"]}" href="{SITE}{o[page]}" />' for o in TEXTS.values())
    is_root = t[page] == "/"
    return f"""<!DOCTYPE html>
<!-- Plik z generatora tool/build_site.py, nie edytować ręcznie. -->
<html lang="{t['lang']}">

<head>
{'  <base href="$FLUTTER_BASE_HREF">' + chr(10) if is_root else ''}  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="theme-color" content="#F5FAF0" />
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}" />
  <link rel="canonical" href="{SITE}{t[page]}" />
{alternates}
  <link rel="alternate" hreflang="x-default" href="{SITE}{TEXTS['en'][page]}" />
{'  <meta name="google-site-verification" content="xVyOjCxXp_r-4sgeiN2oqNCGmiT8sQzs-xIepRtRFV8" />' + chr(10) if is_root else ''}  <link rel="icon" type="image/png" sizes="48x48" href="/favicon.png" />
  <link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png" />
  <link rel="apple-touch-icon" href="/icons/apple-touch-icon.png" />
  <link rel="manifest" href="/manifest.json" />
  <meta name="apple-itunes-app" content="app-id=6787756499" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Be Happy Everyday" />
  <meta property="og:locale" content="{t['locale']}" />
  <meta property="og:url" content="{SITE}{t[page]}" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:image" content="{SITE}/og-image.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Be Happy Everyday" />
  <meta name="twitter:card" content="summary_large_image" />
{ld_json(t) if page == 'home' else ''}  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500&family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/site.css" />
</head>
"""


def nav(t, page):
    left = (t["about"], t["nav"]) if page == "home" else (t["home"], "Be Happy Everyday")
    langs = "\n".join(
        f'      <a class="lang-btn{" active" if o is t else ""}" href="{o[page]}" hreflang="{o["lang"]}" lang="{o["lang"]}">{o["label"]}</a>'
        for o in TEXTS.values())
    return f"""  <nav class="topnav">
    <a class="nav-link" href="{left[0]}">{e(left[1])}</a>
    <div class="lang-switcher">
{langs}
    </div>
  </nav>
"""


def badges(t):
    play = PLAY + "&amp;referrer=utm_source%3Dwebsite%26utm_medium%3Dlanding"
    return f"""<div class="badge-container">
      <span class="badge-label">{e(t['badge'])}</span>
      <div class="store-badges">
        <a class="store-badge" href="{APPLE}" target="_blank" rel="noopener">{APPLE_SVG} App Store</a>
        <a class="store-badge" href="{play}" target="_blank" rel="noopener">{PLAY_SVG} Google Play</a>
      </div>
    </div>"""


def footer(t):
    return f"""  <footer>
    <span>Be Happy Everyday</span>
    <nav class="footer-links">
      <a href="{t['about']}">{e(t['nav'])}</a>
      <a href="/privacy.html">{e(t['legal'])}</a>
    </nav>
    <span>© 2026</span>
  </footer>

  <script src="/site.js"></script>
</body>

</html>
"""


def shot(t, kind):
    """Zrzut na start; po zmianie motywu podmienia go site.js."""
    pl = "-pl" if t["lang"] == "pl" else ""
    name = {"notification": "notification-pink", "widget": "widget-pink-matcha"}.get(kind, kind + "-matcha")
    path = f"/screens/{name}{pl}.webp"
    assert (WEB / path[1:]).exists(), path
    return path


def phone(t, kind):
    return (f'<div class="phone"><div class="phone-screen" data-screen="{kind}">'
            f'<img src="{shot(t, kind)}" alt="Be Happy Everyday – {e(t["s_" + kind])}" loading="lazy"></div></div>')


def home(t):
    swatches = "\n".join(
        f'      <button class="swatch{" active" if i == 0 else ""}" data-theme="{k}" style="background:{bg};" aria-label="{label}">{emoji}</button>'
        for i, (k, bg, label, emoji) in enumerate(SWATCHES))
    screens = "\n".join(
        f'      <figure class="screen reveal">\n        {phone(t, k)}\n        <figcaption class="screen-caption">{e(t["s_" + k])}</figcaption>\n      </figure>'
        for k in ("notification", "quote", "widget", "settings"))
    feats = "\n".join(
        f'      <div class="feat reveal">\n        <span class="feat-icon">{icon}</span>\n        <h3 class="feat-title">{e(a)}</h3>\n        <p class="feat-desc">{e(b)}</p>\n      </div>'
        for icon, (a, b) in zip(FEAT_ICONS, t["feats"]))
    return head(t, "home", t["title"], t["desc"]) + f"""
<body>
{nav(t, 'home')}
  <section id="hero">
    <p class="hero-eyebrow">{e(t['eyebrow'])}</p>
    <h1 class="hero-title"><a href="{t['about']}">Be Happy<br>Everyday</a></h1>
    <p class="hero-tagline">{e(t['tagline'])}</p>
    {badges(t)}
    <div class="hero-quote-wrap">
      <p class="hero-quote" id="heroEmoji">🌿</p>
      <p class="hero-quote-hint">{e(t['emoji_hint'])}</p>
    </div>
  </section>

  <section id="themes">
    <p class="themes-eyebrow reveal">{e(t['themes'])}</p>
    <div class="swatches reveal">
{swatches}
    </div>
  </section>

  <section id="screens">
    <p class="screens-eyebrow reveal">{e(t['screens'])}</p>
    <div class="screens-row">
{screens}
    </div>
  </section>

  <section id="features">
    <div class="features-list">
{feats}
    </div>
  </section>

  <section id="intro">
    <p>{e(t['intro'])}</p>
    <a class="more-link" href="{t['about']}">{e(t['more'])}</a>
  </section>

""" + footer(t)


def about(t):
    li = lambda xs: "\n".join(f"        <li>{e(x)}</li>" for x in xs)
    return head(t, "about", t["a_title"], t["a_desc"]) + f"""
<body>
{nav(t, 'about')}
  <main class="about">
    <article>
      <h1>{e(t['a_h1'])}</h1>
      <p class="lead">{e(t['a_lead'])}</p>
      <div class="about-phone">
        {phone(t, 'quote')}
      </div>

      <h2>{e(t['how'])}</h2>
      <ol>
{li(t['steps'])}
      </ol>

      <h2>{e(t['what'])}</h2>
      <ul>
{li(t['items'])}
      </ul>

      <h2>{e(t['aff'])}</h2>
      <p>{e(t['aff_p'])}</p>

      <h2>{e(t['cost'])}</h2>
      <p>{e(t['cost_p'])}</p>

      {badges(t)}
    </article>
  </main>

""" + footer(t)


def write(url, text):
    path = WEB / url.strip("/") / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    keys = set(TEXTS["en"])
    for code, t in TEXTS.items():
        assert set(t) == keys, (code, set(t) ^ keys)
        assert len(t["feats"]) == 4 and len(t["steps"]) == 3 and len(t["items"]) == 7, code
        write(t["home"], home(t))
        write(t["about"], about(t))
    today = datetime.date.today().isoformat()
    urls = [t[p] for p in ("home", "about") for t in TEXTS.values()] + ["/privacy.html"]
    body = "\n".join(f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{today}</lastmod>\n  </url>" for u in urls)
    (WEB / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body + "\n</urlset>\n", encoding="utf-8")
    print(len(urls), "adresów w sitemap.xml")


if __name__ == "__main__":
    main()
