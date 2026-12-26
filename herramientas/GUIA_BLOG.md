# Guide de rédaction du blog — Mejor Dashcam

Ce guide est la référence de l'agent blog. Le site est en espagnol (Espagne), les rapports en français.

## 1. Choisir le sujet (export Semrush)

1. Prends le CSV le plus récent de `datos/semrush/`. Ignore les mots-clés déjà présents dans `datos/semrush/utilizadas.csv`.
2. Garde seulement les mots-clés à intention **informationnelle** (colonne Intent contenant « Informational ») ou les questions (qué, cómo, cuánto, por qué, se puede, es legal…). Les intentions commerciales (mejor, comprar, precio, marque + modèle) relèvent des pages catégories, pas du blog.
3. Lance `python3 herramientas/verificar.py temas`. **Écarte tout mot-clé déjà couvert** par une page ou un article existant (même sujet, même intention, synonyme ou reformulation). Exemple : « es legal la dashcam » appartient à /dashcam-legal-espana/ ; « cuánto graba una tarjeta de 128 GB » appartient à /tarjeta-sd-dashcam/.
4. Parmi les candidats restants, choisis le meilleur rapport volume / difficulté (KD faible), lié aux dashcams en Espagne. Regroupe les variantes d'un même sujet dans un seul article (une seule intention par article).
5. Si aucun sujet ne passe ces filtres, n'écris rien et dis-le dans ton rapport.

## 2. Vérifier l'information

- Chaque fait (loi, chiffre, caractéristique, prix) vient d'une source trouvée par recherche web, de préférence officielle (BOE, DGT, AEPD, fabricant). Rien de mémoire, rien d'inventé.
- Si une information n'est pas vérifiable, ne l'écris pas.
- Les prix ne s'écrivent qu'en fourchette indicative (« unos 100-130 € ») et seulement s'ils sont visibles sur amazon.es dans les résultats de recherche.
- Les produits recommandés doivent avoir une fiche amazon.es : ajoute leur ASIN dans le dictionnaire `ASIN` de `herramientas/build.py` (vérifié par recherche limitée à amazon.es) et utilise `{AMAZON:<clé du dictionnaire>|texte du bouton}`.

## 3. Écrire l'article

Fichiers à créer ou modifier :
- `herramientas/blog_posts.py` : ajoute une entrée à la fin de `POSTS` : `slug`, `label` (ancre courte), `title` (≤ 60 caractères, aligné sur l'intention, avec 2027 si pertinent), `desc` (≤ 155 caractères), `fecha` (AAAA-MM-JJ du jour), `keyword`, `volumen`.
- `contenido/blog__<slug>.html` : sections `@@clase` (`p-articulo`), `@@heroe`, `@@cuerpo`, `@@faq`. Copie la structure d'une page existante (par exemple `contenido/dashcam-grabar-audio.html`) : `<section class="heroe">` avec `<span class="cartel">Blog · 2027</span>` et un seul `<h1>`, puis dans le corps : `aviso-afiliado` (si liens Amazon), `actualizado` avec `{HOY}` et `{AUTOR}`, bloc « Lo esencial », sections `<h2>`, au moins un tableau ou une liste, encadré `autor`, liste `fuentes`.
- `herramientas/dashi.py` : un conseil de Dashi propre à l'article (clé `blog/<slug>`).
- Ajoute la ligne `keyword,blog/<slug>,date` à `datos/semrush/utilizadas.csv`.

Règles de contenu :
- 900 à 1 600 mots utiles, en espagnol d'Espagne naturel. Pas de remplissage, pas de formules creuses, pas de « en conclusión », pas d'emojis.
- Informations de niche et conseils concrets qui ajoutent de la valeur par rapport aux pages existantes.
- FAQ de 4 à 5 questions **sur le sujet précis de l'article** uniquement.
- Pas de JavaScript.
- Maillage : au moins 3 liens internes dans le corps, vers les pages les plus pertinentes (dont au moins une page importante ou une catégorie), avec des ancres naturelles qui ne reprennent jamais le mot-clé principal d'une autre page que la cible. Un lien vers `/simulador-dashcam/` si le lecteur peut être en phase de choix.
- Ajoute aussi 1 ou 2 liens **vers** le nouvel article depuis des pages existantes proches (une phrase naturelle avant l'encadré `autor`).

## 4. Contrôler puis publier

1. `python3 herramientas/build.py`
2. `python3 herramientas/verificar.py maillage` : aucun lien cassé, aucune page orpheline (le nouvel article doit recevoir des liens).
3. Vérifie dans le HTML généré : un seul `<h1>`, JSON-LD valide (json.loads de chaque bloc `application/ld+json`), aucun `{AMAZON`, `{AUTOR`, `{HOY` restant, titre unique, l'article apparaît dans `/blog/` et dans `sitemap.xml`.
4. Commit sur main (`git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -m "Blog: <titre>"`) et `git push origin main`.
5. Écris le rapport `rapports/blog-AAAA-MM-JJ.md` sur la branche `rapports` : sujet choisi et pourquoi (volume, KD, intention), mots-clés écartés pour cannibalisation, URL, hash du commit, sources utilisées.
