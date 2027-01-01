"""Artículos del blog de Mejor Dashcam.

Cada artículo necesita:
  - una entrada en POSTS (más reciente al final),
  - su contenido en contenido/blog__<slug>.html (mismo formato que el resto de páginas: @@clase, @@heroe, @@cuerpo, @@faq).
Campos: slug, label, title, desc, fecha (día de publicación, no se cambia nunca), keyword, volumen
y, opcional, actualizado="AAAA-MM-JJ": OBLIGATORIO poner o subir esta fecha cada vez que se cambia el contenido
de un artículo ya publicado (dato, precio, enlace, sección). La página muestra entonces «Actualizado el …».
Todo artículo debe partir de herramientas/plantilla_articulo.html: {FECHAS} y el bloque «En resumen» son obligatorios
(el build se para si faltan). Normas completas: herramientas/GUIA_BLOG.md y temas: herramientas/PLAN_BLOG.md.
La URL será /blog/<slug>/. La portada del blog (/blog/) los lista sola, del más reciente al más antiguo.
"""

POSTS = [
    # dict(slug="ejemplo-de-articulo", label="Texto corto para enlaces", title="Title SEO (máx. ~60 caracteres)",
    #      desc="Meta description (máx. ~155 caracteres).", fecha="2027-01-02",  # actualizado="2027-02-10",
    #      keyword="palabra clave principal", volumen=0),
    dict(slug="dashcam-itv", label="Dashcam e ITV",
         title="Dashcam e ITV 2027: ¿te pueden suspender por llevarla?",
         desc="Qué revisa la ITV en el parabrisas, dónde colocar la dashcam y el cable para pasar sin problemas y qué pasa si te la anotan como defecto.",
         fecha="2026-12-27", actualizado="2026-12-29", keyword="dashcam ITV", volumen=0),
    dict(slug="dashcam-no-graba", label="Dashcam que no graba",
         title="Mi dashcam no graba o se apaga sola: causas y solución 2027",
         desc="Tu dashcam pita, se reinicia o deja de grabar: cómo saber si es la tarjeta, el cable, un ajuste o el calor, y en qué orden probar antes de cambiarla.",
         fecha="2026-12-28", actualizado="2026-12-29", keyword="mi dashcam no graba", volumen=0),
    dict(slug="cambiar-hora-dashcam", label="Cambiar la hora de la dashcam",
         title="Cambiar la hora de la dashcam 2027: horario de verano y GPS",
         desc="Fechas del cambio de hora en 2027, qué zona poner en la Península y en Canarias y por qué tu dashcam va una hora mal aunque tenga GPS.",
         fecha="2026-12-31", actualizado="2027-01-01", keyword="cambiar la hora de la dashcam", volumen=0),
]
