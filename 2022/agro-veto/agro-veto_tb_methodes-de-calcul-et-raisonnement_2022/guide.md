# Agro-Véto TB — Méthodes de calcul et raisonnement 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Épreuve A TB–0522. Les trois exercices portent sur des intégrales dépendant d’un entier, le commutant d’une matrice et des sommes de variables de Poisson.

En analyse, le changement de rang dans l’encadrement est décisif. En algèbre, distinguer le calcul dans la base propre et le retour à la base canonique. En probabilités, écrire une somme de longueur fixe avant d’utiliser la linéarité de l’espérance.

## Analyse. Une suite d’intégrales

### 1.a. Dérivée du logarithme

> [!INDICATION]
> Utiliser la formule de dérivation d’une composée.

#### Solution

Sur $[0,1]$, $t+1>0$. Pour $f(t)=\ln(t+1)$, $f^{\prime}(t)=1/(t+1)$.

### 1.b. Première intégrale

> [!INDICATION]
> Prendre la primitive précédente aux bornes.

#### Solution

$I_0=\int_0^1(1+t)^{-1}\,\mathrm dt=\ln 2-\ln 1=\ln 2$.

### 2.a. Changement de variable

> [!INDICATION]
> Exprimer le numérateur et les deux nouvelles bornes.

#### Solution

Pour $u=1+t$, $\mathrm du=\mathrm dt$ et $t=u-1$. Lorsque $t$ passe de 0 à 1, $u$ va de 1 à 2. Ainsi $I_1=\int_1^2(1-1/u)\,\mathrm du=1-\int_1^2\mathrm du/u$.

### 2.b. Valeur de la deuxième intégrale

> [!INDICATION]
> Utiliser la primitive de la fonction inverse.

#### Solution

$I_1=1-(\ln 2-\ln 1)=1-\ln 2$.

### 3.a. Signe de l’intégrande

> [!INDICATION]
> Vérifier séparément le signe des deux facteurs.

#### Solution

Sur $[0,1]$, $t^n\ge0$ et $1+t>0$. Le quotient $t^n/(1+t)$ est donc positif ou nul, et strictement positif dès que $t>0$. Pour $n=0$, le numérateur est la fonction constante 1.

### 3.b. Signe de la suite

> [!INDICATION]
> Vérifier l’ordre des bornes d’intégration.

#### Solution

L’intégrale sur $[0,1]$ d’une fonction continue positive ou nulle est positive ou nulle. L’intégrande est même strictement positif sur $]0,1]$, donc $I_n>0$.

### 4.a. Comparaison ponctuelle

> [!INDICATION]
> Multiplier par un facteur compris entre 0 et 1.

#### Solution

$0\le t\le1$ implique $t^{n+1}\le t^n$. La division par $1+t>0$ conserve cet ordre, donc $t^{n+1}/(1+t)\le t^n/(1+t)$.

### 4.b. Monotonie

> [!INDICATION]
> Utiliser la croissance de l’intégrale par rapport à l’intégrande.

#### Solution

En intégrant l’inégalité entre 0 et 1, on obtient $I_{n+1}\le I_n$. L’inégalité est stricte sur $]0,1[$ entre les intégrandes, donc la suite est même strictement décroissante.

### 5. Existence d’une limite

> [!INDICATION]
> La borne inférieure doit être indépendante du rang.

#### Solution

La suite est décroissante et minorée par 0. Le théorème de convergence monotone donne une limite finie $\ell\ge0$. Les termes peuvent être strictement positifs avec une limite égale à zéro.

### 6. Relation entre deux rangs

> [!INDICATION]
> Réunir les deux intégrandes et factoriser le numérateur.

#### Solution

$I_n+I_{n+1}=\int_0^1t^n(1+t)/(1+t)\,\mathrm dt=\int_0^1t^n\,\mathrm dt=1/(n+1)$.

### 7. Valeur de la limite

> [!INDICATION]
> Les deux termes de gauche ont la même limite.

#### Solution

Quand $n\to\infty$, la relation de la question 6 donne $2\ell=0$, donc $I_n\to0$.

### 8.a. Encadrement de la somme

> [!INDICATION]
> Comparer la somme aux doubles du plus petit et du plus grand de ses termes.

#### Solution

Puisque $I_{n+1}\le I_n$, on a $2I_{n+1}\le I_n+I_{n+1}\le2I_n$. Le terme central vaut $1/(n+1)$.

### 8.b. Encadrement de l’intégrale multipliée par son rang

> [!INDICATION]
> Pour la borne supérieure, réutiliser 8.a au rang précédent.

#### Solution

À droite de 8.a au rang $n$, on lit $n/(n+1)\le2nI_n$. Pour $n\ge1$, la borne gauche au rang $n-1$ donne $2I_n\le1/n$, donc $2nI_n\le1$. Pour $n=0$, l’encadrement vaut directement $0\le0\le1$.

### 8.c. Limite du produit

> [!INDICATION]
> Les deux bornes de $2nI_n$ tendent vers le même nombre.

#### Solution

Comme $n/(n+1)\to1$, le théorème des gendarmes donne $2nI_n\to1$, soit $nI_n\to1/2$.

### 8.d. Équivalent

> [!INDICATION]
> Transformer la limite en limite d’un quotient.

#### Solution

Pour $n\ge1$, le quotient de $I_n$ par $1/(2n)$ vaut $2nI_n$ et tend vers 1. Ainsi $I_n\sim1/(2n)$.

### 9.a. Intégration par parties

> [!INDICATION]
> Prendre comme primitive du facteur inverse le logarithme.

#### Solution

Pour $n\ge1$, $I_n=[t^n\ln(1+t)]_0^1-\int_0^1 nt^{n-1}\ln(1+t)\,\mathrm dt=\ln 2-nK_{n-1}$. Les deux fonctions sont continûment dérivables sur le segment.

### 9.b. Limite de la nouvelle suite

> [!INDICATION]
> Décaler la formule d’un rang.

#### Solution

$K_n=(\ln 2-I_{n+1})/(n+1)$. Le numérateur tend vers $\ln 2$ et le dénominateur tend vers l’infini, donc $K_n\to0$.

### 9.c. Équivalent de la nouvelle suite

> [!INDICATION]
> La limite du numérateur est non nulle.

#### Solution

$nK_n=\frac n{n+1}(\ln 2-I_{n+1})\to\ln 2>0$. Par conséquent $K_n\sim(\ln 2)/n$.

## Algèbre. Diagonaliser une matrice et déterminer son commutant

### 1.a. Vecteurs propres

> [!INDICATION]
> Calculer l’image d’un triplet arbitraire.

#### Solution

Pour $v=(x,y,z)$, $Av=(x+z,y,x+z)$. Les triplets $u_0=(1,0,-1)$, $u_1=(0,1,0)$ et $u_2=(1,0,1)$ ont les coordonnées imposées. Leurs images sont respectivement $0$, $u_1$ et $2u_2$. Ils sont tous non nuls.

### 1.b. Base propre

> [!INDICATION]
> Comparer le nombre de vecteurs libres et la dimension de l’espace.

#### Solution

Ces vecteurs propres sont associés à trois valeurs propres distinctes, donc ils forment une famille libre. Une famille libre de trois vecteurs en dimension 3 est une base de $\mathbb R^3$.

### 2. Orthogonalité

> [!INDICATION]
> Calculer les trois produits scalaires distincts.

#### Solution

$u_0\cdot u_1=0$, $u_1\cdot u_2=0$ et $u_0\cdot u_2=1-1=0$.

### 3. Normes

> [!INDICATION]
> Prendre la racine carrée de la somme des carrés.

#### Solution

$\|u_0\|=\sqrt2$, $\|u_1\|=1$ et $\|u_2\|=\sqrt2$.

### 4. Orthonormalisation

> [!INDICATION]
> Distinguer propriétés de base et propriétés métriques.

#### Solution

Chaque $e_i=u_i/\|u_i\|$ a pour norme 1. La multiplication par ces scalaires non nuls préserve l’orthogonalité et la propriété de former une base. Ainsi $(e_0,e_1,e_2)$ est une base orthonormale.

### 5. Matrice de passage

> [!INDICATION]
> Écrire les vecteurs de la nouvelle base dans les colonnes.

#### Solution

Posons $r=1/\sqrt2$. Dans l’ordre $e_0,e_1,e_2$, on obtient $P=\begin{pmatrix}r&0&r\\0&1&0\\-r&0&r\end{pmatrix}$. Pour un même vecteur, $X_{\rm canonique}=P X_B$.

### 6. Relation avec la transposée

> [!INDICATION]
> Identifier les coefficients du produit comme des produits scalaires.

#### Solution

Le coefficient $(i,j)$ de $P^{\mathsf T}P$ vaut $e_i\cdot e_j$ (en numérotant les colonnes de 0 à 2). Ainsi $P^{\mathsf T}P=I_3$. Comme $P$ est inversible, on a aussi $PP^{\mathsf T}=I_3$.

### 7. Inverse

> [!INDICATION]
> Transposer la matrice obtenue en 5.

#### Solution

$P^{-1}=P^{\mathsf T}=\begin{pmatrix}r&0&-r\\0&1&0\\r&0&r\end{pmatrix}$.

### 8. Forme diagonale

> [!INDICATION]
> Reprendre les images des vecteurs propres dans l’ordre des colonnes.

#### Solution

Puisque $Ae_0=0$, $Ae_1=e_1$ et $Ae_2=2e_2$, on a $AP=P\operatorname{diag}(0,1,2)$. Ainsi $D=P^{-1}AP=\operatorname{diag}(0,1,2)$.

### 9.a. Produits avec la matrice diagonale

> [!INDICATION]
> La multiplication par la gauche agit sur les lignes et par la droite sur les colonnes.

#### Solution

$DM=\begin{pmatrix}0&0&0\\d&e&f\\2g&2h&2i\end{pmatrix}$ et $MD=\begin{pmatrix}0&b&2c\\0&e&2f\\0&h&2i\end{pmatrix}$.

### 9.b. Conséquences de la commutation

> [!INDICATION]
> Comparer les six coefficients hors diagonale.

#### Solution

L’égalité impose $b=2c=d=2g=0$, $f=2f$ et $2h=h$. Ainsi $b=c=d=f=g=h=0$ et $M$ est diagonale.

### 9.c. Réciproque

> [!INDICATION]
> Deux matrices diagonales sont multipliées coefficient par coefficient.

#### Solution

Pour $M=\operatorname{diag}(a,e,i)$, les deux produits valent $\operatorname{diag}(0,e,2i)$. Oui, toute matrice diagonale commute avec $D$.

### 10.a. Transport de la commutation

> [!INDICATION]
> Conjuguer les deux produits par la même matrice.

#### Solution

Posons $U=P^{-1}MP$. Alors $DU=P^{-1}AMP$ et $UD=P^{-1}MAP$. Comme $AM=MA$, $DU=UD$ et 9.b assure que $U$ est diagonale.

### 10.b. Retour à la base canonique

> [!INDICATION]
> Isoler $M$ dans la définition de $U$.

#### Solution

$M=PUP^{-1}=PUP^{\mathsf T}$ avec $U$ diagonale.

### 10.c. Forme explicite

> [!INDICATION]
> Écrire la diagonale de $U$ sous la forme $(a,b,c)$.

#### Solution

En multipliant $P\operatorname{diag}(a,b,c)P^{\mathsf T}$ et en utilisant $r^2=1/2$, on obtient $M=\begin{pmatrix}(a+c)/2&0&(c-a)/2\\0&b&0\\(c-a)/2&0&(a+c)/2\end{pmatrix}$.

### 11. Vérification des deux produits

> [!INDICATION]
> Additionner les première et troisième lignes, puis les première et troisième colonnes.

#### Solution

Pour la matrice de 10.c, la somme des deux coefficients extrêmes sur chaque ligne extrême vaut $c$. Les deux produits sont $AM=MA=\begin{pmatrix}c&0&c\\0&b&0\\c&0&c\end{pmatrix}$.

### 12. Description exhaustive

> [!INDICATION]
> Réunir la nécessité de 10 et la suffisance de 11.

#### Solution

Les matrices cherchées sont exactement $\left\{\begin{pmatrix}x&0&z\\0&y&0\\z&0&x\end{pmatrix}\,:\,x,y,z\in\mathbb R\right\}$. En effet $x=(a+c)/2$, $z=(c-a)/2$, $y=b$ sont arbitraires car $a=x-z$ et $c=x+z$.

## Probabilités I. Somme de cinq variables de Poisson

### 1. Moment d’ordre deux

> [!INDICATION]
> Isoler le second moment dans la définition de la variance.

#### Solution

$\mathbb E(X_i^2)=\operatorname{Var}(X_i)+\mathbb E(X_i)^2=\lambda+\lambda^2$.

### 2. Espérance de la somme

> [!INDICATION]
> La linéarité de l’espérance suffit.

#### Solution

$\mathbb E(S)=\sum_{i=1}^5\mathbb E(X_i)=5\lambda$.

### 3. Produits croisés

> [!INDICATION]
> Utiliser l’indépendance des deux variables distinctes.

#### Solution

Pour $i\ne j$, $\mathbb E(X_iX_j)=\mathbb E(X_i)\mathbb E(X_j)=\lambda^2$.

### 4. Carré de la somme

> [!INDICATION]
> Compter les paires non ordonnées, puis tenir compte du facteur deux.

#### Solution

$S^2=\sum_iX_i^2+2\sum_{i<j}X_iX_j$. Les cinq termes carrés ont même espérance. Il y a $\binom52=10$ paires, chacune d’espérance $\mathbb E(X_1)^2$. Ainsi $\mathbb E(S^2)=5\mathbb E(X_1^2)+20\mathbb E(X_1)^2=5\lambda+25\lambda^2$.

### 5. Variance de la somme

> [!INDICATION]
> Soustraire le carré de l’espérance précédente.

#### Solution

$\operatorname{Var}(S)=5\lambda+25\lambda^2-(5\lambda)^2=5\lambda$. L’indépendance deux à deux suffit à ce calcul.

## Probabilités II. Loi de la somme de deux variables

### 1. Décomposition de l’événement

> [!INDICATION]
> Fixer la valeur du premier terme de la somme.

#### Solution

Comme $X_1,X_2$ sont à valeurs dans $\mathbb N$, l’événement $Y=k$ est la réunion des événements $\{X_1=j,X_2=k-j\}$ pour $0\le j\le k$. Ils sont deux à deux disjoints, donc leurs probabilités s’ajoutent.

### 2. Probabilité de chaque cas

> [!INDICATION]
> Multiplier les deux probabilités ponctuelles.

#### Solution

Pour $0\le j\le k$, l’indépendance donne $\mathbb P(X_1=j,X_2=k-j)=e^{-\lambda}\lambda^j/j!\times e^{-\lambda}\lambda^{k-j}/(k-j)!=e^{-2\lambda}\lambda^k/[j!(k-j)!]$.

### 3. Somme des probabilités

> [!INDICATION]
> Sortir les facteurs indépendants de $j$.

#### Solution

On obtient $\mathbb P(Y=k)=e^{-2\lambda}\lambda^k\sum_{j=0}^k 1/[j!(k-j)!]$.

### 4. Identité binomiale

> [!INDICATION]
> Développer une puissance de $1+1$.

#### Solution

Le binôme de Newton donne $\sum_{j=0}^k k!/[j!(k-j)!]=\sum_{j=0}^k\binom{k}{j}=(1+1)^k=2^k$, y compris pour $k=0$.

### 5. Loi reconnue

> [!INDICATION]
> Réintroduire $k!$ au dénominateur.

#### Solution

Pour tout $k\ge0$, $\mathbb P(Y=k)=e^{-2\lambda}(2\lambda)^k/k!$. Ainsi $Y$ suit la loi de Poisson de paramètre $2\lambda$.

## Probabilités III. Somme de longueur aléatoire

### 1. Loi du nombre de termes

> [!INDICATION]
> Compter les cinq valeurs possibles.

#### Solution

$\mathbb P(N=k)=1/5$ pour $k\in\{1,2,3,4,5\}$, et zéro pour toute autre valeur.

### 2. Espérance du nombre de termes

> [!INDICATION]
> Calculer la moyenne des cinq valeurs équiprobables.

#### Solution

$\mathbb E(N)=(1+2+3+4+5)/5=3$.

### 3. Probabilité d’atteindre le rang $i$

> [!INDICATION]
> Combien de valeurs de $N$ vont de $i$ à 5 inclus ?

#### Solution

$\mathbb P(N\ge i)=(6-i)/5$. Pour $i=1,2,3,4,5$, ces probabilités sont $1,4/5,3/5,2/5,1/5$.

### 4. Loi des indicatrices

> [!INDICATION]
> Identifier le paramètre à la probabilité de la valeur 1.

#### Solution

$U_i=\mathbf 1_{\{N\ge i\}}$ suit une loi de Bernoulli de paramètre $(6-i)/5$. En particulier, $U_1=1$ presque sûrement.

### 5. Espérance des indicatrices

> [!INDICATION]
> Utiliser la définition d’une variable de Bernoulli.

#### Solution

$\mathbb E(U_i)=\mathbb P(N\ge i)=(6-i)/5$.

### 6. Réécriture à longueur fixe

> [!INDICATION]
> Fixer une réalisation, par exemple $N=k$.

#### Solution

Sur $\{N=k\}$, $U_i=1$ pour $i\le k$ et $U_i=0$ ensuite. Ainsi $\sum_{i=1}^5 U_iX_i=\sum_{i=1}^{k}X_i=T$ sur chacun des cinq événements possibles.

### 7. Espérance de chaque produit

> [!INDICATION]
> Relier $U_i$ à une variable dont l’indépendance est donnée.

#### Solution

Puisque $N$ et $X_i$ sont indépendantes, $U_i$, fonction de $N$, est indépendante de $X_i$. Donc $\mathbb E(U_iX_i)=\mathbb E(U_i)\mathbb E(X_i)=\lambda(6-i)/5$.

### 8. Espérance de la somme aléatoire

> [!INDICATION]
> Appliquer la linéarité à la somme à cinq termes.

#### Solution

$\mathbb E(T)=\sum_{i=1}^5\mathbb E(U_iX_i)=\lambda(5+4+3+2+1)/5=3\lambda$. On retrouve $\mathbb E(N)\lambda$ avec les hypothèses individuelles d’indépendance effectivement données.
