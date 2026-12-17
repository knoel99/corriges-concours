# Centrale-Supélec MP — Maths 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Ses 37 questions étudient les endomorphismes cycliques sur $\mathbb K=\mathbb R$ ou $\mathbb C$. Les matrices compagnons conduisent à une preuve du théorème de Cayley-Hamilton, puis à des critères de cyclicité. La décomposition de Frobenius permet ensuite de relier cyclicité et commutant. La dernière partie impose que la base cyclique soit orthonormale dans un espace euclidien.

## Partie I — Matrices compagnons et endomorphismes cycliques

### I.A

Soit $M\in\mathcal M_n(\mathbb K)$.

### Q1
#### Solution

La transposition conserve le déterminant et $(XI_n-M)^\top=XI_n-M^\top$. Ainsi $\chi_{M^\top}=\chi_M$. En prenant les racines dans $\mathbb K$, on obtient
$$\boxed{\operatorname{sp}(M^\top)=\operatorname{sp}(M)}$$

### Q2
#### Solution

Si $M=PDP^{-1}$ avec $D$ diagonale, alors
$$M^\top=(P^{-1})^\top D P^\top.$$
C'est une diagonalisation puisque $(P^{-1})^\top$ est l'inverse de $P^\top$. La réciproque s'obtient en transposant à nouveau. **Les deux matrices sont donc simultanément diagonalisables au sens où l'une est diagonalisable si et seulement si l'autre l'est.**

### I.B — Matrices compagnons

### Q3
#### Solution

Dans $XI_n-C_Q$, effectuons l'opération
$$L_1\leftarrow L_1+XL_2+\cdots+X^{n-1}L_n.$$
Elle ne change pas le déterminant. Pour $j<n$, la colonne $j$ initiale est $Xe_j-e_{j+1}$ dans la base canonique : son premier coefficient après l'opération est nul. Dans la dernière colonne, le nouveau premier coefficient est $Q(X)$.

Le mineur obtenu en supprimant la première ligne et la dernière colonne est triangulaire supérieur, de diagonale $-1$. En développant suivant la première ligne, le signe du cofacteur $(-1)^{1+n}$ compense le signe $(-1)^{n-1}$ du mineur. Ainsi
$$\boxed{\chi_{C_Q}=Q}$$

### Q4
#### Solution

Pour $z=(z_1,\ldots,z_n)^\top$, les $n-1$ premières lignes de $C_Q^\top z=\lambda z$ donnent $z_{i+1}=\lambda z_i$. Le vecteur $z$ est donc proportionnel à
$$u_\lambda=(1,\lambda,\ldots,\lambda^{n-1})^\top.$$
La dernière ligne se réduit à $Q(\lambda)z_1=0$, vérifiée car $\lambda$ est racine de $Q$ d'après Q1 et Q3. **Le sous-espace propre est de dimension $1$, de base $(u_\lambda)$.**

### I.C — Endomorphismes cycliques

### Q5
#### Solution

Soit $x_0$ cyclique et posons $e_j=f^{j-1}(x_0)$ pour $1\le j\le n$. Dans cette base, $f(e_j)=e_{j+1}$ pour $j<n$. Écrivons
$$f(e_n)=-\sum_{i=0}^{n-1}a_i e_{i+1}.$$
La matrice de $f$ est $C_Q$, où $Q=X^n+\sum_{i=0}^{n-1}a_iX^i$.

Réciproquement, si la matrice de $f$ dans une base $(e_1,\ldots,e_n)$ est $C_Q$, ses premières colonnes donnent $f^{j-1}(e_1)=e_j$ pour tout $j$. **Le premier vecteur de cette base est cyclique**, ce qui établit l'équivalence.

### Q6
#### Solution

Par Q5 et Q3, $f$ a pour matrice $C_{\chi_f}$ dans une base. Par Q2, elle est diagonalisable si et seulement si sa transposée l'est. Or, d'après Q4, chaque espace propre de cette transposée est de dimension $1$. La somme directe de ses espaces propres est donc de dimension égale au nombre de racines distinctes de $\chi_f$ dans $\mathbb K$. Elle est de dimension $n$ si et seulement si ce polynôme de degré $n$ a $n$ telles racines. Ainsi **$f$ est diagonalisable si et seulement si $\chi_f$ est scindé à racines simples sur $\mathbb K$.**

### Q7
#### Solution

En évaluant une relation linéaire entre $\mathrm{Id}_E,f,\ldots,f^{n-1}$ en un vecteur cyclique $x_0$, on obtient une relation entre les vecteurs d'une base. Tous les coefficients sont nuls : **la famille d'endomorphismes est libre**.

Le polynôme unitaire $Q$ construit en Q5 vérifie $Q(f)(x_0)=0$. Comme $Q(f)$ commute avec $f$, il annule tous les $f^j(x_0)$ et donc tout $E$. Il n'existe aucun polynôme annulateur non nul de degré inférieur à $n$, par la liberté précédente. Par Q3, on a donc $\pi_f=\chi_f=Q$, en particulier
$$\boxed{\deg\pi_f=n}$$

### I.D — Application à une démonstration du théorème de Cayley-Hamilton

### Q8
#### Solution

La famille $(x)$ est libre car $x\ne0$, tandis que la famille des $n+1$ premiers itérés est liée. Soit $p$ le plus petit indice tel que $(x,f(x),\ldots,f^p(x))$ soit liée. Alors $1\le p\le n$ et les $p$ premiers vecteurs sont libres. Dans une relation non triviale, le coefficient de $f^p(x)$ est donc non nul. En divisant par lui, on obtient
$$\boxed{f^p(x)+\sum_{j=0}^{p-1}\alpha_j f^j(x)=0}$$

### Q9
#### Solution

Notons $V_x=\operatorname{Vect}(x,\ldots,f^{p-1}(x))$. L'image de chacun des $p-1$ premiers générateurs est le générateur suivant. L'image du dernier est $f^p(x)$, qui appartient à $V_x$ par Q8. **Le sous-espace $V_x$ est stable par $f$.**

### Q10
#### Solution

Posons $P_x=X^p+\sum_{j=0}^{p-1}\alpha_jX^j$. Dans la base de Q8, la restriction de $f$ à $V_x$ a pour matrice $C_{P_x}$. Si $p<n$, complétons cette base en une base de $E$. La stabilité de $V_x$ donne pour matrice de $f$
$$\begin{pmatrix}C_{P_x}&A\\0&B\end{pmatrix}.$$
Le déterminant par blocs et Q3 donnent $\chi_f=P_x\chi_B$. Si $p=n$, on a directement $\chi_f=P_x$. Dans tous les cas,
$$\boxed{P_x\mid\chi_f}$$

### Q11
#### Solution

Pour chaque $x\ne0$, écrivons $\chi_f=H_x P_x$ selon Q10. Alors
$$\chi_f(f)(x)=H_x(f)\bigl(P_x(f)(x)\bigr)=0$$
par Q8. L'égalité vaut aussi pour le vecteur nul. Ainsi
$$\boxed{\chi_f(f)=0_{\mathcal L(E)}}$$

## Partie II — Étude des endomorphismes cycliques

### II.A — Endomorphismes cycliques nilpotents

### Q12
#### Solution

Par définition de l'indice de nilpotence $r$, il existe $v$ tel que $f^{r-1}(v)\ne0$. Les vecteurs $v,f(v),\ldots,f^{r-1}(v)$ sont libres : dans une relation non triviale, si $s$ est le premier indice de coefficient $c_s\ne0$, l'application de $f^{r-1-s}$ donnerait $c_s f^{r-1}(v)=0$. En particulier, $r\le n$.

Si $f$ est cyclique, un vecteur cyclique $x_0$ vérifie $f^{n-1}(x_0)\ne0$, donc $r\ge n$. Réciproquement, si $r=n$, la famille libre construite avec $v$ est une base, et $f^n(v)=0$. Ainsi
$$\boxed{f\text{ cyclique}\ \Longleftrightarrow\ r=n}$$
La matrice compagnon est **$C_{X^n}$**, avec des $1$ sur la sous-diagonale et des zéros partout ailleurs.

### II.B

On travaille sur $\mathbb C$ et on suppose $(\mathrm{Id}_E,f,\ldots,f^{n-1})$ libre. On note $P_k=(X-\lambda_k)^{m_k}$ et $F_k=\ker P_k(f)$.

### Q13
#### Solution

L'endomorphisme $f$ commute avec $P_k(f)$, donc en stabilise le noyau. Les $P_k$ sont premiers entre eux deux à deux et leur produit est $\chi_f$. Par le lemme de décomposition des noyaux, puis par Q11,
$$\boxed{E=\bigoplus_{k=1}^p F_k}$$
puisque $\ker\chi_f(f)=E$.

### Q14
#### Solution

Sur $F_k$, la puissance $\varphi_k^{m_k}$ est la restriction de $P_k(f)$, donc est nulle par définition de $F_k$. Ainsi **$\varphi_k$ est nilpotent**, d'indice $\nu_k\le m_k$.

### Q15
#### Solution

Comme $F_k$ contient le sous-espace propre associé à $\lambda_k$, il est non nul. Prenons $v_k$ tel que $\varphi_k^{\nu_k-1}(v_k)\ne0$. L'argument de Q12 fournit dans $F_k$ une famille libre de $\nu_k$ itérés de $v_k$. Ainsi
$$\boxed{\nu_k\le\dim F_k}$$

### Q16
#### Solution

Soit $A=\prod_{k=1}^p(X-\lambda_k)^{\nu_k}$. Sur chaque $F_k$, un facteur de $A(f)$ est nul en restriction. Les facteurs commutent, donc $A(f)$ annule chaque $F_k$, et Q13 donne $A(f)=0$. La liberté supposée interdit un annulateur non nul de degré strictement inférieur à $n$.

Ainsi $\sum_k\nu_k\ge n$. Or $\nu_k\le m_k$ et $\sum_k m_k=n$. Toutes les inégalités terme à terme sont des égalités :
$$\boxed{\nu_k=m_k\quad(1\le k\le p)}$$

### Q17
#### Solution

Par Q15 et Q16, $\dim F_k\ge m_k$. La somme des dimensions vaut $n$ par Q13, soit exactement $\sum_k m_k$. D'où **$\dim F_k=m_k$** pour tout $k$.

Choisissons $v_k$ tel que $\varphi_k^{m_k-1}(v_k)\ne0$. Par Q12, les $m_k$ itérés de $v_k$ d'ordres $0$ à $m_k-1$ par $\varphi_k$ forment une base de $F_k$. Dans cette base, $f|_{F_k}$ a pour matrice
$$J_k=\lambda_k I_{m_k}+C_{X^{m_k}}.$$
Elle porte $\lambda_k$ sur la diagonale, $1$ sur la sous-diagonale et $0$ ailleurs. En concaténant ces bases, on obtient **la matrice diagonale par blocs $\operatorname{diag}(J_1,\ldots,J_p)$**.

### Q18
#### Solution

Le vecteur $x_0$ est la somme des premiers vecteurs $v_k$ des bases précédentes. Comme $Q(f)$ stabilise chaque $F_k$, la somme directe donne
$$Q(f)(x_0)=0\ \Longleftrightarrow\ \forall k,\ Q(f)(v_k)=0.$$
Divisons $Q$ par $(X-\lambda_k)^{m_k}$ et écrivons le reste sous la forme $\sum_{j=0}^{m_k-1}b_j(X-\lambda_k)^j$. Alors
$$Q(f)(v_k)=\sum_{j=0}^{m_k-1}b_j\varphi_k^j(v_k).$$
Ces vecteurs formant une base, la nullité équivaut à celle du reste. Les diviseurs imposés étant premiers entre eux deux à deux, **les polynômes cherchés sont exactement les multiples de $\chi_f$**, polynôme nul compris.

### Q19
#### Solution

Une relation entre $x_0,f(x_0),\ldots,f^{n-1}(x_0)$ fournirait un polynôme $Q$ de degré inférieur à $n$ annulant $x_0$ par évaluation en $f$. Par Q18, il est nécessairement nul. Les $n$ itérés sont donc libres et constituent une base. **L'endomorphisme $f$ est cyclique.**

## Partie III — Endomorphismes commutants, décomposition de Frobenius

### Q20
#### Solution

Le commutant est le noyau de l'application linéaire $g\mapsto fg-gf$, donc un sous-espace de $\mathcal L(E)$. Il contient $\mathrm{Id}_E$. Si $g$ et $h$ commutent avec $f$, alors $f(gh)=gfh=(gh)f$. **Le commutant est une sous-algèbre unitaire de $\mathcal L(E)$.**

### III.A — Commutant d'un endomorphisme cyclique

### Q21
#### Solution

Puisque $(f^k(x_0))_{0\le k<n}$ est une base de $E$, les coordonnées de $g(x_0)$ dans cette base sont les uniques scalaires $\lambda_k$ vérifiant
$$\boxed{g(x_0)=\sum_{k=0}^{n-1}\lambda_k f^k(x_0)}$$

### Q22
#### Solution

Posons $R=\sum_{k=0}^{n-1}\lambda_kX^k$. Pour tout $0\le j<n$, on a
$$\begin{aligned}
g(f^j(x_0))&=f^j(g(x_0))\\
&=f^j(R(f)(x_0))\\
&=R(f)(f^j(x_0)).
\end{aligned}$$
L'égalité sur la base cyclique donne **$g=R(f)\in\mathbb K[f]$**.

### Q23
#### Solution

Q22 fournit le polynôme de degré au plus $n-1$ dans le sens direct. Réciproquement, tout polynôme en $f$ commute avec $f$. Ainsi
$$\boxed{g\in\mathcal C(f)\ \Longleftrightarrow\ \exists R\in\mathbb K_{n-1}[X],\ g=R(f)}$$
Ce représentant est unique par Q7.

### III.B — Décomposition de Frobenius

### Q24
#### Solution

Soit $U=\bigcup_i F_i$, supposé vectoriel. Extrayons un recouvrement de $U$ de cardinal minimal et renumérot ons ses membres $F_1,\ldots,F_s$. Si $s>1$, il existe $a\in F_1$ n'appartenant à aucun autre membre, ainsi que $b\in U\setminus F_1$.

La droite des $b+ta$, pour $t\in\mathbb K$, est dans $U$ et ne rencontre pas $F_1$. Chacun des autres membres contient au plus un point de cette droite : la différence de deux points distincts donnerait un multiple non nul de $a$ dans ce membre. Ceci contredit l'infinitude de $\mathbb K$. Ainsi $s=1$ : **l'un des $F_i$ est égal à $U$ et contient tous les autres.**

### Q25
#### Solution

Pour $x\ne0$, l'ensemble $I_x$ est un idéal : il est stable par différence et par multiplication par tout polynôme. Il contient $\pi_f$. Son générateur unitaire $\pi_{f,x}$ divise donc $\pi_f$. Il n'y a qu'un nombre fini de tels générateurs, car un polynôme non nul n'a qu'un nombre fini de diviseurs unitaires.

Les noyaux des $\pi_{f,x}(f)$ recouvrent $E$, puisque chacun contient $x$ et que tous contiennent $0$. Par Q24, l'un d'eux est $E$, pour un certain $x_1\ne0$. Alors $\pi_{f,x_1}$ annule $f$ et est divisible par $\pi_f$. Ces polynômes unitaires sont donc égaux. Aucune relation non triviale de degré inférieur à $d=\deg\pi_f$ ne peut annuler $x_1$. Ainsi **$(x_1,f(x_1),\ldots,f^{d-1}(x_1))$ est libre**.

### Q26
#### Solution

Divisons un polynôme $P$ par $\pi_f$. Son reste $R$ vérifie $\deg R<d$ s'il n'est pas nul, et $P(f)=R(f)$. Ainsi $P(f)(x_1)\in E_1$. Réciproquement, toute combinaison des $e_j$ est de cette forme. Par conséquent
$$\boxed{E_1=\{P(f)(x_1)\mid P\in\mathbb K[X]\}}$$
Cet espace est stable car l'image de $P(f)(x_1)$ par $f$ est $(XP)(f)(x_1)$.

### Q27
#### Solution

Les itérés de $x_1$ par $\psi_1=f|_{E_1}$, d'ordres $0$ à $d-1$, sont exactement $e_1,\ldots,e_d$. Ils forment une base de $E_1$. **L'endomorphisme $\psi_1$ est cyclique.**

### Q28
#### Solution

Le sous-espace $F$ est l'intersection des noyaux des formes $\Phi\circ f^i$ pour $i\ge0$. Si $x\in F$, alors $\Phi(f^i(f(x)))=\Phi(f^{i+1}(x))=0$ pour tout $i\ge0$. Ainsi **$F$ est stable**.

Soit $z=\sum_{j=1}^s c_j e_j$ un vecteur non nul de $E_1$, avec $c_s\ne0$ et $s\le d$. Comme $f^{d-s}(e_j)=e_{j+d-s}$ pour $j\le s$, on obtient $\Phi(f^{d-s}(z))=c_s\ne0$. Donc $z\notin F$, ce qui prouve
$$\boxed{E_1\cap F=\{0\}}$$

### Q29
#### Solution

L'indice $d-s$ utilisé en Q28 est compris entre $0$ et $d-1$. Ainsi $\Psi(z)\ne0$ pour tout $z\in E_1\setminus\{0\}$. La restriction de $\Psi$ à $E_1$ est injective entre deux espaces de dimension $d$. **C'est un isomorphisme de $E_1$ sur $\mathbb K^d$.**

### Q30
#### Solution

On a $F\subset\ker\Psi$. Réciproquement, par division de $X^i$ par $\pi_f$, toute puissance $f^i$ est combinaison de $\mathrm{Id}_E,f,\ldots,f^{d-1}$. Si $\Psi(x)=0$, la linéarité de $\Phi$ donne donc $\Phi(f^i(x))=0$ pour tout $i$. Ainsi $F=\ker\Psi$.

Pour $x\in E$, Q29 donne $y\in E_1$ tel que $\Psi(y)=\Psi(x)$. Alors $x-y\in F$. Avec Q28, il vient
$$\boxed{E=E_1\oplus F}$$

### Q31
#### Solution

Le polynôme minimal de $\psi_1$ est $\pi_f$ : il divise $\pi_f$ par restriction et doit être multiple de $\pi_{f,x_1}=\pi_f$ puisqu'il annule $x_1$.

Si $F\ne\{0\}$, appliquons Q25 à Q30 à $f|_F$. On extrait de $F$ un sous-espace cyclique $E_2$ dont la restriction a pour polynôme minimal $\pi_{f|_F}$, avec un supplémentaire stable dans $F$. Or $\pi_{f|_F}$ divise $\pi_f$. On itère sur le supplémentaire restant ; à chaque étape sa dimension diminue strictement, puisque le bloc extrait est non nul. En dimension $1$, l'espace est lui-même cyclique.

On obtient ainsi **$E=E_1\oplus\cdots\oplus E_r$**, avec tous les $E_i$ stables et toutes les restrictions $\psi_i$ cycliques. Le polynôme $P_i$ de chaque bloc est le polynôme minimal de la restriction au reste avant extraction. Le reste suivant étant stable et inclus dans le précédent,
$$\boxed{P_{i+1}\mid P_i\quad(1\le i<r)}$$
Les bases cycliques réunies donnent des blocs compagnons $C_{P_i}$ par Q5 et Q7.

### III.C — Commutant d'un endomorphisme quelconque

### Q32
#### Solution

Posons $d_i=\dim E_i$ dans la décomposition de Q31. Pour chaque $i$, choisissons $R_i\in\mathbb K_{d_i-1}[X]$. L'endomorphisme agissant par $R_i(\psi_i)$ sur chaque $E_i$ commute avec $f$, bloc par bloc. L'application linéaire du produit des $\mathbb K_{d_i-1}[X]$ dans $\mathcal C(f)$ ainsi définie est injective : si l'endomorphisme est nul, chaque $R_i(\psi_i)$ est nul, donc chaque $R_i$ est nul par Q7. La dimension de l'espace de départ vaut $\sum_i d_i=n$. Ainsi
$$\boxed{\dim\mathcal C(f)\ge n}$$

### Q33
#### Solution

La division par $\pi_f$ et la minimalité de son degré montrent que $(\mathrm{Id}_E,f,\ldots,f^{d-1})$ est une base de $\mathbb K[f]$. Si $\mathcal C(f)=\mathbb K[f]$, Q32 donne $d\ge n$. Par Cayley-Hamilton, $\pi_f$ divise $\chi_f$, donc $d\le n$. On a $d=n$, et la famille libre de Q25 est alors une base de $E$. **L'endomorphisme $f$ est cyclique.**

## Partie IV — Endomorphismes orthocycliques

L'espace $E$ est désormais euclidien réel.

### IV.A — Isométries vectorielles orthocycliques

### Q34
#### Solution

Le théorème de réduction des isométries réelles fournit une base orthonormale donnant des blocs $(1)$, $(-1)$ et des rotations planes
$$R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}.$$
On peut imposer $0<\theta<\pi$ pour les blocs non scalaires, car changer l'orientation de la base du plan change $\theta$ en $-\theta$. Le polynôme caractéristique est alors
$$(X-1)^a(X+1)^b\prod_j(X^2-2\cos\theta_j\,X+1).$$
Les facteurs quadratiques sont irréductibles sur $\mathbb R$, et chacun détermine son angle dans $(0,\pi)$. L'unicité de la factorisation détermine $a,b$ et les angles avec répétitions. Pour $f$ et $f'$ de même polynôme caractéristique, il suffit d'ordonner les blocs de la même façon : **les matrices obtenues dans les deux bases orthonormales sont égales.**

### Q35
#### Solution

Si $f$ a pour matrice $C_Q$ dans une base orthonormale, ses colonnes sont orthonormales. Les $n-1$ premières sont les vecteurs canoniques $e_2,\ldots,e_n$. La dernière est donc $e_1$ ou $-e_1$. Par Q3, $\chi_f=Q$ est de la forme $X^n-1$ ou $X^n+1$.

Réciproquement, pour chacun de ces polynômes, $C_{\chi_f}$ est orthogonale : ses colonnes sont celles d'une base canonique permutée et éventuellement signée. Elle représente, en base orthonormale, une isométrie $h$ de polynôme caractéristique $\chi_f$. Par Q34, $f$ et $h$ sont conjuguées par une isométrie ; celle-ci transporte la base compagnon de $h$ en une base orthonormale compagnon de $f$. Ainsi
$$\boxed{f\text{ orthocyclique}\ \Longleftrightarrow\ \chi_f\in\{X^n-1,X^n+1\}}$$

### IV.B — Endomorphismes nilpotents orthocycliques

### Q36
#### Solution

Posons $K_j=\ker f^j$. De $K_0=\{0\}$ jusqu'à $K_r=E$, complétons successivement une base orthonormale de $K_{j-1}$ en une base orthonormale de $K_j$. Comme $f(K_j)\subset K_{j-1}$, l'image de chaque nouveau vecteur est combinaison des vecteurs précédents. La matrice ainsi obtenue est strictement triangulaire supérieure. **En renversant l'ordre de la base orthonormale, on obtient une matrice strictement triangulaire inférieure.**

### Q37
#### Solution

Par Q36, $\chi_f=X^n$. Si $f$ est orthocyclique, sa matrice compagnon est donc $C_{X^n}$ par Q3. Dans la base orthonormale correspondante, $f(e_j)=e_{j+1}$ pour $j<n$ et $f(e_n)=0$. Ainsi $f$ est de rang $n-1$, de noyau $\mathbb R e_n$, et envoie la base orthonormale $(e_1,\ldots,e_{n-1})$ de $(\ker f)^\perp$ sur une famille orthonormale. Il y conserve donc le produit scalaire.

Réciproquement, supposons les deux conditions vérifiées. Prenons une base orthonormale $(b_1,\ldots,b_n)$ comme en Q36. On a $f(b_n)=0$ et, par le rang, $\ker f=\mathbb R b_n$. Les $f(b_j)$ pour $j<n$ sont donc orthonormés. Par triangularité,
$$f(b_j)\in\operatorname{Vect}(b_{j+1},\ldots,b_n).$$
Ainsi $f(b_{n-1})=\pm b_n$. Par récurrence descendante, si les images suivantes sont les $b_{j+2},\ldots,b_n$ à des signes près, $f(b_j)$ leur est orthogonal et appartient à l'espace ci-dessus. Étant unitaire, il vaut $\pm b_{j+1}$.

Posons $e_1=b_1$ puis $e_{j+1}=f(e_j)$ pour $j<n$. Chaque $e_j$ vaut $\pm b_j$ : la base est orthonormale et donne exactement la matrice $C_{X^n}$. **Le rang $n-1$ et la conservation du produit scalaire sur $(\ker f)^\perp$ caractérisent donc l'orthocyclicité de $f$ nilpotent.**

## Bilan

Sur $\mathbb R$ comme sur $\mathbb C$, la cyclicité équivaut à $\pi_f=\chi_f$, ou encore à $\mathcal C(f)=\mathbb K[f]$. Dans le cas général, les sous-espaces cycliques de Frobenius fournissent une base par blocs compagnons. En base orthonormale, les contraintes supplémentaires se lisent sur les colonnes du compagnon : fermeture de la chaîne à un signe près pour une isométrie, décalage à dernière colonne nulle pour un nilpotent orthocyclique.
