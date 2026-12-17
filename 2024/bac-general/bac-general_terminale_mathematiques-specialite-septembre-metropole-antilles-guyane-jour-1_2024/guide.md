# Bac général Terminale — Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane jour 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/64c2643eb324997ca9b9523f87479b0d2478bbed#diff-afad3fcd6dc716bc406ec6b3e2422c663236efdfdcc92717fee7a32e5ef90530) |

## Présentation du sujet

Cette épreuve de quatre heures comporte quatre exercices obligatoires. La calculatrice est autorisée en mode examen actif, ainsi que la calculatrice sans mémoire de type collège.

- **Exercice 1 (6 points)** — Un cube sert de support à des calculs de coordonnées, de distances et de volumes. Le point délicat est d’identifier le projeté qui donne la hauteur du tétraèdre.
- **Exercice 2 (5 points)** — Deux parties indépendantes. La première utilise l’intégration par parties pour calculer le volume d’un bonbon. La seconde fait intervenir la dérivation, le logarithme et le théorème des valeurs intermédiaires.
- **Exercice 3 (5 points)** — Cinq affirmations indépendantes à justifier. Les outils sont la définition d’une suite géométrique, l’encadrement, la récurrence, la croissance comparée et la convergence monotone. La dernière question demande de lire un script Python.
- **Exercice 4 (4 points)** — Deux parties indépendantes. La première porte sur une loi binomiale et un seuil. La seconde combine l’espérance, la variance d’une somme et l’inégalité de Bienaymé–Tchebychev.

Les coordonnées du cube, le signe de $f$ et l’identification de la loi binomiale sont des points d’entrée courts. Une répartition possible est de consacrer 65 minutes à l’exercice 1, 55 minutes à chacun des exercices 2 et 3 et 45 minutes à l’exercice 4. Il reste alors 20 minutes pour vérifier les justifications, les inégalités strictes et les arrondis.

## Exercice 1

**Rappel de cours.** Dans un repère orthonormé, les coefficients de $x$, $y$ et $z$ d’une équation de plan donnent un vecteur normal à ce plan. La droite passant par un point et dirigée par ce vecteur rencontre le plan au projeté orthogonal du point. La distance à ce projeté fournit la hauteur d’une pyramide dont la base est dans le plan.

### Q1.a

> [!INDICATION]
> Lire les coordonnées dans l’ordre des directions du repère. Pour le milieu, faire la moyenne des coordonnées de ses deux extrémités.

#### Solution

Les sommets $D$ et $B$ sont les extrémités de deux vecteurs du repère. Le sommet $G$ s’obtient en avançant d’une unité dans chacune des trois directions. Les coordonnées de $I$ sont les moyennes de celles de $B$ et de $D$.

- **$D(0\,;\,1\,;\,0)$**
- **$B(1\,;\,0\,;\,0)$**
- **$I(\frac12\,;\,\frac12\,;\,0)$**
- **$G(1\,;\,1\,;\,1)$**

### Q1.b

> [!INDICATION]
> Passer de $I$ à $G$ pour calculer le déplacement de référence. Utiliser ensuite le déplacement de $I$ vers $L$ donné par l’énoncé.

#### Solution

Pour calculer $\overrightarrow{IG}$, on soustrait les coordonnées du point de départ à celles du point d’arrivée.

$$
\overrightarrow{IG}=\begin{pmatrix}\frac12\\\frac12\\1\end{pmatrix}.
$$

Le déplacement demandé s’obtient en multipliant chaque composante par $\frac34$.

$$
\overrightarrow{IL}=\begin{pmatrix}\frac38\\\frac38\\\frac34\end{pmatrix}.
$$

On ajoute les composantes de $\overrightarrow{IL}$ aux coordonnées de $I$.

$$
\boxed{L\left(\frac78\,;\,\frac78\,;\,\frac34\right)}
$$

### Q2

> [!INDICATION]
> Tester les coordonnées des trois points dans l’équation proposée. Pour justifier que ces points déterminent un plan, comparer leurs cotes.

#### Solution

Le vecteur des coefficients de $x$, $y$ et $z$ est non nul. L’équation définit donc un plan, de vecteur normal

$$
\vec n=\begin{pmatrix}1\\1\\-1\end{pmatrix}.
$$

En $B$ comme en $D$, la somme $x+y$ vaut un et la cote vaut zéro. En $G$, la somme $x+y$ vaut deux et la cote vaut un. Le membre de gauche s’annule donc en chacun des trois points.

La cote est nulle sur la droite $(BD)$, car $B$ et $D$ sont distincts et de cote nulle. La cote de $G$ vaut $1$, donc les trois points sont non alignés. Leur plan a pour équation

$$
\boxed{x+y-z-1=0}.
$$

### Q3.a

> [!INDICATION]
> Pour paramétrer une droite, choisir un point de passage et un vecteur directeur. La perpendicularité au plan donne la direction.

#### Solution

La droite $\Delta$ passe par $L$ et admet pour vecteur directeur le vecteur normal $\vec n$ trouvé en Q2. Un point $M$ de $\Delta$ est obtenu en ajoutant à $L$ un multiple de ce vecteur.

$$
\overrightarrow{LM}=t\vec n
$$

En coordonnées, avec $t\in\mathbb R$, cela donne la représentation suivante.

$$
\begin{cases}
x=\frac78+t\\
y=\frac78+t\\
z=\frac34-t
\end{cases}
$$

### Q3.b

> [!INDICATION]
> Exprimer les conditions sur l’abscisse et l’ordonnée d’un point de $(AE)$. Les imposer dans le paramétrage de $\Delta$.

#### Solution

Dans le repère choisi, $(AE)$ est l’axe des cotes. En imposant l’abscisse nulle dans le paramétrage, on trouve

$$
t=-\frac78.
$$

Cette valeur annule aussi l’ordonnée. Elle donne la cote

$$
z=\frac34+\frac78.
$$

Le paramètre trouvé est unique. Les deux droites sont donc sécantes au point

$$
\boxed{K\left(0\,;\,0\,;\,\frac{13}{8}\right)}.
$$

Le point $K$ est situé au-delà de $E$ sur la droite $(AE)$, puisque sa cote est supérieure à $1$.

### Q3.c

> [!INDICATION]
> Vérifier que $L$ appartient au plan $(BDG)$, puis préciser la position de la droite $(KL)$ par rapport à ce plan.

#### Solution

Le milieu $I$ de $[BD]$ et le sommet $G$ appartiennent au plan $(BDG)$. Par définition de $L$, ce point appartient à la droite $(IG)$ et donc au plan.

La droite $(KL)$ est $\Delta$. Elle est perpendiculaire au plan en $L$. **Le point $L$ est le projeté orthogonal de $K$ sur le plan $(BDG)$.**

### Q4.a

> [!INDICATION]
> Former le vecteur qui va de $K$ à $L$, puis utiliser la formule de sa norme dans le repère orthonormé.

#### Solution

En soustrayant les coordonnées de $K$ à celles de $L$, on trouve

$$
\overrightarrow{KL}=\begin{pmatrix}\frac78\\\frac78\\-\frac78\end{pmatrix}.
$$

Les trois composantes ont la même valeur absolue. La distance cherchée vaut donc

$$
KL=\sqrt{3\left(\frac78\right)^2}.
$$

$$
\boxed{KL=\frac{7\sqrt3}{8}}
$$

### Q4.b

> [!INDICATION]
> Calculer la diagonale du carré $ABCD$. Dans le triangle équilatéral, la hauteur relative au côté $DB$ passe par son milieu.

#### Solution

La diagonale du carré unité a pour longueur $DB=\sqrt2$. Dans le triangle équilatéral $DBG$, la hauteur issue de $G$ coupe $[DB]$ en son milieu $I$.

Dans le triangle $GID$, rectangle en $I$, le théorème de Pythagore donne

$$
GI^2=(\sqrt2)^2-\left(\frac{\sqrt2}{2}\right)^2.
$$

Ainsi, $GI=\frac{\sqrt6}{2}$. On calcule l’aire en multipliant la base par la hauteur et en divisant par deux.

$$
\mathcal A(DBG)=\frac12\times\sqrt2\times\frac{\sqrt6}{2}.
$$

$$
\boxed{\mathcal A(DBG)=\frac{\sqrt3}{2}}
$$

### Q4.c

> [!INDICATION]
> Choisir $DBG$ comme base. Chercher la distance du sommet restant au plan de cette base dans les questions précédentes.

#### Solution

Le sommet opposé à la base $DBG$ est $K$. Son projeté orthogonal sur $(BDG)$ est $L$, donc la hauteur relative à cette base est $KL$. La formule de volume donne

$$
V_{KDBG}=\frac13\times\frac{\sqrt3}{2}\times\frac{7\sqrt3}{8}.
$$

Le produit des deux facteurs $\sqrt3$ vaut $3$.

$$
\boxed{V_{KDBG}=\frac7{16}}
$$

### Q5.a

> [!INDICATION]
> Repérer la base carrée et le pied de la perpendiculaire issue de $K_a$.

#### Solution

La base $ABCD$ est le carré unité, dans le plan d’équation $z=0$.

L’axe $(AE)$ est perpendiculaire à ce plan. Le pied de la hauteur issue de $K_a$ est donc $A$. La hauteur vaut $a$, puisque $a>0$. On obtient

$$
\boxed{V_a=\frac a3}.
$$

### Q5.b

> [!INDICATION]
> Reporter les trois expressions en $t'$ dans l’équation du plan. Résoudre l’équation ainsi obtenue pour revenir aux coordonnées.

#### Solution

Un point de $\Delta_a$ a pour coordonnées $(t'\,;\,t'\,;\,a-t')$. Pour que ce point appartienne au plan $(BDG)$, il faut et il suffit que

$$
t'+t'-(a-t')-1=0.
$$

Cette équation est du premier degré en $t'$ et possède une unique solution.

$$
t'=\frac{a+1}{3}.
$$

Les deux premières coordonnées de $L_a$ valent donc $\frac{a+1}{3}$. Sa cote est $a-\frac{a+1}{3}$, d’où

$$
\boxed{L_a\left(\frac{a+1}{3}\,;\,\frac{a+1}{3}\,;\,\frac{2a-1}{3}\right)}.
$$

### Q5.c

> [!INDICATION]
> Retrouver, avec $K_a$ et $L_a$, le rôle joué par $K$ et $L$ dans le calcul du volume du premier tétraèdre.

> [!INDICATION]
> Écrire les deux volumes en fonction de $a$, puis résoudre l’égalité en gardant la condition $a>0$.

#### Solution

Le paramètre $t'=0$ montre que $K_a$ appartient à $\Delta_a$. Cette droite a pour vecteur directeur $\vec n$, normal au plan $(BDG)$. Son intersection $L_a$ avec ce plan est donc le projeté orthogonal cherché.

Les coordonnées trouvées en Q5.b donnent

$$
\overrightarrow{K_aL_a}=\frac{a+1}{3}\vec n.
$$

La norme de $\vec n$ vaut $\sqrt3$. Comme $a+1$ est positif, la hauteur du tétraèdre de base $GBD$ vaut

$$
K_aL_a=\frac{(a+1)\sqrt3}{3}.
$$

En utilisant l’aire calculée en Q4.b, on obtient

$$
V_{GBDK_a}=\frac{a+1}{6}.
$$

Pour égaler le volume de la pyramide de base $ABCD$, il faut et il suffit que

$$
\frac{a+1}{6}=\frac a3.
$$

En multipliant par $6$, on obtient $a+1=2a$. L’unique solution convient puisqu’elle est strictement positive.

$$
\boxed{a=1}
$$

Pour cette valeur, $K_a$ est le point $E$ et les deux volumes valent $\frac13$.

## Exercice 2 — Partie A

**Rappel de cours.** Pour une fonction continue et positive ou nulle sur un intervalle, l’intégrale sur cet intervalle est l’aire sous la courbe, en unités d’aire du repère. L’intégration par parties est issue de la dérivée d’un produit. Elle permet ici d’abaisser le degré du polynôme qui multiplie l’exponentielle.

### Q1.a

> [!INDICATION]
> Étudier le signe des deux facteurs de $f(x)$ sur l’intervalle demandé.

#### Solution

Sur l’intervalle $[-1\,;\,1]$, on a $\lvert x\rvert\le 1$, d’où $1-x^2\ge 0$. L’exponentielle est strictement positive. Le produit est donc **positif ou nul sur tout l’intervalle**.

### Q1.b

> [!INDICATION]
> Choisir comme facteur à dériver celui dont la dérivation simplifie l’expression.

> [!INDICATION]
> L’exponentielle est sa propre primitive. Une fois la formule appliquée, évaluer le produit aux deux bornes.

#### Solution

Pour intégrer $uv'$, la formule d’intégration par parties sur $[-1\,;\,1]$ s’écrit

$$
\int_{-1}^1 u(x)v'(x)\,\mathrm dx
=\bigl[u(x)v(x)\bigr]_{-1}^1-\int_{-1}^1 u'(x)v(x)\,\mathrm dx.
$$

On choisit $u(x)=1-x^2$ et $v(x)=\mathrm e^x$. La dérivée du premier facteur est $u'(x)=-2x$. Le signe moins de la formule devient donc un signe plus devant la seconde intégrale.

$$
\int_{-1}^1 f(x)\,\mathrm dx
=\bigl[(1-x^2)\mathrm e^x\bigr]_{-1}^1+2\int_{-1}^1 x\mathrm e^x\,\mathrm dx.
$$

Aux deux bornes, le facteur $1-x^2$ est nul. Il reste

$$
\boxed{\int_{-1}^1 f(x)\,\mathrm dx=2\int_{-1}^1 x\mathrm e^x\,\mathrm dx}.
$$

### Q2

> [!INDICATION]
> Utiliser le résultat de Q1.b pour ramener le calcul de l’aire à une primitive de $x\mapsto x\mathrm e^x$.

> [!INDICATION]
> Dériver $(x+c)\mathrm e^x$ avec $c$ constant, puis choisir $c$ pour ne garder que le facteur $x$ devant l’exponentielle.

#### Solution

On peut trouver une primitive en dérivant le produit suivant.

$$
\bigl((x-1)\mathrm e^x\bigr)'=\mathrm e^x+(x-1)\mathrm e^x.
$$

Cette dérivée se réduit à $x\mathrm e^x$. La primitive vaut zéro en $1$ et $-2\mathrm e^{-1}$ en $-1$.

$$
\int_{-1}^1 x\mathrm e^x\,\mathrm dx=\frac2{\mathrm e}.
$$

Le résultat de Q1.a assure que l’intégrale de $f$ donne l’aire grisée. Comme une unité du repère vaut $1\,\mathrm{cm}$, Q1.b conduit à

$$
S=\frac4{\mathrm e}\,\mathrm{cm}^2.
$$

La relation donnée dans l’énoncé multiplie cette aire par la longueur de $3\,\mathrm{cm}$.

$$
V=\frac{12}{\mathrm e}\,\mathrm{cm}^3.
$$

En arrondissant seulement à la fin, au dixième de centimètre cube, on obtient

$$
\boxed{V\approx 4{,}4\,\mathrm{cm}^3}.
$$

## Exercice 2 — Partie B

**Rappel de cours.** Le signe de la dérivée donne le sens de variation d’une fonction dérivable. Une fonction continue qui prend des valeurs de part et d’autre d’un niveau atteint ce niveau entre les deux abscisses correspondantes. Sur un intervalle où elle est strictement monotone, elle l’atteint au plus une fois. Dans le modèle, $q$ mesure des centaines de bonbons et $B(q)$ des dizaines d’euros.

### Q1.a

> [!INDICATION]
> Déterminer séparément la limite du facteur polynomial et celle du facteur contenant le logarithme.

#### Solution

Quand $q$ tend vers l’infini, le logarithme tend vers $+\infty$. Le facteur $2-3\ln q$ tend donc vers $-\infty$.

Le facteur $8q^2$ tend vers $+\infty$. Le produit tend ainsi vers $-\infty$, et la soustraction de trois conserve cette limite.

$$
\boxed{\lim_{q\to+\infty}B(q)=-\infty}
$$

### Q1.b

> [!INDICATION]
> Appliquer la règle de dérivation d’un produit aux deux facteurs qui dépendent de $q$, puis chercher un facteur commun.

#### Solution

On dérive le produit de $q^2$ et de $2-3\ln q$. La première dérivée vaut $2q$ et la seconde vaut $-3/q$. La constante additive $-3$ a pour dérivée zéro.

$$
B'(q)=8\left(2q(2-3\ln q)-3q^2\frac1q\right).
$$

Dans la parenthèse, les termes sans logarithme se réduisent à $q$ et le terme logarithmique vaut $-6q\ln q$. Pour tout $q$ du domaine, cela donne

$$
\boxed{B'(q)=8q(1-6\ln q)}.
$$

### Q1.c

> [!INDICATION]
> Isoler le facteur qui peut changer de signe. Utiliser la croissance du logarithme pour étudier les deux côtés de son zéro.

> [!INDICATION]
> Pour compléter le tableau, calculer la valeur à gauche et celle au point où la dérivée s’annule. Réutiliser la limite obtenue en Q1.a.

#### Solution

Le facteur $8q$ est strictement positif sur tout le domaine. Le signe de $B'(q)$ est donc celui de $1-6\ln q$. Celui-ci s’annule quand $\ln q=\frac16$, c’est-à-dire pour $q_*=\mathrm e^{1/6}$.

Puisque le logarithme est strictement croissant, $B'(q)$ est strictement positif avant $q_*$ et strictement négatif après. La fonction est strictement croissante jusqu’à $q_*$, puis strictement décroissante. À gauche,

$$
B(0{,}01)=8(0{,}01)^2(2-3\ln(0{,}01))-3.
$$

Cette valeur vaut environ $-2{,}987$. En $q_*$, le facteur $2-3\ln q_*$ vaut $\frac32$ et $q_*^2$ vaut $\mathrm e^{1/3}$. D’où

$$
B(q_*)=12\mathrm e^{1/3}-3.
$$

$$
\begin{array}{c|ccccc}
q & 0{,}01 & & q_* & & +\infty\\ \hline
B'(q) & & + & 0 & - & \\ \hline
 & & & 12\mathrm e^{1/3}-3 & & \\
B(q) & & \nearrow & & \searrow & \\
 & B(0{,}01) & & & & -\infty
\end{array}
$$

### Q1.d

> [!INDICATION]
> Lire le maximum dans le tableau de variation, puis convertir la valeur de $B$ en euros avant d’arrondir.

#### Solution

Le tableau donne le maximum en $q_*=\mathrm e^{1/6}$. Pour convertir les dizaines d’euros en euros, on multiplie sa valeur par $10$.

$$
10B(q_*)=(120\mathrm e^{1/3}-30)\,\text{euros}.
$$

Le calcul donne environ $137{,}47$ euros. **Le bénéfice maximal est de 137 euros à l’euro près.**

Le modèle continu donne $q_*\approx 1{,}181$. Pour une vente entière de 118 bonbons, le calcul de $10B(1{,}18)$ donne également 137 euros à l’euro près. Le maximum arrondi est donc le même si l’on impose un nombre entier de bonbons.

### Q2.a

> [!INDICATION]
> Situer $1{,}2$ par rapport au maximum. Sur cette branche, trouver deux abscisses dont les images encadrent le niveau demandé.

> [!INDICATION]
> Une fois l’existence et l’unicité établies, resserrer l’intervalle à la calculatrice jusqu’à pouvoir arrondir l’abscisse avec la précision demandée.

#### Solution

Comme $q_*\approx 1{,}181$ est inférieur à $1{,}2$, la fonction $B$ est strictement décroissante à partir de $1{,}2$. Elle est continue sur cet intervalle.

On a $B(1{,}2)\approx 13{,}739$ et $B(2)\approx -5{,}542$. Le niveau $10$ est compris entre ces deux images. Par le théorème des valeurs intermédiaires, il est atteint sur $[1{,}2\,;\,2]$. La stricte décroissance garantit l’unicité sur $[1{,}2\,;\,+\infty[$.

Pour l’arrondi, la calculatrice donne $B(1{,}558)>10$ et $B(1{,}5585)<10$. La décroissance place donc $\beta$ strictement entre $1{,}558$ et $1{,}5585$. Au millième près,

$$
\boxed{\beta\approx 1{,}558}.
$$

### Q2.b

> [!INDICATION]
> Placer les deux solutions sur le tableau de variation et repérer où la fonction est au-dessus du niveau $10$.

> [!INDICATION]
> Passer des centaines de bonbons au nombre entier de bonbons. Tester les valeurs entières voisines de chaque seuil.

#### Solution

Un bénéfice de 100 euros correspond à $B(q)=10$. Sur la branche croissante, $B$ dépasse ce niveau après $\alpha$. Sur la branche décroissante, il repasse sous ce niveau après $\beta$. Le bénéfice dépasse donc strictement 100 euros exactement pour

$$
q\in]\alpha\,;\,\beta[.
$$

Sur la branche croissante, $B(0{,}75)\approx 9{,}884$ et $B(0{,}76)\approx 10{,}046$. Donc $\alpha\in]0{,}75\,;\,0{,}76[$. L’encadrement de Q2.a donne aussi $\beta\in]1{,}55\,;\,1{,}56[$.

Le nombre de bonbons vaut $100q$. À 75 bonbons, le bénéfice est inférieur à 100 euros. À 156 bonbons, il est redescendu sous ce seuil. **Les quantités admissibles vont de 76 à 155 bonbons, bornes incluses.**

> [!METHODE]
> Pour exploiter un seuil numérique sur une quantité entière, encadrer la racine entre deux quantités réalisables consécutives. L’arrondi de la racine sert à la situer, et la comparaison des images permet de trancher au voisinage du seuil.

## Exercice 3

**Rappel de cours.** Pour une suite définie par récurrence, une réponse peut prendre la forme d’une relation entre termes successifs, d’une preuve par récurrence ou d’un argument de limite. Le théorème des gendarmes demande deux bornes qui convergent vers la même valeur. Le théorème de convergence monotone établit l’existence d’une limite pour une suite décroissante et minorée.

### Q1

> [!INDICATION]
> Partir de $w_{n+1}$. Utiliser la relation sur $t_{n+1}$ et mettre le bon coefficient en facteur pour faire apparaître $w_n$.

#### Solution

Par définition de $w$ et par la relation donnée sur $t$,

$$
w_{n+1}=-0{,}8t_n+18-10.
$$

La somme des termes constants vaut $8$. En mettant $-0{,}8$ en facteur, le terme entre parenthèses est $t_n-10$. Il vient

$$
w_{n+1}=-0{,}8w_n.
$$

Cette relation vaut pour tout $n\in\mathbb N$. **L’affirmation est vraie. La suite est géométrique de raison $-0{,}8$.**

> [!METHODE]
> Pour une récurrence de la forme $t_{n+1}=at_n+b$, chercher un point fixe $c$ vérifiant $c=ac+b$. La différence $t_n-c$ évolue alors en étant multipliée par $a$.

### Q2

> [!INDICATION]
> L’encadrement porte sur $S_n$. Diviser par le dénominateur de $u_n$ et regarder ce que deviennent les deux bornes.

#### Solution

Comme $n>0$, diviser par $n$ conserve le sens des deux inégalités. On obtient les bornes

$$
3-\frac4n\le u_n
$$

et

$$
u_n\le 3+\frac4n.
$$

L’écart de chaque borne à $3$ vaut $\frac4n$, qui tend vers $0$. Le théorème des gendarmes donne

$$
\boxed{\lim_{n\to+\infty}u_n=3}.
$$

**L’affirmation est vraie.**

### Q3

> [!INDICATION]
> Vérifier la formule au premier rang, puis supposer qu’elle est vraie au rang $n$. Remplacer $v_n$ dans la relation de récurrence et mettre au même dénominateur.

#### Solution

**Initialisation.** Au rang $1$, le numérateur de la formule vaut $2$ et le dénominateur vaut $1$. On retrouve bien $v_1$.

**Hérédité.** Supposons que $v_n=\frac{n+1}{n}$ pour un entier $n\ge 1$. Ce terme est strictement positif. Son inverse est $\frac{n}{n+1}$, d’où

$$
v_{n+1}=2-\frac{n}{n+1}.
$$

Au dénominateur $n+1$, le numérateur devient $2(n+1)-n$, soit $n+2$.

$$
v_{n+1}=\frac{n+2}{n+1}.
$$

C’est la formule proposée au rang $n+1$. **L’affirmation est vraie par récurrence.**

### Q4

> [!INDICATION]
> Factoriser par le terme qui croît le plus vite. Appliquer la croissance comparée au quotient qui apparaît.

#### Solution

Les deux termes de la différence tendent vers $+\infty$. Pour déterminer la limite de leur différence, on factorise par $\mathrm e^n$.

$$
u_n=\mathrm e^n\left(1-\frac{n}{\mathrm e^n}\right).
$$

La croissance comparée entre une puissance et l’exponentielle donne

$$
\lim_{n\to+\infty}\frac{n}{\mathrm e^n}=0.
$$

Le facteur entre parenthèses tend vers $1$ et est donc, par exemple, supérieur à $\frac12$ à partir d’un certain rang. Il en résulte que

$$
\boxed{\lim_{n\to+\infty}u_n=+\infty}.
$$

**L’affirmation est fausse.**

### Q5

> [!INDICATION]
> Traduire en une relation de récurrence la mise à jour effectuée par le script Python.

> [!INDICATION]
> Établir d’abord l’existence d’une limite. Utiliser ensuite l’encadrement pour justifier le passage à la limite dans la division.

#### Solution

L’appel `u(0)` laisse la variable `valeur` à son état initial, donc $u_0=2$. Dans l’appel `u(n)`, il y a exactement $n$ mises à jour. Pour passer du résultat de l’appel `u(n)` à celui de `u(n+1)`, on effectue une mise à jour supplémentaire.

$$
u_{n+1}=\frac12\left(u_n+\frac2{u_n}\right).
$$

La suite est décroissante et minorée par $\sqrt2$, comme admis dans l’énoncé. Elle converge donc vers un réel $\ell\ge\sqrt2$. Le membre de droite est une fonction continue de $u_n$ pour des valeurs strictement positives. Comme $u_{n+1}$ tend également vers $\ell$, on obtient

$$
\ell=\frac12\left(\ell+\frac2\ell\right).
$$

On multiplie par $2$, puis on retranche $\ell$ de part et d’autre. Comme $\ell>0$, la multiplication par $\ell$ donne $\ell^2=2$. On retient la racine positive.

$$
\boxed{\ell=\sqrt2}
$$

**L’affirmation est vraie.**

## Exercice 4 — Partie A

**Rappel de cours.** Une variable suit une loi binomiale lorsqu’elle compte les succès d’un nombre fixé d’épreuves de Bernoulli indépendantes de même probabilité de succès. Le succès est l’issue que l’on compte. La formule combine le choix des positions des succès et la probabilité d’une disposition précise.

### Q1

> [!INDICATION]
> Lire ce que compte $N$ pour choisir le succès, puis relever le nombre d’épreuves, leur probabilité de succès et l’hypothèse d’indépendance.

#### Solution

Chaque prélèvement donne un cachet conforme ou non conforme. On appelle « succès » le second cas, puisque $N$ compte les cachets non conformes. Pour chaque prélèvement, la probabilité du succès est $0{,}02$, et les $100$ prélèvements sont indépendants du point de vue de la conformité. Ainsi,

$$
\boxed{N\sim\mathcal B(100\,;\,0{,}02)}.
$$

### Q2

> [!INDICATION]
> Utiliser l’espérance d’une binomiale de paramètres $n$ et $p$, puis exprimer le résultat par boîte de 100 cachets.

#### Solution

Pour la loi binomiale, l’espérance est le produit du nombre d’épreuves par la probabilité d’un succès. Ici,

$$
\mathrm E(N)=100\times 0{,}02.
$$

$$
\boxed{\mathrm E(N)=2}
$$

Sur un grand nombre de boîtes de 100, le nombre moyen de cachets non conformes par boîte est proche de deux.

### Q3.a

> [!INDICATION]
> Utiliser la formule d’une probabilité ponctuelle de la loi binomiale. Compter les positions où peuvent se trouver les cachets non conformes.

#### Solution

Il y a $\binom{100}{3}$ manières de choisir les positions des trois cachets non conformes. Pour chacune, l’indépendance donne le produit de trois facteurs $0{,}02$ et de 97 facteurs $0{,}98$. Les dispositions étant disjointes,

$$
\mathbb P(N=3)=\binom{100}{3}(0{,}02)^3(0{,}98)^{97}.
$$

La valeur obtenue à la calculatrice est arrondie au millième.

$$
\boxed{\mathbb P(N=3)\approx 0{,}182}
$$

### Q3.b

> [!INDICATION]
> Exprimer le nombre de cachets conformes en fonction de $N$. Transformer la condition « au moins » avant de choisir les probabilités à additionner.

#### Solution

Le nombre de cachets conformes est $100-N$. Il est supérieur ou égal à $95$ exactement lorsque $N\le 5$. On cumule donc les probabilités pour zéro à cinq cachets non conformes.

$$
\mathbb P(N\in\{0,\ldots,5\})=\sum_{k=0}^{5}\binom{100}{k}(0{,}02)^k(0{,}98)^{100-k}.
$$

La somme vaut environ $0{,}984516$. Au millième près,

$$
\boxed{\mathbb P(N\le 5)\approx 0{,}985}.
$$

### Q4

> [!INDICATION]
> Pour $n$ cachets, former la probabilité de l’intersection des $n$ événements « le cachet est conforme ».

> [!INDICATION]
> Prendre le logarithme pour faire apparaître $n$ comme facteur. Examiner le signe du nombre par lequel il faut diviser.

#### Solution

Chaque cachet est conforme avec la probabilité $0{,}98$. Par indépendance, la probabilité que les $n$ cachets soient tous conformes est $(0{,}98)^n$. Le logarithme, strictement croissant sur $]0\,;\,+\infty[$, transforme le critère en

$$
n\ln(0{,}98)>\ln(0{,}5).
$$

Comme $0{,}98<1$, son logarithme est négatif. Diviser par ce logarithme renverse le sens de l’inégalité.

$$
n<\frac{\ln(0{,}5)}{\ln(0{,}98)}.
$$

Le quotient vaut environ $34{,}310$. **La boîte peut donc contenir au maximum 34 cachets.** On peut vérifier le seuil avec les deux entiers voisins. Pour 34 cachets, la probabilité vaut environ $0{,}5031$. Pour 35 cachets, elle vaut environ $0{,}4931$.

## Exercice 4 — Partie B

**Rappel de cours.** L’espérance est additive pour une somme de variables aléatoires. Les variances s’additionnent lorsque les variables sont indépendantes. L’écart-type est la racine carrée de la variance. L’inégalité de Bienaymé–Tchebychev majore la probabilité de s’écarter de l’espérance d’au moins une distance donnée.

### Q1

> [!INDICATION]
> Décomposer l’espérance de la masse totale en espérances de masses individuelles. Préciser l’unité de la réponse.

#### Solution

L’espérance d’une somme est la somme des espérances. Chacune des 100 masses a une espérance de $2\,\mathrm g$. On obtient

$$
\mathrm E(S)=\sum_{i=1}^{100}\mathrm E(M_i).
$$

$$
\boxed{\mathrm E(S)=200\,\mathrm g}
$$

La masse totale moyenne d’une boîte de 100 cachets vaut 200 grammes.

### Q2

> [!INDICATION]
> Passer par les variances pour exploiter l’indépendance des masses. Revenir ensuite à l’écart-type de la somme.

#### Solution

Les variables $M_i$ sont indépendantes. La variance de leur somme est donc

$$
\operatorname{Var}(S)=\sum_{i=1}^{100}\operatorname{Var}(M_i).
$$

Chaque masse individuelle a pour écart-type $\sigma$, donc pour variance $\sigma^2$. Ainsi,

$$
\operatorname{Var}(S)=100\sigma^2.
$$

En prenant la racine carrée, le facteur $100$ devient $10$. Comme $\sigma$ est positif ou nul, on obtient

$$
\boxed{s=10\sigma}.
$$

### Q3.a

> [!INDICATION]
> Reformuler la condition sur la masse totale comme une distance à $200$. Repérer de quel côté de la condition sont les deux valeurs frontières.

#### Solution

Une masse strictement comprise entre 199 et 201 grammes est à une distance strictement inférieure à un gramme de 200 grammes. L’événement est donc $\{\lvert S-200\rvert<1\}$. Son contraire est $\{\lvert S-200\rvert\ge 1\}$ et inclut les deux valeurs frontières.

$$
\mathbb P(\lvert S-200\rvert\ge 1)=1-\mathbb P(\lvert S-200\rvert<1).
$$

Demander une probabilité d’au moins $0{,}9$ pour la masse dans l’intervalle revient donc à exiger

$$
\boxed{\mathbb P(\lvert S-200\rvert\ge 1)\le 0{,}1}.
$$

### Q3.b

> [!INDICATION]
> Identifier l’espérance de la somme, la distance à cette espérance et la variance qui interviennent dans l’inégalité de Bienaymé–Tchebychev.

> [!INDICATION]
> Imposer que le majorant donné par l’inégalité soit au plus égal à la probabilité maximale autorisée.

#### Solution

Pour une variable aléatoire $X$ de variance finie et une distance $r>0$, l’inégalité de Bienaymé–Tchebychev s’écrit

$$
\mathbb P(\lvert X-\mathrm E(X)\rvert\ge r)\le \frac{\operatorname{Var}(X)}{r^2}.
$$

Ici, l’espérance de $S$ vaut $200\,\mathrm g$, le seuil est $1\,\mathrm g$ et la variance vaut $100\sigma^2$ en exprimant les masses en grammes. L’inégalité donne

$$
\mathbb P(\lvert S-200\rvert\ge 1)\le 100\sigma^2.
$$

Il suffit que le majorant soit au plus $0{,}1$. En divisant par $100$, la condition sur la valeur de $\sigma$ exprimée en grammes est

$$
\sigma^2\le 0{,}001.
$$

Comme $\sigma\ge 0$, la plus grande valeur assurant le critère par cette inégalité est

$$
\boxed{\sigma_{\max}=\frac{1}{10\sqrt{10}}\,\mathrm g}.
$$

$$
\sigma_{\max}\approx 0{,}0316\,\mathrm g.
$$

## Bilan

- **Droites, plans et volumes** — Pour trouver une hauteur, choisir la base, écrire la droite normale à son plan passant par le sommet, puis chercher leur intersection. Les questions 3 et 5 de l’exercice 1 reprennent ce raisonnement avec des coordonnées fixes, puis avec un paramètre.
- **Aires et variations** — Avant de calculer une aire sous une courbe, vérifier le signe de la fonction. Pour un seuil de bénéfice, le tableau de variation permet de compter les solutions et de repérer l’intervalle admissible. La conversion en unités entières vient après cette étape.
- **Suites** — Revoir la distinction entre vérifier une formule à tous les rangs, établir la convergence et identifier la limite. La question 5 donne un exemple où le théorème de convergence monotone intervient avant le passage à la limite dans la récurrence.
- **Probabilités** — Traduire la phrase du sujet en événement avant d’utiliser la loi binomiale. Pour une masse totale, calculer la variance de la somme avant d’appliquer Bienaymé–Tchebychev à la distance demandée.
