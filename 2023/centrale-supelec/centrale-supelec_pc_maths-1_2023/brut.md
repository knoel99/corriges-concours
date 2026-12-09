# Centrale-Supélec PC — Maths 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Les 35 questions portent sur le rayon spectral et le théorème de Perron-Frobenius. La partie I établit des inégalités et des cas d’égalité ; la partie II traite les matrices strictement positives de taille deux. La partie III caractérise la convergence des puissances d’une matrice vers zéro. La partie IV étudie la valeur propre dominante des matrices symétriques positives, puis localise les valeurs propres d’une matrice complexe.

Les inégalités entre matrices et la valeur absolue d’une matrice s’entendent **coefficient par coefficient**.

## Partie I — Résultats préliminaires

### Q1
#### Solution

Puisque $X\ge 0$ est non nul, il existe $h$ tel que $X_h>0$. Pour chaque ligne $i$, tous les termes de $(AX)_i$ sont positifs ou nuls, et l’un d’eux, $A_{ih}X_h$, est strictement positif. Ainsi **$AX>0$**.

Pour chaque couple $(i,j)$, l’inégalité triangulaire donne
$$\begin{aligned}
|(AB)_{ij}|&=\left|\sum_{k=1}^n A_{ik}B_{kj}\right|\\
&\le \sum_{k=1}^n |A_{ik}|\,|B_{kj}|\\
&=(|A|\,|B|)_{ij}.
\end{aligned}$$
Donc $\boxed{|AB|\le |A|\,|B|}$.

### Q2
#### Solution

L’inégalité de Cauchy-Schwarz s’écrit $|X^\top Y|\le \|X\|\,\|Y\|$. On l’applique aux vecteurs réels de coordonnées respectives $|z_k|$ et $|w_k|$. Leur produit scalaire étant positif ou nul, on obtient
$$\boxed{\sum_{k=1}^n |z_k|\,|w_k|\le
\left(\sum_{k=1}^n |z_k|^2\right)^{1/2}
\left(\sum_{k=1}^n |w_k|^2\right)^{1/2}.}$$

### Q3
#### Solution

En élevant $|1+z|=1+|z|$ au carré et en simplifiant $1+|z|^2$, on trouve $\operatorname{Re}z=|z|$. Ainsi la partie réelle de $z$ est positive ou nulle et sa partie imaginaire est nulle : **$z\in\mathbb R_+$**.

Si $z\ne 0$, la division de $|z+z'|=|z|+|z'|$ par $|z|$ donne
$$\left|1+\frac{z'}{z}\right|=1+\left|\frac{z'}{z}\right|.$$
Par le premier résultat, $\alpha=z'/z$ est réel positif ou nul, d’où **$z'=\alpha z$**.

### Q4
#### Solution

Fixons $h$ tel que $z_h\ne 0$. Pour $k\ne h$,
$$\begin{aligned}
\left|\sum_j z_j\right|
&\le |z_h+z_k|+\sum_{j\notin\{h,k\}}|z_j|\\
&\le \sum_j |z_j|.
\end{aligned}$$
Les extrémités étant égales, $|z_h+z_k|=|z_h|+|z_k|$. D’après Q3, chaque $z_k$ est donc un multiple réel positif ou nul de $z_h$. En choisissant un argument $\theta$ de $z_h$, on obtient, y compris pour les termes nuls,
$$\boxed{\forall k\in\{1,\ldots,n\},\qquad z_k=e^{i\theta}|z_k|.}$$

## Partie II — Matrices strictement positives de $\mathcal M_2(\mathbb R)$

### Q5
#### Solution

Le polynôme caractéristique est $\chi_A(t)=t^2-(a+d)t+ad-bc$. Son discriminant vaut
$$\boxed{\Delta=(a-d)^2+4bc.}$$

### Q6
#### Solution

Comme $bc>0$, on a $\Delta>0$. Les deux racines réelles de $\chi_A$ sont
$$\lambda=\frac{a+d-\sqrt{\Delta}}{2},\qquad
\mu=\frac{a+d+\sqrt{\Delta}}{2}.$$
Elles vérifient $\lambda<\mu$. Des vecteurs propres respectivement associés à $\mu$ et $\lambda$ forment donc une base de $\mathbb R^2$. **La matrice $A$ est semblable sur $\mathbb R$ à $\operatorname{diag}(\mu,\lambda)$.**

### Q7
#### Solution

La somme $\mu+\lambda=a+d$ est strictement positive, donc $\mu>-\lambda$. Comme on a aussi $\mu>\lambda$, il vient
$$\boxed{|\lambda|<\mu.}$$

### Q8
#### Solution

Avec $P$ la matrice de passage de Q6, on a
$$A^k=P\operatorname{diag}(\mu^k,\lambda^k)P^{-1}.$$
Si $0<\mu<1$, les deux puissances tendent vers zéro d’après Q7, donc $A^k\to 0$. Si $\mu>1$, le premier coefficient diagonal de $P^{-1}A^kP$ diverge ; la suite $(A^k)$ ne peut converger.

Si $\mu=1$, alors $|\lambda|<1$ et
$$L=P\operatorname{diag}(1,0)P^{-1}.$$
Cette matrice est de rang un et vérifie $L^2=L$. **La convergence vers une matrice non nulle équivaut donc à $\mu=1$ ; la limite représente un projecteur de rang un.**

### Q9
#### Solution

Posons $u=(\beta,\alpha)^\top$ et $v=(1,-1)^\top$. Le calcul donne $Bu=u$ et $Bv=(1-\alpha-\beta)v$. La matrice
$$S=\begin{pmatrix}\beta&1\\ \alpha&-1\end{pmatrix}$$
a pour déterminant $-(\alpha+\beta)\ne 0$. L’égalité $BS=SD$, avec $D=\operatorname{diag}(1,1-\alpha-\beta)$, donne
$$\boxed{B=SDS^{-1}.}$$

### Q10
#### Solution

Comme $0<\alpha+\beta<2$, on a $|1-\alpha-\beta|<1$. Donc $D^k\to\operatorname{diag}(1,0)$. Or
$$S^{-1}=\frac{1}{\alpha+\beta}\begin{pmatrix}1&1\\ \alpha&-\beta\end{pmatrix}.$$
En multipliant $S\operatorname{diag}(1,0)S^{-1}$, on obtient **la limite demandée** :
$$\lim_{k\to\infty}B^k=\Lambda=\frac{1}{\alpha+\beta}
\begin{pmatrix}\beta&\beta\\ \alpha&\alpha\end{pmatrix}.$$

## Partie III — Normes sous-multiplicatives sur $\mathcal M_n(\mathbb C)$ ; rayon spectral

### III.A — Exemples de normes sous-multiplicatives sur $\mathcal M_n(\mathbb C)$

### Q11
#### Solution

Notons $\ell_i(A)=\sum_j|A_{ij}|$. Le maximum de ces sommes est positif ou nul, et il est nul si et seulement si tous les coefficients sont nuls. L’homogénéité résulte de celle du module. Enfin $\ell_i(A+B)\le\ell_i(A)+\ell_i(B)$ ; le passage au maximum donne l’inégalité triangulaire. Ainsi $\|\cdot\|_\infty$ est une norme.

Pour chaque $i$,
$$\begin{aligned}
\ell_i(AB)&\le \sum_k |A_{ik}|\sum_j |B_{kj}|\\
&\le \ell_i(A)\,\|B\|_\infty.
\end{aligned}$$
En prenant le maximum sur $i$, on trouve
$$\boxed{\|AB\|_\infty\le \|A\|_\infty\|B\|_\infty.}$$

### Q12
#### Solution

Par l’inégalité triangulaire puis Q2,
$$|(AB)_{ij}|^2\le
\left(\sum_k |A_{ik}|^2\right)\left(\sum_k |B_{kj}|^2\right).$$
La sommation sur $i,j$ sépare les deux facteurs :
$$\|AB\|_2^2\le
\left(\sum_{i,k}|A_{ik}|^2\right)\left(\sum_{k,j}|B_{kj}|^2\right).$$
En prenant la racine carrée, on obtient **$\|AB\|_2\le\|A\|_2\|B\|_2$**.

### Q13
#### Solution

L’application $\Phi:A\mapsto S^{-1}AS$ est un isomorphisme linéaire. Par conséquent $\nu=N\circ\Phi$ est une norme : l’injectivité donne la séparation, et la linéarité transmet l’homogénéité et l’inégalité triangulaire. De plus, $\Phi(AB)=\Phi(A)\Phi(B)$, d’où
$$\boxed{\nu(AB)\le N(\Phi(A))N(\Phi(B))=\nu(A)\nu(B).}$$

### III.B — Rayon spectral

### III.B.1)

### Q14
#### Solution

Les matrices semblables $A$ et $S^{-1}AS$ ont le même polynôme caractéristique, donc le même spectre. Ainsi
$$\boxed{\rho(S^{-1}AS)=\rho(A).}$$

### Q15
#### Solution

Le polynôme caractéristique de $A$ est scindé sur $\mathbb C$, donc **$A$ est trigonalisable**. Si $T$ est une forme triangulaire semblable à $A$, ses coefficients diagonaux $\lambda_i$ sont les valeurs propres de $A$, comptées avec multiplicité. Les matrices $T^k$ et $\alpha T$ sont triangulaires de diagonales respectives $(\lambda_i^k)_i$ et $(\alpha\lambda_i)_i$. En prenant les maxima des modules :
$$\boxed{\rho(A^k)=\rho(A)^k.}$$
$$\boxed{\rho(\alpha A)=|\alpha|\,\rho(A).}$$

### Q16
#### Solution

Soit $\lambda$ une valeur propre et $X\ne 0$ un vecteur propre associé. Formons $H$ de première colonne $X$ et de toutes les autres colonnes nulles. Alors $H\ne 0$ et $AH=\lambda H$. Il en résulte
$$|\lambda|N(H)=N(AH)\le N(A)N(H).$$
Comme $N(H)>0$, on a $|\lambda|\le N(A)$. Le maximum sur le spectre donne
$$\boxed{\rho(A)\le N(A).}$$

### III.B.2)

### Q17
#### Solution

La multiplication à droite par $D_\tau$ multiplie la colonne $j$ par $\tau^{j-1}$ et la multiplication à gauche par $D_\tau^{-1}$ multiplie la ligne $i$ par $\tau^{1-i}$. Pour $\tau>0$,
$$(D_\tau^{-1}TD_\tau)_{ij}=
\begin{cases}
0 & \text{si }i>j,\\
T_{ii} & \text{si }i=j,\\
\tau^{j-i}T_{ij} & \text{si }i<j.
\end{cases}$$
**La diagonale est inchangée.**

### Q18
#### Solution

Posons $M=\max_i\sum_{j>i}|T_{ij}|$. La formule de Q17 reste valable pour $\tau$ réel non nul si l’on définit $D_\tau$ par la même diagonale. Pour $0<|\tau|\le 1$, chaque somme de ligne vérifie
$$\sum_j |(D_\tau^{-1}TD_\tau)_{ij}|\le |T_{ii}|+|\tau|M.$$
Or $\max_i|T_{ii}|=\rho(T)$. Avec $\delta=\min(1,\varepsilon/(1+M))>0$, on a donc
$$\boxed{0<|\tau|\le\delta\ \Longrightarrow\ \|D_\tau^{-1}TD_\tau\|_\infty\le\rho(T)+\varepsilon.}$$

**Au point $\tau=0$**, l’inverse $D_0^{-1}$ n’existe pas. La matrice calculée en Q17 admet toutefois pour prolongement en zéro $\operatorname{diag}(T_{11},\ldots,T_{nn})$, dont la norme vaut $\rho(T)$. L’inégalité incluant zéro est vraie pour ce prolongement.

### Q19
#### Solution

Prenons $P$ inversible tel que $T=P^{-1}AP$ soit triangulaire supérieure. Choisissons $0<\tau\le\delta$ selon Q18 et posons $S=PD_\tau$. Par Q11 et Q13,
$$N(M)=\|S^{-1}MS\|_\infty$$
définit une norme sous-multiplicative. Comme $S^{-1}AS=D_\tau^{-1}TD_\tau$ et $\rho(T)=\rho(A)$, cette norme vérifie
$$\boxed{N(A)\le\rho(A)+\varepsilon.}$$

### III.B.3)

### Q20
#### Solution

Si $A^k\to 0$, alors $\|A^k\|_\infty\to 0$. Par Q15 et Q16, $\rho(A)^k\le\|A^k\|_\infty$, d’où $\rho(A)<1$.

Réciproquement, si $\rho(A)<1$, choisissons $0<\varepsilon<1-\rho(A)$. La norme de Q19 vérifie $N(A)<1$. Par sous-multiplicativité, $N(A^k)\le N(A)^k$, donc $N(A^k)\to 0$. En dimension finie, toutes les normes définissent la même convergence. Ainsi
$$\boxed{A^k\longrightarrow 0\quad\Longleftrightarrow\quad\rho(A)<1.}$$

## Partie IV — Théorème de Perron-Frobenius pour une classe de matrices symétriques positives

### IV.A

### Q21
#### Solution

Par le théorème spectral réel, **$A$ est diagonalisable dans une base orthonormée de $\mathbb R^n$**. Ses valeurs propres sont réelles et ses sous-espaces propres associés à des valeurs propres distinctes sont orthogonaux ; leur somme directe est $\mathbb R^n$.

### Q22
#### Solution

Si $r=0$, toutes les valeurs propres sont nulles. La matrice diagonale semblable à $A$ serait nulle, et donc $A$ aussi, contrairement à l’hypothèse. Ainsi **$r>0$**.

### Q23
#### Solution

Soit $(u_i)$ une base orthonormée de vecteurs propres, de valeurs propres respectives $\lambda_i$. Pour $X=\sum_i x_i u_i$ unitaire, $\sum_i x_i^2=1$. Par orthonormalité,
$$X^\top AX=\sum_i\lambda_i x_i^2.$$
Comme $\lambda_i\le\mu$ pour tout $i$, on en déduit **$X^\top AX\le\mu$**.

### Q24
#### Solution

Avec les notations de Q23,
$$\mu-X^\top AX=\sum_i(\mu-\lambda_i)x_i^2.$$
Tous les termes sont positifs ou nuls. La somme est nulle exactement lorsque $x_i=0$ pour tout $i$ tel que $\lambda_i<\mu$, c’est-à-dire lorsque $X$ appartient à l’espace propre de $\mu$. Comme $X$ est unitaire,
$$\boxed{X^\top AX=\mu\quad\Longleftrightarrow\quad AX=\mu X.}$$

### Q25
#### Solution

Dans la base canonique, $A_{ij}\ge 0$, donc
$$\begin{aligned}
|X^\top AX|&=\left|\sum_{i,j}A_{ij}X_iX_j\right|\\
&\le \sum_{i,j}A_{ij}|X_i|\,|X_j|\\
&=|X|^\top A|X|.
\end{aligned}$$
Le vecteur $|X|$ est lui aussi unitaire. Q23 donne la seconde majoration, **$|X|^\top A|X|\le\mu$**.

### Q26
#### Solution

Pour chaque valeur propre $\lambda$, prenons un vecteur propre réel unitaire $X$ associé. Alors $X^\top AX=\lambda$, donc Q25 donne **$|\lambda|\le\mu$**. En particulier $r\le\mu$. Comme $\mu$ est elle-même valeur propre, $\mu\le|\mu|\le r$. Ainsi
$$\boxed{\mu=r.}$$

### IV.B

On suppose $A$ strictement positive en Q27–Q30.

### Q27
#### Solution

Pour $X$ unitaire tel que $AX=rX$, on a $X^\top AX=r$. Les deux bornes de Q25 coïncident donc et $|X|^\top A|X|=r$. Par Q24, **$A|X|=r|X|$**, avec $\||X|\|=1$. Puisque $|X|$ est positif et non nul, Q1 donne $A|X|>0$. Comme $r>0$, il vient **$|X|>0$**.

### Q28
#### Solution

Les formes quadratiques en $X$ et en $|X|$ valent toutes deux $r$. Par différence,
$$\sum_{i,j}A_{ij}\bigl(|X_i|\,|X_j|-X_iX_j\bigr)=0.$$
Tous les termes sont positifs ou nuls et $A_{ij}>0$. Ainsi $X_iX_j=|X_i|\,|X_j|$ pour chaque couple. Les coordonnées, non nulles par Q27, ont toutes le même signe :
$$\boxed{X=|X|\quad\text{ou}\quad X=-|X|.}$$

### Q29
#### Solution

L’espace propre de $r$ est non nul par Q26. S’il était de dimension au moins deux, on pourrait y choisir deux vecteurs unitaires orthogonaux. Par Q27–Q28, quitte à changer leurs signes, ils seraient tous deux strictement positifs. Leur produit scalaire serait strictement positif, contradiction. Ainsi
$$\boxed{\dim\ker(A-rI_n)=1.}$$

### Q30
#### Solution

Comme $A$ est diagonalisable, la multiplicité algébrique de $r$ est la dimension de son espace propre. **Cette multiplicité vaut donc un.**

La matrice $A^2$ est symétrique et strictement positive : chaque coefficient est une somme de produits strictement positifs. En diagonalisant $A$, on voit que $\rho(A^2)=r^2$. Par Q29 appliquée à $A^2$, son espace propre pour $r^2$ est de dimension un. Si $-r$ était valeur propre de $A$, des vecteurs propres de $A$ pour $r$ et $-r$, indépendants car $r>0$, appartiendraient tous deux à cet espace. C’est impossible. **Ainsi $-r$ n’est pas valeur propre et $r$ est l’unique valeur propre de module $r$.**

### Q31
#### Solution

La matrice symétrique positive
$$A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$$
a pour valeurs propres $1$ et $-1$, associées respectivement à $(1,1)^\top$ et $(1,-1)^\top$. Son rayon spectral vaut $1$. **L’unicité de la valeur propre de module maximal est donc fausse sous la seule hypothèse de positivité.**

### IV.C

### Q32
#### Solution

Posons $C=A^p>0$. Cette matrice est symétrique et, par diagonalisation de $A$, son rayon spectral est $r^p$. Par Q27 et Q29 appliquées à $C$, $\ker(C-r^p I_n)$ est une droite engendrée par un vecteur strictement positif.

Si $AX=rX$, alors $CX=r^pX$. Ainsi $\ker(A-rI_n)$ est contenu dans cette droite et il est non nul par Q26. **Les deux espaces sont donc égaux : l’espace propre de $A$ pour $r$ est une droite engendrée par un vecteur strictement positif.**

### Q33
#### Solution

Les valeurs propres de $A$ sont réelles ; il suffit d’exclure $-r$.

- Si $p$ est impair, un vecteur propre pour $-r$ donnerait un vecteur propre de $C$ pour $-r^p$, valeur exclue par Q30 appliquée à $C$.
- Si $p$ est pair, ce vecteur appartiendrait à $\ker(C-r^pI_n)$, qui est $\ker(A-rI_n)$ d’après Q32. Or les espaces propres de $A$ associés à $r$ et $-r$ ont une intersection nulle.

**Dans les deux cas, $r$ est l’unique valeur propre de $A$ de module $r$.**

### IV.D — Une application : un théorème de Ky Fan

### Q34
#### Solution

Soit $\lambda\in\operatorname{sp}(A)$, de vecteur propre $Y\ne 0$. Choisissons $i$ tel que $|Y_i|=\max_j|Y_j|>0$. La ligne $i$ de l’équation propre donne
$$(\lambda-A_{ii})Y_i=\sum_{j\ne i}A_{ij}Y_j.$$
Par inégalité triangulaire, le module du membre de droite est majoré par $|Y_i|\sum_{j\ne i}|A_{ij}|$. En divisant par $|Y_i|$, on obtient l’appartenance au disque d’indice $i$. Ainsi
$$\boxed{\operatorname{sp}(A)\subset
\bigcup_{i=1}^n\left\{z\in\mathbb C:\ |z-A_{ii}|\le\sum_{j\ne i}|A_{ij}|\right\}.}$$

### Q35
#### Solution

Par le résultat admis pour $B>0$, choisissons $X>0$ tel que $BX=\rho(B)X$. La matrice $D=\operatorname{diag}(X_1,\ldots,X_n)$ est inversible. Posons $C=D^{-1}AD$ ; elle a le même spectre que $A$, et $C_{ij}=A_{ij}X_j/X_i$. En particulier $C_{ii}=A_{ii}$. Pour chaque ligne,
$$\begin{aligned}
\sum_{j\ne i}|C_{ij}|&\le\frac{1}{X_i}\sum_{j\ne i}B_{ij}X_j\\
&=\frac{(BX)_i-B_{ii}X_i}{X_i}\\
&=\rho(B)-B_{ii}.
\end{aligned}$$
L’inclusion de Q34 appliquée à $C$ donne
$$\boxed{\operatorname{sp}(A)\subset
\bigcup_{i=1}^n\left\{z\in\mathbb C:\ |z-A_{ii}|\le\rho(B)-B_{ii}\right\}.}$$

## Bilan

Pour une matrice complexe, le rayon spectral est la borne inférieure des valeurs $N(A)$ lorsque $N$ parcourt les normes sous-multiplicatives. Il est strictement inférieur à un exactement lorsque les puissances tendent vers zéro.

Pour $A$ symétrique positive non nulle, le rayon spectral est la plus grande valeur propre. Si $A$ est strictement positive, ou admet une puissance strictement positive, cette valeur propre est simple, seule de son module, et admet un vecteur propre strictement positif. Dans l’application de Ky Fan, un tel vecteur fournit les poids du changement de base qui contrôle les rayons des disques spectraux.
