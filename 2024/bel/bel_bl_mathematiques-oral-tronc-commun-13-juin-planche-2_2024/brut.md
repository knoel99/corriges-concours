# BEL BL — Mathématiques (oral, tronc commun) — 13 juin, planche 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/034c202a81d970f71e12972462cf488f07a13bc2#diff-d48cec61308cd17d27592db76e7fa32953ce0cfc43d6b075f7f1f7c664ad0a40) |

## Présentation du sujet

Après 90 minutes de préparation, les candidats présentent les deux exercices dans l’ordre de leur choix. L’interrogation dure environ 30 minutes, dont 10 à 15 minutes recommandées pour l’exposé initial.

L’exercice 1 (Q1 à Q4) porte sur la loi exponentielle, ses quantiles, une inégalité de probabilité et la loi d’une variable transformée. L’exercice 2 étudie la pente d’une droite de régression, d’abord sous des contraintes sur les coordonnées (Q1a et Q1b), puis pour des points régulièrement espacés sur le cercle unité (Q2a à Q2c).

## Exercice 1 — Loi exponentielle

Soit $X$ de loi exponentielle de paramètre $\lambda>0$. Sa fonction de répartition $F_X$ est nulle sur $]-\infty,0[$ et vérifie, pour $t\ge 0$,

$$F_X(t)=1-e^{-\lambda t}.$$

### Q1
#### Solution

Pour $t\ge 0$, la probabilité $\mathbb P(X>t)$ vaut $e^{-\lambda t}$. L’événement $\{5<X\le 7\}$ est inclus dans $\{X>1\}$, de probabilité strictement positive. Par définition, la probabilité conditionnelle demandée vaut donc

$$\frac{e^{-5\lambda}-e^{-7\lambda}}{e^{-\lambda}}=e^{-4\lambda}-e^{-6\lambda}.$$

Le membre de droite est la différence des probabilités de dépasser les seuils 4 et 6. Ainsi

$$\boxed{\mathbb P(5<X\le 7\mid X>1)=\mathbb P(4<X\le 6)}.$$

### Q2
#### Solution

La fonction $F_X$ est nulle sur $]-\infty,0]$. Sur $[0,+\infty[$, elle est continue et strictement croissante de 0 vers 1, donc elle prend la valeur $1/3$ en un unique point. L’équation $1-e^{-\lambda x}=1/3$ donne $e^{-\lambda x}=2/3$, d’où

$$\boxed{x=\frac{1}{\lambda}\ln\!\left(\frac{3}{2}\right)}.$$

C’est le **quantile d’ordre $1/3$**, ou **premier tercile**, de la loi de $X$.

### Q3
#### Solution

L’espérance de $X$ vaut $1/\lambda$ et sa variance vaut $1/\lambda^2$. Elles valent donc toutes deux 1 pour $\lambda=1$.

Soit $x>0$. L’événement $\{X\ge 1+x\}$ est inclus dans $\{|X-1|\ge x\}$. L’inégalité de Bienaymé-Tchebychev donne

$$\mathbb P(|X-1|\ge x)\le \frac{\operatorname{Var}(X)}{x^2}.$$

Par inclusion, on obtient sur tout $]0,+\infty[$

$$\boxed{\mathbb P(X\ge 1+x)\le x^{-2}}.$$

### Q4
#### Solution

On revient à un paramètre $\lambda>0$ quelconque. Posons $Y=X^2+X^4$. Comme $Y$ est positive ou nulle, pour $t<0$ on a

$$\boxed{F_Y(t)=0}.$$

Pour $t\ge 0$, on utilise l’identité

$$1+4Y=(1+2X^2)^2.$$

Comme $1+2X^2$ est positif, la condition $Y\le t$ équivaut à

$$X^2\le \frac{\sqrt{1+4t}-1}{2}.$$

Le second membre est positif ou nul. Comme $X$ est presque sûrement positive ou nulle, on peut prendre la racine carrée des deux membres et écrire

$$F_Y(t)=F_X\!\left(\sqrt{\frac{\sqrt{1+4t}-1}{2}}\right).$$

Ainsi, pour $t\ge 0$,

$$\boxed{F_Y(t)=1-\exp\!\left(-\lambda\sqrt{\frac{\sqrt{1+4t}-1}{2}}\right)}.$$

## Exercice 2 — Pente de la droite de régression

Les sommes sans bornes portent sur les indices de 1 à $n$, avec $n\ge 2$. La pente étudiée est

$$a=\frac{n\sum_k x_k y_k-\left(\sum_k x_k\right)\left(\sum_k y_k\right)}{n\sum_k x_k^2-\left(\sum_k x_k\right)^2}.$$

On note $D$ son dénominateur, supposé non nul.

### Q1a
#### Solution

Puisque $\sum_k x_k=0$, le dénominateur se réduit à $n\sum_k x_k^2$. La somme des carrés est donc strictement positive et

$$a=\frac{\sum_k x_k y_k}{\sum_k x_k^2}.$$

Pour $x_k\ge 0$, l’ordonnée est comprise entre $x_k$ et $2x_k$. La multiplication par $x_k$ conserve le sens des inégalités.

Pour $x_k<0$, l’ordonnée est comprise entre $2x_k$ et $x_k$. La multiplication par $x_k$ renverse alors les inégalités. Dans les deux cas,

$$x_k y_k\in[x_k^2,2x_k^2].$$

En sommant puis en divisant par $\sum_k x_k^2$, il vient

$$\boxed{a\in[1,2]}.$$

### Q1b
#### Solution

**Non.** Prenons $n-1$ fois le point $(1,2)$ et une fois le point $(2,2)$. L’ordonnée vaut le double de l’abscisse pour le premier point et lui est égale pour le second. Les contraintes sont donc satisfaites.

La somme des abscisses vaut $n+1$ et celle de leurs carrés vaut $n+3$. Le dénominateur $n(n+3)-(n+1)^2$ vaut donc $n-1$, strictement positif. Toutes les ordonnées valant 2, le numérateur $2n(n+1)-2n(n+1)$ est nul. Ainsi

$$\boxed{a=0}.$$

Cette pente est hors de l’intervalle $[1,2]$.

### Q2a
#### Solution

Posons $S=z+z^2+\cdots+z^n$ pour $z\in\mathbb C$. Dans la différence $zS-S$, les termes de degré 2 à $n$ s’annulent. Il reste

$$(z-1)S=z^{n+1}-z.$$

Pour $z\ne 1$, la division par $z-1$ donne

$$\boxed{\sum_{k=1}^{n}z^k=\frac{z^{n+1}-z}{z-1}}.$$

### Q2b
#### Solution

Posons $\theta_k=2k\pi/n$ et $\omega=e^{2i\pi/n}$. Par définition, $x_k=\cos\theta_k$ et $y_k=\sin\theta_k$. La formule d’Euler donne

$$x_k+i y_k=\omega^k.$$

Comme $n\ge 2$, on a $\omega\ne 1$. De plus, $\omega^n=1$, donc le numérateur de la formule de Q2a s’annule en $\omega$. On en déduit

$$\sum_k\omega^k=0.$$

En prenant la partie réelle, on trouve

$$\boxed{\sum_k x_k=0}.$$

### Q2c
#### Solution

D’après Q2b, le dénominateur est $n\sum_k x_k^2$, strictement positif puisque $x_n=1$. Le numérateur se réduit à $n\sum_k x_k y_k$.

Le terme d’indice $n$ est nul car $y_n=0$.

Pour les indices de 1 à $n-1$, considérons les angles d’indices $k$ et $n-k$. Leur somme vaut $2\pi$. Ainsi $x_{n-k}=x_k$ et $y_{n-k}=-y_k$. Les produits correspondants s’annulent deux à deux.

Si $n$ est pair, le terme d’indice $n/2$ est lui-même nul car $\sin\pi=0$. La somme des produits est donc nulle pour tout $n\ge 2$, d’où

$$\boxed{a=0}.$$

## Bilan

Le conditionnement de Q1 illustre l’absence de mémoire de la loi exponentielle. En Q3, la moyenne et la variance suffisent pour majorer la probabilité demandée.

Lorsque les abscisses sont centrées, les contraintes sur chaque point imposent une pente comprise entre 1 et 2. Sans ce centrage, une droite horizontale peut satisfaire les mêmes contraintes. Dans la configuration du cercle unité, la symétrie par rapport à l’axe des abscisses explique la pente nulle.
