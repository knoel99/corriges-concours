# B/L · Mathématiques · 17 juin 2023 · Planche 1 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · Trois projections successives

Pour $n=2k$, écrivons les coordonnées dans la base donnée sous la forme $(x,y)$ avec $x,y\in\mathbb R^k$. Les espaces du sujet sont alors $E_1=\{(x,0)\}$, $E_2=\{(0,y)\}$ et $E_3=\{(x,x)\}$.

### Question 1.1a

Chaque vecteur se décompose de manière unique en $(x,y)=(x,0)+(0,y)$, puisque chaque bloc détermine son terme. Cela prouve $\mathbb R^{2k}=E_1\oplus E_2$.

### Question 1.1b

Le vecteur $e'_i=e_i+e_{k+i}$ permet d’écrire $e_{k+i}=e'_i-e_i$. La nouvelle famille engendre donc tous les vecteurs de la base initiale. Comme elle compte $2k$ vecteurs dans un espace de dimension $2k$, c’est une base. Ses $k$ premiers vecteurs engendrent $E_1$ et ses $k$ derniers $E_3$. L’unicité des coordonnées dans cette base donne $\mathbb R^{2k}=E_1\oplus E_3$.

### Question 1.1c

Pour trouver chaque projection, on conserve la composante sur l’espace d’arrivée dans la somme directe correspondante. On a $u(x,y)=(0,y)$. Les décompositions
$$
(x,y)=(x,x)+(0,y-x)=(x-y,0)+(y,y)
$$
donnent $v(x,y)=(x,x)$ et $w(x,y)=(x-y,0)$. En notant $I=I_k$ et $0$ le bloc nul de taille $k$, les matrices dans la base initiale sont
$$
U=\begin{pmatrix}0&0\\0&I\end{pmatrix},\qquad
V=\begin{pmatrix}I&0\\I&0\end{pmatrix},\qquad
W=\begin{pmatrix}I&-I\\0&0\end{pmatrix}.
$$

![Dans le cas k égal à un, les pointillés relient P à ses trois projections selon les directions prescrites.](figures/trois-projections.svg)

### Question 1.1d

Une projection sur $F$ parallèlement à $G$ a pour image $F$ puisqu’elle fixe chaque élément de $F$, et pour noyau $G$ par unicité de la décomposition. Ainsi
$$
\operatorname{Im}u=E_2=\ker v,\qquad
\operatorname{Im}v=E_3=\ker w,\qquad
\operatorname{Im}w=E_1=\ker u.
$$

### Question 1.2

Supposons le cycle possible en dimension impaire. Notons $r_u,r_v,r_w$ les trois rangs. Le théorème du rang et les égalités imposées donnent $r_u+r_v=n$, $r_v+r_w=n$ et $r_w+r_u=n$. Les deux premières relations donnent $r_u=r_w$, la troisième impose alors $2r_u=n$. C’est impossible pour un entier impair.

## Exercice 2 · Symétrie d’une loi binomiale

On a $X_n\sim\mathcal B(n,1/2)$ avec $n\ge1$.

### Question 2.1a

Dans un ensemble de $n$ éléments, le passage au complémentaire est une bijection des parties de taille $j$ sur celles de taille $n-j$. On a donc $\binom nj=\binom n{n-j}$ pour $0\le j\le n$.

### Question 2.1b

Les valeurs $j$ et $n-j$ ont la même probabilité $2^{-n}\binom nj$, donc $\mathbb P(X_n<n/2)=\mathbb P(X_n>n/2)$. Pour $n$ impair, le seuil est entre deux entiers et $\mathbb P(X_n\le n/2)=1/2$. Pour $n$ pair, notons $p=2^{-n}\binom n{n/2}$ la masse au seuil. Chacun des deux côtés stricts a pour probabilité $(1-p)/2$, donc
$$
\mathbb P(X_n\le n/2)=\frac12+\frac{1}{2^{n+1}}\binom n{n/2}.
$$

### Question 2.2a

Puisque $i=\exp(i\pi/2)$, on a $i^j=\exp(ij\pi/2)$ pour tout $j\in\mathbb Z$. Sa partie réelle est $\cos(j\pi/2)$.

### Question 2.2b

Par linéarité de la partie réelle dans la somme pondérée, puis par le binôme de Newton,
$$
\mathbb E\bigl(\cos(\pi X_n/2)\bigr)
=\operatorname{Re}\left(2^{-n}\sum_{j=0}^n\binom nj i^j\right)
=\operatorname{Re}\left[\left(\frac{1+i}{2}\right)^n\right]
$$
et $((1+i)/2)^n=2^{-n/2}\exp(in\pi/4)$. La réponse est $2^{-n/2}\cos(n\pi/4)$.
