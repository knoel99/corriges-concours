# B/L · Mathématiques · 19 juin 2023 · Planche 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Dans le premier exercice, conserver la contrainte de positivité après avoir inversé la matrice. Le rapport précise que le jury demandait l’ensemble des réponses possibles aux questions 2 et 4. Dans le second, identifier le premier calcul qui utilise l’indépendance.

## Exercice 1 · Changement de niveau

Notons $p_i$ la probabilité d’être au cours $i$ le lundi et $q_i$ celle d’y être le mardi. Les trois niveaux sont numérotés dans l’ordre croissant. On utilise les vecteurs colonnes $u=(p_1,p_2,p_3)^{\mathsf T}$ et $v=(q_1,q_2,q_3)^{\mathsf T}$.

### Question 1.1

> [!INDICATION]
> Fixer un niveau du mardi et sommer les probabilités des chemins qui y aboutissent.

#### Solution

Pour être au niveau 1 le mardi, il faut être parti du niveau 1 et y rester, d’où $q_1=p_1/2$. Le niveau 2 s’obtient depuis le niveau 1 par promotion, ou depuis le niveau 2 en y restant. Ces chemins disjoints donnent $q_2=(p_1+p_2)/2$. Enfin, le niveau 3 peut accueillir la moitié du niveau 2 et tous les élèves du niveau 3, donc $q_3=p_2/2+p_3$. En regroupant ces formules on reconnaît $Au=v$. La colonne $i$ de $A$ décrit le devenir du niveau $i$ du lundi.

![Les segments indiquent les transitions possibles du lundi au mardi et leur probabilité conditionnelle.](figures/transitions-niveaux.svg)

### Question 1.2

> [!INDICATION]
> Déterminer la première coordonnée du vecteur du lundi, puis imposer la somme des trois probabilités.

#### Solution

Puisque $q_1=p_1/2$, demander $q_1=1/3$ impose $p_1=2/3$. Il reste une masse $1/3$ à répartir librement entre les deux autres niveaux. Les choix sont exactement $p_2=t$ et $p_3=1/3-t$ pour $t\in[0,1/3]$. Par exemple, $(2/3,1/3,0)$ convient.

### Question 1.3

> [!INDICATION]
> Résoudre successivement les trois lignes du système $Au=v$.

#### Solution

La première équation donne directement $p_1=2q_1$. La deuxième devient $p_2=2q_2-p_1=2q_2-2q_1$. De la dernière on extrait $p_3=q_3-p_2/2=q_3-q_2+q_1$. Ce système donne une solution unique pour chaque vecteur réel $v$. En lisant les trois coefficients dans chaque ligne, on obtient
$$
A^{-1}=\begin{pmatrix}2&0&0\\-2&2&0\\1&-1&1\end{pmatrix}.
$$

### Question 1.4

> [!INDICATION]
> Distinguer l’existence d’un antécédent réel et son appartenance à l’ensemble des lois de probabilité.

#### Solution

Toute loi accessible vérifie $q_2=q_1+p_2/2\ge q_1$. La cible demandée a $q_2=1/6<1/3=q_1$, ce qui l’exclut. Avec l’inverse, on trouve l’unique candidat $(2/3,-1/3,2/3)$. Malgré sa somme égale à un, son entrée négative rend l’ensemble des solutions admissibles vide.

## Exercice 2 · Un intervalle aléatoire

L’intervalle $[X,Y]$ a pour milieu $M$, de loi de Poisson de paramètre $\lambda>0$, et pour longueur $L$, de loi exponentielle de paramètre $\mu>0$. Les variables $M$ et $L$ sont indépendantes.

### Question 2.1

> [!INDICATION]
> Traduire milieu et longueur dans deux équations linéaires.

#### Solution

L’intervalle s’étend de part et d’autre de $M$ sur une demi-longueur $L/2$. L’extrémité gauche est ainsi $X=M-L/2$ et l’extrémité droite $Y=M+L/2$. On retrouve bien $Y-X=L$.

### Question 2.2a

> [!INDICATION]
> Rappeler les moyennes des deux lois et appliquer la linéarité.

#### Solution

La moyenne d’une loi de Poisson de paramètre $\lambda$ vaut $\lambda$, celle de l’exponentielle de paramètre $\mu$ vaut $1/\mu$. La linéarité s’applique sans hypothèse d’indépendance. On soustrait ou ajoute la moitié de la seconde moyenne à la première, soit $\mathbb E(X)=\lambda-1/(2\mu)$ et $\mathbb E(Y)=\lambda+1/(2\mu)$.

### Question 2.2b

> [!INDICATION]
> Au carré, le coefficient de la longueur a le même effet pour les deux extrémités.

#### Solution

Dans la variance de $M\pm L/2$, le terme croisé est nul car $M$ et $L$ sont indépendantes et de variances finies. Le facteur $1/2$ contribue au carré. Les deux variances valent donc $\lambda+(1/2)^2/\mu^2=\lambda+1/(4\mu^2)$.

### Question 2.3

> [!INDICATION]
> Conditionner sur le milieu entier, puis utiliser la fonction de survie exponentielle.

#### Solution

Écrivons $Z=\mathbf1_{\{M>L/2\}}$. Sachant $M=j$, l’événement contraire est $L\ge2j$, de probabilité $e^{-2\mu j}$ puisque la longueur garde sa loi exponentielle. Pour $j=0$ ce résultat vaut bien un. Les probabilités totales et la série exponentielle donnent
$$
\mathbb P(Z=0)= e^{-\lambda}\sum_{j=0}^\infty\frac{(\lambda e^{-2\mu})^j}{j!}
=e^{-\lambda+\lambda e^{-2\mu}}.
$$
L’autre masse, en $1$, vaut $p=1-e^{-\lambda(1-e^{-2\mu})}$. Il s’agit d’une loi de Bernoulli de paramètre $p$ et $\mathbb E(Z)=p$.

### Question 2.4

> [!INDICATION]
> Fixer la moyenne de Y. Quand le paramètre de l’exponentielle augmente, que deviennent les deux facteurs de l’exposant ?

#### Solution

Un couple possible impose d’abord $y=\lambda+1/(2\mu)>0$. Pour garder cette valeur de $y$, on doit choisir $\mu>1/(2y)$, puis prendre $\lambda=y-1/(2\mu)$. Si $\mu$ augmente dans cet intervalle, $\lambda$ augmente strictement et $1-e^{-2\mu}$ également. Ces deux quantités restant positives, le produit $\lambda(1-e^{-2\mu})$ croît strictement. Par composition avec $t\mapsto1-e^{-t}$, la moyenne de $Z$ croît strictement. Deux paramètres $\mu$ différents ne peuvent donc donner le même $z$ à $y$ fixé. La première équation impose ensuite la même valeur de $\lambda$.

## Bilan

Une solution d’un système linéaire doit encore être une loi de probabilité. Pour identifier les paramètres de l’intervalle aléatoire, fixer une moyenne ramène le problème à la monotonie d’une seule fonction.
