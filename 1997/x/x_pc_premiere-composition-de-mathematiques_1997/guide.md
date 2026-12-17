# X PC — Première composition de mathématiques 1997 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie l'équation différentielle $y''+qy=0$ sur $\mathbb R$, avec un coefficient $q$ continu. Comme dans l'énoncé, « positive » et « négative » s'entendent au sens large. Elle relie la **forme des solutions** à trois propriétés de $q$ abordées au fil des questions. L'existence et l'unicité pour toute donnée de Cauchy sont admises et servent dès la Q5. L'équation assure que toute solution est de classe $\mathcal C^2$. On note $S$ l'espace vectoriel réel des solutions.

- **Première partie, Q1 à Q3.** La convexité fournit des inégalités de pente. La distinction entre une demi-droite et la droite entière prépare les applications à $y$ et à $y^2$.
- **Deuxième partie, Q4 à Q7.** Lorsque $q\le 0$, on applique la convexité à $y^2$ pour étudier les zéros et la bornitude. La Q7 demande ensuite une comparaison sur les deux demi-droites.
- **Troisième partie, Q8 à Q15.** Le wronskien donne le déterminant de la translation. L'étude spectrale en dimension deux détermine la bornitude des solutions et mène à une première preuve de l'existence de zéros.
- **Quatrième partie, Q16 à Q18.** La constance du wronskien relie les zéros de deux solutions. La dernière question revient à la convexité et exploite l'intégrale de $q$ sur une période.

Les Q1, Q4, Q8 à Q10 et Q14 demandent des arguments courts qui servent d'appui pour la suite. Il est judicieux de traiter d'abord ces points lorsqu'on arrive à leur partie, puis de réserver un temps de rédaction aux Q7b, Q15 et Q16 à Q18. Pour chacune, essayer la question avant de consulter les indications. Les lettres a), b), c) et d) des indications renvoient aux sous-questions du sujet.

## Première partie

**Rappel de cours.** Pour une fonction convexe, le graphe est sous la corde reliant deux points de la courbe. Si la fonction est dérivable, il est aussi au-dessus de chacune de ses tangentes. Les questions de cette partie ne supposent pas que $f$ est dérivable. La corde est donc l'outil de départ.

### Q1

> [!INDICATION]
> Placer le point d'abscisse $t$ entre les points du graphe situés aux deux zéros. Utiliser ensuite l'hypothèse de signe.

#### Solution

Pour $t\in[t_1,t_2]$, on écrit $t=(1-\lambda)t_1+\lambda t_2$ avec $\lambda\in[0,1]$. Par convexité,

$$
f(t)\le (1-\lambda)f(t_1)+\lambda f(t_2).
$$

Le membre de droite est nul. Comme $f(t)\ge 0$, **la fonction $f$ est nulle sur $[t_1,t_2]$.**

### Q2

> [!INDICATION]
> Pour comparer deux pentes issues de $c$, placer la plus petite des deux abscisses sur le segment qui joint $c$ à la plus grande.

> [!INDICATION]
> Combiner l'ordre des pentes avec le majorant de $f$. Pour comparer deux valeurs arbitraires de $f$, déplacer l'origine de la corde.

#### Solution

Soient $c<s<t$. Le point $s$ est une combinaison convexe de $c$ et $t$. Le poids de $t$ est $(s-c)/(t-c)$. La convexité donne donc

$$
f(s)-f(c)\le \frac{s-c}{t-c}\bigl(f(t)-f(c)\bigr).
$$

Ainsi $\varphi(s)\le\varphi(t)$. Si $M$ est un majorant de $f$ sur $[c,+\infty[$, alors

$$
\varphi(t)\le \frac{M-f(c)}{t-c}.
$$

Fixons $s>c$. On fait tendre $t$ vers $+\infty$ dans la majoration de $\varphi(s)$ par le membre de droite. On obtient $\varphi(s)\le 0$.

La fonction $\varphi$ est croissante et majorée par zéro. **Elle admet donc en $+\infty$ une limite réelle inférieure ou égale à zéro.**

Soient $c\le x<t$. Puisque $f$ reste convexe et majorée sur $[x,+\infty[$, on applique la même majoration des pentes avec $x$ pour origine. On obtient $(f(t)-f(x))/(t-x)\le 0$.

**La fonction $f$ est décroissante sur $[c,+\infty[$.**

> [!PIEGE]
> La croissance de $\varphi$ compare des pentes de même origine. Une pente négative issue de $c$ compare seulement $f(t)$ à $f(c)$. Pour la décroissance sur toute la demi-droite, il faut pouvoir placer l'origine en n'importe quel point $x\ge c$.

### Q3

> [!INDICATION]
> Appliquer la Q2 sur des demi-droites. Quelle fonction réfléchie permet d'obtenir une information sur les pentes dans l'autre sens ?

#### Solution

Soit $f$ convexe et majorée sur $\mathbb R$. La Q2, appliquée sur toutes les demi-droites $[c,+\infty[$, montre que $f$ est décroissante sur $\mathbb R$.

La fonction $t\mapsto f(-t)$ est aussi convexe et majorée sur $\mathbb R$, donc décroissante. Par conséquent $f$ est croissante et décroissante. **Elle est constante.**

## Deuxième partie

**Rappel de cours.** Une fonction de classe $\mathcal C^2$ est convexe sur un intervalle si et seulement si sa dérivée seconde y est positive ou nulle. L'unicité admise s'applique en tout point de $\mathbb R$. Une solution dont la valeur et la dérivée s'annulent au même point coïncide avec la solution nulle sur toute la droite.

Dans cette partie, $q\le 0$ et $q$ est non identiquement nulle.

### Q4

> [!INDICATION]
> Dériver le carré deux fois, puis éliminer la dérivée seconde de $y$ à l'aide de l'équation.

#### Solution

Pour toute solution $y$, on a

$$
(y^2)''(t)=2\bigl(y'(t)^2-q(t)y(t)^2\bigr).
$$

Les deux termes entre parenthèses sont positifs ou nuls, donc **$y^2$ est convexe sur $\mathbb R$.**

### Q5

> [!INDICATION]
> Identifier la fonction à laquelle appliquer la Q1. Choisir ensuite un point où l'on connaît simultanément deux données de Cauchy.

#### Solution

Si $y$ possède deux zéros distincts $t_1<t_2$, il en va de même pour la fonction positive et convexe $y^2$. La Q1 montre que $y^2$ et donc $y$ s'annulent sur $[t_1,t_2]$.

En un point intérieur, $y$ et $y'$ sont nulles. L'unicité du problème de Cauchy donne **$y\equiv 0$ sur $\mathbb R$.**

> [!PIEGE]
> Deux zéros ne donnent pas directement une donnée de Cauchy nulle. C'est l'annulation sur un intervalle qui fournit aussi une dérivée nulle au même point.

### Q6

> [!INDICATION]
> Revenir à la Q3. Après en avoir tiré sa conséquence pour $y^2$, exploiter la formule de la Q4 en un point judicieusement choisi.

#### Solution

Si $y$ est bornée, alors $y^2$ est convexe et majorée sur $\mathbb R$. Elle est donc constante d'après la Q3. Choisissons $t_*$ tel que $q(t_*)<0$. Comme $(y^2)''(t_*)=0$, la Q4 donne

$$
y'(t_*)^2+(-q(t_*))y(t_*)^2=0.
$$

Le premier terme est un carré et le coefficient $-q(t_*)$ du second carré est strictement positif. L'annulation de la somme impose donc $y(t_*)=0$. Par suite, la constante $y^2$ est nulle. **La seule solution bornée est la solution nulle.**

> [!PIEGE]
> L'hypothèse que $q$ est non identiquement nulle est utilisée au choix de $t_*$. Pour $q\equiv 0$, toute fonction constante résout $y''=0$ et est bornée.

### Q7

> [!INDICATION]
> a) Étudier la tangente au graphe de $y^2$ en zéro. Pour passer d'une borne sur $y^2$ à une borne sur $y$, se servir de la continuité.

> [!INDICATION]
> b) Partir des exponentielles qui résolvent l'équation constante. Écrire ensuite l'équation satisfaite par la différence entre les deux solutions.

> [!INDICATION]
> b) Factoriser l'opérateur du second ordre en deux opérateurs du premier ordre. Pour étudier les temps négatifs, regarder la différence réfléchie par rapport à zéro.

#### Solution

**a)** La fonction $y^2$ est convexe et sa dérivée en zéro est nulle. Elle est au-dessus de sa tangente horizontale en zéro, donc $y(t)^2\ge y_0^2$ pour tout $t$.

Comme $y_0>0$, cette borne exclut tout zéro de $y$. Par continuité, $y$ garde le signe de $y(0)$. La borne suivante vaut donc pour tout réel $t$.

$$
\boxed{y(t)\ge y_0.}
$$

L'équation donne alors $y''=-qy\ge 0$ et **$y$ est convexe.**

**b)** L'équation à coefficient constant a pour solutions les combinaisons linéaires de $e^{\omega t}$ et $e^{-\omega t}$. Les deux conditions initiales donnent

$$
\boxed{Y(t)=y_0\cosh(\omega t).}
$$

Posons $w=y-Y$ et $g=(-q-\omega^2)y$. D'après a) et l'hypothèse sur $q$, $g\ge 0$. On a $w(0)=w'(0)=0$ et

$$
w''-\omega^2w=g.
$$

On traite d'abord les temps positifs. Le choix $h=w'-\omega w$ transforme le membre de gauche en $h'+\omega h$. Le facteur intégrant du premier ordre est $e^{\omega t}$. Pour ce $h$, on a $h(0)=0$ et

$$
(e^{\omega t}h(t))'=e^{\omega t}g(t).
$$

Le membre de droite est positif ou nul, donc $h(t)\ge 0$ pour $t\ge 0$. Comme

$$
(e^{-\omega t}w(t))'=e^{-\omega t}h(t),
$$

on obtient $w(t)\ge 0$ pour $t\ge 0$.

Pour les temps négatifs, la dérivée seconde de la fonction réfléchie vaut $w''(-t)$. Sa dérivée première vaut $-w'(-t)$ et s'annule en zéro. La fonction $t\mapsto w(-t)$ satisfait la même équation avec second membre $t\mapsto g(-t)\ge 0$ et données initiales nulles. Le même argument donne $w(t)\ge 0$ pour $t\le 0$.

On obtient la comparaison sur toute la droite.

$$
\boxed{y(t)\ge y_0\cosh(\omega t).}
$$

> [!METHODE]
> Pour comparer deux solutions issues des mêmes données, écrire l'équation de leur différence. L'identité $(e^{at}v)'=e^{at}(v'+av)$ permet de tirer un signe à partir d'un second membre de signe connu et d'une valeur initiale nulle.

> [!PIEGE]
> Un argument d'intégration à partir de zéro dépend du sens du temps. La réflexion transforme l'étude des temps négatifs en un second problème sur les temps positifs, même si $q$ n'est pas paire.

## Troisième partie

**Rappel de cours.** La $j$-ième colonne d'une matrice d'endomorphisme contient les coordonnées de l'image du $j$-ième vecteur de la base. Pour une matrice de taille deux, le polynôme caractéristique s'obtient avec la trace et le déterminant. Deux vecteurs propres associés à des valeurs propres distinctes sont linéairement indépendants. Ici les vecteurs sont des fonctions. Il faudra revenir à l'action de l'endomorphisme sur leurs valeurs pour conclure sur leur comportement.

### Q8

> [!INDICATION]
> Dériver l'expression proposée avant d'utiliser les équations satisfaites par $y$ et par $z$.

#### Solution

Pour deux solutions $y,z$, posons $W(y,z)=yz'-y'z$. En dérivant,

$$
W(y,z)'=yz''-y''z.
$$

L'équation donne $z''=-qz$ et $y''=-qy$. Les deux termes se compensent, donc $W(y,z)'=0$. **Le wronskien $W(y,z)$ est constant.**

### Q9

> [!INDICATION]
> Les deux solutions de référence ont pour données initiales les deux vecteurs de la base canonique de $\mathbb R^2$. Utiliser ces données pour obtenir les coordonnées de toute solution.

> [!INDICATION]
> Évaluer le wronskien au point où les données sont imposées. Examiner ce qui se passerait au point d'un éventuel zéro commun.

#### Solution

Pour toute solution $y$, la combinaison $y(0)y_1+y'(0)y_2$ a les mêmes données initiales que $y$ en zéro. Elle lui est donc égale.

De plus, la combinaison $a y_1+b y_2$ a pour valeur $a$ et pour dérivée $b$ en zéro. **La famille $(y_1,y_2)$ est une base de $S$.**

La Q8 permet de calculer $W(y_1,y_2)$ en zéro. Les conditions initiales donnent

$$
\boxed{W(y_1,y_2)=1.}
$$

Un zéro commun annulerait le wronskien. **Les fonctions $y_1$ et $y_2$ n'ont aucun zéro commun.**

### Q10

> [!INDICATION]
> Vérifier que $t\mapsto y(-t)$ résout la même équation, puis suivre l'effet de la réflexion sur la valeur et la dérivée à l'origine.

#### Solution

Si $q$ est paire, la fonction $t\mapsto y(-t)$ est solution dès que $y$ l'est. Ses données initiales à l'origine sont $(y(0),-y'(0))$.

Pour $y_1$, ces données coïncident avec celles de $y_1$. Pour $y_2$, elles coïncident avec celles de $-y_2$. Par unicité, **$y_1$ est paire et $y_2$ est impaire.**

> [!PIEGE]
> La réflexion change le signe de la dérivée première à l'origine. Pour exploiter l'unicité, vérifier les deux données initiales avant de comparer les fonctions.

### Q11

> [!INDICATION]
> a)–b) Substituer la fonction translatée dans l'équation. Examiner le décalage qui ramène une fonction à sa position initiale.

> [!INDICATION]
> c) Utiliser les données initiales pour calculer les colonnes. Reconnaître dans le déterminant une expression étudiée à la Q8.

> [!INDICATION]
> d) Calculer les colonnes directement à partir de l'application inverse obtenue en b).

#### Solution

**a)** La translation $\mu$ définie par $(\mu y)(t)=y(t+\pi)$ est linéaire. Par périodicité de $q$,

$$
(\mu y)''(t)+q(t)(\mu y)(t)=y''(t+\pi)+q(t+\pi)y(t+\pi).
$$

Le membre de droite est nul pour $y\in S$. **Ainsi $\mu$ est un endomorphisme de $S$.**

**b)** La translation par $-\pi$ préserve également $S$, puisque $q(t-\pi)=q(t)$. La composition dans les deux ordres est $\operatorname{Id}_S$, donc **$\mu$ est inversible** et

$$
\boxed{(\mu^{-1}y)(t)=y(t-\pi).}
$$

**c)** Les coordonnées de $\mu y_j$ sont sa valeur et sa dérivée en zéro, d'après la Q9. Ainsi

$$
\boxed{M=\begin{pmatrix}
y_1(\pi)&y_2(\pi)\\
y_1'(\pi)&y_2'(\pi)
\end{pmatrix}.}
$$

Le premier coefficient de chaque colonne est obtenu en évaluant la fonction translatée en zéro. Le second est obtenu en y évaluant sa dérivée, donc sans changer le sens du décalage. Le déterminant de $M$ est le wronskien $W(y_1,y_2)$ évalué en $\pi$. On obtient $\det M=1$. La formule d'inversion d'une matrice de taille deux donne

$$
\boxed{M^{-1}=\begin{pmatrix}
y_2'(\pi)&-y_2(\pi)\\
-y_1'(\pi)&y_1(\pi)
\end{pmatrix}.}
$$

**d)** En appliquant le calcul des coordonnées à la translation par $-\pi$, on obtient

$$
\boxed{M^{-1}=\begin{pmatrix}
y_1(-\pi)&y_2(-\pi)\\
y_1'(-\pi)&y_2'(-\pi)
\end{pmatrix}.}
$$

### Q12

> [!INDICATION]
> a) Comparer une entrée diagonale dans les deux écritures de $M^{-1}$. Utiliser la parité établie à la Q10.

> [!INDICATION]
> b) Calculer à l'aide de la trace et du déterminant.

#### Solution

**a)** Les deux expressions de l'entrée supérieure gauche de $M^{-1}$ donnent $y_2'(\pi)=y_1(-\pi)$. Par parité de $y_1$, on en déduit

$$
\boxed{y_2'(\pi)=y_1(\pi).}
$$

Ce sont les deux coefficients diagonaux de $M$.

**b)** Dans la suite de cette partie, $q$ est paire et $\pi$-périodique. On note $\alpha$ la valeur commune des coefficients diagonaux. La trace de $M$ vaut $2\alpha$ et son déterminant vaut $1$. Par conséquent,

$$
\boxed{\chi_\mu(X)=X^2-2\alpha X+1.}
$$

### Q13

> [!INDICATION]
> a) Étudier le discriminant, puis le produit des racines. Pour une fonction propre, comparer ses valeurs aux points espacés d'une période, dans les deux sens.

> [!INDICATION]
> b) Vérifier que la translation préserve la bornitude. Construire une combinaison de $y$ et de sa translatée qui efface l'une de ses composantes propres.

#### Solution

**a)** Pour $|\alpha|>1$, le polynôme caractéristique possède deux racines réelles distinctes, de produit $1$. On les note $\lambda_1,\lambda_2$ avec $|\lambda_1|>1$ et $|\lambda_2|<1$.

En effet, leurs modules ont pour produit $1$. Un module égal à $1$ donnerait une racine réelle égale à $1$ ou $-1$, donc une racine double, puisque les racines sont réciproques. Chacune possède un vecteur propre non nul, et les deux vecteurs propres forment une base de $S$.

Soit $u$ l'un de ces vecteurs et $\lambda$ sa valeur propre. Pour tout $t$ et tout entier relatif $n$, l'itération de la relation propre donne

$$
u(t+n\pi)=\lambda^n u(t).
$$

Pour les entiers négatifs, cette relation s'obtient en appliquant la translation inverse, qui agit sur $u$ par le facteur $1/\lambda$. Fixons $t$ tel que $u(t)\ne 0$.

Si $|\lambda|>1$, les valeurs obtenues sont de module arbitrairement grand lorsque $n$ tend vers $+\infty$. Si $|\lambda|<1$, on obtient le même résultat lorsque $n$ tend vers $-\infty$. **Les deux vecteurs propres sont des solutions non bornées.**

**b)** Soit $y$ une solution bornée. Écrivons $y=a u_1+b u_2$ dans la base propre associée à $\lambda_1,\lambda_2$. La fonction $\mu y$ est bornée, donc la fonction suivante l'est aussi

$$
\mu y-\lambda_2 y=a(\lambda_1-\lambda_2)u_1.
$$

Il s'ensuit que $a=0$, puis $b=0$ puisque $u_2$ est non bornée. **La seule solution bornée est la solution nulle.**

> [!PIEGE]
> L'une des composantes propres croît quand on avance en temps et l'autre quand on recule. La conclusion porte sur la bornitude sur $\mathbb R$. Pour traiter une somme, l'extraction d'une composante par la translation dispense de supposer que la croissance subsiste après addition.

### Q14

> [!INDICATION]
> Pour chaque valeur de $\alpha$, choisir un vecteur propre réel et traduire la relation propre en une identité sur les valeurs de la fonction. Au besoin, appliquer deux fois la translation.

#### Solution

**a)** Pour $\alpha=1$, le polynôme caractéristique s'annule en $1$. Un vecteur propre $u$ associé vérifie $\mu u=u$. **La fonction $u$ est périodique de période $\pi$.**

**b)** Pour $\alpha=-1$, le polynôme caractéristique s'annule en $-1$. Un vecteur propre $u$ associé vérifie $u(t+\pi)=-u(t)$.

Une seconde translation donne $u(t+2\pi)=u(t)$. **La fonction $u$ est périodique de période $2\pi$.**

> [!PIEGE]
> Une période est un décalage qui laisse la fonction inchangée. L'énoncé ne demande pas la plus petite période strictement positive. Avec la valeur propre $-1$, une translation d'une période de $q$ change le signe de la solution, et deux translations rétablissent sa valeur.

### Q15

> [!INDICATION]
> a) Le déterminant fixe le produit des deux coefficients hors diagonale. Essayer de changer l'échelle du second vecteur de la base. Chercher ensuite une quantité préservée par la rotation.

> [!INDICATION]
> b) Utiliser le wronskien pour savoir où le dénominateur s'annule et la bornitude pour contrôler son inverse. Intégrer l'inégalité obtenue.

> [!INDICATION]
> c) Sous l'hypothèse d'absence de zéro, dériver l'arctangente proposée et reconnaître le numérateur. Utiliser la parité pour obtenir un second zéro.

#### Solution

**a)** Supposons $|\alpha|<1$ et posons $\beta=\sqrt{1-\alpha^2}$. Notons $b$ le coefficient supérieur droit de $M$ et $c$ son coefficient inférieur gauche. Le déterminant donne

$$
bc=-\beta^2.
$$

En particulier, $c\ne 0$. Dans l'image de $y_1$, la composante suivant $y_2$ vaut $c y_2$.

On choisit donc $u_1=y_1$ et $u_2=(c/\beta)y_2$ pour que cette composante s'écrive $\beta u_2$. Ces fonctions forment une base puisque $c/\beta$ est non nul. En utilisant les colonnes de $M$, on obtient

$$
\mu u_1=\alpha u_1+\beta u_2.
$$

$$
\mu u_2=-\beta u_1+\alpha u_2.
$$

Ainsi

$$
\boxed{\operatorname{Mat}_{(u_1,u_2)}(\mu)=
\begin{pmatrix}
\alpha&-\beta\\
\beta&\alpha
\end{pmatrix}.}
$$

C'est la matrice de la rotation d'angle $\arccos\alpha$, puisque $\beta>0$ et $\alpha^2+\beta^2=1$. Pour passer à la bornitude des fonctions, on évalue les deux relations de translation en $t$. Le couple de valeurs à l'instant $t+\pi$ s'obtient à partir du couple en $t$ par la transposée de la matrice ci-dessus. Cette transposée conserve la norme euclidienne, d'où

$$
u_1(t+\pi)^2+u_2(t+\pi)^2=u_1(t)^2+u_2(t)^2.
$$

La somme des carrés est continue et $\pi$-périodique, donc bornée sur $\mathbb R$ par son maximum sur $[0,\pi]$. **Les fonctions $u_1,u_2$ et toutes leurs combinaisons linéaires sont bornées.**

**b)** Posons $r=\sqrt{y_1^2+y_2^2}$. La Q9 donne $r(t)>0$ car $y_1$ et $y_2$ ne s'annulent jamais simultanément. La fonction $1/r^2$ est donc définie et continue sur $\mathbb R$.

Comme $y_1$ et $y_2$ sont bornées, leur somme de carrés est majorée. Soit $B>0$ un majorant de $r$. Alors

$$
\boxed{\frac{1}{r(t)^2}\ge\frac{1}{B^2}.}
$$

Si $F$ est une primitive de $1/r^2$, alors, pour $t\ge 0$,

$$
F(t)-F(0)\ge\frac{t}{B^2}.
$$

**Aucune de ces primitives n'est majorée sur $[0,+\infty[$.**

**c)** Supposons $y_1$ sans zéro strictement positif. Comme $y_1(0)=1$, la fonction $A=\arctan(y_2/y_1)$ est définie sur $[0,+\infty[$. En dérivant le quotient, le wronskien apparaît au numérateur et $y_1^2$ au dénominateur. La dérivée de l'arctangente fournit le facteur $1/(1+(y_2/y_1)^2)$. Le produit donne

$$
A'(t)=\frac{W(y_1,y_2)(t)}{y_1(t)^2+y_2(t)^2}.
$$

Ainsi $A'=1/r^2$, ce qui contredit la bornitude de l'arctangente d'après b). **Il existe un zéro strictement positif de $y_1$.** Par parité, son opposé est un second zéro distinct.

> [!METHODE]
> La conservation de la norme dans la base de rotation ramène la borne à un seul segment de longueur $\pi$. Le retour à la base initiale se fait ensuite par combinaisons linéaires.

> [!PIEGE]
> Pour minorer $1/r^2$, il faut majorer $r$. La non-annulation de $r$ est utile pour définir l'inverse sur toute la droite. Dans le calcul de l'arctangente, la non-annulation requise est celle de $y_1$ sur l'intervalle considéré.

## Quatrième partie

**Rappel de cours.** L'ensemble des zéros d'une fonction continue est fermé, et un sous-ensemble fermé et non vide d'un segment a un minimum. En outre, une fonction continue qui ne s'annule pas sur un intervalle y garde un signe strict. Ces deux faits justifient le passage de deux zéros quelconques à deux zéros consécutifs.

### Q16

> [!INDICATION]
> a) Quelles seraient les données de Cauchy en $a$ si la dérivée y était nulle ? Utiliser ensuite un taux d'accroissement.

> [!INDICATION]
> b) Écarter d'abord un petit voisinage de $a$ à droite. Chercher un minimum parmi les zéros restants jusqu'à $a'$.

> [!INDICATION]
> c) Évaluer le wronskien aux deux extrémités. Déterminer les signes des dérivées en examinant le signe de $y$ entre les deux zéros.

#### Solution

**a)** Si $y(a)=y'(a)=0$, l'unicité donne la solution nulle. Ainsi $y'(a)\ne 0$. Comme

$$
\lim_{t\to a}\frac{y(t)}{t-a}=y'(a),
$$

le quotient reste non nul au voisinage de $a$, pour $t\ne a$. **Le zéro $a$ est isolé.**

**b)** D'après a), on peut choisir $\delta>0$ tel que $y$ ne s'annule pas sur $]a,a+\delta]$. On choisit $\delta$ assez petit pour avoir $a+\delta<a'$.

L'ensemble des zéros de $y$ dans $[a+\delta,a']$ est compact et non vide. Son minimum $b$ est **le premier zéro strictement après $a$.**

**c)** Quitte à remplacer $y$ par son opposée, on a $y>0$ sur $]a,b[$. Au point $a$, le taux d'accroissement pris par la droite est positif. Au point $b$, le taux d'accroissement pris par la gauche est négatif.

Les limites ont ces signes au sens large, et la Q16a exclut qu'elles soient nulles. On a donc $y'(a)>0$ et $y'(b)<0$.

Si $z$ ne s'annulait pas sur $[a,b]$, ses valeurs aux extrémités auraient le même signe strict. Or

$$
W(y,z)(a)=-y'(a)z(a).
$$

$$
W(y,z)(b)=-y'(b)z(b).
$$

Ces deux valeurs seraient de signes opposés, en contradiction avec la Q8. **La fonction $z$ a au moins un zéro dans $[a,b]$.**

### Q17

> [!INDICATION]
> Se demander si le raisonnement de la Q15c fonctionne sur une demi-droite commençant après zéro.

> [!INDICATION]
> Pour appliquer la Q16c, choisir des intervalles formés par deux zéros consécutifs de $y_1$. Prendre garde aux extrémités qu'ils pourraient partager.

#### Solution

Les zéros de $y_1$ sont arbitrairement grands. En effet, s'il existait une demi-droite $[A,+\infty[$ dépourvue de zéros de $y_1$, le calcul de la Q15c donnerait sur cette demi-droite

$$
\frac{\mathrm d}{\mathrm dt}\arctan\!\left(\frac{y_2(t)}{y_1(t)}\right)=\frac{1}{r(t)^2}.
$$

La borne inférieure $1/B^2>0$ de la Q15b imposerait alors une croissance au moins linéaire à cette arctangente, ce qui est impossible puisque l'arctangente est bornée.

En partant d'un zéro de $y_1$, la Q16b permet de définir de proche en proche une suite strictement croissante $(a_n)_{n\ge 0}$ de zéros consécutifs. Pour toute solution $z$, la Q16c fournit un zéro de $z$ dans chacun des intervalles $[a_{2n},a_{2n+1}]$. Ils sont deux à deux disjoints. **Toute solution possède donc une infinité de zéros.**

> [!PIEGE]
> La périodicité de $q$ garantit que la translatée de $y_1$ est encore solution. La preuve des zéros arbitrairement grands repose sur la borne de $1/r^2$, qui vaut sur toutes les demi-droites.

### Q18

> [!INDICATION]
> Supposer qu'une solution garde un signe strict à partir d'un point $A$. Après un éventuel changement de signe, appliquer la Q2 à une fonction convexe construite à partir de $y$.

> [!INDICATION]
> Intégrer l'équation sur un nombre entier de périodes. Quelle quantité strictement positive est fournie par une seule période ?

#### Solution

Supposons qu'il existe une solution $y$ qui ne s'annule pas sur une demi-droite $[A,+\infty[$. Quitte à remplacer $y$ par $-y$, on a $y>0$ sur cette demi-droite.

La fonction $-y$ y est majorée par zéro et convexe car $(-y)''=qy\ge 0$. D'après la Q2, $-y$ est décroissante.

Ainsi $y(t)\ge y(A)>0$ et $y'(t)\ge 0$ pour $t\ge A$.

Posons

$$
I=\int_A^{A+\pi}q(s)\,\mathrm ds.
$$

La fonction $q$ est continue, positive et non identiquement nulle. Si $I$ était nul, la continuité et la positivité de $q$ impliqueraient son annulation sur $[A,A+\pi]$. Par périodicité, elle serait alors nulle sur $\mathbb R$.

Ainsi $I>0$. En découpant $[A,A+n\pi]$ en $n$ périodes, on obtient une intégrale égale à $nI$. Pour tout entier $n\ge 1$, l'équation donne

$$
y'(A+n\pi)-y'(A)=-\int_A^{A+n\pi}q(s)y(s)\,\mathrm ds.
$$

Par conséquent,

$$
y'(A+n\pi)\le y'(A)-ny(A)I.
$$

Pour $n$ assez grand, le membre de droite est strictement négatif, ce qui contredit $y'\ge 0$. **Toute solution a donc des zéros arbitrairement grands, et en particulier une infinité de zéros.**

## Bilan

Quatre arguments sont à savoir reproduire.

- **Convexité.** Comparer les pentes issues de la même origine, puis déplacer cette origine. Pour une solution dont le signe peut changer, le carré donne accès à la convexité et à une fonction positive.
- **Données de Cauchy.** Comparer les valeurs et les dérivées au même point pour identifier des solutions. Ces données donnent aussi un moyen direct de calculer les colonnes de la matrice de translation.
- **Asymptotique.** Passer des valeurs propres à la suite des valeurs d'une fonction sur $t+\pi\mathbb Z$. Dans le cas d'une rotation, utiliser la conservation de la norme et la continuité sur un segment.
- **Zéros.** Exploiter le wronskien soit en dérivant une arctangente sur un intervalle où le quotient existe, soit en comparant ses valeurs aux extrémités de deux zéros consécutifs. Lorsque $q\ge 0$ est périodique et non identiquement nulle, relire la preuve de la Q18 pour voir comment la convexité rend possible l'accumulation d'une quantité strictement positive à chaque période.

Pour s'entraîner, refaire la Q7b sur chaque demi-droite, justifier la bornitude en Q15a à partir des deux relations de translation, puis reprendre les Q17 et Q18 en identifiant à chaque fois l'hypothèse qui intervient dans la contradiction.
