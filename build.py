"""Generate the French portfolio from the artwork records and local photos."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public"
DOMAIN = "https://aljoce.rondeau-cameira.fr"
data = json.loads((ROOT / "works.json").read_text())
works = data["works"]

def layout(title, description, path, body):
    return f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description, quote=True)}">
  <link rel="canonical" href="{DOMAIN}{path}">
  <link rel="stylesheet" href="/style.css">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
</head>
<body>
  <a class="skip" href="#contenu">Aller au contenu</a>
  <header class="top wrap">
    <a class="wordmark" href="/" aria-label="Aljoce, accueil">Aljoce<span>.</span></a>
    <nav aria-label="Navigation principale">
      <a href="/#galerie">Galerie</a>
      <a href="/#artiste">L’artiste</a>
      <a href="/#contact">Contact</a>
    </nav>
  </header>
  <main id="contenu">{body}</main>
  <footer class="wrap footer">
    <a class="wordmark" href="/">Aljoce<span>.</span></a>
    <span>Œuvres © Aljoce · Site © <span data-copyright-year>2026</span> Sébastien Rondeau Cameira</span>
  </footer>
  <script defer src="/copyright.js"></script>
</body>
</html>
"""

def picture(filename, title, *, first=False):
    mode = 'fetchpriority="high"' if first else 'loading="lazy" decoding="async"'
    assert (PUBLIC / "images" / filename).is_file()
    return f'<img src="/images/{filename}" alt="{escape(title, quote=True)}" {mode}>'

def route(work):
    return f'/oeuvres/{work["slug"]}/'

def paragraphs(lines):
    return "\n".join(f"<p>{escape(line)}</p>" for line in lines)

def card(work):
    title = escape(work["title"])
    return f"""<li><a class="card" href="{route(work)}">
      <div class="card-image">{picture(work["images"][0], "")}</div>
      <h3>{title}</h3>
    </a></li>"""

hero = works[0]
home = f"""
<section class="hero wrap" aria-labelledby="titre">
  <div class="intro">
    <p class="eyebrow">Artiste peintre</p>
    <h1 id="titre">Aljoce<span>.</span></h1>
    <p class="lede">Huiles au couteau, pastels et techniques mixtes. Découvrez les tableaux d’Aljoce.</p>
    <a class="button" href="#galerie">Explorer la galerie</a>
  </div>
  <figure class="hero-work">
    <a class="hero-image" href="{route(hero)}">{picture(hero["images"][0], "Fenêtre, œuvre d’Aljoce", first=True)}</a>
    <figcaption><a href="{route(hero)}">Fenêtre</a><span>Œuvre d’Aljoce</span></figcaption>
  </figure>
</section>
<section id="galerie" class="gallery">
  <div class="wrap">
    <div class="section-title"><h2>Galerie</h2><p>{len(works)} œuvres à découvrir</p></div>
    <ul class="grid">{''.join(card(work) for work in works)}</ul>
  </div>
</section>
<section id="artiste" class="about wrap">
  <h2>L’artiste</h2>
  <div>{paragraphs(data["artist"])}</div>
</section>
<section id="contact" aria-labelledby="titre-contact">
  <div class="wrap detail">
    <h2 id="titre-contact">Contact</h2>
    <p>Une question sur les œuvres d’Aljoce ? Écrivez-nous.</p>
    <form class="contact-form" action="https://formspree.io/f/xnppzkpk" method="POST" aria-describedby="form-info">
      <div>
        <label for="name">Votre nom</label>
        <input id="name" name="name" type="text" autocomplete="name" maxlength="120" required>
      </div>
      <div>
        <label for="email">Votre adresse e-mail</label>
        <input id="email" name="email" type="email" autocomplete="email" maxlength="254" required>
      </div>
      <div>
        <label for="message">Votre message</label>
        <textarea id="message" name="message" rows="7" maxlength="10000" required></textarea>
      </div>
      <p id="form-info">Votre nom, votre adresse e-mail et votre message seront transmis via Formspree afin que nous puissions vous répondre. Après l’envoi, Formspree affichera une page de confirmation.</p>
      <button class="button" type="submit">Envoyer le message</button>
    </form>
  </div>
</section>"""
(PUBLIC / "index.html").write_text(layout("Aljoce — Artiste peintre", "La galerie d’Aljoce. Découvrez ses peintures à l’huile, pastels et techniques mixtes.", "/", home))

for work in works:
    path = route(work)
    title = escape(work["title"])
    photos = "\n".join(
        f'<a class="detail-photo" href="/images/{file}" aria-label="Agrandir {title}">{picture(file, work["title"], first=i == 0)}</a>'
        for i, file in enumerate(work["images"])
    )
    price = '<p class="note">Prix indiqué sur la fiche d’origine.</p>' if "€" in " ".join(work["description"]) else ""
    body = f"""<article class="wrap detail">
  <a class="back" href="/#galerie">Retour à la galerie</a>
  <div class="detail-grid">
    <div class="detail-copy">
      <p class="eyebrow">Œuvre d’Aljoce</p>
      <h1>{title}</h1>
      {paragraphs(work["description"])}
      {price}
      <a class="source" href="{escape(work["source"], quote=True)}">Voir la fiche d’origine</a>
    </div>
    <div class="detail-images">{photos}</div>
  </div>
</article>"""
    folder = PUBLIC / path.strip("/")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(layout(work["title"] + " — Aljoce", " ".join(work["description"]), path, body))

urls = "".join(f"<url><loc>{DOMAIN}{path}</loc></url>" for path in ["/", *(route(work) for work in works)])
(PUBLIC / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
(PUBLIC / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
