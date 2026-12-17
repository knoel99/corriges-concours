# Agro-Véto TB — Méthodes de calcul et raisonnement 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Les trois exercices et toutes leurs sous-questions sont traités, avec les racines matricielles réelles, les deux études d’extrema et les lois avec ou sans remise.

## Algèbre. Diagonalisation

### 1.a. Rang

> [!INDICATION]
> Comparer les colonnes et exhiber une paire indépendante.

#### Solution

La première colonne est le double de la deuxième. Les deuxième et troisième sont indépendantes car seule la troisième a une dernière composante non nulle. Le rang de $f$ vaut 2.

### 1.b. Dimension du noyau

> [!INDICATION]
> Appliquer le théorème du rang sur $\mathbb R^3$.

#### Solution

$\dim\ker f=3-2=1$.

### 1.c. Valeur propre nulle

> [!INDICATION]
> Exploiter la relation déjà trouvée entre les colonnes.

#### Solution

$A(-1,2,0)^{\mathsf T}=0$. Ce vecteur est non nul, donc 0 est valeur propre. Il forme à lui seul une base de son sous-espace propre de dimension 1.

### 2.a. Équation pour 8

> [!INDICATION]
> Retirer $8x,8y,8z$ des trois composantes de l’image.

#### Solution

Les équations utiles sont $-10x-y+z=0$ et $2x-7y+7z=0$. La première donne $z=10x+y$, puis la seconde $72x=0$. Les solutions sont donc $(0,t,t)$ pour $t\in\mathbb R$.

### 2.b. Espace propre pour 8

> [!INDICATION]
> Choisir un vecteur directeur entier de la droite obtenue.

#### Solution

$(0,1,1)$ est non nul et a pour image $8(0,1,1)$. Ainsi 8 est valeur propre et la famille formée de ce seul vecteur est une base de $E_8$.

### 3.a. Image du vecteur

> [!INDICATION]
> Effectuer le produit colonne.

#### Solution

$f(1,-1,0)=(-1,1,0)=-(1,-1,0)$.

### 3.b. Troisième espace propre

> [!INDICATION]
> Isoler les contraintes de $A+I$ ou utiliser l’indépendance des trois espaces propres.

#### Solution

$-1$ est valeur propre. Résoudre $(A+I)X=0$ donne $z=0$ puis $x+y=0$. Une base est $(1,-1,0)$.

### 4. Diagonalisabilité

> [!INDICATION]
> Compter les valeurs propres distinctes dans un espace de dimension trois.

#### Solution

Les trois vecteurs associés à $-1,8,0$ sont indépendants. Ils forment une base de $\mathbb R^3$ et $f$ est diagonalisable.

### 5. Inverse de $P$

> [!INDICATION]
> Remarquer que ses colonnes forment une base propre puis résoudre $Pu=X$.

#### Solution

Si $X=(x,y,z)$, ses coordonnées sont $(-2x-y+z,z,x+y-z)$ dans la base des colonnes de $P$. Ainsi $P^{-1}=\begin{pmatrix}-2&-1&1\\0&0&1\\1&1&-1\end{pmatrix}$.

### 6. Diagonale

> [!INDICATION]
> Respecter l’ordre des colonnes propres de $P$.

#### Solution

Les valeurs propres correspondantes sont $-1,8,0$. On a $AP=PD$ et donc $P^{-1}AP=D=\operatorname{diag}(-1,8,0)$.

## Algèbre. Racines matricielles

### 7.a. Première équation

> [!INDICATION]
> La fonction cube est bijective sur les réels.

#### Solution

L’unique solution de $x^3=8$ est $x=2$.

### 7.b. Seconde équation

> [!INDICATION]
> Garder le signe de la racine cubique réelle.

#### Solution

$x^3=-1$ a pour unique solution réelle $x=-1$.

### 8. Commutation

> [!INDICATION]
> Remplacer $D$ par la puissance de $N$.

#### Solution

Si $N^3=D$, $DN=N^3N=N^4=NN^3=ND$.

### 9. Forme de $N$

> [!INDICATION]
> Comparer l’entrée $ij$ des deux produits par la diagonale.

#### Solution

En notant $d_i$ les trois entrées de $D$, on a $(d_i-d_j)n_{ij}=0$. Pour $i
e j$, ces valeurs sont distinctes, donc $n_{ij}=0$. La matrice $N$ est diagonale.

### 10. Racine cubique de $D$

> [!INDICATION]
> Prendre la racine réelle de chaque terme diagonal.

#### Solution

L’unique candidate est $N=\operatorname{diag}(-1,2,0)$ et son cube est effectivement $D$.

### 11. Changement de base

> [!INDICATION]
> Simplifier les produits intermédiaires $PP^{-1}$.

#### Solution

$(P^{-1}MP)^3=P^{-1}M^3P$. Comme $P^{-1}AP=D$, l’égalité à $D$ équivaut exactement à $M^3=A$.

### 12. Racine cubique de $A$

> [!INDICATION]
> Revenir en base canonique depuis la solution unique.

#### Solution

$M=PNP^{-1}=\begin{pmatrix}-2&-1&1\\2&1&1\\0&0&2\end{pmatrix}$. La conjugaison justifie à la fois l’existence et l’unicité.

### 13. Racine carrée réelle

> [!INDICATION]
> Une racine carrée éventuelle commute elle aussi avec la matrice dont elle est racine.

#### Solution

Si $M^2=A$, alors $B=P^{-1}MP$ vérifie $B^2=D$ et commute avec $D$. Par l’argument de 9, $B$ est diagonale réelle. Son premier coefficient devrait avoir pour carré −1, ce qui est impossible.

## Analyse. Polynôme et inverse

### 1. Discriminant

> [!INDICATION]
> Identifier les trois coefficients en gardant le paramètre $a$ constant.

#### Solution

Pour $P(x)=x^2-2x+a^2+2$, $\Delta=4-4(a^2+2)=-4(a^2+1)<0$.

### 2. Signe du trinôme

> [!INDICATION]
> Utiliser le coefficient dominant ou compléter le carré.

#### Solution

$P(x)=(x-1)^2+a^2+1>0$ pour tout réel $x$.

### 3. Variations de $P$

> [!INDICATION]
> Chercher le point où $P'(x)=2(x-1)$ change de signe.

#### Solution

$P$ décroît jusqu’à 1 puis croît. Le tableau se lit $+\infty\searrow a^2+1
earrow+\infty$, le minimum étant atteint en $x=1$.

### 4. Domaine de $f$

> [!INDICATION]
> Contrôler le dénominateur de l’inverse.

#### Solution

$f=1/P$ est définie sur $\mathbb R$ car $P$ ne s’annule jamais.

### 5. Signe de $f$

> [!INDICATION]
> L’inversion préserve la positivité stricte.

#### Solution

$f(x)>0$ pour tout $x\in\mathbb R$.

### 6. Variations et limites

> [!INDICATION]
> La fonction inverse est décroissante sur les positifs.

#### Solution

$f$ croît sur $]-\infty,1]$, puis décroît sur $[1,+\infty[$. Elle tend vers zéro aux deux infinis car $P$ y tend vers $+\infty$.

### 7. Majorant

> [!INDICATION]
> Inverser le minorant strictement positif de $P$.

#### Solution

Puisque $P(x)\ge a^2+1>0$, $f(x)\le 1/(a^2+1)$.

### 8. Tableau de $f$

> [!INDICATION]
> Relever la valeur au point de changement de variation.

#### Solution

Pour les abscisses $-\infty,1,+\infty$, les valeurs se lisent $0
earrow 1/(a^2+1)\searrow0$. Le maximum vaut $1/(a^2+1)$.

## Analyse. Deux variables

### 9. Encadrement

> [!INDICATION]
> Écrire le dénominateur comme 1 plus deux carrés.

#### Solution

$u(x,y)=1/[1+(x-1)^2+y^2]$. On obtient $0<u(x,y)\le1$.

### 10. Dérivée partielle en $x$

> [!INDICATION]
> Traiter $y$ comme une constante dans la dérivée de l’inverse.

#### Solution

$\partial_x u=-(2x-2)/[1+(x-1)^2+y^2]^2=2(1-x)u^2$.

### 11. Dérivée partielle en $y$

> [!INDICATION]
> Traiter cette fois $x$ comme un paramètre.

#### Solution

$\partial_yu=-2y/[1+(x-1)^2+y^2]^2=-2yu^2$.

### 12.a. Condition nécessaire

> [!INDICATION]
> Le point considéré est intérieur au domaine de dérivabilité.

#### Solution

En un extremum local, les deux dérivées partielles s’annulent.

### 12.b. Maximum global

> [!INDICATION]
> Distinguer recherche des points critiques et vérification de leur nature.

#### Solution

Comme $u>0$, le gradient ne s’annule qu’en $(1,0)$. Or $u(1,0)=1$ et 1 est un majorant global. Le couple $(1,0)$ est donc l’unique solution.

### 13. Minimum global

> [!INDICATION]
> Comparer la positivité stricte avec les valeurs prises au loin.

#### Solution

$u(x,0)\to0$ quand $x\to+\infty$. L’infimum est 0, mais $u$ ne prend jamais cette valeur. Il n’existe aucun couple minimisant $u$ sur $\mathbb R^2$.

## Probabilités. Deux tirages avec remise

### 1. Lois marginales

> [!INDICATION]
> Compter les numéros possibles à chaque tirage.

#### Solution

Les variables $X_1,X_2$ suivent toutes deux la loi uniforme sur $\{1,\ldots,n\}$. Chacun des numéros a probabilité $1/n$.

### 2. Indépendance

> [!INDICATION]
> Comparer l’urne avant le premier et avant le deuxième tirage.

#### Solution

La remise restaure sa composition. Pour tous $i,j$, $\mathbb P(X_2=j\mid X_1=i)=1/n=\mathbb P(X_2=j)$.

### 3.a. Événements simples

> [!INDICATION]
> Compter les jetons dont le numéro ne dépasse pas $i$.

#### Solution

$A_i$ signifie que le premier numéro est inférieur ou égal à $i$ et $B_i$ a le même sens pour le second. Chacun a probabilité $i/n$.

### 3.b. Intersection

> [!INDICATION]
> Les deux numéros doivent satisfaire simultanément la condition.

#### Solution

$A_i\cap B_i$ signifie que les deux tirages ont donné un numéro au plus égal à $i$. L’indépendance donne une probabilité $(i/n)^2$.

### 3.c. Répartition du maximum

> [!INDICATION]
> Relier la borne sur le maximum à deux bornes sur les tirages.

#### Solution

Par définition $F_M(t)=\mathbb P(M\le t)$. Pour $i=1,\ldots,n$, $F_M(i)=\mathbb P(A_i\cap B_i)=i^2/n^2$.

### 3.d. Masse de probabilité

> [!INDICATION]
> Prendre l’accroissement de la fonction de répartition entre deux entiers consécutifs.

#### Solution

$\mathbb P(M=i)=[i^2-(i-1)^2]/n^2=(2i-1)/n^2$, avec $F_M(0)=0$.

### 4. Espérance

> [!INDICATION]
> Développer $i(2i-1)$ et utiliser les sommes des entiers et des carrés.

#### Solution

$\mathbb EM=(2\sum_{i=1}^n i^2-\sum_{i=1}^n i)/n^2=(n+1)(4n-1)/(6n)$.

### 5. Équivalent

> [!INDICATION]
> Diviser la formule précédente par $n$ avant de passer à la limite.

#### Solution

$\mathbb EM/n\to2/3$, donc $u_n\sim(2/3)n$ et $A=2/3$.

### 6.a. Différence de puissances

> [!INDICATION]
> Appliquer le binôme de Newton à l’exposant 4.

#### Solution

$(x+1)^4-x^4=4x^3+6x^2+4x+1$.

### 6.b. Somme développée

> [!INDICATION]
> Attention au nombre de termes constants dans la somme partant de 0.

#### Solution

En sommant pour $0\le k\le n$, le résultat vaut $4S_n+6n(n+1)(2n+1)/6+4n(n+1)/2+(n+1)$.

### 6.c. Télescopage

> [!INDICATION]
> Repérer les termes opposés de deux indices successifs.

#### Solution

$\sum_{k=0}^n[(k+1)^4-k^4]=(n+1)^4-0^4=(n+1)^4$.

### 6.d. Somme des cubes

> [!INDICATION]
> Égaler les deux expressions et isoler $4S_n$.

#### Solution

La soustraction des termes de degré au plus trois dans la formule de 6.b donne $4S_n=n^2(n+1)^2$. Ainsi $S_n=n^2(n+1)^2/4$.

### 7. Deuxième moment

> [!INDICATION]
> Minorer le terme que l’on soustrait par zéro dans la formule exacte.

#### Solution

$\mathbb E(M^2)=[2\sum i^3-\sum i^2]/n^2\le2S_n/n^2=(n+1)^2/2$.

### 8. Variance

> [!INDICATION]
> Utiliser la formule de König–Huygens.

#### Solution

$\operatorname{Var}(M)=\mathbb E(M^2)-(\mathbb EM)^2\le\mathbb E(M^2)\le(n+1)^2/2$.

## Probabilités. Deux tirages sans remise

### 9. Probabilité du second numéro 1

> [!INDICATION]
> Le premier jeton est exclu des trois jetons restants.

#### Solution

$\mathbb P(Y_2=1\mid Y_1=j)=0$ si $j=1$ et $1/3$ si $j\in\{2,3,4\}$.

### 10. Probabilité totale

> [!INDICATION]
> Pondérer les quatre possibilités du premier tirage.

#### Solution

$\mathbb P(Y_2=1)=(1/4)(0+1/3+1/3+1/3)=1/4$.

### 11. Formule générale

> [!INDICATION]
> Remplacer le numéro 1 par un numéro arbitraire $i$.

#### Solution

$\mathbb P(Y_2=i\mid Y_1=j)$ vaut 0 si $i=j$ et $1/3$ si $i
e j$.

### 12. Loi et moments de $Y_2$

> [!INDICATION]
> Appliquer la même somme pour chaque $i$.

#### Solution

La loi est uniforme sur $\{1,2,3,4\}$. On obtient $\mathbb EY_2=5/2$ et $\operatorname{Var}(Y_2)=30/4-(5/2)^2=5/4$.

### 13. Loi conjointe

> [!INDICATION]
> Multiplier une marginale par la probabilité conditionnelle.

#### Solution

La table $4\times4$ a des zéros sur la diagonale et $1/12$ à chacune des douze autres cases, car $1/4\times1/3=1/12$.

### 14. Covariance

> [!INDICATION]
> Sommer les produits des deux numéros sur les couples distincts.

#### Solution

$\mathbb E(Y_1Y_2)=[(1+2+3+4)^2-(1^2+2^2+3^2+4^2)]/12=35/6$. La covariance vaut $35/6-25/4=-5/12$. Le signe négatif correspond à l’effet de la non-remise.
