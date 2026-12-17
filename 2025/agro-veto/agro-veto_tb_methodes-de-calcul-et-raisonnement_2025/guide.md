# Agro-Véto TB — Méthodes de calcul et raisonnement 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Trois exercices indépendants, deux heures sans calculatrice.

En algèbre, les colonnes de la matrice de passage permettent de contrôler les produits. En analyse et en probabilités, chaque exercice conduit à une caractérisation : il faudra aussi établir le sens réciproque. Le rapport du jury signale en particulier la difficulté de justifier que toutes les solutions de l’équation différentielle conviennent.

## Algèbre — Une matrice nilpotente

### 1. Sous-espace propre associé à zéro

> [!INDICATION]
> Résoudre $AX=0$ en commençant par la deuxième ligne.

#### Solution

Pour $X=(x,y,z)^{\mathsf T}$, le système $AX=0$ impose $2x-z=0$, $x=0$ et $4x-2z=0$. On a donc $x=z=0$, tandis que $y$ est libre. L’espace propre est la droite $\{(0,y,0)^{\mathsf T}:y\in\mathbb R\}$, de base $\big((0,1,0)^{\mathsf T}\big)$.

### 2. Inverse de $P$

> [!INDICATION]
> Écrire $P(x,y,z)^{\mathsf T}=(u,v,w)^{\mathsf T}$. Quelle différence donne immédiatement $x$ ?

#### Solution

Les coordonnées de l’image vérifient $u=y+2z$, $v=x+y+2z$ et $w=2y+3z$. Par différence, $x=v-u$ et $z=2u-w$. On en tire $y=u-2z=-3u+2w$. Chaque second membre a donc un unique antécédent. La matrice est inversible et

$$P^{-1}=\begin{pmatrix}-1&1&0\\-3&0&2\\2&0&-1\end{pmatrix}.$$

### 3.a. Calcul de $T$

> [!INDICATION]
> Calculer séparément les images des trois colonnes de $P$.

#### Solution

Les colonnes de $P$ sont $p_1=(0,1,0)^{\mathsf T}$, $p_2=(1,1,2)^{\mathsf T}$, $p_3=(2,2,3)^{\mathsf T}$. Leurs images sont $0$, $p_1$ et $(1,2,2)^{\mathsf T}=p_1+p_2$. D’où

$$AP=\begin{pmatrix}0&0&1\\0&1&2\\0&0&2\end{pmatrix},\qquad T=P^{-1}AP=\begin{pmatrix}0&1&1\\0&0&1\\0&0&0\end{pmatrix}.$$

En effet, $P^{-1}$ transforme ces trois images en leurs coordonnées dans la base $(p_1,p_2,p_3)$.

### 3.b. Puissances de $T$

> [!INDICATION]
> Appliquer $T$ deux fois aux vecteurs de la base canonique.

#### Solution

Le produit donne $T^2=\begin{pmatrix}0&0&1\\0&0&0\\0&0&0\end{pmatrix}$. La seule ligne non nulle de $T^2$ sélectionne la dernière ligne de $T$, qui est nulle. Ainsi $T^3=0_3$ et, pour $n\ge3$, $T^n=T^3T^{n-3}=0_3$.

### 3.c. Puissances de $A$

> [!INDICATION]
> Revenir de la base de $T$ à celle de $A$.

#### Solution

Pour tout $n\in\mathbb N$, $A^n=PT^nP^{-1}$.

### 3.d. Conséquence pour $n\ge3$

> [!INDICATION]
> Remplacer $T^n$ par le résultat de 3.b.

#### Solution

Pour $n\ge3$, $A^n=P0_3P^{-1}=0_3$.

### 4. Valeur à l’origine

> [!INDICATION]
> Dans le polynôme matriciel, quel terme ne contient pas $t$ ?

#### Solution

En remplaçant $t$ par zéro dans $E(t)=I_3+tA+\tfrac{t^2}{2}A^2$, on obtient $E(0)=I_3$.

### 5.a. Produit de deux matrices $E$

> [!INDICATION]
> Regrouper les termes du produit par puissance de $A$.

#### Solution

Les termes de degré au moins trois en $A$ sont nuls par 3.d. Il reste

$$E(s)E(t)=I_3+(s+t)A+\left(\frac{s^2}{2}+st+\frac{t^2}{2}\right)A^2=I_3+(s+t)A+\frac{(s+t)^2}{2}A^2=E(s+t).$$

> [!METHODE]
> Le terme croisé $stA^2$ vient du produit $(sA)(tA)$.

### 5.b. Valeur de $E(t)E(-t)$

> [!INDICATION]
> Choisir deux paramètres opposés dans 5.a.

#### Solution

La loi de produit donne $E(t)E(-t)=E(t-t)=E(0)=I_3$.

### 5.c. Inverse de $E(t)$

> [!INDICATION]
> L’identité obtenue reste vraie en échangeant les deux paramètres.

#### Solution

On a aussi $E(-t)E(t)=I_3$. Ainsi $E(t)$ est inversible et $E(t)^{-1}=E(-t)=I_3-tA+\frac{t^2}{2}A^2$.

### 6. Puissances de $E(t)$

> [!INDICATION]
> Initialiser à zéro, puis utiliser $nt+t=(n+1)t$.

#### Solution

Fixons $t\in\mathbb R$. Pour $n=0$, $E(0)=I_3=E(t)^0$. Supposons $E(nt)=E(t)^n$. Alors, d’après 5.a,

$$E((n+1)t)=E(nt+t)=E(nt)E(t)=E(t)^{n+1}.$$

La récurrence établit l’identité pour tout $n\in\mathbb N$.

## Analyse, partie 1 — Une fonction logistique

### 1.a. Dérivée du dénominateur

> [!INDICATION]
> La dérivée de $-x$ fournit un facteur $-1$.

#### Solution

Pour $g(x)=ae^{-x}+1$, on trouve $g'(x)=-ae^{-x}$.

### 1.b. Dérivée de $f$ et signe

> [!INDICATION]
> Dériver $1/g$ après avoir vérifié que $g$ est non nulle.

#### Solution

Comme $a>0$, $g(x)>1$ pour tout réel $x$. Ainsi $f'(x)=-g'(x)/g(x)^2=\dfrac{ae^{-x}}{(1+ae^{-x})^2}>0$.

### 1.c. Variations

> [!INDICATION]
> Utiliser le signe strict de la dérivée sur tout son domaine.

#### Solution

La fonction $f$ est strictement croissante sur $\mathbb R$.

### 2.a. Limites de l’exponentielle

> [!INDICATION]
> Observer la limite de l’exposant avant celle de l’exponentielle.

#### Solution

Lorsque $x\to-\infty$, $-x\to+\infty$, donc $e^{-x}\to+\infty$. Lorsque $x\to+\infty$, $-x\to-\infty$, donc $e^{-x}\to0$.

### 2.b. Limites de $f$

> [!INDICATION]
> Prendre successivement la limite du dénominateur, puis celle de son inverse.

#### Solution

À gauche, $1+ae^{-x}\to+\infty$, donc $f(x)\to0$. À droite, $1+ae^{-x}\to1$, donc $f(x)\to1$.

### 2.c. Lecture graphique

> [!INDICATION]
> À quelle droite se rapproche une courbe quand son ordonnée tend vers une constante ?

#### Solution

La courbe admet l’asymptote horizontale $y=0$ en $-\infty$ et l’asymptote horizontale $y=1$ en $+\infty$.

## Analyse, partie 2 — L’équation de Verhulst

### 1.a. Dérivée de la nouvelle inconnue

> [!INDICATION]
> La condition $y>0$ permet de dériver son inverse partout.

#### Solution

Pour $z=1/y$, on a $z'=-y'/y^2$.

### 1.b. Équivalence des équations

> [!INDICATION]
> Exprimer $z^{\prime}+z-1$ avec un seul dénominateur.

#### Solution

L’identité $z'+z-1=\dfrac{-y'+y-y^2}{y^2}$ est valable pour tout $x$. Puisque $y^2>0$, elle donne l’équivalence $z'+z=1\iff y'=y(1-y)$.

### 1.c. Résolution de l’équation linéaire

> [!INDICATION]
> Soustraire une solution constante pour retrouver une équation homogène.

#### Solution

La fonction constante $z=1$ est solution particulière. L’équation homogène $h'+h=0$ a pour solutions $h(x)=ae^{-x}$ avec $a\in\mathbb R$. Toutes les solutions sont $z(x)=1+ae^{-x}$.

### 1.d. Solutions admissibles

> [!INDICATION]
> La condition $0<y<1$ impose une contrainte sur $z$. Vérifier ensuite les fonctions proposées.

#### Solution

Toute solution admissible vérifie $z=1/y>1$. Dans $z=1+ae^{-x}$, cela impose $a>0$, car $e^{-x}>0$. Réciproquement, pour chaque $a>0$, la fonction

$$y(x)=\frac1{1+ae^{-x}}$$

est définie et dérivable sur $\mathbb R$, avec $0<y(x)<1$. Son inverse $z$ résout $z'+z=1$ ; l’équivalence de 1.b garantit donc $y'=y(1-y)$. On obtient exactement la famille annoncée pour $a>0$.

### 2. Monotonie sans expression explicite

> [!INDICATION]
> Lire le signe des deux facteurs dans le membre de droite de l’équation.

#### Solution

Pour tout $x$, $y(x)>0$ et $1-y(x)>0$. Comme $y'=y(1-y)$, on a $y'(x)>0$ partout. Toute solution admissible est strictement croissante sur $\mathbb R$.

## Probabilités, partie 1 — Loi géométrique et absence de mémoire

### 1. Espérance

> [!INDICATION]
> Le support de la variable commence à 1.

#### Solution

Pour une loi géométrique de paramètre $p$ sur $\mathbb N^*$, $\mathbb E(X)=1/p$.

### 2.a. Deux premières valeurs

> [!INDICATION]
> Les événements $X=1$ et $X=2$ sont disjoints.

#### Solution

$P(X\le2)=P(X=1)+P(X=2)=p+p(1-p)=2p-p^2$.

### 2.b. Probabilité complémentaire

> [!INDICATION]
> Quel événement est complémentaire de $X\le2$ ?

#### Solution

$P(X>2)=1-(2p-p^2)=(1-p)^2$.

### 3.a. Intersection

> [!INDICATION]
> Comparer les deux seuils.

#### Solution

Puisque $k\ge1$, $X>k+n$ entraîne $X>n$. Le premier événement est inclus dans le second, leur intersection est donc $\{X>k+n\}$.

### 3.b. Probabilité conditionnelle

> [!INDICATION]
> Dans le quotient de probabilités, utiliser la formule admise pour les queues de loi.

#### Solution

Comme $P(X>n)=(1-p)^n>0$, on peut écrire

$$P(X>k+n\mid X>n)=\frac{P(X>k+n)}{P(X>n)}=\frac{(1-p)^{k+n}}{(1-p)^n}=(1-p)^k=P(X>k).$$

## Probabilités, partie 2 — Réciproque

### 1. Valeur de $u_1$

> [!INDICATION]
> Utiliser que $Y$ prend uniquement des entiers strictement positifs.

#### Solution

$u_1=P(Y>1)=1-P(Y=1)=1-q$.

### 2.a. Relation entre deux queues

> [!INDICATION]
> Appliquer la propriété sans mémoire avec $n=1$.

#### Solution

On a $\{Y>k+1\}\subset\{Y>1\}$ et $P(Y>1)=1-q>0$. L’hypothèse donne alors $P(Y>k)=P(Y>k+1\mid Y>1)=P(Y>k+1)/P(Y>1)$.

### 2.b. Expression de $u_k$

> [!INDICATION]
> Identifier le rapport constant entre deux termes successifs.

#### Solution

Après multiplication, $u_{k+1}=(1-q)u_k$. C’est une suite géométrique de premier terme $u_1=1-q$ et de raison $1-q$. Pour $k\ge1$, $u_k=u_1(1-q)^{k-1}=(1-q)^k$.

### 3. Probabilité ponctuelle

> [!INDICATION]
> De la queue de rang $k-1$, retirer celle de rang $k$.

#### Solution

Pour tout $k\ge2$, $P(Y=k)=u_{k-1}-u_k=(1-q)^{k-1}-(1-q)^k=q(1-q)^{k-1}$.

### 4. Loi de $Y$

> [!INDICATION]
> Vérifier séparément le rang 1.

#### Solution

Pour $k=1$, la formule donne $q=P(Y=1)$ par définition. La probabilité vaut donc $q(1-q)^{k-1}$ pour tout $k\in\mathbb N^*$. Ainsi $Y$ suit la loi géométrique de paramètre $q$.
