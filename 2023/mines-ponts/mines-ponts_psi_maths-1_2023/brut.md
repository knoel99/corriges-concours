# Mines-Ponts PSI — Maths 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3d0c1a959bc70ccde5f8cd89521b8a2712dba399#diff-d02c789399b102640cdd7faa499dc0c05d6b880d36c53eca8a360dbf2d4d8081) |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice, étudie des inégalités portant sur le déterminant des matrices symétriques positives. Après les préliminaires de la première partie, la deuxième compare trace et déterminant à partir des valeurs propres. La troisième établit la concavité de $\ln\circ\det$. Les deux dernières étudient le déterminant sur des droites de matrices, jusqu’à une inégalité locale de tangente. Dans les sommes et les produits, les valeurs propres sont comptées avec multiplicité.

## Partie 1 : Questions préliminaires

### Q1
#### Solution

Soit $S$ symétrique réelle. Si $S$ est positive, pour tout vecteur propre $X$ associé à $\lambda$, on a $\lambda\|X\|^2=X^\top SX\ge 0$, donc $\lambda\ge 0$.

Réciproquement, le théorème spectral fournit une base orthonormée de vecteurs propres de $S$. Si $y_1,\ldots,y_n$ sont les coordonnées de $X$ dans cette base, alors
$$X^\top SX=\sum_{i=1}^n\lambda_i y_i^2.$$
Cette somme est positive ou nulle si toutes les valeurs propres le sont. Ainsi
$$\boxed{S\in S_n^+(\mathbb R)\ \Longleftrightarrow\ \operatorname{Sp}(S)\subset[0,+\infty[.}$$

### Q2
#### Solution

Pour $S,T$ symétriques et $t\in[0,1]$, la matrice $C=(1-t)S+tT$ est symétrique et
$$X^\top CX=(1-t)X^\top SX+tX^\top TX.$$
Si $S,T$ sont positives, le membre de droite est positif ou nul. Si elles sont définies positives et $X\ne 0$, il est strictement positif, car au moins un des deux poids est non nul. Les deux ensembles contiennent $I_n$ : **ils sont donc convexes**. Tous deux contiennent $I_n$ mais pas $-I_n$ : **aucun n’est un sous-espace vectoriel**.

### Q3
#### Solution

Écrivons $A=P\operatorname{diag}(\lambda_1,\ldots,\lambda_n)P^\top$ avec $P$ orthogonale. Comme $A$ est définie positive, tous les $\lambda_i$ sont strictement positifs. La matrice
$$\boxed{S=P\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})P^\top}$$
est symétrique définie positive d’après ses valeurs propres. La relation $P^\top P=I_n$ donne $S^2=A$.

### Q4
#### Solution

Au rang $p=1$, le poids vaut $1$ et l’inégalité est une égalité. Supposons-la vraie au rang $p-1$, avec $p\ge 2$. Posons $s=1-\lambda_p$. Si $s=0$, seul le dernier poids est non nul et l’inégalité est encore une égalité.

Si $s>0$, les $\lambda_i/s$ pour $i<p$ sont positifs ou nuls et de somme $1$. Leur moyenne pondérée $y=\sum_{i<p}(\lambda_i/s)x_i$ appartient à l’intervalle $I$. Par convexité à deux points puis par hypothèse de récurrence,
$$\begin{aligned}
f\left(\sum_{i=1}^p\lambda_i x_i\right)
&\le s f(y)+\lambda_p f(x_p)\\
&\le \sum_{i=1}^p\lambda_i f(x_i).
\end{aligned}$$
**L’inégalité de convexité pondérée est donc établie pour tout $p\ge 1$.**

## Partie 2 : Une première inégalité de convexité

Soient $\lambda_1,\ldots,\lambda_n$ les valeurs propres de $M\in S_n^+(\mathbb R)$, non nulle.

### Q5
#### Solution

La trace est la somme des $\lambda_i$ et le déterminant est leur produit. Si l’un d’eux est nul, le déterminant est nul et la trace est positive ou nulle.

Sinon, tous les $\lambda_i$ sont strictement positifs. La fonction $x\mapsto-\ln x$ est convexe sur $]0,+\infty[$ car sa dérivée seconde vaut $1/x^2$. Avec les poids $1/n$, la Q4 donne
$$\ln\left(\frac{1}{n}\sum_{i=1}^n\lambda_i\right)\ge \frac{1}{n}\sum_{i=1}^n\ln\lambda_i.$$
En exponentiant, on obtient l’inégalité dans le cas inversible. Ainsi, dans les deux cas,
$$\boxed{\frac{\operatorname{Tr}(M)}{n}\ge(\det M)^{1/n}.}$$

### Q6
#### Solution

Comme $M^\top=M$, le carré de la norme demandée est la trace de $M^2$. Cette matrice est diagonalisable avec pour valeurs propres les $\lambda_i^2$. Ainsi
$$\boxed{\|M\|_2=\sqrt{\sum_{i=1}^n\lambda_i^2}.}$$
Ce calcul vaut pour toute matrice symétrique réelle.

### Q7
#### Solution

Posons $d=(\det M)^{1/n}$ et $m=\max_i\lambda_i$. L’inégalité admise appliquée aux $\lambda_i$ donne
$$2m\left(\frac{\operatorname{Tr}(M)}{n}-d\right)\ge \frac{1}{n}\sum_{i=1}^n(\lambda_i-d)^2.$$
La somme de droite, avant division par $n$, vaut $\|M-dI_n\|_2^2$ par la Q6. Puisque $M$ est positive non nulle, $m>0$ ; de plus $m\le\|M\|_2$ par la Q6. En divisant par $2m$ puis en minorant le quotient obtenu, il vient
$$\boxed{\frac{\operatorname{Tr}(M)}{n}-(\det M)^{1/n}\ge\frac{\|M-(\det M)^{1/n}I_n\|_2^2}{2n\|M\|_2}.}$$

## Partie 3 : On continue avec de la convexité

### Q8
#### Solution

Prenons $S$ symétrique définie positive telle que $S^2=A$ (Q3). Elle est inversible et $C=S^{-1}BS^{-1}$ est symétrique. Écrivons $C=PDP^\top$, avec $P$ orthogonale et $D$ diagonale réelle. Alors $Q=SP$ est inversible, $QQ^\top=S^2$ et $QDQ^\top=SCS$. On a donc **$A=QQ^\top$ et $B=QDQ^\top$**.

Si $B$ est définie positive, pour $X\ne 0$,
$$X^\top CX=(S^{-1}X)^\top B(S^{-1}X)>0.$$
Ainsi $C$ est définie positive et **tous les coefficients diagonaux de $D$ sont strictement positifs**.

### Q9
#### Solution

Pour $h(t)=\ln(1+e^t)$, on a sur $\mathbb R$
$$\begin{aligned}
h'(t)&=\frac{e^t}{1+e^t},\\
h''(t)&=\frac{e^t}{(1+e^t)^2}.
\end{aligned}$$
La dérivée seconde est strictement positive : **$h$ est strictement convexe sur $\mathbb R$**.

### Q10
#### Solution

Appliquons la Q8 à $A,B$ définies positives et notons $d_1,\ldots,d_n>0$ les éléments diagonaux de $D$. Comme $A+B=Q(I_n+D)Q^\top$ et $(\det Q)^2=\det A$, on a
$$\begin{aligned}
\det(A+B)&=\det(A)\prod_{i=1}^n(1+d_i),\\
\det B&=\det(A)\prod_{i=1}^n d_i.
\end{aligned}$$
Par les Q4 et Q9, la valeur de $h$ en la moyenne des $\ln d_i$ est au plus la moyenne des $h(\ln d_i)$. En exponentiant cette inégalité, on obtient
$$1+\left(\prod_{i=1}^n d_i\right)^{1/n}\le\left(\prod_{i=1}^n(1+d_i)\right)^{1/n}.$$
Il suffit de multiplier par $(\det A)^{1/n}$ pour conclure :
$$\boxed{(\det(A+B))^{1/n}\ge(\det A)^{1/n}+(\det B)^{1/n}.}$$

### Q11
#### Solution

Soient $0<t<1$ et $A,B$ définies positives. Notons $u=(\det A)^{1/n}$ et $v=(\det B)^{1/n}$. Par la Q10 appliquée à $(1-t)A$ et $tB$, puis par concavité de $\ln$ sur $]0,+\infty[$,
$$\begin{aligned}
(\det((1-t)A+tB))^{1/n}
&\ge (1-t)u+tv\\
&\ge u^{1-t}v^t.
\end{aligned}$$
On a utilisé $\det(cA)=c^n\det A$. L’élévation à la puissance $n$ donne
$$\boxed{\det((1-t)A+tB)\ge(\det A)^{1-t}(\det B)^t.}$$

Si $A,B$ sont seulement positives et si l’une est singulière, pour $0<t<1$ le membre de droite vaut zéro. Celui de gauche est positif ou nul par les Q2 et Q1. Si aucune n’est singulière, elles sont définies positives. Enfin, pour $t=0$ et $t=1$, on a l’égalité, le facteur de poids nul étant omis.

### Q12
#### Solution

Sur le convexe $S_n^{++}(\mathbb R)$, les déterminants sont strictement positifs. En prenant le logarithme de l’inégalité de la Q11, on trouve
$$\ln\det((1-t)A+tB)\ge(1-t)\ln\det A+t\ln\det B.$$
Ainsi **$\ln\circ\det$ est concave sur $S_n^{++}(\mathbb R)$**.

## Partie 4 : Encore de la convexité !

### Q13
#### Solution

Si les valeurs propres de $A$ sont $\lambda_1,\ldots,\lambda_n$, une base propre de $A$ diagonalise aussi $I_n+tA$, pour tout $t\in\mathbb R$. D’où
$$\boxed{g(t)=\prod_{i=1}^n(1+t\lambda_i).}$$
Il s’agit d’un polynôme de degré $n$ puisque tous les $\lambda_i$ sont non nuls. **La fonction $g$ est de classe $C^\infty$ sur $\mathbb R$.**

### Q14
#### Solution

Pour $t\ge 0$, les facteurs de la Q13 sont positifs. La concavité de $\ln$ donne $\ln(1+u)\le u$ pour $u\ge 0$ par comparaison à la tangente en $1$. Ainsi
$$\begin{aligned}
\ln\det(I_n+tA)&=\sum_{i=1}^n\ln(1+t\lambda_i)\\
&\le t\sum_{i=1}^n\lambda_i.
\end{aligned}$$
Par conséquent
$$\boxed{\ln\det(I_n+tA)\le t\operatorname{Tr}(A)\qquad(t\ge 0).}$$

## Partie 5 : Et pour finir... de la convexité !

Dans cette partie, $A$ est symétrique définie positive et $M$ est symétrique réelle.

### Q15
#### Solution

Les colonnes de $A+tM$ sont affines en $t$. Par multilinéarité du déterminant, $f_A(t)$ est un polynôme en $t$ de degré au plus $n$. Ainsi **$f_A$ est de classe $C^\infty$ sur $\mathbb R$**.

### Q16
#### Solution

Par la Q8, $A+tM=Q(I_n+tD)Q^\top$ avec $Q$ inversible et $D$ diagonale réelle. Posons $m=\max_i|D_{ii}|$ et $\varepsilon_0=1/(1+m)$. Pour $|t|<\varepsilon_0$, chaque $1+tD_{ii}$ est strictement positif. Ainsi $I_n+tD$ est définie positive. Comme $Q^\top X\ne 0$ pour $X\ne 0$, la congruence par $Q$ préserve cette propriété :
$$\boxed{A+tM\in S_n^{++}(\mathbb R)\quad\text{pour }|t|<\varepsilon_0.}$$

### Q17
#### Solution

Pour toute matrice $N=(n_{ij})$, le coefficient de $t$ dans $\det(I_n+tN)$ est, par multilinéarité, la somme des déterminants obtenus en remplaçant successivement une seule colonne $e_j$ de $I_n$ par $Ne_j$. Le déterminant correspondant vaut $n_{jj}$, car seule la composante de $Ne_j$ suivant $e_j$ contribue. Le terme constant vaut $1$, donc
$$\det(I_n+tN)=1+t\operatorname{Tr}(N)+O(t^2)\qquad(t\to 0).$$
En factorisant $A+tM=A(I_n+tA^{-1}M)$, on obtient
$$\boxed{f_A(t)=\det A+t\det(A)\operatorname{Tr}(A^{-1}M)+o(t)\qquad(t\to 0).}$$

### Q18
#### Solution

Fixons $t\in J=]-\varepsilon_0,\varepsilon_0[$ et posons $C=A+tM$. Cette matrice est définie positive. La Q17, appliquée à $C$ avec un accroissement $h$, donne
$$f_A(t+h)=\det C+h\det(C)\operatorname{Tr}(C^{-1}M)+o(h).$$
Le coefficient de $h$ est la dérivée cherchée :
$$\boxed{f_A'(t)=\det(A+tM)\operatorname{Tr}\big((A+tM)^{-1}M\big).}$$

### Q19
#### Solution

La dérivation de $\Phi(t)(A+tM)=I_n$ donne $\Phi'(t)(A+tM)+\Phi(t)M=0$. En multipliant à droite par $\Phi(t)$, on trouve $\Phi'(t)=-\Phi(t)M\Phi(t)$. Comme $\Phi(0)=A^{-1}$, le développement à l’ordre un est
$$\boxed{\Phi(t)=A^{-1}-tA^{-1}MA^{-1}+o(t)\qquad(t\to 0).}$$

### Q20
#### Solution

Sur $J$, $f_A$ est strictement positive. Pour $\alpha\in]-1/n,+\infty[\setminus\{0\}$, la composition avec $x\mapsto x^{-\alpha}/\alpha$ est donc de classe $C^\infty$. Sa dérivée vaut $-f_A^{-\alpha-1}f_A'$. La Q18 entraîne
$$\boxed{\varphi_\alpha'(t)=-\operatorname{Tr}\big((A+tM)^{-1}M\big)\det(A+tM)^{-\alpha}.}$$

### Q21
#### Solution

Posons $N=A^{-1}M$, $T(t)=\operatorname{Tr}(\Phi(t)M)$ et $H(t)=f_A(t)^{-\alpha}$. On a $\varphi_\alpha'=-TH$, produit de fonctions dérivables. Par les Q19 et Q18, respectivement,
$$\begin{aligned}
T'(0)&=-\operatorname{Tr}(N^2),\\
H'(0)&=-\alpha(\det A)^{-\alpha}\operatorname{Tr}(N).
\end{aligned}$$
Comme $T(0)=\operatorname{Tr}(N)$ et $H(0)=(\det A)^{-\alpha}$, la dérivation du produit donne
$$\boxed{\varphi_\alpha''(0)=(\det A)^{-\alpha}\left[\alpha\big(\operatorname{Tr}N\big)^2+\operatorname{Tr}(N^2)\right].}$$

### Q22
#### Solution

Soit $S$ symétrique définie positive telle que $S^2=A$. On a
$$S(A^{-1}M)S^{-1}=S^{-1}MS^{-1}.$$
Le membre de droite est symétrique, puisque $S^{-1}$ et $M$ le sont. **La matrice $A^{-1}M$ est donc semblable à une matrice symétrique réelle.**

### Q23
#### Solution

D’après la Q22, $N=A^{-1}M$ est diagonalisable avec des valeurs propres réelles $\mu_1,\ldots,\mu_n$. Ainsi $\operatorname{Tr}(N^2)=\sum_i\mu_i^2$ et $\operatorname{Tr}N=\sum_i\mu_i$. Par Cauchy–Schwarz,
$$\sum_{i=1}^n\mu_i^2\ge\frac{1}{n}\left(\sum_{i=1}^n\mu_i\right)^2.$$
Le crochet de la Q21 est donc minoré par $(\alpha+1/n)(\sum_i\mu_i)^2$, qui est positif ou nul. Comme $\det A>0$,
$$\boxed{\varphi_\alpha''(0)\ge 0.}$$

### Q24
#### Solution

Posons $c=\varphi_\alpha''(0)>0$. La formule de Taylor–Young donne
$$\varphi_\alpha(t)-\varphi_\alpha(0)-t\varphi_\alpha'(0)=\frac{c}{2}t^2+o(t^2).$$
Il existe $\eta\in]0,\varepsilon_0]$ tel que pour $0<|t|<\eta$, le reste soit en valeur absolue au plus $ct^2/4$. Le membre de gauche est alors strictement positif. En incluant l’égalité en $0$ et en utilisant la Q20, on obtient, pour tout $|t|<\eta$,
$$\boxed{\frac{1}{\alpha}\det(A+tM)^{-\alpha}\ge\frac{1}{\alpha}(\det A)^{-\alpha}-\operatorname{Tr}(A^{-1}M)(\det A)^{-\alpha}t.}$$

## Bilan

La comparaison des moyennes arithmétique et géométrique des valeurs propres donne l’inégalité trace-déterminant ; la Q7 en minore l’écart par une distance au carré à une matrice scalaire. Pour deux matrices, la réduction par congruence permet d’établir la concavité de $\ln\circ\det$ sans hypothèse de commutation. Enfin, sur une droite $A+tM$, la trace de $A^{-1}M$ gouverne la variation au premier ordre, et la trace de son carré intervient dans l’inégalité de tangente.
