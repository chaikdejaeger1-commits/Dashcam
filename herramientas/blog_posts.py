"""Artículos del blog de Mejor Dashcam.

Cada artículo necesita:
  - una entrada en POSTS (más reciente al final),
  - su contenido en contenido/blog__<slug>.html (mismo formato que el resto de páginas: @@clase, @@heroe, @@cuerpo, @@faq).
La URL será /blog/<slug>/. La portada del blog (/blog/) los lista sola, del más reciente al más antiguo.
"""

POSTS = [
    # dict(slug="ejemplo-de-articulo", label="Texto corto para enlaces", title="Title SEO (máx. ~60 caracteres)",
    #      desc="Meta description (máx. ~155 caracteres).", fecha="2027-01-02",
    #      keyword="palabra clave principal", volumen=0),
]
