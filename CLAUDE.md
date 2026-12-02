# Révisions S1 — notes pour les sessions suivantes

Site statique de révision des partiels EPITA S1 (promo 2031). Vanilla HTML/CSS/JS, **aucun build**, compatible
`file://` (scripts classiques, pas de modules ES ni de `fetch` de données) et GitHub Pages (chemins relatifs).

## Deux bimestres : B1 (terminé) et B2 (en cours)

- Les partiels du B1 sont passés (semaine du 26 octobre 2026). Le site sert maintenant au **B2**, rempli **au fur et à
  mesure** que l'élève fournit les cours : chaque ajout s'intègre à ce qui existe sans coupure (quitte à refaire un
  chapitre ou la matière), pour qu'en fin de bimestre la matière soit aussi complète que celles du B1.
- `core.js` : `PERIODS` (b1 : terminé, b2 : en cours), `CURRENT = 'b2'` ; chaque matière de `SUBJECTS` a `period`.
  Une matière n'appartient qu'à un bimestre : une matière du B2 qui a déjà existé au B1 (l'archi) a son **propre id et
  son propre dossier** (`boole/`), les dossiers du B1 ne bougent pas (liens et progression conservés).
- `REV.period()` : bimestre de la page (dossier de la matière, sinon `?b=b1`, sinon l'ancre `#<matière>` ou
  `#<matière>-<sujet>`, sinon `CURRENT`). Les pages partagées (`index`, `qcm/`, `annales/`, `fiches/`) montrent les
  matières du bimestre (`REV.periodSubjects()`) ; un lien vers elles reçoit `?b=…` hors du bimestre courant
  (`periodHref`, appliqué à tous les liens). Barre de navigation : pastille B1 | B2 (`.shell-period`).
  Aussi exportés : `REV.periods`, `currentPeriod`, `periodInfo`, `sharedPath`.
- Accueil : logique dans `assets/js/hub.js` (titres, cartes des deux bimestres `#periods`, compte à rebours, reprise,
  matières, outils). Annales : en B1 les partiels (`ANNALES.midterms`), en B2 les examens finaux et rattrapages
  (`ANNALES.finals`, `retakes`) et les sujets du Moodle (`BOOLE_EXAMS`, `moodle: true`).
- **Nouveau document du Moodle** : l'intégrer dans la matière (fiche de cours, exercices, QCM, accueil de la matière :
  journal « Ce que le Moodle a publié » de `boole/index.html`), en FR et EN, puis tout revérifier.

## Architecture

- Chaque page charge `assets/css/shell.css` puis sa propre feuille, et `assets/js/core.js` **dans le `<head>`**
  (thème appliqué avant l’affichage). La barre de navigation est injectée dans `<div id="shell"></div>`.
- `core.js` expose `window.REV` : `root`/`url()` (chemins absolus calculés depuis l’emplacement de core.js),
  `subjects` (registre des matières : id, nom, statut `ready`/`soon`, chapitres et nombre de parties),
  `progress` (parties comprises, clé `<matière>:<chapitre>:s<N>`), `qcm` (boîtes de Leitner : 1, 2, 4, 8, 16 jours),
  `exo` (exercices réussis / à revoir, clé `<matière>-<id>`), `exams` (date du partiel saisie par l’élève), `theme`.
  Tout est stocké sous la clé `localStorage` `rev-s1:v1`, toujours dans un try/catch.
- `circuit.js` : `REV.circuit(spec)` dessine un schéma SVG (convention française du cours : source de tension =
  rond traversé par le fil, source de courant = rond barré en travers). Documentation en tête du fichier.
- `qcm-engine.js` : `REV.quiz.Card(question, opts)` et `REV.quiz.mountCheck(el, ids)` (vérifications de fin de
  section dans les cours : `<div data-check="id1,id2"></div>`).
- `spec.js` : `REV.spec(texte, { roles, hl })` met en forme une spécification de type abstrait (mots-clés seuls sur
  leur ligne : types, utilise, opérations, préconditions, axiomes, avec) ; `<pre data-spec data-roles="1">` dans une
  page. Une question de QCM peut avoir `fig: { code: '…' }`.
- `taa.js` (pages TAA) : `R.taa.term` (parse, show), `R.taa.rewrite` (jeux d’axiomes PILE, FILE, LISTE, BOOL,
  ENSEMBLE, extensibles ; `trace` donne les étapes), bancs `stepper`, `stackBench`, `queueBench`, `ranksBench`,
  `sorter`, et `<div data-check-ref="taa/cours-1-types.html#s2" data-n="3">` (questions de la banque qui renvoient
  à cette partie). Numéros de parties : `<span class="plates" data-n="3">`.
- `meca.js` (pages de physique) : comportements des pages, et outils de dessin documentés en tête du fichier :
  `R.meca.plot({…})` (repère, courbes, chronophotographie, vecteurs aux couleurs fixes position / vitesse /
  accélération / force), `R.meca.mount`, `R.meca.launcher` (tir), `R.meca.linked` (x, v, a liés), `R.meca.calc`.
  Thème `physique.css` : « plaque chronophotographique » ; vecteurs dans le texte : `<var class="vec kv">v</var>`.
- `caml.js` (pages Caml, API documentée en tête du fichier) : coloration (`<pre data-ml>`, `<code class="ml">`,
  réponse en ligne `<code data-ml-ans>`), boucle d’interaction `<pre data-ml-repl data-mode="show|reveal|guess">`
  (`# phrase ;;` puis la réponse de Caml), `R.caml.unroll` (pile ou arbre des appels, à partir de `R.caml.trace`),
  `R.caml.matcher` (filtrage pas à pas), `R.caml.apply` (lire un type, application partielle). Tout bloc ajouté par
  script est coloré (MutationObserver). Thème `caml.css` : la boucle d’interaction, famille Recursive.
- `archi.js` (pages d’Archi, API documentée en tête du fichier) : arithmétique exacte `R.archi` (BigInt et fractions,
  jamais de flottants JS : `toBase`, `convert`, `packs`, `addCols`, `subCols`, `mulCols`, `divCols`, `encode`,
  `decodeS`, `addN`, `subN`, `ieeeEncode`, `ieeeDecode`, `fmt` / `num` : virgule en français, point en anglais), et
  outils déclaratifs `<div data-archi="posed|divs|mults|groups|converter|drill|place|register|wheel|ieee"
  data-opts='{…}'>`, montés aussi quand ils sont ajoutés par script. Thème `archi.css` : fiche technique de
  processeur (Intel One Mono pour les nombres).
- `mathrender.js` + `assets/vendor/katex/` (KaTeX 0.16.11 en copie locale, polices woff2) : `\( … \)` en ligne,
  `\[ … \]` en bloc, rendus au chargement et pour tout contenu ajouté par script (jamais le texte d'un `script` ou
  d'un `style`, sinon l'observateur boucle) ; `REV.math.render(el)`, `tex(src)`, macros du site (`\R`, `\card`, `\P`,
  `\E`, `\V`, `\ent{a}{b}`). Une page qui affiche des formules (maths, QCM) charge `mathrender.js` seul.
- `maths.js` (pages de maths, API en tête du fichier) : fractions exactes en BigInt, et outils `data-maths="truth|negate|
  venn|sagittal|tree|law|pascal|choose|curve" data-opts='{…}'` (table de vérité, négation pas à pas, Venn, sagittal,
  arbre pondéré et Bayes, loi et binomiale, triangle de Pascal, « quelle formule ? », courbe avec images directes et
  réciproques exactes). Thème `maths.css` (maths du B1 et APIS, refait en novembre 2026 à la demande de l'élève, qui
  trouvait l'ancienne « copie double » terne et peu lisible) : « plan de travail », fond clair net **sans motif derrière
  le texte**, Outfit (titres, chiffres) + Inter (texte), formules KaTeX ; **tout à plat** (un premier essai avec titre en dégradé violet-rose et
  halos a été rejeté : « AI slop ») : accent bleu encre `#2340B8` (celui de la barre du site), contre-accent framboise,
  sombre bleu nuit ; encadrés = cartes arrondies teintées avec étiquette de couleur (jetons `--c` / `--cs`), numéros de parties
  en tuiles (`.pn`, le tracé SVG de `maths.js` est masqué), sommaire en carte, rédaction modèle en carte blanche à barre
  bleue (remarques `.c` en pastilles). Les pages gardent leurs styles propres ; la fin de `maths.css` (« éléments communs
  des pages ») les ramène à la forme du thème. Ne pas remettre de quadrillage, de police manuscrite, de dégradé, de halo ni d'ombre colorée.

## Deux langues

- Chaque page `X.html` a une jumelle anglaise `X.en.html` (même dossier, mêmes `id`, `<html lang="en">`) pour la
  section anglophone de la classe. **Toute modification de contenu se fait dans les deux pages** (et dans
  `data/en/…` pour les données). Le bouton FR | EN (`core.js`) mène à la jumelle et retient le choix
  (`rev-s1:lang`) ; une page ouverte dans l’autre langue redirige vers sa jumelle (`?lang=keep` l’empêche).
- Sur une page anglaise, les liens internes `….html` sont réécrits en `….en.html` (aussi ceux ajoutés par script) :
  les `href` restent écrits comme en français. `REV.url()` fait de même.
- Textes des scripts partagés : `REV.t('texte français', { n })` + `REV.i18n.add({ 'texte français': 'English' })`
  dans le même fichier. Les scripts en ligne des pages anglaises sont simplement traduits dans la page.
- Données : `data/en/<même chemin>.js`, chargé par la page anglaise juste après le fichier français :
  `REV.i18n.patch(window.TAA_EX, { id: {…} })` (fusion champ par champ, tableaux élément par élément ;
  `'key'` en 3e argument pour `TAA_EXAMS` / `ELEC_EXAMS`), `REV.i18n.qcm({ id: { q, o, x, fig } })` (appliqué
  après le dédoublonnage, qui reste calculé sur le français ; `src` se traduit seul), `REV.i18n.topics({…})`.
- Vocabulaire anglais : celui du cours d’élec officiel en anglais et des sujets d’algo anglais (2018-2020) :
  `is-defined-iaoi`, types / uses / operations / preconditions / axioms / with, emptylist, cons, tail, first, head,
  contents, next, nth, insert, delete, length, push, pop, top, isempty, enqueue, dequeue… Sur une page anglaise,
  `taa.js` renomme ses jeux d’axiomes (`EN_NAMES`) : les termes des bancs s’écrivent en anglais. Décimales à
  point en anglais (`circuit.js` convertit les étiquettes des schémas).
- `node tools/check_i18n.js [--verbose]` : jumelles, `id`, scripts `data/en`, ids inconnus, options de QCM,
  textes restés en français.

## Formats de données

- **Questions** (`data/qcm/<matière>*.js`, poussées dans `window.QCM_BANK`) :
  `{ id:'elec-…', s:'elec', topic, lvl, type:'single'|'multi'|'tf'|'num', q, o, a, unit, tol, x, ref, src, fig, keep,
  same, also }`. Toujours lire la banque avec `REV.quiz.bank()` : elle retire les doublons (même énoncé, mêmes options
  dans n’importe quel ordre, même réponse, même figure) en gardant partiel > TD > cours > hebdo ; les ids écartés vont
  dans `q.alt`. Une reformulation se déclare avec `same:'<id gardé>'` ; une question de cours tombée à un partiel sans
  fiche à elle porte `also:['elec-p2017-q3', …]`. `REV.quiz.ids(q)` rend tous ces ids (filtres par provenance et par
  partiel). Les doublons de la banque hebdo se déclarent dans `SAME` (`tools/gen_hebdo.py`).
  Les noms lisibles des notions vont dans `window.QCM_TOPICS`. Préfixes d’id utilisés par le filtre « provenance » :
  `elec-cN-` (cours), `elec-pAAAA-` (partiel de l’année AAAA), `elec-mcq…` (QCM hebdo), `elec-td…` (TD).
- **Exercices** (`data/elec/ex-*.js`, poussés dans `window.ELEC_EX`) : voir l’en-tête de `elec/entrainement.html`
  et le format complet (id, exam, kind, order, src, title, pts, topics, lvl, time, intro, figs, questions, hints,
  solution, answer, traps, official). Une figure est `{spec}` (schéma), `{svg}` ou `{img:'assets/img/…', alt}`.
- **Sujets d’élec** (`data/elec/exams.js`) : `window.ELEC_EXAMS` (clé `pAAAA` = année du partiel ; promo = AAAA + 5),
  `window.ELEC_TOPICS`, `window.ELEC_CATS`.
  Programme de l'examen 1 (annonce d'octobre 2026) : cours jusqu'à la page 15 (associations de résistances) et TD 1
  jusqu'à l'exercice 5 ; **Thévenin, Norton, Millman, superposition hors examen 1** : ils sont passés dans la matière
  Élec B2 (`elec2`, voir plus bas) ; meilleurs modèles : partiels 2020 à 2022 (2020 entièrement au programme).
- **Exercices TAA** (`data/taa/ex-*.js`, poussés dans `window.TAA_EX`) : même idée que l’élec, sans schémas :
  `{ id, exam, kind:'partiel'|'td'|'archive'|'cours', order, src, title, pts, topics, lvl, time, intro,
  specs:[{ code, cap }], questions, hints, solution:[{ t, html, spec }], answer (HTML ou { html, spec }), traps,
  grading, official }`. Notions : `window.TAA_TOPICS` et sujets : `window.TAA_EXAMS` (`data/taa/exams.js`).
  Fichiers : `ex-annales.js` (partiels 2017-2024), `ex-externes.js` (janvier 2018, cours en ligne, exercices
  construits). QCM : `data/qcm/taa.js` (cours), `taa-annales.js` (questions de cours des partiels, rattachées par
  `same`), `taa-hebdo.js` (QCM hebdo des promos 2021 à 2030, `also` = autres apparitions).
  Points vérifiés : une constante retourne un type défini (partiel 2023) ; la signature occupe les zones types,
  utilise, opérations ; « opération auxiliaire » = sert à écrire le domaine d’une autre. Annonce de l'examen (24 octobre 2026) : types abstraits,
  listes récursives et itératives, piles et files ; lire, appliquer et reconnaître des axiomes, en rédiger ; ensembles non cités.
- **Physique** (mécanique du point) : exercices `data/physique/ex-annales.js` (partiels 2017-2022 au programme)
  et `ex-td.js` (TD 1 à 5) dans `window.PHYS_EX` (même format, `figs: [{ svg, cap }]`), sujets `PHYS_EXAMS`
  (parties `prog`, `progPts`) et notions `PHYS_TOPICS` (`data/physique/exams.js`), QCM `data/qcm/physique.js`
  (`phys-cN-…`) et `physique-annales.js` (`phys-pAAAA-…`, `p2018s` pour le sujet de mai 2018). Points vérifiés :
  les 7 anciens sujets ne portent que sur la cinématique (forces, 2e loi, énergie : jamais tombés) ; Frénet, abscisse
  curviligne, produit vectoriel hors programme cette année ; le cours anglais dit « Newton's second law », poids W⃗,
  énergie cinétique E_k. Programme du partiel 1 envoyé par le prof (octobre 2026) : cinématique cartésienne, 2e loi, conditions
  particulières (sommet : v_y = 0), forces du cours et des TD, travail, Ec, Ep, EM, théorèmes de l'énergie cinétique et mécanique (et
  lequel choisir), projections et normes. **Coordonnées polaires et mouvement circulaire hors partiel 1** : passés en Physique B2
  (`phys2`, voir plus bas) ; le B1 a maintenant 3 chapitres, `physique/cours-4-polaires(.en).html` redirige, les fiches d'exercices
  polaires et du TD 5 portent `b2: true` (cachées de l'entraînement du B1).
- **Caml** (Caml et récursivité) : cours `caml/cours-1-bases`, `-2-recursivite`, `-3-listes`, `-4-ordre-superieur`
  (`data-done="caml:<chapitre>:sN"`, chapitres bases, recursivite, listes, ordre) ; exercices `window.CAML_EX`
  (`data/caml/ex-annales.js` : 28 fiches des sujets 2017-2024, ids `pAAAA-exN`, `p2019d` = contrôle S1# d’avril 2019 ;
  `ex-td.js` : séminaire `sem-…`, TP `tp-…`, TD `td-listes-…`, `td-os-…`, avec `also` / `near`), blocs de code
  partagés `window.CAML_ML` ; sujets `CAML_EXAMS` (parties TAA marquées `caml:false`) et notions `CAML_TOPICS`
  (`data/caml/exams.js`) ; QCM `data/qcm/caml.js` (`caml-cN-…`) et `caml-annales.js` (`caml-pAAAA-qN`), écrits en
  balisage léger converti à la fin du fichier (`` `code` ``, `{{réponse}}`). **Tout code est exécuté avec OCaml 4.14**
  (`apt-get install -y -q ocaml-nox`) et sa réponse recopiée telle quelle, sans les lignes « Line 1, characters … ».
  Points vérifiés : liste + exception exigée 9 sujets sur 9 (`Failure` 7/9), ordre supérieur 7/9, Mystery 7/9,
  récursivité sur les entiers seuls jamais ; aucune fonction prédéfinie hors `failwith` / `invalid_arg` ; trois
  exercices retombés tels quels (assoc, for_all2, insert_nth) n’ont qu’une fiche. Corrigés officiels fautifs :
  2019 `remove_nth` (`Failure` au lieu d’`Invalid_argument`), 2018 `encode` (ne compile pas). La page Moodle
  « Conseils pour la récursivité » écrit `mult_rec (x, y-1)` : coquille. Éviter `@` dans les corrigés.
- **Archi** (Architecture des ordinateurs · Numération) : cours `archi/cours-1-bases`, `-2-operations`, `-3-entiers`,
  `-4-flottants` (`data-done="archi:<chapitre>:sN"`, chapitres bases, operations, entiers, flottants) ; exercices
  `window.ARCHI_EX` (`data/archi/ex-annales.js` : fiches des 10 sujets, ids `pAAAA-exN`, p2025 = examen B1 2025-2026
  du Moodle ; `ex-td.js` : TD 1 et 2, `td1-ex1`…, `near` vers un sujet ; `ex-td3.js` : TD 3 ex. 1 à 4, `td3-ex1`…, seuls au programme) ; sujets `ARCHI_EXAMS` (`prog`, `progPts`) et
  notions `ARCHI_TOPICS` (`data/archi/exams.js`) ; QCM `data/qcm/archi.js` (`archi-cN-…`) et `archi-annales.js`
  (`archi-pAAAA-qN`). **Tout nombre est recalculé par programme** (`data-eq` dans les pages, relus par un script).
  Points vérifiés : « n chiffres après la virgule » = troncature, jamais d’arrondi ; IEEE 754 aux 3 derniers sujets
  (encoder en simple : S / E / M en binaire sans espace ; décoder du double : « k × 2ⁿ », k impair, ou NaN) ; tableau
  8 bits avec ERREUR en cas de dépassement ; extension de signe, BCD, Gray, ASCII jamais tombés. Chapitre 2 (flottants), TD 3 et corrigés des TD 1 à 3 publiés le 24 octobre :
  le cours 4 reprend leurs méthodes en cinq étapes ; tous les corrigés officiels des TD sont justes (recalculés). Coquilles
  du chapitre 1 relevées (0,4025 pour 0,40625, « 0 − 1 = 1 → on emprunte »…) : ne pas les recopier.
- **Maths** (examen 1 : OBM et DP, mercredi 28 octobre) : cours `maths/cours-1-logique`, `-2-ensembles`, `-3-fonctions`,
  `-4-raisonnement` (OBM), `-5-denombrement`, `-6-probabilites`, `-7-variables` (DP) (`data-done="maths:<chapitre>:sN"`) ;
  exercices `window.MATHS_EX` (`data/maths/ex-annales.js` : sujets `p2025-dp`, `p2025-obm` (Moodle, sans corrigé), `p2024-dp`, `p2024-obm`, `p2023-dp`, `p2023-le`, puis
  contrôles combinés 2018-2022 ; `ex-td.js` : séminaire `sem-…`, TD `td1-…`, `td2-…`, feuilles `tdx-…`, avec `near`),
  sujets `MATHS_EXAMS` (`ecue`, `prog`, `progPts`), notions `MATHS_TOPICS` et `MATHS_ECUE` (`data/maths/exams.js`) ; QCM
  `data/qcm/maths.js` (`maths-cN-…`) et `maths-annales.js` (`maths-p2024-dp-qN`…, `maths-mcq…`, `maths-td…`). Le QCM
  accepte les suffixes `-dp`, `-obm`, `-le`. **Tout calcul est vérifié par programme** (sympy, fractions, énumération ;
  `data-eq` relus par script). Sources : transcriptions Markdown + LaTeX des PDF du Moodle (faites par Gemini, à
  revérifier) ; notes manuscrites d'un élève : jamais une source de vérité. Points vérifiés : DP 2023 et 2024 ont la même
  architecture (dénombrement, identité binomiale, conditionnelles avec seuil, une démonstration à connaître, Bernoulli →
  binomiale sur 20 tirages) ; relations binaires tombées à chaque sujet de 2019 à 2025, mais **hors programme en 2026** (mail de la prof du 19 octobre : ex. 4 à 6 d'OBM 2025 retirés, donc aussi intégrales et complexes ; parties `prog: false`, notion `relations` sans ECUE, décochée par défaut au QCM via `window.QCM_OFF`) ; règles de rédaction du séminaire (§ 4.2) « très importantes » d'après la prof ; DP 2025 reprend la démonstration de 2024 (E(aX+b), Var(aX+b)) ; l'entraînement a un filtre « Sans les ★ » (la prof : refaire les exercices non étoilés) ; corrigé 2019 faux (« tableau » :
  2 520 anagrammes) ; fiche « Probabilités conditionnelles » : formule des probabilités totales mal écrite. APIS (analyse)
  relève de l'examen 2 (décembre) : chapitres à ajouter.
- **Piloter S1** (méthodologie de travail et gestion de groupe, ateliers Edvia) : une seule page `piloter/index.html` (résumé
  des ateliers, sert aussi de fiche à l'impression ; `data-done="piloter:methodo|groupe:sN"`, 5 parties chacun), thème
  `piloter.css` (paperboard d'atelier) ; QCM `data/qcm/piloter.js` (`pil-mt-NN`, `pil-gg-NN`, mises en situation, `ref` vers
  `piloter/index.html#mtN|ggN`). Examen : deux QCM de 40 questions sans point négatif, jeudi 29 octobre (14 h 15, 15 h 30).
  Supports des ateliers 5 (24 octobre) intégrés : gg5 = décision commune, biais de groupe, RACI (sans corrigé : exemples du site).
- **Archi B2 · Algèbre de Boole** (id `boole`, dossier `boole/`, thème `boole.css` : feuille de schéma électronique,
  IBM Plex ; sombre = analyseur logique) : cours `boole/cours-1-portes`, `-2-algebre`, `-3-formes`, `-4-karnaugh`,
  `-5-circuits` = chapitre 1 « Logique combinatoire » du Moodle en entier (`data-done="boole:<chapitre>:sN"`, chapitres
  portes 8, algebre 9, formes 8, karnaugh 8, circuits 8 ; pages 1 à 18 du chapitre = fiches 1 à 3) ; `methodes`,
  `entrainement` (fiches + générateurs : simplifier, formes canoniques, Karnaugh avec Φ), `annales`, `fiche`.
  Moteur et outils `assets/js/boole.js` (API en tête) : expressions en notation source `~A`, `.`, `+`, `^` dans
  `<span class="bx">`, réécrites avec des barres empilables (`.ov`) ; Quine-McCluskey exact avec cases indéfinies ;
  `<div data-boole="kmap|truth|gate|schema|check|simplifier|block" data-opts='{…}'>`. Exercices `window.BOOLE_EX` :
  `data/boole/ex-annales.js` (30 fiches, ids `pAAAA-exN`, `rAAAA-exN` rattrapages, `p2018j` = juin 2018 S1# ; un
  exercice retombé tel quel n'a qu'une fiche ; aides d'écriture `window.BOOLE_K`), `ex-td.js` (TD 1 : `td1-ex1`,
  `td1-ex2`, `td1-ex3a`, `td1-ex3b`, sans corrigé publié) ; sujets `BOOLE_EXAMS` et notions `BOOLE_TOPICS`
  (`data/boole/exams.js`) ; QCM `data/qcm/boole.js` (`boole-cN-NN`, **généré** par un script Python qui vérifie
  chaque réponse par table de vérité ; balisage `{{expression}}`). La page QCM charge `boole.js` pour les barres.
  **Tout résultat est vérifié par programme** (tables de vérité, simplification exacte ; les égalités `bx` et les
  chaînes `.calc` des pages sont relues par script). Points vérifiés : 13 sujets retrouvés (Epidocs `S1/Finals/Archi/
  <promo>` : l'examen de fin de S1 est dans l'année promo − 5 / promo − 4 ; le dossier 2023 copie 2019-2020) ; jusqu'en
  2022-2023, exercices 1-2 de numération (B1, `prog: false`) ; depuis 2023 l'examen est 100 % Boole, toujours
  simplifier sans parenthèses, formes canoniques, Karnaugh avec Φ, problème (+ comparateur 1 bit en 2023, portes NON-ET
  en 2025) ; les cases Φ ne sont pas dans le chapitre mais à 11 sujets sur 13 ; le TD 1 retombe tel quel (S2, S5, S7 à
  l'examen 2025-2026, S6 en 2016-2017, ex. 3.2 S1 en 2023-2024) ; décodeur, multiplexeur, démultiplexeur jamais tombés ;
  toutes les réponses des corrigés sont justes (coquille du rattrapage 2017-2018 : « Y = B̄.D̄ – B.C » pour « + ») ;
  2024-2025 sans corrigé. Évaluation : QCM en ligne 10 %, examen 90 % (date à venir).
- **Élec B2** (id `elec2`, dossier `elec2/`, même thème `elec.css` ; examen de fin de semestre, 45 % de la note, QCM de
  cours sur tout le semestre + théorèmes) : l'ancien chapitre 3 du B1 est devenu `elec2/cours-1-thevenin` (8 parties :
  Thévenin, Norton, équivalences, ce qui ne compte pas, à l'examen) et `-2-millman` (6 parties : Millman, branches
  particulières, superposition, quelle méthode) ; `elec/cours-3-theoremes(.en).html` ne fait plus que rediriger. Les
  méthodes et la fiche du B1 renvoient vers `elec2/methodes.html` et `elec2/fiche.html` (pas de doublon). QCM :
  `data/qcm/elec2.js` (chargé après `elec.js` et `elec-hebdo.js`) passe en `s:'elec2'` les questions dont `ref` vise
  l'ancien chapitre 3 (ids conservés, ref réécrite vers les fiches) et ajoute `elec-c3-18`… et les questions des
  examens (`elec-fAAAA-qN`, provenance « Examens de fin de semestre », filtre `#elec2-f2016` dans `qcm/`). Sujets
  `ELEC2_EXAMS` / notions `ELEC2_TOPICS` (`data/elec2/exams.js`, clé `fAAAA` = janvier AAAA = promo − 4, `f2018j` =
  juin 2018 S1#, dossier Epidocs `S1/Finals/Elec/2023#`) ; exercices `window.ELEC2_EX` (`data/elec2/ex-finals.js`,
  22 fiches `kind:'final'`, progression `elec2-<id>`) ; l'entraînement et l'accueil reprennent aussi les exercices de
  théorèmes de `ELEC_EX` (progression `elec-<id>`). Points vérifiés (analyse nodale symbolique sympy) : toutes les
  réponses des corrigés justes, deux coquilles (janv. 2019 Ex 2 « 2E » pour 2E₃ ; juin 2018 Q2b encadre E_th, dénominateur
  11, au lieu de U, dénominateur 14) ; 2016 sans corrigé (réponses calculées) ; Thévenin ou Norton 9 sujets sur 9, QCM
  9/9, Millman (bonus 2016, 2017, 2019, noté 2018), superposition 2018 S1#, 2020, 2021 ; 2022-2023 : un grand exercice
  d'équivalences (12 à 14 pts). Janvier 2024 (promo 2028) = autre ECUE, ELEC-2-ERS (régime sinusoïdal) : `prog:false`,
  hors programme ; si ce cours apparaît au Moodle, l'ajouter à `elec2` (nouveaux chapitres). Sujets sans durée indiquée.
- **Physique B2** (id `phys2`, dossier `phys2/`, thème `physique.css`, nom « Physique · Oscillateurs et ondes ») : le Moodle a publié
  le cours complet en novembre 2026 (« Cours_mécanique_2026 », 24 pages : partie 1 mécanique, partie 2 systèmes oscillants, partie 3
  ondes et signal ; TD 1 à 8, corrigés des TD 1 à 6, partiel d'octobre 2025 et son corrigé, versions anglaises du cours et des TD 1 à 6).
  Cinq chapitres : `phys2/cours-1-polaires` (l'ancien chapitre 4 du B1, 8 parties, cours p. 11-12, TD 5), `-2-circulaire` (6 parties :
  2e loi en base polaire, réaction, énergie puis réaction, décollage cos θ = 2/3, looping h ≥ 5R/2, frottement sur un arc et base de
  Frenet), `-3-oscillateur` (6 : force de rappel, équation, conditions initiales, période, énergie, ressort vertical ; p. 13-18, TD 6),
  `-4-pendule` (5 : pendule par la 2e loi en polaires, petits angles, énergie, frottement fluide, trois régimes ; p. 18-19, TD 7),
  `-5-ondes` (5 : signal, onde progressive, OPPM, déphasage, ondes stationnaires et modes ; p. 20-24, TD 8)
  (`data-done="phys2:<chapitre>:sN"`, chapitres polaires, circulaire, oscillateur, pendule, ondes) ; `methodes` (10 méthodes), `entrainement`,
  `annales`, `fiche` (recto : polaires et cercle ; verso : oscillateurs et ondes). QCM `data/qcm/phys2.js` (chargé après `physique.js` et
  `physique-annales.js`) : passe en `s:'phys2'` les questions dont `ref` vise l'ancien chapitre 4, ajoute `phys-c5-NN` (chapitre 2),
  `phys-c6-NN`, `-c7-`, `-c8-` (chapitres 3 à 5) et les questions d'examens `phys-fAAAA-qN`. Sujets `PHYS2_EXAMS` / notions
  `PHYS2_TOPICS` / `PHYS2_FROM_B1` (fiches du B1 reprises, progression `physique-<id>`) dans `data/phys2/exams.js` ; fiches
  `window.PHYS2_EX` (progression `phys2-<id>`) : `data/phys2/ex-finals.js` (10 fiches `kind:'final'`, figures `PHYS2_FIGS`, outils de
  notation exportés dans `window.PHYS2_FMT`) et `data/phys2/ex-td.js` (TD 6 à 8 `td6-ex1`…`td8-ex4`, partiel d'octobre 2025 `p2025-ex1`,
  `-ex2`, `kind:'partiel'`, figures `PHYS2_TDFIGS`). Évaluation : 2 QCM 10 %, 2 partiels 90 % ; **QCM 2 le lundi 30 novembre 2026**
  (0 h à 23 h 59, 15 min, une tentative, cours jusqu'au TD 5 ex. 2 inclus, sans les oscillateurs ; `OFFICIAL.phys2`) ; date du partiel 2
  à venir. Examens Epidocs `S1/Finals/Phys/<promo>` : janvier AAAA = promo − 4 (f2016, f2017, f2018, f2020, f2022), `f2018j` = juin 2018
  (dossier 2023#), `f2022d` = décembre 2022 (promo 2027, copie d'élève corrigée). Points vérifiés (sympy) : corrigés des examens justes
  (janv. 2018 Ex 3 : π ≈ 3) ; la statique (moments) des anciens sujets (6 sur 7) n'est **pas dans le cours de cette année** (parties
  `prog: false`, notion `statique`) ; oscillateurs et ondes dans aucun ancien sujet (modèles : TD 6 à 8, partiel 2025). Coquilles du
  cours signalées dans les pages : régime critique e^{ω0 t} sans signe moins, λ non défini (λ = 1/(2τ)), onde stationnaire
  « 2A sin(ωt) sin(kx) » avec une onde réfléchie écrite sans inversion. Corrigé du TD 6 : Ex 2 « ω0 = √(g/l) » et amplitude 3ℓ0/2
  (faux : √(k/m), amplitude |mg/k − ℓ0/2|), Ex 1 cas 6 « k » pour k′. TD 7 et 8 sans corrigé (rédigés ici) ; TD 7 Ex 2 « [2π ; 2π] »
  coquille. Partiel 2025 : le corrigé change les données (1 000 m, k = 2,4·10⁻⁵), se trompe sur le volume, lit v(τ) = 3,2 m/s et écrit
  T = 1,4 h pour 6 280 s (avec les données : T ≈ 5,7·10³ s ≈ 1,6 h). TD 5 version 3 (20 novembre) : satellite à 400 km (6 400 km avant) et
  question 6 du manège corrigée (facteur ω) ; fiches `td5-ex2`, `td5-ex3` (B1, `data/physique/ex-td.js`) mises à jour, conformes au corrigé.
- **Maths · APIS** (id `apis`, dossier `apis/`, thème `maths.css` ; ECUE d'analyse du B2 : primitives, intégrales, suites ;
  DM 20 %, contrôle de cours 20 %, examen 60 %, coefficient 4). **Deux périmètres toujours séparés** : le contrôle de cours
  du lundi 23 novembre 2026 (annonce du 16 novembre : cours 3 du Moodle en entier ; cours 4 : introduction, limites, exemples
  remarquables) et l'examen final de décembre (tout l'ECUE : s'ajoutent théorèmes de convergence, suites extraites, suites
  récurrentes, Landau). Cours `apis/cours-1-primitives` (5 parties), `-2-integrales` (6), `-3-ipp` (5), `-4-suites` (8)
  (`data-done="apis:<chapitre>:sN"`, chapitres primitives, integrales, ipp, suites) ; `controle` (la page du contrôle :
  programme mot pour mot, forme des questions, par cœur, contrôle blanc sur 20 avec corrigé, plan sur quatre jours), `index`
  (bloc 1 contrôle, bloc 2 examen final, journal du Moodle), `entrainement` (généré depuis celui des maths, sans générateurs ;
  filtre « Périmètre » cc / final), `fiche` (recto intégrales, verso suites). Figures `assets/js/apis.js` (API en tête) :
  `<div data-apis="area|rect|seq" data-opts='{…}'>` (aire sous une courbe, méthode des rectangles avec curseur, suite et bande ε).
  Données : `data/apis/exams.js` (`APIS_TOPICS`, `APIS_STAGE` notion → 'cc' | 'final', `APIS_EXAMS` clés `ccAAAAm`, `pAAAA`,
  `obm2024`, `fAAAA`), `ex-integrales.js` et `ex-suites.js` (`window.APIS_EX`, ids `mo-NN-k` exercices types du Moodle avec
  corrigé officiel, `td3-…`, `td4-…`, `<clé>-…` contrôles et sujets ; champ `stage` ; progression `apis-<id>`) ; QCM
  `data/qcm/apis.js` (`apis-cN-NN`, notions `apis-…` ; celles de l'examen final sont dans `QCM_OFF` jusqu'au 23 novembre
  inclus). **Toute valeur est vérifiée avec sympy.** Points vérifiés : le contrôle de cours 1 du 12 octobre 2026 (Epidocs
  `S1/CC/2031`) donne la forme (sections « Cours N (x points) », questions indépendantes, réponses sur le sujet) ; anciens
  contrôles sur ces chapitres dans `S1/TDs/<promo>` (oct. 2020, oct. 2022 : intégrales, énoncer et démontrer l'IPP ; déc. 2022,
  nov. 2023 : suites, définitions avec quantificateurs, exemples, (qⁿ)) ; les sujets ont toujours le trio primitive directe /
  IPP / changement de variable donné ; modèles de l'examen final : ASI janvier 2024 (corrigé) et SR janvier 2025. Coquilles
  du polycopié (p. 12 : « 2 × 9 = 18 », |sin| ; p. 14 : e^{2x} pour e^{−2x}) et erratum officiel de la fiche IPP (F∘φ) :
  signalés dans les cours 2 et 3. TD 3 et TD 4 sans corrigé.
  Examen final : `apis/cours-5-convergence` (5 parties : limite monotone, suites adjacentes avec démonstration, suites
  extraites, Bolzano-Weierstrass, examens), `-6-recurrentes` (5 : intervalle stable, points fixes, monotonie, étude complète
  du TD 4 ex. 6.16, Héron et examens), `-7-landau` (5 : définitions, liens, échelle, équivalents, « citer toutes les
  comparaisons ») ; chapitres convergence, recurrentes, landau (`ecue: 'Examen final'` dans `core.js` : l'accueil de la
  matière range les cours dans le bloc 1 ou 2 d'après ce champ) ; `annales` (barème des deux examens par cours, puis chaque
  sujet de `APIS_EXAMS` avec ses fiches) ; fiches `data/apis/ex-final.js` (`mo-34-1`, `td4-3-5`… `td4-6-17`, `f2024-ex2`…
  `-ex6` corrigé officiel, `f2025-ex1`… `-ex6` sans corrigé) ; QCM `apis-c5-NN`, `-c6-`, `-c7-`. Points vérifiés : janvier
  2024 (sur 40) = intégrales 10, adjacentes 6, Landau 6, gendarmes à démontrer 5, récurrente 10, extraites 3 ; janvier 2025
  (sur 30, ECUE « SR » sans intégrales) = adjacentes 7, somme décroissante minorée 5, Landau 7,5, convergente ⇒ bornée 3,
  récurrente 4,5, extraites 3. Non faits : TD 4 ex. 3.7, 4.13 ★, 6.18 ★ ; liens depuis `annales/index.html` (page partagée).
  **À faire quand les MiMos des semaines du 23 et du 30 novembre sortent** : relire les cours 5 à 7 contre les vidéos et les
  exercices types (seule la fiche et un exercice type étaient publiés), ajouter ce qui manque ; date de l'examen final dans
  `OFFICIAL.apis` une fois le contrôle passé.
- **Algo · LiMa** (Listes et matrices, en Python ; id `lima`, dossier `lima/`, thème `lima.css` : même gabarit à plat que
  `maths.css`, accent bleu Python `#2B5B84`, contre-accent orange, Sora + Public Sans + JetBrains Mono sans ligatures ;
  coloration Python `assets/js/lima.js` : `<pre class="py">` numéroté, `data-hl`, `<pre class="out">` pour `>>>`,
  `<pre class="algo">` pseudo-code, cases mémoire `.mem` / `.mem-i`, maillons `.chain`). Évaluation : DM (tests Moodle notés,
  un essai, chronométrés) 20 %, examen écrit de fin de B2 80 %. DM 1 : 20-21 novembre 2026 (24 min ; implémentations,
  recherches séquentielles, parcours Python) ; DM 2 : fin de la semaine du 30 novembre (+ dichotomie et interpolation).
  Cours `lima/cours-1-listes` (6 parties), `-2-sequentielles` (6), `-3-dichotomie` (5) (`data-done="lima:<chapitre>:sN"`,
  chapitres listes, sequentielles, dichotomie ; `maths.js` fait les tuiles, le sommaire et les vérifications) ; `dm1` (page du
  DM 1, sert de fiche) ; `index` (échéances, chapitres, journal du Moodle). QCM `data/qcm/lima.js` (`lima-cN-NN`, notions
  `lima-implem`, `-python`, `-seq`, `-auto`, `-dicho`). **Tout code Python affiché est exécuté** : chaque ligne `>>>` des pages
  est rejouée et comparée à la sortie affichée. Pages anglaises : identifiants anglais (`length`, `next`, `count`,
  `is_present`, `delete`, `search`, `left` / `right` / `mid`), pas de nom de champ français. Sources : fiches de N. Bouquet
  (listes, séquentielles, dichotomie-interpolation), vidéos du Moodle, TD 0 (algo vs prog) et TD 1 (listes) sans corrigé.
  Points vérifiés : la vidéo de dichotomie ne montre que 4 cases de sa liste de 11 (la liste du site est complétée de façon
  cohérente) ; plan de la fiche de cours : listes, recherches, tris, diviser pour régner, matrices, glouton / programmation
  dynamique / force brute. **À faire** : exercices des TD 0 et 1 (tris par sélection, insertion, bulles, fusion, ex. 4.1 et
  4.2) dans une page d'entraînement ; tris puis matrices quand les MiMos sortent ; date du DM 2 dans `OFFICIAL.lima`.
- **Prog · C** (PROG-102 ; id `c`, dossier `c/`, thème `c.css` : terminal, vert de console `#3F6212` et rouge des erreurs,
  Space Grotesk + Figtree + Source Code Pro sans ligatures ; `assets/js/c.js` colore `<pre class="cc">` (C, lignes numérotées,
  `data-hl`) et `<pre class="term">` (`$ commande`, messages `error:` en rouge, lignes repliées)). Sources : CM et TP du site
  « PROG: The Gitlab Page 2031 » (lien du Moodle), **à usage interne EPITA, strictement personnels** : le site public n'en
  recopie rien (ni énoncé, ni corrigé de TP) ; il reformule le cours avec ses propres exemples et propose ses propres
  exercices, au format exact des TP (fichier `answers/nom.c`, consigne, prototype, exemple, sortie, indice, corrigé). Demande de
  l'élève : « ne copie pas mot pour mot, mais colle au plus près, surtout pour les TP ». Évaluation : TP en condition d'examen
  (« 102p03 », tableaux et chaînes, semaine du 23 novembre 2026) 20 %, moyenne des autres TP 20 %, examen final 60 %,
  rattrapage. Format des TP 1 et 2 : dépôt `epita-prepa-computer-science-prog-102-p-0N-2031-prenom.nom`, `answers/` +
  `includes/` (un `.h` gardé par fonction), prototypes à l'identique, `gcc -Wall -Wextra -Werror -std=c99`, « le code doit
  compiler, sinon pas de note », pas de test personnel (la moulinette a son `main`), `.gitignore` obligatoire, tags `archi-*`
  (vérifie arborescence et compilation, 2 par heure) et `submit-*` (3 par semaine), en-têtes autorisés (TP 1 : `stdio.h` seul).
  Pages : `cours-1-bases` (6 parties : CM 1 et TP 1-2), `-2-tableaux` (5), `-3-chaines` (5) (`data-done="c:<chapitre>:sN"`,
  chapitres bases, tableaux, chaines ; `maths.js` fait les tuiles et les vérifications), `tp-exam` (ce qu'on sait, format,
  routine, pièges, TP blanc « The Guild Ledger » : 15 fonctions, progression `c-tp-<nom>`), `index`. QCM `data/qcm/c.js`
  (`c-cN-NN`, notions `c-compil`, `-bases`, `-cond`, `-fonctions`, `-tableaux`, `-chaines`), **généré** par
  `python3 tools/gen_qcm_c.py data/qcm/c.js` (corriger le script, puis regénérer). **Tout le C affiché est compilé avec
  les options des TP et exécuté** : `python3 tools/check_c.py c/*.html` (attributs `data-prog` / `data-run`, `data-frag`, `data-top`,
  `data-build` (compile seulement), `data-bad` (ne doit pas compiler ; chaque `error:` affiché doit sortir de gcc, avec
  `LC_ALL=C`), `data-sol` / `data-ex` / `data-out` pour les exercices, `data-files` / `data-file` pour plusieurs fichiers,
  `data-stdin`). Points vérifiés (gcc 13) : avec ces options ne compilent pas une variable ou un paramètre inutilisé, `int i`
  comparé à un `size_t` (sign-compare), `size_t i >= 0` (type-limits), `sizeof` sur un tableau en paramètre, `a == b` entre
  tableaux (array-compare), un `char` comme indice, un `case` sans `break` (implicit-fallthrough : l'exemple du CM 1 ne
  compilerait pas), `if (x = 0)`, un `if` sans accolades mal indenté, une fonction non void sans `return` final ; compilent
  sans un mot : la sortie des bornes et une variable non initialisée. **À faire** : fiche d'une page (absente de
  `fiches/index.html`), pointeurs, débogage et Git quand les CM sortent ; date du TP noté inconnue (pas d'`OFFICIAL.c`).
- **Dates des examens** : `OFFICIAL` dans `core.js` (semaine du 26 octobre 2026 : date, début et fin de chaque épreuve, planning « Examens du B1 SUP ») ;
  `REV.exams.get(id)` rend la date saisie par l'élève, sinon la date officielle.
- **Annales toutes matières** : `data/annales.js`, généré par `tools/gen_annales.py` depuis un clone
  d’Epidocs/Past-Exams : `midterms` (B1), `finals` et `retakes` (B2).
- **QCM hebdo d’élec** : `data/qcm/elec-hebdo.js` est généré par `python3 tools/gen_hebdo.py` depuis les banques
  `tools/src/elec_mcq_bank*.json` (promos 2021 à 2030) ; corriger une question dans le JSON puis regénérer.

## Ajouter une matière

1. Ajouter/compléter son entrée dans `SUBJECTS` (`assets/js/core.js`) avec `status:'ready'`, son `period`, son chemin
   et ses chapitres (`sections` = nombre de parties avec un bouton « J’ai compris »), et sa jumelle anglaise (`SUBJECTS_EN`).
2. Créer son dossier (`maths/`, …) avec **sa propre identité visuelle** (une feuille `assets/css/<matière>.css`
   avec le même jeu de jetons que `elec.css` : `--bg --surface --ink --muted --line --accent --ok --bad …`,
   versions claire et sombre). Chaque matière doit avoir un style à elle.
3. Banque de QCM `data/qcm/<matière>.js` + l’ajouter aux `<script>` de `qcm/index.html` et `index.html`.
4. Fiche : ajouter l’entrée dans `fiches/index.html`.
5. Ajouter son dossier à `tools/check_i18n.js` et `tools/artifact_entry.py`, sa couleur `--s-<id>` (`site.css`) et
   `.subj-<id>` (`index.html`), et ses scripts de données aux pages d’accueil (FR et EN).

## Rédaction

- Contenu du site : français, ton neutre et clair, tutoiement, phrases courtes, pas d’emoji.
- Une question de QCM se suffit à elle-même : elle donne tout ce qu'il faut pour répondre en ayant compris le cours, jamais
  « d'après la fiche / la note de bas de page / le support / la consigne de l'examen ». La source (TD, sujet, fiche) va
  dans `x` ou entre parenthèses après des données complètes (demande de l'élève, novembre 2026).
- Toute affirmation « ce qui tombe au partiel » doit être vérifiée dans les sujets (dates : partiel nov. 2017 =
  promo 2022, …, oct. 2024 = promo 2029).
- Décimales à la française (2,5 V), espace avant l’unité, signe moins « − ». L’espace entre un nombre et son unité
  devient insécable à l’affichage (`REV.util.tidy`, appliqué à tout le texte, même ajouté par script) : une espace
  simple suffit dans les sources.
- Lire le sens des flèches sur la figure d’origine avant tout calcul (TD 1 Ex 9 : I₁ monte, U = 35 V, pas −5 V).

## Vérifier

```
python3 -m http.server 8765 --bind 127.0.0.1 &
NODE_PATH=$(npm root -g) node tools/check.js http://127.0.0.1:8765/ "index.html,qcm/index.html,elec/index.html" ./shots shots
NODE_PATH=$(npm root -g) node tools/elshot.js "http://127.0.0.1:8765/elec/entrainement.html" "#p2024-ex3a" ./shots/x "#p2024-ex3a [data-act=sol]:1"
```
`check.js` signale les erreurs console et tout débordement horizontal (1280 px et 375 px, clair et sombre).
`node tools/check_i18n.js` vérifie la version anglaise (à lancer après toute modification de contenu).
`python3 tools/check_fr.py` repère les titres, paragraphes et étiquettes restés en français dans les pages anglaises
(`check_i18n.js` ne les voit pas : un titre de partie de `phys2/cours-2-circulaire.en.html` l'était resté jusqu'en décembre 2026).

## Mise en ligne

Site public : https://epita.arthurjeaugey.com, servi par GitHub Pages depuis la branche `main` (dossier racine ;
`CNAME` = domaine, `.nojekyll`). Ce qui est sur `main` est en ligne : y fusionner le travail une fois vérifié.

## Aperçu claude.ai

Aperçu privé du site : https://claude.ai/artifact/4ERsrJDktPHYY92et9KQmH. Pour le mettre à jour,
`python3 tools/artifact_entry.py <dossier>` produit la page d’entrée et `files.json`, puis publier cette page avec
ces fichiers en passant l’URL ci-dessus (`url`) pour garder le même lien. L'aperçu est limité à 512 fichiers : depuis le
C (novembre 2026), il garde le bimestre en cours, les pages partagées et toutes les données, sans les pages des matières du
B1 ni les polices KaTeX inutilisées (`artifact_entry.py`, `B1_DIRS`, `KATEX_UNUSED`) ; le site public, lui, a tout. Un
fichier retiré de la liste se supprime de l'aperçu en le publiant à `null`.
