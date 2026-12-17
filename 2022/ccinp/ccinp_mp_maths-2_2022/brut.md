# CCINP MP — Mathématiques 2 2022 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Deux exercices (déterminant de Vandermonde, exponentielle matricielle) et un problème (matrices symétriques positives, produit de Hadamard).

---

# EXERCICE 1 — Déterminant de Vandermonde

### Q1

$$V(x_1,x_2)=\begin{vmatrix}1&1\\x_1&x_2\end{vmatrix}=x_2-x_1=\prod_{1\le i<j\le2}(x_j-x_i).$$
Les deux membres de la formule visée sont des polynômes en $(x_1,\dots,x_n)$ ; s’ils coïncident sur l’ouvert dense des $n$-uplets deux à deux distincts, ils sont égaux partout : il suffit de démontrer la formule pour des $x_i$ deux à deux distincts.

### Q2

$P(t)=V(x_1,\dots,x_{n-1},t)$ : en développant le déterminant par la dernière colonne, $P$ est polynomiale de degré $\le n-1$, et le coefficient de $t^{n-1}$ est $V(x_1,\dots,x_{n-1})$. Pour $i<n$, $P(x_i)=0$ (deux colonnes égales), donc
$$P(t)=V(x_1,\dots,x_{n-1})\prod_{i=1}^{n-1}(t-x_i).$$
En évaluant en $t=x_n$ et par récurrence :
$$V(x_1,\dots,x_n)=\prod_{1\le i<j\le n}(x_j-x_i)$$
$$\boxed{V(x_1,\dots,x_n)=\prod_{1\le i<j\le n}(x_j-x_i).}$$

### Q3

$a_{ij}=ij=i\times j$, donc $\det A=\left(\prod_{i=1}^n i\right)\det(j)_{1\le j\le n}=n!\,V(1,2,\dots,n)$ :
$$\det A=n!\prod_{1\le i<j\le n}(j-i)$$
$$\boxed{\det A=n!\prod_{1\le i<j\le n}(j-i).}$$

### Q4

Exemple : $a_k=e^{2i\pi k/n}$ (racines $n$-ièmes de l’unité), deux à deux distinctes, non nulles, de somme nulle.

Soit $x_1,\dots,x_n$ deux à deux distincts, tous non nuls. Notons $p_m=\sum_{k=1}^n x_k^m$. Si $p_1=\dots=p_n=0$, les relations de Newton donnent $e_1=\dots=e_n=0$ (sommes élémentaires), donc $\prod(X-x_k)=X^n$, d’où tous les $x_k$ nuls — contradiction. Donc **l’une au moins des sommes $\sum x_k^m$ ($m=1,\dots,n$) est non nulle**.

---

# EXERCICE 2 — Exponentielle matricielle

### Q5

$\left\|\dfrac{A^k}{k!}\right\|\le\dfrac{\|A\|^k}{k!}$ et $\sum\dfrac{\|A\|^k}{k!}=e^{\|A\|}<+\infty$ : la série $\sum\dfrac{A^k}{k!}$ converge normalement, donc simplement. On note $e^A$ sa somme.

### Q6

Sur toute boule $\|M\|\le R$, la série $\sum M^k/k!$ converge normalement (majorée par $e^R$), et chaque $M\mapsto M^k/k!$ est continue : la somme $M\mapsto e^M$ est **continue** sur $M_n(\mathbb R)$.

### Q7

$$\frac{1}{\|H\|}\sum_{k\ge2}\frac{H^k}{k!}=\sum_{k\ge2}\frac{H^{k-1}}{k!}\xrightarrow[H\to0]{}0$$
(car $\|H^{k-1}/k!\|\le\|H\|^{k-1}/k!$ et domination par $e^{\|H\|}$). Donc
$$e^H=I+H+o(\|H\|),$$
ce qui prouve que $A\mapsto e^A$ est **différentiable en 0**, de différentielle $\boxed{\mathrm{d}(e^A)_0=\mathrm{id}_{M_n(\mathbb R)}}$ ($H\mapsto H$).

---

# PROBLÈME — Matrices symétriques positives

## Partie I

### Q8

$A=(a-b)I_3+bJ$ avec $J$ la matrice de tous les 1. Les valeurs propres de $J$ sont $3$ (vecteur $(1,1,1)$) et $0$ (double), donc celles de $A$ sont $a-b$ (double) et $a+2b$. Ainsi
$$\boxed{A\in S_3^+\iff a-b\ge0\ \text{et}\ a+2b\ge0.}$$

### Q9

$J^2=3J$, donc par récurrence $\boxed{J^k=3^{k-1}J}$ pour $k\ge1$ (non valable pour $k=0$ : $J^0=I_3$). Comme $A=(a-b)I_3+bJ$ et que les deux termes commutent :
$$e^A=e^{a-b}I_3\cdot e^{bJ}$$
$$=e^{a-b}\Bigl(I_3+\sum_{k\ge1}\frac{b^k3^{k-1}}{k!}J\Bigr)$$
$$\boxed{e^A=e^{a-b}\Bigl(I_3+\frac{e^{3b}-1}{3}J\Bigr).}$$
Ses valeurs propres sont $e^{a-b}$ (double) et $e^{a+2b}$, toutes positives : $\boxed{e^A\in S_3^+.}$

### Q10

$M\mapsto PMP^{-1}$ est linéaire en $M$, donc continue en dimension finie. Si $A=PDP^{-1}$ avec $D$ diagonale ($A$ symétrique réelle est diagonalisable dans une base orthonormée), alors $e^A=Pe^DP^{-1}$ et $e^D=\mathrm{diag}(e^{d_1},\dots,e^{d_n})$ est diagonale à coefficients $\ge0$. Donc $e^A$ est symétrique (car $P$ orthogonale) à valeurs propres $e^{d_i}\ge0$ : $\boxed{e^A\in S_n^+.}$

## Partie II — Produit de Hadamard

### Q11

$E(A)=(e^{a_{ij}})_{ij}=(e^a-e^b)I_3+e^bJ$ : valeurs propres $e^a-e^b$ (double) et $e^a+2e^b$. Si $A\in S_3^+$ ($a\ge b$, $a+2b\ge0$), alors $e^a\ge e^b$ et $e^a+2e^b>0$ : $\boxed{E(A)\in S_3^+.}$

### Q12

${}^tYDY=\sum_i d_i y_i^2\ge0$. Comme $A$ symétrique est diagonalisable dans une base orthonormée, ${}^tXAX=\sum_i\lambda_i z_i^2$ où les $z_i$ sont les coordonnées de $X$ dans cette base. Donc
$$\boxed{A\in S_n^+\iff\forall X\in M_{n,1}(\mathbb R),\ {}^tXAX\ge0.}$$

### Q13

Par Q12, ${}^tX(\alpha A+\beta B)X=\alpha\,{}^tXAX+\beta\,{}^tXBX\ge0$ : $\alpha A+\beta B\in S_n^+$. En revanche $AB$ n’est même pas symétrique en général (ex. $A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$, $B=\begin{pmatrix}1&0\\0&2\end{pmatrix}$ : $AB=\begin{pmatrix}1&2\\1&2\end{pmatrix}$), donc **non**, $AB\notin S_n^+$ en général.

### Q14

$A\in S_n^+$ : $A=PDP^{-1}$ avec $P$ orthogonale et $D=\mathrm{diag}(\lambda_i)$, $\lambda_i\ge0$. Posons $R=P\,\mathrm{diag}(\sqrt{\lambda_i})\,P^{-1}$ : $R$ est symétrique, à valeurs propres $\sqrt{\lambda_i}\ge0$, donc $R\in S_n^+$, et $R^2=A$.

### Q15

$a_{ij}=(U^2)_{ij}=\sum_k u_{ki}u_{kj}$ et de même pour $B$, donc
$$(A*B)_{ij}=a_{ij}b_{ij}=\Bigl(\sum_k u_{ki}u_{kj}\Bigr)\Bigl(\sum_l v_{li}v_{lj}\Bigr)$$
$$=\sum_{k,l}(u_{ki}v_{li})(u_{kj}v_{lj})=\sum_m w_{mi}w_{mj}.$$
avec $w_{(k,l),i}=u_{ki}v_{li}$. Ainsi $A*B=W^TW$, d’où ${}^tX(A*B)X=\|WX\|^2\ge0$ pour tout $X$ : par Q12, $\boxed{A*B\in S_n^+.}$

### Q16

La série $\sum_{p\ge0}\dfrac{A^{*p}}{p!}$ converge terme à terme (chaque coefficient est majoré par ceux de $e^{\|A\|}$), donc
$$T_N\xrightarrow[N\to+\infty]{}E(A)=(e^{a_{ij}})_{1\le i,j\le n}$$
$$\boxed{\lim_{N\to+\infty}T_N=E(A).}$$

### Q17

$M\mapsto{}^tXMX$ est polynomiale en les coefficients de $M$, donc continue. $S_n^+=\bigcap_{X\in M_{n,1}}\{M\in S_n:{}^tXMX\ge0\}$ est une intersection de fermés (images réciproques de $[0;+\infty[$ par des applications continues) : **$S_n^+$ est fermée** dans $S_n$. Par Q15 et récurrence, $A^{*p}\in S_n^+$ pour tout $p$, donc $T_N\in S_n^+$ (Q13), et à la limite $E(A)\in S_n^+$ par fermeture :
$$\boxed{A\in S_n^+\Rightarrow E(A)\in S_n^+}.$$
