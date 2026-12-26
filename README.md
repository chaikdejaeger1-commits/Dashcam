# Mejor Dashcam : site de dashcams (España), mejor-dashcam.es

Site statique HTML/CSS, sans JavaScript, prêt pour Cloudflare Pages.

## Structure
- `contenido/` : texte des pages rédigées (une par fichier, sections `@@heroe`, `@@cuerpo`, `@@faq`).
- `herramientas/build.py` : liste de toutes les pages (titres SEO, descriptions, menu) et génération.
- `css/site.css` : styles communs + un style par type de page.
- Les dossiers `/<page>/index.html` sont générés : ne pas les modifier à la main.

## Regénérer le site
```
python3 herramientas/build.py
```

## À changer avant la mise en ligne
1. `SITIO` dans `build.py` : ton vrai domaine (URL canoniques et sitemap).
2. `AMAZON_TAG` : ton identifiant Amazon Afiliados (provisoire : `mejordashcam-21`).
3. `AUTOR` : ton nom, et les blocs auteur dans `contenido/`.
4. Les pages légales (aviso legal, privacidad, cookies) sont encore vides.

## Indexation
Seules les pages complètes sont en `index` et dans `sitemap.xml`. Les pages en préparation sont en `noindex,follow`.
Pour publier une page : écrire `contenido/<slug>.html`, passer son état à `"ok"` dans `PAGINAS`, relancer le build.

## Cloudflare Pages
Connecter ce dépôt, framework « None », commande de build vide, dossier de sortie `/`.

## Avant le lancement
- `INDEXAR = False` dans `herramientas/build.py` : tout le site est en noindex et le robots.txt ne cite pas le sitemap. Le jour du lancement, passe-le à `True` et relance le build.
- L'e-mail de contact se lit dans la variable d'environnement `CONTACTO_EMAIL` au moment du build.
