# ENS MP — Informatique fondamentale 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/94cea2ed1aeab73ad38d99ae3926b622635d43fc#diff-79bffaead32b9737bc0e3ce1fac51176a3b78f719f3368a81f8e9d9b7471e8b0) |

## Présentation du sujet

**Concision et ambiguïté** est une composition de quatre heures, commune aux filières MP et MPI, sans calculatrice. Les 34 questions portent sur les calculs acceptants des automates finis. Le miroir et un produit d’automates permettent d’étudier puis de détecter l’ambiguïté. Deux familles de langages servent ensuite à comparer les nombres d’états nécessaires selon les contraintes imposées à l’automate.

On note $p\xrightarrow{x}q$ une transition sur la lettre $x$. Dans les constructions, seules les transitions indiquées existent.

## Partie 1 — Déterminisme et ambiguïté

### Q1.1

#### Solution

Les trois automates reconnaissent **les mots sur $\{a,b\}$ contenant au moins un $b$**.

### Q1.2

#### Solution

L’état $1$ est l’unique état initial dans les trois cas. Dans $\mathcal A_1$ et $\mathcal A_2$, il a deux successeurs sur $b$. On peut boucler ou rejoindre l’état $2$. **Ces deux automates sont non déterministes.**

Dans $\mathcal A_3$, l’état initial boucle sur $a$. Sur $b$, il mène uniquement à $2$. Depuis $2$, les deux lettres ramènent à $2$. **$\mathcal A_3$ est déterministe.**

### Q1.3

#### Solution

Tout calcul acceptant franchit exactement une fois l’arc $1\xrightarrow{b}2$. Dans $\mathcal A_1$, chaque occurrence de $b$ peut servir à ce franchissement et fixe le calcul entier. Ainsi $d_{\mathcal A_1}(w)$ est le nombre de $b$ de $w$. Avec $\Sigma=\{a,b\}$,

$$
\boxed{\operatorname{Amb}(\mathcal A_1)=\Sigma^*b\Sigma^*b\Sigma^*}
$$

**$\mathcal A_1$ est ambigu**, par exemple sur $bb$.

Dans $\mathcal A_2$, seule la dernière occurrence de $b$ convient puisque l’état final ne boucle que sur $a$. Dans $\mathcal A_3$, seule la première convient puisque $1$ ne boucle que sur $a$. Sans $b$, aucun calcul n’accepte. Les deux automates sont donc **non ambigus**.

$$
\boxed{\operatorname{Amb}(\mathcal A_2)=\varnothing}
$$

$$
\boxed{\operatorname{Amb}(\mathcal A_3)=\varnothing}
$$

### Q1.4

#### Solution

Pour $w=a_0\ldots a_{n-1}$, prenons son miroir

$$
\boxed{\widetilde w=a_{n-1}\ldots a_0}
$$

La suite renversée part de $q_n\in F$, initial dans $\widetilde A$. Elle aboutit à $q_0\in I$, final dans le miroir. Chaque transition $q_i\xrightarrow{a_i}q_{i+1}$ devient $q_{i+1}\xrightarrow{a_i}q_i$. La suite $q_n\ldots q_0$ est donc acceptante sur $\widetilde w$, y compris pour le mot vide.

### Q1.5

#### Solution

Renverser deux fois les états, les lettres et les transitions restitue le calcul initial. La correspondance de Q1.4 est donc bijective sur les calculs acceptants, d’où

$$
d_{\widetilde A}(\widetilde w)=d_A(w)
$$

Le miroir étant aussi bijectif sur les mots, **$A$ est ambigu si et seulement si $\widetilde A$ est ambigu.**

### Q1.6

#### Solution

Deux calculs sur un même mot partent nécessairement du même état initial. S’ils coïncident jusqu’au rang $i$, le déterminisme impose le même successeur sur la lettre suivante. Par récurrence, ils sont identiques. Il y a donc au plus un calcul acceptant sur chaque mot et **$A$ est non ambigu**.

### Q1.7

#### Solution

Si $A$ est co-déterministe, $\widetilde A$ est déterministe, donc non ambigu par Q1.6. D’après Q1.5, **$A$ est non ambigu**.

### Q1.8

#### Solution

On travaille sur $\{a,b\}$.

**(i)** Prenons trois états $p,q,r$, avec $p$ seul initial et $r$ seul final. Les arcs sont $p\xrightarrow{a}q$, $p\xrightarrow{a}r$ et $q\xrightarrow{a}r$. Les deux sorties de $p$ sur $a$ excluent le déterminisme. Les deux entrées de $r$ sur $a$ excluent le co-déterminisme. **Les seuls mots acceptés sont $a$ et $aa$, chacun par un unique calcul.**

**(ii)** Prenons deux états, tous deux initiaux et finaux, portant chacun une boucle sur $a$. Chaque mot de $a^*$ a exactement deux calculs acceptants, y compris $\varepsilon$. Les autres mots sont refusés. **Le langage et l’ensemble des mots ambigus sont tous deux $a^*$**, qui est infini.

**(iii)** Prenons deux états $p,q$, tous deux finaux, avec $p$ seul initial. Chacun boucle sur $a$, et l’on ajoute $p\xrightarrow{a}q$. Sur $a^m$, on peut rester en $p$ ou changer d’état à l’une des $m$ positions. Ainsi **le langage est $a^*$ et l’ensemble des mots ambigus est $aa^*$**, infini et privé du mot vide.

## Partie 2 — Test d’ambiguïté

### 2.1 — Une construction utile

### Q2.1

#### Solution

Notons $X=(1,1,0)$ et $Y=(2,2,0)$. Pour le bit un, posons $U=(1,2,1)$, $V=(2,1,1)$ et $Z=(2,2,1)$. **L’état initial est $X$ et le seul état final accessible est $Z$.** Voici tous les successeurs accessibles de $\widehat{\mathcal A}_1$.

| État | Sur $a$ | Sur $b$ |
|---|---|---|
| $X$ | $X$ | $X,Y,U,V$ |
| $Y$ | $Y$ | $Y$ |
| $U$ | $U$ | $U,Z$ |
| $V$ | $V$ | $V,Z$ |
| $Z$ | $Z$ | $Z$ |

$$
\boxed{L(\widehat{\mathcal A}_1)=\Sigma^*b\Sigma^*b\Sigma^*}
$$

### Q2.2

#### Solution

**(i)** Les deux coordonnées initiales sont dans $I$. Chacune des transitions de $T_1,T_2,T_3$ se projette sur deux transitions de $A$ de même étiquette. Ainsi **les deux projections sont des calculs de $A$ sur $w$**.

**(ii)** Au rang zéro, le bit est nul exactement quand les états initiaux coïncident. Depuis le bit zéro, $T_1$ le conserve pour deux destinations égales et $T_2$ le met à un pour deux destinations distinctes. Puis $T_3$ maintient le bit à un. Par récurrence, le bit est nul si et seulement si les deux suites d’états coïncident jusqu’au rang courant. Ainsi **$b_n=0$ si et seulement si $\mu=\mu'$**.

**(iii)** Si $\rho$ accepte, les deux premières composantes du dernier triplet appartiennent à $F$ par définition de $\widehat F$. **Les deux projections acceptent.**

**(iv)** Puisque $L(A)$ est non vide, choisissons un calcul acceptant de $A$ et dupliquons-le. Les triplets $(q_i,q_i,0)$ forment un calcul par $T_1$. **Ses projections acceptent, mais son bit final nul le fait rejeter.** Cette construction vaut pour tout mot accepté par $A$.

### Q2.3

#### Solution

Par Q2.2, tout calcul acceptant de $\widehat A$ fournit deux calculs acceptants distincts de $A$ sur le même mot.

Réciproquement, prenons deux tels calculs. À chaque rang, associons aux deux états le bit qui vaut un dès qu’une différence est apparue, rang courant compris. Le premier triplet est dans $\widehat I$. Tant que les calculs coïncident, on utilise $T_1$, puis $T_2$ à la première séparation si elle survient après le départ, et $T_3$ dès que le bit vaut un. Les états terminaux sont dans $F$ et le bit final vaut un. Le calcul construit accepte, d’où

$$
\boxed{L(\widehat A)=\operatorname{Amb}(A)}
$$

### 2.2 — L’algorithme

### Q2.4

#### Solution

Posons $m=|Q|$ et $t=|T|$. Chaque couple initial ordonné détermine exactement un bit, et chaque couple final ordonné est associé au bit un. Ainsi

$$
\begin{aligned}
|\widehat Q|&=2m^2\\
|\widehat I|&=|I|^2\\
|\widehat F|&=|F|^2
\end{aligned}
$$

Un couple ordonné de transitions de même lettre donne exactement une transition de $T_3$. Si ces transitions ont aussi la même source, le couple donne une transition de $T_1$ ou de $T_2$, selon que les destinations coïncident ou diffèrent. Toutes les transitions sont ainsi obtenues, donc

$$
\boxed{|\widehat T|\le 2t^2}
$$

### Q2.5

#### Solution

**(i)** On utilise des **listes d’adjacence** pour les deux automates. Une entrée indique la lettre et la destination. Les états de $A$ sont numérotés de $0$ à $m-1$. Le triplet $(p,q,b)$ a pour indice $2(mp+q)+b$.

On initialise les $2m^2$ listes vides. Pour chaque couple de $I^2$, le bit initial vaut un si les états sont distincts, zéro sinon. À chaque couple de $F^2$, on associe le bit un. On extrait des listes de $A$ un tableau des transitions. On construit les arcs comme suit.

```text
Pour chaque (p, x, r) du tableau
    Pour chaque (q, y, s) du tableau
        Si x = y
            Ajouter l’arc de (p, q, 1) vers (r, s, 1) sur x
            Si p = q
                Si r = s
                    Ajouter l’arc de (p, p, 0) vers (r, r, 0) sur x
                Sinon
                    Ajouter l’arc de (p, p, 0) vers (r, s, 1) sur x
```

Les trois ajouts correspondent respectivement à $T_3$, $T_1$ et $T_2$. Les coordonnées d’un arc restituent le couple qui l’a produit, donc aucun doublon n’est créé.

**(ii)** On pose $N=m+t+|I|+|F|$. Avec comparaison de lettres et insertion en tête en temps constant, le coût est en $O(m^2+|I|^2+|F|^2+t^2)$, donc **en $O(N^2)$**.

### Q2.6

#### Solution

On construit $\widehat A$ et on effectue un parcours en largeur à partir de tous ses états initiaux, marqués dès leur insertion dans la file. On répond **oui si et seulement si un état final est atteint**, éventuellement dès l’initialisation. En effet, l’existence d’un chemin acceptant équivaut par Q2.3 à celle d’un mot ambigu.

Chaque sommet est enfilé au plus une fois, chaque arc examiné au plus une fois. Avec un tableau booléen des états finaux, le parcours est linéaire en la taille de $\widehat A$. Construction comprise, le temps est **en $O(N^2)$**.

### 2.3 — Généralisation

### Q2.7

#### Solution

**(i)** Un calcul sur un mot de longueur $k$ est une suite de $k+1$ états. Par conséquent,

$$
\boxed{d_A(w)\le |Q|^{k+1}}
$$

**(ii)** Pour tout ensemble fini non vide $Q$, sur l’alphabet $\{a\}$, prenons tous les états initiaux et finaux, avec $T=Q\times\{a\}\times Q$. Sur $a^k$, toute suite de $k+1$ états est acceptante. **La borne est atteinte.**

### Q2.8

#### Solution

Soit $P$ l’ensemble des paires d’indices distincts de $1$ à $k$. On prend pour états les couples $(\mathbf q,D)$ de $Q^k\times\mathcal P(P)$. Notons $\Delta(\mathbf q)$ l’ensemble des paires dont les composantes dans $\mathbf q$ diffèrent.

- Les états initiaux sont $(\mathbf i,\Delta(\mathbf i))$ pour $\mathbf i\in I^k$.
- Sur une lettre, on suit simultanément une transition de cette lettre dans chacune des $k$ composantes. Si le nouveau $k$-uplet est $\mathbf r$, la nouvelle mémoire est $D\cup\Delta(\mathbf r)$.
- On accepte lorsque le $k$-uplet appartient à $F^k$ et que $D=P$.

Par récurrence, $D$ contient exactement les paires ayant déjà différé à au moins un rang. Un calcul acceptant fournit donc $k$ calculs acceptants deux à deux distincts. Réciproquement, on peut synchroniser $k$ tels calculs et la mise à jour imposée conduit à l’acceptation. L’automate étant fini, **$\operatorname{Amb}_{\ge k}(A)$ est régulier**.

### Q2.9

#### Solution

Le degré étant entier,

$$
\boxed{\operatorname{Amb}_k(A)=\operatorname{Amb}_{\ge k}(A)\setminus\operatorname{Amb}_{\ge k+1}(A)}
$$

Les deux langages de droite sont réguliers par Q2.8. Leur différence est l’intersection du premier avec le complémentaire du second. Par stabilité, **$\operatorname{Amb}_k(A)$ est régulier**.

## Partie 3 — Concision des automates non ambigus

On travaille sur $\Sigma=\{a,b\}$ avec $n\ge 1$. Un mot de $L_n$ a un $b$ en $n$-ième position à partir de la fin.

### Q3.1

#### Solution

**Automate non ambigu.** L’état initial est $0$ et le seul état final est $3$. Le tableau donne les ensembles de successeurs.

| État | Sur $a$ | Sur $b$ |
|---|---|---|
| $0$ | $\{0\}$ | $\{0,1\}$ |
| $1$ | $\{2\}$ | $\{2\}$ |
| $2$ | $\{3\}$ | $\{3\}$ |
| $3$ | $\varnothing$ | $\varnothing$ |

Pour accepter, il faut et il suffit de quitter $0$ sur un $b$ suivi d’exactement deux lettres. Cette position est unique.

**Automate déterministe complet.** Les huit états sont les triplets de $\Sigma^3$, l’état initial est $aaa$ et les états finaux sont les triplets commençant par $b$. Pour chaque lettre $t$,

$$
\delta(xyz,t)=yzt
$$

L’état contient les trois dernières lettres de $aaa\,w$ après lecture de $w$. Il commence par $b$ exactement pour les mots de $L_3$.

### Q3.2

#### Solution

Prenons les états $0,\ldots,n$, avec $0$ seul initial et $n$ seul final. L’état $0$ boucle sur les deux lettres et possède en outre l’arc $0\xrightarrow{b}1$. De chaque état $i$ entre $1$ et $n-1$, toute lettre mène à l’état suivant. L’état $n$ n’a aucune sortie.

Un calcul acceptant doit quitter $0$ sur un $b$ suivi de $n-1$ lettres. Réciproquement, si ce $b$ existe, boucler jusqu’à lui puis parcourir la chaîne donne l’unique calcul acceptant. **Cet automate à $n+1$ états est non ambigu et reconnaît $L_n$.**

### Q3.3

#### Solution

Prenons pour états les mots de $\Sigma^n$, pour état initial $a^n$ et pour états finaux ceux de $b\Sigma^{n-1}$. Pour toutes lettres $x,t$ et tout mot $u$ de longueur $n-1$, posons

$$
\boxed{\delta(xu,t)=ut}
$$

Chaque transition supprime la première lettre et ajoute la lettre lue. Par récurrence sur la longueur de $w$, l’état atteint est le suffixe de longueur $n$ de $a^nw$. Si $w$ est trop court, ce suffixe commence par $a$. Sinon, sa première lettre est la $n$-ième à partir de la fin de $w$. L’automate est **déterministe, complet, à $2^n$ états et reconnaît $L_n$**.

### Q3.4

#### Solution

La complétude et le déterminisme imposent exactement un état initial, donc un unique calcul sur $\varepsilon$. Si le calcul sur $u$ est unique, il se prolonge sur toute lettre $x$ d’une unique façon, et tout calcul sur $ux$ a ce préfixe. Par récurrence, **tout mot possède un unique calcul**, dont le dernier état peut ne pas être final.

### Q3.5

#### Solution

Si $w=w'$, Q3.4 donne le même état d’arrivée. Sinon, choisissons une position $i$ où les mots diffèrent, numérotée à partir de $1$ depuis la gauche. Ajoutons à chacun le suffixe $a^{i-1}$. Après la lettre choisie se trouvent désormais $n-i$ lettres du mot initial et $i-1$ lettres ajoutées, soit $n-1$ lettres.

Exactement un des deux mots prolongés appartient donc à $L_n$. Si $q_w$ et $q_{w'}$ coïncidaient, l’unique lecture du suffixe à partir de cet état donnerait la même décision. Ainsi **deux mots de longueur $n$ atteignent le même état si et seulement s’ils sont égaux**.

### Q3.6

#### Solution

Par Q3.5, l’application $w\mapsto q_w$ est injective sur $\Sigma^n$, de cardinal $2^n$. Avec Q3.3, on obtient **le minimum exact de $2^n$ états** pour un automate déterministe complet reconnaissant $L_n$.

## Partie 4 — Concision des automates ambigus

Un mot de $K_n$ contient au moins deux occurrences d’une même lettre de $\Sigma_n$.

### Q4.1

#### Solution

**(i)** Prenons **cinq états** $p,r_a,r_b,r_c,f$, avec $p$ seul initial et $f$ seul final. Les états $p$ et $f$ bouclent sur les trois lettres. Pour chaque lettre $x$, ajoutons les arcs $p\xrightarrow{x}r_x$ et $r_x\xrightarrow{x}f$. L’état $r_x$ boucle sur les deux autres lettres.

Atteindre $f$ exige deux occurrences de $x$. Réciproquement, en quittant $p$ à la première occurrence d’une lettre répétée, on atteint $f$ à la suivante.

**(ii)** Les **neuf états** sont les huit parties de $\{a,b,c\}$ et un état $f$ distinct. On part de $\varnothing$. Depuis une partie $S$, lire une lettre nouvelle $x$ mène à $S\cup\{x\}$. Une lettre déjà vue mène à $f$. Seul $f$ est final et il boucle sur toute lettre. Jusqu’à la première répétition, l’état est l’ensemble des lettres lues. Cet automate déterministe reconnaît donc $K_3$ sans ambiguïté.

### Q4.2

#### Solution

On prend $p$ seul initial et $f$ seul final. On ajoute un état $r_x$ par lettre $x$. Pour chaque lettre $y$, on définit les successeurs suivants.

| Source | Successeurs sur $y$ |
|---|---|
| $p$ | $p$ et $r_y$ |
| $r_x$ avec $x\ne y$ | $r_x$ |
| $r_y$ | $f$ |
| $f$ | $f$ |

Pour accepter, on doit choisir une occurrence en sortant de $p$, puis rencontrer à nouveau la même lettre. Toute lettre répétée permet ce choix et le reste du mot se lit dans $f$. **L’automate a $n+2$ états et reconnaît $K_n$.**

### Q4.3

#### Solution

Prenons les états de $\mathcal P(\Sigma_n)$ et un état supplémentaire $f$, seul final et absorbant. L’état initial est $\varnothing$. Depuis $S$, une lettre déjà dans $S$ mène à $f$. Toute autre lettre $x$ mène à $S\cup\{x\}$.

Par récurrence, après tout préfixe sans répétition, l’état est l’ensemble des lettres de ce préfixe. Dès la première répétition il vaut définitivement $f$. Cet automate déterministe est donc **non ambigu, reconnaît $K_n$ et possède $2^n+1$ états**. Les constructions de Q4.2 et Q4.3 reconnaissent aussi le langage vide pour $n=0$.

### Q4.4

#### Solution

On suppose désormais $n\ge 2$ et $A$ non ambigu reconnaissant $K_n$. Soit $q$ l’état commun aux deux coupures.

**(i)** Le début du calcul sur $uv$ lit $u$ jusqu’à $q$. La fin du calcul sur $u'v'$ lit $v'$ depuis $q$ jusqu’à un état final. Leur concaténation accepte $uv'$. L’autre raccord accepte $u'v$. **Les deux mots croisés appartiennent à $K_n$.**

**(ii)** Par non-ambiguïté, ces deux calculs sont les uniques calculs acceptants des mots croisés. Tous deux passent par $q$ à la coupure considérée. **Les quatre états de coupure sont donc égaux à $q$.**

### Q4.5

#### Solution

Posons $m=2^{n-1}$ et notons $t_0,\ldots,t_{m-1}$ les mots de l’étape précédente. Pour $0\le i<m$, on a $s_i=t_i$ et $s_{m+i}=t_i\alpha_n$.

Fixons $i,j$ entre $0$ et $m-1$. Dans les trois blocs où au moins un des deux mots est dans la première moitié, les lettres communes sont exactement celles de $t_i$ et $t_j$. On obtient donc

$$
\begin{aligned}
M_n[i,j]&=M_{n-1}[i,j]\\
M_n[i,m+j]&=M_{n-1}[i,j]\\
M_n[m+i,j]&=M_{n-1}[i,j]
\end{aligned}
$$

À la position $(m+i,m+j)$, les deux mots contiennent $\alpha_n$ et le coefficient vaut $1$. En notant $\mathbf 1_{n-1}$ la matrice de uns du sujet, on obtient

$$
\boxed{M_n=\begin{pmatrix}
M_{n-1}&M_{n-1}\\
M_{n-1}&\mathbf 1_{n-1}
\end{pmatrix}}
$$

### Q4.6

#### Solution

À chaque étape on ajoute au plus une fois une lettre encore absente. Par récurrence, aucun $s_i$ ne contient de répétition. Une répétition dans $s_i s_j$ correspond donc exactement à une lettre commune aux deux facteurs. **Le coefficient $M_n[i,j]$ vaut un si et seulement si $s_i s_j$ appartient à $K_n$.**

### Q4.7

#### Solution

Fixons la colonne $u_j$ de $M_n$. Pour chaque ligne $h$ telle que $s_hs_j$ soit accepté, relevons l’état de coupure $q_{s_h,s_j}$. Notons $C_j$ l’ensemble de ces états. Montrons que

$$
\boxed{u_j=\sum_{q\in C_j}v_q}
$$

À la ligne $i$, si $s_i s_j$ est accepté, son état de coupure appartient à $C_j$ et son vecteur contribue pour un.

Inversement, supposons qu’un état $q\in C_j$ contribue à la ligne $i$. Il existe alors une ligne $h$ telle que $q_{s_h,s_j}=q$. Il existe aussi une colonne $\ell$ telle que $q_{s_i,s_\ell}=q$. Par Q4.4, $s_i s_j$ est accepté et $q$ est son unique état de coupure. Ainsi la somme vaut exactement un sur les cases de valeur un et zéro ailleurs, par Q4.6.

Les colonnes sont donc dans l’espace engendré par les $v_q$. Réciproquement, chaque $v_q$ a sa coordonnée d’indice zéro nulle, car aucun $\varepsilon s_j$ n’est accepté. La preuve indépendante de Q4.8 montre que cet hyperplan est précisément l’espace des colonnes. **Les deux espaces engendrés sont égaux.**

### Q4.8

#### Solution

Posons $D_n=\mathbf 1_n-M_n$. La formule de Q4.5 donne

$$
D_n=\begin{pmatrix}
D_{n-1}&D_{n-1}\\
D_{n-1}&0
\end{pmatrix}
$$

La matrice $D_1=\begin{pmatrix}1&1\\1&0\end{pmatrix}$ est inversible. Si $D_{n-1}$ est inversible, un vecteur de blocs $X,Y$ du noyau de $D_n$ vérifie

$$
\begin{aligned}
D_{n-1}X&=0\\
D_{n-1}(X+Y)&=0
\end{aligned}
$$

Il vient successivement $X=0$ puis $Y=0$. Ainsi $D_n$ est inversible par récurrence.

Les colonnes de $\mathbf 1_n$ sont toutes égales au vecteur de uns. Celles de $D_n$ sont donc engendrées par ce vecteur et les colonnes de $M_n$. Par conséquent,

$$
2^n\le 1+\operatorname{rg}(M_n)
$$

La ligne d’indice zéro de $M_n$ est nulle, d’où la borne opposée et

$$
\boxed{\operatorname{rg}(M_n)=2^n-1}
$$

Les colonnes engendrent donc tout l’hyperplan des vecteurs de première coordonnée nulle.

### Q4.9

#### Solution

Supprimer les vecteurs nuls ne change pas l’espace engendré en Q4.7. Toute famille génératrice a au moins autant d’éléments que la dimension de cet espace. D’après Q4.8, **au moins $2^n-1$ états ont un vecteur non nul**.

### Q4.10

#### Solution

Si $v_q\ne 0$, un calcul acceptant sur un mot $s_i s_j$ passe par $q$ à la coupure. Si $q$ était initial, sa portion finale accepterait $s_j$. Si $q$ était final, sa portion initiale accepterait $s_i$. Or aucun de ces deux mots ne contient de répétition. Donc

$$
\boxed{q\notin I\cup F}
$$

### Q4.11

#### Solution

Le mot $\alpha_1\alpha_1$ est accepté, donc il existe un état initial et un état final. Ils sont distincts puisque $\varepsilon$ est refusé. Par Q4.10, ils s’ajoutent aux états de Q4.9. On obtient

$$
\boxed{|Q|\ge 2^n+1}
$$

Cette borne est atteinte par Q4.3.

## Bilan

Pour $L_n$, **$n+1$ états suffisent sans ambiguïté**, contre un minimum de **$2^n$** en déterministe complet. Pour $K_n$ avec $n\ge 2$, **$n+2$ états suffisent si l’ambiguïté est permise**. Sans ambiguïté, le minimum est de **$2^n+1$ états**. Le test d’ambiguïté lui-même prend un temps quadratique en la taille de la représentation par listes.
