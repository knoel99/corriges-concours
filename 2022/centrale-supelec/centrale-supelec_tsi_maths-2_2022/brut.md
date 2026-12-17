# Centrale-Supélec TSI — Maths 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9ad27fdda937514d38fa1f35ef77ae63caa67f48#diff-81779fa4c1fba01f8947ba3310881e610c78c76587858c5a940d283413c1ff3b) |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Les 43 questions relient les coefficients de Fourier d'un signal continu, la diagonalisation des matrices circulantes et la transformée de Fourier discrète (TFD). Les deux dernières parties établissent un algorithme rapide pour les tailles puissances de deux, puis l'appliquent à la convolution circulaire. On note $\omega=e^{2i\pi/N}$.

## Partie I — Première partie

### I.A — Calculs préliminaires

### Q1
#### Solution

Si $z^N=1$, alors $|z|^N=1$, donc $|z|=1$. En écrivant $z=e^{i\theta}$, la condition devient $N\theta\in 2\pi\mathbb Z$. Les angles obtenus pour les indices de $0$ à $N-1$ sont distincts modulo $2\pi$. L'ensemble des solutions est donc

$$\boxed{\{\omega^k:0\leq k\leq N-1\}}$$

### Q2
#### Solution

Pour $j\in\mathbb Z$, l'égalité $e^{2i\pi j/N}=1$ équivaut à $j/N\in\mathbb Z$. L'ensemble demandé est **$N\mathbb Z$**.

### Q3
#### Solution

Le produit de $\omega^k$ par son conjugué vaut $|\omega^k|^2=1$. Ainsi, pour tout $k\in\mathbb N$,

$$\boxed{\begin{aligned}
\frac{1}{\omega^k}&=\overline{\omega^k}\\
&=\bar\omega^{\,k}
\end{aligned}}$$

### Q4
#### Solution

Si $q=1$, la somme des $N$ termes vaut **$N$**. Si $q\ne 1$, la différence entre la somme et son produit par $q$ est $1-q^N$, par télescopage. Ainsi

$$\boxed{\sum_{n=0}^{N-1}q^n=\frac{1-q^N}{1-q}\quad(q\ne 1)}$$

### Q5
#### Solution

Pour $r=0$, la somme vaut **$N$**. Pour $1\leq r\leq N-1$, comme pour $-(N-1)\leq r\leq-1$, la raison $\omega^r$ est distincte de $1$ par Q2, mais sa puissance $N$ vaut $1$. Par Q4, **la somme est nulle dans chacun de ces deux cas**. Plus généralement, elle vaut $N$ si $N$ divise $r$, et $0$ sinon.

### I.B — Comportement asymptotique des coefficients de Fourier

### Q6
#### Solution

Pour $k>0$, développer $e^{-ikt}$ en $\cos(kt)-i\sin(kt)$ donne, après intégration contre $f/(2\pi)$, le nombre $(a_k(f)-ib_k(f))/2$. Pour l'indice $-k$, le signe du sinus change et l'on trouve $(a_k(f)+ib_k(f))/2$. Enfin, pour $k=0$, l'intégrale normalisée vaut $a_0(f)$. Ainsi

$$\boxed{c_k(f)=\frac{1}{2\pi}\int_0^{2\pi}f(t)e^{-ikt}\,dt\qquad(k\in\mathbb Z)}$$

### Q7
#### Solution

Pour $f$ réelle, continue et $2\pi$-périodique, le théorème de Parseval affirme la convergence de la série ci-dessous et l'égalité

$$\boxed{\frac{1}{2\pi}\int_0^{2\pi}|f(t)|^2\,dt
=a_0(f)^2+\frac12\sum_{k=1}^{\infty}\bigl(a_k(f)^2+b_k(f)^2\bigr)}$$

### Q8
#### Solution

Les coefficients trigonométriques étant réels, on obtient, pour $k\geq1$,

$$\boxed{|c_{\pm k}(f)|^2=\frac{a_k(f)^2+b_k(f)^2}{4}}$$

Par Parseval, le terme général $a_k(f)^2+b_k(f)^2$ d'une série convergente tend vers zéro. Les deux modules tendent donc vers zéro : **$c_k(f)$ et $c_{-k}(f)$ tendent vers $0$ lorsque $k\to+\infty$.**

### Q9
#### Solution

En dérivant $f(t+2\pi)=f(t)$, on obtient la $2\pi$-périodicité de $f'$. De plus, $f'$ est continue puisque $f$ est de classe $C^1$. Les produits de $f'$ par $t\mapsto\cos(kt)$ et $t\mapsto\sin(kt)$ sont continus sur $[0,2\pi]$ : **les intégrales définissant $a_k(f')$ et $b_k(f')$ existent.**

### Q10
#### Solution

Fixons $k\geq1$. La fonction $f$ ainsi que le cosinus et le sinus de $kt$ sont de classe $C^1$. Les intégrations par parties donnent

$$\begin{aligned}
\pi a_k(f')&=[f(t)\cos(kt)]_0^{2\pi}+k\int_0^{2\pi}f(t)\sin(kt)\,dt,\\
\pi b_k(f')&=[f(t)\sin(kt)]_0^{2\pi}-k\int_0^{2\pi}f(t)\cos(kt)\,dt.
\end{aligned}$$

Le premier crochet est nul par périodicité de $f$, le second par annulation du sinus aux bornes. Ainsi **$a_k(f')=kb_k(f)$ et $b_k(f')=-ka_k(f)$.** En formant le coefficient exponentiel d'indice $k$, on trouve $c_k(f')=ikc_k(f)$. La conjugaison donne la relation à l'indice $-k$, puisque les fonctions sont réelles. Finalement,

$$\boxed{c_k(f')=ikc_k(f)\qquad(k\in\mathbb Z^*)}$$

### Q11
#### Solution

Par Q9, Q8 s'applique à $f'$. Par Q10, $k|c_{\pm k}(f)|=|c_{\pm k}(f')|$ pour $k\geq1$. Le membre de droite tend vers zéro, donc

$$\boxed{|c_{\pm k}(f)|=o(1/k)\quad(k\to+\infty)}$$

## Partie II — Diagonalisation des matrices circulantes

### II.A — Étude du cas $N=3$

### Q12
#### Solution

Les colonnes de $G_3$ forment une permutation cyclique de la base canonique orthonormée. Ainsi $G_3^{\mathsf T}G_3=I_3$. En faisant passer la première colonne en dernière position par deux échanges, on obtient $I_3$, d'où $\det G_3=1$. L'application $(x,y,z)\mapsto(y,z,x)$ fixe exactement la droite $D=\mathbb R(1,1,1)$ : c'est une rotation d'axe $D$.

Orientons $D$ par $(1,1,1)$ et prenons $v=(1,-1,0)$, orthogonal à $D$. Son image est $G_3v=(-1,0,1)$. Le produit scalaire $v\cdot G_3v=-1$ et $\|v\|^2=2$ donnent $\cos\theta=-1/2$. Le produit vectoriel $v\times G_3v=(-1,-1,-1)$ est opposé à l'orientation de l'axe. **La rotation a donc pour angle $-2\pi/3$ modulo $2\pi$ autour de l'axe orienté par $(1,1,1)$.**

### Q13
#### Solution

Avec la convention $\chi_A(X)=\det(XI-A)$, le développement suivant la première colonne de $XI_3-G_3$ donne

$$\boxed{\chi_{G_3}(X)=X^3-1}$$

Ses racines sont $1$, $\eta=e^{2i\pi/3}$ et $\eta^2$, toutes simples. Ainsi **$G_3$ est diagonalisable sur $\mathbb C$, mais pas sur $\mathbb R$**, où son polynôme caractéristique n'est pas scindé.

### Q14
#### Solution

Pour $\lambda^3=1$, le vecteur colonne de coordonnées $(1,\lambda,\lambda^2)$ a pour image le vecteur de coordonnées $(\lambda,\lambda^2,1)$, soit son produit par $\lambda$. On peut donc prendre

$$P_3=\begin{pmatrix}
1&1&1\\
1&\eta&\eta^2\\
1&\eta^2&\eta
\end{pmatrix}$$

et $D_3=\operatorname{diag}(1,\eta,\eta^2)$. Les colonnes de $P_3$ sont indépendantes car associées à trois valeurs propres distinctes. Ainsi **$G_3=P_3D_3P_3^{-1}$.**

### Q15
#### Solution

La multiplication par $G_3^2$ effectue deux décalages cycliques. En identifiant les coefficients, on a

$$\boxed{C(a_0,a_1,a_2)=a_0I_3+a_1G_3+a_2G_3^2}$$

En utilisant Q14, on obtient

$$P_3^{-1}C(a_0,a_1,a_2)P_3=a_0I_3+a_1D_3+a_2D_3^2.$$

Le membre de droite est diagonal. **Toute circulante d'ordre trois est donc diagonalisable sur $\mathbb C$.**

### II.B — Étude du cas général

### Q16
#### Solution

Dans la première colonne de $XI_N-G_N$, les seuls termes non nuls sont $X$ en haut et $-1$ en bas. Le mineur du premier est triangulaire de diagonale $X$ ; celui du second est triangulaire de diagonale $-1$. Le développement donne

$$\begin{aligned}
\chi_{G_N}(X)&=X\,X^{N-1}+(-1)(-1)^{N+1}(-1)^{N-1}\\
&=\boxed{X^N-1}.
\end{aligned}$$

### Q17
#### Solution

Par Q1, $\chi_{G_N}$ est scindé en $N$ facteurs linéaires distincts sur $\mathbb C$. **$G_N$ est donc diagonalisable sur $\mathbb C$.**

### Q18
#### Solution

Posons $\lambda=\omega^{k-1}$. Les composantes de $C_k$ sont les puissances de $\lambda$ de $0$ à $N-1$. Le produit par $G_N$ les décale d'un rang vers le haut et place $1=\lambda^N$ en dernière position. Ainsi

$$\boxed{G_NC_k=\omega^{k-1}C_k}$$

Pour $1\leq k<N$, **$\omega^k$ a pour vecteur propre $C_{k+1}$** ; pour $k=N$, **$\omega^N=1$ a pour vecteur propre $C_1$**. Ces colonnes sont non nulles.

### Q19
#### Solution

Les $N$ colonnes sont des vecteurs propres associés aux $N$ valeurs propres distinctes $1,\omega,\ldots,\omega^{N-1}$. Elles forment donc **une famille libre**, puis une base de $\mathbb C^N$. Ainsi **$P_N$ est inversible**.

### Q20
#### Solution

Pour $1\leq r,s\leq N$, la symétrie des coefficients de $P_N$ donne

$$\begin{aligned}
(P_N\overline{P_N})_{rs}&=\sum_{h=0}^{N-1}\omega^{(r-s)h}\\
&=N\delta_{rs},
\end{aligned}$$

par Q5, où $\delta_{rs}$ est le symbole de Kronecker. Donc $P_N\overline{P_N}=NI_N$, et le produit dans l'autre ordre a la même valeur par conjugaison. Ainsi

$$\boxed{P_N^{-1}=\frac{1}{N}\overline{P_N}}$$

Sans conjugaison, le coefficient $(r,s)$ de $P_N^2$ vaut $N$ si $N$ divise $r+s-2$, et zéro sinon.

### Q21
#### Solution

Les colonnes de $G_N$ donnent directement les images :

$$g(e_j)=\begin{cases}
e_N,&j=1,\\
e_{j-1},&2\leq j\leq N.
\end{cases}$$

### Q22
#### Solution

À chaque application de $g$, l'indice diminue d'une unité, avec retour de $1$ à $N$. Pour $1\leq k\leq N-1$, il y a au plus un tel retour. D'où

$$g^k(e_j)=\begin{cases}
e_{j-k},&j>k,\\
e_{N+j-k},&j\leq k.
\end{cases}$$

### Q23
#### Solution

La colonne $j$ de $G_N^k$ porte un unique $1$ à la ligne $i$ telle que $j-i\equiv k\pmod N$. C'est donc la circulante dont la première ligne porte son unique $1$ à la colonne $k+1$ :

$$\boxed{G_N^k=C(\delta_{0k},\delta_{1k},\ldots,\delta_{N-1,k})\qquad(0\leq k<N)}$$

Cette écriture donne bien $I_N$ pour $k=0$.

### Q24
#### Solution

Posons $p(X)=\sum_{m=0}^{N-1}a_mX^m$. Par Q23, $C(a_0,\ldots,a_{N-1})=p(G_N)$. D'après Q18 et Q19, $D=P_N^{-1}G_NP_N$ est la matrice diagonale d'éléments $1,\omega,\ldots,\omega^{N-1}$. Pour $m\geq0$, on a

$$\begin{aligned}
P_N^{-1}G_N^mP_N&=D^m\\
&=\operatorname{diag}\bigl(1,\omega^{m},\ldots,\omega^{(N-1)m}\bigr).
\end{aligned}$$

La combinaison de ces puissances dans $p(D)$ donne la réduite diagonale

$$\boxed{D_C=\operatorname{diag}\bigl(p(1),p(\omega),\ldots,p(\omega^{N-1})\bigr)}$$

**On a $C=P_ND_CP_N^{-1}$** : la matrice de passage $P_N$ contient les vecteurs propres en coordonnées canoniques ; $P_N^{-1}$ transforme les coordonnées canoniques en coordonnées dans cette base propre.

### Q25
#### Solution

Le déterminant est celui de $D_C$, soit le produit des éléments diagonaux :

$$\boxed{\det C(a_0,\ldots,a_{N-1})=\prod_{k=0}^{N-1}\left(\sum_{m=0}^{N-1}a_m\omega^{km}\right)}$$

## Partie III — Discrétisation et transformée de Fourier discrète

### III.A — Approximation des coefficients de Fourier

### Q26
#### Solution

Posons $h=2\pi/N$. Pour toute fonction $F$ continue sur $[0,2\pi]$, le théorème des sommes de Riemann donne

$$h\sum_{n=0}^{N-1}F(nh)\ \longrightarrow\ \int_0^{2\pi}F(t)\,dt.$$

Avec $F=f$, on divise par $2\pi$ et l'on trouve **$a'_0(N)\to a_0$**. Pour $k\geq1$ fixé, on prend successivement $F(t)=f(t)\cos(kt)$ et $F(t)=f(t)\sin(kt)$, toutes deux continues. En divisant par $\pi$, on obtient **$a'_k(N)\to a_k$ et $b'_k(N)\to b_k$.**

### Q27
#### Solution

Les combinaisons linéaires définissant $c'_k(N)$ et $c'_{-k}(N)$ pour $k>0$ passent à la limite par Q26. Pour $k=0$, $c'_0(N)=a'_0(N)$. Ainsi

$$\boxed{\lim_{N\to\infty}c'_k(N)=c_k\qquad(k\in\mathbb Z\text{ fixé})}$$

### III.B — Formule d'inversion

### Q28
#### Solution

L'évaluation directe des $N$ sommes de $N$ termes demande **$N(N-1)$ additions**. À la ligne $k$, par Q2, le facteur $\omega^{-kn}$ vaut $1$ si et seulement si $N\mid kn$.

Soit $p_k$ le plus petit entier positif tel que $N\mid kp_k$ (l'entier $N$ convient). Si $N\mid kn$, le reste $r$ de la division de $n$ par $p_k$ vérifie aussi $N\mid kr$. Il est donc nul par minimalité de $p_k$. Réciproquement, tout multiple de $p_k$ convient. En particulier, $p_k$ divise $N$ et il y a $d_k=N/p_k$ multiples de $p_k$ entre $0$ et $N-1$.

Comme $N\mid kp_k$, l'entier $d_k$ divise $k$. Tout diviseur commun positif $d$ de $k$ et $N$ vérifie $N\mid k(N/d)$. Ainsi $p_k$ divise $N/d$, puis $d$ divise $d_k$. On a donc $d_k=\operatorname{pgcd}(k,N)$, avec $d_0=N$.

Pour des données génériques, le nombre de multiplications comptées et le coût total sont respectivement

$$M_N=\sum_{k=0}^{N-1}(N-d_k),$$

$$\boxed{A_N=N(N-1)+M_N}$$

En particulier, $M_N\leq(N-1)^2$, d'où le majorant usuel **$(N-1)(2N-1)$ opérations**, atteint pour $N$ premier et des données génériques. Pour $N$ composé, d'autres facteurs valent $1$ en dehors de la première ligne et de la première colonne. Si certains $u_n=1$, les multiplications restantes de ces colonnes ne sont pas comptées non plus.

### Q29
#### Solution

Notons $U$ et $\widehat U$ les colonnes des échantillons, rangées par indices croissants. La définition de la TFD s'écrit $\widehat U=\overline{P_N}U$. Par Q20, $U=P_N\widehat U/N$, soit

$$\boxed{u_k=\frac1N\sum_{n=0}^{N-1}\widehat u_n\,e^{2i\pi kn/N}\qquad(0\leq k<N)}$$

### Q30
#### Solution

Puisque $u_n$ est réel et $\omega^N=1$,

$$\begin{aligned}
\widehat u_{N-\ell}&=\sum_{n=0}^{N-1}u_n\omega^{\ell n}\\
&=\boxed{\overline{\widehat u_\ell}}\qquad(1\leq\ell<N).
\end{aligned}$$

### Q31
#### Solution

Écrivons $N=2m$. On calcule directement les termes d'indices $0$ à $m$ et on obtient les $m-1$ autres par conjugaison. Il suffit de :

- $(m+1)(N-1)$ additions ;
- $\sum_{k=1}^{m}(N-d_k)$ multiplications ;
- $m-1$ conjugaisons.

Cela donne, tous types d'opérations réunis,

$$\boxed{B_N=N(N+1)-2-\sum_{k=1}^{m}d_k}$$

C'est un coût suffisant indépendamment des données. En particulier, comme $d_m=m$ et $d_k\geq1$ pour $1\leq k<m$, **$N^2-1$ opérations suffisent**.

### Q32
#### Solution

Si $\tau(N)$ désigne le nombre de diviseurs positifs de $N$, on a

$$\begin{aligned}
\sum_{k=1}^{m}d_k
&\leq \sum_{d\mid N}d\left\lfloor\frac{m}{d}\right\rfloor\\
&\leq m\tau(N).
\end{aligned}$$

En effet, les indices ayant pour pgcd $d$ avec $N$ sont des multiples de $d$. En associant $d$ à $N/d$, on obtient $\tau(N)\leq2\sqrt N$. La somme retranchée en Q31 est donc $O(N^{3/2})$, d'où, pour $N$ pair,

$$\boxed{B_N\sim N^2\quad(N\to+\infty)}$$

## Partie IV — Transformée de Fourier rapide

### Q33
#### Solution

Posons $m=N/2$. Le facteur $\omega^{-mn}$ vaut $(-1)^n$. En séparant les indices pairs et impairs,

$$\begin{aligned}
\widehat u_m&=\sum_{r=0}^{m-1}u_{2r}-\sum_{r=0}^{m-1}u_{2r+1}\\
&=\boxed{\widehat y_0-\widehat z_0}.
\end{aligned}$$

### Q34
#### Solution

La racine utilisée par la TFD directe de taille $m$ est $\bar\omega^2$. Pour $0\leq k<m$, la séparation des indices donne

$$\begin{aligned}
\widehat u_k&=\sum_{r=0}^{m-1}u_{2r}\bar\omega^{2rk}
+\bar\omega^{\,k}\sum_{r=0}^{m-1}u_{2r+1}\bar\omega^{2rk}\\
&=\boxed{\widehat y_k+\bar\omega^{\,k}\widehat z_k}.
\end{aligned}$$

Lorsqu'on remplace $k$ par $k+m$, les facteurs d'indice pair sont inchangés et ceux d'indice impair changent de signe, car $\bar\omega^m=-1$. Ainsi

$$\boxed{\widehat u_{k+m}=\widehat y_k-\bar\omega^{\,k}\widehat z_k}$$

### Q35
#### Solution

En taille $2$, on calcule $u_0+u_1$ et $u_0+(-1)u_1$. Avec deux additions et une multiplication par $-1$, **$T(2)=3$**.

En taille $2^r$, les deux TFD de demi-taille coûtent $2T(2^{r-1})$. Pour chaque $k$, on calcule le produit $\bar\omega^{\,k}\widehat z_k$, puis son opposé et les deux sommes avec $\widehat y_k$ : au plus quatre opérations. Il y a $2^{r-1}$ paires de sorties. Donc

$$\boxed{T(2^r)\leq 2T(2^{r-1})+4\cdot2^{r-1}\qquad(2\leq r\leq j)}$$

### Q36
#### Solution

Posons $t_r=T(2^r)/2^r$. Par Q35, $t_1=3/2$ et $t_r\leq t_{r-1}+2$. En sommant ces inégalités, $t_j\leq 3/2+2(j-1)\leq2j$. Comme $N=2^j$, il vient

$$\boxed{T(N)\leq\frac{2}{\ln 2}\,N\ln N}$$

### Q37
#### Solution

Le calcul direct est d'ordre $N^2$ : les additions à elles seules sont au nombre de $N(N-1)$. Le coût de la méthode récursive est en $O(N\ln N)$, et $\ln N/N\to0$. **La TFD rapide calcule les mêmes coefficients avec un coût asymptotiquement négligeable devant le coût direct.**

## Partie V — Convolution circulaire

### Q38
#### Solution

Posons $S(p)=\sum_{k=p}^{p+N-1}u_k$. Par périodicité, $S(p+1)-S(p)=u_{p+N}-u_p=0$. Ainsi $S(p)=S(0)$ pour tout entier $p$, en particulier

$$\boxed{\sum_{k=p}^{p+N-1}u_k=\sum_{k=0}^{N-1}u_k\qquad(-N+1\leq p\leq0)}$$

### Q39
#### Solution

Pour tout $n\in\mathbb Z$, on a $v_{n+N-k}=v_{n-k}$ pour chaque $k$. Les sommes définissant $(u*v)_{n+N}$ et $(u*v)_n$ sont donc égales : **$N$ est une période de $u*v$.**

### Q40
#### Solution

En réduisant les indices de $s$ modulo $3$, on obtient

$$\begin{aligned}
(r*s)_0&=1\cdot6+2\cdot4+3\cdot5,\\
(r*s)_1&=1\cdot5+2\cdot6+3\cdot4,\\
(r*s)_2&=1\cdot4+2\cdot5+3\cdot6.
\end{aligned}$$

**Le germe est $(29,29,32)$.**

### Q41
#### Solution

Chaque somme demande $N$ multiplications et $N-1$ additions. Pour le germe entier, cela représente $N^2$ multiplications et $N(N-1)$ additions, soit **$N(2N-1)$ opérations** par calcul direct.

### Q42
#### Solution

Pour $0\leq\ell<N$, on échange les deux sommes finies et on pose $m=n-k$ dans la somme intérieure :

$$\begin{aligned}
\widehat{u*v}_\ell
&=\sum_{k=0}^{N-1}u_k\sum_{n=0}^{N-1}v_{n-k}\omega^{-\ell n}\\
&=\sum_{k=0}^{N-1}u_k\omega^{-\ell k}
   \sum_{m=-k}^{N-1-k}v_m\omega^{-\ell m}.
\end{aligned}$$

La suite $m\mapsto v_m\omega^{-\ell m}$ est de période $N$. Par Q38, la somme intérieure vaut $\widehat v_\ell$. Il reste $\widehat u_\ell\widehat v_\ell$. Par périodisation, **$\widehat{u*v}=\widehat u\,\widehat v$**, le produit de droite étant terme à terme.

### Q43
#### Solution

On effectue deux TFD rapides, puis $N$ multiplications terme à terme. D'après Q42, on a alors la TFD du germe cherché. La somme de l'inversion de Q29 utilise les racines avec l'exposant opposé et se calcule par le même algorithme rapide, au même coût. On termine par $N$ divisions par $N$. La décomposition de Q34 reste valable sur les données intermédiaires complexes. Un majorant est donc

$$\boxed{3T(N)+2N\leq\frac{6}{\ln 2}\,N\ln N+2N}$$

## Bilan

La somme des puissances d'une racine de l'unité donne à la fois l'inverse de la matrice de Fourier et la reconstruction exacte d'un échantillon. La séparation des indices pairs et impairs ramène le coût d'une TFD à $O(N\ln N)$ pour $N$ puissance de deux. La convolution circulaire bénéficie du même gain, car elle devient un produit terme à terme après transformation.
