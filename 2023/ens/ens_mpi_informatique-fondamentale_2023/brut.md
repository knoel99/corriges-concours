# ENS MPI — Informatique fondamentale 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/85834fcd7a0bcdf2b77b25ea141ab4a3d28167b7#diff-dee3b16c4c86195e2336654a121f2a1d9bcb888144fdbcfda8450b252bd9af7c) |

## Présentation du sujet

« Concision et ambiguïté » est l'épreuve de quatre heures commune aux filières MP et MPI, sans calculatrice. Ses 34 questions portent sur le nombre de calculs acceptants d'un automate fini. Les deux premières parties étudient le passage au miroir et le test d'ambiguïté. Les deux dernières comparent les nombres d'états nécessaires pour reconnaître deux familles de langages.

On note $\varepsilon$ le mot vide. Le nombre d'occurrences de $b$ dans $w$ est noté $|w|_b$. L'ensemble des successeurs de $p$ par la lettre $x$ est noté $\delta(p,x)$. Dans les descriptions d'automates, seules les transitions indiquées existent.

## Partie 1 — Déterminisme et ambiguïté

### Q1.1
#### Solution

Les trois automates reconnaissent **les mots sur $\{a,b\}$ contenant au moins un $b$**.

### Q1.2
#### Solution

Dans la figure 1, seul l'état 1 est initial et seul l'état 2 est final. Les ensembles de successeurs sont les suivants.

| Automate | $\delta(1,a)$ | $\delta(1,b)$ | $\delta(2,a)$ | $\delta(2,b)$ |
|---|---|---|---|---|
| $\mathcal A_1$ | $\{1\}$ | $\{1,2\}$ | $\{2\}$ | $\{2\}$ |
| $\mathcal A_2$ | $\{1\}$ | $\{1,2\}$ | $\{2\}$ | $\varnothing$ |
| $\mathcal A_3$ | $\{1\}$ | $\{2\}$ | $\{2\}$ | $\{2\}$ |

Sur $b$, les deux choix depuis 1 rendent **$\mathcal A_1$ et $\mathcal A_2$ non déterministes**. Pour $\mathcal A_3$, chaque couple état-lettre a un unique successeur et l'état initial est unique. **$\mathcal A_3$ est déterministe.**

### Q1.3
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

### Q1.4
#### Solution

Si $w=a_0\cdots a_{n-1}$, prenons **le mot miroir**

$$
\boxed{\widetilde w=a_{n-1}\cdots a_0}.
$$

L'état $q_n$ est initial dans $\widetilde{\mathcal A}$ car il est final dans $\mathcal A$. Chaque transition $(q_i,a_i,q_{i+1})$ donne la transition $(q_{i+1},a_i,q_i)$ du miroir. En les parcourant par indices décroissants, on lit $\widetilde w$ et l'on termine en $q_0$, final dans le miroir. Pour le mot vide, l'unique état du calcul appartient à $I\cap F$ et convient encore.

### Q1.5
#### Solution

Le renversement de Q1.4 s'applique aussi au miroir et deux renversements restituent le calcul de départ. C'est une bijection entre calculs acceptants, d'où

$$
d_{\widetilde{\mathcal A}}(\widetilde w)=d_{\mathcal A}(w).
$$

Comme le renversement permute les mots, **$\mathcal A$ est ambigu si et seulement si $\widetilde{\mathcal A}$ l'est**.

### Q1.6
#### Solution

Deux calculs d'un automate déterministe sur le même mot partent nécessairement du même état. S'ils coïncident après un préfixe, ils utilisent le même successeur pour la lettre suivante, puisqu'il y en a au plus un. Par récurrence, il existe au plus un calcul, donc au plus un calcul acceptant. **L'automate est non ambigu.**

### Q1.7
#### Solution

Le miroir d'un automate co-déterministe est déterministe, donc non ambigu par Q1.6. D'après Q1.5, **l'automate de départ est non ambigu**.

### Q1.8
#### Solution

On travaille sur $\Sigma=\{a,b\}$.

**(i)** Prenons quatre états distincts $p,q,r,s$, avec $p,q$ initiaux et $r,s$ finaux. Les seules transitions sont $p\xrightarrow{a}r$ et $q\xrightarrow{b}s$. Les seuls mots acceptés sont $a$ et $b$, chacun par un unique calcul. Les deux états initiaux excluent le déterminisme et les deux états finaux excluent le déterminisme du miroir.

**(ii)** Prenons deux états, tous deux initiaux et finaux, chacun muni d'une boucle sur chaque lettre. Chaque mot, y compris $\varepsilon$, a exactement deux calculs acceptants, un par état de départ. Le langage et l'ensemble des mots ambigus valent tous deux **$\Sigma^*$**, qui est infini.

**(iii)** L'automate **$\mathcal A_1$** convient d'après Q1.3. Les mots $b^m$ pour $m\ge 2$ sont ambigus et le mot $b$ est accepté sans ambiguïté.

## Partie 2 — Test d’ambiguïté

On suppose $L(\mathcal A)\ne\varnothing$. L'automate $\widehat{\mathcal A}$ lit un même mot dans deux copies de $\mathcal A$ et conserve un bit de divergence.

## 2.1 — Une construction utile

### Q2.1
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

### Q2.2
#### Solution

**(i)** La définition de $\widehat I$ impose que $q_0$ et $q'_0$ soient initiaux. Chacune des trois règles définissant $\widehat T$ associe deux transitions de $T$ de même étiquette. Ainsi **$\mu$ et $\mu'$ sont des calculs sur $w$**.

**(ii)** Montrons par récurrence que $b_j$ vaut zéro exactement lorsque les deux suites d'états coïncident jusqu'à l'indice $j$ inclus. Au rang zéro, c'est la définition de $\widehat I$. Depuis un bit nul, $T_1$ maintient le bit à zéro lorsque les successeurs coïncident et $T_2$ le porte à un lorsqu'ils diffèrent. Depuis un bit égal à un, seul $T_3$ s'applique et la différence passée demeure dans les deux suites. Au rang final, **$b_n$ est nul si et seulement si $\mu$ et $\mu'$ sont identiques**.

**(iii)** Si $\rho$ accepte, son dernier triplet appartient à $F\times F\times\{1\}$. Les deux projections terminent donc dans $F$ et **acceptent toutes deux**.

**(iv)** Choisissons un mot accepté, ce qui est possible par hypothèse, et l'un de ses calculs acceptants $p_0\ldots p_m$. Le calcul de triplets $(p_j,p_j,0)$ commence dans $\widehat I$ et n'emprunte que des transitions de $T_1$. Ses deux projections acceptent, mais le bit final nul **empêche l'acceptation dans le produit**. Pour un mot fixé, un tel exemple existe précisément si ce mot est accepté par $\mathcal A$.

### Q2.3
#### Solution

Si le produit accepte un mot, ses deux projections sont acceptantes et distinctes par Q2.2, car le bit final vaut un. Le mot est ambigu.

Réciproquement, soient deux calculs acceptants distincts sur un mot. Associons à chaque paire d'états de même indice le bit nul tant que les deux préfixes de calcul sont identiques, puis le bit un dès la première différence. Le triplet initial est dans $\widehat I$, même si les états initiaux diffèrent. Chaque pas relève de $T_1$ avant la séparation, de $T_2$ au premier désaccord s'il se produit pendant une transition, puis de $T_3$. Les deux états finaux sont dans $F$ et le bit vaut un. Ce calcul accepte, donc

$$
\boxed{L(\widehat{\mathcal A})=\operatorname{Amb}(\mathcal A)}.
$$

## 2.2 — L’algorithme

On note $n,m,i,f$ les cardinaux respectifs de $Q,T,I,F$, et $N=n+m+i+f$.

### Q2.4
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

### Q2.5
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

### Q2.6
#### Solution

On construit $\widehat{\mathcal A}$ puis on effectue un parcours en largeur en plaçant initialement tous les états de $\widehat I$ dans la file. On marque chaque état dès son insertion. À chaque retrait, on répond oui si l'état est final, sinon on insère ses successeurs non marqués. Si la file se vide, on répond non.

Tout état inséré est accessible. Réciproquement, en l'absence d'arrêt anticipé, une récurrence sur la longueur d'un chemin montre que son extrémité est visitée si son origine est initiale. Le produit accepte un mot si et seulement s'il existe un chemin, éventuellement de longueur nulle, d'un état initial à un état final. Par Q2.3, **le test répond oui exactement lorsque $\mathcal A$ est ambigu**.

Chaque état est retiré au plus une fois et chaque arc est examiné au plus une fois. Le parcours coûte $O(|\widehat Q|+|\widehat T|)$, soit, construction comprise, **$O(N^2)$**.

## 2.3 — Généralisation

On fixe un entier $k\ge 1$.

### Q2.7
#### Solution

**(i)** Un calcul sur un mot de longueur $k$ est entièrement décrit par les $k+1$ états qu'il visite, état de départ compris. Ainsi

$$
\boxed{d_{\mathcal A}(w)\le |Q|^{k+1}}.
$$

**(ii)** Prenons un ensemble non vide $Q$ d'états tous initiaux et finaux, l'alphabet $\{a\}$ et toutes les transitions de $Q\times\{a\}\times Q$. Sur **$w=a^k$**, chaque suite de $k+1$ états est un calcul acceptant. La borne est atteinte.

### Q2.8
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

### Q2.9
#### Solution

On reprend l'automate à compteurs de Q2.8 avec le plafond $k+1$ et l'on accepte exactement les vecteurs tels que

$$
\sum_{q\in F}z(q)=k.
$$

Si la somme des effectifs exacts vaut au plus $k$, aucun terme n'est modifié. Une somme supérieure reste au moins égale à $k+1$ après troncature des termes. Cet automate fini reconnaît donc exactement **$\operatorname{Amb}_k(\mathcal A)$, qui est régulier**.

## Partie 3 — Concision des automates non ambigus

On prend $\Sigma=\{a,b\}$ et $n\ge 1$. Le langage $L_n$ contient les mots dont la $n$-ième lettre à partir de la fin est un $b$.

### Q3.1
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

### Q3.2
#### Solution

Prenons les **$n+1$ états** $0,\ldots,n$, avec 0 seul initial et $n$ seul final. L'état 0 boucle sur les deux lettres et possède en outre une transition vers 1 sur $b$. Depuis tout état $j$ compris entre 1 et $n-1$, chaque lettre mène à $j+1$. L'état $n$ n'a aucune sortie.

Un calcul accepte exactement lorsqu'il quitte 0 sur un $b$ suivi de $n-1$ lettres. Un tel départ est possible exactement sur $L_n$, à une position imposée, et le reste du calcul est forcé. **L'automate est non ambigu**, y compris pour $n=1$, où le départ doit avoir lieu sur la dernière lettre.

### Q3.3
#### Solution

Prenons pour états les **$2^n$ mots** de $\Sigma^n$. L'état initial est $a^n$ et l'ensemble final est $b\Sigma^{n-1}$. Pour toute lettre $x$, la transition unique est

$$
x_1\cdots x_n\xrightarrow{x}x_2\cdots x_nx.
$$

L'automate est déterministe et complet. Par récurrence sur la longueur de $w$, l'état atteint est le suffixe de longueur $n$ de $a^nw$. C'est vrai initialement, et chaque pas retire la première lettre de ce suffixe pour ajouter la nouvelle à droite. Si $w$ est trop court, le suffixe commence par un $a$ de remplissage. Sinon, il commence par la lettre testée. **Le langage reconnu est $L_n$.**

### Q3.4
#### Solution

La complétude assure au moins un état initial et le déterminisme au plus un. Il y a donc un unique calcul sur $\varepsilon$. Si le calcul sur $u$ est unique, tout calcul sur $ux$ doit le prolonger, et les deux hypothèses assurent exactement un successeur sur la lettre $x$. Par récurrence, **chaque mot a un unique calcul**, qui accepte si et seulement si son dernier état est final.

### Q3.5
#### Solution

Soit $\mathcal B$ un automate déterministe complet reconnaissant $L_n$. Pour tout mot $u$, on note $q_u$ l'état atteint après sa lecture. Prenons deux mots $w$ et $w'$ de longueur $n$.

Pour $w=w'$, l'unicité établie en Q3.4 donne $q_w=q_{w'}$.

Supposons les mots distincts. Choisissons une position $r$ où ils diffèrent, en numérotant depuis 1 à gauche. Ajoutons à chacun le suffixe **$a^{r-1}$**. Le nombre de lettres qui suivent la position $r$ vaut alors

$$
(n-r)+(r-1)=n-1.
$$

L'un des deux mots prolongés appartient donc à $L_n$ et l'autre non, puisque les lettres distinctes sont $a$ et $b$. Si $q_w=q_{w'}$, la lecture du suffixe commun conduirait au même état, donc au même verdict, ce qui est impossible. Ainsi **les états atteints coïncident exactement lorsque les mots coïncident**.

### Q3.6
#### Solution

D'après Q3.5, l'application $w\mapsto q_w$ est injective sur les $2^n$ mots de $\Sigma^n$. Tout automate déterministe complet reconnaissant $L_n$ possède donc **au moins $2^n$ états**. Ce minimum est atteint en Q3.3.

## Partie 4 — Concision des automates ambigus

Sur un alphabet $\Sigma_n$ de cardinal $n$, le langage $K_n$ est formé des mots dans lesquels au moins une lettre apparaît deux fois ou plus.

### Q4.1
#### Solution

**(i) Cinq états.** Sur $\{a,b,c\}$, prenons $p$ seul initial et $f$ seul final. Les trois autres états sont $r_a,r_b,r_c$. Chaque état boucle sur les trois lettres. Pour chaque lettre $x$, on ajoute une transition $p\xrightarrow{x}r_x$ et une transition $r_x\xrightarrow{x}f$.

Un calcul acceptant distingue ainsi deux occurrences de la même lettre. Inversement, deux telles occurrences permettent de prendre les deux transitions, toutes les autres lettres étant lues sur des boucles. Le langage est **$K_3$**.

**(ii) Neuf états.** Les huit parties de $\{a,b,c\}$ sont complétées par un état $f$ seul final et absorbant. L'unique état initial est $\varnothing$. Depuis une partie $S$, une lettre $x$ encore absente conduit à $S\cup\{x\}$. Une lettre déjà présente conduit à $f$.

Jusqu'à la première répétition, l'état est l'ensemble des lettres lues. Dès cette répétition, l'état reste $f$. Cet automate déterministe reconnaît **$K_3$ sans ambiguïté**.

### Q4.2
#### Solution

Conservons $p$ seul initial et $f$ seul final. Ajoutons un état $r_x$ pour chaque lettre $x$ de $\Sigma_n$. Tous les états bouclent sur toutes les lettres. Sur $x$, on peut aussi passer de $p$ à $r_x$. De cet état, la même lettre permet de rejoindre $f$.

Tout calcul acceptant utilise ces deux passages pour une même lettre, et toute paire d'occurrences d'une même lettre fournit un tel calcul. L'automate reconnaît donc **$K_n$ avec $n+2$ états**. Dès qu'une lettre $x$ existe, les différentes paires de positions dans $xxx$ le rendent ambigu. Pour $n=0$, aucun passage n'est possible et le langage est bien vide.

### Q4.3
#### Solution

On prend $\mathcal P(\Sigma_n)$ et un état supplémentaire $f$. L'ensemble vide est seul initial et $f$ seul final. Depuis $S$, une lettre $x$ nouvelle conduit à $S\cup\{x\}$. Dans le cas contraire, elle conduit à $f$. Toute lettre laisse $f$ fixe.

Par récurrence sur le mot lu, l'état est l'ensemble de ses lettres si elles sont toutes distinctes, et $f$ si une répétition s'est produite. En effet, le mot vide conduit à l'ensemble vide et la règle détecte exactement la première relecture d'une lettre. L'automate déterministe reconnaît **$K_n$ sans ambiguïté avec $2^n+1$ états**. Pour $n=0$, seul l'état initial est accessible.

### Q4.4
#### Solution

Dans toute la suite, on fixe $n\ge 2$ et un automate non ambigu $\mathcal A$ reconnaissant $K_n$. Pour un mot accepté $uv$, on note $q_{u,v}$ l'état atteint après $u$ dans son unique calcul acceptant.

Soit $q$ l'état commun aux coupures de $uv$ et $u'v'$. Le premier calcul part d'un état initial, atteint $q$ en lisant $u$, puis un état final en lisant $v$. Le second se décompose de même avec $u'$ et $v'$.

**(i)** Le début du premier chemin suivi de la fin du second est un chemin acceptant sur $uv'$. L'autre raccordement accepte $u'v$. **Les deux mots croisés appartiennent à $K_n$.**

**(ii)** Par non-ambiguïté, chacun de ces chemins est l'unique calcul acceptant du mot correspondant. Les deux nouvelles coupures passent donc par $q$, comme les deux premières. **Les quatre états de coupure coïncident.**

### Q4.5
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

### Q4.6
#### Solution

Chacun des mots $s_i$ et $s_j$ est sans répétition. Une lettre se répète dans $s_is_j$ si et seulement si elle figure dans les deux mots. C'est précisément le critère définissant les coefficients de $M_n$. Avec l'indicatrice du langage, cela s'écrit

$$
\boxed{M_n[i,j]=\mathbf 1_{K_n}(s_is_j)}.
$$

### Q4.7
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

### Q4.8
#### Solution

D'après Q4.7, l'espace des colonnes est exactement $H$. Dans $\mathbb R^{2^n}$, cet hyperplan a pour base les vecteurs de coordonnées indexés par les parties non vides. Par conséquent

$$
\boxed{\operatorname{rg} M_n=2^n-1}.
$$

### Q4.9
#### Solution

Retirer les vecteurs nuls de la famille de Q4.7 ne modifie pas l'espace engendré. Toute famille génératrice contient au moins autant de vecteurs que la dimension de cet espace. Il existe donc **au moins $2^n-1$ états $q$ pour lesquels $v_q$ est non nul**.

### Q4.10
#### Solution

Supposons $v_q$ non nul. Il existe alors un calcul acceptant sur $s_is_j$ passant par $q$ après $s_i$. Si $q$ était initial, la fin du calcul accepterait $s_j$. S'il était final, le début du calcul accepterait $s_i$. Ces deux mots sont sans répétition, donc tous deux hors de $K_n$. Ainsi **$q$ n'est ni initial ni final**.

### Q4.11
#### Solution

Le mot $\alpha_1\alpha_1$ appartient à $K_n$, donc il existe au moins un état initial et un état final. Ils sont distincts, car un état à la fois initial et final ferait accepter $\varepsilon$. Par Q4.10, ils s'ajoutent aux états dénombrés en Q4.9. On obtient

$$
\boxed{|Q|\ge 2^n+1}.
$$

La construction de Q4.3 atteint cette borne.

## Bilan

- Les calculs acceptants se correspondent par renversement. Le déterminisme et le co-déterminisme suffisent chacun à garantir la non-ambiguïté.
- Le test d'ambiguïté se ramène à l'accessibilité dans un produit de taille quadratique. Pour tout seuil fixé, on peut aussi compter les calculs en plafonnant leurs effectifs.
- Pour $L_n$, il suffit de $n+1$ états sans ambiguïté, tandis que le minimum déterministe complet est $2^n$.
- Pour $K_n$ avec $n\ge 2$, il suffit de $n+2$ états en autorisant l'ambiguïté, tandis que le minimum sans ambiguïté est $2^n+1$.
