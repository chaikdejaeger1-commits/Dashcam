#!/usr/bin/env python3
"""Genera el sitio estático Mejor Dashcam.

Uso:  python3 herramientas/build.py
Edita SITIO, AMAZON_TAG y las páginas de PAGINAS; el contenido completo vive en contenido/<slug>.html
"""
import html, json, os, re, pathlib, datetime, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SITIO = "https://mejor-dashcam.es"
NOMBRE = "Mejor Dashcam"
AMAZON_TAG = "mejordashca04-21"                              # ID de Amazon Afiliados (amazon.es), alta del 31/12/2026
AUTOR = "Tanguy De Jaeger"
EMAIL = os.environ.get("CONTACTO_EMAIL", "contacto@mejor-dashcam.es")   # e-mail de contacto: se lee de la variable CONTACTO_EMAIL
DIRECCION = "Bélgica"
HOY = datetime.date.today().isoformat()
# Google Analytics 4 (G-XXXXXXXXXX). Vacío = sin GA4 y sin banner de cookies. Ver herramientas/cookies_ga4.py
GA4_ID = os.environ.get("GA4_ID", "G-LYV6HEH5N3").strip()
INDEXAR = True                          # False = todo el sitio en noindex (antes del lanzamiento). Pon True para abrirlo a Google.

CATEGORIAS = [
    ("comparativas", "Comparativas"),
    ("tipo", "Por tipo"),
    ("uso", "Por uso"),
    ("vehiculo", "Por vehículo"),
    ("perfil", "Por perfil"),
    ("coches", "Dashcam de serie"),
    ("marcas", "Marcas"),
    ("guias", "Guías"),
]

# slug, categoría, etiqueta de menú, title SEO, meta description, estado ("ok" = completa)
PAGINAS = [
    ("", "comparativas", "Mejor dashcam 2027", "Mejor dashcam para coche 2027: comparativa y calidad-precio",
     "Qué dashcam comprar en 2027: 5 modelos comparados por imagen, modo parking, calor y precio, con la mejor calidad-precio. Fichas técnicas verificadas.", "ok"),
    ("dashcam-barata", "comparativas", "Dashcam barata", "Mejor dashcam barata 2027: las que sí cumplen por poco dinero",
     "Las mejores dashcams baratas de 2027: lo mínimo que debe tener una cámara económica para servir de prueba y los recortes que sí puedes aceptar.", "ok"),

    ("dashcam-sin-cables", "tipo", "Dashcam sin cables", "Dashcam sin cables 2027: qué existe de verdad y qué no te cuentan",
     "Dashcam sin cables, con batería o inalámbrica: los tres significados, cuánto dura la batería real y qué modelos funcionan sin cableado.", "ok"),
    ("dashcam-4g", "tipo", "Dashcam 4G", "Dashcam 4G 2027: ver tu coche en remoto con una SIM",
     "Qué necesita una dashcam 4G para funcionar en España (kit 70mai UP04, SIM, planes), los problemas con la SIM y la alternativa sin SIM.", "ok"),
    ("dashcam-delantera-y-trasera", "tipo", "Delantera y trasera", "Dashcam delantera y trasera 2027: las mejores de doble cámara",
     "Dashcams de 2 canales para grabar delante y detrás: calidad de la cámara trasera, cableado y modelos.", "ok"),
    ("dashcam-360", "tipo", "Dashcam 360", "Dashcam 360 grados 2027: giratoria o multicámara, cuál elegir",
     "Las dos clases de dashcam 360 comparadas: la giratoria 70mai 4K Omni y la multicámara Botslab G980H, qué graba cada una y cuál te conviene.", "ok"),
    ("dashcam-4-canales", "tipo", "4 canales", "Dashcam de 4 canales 2027: cabina doble o laterales, cuál elegir",
     "Las dos formas de tener 4 cámaras (cabina doble o laterales), Vantrue N5 frente a N5S, horas de tarjeta y modo parking con cuatro canales.", "ok"),
    ("dashcam-retrovisor", "tipo", "Dashcam retrovisor", "Mejor dashcam retrovisor 2027: espejo con cámara trasera",
     "Las mejores dashcams de retrovisor de 2027 (Wolfbox G840S, G850 Pro, G840H): pantalla de 12\", trasera en directo y qué comprobar antes de comprar.", "ok"),
    ("dashcam-4k", "tipo", "Dashcam 4K", "Mejor dashcam 4K 2027: las que graban 4K real",
     "Las mejores dashcams 4K de 2027 comparadas: cuáles graban 4K nativo y cuáles lo inflan, con sensor, bitrate y fps de cada una.", "ok"),
    ("dashcam-gps", "tipo", "Dashcam GPS", "Mejor dashcam con GPS 2027: velocidad y posición en el vídeo",
     "Las mejores dashcams con GPS de 2027: qué graba el GPS, avisos de radar legales en España y cuál elegir según tu uso.", "ok"),
    ("dashcam-wifi", "tipo", "Dashcam WiFi", "Mejor dashcam WiFi 2027: las que pasan el vídeo al móvil rápido",
     "Las mejores dashcams con WiFi de 2027: diferencia real entre 2,4 y 5 GHz, velocidad de descarga medida y qué no hace el WiFi.", "ok"),
    ("dashcam-vision-nocturna", "tipo", "Visión nocturna", "Dashcam con visión nocturna 2027: las que mejor graban de noche",
     "Las dashcams que mejor graban de noche en 2027 y por qué: sensor STARVIS 2, apertura del objetivo, HDR y los ajustes que lo cambian todo.", "ok"),
    ("camara-trasera-coche", "tipo", "Cámara trasera", "Cámara trasera para dashcam: cuál es compatible con la tuya",
     "Qué cámara trasera encaja con tu dashcam (Viofo, 70mai), interior o exterior estanca, y en qué se diferencia de una cámara de marcha atrás.", "ok"),

    ("dashcam-modo-parking", "uso", "Modo parking", "Dashcam con modo parking 2027: vigilar el coche aparcado",
     "Cómo funciona el modo aparcamiento de una dashcam, tipos (con búfer, time-lapse) y cómo alimentarla sin vaciar la batería.", "ok"),
    ("dashcam-vandalismo", "uso", "Vandalismo", "Dashcam y vandalismo: cómo grabar a quien te raya el coche",
     "Por qué una rayada no activa el sensor de impacto, cómo cubrir el lado de la acera y qué hace falta para que el vídeo sirva en la denuncia.", "ok"),
    ("dashcam-viajes", "uso", "Viajes", "Dashcam para viajes por carretera 2027: Europa, alquiler y calor",
     "En qué países de Europa está prohibida la dashcam (Portugal, Austria, Luxemburgo), cómo usarla en un coche de alquiler y qué aguanta un viaje de verano.", "ok"),

    ("dashcam-moto", "vehiculo", "Dashcam moto", "Dashcam para moto 2027: modelos, montaje y legalidad",
     "Las mejores dashcams para moto: estanqueidad IP67, estabilización, doble cámara y dónde montarlas sin problemas con el casco.", "ok"),
    ("dashcam-camion", "vehiculo", "Dashcam camión", "Dashcam para camión 2027: 24 V, trasera exterior y cable de 15 m",
     "Qué dashcam aguanta un camión: alimentación de 24 V, cortes de tensión del kit, cable trasero de 10 a 15 metros y remolque.", "ok"),
    ("dashcam-taxi-vtc", "vehiculo", "Taxi y VTC", "Dashcam para taxi y VTC 2027: con cámara de cabina infrarroja",
     "Las dashcams de 3 canales para taxi y VTC (Viofo A229 Pro 3CH, Vantrue N4 Pro), horas de grabación por tarjeta y qué exige la ley al grabar pasajeros.", "ok"),
    ("dashcam-furgoneta", "vehiculo", "Furgoneta", "Dashcam para furgoneta 2027: trasera exterior y cable largo",
     "Qué dashcam poner en una furgoneta sin luneta: trasera exterior estanca, cuánto cable necesita cada tamaño de furgoneta y cómo montarla.", "ok"),
    ("dashcam-autocaravana", "vehiculo", "Autocaravana", "Dashcam para autocaravana y camper 2027: vigilar días aparcada",
     "Cómo vigilar la autocaravana varios días en un área o camping, cuánto cable trasero necesita cada tipo y qué dashcam aguanta el calor.", "ok"),

    ("dashcam-profesional", "perfil", "Dashcam profesional", "Dashcam profesional 2027: qué pagas en la gama alta y cuál elegir",
     "BlackVue, Thinkware y Viofo de más de 400 €: modo parking de menos de 1 mA, radar, nube y cuándo no compensa pagar más.", "ok"),
    ("dashcam-autonomos", "perfil", "Autónomos", "Dashcam para autónomos 2027: desgravarla, empleados y cuál elegir",
     "Si el autónomo puede deducir la dashcam en IVA e IRPF, cómo pedir la factura en Amazon, qué exige la ley si conduce un empleado y tres modelos.", "ok"),
    ("dashcam-conductor-novel", "perfil", "Conductor novel", "Dashcam para conductor novel 2027: para qué sirve y cuál elegir",
     "Qué aporta una dashcam con la L y 8 puntos, qué avisos ayudan a conducir mejor, tres modelos y dónde montar la trasera sin tapar la L.", "ok"),

    ("coches/tesla", "coches", "Tesla", "Dashcam de Tesla 2027: memoria USB, modo Centinela y cuánta batería gasta",
     "Qué memoria USB poner en tu Tesla, cómo formatearla, qué cambia en Europa con el modo Centinela, cuánto consume y cuándo añadir otra dashcam.", "ok"),
    ("coches/byd", "coches", "BYD", "Dashcam de BYD 2027: qué tarjeta poner, cómo activarla y sacar los vídeos",
     "La dashcam de serie del Sealion 7, Atto 2 y Atto 2 DM-i: tarjeta que admite cada uno, cómo formatearla, cómo guardar los vídeos y qué hacer si tu BYD no la trae.", "ok"),
    ("coches/toyota", "coches", "Toyota", "Dashcam para Toyota híbrido 2027: dónde ponerla y la batería de 12 V",
     "Si algún Toyota trae dashcam en España, dónde montarla sin tapar el Toyota Safety Sense y cómo usar el modo parking sin vaciar la batería de 12 V.", "ok"),
    ("coches/mg", "coches", "MG", "Dashcam para MG 2027: el USB del parabrisas y cuál poner",
     "Si algún MG trae dashcam, el USB del parabrisas del ZS Hybrid+, qué saber de las cámaras «específicas para MG4» y qué modelo encaja.", "ok"),
    ("coches/jaecoo-omoda", "coches", "Jaecoo y Omoda", "Dashcam para Jaecoo y Omoda 2027: el USB del retrovisor y cuál poner",
     "Si el Omoda 5 y el Jaecoo 7 traen dashcam en España, cómo aprovechar el USB del retrovisor para instalar una y qué modelos encajan.", "ok"),
    ("coches-con-dashcam-de-serie", "coches", "Coches con dashcam de serie", "Coches con dashcam de serie en España 2027: qué graba cada marca",
     "Tesla, BYD, Omoda 5 y BMW: qué graba la dashcam de fábrica, qué memoria o tarjeta necesita y cuándo conviene añadir una aparte.", "ok"),

    ("marcas/viofo", "marcas", "Viofo", "Viofo opinión 2027: la marca, su gama A229 y cuál elegir",
     "Qué tal es Viofo: de dónde sale, cómo leer los nombres Plus, Pro y Ultra, garantía de 18 a 24 meses y qué modelo elegir.", "ok"),
    ("marcas/viofo/a229-pro", "marcas", "Viofo A229 Pro", "Viofo A229 Pro: análisis 2027, opiniones y ficha técnica",
     "Viofo A229 Pro a fondo: ficha real, qué versión comprar, consumo en modo parking, ajustes para España y lo que no cuenta la caja.", "ok"),
    ("marcas/70mai", "marcas", "70mai", "70mai opinión 2027: sensores, gama y qué modelo comprar",
     "Quién está detrás de 70mai, qué sensor lleva cada 4K (A810, A810 Lite, A900 Ultra) y cuál merece la pena.", "ok"),
    ("marcas/garmin", "marcas", "Garmin", "Garmin Dash Cam opinión 2027: X110, X210, X310, Mini 3 y Vault",
     "La gama Garmin con precios oficiales, qué es gratis y qué exige la suscripción Vault, y cuándo compensa pagar la marca.", "ok"),
    ("marcas/nextbase", "marcas", "Nextbase", "Nextbase opinión 2027: 622GW, Piqo, iQ y la suscripción Protect",
     "La marca británica Nextbase: sus tres familias, la trasera enchufable de la Serie 2, qué funciones son de pago y cuál comprar en España.", "ok"),
    ("marcas/xiaomi", "marcas", "Xiaomi", "Dashcam Xiaomi 2027: qué modelos hay y quién las fabrica",
     "Por qué casi todas las «dashcam Xiaomi» son 70mai, qué modelos antiguos evitar y cuál comprar hoy en Amazon España.", "ok"),
    ("marcas/vantrue", "marcas", "Vantrue", "Vantrue opinión 2027: N4 Pro S, N5S, E1 Pro y cuál elegir",
     "Vantrue y sus dashcams de 3 y 4 cámaras: cómo leer la gama, qué cambia entre Pro y Pro S, garantía de 12 a 18 meses y cuál comprar.", "ok"),
    ("marcas/osmo-dashcam", "marcas", "Osmo Dashcam", "Osmo Dashcam Pro: qué es y qué saber antes de comprarla",
     "Quién vende la Osmo Dashcam Pro, qué cuentan sus compradores y cómo comprobar una dashcam de anuncio antes de pagar.", "ok"),

    ("dashcam-legal-espana", "guias", "¿Es legal?", "¿Es legal la dashcam en España? DGT, AEPD y uso como prueba",
     "Sí, llevar una dashcam es legal en España. Qué dicen la DGT y la AEPD, dónde colocarla, qué no puedes publicar y cuándo vale como prueba.", "ok"),
    ("simulador-dashcam", "guias", "Simulador", "Simulador de dashcam: encuentra la tuya en 3 preguntas",
     "Test de 30 segundos: elige vehículo, uso y presupuesto y te decimos qué dashcam comprar, con enlace directo a Amazon.", "ok"),
    ("que-es-una-dashcam", "guias", "Qué es una dashcam", "Qué es una dashcam y para qué sirve: explicado fácil",
     "Qué es una dashcam, cómo funciona la grabación en bucle, el sensor de impactos y el modo parking, y en qué se diferencia de una cámara deportiva.", "ok"),
    ("instalar-dashcam", "guias", "Instalar una dashcam", "Cómo instalar una dashcam: mechero, USB o cableado fijo",
     "Paso a paso para instalar una dashcam: dónde colocarla, cómo esconder el cable y cuándo usar un kit de cableado.", "ok"),
    ("app-dashcam", "guias", "Apps de dashcam", "App de dashcam: cómo conectarla al móvil y arreglar fallos",
     "Por qué el móvil dice sin internet, qué permisos necesita la app en iPhone y Android y cómo arreglar los cortes de las apps de Viofo, 70mai, Garmin y Vantrue.", "ok"),
    ("tarjeta-sd-dashcam", "guias", "Tarjeta SD", "Tarjeta SD para dashcam: cuál comprar y de qué tamaño",
     "Qué microSD usar en una dashcam: resistencia (high endurance), capacidad y horas de grabación.", "ok"),
    ("dashcam-y-seguro-coche", "guias", "Dashcam y seguro", "Dashcam y seguro de coche: qué aceptan las aseguradoras",
     "Cómo usar el vídeo de la dashcam con tu aseguradora y si alguna ofrece descuentos.", "ok"),
    ("dashcam-accidente", "guias", "Tras un accidente", "Accidente grabado: cómo guardar y entregar el vídeo",
     "Pasos para guardar y entregar el vídeo de la dashcam después de un accidente sin perder su valor.", "ok"),
    ("dashcam-grabar-audio", "guias", "Grabar audio", "¿Puede una dashcam grabar audio? Cuándo es legal y cómo apagarlo",
     "Cuándo es legal que la dashcam grabe sonido (STC 114/1984), cuándo conviene apagar el micrófono y cómo hacerlo en Garmin, Viofo, 70mai y Vantrue.", "ok"),

    ("blog", "blog", "Todas las guías y artículos", "Guías y blog de dashcams | Mejor Dashcam", "Todas las guías prácticas sobre dashcams y los artículos del blog: normativa, instalación, uso y casos reales.", "blog"),
    ("sobre-nosotros", "legal", "Quiénes somos", "Quiénes somos y cómo elegimos las dashcams | Mejor Dashcam",
     "Quién está detrás de Mejor Dashcam, cómo seleccionamos los modelos y cómo nos financiamos.", "legal"),
    ("aviso-legal", "legal", "Aviso legal", "Aviso legal | Mejor Dashcam", "Aviso legal de Mejor Dashcam.", "legal"),
    ("privacidad", "legal", "Privacidad", "Política de privacidad | Mejor Dashcam", "Política de privacidad de Mejor Dashcam.", "legal"),
    ("cookies", "legal", "Cookies", "Política de cookies | Mejor Dashcam", "Política de cookies de Mejor Dashcam.", "legal"),
    ("contacto", "legal", "Contacto", "Contacto | Mejor Dashcam", "Cómo contactar con Mejor Dashcam.", "legal"),
]

import cookies_ga4  # noqa: E402  banner de consentimiento y GA4
from blog_posts import POSTS  # noqa: E402  artículos del blog (categoría «articulo», URL /blog/<slug>/)
PAGINAS += [(f"blog/{x['slug']}", "articulo", x["label"], x["title"], x["desc"], "ok") for x in POSTS]
FECHA_POST = {f"blog/{x['slug']}": x["fecha"] for x in POSTS}
# Fecha de la última modificación real del artículo (solo si se ha cambiado su contenido después de publicarlo).
ACT_POST = {f"blog/{x['slug']}": x["actualizado"] for x in POSTS if x.get("actualizado")}
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def fecha_larga(iso):
    a, m, d = datetime.date.fromisoformat(iso).isoformat().split("-")  # falla si la fecha no es válida
    return f"{int(d)} de {MESES[int(m)-1]} de {a}"


def fechas_html(slug):
    """Línea visible de fechas de un artículo del blog: publicación y, si existe, actualización."""
    pub = FECHA_POST[slug]
    act = ACT_POST.get(slug)
    pub_t = f'<time datetime="{pub}">{fecha_larga(pub)}</time>'
    if act and act != pub:
        return f'<p class="actualizado">Actualizado el <time datetime="{act}">{fecha_larga(act)}</time> · Publicado el {pub_t} · Por {AUTOR}</p>'
    return f'<p class="actualizado">Publicado el {pub_t} · Por {AUTOR}</p>'


def comprobar_articulo(slug, cuerpo):
    """Reglas obligatorias de los artículos del blog: el build se para si falta algo."""
    fallos = []
    if "{FECHAS}" not in cuerpo:
        fallos.append("falta {FECHAS} (línea de fecha de publicación / actualización)")
    if 'class="dashcam en-resumen"' not in cuerpo or "<h2>En resumen</h2>" not in cuerpo:
        fallos.append('falta el bloque <div class="dashcam en-resumen"> con <h2>En resumen</h2>')
    else:
        otros = [m.start() for m in re.finditer(r"<h2[^>]*>(?!En resumen)", cuerpo)]
        if otros and otros[0] < cuerpo.find("en-resumen"):
            fallos.append("«En resumen» debe ir antes de la primera sección")
    if "<table" not in cuerpo and len(re.findall(r"<(?:ul|ol)\b", cuerpo)) < 2:
        fallos.append("contenido poco troceado: hace falta una tabla o al menos una lista además del resumen")
    if re.search(r"(19|20)\d\d|\d{1,2}-\d{1,2}|enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre", slug.split("/", 1)[1]):
        fallos.append("la URL (slug) no puede llevar fecha ni año")
    act = ACT_POST.get(slug)
    if act and act < FECHA_POST[slug]:
        fallos.append("la fecha de actualización es anterior a la de publicación")
    if fallos:
        raise SystemExit(f"Artículo {slug}: " + "; ".join(fallos))


P = {p[0]: dict(slug=p[0], cat=p[1], label=p[2], title=p[3], desc=p[4], estado=p[5]) for p in PAGINAS}
IMPORTANTES = ["", "simulador-dashcam", "dashcam-moto", "dashcam-legal-espana", "dashcam-sin-cables", "que-es-una-dashcam"]


def url(slug):
    return "/" if slug == "" else f"/{slug}/"


def esc(t):
    return html.escape(t, quote=True)


# Fichas de producto en Amazon.es (ASIN comprobados en amazon.es, diciembre de 2026).
# Si una consulta no está aquí, el enlace va a una búsqueda de Amazon (ver SIN_FICHA en el informe).
ASIN = {
    "Viofo A229 Pro": "B0CL682MRR", "Viofo A229 Pro 2CH": "B0CL682MRR", "VIOFO A229 Pro 2CH": "B0CL682MRR",
    "Viofo A229 Pro 1CH": "B0D1TK5XN9", "Viofo A229 Pro 3CH": "B0CLP2BD7M",
    "Viofo A119 Mini 2": "B0C5J4FXXH", "Viofo A229 Ultra 2CH": "B0FQJBZP7J", "Viofo A329S": "B0FFSZK858",
    "Viofo HK4 hardwire kit": "B09P15MCLK",
    "70mai A410": "B0F8QTBN2M", "70mai A410 set camara trasera": "B0F8QTBN2M", "70mai A410 RC21 set": "B0F8QTBN2M",
    "70mai A810": "B0C9TBZF8X", "70mai A810 cámara trasera RC12": "B0C9TBZF8X", "70mai A810 Lite": "B0GTLD65SS",
    "70mai A900 Ultra": "B0HJC5LG6P", "70mai 4K Omni": "B0DSDV3CZ3",
    "70mai UP03": "B0C36J71VG", "70mai UP04 4G hardwire kit": "B0C7CCHK4S",
    "Garmin Dash Cam X310": "B0DDTCZT4L", "Garmin Dash Cam X210": "B0DDTCW6VG",
    "Garmin Dash Cam X110": "B0DDT9N1TH", "Garmin Dash Cam Mini 3": "B0DDTCNLG7",
    "Vantrue N4 Pro": "B0C6PGXG7L", "Vantrue N4 Pro S": "B0F8BQW4TR",
    "Vantrue N5 4 canales": "B0C58R3335", "Vantrue N5S": "B0F8BWJHW4",
    "Wolfbox G840S": "B0811Q28N6", "Wolfbox G850 Pro": "B0DD3NV7PX",
    "Botslab G980H 4 canales": "B0F999VPVC", "Baseus PrimeTrip VD1 Pro": "B0FV8RRTC1",
    "INNOVV K7": "B0D2HP881P", "VSYSTO D6WL dashcam moto": "B09V28FV7H",
    "SanDisk High Endurance 256GB microSD": "B07P4HBRMV", "SanDisk High Endurance 128GB microSD": "B07NY23WBG",
    "Viofo modulo GPS A229 Pro": "B0CZRBZTK7",
    "Samsung BAR Plus 256GB USB": "B07CVFL98M",  # ficha confirmada en amazon.es el 01/01/2027 (B07CVCSTFT retirada)
    "Samsung PRO Endurance 128GB microSD": "B0B1J4BGGX",  # MB-MJ128KA, confirmada el 01/01/2027
    "Samsung T7 Shield 1TB": "B09SBJJ4JW",
    "Blackvue Elite 10 2CH": "B0GCSH37Z5", "Thinkware U3000": "B0BTWKS836",
    "Vantrue E1 Pro": "B0DSKXJV3H", "Nextbase 622GW": "B08CVN4CVD", "Nextbase Piqo 2K": "B0F8W2WT3G",
    "Nextbase iQ 1K": "B0CT934DYB", "Nextbase cámara trasera Serie 2": "B07PV8NSF2",
}


def amazon(q, texto="Ver en Amazon"):
    from urllib.parse import quote_plus
    if q in ASIN:
        url = f"https://www.amazon.es/dp/{ASIN[q]}/" + (f"?tag={AMAZON_TAG}" if AMAZON_TAG else "")
    else:
        url = f"https://www.amazon.es/s?k={quote_plus(q)}" + (f"&amp;tag={AMAZON_TAG}" if AMAZON_TAG else "")
    return (f'<a class="boton" href="{url}" '
            f'rel="sponsored nofollow noopener" target="_blank">{texto}</a>')


# Menú principal: 4 desplegables (guías y blog juntos). El pie sigue listando todas las categorías.
MENU = [
    ("Comparativas", [("Las mejores", "comparativas"), ("Según quién conduce", "perfil"), ("Marcas", "marcas")]),
    ("Tipos y funciones", [("Tipos de cámara", "tipo"), ("Funciones", "uso")]),
    ("Vehículos", [("Por vehículo", "vehiculo"), ("Dashcam de serie", "coches")]),
    ("Guías y blog", [("Guías", "guias"), ("Blog", "blog")]),
]


def menu():
    out = ['<ul class="menu">']
    for nombre, grupos in MENU:
        total = sum(1 for _, cid in grupos for p in P.values() if p["cat"] == cid)
        out.append(f'<li><span tabindex="0">{nombre}</span><div class="sub{" ancha" if total > 9 else ""}">')
        for tit, cid in grupos:
            hijos = [p for p in P.values() if p["cat"] == cid]
            bloque = (f'<p class="sub-tit">{tit}</p>' if tit else "") + "<ul>" + "".join(
                f'<li><a href="{url(h["slug"])}">{esc(h["label"])}</a></li>' for h in hijos) + "</ul>"
            out.append(f'<div class="sub-grupo">{bloque}</div>')
        out.append('</div></li>')
    out.append('<li><a class="menu-test" href="/simulador-dashcam/">Haz el test</a></li>')
    out.append('</ul>')
    return "\n".join(out)


def pie():
    cols = []
    for cid, nombre in CATEGORIAS:
        hijos = [p for p in P.values() if p["cat"] == cid]
        lis = "".join(f'<li><a href="{url(h["slug"])}">{esc(h["label"])}</a></li>' for h in hijos)
        cols.append(f'<div><h2>{nombre}</h2><ul>{lis}</ul></div>')
    leg = " · ".join(f'<a href="{url(s)}">{P[s]["label"]}</a>' for s in ["sobre-nosotros", "aviso-legal", "privacidad", "cookies", "contacto"])
    leg += cookies_ga4.enlace_pie(GA4_ID)
    return f'''<footer class="pie"><div class="envoltura"><div class="pie-dashi"><img src="/img/dashi.svg" alt="" width="90" height="67" loading="lazy"><p>Dashi vigila la carretera por ti. Tú solo elige bien la cámara: <a href="/simulador-dashcam/">haz el test en 30 segundos</a>.</p></div><div class="pie-rejilla">{"".join(cols)}</div>
<div class="pie-legal"><p style="margin:0;max-width:640px">En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables. Los precios y la disponibilidad pueden cambiar.</p>
<p style="margin:0">{leg} · <a href="/blog/">Guías y blog</a></p></div></div></footer>'''


def migas(p):
    items = [("Inicio", "/")]
    if p["slug"]:
        partes = p["slug"].split("/")
        if len(partes) > 1 and "/".join(partes[:-1]) in P:
            padre = "/".join(partes[:-1])
            items.append((P[padre]["label"], url(padre)))
        items.append((p["label"], url(p["slug"])))
    lis = "".join(f'<li><a href="{u}">{esc(n)}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{esc(n)}</li>'
                  for i, (n, u) in enumerate(items))
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITIO + u} for i, (n, u) in enumerate(items)]}
    return f'<nav class="migas envoltura" aria-label="Migas de pan"><ol>{lis}</ol></nav>', ld

# Texto de enlace descriptivo (palabra clave de la página destino) para los enlaces contextuales.
# El menú y el pie siguen usando la etiqueta corta.
ANCLA = {
    "4 canales": "Dashcam de 4 canales", "Delantera y trasera": "Dashcam delantera y trasera",
    "Visión nocturna": "Dashcam con visión nocturna", "Cámara trasera": "Cámara trasera para dashcam",
    "Modo parking": "Dashcam con modo parking", "Vandalismo": "Dashcam contra el vandalismo", "Viajes": "Dashcam para viajes",
    "Dashcam moto": "Dashcam para moto", "Dashcam camión": "Dashcam para camión", "Taxi y VTC": "Dashcam para taxi y VTC",
    "Furgoneta": "Dashcam para furgoneta", "Autocaravana": "Dashcam para autocaravana", "Autónomos": "Dashcam para autónomos",
    "Conductor novel": "Dashcam para conductor novel", "Tesla": "Dashcam de Tesla", "BYD": "Dashcam de BYD",
    "Toyota": "Dashcam para Toyota híbrido", "MG": "Dashcam para MG", "Jaecoo y Omoda": "Dashcam para Jaecoo y Omoda",
    "Viofo": "Dashcams Viofo", "70mai": "Dashcams 70mai", "Garmin": "Garmin Dash Cam", "Nextbase": "Dashcams Nextbase",
    "Xiaomi": "Dashcam Xiaomi", "Vantrue": "Dashcams Vantrue", "Osmo Dashcam": "Osmo Dashcam Pro",
    "Tarjeta SD": "Tarjeta SD para dashcam", "Tras un accidente": "Qué hacer tras un accidente grabado",
    "Grabar audio": "Dashcam y grabación de audio", "Dashcam y seguro": "Dashcam y seguro de coche",
    "¿Es legal?": "¿Es legal la dashcam en España?", "Simulador": "Simulador de dashcam", "Mejor dashcam 2027": "Mejor dashcam para coche 2027",
}
HUBS = {"coches": "coches-con-dashcam-de-serie"}   # página que agrupa su categoría


def ancla(x):
    return ANCLA.get(x["label"], x["label"])


def vecinos(lista, p, n):
    """Reparte los enlaces: cada página enlaza a las n siguientes (en círculo), no siempre a las primeras."""
    i = next((k for k, x in enumerate(lista) if x["slug"] == p["slug"]), -1)
    rot = [x for x in lista[i + 1:] + lista[:i + 1] if x["slug"] != p["slug"]]
    return rot[:n]


def relacionadas(p):
    misma = [x for x in P.values() if x["cat"] == p["cat"] and x["slug"] != p["slug"]]
    otras = []
    for cid, _ in CATEGORIAS:          # al menos un enlace a cada categoría
        if cid == p["cat"]:
            continue
        cand = [x for x in P.values() if x["cat"] == cid]
        if cand:
            ok = [x for x in cand if x["estado"] == "ok"]
            if cid in HUBS:                # el hub de la categoría, si existe
                otras.append(P[HUBS[cid]])
            elif ok:                       # si no, rotar para no concentrar el PageRank en la primera
                otras.append(ok[sum(map(ord, p["slug"])) % len(ok)])
            else:   # sin página completa: rotar para no concentrar el PageRank en la primera
                otras.append(cand[sum(map(ord, p["slug"])) % len(cand)])
    imp = [P[s] for s in IMPORTANTES if s != p["slug"] and P[s] not in misma + otras]
    lista = misma + otras + imp
    lis = "".join(f'<li><a href="{url(x["slug"])}">{esc(ancla(x))}</a></li>' for x in lista)
    return f'<section class="relacionadas" aria-labelledby="rel"><div class="envoltura"><h2 id="rel">Sigue la ruta</h2><ul>{lis}</ul></div></section>'


def parse_contenido(slug):
    f = RAIZ / "contenido" / (("portada" if slug == "" else slug.replace("/", "__")) + ".html")
    if not f.exists():
        return None
    txt = f.read_text(encoding="utf-8")
    secc = dict(re.findall(r"@@(\w+)\n(.*?)(?=\n@@\w+\n|\Z)", txt, re.S))
    faq = []
    for bloque in re.split(r"\n(?=P: )", secc.get("faq", "").strip()):
        if bloque.startswith("P: "):
            q, a = bloque[3:].split("\nR: ", 1)
            faq.append((q.strip(), a.strip()))
    secc["faq_list"] = faq
    return secc


def faq_html(faq):
    if not faq:
        return "", None
    items = "".join(f'<details><summary>{esc(q)}</summary><div><p>{a}</p></div></details>' for q, a in faq)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faq]}
    return f'<section class="faq" aria-labelledby="faq"><h2 id="faq">Preguntas frecuentes</h2>{items}</section>', ld


def articulos_html():
    if not POSTS:
        return '<p>Los primeros artículos del blog llegarán pronto. Mientras tanto, si vas a comprar, empieza por la <a href="/">comparativa de la mejor dashcam para coche</a>.</p>'
    lis = []
    for x in sorted(POSTS, key=lambda x: x["fecha"], reverse=True):
        f = f'publicado el {fecha_larga(x["fecha"])}'
        if x.get("actualizado") and x["actualizado"] != x["fecha"]:
            f = f'actualizado el {fecha_larga(x["actualizado"])}'
        lis.append(f'<li><a href="/blog/{x["slug"]}/">{esc(x["label"])}</a> <span class="fecha">· {f}</span><br>{esc(x["desc"])}</li>')
    return '<ul class="lista-articulos">' + "".join(lis) + "</ul>"


def borrador(p):
    misma = vecinos([x for x in P.values() if x["cat"] == p["cat"]], p, 6)
    enlaces = "".join(f'<li><a href="{url(x["slug"])}">{esc(ancla(x))}</a></li>' for x in misma)
    h1 = p["title"].split(" | ")[0].split(":")[0]
    return dict(clase="p-borrador", heroe=f'''<section class="heroe"><div class="envoltura">
<span class="obras">Página en preparación</span><h1 style="margin-top:14px">{esc(h1)}</h1>
<p class="entradilla">{esc(p["desc"])}</p></div></section>''',
                cuerpo=f'''<div class="envoltura contenido"><p>Estamos preparando esta guía con datos verificados. Mientras tanto, te pueden servir:</p>
<ul>{enlaces}<li><a href="/">Mejor dashcam para coche 2027</a></li><li><a href="/simulador-dashcam/">Test para elegir tu dashcam</a></li></ul></div>''', faq_list=[])


PUBLICADO = "2026-12-26"   # fecha de primera publicación de las páginas completas
LOGO = "/img/logo-mejor-dashcam.png"
OG_IMG = "/img/og-mejor-dashcam.png"
TIPO_PAGINA = {"sobre-nosotros": "AboutPage", "contacto": "ContactPage", "blog": "CollectionPage"}
# Páginas institucionales que sí se indexan (señales de confianza: autor y contacto)
INDEXABLES_LEGALES = {"sobre-nosotros", "contacto"}
LEGALES = {"aviso-legal", "privacidad", "cookies", "sobre-nosotros", "contacto"}


def texto_plano(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()


def grafo(p, heroe, cuerpo, ld_migas):
    """Datos estructurados schema.org en un solo @graph, enlazados por @id."""
    u = SITIO + url(p["slug"])
    org = {"@type": "Organization", "@id": SITIO + "/#organizacion", "name": NOMBRE, "url": SITIO + "/",
           "logo": {"@type": "ImageObject", "@id": SITIO + "/#logo", "url": SITIO + LOGO, "width": 512, "height": 512}}
    web = {"@type": "WebSite", "@id": SITIO + "/#web", "url": SITIO + "/", "name": NOMBRE, "inLanguage": "es-ES",
           "publisher": {"@id": SITIO + "/#organizacion"}}
    autor = {"@type": "Person", "@id": SITIO + "/#autor", "name": AUTOR, "url": SITIO + "/sobre-nosotros/",
             "worksFor": {"@id": SITIO + "/#organizacion"}}
    migas = dict(ld_migas); migas.pop("@context", None); migas["@id"] = u + "#migas"
    img = re.search(r'<img [^>]*src="(/img/[^"]+)"', heroe + cuerpo)
    imagen = SITIO + (img.group(1) if img else OG_IMG)
    pagina = {"@type": TIPO_PAGINA.get(p["slug"], "WebPage"), "@id": u + "#pagina", "url": u, "name": p["title"],
              "description": p["desc"], "inLanguage": "es-ES", "isPartOf": {"@id": SITIO + "/#web"},
              "breadcrumb": {"@id": u + "#migas"}, "primaryImageOfPage": {"@type": "ImageObject", "url": imagen}}
    nodos = [org, web, autor, pagina, migas]
    if p["estado"] == "ok" and p["slug"] not in LEGALES:
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", heroe, re.S)
        titular = texto_plano(h1.group(1)) if h1 else p["label"]
        modif = ACT_POST.get(p["slug"], FECHA_POST.get(p["slug"], HOY))
        pagina["dateModified"] = modif
        nodos.append({"@type": "BlogPosting" if p["slug"] in FECHA_POST else "Article", "@id": u + "#articulo",
                      "headline": titular[:110], "description": p["desc"],
                      "image": [imagen], "author": {"@id": SITIO + "/#autor"}, "publisher": {"@id": SITIO + "/#organizacion"},
                      "datePublished": FECHA_POST.get(p["slug"], PUBLICADO), "dateModified": modif, "inLanguage": "es-ES",
                      "mainEntityOfPage": {"@id": u + "#pagina"}, "isPartOf": {"@id": u + "#pagina"}})
    return {"@context": "https://schema.org", "@graph": nodos}, imagen


CAM = '<span class="cam" aria-hidden="true"><i></i></span>'
DASHI_IMG = '<img class="dashi" src="/img/dashi.svg" alt="" width="46" height="34">'


SIN_TEST = LEGALES | {"simulador-dashcam", "404"}
# Páginas donde el lector aún está eligiendo modelo: banda grande y barra fija en móvil.
# En las demás (guías informativas) solo sale el botón dentro del consejo de Dashi.
ELIGIENDO = {"", "dashcam-barata", "dashcam-sin-cables", "dashcam-delantera-y-trasera", "dashcam-360", "dashcam-4k",
             "dashcam-gps", "dashcam-wifi", "dashcam-vision-nocturna", "dashcam-moto", "dashcam-retrovisor", "dashcam-4g",
             "dashcam-taxi-vtc", "dashcam-furgoneta", "dashcam-4-canales",
             "dashcam-camion", "dashcam-autocaravana", "dashcam-vandalismo", "dashcam-viajes", "dashcam-conductor-novel", "dashcam-profesional", "dashcam-autonomos"}


def banda_test(p):
    if p["estado"] != "ok" or p["slug"] not in ELIGIENDO:
        return ""
    return ('<div class="envoltura"><a class="banda-test" href="/simulador-dashcam/">'
            '<img src="/img/dashi.svg" alt="" width="110" height="81">'
            '<span class="banda-txt"><b>¿No sabes cuál comprar?</b>Responde 3 preguntas y Dashi te dice tu dashcam ideal en 30 segundos.</span>'
            '<span class="banda-boton">Hacer el test gratis</span></a></div>')


def barra_movil(p):
    if p["estado"] != "ok" or p["slug"] not in ELIGIENDO:
        return ""
    return '<a class="barra-test" href="/simulador-dashcam/"><img src="/img/dashi.svg" alt="" width="40" height="30">¿Cuál me compro? Haz el test</a>'


def dashi_bocadillo(p):
    from dashi import DASHI
    t = DASHI.get(p["slug"])
    if not t or p["estado"] != "ok":
        return ""
    boton = "" if p["slug"] in ELIGIENDO else '<a class="dashi-test boton" href="/simulador-dashcam/">¿Aún dudas? Haz el test de Dashi</a>'
    return (f'<aside class="dashi-dice" aria-label="Consejo de Dashi"><img src="/img/dashi.svg" alt="Dashi, la mascota" width="120" height="89" loading="lazy">'
            f'<p><strong>Dashi te lo dice:</strong> {esc(t)}{boton}</p></aside>')


def pagina(p):
    c = parse_contenido(p["slug"])
    if p["estado"] in ("ok", "legal") and not c:
        raise SystemExit(f"Falta contenido/{p['slug']}")
    if not c:
        c = borrador(p)
    noindex = (p["estado"] != "ok" and p["slug"] not in INDEXABLES_LEGALES) or not INDEXAR
    nav, ld_migas = migas(p)
    faqh, ld_faq = faq_html(c.get("faq_list", []))
    lds = []
    clase = c.get("clase", "").strip() or "p-normal"
    def con_amazon(txt):
        # {AMAZON:consulta|texto}
        trozos = txt.replace("{AMAZON:", "\x00").split("\x00")
        out = trozos[0]
        for trozo in trozos[1:]:
            dentro, resto = trozo.split("}", 1)
            q, _, t = dentro.partition("|")
            out += amazon(q, t or "Ver en Amazon") + resto
        return out
    if p["slug"] in FECHA_POST:
        comprobar_articulo(p["slug"], c.get("cuerpo", ""))
        c["cuerpo"] = c["cuerpo"].replace("{FECHAS}", fechas_html(p["slug"]))
    c["cuerpo"] = cookies_ga4.politica(c.get("cuerpo", ""), GA4_ID)
    cuerpo = con_amazon(c.get("cuerpo", "")).replace("{AUTOR}", AUTOR).replace("{HOY}", HOY).replace("{EMAIL}", EMAIL).replace("{DIRECCION}", DIRECCION).replace("{NOMBRE}", NOMBRE).replace("{SITIO}", SITIO).replace("{ARTICULOS}", articulos_html())
    heroe = con_amazon(c.get("heroe", "")).replace("{AUTOR}", AUTOR).replace("{HOY}", HOY)
    g, imagen = grafo(p, heroe, cuerpo, ld_migas)
    lds = [g] + ([ld_faq] if ld_faq else [])
    if c.get("ld"):
        lds.append(json.loads(c["ld"]))
    robots = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    ld_txt = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    cuerpo = cuerpo.replace(CAM, DASHI_IMG)
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["desc"])}">
{robots}
<link rel="canonical" href="{SITIO}{url(p["slug"])}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_ES">
<meta property="og:title" content="{esc(p["title"])}"><meta property="og:description" content="{esc(p["desc"])}">
<meta property="og:url" content="{SITIO}{url(p["slug"])}"><meta property="og:site_name" content="{NOMBRE}">
<meta property="og:image" content="{imagen}"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/css/site.css">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{ld_txt}
</head>
<body class="{clase}">
<a class="saltar" href="#principal">Saltar al contenido</a>
<header class="cab"><div class="envoltura">
<a class="logo" href="/">{DASHI_IMG}{NOMBRE}</a>
<input type="checkbox" id="menu-movil"><label class="abrir-menu" for="menu-movil">Menú</label>
<nav aria-label="Principal">{menu()}</nav>
</div></header>
{nav if p['slug'] else ''}
<main id="principal">
{heroe}
{banda_test(p)}
{cuerpo}
<div class="envoltura contenido">{dashi_bocadillo(p)}{faqh}</div>
</main>
{relacionadas(p)}
{pie()}
{barra_movil(p)}
{cookies_ga4.banner(GA4_ID)}
</body>
</html>'''


def main():
    for p in P.values():
        destino = RAIZ / (p["slug"] or "") / "index.html" if p["slug"] else RAIZ / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(p), encoding="utf-8")
    ok = [p for p in P.values() if p["estado"] == "ok" or p["slug"] in INDEXABLES_LEGALES]
    (RAIZ / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"<url><loc>{SITIO}{url(p['slug'])}</loc><lastmod>{ACT_POST.get(p['slug'], FECHA_POST.get(p['slug'], HOY))}</lastmod></url>\n" for p in ok) + "</urlset>\n", encoding="utf-8")
    mapa = f"Sitemap: {SITIO}/sitemap.xml\n" if INDEXAR else ""
    (RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /herramientas/\nDisallow: /contenido/\n{mapa}", encoding="utf-8")
    # Página 404 (Cloudflare Pages sirve /404.html con estado 404)
    p404 = dict(slug="404", cat="legal", label="Página no encontrada", title=f"Página no encontrada | {NOMBRE}",
                desc="Esta dirección no existe en Mejor Dashcam.", estado="legal")
    t = pagina(p404)
    t = re.sub(r'<link rel="canonical"[^>]*>\n?', "", t)
    t = re.sub(r'<meta property="og:url"[^>]*>', "", t)
    t = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", t, flags=re.S)
    t = re.sub(r'<nav class="migas.*?</nav>', "", t, flags=re.S)
    t = re.sub(r'<section class="relacionadas".*?</section>', "", t, flags=re.S)
    (RAIZ / "404.html").write_text(t, encoding="utf-8")
    print(f"{len(P)} páginas generadas, {len(ok) if INDEXAR else 0} indexables" + ("" if INDEXAR else " (INDEXAR = False: todo en noindex)"))


if __name__ == "__main__":
    main()
