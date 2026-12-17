# Centrale-Supélec PC — Maths 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5aa17fe13053fd995ed4bd29778a58c6455b92fb#diff-cac2aec71562d026b5d47dbd7d806e2e2e85897389ec5895acfe317fac3be03c) |

## Présentation du sujet

L’épreuve comporte 38 questions en 4 heures, calculatrice autorisée. La partie I exprime le rayon spectral d’une matrice symétrique à l’aide de sa forme quadratique. La partie II caractérise les matrices de covariance. La partie III réunit ces résultats pour déterminer des combinaisons linéaires de variance maximale.

On identifie les vecteurs colonnes réels à ceux de $\mathbb R^n$. Une valeur propre dite « positive », sans la précision « strictement », est positive ou nulle.

## Partie I — Généralités sur les matrices symétriques réelles

### Q1
#### Solution

Supposons $A=PDP^\top$ avec $D$ diagonale et $P$ orthogonale. Puisque $D^\top=D$, la transposition de ce produit donne $A^\top=A$.

Réciproquement, si $A^\top=A$, l’endomorphisme $U\mapsto AU$ est autoadjoint pour le produit scalaire canonique, car $(AU)^\top V=U^\top AV$. Par le théorème spectral, il existe une base orthonormée de vecteurs propres. La matrice $P$ de leurs colonnes est orthogonale et vérifie $AP=PD$, où $D$ est la diagonale des valeurs propres correspondantes. En multipliant à droite par $P^\top$, on obtient $A=PDP^\top$.

**Les matrices réelles orthodiagonalisables sont exactement les matrices symétriques.**

## I.A — Un exemple dans $\mathcal M_3(\mathbb R)$

### Q2
#### Solution

La somme des colonnes 1 et 3 est $(7,0,7)^\top$. Ainsi, pour $v=(1,0,1)^\top$, on a $A_1v=7v$. **Le vecteur $v$ est propre pour $\lambda_1=7$.**

### Q3
#### Solution

Les lignes de $A_1-7I_3$ sont toutes proportionnelles à $(2,1,-2)$ et non nulles. Le sous-espace propre cherché est le plan

$$\boxed{E_7=\{(x,y,z)^\top\in\mathbb R^3:2x+y-2z=0\}}$$

Comme $A_1$ est symétrique, elle est diagonalisable : la multiplicité de 7 est donc 2. Sa trace vaut 12, d’où la troisième valeur propre $12-2\times 7=-2$. Ainsi,

$$\boxed{\operatorname{sp}(A_1)=\{-2,7\}}$$

### Q4
#### Solution

Dans $E_7$, les vecteurs $(1,0,1)^\top$ et $(1,-4,-1)^\top$ sont orthogonaux. Le vecteur normal au plan, $(2,1,-2)^\top$, engendre $E_{-2}$ par orthogonalité des sous-espaces propres. En normalisant ces trois vecteurs, on obtient

$$P=\begin{pmatrix}
1/\sqrt 2&1/\sqrt{18}&2/3\\
0&-4/\sqrt{18}&1/3\\
1/\sqrt 2&-1/\sqrt{18}&-2/3
\end{pmatrix}$$

Avec $D=\operatorname{diag}(7,7,-2)$, les colonnes de $P$ forment une base orthonormée et $A_1P=PD$. Ainsi $\boxed{A_1=PDP^\top}$.

## I.B — Un exemple dans $\mathcal M_n(\mathbb R)$

### Q5
#### Solution

Les produits de polynômes sont continus sur $[0,1]$. La linéarité de l’intégrale et la commutativité du produit donnent la bilinéarité et la symétrie de $\phi$. De plus, $\phi(P,P)$ est l’intégrale de $P^2$, donc est positive ou nulle. Si elle est nulle, la fonction continue positive ou nulle $P^2$ est nulle sur tout $[0,1]$. Le polynôme $P$ a alors une infinité de racines et est nul. **Ainsi $\phi$ est un produit scalaire.**

### Q6
#### Solution

Pour $0\le i,j\le n-1$, le coefficient $h_{i,j}$ est l’intégrale de $t^{i+j}$ entre 0 et 1. Par conséquent,

$$\boxed{H=\left(\frac{1}{i+j+1}\right)_{0\le i,j\le n-1}}$$

### Q7
#### Solution

À $U=(u_0,\ldots,u_{n-1})^\top$, associons $P_U=\sum_{i=0}^{n-1}u_iX^i$. Par bilinéarité,

$$\begin{aligned}
U^\top HU
&=\sum_{i,j=0}^{n-1}u_i u_j\,\phi(X^i,X^j)\\
&=\phi(P_U,P_U).
\end{aligned}$$

### Q8
#### Solution

La formule de Q6 est symétrique en $i,j$, donc $H\in\mathcal S_n(\mathbb R)$. Pour tout $U\ne 0$, le polynôme $P_U$ est non nul. Ainsi $U^\top HU>0$ par Q5 et Q7. Pour un vecteur propre $U$ de $H$ associé à $\lambda$, il vient

$$\boxed{\lambda=\frac{\phi(P_U,P_U)}{\|U\|^2}>0}$$

## I.C — Rayon spectral

### Q9
#### Solution

Supposons $A^p=0_n$ avec $p\ge 1$. Si $A$ était inversible, $A^p$ le serait aussi. Donc 0 est valeur propre. Pour toute valeur propre $\lambda$ de vecteur propre $U$, on a $A^p U=\lambda^p U$. Comme $U\ne 0$, il vient $\lambda^p=0$. Ainsi le spectre est réduit à $\{0\}$ et $\boxed{\rho(A)=0}$.

### Q10
#### Solution

L’application $f:U\mapsto U^\top U$ est polynomiale en les coordonnées de $U$, donc continue. Comme $C=f^{-1}(\{1\})$ et que le singleton $\{1\}$ est fermé, **$C$ est fermé**.

### Q11
#### Solution

La sphère $C$ est non vide, fermée d’après Q10, et bornée. L’application $U\mapsto |U^\top AU|$ est continue, comme composée d’une fonction polynomiale et de la valeur absolue. Par le théorème des bornes atteintes sur un fermé borné en dimension finie, **elle atteint un maximum sur $C$.**

### Q12
#### Solution

Le spectre réel étant supposé non vide, choisissons $\lambda$ de module $\rho(A)$ et un vecteur propre unitaire $U$ associé. Alors $U^\top AU=\lambda$, d’où

$$\boxed{\rho(A)\le \max_{V\in C}|V^\top AV|}$$

## I.D — Rayon spectral d’une matrice symétrique

### Q13
#### Solution

Écrivons $A=PDP^\top$ comme en Q1 et notons $\lambda_i$ les coefficients diagonaux de $D$. Pour $U\in C$, le vecteur $V=P^\top U$ est unitaire. Ses coordonnées $v_i$ vérifient

$$\begin{aligned}
|U^\top AU|
&=\left|\sum_{i=1}^n\lambda_i v_i^2\right|\\
&\le \sum_{i=1}^n|\lambda_i|v_i^2\\
&\le \rho(A)\sum_{i=1}^n v_i^2\\
&=\rho(A).
\end{aligned}$$

Avec Q12, cela donne $\boxed{\rho(A)=\max_{U\in C}|U^\top AU|}$.

### Q14
#### Solution

Si les $\lambda_i$ sont positives ou nulles, la somme $\sum_i\lambda_i v_i^2$ est positive ou nulle. La valeur absolue est donc superflue en Q13 :

$$\boxed{\rho(A)=\max_{U\in C}U^\top AU}$$

### Q15
#### Solution

Pour $A$ symétrique, $\rho(A)\ge 0$. Si $\rho(A)=0$, toutes les valeurs propres de $A$ sont nulles, donc $A=0_n$ par orthodiagonalisation. La réciproque est immédiate.

Par Q13, pour tout réel $t$, on a $\rho(tA)=|t|\rho(A)$. Enfin, si $A,B$ sont symétriques, pour tout $U\in C$,

$$\begin{aligned}
|U^\top(A+B)U|
&\le |U^\top AU|+|U^\top BU|\\
&\le \rho(A)+\rho(B).
\end{aligned}$$

Le maximum à gauche est $\rho(A+B)$, car $A+B$ est symétrique. **Ainsi $\rho$ est une norme sur $\mathcal S_n(\mathbb R)$.**

## Partie II — Matrice de covariance

## II.A

### Q16
#### Solution

Posons $m=\mathbb E(Y)$ et $Y_c=Y-m$. Le coefficient $(i,j)$ de $Y_cY_c^\top$ est $(Y_i-m_i)(Y_j-m_j)$. Son espérance est $\operatorname{cov}(Y_i,Y_j)$, expression symétrique en $i,j$. Ainsi $\Sigma_Y$ est symétrique et

$$\boxed{\Sigma_Y=\mathbb E(Y_cY_c^\top)}$$

Pour $U$ constant, chaque composante $Y_i+u_i$ admet pour espérance $m_i+u_i$ par linéarité. Le vecteur centré correspondant est encore $Y_c$. Les produits centrés ont donc les mêmes espérances finies que pour $Y$, d’où $\boxed{\Sigma_{Y+U}=\Sigma_Y}$.

### Q17
#### Solution

Les $Y_j$ ont des moments d’ordre deux finis puisque leurs variances et leurs espérances sont définies. Pour chaque ligne de $M$, on écrit $Z_k=\sum_{j=1}^n m_{k,j}Y_j$. L’inégalité de Cauchy-Schwarz donne, pour chaque issue,

$$|Z_k|^2\le \left(\sum_{j=1}^n m_{k,j}^2\right)\sum_{j=1}^n Y_j^2$$

Ainsi chaque $Z_k$ a un moment d’ordre deux et une espérance finie. L’inégalité $2|Z_kZ_\ell|\le Z_k^2+Z_\ell^2$ assure l’intégrabilité des produits, donc l’existence des covariances. Par linéarité, $\mathbb E(Z_k)=\sum_{j=1}^n m_{k,j}\mathbb E(Y_j)$ pour chaque $k$. On en déduit $\boxed{\mathbb E(Z)=M\mathbb E(Y)}$.

Le vecteur centré de $Z$ est $MY_c$. Les matrices déterministes sortent de l’espérance calculée coefficient par coefficient :

$$\begin{aligned}
\Sigma_Z
&=\mathbb E(MY_cY_c^\top M^\top)\\
&=M\Sigma_Y M^\top.
\end{aligned}$$

## II.B — Propriété des valeurs propres

### Q18
#### Solution

Notons $D$ la diagonale des valeurs propres de $\Sigma_Y$ dans l’ordre des colonnes de $P$. Par Q17 appliquée à $X=P^\top Y$,

$$\begin{aligned}
\Sigma_X&=P^\top\Sigma_Y P\\
&=D.
\end{aligned}$$

**La matrice $\Sigma_X$ est diagonale.**

### Q19
#### Solution

Le coefficient $(i,i)$ de $D$ est une valeur propre de $\Sigma_Y$. D’après Q18, c’est aussi le coefficient diagonal correspondant de $\Sigma_X$, soit $\mathbb V(X_i)$. **Toutes les valeurs propres de $\Sigma_Y$ sont donc positives ou nulles.**

### Q20
#### Solution

La variance totale est la trace de la matrice de covariance. Les matrices $\Sigma_X$ et $\Sigma_Y$ sont semblables d’après Q18, donc ont la même trace. Il en résulte

$$\boxed{\mathbb V_T(X)=\mathbb V_T(Y)}$$

## II.C — Étude de la réciproque

### Q21
#### Solution

Prenons sur $\Omega$ des variables $B_1,\ldots,B_n$ indépendantes de loi de Bernoulli de paramètre $1/2$. Les variables $\varepsilon_i=2B_i-1$ sont indépendantes, centrées et de variance 1. Posons

$$Z_i=\sqrt{\lambda_i}\,\varepsilon_i$$

Alors $\mathbb V(Z_i)=\lambda_i$, y compris si $\lambda_i=0$. Pour $i\ne j$, les covariances sont nulles par indépendance. Le vecteur $Z$ de ces composantes est à valeurs dans un ensemble fini et vérifie $\boxed{\Sigma_Z=D}$.

### Q22
#### Solution

Orthodiagonalisons $A=PDP^\top$. Les coefficients diagonaux de $D$ sont positifs ou nuls. Par Q21, il existe un vecteur discret $Z$ de covariance $D$. Posons $Y=PZ$, qui est encore discret. Par Q17,

$$\boxed{\Sigma_Y=PDP^\top=A}$$

## II.D

### Q23
#### Solution

Appliquons Q17 avec $p=1$ et $M=U^\top$. La covariance de la variable scalaire $X=U^\top Y$ est sa variance. Celle-ci existe et vaut

$$\boxed{\mathbb V(X)=U^\top\Sigma_Y U}$$

## II.E — Image de $\Sigma_Y$

### Q24
#### Solution

Si $r=n$, alors $\operatorname{Im}\Sigma_Y=\mathbb R^n$. L’appartenance de $Y-\mathbb E(Y)$ à cette image est vraie pour tout $\omega\in\Omega$. **Sa probabilité est 1.**

### Q25
#### Solution

Pour $V\in\ker\Sigma_Y$ et $W\in\mathbb R^n$, la symétrie donne

$$V^\top\Sigma_Y W=(\Sigma_Y V)^\top W=0$$

L’image est donc contenue dans l’orthogonal du noyau. Par le théorème du rang, cet orthogonal a pour dimension $n-\dim\ker\Sigma_Y=r$, qui est la dimension de l’image. Ainsi,

$$\boxed{\operatorname{Im}\Sigma_Y=(\ker\Sigma_Y)^\perp}$$

Le noyau et l’image sont donc supplémentaires orthogonaux.

### Q26
#### Solution

D’après Q16, le vecteur centré $Y_c$ a pour matrice de covariance $\Sigma_Y$. Par Q23, puisque $\Sigma_Y V_j=0$ pour chacun des vecteurs de la base du noyau,

$$\boxed{\mathbb V(V_j^\top Y_c)=V_j^\top\Sigma_Y V_j=0}$$

### Q27
#### Solution

La variable $W_j=V_j^\top Y_c$ est centrée par linéarité de l’espérance. Sa variance étant nulle, $\mathbb E(W_j^2)=0$. Toute valeur non nulle de $W_j$ prise avec une probabilité strictement positive donnerait un terme strictement positif dans cette espérance, dont tous les termes sont positifs ou nuls. Ainsi,

$$\boxed{\mathbb P(V_j^\top Y_c=0)=1}$$

### Q28
#### Solution

L’intersection des $d$ événements de Q27 a probabilité 1. Sur cette intersection, $Y_c$ est orthogonal à tous les vecteurs d’une base de $\ker\Sigma_Y$, donc appartient à son orthogonal. Par Q25 et, dans le cas de rang plein, par Q24,

$$\boxed{\mathbb P\big(Y-\mathbb E(Y)\in\operatorname{Im}\Sigma_Y\big)=1}$$

## Partie III — Maximisation de la variance

## III.A — Un exemple dans $\mathcal M_{3,1}(\mathbb R)$

### Q29
#### Solution

Les coefficients diagonaux de $A_2=\operatorname{diag}(9,5,4)$ sont positifs. **La construction de Q21 fournit un vecteur aléatoire discret de covariance $A_2$.**

### Q30
#### Solution

Pour $U=(u_1,u_2,u_3)^\top\in C$, Q23 donne

$$\begin{aligned}
q_Y(U)&=9u_1^2+5u_2^2+4u_3^2\\
&\le 9(u_1^2+u_2^2+u_3^2)\\
&=9.
\end{aligned}$$

L’égalité est réalisée en $U=(1,0,0)^\top$. Ainsi $\boxed{\max_C q_Y=9}$.

## III.B — Cas général

### Q31
#### Solution

La matrice $\Sigma_Y$ est symétrique à valeurs propres positives ou nulles. D’après Q14 et Q23, le maximum existe et

$$\boxed{\max_{U\in C}\mathbb V(U^\top Y)=\lambda_{\max}(\Sigma_Y)}$$

Tout vecteur propre unitaire $U_0$ associé à cette valeur propre réalise le maximum. Réciproquement, dans une base orthonormée propre, si $a_i$ sont les coordonnées de $U\in C$ et $\lambda_i$ les valeurs propres correspondantes,

$$\lambda_{\max}(\Sigma_Y)-q_Y(U)=\sum_{i=1}^n\big(\lambda_{\max}(\Sigma_Y)-\lambda_i\big)a_i^2$$

Cette somme est nulle exactement quand $U$ appartient au sous-espace propre de la plus grande valeur propre.

## III.C — Étude d’un exemple

### Q32
#### Solution

Pour $i\ne j$, la variance de $Y_i-Y_j$ vaut $2\sigma^2(1-\gamma)$. Elle est positive ou nulle et $\sigma>0$, donc $\boxed{\gamma\le 1}$. En identifiant les coefficients sur la diagonale et hors de celle-ci, on obtient

$$\boxed{\Sigma_Y=\sigma^2\big((1-\gamma)I_n+\gamma J\big)}$$

### Q33
#### Solution

Posons $e=(1,\ldots,1)^\top$. On a $J=ee^\top$, donc $JU=(e^\top U)e$. En particulier $Je=ne$ et $\ker J=e^\perp$. Puisque $\mathbb R^n=\mathbb R e\oplus e^\perp$, les seules valeurs propres sont :

- **$n$**, de sous-espace propre $\mathbb R e$, de dimension 1 ;
- **$0$**, de sous-espace propre $e^\perp$, de dimension $n-1$.

**Le vecteur $e$ est propre pour la valeur propre de module maximal $n$.**

### Q34
#### Solution

Par Q32 et Q33, $\Sigma_Y$ agit sur $\mathbb R e$ par multiplication par $\sigma^2[1+(n-1)\gamma]$. Sur $e^\perp$, le facteur est $\sigma^2(1-\gamma)$. La première valeur dépasse la seconde de $n\sigma^2\gamma>0$. Par Q31, un vecteur unitaire maximisant la variance est donc

$$\boxed{U_0=\frac{e}{\sqrt n}}$$

### Q35
#### Solution

La variance de $Z=U_0^\top Y$ est la valeur propre $\sigma^2[1+(n-1)\gamma]$. La variance totale vaut $n\sigma^2$ par somme des coefficients diagonaux. Le rapport est

$$\boxed{\frac{\mathbb V(Z)}{\mathbb V_T(Y)}=\frac{1+(n-1)\gamma}{n}}$$

Le pourcentage correspondant est $\dfrac{100[1+(n-1)\gamma]}{n}\,\%$.

## III.D

On prend $U_0$ maximiseur **sur $C$**, comme en Q31, et on ordonne les valeurs propres distinctes par $\lambda_1>\cdots>\lambda_n$.

### Q36
#### Solution

L’hyperplan $U_0^\perp$ est fermé comme noyau de la forme linéaire continue $U\mapsto U_0^\top U$. Donc $C'=C\cap U_0^\perp$ est fermé et, puisque $C'\subseteq C$, borné. Il est non vide car $U_0^\perp$ est de dimension $n-1\ge 1$ et contient ainsi un vecteur unitaire. La fonction $q_Y$ est continue d’après son expression polynomiale de Q23. Par le théorème des bornes atteintes, **elle atteint son maximum sur $C'$.**

### Q37
#### Solution

Soit $(e_1,\ldots,e_n)$ une base orthonormée propre dans l’ordre des $\lambda_i$. Par le cas d’égalité de Q31 et la simplicité de $\lambda_1$, on a $U_0=\pm e_1$. Un vecteur de $C'$ s’écrit donc $U=\sum_{i=2}^n a_i e_i$ avec $\sum_{i=2}^n a_i^2=1$. Ainsi,

$$\begin{aligned}
q_Y(U)&=\sum_{i=2}^n\lambda_i a_i^2\\
&\le \lambda_2.
\end{aligned}$$

Le choix $U_1=e_2$ donne l’égalité. Par conséquent $\boxed{\max_{C'}q_Y=\lambda_2}$.

### Q38
#### Solution

En notant toujours $Y_c=Y-\mathbb E(Y)$, on obtient

$$\begin{aligned}
\operatorname{cov}(U_0^\top Y,U_1^\top Y)
&=\mathbb E(U_0^\top Y_cY_c^\top U_1)\\
&=U_0^\top\Sigma_Y U_1\\
&=\lambda_2 U_0^\top U_1\\
&=0.
\end{aligned}$$

**Les deux projections sont décorrélées.**

## Bilan

Les matrices de covariance des vecteurs discrets considérés sont exactement les matrices symétriques à valeurs propres positives ou nulles. Leur image contient presque sûrement le vecteur centré et leur trace est la variance totale. La plus grande valeur propre donne la variance maximale d’une projection unitaire ; après exclusion de la première direction propre, la seconde valeur propre donne la variance maximale restante.
