# ENS MPI — Informatique fondamentale 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/85834fcd7a0bcdf2b77b25ea141ab4a3d28167b7#diff-1ac6ad83f44cee5c64e45cdcd56546b3570e9670bf28a9de1e66ad56de845cd7) |

## Présentation du sujet

Dans « Concision et ambiguïté », on lit d'abord un même mot dans trois automates à deux états. Ils reconnaissent le même langage et ne diffèrent que par leurs boucles. Que change le nombre de façons d'accepter un mot ? Le sujet aboutit à deux écarts exponentiels sur la taille des automates.

L'épreuve commune MP et MPI dure **quatre heures**, sans calculatrice. Les **34 questions** se répartissent en quatre parties.

- **Partie 1, Q1.1 à Q1.8.** Distinguer choix de transition et choix d'un calcul acceptant. Les petits exemples préparent la preuve par renversement.
- **Partie 2, Q2.1 à Q2.9.** Faire avancer deux calculs sur les mêmes lettres, puis analyser la construction et le parcours d'un graphe. Les dernières questions portent sur les langages définis par un nombre de calculs.
- **Partie 3, Q3.1 à Q3.6.** Reconnaître une lettre à distance fixée de la fin. Une construction fournit une borne supérieure, puis des prolongements bien choisis imposent une borne inférieure.
- **Partie 4, Q4.1 à Q4.11.** Détecter une lettre répétée. La difficulté principale est de passer des chemins dans un automate à une famille génératrice en algèbre linéaire.

**Gestion du temps.** Les deux premières parties sont indépendantes. On peut prévoir 30 minutes pour la première, 65 pour la deuxième, 40 pour la troisième et 90 pour la dernière, puis 15 minutes de relecture. En cas de blocage sur les seuils de Q2.8 ou le rang de Q4.8, le sujet autorise à admettre un résultat pour continuer. Les constructions de Q3.1 et Q4.1 et le décompte de Q4.9 à Q4.11 restent accessibles.

On note $\varepsilon$ le mot vide. Le nombre d'occurrences de $b$ dans $w$ est noté $|w|_b$. L'ensemble des successeurs de $p$ par la lettre $x$ est noté $\delta(p,x)$. Dans les descriptions d'automates, seules les transitions indiquées existent.

## Partie 1 — Déterminisme et ambiguïté

**Rappel de cours.** Un calcul sur un mot de longueur $m$ est une suite de $m+1$ états qui commence dans $I$ et suit les lettres du mot. Il est acceptant si son dernier état est dans $F$. Le degré d'ambiguïté compte seulement ces calculs acceptants. Sur le mot vide, chaque état de $I\cap F$ fournit à lui seul un tel calcul.

### Q1.1
> [!INDICATION]
> Repérer la flèche par laquelle on entre pour la première fois dans l'état à double cercle. Examiner ensuite ce que l'on peut lire avant et après ce passage.

#### Solution

Les trois automates reconnaissent **les mots sur $\{a,b\}$ contenant au moins un $b$**.

### Q1.2
> [!INDICATION]
> Pour chaque état, regrouper les flèches sortantes par lettre. Une boucle compte aussi comme flèche sortante.

#### Solution

Dans la figure 1, seul l'état 1 est initial et seul l'état 2 est final. Les ensembles de successeurs sont les suivants.

| Automate | $\delta(1,a)$ | $\delta(1,b)$ | $\delta(2,a)$ | $\delta(2,b)$ |
|---|---|---|---|---|
| $\mathcal A_1$ | $\{1\}$ | $\{1,2\}$ | $\{2\}$ | $\{2\}$ |
| $\mathcal A_2$ | $\{1\}$ | $\{1,2\}$ | $\{2\}$ | $\varnothing$ |
| $\mathcal A_3$ | $\{1\}$ | $\{2\}$ | $\{2\}$ | $\{2\}$ |

Sur $b$, les deux choix depuis 1 rendent **$\mathcal A_1$ et $\mathcal A_2$ non déterministes**. Pour $\mathcal A_3$, chaque couple état-lettre a un unique successeur et l'état initial est unique. **$\mathcal A_3$ est déterministe.**

> [!PIEGE]
> Une case vide signifie qu'un calcul peut s'interrompre. Seules les cases contenant plusieurs destinations et la présence de plusieurs états initiaux font échouer le test de déterminisme.

### Q1.3
> [!INDICATION]
> Essayer le mot $bb$ sur chacun des trois automates en écrivant des suites d'états.

> [!INDICATION]
> Dans un mot quelconque, choisir l'endroit du passage de 1 à 2. Vérifier quelles boucles permettent de lire tout le préfixe et tout le suffixe.

#### Solution

Tout calcul acceptant passe exactement une fois de 1 à 2, sur un $b$. Une fois sa position choisie, toutes les autres transitions sont imposées.

Pour $\mathcal A_1$, chaque occurrence convient. Ainsi $d_{\mathcal A_1}(w)=|w|_b$. Les mots ambigus sont ceux qui contiennent au moins deux $b$. En posant $\Sigma=\{a,b\}$, on obtient

$$
\boxed{\operatorname{Amb}(\mathcal A_1)=\Sigma^*b\Sigma^*b\Sigma^*}.
$$

**$\mathcal A_1$ est ambigu**, par exemple sur $bb$.

Pour $\mathcal A_2$, aucun $b$ ne peut être lu après le passage. Il faut et il suffit de choisir le dernier $b$. Pour $\mathcal A_3$, on ne peut lire aucun $b$ avant le passage, qui se fait donc au premier $b$. Chacun a exactement un calcul acceptant sur les mots contenant un $b$ et aucun sur les autres. **Ces deux automates sont non ambigus.**

$$
\operatorname{Amb}(\mathcal A_2)=\varnothing.
$$

$$
\operatorname{Amb}(\mathcal A_3)=\varnothing.
$$

**Vérification sur $bb$.** Voici les suites complètes qui se terminent en 2.

| Automate | Calculs acceptants sur $bb$ |
|---|---|
| $\mathcal A_1$ | $1,1,2$ et $1,2,2$ |
| $\mathcal A_2$ | $1,1,2$ |
| $\mathcal A_3$ | $1,2,2$ |

Dans le deuxième automate, le choix de passer tout de suite en 2 est permis, mais il bloque la lecture du deuxième $b$.

> [!METHODE]
> Pour calculer un degré d'ambiguïté, chercher une correspondance entre les calculs acceptants et des choix faciles à dénombrer dans le mot. Il faut vérifier qu'un choix détermine le calcul entier et que deux choix distincts donnent deux calculs distincts.

### Q1.4
> [!INDICATION]
> Se placer en $q_n$ et regarder l'étiquette de la première flèche à emprunter dans le miroir. Vérifier aussi le statut des deux extrémités.

#### Solution

Si $w=a_0\cdots a_{n-1}$, prenons **le mot miroir**

$$
\boxed{\widetilde w=a_{n-1}\cdots a_0}.
$$

L'état $q_n$ est initial dans $\widetilde{\mathcal A}$ car il est final dans $\mathcal A$. Chaque transition $(q_i,a_i,q_{i+1})$ donne la transition $(q_{i+1},a_i,q_i)$ du miroir. En les parcourant par indices décroissants, on lit $\widetilde w$ et l'on termine en $q_0$, final dans le miroir. Pour le mot vide, l'unique état du calcul appartient à $I\cap F$ et convient encore.

Dans $\mathcal A_1$, le chemin $1,1,2$ lit $ab$. Dans le miroir, le chemin $2,1,1$ lit $ba$. Chaque flèche conserve son étiquette, et l'ordre de lecture des flèches s'inverse.

### Q1.5
> [!INDICATION]
> Appliquer la transformation de Q1.4 à deux calculs distincts. Chercher ensuite l'application réciproque.

#### Solution

Le renversement de Q1.4 s'applique aussi au miroir et deux renversements restituent le calcul de départ. C'est une bijection entre calculs acceptants, d'où

$$
d_{\widetilde{\mathcal A}}(\widetilde w)=d_{\mathcal A}(w).
$$

Comme le renversement permute les mots, **$\mathcal A$ est ambigu si et seulement si $\widetilde{\mathcal A}$ l'est**.

> [!PIEGE]
> Deux calculs peuvent avoir les mêmes extrémités. Ce qui permet de les distinguer après renversement est la suite complète des états. Un désaccord à l'indice $j$ devient un désaccord à l'indice $n-j$.

### Q1.6
> [!INDICATION]
> Si deux calculs diffèrent, à quel premier indice le déterminisme serait-il mis en défaut ?

#### Solution

Deux calculs d'un automate déterministe sur le même mot partent nécessairement du même état. S'ils coïncident après un préfixe, ils utilisent le même successeur pour la lettre suivante, puisqu'il y en a au plus un. Par récurrence, il existe au plus un calcul, donc au plus un calcul acceptant. **L'automate est non ambigu.**

Par exemple, un automate à un seul état initial, sans transition, est déterministe. Sur l'alphabet $\{a\}$, il n'a aucun calcul sur $a$. La complétude interviendra en Q3.4 pour garantir l'existence d'un calcul sur tout mot.

### Q1.7
> [!INDICATION]
> Dans quel automate l'hypothèse permet-elle d'appliquer directement Q1.6 ?

#### Solution

Le miroir d'un automate co-déterministe est déterministe, donc non ambigu par Q1.6. D'après Q1.5, **l'automate de départ est non ambigu**.

On retrouve ainsi le cas de $\mathcal A_2$. Dans son miroir, l'unique état initial est 2. À l'état 2, seule la boucle lit $a$ et seule la transition vers 1 lit $b$. L'état 1 n'a que ses boucles. Le miroir est bien déterministe.

### Q1.8
> [!INDICATION]
> Pour (i), exploiter les conditions qui portent sur le nombre d'états initiaux et finaux. Faire en sorte que les branches n'acceptent aucun mot en commun.

> [!INDICATION]
> Pour (ii), chercher deux branches qui acceptent les mêmes mots. Pour (iii), revenir aux degrés calculés en Q1.3.

#### Solution

On travaille sur $\Sigma=\{a,b\}$.

**(i)** Prenons quatre états distincts $p,q,r,s$, avec $p,q$ initiaux et $r,s$ finaux. Les seules transitions sont $p\xrightarrow{a}r$ et $q\xrightarrow{b}s$. Les seuls mots acceptés sont $a$ et $b$, chacun par un unique calcul. Les deux états initiaux excluent le déterminisme et les deux états finaux excluent le déterminisme du miroir.

**(ii)** Prenons deux états, tous deux initiaux et finaux, chacun muni d'une boucle sur chaque lettre. Chaque mot, y compris $\varepsilon$, a exactement deux calculs acceptants, un par état de départ. Le langage et l'ensemble des mots ambigus valent tous deux **$\Sigma^*$**, qui est infini.

**(iii)** L'automate **$\mathcal A_1$** convient d'après Q1.3. Les mots $b^m$ pour $m\ge 2$ sont ambigus et le mot $b$ est accepté sans ambiguïté.

> [!METHODE]
> Pour prouver que deux langages sont différents, un seul mot témoin suffit. Pour prouver qu'un langage est infini, produire des mots de longueurs arbitrairement grandes. Dans (iii), ces deux obligations demandent des arguments distincts.

## Partie 2 — Test d’ambiguïté

On suppose $L(\mathcal A)\ne\varnothing$. L'automate $\widehat{\mathcal A}$ lit un même mot dans deux copies de $\mathcal A$ et conserve un bit de divergence.

**Rappel de cours.** Un produit synchrone associe deux transitions qui lisent la même lettre. Un calcul du produit fournit alors deux calculs sur le même mot. Ici, la troisième composante enregistre une information sur le passé des deux calculs. Les ensembles de départ et d'arrivée permettent de traiter aussi le cas d'une lecture sans transition.

## 2.1 — Une construction utile

### Q2.1
> [!INDICATION]
> Partir du triplet initial et calculer d'abord ses successeurs par $a$, puis par $b$.

> [!INDICATION]
> Quand les deux copies se trouvent en 2, se demander par quels chemins elles ont pu y arriver. Le bit est-il toujours le même ?

#### Solution

La partie accessible de $\widehat{\mathcal A}_1$ est donnée par la table suivante. L'état **$X$ est seul initial** et **$Z$ seul final**.

| Nom | Triplet | Sur $a$ | Sur $b$ |
|---|---|---|---|
| $X$ | $(1,1,0)$ | $\{X\}$ | $\{X,Y,P,R\}$ |
| $Y$ | $(2,2,0)$ | $\{Y\}$ | $\{Y\}$ |
| $P$ | $(1,2,1)$ | $\{P\}$ | $\{P,Z\}$ |
| $R$ | $(2,1,1)$ | $\{R\}$ | $\{R,Z\}$ |
| $Z$ | $(2,2,1)$ | $\{Z\}$ | $\{Z\}$ |

La table est stable par transition. Depuis $X$, on atteint $Y,P,R$ en lisant $b$. Un second $b$ depuis $P$ permet d'atteindre $Z$. Avec $\Sigma=\{a,b\}$, le langage est

$$
\boxed{L(\widehat{\mathcal A}_1)=\Sigma^*b\Sigma^*b\Sigma^*}.
$$

**Lecture de la table.** Depuis $X$ sur $b$, chaque copie choisit librement entre 1 et 2. Si les copies font le même choix, on obtient $X$ ou $Y$. Si elles se séparent, on obtient $P$ ou $R$. Depuis $P$, seule la première copie peut encore changer d'état. Si elle rejoint la seconde, on atteint $Z$. Le même raisonnement en échangeant les copies donne la ligne de $R$.

> [!PIEGE]
> Les deux états $Y$ et $Z$ ont les mêmes composantes dans les copies de départ. Les confondre ferait perdre l'information qui distingue un calcul répété deux fois de deux calculs différents.

### Q2.2
> [!INDICATION]
> Pour (i) et (iii), projeter successivement les conditions initiales, les transitions et la condition finale.

> [!INDICATION]
> Pour (ii), formuler l'information portée par le bit après chaque préfixe. Pour (iv), repartir d'un seul mot dont on sait qu'il possède un calcul acceptant.

#### Solution

**(i)** La définition de $\widehat I$ impose que $q_0$ et $q'_0$ soient initiaux. Chacune des trois règles définissant $\widehat T$ associe deux transitions de $T$ de même étiquette. Ainsi **$\mu$ et $\mu'$ sont des calculs sur $w$**.

**(ii)** Montrons par récurrence que $b_j$ vaut zéro exactement lorsque les deux suites d'états coïncident jusqu'à l'indice $j$ inclus. Au rang zéro, c'est la définition de $\widehat I$. Depuis un bit nul, $T_1$ maintient le bit à zéro lorsque les successeurs coïncident et $T_2$ le porte à un lorsqu'ils diffèrent. Depuis un bit égal à un, seul $T_3$ s'applique et la différence passée demeure dans les deux suites. Au rang final, **$b_n$ est nul si et seulement si $\mu$ et $\mu'$ sont identiques**.

**(iii)** Si $\rho$ accepte, son dernier triplet appartient à $F\times F\times\{1\}$. Les deux projections terminent donc dans $F$ et **acceptent toutes deux**.

**(iv)** Choisissons un mot accepté, ce qui est possible par hypothèse, et l'un de ses calculs acceptants $p_0\ldots p_m$. Le calcul de triplets $(p_j,p_j,0)$ commence dans $\widehat I$ et n'emprunte que des transitions de $T_1$. Ses deux projections acceptent, mais le bit final nul **empêche l'acceptation dans le produit**. Pour un mot fixé, un tel exemple existe précisément si ce mot est accepté par $\mathcal A$.

**Exemple de divergence puis de rencontre.** Les deux calculs de $\mathcal A_1$ sur $bb$ qui acceptent peuvent être lus ensemble.

| Préfixe lu | Premier calcul | Second calcul | État du produit |
|---|---|---|---|
| $\varepsilon$ | $1$ | $1$ | $(1,1,0)$ |
| $b$ | $1,1$ | $1,2$ | $(1,2,1)$ |
| $bb$ | $1,1,2$ | $1,2,2$ | $(2,2,1)$ |

Le désaccord du milieu suffit. En revanche, associer le premier calcul à lui-même ferait terminer le produit en $(2,2,0)$.

### Q2.3
> [!INDICATION]
> Une inclusion s'obtient en projetant un calcul. Pour l'autre, il faut construire un calcul du produit à partir de deux calculs donnés.

> [!INDICATION]
> Traiter séparément la possibilité que les états de départ diffèrent.

#### Solution

Si le produit accepte un mot, ses deux projections sont acceptantes et distinctes par Q2.2, car le bit final vaut un. Le mot est ambigu.

Réciproquement, soient deux calculs acceptants distincts sur un mot. Associons à chaque paire d'états de même indice le bit nul tant que les deux préfixes de calcul sont identiques, puis le bit un dès la première différence. Le triplet initial est dans $\widehat I$, même si les états initiaux diffèrent. Chaque pas relève de $T_1$ avant la séparation, de $T_2$ au premier désaccord s'il se produit pendant une transition, puis de $T_3$. Les deux états finaux sont dans $F$ et le bit vaut un. Ce calcul accepte, donc

$$
\boxed{L(\widehat{\mathcal A})=\operatorname{Amb}(\mathcal A)}.
$$

> [!METHODE]
> Une preuve d'égalité de langages par produit demande deux opérations. D'abord extraire des calculs du produit les témoins recherchés. Ensuite expliquer comment synchroniser des témoins donnés pour obtenir un calcul valide du produit. Le fait que chaque transition lise exactement une lettre permet cette synchronisation.

## 2.2 — L’algorithme

On note $n,m,i,f$ les cardinaux respectifs de $Q,T,I,F$, et $N=n+m+i+f$.

**Rappel de cours.** Si chaque sommet possède sa liste d'arcs sortants, un parcours qui marque à la découverte traite chaque sommet atteint une seule fois. En ajoutant l'initialisation des marques, le coût est linéaire en la somme des nombres de sommets et d'arcs. Il faut aussi tenir compte du temps passé à construire le graphe.

### Q2.4
> [!INDICATION]
> Pour les états initiaux, séparer les couples égaux des couples distincts, puis les réunir. Pour les arcs, identifier les deux transitions qui ont permis chaque création.

#### Solution

Chaque couple ordonné d'états initiaux détermine un seul bit de départ. Chaque couple ordonné d'états finaux convient avec le bit un. On obtient

$$
|\widehat Q|=2n^2.
$$

$$
|\widehat I|=i^2.
$$

$$
|\widehat F|=f^2.
$$

Les transitions de $T_1\cup T_2$ correspondent aux couples ordonnés de transitions ayant même source et même lettre, y compris deux fois la même transition. Celles de $T_3$ correspondent aux couples de même lettre, sans contrainte de source. Chaque groupe en contient au plus $m^2$, donc

$$
\boxed{|\widehat T|\le 2m^2}.
$$

**Détail du comptage.** Le cas où les deux transitions sont les mêmes mérite attention. À partir de $(p,x,r)$ pris deux fois, on crée à la fois une transition de $T_1$ et une transition de $T_3$, car les bits de départ diffèrent.

Pour préciser le compte, notons $m_x$ le nombre de transitions étiquetées par $x$. Parmi elles, $m_{p,x}$ désigne le nombre de celles issues de $p$. Les couples ordonnés donnent exactement

$$
|\widehat T|=\sum_{p,x}m_{p,x}^2+\sum_x m_x^2.
$$

Chacune de ces sommes de carrés est au plus le carré de la somme des effectifs concernés, soit $m^2$.

### Q2.5
> [!INDICATION]
> Choisir une représentation qui permette de parcourir tous les arcs existants sans parcourir toutes les lettres de l'alphabet.

> [!INDICATION]
> Numéroter les triplets pour accéder directement à leur liste. Organiser les boucles à partir du dénombrement de Q2.4.

#### Solution

**(i)** On représente les deux automates par des **listes d'adjacence**. Chaque état, numéroté à partir de zéro, possède une liste de couples (lettre, destination). On indexe le triplet $(p,q,b)$ par $2(np+q)+b$. Les ensembles initiaux et finaux sont marqués dans deux tableaux de booléens.

On rassemble les transitions d'entrée dans une liste $E$ de triplets en parcourant les listes d'adjacence. Lors du même parcours des états, on extrait des tableaux de marquage les listes $I$ et $F$. L'opération « ajouter » insère en tête de liste en temps constant.

```text
Créer 2n² listes vides et les deux tableaux initialisés à faux
Pour chaque (p,q) de I × I
    Si p = q alors marquer (p,q,0) initial
    Sinon marquer (p,q,1) initial
Pour chaque (p,q) de F × F
    Marquer (p,q,1) final
Pour chaque (p,x,r) de E
    Pour chaque (q,y,s) de E
        Si x = y
            Ajouter (p,q,1) → (r,s,1) avec la lettre x
            Si p = q
                Si r = s
                    Ajouter (p,p,0) → (r,r,0) avec la lettre x
                Sinon
                    Ajouter (p,p,0) → (r,s,1) avec la lettre x
Renvoyer les listes et les deux tableaux du produit
```

La première insertion réalise $T_3$. Les deux cas suivants réalisent respectivement $T_1$ et $T_2$. Une transition émise détermine son couple de transitions d'origine et son bit de départ, donc il n'y a pas de doublon.

**(ii)** On suppose les comparaisons de lettres et d'états de coût constant. La mise à plat coûte $O(n+m)$, l'initialisation et les marquages $O(n^2+i^2+f^2)$. Les deux boucles sur $E$ examinent $m^2$ couples, chacun en temps constant. Le temps total est **$O(N^2)$**.

> [!METHODE]
> Distinguer le nombre de transitions produites du nombre de couples examinés. Deux transitions d'étiquettes différentes ne produisent rien, mais la comparaison coûte tout de même une opération. Le nombre d'itérations de la boucle interne est connu avant même de regarder les étiquettes.

> [!PIEGE]
> Allouer une matrice d'adjacence pleine du produit obligerait à prévoir une case pour chacun des couples de triplets. Même sans compter les étiquettes, cela ferait $4n^4$ cases. Avec des listes, on ne paie l'espace d'un arc que lorsqu'on le crée.

### Q2.6
> [!INDICATION]
> Traduire l'existence d'un mot accepté en une propriété du graphe sous-jacent. Quels sommets faut-il tester avant même de suivre un arc ?

#### Solution

On construit $\widehat{\mathcal A}$ puis on effectue un parcours en largeur en plaçant initialement tous les états de $\widehat I$ dans la file. On marque chaque état dès son insertion. À chaque retrait, on répond oui si l'état est final, sinon on insère ses successeurs non marqués. Si la file se vide, on répond non.

Tout état inséré est accessible. Réciproquement, en l'absence d'arrêt anticipé, une récurrence sur la longueur d'un chemin montre que son extrémité est visitée si son origine est initiale. Le produit accepte un mot si et seulement s'il existe un chemin, éventuellement de longueur nulle, d'un état initial à un état final. Par Q2.3, **le test répond oui exactement lorsque $\mathcal A$ est ambigu**.

Chaque état est retiré au plus une fois et chaque arc est examiné au plus une fois. Le parcours coûte $O(|\widehat Q|+|\widehat T|)$, soit, construction comprise, **$O(N^2)$**.

**Pourquoi oublier les étiquettes maintenant ?** Lors de la construction, comparer les lettres garantissait que les deux copies lisaient le même mot. Une fois le produit construit, tout chemin issu d'un état initial définit déjà un tel mot par ses étiquettes. Seule son existence compte.

Si deux états distincts sont à la fois initiaux et finaux dans $\mathcal A$, leur couple muni du bit un est déjà initial et final dans le produit. Le parcours détecte ainsi l'ambiguïté de $\varepsilon$.

## 2.3 — Généralisation

On fixe un entier $k\ge 1$.

Le paramètre $k$ change de rôle entre les questions. En Q2.7, il fixe la longueur du mot. En Q2.8 et Q2.9, les mots ont une longueur quelconque et $k$ porte sur le nombre de calculs acceptants.

### Q2.7
> [!INDICATION]
> Écrire tous les emplacements à remplir pour décrire un calcul sur $k$ lettres. Comment supprimer toute contrainte sur leurs valeurs ?

#### Solution

**(i)** Un calcul sur un mot de longueur $k$ est entièrement décrit par les $k+1$ états qu'il visite, état de départ compris. Ainsi

$$
\boxed{d_{\mathcal A}(w)\le |Q|^{k+1}}.
$$

**(ii)** Prenons un ensemble non vide $Q$ d'états tous initiaux et finaux, l'alphabet $\{a\}$ et toutes les transitions de $Q\times\{a\}\times Q$. Sur **$w=a^k$**, chaque suite de $k+1$ états est un calcul acceptant. La borne est atteinte.

> [!PIEGE]
> Le mot est fixé, donc les lettres ne sont plus des choix. En revanche, l'état initial peut varier. Pour $k=1$, même une seule lettre peut donner lieu à un choix indépendant du départ et de l'arrivée.

### Q2.8
> [!INDICATION]
> Après lecture d'un préfixe, quelle information numérique par état suffirait pour calculer les effectifs au pas suivant ?

> [!INDICATION]
> Un automate fini ne peut stocker des entiers arbitraires. Examiner deux effectifs qui ont déjà atteint le seuil. Aura-t-on besoin de les distinguer plus tard ?

#### Solution

Notons $c_u(q)$ le nombre de calculs sur le mot $u$ qui terminent en $q$. On construit un automate déterministe complet dont les états sont les vecteurs de $\{0,\ldots,k\}^Q$. Son état initial est l'indicatrice de $I$. Notons $P_x(q)$ l'ensemble des états qui mènent à $q$ sur la lettre $x$. Depuis un vecteur $z$, cette lettre conduit au vecteur $z'$ donné par

$$
z'(q)=\min\left(k,\sum_{p\in P_x(q)}z(p)\right).
$$

Après lecture de $u$, le vecteur vérifie

$$
z_u(q)=\min(k,c_u(q)).
$$

En effet, c'est vrai pour $\varepsilon$. Tout calcul sur $ux$ finissant en $q$ s'obtient de façon unique en prolongeant un calcul sur $u$ par sa dernière transition. Les effectifs s'additionnent. Tronquer chaque terme à $k$ avant de tronquer la somme ne change rien, car si un terme atteint $k$, la somme l'atteint aussi. Cela établit l'invariant par récurrence.

On déclare finaux les vecteurs vérifiant

$$
\sum_{q\in F}z(q)\ge k.
$$

Par le même argument de troncature, ce test équivaut à avoir au moins $k$ calculs acceptants. L'automate a au plus $(k+1)^{|Q|}$ états. **$\operatorname{Amb}_{\ge k}(\mathcal A)$ est donc régulier.**

**Exemple de mise à jour.** Sur $\mathcal A_1$, le premier compteur reste égal à 1. Chaque $b$ ajoute cette unité au second compteur jusqu'au plafond, et un $a$ conserve les deux valeurs. Pour un plafond de 2, les vecteurs associés aux préfixes de $bbb$ sont les suivants.

| Préfixe | Compteur en 1 | Compteur en 2 |
|---|---|---|
| $\varepsilon$ | 1 | 0 |
| $b$ | 1 | 1 |
| $bb$ | 1 | 2 |
| $bbb$ | 1 | 2 |

Le dernier vecteur représente trois calculs acceptants avec un compteur limité à deux. La réponse au test « au moins deux » est conservée.

**Autre construction à partir de Q2.3.** On peut synchroniser $k$ copies de $\mathcal A$ et conserver un bit pour chacune des $\binom{k}{2}$ paires de copies. On choisit leurs départs dans $I$ et on initialise chaque bit en comparant les deux états correspondants. À chaque lettre, chaque copie suit une transition de cette lettre. Un bit passe à un dès que ses deux états diffèrent et le reste définitivement. On exige à la fin que toutes les copies soient dans $F$ et tous les bits à un. Les projections sont alors deux à deux distinctes. Réciproquement, $k$ calculs acceptants distincts déterminent un tel parcours. Pour $k=1$, il n'y a aucun bit à tester.

### Q2.9
> [!INDICATION]
> Comparer le comportement des compteurs plafonnés à $k$ sur deux mots ayant respectivement $k$ et $k+1$ calculs acceptants, tous terminés dans le même état.

#### Solution

On reprend l'automate à compteurs de Q2.8 avec le plafond $k+1$ et l'on accepte exactement les vecteurs tels que

$$
\sum_{q\in F}z(q)=k.
$$

Si la somme des effectifs exacts vaut au plus $k$, aucun terme n'est modifié. Une somme supérieure reste au moins égale à $k+1$ après troncature des termes. Cet automate fini reconnaît donc exactement **$\operatorname{Amb}_k(\mathcal A)$, qui est régulier**.

**Rappel de cours.** Les langages réguliers sont stables par différence. Pour deux automates déterministes complets, on fait avancer les deux composantes et on accepte quand la première accepte et que la seconde refuse. Notons $H_j$ le langage des mots ayant au moins $j$ calculs acceptants. Q2.8 fournit les deux automates qui permettent d'exploiter l'identité

$$
\operatorname{Amb}_k(\mathcal A)=H_k\setminus H_{k+1}.
$$

Cette seconde preuve fait apparaître le même seuil supplémentaire.

## Partie 3 — Concision des automates non ambigus

On prend $\Sigma=\{a,b\}$ et $n\ge 1$. Le langage $L_n$ contient les mots dont la $n$-ième lettre à partir de la fin est un $b$.

**Rappel de cours.** Après lecture d'un préfixe dans un automate déterministe complet, l'état atteint suffit pour lire toute continuation. Si deux préfixes conduisent au même état, alors, pour chaque suffixe commun, les deux mots prolongés sont tous deux acceptés ou tous deux rejetés. On utilisera cette propriété pour prouver que la construction déterministe de Q3.3 utilise le moins d'états possible.

### Q3.1
> [!INDICATION]
> Pour le premier automate, quel choix unique pourrait faire un calcul qui connaîtrait déjà la longueur du mot ?

> [!INDICATION]
> Pour le second, chercher quelle information sur le préfixe doit rester disponible si la lecture s'arrête immédiatement.

#### Solution

**Automate non ambigu à quatre états.** L'état initial est 0 et le seul état final est 3.

| État | Sur $a$ | Sur $b$ |
|---|---|---|
| $0$ | $\{0\}$ | $\{0,1\}$ |
| $1$ | $\{2\}$ | $\{2\}$ |
| $2$ | $\{3\}$ | $\{3\}$ |
| $3$ | $\varnothing$ | $\varnothing$ |

Le passage de 0 à 1 exige un $b$ et doit laisser exactement deux lettres à lire. Sa position est donc unique lorsqu'un calcul accepte. Réciproquement, tout mot de $L_3$ permet ce choix.

**Automate déterministe complet à huit états.** Les états sont les mots de $\Sigma^3$. L'état initial est $aaa$ et les états finaux sont $baa,bab,bba,bbb$. Pour tout état $xyz$ et toute lettre $t$, l'unique transition est

$$
xyz\xrightarrow{t}yzt.
$$

Après lecture de $w$, l'état contient les trois dernières lettres de $aaaw$, puisque chaque pas décale les lettres d'un rang. La première vaut $b$ exactement pour les mots de $L_3$.

**Comparer les calculs sur $baba$.** Le premier automate peut quitter 0 sur le premier $b$, auquel cas il atteint 3 trop tôt et ne peut plus lire le dernier $a$. S'il quitte 0 sur le deuxième $b$, il n'atteint que 2. Le mot est refusé. L'automate déterministe termine en $aba$, dont la première lettre est $a$.

Sur $abba$, en revanche, la transition de 0 à 1 au premier $b$ laisse juste deux lettres à lire. Le second automate termine en $bba$ et accepte lui aussi.

### Q3.2
> [!INDICATION]
> Généraliser la chaîne de Q3.1. Distinguer la lettre qui fait quitter l'état initial des lettres encore à lire ensuite.

#### Solution

Prenons les **$n+1$ états** $0,\ldots,n$, avec 0 seul initial et $n$ seul final. L'état 0 boucle sur les deux lettres et possède en outre une transition vers 1 sur $b$. Depuis tout état $j$ compris entre 1 et $n-1$, chaque lettre mène à $j+1$. L'état $n$ n'a aucune sortie.

Un calcul accepte exactement lorsqu'il quitte 0 sur un $b$ suivi de $n-1$ lettres. Un tel départ est possible exactement sur $L_n$, à une position imposée, et le reste du calcul est forcé. **L'automate est non ambigu**, y compris pour $n=1$, où le départ doit avoir lieu sur la dernière lettre.

> [!PIEGE]
> Si le dernier état bouclait sur les deux lettres, un $b$ trop ancien pourrait conduire à l'acceptation. Le blocage après le dernier état permet d'imposer une distance exacte à la fin. L'énoncé ne demande pas la complétude ici.

### Q3.3
> [!INDICATION]
> Faire évoluer une fenêtre de longueur fixe à chaque nouvelle lettre. Que faut-il placer dans cette fenêtre avant la première lecture pour refuser tous les mots trop courts ?

#### Solution

Prenons pour états les **$2^n$ mots** de $\Sigma^n$. L'état initial est $a^n$ et l'ensemble final est $b\Sigma^{n-1}$. Pour toute lettre $x$, la transition unique est

$$
x_1\cdots x_n\xrightarrow{x}x_2\cdots x_nx.
$$

L'automate est déterministe et complet. Par récurrence sur la longueur de $w$, l'état atteint est le suffixe de longueur $n$ de $a^nw$. C'est vrai initialement, et chaque pas retire la première lettre de ce suffixe pour ajouter la nouvelle à droite. Si $w$ est trop court, le suffixe commence par un $a$ de remplissage. Sinon, il commence par la lettre testée. **Le langage reconnu est $L_n$.**

**Exemple pour $n=3$.** L'invariant du suffixe se vérifie sans énumérer les seize transitions.

| Préfixe | État courant | Accepté si l'on s'arrête ici |
|---|---|---|
| $\varepsilon$ | $aaa$ | Non |
| $a$ | $aaa$ | Non |
| $ab$ | $aab$ | Non |
| $abb$ | $abb$ | Non |
| $abba$ | $bba$ | Oui |

La lettre ajoutée à droite peut rester pertinente pendant plusieurs étapes avant de devenir celle qui décide de l'acceptation.

### Q3.4
> [!INDICATION]
> Reprendre la récurrence de Q1.6 et repérer à chaque étape l'hypothèse qui assure l'existence.

#### Solution

La complétude assure au moins un état initial et le déterminisme au plus un. Il y a donc un unique calcul sur $\varepsilon$. Si le calcul sur $u$ est unique, tout calcul sur $ux$ doit le prolonger, et les deux hypothèses assurent exactement un successeur sur la lettre $x$. Par récurrence, **chaque mot a un unique calcul**, qui accepte si et seulement si son dernier état est final.

> [!METHODE]
> Dans une preuve d'existence et d'unicité, isoler « au moins un » et « au plus un ». Les hypothèses doivent ici régler deux choix successifs, celui du point de départ puis celui du successeur à chaque lettre.

### Q3.5
> [!INDICATION]
> Deux lectures arrivées au même état peuvent-elles donner des verdicts différents après un prolongement commun ?

> [!INDICATION]
> Entourer une lettre qui diffère entre les deux mots. Compter les lettres déjà à sa droite et celles qui manquent pour qu'elle décide du verdict.

#### Solution

Soit $\mathcal B$ un automate déterministe complet reconnaissant $L_n$. Pour tout mot $u$, on note $q_u$ l'état atteint après sa lecture. Prenons deux mots $w$ et $w'$ de longueur $n$.

Pour $w=w'$, l'unicité établie en Q3.4 donne $q_w=q_{w'}$.

Supposons les mots distincts. Choisissons une position $r$ où ils diffèrent, en numérotant depuis 1 à gauche. Ajoutons à chacun le suffixe **$a^{r-1}$**. Le nombre de lettres qui suivent la position $r$ vaut alors

$$
(n-r)+(r-1)=n-1.
$$

L'un des deux mots prolongés appartient donc à $L_n$ et l'autre non, puisque les lettres distinctes sont $a$ et $b$. Si $q_w=q_{w'}$, la lecture du suffixe commun conduirait au même état, donc au même verdict, ce qui est impossible. Ainsi **les états atteints coïncident exactement lorsque les mots coïncident**.

**Exemple.** Pour $n=4$, les mots $abaa$ et $aaaa$ diffèrent au rang 2. On ajoute un $a$ à chacun. Dans $abaaa$, la quatrième lettre en partant de la fin est $b$. Dans $aaaaa$, c'est un $a$. Seul le premier mot est accepté.

Aux extrêmes, un désaccord sur la première lettre se voit déjà sans prolongement. Un désaccord sur la dernière demande d'ajouter $n-1$ lettres.

> [!PIEGE]
> La preuve porte sur un automate déterministe complet quelconque. Il serait injustifié de supposer que ses états sont des fenêtres comme en Q3.3. Seule compte la possibilité de poursuivre la lecture de façon unique.

### Q3.6
> [!INDICATION]
> Quel est le cardinal du domaine de l'application étudiée en Q3.5 ? Le comparer à celui de son image.

#### Solution

D'après Q3.5, l'application $w\mapsto q_w$ est injective sur les $2^n$ mots de $\Sigma^n$. Tout automate déterministe complet reconnaissant $L_n$ possède donc **au moins $2^n$ états**. Ce minimum est atteint en Q3.3.

> [!METHODE]
> Pour établir un minimum, contrôler le sens des bornes. Construire un automate donne une borne supérieure sur le minimum. Exhiber des préfixes deux à deux distinguables par un suffixe impose une borne inférieure à tout automate déterministe complet du langage.

## Partie 4 — Concision des automates ambigus

Sur un alphabet $\Sigma_n$ de cardinal $n$, le langage $K_n$ est formé des mots dans lesquels au moins une lettre apparaît deux fois ou plus.

La difficulté change à partir de Q4.4. On doit obtenir une borne pour des automates qui peuvent avoir plusieurs calculs sur un même préfixe. L'unicité d'un calcul acceptant porte sur le mot entier. On étudie donc les coupures de mots acceptés en fixant à la fois ce qui précède et ce qui suit la coupure.

**Rappel de cours.** Le rang d'une matrice est la dimension de l'espace engendré par ses colonnes. Si chaque colonne s'écrit à l'aide d'une même famille de vecteurs, le nombre de vecteurs non nuls de cette famille majore le rang. Ce sera le lien entre le nombre d'états et l'algèbre linéaire.

### Q4.1
> [!INDICATION]
> Pour (i), un calcul qui cherche à prouver une répétition doit mémoriser quelle information entre les deux occurrences ?

> [!INDICATION]
> Pour (ii), imaginer que l'on reçoit les lettres une à une, sans savoir quelle sera la première lettre répétée.

#### Solution

**(i) Cinq états.** Sur $\{a,b,c\}$, prenons $p$ seul initial et $f$ seul final. Les trois autres états sont $r_a,r_b,r_c$. Chaque état boucle sur les trois lettres. Pour chaque lettre $x$, on ajoute une transition $p\xrightarrow{x}r_x$ et une transition $r_x\xrightarrow{x}f$.

Un calcul acceptant distingue ainsi deux occurrences de la même lettre. Inversement, deux telles occurrences permettent de prendre les deux transitions, toutes les autres lettres étant lues sur des boucles. Le langage est **$K_3$**.

**(ii) Neuf états.** Les huit parties de $\{a,b,c\}$ sont complétées par un état $f$ seul final et absorbant. L'unique état initial est $\varnothing$. Depuis une partie $S$, une lettre $x$ encore absente conduit à $S\cup\{x\}$. Une lettre déjà présente conduit à $f$.

Jusqu'à la première répétition, l'état est l'ensemble des lettres lues. Dès cette répétition, l'état reste $f$. Cet automate déterministe reconnaît **$K_3$ sans ambiguïté**.

**Lecture de $abca$.** Dans le premier automate, un calcul acceptant emprunte la transition vers $r_a$ au premier $a$. Il lit les deux lettres suivantes sans changer d'état, puis rejoint $f$ au dernier $a$. Dans le second automate, on visite successivement l'ensemble vide, puis $\{a\}$, $\{a,b\}$ et $\{a,b,c\}$. C'est seulement à la quatrième lettre qu'on atteint $f$. Le dernier pas illustre la différence entre avoir déjà vu toutes les lettres et avoir déjà vu une répétition.

### Q4.2
> [!INDICATION]
> Dans la première construction de Q4.1, séparer les états dont le rôle dépend d'une lettre précise de ceux qui servent à toutes les lettres.

#### Solution

Conservons $p$ seul initial et $f$ seul final. Ajoutons un état $r_x$ pour chaque lettre $x$ de $\Sigma_n$. Tous les états bouclent sur toutes les lettres. Sur $x$, on peut aussi passer de $p$ à $r_x$. De cet état, la même lettre permet de rejoindre $f$.

Tout calcul acceptant utilise ces deux passages pour une même lettre, et toute paire d'occurrences d'une même lettre fournit un tel calcul. L'automate reconnaît donc **$K_n$ avec $n+2$ états**. Dès qu'une lettre $x$ existe, les différentes paires de positions dans $xxx$ le rendent ambigu. Pour $n=0$, aucun passage n'est possible et le langage est bien vide.

Avec la construction choisie, les répétitions peuvent être non consécutives. Plus précisément, pour chaque lettre $x$, on peut choisir n'importe quelle paire de ses occurrences, dans l'ordre de lecture. Les boucles imposent tout le reste du calcul. Si $|w|_x$ compte les occurrences de $x$, on obtient pour cet automate $\mathcal B$

$$
d_{\mathcal B}(w)=\sum_{x\in\Sigma_n}\binom{|w|_x}{2}.
$$

Une lettre présente moins de deux fois contribue pour zéro. Cette formule explique en particulier les trois calculs acceptants sur $xxx$.

### Q4.3
> [!INDICATION]
> Avant la première répétition, deux préfixes composés des mêmes lettres dans des ordres différents demandent-ils des comportements différents pour la suite ?

#### Solution

On prend $\mathcal P(\Sigma_n)$ et un état supplémentaire $f$. L'ensemble vide est seul initial et $f$ seul final. Depuis $S$, une lettre $x$ nouvelle conduit à $S\cup\{x\}$. Dans le cas contraire, elle conduit à $f$. Toute lettre laisse $f$ fixe.

Par récurrence sur le mot lu, l'état est l'ensemble de ses lettres si elles sont toutes distinctes, et $f$ si une répétition s'est produite. En effet, le mot vide conduit à l'ensemble vide et la règle détecte exactement la première relecture d'une lettre. L'automate déterministe reconnaît **$K_n$ sans ambiguïté avec $2^n+1$ états**. Pour $n=0$, seul l'état initial est accessible.

> [!PIEGE]
> L'état qui représente tout l'alphabet est encore non final. Par exemple, $abc$ contient toutes les lettres de $\Sigma_3$ et ne contient aucune répétition. Lire une lettre supplémentaire fera alors passer dans l'état absorbant.

### Q4.4
> [!INDICATION]
> Dessiner deux calculs acceptants l'un au-dessus de l'autre en alignant leurs passages en $q$. Échanger les portions situées à droite de la coupure.

> [!INDICATION]
> À quelle étape a-t-on besoin de savoir que le calcul acceptant d'un mot est unique ?

#### Solution

Dans toute la suite, on fixe $n\ge 2$ et un automate non ambigu $\mathcal A$ reconnaissant $K_n$. Pour un mot accepté $uv$, on note $q_{u,v}$ l'état atteint après $u$ dans son unique calcul acceptant.

Soit $q$ l'état commun aux coupures de $uv$ et $u'v'$. Le premier calcul part d'un état initial, atteint $q$ en lisant $u$, puis un état final en lisant $v$. Le second se décompose de même avec $u'$ et $v'$.

**(i)** Le début du premier chemin suivi de la fin du second est un chemin acceptant sur $uv'$. L'autre raccordement accepte $u'v$. **Les deux mots croisés appartiennent à $K_n$.**

**(ii)** Par non-ambiguïté, chacun de ces chemins est l'unique calcul acceptant du mot correspondant. Les deux nouvelles coupures passent donc par $q$, comme les deux premières. **Les quatre états de coupure coïncident.**

**Rôle des hypothèses.** Recoller deux chemins qui passent par le même état utilise seulement les règles de transition, donc le (i) resterait vrai avec des calculs acceptants choisis dans un automate ambigu. Le (ii) repose sur l'unicité pour identifier les coupures des mots croisés.

> [!PIEGE]
> À préfixe $u$ fixé, deux suffixes différents peuvent sélectionner des chemins différents lors de la lecture de $u$. L'écriture $q_{u,v}$ garde donc les deux mots en indice. La notation $q_u$ de la partie 3 supposait le déterminisme et la complétude.

### Q4.5
> [!INDICATION]
> Interpréter les mots croissants comme des ensembles de lettres. Quelle est la différence entre les deux moitiés de la suite ?

> [!INDICATION]
> Pour chacun des quatre blocs, décider si la dernière lettre de l'alphabet peut à elle seule garantir une intersection.

#### Solution

La suite $s^r$ énumère les parties des $r$ premières lettres, chacune écrite dans l'ordre croissant. En effet, $s^0$ représente la partie vide. À l'étape $r$, les parties sans $\alpha_r$ sont suivies des mêmes parties augmentées de $\alpha_r$. Chacune apparaît une seule fois.

Posons $m=2^{n-1}$ et notons $t=s^{n-1}$. Pour $0\le i<m$, on a $s_i=t_i$ et $s_{m+i}=t_i\cdot\alpha_n$.

Fixons $0\le i,j<m$. Dans les blocs supérieur gauche, supérieur droit et inférieur gauche, on compare $t_i$ et $t_j$ avec la dernière lettre $\alpha_n$ ajoutée à au plus un des deux mots. Cet ajout ne change pas leurs lettres communes. Le coefficient à la position $(i,j)$ de chacun de ces blocs vaut donc $M_{n-1}[i,j]$.

Dans le bloc inférieur droit, les deux mots contiennent $\alpha_n$, d'où $M_n[m+i,m+j]=1$. Notons $\mathbf 1_{n-1}$ la matrice carrée d'ordre $m$ dont tous les coefficients valent 1. On a alors

$$
\boxed{M_n=\begin{pmatrix}
M_{n-1} & M_{n-1}\\
M_{n-1} & \mathbf 1_{n-1}
\end{pmatrix}}.
$$

**Contrôle sur deux lettres.** Dans l'ordre $\varepsilon,a,b,ab$, le mot vide n'a de lettre commune avec aucun mot et $ab$ en a une avec chaque mot non vide. On retrouve

$$
M_2=\begin{pmatrix}
0&0&0&0\\
0&1&0&1\\
0&0&1&1\\
0&1&1&1
\end{pmatrix}.
$$

Le bloc inférieur droit concerne les deux mots qui contiennent $b$. Les trois autres blocs sont des copies de $M_1$.

### Q4.6
> [!INDICATION]
> Si deux positions portent la même lettre dans le mot concaténé, peuvent-elles se trouver toutes deux dans le facteur $s_i$ ? Et dans $s_j$ ?

#### Solution

Chacun des mots $s_i$ et $s_j$ est sans répétition. Une lettre se répète dans $s_is_j$ si et seulement si elle figure dans les deux mots. C'est précisément le critère définissant les coefficients de $M_n$. Avec l'indicatrice du langage, cela s'écrit

$$
\boxed{M_n[i,j]=\mathbf 1_{K_n}(s_is_j)}.
$$

La propriété tient au choix des mots tests. Avec des préfixes quelconques, $aa$ suivi de $b$ contiendrait déjà une répétition, alors que les deux facteurs ne partagent aucune lettre.

### Q4.7
> [!INDICATION]
> Fixer une colonne $j$. Retenir une seule fois chaque état qui apparaît à une coupure pour ce suffixe, puis examiner la somme suggérée à une ligne $i$.

> [!INDICATION]
> Un même état intervient à la ligne $i$ pour un suffixe inconnu et dans la colonne $j$ pour un préfixe inconnu. Utiliser Q4.4 pour croiser ces deux témoignages.

> [!INDICATION]
> Pour vérifier aussi l'appartenance des vecteurs à l'espace des colonnes, comparer la colonne de l'alphabet entier à celle du complémentaire d'une partie. Commencer par une partie à une lettre.

#### Solution

**Décomposition des colonnes.** Rappelons que $v_q[i]$ vaut 1 si un mot $s_is_\ell$ est accepté avec coupure en $q$, et 0 sinon. Fixons la colonne $u_j$ d'indice $j$. Soit $C_j$ l'ensemble des états de coupure $q_{s_h,s_j}$ obtenus en faisant varier la ligne parmi celles où $s_hs_j$ est accepté. Chaque état n'est retenu qu'une fois.

Fixons $i$. Supposons que $q$ appartienne à $C_j$ et que $v_q[i]=1$. La première condition fournit une ligne $h$ telle que la coupure pour $s_hs_j$ soit $q$. La seconde fournit une colonne $\ell$ telle que la coupure pour $s_is_\ell$ soit ce même état. D'après Q4.4, $s_is_j$ est accepté et sa coupure vaut $q$.

Inversement, si $s_is_j$ est accepté, sa coupure appartient à $C_j$ et son vecteur vaut 1 à la ligne $i$. Cette coupure est unique. Par Q4.6, le nombre d'états de $C_j$ dont le vecteur vaut 1 à la ligne $i$ est donc exactement $M_n[i,j]$. Ainsi

$$
\boxed{u_j=\sum_{q\in C_j}v_q}.
$$

**Appartenance des vecteurs à l'espace des colonnes.** La première coordonnée de tout $v_q$ est nulle car $s_0=\varepsilon$ et aucun $s_j$ n'a de répétition. Montrons que les colonnes engendrent tout l'hyperplan $H$ de première coordonnée nulle.

Indexons les lignes et colonnes par les parties de $\Sigma_n$ selon Q4.5. Notons $U_S$ la colonne de la partie $S$. Pour chaque ligne $T$, on note $e_T$ le vecteur de base correspondant. Pour chaque partie non vide $S$, notons $\mathcal P_+(S)$ l'ensemble de ses parties non vides. On a

$$
U_{\Sigma_n}-U_{\Sigma_n\setminus S}=\sum_{T\in\mathcal P_+(S)} e_T.
$$

En effet, la différence vaut 1 exactement sur les lignes non vides qui ne rencontrent pas le complémentaire de $S$. Pour un singleton $S$, on obtient $e_S$. Par récurrence sur le cardinal, en retranchant les vecteurs des parties propres non vides déjà obtenus, on obtient $e_S$ pour toute partie non vide. Ces vecteurs forment une base de $H$ et toutes les colonnes ont leur première coordonnée nulle.

Ainsi chaque $v_q$ appartient à l'espace des colonnes. Avec la décomposition précédente, cela prouve

$$
\boxed{\operatorname{Vect}(v_q\mid q\in Q)=\operatorname{Im} M_n}.
$$

**Comment lire la première égalité ?** Fixons un état $q$. Les lignes où $v_q$ vaut 1 et les colonnes dont l'ensemble $C_j$ contient $q$ forment un rectangle de cases. Le croisement de Q4.4 assure que chaque case du rectangle vaut 1 et porte la coupure $q$. Deux rectangles associés à des états différents n'ont aucune case en commun, car une case égale à 1 possède un unique calcul acceptant.

> [!PIEGE]
> On additionne des vecteurs sur $\mathbb R$. Si une même ligne était couverte deux fois dans une colonne, le coefficient obtenu vaudrait 2. Une simple preuve d'existence de la coupure ne suffirait donc pas.

**Comment isoler un vecteur de base ?** Reprenons $M_2$. La colonne de $ab$ moins celle de $b$ isole la ligne de $a$. L'opération symétrique isole la ligne de $b$. On termine par

$$
e_{\{a,b\}}=U_{\{a,b\}}-e_{\{a\}}-e_{\{b\}}.
$$

La récurrence sur les parties reproduit exactement ces soustractions. Elle établit que tous les $v_q$ appartiennent bien à l'espace qu'ils doivent engendrer.

### Q4.8
> [!INDICATION]
> Reprendre la description de l'espace des colonnes obtenue en Q4.7 et compter les vecteurs de sa base.

> [!INDICATION]
> Pour une preuve indépendante, soustraire la matrice de Q4.5 à la matrice remplie de 1. Étudier le noyau de la différence par blocs.

#### Solution

D'après Q4.7, l'espace des colonnes est exactement $H$. Dans $\mathbb R^{2^n}$, cet hyperplan a pour base les vecteurs de coordonnées indexés par les parties non vides. Par conséquent

$$
\boxed{\operatorname{rg} M_n=2^n-1}.
$$

**Autre preuve par blocs.** Posons $D_r=\mathbf 1_r-M_r$. Cette matrice indique que deux ensembles de lettres sont disjoints. D'après la définition, puis Q4.5 pour $r\ge 2$,

$$
D_1=\begin{pmatrix}1&1\\1&0\end{pmatrix}.
$$

$$
D_r=\begin{pmatrix}
D_{r-1}&D_{r-1}\\
D_{r-1}&0
\end{pmatrix}.
$$

La première matrice est inversible, de déterminant $-1$. Supposons $D_{r-1}$ inversible et considérons un vecteur du noyau de $D_r$ de blocs $x,y$. La ligne inférieure donne

$$
D_{r-1}x=0.
$$

Donc $x$ est nul. La première ligne se réduit alors à

$$
D_{r-1}y=0.
$$

Ainsi $y$ est nul également. Par récurrence, $D_n$ est inversible.

**Rappel de cours.** L'image d'une somme de deux applications linéaires est contenue dans la somme de leurs images. Son rang est donc au plus la somme de leurs rangs. Puisque $\mathbf 1_n$ est de rang un et $D_n$ de rang $2^n$, on en tire

$$
2^n\le 1+\operatorname{rg} M_n.
$$

La première ligne de $M_n$ est nulle, ce qui donne la majoration opposée. Cette preuve retrouve le rang à partir de la seule structure de la matrice.

### Q4.9
> [!INDICATION]
> Que devient l'espace engendré quand on supprime les vecteurs nuls ? Comparer le cardinal d'une famille génératrice à celui d'une base.

#### Solution

Retirer les vecteurs nuls de la famille de Q4.7 ne modifie pas l'espace engendré. Toute famille génératrice contient au moins autant de vecteurs que la dimension de cet espace. Il existe donc **au moins $2^n-1$ états $q$ pour lesquels $v_q$ est non nul**.

Il se pourrait que deux états donnent le même vecteur non nul. Cela ne gêne pas la minoration. Une famille comportant des redondances a toujours au moins autant d'éléments qu'une base de l'espace qu'elle engendre.

### Q4.10
> [!INDICATION]
> Couper le calcul en $q$. Quel mot serait reconnu si l'on pouvait commencer en ce point ? Et si l'on pouvait y terminer ?

#### Solution

Supposons $v_q$ non nul. Il existe alors un calcul acceptant sur $s_is_j$ passant par $q$ après $s_i$. Si $q$ était initial, la fin du calcul accepterait $s_j$. S'il était final, le début du calcul accepterait $s_i$. Ces deux mots sont sans répétition, donc tous deux hors de $K_n$. Ainsi **$q$ n'est ni initial ni final**.

> [!METHODE]
> Pour exploiter une coordonnée non nulle de $v_q$, revenir au calcul qui sert de témoin. La condition de Q4.6 donne à la fois un mot accepté et deux morceaux qui, pris séparément, doivent être refusés.

### Q4.11
> [!INDICATION]
> Quels états doit posséder un automate qui accepte au moins un mot ? Utiliser ensuite le statut du mot vide pour éviter un double comptage.

#### Solution

Le mot $\alpha_1\alpha_1$ appartient à $K_n$, donc il existe au moins un état initial et un état final. Ils sont distincts, car un état à la fois initial et final ferait accepter $\varepsilon$. Par Q4.10, ils s'ajoutent aux états dénombrés en Q4.9. On obtient

$$
\boxed{|Q|\ge 2^n+1}.
$$

La construction de Q4.3 atteint cette borne.

> [!PIEGE]
> Le rang donne une borne inférieure sur le nombre d'états qui interviennent aux coupures entre deux mots tests. Les deux unités supplémentaires doivent correspondre à des états distincts entre eux et absents du premier décompte. Le rejet de $\varepsilon$ assure la première propriété, Q4.10 la seconde.

## Bilan

**Trois questions pour choisir la bonne preuve.**

- **Combien y a-t-il de calculs acceptants sur ce mot ?** Repérer les décisions qui caractérisent un calcul complet. Dans $\mathcal A_1$, l'indice d'un seul $b$ suffit. Dans l'automate de Q4.2, il faut choisir une paire de positions portant la même lettre.
- **Existe-t-il un mot ayant plusieurs calculs acceptants ?** Synchroniser les lectures, conserver les différences passées et chercher un état final accessible. Le temps du test est quadratique en la taille de l'entrée. Si l'on vise un nombre fixé de calculs, les compteurs plafonnés de Q2.8 fournissent une autre représentation finie.
- **Combien d'états sont indispensables ?** Pour les automates déterministes complets, chercher des préfixes séparables par des continuations. Pour les automates non ambigus, exploiter l'unicité des coupures sur des mots acceptés et compter les dimensions.

| Langage | Construction de petite taille | Minimum démontré dans la classe plus contrainte |
|---|---|---|
| $L_n$ pour $n\ge 1$ | $n+1$ états sans ambiguïté | $2^n$ états en déterministe complet |
| $K_n$ pour $n\ge 2$ | $n+2$ états avec ambiguïté | $2^n+1$ états sans ambiguïté |

**Pour reprendre le sujet sans aide.** Refaire d'abord Q2.2 en formulant l'invariant après un préfixe, puis Q3.5 en vérifiant les deux positions extrêmes. Pour Q4.7, reconstruire $M_2$ et utiliser l'automate de Q4.3 sur deux lettres pour entourer les cases qui partagent un état de coupure. Expliquer pourquoi une case ne peut être comptée deux fois. Revoir au besoin le parcours en largeur, la stabilité des langages réguliers par différence, les familles génératrices et le calcul du noyau d'une matrice par blocs.
