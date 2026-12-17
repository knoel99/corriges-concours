# Agro-Véto TB — Méthodes de calcul et raisonnement 2025 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Trois exercices indépendants, deux heures sans calculatrice.

## Algèbre — Une matrice nilpotente

### 1. Sous-espace propre associé à zéro

Pour $X=(x,y,z)^{\mathsf T}$, le système $AX=0$ impose $2x-z=0$, $x=0$ et $4x-2z=0$. On a donc $x=z=0$, tandis que $y$ est libre. L’espace propre est la droite $\{(0,y,0)^{\mathsf T}:y\in\mathbb R\}$, de base $\big((0,1,0)^{\mathsf T}\big)$.

### 2. Inverse de $P$

Les coordonnées de l’image vérifient $u=y+2z$, $v=x+y+2z$ et $w=2y+3z$. Par différence, $x=v-u$ et $z=2u-w$. On en tire $y=u-2z=-3u+2w$. Chaque second membre a donc un unique antécédent. La matrice est inversible et

$$P^{-1}=\begin{pmatrix}-1&1&0\\-3&0&2\\2&0&-1\end{pmatrix}.$$

### 3.a. Calcul de $T$

Les colonnes de $P$ sont $p_1=(0,1,0)^{\mathsf T}$, $p_2=(1,1,2)^{\mathsf T}$, $p_3=(2,2,3)^{\mathsf T}$. Leurs images sont $0$, $p_1$ et $(1,2,2)^{\mathsf T}=p_1+p_2$. D’où

$$AP=\begin{pmatrix}0&0&1\\0&1&2\\0&0&2\end{pmatrix},\qquad T=P^{-1}AP=\begin{pmatrix}0&1&1\\0&0&1\\0&0&0\end{pmatrix}.$$

En effet, $P^{-1}$ transforme ces trois images en leurs coordonnées dans la base $(p_1,p_2,p_3)$.

### 3.b. Puissances de $T$

Le produit donne $T^2=\begin{pmatrix}0&0&1\\0&0&0\\0&0&0\end{pmatrix}$. La seule ligne non nulle de $T^2$ sélectionne la dernière ligne de $T$, qui est nulle. Ainsi $T^3=0_3$ et, pour $n\ge3$, $T^n=T^3T^{n-3}=0_3$.

### 3.c. Puissances de $A$

Pour tout $n\in\mathbb N$, $A^n=PT^nP^{-1}$.

### 3.d. Conséquence pour $n\ge3$

Pour $n\ge3$, $A^n=P0_3P^{-1}=0_3$.

### 4. Valeur à l’origine

En remplaçant $t$ par zéro dans $E(t)=I_3+tA+\tfrac{t^2}{2}A^2$, on obtient $E(0)=I_3$.

### 5.a. Produit de deux matrices $E$

Les termes de degré au moins trois en $A$ sont nuls par 3.d. Il reste

$$E(s)E(t)=I_3+(s+t)A+\left(\frac{s^2}{2}+st+\frac{t^2}{2}\right)A^2=I_3+(s+t)A+\frac{(s+t)^2}{2}A^2=E(s+t).$$

### 5.b. Valeur de $E(t)E(-t)$

La loi de produit donne $E(t)E(-t)=E(t-t)=E(0)=I_3$.

### 5.c. Inverse de $E(t)$

On a aussi $E(-t)E(t)=I_3$. Ainsi $E(t)$ est inversible et $E(t)^{-1}=E(-t)=I_3-tA+\frac{t^2}{2}A^2$.

### 6. Puissances de $E(t)$

Fixons $t\in\mathbb R$. Pour $n=0$, $E(0)=I_3=E(t)^0$. Supposons $E(nt)=E(t)^n$. Alors, d’après 5.a,

$$E((n+1)t)=E(nt+t)=E(nt)E(t)=E(t)^{n+1}.$$

La récurrence établit l’identité pour tout $n\in\mathbb N$.

## Analyse, partie 1 — Une fonction logistique

### 1.a. Dérivée du dénominateur

Pour $g(x)=ae^{-x}+1$, on trouve $g'(x)=-ae^{-x}$.

### 1.b. Dérivée de $f$ et signe

Comme $a>0$, $g(x)>1$ pour tout réel $x$. Ainsi $f'(x)=-g'(x)/g(x)^2=\dfrac{ae^{-x}}{(1+ae^{-x})^2}>0$.

### 1.c. Variations

La fonction $f$ est strictement croissante sur $\mathbb R$.

### 2.a. Limites de l’exponentielle

Lorsque $x\to-\infty$, $-x\to+\infty$, donc $e^{-x}\to+\infty$. Lorsque $x\to+\infty$, $-x\to-\infty$, donc $e^{-x}\to0$.

### 2.b. Limites de $f$

À gauche, $1+ae^{-x}\to+\infty$, donc $f(x)\to0$. À droite, $1+ae^{-x}\to1$, donc $f(x)\to1$.

### 2.c. Lecture graphique

La courbe admet l’asymptote horizontale $y=0$ en $-\infty$ et l’asymptote horizontale $y=1$ en $+\infty$.

## Analyse, partie 2 — L’équation de Verhulst

### 1.a. Dérivée de la nouvelle inconnue

Pour $z=1/y$, on a $z'=-y'/y^2$.

### 1.b. Équivalence des équations

L’identité $z'+z-1=\dfrac{-y'+y-y^2}{y^2}$ est valable pour tout $x$. Puisque $y^2>0$, elle donne l’équivalence $z'+z=1\iff y'=y(1-y)$.

### 1.c. Résolution de l’équation linéaire

La fonction constante $z=1$ est solution particulière. L’équation homogène $h'+h=0$ a pour solutions $h(x)=ae^{-x}$ avec $a\in\mathbb R$. Toutes les solutions sont $z(x)=1+ae^{-x}$.

### 1.d. Solutions admissibles

Toute solution admissible vérifie $z=1/y>1$. Dans $z=1+ae^{-x}$, cela impose $a>0$, car $e^{-x}>0$. Réciproquement, pour chaque $a>0$, la fonction

$$y(x)=\frac1{1+ae^{-x}}$$

est définie et dérivable sur $\mathbb R$, avec $0<y(x)<1$. Son inverse $z$ résout $z'+z=1$ ; l’équivalence de 1.b garantit donc $y'=y(1-y)$. On obtient exactement la famille annoncée pour $a>0$.

### 2. Monotonie sans expression explicite

Pour tout $x$, $y(x)>0$ et $1-y(x)>0$. Comme $y'=y(1-y)$, on a $y'(x)>0$ partout. Toute solution admissible est strictement croissante sur $\mathbb R$.

## Probabilités, partie 1 — Loi géométrique et absence de mémoire

### 1. Espérance

Pour une loi géométrique de paramètre $p$ sur $\mathbb N^*$, $\mathbb E(X)=1/p$.

### 2.a. Deux premières valeurs

$P(X\le2)=P(X=1)+P(X=2)=p+p(1-p)=2p-p^2$.

### 2.b. Probabilité complémentaire

$P(X>2)=1-(2p-p^2)=(1-p)^2$.

### 3.a. Intersection

Puisque $k\ge1$, $X>k+n$ entraîne $X>n$. Le premier événement est inclus dans le second, leur intersection est donc $\{X>k+n\}$.

### 3.b. Probabilité conditionnelle

Comme $P(X>n)=(1-p)^n>0$, on peut écrire

$$P(X>k+n\mid X>n)=\frac{P(X>k+n)}{P(X>n)}=\frac{(1-p)^{k+n}}{(1-p)^n}=(1-p)^k=P(X>k).$$

## Probabilités, partie 2 — Réciproque

### 1. Valeur de $u_1$

$u_1=P(Y>1)=1-P(Y=1)=1-q$.

### 2.a. Relation entre deux queues

On a $\{Y>k+1\}\subset\{Y>1\}$ et $P(Y>1)=1-q>0$. L’hypothèse donne alors $P(Y>k)=P(Y>k+1\mid Y>1)=P(Y>k+1)/P(Y>1)$.

### 2.b. Expression de $u_k$

Après multiplication, $u_{k+1}=(1-q)u_k$. C’est une suite géométrique de premier terme $u_1=1-q$ et de raison $1-q$. Pour $k\ge1$, $u_k=u_1(1-q)^{k-1}=(1-q)^k$.

### 3. Probabilité ponctuelle

Pour tout $k\ge2$, $P(Y=k)=u_{k-1}-u_k=(1-q)^{k-1}-(1-q)^k=q(1-q)^{k-1}$.

### 4. Loi de $Y$

Pour $k=1$, la formule donne $q=P(Y=1)$ par définition. La probabilité vaut donc $q(1-q)^{k-1}$ pour tout $k\in\mathbb N^*$. Ainsi $Y$ suit la loi géométrique de paramètre $q$.
