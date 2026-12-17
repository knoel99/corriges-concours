# ENS MP-MPI — Informatique fondamentale 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4354ec56856fec5af9343cd11f205aa6bc9e0bc1#diff-40a7e52ac75e8b4eb8c006ee2809c3bf9c647f2ee5196f73d23fe9a7b225d24c) |

## Présentation du sujet

L’épreuve « Concision et ambiguïté » dure quatre heures. Elle comprend 34 questions. Les deux premières parties étudient le lien entre déterminisme et ambiguïté, puis construisent un test d’ambiguïté par produit d’automates. Les deux dernières établissent des écarts exponentiels de taille au moyen de deux familles de langages.

## Partie 1 — Déterminisme et ambiguïté

### Q1.1

#### Solution

**Le langage commun est celui des mots sur $\{a,b\}$ contenant au moins un $b$.**

### Q1.2

#### Solution

Dans les trois automates, $1$ est l’unique état initial, $2$ l’unique état final et l’arc $1\xrightarrow{b}2$ est présent. La figure 1 donne les boucles suivantes.

| Automate | Lettres des boucles en $1$ | Lettres des boucles en $2$ |
| --- | --- | --- |
| $A_1$ | $a,b$ | $a,b$ |
| $A_2$ | $a,b$ | $a$ |
| $A_3$ | $a$ | $a,b$ |

**$A_1$ et $A_2$ sont non déterministes.** La lettre $b$ offre deux successeurs depuis l’état initial. **$A_3$ est déterministe et complet** puisque chaque lettre possède exactement un successeur depuis chacun des états.

### Q1.3

#### Solution

Tout calcul acceptant franchit une fois l’arc $1\xrightarrow{b}2$. Dans $A_1$, chaque occurrence de $b$ fournit exactement un choix de franchissement, car tous les autres pas sont des boucles imposées. Ainsi $d_{A_1}(w)=|w|_b$, où $|w|_b$ compte les occurrences de $b$.

$$
\boxed{\operatorname{Amb}(A_1)=\{w\in\{a,b\}^*:|w|_b\ge 2\}}
$$

Ce langage contient $bb$, donc **$A_1$ est ambigu**. Dans $A_2$, le franchissement est forcé au dernier $b$, puisque cette lettre ne peut plus être lue après l’arrivée en $2$. Dans $A_3$, il est forcé au premier $b$, puisque cette lettre ne peut être lue en boucle en $1$. On a donc $\operatorname{Amb}(A_2)=\varnothing$ et $\operatorname{Amb}(A_3)=\varnothing$. **Les deux automates sont non ambigus.**

### Q1.4

#### Solution

Pour $w=a_0\cdots a_{n-1}$, on prend $\widetilde w=a_{n-1}\cdots a_0$, avec $\widetilde\varepsilon=\varepsilon$. Par définition du miroir, chaque transition $q_i\xrightarrow{a_i}q_{i+1}$ donne $q_{i+1}\xrightarrow{a_i}q_i$. Comme $q_n\in F$ et $q_0\in I$, le calcul renversé part d’un état initial de $\widetilde A$ et termine dans un état final. **$q_n\cdots q_0$ est acceptant sur $\widetilde w$.**

### Q1.5

#### Solution

Le renversement est involutif sur les mots et sur les suites d’états, et le miroir du miroir redonne $A$. Par Q1.4, il transforme chaque calcul acceptant de $A$ sur $w$ en un calcul acceptant du miroir sur $\widetilde w$. Son caractère involutif fait de cette correspondance une bijection.

$$
d_{\widetilde A}(\widetilde w)=d_A(w)
$$

**Il existe donc un mot ambigu dans $A$ si et seulement s’il en existe un dans $\widetilde A$.**

### Q1.6

#### Solution

Sans état initial, aucun calcul ne démarre. Sinon, deux calculs sur un même mot partent de l’unique état initial. S’ils coïncident au rang $i$, ils empruntent le même successeur au rang $i+1$, car l’état courant et la lettre lue imposent au plus un successeur. Par récurrence, il existe au plus un calcul par mot. **Tout automate déterministe est non ambigu.**

### Q1.7

#### Solution

Si $A$ est co-déterministe, $\widetilde A$ est déterministe, donc non ambigu par Q1.6. Q1.5 entraîne que **$A$ est non ambigu**.

### Q1.8

#### Solution

On prend l’alphabet $\{a,b\}$.

**(i)** Quatre états $p,q,r,s$, avec $I=\{p,r\}$ et $F=\{q,s\}$. Les seuls arcs sont $p\xrightarrow{a}q$ et $r\xrightarrow{b}s$. Le langage est $\{a,b\}$ et chaque mot accepté a un seul calcul. Les deux états initiaux excluent le déterminisme et les deux états finaux excluent le co-déterminisme.

**(ii)** Deux états $p,q$, tous deux initiaux et finaux, chacun muni d’une boucle sur $a$. Chaque mot de $a^*$ possède exactement deux calculs acceptants et aucun autre mot n’est accepté. **$\operatorname{Amb}(A)=L(A)=a^*$**, un langage infini.

**(iii)** On ajoute à l’automate de (ii) une boucle sur $b$ en $p$. Tout mot est accepté depuis $p$ et seuls les mots de $a^*$ sont aussi acceptés depuis $q$. **$\operatorname{Amb}(A)=a^*$ et $L(A)=\{a,b\}^*$**, donc l’inclusion est stricte.

## Partie 2 — Test d’ambiguïté

### Q2.1

#### Solution

La table donne les états accessibles de $\widehat A_1$ et leurs transitions. L’état initial est $P$ et le seul état final est $V$.

| État | Triplet | Successeurs sur $a$ | Successeurs sur $b$ |
| --- | --- | --- | --- |
| $P$ | $(1,1,0)$ | $P$ | $P,U,R,S$ |
| $U$ | $(2,2,0)$ | $U$ | $U$ |
| $R$ | $(1,2,1)$ | $R$ | $R,V$ |
| $S$ | $(2,1,1)$ | $S$ | $S,V$ |
| $V$ | $(2,2,1)$ | $V$ | $V$ |

**$L(\widehat A_1)$ est le langage des mots contenant au moins deux $b$.**

### Q2.2

#### Solution

**(i)** Les deux premières coordonnées d’un état initial de $\widehat A$ appartiennent à $I$. Dans chacun des trois types de transitions, l’arc du produit se projette sur une transition de $A$ de même lettre dans chacune de ces coordonnées. Les deux projections sont donc des calculs de $A$ sur $w$.

**(ii)** Montrons par récurrence sur $j$ que $b_j$ vaut zéro exactement quand les deux préfixes de calcul lus jusqu’à ce rang coïncident. Au rang $0$, c’est la définition de $\widehat I$. Depuis un bit $0$, $T_1$ conserve l’égalité et $T_2$ crée une première différence. Depuis un bit $1$, une différence existe déjà et $T_3$ conserve le bit $1$. Au dernier rang, **le bit $b_n$ vaut zéro exactement quand $\mu=\mu'$.**

**(iii)** Si $\rho$ est acceptant, ses deux coordonnées d’état finales sont dans $F$, donc les deux projections sont acceptantes.

**(iv)** Pour un mot $w$ fixé, l’existence d’une projection acceptante impose $w\in L(A)$. Réciproquement, prenons $w\in L(A)$, ce qui est possible puisque $L(A)\ne\varnothing$, et choisissons un calcul acceptant $q_0\cdots q_n$ sur $w$.

Dans $\widehat A$, la suite $\rho=(q_0,q_0,0)\cdots(q_n,q_n,0)$ part d’un état initial et n’emploie que des arcs de $T_1$. Ses projections sont toutes deux acceptantes, mais son bit final vaut $0$, donc $\rho$ n’est pas acceptant.

### Q2.3

#### Solution

Un calcul acceptant de $\widehat A$ se projette sur deux calculs acceptants de $A$ et son bit final $1$ garantit qu’ils sont distincts. Réciproquement, pour deux calculs acceptants distincts de $A$ sur le même mot, on les lit en parallèle. On place à chaque rang un bit égal à $1$ si leurs préfixes ont déjà différé. L’état de départ appartient à $\widehat I$. Une paire de pas est dans $T_1$ si les préfixes restent égaux, dans $T_2$ à la première divergence après le départ, et dans $T_3$ si la divergence a déjà eu lieu. Le bit final vaut $1$ et les deux coordonnées d’état sont finales. Ainsi

$$
\boxed{L(\widehat A)=\operatorname{Amb}(A)}
$$

### Q2.4

#### Solution

On note $q=|Q|$ et $t=|T|$. Pour les ensembles initial et final, on note $i=|I|$ et $f=|F|$. Les cardinaux des ensembles d’états sont

$$
|\widehat Q|=2q^2
$$

$$
|\widehat I|=i^2
$$

$$
|\widehat F|=f^2
$$

Dans $\widehat I$, chaque couple ordonné d’initiaux porte un unique bit. Notons $m_a$ le nombre de transitions étiquetées par $a$. Parmi elles, $m_{s,a}$ partent de $s$. Dans $T_3$, on choisit un couple ordonné d’arcs de même lettre. Dans $T_1\cup T_2$, on choisit un couple ordonné d’arcs de même source et de même lettre. Le cas des deux arcs identiques correspond à $T_1$. Ces deux comptages donnent

$$
|T_3|=\sum_{a\in\Sigma}m_a^2
$$

$$
|T_1|+|T_2|=\sum_{s\in Q}\sum_{a\in\Sigma}m_{s,a}^2
$$

Chacune de ces sommes est majorée par $t^2$, d’où $|\widehat T|\le 2t^2$. **Le nombre d’arcs est $O(t^2)$ et le nombre total d’états est $O(q^2)$.** Les nombres d’initiaux et de finaux sont respectivement $O(i^2)$ et $O(f^2)$.

### Q2.5

#### Solution

On utilise des **listes d’adjacence étiquetées** pour les deux automates. Les états de $A$ sont numérotés. Les listes de $\widehat A$ sont indexées par les triplets $(s,s',b)$, de sorte qu’on ajoute un arc en tête de sa liste en temps constant. Une lecture des listes de $A$ donne la liste de ses $t$ arcs.

~~~text
Allouer une liste vide pour chaque état (s, s', b).
Pour chaque couple ordonné (u, v) de I × I,
    ajouter (u, v, 0) aux initiaux si u = v, et (u, v, 1) sinon.
Pour chaque couple ordonné (u, v) de F × F,
    ajouter (u, v, 1) aux finaux.
Pour chaque arc s --a--> u de A,
    ajouter l'arc (s, s, 0) --a--> (u, u, 0).
Pour chaque couple ordonné d'arcs s --a--> u et s' --a'--> v de A,
    si a = a',
        ajouter l'arc (s, s', 1) --a--> (u, v, 1).
        si s = s' et u ≠ v,
            ajouter l'arc (s, s, 0) --a--> (u, v, 1).
~~~

Le parcours des arcs produit $T_1$ et celui des couples produit $T_3$ et $T_2$. L’allocation prend $O(q^2)$, les couples d’états $O(i^2+f^2)$ et le parcours des arcs puis des couples d’arcs $O(q+t+t^2)$. Pour $N=q+t+i+f$, **le temps de construction est $O(N^2)$**.

### Q2.6

#### Solution

On construit $\widehat A$ puis on lance un parcours en largeur depuis tous les états de $\widehat I$, avec un tableau de marquage des états visités et un tableau des états finaux. Les sources sont marquées et mises dans la file avant la première extraction. Si un état extrait est final, on répond **ambigu**. Si la file se vide sans rencontre d’un état final, on répond **non ambigu**.

Une suite d’arcs depuis un état initial jusqu’à un final fournit un mot accepté par concaténation de ses étiquettes. Une source finale fournit le mot vide. Réciproquement, chaque calcul acceptant donne un tel chemin. Le test est donc correct par Q2.3. Le parcours et ses initialisations prennent $O(|\widehat Q|+|\widehat T|+|\widehat I|+|\widehat F|)$. **Le temps total, construction comprise, est $O(N^2)$.**

### Q2.7

#### Solution

**(i)** Sur un mot de longueur $k$, un calcul est déterminé par ses $k+1$ états successifs. En comptant toutes les suites possibles,

$$
\boxed{d_A(w)\le |Q|^{k+1}}
$$

**(ii)** Sur $\{a\}$, prenons un ensemble non vide $Q$ dont tous les états sont initiaux et finaux. On place un arc $q\xrightarrow{a}q'$ pour tout couple ordonné $(q,q')$. Chaque suite de $k+1$ états est un calcul acceptant sur $a^k$. **La borne est atteinte pour toute taille positive de $Q$.**

### Q2.8

#### Solution

On construit un automate fini dont les états mémorisent $k$ états de $A$. On stocke également un bit $b_{rs}$ par paire d’indices $1\le r<s\le k$. À l’initialisation, toutes les coordonnées sont dans $I$. Le bit $b_{rs}$ vaut un exactement si les états d’indices $r$ et $s$ diffèrent. Sur une lettre $a$, on choisit dans chaque coordonnée une transition de $A$ étiquetée par $a$. On note $\delta_{rs}$ l’indicatrice de l’événement « les deux états d’arrivée sont différents ». On met à jour

$$
b'_{rs}=b_{rs}\lor\delta_{rs}
$$

Les états finaux ont leurs $k$ coordonnées dans $F$ et tous les bits à $1$. À chaque rang, le bit d’une paire signale que ses deux préfixes de calcul ont différé à un rang déjà lu. Ainsi tout calcul acceptant se projette sur $k$ calculs acceptants deux à deux distincts. Réciproquement, tout choix ordonné de $k$ calculs acceptants distincts se relève avec les bits déterminés par ces préfixes. Pour $k=1$, il n’y a aucun bit à stocker. **L’automate reconnaît $\operatorname{Amb}_{\ge k}(A)$, qui est régulier.**

### Q2.9

#### Solution

Un mot a exactement $k$ calculs acceptants si son degré atteint le seuil $k$ et reste en dessous du seuil $k+1$. On a donc

$$
\operatorname{Amb}_k(A)=\operatorname{Amb}_{\ge k}(A)\setminus\operatorname{Amb}_{\ge k+1}(A)
$$

Les deux langages du membre de droite sont réguliers par Q2.8. La différence s’obtient par complémentation d’un automate déterministe complet pour le second langage, puis intersection par produit avec le premier. **$\operatorname{Amb}_k(A)$ est régulier.**

## Partie 3 — Concision des automates non ambigus

### Q3.1

#### Solution

**Automate non ambigu.** Il a quatre états $0,1,2,3$, avec $0$ initial et $3$ final. L’état $0$ boucle sur $a$ et $b$. Il possède aussi un arc sur $b$ vers $1$. Les seuls autres arcs vont de $1$ à $2$, puis de ce dernier état à $3$, dans chaque cas sur les deux lettres. Un calcul acceptant quitte $0$ sur un $b$ exactement deux lettres avant la fin. Ce choix est unique lorsqu’il existe.

**Automate déterministe complet.** Il a pour états les huit mots de trois lettres et pour initial $aaa$. Ses états finaux sont les mots de trois lettres qui commencent par $b$. Depuis $xyz$, la lecture de $c\in\{a,b\}$ mène à $yzc$. Après lecture de $w$, l’état est le suffixe de longueur trois de $aaa\cdot w$. Le premier caractère est un $b$ exactement lorsque $w\in L_3$.

### Q3.2

#### Solution

On prend les états $0,1,\ldots,n$. L’état $0$ est initial et possède deux boucles, l’une sur $a$ et l’autre sur $b$. On place aussi l’arc $0\xrightarrow{b}1$. Pour $1\le j<n$, on ajoute les deux arcs de $j$ à $j+1$, l’un sur chaque lettre. L’état $n$ est le seul final et n’a aucun arc sortant.

Tout calcul acceptant quitte $0$ sur un $b$ puis lit exactement $n-1$ lettres. Le rang de ce départ est donc imposé par la longueur du mot et les transitions avant et après ce départ sont alors imposées. Réciproquement, si la $n$-ième lettre depuis la fin est $b$, ce départ fournit un calcul acceptant. **L’automate reconnaît $L_n$, est non ambigu et a $n+1$ états.**

### Q3.3

#### Solution

On prend $\{a,b\}^n$ pour ensemble d’états, $a^n$ pour initial et tous les états commençant par $b$ pour finaux. La transition sur $x\in\{a,b\}$ supprime le premier caractère de l’état et ajoute $x$ à droite. Elle est définie et unique pour chaque couple état-lettre.

Par récurrence sur la longueur de $w$, l’état atteint est le suffixe de longueur $n$ de $a^n\cdot w$. Si $|w|<n$, ce suffixe commence par une lettre de remplissage $a$. Si $|w|\ge n$, sa première lettre est la $n$-ième depuis la fin de $w$. **Cet automate déterministe complet reconnaît $L_n$ et a $2^n$ états.**

### Q3.4

#### Solution

Le déterminisme et la complétude garantissent exactement un état initial et exactement un successeur pour chaque couple état-lettre. Le mot vide a donc pour unique calcul l’état initial. En prolongeant le calcul d’un préfixe par le seul successeur sur la lettre suivante, on obtient **un unique calcul sur tout mot**.

### Q3.5

#### Solution

On prend $n\ge 1$, dans le domaine de définition de $L_n$. Si $w=w'$, l’unicité du calcul donne $q_w=q_{w'}$. Supposons $w\ne w'$ et choisissons un indice $p\in\{1,\ldots,n\}$ où les lettres diffèrent, en comptant depuis la gauche. On prolonge les deux mots par $a^{p-1}$. Dans chacun des mots prolongés, la $n$-ième lettre depuis la fin est la lettre de rang $p$ du mot de départ. L’un des deux prolongements est donc dans $L_n$ et l’autre hors de $L_n$.

Or si les deux états atteints étaient égaux, la lecture du même prolongement donnerait le même état à l’issue du calcul et donc le même verdict. Cette contradiction établit que **les états $q_w$ et $q_{w'}$ coïncident exactement quand les deux mots sont égaux.**

### Q3.6

#### Solution

Par Q3.5, l’application $w\mapsto q_w$ sur $\{a,b\}^n$ est injective. **Tout automate déterministe complet reconnaissant $L_n$ a au moins $2^n$ états**, et Q3.3 atteint cette borne.

## Partie 4 — Concision des automates ambigus

### Q4.1

#### Solution

**(i)** On utilise cinq états $p,q_a,q_b,q_c,f$, avec $p$ initial et $f$ final. Chaque état porte une boucle sur chacune des trois lettres. Pour chaque $x\in\{a,b,c\}$, on ajoute $p\xrightarrow{x}q_x$ et $q_x\xrightarrow{x}f$. Un calcul acceptant doit emprunter ces deux arcs pour un même $x$, ce qui exige deux occurrences de $x$. Inversement, toute paire de telles occurrences permet de rejoindre $f$, les autres lettres étant lues sur les boucles.

**(ii)** On utilise les huit parties de $\{a,b,c\}$ et un puits $P$. L’état initial est $\varnothing$ et le seul final est $P$. Sur $x$, depuis une partie $S$, on atteint $P$ si la lettre est déjà dans l’ensemble mémorisé. Sinon, on atteint $S\cup\{x\}$. Depuis $P$, on reste dans $P$. Tant que le mot lu ne contient aucune répétition, l’état est l’ensemble de ses lettres. La première répétition fait atteindre $P$. **Cet automate à neuf états reconnaît $K_3$ et est déterministe, donc non ambigu.**

### Q4.2

#### Solution

On prend $p$ initial et $f$ final. On ajoute un état $q_x$ pour chaque lettre $x\in\Sigma_n$. On place une boucle pour chaque lettre en chaque état. Les seuls arcs entre états distincts sont $p\xrightarrow{x}q_x$ et $q_x\xrightarrow{x}f$ pour chaque $x$.

Un calcul acceptant désigne par ces deux arcs deux positions distinctes où apparaît la même lettre. Réciproquement, deux telles positions déterminent ces deux pas et l’on lit le reste du mot sur les boucles adéquates. **L’automate reconnaît $K_n$ avec $n+2$ états.** Pour $n=0$, le final est inaccessible et le langage est vide.

### Q4.3

#### Solution

On prend pour états les parties de $\Sigma_n$ et un état supplémentaire $P$. L’état initial est $\varnothing$ et l’unique final est $P$. Depuis une partie $S$, lire $x$ mène à $P$ si la lettre est déjà dans l’ensemble mémorisé. Sinon, on atteint $S\cup\{x\}$. Toutes les lettres bouclent en $P$.

Par récurrence sur la longueur du préfixe lu, l’état est $P$ si le préfixe contient une répétition et l’ensemble de ses lettres sinon. **L’automate reconnaît $K_n$ et est non ambigu, car déterministe. Il a $2^n+1$ états.** Pour $n=0$, $P$ est inaccessible et le langage est vide.

### Q4.4

#### Solution

Soit $q$ l’état de coupure commun aux deux calculs acceptants. Le premier calcul fournit un préfixe de calcul sur $u$ arrivant en $q$ et un suffixe sur $v$ qui en repart. Le second fournit les morceaux correspondants sur $u'$ et $v'$.

**(i)** En recollant le préfixe sur $u$ et le suffixe sur $v'$, on obtient un calcul acceptant sur $u\cdot v'$. L’autre recollement donne un calcul acceptant sur $u'\cdot v$. **Les deux mots croisés appartiennent à $K_n$.**

**(ii)** Les deux calculs recollés sont les uniques calculs acceptants de leurs mots puisque $A$ est non ambigu. Leur état de coupure vaut donc $q$, tout comme celui des deux calculs de départ. **Les quatre états de coupure coïncident.**

### Q4.5

#### Solution

La première moitié de la suite à l’étape $n$ est la suite de l’étape $n-1$, dont les mots ne contiennent pas $\alpha_n$. La seconde est obtenue en ajoutant $\alpha_n$ à chacun de ces mots, dans le même ordre. Deux mots de la seconde moitié ont $\alpha_n$ en commun. Pour toute autre paire, l’intersection des lettres est celle des deux mots avant l’éventuel ajout. On obtient

$$
\boxed{M_n=\begin{pmatrix}
M_{n-1}&M_{n-1}\\
M_{n-1}&\mathbf 1_{n-1}
\end{pmatrix}}
$$

### Q4.6

#### Solution

Chaque mot $s_i$ est sans répétition, puisque les lettres ajoutées dans la construction de la suite sont nouvelles. Dans $s_i\cdot s_j$, une répétition ne peut donc provenir que d’une lettre présente dans les deux facteurs. Par définition de $M_n$, **le coefficient $M_n[i,j]$ vaut un exactement quand $s_i\cdot s_j\in K_n$.**

### Q4.7

#### Solution

Fixons une colonne $j$. Soit $C_j$ l’ensemble des états de coupure des calculs acceptants sur les mots $s_h\cdot s_j$. Prenons $q\in C_j$ tel que $v_q[i]=1$. L’appartenance à $C_j$ donne un calcul acceptant sur $s_h\cdot s_j$ coupé en $q$. La valeur de la coordonnée $v_q[i]$ en donne un sur $s_i\cdot s_\ell$, coupé au même état. Par Q4.4, le mot $s_i\cdot s_j$ est accepté et son état de coupure est $q$. Réciproquement, si ce mot est accepté, son état de coupure appartient à $C_j$ et donne la coordonnée $1$ dans le vecteur correspondant.

Ainsi, à l’indice $i$, il y a zéro terme non nul si $M_n[i,j]=0$ et exactement un si $M_n[i,j]=1$, par unicité du calcul acceptant. Pour la $j$-ième colonne $u_j$,

$$
\boxed{u_j=\sum_{q\in C_j}v_q}
$$

Les $v_q$ engendrent donc toutes les colonnes. Chaque $v_q$ a sa coordonnée d’indice zéro nulle, puisque $\varepsilon\cdot s_j$ est sans répétition pour tout $j$. La Q4.8 montrera que l’espace des colonnes est précisément cet hyperplan, achevant l’égalité des espaces engendrés.

### Q4.8

#### Solution

Pour $m\ge 0$, posons $D_m=\mathbf 1_m-M_m$. Pour la seule paire de mots vides, on prend $M_0=(0)$ et $\mathbf 1_0=(1)$. La matrice $D_m$ indique que les deux mots n’ont aucune lettre commune. Par Q4.5, pour $m\ge 1$,

$$
D_m=\begin{pmatrix}
D_{m-1}&D_{m-1}\\
D_{m-1}&0
\end{pmatrix}
$$

Soustraire la première ligne de blocs à la seconde, puis la première colonne de blocs à la seconde, conserve le rang. Notons $D'_m$ la matrice obtenue.

$$
D'_m=\begin{pmatrix}
D_{m-1}&0\\
0&-D_{m-1}
\end{pmatrix}
$$

Comme $D_0=(1)$, tous les $D_m$ sont inversibles par récurrence. Les mêmes opérations sur $M_m$ donnent la matrice $M'_m$.

$$
M'_m=\begin{pmatrix}
M_{m-1}&0\\
0&D_{m-1}
\end{pmatrix}
$$

On en déduit

$$
\operatorname{rg}M_m=\operatorname{rg}M_{m-1}+2^{m-1}
$$

Avec $\operatorname{rg}M_0=0$, la récurrence donne

$$
\boxed{\operatorname{rg}M_n=2^n-1}
$$

La première ligne de $M_n$ est nulle. L’espace des colonnes est donc inclus dans l’hyperplan de coordonnée d’indice $0$ nulle et a sa dimension. Il lui est égal, ce qui achève aussi la Q4.7.

### Q4.9

#### Solution

L’espace des colonnes de $M_n$ est engendré par les $v_q$. En supprimant les vecteurs nuls, on conserve le même espace. Par Q4.8, cet espace a pour dimension $2^n-1$. Il faut donc **au moins $2^n-1$ états $q$ tels que $v_q\ne 0$**.

### Q4.10

#### Solution

Si $v_q\ne 0$, l’état $q$ est une coupure sur un calcul acceptant de $s_i\cdot s_j$. Si $q\in I$, le suffixe du calcul au départ de $q$ accepterait $s_j$. Si $q\in F$, le préfixe du calcul arrivant en $q$ accepterait $s_i$. Chaque facteur est sans répétition, donc ces deux acceptations sont impossibles. **$q$ n’est ni initial ni final.**

### Q4.11

#### Solution

Puisqu’un mot de la forme $xx$ est accepté, il existe un état initial et un état final. Les ensembles $I$ et $F$ sont disjoints. Un état commun accepterait $\varepsilon$, qui est hors de $K_n$. On compte donc deux états distincts, dont les vecteurs sont nuls par Q4.10, en plus de ceux de Q4.9.

$$
\boxed{|Q|\ge 2^n+1}
$$

La construction de Q4.3 atteint cette borne pour $n\ge 2$.

## Bilan

L’ambiguïté est invariante par miroir et se teste en temps quadratique par accessibilité dans un produit muni d’un bit de divergence. Pour $L_n$, les constructions donnent $n+1$ états non ambigus contre un minimum de $2^n$ états déterministes complets. Pour $n\ge 1$, l’automate de Q4.2 reconnaît $K_n$ avec $n+2$ états et il est ambigu, car les trois paires d’occurrences d’une lettre $x$ dans $xxx$ donnent trois calculs acceptants. Pour $n\ge 2$, le minimum non ambigu est de $2^n+1$ états.
