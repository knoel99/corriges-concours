# B/L · Mathématiques · 17 juin 2023 · Planche 2 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Le rapport du jury relève les difficultés sur la projection orthogonale et le tracé des graphes. Pendant la préparation, réserver une ligne au produit scalaire développé et placer les quatre sommets du losange avant de dessiner une courbe.

## Exercice 1 · Indépendance et projection orthogonale

Le dé porte les probabilités $a_i>0$ avec $\sum_{i=1}^4a_i=1$. Les événements sont $A=\{1,3\}$ et $B=\{1,2\}$. Le vecteur $z$ a pour coordonnées $\sqrt{a_i}$. Les vecteurs $x$ et $y$ conservent les coordonnées de $z$ correspondant respectivement à $A$ et à $B$, les autres étant nulles.

### Question 1.1

> [!INDICATION]
> Lister les faces qui restent possibles quand on connaît la réalisation de B.

#### Solution

Parmi les deux faces autorisées par $B$, seule la face 1 réalise aussi $A$. La normalisation dans cet ensemble donne $\mathbb P(A\mid B)=\mathbb P(A\cap B)/\mathbb P(B)=a_1/(a_1+a_2)$. Le dé peut être déséquilibré, donc cette probabilité dépend des deux poids.

### Question 1.2

> [!INDICATION]
> Calculer d’abord le carré de la norme euclidienne.

#### Solution

Les coordonnées sont les racines carrées des masses. La somme de leurs carrés est la probabilité de toutes les issues, donc $\|z\|^2=1$. La positivité de la norme donne $\|z\|=1$.

### Question 1.3

> [!INDICATION]
> Pour projeter sur une droite engendrée par un vecteur unitaire, calculer une seule coordonnée.

#### Solution

Le projeté de $x$ a la forme $\lambda z$. La condition $\langle x-\lambda z,z\rangle=0$ impose $\lambda=\langle x,z\rangle$, puisque $\|z\|^2=1$. Les faces 1 et 3 fournissent les deux termes du produit scalaire, soit $\pi(x)=(a_1+a_3)z$. Le même raisonnement sur les faces 1 et 2 donne $\pi(y)=(a_1+a_2)z$.

### Question 1.4

> [!INDICATION]
> Développer le produit scalaire des deux résidus et identifier trois probabilités.

#### Solution

Le seul indice où $x$ et $y$ ont tous deux une coordonnée non nulle est $1$, donc $\langle x,y\rangle=a_1$. Notons $p=a_1+a_3$ et $q=a_1+a_2$. Alors
$$
\langle x-pz,y-qz\rangle
=\langle x,y\rangle-q\langle x,z\rangle-p\langle z,y\rangle+pq\|z\|^2
=a_1-pq.
$$
Son annulation signifie que la masse de la face commune est le produit des masses des événements. C’est la condition nécessaire et suffisante d’indépendance de $A$ et $B$.

## Exercice 2 · Intégrales et pente bornée

Sur $[-1,1]$, toutes les fonctions considérées sont nulles aux deux extrémités. La classe $A$ regroupe les fonctions continues vérifiant $|f|\le1$. La classe $B$ regroupe les fonctions de classe $C^1$ vérifiant $|f'|\le1$.

### Question 2.1a

> [!INDICATION]
> Comparer sur tout l’intervalle l’intégrande à une constante.

#### Solution

Le graphe de $|f|$ tient sous la droite d’ordonnée $1$. L’aire sous le graphe est donc majorée par celle du rectangle de hauteur $1$ et de largeur $2$, c’est-à-dire $\int_{-1}^1 |f|\le2$.

### Question 2.1b

> [!INDICATION]
> Quel est le signe de la fonction sur cet intervalle ? Utiliser ensuite sa parité.

#### Solution

Si $|x|\le1$, alors $0\le x^{2n}\le1$. On a donc $0\le f_n\le1$ et $f_n(-1)=f_n(1)=0$. La continuité du polynôme complète la vérification de l’appartenance à $A$. En retirant la valeur absolue, puis en intégrant sur la moitié positive par parité, il vient $I_n=2(1-1/(2n+1))$. Cette suite converge vers $2$, de sorte qu’aucune borne plus petite ne convient à toutes les fonctions de $A$.

### Question 2.2a

> [!INDICATION]
> Partir de l’extrémité la plus proche de x pour estimer la variation de f.

#### Solution

Pour $x\le0$, partir de $-1$. L’inégalité des accroissements finis donne $|f(x)|=|f(x)-f(-1)|\le x+1\le1$. Pour $x\ge0$, partir de $1$ et obtenir $|f(x)|\le1-x\le1$. Les hypothèses $f\in C^1$ et $|f'|\le1$ justifient les estimations sur les deux segments.

### Question 2.2b

> [!INDICATION]
> Dessiner les droites de pente 1 ou −1 passant par chacune des extrémités.

#### Solution

![Le losange délimite les graphes admissibles. La courbe intérieure représente la fonction (1 − x²)/2.](figures/enveloppe-losange.svg)

Depuis $(-1,0)$, la pente bornée impose $-(x+1)\le f(x)\le x+1$. Depuis $(1,0)$, elle impose aussi $-(1-x)\le f(x)\le1-x$. La zone commune forme le losange du dessin. Pour $x\le0$, la distance la plus courte vaut $1+x$. Pour $x\ge0$, elle vaut $1-x$. Dans les deux cas, on obtient $|f(x)|\le1-|x|$, soit $-1+|x|\le f(x)\le1-|x|$.

### Question 2.2c

> [!INDICATION]
> Intégrer séparément l’enveloppe triangulaire et le majorant de la dérivée.

#### Solution

La moitié supérieure du losange est un triangle de base $2$ et de hauteur $1$. Son aire, $1$, majore $\int_{-1}^1|f|$ par la question précédente. Par hypothèse, $|f'|\le1$ sur un intervalle de longueur $2$, donc $\int_{-1}^1|f'|\le2$. La linéarité de l’intégrale fournit la borne $1+2=3$.

## Bilan

La projection sur une droite unitaire fournit un produit scalaire qui mesure l’écart à l’indépendance. Dans le second exercice, les deux valeurs nulles aux extrémités réduisent la borne sur l’aire de 2 à 1 lorsque la pente est bornée.
