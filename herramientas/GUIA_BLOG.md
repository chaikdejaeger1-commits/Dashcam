# Guide de rédaction du blog — Mejor Dashcam

Ce guide est la référence de l'agent blog. Le site est en espagnol (Espagne), les rapports en français.

## 1. Choisir le sujet (export Semrush + plan éditorial)

Deux sources, dans cet ordre : l'export Semrush le plus récent, puis le plan `herramientas/PLAN_BLOG.md` (sujets classés A, B, C, avec la page à ne pas cannibaliser pour chacun). Lis le plan à chaque passage : il liste aussi les questions déjà couvertes par des pages.

1. Prends le CSV le plus récent de `datos/semrush/`. Ignore les mots-clés déjà présents dans `datos/semrush/utilizadas.csv`.
2. Garde seulement les mots-clés à intention **informationnelle** (colonne Intent contenant « Informational ») ou les questions (qué, cómo, cuánto, por qué, se puede, es legal…). Les intentions commerciales (mejor, comprar, precio, marque + modèle) relèvent des pages catégories, pas du blog.
3. Lance `python3 herramientas/verificar.py temas`. **Écarte tout mot-clé déjà couvert** par une page ou un article existant (même sujet, même intention, synonyme ou reformulation). Exemple : « es legal la dashcam » appartient à /dashcam-legal-espana/ ; « cuánto graba una tarjeta de 128 GB » appartient à /tarjeta-sd-dashcam/.
4. Parmi les candidats restants, choisis le meilleur rapport volume / difficulté (KD faible), lié aux dashcams en Espagne. Regroupe les variantes d'un même sujet dans un seul article (une seule intention par article).
5. Si aucun mot-clé de l'export ne passe ces filtres, prends le premier sujet `pendiente` du plan (A, puis B, puis C) et applique-lui les mêmes vérifications.
6. Si aucun sujet ne passe, n'écris rien et dis-le dans ton rapport.
7. Après publication, passe le sujet en `publicado (AAAA-MM-JJ)` dans le plan. Un sujet écarté pour cannibalisation passe en `descartado` avec la raison.

## 2. Vérifier l'information

- Chaque fait (loi, chiffre, caractéristique, prix) vient d'une source trouvée par recherche web, de préférence officielle (BOE, DGT, AEPD, fabricant). Rien de mémoire, rien d'inventé.
- Si une information n'est pas vérifiable, ne l'écris pas.
- Les prix ne s'écrivent qu'en fourchette indicative (« unos 100-130 € ») et seulement s'ils sont visibles sur amazon.es dans les résultats de recherche.
- Les produits recommandés doivent avoir une fiche amazon.es : ajoute leur ASIN dans le dictionnaire `ASIN` de `herramientas/build.py` (vérifié par recherche limitée à amazon.es) et utilise `{AMAZON:<clé du dictionnaire>|texte du bouton}`.

## 3. Écrire l'article

Fichiers à créer ou modifier :
- `herramientas/blog_posts.py` : ajoute une entrée à la fin de `POSTS` : `slug`, `label` (ancre courte), `title` (≤ 60 caractères, aligné sur l'intention, avec 2027 si pertinent), `desc` (≤ 155 caractères), `fecha` (AAAA-MM-JJ du jour de publication, ne change plus jamais ensuite), `keyword`, `volumen`.
- `contenido/blog__<slug>.html` : **pars toujours de `herramientas/plantilla_articulo.html`** (copie-la puis remplace le texte). Sections `@@clase` (`p-articulo`), `@@heroe`, `@@cuerpo`, `@@faq`.

**URL (slug) : jamais de date, d'année ni de mois** (ni « 2027 », ni « 2026-12 », ni « enero »…). Le slug reste valable des années ; l'année peut figurer dans le title, pas dans l'URL. Le build refuse un slug daté.

Structure obligatoire du corps, dans cet ordre (le build s'arrête avec une erreur si un élément manque) :
1. `aviso-afiliado` (si l'article a des liens Amazon).
2. `{FECHAS}` : la ligne de dates est générée automatiquement. N'écris jamais la date à la main et n'utilise pas `{HOY}` dans un article.
3. Le bloc **En resumen** (le TL;DR) : `<div class="dashcam en-resumen"><div class="resumen" data-hud="RESUMEN · 2027"><h2>En resumen</h2><ul>…</ul></div></div>`, avant le premier `<h2>` de contenu. 3 à 5 puces : la réponse directe à la question, le chiffre ou le réglage clé, l'erreur à éviter, le prochain pas. Quelqu'un qui ne lit que ce bloc doit avoir sa réponse.
4. Les sections `<h2>`, puis l'encadré `autor` et la liste `fuentes`.

Contenu « chunkable » (obligatoire) : chaque section doit pouvoir être lue seule et reprise telle quelle par Google ou une IA. Concrètement :
- un `<h2>` par sous-question, formulé comme la question que se pose le lecteur quand c'est naturel. La plupart des `<h2>` reprennent le sujet de l'article (mot-clé principal ou une variante proche), jamais le mot-clé principal d'une autre page ; pas d'intertitre vague du type « Lo esencial », « Las tres, analizadas » ou « Según tu caso » sans le sujet ;
- la réponse dans la première phrase de la section, le détail ensuite ;
- paragraphes de 2 à 4 phrases maximum ;
- au moins un tableau (`<div class="envoltura"><div class="tabla"><table>…`) **et** au moins une liste à puces ou numérotée en dehors du résumé ; les étapes toujours en liste numérotée (`<ol>`) ;
- les chiffres dans les tableaux plutôt que noyés dans le texte.

- `herramientas/dashi.py` : un conseil de Dashi propre à l'article (clé `blog/<slug>`).
- Ajoute la ligne `keyword,blog/<slug>,date` à `datos/semrush/utilizadas.csv`.

Règles de contenu :
- 900 à 1 600 mots utiles, en espagnol d'Espagne naturel. Pas de remplissage, pas de formules creuses, pas de « en conclusión », pas d'emojis.
- Informations de niche et conseils concrets qui ajoutent de la valeur par rapport aux pages existantes.
- FAQ de 4 à 5 questions **sur le sujet précis de l'article** uniquement.
- Pas de JavaScript.
- Maillage : au moins 3 liens internes dans le corps, vers les pages les plus pertinentes (dont au moins une page importante ou une catégorie), avec des ancres naturelles qui ne reprennent jamais le mot-clé principal d'une autre page que la cible. Un lien vers `/simulador-dashcam/` si le lecteur peut être en phase de choix.
- Ajoute aussi 1 ou 2 liens **vers** le nouvel article depuis des pages existantes proches (une phrase naturelle avant l'encadré `autor`).

## 3 bis. Modifier un article déjà publié

Quand tu changes le contenu d'un article existant (information corrigée, prix, section ajoutée, lien remplacé), ajoute ou mets à jour `actualizado="AAAA-MM-JJ"` (date du jour) dans son entrée de `POSTS`. Ne touche jamais à `fecha`. La page affiche alors « Actualizado el … · Publicado el … », et `dateModified` du JSON-LD et le `lastmod` du sitemap suivent. Une simple correction de faute de frappe ne change pas la date. Vérifie que le bloc En resumen reflète toujours le contenu modifié.

## 4. Contrôler puis publier

1. `python3 herramientas/build.py`
2. `python3 herramientas/verificar.py maillage` : aucun lien cassé, aucune page orpheline (le nouvel article doit recevoir des liens).
3. Vérifie dans le HTML généré : la ligne « Publicado el » (et « Actualizado el » si besoin) est présente, le bloc En resumen s'affiche avant la première section, un seul `<h1>`, JSON-LD valide (json.loads de chaque bloc `application/ld+json`), aucun `{AMAZON`, `{AUTOR`, `{HOY` restant, titre unique, l'article apparaît dans `/blog/` et dans `sitemap.xml`.
4. Commit sur main (`git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -m "Blog: <titre>"`) et `git push origin main`.
5. Écris le rapport `rapports/blog-AAAA-MM-JJ.md` sur la branche `rapports` : sujet choisi et pourquoi (volume, KD, intention), mots-clés écartés pour cannibalisation, URL, hash du commit, sources utilisées.
