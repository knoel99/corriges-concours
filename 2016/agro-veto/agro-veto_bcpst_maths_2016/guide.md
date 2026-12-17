# Agro-Véto BCPST — Maths 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Exercice — Somme des logarithmes pondérés

> [!INDICATION]
> Le terme général est décroissant à partir de 3. Encadrez-le par les intégrales sur les deux intervalles de longueur 1 adjacents.

**1a–b.** Sur $]0,\infty[$, $f(x)=\log(x)/x$ a pour dérivée $(1-\log x)/x^2$. Elle croît de $-\infty$ à $1/e$ sur $]0,e]$, puis décroît vers 0. Pour $k\ge4$, sa décroissance sur $[k-1,k+1]$ donne $\int_k^{k+1}f\le f(k)\le\int_{k-1}^k f$.

**1c–d et 2a–b.** Sommer de 4 à $n$ et utiliser la primitive $\tfrac12\log^2 x$. On obtient l’encadrement demandé avec $A=\tfrac12\log^2 4$, $B=S_3$, $C=\tfrac12\log^2 3$. La borne inférieure tend vers l’infini, donc $S_n\to+\infty$. Comme $\log(n+1)=\log n+\log(1+1/n)$, le rapport des deux logarithmes tend vers 1 et il en va de même de leurs carrés. Diviser l’encadrement par $\tfrac12\log^2 n$ donne $S_n\sim\tfrac12\log^2 n$.

**3a–b.** $u_{n+1}-u_n=f(n+1)-\int_n^{n+1}f(x)\,dx\le0$ pour $n\ge3$. L’encadrement de 1c donne $u_n\ge B-A$ puisque $\log^2(n+1)\ge\log^2n$. La suite décroissante et minorée converge vers une constante $\ell$.

**4a–d.** Dans $S_{2n}$, soustraire deux fois les termes pairs donne la somme alternée $A_{2n}$. Comme $2\log(2k)/(2k)=(\log2+\log k)/k$, on trouve $A_{2n}=S_{2n}-S_n-\log2\sum_{k=1}^n1/k$. Or $S_{2n}-S_n=\log2\log n+\tfrac12\log^2 2+o(1)$ par 3b. L’asymptotique harmonique donnée entraîne $A_{2n}\to \tfrac12\log^2 2-\gamma\log2$. Le terme supplémentaire $\log(2n+1)/(2n+1)$ tend vers zéro. Les sous-suites paire et impaire, puis la suite entière, ont donc cette même limite.

## Problème — Pseudo-inverse commutante

> [!INDICATION]
> Les trois identités imposées permettent de remplacer $A^2B$ par $A$ et $AB^2$ par $B$. Conservez l’ordre des facteurs qui ne sont pas connus pour commuter.

**I.1a–b.** Le produit $AB_1AB_2$ vaut $(AB_1A)B_2=AB_2$ mais aussi $B_1(A^2B_2)=B_1A=AB_1$. Ainsi $AB_1=AB_2$. Puis $B_1=B_1(AB_1)=B_1(AB_2)=(AB_1)B_2=(AB_2)B_2=B_2$.

**I.2a–b.** La matrice nulle a pour pseudo-inverse la matrice nulle, par les trois identités et l’unicité précédente. Pour $M$ inversible, $M^{-1}$ commute avec $M$ et vérifie les deux autres identités, donc $M^*=M^{-1}$.

**I.2c.i–iii.** Comme $N^*N^2=N$, on a $N^*N^k=N^{k-1}$ pour $k\ge2$ par multiplication par $N^{k-2}$. Si l’indice de nilpotence $p$ était au moins 2, cela donnerait $N^{p-1}=N^*N^p=0$, contradiction. Donc $p=1$ et $N=0$. La matrice non nulle proposée, de lignes $(1,-1)$ et $(1,-1)$, a pour carré la matrice nulle. Elle n’est donc pas pseudo-inversible.

**I.3a–c.** Pour une matrice diagonale, garder les entrées nulles et remplacer chaque $d_i\ne0$ par $1/d_i$ vérifie les trois identités coefficient par coefficient. Si $A'=P^{-1}AP$, la conjugaison des trois identités montre que $(A')^*=P^{-1}A^*P$. Toute matrice diagonalisable est ainsi pseudo-inversible.

**I.3d.i–iv.** Les vecteurs $(1,1,0)$, $(0,1,1)$, $(1,0,1)$ ont pour images respectivement 0, deux fois et quatre fois eux-mêmes. Les valeurs 0, 2 et 4 sont distinctes et les trois droites engendrées sont exactement les espaces propres. Les vecteurs forment donc une base propre. Si $P$ les réunit dans cet ordre en colonnes, $A=P\operatorname{diag}(0,2,4)P^{-1}$ est pseudo-inversible et

$$
A^*=P\operatorname{diag}(0,1/2,1/4)P^{-1}
=\frac18\begin{pmatrix}1&-1&1\\-2&2&2\\-1&1&3\end{pmatrix}.
$$

## Caractérisation géométrique

**II.1a–c.** En commutant $a$ et $a^*$ dans $aa^*a=a$, on obtient $a^*a^2=a$ et $a^2a^*=a$. Si $y=ax$ et $ay=0$, alors $y=a^*a^2x=0$. Donc $\ker a\cap\operatorname{Im}a=\{0\}$. Le théorème du rang donne la somme des dimensions égale à $n$, d’où la somme directe de tout l’espace. Chaque $z$ possède une décomposition unique $z=x+y$ avec $x$ dans le noyau et $y$ dans l’image.

**II.2a–b.** Réciproquement, supposons l’intersection nulle. La restriction $a_I$ à l’image a son noyau dans l’intersection, donc elle est injective. C’est un endomorphisme d’un espace de dimension finie, donc un automorphisme. Avec les notations de l’énoncé, $r+s=n$ par le rang. Les deux bases concaténées sont libres par nullité de l’intersection, et ont $n$ éléments. Elles forment donc une base de $\mathbb R^n$. Les deux composantes dans cette base donnent l’unique décomposition $x=x_1+x_2$.

**II.2c–e.** Le projecteur $q:x\mapsto x_2$ sur l’image parallèlement au noyau est linéaire par unicité. Ainsi $b=a_I^{-1}q$ est linéaire. Sur le noyau, $a$ et $b$ sont nuls. Sur l’image, ils sont inverses l’un de l’autre. Donc $ab=ba=q$, $aba=qa=a$ et $bab=qb=b$. Sa matrice donne la pseudo-inverse de $A$.

**II.3.** Dans une base formée cette fois d’une base de l’image puis d’une base du noyau, la matrice est $\operatorname{diag}(A_1,0)$, où $A_1$ représente l’automorphisme $a_I$ de dimension $\operatorname{rg}A$. Réciproquement un tel bloc a pour pseudo-inverse $\operatorname{diag}(A_1^{-1},0)$, et la similitude transporte la propriété. Le rang nul correspond à la matrice nulle.
