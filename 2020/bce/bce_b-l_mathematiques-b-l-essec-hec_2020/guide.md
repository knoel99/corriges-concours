# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de **Mathématiques B/L (ESSEC-HEC)** du concours **BCE**, filière littéraire **B/L** (programme ENS B/L), session **2020**. D'après les en-têtes lisibles de la source : code sujet **284**, énoncé paginé de **8 pages** (« 1/8 » à « 8/8 », « Tournez la page S.V.P. » en pied des pages 1, 3, 5 et 7), pied de page « IMPRIMERIE NATIONALE – 20 1071 – D'après documents fournis ». Le sujet est publié sur le site de la banque sous la référence `2020-07/284.pdf` (concours-bce.com), avec un rapport de jury référencé sous `2021-02/284 - 2020 Maths BL.pdf`, non présent dans le dépôt local (métadonnées de `src/bellecopie/corpus/banques_donnees/bce_archives_2020.py`).

Ce guide accompagne le corrigé brut. Son mode d'emploi habituel est : chercher seul sur le sujet, lire une indication en cas de blocage, réessayer, puis seulement lire la solution. **Ici, aucune solution question par question n'est fournie** : la raison en est donnée dans la section suivante, et elle tient à la source, pas à la matière.

## Limite de la source et conduite à tenir

**Ce que contient exactement la source lisible.** Le fichier `data/sources/annales/bce_b-l_mathematiques-b-l-essec-hec_2020/sujet.txt` (278 octets, lu en entier) ne contient que : la ligne « Code sujet : 284 » ; les marqueurs de pagination « 1/8 », « 2/8 », « 3/8 », « 4/8 », « 5/8 », « 6/8 », « 7/8 », « 8/8 » (séparés par des sauts de page, avec « Tournez la page S.V.P. » aux pages 1, 3, 5 et 7) ; le pied « IMPRIMERIE NATIONALE – 20 1071 – D'après documents fournis » (en capitales espacées dans l'extraction). Aucune autre chaîne de caractères : ni consignes de la page 1 (date, durée, calculatrice, documents autorisés), ni exercice, ni problème, ni question numérotée, ni donnée numérique, ni figure. Le PDF associé (`sujet.pdf`, 3 871 331 octets) est un binaire refusé par l'outil de lecture de fichiers de cette session ; avec les seuls outils de lecture et d'écriture de fichiers (pas de shell, aucune exécution, aucun accès web), les 8 pages scannées sont illisibles ici.

> [!INDICATION]
> Une transcription lisible de l'énoncé (fichier `sujet.md` dans le dossier de l'épreuve, ou OCR du PDF `284.pdf`) est le prérequis absolu : c'est elle qui fait foi pour la numérotation des questions, jamais une reconstruction de mémoire.

> [!INDICATION]
> Ne jamais inventer une question, une donnée numérique ou une figure illisible : un champ illisible vaut « ? », et la limite est consignée dans la revue.

> [!PIEGE]
> Ne pas confondre cette épreuve avec les épreuves de mathématiques des voies ECG/ECT de la même banque : la filière B/L a son propre programme (programme ENS B/L) et sa propre épreuve (code 284).

> [!METHODE]
> Dès qu'une transcription lisible est disponible : lire l'intégralité des 8 pages avant de commencer, noter la numérotation exacte des questions, repérer les questions indépendantes et les chaînes de questions, et traiter d'abord les questions courtes.

**Conséquence sur la structure de ce corrigé guidé.** D'après la session 2026 de la même épreuve, seule à disposer d'une extraction complète (16 915 octets : « L'énoncé comporte un exercice et un problème »), ce type d'épreuve (code sujet 284) est une épreuve à questions. Le gabarit prévu est donc : pour chaque question, un titre `### Q<n>`, une à trois indications graduées `> [!INDICATION]` placées avant la solution (elles ne donnent jamais le résultat), puis une `#### Solution` rédigée complète, avec des rappels de cours et, quand ils apportent quelque chose, des encadrés `[!METHODE]` ou `[!PIEGE]`. **Aucune question n'étant lisible dans la source, aucune de ces sections n'est ouverte** : rédiger des indications ou des solutions sans l'énoncé reviendrait à inventer le sujet, ce que la règle du lot interdit (« n'inventer rien »). Ce guidé dépasse le brut (au-delà du ratio de 1,2 attendu) uniquement parce qu'il détaille l'analyse de la source, la conduite à tenir et les rappels de cours utiles dès que l'énoncé sera lisible.

## Rappels de cours — programme de mathématiques de la filière B/L

Ces rappels portent sur le programme de l'épreuve (programme ENS B/L), indépendamment de l'énoncé illisible ; ils préparent la rédaction du corrigé question par question dès qu'une transcription sera disponible.

### Analyse

**Suites.** Toute suite monotone est convergente ; si $(u_n)$ est croissante et non majorée, alors $u_n \to +\infty$. Deux suites équivalentes ($u_n \sim v_n$) ont même limite finie ou infinie.

**Séries à termes positifs.** Si $0 \le u_n \le v_n$ et $\sum v_n$ converge, alors $\sum u_n$ converge. Critère de Riemann :

$$\int_1^{+\infty} \frac{dt}{t^{\alpha}} \text{ converge si et seulement si } \alpha > 1$$

**Intégration sur un segment.** Formule fondamentale :

$$\int_a^b f'(t)\,dt = f(b) - f(a)$$

Intégration par parties :

$$\int_a^b u(t)v'(t)\,dt = \bigl[u(t)v(t)\bigr]_a^b - \int_a^b u'(t)v(t)\,dt$$

Changement de variable $t = \varphi(x)$ avec $\varphi$ de classe $C^1$ :

$$\int_{\varphi(a)}^{\varphi(b)} f(t)\,dt = \int_a^b f(\varphi(x))\,\varphi'(x)\,dx$$

**Intégrales généralisées.** Convergence par comparaison au voisinage d'une borne (critères de Riemann) ; valeur usuelle :

$$\int_0^1 t^{\alpha}\,dt = \frac{1}{\alpha+1} \quad (\alpha > -1)$$

**Développements usuels.** Formule de Taylor-Young à l'ordre $n$ en $a$ :

$$f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k + o\bigl((x-a)^n\bigr)$$

### Algèbre linéaire et euclidienne

**Espaces vectoriels de dimension finie.** Si $f : E \to F$ est linéaire et $\dim E$ finie :

$$\dim E = \dim \ker f + \dim \operatorname{Im} f$$

**Matrices.** Une matrice carrée $A$ est inversible si et seulement si $\det A \neq 0$. Exemple de matrice $2 \times 2$ :

$$A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$$

$$\det A = ad - bc$$

**Réduction.** Valeur propre : $\lambda$ tel que $\ker(A - \lambda I) \neq \{0\}$. Une matrice est diagonalisable si et seulement si la somme des dimensions des sous-espaces propres égale la dimension de l'espace ; en dimension finie, un polynôme caractéristique scindé à racines simples est un critère suffisant usuel de diagonalisabilité.

**Espaces euclidiens.** Inégalité de Cauchy-Schwarz : pour tous vecteurs $x, y$ :

$$|\langle x, y \rangle| \le \lVert x \rVert \, \lVert y \rVert$$

### Probabilités

**Lois usuelles discrètes.** Loi de Poisson de paramètre $\lambda > 0$, pour $k \in \mathbb{N}$ :

$$\mathbb{P}(X = k) = e^{-\lambda}\frac{\lambda^k}{k!}$$

Loi binomiale $\mathcal{B}(n, p)$ :

$$\mathbb{P}(X=k) = \binom{n}{k} p^k (1-p)^{n-k}$$

**Variables à densité.** Si $X$ admet une densité $f$ :

$$\mathbb{P}(X \in I) = \int_I f(x)\,dx$$

Loi normale centrée réduite :

$$f(x) = \frac{1}{\sqrt{2\pi}}\,e^{-x^2/2}$$

**Espérance et variance.** Pour une variable à densité :

$$\mathbb{E}(X) = \int_{\mathbb{R}} x f(x)\,dx$$

$$\mathbb{V}(X) = \mathbb{E}\bigl(X^2\bigr) - \bigl(\mathbb{E}(X)\bigr)^2$$

**Inégalités et théorèmes limites.** Inégalité de Markov (pour $X \ge 0$) :

$$\mathbb{P}(X \ge a) \le \frac{\mathbb{E}(X)}{a}$$

Inégalité de Bienaymé-Tchebychev :

$$\mathbb{P}\bigl(|X - \mathbb{E}(X)| \ge \varepsilon\bigr) \le \frac{\mathbb{V}(X)}{\varepsilon^2}$$

Loi faible des grands nombres : pour $(X_n)$ i.i.d. d'espérance $\mu$ et de variance $\sigma^2$, avec $S_n = X_1 + \dots + X_n$ :

$$\frac{S_n}{n} \xrightarrow{\mathbb{P}} \mu$$

Théorème central limite :

$$\frac{S_n - n\mu}{\sigma\sqrt{n}} \xrightarrow{\mathcal{L}} \mathcal{N}(0, 1)$$

## Bilan

- **Méthode à retenir** : la production d'un corrigé question par question exige une transcription lisible de l'énoncé ; sans elle, on documente la limite au lieu d'inventer (règle « n'inventer rien », appliquée ici à l'ensemble du sujet, pas seulement aux figures).
- **Prérequis à revoir** (programme B/L) : suites et séries, intégration sur un segment et intégrales généralisées, développements usuels, rang et réduction des endomorphismes, espaces euclidiens, lois usuelles et théorèmes limites — rappels donnés ci-dessus.
- **Procédure de reprise une fois l'énoncé lisible** : OCR page par page des 8 pages du PDF `2020-07/284.pdf` avec contrôle des formules et des matrices (procédure de `docs/PROMPTS-SESSIONS.md`, section 3), puis rédaction du brut — toutes les questions dans la numérotation exacte du sujet, chaque affirmation justifiée, résultats finaux mis en évidence (formule encadrée ou phrase-conclusion en gras) — et du guidé — indications graduées de la plus vague à la plus précise placées avant chaque `#### Solution`, rappels de cours, taille visée au moins 1,2 fois le brut.
- **Questions classiques transposables à d'autres sujets** : aucune identifiée, faute d'énoncé lisible ; les corrigés de la session 2026 de la même épreuve (texte lisible) montrent la structure attendue d'un brut et d'un guidé pour cette épreuve.
- **Rien n'a été inventé** : ce guidé ne contient aucune question, aucune indication portant sur une question, aucune solution et aucune figure fabriquées ; la limite est signalée ici et en détail dans la revue (`revue_bce_b-l_mathematiques-b-l-essec-hec_2020.md`).
