# Mines-Ponts PSI — Maths 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve comporte 22 questions, à traiter en 3 heures sans calculatrice. Elle caractérise les matrices normales réelles de quatre façons : par une expression polynomiale de leur transposée $(C_1)$, par la commutation avec leur transposée $(C_2)$, par une égalité de normes $(C_3)$ et par une réduction orthogonale en blocs $(C_4)$. Cette réduction permet ensuite de déterminer l'image de l'ensemble des matrices normales par l'exponentielle.

On note $A^\top$ la transposée de $A$, et $\mathcal E_n$ l'ensemble des matrices normales réelles d'ordre $n$.

## Partie I — Question préliminaire

### Q1
#### Solution

L'identité $I_n$ réalise la réflexivité. Si $B=Q^\top A Q$ avec $Q\in O_n$, alors $A=QBQ^\top$ ; ainsi $Q^\top\in O_n$ réalise la symétrie. Enfin, si de plus $C=U^\top BU$ avec $U\in O_n$, alors
$$C=(QU)^\top A(QU).$$
Comme $QU\in O_n$, on obtient la transitivité. **La similitude orthogonale est une relation d'équivalence sur $M_n$.**

## Partie II — Exemples

### Q2
#### Solution

Dans les deux cas, $A^\top=\varepsilon A$, avec $\varepsilon=1$ si $A$ est symétrique et $\varepsilon=-1$ si $A$ est antisymétrique. Le polynôme $P(X)=\varepsilon X$ donne $(C_1)$. Les deux produits $AA^\top$ et $A^\top A$ valent $\varepsilon A^2$, d'où $(C_2)$. Enfin, $A^\top X=\varepsilon AX$ donne $(C_3)$.

Si $A$ est symétrique réelle, le théorème spectral assure qu'elle est orthogonalement semblable à une matrice diagonale réelle. Ses blocs sont alors tous de taille $1$, ce qui donne **$(C_4)$ dans le cas symétrique**.

### Q3
#### Solution

Pour $A\in O_n$, on a $A^\top=A^{-1}$. Les deux produits de $A$ et de sa transposée valent donc $I_n$. De plus, $A$ et $A^\top$ étant orthogonales, elles conservent toutes deux la norme de $X$. **Les conditions $(C_2)$ et $(C_3)$ sont vérifiées.**

### Q4
#### Solution

Posons $A=rT$. Si $T=R(\theta)$, la matrice $A$ est déjà un bloc autorisé par $(C_4)$. De plus,
$$A+A^\top=2r\cos\theta\,I_2.$$
Le polynôme $P(X)=2r\cos\theta-X$ convient pour $(C_1)$.

Si $T=S(\theta)$, la matrice $A$ est symétrique : Q2 donne les deux conditions demandées. Ces deux cas épuisent $O_2$, donc **tout $rT$ de l'énoncé vérifie $(C_1)$ et $(C_4)$.**

## Partie III — Deux premières implications

### Q5
#### Solution

La matrice $A$ commute avec chacune de ses puissances, donc avec tout polynôme en $A$. En particulier, si $A^\top=P(A)$, elle commute avec $A^\top$. Ainsi **$(C_1)\Rightarrow(C_2)$.**

### Q6
#### Solution

Pour tout $X\in E_n$,
$$\|AX\|^2-\|A^\top X\|^2=X^\top(A^\top A-AA^\top)X.$$
Sous $(C_2)$, le membre de droite est nul. Les normes étant positives ou nulles, elles sont égales : **$(C_2)\Rightarrow(C_3)$.**

## Partie IV — La condition $(C_3)$ implique la condition $(C_4)$

### Q7
#### Solution

Écrivons $A=\begin{pmatrix}a&c\\b&d\end{pmatrix}$. En appliquant $(C_3)$ au premier vecteur de la base canonique et en élevant au carré, on obtient $b^2=c^2$. Sur le vecteur de coordonnées $(1,1)$, on obtient
$$(a+c)^2+(b+d)^2=(a+b)^2+(c+d)^2.$$
Après développement, il reste $(a-d)(c-b)=0$. Ainsi, **ou bien $c=b$, ou bien $b\ne0$, $c=-b$ et $a=d$.**

Dans le premier cas, $A$ est symétrique, donc vérifie $(C_4)$ par Q2. Dans le second, écrivons $a+ib=re^{i\theta}$ avec $r=\sqrt{a^2+b^2}>0$. Alors
$$A=\begin{pmatrix}a&-b\\b&a\end{pmatrix}=rR(\theta).$$
**La condition $(C_4)$ est donc vérifiée en dimension $2$.**

### Q8
#### Solution

Pour $\lambda\in\mathbb R$,
$$\|(A-\lambda I_n)X\|^2=\|AX\|^2-2\lambda(AX\mid X)+\lambda^2\|X\|^2.$$
L'expression ne change pas si l'on remplace $A$ par $A^\top$ : le premier terme est inchangé par $(C_3)$ et $(AX\mid X)=(A^\top X\mid X)$. Comme $(A-\lambda I_n)^\top=A^\top-\lambda I_n$, **$A-\lambda I_n$ vérifie $(C_3)$.**

### Q9
#### Solution

L'égalité des normes de Q8 entraîne l'équivalence de leurs annulations. Ainsi, pour tout réel $\lambda$,
$$\boxed{\ker(A-\lambda I_n)=\ker(A^\top-\lambda I_n).}$$

Soient $X$ et $Y$ des vecteurs propres de $A$ pour deux valeurs propres distinctes $\lambda$ et $\mu$. D'après cette égalité, $A^\top Y=\mu Y$. Il vient
$$
\begin{aligned}
\lambda(X\mid Y)&=(AX\mid Y)\\
&=(X\mid A^\top Y)\\
&=\mu(X\mid Y).
\end{aligned}
$$
Donc $(X\mid Y)=0$. **Les sous-espaces propres réels sont les mêmes pour $A$ et $A^\top$, et ceux associés à des valeurs propres distinctes sont orthogonaux.**

### Q10
#### Solution

Si $A$ est diagonalisable sur $\mathbb R$, ses vecteurs propres engendrent $E_n$. Par Q9, $A^\top$ et $A$ agissent de la même façon sur chacun d'eux ; elles sont donc égales. Réciproquement, toute matrice symétrique réelle est diagonalisable par le théorème spectral. Sous l'hypothèse $(C_3)$,
$$\boxed{A\text{ est diagonalisable sur }\mathbb R\iff A=A^\top.}$$

### Q11
#### Solution

Si $B=Q^\top A Q$ avec $Q\in O_n$, alors $\|BX\|=\|AQX\|$ et $\|B^\top X\|=\|A^\top QX\|$. Appliquer $(C_3)$ à $QX$ montre que $B$ vérifie $(C_3)$.

Pour tout $n\ge3$, le théorème 1 donne un sous-espace stable de dimension $p\in\{1,2\}$. Dans une base orthonormée adaptée à ce sous-espace, $A$ a pour matrice
$$B=\begin{pmatrix}C&K\\0&H\end{pmatrix}.$$
Pour tout vecteur $e_i$ de la base canonique de $\mathbb R^p$, appliquons $(C_3)$ à $(e_i,0)$ dans la décomposition en deux blocs :
$$\|Ce_i\|^2=\|C^\top e_i\|^2+\|K^\top e_i\|^2.$$
En sommant sur $i$, les sommes relatives à $C$ et à $C^\top$ sont égales, car chacune est la somme des carrés de tous les coefficients de $C$. Il reste $\sum_i\|K^\top e_i\|^2=0$, donc $K=0$.

En appliquant maintenant $(C_3)$ aux vecteurs $(x,0)$ puis $(0,y)$, on voit que **les deux blocs diagonaux $A_1=C$ et $A_2=H$ vérifient $(C_3)$**. Cela établit la réduction demandée, y compris pour $n=3$.

### Q12
#### Solution

Procédons par récurrence forte sur $n$. Pour $n=1$, le bloc scalaire convient ; pour $n=2$, c'est Q7. Pour $n\ge3$, Q11 fournit deux blocs vérifiant $(C_3)$, tous deux de taille strictement inférieure à $n$. L'hypothèse de récurrence donne une réduction de chacun par une matrice orthogonale. La diagonale par blocs de ces deux matrices est orthogonale et réalise les deux réductions à la fois. Par transitivité de la similitude orthogonale,
$$\boxed{(C_3)\Rightarrow(C_4).}$$

## Partie V — La condition $(C_4)$ implique la condition $(C_1)$

### Q13
#### Solution

Le polynôme d'interpolation de Lagrange
$$P(X)=\sum_{k=1}^{n}\overline{z_k}\prod_{j\ne k}\frac{X-z_j}{z_k-z_j}$$
est bien défini puisque les nœuds sont distincts. De degré au plus $n-1$, il prend la valeur $\overline{z_k}$ en $z_k$. La différence de deux solutions aurait $n$ racines distinctes pour un degré strictement inférieur à $n$ : elle serait nulle. **Le polynôme est unique.**

Supposons $Z$ stable par conjugaison. Le polynôme $P^\# $ obtenu en conjuguant les coefficients de $P$ vérifie $P^\#(z)=\overline{P(\bar z)}$. Or $P(\overline{z_k})=z_k$, puisque $\overline{z_k}\in Z$. Donc $P^\#(z_k)=\overline{z_k}$ pour tout $k$. Par unicité, $P^\#=P$ : **$P$ est à coefficients réels.**

### Q14
#### Solution

Identifions le plan réel à $\mathbb C$. La multiplication par $z=x+iy$ y a pour matrice
$$\Phi(z)=\begin{pmatrix}x&-y\\y&x\end{pmatrix}.$$
La composition correspond au produit des complexes, et $\Phi(1)=I_2$. Ainsi, pour tout polynôme réel $P$, on a $P(\Phi(z))=\Phi(P(z))$. En outre, $\Phi(\bar z)=\Phi(z)^\top$.

Pour $z=re^{i\theta}$, on a $\Phi(z)=rR(\theta)$ et, par hypothèse, $P(z)=\bar z$. D'où
$$\boxed{P(rR(\theta))=(rR(\theta))^\top.}$$

### Q15
#### Solution

Écrivons $D=Q^\top A Q$ sous la forme de $(C_4)$. Constituons un ensemble de nœuds en retenant chaque scalaire $\lambda$ des blocs d'ordre $1$ et les deux nombres $re^{i\theta}$ et $re^{-i\theta}$ de chaque bloc $rR(\theta)$, sans répétition.

Cet ensemble est stable par conjugaison. Q13 lui associe un même polynôme réel $P$ tel que $P(z)=\bar z$ en tout nœud. Il fixe donc les scalaires réels retenus et, par Q14, transforme chaque bloc d'ordre $2$ en sa transposée. L'évaluation polynomiale se faisant bloc par bloc, $P(D)=D^\top$. Par le théorème 2,
$$P(A)=QP(D)Q^\top=A^\top.$$
On a établi **$(C_4)\Rightarrow(C_1)$**.

## Partie VI — Exponentielle d'une matrice normale

### Q16
#### Solution

Les deux séries convergent absolument par comparaison avec $\sum_{k\ge0}|r|^k/k!$. Pour $z=re^{i\theta}$, elles donnent respectivement les parties réelle et imaginaire de $\sum_{k\ge0}z^k/k!=e^z$. D'où
$$\boxed{\sum_{k=0}^{\infty}\frac{r^k\cos(k\theta)}{k!}=e^{r\cos\theta}\cos(r\sin\theta).}$$
$$\boxed{\sum_{k=0}^{\infty}\frac{r^k\sin(k\theta)}{k!}=e^{r\cos\theta}\sin(r\sin\theta).}$$

### Q17
#### Solution

Pour tous $i,j$,
$$
\begin{aligned}
|(AB)_{ij}|&\le\sum_{k=1}^{n}|A_{ik}|\,|B_{kj}|\\
&\le n\|A\|_\infty\|B\|_\infty.
\end{aligned}
$$
En prenant le maximum sur $i,j$, il vient
$$\boxed{\|AB\|_\infty\le n\|A\|_\infty\|B\|_\infty.}$$

### Q18
#### Solution

Par récurrence à l'aide de Q17, pour $k\ge1$,
$$\|A^k\|_\infty\le n^{k-1}\|A\|_\infty^k.$$
Par suite,
$$\sum_{k=1}^{\infty}\frac{\|A^k\|_\infty}{k!}\le\frac{e^{n\|A\|_\infty}-1}{n}.$$
La série matricielle converge absolument dans $M_n$, espace de dimension finie donc complet. **Sa somme $\operatorname{Exp}(A)$ est la limite de $S_p(A)$.**

Pour tout $Q\in O_n$, le théorème 2 donne $S_p(Q^\top A Q)=Q^\top S_p(A)Q$. La conjugaison par $Q$ étant linéaire et continue sur $M_n$, le passage à la limite donne
$$\boxed{\operatorname{Exp}(Q^\top A Q)=Q^\top\operatorname{Exp}(A)Q.}$$

### Q19
#### Solution

L'application $A\mapsto AA^\top-A^\top A$ est continue, ses coefficients étant polynomiaux en ceux de $A$. L'ensemble $\mathcal E_n$, image réciproque du fermé $\{0\}$, **est fermé**.

Si $A$ est normale, tout polynôme en $A$ commute avec tout polynôme en $A^\top$. En particulier, $S_p(A)$ commute avec $S_p(A^\top)=S_p(A)^\top$ : les sommes partielles sont normales. Leur limite appartient donc à $\mathcal E_n$ :
$$\boxed{A\in\mathcal E_n\ \Longrightarrow\ \operatorname{Exp}(A)\in\mathcal E_n.}$$

### Q20
#### Solution

Pour $r\ne0$, la puissance d'ordre $k$ de $rR(\theta)$ vaut $r^kR(k\theta)$. En sommant ses coefficients à l'aide de Q16, on obtient
$$\boxed{\operatorname{Exp}(rR(\theta))=e^{r\cos\theta}R(r\sin\theta).}$$
Pour $r=0$, les deux membres valent $I_2$.

L'exponentielle d'une diagonale par blocs s'obtient bloc par bloc, car il en est ainsi des sommes partielles. Par $(C_4)$ et Q18, l'exponentielle d'une matrice normale est donc orthogonalement semblable à une diagonale par blocs de types $(\mu)$ avec $\mu>0$, et $\alpha R(\beta)$ avec $\alpha>0$ : en taille $1$, on a simplement $\mu=e^a$.

Réciproquement, $(\ln\mu)$ est un antécédent de $(\mu)$. Pour $\alpha R(\beta)$, posons $u=\ln\alpha$ et $v=\beta$. La matrice
$$L=\begin{pmatrix}u&-v\\v&u\end{pmatrix}$$
est normale, car ses deux produits avec sa transposée valent $(u^2+v^2)I_2$. En écrivant $u+iv=\rho e^{i\varphi}$, on a $L=\rho R(\varphi)$, avec $\varphi$ arbitraire si $\rho=0$. La formule précédente donne $\operatorname{Exp}(L)=e^uR(v)$. La réunion de ces antécédents en blocs, suivie du même changement de base orthonormée que pour la matrice cible, fournit un antécédent normal. **Les formes indiquées décrivent exactement $\operatorname{Exp}(\mathcal E_n)$.**

### Q21
#### Solution

Soit $B\in\operatorname{Exp}(\mathcal E_n)$. Dans la forme de Q20, factorisons chaque bloc $(\mu)$ en $(\mu)(1)$ et chaque bloc $\alpha R(\beta)$ en $(\alpha I_2)R(\beta)$. Les premiers facteurs donnent une matrice symétrique à valeurs propres strictement positives ; les seconds donnent une matrice orthogonale de déterminant $1$. Ces deux diagonales par blocs commutent. Après retour à la base initiale, on obtient $B=ST=TS$ avec $S\in S_n^{++}$ et $T\in SO_n$.

Les valeurs propres du bloc $\alpha R(\beta)$ sont $\alpha e^{i\beta}$ et $\alpha e^{-i\beta}$. Une valeur propre négative ne peut donc venir que d'un bloc $-\alpha I_2$, où elle compte deux fois. Sa multiplicité totale est paire. Ainsi $B\in F_n$.

Réciproquement, soit $B\in F_n$. Les deux facteurs de $B=ST=TS$ sont inversibles. De plus,
$$
\begin{aligned}
BB^\top&=STT^\top S=S^2,\\
B^\top B&=T^\top S^2T=S^2,
\end{aligned}
$$
la seconde égalité à $S^2$ résultant de la commutation de $T$ et $S^2$. Ainsi $B$ est normale et admet la forme $(C_4)$, sans bloc scalaire nul.

Fixons une valeur propre $\lambda<0$. Les blocs de taille $2$ contribuent à sa multiplicité par zéro ou par deux. Puisque sa multiplicité totale est paire, le nombre de blocs scalaires $(\lambda)$ est pair. Par permutation orthogonale, regroupons ces blocs par paires : chaque paire constitue le bloc $|\lambda|R(\pi)$. En procédant ainsi pour chaque $\lambda<0$, on obtient exactement la forme de Q20. D'où
$$\boxed{\operatorname{Exp}(\mathcal E_n)=F_n.}$$

### Q22
#### Solution

La matrice $B$ opère un décalage cyclique des coordonnées. C'est donc une matrice orthogonale, de déterminant $(-1)^{n-1}$, signature d'un cycle de longueur $n$, et $B^n=I_n$.

Si $n$ est pair, $\det B=-1$, alors que tout élément de $F_n$ a un déterminant strictement positif. Si $n$ est impair, $B\in SO_n$ et toute valeur propre réelle $\lambda$ vérifie $\lambda^n=1$ ; il n'y a donc aucune valeur propre négative. La factorisation avec $S=I_n$ et $T=B$ donne $B\in F_n$. Par Q21,
$$\boxed{B\in\operatorname{Exp}(\mathcal E_n)\iff n\text{ est impair}.}$$

## Bilan

Les implications démontrées ferment le cycle
$$\boxed{(C_1)\iff(C_2)\iff(C_3)\iff(C_4).}$$
L'exponentielle des matrices normales réelles a pour image les matrices normales inversibles dont **chaque** valeur propre réelle négative a une multiplicité paire : c'est précisément ce qui permet d'assembler les blocs scalaires négatifs en rotations d'angle $\pi$ à un facteur positif près.
