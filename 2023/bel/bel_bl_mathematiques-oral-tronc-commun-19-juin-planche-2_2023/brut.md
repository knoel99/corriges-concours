# B/L · Mathématiques · 19 juin 2023 · Planche 2 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · La droite des moindres carrés

Pour $n\ge1$, le vecteur $y=(y_0,\dots,y_n)$ représente la ligne brisée reliant les points $(j,y_j)$. Posons $u=(1,\dots,1)$ et $w=(0,1,\dots,n)$ dans l’espace euclidien usuel $\mathbb R^{n+1}$.

### Question 1.1

Les multiples $tu$ ont pour coordonnées toutes égales à $t$. Leurs graphes sont les segments horizontaux d’équation $h(x)=t$ sur $[0,n]$. Les multiples $tw$ ont pour coordonnées $tj$ et leurs graphes sont les segments d’équation $h(x)=tx$ sur $[0,n]$. Chaque famille de vecteurs forme une droite vectorielle dans $\mathbb R^{n+1}$.

![Pour n égal à 3, les deux panneaux montrent respectivement les multiples de u et de w pour les facteurs 1, 0 et −1.](figures/familles-de-graphes.svg)

### Question 1.2

Le projeté vaut $cu$, avec $0=\langle y-cu,u\rangle=\sum_{j=0}^n y_j-(n+1)c$. Il a donc pour coordonnées la moyenne $\bar y=\frac1{n+1}\sum_{j=0}^n y_j$ répétée $n+1$ fois.

### Question 1.3

Posons $S_1=\sum_{j=0}^n j$ et $S_2=\sum_{j=0}^n j^2$. Le résidu $y-\alpha u-\beta w$ est orthogonal à $u$ et à $w$ exactement lorsque
$$
\begin{pmatrix}n+1&S_1\\S_1&S_2\end{pmatrix}
\binom{\alpha}{\beta}=
\binom{\sum_{j=0}^n y_j}{\sum_{j=0}^n j y_j}.
$$
Pour $(c,d)\ne(0,0)$, la forme quadratique de cette matrice est $\sum_{j=0}^n(c+dj)^2>0$. En effet les termes $j=0,1$ ne peuvent tous deux s’annuler. La matrice est donc inversible et le système admet une unique solution.

### Question 1.4

Pour $f(a,b)=\sum_{j=0}^n(a+bj-y_j)^2$, annuler $\partial_a f=2\sum_j(a+bj-y_j)$ et $\partial_b f=2\sum_j j(a+bj-y_j)$ redonne le système précédent. Son unique solution $(\alpha,\beta)$ est donc l’unique point critique. En posant $z=y-\alpha u-\beta w$, Pythagore donne
$$
f(a,b)=\|z\|^2+\|(a-\alpha)u+(b-\beta)w\|^2.
$$
C’est le minimum global, atteint uniquement au point critique. La droite $h(x)=\alpha+\beta x$ minimise la somme des carrés des écarts verticaux aux données.

## Exercice 2 · Estimer un paramètre de Poisson

Les variables $X_1,\ldots,X_n$ sont indépendantes et de même loi de Poisson de paramètre $\lambda>0$. On note $M_n=(X_1+\cdots+X_n)/n$.

### Question 2.1

La linéarité donne $\mathbb E(M_n)=n\lambda/n=\lambda$. Par indépendance, les variances s’ajoutent, donc $\operatorname{Var}(M_n)=n\lambda/n^2=\lambda/n$.

### Question 2.2

La formule de transfert donne
$$
\mathbb E[X_1(X_1-1)(X_1-2)]
=e^{-\lambda}\sum_{k=3}^{\infty}\frac{\lambda^k}{(k-3)!}
=\lambda^3.
$$
On a décalé l’indice de trois et utilisé la série exponentielle.

### Question 2.3a

Pour une demi-largeur $a\ge0$, la couverture est l’événement $|M_n-\lambda|\le a$. Sa probabilité est au moins $99/100$ si et seulement si $\mathbb P(|M_n-\lambda|>a)\le1/100$.

### Question 2.3b

Par Bienaymé–Tchebychev, $\mathbb P(|M_n-\lambda|>a)\le \lambda/(na^2)$ pour $a>0$. Il suffit de prendre $a=10\sqrt{\lambda/n}$.

### Question 2.4

Si $\lambda\le100$, alors $10\sqrt{\lambda/n}\le100/\sqrt n$. L’intervalle de demi-largeur $100/\sqrt n$ contient celui de la question 3b et possède la garantie demandée. On peut prendre $b=100$.
