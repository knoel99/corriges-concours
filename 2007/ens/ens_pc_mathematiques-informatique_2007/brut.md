# ENS PC — Mathématiques-informatique 2007 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures est commune aux ENS de Paris et Lyon en PC, groupe I. Les huit parties étudient les **groupes libres**. Après la construction par réduction de mots viennent le rang, la conjugaison, puis le calcul d’une base d’un sous-groupe à partir d’un graphe. La dernière partie donne deux représentations injectives, par des matrices et par des séries formelles.

On note $1$ le mot vide. Dans l’alphabet étendu $\widetilde A$, la lettre inverse de $c$ est notée $\bar c$. La juxtaposition désigne la concaténation des mots. Dans un groupe, on emploie aussi la notation multiplicative dès qu’il n’y a pas d’ambiguïté. Les algorithmes sont décrits par leurs principes, comme demandé.

## 1 — Préliminaires

### Q1.1.1

#### Solution

Posons $\psi=\varphi^{-1}$. Puisque $\varphi(1_M)=1_N$, on a $\psi(1_N)=1_M$. Pour $u,v\in N$, prenons leurs antécédents respectifs $x,y$. Alors

$$
\begin{aligned}
\psi(u\otimes v)&=\psi\bigl(\varphi(x\odot y)\bigr)\\
&=x\odot y\\
&=\psi(u)\odot\psi(v).
\end{aligned}
$$

Ainsi **la réciproque est un morphisme**.

### Q1.1.2

#### Solution

Les produits $xx^{-1}$ et $x^{-1}x$ valent tous deux $1_M$. Leurs images montrent que $\varphi(x^{-1})$ est un inverse bilatère de $\varphi(x)$. Par unicité,

$$\boxed{\varphi(x^{-1})=\varphi(x)^{-1}.}$$

### Q1.2.1

#### Solution

Le produit vide fournit $1_M$ et les produits à un facteur donnent les éléments de $R$. Par associativité, juxtaposer deux listes de facteurs multiplie leurs produits. Ainsi $R^*$ est un sous-monoïde contenant $R$.

Tout sous-monoïde contenant $R$ contient le neutre puis, par récurrence sur le nombre de facteurs, chaque produit fini d’éléments de $R$. Il contient donc $R^*$. **C’est le plus petit sous-monoïde contenant $R$.**

### Q1.2.2

#### Solution

Posons $S=R\cup R^{-1}$. Le sous-monoïde $S^*$ est stable par inversion, car $S$ l’est et

$$(s_1\cdots s_k)^{-1}=s_k^{-1}\cdots s_1^{-1}.$$

L’inverse du produit vide est encore le neutre. Tout sous-groupe contenant $R$ contient $S$, donc $S^*$ par Q1.2.1. Ainsi

$$\boxed{\langle R\rangle=(R\cup R^{-1})^*.}$$

## 2 — Mots réduits

### Q2.1

#### Solution

Chaque suppression d’un facteur $c\bar c$ diminue la longueur de deux. En effectuant des suppressions tant qu’il en existe, on atteint donc un mot réduit après au plus $\lfloor |u|/2\rfloor$ étapes.

Dans le mot proposé, les parenthèses isolent trois facteurs qui se réduisent au mot vide, chacun du centre vers les extrémités.

$$u=a(b\bar a a\bar b)\bar b(aab\bar b\bar a\bar a)a(ab\bar b\bar a)ab.$$

Après sept suppressions, il reste le mot réduit

$$\boxed{v=a\bar b aab.}$$

### Q2.2

#### Solution

Si les deux suppressions portent sur le même couple, on prend $z=x$. Si les couples sont disjoints, on supprime dans chaque résultat le couple restant. On obtient le même mot $z$ puisque les lettres conservées sont les mêmes, dans le même ordre.

Enfin, deux couples distincts qui se chevauchent forment un facteur $c\bar c c$. Les deux suppressions le remplacent par $c$, donc $x=y$. Dans tous les cas, **on rejoint un même mot en au plus une étape de chaque côté**.

### Q2.3

#### Solution

L’existence résulte de Q2.1. Montrons l’unicité par récurrence forte sur la longueur. Si $u$ est réduit, ce qui inclut les longueurs zéro et un, seule la suite vide de suppressions est possible.

Sinon, considérons deux réductions aboutissant à des mots réduits et notons $x,y$ les résultats de leurs premiers pas. Par Q2.2, ils se réduisent tous deux en un mot $z$. Réduisons $z$ jusqu’à un mot réduit $t$.

Par l’hypothèse de récurrence appliquée à $x$, la première réduction finit en $t$. Il en va de même pour la seconde en appliquant l’hypothèse à $y$. **Le mot réduit obtenu est unique.** On le note $\rho(u)$.

### Q2.4

#### Solution

On lit $u$ de gauche à droite avec une pile initialement vide. À la lecture de $c$, on dépile si le sommet est $\bar c$. Dans tous les autres cas, on empile $c$.

Après chaque lecture, la pile lue du bas vers le haut est la réduction du préfixe lu. En effet, une fois le préfixe précédent réduit, la seule suppression nouvelle possible se situe à la jonction avec $c$. Si elle a lieu, il reste un préfixe du mot réduit précédent, donc un mot réduit. L’invariant, vrai à l’initialisation, donne $\rho(u)$ à la fin par Q2.3.

Chaque lettre coûte un temps constant. Pour $n=|u|$, le **temps est $\Theta(n)$ et la pile occupe au plus $n$ cases**. Sur l’entrée $a^n$, changer une seule lettre en $\bar a$ modifie la réponse. Toute méthode exacte doit donc inspecter chaque position dans le pire cas.

## 3 — Groupes libres

### Q3.1

#### Solution

Une réduction reste possible entre un préfixe et un suffixe inchangés. Dans le mot $pqr$, on peut donc réduire le facteur $q$ en premier. L’unicité de la réduction finale donne

$$\rho\bigl(p\,\rho(q)\,r\bigr)=\rho(pqr).$$

Pour l’identité demandée sur des mots quelconques, on utilise la même formule $u\odot v=\rho(uv)$ que sur les mots réduits. En réduisant d’abord le suffixe ou le préfixe, on obtient

$$
\begin{aligned}
u\odot(v\odot w)&=\rho(uvw),\\
(u\odot v)\odot w&=\rho(uvw).
\end{aligned}
$$

La loi est donc associative sur $F(A)$, où le mot vide est neutre. Si $u$ est réduit, $\bar u$ l’est aussi, car un couple inverse dans l’un en donnerait un dans l’autre. Les mots $u\bar u$ et $\bar u u$ se réduisent entièrement par le centre. **Ainsi $F(A)$ est un groupe** et

$$\boxed{u^{-1}=\bar u.}$$

### Q3.2

#### Solution

Supposons que $A$ contienne deux lettres distinctes $a,b$. Les mots $ab$ et $ba$ sont alors réduits et différents. Si $A$ se réduit à une lettre $a$, tout mot réduit est une puissance entière de $a$, car un changement de signe créerait un couple inverse. Ces puissances commutent. L’alphabet étant non vide, **le groupe est commutatif exactement lorsque $|A|=1$.**

### Q3.3

#### Solution

Prolongeons $\varphi$ aux lettres inverses par $\widetilde\varphi(\bar a)=\varphi(a)^{-1}$ et gardons les valeurs initiales sur $A$. Évaluons un mot par le produit ordonné

$$P(c_1\cdots c_m)=\widetilde\varphi(c_1)\cdots\widetilde\varphi(c_m),$$

avec $P(1)=1_G$. Une suppression retire deux facteurs inverses, donc $P(\rho(u))=P(u)$. La restriction $\varphi_F$ de $P$ aux mots réduits vérifie alors

$$
\begin{aligned}
\varphi_F(u\odot v)&=P(uv)\\
&=\varphi_F(u)\varphi_F(v).
\end{aligned}
$$

Elle prolonge $\varphi$. Tout prolongement morphique a les mêmes valeurs sur les lettres inverses par Q1.1.2, donc sur leurs produits. **Le prolongement existe et il est unique.**

### Q3.4

#### Solution

Prenons une bijection $f$ de $A$ sur $B$. Notons $g$ sa réciproque. Les composées des morphismes induits $f_F$ et $g_F$ fixent chacune les lettres de leur alphabet de départ. Par unicité en Q3.3, ce sont les identités. Ainsi

$$\boxed{F(A)\simeq F(B).}$$

## 4 — Rang d’un groupe libre

### Q4.1

#### Solution

L’inclusion de $A$ dans $F(A)$ induit l’identité par Q3.3, donc **$A$ est une base**. Donnons-nous deux bijections $\varphi$ et $\psi$ sur $X$. Notons $B$ et $C$ leurs alphabets de départ respectifs. La bijection $f=\psi^{-1}\circ\varphi$ induit un isomorphisme de $F(B)$ sur $F(C)$ par Q3.4. Les deux membres de l’égalité suivante coïncident sur $B$, donc partout par Q3.3.

$$\varphi_F=\psi_F\circ f_F.$$

Ainsi $\varphi_F$ est un isomorphisme exactement quand $\psi_F$ en est un. **La propriété ne dépend que de $X$.**

### Q4.2.1

#### Solution

Comme $x=aba^{-1}$ et $y=ab$, on a $xa=y$. En remplaçant ensuite $a$ dans $b=a^{-1}y$, on trouve

$$\boxed{a=x^{-1}y}$$

$$\boxed{b=y^{-1}xy.}$$

Considérons le morphisme $f$ de $F(\{c,d\})$ dans $F(\{a,b\})$ induit par ces deux mots. On impose $f(c)=x$ et $f(d)=y$. Définissons en sens inverse le morphisme $g$ par

$$
\begin{aligned}
g(a)&=c^{-1}d,\\
g(b)&=d^{-1}cd.
\end{aligned}
$$

Les expressions obtenues montrent que $f\circ g$ fixe $a,b$. Réciproquement,

$$
\begin{aligned}
g(y)&=(c^{-1}d)(d^{-1}cd)\\
&=d,\\
g(x)&=g(y)g(a)^{-1}\\
&=c.
\end{aligned}
$$

Les deux compositions sont donc les identités par Q3.3. **La paire $\{ab\bar a,ab\}$ est une base.**

### Q4.2.2

#### Solution

Considérons le morphisme $\ell$ de $F(A)$ vers $(\mathbb Z,+)$ défini par les valeurs suivantes sur les générateurs.

$$
\begin{aligned}
\ell(a)&=1,\\
\ell(b)&=0.
\end{aligned}
$$

Il compte les occurrences signées de $a$. Les images des générateurs sont $\varphi_F(c)=ab\bar a\bar b$ et $\varphi_F(d)=b\bar a\bar b a$. Chacune contient un $a$ et un $\bar a$. Ainsi $\ell\circ\varphi_F$ est nul sur les générateurs, donc partout. L’image de $\varphi_F$ ne contient pas $a$. Le morphisme n’est pas surjectif et **la paire proposée n’est pas une base**.

### Q4.3.1

#### Solution

Pour chaque lettre $a$ de $A$, imposons

$$\widehat\varphi\bigl(\sigma(a)\bigr)=\rho_F\bigl(\varphi(a)\bigr).$$

Les $\sigma(a)$ formant une base de $V(A)$, ceci définit une unique application linéaire à valeurs dans $V(B)$. Cette application est additive. Les deux morphismes de $F(A)$ dans le groupe additif de $V(B)$ ainsi obtenus coïncident sur $A$. Par Q3.3,

$$\boxed{\rho_F\circ\varphi=\widehat\varphi\circ\sigma_F.}$$

### Q4.3.2

#### Solution

Supposons $\varphi$ surjectif. Pour chaque $b\in B$, il existe $u\in F(A)$ tel que $\varphi(u)=b$. D’après Q4.3.1,

$$\widehat\varphi\bigl(\sigma_F(u)\bigr)=\rho(b).$$

L’image de $\widehat\varphi$ contient la base $E_B$, donc tout $V(B)$. La surjectivité linéaire donne $\dim V(B)\leq\dim V(A)$, soit

$$\boxed{|B|\leq |A|.}$$

### Q4.3.3

#### Solution

Soit $X$ une base de $F(A)$. Par définition, il existe un isomorphisme de $F(B)$ sur $F(A)$ avec $|B|=|X|$. Q4.3.2 appliquée à cet isomorphisme puis à son inverse donne les deux inégalités opposées entre les cardinaux de $A$ et $B$. Ainsi **toute base a pour cardinal $|A|$**.

### Q4.4.1

#### Solution

Le morphisme est défini par $\varphi(c_i)=a^ib a^{-i}$. Dans une puissance positive de ce mot, les facteurs $a^{-i}a^i$ intermédiaires s’annulent. L’inverse du conjugué est $a^ib^{-1}a^{-i}$, ce qui donne le cas négatif par le même calcul. Pour tout entier non nul $k$,

$$\boxed{\varphi(c_i^k)=a^i b^k\bar a^{\,i}.}$$

### Q4.4.2

#### Solution

Écrivons un mot réduit non vide par blocs maximaux

$$w=c_{i_1}^{k_1}\cdots c_{i_m}^{k_m},$$

où les exposants sont non nuls et deux indices voisins sont distincts. Regroupons les puissances de $a$ aux jonctions. D’après Q4.4.1, on obtient

$$\varphi(w)=a^{i_1}b^{k_1}\left(\prod_{j\in J}a^{i_j-i_{j-1}}b^{k_j}\right)a^{-i_m},$$

où $J$ est la liste croissante des entiers de $2$ à $m$. Cette liste est vide si $m=1$.

Tous les exposants intermédiaires de $a$ sont non nuls. Les blocs de $b$ restent donc séparés et l’expression est réduite et non vide. Seul le neutre a pour image le neutre, donc **$\varphi$ est injectif**.

### Q4.4.3

#### Solution

Pour chaque $n\geq 1$, l’image de $\varphi$ est le sous-groupe

$$H_n=\bigl\langle a^ib a^{-i}\mid i\in\{1,\ldots,n\}\bigr\rangle.$$

Par Q4.4.2, il est isomorphe à $F(C)$, donc libre de rang $n$. En transportant ces sous-groupes par un isomorphisme de $F(\{a,b\})$ sur un groupe libre de rang deux, on obtient **tous les rangs finis strictement positifs**. Si l’on admet le rang zéro, il correspond au sous-groupe trivial.

## 5 — Mots cycliquement réduits et conjugaison

### Q5.1

#### Solution

Tant que les deux lettres extrêmes du mot réduit sont inverses, on les retire. Le facteur restant est réduit. Sa longueur décroît de deux à chaque retrait, jusqu’à l’obtention d’un mot cycliquement réduit. En notant $v$ ce facteur et $w$ le suffixe retiré, lu dans l’ordre initial, on a la factorisation littérale

$$\boxed{u=\bar w v w.}$$

Dès que $w$ est non vide, les extrémités de $u$ sont inverses et imposent la dernière lettre de $w$. Réciproquement, si les extrémités sont inverses, on ne peut s’arrêter car le facteur central doit être cycliquement réduit. Chaque retrait et l’arrêt sont donc forcés. Le mot vide donne uniquement deux facteurs $v,w$ vides.

Si $u$ est non vide, $v$ est non vide aussi, sinon $\bar w w$ contiendrait un couple inverse. Pour tout $n>0$, la réduction de la concaténation de $n$ copies de $u$ donne

$$\rho(u^n)=\bar w v^n w.$$

Les jonctions extérieures sont celles de $u$ et les jonctions entre copies de $v$ sont réduites. Ce mot est non vide. **Aucun élément différent du neutre n’a de puissance strictement positive égale au neutre.**

### Q5.2

#### Solution

La conjugaison par $1$ fixe $u$. Si $v=w^{-1}uw$, alors $u=wvw^{-1}$, ce qui donne la symétrie. Si de plus $t=z^{-1}vz$, alors

$$t=(wz)^{-1}u(wz).$$

La relation est donc réflexive, symétrique et transitive. **C’est une relation d’équivalence.**

### Q5.3

#### Solution

Si $u=rs$ et $v=sr$ comme mots, on a $v=r^{-1}ur$ dans le groupe.

Réciproquement, supposons $v=w^{-1}uw$ avec $w$ réduit. Raisonnons par récurrence sur sa longueur. Pour $w=1$, les mots sont égaux. Sinon, écrivons $w=ct$ avec $c$ une lettre. Si aucune suppression n’est possible aux deux jonctions avec $u$ dans $\bar t\bar c uct$, ce mot est réduit et ses extrémités sont inverses, ce qui contredit la réduction cyclique de $v$.

Deux cas sont donc possibles.

- Si $u=cu_1$, la réduction de $\bar c u c$ donne $u_1c$.
- Si $u=u_1\bar c$, elle donne $\bar c u_1$.

Dans les deux cas, on a une rotation $u'$ de $u$, encore cycliquement réduite puisque les voisinages sur le cercle sont conservés. Le conjugateur restant $t$ est plus court et $v=t^{-1}u't$. Par récurrence, $v$ est une rotation de $u'$, donc de $u$. **Les conjugués cycliquement réduits non vides sont exactement les rotations du mot.**

### Q5.4

#### Solution

On extrait les facteurs centraux cycliquement réduits $v,v'$ de $u,u'$ par Q5.1. Chaque mot est conjugué à son facteur central. Par Q5.2, il suffit de comparer ces deux facteurs.

Si les longueurs diffèrent, on répond non. Si les deux facteurs sont vides, on répond oui. À longueur commune $m>0$, **on accepte si et seulement si $v'$ apparaît dans $vv$**.

En effet, les facteurs de longueur $m$ commençant aux $m$ premières positions sont précisément les rotations de $v$. La dernière position possible répète $v$. Q5.3 conclut. Une comparaison directe à chaque décalage coûte au plus $O(m^2)$ après l’extraction linéaire.

## 6 — Groupe fondamental d’un graphe

Dans un $A$-graphe, on peut parcourir une arête en sens inverse en lisant la lettre barrée. On note $\lambda(p)$ l’étiquette d’un chemin $p$. Le graphe de cette partie est réduit.

### Q6.1

#### Solution

Pour chaque sommet et chaque lettre de $\widetilde A$, il y a au plus un départ portant cette lettre dans $\widetilde E$. Pour une lettre barrée, c’est l’unicité de l’arrivée portant la lettre correspondante dans $E$.

Un aller-retour immédiat produit deux lettres inverses. Réciproquement, supposons que l’on vienne de parcourir $e$ en lisant $c$. L’arête $\bar e$ est l’unique départ possible portant $\bar c$. Deux lettres inverses successives imposent donc un aller-retour. **Un chemin est réduit si et seulement si son étiquette l’est.**

### Q6.2

#### Solution

À chaque suppression de deux lettres inverses dans $x$ correspond, par Q6.1, la suppression d’un aller-retour. Celle-ci conserve les sommets initial et final. En poursuivant jusqu’au mot réduit, on obtient **un chemin de $s$ à $t$ d’étiquette $\rho(x)$**, réduit par Q6.1.

### Q6.3

#### Solution

Le chemin vide en $s_0$ fournit $1$. Le parcours inverse d’un chemin fermé réduit d’étiquette $x$ est réduit et porte $\bar x$. Enfin, en concaténant deux chemins fermés en $s_0$ d’étiquettes $x,y$, puis en appliquant Q6.2, on obtient un chemin fermé réduit d’étiquette $x\odot y$. Ainsi **$G(\Gamma,s_0)$ est un sous-groupe de $F(A)$.**

### Q6.4

#### Solution

Dans une forêt, il existe au plus un chemin réduit de $s_0$ à lui-même. Le chemin vide en est un, donc

$$\boxed{G(\Gamma,s_0)=\{1\}.}$$

### Q6.5

#### Solution

On marque $s_0$, puis on explore en largeur les sommets marqués, en examinant les arêtes dans les deux sens. À chaque première découverte d’un sommet, on le marque, on l’ajoute à la file et on conserve l’arête de découverte dans son orientation d’origine.

Partant de l’arbre à un sommet, on ajoute à chaque fois une feuille. Un chemin réduit ne peut avoir cette feuille comme sommet intérieur, puisqu’il devrait y faire demi-tour. Les anciens chemins réduits restent donc uniques et les chemins vers la feuille sont imposés par son unique arête.

La connexité assure que tout sommet sera découvert. On a construit **un sous-arbre couvrant $T$ à $|V|-1$ arêtes** en temps $O(|V|+|E|)$ avec des listes d’incidence.

### Q6.6

#### Solution

Dans l’arbre couvrant, notons $x_s$ l’étiquette du chemin réduit de $s_0$ à $s$. Soit $f=(s,c,t)$ un pas de $\widetilde E$. Depuis la racine, on rejoint $s$ dans l’arbre, on parcourt $f$ puis on revient par l’arbre. L’étiquette réduite de ce lacet est

$$B(f)=\rho(x_s c\bar x_t).$$

Pour un pas de l’arbre, ce lacet reste dans $T$, donc $B(f)=1$ par Q6.2 et Q6.4. Pour $e\in E\setminus E_T$, le lacet est réduit, car ses deux jonctions avec $e$ ne peuvent être des retours immédiats. Ainsi $B(e)=b_e$ et $B(\bar e)=\bar b_e$.

Soit $p=f_1\cdots f_k$ un chemin fermé en $s_0$. À chaque jonction, le facteur $\bar x_t$ est suivi de $x_t$. Aux extrémités, on a $x_{s_0}=1$. Dans le groupe,

$$B(f_1)\cdots B(f_k)=\rho\bigl(\lambda(p)\bigr).$$

Pour un chemin réduit, le membre de droite est son étiquette. En ôtant les facteurs neutres, on obtient **un produit de $b_e$ et de leurs inverses**.

### Q6.7

#### Solution

Supposons d’abord qu’il existe des arêtes hors arbre. Prenons une lettre $z_e$ par arête de $E\setminus E_T$ et notons $D$ l’ensemble de ces lettres. Par Q3.3, on définit un morphisme $\Phi$ de $F(D)$ dans $G(\Gamma,s_0)$ en imposant l’image de chaque lettre. On prend $\Phi(z_e)=b_e$. Par Q6.6, ce morphisme est surjectif.

À un élément de $G(\Gamma,s_0)$ correspond un unique chemin réduit fermé en $s_0$, par unicité du départ pour chaque lettre. Oublions les pas dans l’arbre. Écrivons $z_e$ pour un passage par $e$ et $\bar z_e$ pour un passage inverse, puis réduisons le mot obtenu. On définit ainsi une application $\Psi$ vers $F(D)$.

Pour multiplier deux éléments, on concatène leurs chemins puis on efface les allers-retours. Un aller-retour dans l’arbre ne contribue pas à la lecture. Hors de l’arbre, il contribue par deux lettres inverses consécutives. La réduction de la lecture est inchangée. Ainsi $\Psi$ est un morphisme. Puisque $\Psi(b_e)=z_e$, la composée $\Psi\circ\Phi$ est l’identité par Q3.3. D’où l’injectivité de $\Phi$ et

$$\boxed{G(\Gamma,s_0)\simeq F(D).}$$

**Les $b_e$ forment une base** de rang

$$
\begin{aligned}
r&=|E\setminus E_T|\\
&=|E|-|V|+1.
\end{aligned}
$$

Si le graphe est un arbre, Q6.4 donne le groupe trivial. Pour inclure ce cas, on étend la définition initiale aux alphabets vides en posant $F(\varnothing)=\{1\}$, de base vide et de rang nul.

## 7 — Sous-groupes d’un groupe libre

Pour un graphe pointé $\mathcal A$, le langage $L(\mathcal A)$ comprend les étiquettes de tous les chemins fermés au point de base, même non réduits.

### Q7.1

#### Solution

La fusion envoie tout chemin fermé au point de base de $\mathcal A$ sur un chemin fermé au point de base de $\mathcal B$ de même étiquette. Elle donne

$$\boxed{L(\mathcal A)\subseteq L(\mathcal B).}$$

Réciproquement, choisissons dans $\mathcal A$ un antécédent de chaque pas d’un chemin fermé de $\mathcal B$. Un défaut de raccord ne peut se produire qu’entre les deux sommets fusionnés $v,v'$. On les relie dans un sens ou dans l’autre en passant par le sommet commun $u$.

- Pour deux arêtes de même départ, le détour lit $\bar a a$.
- Pour deux arêtes de même arrivée, il lit $a\bar a$.

On fait aussi ces raccords au départ et au retour en $s_0$ si nécessaire. Le chemin obtenu est fermé en $s_0$ et les facteurs insérés se réduisent à $1$. Le chemin vide se relève directement. Ainsi chaque étiquette de $\mathcal B$ a même réduction qu’une étiquette de $\mathcal A$, d’où

$$\boxed{\rho\bigl(L(\mathcal A)\bigr)=\rho\bigl(L(\mathcal B)\bigr).}$$

### Q7.2

#### Solution

Construisons un bouquet de chemins fermés de sommet commun $s_0$. Pour chaque $h_i$ non vide de longueur $m$, on réserve $m-1$ sommets intérieurs distincts, propres à ce chemin. On oriente une arête étiquetée $a$ dans le sens du parcours pour lire $a$, en sens opposé pour lire $\bar a$.

Les boucles identiques de longueur un sont conservées une seule fois. Si $m=2$, les deux arêtes du chemin sont distinctes, car reprendre la même en sens inverse contredirait la réduction de $h_i$.

Chaque produit des $h_i$ et de leurs inverses se lit avant réduction en parcourant les chemins dans les deux sens. Inversement, dans une marche fermée du bouquet, supprimons les retours immédiats sur une même arête. Ces suppressions préservent la réduction de l’étiquette.

Entre deux visites à $s_0$, chaque sommet intérieur n’offre alors qu’une continuation, car il a deux arêtes incidentes. On parcourt donc un chemin entier dans un sens ou dans l’autre. Pour la paire initiale $\mathcal A$, on a bien

$$G=\rho\bigl(L(\mathcal A)\bigr).$$

Chaque fusion diminue le nombre de sommets d’une unité et préserve la connexité. On aboutit à une paire réduite $(\Delta,t_0)$. Par Q7.1 puis Q6.1 et Q6.2,

$$
\begin{aligned}
G&=\rho\bigl(L((\Delta,t_0))\bigr)\\
&=G(\Delta,t_0).
\end{aligned}
$$

D’après Q6.7, **tout sous-groupe engendré par un nombre fini d’éléments est libre**, avec la convention du rang nul si tous les générateurs sont vides.

### Q7.3

#### Solution

Soit $N$ la somme des longueurs des $n$ mots fournis. Le bouquet de Q7.2 a au plus $N+1$ sommets et $N$ arêtes. On numérote les sommets et les lettres rencontrées. Même par recherche séquentielle, la numérotation des lettres coûte au plus $O(n+N^2)$, avec un test d’égalité de lettres en temps constant.

Pour trouver une fusion, on groupe les pas de $\widetilde E$ par sommet de départ. Pour chaque sommet, une table indexée par lettre signée retient la première destination rencontrée. Une destination différente pour la même lettre déclenche la fusion. On ne réinitialise entre deux sommets que les cases utilisées.

On remplace partout le sommet absorbé par l’autre, y compris au point de base, et on recommence. Les copies d’un même pas peuvent être ignorées pendant les recherches et éliminées au dernier balayage.

Un tableau de listes indexé par sommet permet de regrouper les pas en un seul parcours. Chaque balayage et chaque mise à jour coûtent donc $O(N+1)$. Il y a au plus $N$ fusions.

Une fois le graphe réduit, on calcule l’arbre couvrant de Q6.5 en mémorisant les parents et les lettres. Pour chaque arête hors arbre $e=(s,a,t)$, on écrit **le mot $x_s a\bar x_t$** en suivant les chaînes de parents. Q7.2 et Q6.7 garantissent que la liste obtenue est une base.

Il y a au plus $N$ mots à écrire, chacun de longueur au plus $2N+1$. Le coût total, écriture comprise, est donc

$$\boxed{O(n+N^2)\ \text{en temps}.}$$

L’espace auxiliaire est $O(N+1)$ hors entrée et sortie, en produisant les mots un à un. Pour $N=0$, la liste rendue est vide.

## 8 — Représentations des groupes libres

### Q8.1

#### Solution

Les matrices

$$\alpha=\begin{pmatrix}1&2\\0&1\end{pmatrix}$$

et

$$\beta=\begin{pmatrix}1&0\\2&1\end{pmatrix}$$

sont de déterminant un. Par Q3.3, elles définissent un morphisme $\varphi$ de $F(\{a,b\})$ vers $\mathrm{GL}_2(\mathbb R)$. On a $\varphi(a)=\alpha$ et $\varphi(b)=\beta$.

Posons $M_c=\varphi(c)$ et notons $D_c$ l’intérieur de la région $Y_c$ de la figure 2. Dans $D_a$ et $D_{\bar a}$, on a $|x|>|y|$, avec des coordonnées respectivement de même signe strict ou de signes opposés. Dans $D_b$ et $D_{\bar b}$, on a $|y|>|x|$ avec les mêmes conditions de signe respectives. Ces quatre ouverts non vides sont deux à deux disjoints.

Montrons que, pour $d\ne\bar c$,

$$M_c(D_d)\subseteq D_c.$$

Pour $c=a$, on transforme $(x,y)$ en $(x+2y,y)$. Sur $D_a$, les coordonnées ont même signe et la première augmente en valeur absolue. Sur $D_b$ ou $D_{\bar b}$, on a $|x|<|y|$. Ainsi $x+2y$ a le signe de $y$ et

$$
\begin{aligned}
|x+2y|&\geq 2|y|-|x|\\
&>|y|.
\end{aligned}
$$

L’image est bien dans $D_a$. La réflexion qui change le signe de $y$ conjugue $\alpha$ en $\alpha^{-1}$ et échange chaque région avec celle de la lettre inverse. L’échange des coordonnées conjugue $\alpha$ en $\beta$. Il permute les régions de $a$ et de $b$ ainsi que celles de leurs inverses. Cela établit les trois autres cas.

Considérons un mot réduit non vide $w=c_1\cdots c_m$. Choisissons une lettre $d$ distincte de $\bar c_m$ et de $c_1$. En appliquant les matrices de droite à gauche, chaque étape est autorisée par la réduction du mot. On obtient

$$\varphi(w)(D_d)\subseteq D_{c_1}.$$

Ces deux domaines de départ et d’arrivée sont disjoints. Ainsi $\varphi(w)$ n’est pas l’identité. **Le morphisme $\varphi$ est injectif.**

### Q8.2

#### Solution

Considérons la série formelle

$$S=1-a+a^2-a^3+\cdots.$$

Dans chacun des produits $(1+a)S$ et $S(1+a)$, le coefficient constant est un. Pour $k\geq 1$, le coefficient de $a^k$ vaut $(-1)^k+(-1)^{k-1}$, donc zéro. Tous les autres coefficients sont nuls. Ainsi **$1+a$ appartient à $U(A)$** et

$$\boxed{(1+a)^{-1}=1-a+a^2-a^3+\cdots.}$$

### Q8.3

#### Solution

Par Q8.2 et Q3.3, le choix $\varphi(a)=1+a$ pour chaque lettre induit un morphisme à valeurs dans $U(A)$. Écrivons un mot réduit non vide en blocs maximaux

$$w=c_1^{n_1}\cdots c_r^{n_r},$$

où les $c_i$ sont dans $A$, deux voisins sont distincts et chaque $n_i$ est un entier non nul.

Le facteur $(1+c_i)^{n_i}$ ne contient que des puissances de $c_i$. Il a pour terme constant $1$ et pour coefficient de $c_i$ l’entier $n_i$. En effet, dans un produit de séries de terme constant un, les coefficients d’une lettre s’ajoutent. La série inverse de Q8.2 apporte $-1$ par facteur pour un exposant négatif.

Le mot $c_1\cdots c_r$ ne contient pas deux lettres identiques consécutives. Aucun facteur ne peut donc lui fournir deux lettres ou plus. Comme sa longueur est $r$, chacun des $r$ facteurs doit fournir exactement une lettre. Son coefficient est ainsi

$$\boxed{\bigl(\varphi(w)\bigr)_{c_1\cdots c_r}=n_1\cdots n_r.}$$

Ce produit est non nul, tandis que la série unité a un coefficient nul sur tout mot non vide. Le noyau est donc trivial et **$\varphi$ est injectif**.

## Bilan

La réduction fournit un représentant unique de chaque élément du groupe libre. La conjugaison se décide par rotation des parties cycliquement réduites. Le rang est invariant par isomorphisme, mais un groupe libre de rang deux contient des sous-groupes libres de tout rang fini positif.

Pour un sous-groupe donné par une liste finie de générateurs, les fusions préservent les étiquettes réduites des lacets. Dans le graphe réduit obtenu, chaque arête hors de l’arbre couvrant fournit un élément de base. Enfin, un mot non trivial se détecte par le déplacement d’une région du plan en rang deux, ou par un coefficient de série formelle en rang quelconque.
