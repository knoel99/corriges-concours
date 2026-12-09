# BCE ECE — Mathématiques E (ESSEC-HEC) 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de **Mathématiques E (ESSEC-HEC)** du concours **BCE**, filière **ECE**, session **2020**. D'après les en-têtes lisibles de la source : code sujet **288**, énoncé de **8 pages**, pied de page « IMPRIMERIE NATIONALE – 20 1075 – D'après documents fournis ». Le sujet est publié sur le site de la banque sous la référence `2020-07/288.pdf` (concours-bce.com), avec un rapport de jury référencé sous `2020-10/288 - 2020 Maths E.pdf`, non présent dans le dépôt local.

Ce guide accompagne le corrigé brut. Son mode d'emploi habituel est : chercher seul sur le sujet, lire une indication en cas de blocage, réessayer, puis seulement lire la solution. **Ici, aucune solution question par question n'est fournie** : la raison en est donnée dans la section suivante, et elle tient à la source, pas à la matière.

## Limite de la source et conduite à tenir

**Ce que contient exactement la source lisible.** Le fichier `data/sources/annales/bce_ece_mathematiques-e-essec-hec_2020/sujet.txt` (699 octets, lu en entier) ne contient que : la ligne « Code sujet : 288 » ; les marqueurs de pagination « 1/8 » à « 8/8 » (séparés par des sauts de page, avec « Tournez la page S.V.P. » aux pages 1, 3, 5 et 7) ; le paragraphe de la page 6 ; le pied « IMPRIMERIE NATIONALE – 20 1075 – D'après documents fournis » (en capitales espacées dans l'extraction). Le paragraphe de la page 6, seul texte continu extrait, est :

```text
Le groupe de mineurs A est ensuite déclaré vainqueur s’il se trouve un instant t' ≥ t où le
nombre de problèmes résolus par A dans la liste des problèmes résolus depuis le début
du jeu, est strictement supérieur au nombre de ceux résolus par B dans cette même liste.
On note Gn cet événement.
```

Aucun autre caractère : ni consignes de la page 1 (date, durée, calculatrice, documents autorisés), ni exercice, ni problème, ni question numérotée, ni donnée numérique, ni figure. Le PDF associé (`sujet.pdf`, 3 898 807 octets) est un binaire refusé par l'outil de lecture de fichiers de cette session ; aucune exécution (OCR) ni aucun accès web n'est disponible, de sorte que les 8 pages scannées sont illisibles ici.

> [!INDICATION]
> Une transcription lisible de l'énoncé (fichier `sujet.md` dans le dossier de l'épreuve, ou OCR du PDF `288.pdf`) est le prérequis absolu : c'est elle qui fait foi pour la numérotation des questions, jamais une reconstruction de mémoire.

> [!INDICATION]
> Ne jamais inventer une question, une donnée numérique ou une figure illisible : un champ illisible vaut « ? », et la limite est consignée dans la revue.

> [!INDICATION]
> Le paragraphe lisible de la page 6 définit seulement l'événement $G_n$ : le groupe de mineurs A est déclaré vainqueur s'il existe un instant $t' \geq t$ où son nombre cumulé de problèmes résolus depuis le début du jeu dépasse strictement celui de B. Toute question portant sur $\mathbb{P}(G_n)$ ou sur la loi du jeu nécessitera le modèle des pages illisibles (loi des instants de résolution, indépendance entre mineurs, probabilités associées) ; ne supposer aucun modèle particulier sans l'énoncé.

> [!PIEGE]
> Ne pas confondre cette épreuve avec les mathématiques des autres voies de la banque BCE : ECS « Mathématiques S (ESSEC-HEC) » (code 282), ECS « Mathématiques 2 S (ESCP-HEC) » (code 283), B/L « Mathématiques B/L (ESSEC-HEC) » (code 284), ou les épreuves de la filière ECT. La filière ECE a sa propre épreuve, de code 288 en 2020.

> [!METHODE]
> Dès qu'une transcription lisible est disponible : lire l'intégralité des 8 pages avant de commencer, noter la numérotation exacte des questions, repérer les questions indépendantes et les chaînes de questions, et traiter d'abord les questions courtes.

**Conséquence sur la structure de ce corrigé guidé.** D'après la session 2019 de la même épreuve (code 288, corrigé publié lu sur les images du PDF), ce type d'épreuve est une épreuve à questions composée d'un exercice et d'un problème. Le gabarit prévu est donc : pour chaque question, un titre `### Q<n>`, une à trois indications graduées `> [!INDICATION]` placées avant la solution (elles ne donnent jamais le résultat), puis une `#### Solution` rédigée complète, avec des rappels de cours et, quand ils apportent quelque chose, des encadrés `[!METHODE]` ou `[!PIEGE]`. **Aucune question n'étant lisible dans la source, aucune de ces sections n'est ouverte** : rédiger des indications ou des solutions sans l'énoncé reviendrait à inventer le sujet, ce que la règle du lot interdit (« n'inventer rien »). Ce guidé dépasse le brut (au-delà du ratio de 1,2 attendu) uniquement parce qu'il détaille l'analyse de la source, la conduite à tenir et les rappels de cours utiles dès que l'énoncé sera lisible.

## Rappels de cours — programme de mathématiques de la voie ECE (session 2020)

Ces rappels portent sur les grands domaines du programme de mathématiques de la filière ECE, indépendamment de l'énoncé illisible ; ils préparent la rédaction du corrigé question par question dès qu'une transcription sera disponible. Le programme de la voie ECE comporte aussi un volet algorithmique (Scilab) — repère : le corrigé publié de la session 2019 (code 288) comporte des questions portant sur des scripts Scilab. Le paragraphe lisible de 2020 évoquant un jeu entre deux mineurs avec cumuls de problèmes résolus, une place particulière est faite ci-dessous aux probabilités sur un univers fini et aux sommes de variables aléatoires.

### Analyse

**Suites.** Toute suite monotone est convergente ; si $(u_n)$ est croissante et non majorée, alors $u_n \to +\infty$. Deux suites équivalentes ($u_n \sim v_n$) ont même limite finie ou infinie.

**Séries à termes positifs.** Si $0 \le u_n \le v_n$ et $\sum v_n$ converge, alors $\sum u_n$ converge. Critère de Riemann :

$$\int_1^{+\infty} \frac{dt}{t^{\alpha}} \text{ converge si et seulement si } \alpha > 1$$

**Intégration sur un segment.** Formule fondamentale :

$$\int_a^b f'(t)\,dt = f(b) - f(a)$$

**Développements limités.** Formule de Taylor-Young à l'ordre $n$ en $a$ :

$$f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k + o\bigl((x-a)^n\bigr)$$

### Algèbre linéaire et euclidienne

**Espaces vectoriels de dimension finie.** Si $f : E \to F$ est linéaire et $\dim E$ finie :

$$\dim E = \dim \ker f + \dim \operatorname{Im} f$$

**Matrices et déterminants.** Une matrice carrée $A$ est inversible si et seulement si $\det A \neq 0$. En dimension 2 :

$$A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$$

$$\det A = ad - bc$$

**Réduction.** Valeur propre : $\lambda$ tel que $\ker(A - \lambda I) \neq \{0\}$. Une matrice est diagonalisable si et seulement si la somme des dimensions des sous-espaces propres égale la dimension de l'espace.

**Espaces euclidiens.** Inégalité de Cauchy-Schwarz, pour tous vecteurs $x$, $y$ :

$$|\langle x, y \rangle| \le \lVert x \rVert \, \lVert y \rVert$$

### Probabilités

**Univers fini et dénombrement.** Sur un univers $\Omega$ fini, en cas d'équiprobabilité :

$$\mathbb{P}(A) = \frac{\operatorname{Card}(A)}{\operatorname{Card}(\Omega)}$$

Formule des probabilités totales, pour une partition $(A_i)$ de $\Omega$ :

$$\mathbb{P}(B) = \sum_i \mathbb{P}(A_i)\,\mathbb{P}_{A_i}(B)$$

**Lois usuelles discrètes.** Loi binomiale $\mathcal{B}(n, p)$ :

$$\mathbb{P}(X=k) = \binom{n}{k} p^k (1-p)^{n-k}$$

Loi de Poisson de paramètre $\lambda > 0$ :

$$\mathbb{P}(X = k) = e^{-\lambda}\frac{\lambda^k}{k!}$$

**Variables à densité.** Loi normale centrée réduite :

$$f(x) = \frac{1}{\sqrt{2\pi}}\,e^{-x^2/2}$$$

**Espérance et variance.** Pour une variable à densité :

$$\mathbb{E}(X) = \int_{\mathbb{R}} x f(x)\,dx$$

$$\mathbb{V}(X) = \mathbb{E}\bigl(X^2\bigr) - \bigl(\mathbb{E}(X)\bigr)^2$$

**Sommes de variables aléatoires ; cumuls d'événements.** Si $X_1, \dots, X_n$ sont indépendantes :

$$\mathbb{E}\Bigl(\sum_{i=1}^n X_i\Bigr) = \sum_{i=1}^n \mathbb{E}(X_i)$$

$$\mathbb{V}\Bigl(\sum_{i=1}^n X_i\Bigr) = \sum_{i=1}^n \mathbb{V}(X_i)$$

Une variable indicatrice $\mathbf{1}_A$ vaut 1 si l'événement $A$ est réalisé, 0 sinon, et $\mathbb{E}(\mathbf{1}_A) = \mathbb{P}(A)$ : compter des réalisations successives (comme les problèmes résolus par chaque groupe de mineurs) revient à sommer des indicatrices.

**Inégalités et théorèmes limites.** Inégalité de Markov, pour $X \ge 0$ :

$$\mathbb{P}(X \ge a) \le \frac{\mathbb{E}(X)}{a}$$$

Inégalité de Bienaymé-Tchebychev :

$$\mathbb{P}\bigl(|X - \mathbb{E}(X)| \ge \varepsilon\bigr) \le \frac{\mathbb{V}(X)}{\varepsilon^2}$$$

Loi faible des grands nombres, pour $(X_n)$ i.i.d. d'espérance $\mu$ et de variance $\sigma^2$, avec $S_n = X_1 + \dots + X_n$ :

$$\frac{S_n}{n} \xrightarrow{\mathbb{P}} \mu$$

Théorème central limite :

$$\frac{S_n - n\mu}{\sigma\sqrt{n}} \xrightarrow{\mathcal{L}} \mathcal{N}(0, 1)$$

## Bilan

- **Méthode à retenir** : la production d'un corrigé question par question exige une transcription lisible de l'énoncé ; sans elle, on documente la limite au lieu d'inventer (règle « n'inventer rien », appliquée ici à l'ensemble du sujet, pas seulement aux figures).
- **Prérequis à revoir** (programme de la voie ECE) : suites et séries, intégration sur un segment, développements limités, rang et réduction des endomorphismes, espaces euclidiens, probabilités (univers fini et dénombrement, lois usuelles, espérance et variance, indépendance et sommes de variables, théorèmes limites), volet algorithmique (Scilab) — rappels donnés ci-dessus.
- **Procédure de reprise une fois l'énoncé lisible** : OCR page par page des 8 pages du PDF `2020-07/288.pdf` avec contrôle des formules et des matrices, puis rédaction du brut — toutes les questions dans la numérotation exacte du sujet, chaque affirmation justifiée, résultats finaux mis en évidence (formule encadrée ou phrase-conclusion en gras) — et du guidé — indications graduées de la plus vague à la plus précise placées avant chaque `#### Solution`, rappels de cours, taille visée au moins 1,2 fois le brut.
- **Questions classiques transposables à d'autres sujets** : aucune identifiée, faute d'énoncé lisible ; le corrigé publié de la session 2019 (code 288) montre la structure attendue d'un brut et d'un guidé pour cette épreuve.
- **Rien n'a été inventé** : ce guidé ne contient aucune question, aucune indication portant sur une question, aucune solution et aucune figure fabriquées ; la limite est signalée ici et en détail dans la revue (`revue_bce_ece_mathematiques-e-essec-hec_2020.md`).
