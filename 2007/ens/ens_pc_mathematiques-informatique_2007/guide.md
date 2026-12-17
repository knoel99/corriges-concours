# ENS PC — Mathématiques-informatique 2007 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de PC, groupe I, est commune aux ENS de Paris et Lyon. Elle dure **quatre heures**. Les 38 questions et sous-questions développent la théorie des **groupes libres** à partir de la seule opération d’effacement de deux lettres inverses voisines. Le sujet fournit les définitions et demande de décrire les principes des algorithmes en prose.

- Les parties 1 à 3 construisent le groupe. La récurrence de Q2.3 et le prolongement de Q3.3 seront réutilisés jusqu’à la fin.
- Les parties 4 et 5 comparent des bases puis donnent un critère pour décider si deux mots sont conjugués. L’algèbre linéaire intervient en Q4.3.
- Les parties 6 et 7 forment le passage le plus long. Les parcours d’arbres et les fusions de sommets permettent de calculer une base d’un sous-groupe.
- La partie 8 utilise des matrices puis des séries formelles. On peut l’aborder dès que l’on sait prolonger un choix d’images des lettres.

**Gestion du temps.** Un découpage possible réserve 50 minutes aux trois premières parties, 60 minutes aux parties 4 et 5, 85 minutes aux graphes, 35 minutes aux représentations et 10 minutes à la relecture. En cas de blocage sur Q5.3 ou Q6.7, on peut admettre le résultat annoncé et reprendre à la question suivante. Q6.1 à Q6.4 et Q8.2 sont de bonnes occasions de repartir des définitions.

**Notations.** On note $1$ le mot vide. Pour une lettre $c$ de l’alphabet étendu $\widetilde A$, on désigne sa lettre inverse par $\bar c$. La juxtaposition sert à concaténer les mots. Dans un groupe, on utilise aussi la notation multiplicative lorsque le contexte précise la loi.

## 1 — Préliminaires

On vérifie d’abord les propriétés qui permettront d’effectuer des calculs sur des générateurs.

**Rappel de cours.** Dans un monoïde, la loi est associative et admet un neutre. Un morphisme de monoïdes doit préserver le produit et le neutre. Dans un groupe, tout élément possède en outre un inverse bilatère. Si $y$ est inverse à gauche de $x$ et $z$ inverse à droite, alors

$$
\begin{aligned}
y&=y(xz)\\
&=(yx)z\\
&=z.
\end{aligned}
$$

L’inverse bilatère est donc unique.

### Q1.1.1

> [!INDICATION]
> Revenir aux deux exigences de la définition d’un morphisme. Pour tester le produit dans $N$, nommer les antécédents des deux facteurs.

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

> [!METHODE]
> Pour établir une identité qui fait intervenir une réciproque, on peut aussi appliquer la bijection directe aux deux membres. L’injectivité autorise ensuite à revenir à l’identité cherchée.

### Q1.1.2

> [!INDICATION]
> Quelles égalités caractérisent l’inverse de $x$ ? Leur appliquer le morphisme.

#### Solution

Les produits $xx^{-1}$ et $x^{-1}x$ valent tous deux $1_M$. Leurs images montrent que $\varphi(x^{-1})$ est un inverse bilatère de $\varphi(x)$. Par unicité,

$$\boxed{\varphi(x^{-1})=\varphi(x)^{-1}.}$$

> [!PIEGE]
> L’exposant $-1$ peut désigner la réciproque d’une application ou l’inverse d’un élément. Ici, le morphisme n’a aucune raison d’être bijectif.

### Q1.2.1

> [!INDICATION]
> Représenter un élément de $R^*$ par une liste de facteurs, éventuellement vide.

> [!INDICATION]
> Pour la minimalité, partir d’un sous-monoïde quelconque contenant $R$ et raisonner sur la longueur des listes.

#### Solution

Le produit vide fournit $1_M$ et les produits à un facteur donnent les éléments de $R$. Par associativité, juxtaposer deux listes de facteurs multiplie leurs produits. Ainsi $R^*$ est un sous-monoïde contenant $R$.

Tout sous-monoïde contenant $R$ contient le neutre puis, par récurrence sur le nombre de facteurs, chaque produit fini d’éléments de $R$. Il contient donc $R^*$. **C’est le plus petit sous-monoïde contenant $R$.**

Ce raisonnement couvre $R=\varnothing$. Dans ce cas, la seule liste disponible est la liste vide, qui donne le sous-monoïde $\{1_M\}$.

### Q1.2.2

> [!INDICATION]
> Chercher d’abord l’inverse d’un produit de deux facteurs, puis d’une liste entière. À quel ensemble appartiennent les nouveaux facteurs ?

#### Solution

Posons $S=R\cup R^{-1}$. Le sous-monoïde $S^*$ est stable par inversion, car $S$ l’est et

$$(s_1\cdots s_k)^{-1}=s_k^{-1}\cdots s_1^{-1}.$$

L’inverse du produit vide est encore le neutre. Tout sous-groupe contenant $R$ contient $S$, donc $S^*$ par Q1.2.1. Ainsi

$$\boxed{\langle R\rangle=(R\cup R^{-1})^*.}$$

> [!PIEGE]
> L’ordre des facteurs est essentiel. Le produit $xy$ se défait en commençant par $y$. Cette règle expliquera aussi l’inversion de l’ordre des lettres d’un mot en Q3.1.

## 2 — Mots réduits

Une étape de réduction consiste à effacer deux lettres consécutives inverses, dans l’un ou l’autre ordre. Il faut distinguer l’arrêt du procédé et l’indépendance du résultat à l’égard des choix de suppression.

**Rappel de cours.** Une quantité entière positive ou nulle qui décroît strictement à chaque étape assure la terminaison. Dans une récurrence forte au rang $n$, on dispose de la propriété à tous les rangs strictement inférieurs. Cette souplesse est utile quand la longueur diminue de deux.

### Q2.1

> [!INDICATION]
> Chercher un entier qui décroît strictement à chaque effacement.

> [!INDICATION]
> Sur l’exemple, repérer les couples déjà adjacents et observer les lettres qui se rejoignent quand un couple disparaît.

#### Solution

Chaque suppression d’un facteur $c\bar c$ diminue la longueur de deux. En effectuant des suppressions tant qu’il en existe, on atteint donc un mot réduit après au plus $\lfloor |u|/2\rfloor$ étapes.

Dans le mot proposé, les parenthèses isolent trois facteurs qui se réduisent au mot vide, chacun du centre vers les extrémités.

$$u=a(b\bar a a\bar b)\bar b(aab\bar b\bar a\bar a)a(ab\bar b\bar a)ab.$$

Après sept suppressions, il reste le mot réduit

$$\boxed{v=a\bar b aab.}$$

On peut contrôler le calcul en conservant les numéros des lettres du mot initial. Voici un ordre possible de suppression.

- Le premier facteur disparaît en retirant $(3,4)$ puis $(2,5)$.
- Pour le deuxième, on retire $(9,10)$ puis $(8,11)$ puis $(7,12)$.
- Pour le troisième, on retire $(15,16)$ puis $(14,17)$.

Il reste les indices $1,6,13,18,19$. La longueur finale est bien $19-2\times 7$, et aucune lettre n’est suivie de son inverse.

### Q2.2

> [!INDICATION]
> Dessiner sur le mot les deux intervalles de longueur deux que l’on souhaite supprimer. Combien de positions peuvent-ils avoir en commun ?

#### Solution

Si les deux suppressions portent sur le même couple, on prend $z=x$. Si les couples sont disjoints, on supprime dans chaque résultat le couple restant. On obtient le même mot $z$ puisque les lettres conservées sont les mêmes, dans le même ordre.

Enfin, deux couples distincts qui se chevauchent forment un facteur $c\bar c c$. Les deux suppressions le remplacent par $c$, donc $x=y$. Dans tous les cas, **on rejoint un même mot en au plus une étape de chaque côté**.

> [!METHODE]
> Dans une comparaison de deux transformations locales, les transformations disjointes peuvent souvent s’effectuer dans les deux ordres. Toute la difficulté se concentre alors sur les chevauchements. Ici, la lettre commune impose ses deux voisines par l’involution.

### Q2.3

> [!INDICATION]
> Comparer les premiers pas de deux suites d’effacements. Le mot initial est-il encore nécessaire une fois ces deux pas effectués ?

> [!INDICATION]
> Appliquer Q2.2, puis prolonger le chemin commun jusqu’à un mot réduit. Préciser à quels mots plus courts appliquer la récurrence.

#### Solution

L’existence résulte de Q2.1. Montrons l’unicité par récurrence forte sur la longueur. Si $u$ est réduit, ce qui inclut les longueurs zéro et un, seule la suite vide de suppressions est possible.

Sinon, considérons deux réductions aboutissant à des mots réduits et notons $x,y$ les résultats de leurs premiers pas. Par Q2.2, ils se réduisent tous deux en un mot $z$. Réduisons $z$ jusqu’à un mot réduit $t$.

Par l’hypothèse de récurrence appliquée à $x$, la première réduction finit en $t$. Il en va de même pour la seconde en appliquant l’hypothèse à $y$. **Le mot réduit obtenu est unique.** On le note $\rho(u)$.

> [!PIEGE]
> Le mot $z$ fourni par Q2.2 peut contenir encore des couples inverses. L’arrêt est assuré par Q2.1. Ce sont les deux applications de la récurrence qui permettent de comparer les résultats finaux.

### Q2.4

> [!INDICATION]
> Supposer déjà réduit le préfixe situé à gauche de la lettre que l’on va lire. Où peut apparaître le prochain couple inverse ?

> [!INDICATION]
> Choisir une structure où l’on consulte et où l’on retire en temps constant la dernière lettre conservée.

#### Solution

On lit $u$ de gauche à droite avec une pile initialement vide. À la lecture de $c$, on dépile si le sommet est $\bar c$. Dans tous les autres cas, on empile $c$.

Après chaque lecture, la pile lue du bas vers le haut est la réduction du préfixe lu. En effet, une fois le préfixe précédent réduit, la seule suppression nouvelle possible se situe à la jonction avec $c$. Si elle a lieu, il reste un préfixe du mot réduit précédent, donc un mot réduit. L’invariant, vrai à l’initialisation, donne $\rho(u)$ à la fin par Q2.3.

Chaque lettre coûte un temps constant. Pour $n=|u|$, le **temps est $\Theta(n)$ et la pile occupe au plus $n$ cases**. Sur l’entrée $a^n$, changer une seule lettre en $\bar a$ modifie la réponse. Toute méthode exacte doit donc inspecter chaque position dans le pire cas.

Sur le début de l’exemple de Q2.1, le haut de la pile se trouve à droite.

$$
\begin{array}{c|l}
\text{Lettre lue}&\text{Pile après traitement}\\ \hline
a&a\\
b&ab\\
\bar a&ab\bar a\\
a&ab\\
\bar b&a\\
\bar b&a\bar b
\end{array}
$$

> [!METHODE]
> Pour réaliser la pile dans un tableau, retenir la taille du résultat déjà écrit. Elle ne dépasse jamais le nombre de lettres lues. On peut donc réutiliser le début du tableau d’entrée si sa modification est autorisée. Le dépilement décrémente simplement la taille.

## 3 — Groupes libres

Le mot réduit de Q2.3 permet de définir un produit sur $F(A)$. La difficulté vient des éventuelles simplifications entre deux facteurs. On va ensuite montrer qu’une simple liste d’images de lettres suffit à décrire un morphisme issu de $F(A)$.

**Rappel de cours.** Un morphisme de groupes $f$ est injectif si son noyau, l’ensemble des éléments ayant pour image le neutre, se réduit au neutre. En effet, si $f(x)=f(y)$, alors $f(y^{-1}x)$ est le neutre. Un noyau trivial impose alors $x=y$.

### Q3.1

> [!INDICATION]
> Examiner ce que devient une suite de suppressions si l’on ajoute des lettres fixes à gauche et à droite.

> [!INDICATION]
> Pour l’associativité, comparer les deux parenthésages à la réduction d’un même mot. Pour l’inverse, commencer par un exemple de longueur deux.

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

Par exemple, l’inverse du mot $ab$ est $\bar b\bar a$. La première paire supprimée dans $ab\bar b\bar a$ est celle formée par $b$ et $\bar b$.

> [!PIEGE]
> La formule de produit utilisée dans la première identité s’étend à tous les mots. Sur un mot quelconque $u$, le produit avec $1$ donne $\rho(u)$. On obtient bien un neutre lorsque l’on restreint les opérandes aux mots réduits.

### Q3.2

> [!INDICATION]
> Séparer le cas d’une seule lettre de celui où l’on peut choisir deux lettres distinctes. Comparer des produits de longueur deux.

#### Solution

Supposons que $A$ contienne deux lettres distinctes $a,b$. Les mots $ab$ et $ba$ sont alors réduits et différents. Si $A$ se réduit à une lettre $a$, tout mot réduit est une puissance entière de $a$, car un changement de signe créerait un couple inverse. Ces puissances commutent. L’alphabet étant non vide, **le groupe est commutatif exactement lorsque $|A|=1$.**

Lorsque $A=\{a\}$, chaque entier $k$ donne un mot réduit distinct $a^k$. Les entiers négatifs donnent les mots en lettres barrées. Le produit additionne les exposants. Le groupe est donc isomorphe à $(\mathbb Z,+)$.

### Q3.3

> [!INDICATION]
> Si le morphisme existe, quelles valeurs doit-il prendre sur les lettres barrées ?

> [!INDICATION]
> Évaluer d’abord un mot sans le réduire. Étudier l’effet d’une suppression sur cette évaluation avant de passer à la loi de $F(A)$.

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

> [!METHODE]
> Pour l’existence, il faut établir la compatibilité de l’évaluation avec le produit réduit. Pour l’unicité, il suffit de remarquer que toutes les lettres et tous leurs inverses ont déjà une image imposée. On pourra dès lors comparer deux morphismes en les testant seulement sur $A$.

### Q3.4

> [!INDICATION]
> Choisir deux applications réciproques entre les alphabets et utiliser l’unicité de Q3.3 sur les composées de leurs prolongements.

#### Solution

Prenons une bijection $f$ de $A$ sur $B$. Notons $g$ sa réciproque. Les composées des morphismes induits $f_F$ et $g_F$ fixent chacune les lettres de leur alphabet de départ. Par unicité en Q3.3, ce sont les identités. Ainsi

$$\boxed{F(A)\simeq F(B).}$$

Concrètement, remplacer partout une lettre par son nouveau nom et sa lettre barrée par la nouvelle lettre barrée conserve exactement les couples susceptibles de s’annuler.

## 4 — Rang d’un groupe libre

On compare plusieurs familles de générateurs. La question décisive est de savoir si un mot réduit non vide écrit avec les nouveaux symboles peut donner le neutre dans le groupe initial.

**Rappel de cours.** Une application linéaire est déterminée par ses valeurs sur une base, qu’on peut choisir arbitrairement dans l’espace d’arrivée. Son image est un sous-espace. Il suffit donc qu’elle contienne une base de l’espace d’arrivée pour que l’application soit surjective. C’est le lien avec les questions 4.3.1 à 4.3.3.

### Q4.1

> [!INDICATION]
> Quelle application sur les lettres induit l’identité de $F(A)$ ?

> [!INDICATION]
> Pour deux énumérations de $X$, chercher la bijection qui change les noms des lettres tout en leur faisant représenter le même élément de $X$.

#### Solution

L’inclusion de $A$ dans $F(A)$ induit l’identité par Q3.3, donc **$A$ est une base**. Donnons-nous deux bijections $\varphi$ et $\psi$ sur $X$. Notons $B$ et $C$ leurs alphabets de départ respectifs. La bijection $f=\psi^{-1}\circ\varphi$ induit un isomorphisme de $F(B)$ sur $F(C)$ par Q3.4. Les deux membres de l’égalité suivante coïncident sur $B$, donc partout par Q3.3.

$$\varphi_F=\psi_F\circ f_F.$$

Ainsi $\varphi_F$ est un isomorphisme exactement quand $\psi_F$ en est un. **La propriété ne dépend que de $X$.**

Dans $\psi^{-1}\circ\varphi$, l’inverse est celui de la bijection de $C$ sur $X$. Il est donc disponible avant même de savoir si le morphisme de $F(C)$ sur son image est injectif.

### Q4.2.1

> [!INDICATION]
> Comparer les deux mots en isolant leur préfixe commun. Multiplier du bon côté pour faire disparaître la dernière lettre de $x$.

> [!INDICATION]
> Remplacer ensuite $x$ et $y$ par deux symboles indépendants dans les expressions obtenues. À quelles vérifications cela conduit-il sur les générateurs ?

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

> [!PIEGE]
> Les expressions des deux lettres initiales en fonction de $x$ et $y$ établissent d’abord que la paire engendre le groupe. La vérification de $g\circ f$ sur les lettres $c,d$ garantit en plus qu’aucune relation entre ces symboles n’est introduite.

### Q4.2.2

> [!INDICATION]
> Chercher une quantité entière qui s’ajoute quand on multiplie des mots et qui reste inchangée par suppression d’un couple inverse.

> [!INDICATION]
> Comparer, pour une même lettre, le nombre d’occurrences directes et le nombre d’occurrences barrées.

#### Solution

Considérons le morphisme $\ell$ de $F(A)$ vers $(\mathbb Z,+)$ défini par les valeurs suivantes sur les générateurs.

$$
\begin{aligned}
\ell(a)&=1,\\
\ell(b)&=0.
\end{aligned}
$$

Il compte les occurrences signées de $a$. Les images des générateurs sont $\varphi_F(c)=ab\bar a\bar b$ et $\varphi_F(d)=b\bar a\bar b a$. Chacune contient un $a$ et un $\bar a$. Ainsi $\ell\circ\varphi_F$ est nul sur les générateurs, donc partout. L’image de $\varphi_F$ ne contient pas $a$. Le morphisme n’est pas surjectif et **la paire proposée n’est pas une base**.

En effet, le passage à l’inverse change le signe du compte. Un produit quelconque des deux mots proposés et de leurs inverses conserve ainsi la valeur zéro.

> [!METHODE]
> Pour exclure une surjection, il suffit quelquefois de composer avec un morphisme très simple. S’il s’annule sur l’image et prend ailleurs une valeur non nulle, on a trouvé un élément manquant.

### Q4.3.1

> [!INDICATION]
> Lire le diagramme en partant d’une lettre $a$ et en suivant les deux chemins possibles. Quelle valeur cela impose-t-il sur un vecteur de base ?

> [!INDICATION]
> Une fois l’application linéaire construite, comparer deux morphismes de groupes et utiliser Q3.3.

#### Solution

Pour chaque lettre $a$ de $A$, imposons

$$\widehat\varphi\bigl(\sigma(a)\bigr)=\rho_F\bigl(\varphi(a)\bigr).$$

Les $\sigma(a)$ formant une base de $V(A)$, ceci définit une unique application linéaire à valeurs dans $V(B)$. Cette application est additive. Les deux morphismes de $F(A)$ dans le groupe additif de $V(B)$ ainsi obtenus coïncident sur $A$. Par Q3.3,

$$\boxed{\rho_F\circ\varphi=\widehat\varphi\circ\sigma_F.}$$

On peut lire cette construction en coordonnées. La colonne de la matrice de $\widehat\varphi$ associée à $a$ donne les nombres d’occurrences signées des lettres dans $\varphi(a)$. Par exemple, si ce mot vaut $b_1b_2\bar b_1$, sa colonne est le vecteur de coordonnées de $\rho(b_2)$ puisque les deux contributions de $b_1$ se compensent.

### Q4.3.2

> [!INDICATION]
> Pour obtenir dans l’image un vecteur de la base $E_B$, commencer par prendre un antécédent de la lettre correspondante dans $F(A)$.

#### Solution

Supposons $\varphi$ surjectif. Pour chaque $b\in B$, il existe $u\in F(A)$ tel que $\varphi(u)=b$. D’après Q4.3.1,

$$\widehat\varphi\bigl(\sigma_F(u)\bigr)=\rho(b).$$

L’image de $\widehat\varphi$ contient la base $E_B$, donc tout $V(B)$. La surjectivité linéaire donne $\dim V(B)\leq\dim V(A)$, soit

$$\boxed{|B|\leq |A|.}$$

> [!PIEGE]
> Les coefficients de $\rho_F(u)$ dans la base $E_B$ sont entiers. On ne peut donc pas supposer que tous les vecteurs réels sont images de mots. C’est l’image de l’application **linéaire** qui contient toutes les combinaisons linéaires réelles des vecteurs de base.

### Q4.3.3

> [!INDICATION]
> La définition d’une base du groupe libre fournit une application bijective. Dans combien de sens peut-on appliquer Q4.3.2 ?

#### Solution

Soit $X$ une base de $F(A)$. Par définition, il existe un isomorphisme de $F(B)$ sur $F(A)$ avec $|B|=|X|$. Q4.3.2 appliquée à cet isomorphisme puis à son inverse donne les deux inégalités opposées entre les cardinaux de $A$ et $B$. Ainsi **toute base a pour cardinal $|A|$**.

La question 3.4 avait donné un sens de la classification. La réciproque est maintenant établie aussi. Deux groupes libres de rang fini sont isomorphes exactement lorsque leurs rangs sont égaux.

### Q4.4.1

> [!INDICATION]
> Écrire le produit de deux copies de l’image de $c_i$ sans simplifier, puis son inverse. Localiser les couples qui disparaissent.

#### Solution

Le morphisme est défini par $\varphi(c_i)=a^ib a^{-i}$. Dans une puissance positive de ce mot, les facteurs $a^{-i}a^i$ intermédiaires s’annulent. L’inverse du conjugué est $a^ib^{-1}a^{-i}$, ce qui donne le cas négatif par le même calcul. Pour tout entier non nul $k$,

$$\boxed{\varphi(c_i^k)=a^i b^k\bar a^{\,i}.}$$

Pour $k=-2$, par exemple, on obtient

$$
\begin{aligned}
\varphi(c_i^{-2})&=(a^i\bar b\bar a^{\,i})(a^i\bar b\bar a^{\,i})\\
&=a^i\bar b^{\,2}\bar a^{\,i}.
\end{aligned}
$$

Inverser un conjugué conserve les deux facteurs qui encadrent la puissance de $b$.

### Q4.4.2

> [!INDICATION]
> Étudier le noyau. Dans un mot réduit, regrouper en un seul bloc les occurrences consécutives d’un même générateur ou de son inverse.

> [!INDICATION]
> Calculer l’exposant de $a$ qui sépare deux blocs de $b$ dans l’image. Dans quel cas pourrait-il s’annuler ?

#### Solution

Écrivons un mot réduit non vide par blocs maximaux

$$w=c_{i_1}^{k_1}\cdots c_{i_m}^{k_m},$$

où les exposants sont non nuls et deux indices voisins sont distincts. Regroupons les puissances de $a$ aux jonctions. D’après Q4.4.1, on obtient

$$\varphi(w)=a^{i_1}b^{k_1}\left(\prod_{j\in J}a^{i_j-i_{j-1}}b^{k_j}\right)a^{-i_m},$$

où $J$ est la liste croissante des entiers de $2$ à $m$. Cette liste est vide si $m=1$.

Tous les exposants intermédiaires de $a$ sont non nuls. Les blocs de $b$ restent donc séparés et l’expression est réduite et non vide. Seul le neutre a pour image le neutre, donc **$\varphi$ est injectif**.

Si $n\geq 3$, on peut vérifier le mécanisme sur un exemple où l’indice diminue puis augmente.

$$\varphi(c_3^2 c_1^{-1}c_2)=a^3 b^2 a^{-2}b^{-1}a b a^{-2}.$$

Le signe de la différence d’indices change. Seul compte le fait que cette différence ne s’annule jamais.

### Q4.4.3

> [!INDICATION]
> Identifier le groupe de départ de l’injection précédente et son image. Comment passer du cas de l’alphabet $\{a,b\}$ à un groupe abstrait de même rang ?

#### Solution

Pour chaque $n\geq 1$, l’image de $\varphi$ est le sous-groupe

$$H_n=\bigl\langle a^ib a^{-i}\mid i\in\{1,\ldots,n\}\bigr\rangle.$$

Par Q4.4.2, il est isomorphe à $F(C)$, donc libre de rang $n$. En transportant ces sous-groupes par un isomorphisme de $F(\{a,b\})$ sur un groupe libre de rang deux, on obtient **tous les rangs finis strictement positifs**. Si l’on admet le rang zéro, il correspond au sous-groupe trivial.

> [!PIEGE]
> Le raisonnement de Q4.3.2 porte sur une surjection. Ici on dispose d’une injection. Le rang d’un sous-groupe libre peut dépasser celui du groupe qui le contient.

## 5 — Mots cycliquement réduits et conjugaison

Un mot réduit est cycliquement réduit lorsque, écrit sur un cercle, il ne présente aucun couple inverse, y compris à la jonction de la fin et du début. Le mot vide est admis.

**Rappel de cours.** Dans un groupe, conjuguer $u$ par $w$ consiste ici à former $w^{-1}uw$. Une factorisation de mots dans $\widetilde A^*$ s’entend lettre pour lettre. Une égalité entre éléments de $F(A)$ se vérifie après réduction. Ce changement de cadre est essentiel en Q5.1.

### Q5.1

> [!INDICATION]
> Examiner la première et la dernière lettre d’un mot réduit. Quand est-on obligé de poursuivre vers l’intérieur ?

> [!INDICATION]
> Juxtaposer plusieurs exemplaires de la factorisation. Distinguer les jonctions qui disparaissent de celles qui subsistent après réduction.

#### Solution

Tant que les deux lettres extrêmes du mot réduit sont inverses, on les retire. Le facteur restant est réduit. Sa longueur décroît de deux à chaque retrait, jusqu’à l’obtention d’un mot cycliquement réduit. En notant $v$ ce facteur et $w$ le suffixe retiré, lu dans l’ordre initial, on a la factorisation littérale

$$\boxed{u=\bar w v w.}$$

Dès que $w$ est non vide, les extrémités de $u$ sont inverses et imposent la dernière lettre de $w$. Réciproquement, si les extrémités sont inverses, on ne peut s’arrêter car le facteur central doit être cycliquement réduit. Chaque retrait et l’arrêt sont donc forcés. Le mot vide donne uniquement deux facteurs $v,w$ vides.

Si $u$ est non vide, $v$ est non vide aussi, sinon $\bar w w$ contiendrait un couple inverse. Pour tout $n>0$, la réduction de la concaténation de $n$ copies de $u$ donne

$$\rho(u^n)=\bar w v^n w.$$

Les jonctions extérieures sont celles de $u$ et les jonctions entre copies de $v$ sont réduites. Ce mot est non vide. **Aucun élément différent du neutre n’a de puissance strictement positive égale au neutre.**

Par exemple, pour $u=ab\bar a$, on retire $a$ et $\bar a$. On obtient $v=b$ et $w=\bar a$. La réduction de $u^3$ donne $ab^3\bar a$. Plus généralement, pour $n>0$, on lit directement la longueur

$$|\rho(u^n)|=2|w|+n|v|.$$

> [!PIEGE]
> L’unicité porte sur la décomposition du mot tel qu’il est écrit. Si l’on autorisait des simplifications dans le produit des trois facteurs, on pourrait par exemple conjuguer $a$ par toutes les puissances de $a$ sans changer l’élément obtenu.

### Q5.2

> [!INDICATION]
> Chercher successivement un conjugateur qui ne change rien, un conjugateur qui annule le précédent, puis celui qui résume deux conjugaisons successives.

#### Solution

La conjugaison par $1$ fixe $u$. Si $v=w^{-1}uw$, alors $u=wvw^{-1}$, ce qui donne la symétrie. Si de plus $t=z^{-1}vz$, alors

$$t=(wz)^{-1}u(wz).$$

La relation est donc réflexive, symétrique et transitive. **C’est une relation d’équivalence.**

Le calcul de transitivité utilise $z^{-1}w^{-1}=(wz)^{-1}$. Écrire les deux conjugaisons en entier permet de fixer l’ordre des facteurs.

### Q5.3

> [!INDICATION]
> À partir d’un découpage $u=rs$, essayer de faire passer le préfixe de l’autre côté par conjugaison.

> [!INDICATION]
> Pour la réciproque, écrire le conjugateur réduit en isolant sa première lettre. Que se passe-t-il si aucune simplification ne se produit au contact de $u$ ?

> [!INDICATION]
> Chercher à réduire la longueur du conjugateur tout en conservant un mot central cycliquement réduit.

#### Solution

Si $u=rs$ et $v=sr$ comme mots, on a $v=r^{-1}ur$ dans le groupe.

Réciproquement, supposons $v=w^{-1}uw$ avec $w$ réduit. Raisonnons par récurrence sur sa longueur. Pour $w=1$, les mots sont égaux. Sinon, écrivons $w=ct$ avec $c$ une lettre. Si aucune suppression n’est possible aux deux jonctions avec $u$ dans $\bar t\bar c uct$, ce mot est réduit et ses extrémités sont inverses, ce qui contredit la réduction cyclique de $v$.

Deux cas sont donc possibles.

- Si $u=cu_1$, la réduction de $\bar c u c$ donne $u_1c$.
- Si $u=u_1\bar c$, elle donne $\bar c u_1$.

Dans les deux cas, on a une rotation $u'$ de $u$, encore cycliquement réduite puisque les voisinages sur le cercle sont conservés. Le conjugateur restant $t$ est plus court et $v=t^{-1}u't$. Par récurrence, $v$ est une rotation de $u'$, donc de $u$. **Les conjugués cycliquement réduits non vides sont exactement les rotations du mot.**

Les deux cas ne peuvent se présenter ensemble, car $u$ aurait alors des extrémités inverses. Ils incluent les mots d’une seule lettre, pour lesquels $u_1$ est vide. La composition de deux rotations est encore une rotation, leurs décalages s’additionnant modulo la longueur de $u$.

> [!METHODE]
> Une récurrence sur la longueur du mot central ne progresserait pas, puisque la rotation conserve cette longueur. Le paramètre qui décroît est la longueur du conjugateur.

### Q5.4

> [!INDICATION]
> Commencer par se ramener aux hypothèses exactes de Q5.3. Traiter séparément le mot vide.

> [!INDICATION]
> Comment lire un facteur qui traverse la jonction entre la fin et le début d’un mot circulaire à l’aide d’un mot linéaire plus long ?

#### Solution

On extrait les facteurs centraux cycliquement réduits $v,v'$ de $u,u'$ par Q5.1. Chaque mot est conjugué à son facteur central. Par Q5.2, il suffit de comparer ces deux facteurs.

Si les longueurs diffèrent, on répond non. Si les deux facteurs sont vides, on répond oui. À longueur commune $m>0$, **on accepte si et seulement si $v'$ apparaît dans $vv$**.

En effet, les facteurs de longueur $m$ commençant aux $m$ premières positions sont précisément les rotations de $v$. La dernière position possible répète $v$. Q5.3 conclut. Une comparaison directe à chaque décalage coûte au plus $O(m^2)$ après l’extraction linéaire.

Pour extraire le facteur central en temps linéaire, on déplace deux indices depuis les bouts sans recopier le facteur à chaque étape. Pour $v=abb$, on examine les fenêtres de longueur trois au début de $abbabb$. On lit successivement $abb$, $bba$ et $bab$. La dernière est donc conjuguée à la première.

> [!PIEGE]
> Comparer d’emblée les longueurs des mots de départ pourrait faire rejeter $ab\bar a$ et $b$, qui sont conjugués. On compare les longueurs seulement après extraction des facteurs centraux.

## 6 — Groupe fondamental d’un graphe

On représente les mots par des parcours dans un graphe. Les arêtes de $E$ portent les lettres positives et celles que l’on ajoute pour les parcourir à rebours portent les lettres barrées. Un lacet est un chemin dont les deux extrémités coïncident.

**Rappel de cours.** Dans un parcours en largeur, une file contient les sommets découverts en attente de traitement. On marque un sommet dès sa découverte pour éviter les insertions multiples. Ici, la connexité autorise à suivre une flèche dans les deux sens.

Dans un $A$-graphe, on peut parcourir une arête en sens inverse en lisant la lettre barrée. On note $\lambda(p)$ l’étiquette d’un chemin $p$. Le graphe de cette partie est réduit.

### Q6.1

> [!INDICATION]
> Se placer au sommet d’arrivée d’une arête. Si l’on veut lire ensuite la lettre inverse, existe-t-il déjà une arête qui convient ?

> [!INDICATION]
> Distinguer les deux sens de parcours et utiliser les deux conditions de la définition d’un graphe réduit.

#### Solution

Pour chaque sommet et chaque lettre de $\widetilde A$, il y a au plus un départ portant cette lettre dans $\widetilde E$. Pour une lettre barrée, c’est l’unicité de l’arrivée portant la lettre correspondante dans $E$.

Un aller-retour immédiat produit deux lettres inverses. Réciproquement, supposons que l’on vienne de parcourir $e$ en lisant $c$. L’arête $\bar e$ est l’unique départ possible portant $\bar c$. Deux lettres inverses successives imposent donc un aller-retour. **Un chemin est réduit si et seulement si son étiquette l’est.**

La figure 1 permet de tester la nécessité de l’hypothèse. Depuis $s_3$, on peut remonter par $s_2$ puis aller en $s_4$. Le chemin lit $\bar a a$ sans revenir par la même arête. En effet, les deux flèches d’étiquette $a$ au départ de $s_2$ ont des extrémités différentes. Ce graphe n’est donc pas réduit.

### Q6.2

> [!INDICATION]
> Interpréter sur le chemin une seule suppression dans l’étiquette. Quelles extrémités a le morceau retiré ?

#### Solution

À chaque suppression de deux lettres inverses dans $x$ correspond, par Q6.1, la suppression d’un aller-retour. Celle-ci conserve les sommets initial et final. En poursuivant jusqu’au mot réduit, on obtient **un chemin de $s$ à $t$ d’étiquette $\rho(x)$**, réduit par Q6.1.

Le cas où l’étiquette se réduit entièrement a une conséquence utile. Le chemin réduit obtenu a alors longueur zéro, ce qui oblige $s$ et $t$ à coïncider.

### Q6.3

> [!INDICATION]
> Traduire le neutre, l’inverse et le produit en opérations sur les lacets. La concaténation peut-elle créer un aller-retour ?

#### Solution

Le chemin vide en $s_0$ fournit $1$. Le parcours inverse d’un chemin fermé réduit d’étiquette $x$ est réduit et porte $\bar x$. Enfin, en concaténant deux chemins fermés en $s_0$ d’étiquettes $x,y$, puis en appliquant Q6.2, on obtient un chemin fermé réduit d’étiquette $x\odot y$. Ainsi **$G(\Gamma,s_0)$ est un sous-groupe de $F(A)$.**

> [!METHODE]
> Pour une preuve de stabilité, on peut d’abord construire un chemin qui réalise la bonne opération sur les étiquettes, puis le réduire en conservant ses extrémités. Cette seconde opération est précisément celle que garantit Q6.2.

### Q6.4

> [!INDICATION]
> Appliquer la définition d’une forêt au couple de sommets $(s_0,s_0)$. Tenir compte du chemin de longueur zéro.

#### Solution

Dans une forêt, il existe au plus un chemin réduit de $s_0$ à lui-même. Le chemin vide en est un, donc

$$\boxed{G(\Gamma,s_0)=\{1\}.}$$

La forêt peut contenir des arêtes. Un trajet le long d’une arête puis en sens inverse est bien fermé, mais il se réduit au chemin vide.

### Q6.5

> [!INDICATION]
> Partir du sommet de base seul. Quand on examine une arête, quelle condition portant sur l’autre sommet permet de la retenir sans créer de cycle ?

> [!INDICATION]
> Vérifier l’invariant « le sous-graphe retenu est un arbre » après l’ajout d’un seul sommet.

#### Solution

On marque $s_0$, puis on explore en largeur les sommets marqués, en examinant les arêtes dans les deux sens. À chaque première découverte d’un sommet, on le marque, on l’ajoute à la file et on conserve l’arête de découverte dans son orientation d’origine.

Partant de l’arbre à un sommet, on ajoute à chaque fois une feuille. Un chemin réduit ne peut avoir cette feuille comme sommet intérieur, puisqu’il devrait y faire demi-tour. Les anciens chemins réduits restent donc uniques et les chemins vers la feuille sont imposés par son unique arête.

La connexité assure que tout sommet sera découvert. On a construit **un sous-arbre couvrant $T$ à $|V|-1$ arêtes** en temps $O(|V|+|E|)$ avec des listes d’incidence.

Avec des listes d’incidence, le coût annoncé vient de ce que chaque sommet entre une seule fois dans la file et que chaque arête a deux extrémités à examiner.

> [!PIEGE]
> Si un sommet est découvert en suivant une flèche à rebours, c’est la flèche d’origine qu’on ajoute à $E_T$. On pourra lire la lettre barrée sur le trajet depuis $s_0$, mais les arêtes de l’arbre doivent appartenir à $E$.

### Q6.6

> [!INDICATION]
> Pour transformer un pas isolé en lacet de base $s_0$, le précéder et le faire suivre de trajets dans l’arbre.

> [!INDICATION]
> Multiplier deux de ces lacets associés à des pas consécutifs. Observer les deux trajets insérés autour de leur sommet commun.

#### Solution

Dans l’arbre couvrant, notons $x_s$ l’étiquette du chemin réduit de $s_0$ à $s$. Soit $f=(s,c,t)$ un pas de $\widetilde E$. Depuis la racine, on rejoint $s$ dans l’arbre, on parcourt $f$ puis on revient par l’arbre. L’étiquette réduite de ce lacet est

$$B(f)=\rho(x_s c\bar x_t).$$

Pour un pas de l’arbre, ce lacet reste dans $T$, donc $B(f)=1$ par Q6.2 et Q6.4. Pour $e\in E\setminus E_T$, le lacet est réduit, car ses deux jonctions avec $e$ ne peuvent être des retours immédiats. Ainsi $B(e)=b_e$ et $B(\bar e)=\bar b_e$.

Soit $p=f_1\cdots f_k$ un chemin fermé en $s_0$. À chaque jonction, le facteur $\bar x_t$ est suivi de $x_t$. Aux extrémités, on a $x_{s_0}=1$. Dans le groupe,

$$B(f_1)\cdots B(f_k)=\rho\bigl(\lambda(p)\bigr).$$

Pour un chemin réduit, le membre de droite est son étiquette. En ôtant les facteurs neutres, on obtient **un produit de $b_e$ et de leurs inverses**.

On retrouve ainsi la décomposition proposée par l’énoncé. Entre deux arêtes hors arbre, le chemin réduit dans $T$ qui va de $t_i$ à $s_{i+1}$ a pour étiquette

$$\lambda(p_i)=\rho(\bar x_{t_i}x_{s_{i+1}}).$$

En effet, le retour de $t_i$ à la racine suivi de la descente vers $s_{i+1}$ donne un trajet entre les bonnes extrémités. Une fois réduit, ce trajet est le seul possible dans l’arbre. Les segments initial et final relient de même les extrémités à la racine.

### Q6.7

> [!INDICATION]
> La question précédente donne une famille génératrice. Pour prouver la liberté, chercher comment retrouver chaque symbole abstrait à partir du lacet qui le représente.

> [!INDICATION]
> Distinguer les passages dans l’arbre des passages hors de l’arbre, en conservant le sens de ces derniers.

> [!INDICATION]
> Pour que la lecture donne un morphisme, vérifier son comportement quand la concaténation des chemins crée un aller-retour.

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

**Exemple.** Considérons une flèche de $s_0$ vers $s_1$ étiquetée $a$. Ajoutons une boucle étiquetée $b$ en chacun des deux sommets. Le graphe est réduit. L’arbre contient la seule flèche joignant les sommets. Les deux éléments de base sont $b$ et $ab\bar a$. Lorsqu’on lit le second lacet, les trajets étiquetés $a$ et $\bar a$ disparaissent de la lecture dans $D$. Il reste le symbole propre à la boucle de $s_1$.

> [!PIEGE]
> Les deux boucles de cet exemple ont la même étiquette. Pour reconstruire un mot écrit avec les générateurs, il faut donner un symbole à chaque **arête** hors arbre. La lettre portée par cette arête ne suffit pas.

## 7 — Sous-groupes d’un groupe libre

On cherche à représenter un sous-groupe donné par des générateurs à l’aide d’un graphe réduit. Pour y parvenir, il faudra comprendre ce que change l’identification de deux sommets.

**Rappel de cours.** Pour évaluer la complexité d’une boucle, une borne sur le nombre d’itérations se combine avec le coût d’une itération. L’écriture explicite d’une liste de mots coûte au moins la somme de leurs longueurs, même si l’on connaît déjà un moyen compact de les décrire.

Pour un graphe pointé $\mathcal A$, le langage $L(\mathcal A)$ comprend les étiquettes de tous les chemins fermés au point de base, même non réduits.

### Q7.1

> [!INDICATION]
> Dans quel sens le passage d’un graphe à l’autre transporte-t-il directement les chemins ?

> [!INDICATION]
> Dans l’autre sens, relever les arêtes une par une. Identifier les deux seuls sommets entre lesquels un raccord pourrait manquer.

> [!INDICATION]
> Utiliser les deux arêtes qui ont rendu la fusion possible. Penser aussi au sommet de base si celui-ci fait partie de la fusion.

#### Solution

La fusion envoie tout chemin fermé au point de base de $\mathcal A$ sur un chemin fermé au point de base de $\mathcal B$ de même étiquette. Elle donne

$$\boxed{L(\mathcal A)\subseteq L(\mathcal B).}$$

Réciproquement, choisissons dans $\mathcal A$ un antécédent de chaque pas d’un chemin fermé de $\mathcal B$. Un défaut de raccord ne peut se produire qu’entre les deux sommets fusionnés $v,v'$. On les relie dans un sens ou dans l’autre en passant par le sommet commun $u$.

- Pour deux arêtes de même départ, le détour lit $\bar a a$.
- Pour deux arêtes de même arrivée, il lit $a\bar a$.

On fait aussi ces raccords au départ et au retour en $s_0$ si nécessaire. Le chemin obtenu est fermé en $s_0$ et les facteurs insérés se réduisent à $1$. Le chemin vide se relève directement. Ainsi chaque étiquette de $\mathcal B$ a même réduction qu’une étiquette de $\mathcal A$, d’où

$$\boxed{\rho\bigl(L(\mathcal A)\bigr)=\rho\bigl(L(\mathcal B)\bigr).}$$

Pour voir la différence entre les deux assertions, prenons deux arêtes étiquetées $a$ issues de $u$. Elles arrivent respectivement en $v$ et $v'$. Ajoutons une boucle étiquetée $b$ en $v'$. Prenons $v$ pour point de base, les trois sommets étant distincts. Après fusion de $v$ et $v'$, la lettre $b$ à elle seule étiquette un lacet au point de base. Avant fusion, on se rend en $v'$ par $u$, on suit la boucle et on rentre par $u$. On lit alors

$$\rho(\bar a a b\bar a a)=b.$$

Ainsi l’inclusion des langages peut être stricte alors que les ensembles de mots réduits coïncident.

### Q7.2

> [!INDICATION]
> Construire un lacet par générateur en limitant d’abord autant que possible les sommets communs. Comment orienter les arêtes pour les lettres barrées ?

> [!INDICATION]
> Pour vérifier l’égalité avec le groupe engendré, découper une marche fermée à ses visites au point de base après avoir retiré les retours immédiats sur une même arête.

> [!INDICATION]
> Trouver une quantité entière qui décroît lors des fusions et préciser à quel moment Q6.2 devient applicable.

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

> [!PIEGE]
> Dans le bouquet initial, deux lettres inverses peuvent être lues sur des arêtes différentes. Seul un véritable aller-retour géométrique est effacé dans la preuve sur ce bouquet. Après les fusions, Q6.1 permet de passer sans difficulté de la réduction des étiquettes à celle des chemins.

### Q7.3

> [!INDICATION]
> Choisir des paramètres qui tiennent compte du nombre de mots et de leur longueur. Majorer séparément le nombre de fusions et le coût de recherche d’une paire à fusionner.

> [!INDICATION]
> Regrouper les départs par sommet et par lettre en utilisant aussi les arêtes inverses. Distinguer une arête en double de deux arêtes qui imposent une fusion.

> [!INDICATION]
> Pour produire les éléments de base à partir d’un arbre, faut-il mémoriser dès le départ tous les chemins depuis la racine ?

#### Solution

Soit $N$ la somme des longueurs des $n$ mots fournis. Le bouquet de Q7.2 a au plus $N+1$ sommets et $N$ arêtes. On numérote les sommets et les lettres rencontrées. Même par recherche séquentielle, la numérotation des lettres coûte au plus $O(n+N^2)$, avec un test d’égalité de lettres en temps constant.

Pour trouver une fusion, on groupe les pas de $\widetilde E$ par sommet de départ. Pour chaque sommet, une table indexée par lettre signée retient la première destination rencontrée. Une destination différente pour la même lettre déclenche la fusion. On ne réinitialise entre deux sommets que les cases utilisées.

On remplace partout le sommet absorbé par l’autre, y compris au point de base, et on recommence. Les copies d’un même pas peuvent être ignorées pendant les recherches et éliminées au dernier balayage.

Un tableau de listes indexé par sommet permet de regrouper les pas en un seul parcours. Chaque balayage et chaque mise à jour coûtent donc $O(N+1)$. Il y a au plus $N$ fusions.

Une fois le graphe réduit, on calcule l’arbre couvrant de Q6.5 en mémorisant les parents et les lettres. Pour chaque arête hors arbre $e=(s,a,t)$, on écrit **le mot $x_s a\bar x_t$** en suivant les chaînes de parents. Q7.2 et Q6.7 garantissent que la liste obtenue est une base.

Il y a au plus $N$ mots à écrire, chacun de longueur au plus $2N+1$. Le coût total, écriture comprise, est donc

$$\boxed{O(n+N^2)\ \text{en temps}.}$$

L’espace auxiliaire est $O(N+1)$ hors entrée et sortie, en produisant les mots un à un. Pour $N=0$, la liste rendue est vide.

**Exemple de calcul.** Prenons $h_1=ab$ et $h_2=a\bar b$. Le bouquet comporte deux flèches $a$ de la racine vers deux sommets intérieurs distincts. Pour le premier mot, la flèche $b$ revient à la racine. Pour le second, elle part de la racine. On fusionne les deux sommets intérieurs en un sommet $s$. Il reste trois arêtes.

$$
\begin{array}{c|c|c}
\text{Départ}&\text{Lettre}&\text{Arrivée}\\ \hline
s_0&a&s\\
s&b&s_0\\
s_0&b&s
\end{array}
$$

Le graphe est réduit. Si la flèche $a$ constitue l’arbre, le chemin vers $s$ lit $a$. Les deux arêtes hors arbre donnent $ab$ et $b\bar a$. Le second mot est l’inverse de $h_2$, conformément à l’orientation retenue.

> [!METHODE]
> Le signe de la lettre sert aussi d’indice dans le test des conflits. Deux arrivées de même lettre apparaissent comme deux départs de la lettre inverse. Il suffit ainsi d’écrire une seule règle de détection.

## 8 — Représentations des groupes libres

Les deux constructions suivent la même démarche. On attribue d’abord un élément inversible à chaque générateur, puis on cherche une propriété de l’image d’un mot réduit non vide qui permette de la distinguer du neutre.

**Rappel de cours.** Un produit de matrices agit sur un vecteur colonne en appliquant le facteur de droite en premier. Dans les séries formelles du sujet, le produit se lit par découpages du mot. Notons $\mathcal D(w)$ l’ensemble des couples de mots $(u,v)$ tels que $uv=w$. Si $R_u$ est le coefficient de $u$ dans $R$, alors

$$(RS)_w=\sum_{(u,v)\in\mathcal D(w)}R_uS_v.$$

Il y a $|w|+1$ découpages, y compris ceux qui font intervenir le mot vide. L’ordre des lettres compte.

### Q8.1

> [!INDICATION]
> Les régions du dessin se touchent. Choisir des points qui évitent les axes et les diagonales, puis commencer par l’action de $\alpha$.

> [!INDICATION]
> Comparer le signe et le module de $x+2y$ à ceux de $y$. Quelles symétries du plan permettent ensuite de réutiliser le calcul ?

> [!INDICATION]
> Dans un produit de matrices, quelle lettre agit la première ? Choisir la région initiale pour pouvoir amorcer le raisonnement et distinguer le résultat du point de départ.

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

Le tableau résume les quatre calculs. Chaque ligne donne les trois domaines auxquels on applique la matrice et un domaine contenant leurs images.

$$
\begin{array}{c|c|c|c}
\text{Lettre}&\text{Image de }(x,y)&\text{Départs}&\text{Arrivée}\\ \hline
a&(x+2y,y)&D_a,D_b,D_{\bar b}&D_a\\
\bar a&(x-2y,y)&D_{\bar a},D_b,D_{\bar b}&D_{\bar a}\\
b&(x,2x+y)&D_b,D_a,D_{\bar a}&D_b\\
\bar b&(x,y-2x)&D_{\bar b},D_a,D_{\bar a}&D_{\bar b}
\end{array}
$$

Pour commencer, on exclut au plus deux des quatre lettres. L’exclusion de $\bar c_m$ permet d’appliquer la première matrice, à droite. Celle de $c_1$ assure que l’on termine dans un autre domaine. Entre ces deux instants, la réduction du mot permet à chaque étape d’utiliser la ligne du tableau correspondant à la lettre qui agit.

> [!PIEGE]
> L’origine appartient aux quatre régions fermées du sujet. Elle est fixée par toutes les matrices. Les inégalités strictes qui définissent les intérieurs permettent de conclure en choisissant n’importe quel point du domaine de départ.

### Q8.2

> [!INDICATION]
> S’inspirer d’une série géométrique. Quels mots peuvent apparaître si l’on ne multiplie que des copies de la lettre $a$ ?

> [!INDICATION]
> Vérifier chaque produit avec la série proposée, en considérant séparément le mot vide et les puissances non vides.

#### Solution

Considérons la série formelle

$$S=1-a+a^2-a^3+\cdots.$$

Dans chacun des produits $(1+a)S$ et $S(1+a)$, le coefficient constant est un. Pour $k\geq 1$, le coefficient de $a^k$ vaut $(-1)^k+(-1)^{k-1}$, donc zéro. Tous les autres coefficients sont nuls. Ainsi **$1+a$ appartient à $U(A)$** et

$$\boxed{(1+a)^{-1}=1-a+a^2-a^3+\cdots.}$$

> [!METHODE]
> On peut construire la série à partir du coefficient constant. Pour que le coefficient de $a^k$ s’annule dans le produit, il faut que celui de $a^k$ dans l’inverse soit l’opposé de celui de $a^{k-1}$. Aucune notion de convergence n’intervient, chaque coefficient ne demandant qu’un calcul fini.

### Q8.3

> [!INDICATION]
> Reprendre le découpage en blocs utilisé en Q4.4.2. Étudier d’abord les coefficients du mot vide et d’une seule lettre dans l’image d’un bloc.

> [!INDICATION]
> Dans le produit ordonné de ces séries, viser le mot qui conserve une lettre par bloc. Que se passerait-il si un facteur donnait deux lettres à ce mot ?

> [!INDICATION]
> Ne pas oublier qu’un exposant de bloc peut être négatif. Utiliser alors la série calculée en Q8.2.

#### Solution

Par Q8.2 et Q3.3, le choix $\varphi(a)=1+a$ pour chaque lettre induit un morphisme à valeurs dans $U(A)$. Écrivons un mot réduit non vide en blocs maximaux

$$w=c_1^{n_1}\cdots c_r^{n_r},$$

où les $c_i$ sont dans $A$, deux voisins sont distincts et chaque $n_i$ est un entier non nul.

Le facteur $(1+c_i)^{n_i}$ ne contient que des puissances de $c_i$. Il a pour terme constant $1$ et pour coefficient de $c_i$ l’entier $n_i$. En effet, dans un produit de séries de terme constant un, les coefficients d’une lettre s’ajoutent. La série inverse de Q8.2 apporte $-1$ par facteur pour un exposant négatif.

Le mot $c_1\cdots c_r$ ne contient pas deux lettres identiques consécutives. Aucun facteur ne peut donc lui fournir deux lettres ou plus. Comme sa longueur est $r$, chacun des $r$ facteurs doit fournir exactement une lettre. Son coefficient est ainsi

$$\boxed{\bigl(\varphi(w)\bigr)_{c_1\cdots c_r}=n_1\cdots n_r.}$$

Ce produit est non nul, tandis que la série unité a un coefficient nul sur tout mot non vide. Le noyau est donc trivial et **$\varphi$ est injectif**.

**Vérification sur un exemple.** Pour $w=a^2 b^{-3} a$, il faut suivre le coefficient du mot $aba$. Dans le produit $(1+a)^2(1+b)^{-3}(1+a)$, le premier facteur contribue par $2a$. Le deuxième fournit $-3b$ et le dernier fournit $a$. Le coefficient vaut donc $-6$. Les deux blocs en $a$ sont séparés par celui en $b$ et ne se confondent pas.

> [!PIEGE]
> Les lettres $c_i$ peuvent se répéter à distance. Seules deux lettres voisines doivent être distinctes pour que le raisonnement sur la contribution de chaque facteur soit valable.

## Bilan

**Trois méthodes à retenir**

- **Prouver l’unicité d’une réduction.** La longueur assure l’arrêt. L’étude des chevauchements et la récurrence forte assurent l’unicité. Une fois celle-ci acquise, on peut choisir l’ordre d’effacement le plus économique, comme en Q2.4.
- **Vérifier qu’une famille est une base.** Il faut à la fois produire tous les éléments et exclure les relations non triviales. En Q4.2.1, un changement de générateurs explicite suffit. En Q6.7, le retour aux symboles abstraits est assuré par la lecture des arêtes hors arbre.
- **Tester une injection par le noyau.** Pour un mot réduit non vide, on peut exhiber un bloc qui subsiste après réduction, un vecteur déplacé ou un coefficient non nul. Ces trois critères correspondent à Q4.4.2, Q8.1 et Q8.3.

**Pour reprendre le sujet.** Refaire Q5.1 et Q5.3 en précisant à chaque ligne s’il s’agit d’une égalité de mots ou d’une égalité dans le groupe. Puis reprendre le graphe de Q7.3 en choisissant pour arbre l’arête étiquetée $b$ de $s_0$ vers $s$. Les mots de base changent, tandis que le nombre d’arêtes hors arbre reste le même. C’est un contrôle concret du lien entre les parties 4, 6 et 7.
