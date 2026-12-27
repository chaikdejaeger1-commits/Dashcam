"""Comprobaciones periódicas de Mejor Dashcam.

Uso:
    python3 herramientas/verificar.py maillage   -> informe de enlazado interno (sobre el HTML generado)
    python3 herramientas/verificar.py amazon     -> lista de ASIN, búsquedas y precios orientativos a verificar
    python3 herramientas/verificar.py temas      -> temas ya cubiertos (para no canibalizar con un artículo nuevo)

Ejecuta antes `python3 herramientas/build.py` para que el HTML esté al día.
"""
import re
import sys
import pathlib
from collections import defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parent.parent
P = build.P


def html_de(slug):
    f = RAIZ / slug / "index.html" if slug else RAIZ / "index.html"
    return f.read_text(encoding="utf-8")


def norm(href):
    href = href.split("#")[0].split("?")[0]
    return href.strip("/")


def existe(href):
    t = RAIZ / href.lstrip("/")
    return t.is_file() or (t / "index.html").is_file()


def maillage():
    ok = {s for s, p in P.items() if p["estado"] == "ok"}
    entrantes = defaultdict(set)      # destino -> páginas que lo enlazan desde el cuerpo
    anclas = defaultdict(set)         # texto de ancla -> destinos
    salientes = {}
    a_borrador = defaultdict(set)
    rotos = []
    grafo = defaultdict(set)
    for s in P:
        h = html_de(s)
        for m in re.finditer(r'href="(/[^"]*)"', h):
            if not existe(m.group(1).split("#")[0]):
                rotos.append((s or "/", m.group(1)))
        cuerpo = h.split('<main id="principal">', 1)[1].split("</main>", 1)[0]
        rel = re.search(r'<section class="relacionadas".*?</section>', h, re.S)
        destinos = set()
        for m in re.finditer(r'<a [^>]*href="(/[^"#]*)[^"]*"[^>]*>(.*?)</a>', cuerpo, re.S):
            d = norm(m.group(1))
            texto = re.sub(r"<[^>]+>", "", m.group(2)).strip().lower()
            if d in P and d != s:
                destinos.add(d)
                if texto:
                    anclas[texto].add(d)
        salientes[s] = destinos
        for d in destinos:
            grafo[s].add(d)
            if s in ok:
                entrantes[d].add(s)
                if d not in ok and P[d]["estado"] == "borrador":
                    a_borrador[d].add(s or "/")
        if rel:
            for m in re.finditer(r'href="(/[^"#]*)', rel.group(0)):
                d = norm(m.group(1))
                if d in P:
                    grafo[s].add(d)

    # PageRank simple (cuerpo + bloque «Sigue la ruta»; sin menú ni pie, que son iguales en todas)
    n = len(P)
    pr = {s: 1 / n for s in P}
    for _ in range(40):
        nuevo = {s: 0.15 / n for s in P}
        for s in P:
            out = grafo[s] or set(P)
            for d in out:
                nuevo[d] += 0.85 * pr[s] / len(out)
        pr = nuevo
    ranking = sorted(P, key=lambda s: -pr[s])

    print("# Informe de enlazado interno\n")
    print(f"Páginas completas: {len(ok)} de {len(P)}\n")
    print("## 1. Enlaces rotos")
    print("\n".join(f"- {a} -> {b}" for a, b in rotos) or "- Ninguno")
    print("\n## 2. Páginas completas sin enlaces desde el cuerpo de otra página")
    huerf = [s or "/" for s in ok if s and not entrantes[s] and P[s]["estado"] == "ok"]
    print("\n".join(f"- /{s}/" for s in huerf) or "- Ninguna")
    print("\n## 3. Páginas importantes y sus enlaces desde el cuerpo (objetivo: 5 o más)")
    for s in build.IMPORTANTES:
        n_in = len(entrantes[s])
        marca = "OK" if n_in >= 5 else "POCOS"
        print(f"- /{s}{'/' if s else ''}: {n_in} ({marca})")
    print("\n## 4. Enlaces desde páginas completas hacia borradores (contenido aún vacío)")
    print("\n".join(f"- /{d}/ recibe enlaces de: {', '.join(sorted(v))}" for d, v in sorted(a_borrador.items())) or "- Ninguno")
    print("\n## 5. Misma ancla hacia páginas distintas (posible canibalización)")
    dup = {t: d for t, d in anclas.items() if len(d) > 1 and len(t) > 3 and not t.startswith("ver")}
    print("\n".join(f"- «{t}» -> {', '.join('/' + x + '/' for x in sorted(d))}" for t, d in sorted(dup.items())) or "- Ninguna")
    print("\n## 6. Páginas completas con menos de 2 enlaces internos en el cuerpo")
    pocos = [s for s in ok if len(salientes.get(s, ())) < 2 and P[s]["estado"] == "ok"]
    print("\n".join(f"- /{s}{'/' if s else ''}: {len(salientes.get(s, ()))}" for s in pocos) or "- Ninguna")
    print("\n## 7. Bloque «Sigue la ruta»: categorías sin enlace")
    faltan = []
    for s in P:
        cats = {P[d]["cat"] for d in grafo[s] if d in P} | {P[s]["cat"]}
        f = [c for c, _ in build.CATEGORIAS if c not in cats]
        if f:
            faltan.append(f"- /{s}/: {', '.join(f)}")
    print("\n".join(faltan) or "- Todas las páginas enlazan a todas las categorías")
    print("\n## 8. PageRank interno (top 15)")
    for s in ranking[:15]:
        print(f"- {pr[s]*100:.2f} % · /{s}{'/' if s else ''} · {P[s]['estado']}")
    print("\n## 9. Borradores con más PageRank que alguna página importante")
    min_imp = min(pr[s] for s in build.IMPORTANTES)
    alto = [s for s in P if P[s]["estado"] == "borrador" and pr[s] > min_imp]
    print("\n".join(f"- /{s}/ ({pr[s]*100:.2f} %)" for s in alto) or "- Ninguno")


def temas():
    """Mots-clés et sujets déjà couverts, pour éviter la cannibalisation des nouveaux articles."""
    print("# Sujets déjà couverts\n")
    print("| URL | État | Title | H1 |\n|---|---|---|---|")
    for s, p in P.items():
        h = html_de(s)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
        h1 = re.sub(r"<[^>]+>", "", h1.group(1)).strip() if h1 else ""
        print(f"| /{s}{'/' if s else ''} | {p['estado']} | {p['title']} | {h1} |")
    import blog_posts
    print("\n## Mots-clés principaux des articles de blog")
    for x in blog_posts.POSTS:
        print(f"- {x.get('keyword', '?')} -> /blog/{x['slug']}/ ({x['fecha']})")


def amazon():
    usos = defaultdict(set)
    busquedas = defaultdict(set)
    for s in P:
        h = html_de(s)
        for m in re.finditer(r'href="https://www\.amazon\.es/dp/([A-Z0-9]{10})', h):
            usos[m.group(1)].add(s or "/")
        for m in re.finditer(r'href="https://www\.amazon\.es/s\?k=([^&"]+)', h):
            busquedas[m.group(1).replace("+", " ")].add(s or "/")
    nombres = defaultdict(set)
    for q, a in build.ASIN.items():
        nombres[a].add(q)
    print("# Enlaces Amazon a verificar\n")
    print("## Fichas de producto (ASIN)")
    print("| ASIN | Producto | Páginas |\n|---|---|---|")
    for a in sorted(usos):
        print(f"| {a} | {' / '.join(sorted(nombres.get(a, {'?'})))} | {len(usos[a])}: {', '.join(sorted(usos[a]))[:120]} |")
    print("\n## Enlaces que siguen siendo búsquedas (sin ficha encontrada)")
    for q in sorted(busquedas):
        print(f"- {q} ({len(busquedas[q])} páginas)")
    print("\n## Precios orientativos del simulador")
    sim = (RAIZ / "contenido" / "simulador-dashcam.html").read_text(encoding="utf-8")
    tramos = {"bajo": "hasta unos 130 €", "medio": "de 130 a 200 €", "alto": "más de 200 €"}
    print("Tramos del test: " + ", ".join(f"{k} = {v}" for k, v in tramos.items()))
    for bloque in re.findall(r'<div class="sim-res" id="r-([a-z0-9]+)">(.*?)</div>', sim, re.S):
        rid, txt = bloque
        nombre = re.search(r'<b>(.*?)</b>', txt)
        precio = re.search(r'Precio orientativo: <strong>(.*?)</strong>', txt)
        q = re.search(r'\{AMAZON:([^|]+)\|', txt)
        print(f"- r-{rid}: {nombre.group(1) if nombre else '?'} · {precio.group(1) if precio else 'sin precio'} · "
              f"ASIN {build.ASIN.get(q.group(1).strip(), 'búsqueda') if q else '-'}")
    print("\nCombinaciones (vehículo/uso/presupuesto -> resultado): ver la función `elegir` del generador del simulador "
          "y la tabla «Cómo decide Dashi» en contenido/simulador-dashcam.html.")


if __name__ == "__main__":
    {"maillage": maillage, "amazon": amazon, "temas": temas}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: print(__doc__))()
