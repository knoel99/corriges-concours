# BCE ECG — Maths appliquées (ESSEC-HEC) 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

**Nature de l'épreuve.** Concours BCE (Banque commune d'épreuves), filière ECG (économique et commerciale, voie générale), session 2023, épreuve de « Mathématiques appliquées » commune à l'ESSEC et à HEC Paris. Le sujet porte le **code sujet 288** et compte **9 pages** d'après la page de garde. La durée et la calculatrice ne sont pas lisibles sur la page de garde disponible ; pour mémoire, les épreuves de mathématiques de la BCE en filière ECG durent usuellement 4 heures sans calculatrice — **à confirmer sur la page 2 du scan** dès que le texte de l'énoncé sera disponible.

**Thèmes attendus.** D'après le programme officiel de mathématiques appliquées-informatique ECG (2021), conservé localement dans `data/sources/programmes/`, l'épreuve mobilise l'ensemble du programme de première et seconde années : analyse, algèbre linéaire et calcul matriciel de ECG 1, probabilités discrètes puis à densité, graphes (finis en ECG 1, probabilistes en ECG 2), convergences et estimation de ECG 2, ainsi que l'informatique et l'algorithmique annuels (Python, graphes et plus courts chemins, simulation, bases de données SQL). Les sujets de cette épreuve comportent usuellement un ou plusieurs exercices et un problème, avec des questions numérotées et parfois des scripts Python ou des requêtes SQL à compléter.

**État de la source et blocage.** Le seul texte local, `data/sources/annales/bce_ecg_maths-appliquees-essec-hec_2023/sujet.txt`, ne contient que la page de garde (268 octets : « Code sujet : 288 », « 1/9 … 9/9 », « IMPRIMERIE NATIONALE – 23 1105 – D'après documents fournis »). Le PDF (`sujet.pdf`, 3 947 412 octets, 9 pages) est un **scan sans couche texte** au-delà de la page de garde : les pages 2 à 9 sont des images. Dans cette session (outils de lecture/écriture de fichiers texte uniquement, aucun shell ni exécution, lecteurs de fichiers refusant les binaires, aucun accès web — les connecteurs externes sont refusés), **aucun énoncé, aucune question, aucune donnée ni aucune figure des pages 2 à 9 n'est lisible**. Le registre du dépôt donne les URL officielles (`src/bellecopie/corpus/banques_donnees/bce_archives_2023.py`) : sujet `https://www.concours-bce.com/sites/default/files/2023-05/288.pdf` et document de correction publié en novembre 2023 (`https://www.concours-bce.com/sites/default/files/2023-11/288%20-%20Math%C3%A9matiques%20appliqu%C3%A9es%20%20ESSEC.HEC%20Paris%202023.pdf`). Le dépôt ne rouvre pas les PDF BCE (« liens uniquement », voir `docs/couverture-nationale/commerce-lettres.md`).

**Conséquence.** Il n'y a aucune question lisible à laquelle accrocher une indication ou une solution : ce guidé ne contient donc aucune section `### Q<n>`. Conformément à la règle « n'invente rien », aucune question, aucune donnée et aucune réponse n'est reconstituée de mémoire. Les indications ci-dessous portent sur la méthode pour débloquer la lecture du sujet, et les rappels de cours ci-après couvrent le programme de l'épreuve, dans lequel toute question de ce sujet se situe.

## Lire l'énoncé malgré le scan

> [!INDICATION]
> Ne jamais reconstituer l'énoncé de mémoire : avec un sujet scanné, la seule source fiable est une transcription (OCR) ou le texte officiel. Ici, la transcription locale s'arrête à la page de garde, donc le contenu des pages 2 à 9 est inconnu.

> [!INDICATION]
> Pour débloquer : faire produire une OCR des 9 pages de `sujet.pdf` par un outil externe (par exemple `ocrmypdf`/Tesseract, ou la couche texte d'un lecteur PDF), déposer le résultat en `sujet.md` à côté du PDF, puis relire le sujet en entier et lister les questions avec leur numérotation exacte avant toute rédaction de corrigé.

> [!INDICATION]
> Autre piste : dans une session ayant accès au web, ouvrir l'URL officielle du sujet (`2023-05/288.pdf`) ou le document de correction de novembre 2023 référencés dans le registre ; le manifeste accepte `sujet.md` comme transcription OCR, le PDF faisant foi.

#### Solution

Méthode retenue dans cette session : constat du blocage, aucune fabrication. Dès qu'une transcription existera, la procédure standard s'applique — lire le sujet en entier, établir la liste exhaustive des questions (numérotation exacte, parties, durée, calculatrice, données numériques, figures), puis rédiger le brut (`### Q<n>` puis `#### Solution` pour chaque question) et le guidé (indications graduées par question, rappels de cours, bilan).

## Programme de l'épreuve et rappels de cours

Rappels issus des programmes officiels ECG 1 et ECG 2, mathématiques appliquées-informatique (2021), lus dans `data/sources/programmes/programme_ecg1_maths-appliquees_2021.md` et `data/sources/programmes/programme_ecg2_maths-appliquees_2021.md`. C'est le périmètre dans lequel toute question de cette épreuve se situe.

**ECG 1, premier semestre.** Raisonnement et vocabulaire ensembliste (logique, récurrence, ensembles et applications) ; calcul matriciel et résolution de systèmes linéaires ; théorie des graphes (graphes non orientés, connexité, arbres) ; suites de nombres réels (convergence, suites usuelles, équivalents) ; fonctions réelles d'une variable (limite, continuité, dérivabilité, étude globale, représentations graphiques) ; probabilités et statistiques (statistiques univariées, événements, coefficients binomiaux, probabilité, probabilité conditionnelle, indépendance).

**ECG 1, second semestre.** L'espace $\mathbb{R}^n$, sous-espaces vectoriels et applications linéaires ; calcul différentiel (dérivation, dérivées successives, convexité) ; équations différentielles linéaires à coefficients constants ; intégration sur un segment et techniques de calcul ; étude élémentaire des séries ; probabilités : espace probabilisé, variables aléatoires réelles, variables aléatoires discrètes et moments, lois usuelles discrètes (Bernoulli, binomiale, géométrique, de Poisson).

**ECG 2, troisième semestre.** Algèbre linéaire : espaces vectoriels de dimension finie, endomorphismes, réduction des matrices carrées (éléments propres, diagonalisation, triangularisation) ; compléments d'analyse : systèmes différentiels linéaires à coefficients constants, comparaison de suites et de fonctions, suites récurrentes du type $u_{n+1}=f(u_n)$, compléments sur les séries, développements limités, intégration généralisée ; probabilités et statistiques : statistiques bivariées, couples de variables aléatoires discrètes, suites de variables aléatoires discrètes.

**ECG 2, quatrième semestre.** Fonctions numériques de deux variables réelles : continuité sur $\mathbb{R}^2$, calcul différentiel (dérivées partielles, gradient), extrema ; probabilités : graphes probabilistes et chaînes de Markov, variables aléatoires à densité (lois usuelles : uniforme, exponentielle, normale), compléments sur les variables aléatoires réelles, convergences et approximations (inégalités de Markov et de Bienaymé-Tchebychev, loi faible des grands nombres, convergence en loi, théorème central limite), estimation ponctuelle et par intervalle de confiance.

**Informatique et algorithmique (enseignement annuel).** ECG 1 : algorithmique des listes en Python, statistiques descriptives et analyse de données, approximation numérique, graphes finis et plus courts chemins, simulation de phénomènes aléatoires, bibliothèques `numpy`, `numpy.random`, `numpy.linalg`, `pandas`, `matplotlib.pyplot` ; ECG 2 : bases de données (commandes SQL exigibles), équations et systèmes différentiels, statistiques descriptives bivariées, chaînes de Markov, estimation ponctuelle ou par intervalle de confiance.

**Formules usuelles du programme à avoir en tête** (rappels de cours, toutes au programme de l'épreuve) :

- Espérance d'une variable aléatoire discrète, pour une variable $X$ à valeurs dans $\{x_1,\dots,x_n\}$ :

$$E(X)=\sum_{k=1}^{n}x_k\,P(X=x_k)$$

- Variance et écart-type :

$$V(X)=E\!\left(X^2\right)-\left(E(X)\right)^2$$

- Loi binomiale $\mathcal{B}(n,p)$, pour $k\in\llbracket 0,n\rrbracket$ :

$$P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}$$$

- Inégalité de Markov, pour une variable $X\geq 0$ et $a>0$ :

$$P(X\geq a)\leq\frac{E(X)}{a}$$

- Inégalité de Bienaymé-Tchebychev, pour $a>0$ :

$$P\!\left(\lvert X-E(X)\rvert\geq a\right)\leq\frac{V(X)}{a^2}$$

- Loi faible des grands nombres, pour $(X_k)$ i.i.d. d'espérance $m$ et de variance $\sigma^2$, avec $\overline{X_n}=\frac{1}{n}\sum_{k=1}^{n}X_k$ :

$$\overline{X_n}\xrightarrow[n\to\infty]{P}m$$

- Théorème central limite :

$$\sqrt{n}\,\frac{\overline{X_n}-m}{\sigma}\xrightarrow[n\to\infty]{\mathcal{L}}\mathcal{N}(0,1)$$

- Intervalle de confiance asymptotique de niveau 95 % pour une proportion $p$, à partir d'une fréquence observée $f_n$ sur $n$ observations :

$$\left[\,f_n-1{,}96\sqrt{\frac{f_n(1-f_n)}{n}}\,;\,f_n+1{,}96\sqrt{\frac{f_n(1-f_n)}{n}}\,\right]$$

- Variable aléatoire à densité $f$, pour $a\leq b$ :

$$P(a\leq X\leq b)=\int_a^b f(x)\,dx$$

- Densité de la loi normale $\mathcal{N}(m,\sigma^2)$ :

$$f(x)=\frac{1}{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(x-m)^2}{2\sigma^2}\right)$$

- Loi exponentielle de paramètre $\lambda>0$, mémoire sans vieillissement :

$$P(X\geq t)=e^{-\lambda t}$$

- Chaîne de Markov homogène à deux états, de matrice de transition $P$ et de loi de probabilité à l'instant $n$ notée $\mu_n$ (vecteur ligne) :

$$
P=\begin{pmatrix}1-p & p\\ q & 1-q\end{pmatrix}
$$

$$
\mu_{n+1}=\mu_n P
$$

## Bilan

- **Méthode à retenir pour ce sujet** : tant que le texte de l'énoncé n'est pas disponible (scan non OCRisé, PDF binaire illisible avec les outils de la session, aucun accès web), aucun corrigé question par question n'est possible sans inventer ; la bonne pratique est de consigner le blocage dans la revue et de demander la transcription, plutôt que de produire des `### Q<n>` fictifs.
- **Pré-requis à revoir en attendant** (programme ECG maths appliquées-informatique 2021, lu localement) : calcul matriciel et systèmes linéaires, théorie des graphes finis, suites et fonctions d'une variable, probabilités discrètes et lois usuelles, $\mathbb{R}^n$ et réduction des matrices, chaînes de Markov, variables aléatoires à densité, convergences (Markov, Bienaymé-Tchebychev, LLN, TCL), estimation et intervalles de confiance, exigibles Python/SQL (listes, graphes et plus courts chemins, simulation, bases de données).
- **Questions classiques transposables** : aucune ne peut être citée ici, faute d'énoncé lisible ; elles seront listées dès la transcription disponible.
- **Limites** : pages 2 à 9 du sujet (code 288) illisibles dans la source locale (scan sans couche texte au-delà de la page de garde) ; durée et calculatrice non lisibles ; voir `revue_bce_ecg_maths-appliquees-essec-hec_2023.md` pour le détail des recherches effectuées et des pistes de déblocage.
