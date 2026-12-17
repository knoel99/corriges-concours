# Mines-Ponts MP — Maths 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème, d'une durée de quatre heures sans calculatrice, porte sur les racines carrées des matrices complexes. Les parties A et B en étudient l'existence et le choix. La partie C établit la convergence locale de la méthode de Newton. Les parties D et E distinguent la convergence d'une itération simplifiée et sa stabilité vis-à-vis d'une perturbation.

On note $\sigma(M)$ le spectre de $M$ et $\widetilde{\mathbb C}=\mathbb C\setminus(-\infty,0]$.

## Partie A — Quelques exemples

### Q1
#### Solution

Pour tout $t\in\mathbb C$, la matrice
$$S_t=\begin{pmatrix}1&t\\0&-1\end{pmatrix}$$
vérifie $S_t^2=I_2$. Ces matrices étant deux à deux distinctes, **$I_2$ possède une infinité de racines carrées**.

Pour tout polynôme $P$, on a $P(I_2)=P(1)I_2$. Son carré vaut $I_2$ si et seulement si $P(1)^2=1$. Les seules racines polynomiales en $I_2$ sont donc **$I_2$ et $-I_2$**.

### Q2
#### Solution

La matrice donnée est $A=E_{13}$, où $E_{ij}$ désigne la matrice élémentaire d'indice $(i,j)$. Pour $t\in\mathbb C^*$, posons
$$X_t=\begin{pmatrix}0&t&0\\0&0&t^{-1}\\0&0&0\end{pmatrix}.$$
Le seul coefficient non nul de $X_t^2$ est celui d'indice $(1,3)$, égal à $1$. Les $X_t$ sont donc une infinité de racines distinctes de $A$.

Comme $A^2=0$, tout polynôme en $A$ s'écrit $aI_3+bA$. Or
$$(aI_3+bA)^2=a^2I_3+2abA.$$
L'égalité de ce carré à $A$ imposerait $a=0$ par comparaison des diagonales, puis $A=0$, ce qui est faux. **Aucune racine carrée de $A$ n'est un polynôme en $A$.**

### Q3
#### Solution

Par le théorème spectral réel, $A=P\operatorname{diag}(\lambda_1,\ldots,\lambda_n)P^T$, avec $P$ orthogonale et les $\lambda_i$ strictement positifs. La matrice
$$\boxed{S=P\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})P^T}$$
est symétrique réelle définie positive et vérifie $S^2=A$.

Soit $R$ une autre racine symétrique réelle définie positive. Pour chaque valeur propre $\lambda$ de $A$,
$$A-\lambda I_n=(R+\sqrt{\lambda}I_n)(R-\sqrt{\lambda}I_n).$$
Le premier facteur est inversible, car $R$ n'a que des valeurs propres positives. Ainsi, sur $\ker(A-\lambda I_n)$, la matrice $R$ agit par multiplication par $\sqrt{\lambda}$, tout comme $S$. Ces espaces propres engendrent $\mathbb R^n$, donc **$R=S$**.

## Partie B — Existence et calcul d'une racine carrée

### Q4
#### Solution

Pour $i\le j$, la triangularité donne
$$(U^2)_{ij}=\sum_{k=i}^{j}u_{ik}u_{kj}.$$
Les coefficients sous la diagonale étant nuls dans $U^2$ et dans $T$, l'égalité $U^2=T$ équivaut au système
$$\begin{aligned}
u_{ii}^2&=t_{ii} &&(1\le i\le n),\\
(u_{ii}+u_{jj})u_{ij}&=t_{ij}-\sum_{k=i+1}^{j-1}u_{ik}u_{kj} &&(1\le i<j\le n).
\end{aligned}$$

Les $t_{ii}$ sont non nuls. Pour chacun, choisissons la racine de partie réelle positive si elle existe, et sinon celle de partie imaginaire positive. Deux nombres ainsi choisis ne sont jamais opposés : si leurs parties réelles sont nulles, leurs parties imaginaires sont toutes deux positives. On a donc **$u_{ii}+u_{jj}\ne0$ pour tous $i,j$**.

On détermine ensuite les $u_{ij}$ par ordre croissant de $j-i$. Chaque produit de la somme ne fait intervenir que des coefficients déjà déterminés ; la somme est vide pour $j=i+1$. Le système est ainsi résolu.

### Q5
#### Solution

Toute matrice complexe est trigonalisable : écrivons $A=PTP^{-1}$ avec $T$ triangulaire supérieure. Puisque $A$ est inversible, $T$ l'est aussi. Pour $U$ construite en Q4, on a
$$(PUP^{-1})^2=PTP^{-1}.$$
Ainsi **toute matrice complexe inversible admet une racine carrée**.

Si $\sigma(A)\subset\widetilde{\mathbb C}$, aucun $t_{ii}$ n'est le carré d'un imaginaire pur. Toutes les racines diagonales choisies en Q4 ont alors une partie réelle strictement positive. Ce sont les valeurs propres de $U$, donc de $PUP^{-1}$. L'unicité de **cette racine à spectre dans le demi-plan droit ouvert**, notée $\sqrt A$, est admise.

## Partie C — Algorithme de Newton

### Q6
#### Solution

L'inégalité de Cauchy-Schwarz donne
$$|(AB)_{ij}|^2\le\left(\sum_k|a_{ik}|^2\right)\left(\sum_k|b_{kj}|^2\right).$$
En sommant en $i,j$, les deux facteurs se somment indépendamment :
$$\|AB\|^2\le\left(\sum_{i,k}|a_{ik}|^2\right)\left(\sum_{k,j}|b_{kj}|^2\right).$$
Par passage à la racine carrée,
$$\boxed{\|AB\|\le\|A\|\,\|B\|}$$

### Q7
#### Solution

Les racines de $m_A$ sont exactement les valeurs propres de $A$. En effet, appliquer $m_A(A)$ à un vecteur propre de valeur propre $\alpha$ donne $m_A(\alpha)=0$. Réciproquement, si $m_A(z)=(z-\alpha)Q(z)$ et si $A-\alpha I_n$ était inversible, on aurait $Q(A)=0$, contrairement à la minimalité de $m_A$.

En trigonalisant $B$, on voit que $m_A(B)$ est semblable à une matrice triangulaire de termes diagonaux $m_A(\beta)$, où $\beta$ parcourt les valeurs propres de $B$ avec multiplicité. D'où
$$\boxed{m_A(B)\text{ inversible}\ \Longleftrightarrow\ \sigma(A)\cap\sigma(B)=\varnothing}$$

Si $AM=MB$, alors $A^pM=MB^p$ pour tout $p\in\mathbb N$, par récurrence. Par combinaison linéaire, $m_A(A)M=M m_A(B)$. Le premier membre est nul ; si $M\ne0$, alors $m_A(B)$ n'est pas inversible. **$A$ et $B$ ont donc une valeur propre commune.**

### Q8
#### Solution

Soit $\lambda$ une valeur propre commune. Comme $B^T$ a le même polynôme caractéristique que $B$, choisissons des colonnes non nulles $X,Y$ telles que $AX=\lambda X$ et $B^TY=\lambda Y$. On a $Y^TB=\lambda Y^T$. La matrice $M=XY^T$ est non nulle puisqu'une de ses colonnes est un multiple non nul de $X$. Alors
$$\begin{aligned}
AM&=\lambda XY^T,\\
MB&=\lambda XY^T.
\end{aligned}$$
Ainsi **$AM=MB$ avec $M\ne0$**.

### Q9
#### Solution

Le développement du carré donne
$$F(X+H)-F(X)=XH+HX+H^2.$$
La partie $H\mapsto XH+HX$ est linéaire continue et $\|H^2\|\le\|H\|^2$. Ainsi
$$\boxed{L_X(H):=dF_X(H)=XH+HX}$$

L'endomorphisme $L_X$ est inversible si et seulement si son noyau est nul. Or $L_X(H)=0$ équivaut à $XH=H(-X)$. D'après Q7 et Q8,
$$\boxed{L_X\text{ inversible}\ \Longleftrightarrow\ \sigma(X)\cap(-\sigma(X))=\varnothing}$$
Cette condition exclut $0$ du spectre de $X$ ; **$X$ est donc inversible**.

### Q10
#### Solution

Les valeurs propres de $X^\ast=\sqrt A$ ont une partie réelle strictement positive ; leurs opposées ont une partie réelle strictement négative. Par Q9, **$L_{X^\ast}$ est inversible**.

L'application $X\mapsto L_X$ est linéaire continue en dimension finie, donc $X\mapsto\det L_X$ est continue. Elle ne s'annule pas en $X^\ast$. Il existe donc **$r>0$ tel que $L_X$ soit inversible sur toute la boule fermée $\overline B(X^\ast,r)$**, en prenant le rayon assez petit.

### Q11
#### Solution

Comme $F(X^\ast)=0$, **$G(X^\ast)=X^\ast$**. Pour $Y=X^\ast+H$ dans la boule précédente,
$$\begin{aligned}
F(Y)&=L_{X^\ast}(H)+H^2,\\
L_Y(H)&=L_{X^\ast}(H)+2H^2.
\end{aligned}$$
En appliquant $L_Y$ à $G(Y)-X^\ast$, on obtient $L_Y(H)-F(Y)=H^2$. Ainsi
$$\boxed{G(X^\ast+H)-G(X^\ast)=L_{X^\ast+H}^{-1}(H^2)}$$

Enfin, $L_{X^\ast+H}=L_{X^\ast}+L_H$. En mettant $L_{X^\ast}$ en facteur à gauche et en inversant la composition, on trouve
$$\boxed{L_{X^\ast+H}^{-1}=(\operatorname{Id}+L_{X^\ast}^{-1}\circ L_H)^{-1}\circ L_{X^\ast}^{-1}}$$

### Q12
#### Solution

Sur la boule fermée choisie en Q10, $X\mapsto L_X^{-1}$ est continue, par continuité de l'inversion sur les endomorphismes inversibles. Cette boule est compacte en dimension finie. Les normes d'opérateur $\|L_X^{-1}\|_{\mathrm{op}}$, relatives à la norme du sujet, y ont donc un maximum $C>0$. Par Q11 puis Q6,
$$\begin{aligned}
\|G(X)-X^\ast\|&\le C\|(X-X^\ast)^2\|\\
&\le C\|X-X^\ast\|^2.
\end{aligned}$$

### Q13
#### Solution

Prenons $0<\rho\le r$ tel que $C\rho<1$. Posons $e_k=\|X_k-X^\ast\|$. Si $e_k\le\rho$, le pas suivant est défini et Q12 donne $e_{k+1}\le C\rho^2<\rho$. Par récurrence, pour $e_0\le\rho$, **la suite est bien définie à tout rang**.

L'inégalité $Ce_{k+1}\le(Ce_k)^2$ entraîne par itération
$$\boxed{\|X_k-X^\ast\|\le\frac{(C\rho)^{2^k}}{C}}$$
Le majorant tend vers zéro. **La méthode de Newton converge localement vers $\sqrt A$, avec une erreur au moins quadratiquement décroissante au sens de Q12.**

## Partie D — Forme équivalente

### Q14
#### Solution

Si (N) est bien définie et si $U_k=X_k$, l'équation de (I) est $L_{X_k}(H_k)=-F(X_k)$. Comme $L_{X_k}$ est inversible, elle admet l'unique solution $H_k=-L_{X_k}^{-1}(F(X_k))$. Ainsi $U_{k+1}=X_{k+1}$ et l'égalité découle par récurrence de $U_0=X_0$.

Réciproquement, si (I) est bien définie, elle détermine à chaque étape une **unique** correction $H_k$. Tout élément de $\ker L_{U_k}$ pourrait être ajouté à cette solution ; ce noyau est donc nul. En dimension finie, $L_{U_k}$ est alors inversible. La correction est celle de (N), ce qui établit à nouveau, par récurrence,
$$\boxed{U_k=X_k\quad(k\in\mathbb N)}$$

### Q15
#### Solution

Par Q14 et Q9, tous les $U_k$ sont inversibles. Supposons $V_k=U_k$ et $U_kA=AU_k$, comme c'est le cas au rang $0$. La matrice
$$G_k=\tfrac12(U_k^{-1}A-U_k)$$
commute avec $U_k$, et $2U_kG_k=A-U_k^2$. Ainsi $G_k$ satisfait l'équation de (I), donc $H_k=G_k$ par unicité. Il vient
$$U_{k+1}=\tfrac12(U_k+U_k^{-1}A).$$
C'est précisément $V_{k+1}$, qui est bien défini et commute avec $A$ puisque $U_k$ et $U_k^{-1}$ commutent avec $A$. Par récurrence, **(II) est bien définie et $V_k=U_k$ commute avec $A$ pour tout $k$**.

### Q16
#### Solution

Dans la base orthonormée $(e_1,\ldots,e_n)$ des colonnes de $P$, la matrice $V_0=\mu I_n$ est diagonale à coefficients $\lambda_{0,\ell}=\mu>0$. Si $V_k$ y est diagonale à coefficients $\lambda_{k,\ell}>0$, alors $V_k^{-1}A$ y est diagonale à coefficients $\lambda_\ell/\lambda_{k,\ell}$. Ainsi
$$\boxed{\lambda_{k+1,\ell}=\tfrac12\left(\lambda_{k,\ell}+\frac{\lambda_\ell}{\lambda_{k,\ell}}\right)}$$
Ces nombres sont strictement positifs. Par récurrence, **tous les $V_k$ sont symétriques réelles définies positives et ont les $e_\ell$ pour vecteurs propres**.

### Q17
#### Solution

Notons $s_\ell=\sqrt{\lambda_\ell}$. La récurrence précédente donne
$$\lambda_{k+1,\ell}\pm s_\ell=\frac{(\lambda_{k,\ell}\pm s_\ell)^2}{2\lambda_{k,\ell}}.$$
Le quotient $q_{k,\ell}=(\lambda_{k,\ell}-s_\ell)/(\lambda_{k,\ell}+s_\ell)$ vérifie donc $q_{k+1,\ell}=q_{k,\ell}^2$. Comme $\lambda_{0,\ell}=\mu$, on obtient
$$\boxed{\frac{\lambda_{k+1,\ell}-\sqrt{\lambda_\ell}}{\lambda_{k+1,\ell}+\sqrt{\lambda_\ell}}=\left(\frac{\mu-\sqrt{\lambda_\ell}}{\mu+\sqrt{\lambda_\ell}}\right)^{2^{k+1}}}$$

### Q18
#### Solution

La stricte positivité de $\mu$ et de $s_\ell$ donne $|q_{0,\ell}|<1$. Par Q17, $q_{k,\ell}\to0$. En isolant $\lambda_{k,\ell}$, il vient
$$\lambda_{k,\ell}=s_\ell\frac{1+q_{k,\ell}}{1-q_{k,\ell}}\longrightarrow s_\ell.$$
Le passage à la limite dans la base propre fixe donne, d'après Q3,
$$\boxed{\lim_{k\to\infty}V_k=P\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})P^T=\sqrt A}$$

## Partie E — Stabilité

### Q19
#### Solution

Posons $S=V_0=\sqrt A$. Comme $S^{-1}A=S$, la suite non perturbée est constante égale à $S$. On a $S^{-1}C_i=s_i^{-1}C_i$, où $s_i=\sqrt{\lambda_i}$. Ainsi $S^{-1}\Delta=s_i^{-1}\Delta$. Or $\Delta^2=0$ puisque $C_j^TC_i=0$. Il en résulte que $N=S^{-1}\Delta$ vérifie $N^2=0$, d'où $(I_n+N)^{-1}=I_n-N$. En factorisant $S+\Delta=S(I_n+N)$, on obtient
$$\boxed{(V_0+\Delta)^{-1}=V_0^{-1}-V_0^{-1}\Delta V_0^{-1}}$$
La soustraction des formules (II) issues de $V_0+\Delta$ et de $V_0$ donne alors
$$\boxed{\Delta_1=\tfrac12\left(\Delta-V_0^{-1}\Delta V_0^{-1}A\right)}$$

### Q20
#### Solution

L'identité de Q19 reste valable en remplaçant $\Delta$ par $t\Delta$ pour tout réel $t$. En particulier, $S+t\Delta$ est toujours inversible. Comme $S$ est symétrique et $SC_j=s_jC_j$, on a
$$\begin{aligned}
S^{-1}\Delta S^{-1}A&=S^{-1}\Delta S\\
&=\frac{s_j}{s_i}\Delta.
\end{aligned}$$
Un pas de (II) transforme donc $S+t\Delta$ en $S+t\eta\Delta$, avec
$$\boxed{\eta=\tfrac12\left(1-\sqrt{\frac{\lambda_j}{\lambda_i}}\right)}$$
Le coefficient initial étant $1$, la récurrence donne **$\widehat V_k=\sqrt A+\eta^k\Delta$**. Comme $\Delta\ne0$, le premier pas détermine $\eta$ de façon unique.

### Q21
#### Solution

On a $\eta<1/2$ et $\Delta\ne0$. Pour la paire $(i,j)$ fixée, la suite converge si et seulement si $|\eta|<1$, soit
$$\boxed{\lambda_j/\lambda_i<9}$$
Sa limite est alors $\sqrt A$. Pour un rapport égal à $9$, $\eta=-1$ et la suite alterne entre deux matrices distinctes ; pour un rapport supérieur à $9$, elle est non bornée.

Le plus grand rapport est atteint pour $i=1$, $j=n$. Ainsi, **la condition nécessaire et suffisante pour garantir la convergence pour tout choix de $i\ne j$** est
$$\boxed{\kappa(A)=\frac{\lambda_n}{\lambda_1}<9}$$
Cette condition globale n'est pas nécessaire pour une paire particulière.

## Bilan

La trigonalisation fournit une racine carrée de toute matrice complexe inversible. Près de la racine à spectre de partie réelle positive, la différentielle est inversible et le pas de Newton laisse une erreur d'ordre au moins deux. Pour $A$ symétrique définie positive, l'itération (II) converge depuis tout $\mu I_n$ avec $\mu>0$ ; hors du cadre commutatif, une perturbation de la partie E peut au contraire être amplifiée, même si elle est arbitrairement petite.
