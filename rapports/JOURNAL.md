# Journal de la tête du site

## 2026-12-29 (premier passage)
- Rapports reçus : blog-2026-12-27, blog-2026-12-28, amazon-2026-12-29, maillage-2026-12-29. Aucun manquant.
- Articles vérifiés : /blog/dashcam-itv/ et /blog/dashcam-no-graba/ — sur main, dans blog_posts.py, build OK, /blog/ et sitemap OK, 1 h1, JSON-LD valide (BlogPosting), aucun marqueur, titres uniques, liens entrants (2 pages + blog) et ≥3 liens internes, pas de cannibalisation (verificar temas). Faits revérifiés : campo de visión mínimo (30 cm de part et d'autre de l'axe du volant, manuel ITV), DG = taller + retour en 2 mois en général (TÜV SÜD, manuel), A229 Pro 5 V/2 A, supercondensateur, -20 à 65 °C (viofo.com). En ligne : non vérifié (WebFetch bloqué par une demande d'autorisation sans réponse).
- Retenu et corrigé (commit 0434ecf sur main) :
  - build.py relacionadas() : hub de catégorie sinon rotation, au lieu de la 1re page (PageRank : tesla/viofo/profesional ne sont plus au niveau de l'accueil).
  - Liens vers /marcas/70mai/, /marcas/garmin/, /marcas/vantrue/ (accueil), /marcas/viofo/a229-pro/ et /marcas/garmin/ (blog no-graba), /marcas/vantrue/ (furgoneta), /marcas/nextbase/ (seguro).
  - /dashcam-retrovisor/ lié depuis /dashcam-delantera-y-trasera/ ; accueil lié depuis /dashcam-wifi/ et /dashcam-gps/.
  - Blog ITV : délai de 2 mois après un défaut grave, inspection négative = pas de circulation par ses propres moyens.
  - Samsung BAR Plus 256GB : ASIN B07CVCSTFT introuvable → lien de recherche.
- Écarté : tranches du simulateur (la définition du site, bajo ≤ 130 €, fait foi ; la consigne de l'agent Amazon est à aligner), mention VSYSTO pour moto+medio (pas une erreur), retrait du bouton simulateur sur guides/articles (contraire à « simulateur souvent atteignable »), nouveaux ASIN Samsung PRO Endurance / Viofo T330 / Wolfbox G840H et B07CVFL98M (non confirmés sur amazon.es), lien retrovisor dans l'article ITV, variation des ancres (à faire au fil des retouches).
- En attente : confirmer les ASIN ci-dessus ; vérifier que le site déployé suit main ; aucun prix Amazon vérifiable par l'agent (amazon.es inaccessible).
