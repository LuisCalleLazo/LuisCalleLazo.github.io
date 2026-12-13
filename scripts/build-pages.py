#!/usr/bin/env python3
"""Genera las páginas indexables de cada sección a partir de index.html.

Google no indexa los cambios de sección hechos solo con JavaScript; necesita una URL
con su propio <title>, descripción y canonical. Ejecuta tras editar el <head> de index.html:

    python3 scripts/build-pages.py
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = "https://luiscallelazo.github.io/"

SECTIONS = {
    "proyectos.html": dict(
        title="Proyectos — Deynar Calle | Sistemas y APIs en C# .NET, Flutter y React",
        og="Proyectos — Deynar Calle",
        desc="Proyectos de Deynar Calle: sistema contable, campus virtual, LMS con microservicios, traductor de señas con IA y páginas web en React.",
        h1="Proyectos de Deynar Calle",
        p="Sistema contable empresarial, campus virtual, LMS con microservicios, traductor de lenguaje de señas con IA y páginas web en React."),
    "tecnologias.html": dict(
        title="Tecnologías y stack — Deynar Calle | C#, .NET, Flutter, Django, React",
        og="Tecnologías y stack — Deynar Calle",
        desc="Stack de Deynar Calle: C# y .NET como base, Flutter, Django, Laravel, React y Next.js, con herramientas de gestión, nube y diagramas.",
        h1="Tecnologías y herramientas",
        p="C# y .NET como base, Flutter para móvil, y experiencia con Django, Laravel, React, Next.js, Unity y servicios en la nube."),
    "educacion.html": dict(
        title="Educación y formación — Deynar Calle | Ingeniería de Sistemas UNIFRANZ",
        og="Educación y formación — Deynar Calle",
        desc="Formación de Deynar Calle: Ingeniería de Sistemas en UNIFRANZ (2021–2026), reconocimientos, pasantías y cursos de desarrollo backend.",
        h1="Educación y formación",
        p="Ingeniería de Sistemas en UNIFRANZ (feb 2021 – egreso 2026), reconocimientos, pasantía en Cotel y cursos complementarios."),
}

src = (ROOT / "index.html").read_text(encoding="utf-8")

# Menú como datos estructurados (refuerza los sitelinks); se añade solo si no está
nav_ld = ",\n            ".join(
    '{ "@type": "SiteNavigationElement", "name": "%s", "url": "%s" }' % (n, URL + u)
    for n, u in [("Sobre mí", ""), ("Proyectos", "proyectos.html"),
                 ("Tecnologías", "tecnologias.html"), ("Educación", "educacion.html")])
if "SiteNavigationElement" not in src:
    src = src.replace('''            {
              "@type": "WebSite",''', '''            %s,
            {
              "@type": "WebSite",''' % nav_ld, 1)
    (ROOT / "index.html").write_text(src, encoding="utf-8")

def sub(pattern, repl, text):
    new, n = re.subn(pattern, lambda m: repl, text, count=1, flags=re.S)
    assert n, pattern
    return new

for fname, d in SECTIONS.items():
    t = src
    t = sub(r"<title>.*?</title>", f"<title>{d['title']}</title>", t)
    t = sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{d["desc"]}"', t)
    t = sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{URL}{fname}"', t)
    t = sub(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{d["og"]}"', t)
    t = sub(r'<meta property="og:description" content="[^"]*"', f'<meta property="og:description" content="{d["desc"]}"', t)
    t = sub(r'<meta property="og:url" content="[^"]*"', f'<meta property="og:url" content="{URL}{fname}"', t)
    t = sub(r'<meta name="twitter:title" content="[^"]*"', f'<meta name="twitter:title" content="{d["og"]}"', t)
    t = sub(r'<meta name="twitter:description" content="[^"]*"', f'<meta name="twitter:description" content="{d["desc"]}"', t)
    t = sub(r"<noscript>.*?<h1>.*?</h1>\s*<p>.*?</p>", 
            re.search(r"<noscript>.*?<h1>", t, re.S).group(0) + f"{d['h1']}</h1>\n                <p>{d['p']}</p>", t)
    (ROOT / fname).write_text(t, encoding="utf-8")
    print("generado", fname)

# sitemap
urls = [("", "1.0")] + [(f, "0.8") for f in SECTIONS]
body = "\n".join(
    f"  <url>\n    <loc>{URL}{u}</loc>\n    <changefreq>monthly</changefreq>\n    <priority>{p}</priority>\n  </url>"
    for u, p in urls)
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n",
    encoding="utf-8")
print("sitemap.xml actualizado")
