# Plan éditorial du blog — Mejor Dashcam

Référence de l'agent blog pour choisir ses sujets, avec `GUIA_BLOG.md` (règles d'écriture).
Créé le 26/12/2026 à partir de l'export Semrush `datos/semrush/dashcam_broad-match_es_2026-12-26.csv` et des questions que se posent les conducteurs en Espagne.

## Ce que dit l'export du 26/12/2026

- 414 mots-clés, dont 54 avec du volume (800 recherches/mois au total). Base Espagne, mais graine « dashcam » en requête large : la plupart des mots-clés sont en anglais, allemand ou néerlandais.
- Les 19 mots-clés en espagnol sont **tous déjà couverts** : « es legal… » → `/dashcam-legal-espana/`, « qué es una dashcam » → `/que-es-una-dashcam/`, « mejor dashcam para camiones » → `/dashcam-camion/`. Aucun article de blog à écrire dessus.
- Les questions anglaises servent d'inspiration : on les transpose en espagnol d'Espagne, avec un angle local (DGT, ITV, cambio de hora, climat, marques vendues sur amazon.es).
- Conseil pour le prochain export : Keyword Magic Tool, base **ES**, graines « cámara coche », « cámara para coche », « cámara salpicadero », « grabadora coche » et « dashcam », filtre **Questions**, langue espagnole.

## Comment utiliser ce plan

1. Prends d'abord un mot-clé de l'export Semrush le plus récent s'il passe les filtres de `GUIA_BLOG.md`. Sinon, prends le premier sujet `pendiente` de priorité A ci-dessous, puis B, puis C.
2. Avant d'écrire, relis la colonne « Ne pas cannibaliser » et lance `python3 herramientas/verificar.py temas`. Pour un sujet marqué ⚠️, lis les H2 et la FAQ de la page citée : si l'article répéterait plus de la moitié de son contenu, passe ce sujet en `descartado` avec la raison et prends le suivant.
3. L'angle indiqué est un point de départ, pas un fait vérifié : chaque information doit être recherchée et sourcée (section 2 du guide).
4. Une fois publié, passe le sujet en `publicado (AAAA-MM-JJ)` et ajoute son mot-clé dans `datos/semrush/utilizadas.csv`.
5. Tu peux ajouter de nouveaux sujets en bas du tableau (même format), uniquement des questions informationnelles qu'aucune page ne traite.

## Sujets

Légende priorité : A = question fréquente et angle espagnol fort ; B = bon sujet mais proche d'une page existante (⚠️ vérifier) ; C = sujet de complément.

| # | Prio | Slug proposé | Mot-clé principal (ES) | Variantes à regrouper | Angle de niche | Liens à faire | Ne pas cannibaliser | Estado |
|---|---|---|---|---|---|---|---|---|
| 1 | A | dashcam-itv | dashcam ITV | pasar la ITV con dashcam, me suspenden la ITV por la dashcam | Ce que dit le Manual de procedimiento de inspección des ITV sur les objets dans le champ de vision du pare-brise ; faut-il la démonter ; le support et le câble | instalar-dashcam, dashcam-legal-espana | dashcam-legal-espana (DGT/AEPD, pas l'ITV) | publicado (2026-12-27) |
| 2 | A | cambiar-hora-dashcam | cambiar la hora de la dashcam | poner la hora dashcam, dashcam hora mal, cambio de hora marzo octubre | Changement d'heure en Espagne (dernier dimanche de mars et d'octobre), fuseau GMT+1/+2, Canaries GMT+0, synchronisation GPS ou app selon la marque ; pourquoi une heure fausse fragilise une preuve | dashcam-gps, dashcam-accidente, marcas/viofo/a229-pro | dashcam-gps (choix d'achat) | publicado (2026-12-31) |
| 3 | A | dashcam-no-graba | mi dashcam no graba | dashcam se apaga sola, se reinicia, se queda colgada, tarjeta llena | Causes classées : carte saturée de fichiers verrouillés par le G-sensor, carte non endurance, alimentation insuffisante (adaptateur < 2 A), chaleur, batterie interne gonflée, firmware ; tableau symptôme → cause → solution | tarjeta-sd-dashcam, app-dashcam, instalar-dashcam | tarjeta-sd-dashcam (choix de carte), app-dashcam (problèmes d'app et de wifi) | publicado (2026-12-28) |
| 4 | A | supercondensador-o-bateria | dashcam supercondensador o batería | qué es supercondensador dashcam, batería dashcam se hincha | Températures de fonctionnement données par les fabricants, le coche au soleil en été en Espagne, durée de vie, ce que perd un modèle à supercondensateur (pas de vidéo après coupure longue) | dashcam-viajes, dashcam-barata, simulador-dashcam | dashcam-viajes (section chaleur : la citer, ne pas la refaire) | pendiente |
| 5 | A | gopro-como-dashcam | usar GoPro como dashcam | móvil o GoPro como dashcam, cámara deportiva en el coche | Ce qui manque à une GoPro : démarrage automatique, enregistrement en boucle (Looping), surchauffe, batterie sur secteur ; quand ça dépanne quand même | que-es-una-dashcam, dashcam-barata, simulador-dashcam | que-es-una-dashcam (section « Dashcam frente a otras cámaras » : approfondir, pas copier) | pendiente |
| 6 | A | movil-como-dashcam | usar el móvil como dashcam | app para usar el móvil de dashcam, móvil viejo como dashcam | Apps existantes, chauffe et batterie, support et règle DGT sur l'usage du téléphone, stockage ; comparaison honnête avec une dashcam barata | dashcam-barata, dashcam-legal-espana | app-dashcam (app de la dashcam, pas du téléphone) | pendiente |
| 7 | A | quitar-dashcam-parabrisas | quitar la dashcam del parabrisas | quitar adhesivo dashcam, despegar soporte, restos de pegamento | Méthode chaleur + fil nylon, produits sûrs sur le verre, attention à la zone sérigraphiée et au capteur de pluie, rendre un coche de renting ou le vendre ; poser un adhésif de rechange 3M | instalar-dashcam, dashcam-viajes | instalar-dashcam (pose, pas dépose) | pendiente |
| 8 | A | dashcam-interferencias-radio | dashcam interferencias radio | dashcam ruido radio, dashcam interfiere DAB, pierde emisoras | Origine (convertisseurs USB bas de gamme, câble non blindé), DAB+ plus sensible, solutions : ferrite, kit de câblage fixe de qualité, éloigner le câble de l'antenne du pare-brise | instalar-dashcam, dashcam-barata | dashcam-retrovisor (ne pas reparler du choix rétroviseur) | pendiente |
| 9 | A | ver-videos-dashcam-ordenador | ver vídeos de la dashcam en el ordenador | abrir vídeos dashcam en PC, Mac, ver ruta GPS en el mapa | Formats MP4/TS, codec H.265 (HEVC) et l'extension Windows, lecteurs officiels des marques, lecteurs avec carte GPS, lecteur de carte microSD | dashcam-gps, tarjeta-sd-dashcam, dashcam-accidente | dashcam-accidente (garder et remettre une vidéo), app-dashcam (téléphone) | pendiente |
| 10 | A | avisador-radares-dashcam | dashcam con avisador de radares | dashcam radar fijo aviso, es legal avisador radares dashcam | Différence légale en Espagne entre détecteur (interdit) et avertisseur de radars fixes (autorisé), modèles qui l'intègrent, mise à jour de la base | dashcam-gps, dashcam-legal-espana | dashcam-gps (n'en faire qu'un lien) | pendiente |
| 11 | A | vida-util-dashcam | cuánto dura una dashcam | vida útil dashcam, cada cuánto cambiar la dashcam | Ce qui casse en premier (batterie, carte, support, connecteur), garanties Amazon/fabricant en Espagne, signes d'usure, recyclage (punto limpio) | tarjeta-sd-dashcam, simulador-dashcam | tarjeta-sd-dashcam (usure de la carte seulement en lien) | pendiente |
| 12 | A | historia-dashcam-rusia | por qué en Rusia todos llevan dashcam | historia de la dashcam, cuándo se inventó | Origine (caméras de police, années 2000), raisons russes (fraude à l'assurance, justice), le météore de Tcheliabinsk 2013, arrivée en Espagne | que-es-una-dashcam, dashcam-y-seguro-coche | que-es-una-dashcam | pendiente |
| 13 | B | testigo-accidente-dashcam | grabé un accidente de otro | ser testigo con la dashcam, entregar vídeo de un accidente ajeno | Que faire quand on n'est pas impliqué : sauvegarder, contacter Guardia Civil ou Policía Local, ne pas publier ; ⚠️ | dashcam-accidente, dashcam-legal-espana | dashcam-accidente (son propre accident), dashcam-legal-espana | pendiente |
| 14 | B | denunciar-con-dashcam | denunciar a otro conductor con dashcam | denunciar infracción con vídeo, conductor temerario | Démarche de dénonciation d'une infraction sans accident, valeur de la vidéo, limites ; ⚠️ la FAQ de dashcam-legal-espana répond déjà à « entregar el vídeo a la policía » | dashcam-legal-espana | dashcam-legal-espana | pendiente |
| 15 | B | starvis-que-es | qué es STARVIS | STARVIS 2 diferencia, sensor IMX dashcam | Explication des générations de capteurs Sony et des références vues dans les fiches (IMX675, IMX678…) ; ⚠️ pas de classement des meilleures dashcams de nuit | dashcam-vision-nocturna, dashcam-4k | dashcam-vision-nocturna (section capteur) | pendiente |
| 16 | B | filtro-cpl-dashcam | filtro CPL dashcam | polarizador dashcam sirve, cómo girar el CPL | Reflets du tableau de bord, comment le régler, perte de lumière la nuit ; ⚠️ vision-nocturna a une FAQ sur le CPL de nuit | dashcam-vision-nocturna, dashcam-4k | dashcam-vision-nocturna | pendiente |
| 17 | B | cuanto-cuesta-dashcam | cuánto cuesta una dashcam | precio dashcam, cuánto cuesta instalar una dashcam en un taller | Fourchettes par catégorie et coût d'une pose en atelier ; ⚠️ ne pas recommander de modèles bon marché (c'est dashcam-barata) | dashcam-barata, instalar-dashcam, simulador-dashcam | dashcam-barata, instalar-dashcam (« ¿Lo hago yo o lo llevo al taller? ») | pendiente |
| 18 | B | glosario-dashcam | términos de una dashcam | qué significa G-sensor, WDR, bitrate, grabación en bucle | Glossaire A-Z, une définition courte par terme et un lien vers la page qui l'approfondit ; ⚠️ que-es-una-dashcam a une section « Partes de una dashcam » | que-es-una-dashcam, tarjeta-sd-dashcam, dashcam-modo-parking | que-es-una-dashcam | pendiente |
| 19 | B | dashcam-con-pantalla-o-sin-pantalla | dashcam con pantalla o sin pantalla | merece la pena la pantalla en la dashcam | Discrétion contre les vols, réglage sans téléphone, champ de vision, distraction ; ⚠️ rester informationnel, pas de comparatif de modèles | dashcam-wifi, app-dashcam, simulador-dashcam | dashcam-wifi | pendiente |
| 20 | B | camara-empresa-trabajador | me graban con la dashcam del coche de empresa | puede mi empresa grabarme en el coche | Point de vue du salarié : information obligatoire, art. 89 et 90 LOPDGDD, ce que l'employeur peut ou non faire ; ⚠️ dashcam-autonomos traite le point de vue de l'employeur | dashcam-autonomos, dashcam-grabar-audio | dashcam-autonomos | pendiente |
| 21 | C | coche-segunda-mano-dashcam | coche de segunda mano con dashcam | vender el coche con la dashcam, borrar los vídeos | Données personnelles sur la carte et dans l'app, réinitialiser, que faire du câblage fixe, valeur ajoutée à la revente | instalar-dashcam, tarjeta-sd-dashcam | — | pendiente |
| 22 | C | dashcam-invierno | dashcam con frío | dashcam no enciende con frío, vaho en el parabrisas | Températures basses (montagne, Burgos, Teruel), buée et dégivrage, batterie lithium par temps froid | supercondensador-o-bateria (si publié), dashcam-modo-parking | dashcam-viajes (chaleur) | pendiente |

## Sujets écartés (déjà couverts)

Ces questions de l'export ont déjà une page : ne pas écrire d'article, seulement faire un lien si besoin.

| Question | Page qui la couvre |
|---|---|
| es legal llevar una dashcam en España, puede usarse en tu contra, vale como prueba, publicar un vídeo, pixelar | /dashcam-legal-espana/ |
| qué es una dashcam, para qué sirve, graba siempre | /que-es-una-dashcam/ |
| dónde poner la dashcam, cómo instalarla, esconder el cable, qué fusible usar | /instalar-dashcam/ |
| graba con el coche apagado, gasta batería, se descarga la batería | /dashcam-modo-parking/ |
| graba audio | /dashcam-grabar-audio/ |
| formatear la tarjeta, qué tarjeta, cuánto graba, cuánto tiempo guarda | /tarjeta-sd-dashcam/ |
| actualizar el firmware, ver la dashcam en el móvil | /app-dashcam/ |
| enviar el vídeo por WhatsApp, guardar el vídeo de un accidente | /dashcam-accidente/ |
| rebaja el seguro, descuento de las aseguradoras | /dashcam-y-seguro-coche/ |
| legal en Portugal, Francia, Alemania, Austria | /dashcam-viajes/ |
| Tesla, BYD Sealion 7, coches con dashcam de serie | /coches/tesla/, /coches/byd/, /coches-con-dashcam-de-serie/ |
| dashcam sin cables, inalámbrica | /dashcam-sin-cables/ |

## Pas pour le blog (à signaler à la tête du site)

Intentions commerciales repérées dans l'export : elles relèvent d'une page catégorie, pas d'un article. L'agent blog les note dans son rapport sans les écrire.

- « tiene el Hyundai Tucson dashcam », « does Kia Seltos have dashcam », « Mercedes built-in dashcam » : possibles pages `coches/hyundai-kia` et `coches/mercedes` (vérifier d'abord ce qui est vendu de série en Espagne).
- « dashcam con pantalla CarPlay / Android Auto » : possible page catégorie si des modèles existent sur amazon.es.
