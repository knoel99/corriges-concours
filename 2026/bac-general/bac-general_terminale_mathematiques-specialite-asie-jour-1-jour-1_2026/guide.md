# Bac général Terminale — Mathématiques (spécialité) — Asie 2026, jour 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2069d9427fb3787c34a17ab81723e5d38f08b47d#diff-b4bbfa5940329c64d485abcb862aa00a9fd5baf72d1c845dfce8a30c89523da8) |

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices sont indépendants, obligatoires et valent chacun cinq points. La calculatrice en mode examen actif et la calculatrice sans mémoire de type collège sont autorisées.

- **Exercice 1.** À partir de probabilités conditionnelles, on établit la récurrence d’une suite. Une suite géométrique permet ensuite de déterminer la limite et de résoudre un problème de seuil, en Python puis par le calcul.
- **Exercice 2.** Cinq affirmations courtes mobilisent les limites, la récurrence, la loi binomiale, le calcul intégral et le dénombrement. Chaque verdict doit être justifié.
- **Exercice 3.** Les coordonnées et le produit scalaire donnent une équation de plan, puis le point d’intersection d’une droite et d’un plan. La dernière question demande d’identifier la droite commune à deux plans.
- **Exercice 4.** On tire le signe d’une fonction auxiliaire de ses variations, puis on étudie le quotient $\sin(x)/x$. La dernière inégalité s’obtient en comparant deux valeurs de ce quotient.

On peut prévoir environ 55 minutes par exercice et 20 minutes pour se relire. Les premiers calculs des exercices 1 et 3, ainsi que les justifications courtes de l’exercice 2, sont abordables dès le premier passage. Avant de consulter une solution, essayez la piste proposée et rédigez ce qu’elle permet d’établir.

## Exercice 1 — Probabilités et suites

Les probabilités du tir suivant dépendent de l’issue du tir précédent. L’arbre permet de distinguer les deux cas, puis de passer de $p_n$ à $p_{n+1}$.

### Q1

> [!INDICATION]
> Relevez la probabilité du premier tir. Pour le deuxième, distinguez les deux issues possibles du premier et additionnez les probabilités des chemins qui mènent à $T_2$.

#### Solution

Le premier tir donne directement $\boxed{p_1=\frac12}$. Son échec a pour probabilité $1-p_1$, qui vaut aussi $\frac12$.

Si $A$ a une probabilité non nulle, la probabilité du chemin passant par $A$ puis par $B$ est

$$
\mathbb{P}(A\cap B)=\mathbb{P}(A)\,\mathbb{P}_A(B)
$$

L’événement $T_2$ se réalise après un succès ou après un échec au premier tir. On additionne les deux produits par la formule des probabilités totales.

$$
p_2=\frac12\times\frac45+\frac12\times\frac13
$$

$$
p_2=\frac25+\frac16
$$

$$
\boxed{p_2=\frac{17}{30}}
$$

### Q2

> [!INDICATION]
> Pour chaque nœud de l’arbre, repérez les deux événements complémentaires. Utilisez l’énoncé pour les branches qui mènent à un succès.

#### Solution

Au second niveau de l’arbre, on lit des probabilités conditionnelles, l’issue du tir $n$ étant fixée. Les deux branches issues d’un même nœud ont des probabilités de somme $1$. On obtient l’arbre suivant.

$$
\bullet\;
\begin{array}{cl}
\overset{p_n}{\nearrow} & T_n\;
\begin{array}{cl}
\overset{4/5}{\nearrow} & T_{n+1}\\
\underset{1/5}{\searrow} & \overline{T_{n+1}}
\end{array}\\[1em]
\underset{1-p_n}{\searrow} & \overline{T_n}\;
\begin{array}{cl}
\overset{1/3}{\nearrow} & T_{n+1}\\
\underset{2/3}{\searrow} & \overline{T_{n+1}}
\end{array}
\end{array}
$$

### Q3

> [!INDICATION]
> Reprenez le calcul de Q1 pour le tir $n+1$ en lisant les deux chemins qui se terminent par $T_{n+1}$ sur l’arbre de Q2.

#### Solution

Les événements $T_n$ et $\overline{T_n}$ forment une partition. La formule des probabilités totales donne, pour tout entier $n\ge 1$,

$$
p_{n+1}=\mathbb{P}(T_n)\mathbb{P}_{T_n}(T_{n+1})+\mathbb{P}(\overline{T_n})\mathbb{P}_{\overline{T_n}}(T_{n+1})
$$

En remplaçant les probabilités par les valeurs de l’arbre, on obtient

$$
p_{n+1}=\frac45 p_n+\frac13(1-p_n)
$$

Le coefficient de $p_n$ après développement est $\frac45-\frac13$, qui vaut $\frac7{15}$. Le terme constant est $\frac13$.

$$
\boxed{p_{n+1}=\frac7{15}p_n+\frac13}
$$

### Q4a

> [!INDICATION]
> Écrivez $u_{n+1}$ à l’aide de la récurrence de $p_n$. Regroupez les constantes pour faire apparaître $u_n$.

#### Solution

Le décalage de $\frac58$ s’explique par le calcul suivant.

$$
\frac7{15}\times\frac58+\frac13=\frac58
$$

Pour passer de $p_{n+1}$ à $u_{n+1}$, on soustrait donc cette expression à la relation de Q3.

$$
u_{n+1}=\frac7{15}p_n+\frac13-\left(\frac7{15}\times\frac58+\frac13\right)
$$

La constante $\frac13$ se simplifie. On factorise par $\frac7{15}$.

$$
u_{n+1}=\frac7{15}\left(p_n-\frac58\right)
$$

Comme le terme entre parenthèses est $u_n$, on a, pour tout $n\ge 1$,

$$
\boxed{u_{n+1}=\frac7{15}u_n}
$$

La suite $(u_n)$ est donc **géométrique de raison $\frac7{15}$**.

> [!METHODE]
> Face à une récurrence de la forme $p_{n+1}=a p_n+b$ avec $a\ne 1$, résolvez l’équation $L=aL+b$. En soustrayant ces deux égalités, on obtient une récurrence géométrique sur l’écart à $L$.

### Q4b

> [!INDICATION]
> Calculez le terme initial de $(u_n)$ et comptez le nombre de multiplications par la raison pour passer de ce terme à $u_n$.

#### Solution

On utilise $p_1=\frac12$.

$$
u_1=\frac12-\frac58
$$

Ainsi, $u_1$ vaut $-\frac18$. Pour une suite géométrique commençant au rang $1$, l’exposant $n-1$ compte les passages allant du premier terme au terme de rang $n$. On obtient, pour tout $n\ge 1$,

$$
\boxed{u_n=-\frac18\left(\frac7{15}\right)^{n-1}}
$$

### Q4c

> [!INDICATION]
> Isolez $p_n$ dans la définition de $u_n$, puis remplacez $u_n$ par l’expression obtenue en Q4b.

#### Solution

En ajoutant $\frac58$ aux deux membres de la définition de $u_n$, on obtient

$$
p_n=u_n+\frac58
$$

Finalement, pour tout $n\ge 1$,

$$
\boxed{p_n=\frac58-\frac18\left(\frac7{15}\right)^{n-1}}
$$

Au rang $1$, la puissance vaut $1$. On retrouve la valeur initiale $p_1=\frac12$.

### Q5

> [!INDICATION]
> Situez la raison géométrique par rapport à $0$ et à $1$. Identifiez ensuite ce que représente concrètement le terme $p_n$.

#### Solution

Les puissances d’un réel strictement compris entre $0$ et $1$ tendent vers $0$. Cela s’applique à $\frac7{15}$, d’où

$$
\lim_{n\to+\infty}\left(\frac7{15}\right)^{n-1}=0
$$

On obtient alors

$$
\boxed{\lim_{n\to+\infty}p_n=\frac58}
$$

Dans le modèle, **plus le rang du tir est élevé, plus sa probabilité d’atteindre le centre est proche de 62,5 %**. L’écart à cette valeur est multiplié par $\frac7{15}$ à chaque passage au tir suivant.

### Q6

> [!INDICATION]
> Déterminez dans quel cas la valeur actuelle de `p` oblige à poursuivre la boucle. À chaque tour, passez au rang suivant et calculez la probabilité correspondante.

#### Solution

Au départ, `n` vaut `1` et `p` stocke $p_1$. À chaque itération, on augmente `n` d’une unité et on applique la relation de Q3 à l’ancienne valeur de `p`. À chaque test de boucle, `p` contient donc bien la probabilité $p_n$ associée au rang `n`.

```python
def seuil():
    n = 1
    p = 0.5
    while p < 0.6:
        n = n + 1
        p = (7 / 15) * p + 1 / 3
    return n
```

Le test est strict car une probabilité égale à $0{,}6$ convient déjà. La suite converge vers $\frac58$, qui dépasse le seuil. Elle finit donc par donner une valeur qui arrête la boucle. Comme les rangs sont parcourus dans l’ordre, **la fonction renvoie le plus petit rang recherché**.

### Q7

> [!INDICATION]
> Écrivez $0{,}6$ comme une fraction et isolez la puissance dans l’expression de $p_n$.

> [!INDICATION]
> Après application du logarithme, vérifiez le signe du coefficient de $n-1$. Pour décider du seuil entier, comparez des puissances successives à la valeur seuil obtenue.

#### Solution

La suite est définie pour les entiers $n\ge 1$. En écrivant $0{,}6$ sous la forme $\frac35$, l’inégalité demandée devient

$$
\frac58-\frac18\left(\frac7{15}\right)^{n-1}\ge\frac35
$$

En transposant le terme avec la puissance dans le membre de droite, puis en multipliant par $8$, on trouve la condition équivalente

$$
\left(\frac7{15}\right)^{n-1}\le\frac15
$$

Le logarithme est strictement croissant sur $]0;+\infty[$. Les deux membres étant positifs, l’inégalité équivaut à

$$
(n-1)\ln\left(\frac7{15}\right)\le\ln\left(\frac15\right)
$$

Le nombre $\ln(\frac7{15})$ est négatif. En divisant par lui, on inverse le sens de l’inégalité.

$$
n-1\ge\frac{\ln(1/5)}{\ln(7/15)}
$$

La puissance d’exposant $2$ vaut $\frac{49}{225}$. Elle est supérieure à $\frac15$, qui vaut $\frac{45}{225}$.

La puissance d’exposant $3$ vaut $\frac{343}{3375}$. Elle est inférieure à $\frac15$, qui vaut $\frac{675}{3375}$.

Par la même comparaison logarithmique, le quotient est strictement compris entre $2$ et $3$. Le plus petit entier possible pour $n-1$ est $3$. L’ensemble des solutions est donc

$$
\boxed{\{n\in\mathbb{N}\mid n\ge 4\}}
$$

## Exercice 2 — Vrai ou faux

Repérez l’outil associé à chaque affirmation et justifiez le verdict par un calcul ou une preuve. Pour une affirmation portant sur tous les rangs, une récurrence peut établir le résultat à partir du premier terme.

### Q1

> [!INDICATION]
> Faites apparaître le terme dominant sous la racine. Quel est le signe de $x$ sur le domaine considéré ?

#### Solution

**Vraie.** Pour $x>1$, on peut sortir $x$ de la racine car $\sqrt{x^2}=x$. En factorisant $x^2$ à l’intérieur de la racine, on obtient

$$
\sqrt{x^2-1}=x\sqrt{1-\frac1{x^2}}
$$

La division du numérateur et du dénominateur par $x$ donne

$$
f(x)=\frac{1-\frac1x}{\sqrt{1-\frac1{x^2}}}
$$

Quand $x$ tend vers $+\infty$, les deux fractions tendent vers $0$. Le numérateur tend donc vers $1$. Par continuité de la racine carrée en $1$, le dénominateur tend aussi vers $1$.

$$
\boxed{\lim_{x\to+\infty}f(x)=1}
$$

### Q2

> [!INDICATION]
> Vérifiez la formule au rang $0$. Pour l’hérédité, remplacez $w_n$ par l’expression supposée dans la relation qui donne $w_{n+1}$.

#### Solution

**Vraie.** La propriété à établir est $w_n=(n+1)^2$ pour tout entier $n\ge 0$.

Le terme initial $w_0$ vaut $1$, comme $(0+1)^2$.

Soit $n\ge 0$. Supposons la propriété vraie au rang $n$. En utilisant la relation de récurrence, on obtient

$$
w_{n+1}=(n+1)^2+2n+3
$$

Le développement du membre de droite donne $n^2+4n+4$, qui est le carré de $n+2$.

$$
w_{n+1}=(n+2)^2
$$

C’est la formule attendue au rang $n+1$. Par récurrence, **$w_n=(n+1)^2$ pour tout entier naturel $n$**.

### Q3

> [!INDICATION]
> Écrivez la formule de la loi binomiale pour un unique succès parmi trois essais. Développez ensuite la puissance de $1-p$.

#### Solution

**Vraie.** Pour une loi binomiale de paramètres $m$ et $p$, la probabilité de $k$ succès est donnée par

$$
\mathbb{P}(X=k)=\binom{m}{k}p^k(1-p)^{m-k}
$$

Ici, un succès impose deux échecs. Le coefficient $\binom31$ correspond aux trois positions possibles du succès.

$$
\mathbb{P}(X=1)=3p(1-p)^2
$$

En développant le carré puis en distribuant le facteur $3p$, on trouve

$$
\boxed{\mathbb{P}(X=1)=3p-6p^2+3p^3}
$$

### Q4

> [!INDICATION]
> Cherchez une primitive en considérant $n$ comme une constante. Calculez sa valeur à chacune des deux bornes.

#### Solution

**Fausse.** Pour $n\ge 1$, posons $F_n(x)=\frac{\mathrm{e}^{nx}}n$. La dérivation de l’exponentielle composée fait apparaître un facteur $n$.

$$
F_n'(x)=\frac1n\,n\mathrm{e}^{nx}
$$

$F_n$ est donc une primitive de $x\mapsto \mathrm{e}^{nx}$. On soustrait sa valeur en $0$ de sa valeur en $1$.

$$
v_n=\left[\frac{\mathrm{e}^{nx}}n\right]_0^1
$$

La valeur en $0$ est $\frac1n$, puisque $\mathrm{e}^0=1$. Ainsi,

$$
\boxed{v_n=\frac{\mathrm{e}^n-1}{n}}
$$

Comme $\frac1n$ est strictement positif, la valeur proposée est trop grande pour chaque $n\ge 1$.

### Q5

> [!INDICATION]
> Parcourez les cases dans un ordre fixé. À chaque étape, comptez le nombre de façons de prolonger un coloriage partiel.

#### Solution

**Fausse.** Les cases occupent des positions distinctes. À chaque nouvelle case, on peut choisir librement entre le rouge, le jaune et le noir. Chaque coloriage partiel des premières cases se prolonge donc de trois manières sur la case suivante.

Par le principe multiplicatif, le nombre de coloriages est le produit de $16$ facteurs égaux à $3$.

$$
\boxed{3^{16}=43\,046\,721}
$$

Le coefficient $\binom{16}{3}$, qui vaut $560$, compterait le choix de trois cases parmi seize.

## Exercice 3 — Géométrie dans l’espace

Les premières questions relient les vecteurs du plan à une équation cartésienne. Une fois cette équation connue, les intersections se traitent par substitution ou en repérant des points communs déjà construits.

### Q1a

> [!INDICATION]
> Calculez deux vecteurs issus de $B$. Les coordonnées d’un vecteur peuvent-elles toutes s’obtenir en multipliant celles de l’autre par un même réel ?

#### Solution

Les coordonnées de $\overrightarrow{UV}$ s’obtiennent en soustrayant celles de $U$ à celles de $V$. On trouve ainsi

$$
\overrightarrow{BC}=\begin{pmatrix}2\\1\\-2\end{pmatrix}
$$

$$
\overrightarrow{BE}=\begin{pmatrix}1\\-4\\-1\end{pmatrix}
$$

Si $\overrightarrow{BC}=k\overrightarrow{BE}$, la comparaison des abscisses impose $k=2$. L’ordonnée de $2\overrightarrow{BE}$ vaut $-8$. Celle de $\overrightarrow{BC}$ vaut $1$.

Il n’existe donc aucun coefficient de proportionnalité. **Les points $B$, $C$ et $E$ ne sont pas alignés** et définissent un plan.

### Q1b

> [!INDICATION]
> Utilisez deux directions non colinéaires du plan déjà calculées. Quel calcul vérifie l’orthogonalité dans un repère orthonormé ?

#### Solution

Un vecteur non nul est normal à un plan s’il est orthogonal à deux vecteurs non colinéaires de ce plan. Ici, $\overrightarrow{BC}$ et $\overrightarrow{BE}$ donnent ces deux directions, d’après Q1a.

$$
\overrightarrow{AF}=\begin{pmatrix}3\\0\\3\end{pmatrix}
$$

Comme le repère est orthonormé, on calcule les produits scalaires en sommant les produits des coordonnées correspondantes.

$$
\overrightarrow{AF}\cdot\overrightarrow{BC}=3\times 2+0\times 1+3\times(-2)
$$

$$
\overrightarrow{AF}\cdot\overrightarrow{BE}=3\times 1+0\times(-4)+3\times(-1)
$$

Ces deux produits valent $0$. Comme $\overrightarrow{AF}$ est non nul, **$\overrightarrow{AF}$ est normal au plan $(BCE)$**.

### Q1c

> [!INDICATION]
> Obtenez les coefficients de $x$, $y$ et $z$ à partir du vecteur normal. Utilisez ensuite un point du plan pour fixer la constante.

#### Solution

Si un plan a un vecteur normal de coordonnées $(a;b;c)$, il admet une équation de la forme $ax+by+cz+d=0$. La constante $d$ se calcule avec les coordonnées d’un point de ce plan.

On peut prendre comme vecteur normal un tiers de $\overrightarrow{AF}$, de coordonnées $(1;0;1)$. Le plan admet donc une équation de la forme

$$
x+z+d=0
$$

Puisque $B(1;2;3)$ appartient au plan, ses coordonnées vérifient l’équation.

$$
1+3+d=0
$$

Ainsi, $d$ vaut $-4$. Une équation cartésienne de $(BCE)$ est

$$
\boxed{x+z-4=0}
$$

### Q2a

> [!INDICATION]
> Remplacez les variables dans l’équation du plan par les coordonnées de $G$ et examinez le résultat.

#### Solution

L’appartenance au plan équivaut à la vérification de son équation cartésienne. Avec $G(5;1;2)$, le membre de gauche vaut

$$
5+2-4=3
$$

Cette valeur est non nulle, donc **$G$ est extérieur à $(BCE)$**.

### Q2b

> [!INDICATION]
> Si les trois vecteurs étaient coplanaires, comment pourrait-on écrire $\overrightarrow{AG}$ à partir de $\overrightarrow{BC}$ et $\overrightarrow{BE}$ ?

> [!INDICATION]
> Comparez le produit scalaire de $\overrightarrow{AG}$ avec le vecteur normal à celui qu’aurait une telle combinaison.

#### Solution

Les deux vecteurs $\overrightarrow{BC}$ et $\overrightarrow{BE}$ sont non colinéaires. Si $\overrightarrow{AG}$ était coplanaire avec eux, il existerait deux réels $\lambda$ et $\mu$ tels que

$$
\overrightarrow{AG}=\lambda\overrightarrow{BC}+\mu\overrightarrow{BE}
$$

Par Q1b, le produit scalaire du membre de droite avec $\overrightarrow{AF}$ serait nul. Calculons celui du membre de gauche à partir des coordonnées.

$$
\overrightarrow{AG}=\begin{pmatrix}5\\1\\1\end{pmatrix}
$$

$$
\overrightarrow{AF}\cdot\overrightarrow{AG}=3\times 5+0\times 1+3\times 1
$$

Ce produit vaut $18$. La contradiction prouve que **$\overrightarrow{BE}$, $\overrightarrow{BC}$ et $\overrightarrow{AG}$ ne sont pas coplanaires**.

### Q2c

> [!INDICATION]
> Reliez la position relative de la droite et du plan à l’orientation du vecteur directeur de la droite.

#### Solution

Une droite est sécante à un plan lorsque son vecteur directeur a un produit scalaire non nul avec un vecteur normal au plan. Ici, le produit calculé en Q2b vaut $18$. **La droite $(AG)$ coupe donc $(BCE)$ en un unique point $P$.**

### Q3a

> [!INDICATION]
> Pour un point $M$ de la droite, écrivez $\overrightarrow{AM}$ comme un multiple réel du vecteur directeur. Traduisez l’égalité sur les trois coordonnées.

#### Solution

Le point $M(x;y;z)$ appartient à la droite $(AG)$ si et seulement si, pour un réel $t$,

$$
\overrightarrow{AM}=t\overrightarrow{AG}
$$

Le point de départ a pour coordonnées $(0;0;1)$. Ainsi, $\overrightarrow{AM}$ a pour coordonnées $(x;y;z-1)$. Les coordonnées du vecteur directeur sont $(5;1;1)$.

En égalant les coordonnées correspondantes, on obtient la représentation demandée, pour $t\in\mathbb{R}$.

$$
\boxed{\begin{cases}
x=5t\\
y=t\\
z=1+t
\end{cases}}
$$

> [!METHODE]
> Dans une représentation paramétrique, identifiez les coordonnées du point de départ en prenant $t=0$. Les coefficients de $t$ sont les coordonnées du vecteur directeur.

### Q3b

> [!INDICATION]
> La représentation paramétrique assure l’appartenance à $(AG)$. Quelle équation le paramètre doit-il vérifier pour que le point soit aussi dans $(BCE)$ ?

#### Solution

On impose $x+z-4=0$ aux coordonnées paramétriques de la droite.

$$
5t+(1+t)-4=0
$$

Après regroupement,

$$
6t=3
$$

On remplace donc $t$ par $\frac12$ dans chacune des trois coordonnées de Q3a.

$$
\boxed{P\left(\frac52\,;\,\frac12\,;\,\frac32\right)}
$$

### Q3c

> [!INDICATION]
> Calculez les coordonnées du milieu de $[EC]$ à l’aide des moyennes. Comparez-les aux coordonnées obtenues en Q3b.

#### Solution

On prend la moyenne des abscisses de $E$ et de $C$, puis celle des ordonnées et celle des cotes. On obtient les coordonnées du milieu $I$ de $[EC]$.

$$
I\left(\frac{2+3}{2}\,;\,\frac{-2+3}{2}\,;\,\frac{2+1}{2}\right)
$$

$$
I\left(\frac52\,;\,\frac12\,;\,\frac32\right)
$$

Ces trois coordonnées sont celles de $P$. **Le point $P$ est le milieu du segment $[EC]$.**

### Q4

> [!INDICATION]
> Repérez un point commun dans les noms des deux plans. Cherchez un deuxième point parmi ceux déjà construits sur la droite $(AG)$.

> [!INDICATION]
> Pour justifier que les plans sont distincts, utilisez un point de $(ACG)$ dont l’appartenance à $(BCE)$ a été étudiée.

#### Solution

Le seul point commun à $(AG)$ et $(BCE)$ est $P$. Le point $C$ appartient à ce dernier plan et il est distinct de $P$. Il est donc extérieur à la droite et détermine avec elle le plan $(ACG)$.

Le point $C$ est commun aux deux plans. Le point $P$ appartient à $(BCE)$ par définition. Il est aussi dans $(ACG)$, qui contient la droite $(AG)$.

Les deux plans sont distincts puisque $G$ appartient à $(ACG)$ et que Q2a établit qu’il est extérieur à $(BCE)$.

Deux plans distincts ayant deux points communs se coupent suivant la droite qui passe par ces points. L’intersection est donc $(CP)$. D’après Q3c, $P$ est le milieu de $[EC]$. Ainsi, $(CP)$ est la même droite que $(CE)$.

$$
\boxed{(BCE)\cap(ACG)=(CE)}
$$

## Exercice 4 — Étude de fonctions trigonométriques

On étudie les variations de $g$ pour en déduire son signe. Ce signe commande ensuite les variations de $f$. Distinguer ces étapes aide à utiliser le bon tableau dans chaque question.

### Q1a

> [!INDICATION]
> Appliquez la formule de dérivation d’un produit à $x\cos(x)$. Cherchez le terme qui se simplifie avec la dérivée de $-\sin(x)$.

#### Solution

La fonction $x\mapsto x$ a pour dérivée la constante $1$. La dérivée du cosinus est $x\mapsto-\sin(x)$. La formule $(uv)'=u'v+uv'$ donne

$$
\bigl(x\cos(x)\bigr)'=\cos(x)-x\sin(x)
$$

Comme la dérivée de $-\sin(x)$ est $-\cos(x)$, il vient

$$
g'(x)=\cos(x)-x\sin(x)-\cos(x)
$$

$$
\boxed{g'(x)=-x\sin(x)}
$$

### Q1b

> [!INDICATION]
> Repérez le signe du sinus sur les deux demi-tours du cercle trigonométrique. Les valeurs du tableau se calculent en remplaçant $x$ dans $g(x)$.

#### Solution

Sur $]0;\pi[$, le sinus est strictement positif et le facteur $-x$ est négatif, donc $g'(x)<0$. Sur $]\pi;2\pi[$, les deux facteurs sont négatifs, donc $g'(x)>0$.

Aux trois abscisses indiquées, le sinus s’annule. Les valeurs du cosinus sont respectivement $1$, $-1$ et $1$. On obtient

$$
g(0)=0
$$

$$
g(\pi)=-\pi
$$

$$
g(2\pi)=2\pi
$$

Le signe de $g'$ justifie la stricte décroissance sur $[0;\pi]$, puis la stricte croissance sur $[\pi;2\pi]$. Voici le tableau avec le signe qui justifie chaque flèche.

$$
\begin{array}{c|ccccc}
x & 0 & & \pi & & 2\pi\\ \hline
g'(x) & 0 & - & 0 & + & 0\\ \hline
g(x) & 0 & \searrow & -\pi & \nearrow & 2\pi
\end{array}
$$

### Q1c

> [!INDICATION]
> Sur l’intervalle demandé, confrontez les valeurs aux bornes à la valeur $0$. Quelle propriété de $g$ permet ensuite de limiter le nombre de solutions ?

#### Solution

La fonction $g$ est dérivable, donc continue, sur $[\pi;2\pi]$. On a $g(\pi)=-\pi$ et $g(2\pi)=2\pi$. La valeur $0$ est strictement comprise entre ces deux images. Le théorème des valeurs intermédiaires donne donc au moins une solution dans $]\pi;2\pi[$.

Sur $[\pi;2\pi]$, la fonction $g$ est strictement croissante. Deux abscisses distinctes y ont donc des images distinctes. **L’équation $g(x)=0$ possède une unique solution $\alpha$ sur cet intervalle.**

### Q1d

> [!INDICATION]
> Il y a une valeur nulle à une borne. Pour le reste, utilisez les variations et la position de $\alpha$ pour comparer $g(x)$ à $0$.

#### Solution

La fonction $g$ décroît strictement à partir de $g(0)=0$. Elle est donc strictement négative sur $]0;\pi]$.

Sur $[\pi;2\pi]$, $g$ est strictement croissante et $g(\alpha)=0$. Le signe est donc négatif avant $\alpha$ et positif après. En réunissant les deux intervalles de signe négatif, on obtient

$$
\begin{array}{c|cccc}
x & 0 & ]0;\alpha[ & \alpha & ]\alpha;2\pi]\\ \hline
g(x) & 0 & - & 0 & +
\end{array}
$$

### Q2a

> [!INDICATION]
> Identifiez les fonctions qui jouent le rôle de numérateur et de dénominateur. Appliquez la formule du quotient et reconnaissez le numérateur obtenu.

#### Solution

Si $u$ et $v$ sont dérivables et si $v$ ne s’annule pas, on a

$$
\left(\frac{u}{v}\right)'=\frac{u'v-uv'}{v^2}
$$

Ici $u(x)=\sin(x)$ et $v(x)=x$. Sur le domaine $]0;2\pi]$, le dénominateur est non nul. La dérivée du quotient vaut

$$
f'(x)=\frac{x\cos(x)-\sin(x)}{x^2}
$$

Le numérateur est $g(x)$, d’où

$$
\boxed{f'(x)=\frac{g(x)}{x^2}}
$$

### Q2b

> [!INDICATION]
> Étudiez le signe du dénominateur sur le domaine de $f$, puis reprenez le tableau de Q1d sur ce domaine.

#### Solution

Le carré $x^2$ est strictement positif pour tout $x\in]0;2\pi]$. Le signe de $f'(x)$ est donc donné par celui de $g(x)$ sur cet intervalle.

$$
\begin{array}{c|ccc}
x & ]0;\alpha[ & \alpha & ]\alpha;2\pi]\\ \hline
f'(x) & - & 0 & +
\end{array}
$$

> [!PIEGE]
> Le tableau de $g$ inclut $0$. Celui de $f'$ commence à droite de $0$, puisque le quotient qui définit $f$ exige $x\ne 0$.

### Q2c

> [!INDICATION]
> Traduisez chaque signe strict de la dérivée en un sens de variation. Précisez les intervalles avec leurs bornes.

#### Solution

La dérivée est strictement négative sur $]0;\alpha[$. Par le théorème reliant le signe de la dérivée aux variations, **$f$ est strictement décroissante sur $]0;\alpha]$**. On peut inclure $\alpha$, où $f$ est définie et continue.

De même, le signe strictement positif de la dérivée sur $]\alpha;2\pi]$ implique que **$f$ est strictement croissante sur $[\alpha;2\pi]$**. Ainsi, $f(\alpha)$ est le minimum sur $]0;2\pi]$.

### Q2d

> [!INDICATION]
> Écrivez le quotient de façon à faire apparaître $\sin(0)$ au numérateur et la différence des abscisses au dénominateur.

#### Solution

Pour une fonction $h$ dérivable en $a$, la limite de son taux d’accroissement vaut sa dérivée en ce point.

$$
\lim_{x\to a}\frac{h(x)-h(a)}{x-a}=h'(a)
$$

Pour le sinus, $\sin(0)=0$. Quand $x\in]0;2\pi]$, on a donc

$$
f(x)=\frac{\sin(x)-\sin(0)}{x-0}
$$

On prend la limite à droite de $0$ et on utilise la dérivabilité du sinus en ce point. Sa dérivée vaut $\cos(0)=1$.

$$
\boxed{\lim_{x\to 0^+}f(x)=1}
$$

### Q3

> [!INDICATION]
> Comparez $f(r)$ et $f(s)$ en situant $r$ et $s$ sur un même intervalle de variation.

> [!INDICATION]
> Écrivez les deux valeurs sous forme de quotients. Vérifiez le signe du facteur qui permet d’obtenir les dénominateurs demandés.

#### Solution

D’après Q1c, $\alpha>\pi$. La fonction $f$ est donc strictement décroissante sur $]0;\pi[$. Comme $r<s$ dans cet intervalle, on a $f(r)>f(s)$, soit

$$
\frac{\sin(r)}r>\frac{\sin(s)}s
$$

Sur $]0;\pi[$, le sinus est strictement positif. On a en particulier $\sin(s)>0$, et $r>0$. Le facteur $\frac{r}{\sin(s)}$ est donc strictement positif. On peut multiplier les deux membres par ce facteur en conservant le sens de la comparaison.

$$
\boxed{\frac rs<\frac{\sin(r)}{\sin(s)}}
$$

## Bilan

- **Probabilités et suites.** Pour relier deux rangs, décomposez l’événement selon les deux issues du tir précédent. Pour une récurrence affine de coefficient différent de $1$, cherchez la valeur qui reste fixe par cette relation. Pour un seuil, associez à chaque rang sa probabilité et vérifiez de quel côté du seuil se placent les deux rangs consécutifs décisifs.
- **Vrai ou faux.** Sous une racine, la factorisation du terme dominant demande de vérifier le signe de la quantité que l’on sort. Dans une intégrale, évaluez la primitive aux deux bornes. Dans un dénombrement, identifiez les décisions à prendre et vérifiez que le nombre d’options reste le même à chaque étape.
- **Géométrie.** Deux vecteurs non colinéaires donnent les directions d’un plan. Le produit scalaire permet de contrôler leur orthogonalité à un vecteur normal. Pour deux plans, deux points communs distincts déterminent leur droite d’intersection dès que les plans sont distincts.
- **Étude de fonctions.** La continuité permet d’établir l’existence d’un zéro entre deux valeurs de signes opposés, et la stricte monotonie donne son unicité sur l’intervalle. Pour appliquer une inégalité issue de la monotonie, situez d’abord les deux arguments sur le même intervalle et vérifiez le signe des facteurs utilisés.
