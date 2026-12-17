# Bac général Terminale — Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane jour 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ed8d6b7f96f2d66c811d7d4791c21f90c4987859#diff-1bb21afc2956df9aed72a01a33acbed467471b988da9348c1ea074610d5ae25e) |

## Présentation du sujet

L’épreuve du jeudi 12 septembre 2024 dure quatre heures. Les quatre exercices sont obligatoires et valent chacun cinq points. L’énoncé autorise la calculatrice en mode examen ou une calculatrice sans mémoire de type collège.

- **Exercice 1.** Le volume d’un tétraèdre se calcule à partir de l’aire d’un triangle et de la distance d’un sommet au plan de ce triangle. On mobilise les coordonnées, le produit scalaire et les équations de droites et de plans.
- **Exercice 2.** Un premier robot change de direction suivant des probabilités conditionnelles. L’arbre mène à une relation de récurrence et à l’étude d’une suite. La partie C porte sur un second robot, dont les déplacements indépendants permettent un calcul binomial.
- **Exercice 3.** Une même fonction sert à travailler les limites, les variations, la convexité et l’aire sous une courbe, puis à étudier une équation différentielle. Les calculs de la partie A restent utiles dans la partie B.
- **Exercice 4.** Les cinq affirmations sont indépendantes. Elles font intervenir un seuil en Python, une somme géométrique, le dénombrement, le théorème des valeurs intermédiaires et l’intégration par parties.

Les coordonnées de milieux, l’arbre à deux déplacements et le calcul de $f(\ln 5)$ sont des entrées directes. Un premier passage d’environ cinquante minutes par exercice laisse quarante minutes pour reprendre les questions plus longues, comme le projeté orthogonal ou la récurrence, puis relire les justifications.

Les repères en gras reprennent la numérotation de l’énoncé. En cas de blocage, lire une indication, reprendre le calcul, puis consulter la solution si nécessaire.

## Exercice 1 (5 points)

On commence par travailler dans le plan de la face $FIJ$. Pour obtenir le volume, on construit ensuite la hauteur issue de $H$ dans l’espace.

**Rappel de cours.** Les coordonnées d’un milieu sont les moyennes de celles des extrémités. Dans un repère orthonormé, le produit scalaire se calcule en multipliant les coordonnées de même rang puis en additionnant les produits. Une normale à un plan est orthogonale à deux directions non colinéaires de ce plan.

### Q1

**1.a — Coordonnées de $I$, $J$ et $N$**

> [!INDICATION]
> Repérer les coordonnées des extrémités de chaque segment dans le cube. Appliquer ensuite la formule du milieu coordonnée par coordonnée.

#### Solution

Dans le repère du cube, $A(0,0,0)$ et $B(1,0,0)$. On a aussi $C(1,1,0)$ et $G(1,1,1)$. En prenant les moyennes des coordonnées des extrémités de $[AB]$ et de $[CG]$, on obtient

$$
\boxed{I\left(\frac12,0,0\right)}
$$

$$
\boxed{J\left(1,1,\frac12\right)}
$$

Le milieu de $[IJ]$ a donc pour coordonnées

$$
\boxed{N\left(\frac34,\frac12,\frac14\right)}
$$

### Q2

**1.b — Coordonnées de $\overrightarrow{IJ}$ et $\overrightarrow{NF}$**

> [!INDICATION]
> Dans chacun des deux vecteurs, identifier le point de départ et le point d’arrivée avant de soustraire leurs coordonnées.

#### Solution

Comme $F(1,0,1)$, les différences des coordonnées donnent

$$
\overrightarrow{IJ}=\begin{pmatrix}1-\frac12\\1-0\\\frac12-0\end{pmatrix}
$$

$$
\overrightarrow{NF}=\begin{pmatrix}1-\frac34\\0-\frac12\\1-\frac14\end{pmatrix}
$$

On trouve ainsi les coordonnées demandées.

$$
\boxed{\overrightarrow{IJ}=\begin{pmatrix}0{,}5\\1\\0{,}5\end{pmatrix}}
$$

$$
\boxed{\overrightarrow{NF}=\begin{pmatrix}0{,}25\\-0{,}5\\0{,}75\end{pmatrix}}
$$

### Q3

**1.c — Orthogonalité**

> [!INDICATION]
> Calculer le produit scalaire à l’aide des coordonnées obtenues en 1.b. Quelle valeur caractérise l’orthogonalité ?

#### Solution

Le repère est orthonormé, donc

$$
\overrightarrow{IJ}\cdot\overrightarrow{NF}=\frac18-\frac12+\frac38
$$

Le produit scalaire est nul. **Les vecteurs $\overrightarrow{IJ}$ et $\overrightarrow{NF}$ sont orthogonaux.**

### Q4

**1.d — Aire du triangle $FIJ$**

> [!INDICATION]
> Prendre $[IJ]$ pour base et repérer le pied de la hauteur issue de $F$.

> [!INDICATION]
> Calculer la longueur de $[IJ]$ à partir des coordonnées de $\overrightarrow{IJ}$.

#### Solution

Comme $N$ appartient à $[IJ]$ et que $\overrightarrow{NF}$ est orthogonal à $\overrightarrow{IJ}$, la hauteur issue de $F$ a pour longueur $NF$. La norme de $\overrightarrow{IJ}$ donne la longueur de la base. L’arête du cube vaut une unité de longueur dans le repère donné.

$$
IJ^2=\left(\frac12\right)^2+1^2+\left(\frac12\right)^2
$$

$$
IJ=\frac{\sqrt 6}{2}
$$

Avec $NF=\frac{\sqrt{14}}4$, l’aire, en unités d’aire, vaut

$$
\mathcal A_{FIJ}=\frac12\times\frac{\sqrt 6}{2}\times\frac{\sqrt{14}}4
$$

$$
\boxed{\mathcal A_{FIJ}=\frac{\sqrt{21}}8}
$$

### Q5

**2.a — Vecteur normal au plan $(FIJ)$**

> [!INDICATION]
> Choisir deux vecteurs non colinéaires du plan $(FIJ)$. Les questions 1.b et 1.c fournissent deux directions à examiner.

> [!INDICATION]
> Calculer le produit scalaire de chacun de ces vecteurs avec $\vec u$.

#### Solution

Les vecteurs $\overrightarrow{IJ}$ et $\overrightarrow{NF}$ dirigent le plan $(FIJ)$, car ils sont non nuls, orthogonaux et définis par des couples de points de ce plan. Pour le vecteur $\vec u$ de coordonnées $(4,-1,-2)$, on calcule

$$
\vec u\cdot\overrightarrow{IJ}=2-1-1
$$

$$
\vec u\cdot\overrightarrow{NF}=1+\frac12-\frac32
$$

Les deux produits sont nuls. **Le vecteur $\vec u$ est normal au plan $(FIJ)$.**

### Q6

**2.b — Équation cartésienne du plan $(FIJ)$**

> [!INDICATION]
> Les trois premiers coefficients de l’équation se lisent sur le vecteur normal. Utiliser les coordonnées d’un point du plan pour déterminer le terme constant.

#### Solution

Avec le vecteur normal trouvé, le plan a une équation de la forme $4x-y-2z+c=0$. Comme $I\left(\frac12,0,0\right)$ appartient au plan, on a $2+c=0$. Il vient

$$
\boxed{4x-y-2z-2=0}
$$

> [!METHODE]
> Après avoir déterminé le terme constant avec $I$, on peut contrôler les signes en substituant les coordonnées de $F$, autre point de la face.

### Q7

**2.c — Représentation paramétrique de $d$**

> [!INDICATION]
> Une droite se décrit à partir d’un point et d’un vecteur directeur. Chercher ces deux données dans l’énoncé et dans la question 2.a.

#### Solution

La droite $d$ passe par $H(0,1,1)$ et admet $\vec u$ pour vecteur directeur. Pour $t$ réel, une représentation paramétrique est

$$
\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}0\\1\\1\end{pmatrix}+t\begin{pmatrix}4\\-1\\-2\end{pmatrix}}
$$

### Q8

**2.d — Distance de $H$ au plan $(FIJ)$**

> [!INDICATION]
> La distance cherchée est la longueur du segment qui joint $H$ à son projeté orthogonal sur le plan. Sur quelle droite se trouve le projeté ?

> [!INDICATION]
> Remplacer les coordonnées du point courant de la droite dans l’équation du plan. Une fois le paramètre trouvé, utiliser la norme du vecteur directeur.

#### Solution

Le projeté orthogonal $K$ de $H$ sur le plan $(FIJ)$ est le point d’intersection de $d$ avec le plan. On remplace les coordonnées du point courant de $d$ dans l’équation du plan.

$$
4(4t)-(1-t)-2(1-2t)-2=0
$$

Cette équation se réduit à $21t-5=0$, d’où $t=\frac5{21}$. Comme $\overrightarrow{HK}=\frac5{21}\vec u$ et que $\|\vec u\|=\sqrt{21}$, la distance vaut

$$
\boxed{HK=\frac{5\sqrt{21}}{21}}
$$

> [!PIEGE]
> Le paramètre dépend de la longueur du vecteur directeur choisi. Le segment joignant le point de départ au point de paramètre $t$ a pour longueur $|t|\,\|\vec u\|$.

### Q9

**2.e — Volume du tétraèdre $HFIJ$**

> [!INDICATION]
> Choisir comme base la face dont l’aire a déjà été calculée. Identifier ensuite la hauteur associée à cette base.

#### Solution

On prend $FIJ$ pour base. La hauteur correspondante est la distance de $H$ au plan $(FIJ)$.

$$
\mathcal V_{HFIJ}=\frac13\times\frac{\sqrt{21}}8\times\frac{5\sqrt{21}}{21}
$$

Le volume, en unités de volume, est donné par la fraction irréductible

$$
\boxed{\mathcal V_{HFIJ}=\frac5{24}}
$$

## Exercice 2 (5 points)

Les parties A et B portent sur le même robot. La partie C se traite indépendamment.

## Partie A — Étude du cas particulier où $n=2$

**Rappel de cours.** Dans un arbre pondéré, la somme des probabilités des branches issues d’un nœud vaut $1$. La probabilité d’un chemin est le produit de ses poids. Lorsque plusieurs chemins distincts réalisent un même événement, leurs probabilités s’additionnent.

### Q10

**1 — Arbre pondéré**

> [!INDICATION]
> Placer les probabilités du premier déplacement au départ de l’arbre. Pour le second déplacement, utiliser l’information conditionnelle propre à chaque nœud.

#### Solution

Dans l’arbre, $G_i$ désigne l’événement $\overline{D_i}$. Les probabilités des branches issues d’un même nœud se complètent à $1$. Depuis $D_1$, l’énoncé fournit la branche vers $D_2$. Depuis $G_1$, il donne directement la branche vers $G_2$.

```text
Départ
|-- 1/3 --> D1
|   |-- 3/4 --> D2
|   +-- 1/4 --> G2
+-- 2/3 --> G1
    |-- 1/2 --> D2
    +-- 1/2 --> G2
```

### Q11

**2 — Deux déplacements à droite**

> [!INDICATION]
> Repérer le chemin qui passe par les deux événements demandés. Comment calcule-t-on la probabilité de ce chemin ?

#### Solution

On multiplie les probabilités le long du chemin qui passe par $D_1$ et $D_2$.

$$
\mathbb P(D_1\cap D_2)=\frac13\times\frac34
$$

$$
\boxed{\mathbb P(D_1\cap D_2)=\frac14}
$$

### Q12

**3 — Probabilité du deuxième déplacement à droite**

> [!INDICATION]
> Repérer tous les chemins de l’arbre dont l’arrivée correspond à un déplacement à droite.

#### Solution

Les événements $D_1$ et $\overline{D_1}$ forment une partition. La formule des probabilités totales donne

$$
p_2=\mathbb P(D_1\cap D_2)+\mathbb P(\overline{D_1}\cap D_2)
$$

$$
p_2=\frac14+\frac23\times\frac12
$$

$$
\boxed{p_2=\frac7{12}}
$$

> [!METHODE]
> Pour contrôler un résultat obtenu par les probabilités totales, calculer aussi la probabilité de l’événement contraire. Ici, on peut additionner les probabilités des deux chemins qui se terminent à gauche et vérifier que les deux probabilités finales ont pour somme $1$.

### Q13

**4 — Premier déplacement à droite sachant que le deuxième est à gauche**

> [!INDICATION]
> Identifier l’événement déjà connu. Ce sera le conditionnement, placé à droite de la barre.

> [!INDICATION]
> Pour le numérateur, repérer le chemin qui remplit à la fois la condition et l’événement demandé.

#### Solution

Le chemin $D_1$ puis $\overline{D_2}$ a pour probabilité $\frac13\times\frac14$, soit $\frac1{12}$. La probabilité de $\overline{D_2}$ est $1-p_2$, soit $\frac5{12}$. Par définition de la probabilité conditionnelle,

$$
\mathbb P(D_1\mid\overline{D_2})=\frac{\mathbb P(D_1\cap\overline{D_2})}{\mathbb P(\overline{D_2})}
$$

$$
\boxed{\mathbb P(D_1\mid\overline{D_2})=\frac15}
$$

> [!PIEGE]
> Le groupe de référence est formé par tous les parcours dont le deuxième déplacement est à gauche. Il comprend les parcours qui arrivent à gauche depuis chacun des deux nœuds du premier niveau.

## Partie B — Étude de la suite $(p_n)$

On passe de l’arbre à une relation qui exprime $p_{n+1}$ en fonction de $p_n$.

**Rappel de cours.** Une fonction croissante conserve l’ordre. Pour une suite définie par itération d’une fonction, une borne que la fonction laisse fixe peut servir à propager une inégalité d’un rang au suivant.

### Q14

**1 — Relation de récurrence**

> [!INDICATION]
> Séparer les deux cas possibles au rang $n$ avant d’étudier la direction au rang $n+1$.

> [!INDICATION]
> Depuis chacun des deux nœuds au rang $n$, chercher le poids de la branche qui mène à droite.

#### Solution

Pour $n\ge 1$, les événements $D_n$ et $\overline{D_n}$ forment une partition. Dans le premier cas, la probabilité de partir à droite à l’étape suivante est $\frac34$. Dans le second cas, la probabilité de repartir à gauche est $\frac12$, donc celle de partir à droite est également $\frac12$. La formule des probabilités totales donne

$$
p_{n+1}=\frac34p_n+\frac12(1-p_n)
$$

$$
\boxed{p_{n+1}=\frac14p_n+\frac12}
$$

### Q15

**2.a — Croissance et majoration par récurrence**

> [!INDICATION]
> Pour l’initialisation, reprendre les deux valeurs connues de la partie A et du début de l’énoncé.

> [!INDICATION]
> Écrire la récurrence avec une fonction affine croissante. Calculer son image de la borne $\frac23$, puis utiliser la croissance pour propager les deux inégalités.

#### Solution

On note $T(x)=\frac14x+\frac12$. La fonction $T$ est strictement croissante et $T\left(\frac23\right)=\frac23$.

Au rang $1$, on a $p_1=\frac13$ et $p_2=\frac7{12}$. On vérifie bien $p_1\le p_2$ et $p_2<\frac23$.

Supposons ces deux inégalités vérifiées au rang $n$. Appliquée à $p_n\le p_{n+1}$, la fonction $T$ donne $p_{n+1}\le p_{n+2}$. Appliquée à $p_{n+1}<\frac23$, elle donne $p_{n+2}<\frac23$. La propriété est donc héréditaire.

**Par récurrence, pour tout entier $n\ge 1$, on a $p_n\le p_{n+1}$ et $p_{n+1}<\frac23$.**

### Q16

**2.b — Convergence de $(p_n)$**

> [!INDICATION]
> Quel théorème de convergence s’applique lorsqu’on dispose des deux propriétés établies à la question précédente ?

#### Solution

D’après la question précédente, la suite est croissante et majorée par $\frac23$. Le théorème de convergence monotone assure que **la suite $(p_n)$ converge**.

### Q17

**3.a — Nature de la suite $(u_n)$**

> [!INDICATION]
> Remplacer $p_{n+1}$ par l’expression de la question 1 dans le calcul de $u_{n+1}$. Factoriser de manière à faire réapparaître $u_n$.

#### Solution

Pour tout $n\ge 1$, on obtient à l’aide de la récurrence

$$
u_{n+1}=\frac14p_n+\frac12-\frac23
$$

Le membre de droite est $\frac14\left(p_n-\frac23\right)$, soit $\frac14u_n$. Le premier terme vaut $p_1-\frac23$, soit $-\frac13$. **La suite $(u_n)$ est géométrique de raison $\frac14$ et de premier terme $u_1=-\frac13$.**

### Q18

**3.b — Limite et interprétation**

> [!INDICATION]
> Utiliser le terme général puis la limite de la suite géométrique. Revenir à $p_n$ avant d’interpréter la limite.

#### Solution

En utilisant l’expression du terme général de la suite géométrique, on a

$$
p_n=\frac23-\frac13\left(\frac14\right)^{n-1}
$$

La puissance $\left(\frac14\right)^{n-1}$ tend vers $0$.

$$
\boxed{\lim_{n\to+\infty}p_n=\frac23}
$$

Lorsque $n$ devient grand, la probabilité que le robot aille à droite au $n$-ième déplacement devient proche de $\frac23$.

> [!PIEGE]
> Le premier terme est indexé par $1$. Pour passer de $u_1$ à $u_n$, on applique la raison exactement $n-1$ fois.

## Partie C

**Rappel de cours.** Le nombre de succès dans $n$ épreuves de Bernoulli indépendantes et de même probabilité de succès $p$ suit la loi $\mathcal B(n,p)$. Le rôle du coefficient binomial est de compter les positions possibles des succès.

### Q19

**Probabilité d’un retour au point de départ**

> [!INDICATION]
> Exprimer le déplacement algébrique total à partir du nombre de pas vers la droite.

> [!INDICATION]
> Vérifier les conditions d’application de la loi binomiale pour ce nombre de pas.

#### Solution

Soit $X$ le nombre de déplacements vers la droite. Les dix déplacements sont indépendants et la probabilité d’aller à droite est toujours $\frac34$. Ainsi, $X$ suit la loi binomiale $\mathcal B\left(10,\frac34\right)$.

Le robot fait $X$ pas à droite et $10-X$ pas à gauche. En comptant positivement les pas à droite, le déplacement total $s$, en mètres, vaut

$$
s=X-(10-X)
$$

Il est nul exactement quand $X=5$. La probabilité cherchée est donc

$$
\mathbb P(X=5)=\binom{10}{5}\left(\frac34\right)^5\left(\frac14\right)^5
$$

$$
\boxed{\mathbb P(X=5)\approx 0{,}058}
$$

> [!METHODE]
> Le coefficient binomial compte ici les façons de choisir les cinq rangs des pas vers la droite. Chacun de ces choix fixe un ordre complet des dix pas et donne la même probabilité grâce à l’indépendance.

## Exercice 3 (5 points)

La partie A établit les propriétés de la fonction donnée. La partie B réutilise sa dérivée et ramène une équation différentielle à une équation linéaire.

## Partie A

**Rappel de cours.** Le signe de la dérivée donne les variations. Celui de la dérivée seconde donne la convexité. Au point d’abscisse $a$, la pente de la tangente est $f'(a)$ et cette tangente passe par le point de coordonnées $(a,f(a))$.

### Q20

**1 — Appartenance du point $A$ à $\mathcal C_f$**

> [!INDICATION]
> Pour vérifier l’appartenance du point à la courbe, calculer l’image de son abscisse et comparer avec son ordonnée.

#### Solution

Comme $e^{-\ln 5}=\frac15$, le dénominateur de $f(\ln 5)$ vaut $2$. Ainsi $f(\ln 5)=3$. **Le point $A(\ln 5,3)$ appartient à $\mathcal C_f$.**

### Q21

**2 — Asymptote horizontale**

> [!INDICATION]
> Étudier la limite de l’exponentielle au dénominateur lorsque $x$ tend vers $+\infty$. Relier ensuite la limite de la fonction à la définition d’une asymptote horizontale.

#### Solution

Lorsque $x$ tend vers $+\infty$, $e^{-x}$ tend vers $0$, donc

$$
\lim_{x\to+\infty}f(x)=6
$$

**La droite d’équation $y=6$ est une asymptote horizontale à $\mathcal C_f$ en $+\infty$.**

### Q22

**3.a — Dérivée**

> [!INDICATION]
> Voir $f$ comme une constante multipliée par l’inverse d’une fonction. Tenir compte de l’exposant $-x$ quand on dérive.

#### Solution

On pose $v(x)=1+5e^{-x}$. On a $v'(x)=-5e^{-x}$ et $v(x)>0$. En dérivant $f=\frac6v$, on obtient, pour tout réel $x$,

$$
f'(x)=-\frac{6v'(x)}{v(x)^2}
$$

$$
\boxed{f'(x)=\frac{30e^{-x}}{(1+5e^{-x})^2}}
$$

> [!METHODE]
> Dans la dérivation de $\frac6v$, le signe de la dérivée de l’inverse se combine avec celui de la dérivée de l’exposant $-x$. On peut anticiper une dérivée positive puisque le dénominateur de $f$ décroît.

### Q23

**3.b — Tableau de variation**

> [!INDICATION]
> Examiner le signe de chaque facteur dans l’expression de $f'$.

> [!INDICATION]
> Étudier la limite de $f$ à chacune des deux extrémités de $\mathbb R$ pour compléter le tableau.

#### Solution

La dérivée est strictement positive sur $\mathbb R$, donc $f$ est strictement croissante. Quand $x$ tend vers $-\infty$, $1+5e^{-x}$ tend vers $+\infty$, donc $f(x)$ tend vers $0$. Sa limite en $+\infty$ vaut $6$.

$$
\begin{array}{c|ccc}
x & -\infty & & +\infty \\
\hline
f'(x) & & + & \\
\hline
f(x) & 0 & \nearrow & 6
\end{array}
$$

> [!PIEGE]
> Les valeurs inscrites sous $-\infty$ et $+\infty$ sont des limites. Pour tout $x$ réel, le numérateur est positif et le dénominateur est strictement supérieur à $1$. L’ordonnée de la courbe reste ainsi entre $0$ et $6$.

### Q24

**4.a — Convexité et point d’inflexion**

> [!INDICATION]
> Identifier le facteur de la dérivée seconde dont le signe dépend de $x$.

> [!INDICATION]
> Chercher où ce facteur s’annule puis étudier son signe de chaque côté de cette abscisse.

#### Solution

Dans l’expression donnée de $f''(x)$, le facteur $\frac{30e^{-x}}{(1+5e^{-x})^3}$ est strictement positif. Le signe de $f''(x)$ est celui de $5e^{-x}-1$. Ce facteur s’annule pour $x=\ln 5$ et décroît strictement puisque $e^{-x}$ décroît strictement. Il est donc positif avant $\ln 5$ et négatif après.

**La fonction $f$ est convexe sur $]-\infty,\ln 5]$ et concave sur $[\ln 5,+\infty[$.** Comme $f''$ change de signe en $\ln 5$ et que $f(\ln 5)=3$, **le point $A(\ln 5,3)$ est un point d’inflexion**.

> [!METHODE]
> La résolution de $f''(x)=0$ localise une abscisse à examiner. Pour conclure à un point d’inflexion à cette abscisse, vérifier le changement de convexité de part et d’autre.

### Q25

**4.b — Position par rapport à la tangente**

> [!INDICATION]
> Reconnaître au membre de droite l’expression possible d’une tangente à la courbe. Trouver le point de contact à l’aide de l’ordonnée à l’origine.

> [!INDICATION]
> Sur quel intervalle peut-on utiliser la propriété qui place une courbe convexe par rapport à une tangente ?

#### Solution

On calcule $f(0)=1$ et $f'(0)=\frac56$. La tangente à $\mathcal C_f$ au point d’abscisse $0$ a donc pour équation $y=1+\frac56x$. La fonction $f$ est convexe sur $]-\infty,\ln 5]$, qui contient $0$. Sur cet intervalle, la courbe est au-dessus de cette tangente. Ainsi, pour tout $x\in]-\infty,\ln 5]$,

$$
\boxed{f(x)\ge\frac56x+1}
$$

> [!METHODE]
> On peut aussi étudier l’écart entre $f$ et la tangente. Comme $f'$ est croissante sur l’intervalle convexe, la dérivée de l’écart est négative ou nulle à gauche de $0$ et positive ou nulle à droite, sur cet intervalle. L’écart atteint son minimum en $0$, où il vaut $0$.

### Q26

**5.a — Choix d’une primitive**

> [!INDICATION]
> Dériver $F_k$ avec la formule de la dérivée d’un logarithme composé. Mettre ensuite $f$ sous la forme d’une fraction de même dénominateur.

#### Solution

Comme $e^x+5$ est strictement positif, on peut dériver $F_k$ sur $\mathbb R$.

$$
F_k'(x)=\frac{k e^x}{e^x+5}
$$

En multipliant le numérateur et le dénominateur de l’expression de $f(x)$ par $e^x$, on obtient

$$
f(x)=\frac{6e^x}{e^x+5}
$$

Le facteur $\frac{e^x}{e^x+5}$ ne s’annule pas. Ainsi, $F_k$ est une primitive de $f$ si et seulement si **$k=6$**.

### Q27

**5.b — Aire du domaine**

> [!INDICATION]
> Identifier les bornes en abscisse et le signe de $f$ entre elles.

> [!INDICATION]
> Évaluer la primitive aux deux bornes et simplifier la différence de logarithmes.

#### Solution

La fonction $f$ est positive sur $[0,\ln 5]$. L’aire demandée est donc l’intégrale de $f$ entre ces deux bornes.

$$
\mathcal A=\int_0^{\ln 5} f(x)\,dx
$$

Avec la primitive $F_6$, l’intégrale vaut $F_6(\ln 5)-F_6(0)$. Les arguments des logarithmes sont $e^{\ln 5}+5$ pour la borne supérieure et $e^0+5$ pour la borne inférieure. On obtient

$$
\mathcal A=6\ln(10)-6\ln(6)
$$

En unités d’aire, il vient

$$
\boxed{\mathcal A=6\ln\left(\frac53\right)}
$$

## Partie B

**Rappel de cours.** Pour vérifier qu’une fonction résout une équation différentielle, on remplace l’inconnue et sa dérivée par les fonctions correspondantes. L’égalité doit être vraie sur tout le domaine indiqué. Pour $z'=az$, où $a$ est une constante réelle, les solutions sont les fonctions $x\mapsto Ce^{ax}$ avec $C$ réel.

### Q28

**1 — Vérification de l’équation différentielle $(E)$**

> [!INDICATION]
> Mettre les deux termes de $f(x)-\frac16 f(x)^2$ au même dénominateur. Comparer avec la dérivée déjà calculée.

#### Solution

Pour tout réel $x$, on a

$$
f(x)-\frac16f(x)^2=\frac{6(1+5e^{-x})-6}{(1+5e^{-x})^2}
$$

Le numérateur se réduit à $30e^{-x}$, donc le quotient vaut $f'(x)$ d’après la partie A. La fonction étant dérivable sur $\mathbb R$, **$f$ est solution de $(E)$**.

### Q29

**2 — Résolution de l’équation linéaire**

> [!INDICATION]
> Chercher une solution constante de l’équation. Soustraire ensuite cette constante pour obtenir une équation différentielle de la forme $z'=az$.

#### Solution

La fonction constante $\frac16$ est une solution de $y'=-y+\frac16$. En posant $z=y-\frac16$, on obtient l’équation équivalente $z'=-z$, dont les solutions sont les fonctions $x\mapsto C e^{-x}$ pour $C\in\mathbb R$. Les solutions cherchées sont donc les fonctions

$$
\boxed{y(x)=\frac16+C e^{-x}}
$$

où $C$ parcourt $\mathbb R$.

> [!METHODE]
> On peut retrouver toutes les solutions de $z'=-z$ en dérivant $x\mapsto e^x z(x)$. Sa dérivée s’annule sur $\mathbb R$, donc $e^x z(x)$ est constante.

### Q30

**3.a — Passage de $h$ à $g$**

> [!INDICATION]
> Dériver l’inverse de $g$. Remplacer $h$ et $h'$ par leurs expressions dans l’équation vérifiée par $h$, puis isoler $g'$.

#### Solution

Comme $g$ ne s’annule pas et que $h=\frac1g$, la dérivation de l’inverse donne $h'=-\frac{g'}{g^2}$. Si $h$ vérifie l’équation linéaire, alors, pour tout réel $x$,

$$
-\frac{g'(x)}{g(x)^2}=-\frac{1}{g(x)}+\frac16
$$

On multiplie cette égalité par $-g(x)^2$.

$$
\boxed{g'(x)=g(x)-\frac16g(x)^2}
$$

Ainsi, $g$ est solution de $(E)$.

> [!PIEGE]
> Relever l’hypothèse que $g$ ne s’annule pas sur $\mathbb R$. Elle permet de former l’inverse et garantit que la multiplication par $-g(x)^2$ est valable en tout point.

### Q31

**3.b — Vérification pour la famille $(g_m)$**

> [!INDICATION]
> Former l’inverse de $g_m$. À quelle famille de fonctions trouvée dans la partie B peut-on le comparer ?

#### Solution

Pour $m\ge 0$, le dénominateur $1+6me^{-x}$ est supérieur ou égal à $1$. La fonction $g_m$ est donc dérivable sur $\mathbb R$ et ne s’annule pas. Son inverse vérifie

$$
\frac{1}{g_m(x)}=\frac16+me^{-x}
$$

C’est une solution de l’équation linéaire de la question 2, avec $C=m$. Par la question 3.a, **$g_m$ est solution de $(E)$ pour tout $m\ge0$**.

## Exercice 4 (5 points)

Pour chaque affirmation, rédiger le calcul ou le raisonnement qui permet de trancher, puis donner le verdict.

### Q32

**Affirmation 1 — Seuil renvoyé par le script**

> [!INDICATION]
> Traduire les affectations de la boucle en une relation entre deux termes consécutifs de la suite.

> [!INDICATION]
> Chercher quel nombre ajouter aux termes pour obtenir une suite géométrique, puis contrôler les rangs autour du franchissement.

#### Solution

Le script part de $u_0=7$ et calcule les termes de la suite définie par $u_{n+1}=1{,}05u_n+3$. Il renvoie le premier rang où $u_n\ge100$. On a

$$
u_{n+1}+60=1{,}05(u_n+60)
$$

La suite $(u_n+60)$ est géométrique de premier terme $67$ et de raison $1{,}05$. Ainsi,

$$
u_n=67(1{,}05)^n-60
$$

La suite $(u_n)$ est strictement croissante. On calcule

$$
u_{17}\approx93{,}57
$$

$$
u_{18}\approx101{,}24
$$

Le premier rang où le seuil est atteint est $18$. **L’affirmation 1 est vraie.**

> [!METHODE]
> Après $n$ passages dans la boucle, les variables du script contiennent le rang $n$ et le terme $u_n$. L’examen de deux rangs consécutifs suffit à établir le premier franchissement une fois la croissance prouvée.

### Q33

**Affirmation 2 — Limite de la somme géométrique**

> [!INDICATION]
> Reconnaître une somme géométrique en comptant les termes à partir de la puissance d’exposant zéro.

#### Solution

La somme $S_n$ contient les $n+1$ premiers termes d’une suite géométrique de premier terme $1$ et de raison $\frac15$.

$$
S_n=\frac{1-(\frac15)^{n+1}}{1-\frac15}
$$

Puisque la raison est comprise strictement entre $0$ et $1$, la puissance au numérateur tend vers $0$. On en déduit

$$
\boxed{\lim_{n\to+\infty}S_n=\frac54}
$$

**L’affirmation 2 est vraie.**

> [!METHODE]
> Pour retrouver la formule d’une somme géométrique de premier terme $1$, multiplier la somme par la raison, puis soustraire cette nouvelle somme à la première. Les puissances communes s’éliminent.

### Q34

**Affirmation 3 — Nombre de binômes**

> [!INDICATION]
> Se demander ce qui arrive au binôme si l’on échange les deux élèves. En tenir compte dans le dénombrement.

#### Solution

Un binôme est un ensemble de deux élèves. En choisissant successivement deux élèves distincts, chaque binôme est compté deux fois. Le nombre de binômes est

$$
\binom{30}{2}=\frac{30\times29}{2}
$$

Il y a **$435$ binômes**. **L’affirmation 3 est fausse.**

### Q35

**Affirmation 4 — Existence et unicité d’une solution**

> [!INDICATION]
> Étudier la dérivée pour déterminer combien de fois $f$ peut atteindre une même valeur sur l’intervalle.

> [!INDICATION]
> Choisir deux abscisses dont les images encadrent $1$. Penser à des valeurs dont le logarithme est facile à calculer.

#### Solution

La fonction $f$ est continue sur $[1,+\infty[$. On dérive le produit de $x$ et de $(\ln x)^2$. La dérivée du deuxième facteur est $\frac{2\ln x}{x}$. Après simplification et factorisation,

$$
f'(x)=\ln x\,(\ln x+2)
$$

Pour $x>1$, les deux facteurs sont strictement positifs. Ainsi, $f$ est strictement croissante sur $[1,+\infty[$. On a $f(1)=0$ et $f(e)=e$, donc $1$ est strictement compris entre ces deux valeurs. Par le théorème des valeurs intermédiaires, l’équation $f(x)=1$ admet une solution dans $]1,e[$. La stricte croissance assure son unicité sur $[1,+\infty[$. **L’affirmation 4 est vraie.**

### Q36

**Affirmation 5 — Calcul d’une intégrale**

> [!INDICATION]
> Pour l’intégration par parties, choisir un facteur à dériver pour simplifier le produit et un facteur dont on connaît une primitive.

#### Solution

On note $I=\int_0^1 xe^{-x}\,dx$. Par intégration par parties, en dérivant $x$ et en prenant $-e^{-x}$ comme primitive de $e^{-x}$, on obtient

$$
I=\left[-xe^{-x}\right]_0^1+\int_0^1 e^{-x}\,dx
$$

$$
I=-e^{-1}+(1-e^{-1})
$$

$$
\boxed{I=\frac{e-2}{e}}
$$

**L’affirmation 5 est vraie.**

> [!METHODE]
> Pour vérifier les signes après l’intégration par parties, on peut dériver $x\mapsto -(x+1)e^{-x}$. On retrouve l’intégrande, puis on évalue la primitive à chacune des deux bornes.

## Bilan

- **Géométrie dans l’espace.** Refaire les questions 2.a à 2.d de l’exercice 1 en choisissant deux vecteurs du plan et en expliquant le passage de la normale à la droite paramétrée. Pour calculer une distance à un plan, chercher d’abord le projeté puis la norme du vecteur qui y conduit.
- **Probabilités.** Comparer les questions A.3 et A.4 de l’exercice 2. Dans la première, on réunit tous les chemins qui mènent à droite. Dans la seconde, on restreint le calcul aux chemins qui aboutissent à gauche. Pour la partie C, s’entraîner à traduire l’événement de retour en un nombre de succès avant d’appliquer la loi binomiale.
- **Suites et équations différentielles.** Repérer la valeur d’équilibre avant de translater les termes de la suite ou la fonction. Ce geste relie la suite de probabilités, le seuil du script et l’équation linéaire de l’exercice 3. Revoir le terme général d’une suite géométrique et les solutions de l’équation $z'=az$.
- **Analyse.** Relier la convexité à la position de la courbe par rapport à une tangente et la positivité au calcul d’une aire sous la courbe. Pour reprendre les affirmations 4 et 5 du dernier exercice, justifier successivement l’existence et l’unicité, puis contrôler l’intégration par parties en dérivant la primitive obtenue.
