# X MP — Deuxième composition de mathématiques 1999 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de quatre heures, sans calculatrice, étudie les irrationnels et leurs approximations rationnelles. La première partie, indépendante, résout une récurrence linéaire à coefficients constants. La deuxième traite du polynôme minimal et des homographies entières de déterminant $\pm1$. Les trois dernières construisent les fractions continues à partir de produits de matrices, relient le décalage des coefficients à l’itération de $F$ et établissent le théorème de représentation.

## Première partie

### Q1

#### Solution

Les racines distinctes du polynôme caractéristique $X^2-\alpha X-1$ sont

$$t_+=\frac{\alpha+\sqrt{\alpha^2+4}}{2}$$

$$t_-=\frac{\alpha-\sqrt{\alpha^2+4}}{2}$$

Les suites de termes $t_+^n$ et $t_-^n$ vérifient la récurrence, ainsi que leurs combinaisons linéaires. La combinaison ci-dessous vaut $1$ au rang zéro et $\alpha$ au rang un, puisque la somme des racines vaut $\alpha$. L’unicité de la suite définie par ces données donne, pour $n\geq0$,

$$\boxed{q_n=\frac{t_+^{n+1}-t_-^{n+1}}{t_+-t_-}}$$

Les suites $(p_n)_{n\geq0}$ et $(q_{n+1})_{n\geq0}$ obéissent à la même récurrence et ont les mêmes deux premiers termes, $\alpha$ et $\alpha^2+1$. Ainsi,

$$\boxed{p_n=\frac{t_+^{n+2}-t_-^{n+2}}{t_+-t_-}}$$

### Q2

#### Solution

Le produit des racines vaut $-1$ et $t_+>1$ puisque $\alpha>0$. Par suite, $|t_-/t_+|<1$. En divisant le numérateur et le dénominateur de $r_n$ par $t_+^{n+1}$ dans le quotient des expressions de Q1, on obtient

$$r_n=t_+\frac{1-(t_-/t_+)^{n+2}}{1-(t_-/t_+)^{n+1}}$$

$$\boxed{\lambda=\frac{\alpha+\sqrt{\alpha^2+4}}{2}}$$

### Q3

#### Solution

Supposons $\alpha$ entier et $\lambda=a/b$ sous forme irréductible, avec $b>0$. L’équation caractéristique donne

$$a^2=\alpha ab+b^2$$

Ainsi $b$ divise $a^2$. Comme $a$ et $b$ sont premiers entre eux, $b=1$. L’entier $\lambda>1$ devrait alors vérifier $\lambda(\lambda-\alpha)=1$, ce qui est impossible. **La limite est irrationnelle pour tout entier $\alpha>0$.**

## Deuxième partie

### Q4

#### Solution

Parmi les polynômes rationnels non nuls qui s’annulent en $x$, choisissons-en un de degré minimal et normalisons-le pour qu’il soit unitaire. Son degré est au moins deux, puisque $x$ est irrationnel. Une factorisation en deux polynômes de degrés strictement positifs ferait de $x$ une racine de l’un des facteurs, de degré inférieur. Le polynôme choisi est donc irréductible.

Si $R$ est un polynôme annulateur de $x$, le reste de sa division euclidienne par le polynôme choisi s’annule en $x$. Par minimalité, ce reste est nul. Tout polynôme annulateur est donc divisible par le polynôme choisi. Un autre polynôme annulateur unitaire et irréductible lui serait ainsi égal. **Le polynôme $P_x$ existe et est unique.**

### Q5

#### Solution

**a)** Soit $g=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ dans $G$. Si $c\ne0$, l’égalité $cx+d=0$ rendrait $x$ rationnel. Si $c=0$, le déterminant impose $d\ne0$. Le quotient $T_g(x)$ est donc défini.

Si $T_g(x)=r$ était rationnel, on aurait

$$(a-rc)x=rd-b$$

L’irrationalité de $x$ impose $a=rc$ puis $b=rd$. Ces relations contredisent $ad-bc\ne0$. **Pour tout $x\in E$, l’image $T_g(x)$ appartient à $E$.**

**b)** On a, pour $x\in E$,

$$g\begin{pmatrix}x\\1\end{pmatrix}=(cx+d)\begin{pmatrix}T_g(x)\\1\end{pmatrix}$$

En appliquant cette identité d’abord à $h$, puis à $g$, et en prenant le quotient des coordonnées, on obtient

$$T_{gh}=T_g\circ T_h$$

Comme $T_{I_2}$ est l’identité, $T_{g^{-1}}$ est l’inverse de $T_g$. L’application est donc un homomorphisme dans le groupe des permutations de $E$.

Si $T_g$ est l’identité, $cX^2+(d-a)X-b$ s’annule sur l’ensemble infini $E$. Ses coefficients sont nuls. On a ainsi $c=b=0$ et $d=a$. La condition sur le déterminant donne $a^2=1$. Les deux matrices correspondantes agissent bien par l’identité, d’où

$$\boxed{\ker(g\mapsto T_g)=\{I_2,-I_2\}}$$

### Q6

#### Solution

Posons $y=T_g(x)$. L’inverse de $g$ est proportionnel à $\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$, donc $x=(dy-b)/(a-cy)$ avec $a-cy\ne0$. Le polynôme

$$R(Y)=(a-cY)^{d_x}P_x\!\left(\frac{dY-b}{a-cY}\right)$$

est obtenu en développant le membre de droite. Il est à coefficients rationnels, de degré au plus $d_x$, et s’annule en $y$. Il est non nul. En effet, si $R$ était identiquement nul, $P_x$ s’annulerait en $T_{g^{-1}}(z)$ pour tout $z\in E$, donc sur tout $E$ par Q5.

Comme $y$ est irrationnel par Q5, $R$ a au moins le degré deux. Ainsi $y$ est algébrique et $d_y\leq d_x$ par Q4. Le même argument appliqué à $g^{-1}$ donne $d_x\leq d_y$. Finalement,

$$\boxed{d_{T_g(x)}=d_x}$$

### Q7

#### Solution

Le nombre $x=\sqrt m$ est irrationnel. En effet, si son écriture réduite était $a_0/b_0$, la relation $a_0^2=mb_0^2$ imposerait $b_0=1$, puis $m$ serait un carré entier.

Posons $\varepsilon=ad-bc$ et $D=d^2-mc^2$. Le nombre $D$ est un entier non nul puisque les deux facteurs $d+cx$ et $d-cx$ sont non nuls par Q5. En multipliant par $d-cx$ au numérateur et au dénominateur, on obtient

$$T_g(x)=\frac{bd-mac+\varepsilon x}{D}$$

Si le carré de cette expression est entier, le coefficient de $x$ dans le développement, après substitution de $m$ à $x^2$, est nul, puisque $x$ est irrationnel. Comme $\varepsilon\ne0$, cela force $bd-mac=0$. Pour $y=T_g(x)$, il vient alors

$$y=\frac{\varepsilon x}{D}$$

$$y^2=\frac{m}{D^2}$$

Ainsi $D^2$ divise $m$. En écrivant $D(ax+b)=\varepsilon x(cx+d)$ et en identifiant les coefficients de $x$, on obtient $Da=\varepsilon d$. Donc $D$ divise $d$. Il s’ensuit que $D^2$ divise $d^2-mc^2$, c’est-à-dire $D$. Ainsi $|D|=1$.

Les deux signes sont réalisés par $I_2$ et par $\operatorname{diag}(-1,1)$. Les seules valeurs cherchées sont donc

$$\boxed{y\in\{-\sqrt m,\sqrt m\}}$$

## Troisième partie

### Q8

#### Solution

Notons $M_n=A(u_0)\cdots A(u_n)$. Sa première colonne est $\begin{pmatrix}p_n\\q_n\end{pmatrix}$. Comme $A(u_n)\begin{pmatrix}0\\1\end{pmatrix}=\begin{pmatrix}1\\0\end{pmatrix}$, la seconde colonne de $M_n$, pour $n\geq1$, est la première colonne de $M_{n-1}$. Ainsi,

$$M_n=\begin{pmatrix}p_n&p_{n-1}\\q_n&q_{n-1}\end{pmatrix}$$

Pour $n\geq2$, la première colonne de $M_n=M_{n-1}A(u_n)$ donne

$$\boxed{p_n=u_np_{n-1}+p_{n-2}}$$

$$\boxed{q_n=u_nq_{n-1}+q_{n-2}}$$

Le produit à un facteur donne $p_0=u_0$ et $q_0=1$. Celui à deux facteurs donne $p_1=u_0u_1+1$ et $q_1=u_1$.

### Q9

#### Solution

Les conditions initiales et la récurrence de Q8 donnent $q_n\geq1$ pour tout $n\geq0$. Comme chaque matrice $A(u_k)$ a pour déterminant $-1$, pour $n\geq1$,

$$p_nq_{n-1}-p_{n-1}q_n=(-1)^{n+1}$$

On divise par $q_nq_{n-1}$ et l’on obtient

$$\boxed{r_n-r_{n-1}=\frac{(-1)^{n+1}}{q_nq_{n-1}}}$$

### Q10

#### Solution

**a)** Pour $n\geq2$, la récurrence et $u_n\geq1$ donnent $q_n\geq q_{n-1}+q_{n-2}$. En particulier, $q_n\geq q_{n-1}+1$, d’où $q_n\to+\infty$. Les écarts $r_n-r_{n-1}$ alternent de signe par Q9. Leurs modules décroissent strictement vers zéro, puisque $q_{n+1}>q_{n-1}$ pour $n\geq1$.

Par conséquent, $r_{n+2}$ est strictement entre $r_n$ et $r_{n+1}$. Les intervalles fermés de bornes $r_n$ et $r_{n+1}$ sont emboîtés et leurs longueurs tendent vers zéro. Ils ont un unique point commun, noté $\lambda(u)$, vers lequel tend la suite $(r_n)$. Deux emboîtements successifs excluent chacune des deux bornes du premier intervalle considéré. Ainsi, pour tout $n\geq0$,

$$0<|\lambda(u)-r_n|$$

$$|\lambda(u)-r_n|<\frac{1}{q_nq_{n+1}}$$

**b)** Si $\lambda(u)=a/b$ avec $a\in\mathbb Z$ et $b\in\mathbb N^*$, alors $aq_n-bp_n$ est un entier non nul par l’inégalité stricte de a). Donc

$$\left|\lambda(u)-r_n\right|\geq\frac{1}{bq_n}$$

La majoration de a) imposerait $q_{n+1}<b$ pour tout $n$, en contradiction avec $q_n\to+\infty$. **La limite $\lambda(u)$ est irrationnelle.**

**c)** L’encadrement strict de a) au rang zéro donne $\lambda(u)>r_0$ et $\lambda(u)<r_1$. Or $r_0=u_0$ et $r_1=u_0+1/u_1$. Comme $1/u_1\leq1$, on en déduit

$$\boxed{E(\lambda(u))=u_0}$$

## Quatrième partie

### Q11

#### Solution

Si $x$ est irrationnel, $x-E(x)$ est irrationnel et non nul. Son inverse est encore irrationnel. Par récurrence, tous les itérés de $x$ sont définis.

Un entier est exclu du domaine de $F$. Pour un rationnel non entier $x=a/b$ écrit sous forme irréductible avec $b>0$, posons $s=a-bE(x)$. Par définition de la partie entière, $0<s<b$. On a

$$F(x)=\frac{b}{s}$$

Le dénominateur après réduction est au plus $s$, donc strictement inférieur à $b$. La descente des dénominateurs positifs atteint un entier en un nombre fini d’étapes, et l’itération s’arrête. **Tous les itérés d’ordre strictement positif sont définis exactement pour $x\in E$.**

### Q12

#### Solution

**a)** Pour $n\geq1$, isoler le premier facteur $A(u_0)$ dans le produit qui définit $(p_n,q_n)$ donne

$$\begin{pmatrix}p_n\\q_n\end{pmatrix}=A(u_0)\begin{pmatrix}p'_{n-1}\\q'_{n-1}\end{pmatrix}$$

$$\boxed{p_n=u_0p'_{n-1}+q'_{n-1}}$$

$$\boxed{q_n=p'_{n-1}}$$

**b)** Les relations précédentes donnent $r_n=u_0+1/r'_{n-1}$. D’après Q10, la suite décalée $u'$ a une limite $\lambda(u')>u_1\geq1$. On peut donc passer à la limite dans le quotient et obtenir

$$\lambda(u)=u_0+\frac{1}{\lambda(u')}$$

Puisque $E(\lambda(u))=u_0$, on en déduit

$$\boxed{\lambda(u')=F(\lambda(u))}$$

**c)** Pour $k\geq0$, posons $u^{(k)}=(u_{k+j})_{j\geq0}$ et $L_k=\lambda(u^{(k)})$. La relation de b) donne $L_k=T_{A(u_k)}(L_{k+1})$. Si $u$ est de période $\ell\geq1$, on a $L_\ell=L_0$. Posons

$$\begin{pmatrix}a&b\\c&d\end{pmatrix}=A(u_0)\cdots A(u_{\ell-1})$$

La composition des relations aux rangs $0$ à $\ell-1$ et Q5 montrent que $L_0$ est un point fixe de l’homographie associée à ce produit. En multipliant par le dénominateur, non nul par Q5a, on obtient

$$cL_0^2+(d-a)L_0-b=0$$

Le coefficient $c$ vaut $q_{\ell-1}>0$, même pour $\ell=1$. Le polynôme a donc degré deux et $L_0$ est irrationnel par Q10. Ainsi,

$$\boxed{d_{\lambda(u)}=2}$$

**d)** Si $u$ est périodique à partir d’un rang $N\geq1$, la suite $u^{(N)}$ est périodique et $d_{L_N}=2$ par c). On a

$$L_0=T_{A(u_0)\cdots A(u_{N-1})}(L_N)$$

Le produit appartient à $G$. Q6 donne donc **l’algébricité de $\lambda(u)$ et le degré deux**. Pour $N=0$, c) donne directement le résultat.

## Cinquième partie

### Q13

#### Solution

**a)** Posons $x_k=F^k(x)$ et $y_k=F^k(y)$. Notons $a_k$ leur partie entière commune, $s_k=x_k-a_k$ et $t_k=y_k-a_k$. Les deux dernières quantités sont dans $]0,1[$. Par définition de $F$,

$$y_{k+1}-x_{k+1}=\frac{s_k-t_k}{s_kt_k}$$

Comme $t_k-s_k=y_k-x_k$, on obtient $y_k-x_k=-(y_{k+1}-x_{k+1})s_kt_k$. En itérant du rang $0$ au rang $n-1$, il vient

$$\boxed{y-x=(-1)^n\bigl(F^n(y)-F^n(x)\bigr)\prod_{k=0}^{n-1}\Bigl[\bigl(F^k(x)-E(F^k(x))\bigr)\bigl(F^k(y)-E(F^k(y))\bigr)\Bigr]}$$

**b)** Les parties entières de $x_n$ et de $y_n$ étant égales, $|y_n-x_n|<1$. De plus, $x_{k+1}=1/s_k>1$, donc $a_{k+1}\geq1$. Par suite,

$$s_ks_{k+1}=\frac{s_{k+1}}{a_{k+1}+s_{k+1}}$$

Le quotient est strictement inférieur à $1/2$ car $0<s_{k+1}<1\leq a_{k+1}$. Il en est de même pour $t_kt_{k+1}$. En choisissant $n=2m$ et en regroupant par paires consécutives dans chaque produit, on obtient, pour $m\geq1$,

$$|y-x|<4^{-m}$$

En faisant tendre $m$ vers l’infini, on conclut que **$x=y$**.

### Q14

#### Solution

Sous les hypothèses de la troisième partie, Q10 donne $E(\lambda(u))=u_0\geq0$. **Un irrationnel négatif ne peut donc pas être représenté dans le cadre de l’énoncé.**

Soit maintenant $x>0$ irrationnel. Posons, pour $k\geq0$,

$$\boxed{u_k=E(F^k(x))}$$

La définition est licite par Q11. On a $u_0\geq0$ et $u_k\geq1$ pour $k\geq1$, puisque $F$ prend ses valeurs dans $]1,+\infty[$. Posons $z=\lambda(u)$. En appliquant Q12b successivement aux suites décalées, on a $F^k(z)=\lambda(u^{(k)})$. Par Q10c,

$$E(F^k(z))=u_k$$

Les parties entières des itérés de $z$ et de $x$ coïncident donc à tout rang. Q13 donne $z=x$. Pour toute suite qui représente $x$, la même application de Q12b et Q10c impose chacun de ses termes par la formule encadrée. **La représentation existe et est unique pour tout irrationnel positif.**

On peut obtenir l’énoncé pour tout $x\in E$ en autorisant $u_0\in\mathbb Z$. En effet, pour un entier $h$,

$$A(h)=\begin{pmatrix}1&h\\0&1\end{pmatrix}A(0)$$

Si $v=(0,u_1,u_2,\ldots)$, cette identité donne $r_n(u)=h+r_n(v)$ à tout rang pour $u=(h,u_1,u_2,\ldots)$. La limite existe et vaut $h+\lambda(v)$. Pour un irrationnel $x$ quelconque, prenons $h=E(x)$ et représentons l’irrationnel $x-h$ par son unique suite $v$. Le premier terme de $v$ est zéro par Q10c. Le remplacer par $h$ représente $x$. Comme $F(x-h)=F(x)$, la formule encadrée pour les coefficients vaut aussi dans ce cadre. Réciproquement, toute représentation de $x$ avec un premier terme entier fixe celui-ci à $E(x)$, puisque $\lambda(v)$ est strictement entre $0$ et $1$. L’unicité de $v$ donne alors celle de la suite étendue.

## Bilan

Le déterminant des produits matriciels donne à la fois le signe et la taille de l’écart entre deux réduites. Leur encadrement strict suffit à démontrer l’irrationalité de la limite. Les homographies préservent le degré algébrique, ce qui permet de passer du cas périodique au cas périodique à partir d’un certain rang. Enfin, l’itération de $F$ restitue chaque coefficient de la représentation.
