# Centrale-Supélec MP — Maths 1 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Sur la partie symétrique d’une matrice** — Épreuve de 4 heures, calculatrices autorisées. La partie I étudie la projection $A\mapsto A_s$, ses propriétés spectrales et son image sur le groupe orthogonal. La partie II caractérise la singularité d’une forme bilinéaire restreinte à un sous-espace. La partie III relie la stabilité positive de $A$ à une équation matricielle.

Les 53 rubriques suivent les questions et sous-questions lettrées dans l’ordre du sujet. On note $A^{-\top}=(A^{-1})^\top$ lorsque $A$ est inversible. Pour tout vecteur réel $x$, le scalaire $x^\top A_a x$ est nul, car il est égal à sa transposée, qui est son opposé. Ainsi $x^\top Ax=x^\top A_sx$.

## Partie I — Résultats préliminaires

### I.A — Distance de $A$ à $A_s$

### Q1
#### Solution
**I.A.1)** Toute matrice $A$ s’écrit $A_s+A_a$. L’intersection des deux espaces est nulle : si $M^\top=M=-M^\top$, alors $M=0$. Pour $S$ symétrique et $K$ antisymétrique, la transposition et la cyclicité de la trace donnent
$$
\begin{aligned}
\operatorname{tr}(SK)&=\operatorname{tr}(K^\top S^\top)\\
&=-\operatorname{tr}(KS)\\
&=-\operatorname{tr}(SK).
\end{aligned}
$$
Ainsi **la somme est directe et orthogonale**. On choisit librement les coefficients au-dessus de la diagonale dans les deux cas, et ceux de la diagonale seulement dans le cas symétrique. D’où
$$\boxed{\dim\mathcal S_n(\mathbb R)=\frac{n(n+1)}2}$$
et
$$\boxed{\dim\mathcal A_n(\mathbb R)=\frac{n(n-1)}2}$$

### Q2
#### Solution
**I.A.2)** Les termes de $A-S=A_a+(A_s-S)$ sont orthogonaux. Par Pythagore,
$$\|A-S\|_2^2=\|A-A_s\|_2^2+\|A_s-S\|_2^2.$$
Ainsi $\|A-A_s\|_2\leq\|A-S\|_2$, **avec égalité si et seulement si $S=A_s$**.

### I.B — Valeurs propres de $A_s$

### Q3
#### Solution
**I.B.1)** Dans une base orthonormée propre de $A_s$, si $x$ a pour coordonnées $x_i$ et si les valeurs propres correspondantes sont $\lambda_i$, alors
$$x^\top A_sx=\sum_{i=1}^n\lambda_i x_i^2.$$
Des $\lambda_i$ tous positifs ou nuls donnent une forme positive ou nulle ; des $\lambda_i$ tous strictement positifs donnent une forme strictement positive hors de $0$. Réciproquement, tester la forme sur chaque vecteur de la base donne précisément $\lambda_i$. **Les deux équivalences en résultent.**

### Q4
#### Solution
**I.B.2)** Pour une valeur propre réelle $\lambda$ de $A$, prenons un vecteur propre réel $x$ de norme $1$. Alors $\lambda=x^\top A_sx$. La somme de Q3 est ici une moyenne pondérée des valeurs propres de $A_s$, puisque $\sum_i x_i^2=1$. Donc
$$\boxed{\min\operatorname{sp}_{\mathbb R}(A_s)\leq\lambda\leq\max\operatorname{sp}_{\mathbb R}(A_s)}$$
Si $A_s$ est définie positive, $0$ ne peut être valeur propre de $A$ : **$A$ est inversible**.

### Q5
#### Solution
**I.B.3.a)** Écrivons $A_s=P\operatorname{diag}(\lambda_1,\ldots,\lambda_n)P^\top$, avec $P$ orthogonale et $\lambda_i>0$. La matrice
$$B=P\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})P^\top$$
est définie positive et son carré est $A_s$. Si $C$ est une autre solution symétrique définie positive, elle commute avec $C^2=A_s$. Elle préserve donc chaque espace propre $E_\lambda$ de $A_s$. Sa restriction à $E_\lambda$ est symétrique définie positive et son carré vaut $\lambda I$ ; par diagonalisation, cette restriction vaut $\sqrt{\lambda}I$. Ainsi **$C=B$**.

### Q6
#### Solution
**I.B.3.b)** Posons $Q=B^{-1}A_aB^{-1}$. Comme $B^{-1}$ est symétrique, $Q^\top=-Q$. La factorisation $A=B(I_n+Q)B$ donne
$$\boxed{\det A=\det(A_s)\det(I_n+Q)}$$

### Q7
#### Solution
**I.B.3.c)** Pour $t\in[0,1]$ et $x\ne0$, on a $x^\top(I_n+tQ)x=\|x\|^2>0$. Le déterminant de $I_n+tQ$ ne s’annule donc pas et, par continuité, garde son signe positif en $0$. D’autre part,
$$\det(I_n+Q)^2=\det(I_n+Q^\top Q)\geq1,$$
car $Q^\top Q$ est symétrique positive. Ainsi $\det(I_n+Q)\geq1$. Puisque $\det(A_s)>0$, Q6 donne
$$\boxed{\det A\geq\det(A_s)}$$

### Q8
#### Solution
**I.B.4)** Le produit indiqué vaut
$$
\begin{aligned}
A(A^{-1})_s A^\top
&=\tfrac12 A(A^{-1}+A^{-\top})A^\top\\
&=\tfrac12(A^\top+A)\\
&=A_s.
\end{aligned}
$$
En prenant les déterminants :
$$\boxed{(\det A)^2\det((A^{-1})_s)=\det(A_s)}$$

### I.C — Partie symétrique des matrices orthogonales

### Q9
#### Solution
**I.C.1)** Si $x$ est un vecteur propre unitaire de $A_s$ associé à $\lambda$, alors $\lambda=x^\top Ax$. Or $\|Ax\|=1$ puisque $A$ est orthogonale. Par Cauchy-Schwarz, $|\lambda|\leq1$. Ainsi **le spectre de $A_s$ est inclus dans $[-1,1]$**.

### Q10
#### Solution
**I.C.2)** Prenons **$S=\operatorname{diag}(1,0)$**. Toute matrice de partie symétrique $S$ s’écrit
$$A=\begin{pmatrix}1&-a\\a&0\end{pmatrix}.$$
Si $A$ était orthogonale, sa première colonne serait unitaire, donc $a=0$ ; sa seconde colonne serait alors nulle. C’est impossible, bien que le spectre de $S$ soit $\{0,1\}$.

### Q11
#### Solution
**I.C.3.a)** Dans une base orthonormée propre de $S$, prenons $A=I$ sur $E_1$ et $A=-I$ sur $E_{-1}$ lorsque ces espaces sont présents. Pour $|\lambda|<1$, partageons les vecteurs de base de $E_\lambda$ en couples, ce que permet la parité de sa dimension. Sur chaque couple, choisissons le bloc
$$R_\lambda=\begin{pmatrix}\lambda&-\sqrt{1-\lambda^2}\\\sqrt{1-\lambda^2}&\lambda\end{pmatrix}.$$
Il est orthogonal et sa partie symétrique vaut $\lambda I_2$. La somme par blocs, ramenée dans la base canonique par conjugaison orthogonale, fournit **$A$ orthogonale telle que $A_s=S$**.

### Q12
#### Solution
**I.C.3.b)** L’inclusion spectrale est donnée par Q9. Posons $K=A_a$. Comme $A^\top=A^{-1}$ commute avec $A$, leurs combinaisons $S$ et $K$ commutent. Ainsi
$$I_n=(S-K)(S+K)=S^2-K^2.$$
Chaque $E_\lambda$ est stable par $K$. Pour $d=\dim E_\lambda$ et $|\lambda|<1$, la restriction vérifie
$$\det(K_{|E_\lambda})^2=(\lambda^2-1)^d.$$
Le membre de gauche est positif ou nul et la base de la puissance est strictement négative. Donc **$d$ est pair**.

## Partie II — Matrices $F$-singulières

### II.A — Cas où $F$ est un hyperplan

### Q13
#### Solution
**II.A.1)** La condition sur $X$ est $X\ne0$ et $AX\in E_n^\perp=\{0\}$. Elle équivaut à $\ker A\ne\{0\}$. Ainsi **la $E_n$-singularité est la singularité usuelle**.

### Q14
#### Solution
**II.A.2)** Pour $X\in H$, la condition $Z^\top AX=0$ pour tout $Z\in H$ équivaut à $AX\in H^\perp$. Comme $H^\perp=\mathbb RN$, **il faut et il suffit qu’il existe $X\in H\setminus\{0\}$ et $\lambda\in\mathbb R$ tels que $AX=\lambda N$**.

### Q15
#### Solution
**II.A.3)** Le couple $(X,t)$ est dans le noyau de $A_N$ si et seulement si $N^\top X=0$ et $AX=-tN$. Un tel couple non nul a $X\ne0$, car $X=0$ entraînerait $tN=0$, puis $t=0$. Par Q14, **$A_N$ est singulière si et seulement si $A$ est $H$-singulière**.

### Q16
#### Solution
**II.A.4)** $A$ étant inversible, prenons
$$B=\begin{pmatrix}A^{-1}&-A^{-1}N\\0&1\end{pmatrix}.$$
Le produit par blocs donne bien
$$A_N B=\begin{pmatrix}I_n&0\\N^\top A^{-1}&-N^\top A^{-1}N\end{pmatrix}.$$

### Q17
#### Solution
**II.A.5)** Les matrices $B$ et $A_NB$ sont triangulaires par blocs. La première a pour déterminant $(\det A)^{-1}$ et la seconde $-N^\top A^{-1}N$. Donc
$$\boxed{\det(A_N)=-(N^\top A^{-1}N)\det A}$$

### Q18
#### Solution
**II.A.6)** Prenons un vecteur unitaire $N\in\ker((A^{-1})_s)$. Alors $N^\top A^{-1}N=N^\top(A^{-1})_sN=0$. D’après Q17 puis Q15, **$H=N^\perp$ convient**.

### Q19
#### Solution
**II.A.7)** Comme $A$ est inversible, Q8 montre que la nullité de $\det A_s$ entraîne celle de $\det((A^{-1})_s)$. **L’hyperplan cherché existe** par Q18.

### Q20
#### Solution
**II.A.8)** Si $A$ était $H$-singulière, on pourrait prendre $Z=X$ dans sa définition et obtenir $X^\top AX=0$ pour un $X\in H$ non nul. Or $X^\top A_sX>0$. Par conséquent **$A$ est $H$-régulière pour tout hyperplan $H$**.

### II.B — Exemple

### Q21
#### Solution
**II.B.1)** Dans $A(\mu)$, l’opération $C_2\leftarrow C_2+C_3$ donne une dernière ligne $(0,0,1)$ sans modifier le déterminant. Le mineur restant est
$$\begin{pmatrix}2-\mu&\mu-1\\-1&1\end{pmatrix}.$$
Son déterminant vaut $2-\mu+\mu-1=1$. Donc **$A(\mu)$ est inversible pour tout réel $\mu$**.

### Q22
#### Solution
**II.B.2)** La demi-somme avec la transposée vaut
$$A(\mu)_s=\begin{pmatrix}2-\mu&-1&\mu/2\\-1&2-\mu&(\mu-2)/2\\\mu/2&(\mu-2)/2&1\end{pmatrix}.$$
En développant le déterminant, on obtient
$$
\begin{aligned}
\det A(\mu)_s&=\tfrac12(\mu^3-3\mu^2+2)\\
&=\tfrac12(\mu-1)\big((\mu-1)^2-3\big).
\end{aligned}
$$
Ainsi **les paramètres de singularité sont exactement $1$, $1-\sqrt3$ et $1+\sqrt3$**.

### Q23
#### Solution
**II.B.3)** Posons $u=(1,1,0)^\top$. On a $A(1)u=(0,0,-1)^\top$. Ainsi **$H=\{x\in\mathbb R^3:x_3=0\}$** contient $u\ne0$ et $A(1)u\in H^\perp$.

### II.C — Cas où $F$ est de dimension $n-2$

### Q24
#### Solution
**II.C.1)** L’orthogonal de $F$ est l’image de $N$. Donc $AX\in F^\perp$ équivaut à l’existence de deux réels tels que $AX=\lambda_1N_1+\lambda_2N_2$. **La $F$-singularité équivaut à l’existence d’un tel $X$ non nul dans $F$.**

### Q25
#### Solution
**II.C.2)** Le système $A_N(X,t)=0$, où $t\in\mathbb R^2$ et où $(X,t)$ désigne la colonne formée des deux blocs, équivaut à $AX=-Nt$ et $N^\top X=0$. La deuxième équation signifie $X\in F$. Si $X=0$, la première entraîne $t=0$ puisque $N$ est de rang $2$. Ainsi **$\ker A_N\ne\{0\}$ équivaut à la $F$-singularité de $A$**, par Q24.

### Q26
#### Solution
**II.C.3)** Pour $A$ inversible, le choix et le produit sont respectivement
$$B=\begin{pmatrix}A^{-1}&-A^{-1}N\\0&I_2\end{pmatrix},$$
$$A_N B=\begin{pmatrix}I_n&0\\N^\top A^{-1}&-N^\top A^{-1}N\end{pmatrix}.$$

### Q27
#### Solution
**II.C.4)** Le déterminant de $B$ vaut $(\det A)^{-1}$. Le bloc inférieur droit de $A_NB$ est d’ordre $2$, donc le signe moins ne change pas son déterminant. On obtient
$$\boxed{\det A_N=\det(N^\top A^{-1}N)\det A}$$

### Q28
#### Solution
**II.C.5)** La transformation $P'\mapsto P=AP'$ est une bijection de $\mathcal G_{n,2}(\mathbb R)$ sur lui-même. Or
$$
\begin{aligned}
P^\top A^{-1}P&=P'^\top A^\top P'\\
&=(P'^\top AP')^\top.
\end{aligned}
$$
**Les déterminants sont égaux**, ce qui donne l’équivalence des deux assertions d’existence.

### Q29
#### Solution
**II.C.6)** Écrivons $u=N'_1$, $v=N'_2$. Posons $a=u^\top A_su$, $b=v^\top A_sv$, $c=u^\top A_sv$ et $d=u^\top A_av$. Par symétrie et antisymétrie,
$$N'^\top AN'=\begin{pmatrix}a&c+d\\c-d&b\end{pmatrix}.$$
Par conséquent,
$$\boxed{\det(N'^\top AN')=(u^\top A_su)(v^\top A_sv)-(u^\top A_sv)^2+(u^\top A_av)^2}$$

### Q30
#### Solution
**II.C.7)** Appliquons Q28 avec $P=N$ et $P'=A^{-1}N$. Les colonnes $u,v$ de $P'$ sont indépendantes. Pour le produit scalaire $(x,y)\mapsto x^\top A_sy$, Cauchy-Schwarz est donc stricte : $ab-c^2>0$ avec les notations de Q29. En ajoutant $d^2$ et en utilisant l’égalité des déterminants de Q28, il vient
$$\boxed{\det(N^\top A^{-1}N)>0}$$

### Q31
#### Solution
**II.C.8)** Par Q4, $A$ est inversible. Les deux facteurs de $\det A_N$ en Q27 sont non nuls, d’après Q30. Par Q25, **$A$ est $F$-régulière pour tout $F$ de dimension $n-2$**.

### II.D — Exemple

### Q32
#### Solution
**II.D.1)** Choisissons pour $N'$ les deux premiers vecteurs de la base canonique, qui forment une base du plan de Q23. On trouve
$$N'^\top A(1)N'=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.$$
**Son déterminant est nul.** Tout autre choix de base du même plan convient aussi, par congruence.

### Q33
#### Solution
**II.D.2)** Avec $u=(1,1,0)^\top$, on a $u^\top A(1)u=0$ par Q23. Tout $Z$ de la droite **$F=\mathbb Ru$** vérifie donc $Z^\top A(1)u=0$. Cette droite convient.

### II.E — Cas général

### Q34
#### Solution
**II.E.1)** Dans le cadre inversible des calculs précédents, soit $N$ une matrice dont les colonnes forment une base de $F^\perp$. Posons **$N'=A^{-1}N$**, de rang $p$. Alors $AX\in F^\perp$ équivaut à $X=N'y$ pour un $y\in\mathbb R^p$. Un tel $X$ est non nul si et seulement si $y\ne0$ ; il appartient à $F$ si et seulement si $N^\top N'y=0$. Or
$$N^\top N'=(N'^\top AN')^\top.$$
Ainsi **$A$ est $F$-singulière si et seulement si $\det(N'^\top AN')=0$**.

L’inversibilité importe ici : sans elle, pour $A=\operatorname{diag}(1,0,0)$ et $F=\mathbb Re_1$, la droite est $F$-régulière au sens où $A$ y est régulière, mais toute matrice $N'^\top AN'$ d’ordre $p=2$ est de rang au plus $1$.

### Q35
#### Solution
**II.E.2)** Si $x\ne0$, alors $N'x\ne0$ par le rang de $N'$. Ainsi
$$\boxed{x^\top N'^\top AN'x=(N'x)^\top A_s(N'x)>0}$$

### Q36
#### Solution
**II.E.3)** Si $N'^\top AN'x=\lambda x$ avec $\lambda$ réelle et $x$ réel non nul, Q35 donne $\lambda\|x\|^2>0$. Donc **toute valeur propre réelle est strictement positive**.

### Q37
#### Solution
**II.E.4)** La matrice est réelle : ses valeurs propres non réelles se regroupent, avec leurs multiplicités, par couples conjugués de produit $|\lambda|^2>0$. Les valeurs propres réelles sont strictement positives par Q36. Leur produit total vérifie donc
$$\boxed{\det(N'^\top AN')>0}$$

### Q38
#### Solution
**II.E.5)** Pour $1\leq p\leq n-1$, Q34 et Q37 excluent la $F$-singularité. Pour $F=E_n$, Q4 et Q13 donnent la même conclusion. Ainsi **$A$ est $F$-régulière pour tout sous-espace non nul $F$ de $E_n$**.

## Partie III — Matrices positivement stables

### III.A — Exemples

### Q39
#### Solution
**III.A.1)** Les deux racines de $\chi_A$ ont pour somme $\operatorname{tr}A$ et pour produit $\det A$. Si elles sont réelles, elles sont toutes deux strictement positives si et seulement si leur somme et leur produit le sont. Si elles sont non réelles, elles sont conjuguées : le produit est strictement positif et la somme est le double de leur partie réelle. Dans les deux cas,
$$\boxed{A\text{ positivement stable}\ \Longleftrightarrow\ \operatorname{tr}A>0\ \text{et}\ \det A>0}$$

### Q40
#### Solution
**III.A.2.a)** **Non.** Prenons
$$A=\begin{pmatrix}1&3\\0&1\end{pmatrix}$$
et $B=A^\top$. Toutes leurs valeurs propres valent $1$, mais $A+B$ a pour diagonale $(2,2)$ et coefficients hors diagonale $3$. Son déterminant vaut $-5$.

### Q41
#### Solution
**III.A.2.b)** Soit $\nu$ une valeur propre complexe de $A+B$. Son espace propre est stable par $A$, qui commute avec $A+B$. Sur cet espace complexe non nul, $A$ admet un vecteur propre $x$ de valeur propre $\lambda$. Alors $Bx=(\nu-\lambda)x$. Ainsi $\nu$ est somme d’une valeur propre de $A$ et d’une valeur propre de $B$, toutes deux de partie réelle strictement positive. Donc **$A+B$ est positivement stable**.

### Q42
#### Solution
**III.A.3.a)** Notons $X^*=\overline X^\top$. Pour $X=Y+iZ$, le développement donne
$$\Re(X^*AX)=Y^\top A_sY+Z^\top A_sZ.$$
Si $X\ne0$, l’un au moins des vecteurs réels $Y,Z$ est non nul. **La partie réelle est donc strictement positive.**

### Q43
#### Solution
**III.A.3.b)** Pour un vecteur propre complexe $X$ associé à $\lambda$, on a $X^*AX=\lambda X^*X$. Comme $X^*X>0$, Q42 implique $\Re\lambda>0$. Donc **$A$ est positivement stable**.

### Q44
#### Solution
**III.A.4)** La matrice $A$ de Q40 est positivement stable, mais $A_s$ a pour valeurs propres $1+3/2$ et $1-3/2$. **Sa partie symétrique n’est pas définie positive.**

### III.B — Exponentielle de matrice

### Q45
#### Solution
**III.B.1)** Le facteur intégrant $e^{\lambda t}$ donne
$$u(t)=e^{-\lambda t}u(0)+\int_0^t e^{-\lambda(t-s)}v(s)\,ds.$$
Avec $a=\Re\lambda>0$ et $M=\sup_{s\geq0}|v(s)|$, il en résulte
$$|u(t)|\leq e^{-at}|u(0)|+\frac{M}{a}(1-e^{-at}).$$
Donc **$u$ est bornée sur $\mathbb R_+$**.

### Q46
#### Solution
**III.B.2)** La ligne d’indice $j$ s’écrit
$$u_j'+T_{jj}u_j=-\sum_{k>j}T_{jk}u_k.$$
Pour $j=n$, le second membre est nul. Puis, si les $u_k$ pour $k>j$ sont bornées, le second membre est borné. Comme $\Re T_{jj}>0$, Q45 conclut à chaque étape. **Toutes les composantes sont bornées**, par récurrence descendante.

### Q47
#### Solution
**III.B.3)** Trigonalisons $A-\alpha I_n=PTP^{-1}$ sur $\mathbb C$. Les coefficients diagonaux de $T$ ont une partie réelle strictement positive. Chaque colonne de $\exp(-tT)$ résout $U'+TU=0$, donc est bornée par Q46. Comme
$$e^{\alpha t}\exp(-tA)=P\exp(-tT)P^{-1},$$
**la fonction matricielle demandée est bornée**. En particulier, pour une constante $C_\alpha$,
$$\boxed{\|\exp(-tA)\|_2\leq C_\alpha e^{-\alpha t}\qquad(t\geq0)}$$

### III.C — Une caractérisation des matrices positivement stables

### Q48
#### Solution
**III.C.1)** Considérons une valeur propre complexe $\nu$ de $\Phi$ et une matrice propre $M\ne0$ dans $\mathcal M_n(\mathbb C)$. Posons $E(t)=\exp(-tA)$ et $G(t)=E(t)^\top M E(t)$. On a
$$G'(t)=-E(t)^\top\Phi(M)E(t)=-\nu G(t).$$
Ainsi $G(t)=e^{-\nu t}M$. Or Q47 donne $E(t)\to0$, donc $G(t)\to0$. Comme $M\ne0$, cela impose $\Re\nu>0$. **$\Phi$ est positivement stable**, indépendamment de la base.

### Q49
#### Solution
**III.C.2.a)** Par Q48, $0$ n’est pas valeur propre de $\Phi$. Cet endomorphisme réel en dimension finie est bijectif. **$B=\Phi^{-1}(I_n)$ est l’unique solution réelle.**

### Q50
#### Solution
**III.C.2.b)** En transposant l’équation, on obtient $\Phi(B^\top)=I_n$. Par unicité, **$B=B^\top$**. Il s’ensuit que $(BA)_s=I_n/2$. D’après Q7, $\det(BA)\geq 2^{-n}$. Or $\det A>0$ : ses valeurs propres réelles sont strictement positives et les autres se groupent par paires conjuguées. Ainsi **$\det B>0$**.

### Q51
#### Solution
**III.C.3.a)** Avec $E(t)=\exp(-tA)$, on a $V(t)=E(t)^\top E(t)$. Cette matrice est symétrique et $x^\top V(t)x=\|E(t)x\|^2>0$ pour $x\ne0$, car $E(t)$ est inversible. Pour $t>0$,
$$x^\top W(t)x=\int_0^t\|E(s)x\|^2\,ds>0\qquad(x\ne0).$$
Ainsi **$V(t)$ est symétrique définie positive pour tout réel $t$, et $W(t)$ l’est pour $t>0$**.

### Q52
#### Solution
**III.C.3.b)** En dérivant le produit, on obtient $V'=-A^\top V-VA$. En intégrant de $0$ à $t$ et en utilisant $V(0)=I_n$, il vient
$$\boxed{A^\top W(t)+W(t)A=I_n-V(t)}$$

### Q53
#### Solution
**III.C.3.c)** Par Q47, $\|V(t)\|_2\leq C_\alpha^2 e^{-2\alpha t}$ sur $\mathbb R_+$. Ainsi $V(t)\to0$ et $W(t)$ converge vers $W_\infty=\int_0^\infty V(s)\,ds$. Par continuité de $\Phi$, Q52 donne $\Phi(W_\infty)=I_n$. D’après Q49,
$$\boxed{B=\int_0^\infty \exp(-sA^\top)\exp(-sA)\,ds}$$
Pour $x\ne0$, $x^\top Bx$ est l’intégrale de $\|\exp(-sA)x\|^2$, fonction continue positive, strictement positive en $0$. Donc **$B$ est définie positive**.

## Bilan

La condition $A_s\in\mathcal S_n^{++}(\mathbb R)$ entraîne la régularité sur tout sous-espace non nul et la stabilité positive. Cette dernière, moins restrictive, équivaut à l’existence de $B$ symétrique définie positive telle que $A^\top B+BA=I_n$ : le sens direct vient de Q53 ; réciproquement, sur un vecteur propre complexe $X$ de $A$, cette équation donne $2\Re(\lambda)\,X^*BX=X^*X$, d’où $\Re(\lambda)>0$.
