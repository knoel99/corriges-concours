# Agro-Véto TB — Méthodes de calcul et raisonnement 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Les trois exercices sont traités intégralement, avec leurs sous-questions, le tableau de variations et les probabilités conditionnelles.

## Algèbre. Diagonalisation et normes

### 1. Produit

> [!INDICATION]
> Le carré de la racine positive de 2 vaut 2.

#### Solution

$(1/\sqrt2)(1/\sqrt2)=1/2$.

### 2. Diagonalisabilité

> [!INDICATION]
> Observer la symétrie par rapport à la diagonale.

#### Solution

$M$ est symétrique réelle. Le théorème spectral assure qu’elle est diagonalisable dans une base orthonormale réelle.

### 3.a. Équation

> [!INDICATION]
> Utiliser la différence de deux carrés.

#### Solution

$(2-\lambda)^2-1=(1-\lambda)(3-\lambda)$, donc $\lambda=1$ ou $\lambda=3$.

### 3.b. Valeurs propres

> [!INDICATION]
> Former le déterminant de la matrice décalée.

#### Solution

$\det(M-\lambda I_2)=(2-\lambda)^2-1$. Ses racines, 1 et 3, sont exactement les valeurs propres.

### 4.a. Images des vecteurs

> [!INDICATION]
> Multiplier leurs colonnes de coordonnées par $M$.

#### Solution

$f(e_1)=(3,3)/\sqrt2=3e_1$ et $f(e_2)=(1,-1)/\sqrt2=e_2$. Ce sont des vecteurs propres.

### 4.b. Base orthonormale

> [!INDICATION]
> Calculer les deux carrés des normes et leur produit scalaire.

#### Solution

$e_1\cdot e_2=(1-1)/2=0$, et chaque norme vaut $\sqrt{(1+1)/2}=1$. Deux vecteurs unitaires orthogonaux sont indépendants et forment donc une base de $\mathbb R^2$.

### 4.c. Matrice dans la nouvelle base

> [!INDICATION]
> Les colonnes donnent les coordonnées des images dans cette base.

#### Solution

Les colonnes sont $(3,0)^{\mathsf T}$ et $(0,1)^{\mathsf T}$. La matrice vaut $\operatorname{diag}(3,1)$.

### 5. Coordonnées

> [!INDICATION]
> Dans une base orthonormale, les composantes sont les produits scalaires.

#### Solution

$a=u\cdot e_1=(x+y)/\sqrt2$ et $b=u\cdot e_2=(x-y)/\sqrt2$. Ainsi $u=ae_1+be_2$.

### 6.a. Norme du vecteur

> [!INDICATION]
> Développer le carré de la norme dans la base propre.

#### Solution

Par orthonormalité, $\|u\|^2=a^2\|e_1\|^2+2ab(e_1\cdot e_2)+b^2\|e_2\|^2=a^2+b^2$.

### 6.b. Norme de l’image

> [!INDICATION]
> Utiliser la linéarité de $f$ avant d’appliquer la formule précédente.

#### Solution

$f(u)=3ae_1+be_2$, d’où $\|f(u)\|^2=9a^2+b^2$.

### 6.c. Encadrement

> [!INDICATION]
> Calculer les différences de part et d’autre.

#### Solution

$\|f(u)\|^2-\|u\|^2=8a^2\ge0$ et $9\|u\|^2-\|f(u)\|^2=8b^2\ge0$. Les deux inégalités en résultent.

### 7. Forme cartésienne

> [!INDICATION]
> Lire les coordonnées de $Mu$ dans la base canonique.

#### Solution

$f(x,y)=(2x+y,x+2y)$. L’encadrement devient $x^2+y^2\le(2x+y)^2+(x+2y)^2\le9(x^2+y^2)$.

### 8.a. Positivité de $G$

> [!INDICATION]
> Identifier la différence entre les deux normes.

#### Solution

$G(x,y)=\|f(u)\|^2-\|u\|^2=8a^2\ge0$.

### 8.b. Minimum

> [!INDICATION]
> Réexprimer le carré en fonction des coordonnées initiales.

#### Solution

$G(x,y)=4(x+y)^2$. Son minimum est 0, atteint exactement sur la droite $x+y=0$.

## Analyse. Étude d’un produit polynôme-exponentielle

### 1. Polynôme

> [!INDICATION]
> Dériver terme à terme et simplifier la somme.

#### Solution

$P'(x)=3x^2-6x+5$. En ajoutant $P(x)$, on obtient $P'(x)+P(x)=x^3-x$.

### 2. Dérivée de $f$

> [!INDICATION]
> Appliquer la règle du produit avec l’exponentielle.

#### Solution

$f'(x)=(P'(x)+P(x))e^x=(x^3-x)e^x$.

### 3. Factorisation

> [!INDICATION]
> Extraire $x$ puis factoriser une différence de carrés.

#### Solution

$x^3-x=x(x-1)(x+1)$.

### 4. Tableau de variations

> [!INDICATION]
> Le signe de la dérivée est celui du seul produit polynomial.

#### Solution

En parcourant $\mathbb R$ de gauche à droite, le signe de $f'$ est successivement $-,+,-,+$ aux intervalles délimités par $-1,0,1$. Le tableau se lit $0\searrow-14/e
earrow-5\searrow-2e
earrow+\infty$. La limite à gauche vaut zéro par croissance comparée, et à droite $P(x)e^x\to+\infty$.

### 5. Signe sur le segment

> [!INDICATION]
> Repérer le maximum intérieur dans le tableau.

#### Solution

Sur $[-1,0]$ puis $[0,1]$, la fonction croît puis décroît. Son maximum sur $[-1,1]$ est donc $f(0)=-5<0$.

### 6. Bijection

> [!INDICATION]
> Vérifier les hypothèses du théorème et les images aux extrémités.

#### Solution

Sur $[1,+\infty[$, $f$ est continue et strictement croissante, avec $f(1)=-2e$ et limite $+\infty$. Elle réalise une bijection de cet intervalle sur $[-2e,+\infty[$.

### 7. Signe sur la demi-droite gauche

> [!INDICATION]
> Distinguer une limite nulle de la valeur en un point.

#### Solution

$f$ décroît strictement sur $]-\infty,-1]$ depuis la limite zéro, donc y reste strictement négative. Son image est $[-14/e,0[$.

### 8. Nombre de zéros

> [!INDICATION]
> Rassembler les trois domaines précédents.

#### Solution

Aucun zéro n’existe sur $]-\infty,1]$. Sur $[1,+\infty[$, la bijection prend la valeur 0 une fois exactement. Il existe une unique solution réelle.

### 9. Localisation

> [!INDICATION]
> La multiplication par $e^x$ préserve les zéros.

#### Solution

L’équation est $P(x)=0$, équivalente à $f(x)=0$. Comme $P(1)=-2$ et $P(2)=1$, la continuité situe l’unique solution strictement entre 1 et 2.

## Probabilités A. Marches courtes

### A1. Position maximale

> [!INDICATION]
> Choisir le sens de tous les incréments.

#### Solution

Chaque saut vaut au plus $+1$ et le départ est 0. La case maximale est $n$, atteinte si tous les sauts vont à droite.

### A2.a. Cases 0, 1 et 2

> [!INDICATION]
> Lister les quatre trajets équiprobables de longueur deux.

#### Solution

Finir en 0 nécessite un saut dans chaque sens, dans l’un des deux ordres, de probabilité $1/2$. Finir en 1 est impossible par parité. Finir en 2 exige deux sauts à droite, de probabilité $1/4$.

### A2.b. Cases négatives

> [!INDICATION]
> Inverser toutes les directions dans les deux derniers cas.

#### Solution

$\mathbb P(D=-1)=0$ par parité, et $\mathbb P(D=-2)=1/4$ pour deux sauts à gauche.

### A2.c. Moments

> [!INDICATION]
> Utiliser la loi discrète et le deuxième moment.

#### Solution

$\mathbb ED=(-2)/4+2/4=0$. La variance vaut $\mathbb E(D^2)-(\mathbb ED)^2=4/4+4/4=2$.

### A3. Trois sauts

> [!INDICATION]
> Compter les trajets selon le nombre de pas à droite.

#### Solution

Les positions $-3,-1,1,3$ ont respectivement pour probabilités $1/8,3/8,3/8,1/8$. Parmi huit trajets équiprobables, leurs effectifs sont les coefficients binomiaux $1,3,3,1$.

## Probabilités B. Sauts indépendants

### B1. Loi du nombre de sauts à droite

> [!INDICATION]
> Reconnaître des épreuves de Bernoulli identiques et indépendantes.

#### Solution

Puisque la probabilité d’aller à droite vaut $1/2$ à chacun des $n$ sauts, $X\sim\mathcal B(n,1/2)$.

### B2. Sauts à gauche

> [!INDICATION]
> Chaque saut relève d’une seule des deux directions.

#### Solution

Il y a $n$ sauts au total, donc $Y=n-X$.

### B3. Position finale

> [!INDICATION]
> Additionner les déplacements avec leurs signes.

#### Solution

Partant de zéro, la puce gagne $X$ cases et en perd $Y$. Sa position est $D=X-Y=2X-n$.

### B4. Moments pour $n$ sauts

> [!INDICATION]
> Appliquer les règles affines de l’espérance et de la variance.

#### Solution

$\mathbb ED=2(n/2)-n=0$, reflet de la symétrie sans direction privilégiée. $\operatorname{Var}(D)=4\operatorname{Var}(X)=4(n/4)=n$.

## Probabilités C. Sauts dépendants

### C1. Premier saut

> [!INDICATION]
> Aucun mouvement antérieur ne précède le premier.

#### Solution

L’énoncé donne directement $a_1=2/3$.

### C2.a. Persistance vers la droite

> [!INDICATION]
> Conditionner sur la direction au temps $k$.

#### Solution

La probabilité de poursuivre dans la même direction est $\mathbb P(A_{k+1}\mid A_k)=2/3$.

### C2.b. Deuxième saut

> [!INDICATION]
> Séparer les deux possibilités du premier saut.

#### Solution

$\mathbb P(A_2\mid A_1)=2/3$, $\mathbb P(A_2\mid A_1^c)=1/3$. La formule des probabilités totales donne $a_2=(2/3)(2/3)+(1/3)(1/3)=5/9$.

### C2.c. Récurrence

> [!INDICATION]
> Partitionner selon $A_k$ et son complémentaire.

#### Solution

Après un saut à gauche, $\mathbb P(A_{k+1}\mid A_k^c)=1/3$. Ainsi $a_{k+1}=(2/3)a_k+(1/3)(1-a_k)=a_k/3+1/3$.

### C3.a. Centrage

> [!INDICATION]
> Vérifier que $1/2$ est le point fixe de la récurrence.

#### Solution

$b_{k+1}=a_k/3+1/3-1/2=(a_k-1/2)/3=b_k/3$.

### C3.b. Suite géométrique

> [!INDICATION]
> Ajuster l’exposant au premier indice qui vaut 1.

#### Solution

$b_1=2/3-1/2=1/6$, donc $b_k=(1/6)(1/3)^{k-1}=1/(2\cdot3^k)$.

### C3.c. Probabilités marginales

> [!INDICATION]
> Annuler le changement de variable.

#### Solution

$a_k=1/2+b_k=(1+3^{-k})/2$.

### C4.a. Support du déplacement

> [!INDICATION]
> Le signe représente le sens d’un déplacement unitaire.

#### Solution

$Z_k$ prend les deux valeurs $-1$ et $1$.

### C4.b. Loi et espérance

> [!INDICATION]
> Affecter la probabilité $a_k$ à la direction positive.

#### Solution

$\mathbb P(Z_k=1)=a_k$ et $\mathbb P(Z_k=-1)=1-a_k$. On obtient $\mathbb E Z_k=a_k-(1-a_k)=3^{-k}$.

### C5. Somme des incréments

> [!INDICATION]
> Reconstituer la position à partir de la case initiale.

#### Solution

Chaque $Z_k$ compte un déplacement signé. En partant de la case 0, la position finale est $D=\sum_{k=1}^nZ_k$.

### C6. Espérance finale

> [!INDICATION]
> La linéarité de l’espérance s’applique aussi aux sauts dépendants.

#### Solution

$\mathbb ED=\sum_{k=1}^n3^{-k}=\frac12(1-3^{-n})$. L’avantage initial vers la droite laisse un déplacement moyen inférieur à une demi-case.
