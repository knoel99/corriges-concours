# X-ENS P prime — Deuxième composition de mathématiques 1990 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment reconnaître un endomorphisme à partir de quelques valeurs numériques ? La partie I (Q1 à Q5) commence par une situation où il suffit de connaître l’image d’un seul vecteur. La partie II (Q6 à Q8) étudie un groupe linéaire dont les éléments vérifient tous une même équation $g^s=I$. Pour établir sa finitude, on distingue ses éléments par des traces de produits dans le cas irréductible et par leurs blocs diagonaux dans le cas réductible.

L’option **P′** comprend la question préliminaire, repérée ici Q0, puis les parties I et II. La partie III du fascicule est réservée à M′. Le sujet précise qu’on peut utiliser en partie II le résultat énoncé en Q5, même si sa preuve est restée inachevée.

**Organisation des quatre heures.** On peut consacrer une quinzaine de minutes aux définitions et à Q0, deux heures à la partie I, une heure et quart à la partie II et garder une demi-heure pour revenir sur les difficultés. Les questions Q1, Q6a et Q7a demandent des arguments courts. En Q2d, réserver du temps à la réciproque. En Q8b, vérifier à quel moment intervient l’hypothèse sur les puissances.

On travaille sur un espace vectoriel complexe $E$ de dimension $n\ge 2$. On écrit $\mathcal L=\operatorname{End}_{\mathbb C}(E)$ et l’on note $I$ l’identité. Le produit $ab$ signifie que l’on applique d’abord $b$, puis $a$. Une sous-algèbre est ici un sous-espace stable par produit. L’énoncé ne suppose pas qu’elle contienne $I$.

## Question préliminaire

**Rappel de cours.** Soit $\mathcal S$ une famille d’endomorphismes. Un sous-espace $V$ est stable par cette famille lorsque chaque $a\in\mathcal S$ vérifie $a(V)\subseteq V$. La famille est irréductible si ses seuls sous-espaces stables communs sont $\{0\}$ et $E$.

### Q0

> [!INDICATION]
> Tester une droite pour la première famille. Pour la seconde, partir d’un vecteur non nul d’un sous-espace stable et chercher quelles images on peut lui prescrire.

#### Solution

L’endomorphisme nul envoie toute droite sur $\{0\}$, qui est contenu dans cette droite. Or une droite est non nulle et, puisque $n\ge 2$, strictement incluse dans $E$. On a donc un témoin de la **réductibilité de $\{0\}$**.

Soit maintenant $V$ un sous-espace stable par tous les endomorphismes de $E$. Si $V$ contient un vecteur $x\ne 0$, complétons-le en une base. Choisissons $y\in E$ arbitraire. Définissons l’endomorphisme $a$ qui envoie $x$ sur $y$ et annule les autres vecteurs de la base.

Par stabilité, $a(x)$ appartient à $V$. Comme $y$ était arbitraire, $V=E$. Ainsi **$\mathcal L$ est irréductible**.

## Partie I

On fixe une sous-algèbre irréductible $\mathcal A$ de $\mathcal L$ et un vecteur $x\in E$. L’évaluation $\widehat x$ est l’application linéaire définie sur $\mathcal A$ par

$$
\widehat x(a)=a(x).
$$

La difficulté est de suivre deux types de stabilité, l’un dans $E$, l’autre dans l’espace des endomorphismes.

### Q1

> [!INDICATION]
> Pour l’existence, commencer par trouver un seul sous-espace admissible. Examiner ensuite l’ensemble des dimensions possibles.

> [!INDICATION]
> Pour l’image, écrire ce que devient $m(e)$ sous l’action de $a$. Pour le noyau, chercher quels endomorphismes envoient $e$ sur zéro.

> [!INDICATION]
> À quelle hypothèse peut-on faire appel dans chacun des deux espaces ? Repérer où se trouve l’endomorphisme choisi au début de b.

#### Solution

**a. Existence d’un sous-espace minimal.** On cherche un sous-espace non nul $\mathcal M$ de $\mathcal A$ stable par multiplication à gauche. Autrement dit, pour tout $a\in\mathcal A$ et tout $m\in\mathcal M$, il faut que $am\in\mathcal M$.

L’algèbre $\mathcal A$ est non nulle d’après Q0 et possède elle-même cette propriété par stabilité du produit. On a donc au moins un candidat. Les dimensions des candidats sont des entiers compris entre $1$ et $n^2$. On choisit $\mathcal M$ de dimension minimale parmi eux.

**b. Image de l’évaluation.** Fixons un endomorphisme non nul $m_0\in\mathcal M$. Il existe $e\in E$ tel que $m_0(e)\ne 0$. Cette seule valeur suffit à montrer que l’image de $\mathcal M$ par $\widehat e$ est non nulle.

Prenons un vecteur quelconque de cette image, écrit $m(e)$ avec $m\in\mathcal M$. Pour tout $a\in\mathcal A$,

$$
a(m(e))=(am)(e).
$$

Le membre de droite appartient encore à l’image car $am\in\mathcal M$. Cette image est un sous-espace vectoriel de $E$ par linéarité. Sa stabilité et l’irréductibilité de $\mathcal A$ entraînent

$$
\boxed{\widehat e(\mathcal M)=E}.
$$

Le rang d’une application linéaire est au plus égal à la dimension de son espace de départ. Pour la restriction à $\mathcal M$, cela donne **$\dim\mathcal M\ge n$**.

**c. Noyau de l’évaluation.** Si $b$ appartient à $\ker\widehat e$, alors $b(e)=0$. En appliquant $a$ à ce vecteur, on trouve $(ab)(e)=0$, donc $ab\in\ker\widehat e$.

Les deux sous-espaces $\mathcal M$ et $\ker\widehat e$ sont stables par multiplication à gauche par $\mathcal A$. Il en va de même de leur intersection. Celle-ci ne contient pas $m_0$, donc sa dimension est strictement inférieure à celle de $\mathcal M$. Si elle était non nulle, on aurait un candidat de dimension plus petite qu’en a. Ainsi

$$
\boxed{\dim(\mathcal M\cap\ker\widehat e)=0}.
$$

**d. Conclusion.** La restriction $u_e=\widehat e|_{\mathcal M}$ est surjective par b. Son noyau est précisément l’intersection considérée en c, ce qui donne l’injectivité. Ainsi **$u_e$ est un isomorphisme et $\dim\mathcal M=n$**.

> [!METHODE]
> Le point à retenir pour la suite est l’unicité. Pour chaque $y\in E$, il existe exactement un $m\in\mathcal M$ tel que $m(e)=y$. On peut désormais définir une application sur $E$ en expliquant ce qu’elle fait aux vecteurs $m(e)$.

### Q2

> [!INDICATION]
> Partir d’un vecteur $y$ de $E$. Comment retrouver, grâce à Q1d, l’endomorphisme à évaluer en $x$ ?

> [!INDICATION]
> Dans la relation qui définit $h$, remplacer $m$ par $am$. Pour exploiter la commutation, appliquer ensuite $a$ à un vecteur propre de $h$.

> [!INDICATION]
> En d, distinguer les deux sens du mot « exactement ». Pour la réciproque, comparer deux applications qui s’annulent sur un hyperplan en choisissant une droite supplémentaire.

#### Solution

**a. Construction de $h$.** Écrivons $u_x=\widehat x|_{\mathcal M}$. Notons $h_x$ l’endomorphisme cherché pour faire apparaître sa dépendance en $x$. À partir de $y\in E$, on retrouve d’abord $m=u_e^{-1}(y)$. On veut envoyer $y$ sur $m(x)$. Il suffit donc de poser

$$
\boxed{h_x=u_x\circ u_e^{-1}}.
$$

La composée est linéaire et, par construction, $h_x(m(e))=m(x)$ pour tout $m\in\mathcal M$. Par surjectivité de $u_e^{-1}$, l’image de $h_x$ est l’ensemble des $m(x)$. Or $a(m(x))=(am)(x)$ et $am$ reste dans $\mathcal M$. Cette image est donc stable par $\mathcal A$.

Par irréductibilité, ou bien l’image est nulle et $h_x=0$, ou bien elle vaut $E$ et $h_x$ est surjectif. En dimension finie, un endomorphisme surjectif est bijectif. **Les deux possibilités sont bien l’endomorphisme nul et un automorphisme.**

**b. Commutation.** Calculons dans les deux ordres. Appliquer $h_x$ en premier donne

$$
a(h_x(m(e)))=a(m(x)).
$$

Dans l’autre ordre, $a(m(e))$ s’écrit $(am)(e)$. Puisque $am\in\mathcal M$, on peut utiliser la définition de $h_x$ pour cet élément et obtenir

$$
h_x(a(m(e)))=(am)(x).
$$

Les résultats sont identiques sur les vecteurs $m(e)$, lesquels parcourent tout $E$ d’après Q1. Par conséquent **$ah_x=h_xa$ pour chaque $a\in\mathcal A$**.

**c. Passage à une forme linéaire.** Sur $\mathbb C$, le polynôme caractéristique de $h_x$ possède une racine $\mu$. Soit $F_\mu=\ker(h_x-\mu I)$ le sous-espace propre correspondant. Pour $v\in F_\mu$, la commutation donne

$$
\begin{aligned}
h_x(a(v))&=a(h_x(v))\\
&=\mu\,a(v).
\end{aligned}
$$

On a donc $a(F_\mu)\subseteq F_\mu$ pour tout $a\in\mathcal A$. Le sous-espace $F_\mu$ est non nul, donc égal à $E$. Chaque vecteur satisfait alors l’équation propre, ce qui donne **$h_x=\lambda(x)I$** avec $\lambda(x)=\mu$.

Pour vérifier la linéarité du rapport, observons que pour tous vecteurs $x,y$ et tous scalaires $\alpha,\beta$, la linéarité de chaque $m$ donne

$$
u_{\alpha x+\beta y}=\alpha u_x+\beta u_y.
$$

En composant à droite avec l’application fixe $u_e^{-1}$, on obtient la même identité pour les $h_x$. On identifie ensuite les coefficients de $I$, qui est non nul. Ainsi

$$
\boxed{\lambda(\alpha x+\beta y)=\alpha\lambda(x)+\beta\lambda(y)}.
$$

Enfin $h_e$ est l’identité par construction, donc $\lambda(e)=1$.

**d. Rang et noyau commun.** Pour chaque $m\in\mathcal M$, les résultats de a et c donnent

$$
m(x)=\lambda(x)m(e).
$$

En particulier **$m(x-\lambda(x)e)=0$**. Fixons $m\ne 0$ dans $\mathcal M$. Par injectivité de $u_e$, son image $m(e)$ est non nulle. La formule montre que toutes les valeurs de $m$ sont proportionnelles à ce vecteur. L’image est donc exactement la droite $\mathbb C m(e)$ et **$m$ est de rang un**.

Toujours parce que $m(e)\ne 0$, on a $m(x)=0$ si et seulement si $\lambda(x)=0$. Tous les éléments non nuls de $\mathcal M$ ont donc pour noyau le même hyperplan $H=\ker\lambda$. C’est bien un hyperplan car $\lambda(e)=1$. Il ne dépend que de $\mathcal M$, puisqu’on le retrouve en prenant l’intersection des noyaux de tous ses éléments.

**Réciproque.** Prenons un endomorphisme quelconque $b$ de $E$ de noyau $H$. Par Q1d, il existe un élément $m\in\mathcal M$ ayant la même valeur que $b$ en $e$. Les deux applications s’annulent sur $H$. Comme $e$ est hors de cet hyperplan, on dispose de la décomposition

$$
E=H\oplus\mathbb C e.
$$

Les deux applications coïncident sur chacun des deux termes et donc sur $E$. On a prouvé que **tout endomorphisme de noyau $H$ appartient à $\mathcal M$**.

> [!METHODE]
> Dans une base commençant par $e$ et complétée par une base de $H$, les matrices de $\mathcal M$ ont une première colonne arbitraire et toutes leurs autres colonnes nulles. En dimension deux, la seule donnée à choisir est donc un vecteur à deux coordonnées. Cette image explique la dimension obtenue en Q1.

### Q3

> [!INDICATION]
> Imaginer que $\mathcal M_1$ occupe toute l’algèbre. Quel sous-espace de $E$ permettrait alors de tester l’irréductibilité ?

> [!INDICATION]
> Pour décomposer $a$, commencer par imposer la valeur en $e_1$ de sa composante dans $\mathcal M_1$. Examiner ensuite la différence.

> [!INDICATION]
> Pour itérer le procédé, garder toutes les conditions d’annulation imposées aux étapes précédentes. Vérifier quelle propriété se conserve et quel entier décroît.

#### Solution

**a. Inclusion stricte.** On renomme $\mathcal M,e,H$ en $\mathcal M_1,e_1,H_1$. Tout élément de $\mathcal M_1$ envoie $H_1$ sur $\{0\}$. Si $\mathcal M_1$ était égale à $\mathcal A$, l’hyperplan $H_1$ serait donc stable par l’algèbre entière. Sa dimension $n-1$ est strictement comprise entre $0$ et $n$, d’où une contradiction. Ainsi **$\mathcal M_1\subsetneq\mathcal A$**.

**b. Première décomposition.** Pour $a\in\mathcal A$, choisissons l’unique $m_1\in\mathcal M_1$ vérifiant $m_1(e_1)=a(e_1)$. Alors

$$
a=m_1+(a-m_1).
$$

Le second terme s’annule en $e_1$. L’intersection des deux sous-espaces est nulle par Q1c, d’où

$$
\boxed{\mathcal A=\mathcal M_1\oplus\ker\widehat e_1}.
$$

**c. Deuxième sous-espace.** Notons $K_1=\ker\widehat e_1$. L’inclusion stricte de a et la décomposition de b assurent que $K_1$ est non nul. D’après Q1c, il est stable par multiplication à gauche par tous les éléments de $\mathcal A$. Parmi ses sous-espaces non nuls ayant cette même propriété, choisissons $\mathcal M_2$ de dimension minimale.

Un élément non nul de $\mathcal M_2$ prend une valeur non nulle en un certain $e_2$. L’image de $\mathcal M_2$ par $\widehat e_2$ est alors non nulle et stable par $\mathcal A$. Elle vaut donc $E$. Le noyau de cette évaluation dans $\mathcal M_2$ est stable par multiplication à gauche et strictement inclus dans $\mathcal M_2$. Il est donc nul par minimalité. Comme en Q1, la restriction est bijective et **$\dim\mathcal M_2=n$**.

**d. Itération.** Partons de $K_0=\mathcal A$. Supposons construit un sous-espace $K_{i-1}$ non nul, stable par multiplication à gauche par $\mathcal A$. En y répétant c, on trouve un sous-espace $\mathcal M_i$ ayant cette stabilité et un vecteur $e_i$. La restriction $\widehat e_i|_{\mathcal M_i}$ est un isomorphisme sur $E$.

Pour tout $a\in K_{i-1}$, retranchons l’unique $m_i\in\mathcal M_i$ qui prend la même valeur en $e_i$. La différence reste dans $K_{i-1}$ et s’annule en $e_i$. On pose donc

$$
K_i=K_{i-1}\cap\ker\widehat e_i.
$$

L’intersection conserve la stabilité par multiplication à gauche. L’unicité de $m_i$ assure que la décomposition est directe, d’où

$$
\begin{aligned}
K_{i-1}&=\mathcal M_i\oplus K_i,\\
\dim K_i&=\dim K_{i-1}-n.
\end{aligned}
$$

Le procédé s’applique tant que le sous-espace restant est non nul. Une dimension entière ne peut décroître indéfiniment, donc $K_r=\{0\}$ pour un certain $r$. En reportant les décompositions successives, on obtient

$$
\boxed{\mathcal A=\mathcal M_1\oplus\cdots\oplus\mathcal M_r}.
$$

> [!PIEGE]
> Au deuxième passage, travailler dans $\ker\widehat e_2$ seul ferait perdre la condition d’annulation en $e_1$. C’est l’intersection avec $K_1$ qui permet de conserver la somme directe déjà obtenue.

### Q4

> [!INDICATION]
> Suivre un vecteur de l’intersection des hyperplans sous chaque terme de la décomposition de Q3d.

> [!INDICATION]
> Rassembler les formes $\ell_i$ dans une seule application à valeurs dans $\mathbb C^r$. Chercher à exprimer une forme nulle sur $V$ à l’aide des coordonnées de cette application.

> [!INDICATION]
> Faire deux comptes de dimensions, l’un dans le dual de $E$, l’autre dans l’algèbre des endomorphismes.

#### Solution

**a. Intersection des noyaux.** La preuve de Q2 utilise la stabilité de $\mathcal M$ par multiplication à gauche et la bijectivité d’une évaluation. Chaque $\mathcal M_i$ vérifie ces propriétés. Ses éléments non nuls ont donc un hyperplan commun pour noyau, noté $H_i$.

Soit $x$ dans $V=\bigcap_{i=1}^r H_i$. Pour $a\in\mathcal A$, écrivons $a=m_1+\cdots+m_r$ selon Q3d. Chaque $m_i$ s’annule en $x$, y compris si $m_i$ est l’application nulle. Ainsi **$a(V)=\{0\}$** pour tout $a$. En particulier $V$ est stable par $\mathcal A$. Il est contenu dans l’hyperplan $H_1$, donc distinct de $E$. Par irréductibilité, **$V=\{0\}$**.

**b. Orthogonal dans le dual.** L’orthogonal $V^\perp$ est ici l’ensemble des formes linéaires sur $E$ qui s’annulent sur $V$. Cette définition ne nécessite aucun produit scalaire.

Choisissons pour chaque $i$ une forme $\ell_i$ de noyau $H_i$. Toute combinaison linéaire de ces formes s’annule sur $V$. Pour établir la réciproque, introduisons l’application linéaire de $E$ dans $\mathbb C^r$ définie par

$$
L(x)=(\ell_1(x),\ldots,\ell_r(x)).
$$

Son noyau est précisément $V$. Soit $f\in V^\perp$. Si $L(x)=L(y)$, alors $x-y\in V$, donc $f(x)=f(y)$. On peut ainsi définir une forme linéaire $F$ sur $\operatorname{Im}L$ en posant

$$
F(L(x))=f(x).
$$

Complétons une base de $\operatorname{Im}L$ en une base de $\mathbb C^r$ et donnons à $F$ la valeur zéro sur les vecteurs ajoutés. La forme prolongée sur $\mathbb C^r$ s’écrit comme combinaison linéaire des formes coordonnées. En l’appliquant à $L(x)$, on obtient, pour des scalaires $c_1,\ldots,c_r$ indépendants de $x$,

$$
f(x)=c_1\ell_1(x)+\cdots+c_r\ell_r(x).
$$

Les deux inclusions sont prouvées. Ainsi

$$
\boxed{V^\perp=\operatorname{Vect}(\ell_1,\ldots,\ell_r)}.
$$

**c. Combien de termes ?** Toute forme s’annule sur le sous-espace nul. Par a et b, les $r$ formes engendrent donc $E^*$, de dimension $n$. Il faut **$r\ge n$**.

Par ailleurs, Q3 donne une somme directe de $r$ espaces de dimension $n$. Sa dimension $rn$ ne dépasse pas celle de $\mathcal L$, qui est $n^2$. On en tire $r\le n$, d’où **$r=n$**.

> [!PIEGE]
> On ne sait pas au début de b si les formes $\ell_i$ sont indépendantes. Le prolongement de $F$ évite de supposer que $L$ est surjective. C’est seulement à la fin de c que l’on peut conclure que les $\ell_i$ forment une base.

### Q5

> [!INDICATION]
> Utiliser l’inclusion de départ et les deux dimensions maintenant connues. Pour l’unicité, penser aussi à la question préliminaire.

#### Solution

La somme directe de Q3 comporte, d’après Q4, exactement $n$ termes de dimension $n$. Ainsi $\dim\mathcal A=n^2$. Or $\mathcal A$ est un sous-espace de $\mathcal L$, lui-même de dimension $n^2$. L’égalité des dimensions donne

$$
\boxed{\mathcal A=\mathcal L}.
$$

Réciproquement, $\mathcal L$ est bien irréductible d’après Q0. C’est donc **l’unique sous-algèbre irréductible de $\mathcal L$**.

> [!METHODE]
> On peut aussi voir comment reconstruire un endomorphisme $b$ quelconque. Prenons la base $(v_1,\ldots,v_n)$ de $E$ dont les formes coordonnées sont les $\ell_i$. La composante $x\mapsto\ell_i(x)b(v_i)$ est nulle ou de noyau $H_i$. Par la réciproque de Q2d, elle appartient à $\mathcal M_i$. La somme de ces composantes redonne $b$.

## Partie II

Soit $\mathcal G$ un sous-groupe de $\operatorname{GL}(E)$. On note $\langle\mathcal G\rangle$ le sous-espace vectoriel engendré par ses éléments. Pour $a\in\mathcal L$, la forme linéaire $t_a$ est définie par $t_a(b)=\operatorname{tr}(ab)$.

**Rappel de cours.** Dans un espace de dimension finie, les valeurs d’une base du dual sur un vecteur déterminent ce vecteur. En effet, elles déterminent par combinaison linéaire la valeur de toute forme sur ce vecteur, en particulier chacune de ses coordonnées dans une base fixée.

### Q6

> [!INDICATION]
> Pour établir l’injectivité, faire varier $b$ parmi les matrices qui ont un unique coefficient non nul. Suivre une colonne du produit $ab$.

> [!INDICATION]
> Avant d’utiliser Q5, vérifier séparément la stabilité par produit de l’espace engendré et la condition sur les sous-espaces de $E$.

#### Solution

**a. Une famille de formes linéaires.** Considérons l’application $T$ de $\mathcal L$ dans $\mathcal L^*$. Elle associe à chaque $a$ la forme $t_a$. La linéarité de la trace et la distributivité du produit donnent, pour tous scalaires $\alpha,\beta$ et tous endomorphismes $a,c$,

$$
t_{\alpha a+\beta c}=\alpha t_a+\beta t_c.
$$

Les espaces de départ et d’arrivée ont tous deux dimension $n^2$. Il suffit donc de montrer que $\ker T$ est nul.

Fixons une base $(v_1,\ldots,v_n)$ et notons $a_{ij}$ les coefficients de $a$. L’endomorphisme $E_{ij}$ envoie $v_j$ sur $v_i$ et annule les autres vecteurs de base. Le produit $aE_{ij}$ annule donc tous les vecteurs de base sauf éventuellement $v_j$. Celui-ci a pour image $a(v_i)$. Le seul terme diagonal qui puisse contribuer à la trace est le coefficient de $v_j$ dans $a(v_i)$. Cela donne

$$
\boxed{t_a(E_{ij})=a_{ji}}.
$$

Si $t_a$ est nulle, tous les coefficients de $a$ sont donc nuls. On a prouvé que **$T$ est un isomorphisme**.

**b. Utilisation de l’irréductibilité.** Supposons $\mathcal G$ irréductible. Prenons deux combinaisons linéaires finies d’éléments du groupe. Leur produit se développe sous la forme

$$
\left(\sum_i\alpha_i g_i\right)\left(\sum_j\beta_j h_j\right)=\sum_{i,j}\alpha_i\beta_j\,g_ih_j.
$$

Chaque $g_ih_j$ appartient à $\mathcal G$, donc le produit appartient à $\langle\mathcal G\rangle$. On a bien une sous-algèbre. Tout sous-espace stable par cette sous-algèbre l’est par chacun des éléments de $\mathcal G$, donc se réduit à $\{0\}$ ou vaut $E$. La sous-algèbre est **irréductible**.

Par Q5, $\langle\mathcal G\rangle=\mathcal L$. L’image d’une famille génératrice par une application linéaire surjective engendre tout l’espace d’arrivée. Appliquons ce résultat à $T$ et à la famille des éléments du groupe. On conclut que **la famille $(t_g)_{g\in\mathcal G}$ engendre $\mathcal L^*$**.

> [!PIEGE]
> La trace du seul endomorphisme $a$ renseigne peu sur ses coefficients. Par exemple $E_{12}$ est non nul et de trace nulle. C’est la liberté de choisir le second facteur dans $\operatorname{tr}(ab)$ qui permet de retrouver chaque coefficient.

### Q7

> [!INDICATION]
> Pour deux éléments du groupe, appliquer l’hypothèse sur la puissance directement à leur produit. Que peut-on en déduire sur ses valeurs propres ?

> [!INDICATION]
> En b, sélectionner une fois pour toutes des formes dans la famille de Q6b. Construire avec elles une application injective à valeurs dans un produit fini d’ensembles finis.

#### Solution

**a. Valeurs possibles des traces.** Il existe désormais un entier $s\ge 1$, le même pour tous les éléments du groupe, tel que $g^s=I$. Soient $g,g'\in\mathcal G$ et $u=gg'$. Puisque $u$ appartient à $\mathcal G$, on a $u^s=I$.

Si $u(v)=zv$ avec $v\ne 0$, alors

$$
\begin{aligned}
z^s v&=u^s(v)\\
&=v.
\end{aligned}
$$

Ainsi $z^s=1$. Le polynôme caractéristique de $u$ est scindé sur $\mathbb C$. Dans une base de trigonalisation, les $n$ termes diagonaux sont les valeurs propres comptées avec multiplicité. En les notant $z_1,\ldots,z_n$, on a

$$
\begin{aligned}
t_g(g')&=\operatorname{tr}(u)\\
&=z_1+\cdots+z_n.
\end{aligned}
$$

Chacun des termes a au plus $s$ valeurs possibles, les racines $s$-ièmes de l’unité. L’ensemble $F$ de toutes les traces ainsi obtenues est donc **fini, de cardinal au plus $s^n$**.

**b. Du nombre de traces au nombre d’éléments.** Si $\mathcal G$ est irréductible, Q6b permet d’extraire une base de $\mathcal L^*$ de la famille des formes $t_g$. Posons $d=n^2$ et notons cette base $(t_{g_1},\ldots,t_{g_d})$. À tout $g\in\mathcal G$, associons

$$
\Psi(g)=\bigl(t_{g_1}(g),\ldots,t_{g_d}(g)\bigr).
$$

Vérifions séparément les deux propriétés utiles.

- **Injectivité.** Si $\Psi(g)=\Psi(h)$, chacune des formes de la base s’annule sur $g-h$. Par combinaison linéaire, il en est de même de toute forme sur $\mathcal L$, notamment de chaque forme qui extrait un coefficient matriciel. Tous les coefficients de $g-h$ sont nuls, d’où $g=h$.
- **Finitude de l’ensemble d’arrivée.** Chaque $g_i$ appartient au groupe, ce qui permet d’appliquer a au couple $(g_i,g)$. Le vecteur $\Psi(g)$ appartient donc à $F^d$, ensemble fini indépendant de $g$.

Ainsi **$\mathcal G$ est fini**. On obtient même la majoration

$$
\lvert\mathcal G\rvert\le \lvert F\rvert^{n^2}.
$$

> [!PIEGE]
> Les éléments du groupe n’ont aucune raison de commuter. Écrire la puissance d’un produit comme le produit des puissances serait injustifié. L’appartenance du produit au groupe suffit ici.

### Q8

> [!INDICATION]
> Écrire la matrice de $g$ dans une base adaptée à $V\oplus W$. Identifier le bloc que la stabilité de $V$ oblige à annuler, puis multiplier deux telles matrices.

> [!INDICATION]
> Pour étudier l’injectivité du morphisme, prendre un élément de son noyau. Examiner successivement l’image de $g-I$, son action sur $V$ et son carré.

> [!INDICATION]
> Énoncer l’hypothèse de récurrence pour toutes les dimensions inférieures. Les deux sous-espaces obtenus ont-ils nécessairement la même dimension ?

#### Solution

**a. Les deux groupes images.** Supposons désormais $\mathcal G$ réductible. Il existe donc un sous-espace $V$ stable par $\mathcal G$, non nul et distinct de $E$. Soit $W$ un supplémentaire quelconque de $V$. Pour $v\in V$ et $w\in W$, les projecteurs associés vérifient

$$
\begin{aligned}
p(v+w)&=v,\\
q(v+w)&=w.
\end{aligned}
$$

La stabilité de $V$ assure que $g(v)$ est dans $V$. Pour $w\in W$, il faut en revanche décomposer $g(w)$ suivant les deux sous-espaces. On note $B_g$ la restriction de $pg$ à $W$. Avec les notations $g_V=g|_V$ et $g_W=(qg)|_W$ du sujet, on trouve

$$
g(v+w)=g_V(v)+B_g(w)+g_W(w).
$$

Dans une base de $V$ suivie d’une base de $W$, cela s’écrit

$$
g=\begin{pmatrix}g_V&B_g\\0&g_W\end{pmatrix}.
$$

Pour $g,h\in\mathcal G$, le produit a pour matrice

$$
gh=\begin{pmatrix}g_Vh_V&g_VB_h+B_gh_W\\0&g_Wh_W\end{pmatrix}.
$$

Les deux blocs diagonaux se multiplient indépendamment du bloc supérieur droit. On lit donc

$$
\begin{aligned}
(gh)_V&=g_Vh_V,\\
(gh)_W&=g_Wh_W.
\end{aligned}
$$

Pour $g=I$, les blocs diagonaux sont les identités de $V$ et de $W$. Multiplions $g$ et $g^{-1}$ dans les deux ordres. On voit que les blocs diagonaux de $g^{-1}$ sont les inverses des blocs diagonaux correspondants de $g$.

Les deux ensembles contiennent donc l’identité de leur espace et sont stables par produit et passage à l’inverse. Ce sont bien **des sous-groupes de $\operatorname{GL}(V)$ et $\operatorname{GL}(W)$**. Notons-les respectivement $\mathcal G_V$ et $\mathcal G_W$.

**b. Le bloc supérieur droit dans le noyau.** Les identités précédentes montrent que l’application $\Phi$ donnée par $g\mapsto(g_V,g_W)$ est un morphisme de groupes. Pour en calculer le noyau, supposons que $g_V=I_V$ et $g_W=I_W$. Alors

$$
(g-I)(v+w)=B_g(w).
$$

Or $q$ extrait $w$ de la somme. Puis $p$ prend la composante dans $V$ de $g(w)$. On en déduit

$$
\boxed{g=I+pgq}.
$$

Posons $N=pgq$. Son image est contenue dans $V$ et il s’annule sur $V$, car $q$ y est nul. Donc $N^2=0$. Comme $I$ commute avec $N$, le binôme de Newton s’applique. Seuls les termes de degrés zéro et un subsistent, d’où

$$
\boxed{g^s=I+s\,pgq}.
$$

L’hypothèse $g^s=I$ impose $s\,pgq=0$. Puisque $s$ est un entier strictement positif, il est non nul dans $\mathbb C$. Ainsi $pgq=0$ et $g=I$.

Le noyau de $\Phi$ se réduit donc à l’identité. Si deux éléments $g$ et $h$ ont les mêmes blocs diagonaux, $h^{-1}g$ appartient à ce noyau. Il vient $h^{-1}g=I$, donc $g=h$. **L’application $\Phi$ est injective.**

**c. Récurrence sur la dimension.** Les deux composantes de $\Phi$ respectent les produits, donc les puissances. En utilisant $g^s=I$, il vient

$$
\begin{aligned}
(g_V)^s&=(g^s)_V\\
&=I_V,\\
(g_W)^s&=(g^s)_W\\
&=I_W.
\end{aligned}
$$

Montrons par récurrence forte que, sur tout espace complexe de dimension finie positive, tout sous-groupe du groupe linéaire vérifiant l’équation de l’énoncé est fini.

- **En dimension un**, chaque automorphisme est la multiplication par un scalaire non nul. Ce scalaire doit être une racine $s$-ième de l’unité. Il y a donc au plus $s$ éléments.
- **En dimension $n\ge 2$**, supposons la propriété démontrée pour toutes les dimensions de $1$ à $n-1$. Si le groupe est irréductible, Q7b donne sa finitude. Sinon, les deux espaces $V$ et $W$ sont non nuls, de dimension strictement inférieure à $n$. Les identités ci-dessus permettent d’appliquer l’hypothèse de récurrence aux deux groupes images. Ceux-ci sont finis.

Dans ce dernier cas, l’injectivité de b donne

$$
|\mathcal G|\le |\mathcal G_V|\,|\mathcal G_W|.
$$

Le membre de droite est fini. La récurrence est achevée et **tout groupe $\mathcal G$ vérifiant l’hypothèse est fini**.

> [!METHODE]
> Pour comprendre l’utilité de l’hypothèse sur les puissances, considérer en dimension deux les matrices de diagonale $(1,1)$, de coefficient inférieur gauche nul et de coefficient supérieur droit $t$ arbitraire. La multiplication additionne les paramètres. Leurs blocs diagonaux sont tous identiques, mais la puissance $s$ remplace $t$ par $st$. Imposer cette puissance égale à l’identité élimine précisément cette liberté.

## Bilan

**Deux usages de l’injectivité.** En Q1, l’image d’un seul vecteur distingue les éléments d’un sous-espace bien choisi. En Q7, les valeurs de $n^2$ formes linéaires distinguent les éléments d’un groupe irréductible. Pour retrouver ces preuves, prendre deux objets donnant les mêmes valeurs et montrer que leur différence est nulle.

**Deux calculs à savoir refaire.** En Q6a, multiplier par $E_{ij}$ et prendre la trace permet de retrouver le coefficient d’indices inversés. En Q8, la multiplication par blocs montre à la fois pourquoi il faut projeter sur $W$ et pourquoi on peut appliquer la récurrence aux deux groupes images.

**Pour vérifier sa compréhension**, reprendre Q2d en écrivant $x$ comme somme d’un vecteur de $H$ et d’un multiple de $e$, puis refaire Q8b sans matrices. Dans les deux cas, connaître l’action d’un endomorphisme sur deux sous-espaces supplémentaires suffit à le déterminer.
