# BCE ECG — Maths 2 approfondies (ESCP-HEC) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

**Nature de l'épreuve.** Concours BCE (Banque commune d'épreuves), filière ECG (économique et commerciale, voie générale), session 2024, épreuve de « Mathématiques 2 — approfondies » commune à l'ESCP et HEC Paris. Le sujet porte le **code sujet 283** et compte **7 pages** d'après la page de garde. La durée et la calculatrice ne sont pas lisibles sur la page de garde disponible ; pour mémoire, les épreuves de mathématiques de la BCE en filière ECG durent usuellement 4 heures sans calculatrice — **à confirmer sur la page 2 du scan** dès que le texte de l'énoncé sera disponible.

**Thèmes attendus.** D'après le programme officiel de mathématiques approfondies ECG (2021), conservé localement dans `data/sources/programmes/`, l'épreuve mobilise l'ensemble du programme de première et seconde années : analyse et algèbre linéaire de ECG 1, compléments d'algèbre linéaire et bilinéaire, calcul différentiel sur $\mathbb{R}^n$, probabilités (variables à densité, convergences, estimation) et travaux pratiques Python de ECG 2. Les sujets de cette épreuve comportent usuellement un ou plusieurs exercices et un problème, avec des questions numérotées et parfois des scripts Python à compléter.

**État de la source et blocage.** Le seul texte local, `data/sources/annales/bce_ecg_maths-2-approfondies-escp-hec_2024/sujet.txt`, ne contient que la page de garde (239 octets : « Code sujet : 283 », « 1/7 … 7/7 », « IMPRIMERIE NATIONALE – 24 1178 – D’après documents fournis »). Le PDF (`sujet.pdf`, 3,9 Mo, 7 pages) est un **scan sans couche texte** : les pages 2 à 7 sont des images. Dans cette session (outils de lecture/écriture de fichiers texte uniquement, aucun shell ni exécution, lecteurs de fichiers refusant les binaires, aucun accès web), **aucun énoncé, aucune question, aucune donnée ni aucune figure des pages 2 à 7 n'est lisible**. Le registre du dépôt donne les URL officielles (`src/bellecopie/corpus/banques_donnees/bce_archives_2024.py`) : sujet `https://www.concours-bce.com/sites/default/files/2024-04/283.pdf` et corrigé publié par la banque `https://www.concours-bce.com/sites/default/files/2024-10/283%20-%20Math%C3%A9matiques%202%20appro%20HEC%20Paris.ESCP%20BS.pdf` ; mais aucun contenu n'en est extrait localement (le dépôt ne rouvre pas les PDF BCE, « liens uniquement »).

**Conséquence.** Il n'y a aucune question lisible à laquelle accrocher une indication ou une solution : ce guidé ne contient donc aucune section `### Q<n>`. Conformément à la règle « n'invente rien », aucune question, aucune donnée et aucune réponse n'est reconstituée de mémoire. Les indications ci-dessous portent sur la méthode pour débloquer la lecture du sujet, et les rappels de cours sur le programme de l'épreuve.

## Comment lire l'énoncé malgré le scan

> [!INDICATION]
> Ne jamais reconstituer l'énoncé de mémoire : avec un sujet scanné, la seule source fiable est une transcription (OCR) ou le texte officiel. Ici, la transcription locale s'arrête à la page de garde, donc le contenu des pages 2 à 7 est inconnu.

> [!INDICATION]
> Pour débloquer : faire produire une OCR des 7 pages de `sujet.pdf` par un outil externe (par exemple `ocrmypdf`/Tesseract, ou la couche texte d'un lecteur PDF), déposer le résultat en `sujet.md` à côté du PDF, puis relire le sujet en entier et lister les questions avec leur numérotation exacte avant toute rédaction de corrigé.

#### Solution

Méthode retenue dans cette session : constat du blocage, aucune fabrication. Dès qu'une transcription existera, la procédure standard s'applique — lire le sujet en entier, établir la liste exhaustive des questions (numérotation exacte, parties, durée, calculatrice, données numériques), puis rédiger le brut (`### Q<n>` puis `#### Solution` pour chaque question) et le guidé (indications graduées par question, rappels de cours, bilan).

## Programme de l'épreuve et rappels de cours

Rappels issus des programmes officiels ECG 1 et ECG 2, mathématiques approfondies (2021), lus dans `data/sources/programmes/programme_ecg1_maths-approfondies_2021.md` et `programme_ecg2_maths-approfondies_2021.md`. C'est le périmètre dans lequel toute question de cette épreuve se situe.

**ECG 1, premier semestre.** Logique et vocabulaire ensembliste ; raisonnement par récurrence, sommes et produits ; polynômes ; calcul matriciel (matrices rectangulaires, matrices carrées) et systèmes linéaires ; espaces vectoriels ; suites réelles ; fonctions d'une variable (limite, continuité, dérivation, intégration sur un segment) ; probabilités sur un ensemble fini (lois usuelles).

**ECG 1, second semestre.** Espaces vectoriels de dimension finie, applications linéaires et matrices ; étude asymptotique des suites ; comparaison de fonctions ; séries numériques ; intégrales sur un intervalle quelconque ; dérivées successives, formules de Taylor, développements limités ; extremum et fonctions convexes ; probabilités sur un ensemble quelconque ; travaux pratiques Python.

**ECG 2, troisième semestre.** Algèbre linéaire et bilinéaire : sommes directes de sous-espaces, changement de base, trace, éléments propres des endomorphismes et des matrices carrées, réduction, produit scalaire et espaces euclidiens. Fonctions définies sur $\mathbb{R}^n$ : dérivées partielles, gradient, recherche d'extremum (condition d'ordre 1). Probabilités : compléments sur les variables aléatoires réelles, variables aléatoires à densité (lois usuelles, espérance, variance), $n$-uplets de variables aléatoires, indépendance, sommes de variables aléatoires indépendantes.

**ECG 2, quatrième semestre.** Endomorphismes symétriques d'un espace euclidien, projection orthogonale, réduction des matrices symétriques ; fonctions de $n$ variables de classe $C^2$ sur un ouvert de $\mathbb{R}^n$, recherche d'extrema, extrema sous contraintes d'égalités linéaires ; probabilités : convergence en probabilité et en loi, estimation ponctuelle, intervalles de confiance (y compris asymptotiques), comparaison d'estimateurs. Travaux pratiques Python : commandes exigibles et thèmes (statistiques descriptives bivariées, fonctions de plusieurs variables, simulation de lois, estimation).

**Formules usuelles du programme ECG 2 à avoir en tête** (rappels de cours, toutes au programme) :

- Théorème spectral : toute matrice symétrique réelle est diagonalisable dans une base orthonormée de vecteurs propres.
- Inégalité de Cauchy-Schwarz dans un espace euclidien : pour tous vecteurs $u$ et $v$,

$$\left|\langle u, v\rangle\right| \le \lVert u\rVert\,\lVert v\rVert$$

- Condition d'ordre 1 en un point intérieur : si $f$ admet un extremum local en $a$ et est différentiable en $a$, alors $\nabla f(a) = \vec{0}$.
- Convergence en loi et théorème central limite : si $(X_n)$ est une suite de variables aléatoires indépendantes et de même loi, d'espérance $m$ et de variance $\sigma^2>0$, alors

$$\sqrt{n}\,\frac{\overline{X_n}-m}{\sigma} \xrightarrow[n\to\infty]{\mathcal{L}} \mathcal{N}(0,1)$$

- Intervalle de confiance asymptotique de niveau 95 % pour une proportion $p$, à partir d'une fréquence observée $f_n$ sur $n$ observations :

$$\left[\,f_n - 1{,}96\,\sqrt{\frac{f_n(1-f_n)}{n}}\,;\,f_n + 1{,}96\,\sqrt{\frac{f_n(1-f_n)}{n}}\,\right]$$

## Bilan

- **Méthode à retenir pour ce sujet** : tant que le texte de l'énoncé n'est pas disponible (scan non OCRisé), aucun corrigé question par question n'est possible sans inventer ; la bonne pratique est de consigner le blocage dans la revue et de demander la transcription, plutôt que de produire des `### Q<n>` fictifs.
- **Pré-requis à revoir en attendant** (programme ECG maths approfondies 2021, lu localement) : réduction des endomorphismes et théorème spectral, espaces euclidiens et projection orthogonale, calcul différentiel sur $\mathbb{R}^n$ et recherche d'extrema, variables aléatoires à densité et lois usuelles, convergences (en probabilité, en loi, TCL), estimation ponctuelle et intervalles de confiance, exigibles Python (listes, tableaux, simulation, représentation graphique).
- **Questions classiques transposables** : aucune ne peut être citée ici, faute d'énoncé lisible ; elles seront listées dès la transcription disponible.
- **Limites** : pages 2 à 7 du sujet (code 283) illisibles dans la source locale (scan sans couche texte) ; durée et calculatrice non lisibles ; voir `revue_bce_ecg_maths-2-approfondies-escp-hec_2024.md` pour le détail des recherches effectuées et des pistes de déblocage.
