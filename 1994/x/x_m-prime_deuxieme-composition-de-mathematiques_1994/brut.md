# X M prime — Deuxième composition de mathématiques 1994 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures comprend quinze questions réparties en quatre parties. Elle étudie le rang des matrices de Hankel, puis celui des opérateurs de Hankel sur les suites de carré sommable. Les deux dernières parties passent aux suites indexées par les entiers relatifs et aux coefficients de Fourier. Le problème se termine par la classification des symboles dont le commutateur avec un opérateur diagonal est de rang un.

## Partie I

### Q1

#### Solution

Le coefficient de $e_i$ dans $H_u(e_j)$ vaut $u_{i+j-2}$. Par conséquent,

$$\boxed{A_u=(u_{i+j-2})_{i,j\in\{1,\ldots,k\}}}$$

### Q2

#### Solution

**a)** Pour $k=1$, le rang vaut un exactement lorsque $u_0\ne0$. Supposons maintenant $k\ge2$ et $A_u$ de rang un.

Soit $m$ le premier indice tel que $u_m\ne0$. Si $1\le m\le 2k-3$, on peut choisir $i,j\in\{1,\ldots,k-1\}$ tels que

$$i+j-2=m-1$$

Le mineur formé des lignes $i,i+1$ et des colonnes $j,j+1$ vaut

$$\det\begin{pmatrix}u_{m-1}&u_m\\u_m&u_{m+1}\end{pmatrix}=-u_m^2$$

Il est non nul, ce qui exclut ces valeurs de $m$. Si $m=2k-2$, seule l'entrée en bas à droite de $A_u$ est non nulle. Cette configuration donne bien le rang un.

Si $m=0$, la première colonne est non nulle et chaque colonne lui est proportionnelle. La première ligne donne, pour $0\le i,j\le k-1$,

$$u_{i+j}=\frac{u_i u_j}{u_0}$$

Posons $r=u_1/u_0$. En prenant $i=1$, on obtient d'abord $u_j=u_0r^j$ jusqu'à l'indice $k-1$. Tout indice jusqu'à $2k-2$ est la somme de deux indices au plus égaux à $k-1$. La formule s'étend donc à la suite entière.

Réciproquement, pour $a\ne0$ et $u_n=ar^n$, la colonne d'indice $j$ est égale à la première multipliée par $r^{j-1}$. La première colonne étant non nulle, le rang vaut un.

**Pour $k\ge2$, les suites cherchées sont les suites géométriques de premier terme non nul et celles dont seul le dernier terme est non nul.**

**b)** Dans le cas géométrique, le noyau est l'hyperplan défini par

$$\sum_{j=1}^{k}r^{j-1}x_j=0$$

Avec la convention $r^0=1$, la somme demandée est

$$\boxed{\sum_{n=0}^{2k-2}u_nz^n=a\,\frac{1-(rz)^{2k-1}}{1-rz}}$$

Cette formule vaut si $rz\ne1$. Pour $rz=1$, la somme vaut $(2k-1)a$.

Si seul le dernier terme est non nul, le noyau est défini par $x_k=0$ et la somme vaut $u_{2k-2}z^{2k-2}$. Pour $k=1$, le noyau est $\{0\}$ et la somme vaut $u_0$.

### Q3

#### Solution

**a)** Pour $k=1$, les deux différences sont nulles. Pour $k\ge2$, posons $v=(u_k,\ldots,u_{2k-2},0)^{\mathsf T}$ et $w=(0,u_0,\ldots,u_{k-2})^{\mathsf T}$.

La multiplication par $B$ à droite avance l'indice de colonne d'une unité et annule la dernière colonne. Celle par $B^{\mathsf T}$ à gauche avance l'indice de ligne d'une unité et annule la dernière ligne. Les coefficients d'indice $i,j<k$ s'annulent dans la différence, car ils valent $u_{i+j-1}$ dans les deux produits. Les coefficients de bord donnent

$$\boxed{A_uB-B^{\mathsf T}A_u=e_kv^{\mathsf T}-ve_k^{\mathsf T}}$$

De même, $A_uB^{\mathsf T}$ et $BA_u$ reculent respectivement les indices de colonne et de ligne. Hors de la première ligne et de la première colonne, leurs coefficients valent tous $u_{i+j-3}$. On obtient

$$\boxed{A_uB^{\mathsf T}-BA_u=e_1w^{\mathsf T}-we_1^{\mathsf T}}$$

**b)** L'annulation des $u_n$ pour $k\le n\le 2k-2$ entraîne $B^{\mathsf T}A_u=A_uB$. Pour tout $x\in E$, on a l'identité suivante, qui donne la stabilité de l'image.

$$S^*(H_ux)=H_u(Sx)$$

L'annulation des $u_n$ pour $0\le n\le k-2$ entraîne $A_uB^{\mathsf T}=BA_u$. Si $x$ est dans le noyau de $H_u$, alors $S(H_ux)$ est nul. L'identité suivante donne la stabilité du noyau.

$$H_u(S^*x)=S(H_ux)$$

## Partie II

On note $h_j=H_u(e_j)$ pour $j\ge0$. Sa coordonnée d'indice $p$ vaut $u_{p+j}$. Chaque colonne est de carré sommable, car elle est obtenue en retirant des termes au début de $u$.

L'image d'un vecteur de $E'$ est la combinaison finie des colonnes pondérées par ses coordonnées.

### Q4

#### Solution

La forme $\Phi_u(x,y)=\sum_{p\ge0}x_p(H_uy)_p$ est bilinéaire symétrique, car chaque coefficient $u_{p+j}$ est invariant par échange de ses deux indices. Notons $Q_u$ sa forme quadratique.

Les suprema de $|Q_u(x)|$ et de $\|H_ux\|$ sont pris sur $B'$. Celui de $|\Phi_u(x,y)|$ porte sur le produit $B'\times B'$.

La restriction à la diagonale donne $A_1(u)\le A_2(u)$. Par Cauchy–Schwarz, $A_2(u)\le A_3(u)$.

Fixons $y\in B'$ et posons $h=H_uy$. La forme linéaire $x\mapsto\sum_{p\ge0}x_ph_p$ est continue sur $E$.

Si $h$ est non nul, elle prend la valeur $\|h\|$ en $\overline h/\|h\|$ et Cauchy–Schwarz majore son module par cette valeur sur la boule unité.

Par densité de $B'$ dans $B$, le supremum de son module sur $B'$ vaut donc $\|h\|$. C'est aussi le cas lorsque $h$ est nul.

En prenant le supremum sur $y$, on obtient $A_2(u)=A_3(u)$.

Si $A_1(u)$ est fini, l'homogénéité fournit $|Q_u(v)|\le A_1(u)\|v\|^2$ pour tout $v\in E'$. La polarisation donne

$$4\Phi_u(x,y)=Q_u(x+y)-Q_u(x-y)$$

D'après l'identité du parallélogramme,

$$|\Phi_u(x,y)|\le \frac{A_1(u)}{2}\bigl(\|x\|^2+\|y\|^2\bigr)$$

Pour $x,y\in B'$, le membre de droite est majoré par $A_1(u)$. On a donc $A_2(u)\le A_1(u)$. Si $A_1(u)=+\infty$, les trois quantités sont infinies par les inégalités initiales. **Les trois suprema sont égaux dans tous les cas.**

### Q5

#### Solution

L'énoncé utilise les coefficients de Fourier sans facteur de normalisation,

$$\widehat f(n)=\int_0^{2\pi}f(\theta)e^{-in\theta}\,d\theta$$

Les fonctions $e^{in\theta}/\sqrt{2\pi}$ forment une famille orthonormale pour le produit scalaire intégral. En retranchant à $f$ sa projection sur une sous-famille finie et en utilisant Pythagore, puis en passant à la limite, on obtient

$$\sum_{n\in\mathbb Z}|\widehat f(n)|^2\le 2\pi\int_0^{2\pi}|f(\theta)|^2\,d\theta$$

En particulier, $u=(\widehat f(n))_{n\ge0}$ appartient à $E$ et $H_u$ est bien définie. Pour $x\in E'$, posons $\psi_x(\theta)=\sum_{n\ge0}x_ne^{-in\theta}$. Comme les sommes sont finies,

$$\Phi_u(x,y)=\int_0^{2\pi} f(\theta)\psi_x(\theta)\psi_y(\theta)\,d\theta$$

L'orthogonalité des exponentielles donne $\int_0^{2\pi}|\psi_x(\theta)|^2\,d\theta=2\pi\|x\|^2$. Cauchy–Schwarz appliquée à l'intégrale conduit à

$$|\Phi_u(x,y)|\le 2\pi\|f\|_\infty\|x\|\|y\|$$

Par la Q4, $H_u$ est bornée sur $B'$ et

$$\boxed{A_3(u)\le 2\pi\|f\|_\infty}$$

### Q6

#### Solution

Comme le rayon de convergence est strictement supérieur à un, $\sum_{n\ge0}|u_n|$ converge. La série

$$f(\theta)=\frac{1}{2\pi}\sum_{n\ge0}u_ne^{in\theta}$$

converge uniformément et définit une fonction continue $2\pi$-périodique. L'intégration terme à terme donne $\widehat f(n)=u_n$ pour $n\ge0$. **La Q5 s'applique et $H_u$ est bornée sur $B'$.**

### Q7

#### Solution

**a)** Si $H_u$ est de rang un, $h_0=u$ est non nul. La deuxième colonne lui est proportionnelle, de rapport $r\in\mathbb C$. On en tire, pour tout $n\ge0$,

$$u_{n+1}=ru_n$$

On en déduit $u_n=ar^n$ avec $a=u_0$. Comme la suite est non nulle et de carré sommable, on a $a\ne0$ et $|r|<1$.

Réciproquement, sous ces conditions, $u\in E$ et $h_j=r^jh_0$ pour tout $j\ge0$. La première colonne étant non nulle, **ces suites géométriques sont exactement celles qui donnent le rang un.**

**b)** Pour $x\in E'$, on a

$$H_ux=\left(\sum_{j\ge0}r^j x_j\right)u$$

Par Cauchy–Schwarz et la somme géométrique,

$$\boxed{\|H_ux\|\le \frac{|a|}{1-|r|^2}\|x\|}$$

Pour $|rz|<1$, la série entière a pour somme

$$\boxed{\sum_{n\ge0}u_nz^n=\frac{a}{1-rz}}$$

Son rayon vaut $1/|r|$ si $r\ne0$. Si $r=0$, la série est constante et son rayon vaut $+\infty$.

### Q8

#### Solution

Écrivons $U(z)=\sum_{n\ge0}u_nz^n$, et notons $d$ le degré de $Q$. Écrivons les coefficients du dénominateur sous la forme

$$Q(z)=\sum_{\ell=0}^{d}q_\ell z^\ell$$

Le coefficient $q_0$ est non nul. Choisissons $N\ge \max(1,d)$ tel que les coefficients de $P$ soient nuls à partir de l'indice $N$. L'identité $QU=P$ près de zéro donne, pour $n\ge N$,

$$u_n=-\frac{1}{q_0}\sum_{\ell=1}^{d}q_\ell u_{n-\ell}$$

Pour $j\ge N$, appliquons cette relation à chaque indice $n=p+j$ avec $p\ge0$. On obtient

$$h_j=-\frac{1}{q_0}\sum_{\ell=1}^{d}q_\ell h_{j-\ell}$$

Par récurrence, toutes les colonnes appartiennent à $\operatorname{Vect}(h_0,\ldots,h_{N-1})$. Si $d=0$, les colonnes d'indice $j\ge N$ sont nulles, ce que traduit la somme vide. **L'application $H_u$ est de rang fini.**

### Q9

#### Solution

Le décalage $S$ ajoute un zéro en tête de suite et $S^*$ retire la première coordonnée.

Si $T=H_u$, alors $S^*h_j=h_{j+1}$ d'après les coordonnées des colonnes. Comme $Se_j=e_{j+1}$, l'égalité $S^*T=TS$ vaut sur chaque vecteur de base, donc sur $E'$.

Réciproquement, supposons cette égalité et posons $u=T(e_0)\in E$. Par récurrence,

$$T(e_j)=(S^*)^j u$$

Cette suite a pour coordonnée d'indice $p$ le terme $u_{p+j}$. Les applications $T$ et $H_u$ coïncident donc sur chaque vecteur de base. **Ainsi $T=H_u$ sur $E'$.**

### Q10

#### Solution

Soit $r=\operatorname{rg}H_u$. Les $r+1$ premiers vecteurs $h_0,\ldots,h_r$ sont liés. Normalisons une relation non triviale pour que le dernier coefficient non nul, noté $r_d$, vaille un.

$$\sum_{j=0}^{d}r_jh_j=0$$

Posons $R(X)=\sum_{j=0}^{d}r_jX^j$. La Q9 donne $h_j=(S^*)^ju$ et la relation fournit $R(S^*)u=0$. Comme les polynômes en $S^*$ commutent avec ses puissances, $R(S^*)$ annule chaque $h_j$. Ainsi,

$$\boxed{R(S^*)H_u=0}$$

En prenant la coordonnée d'indice $n$ dans $R(S^*)u=0$, on obtient

$$\sum_{j=0}^{d}r_ju_{n+j}=0$$

Posons

$$Q(z)=\sum_{j=0}^{d}r_j z^{d-j}$$

On a $Q(0)=1$. Le coefficient de $z^{n+d}$ dans le produit $Q(z)U(z)$ est donné par la somme précédente. Il s'annule pour tout $n\ge0$.

Le produit est donc un polynôme $P$ de degré strictement inférieur à $d$, ou nul. Si $d=0$, on peut choisir l'unité pour $R$ et $Q$, et le polynôme nul pour $P$.

La série $U$ converge près de zéro puisque $u$ est bornée. **On a bien $U=P/Q$ dans un voisinage de zéro.**

## Partie III

### Q11

#### Solution

Pour $x\in E'$, posons $g(\theta)=\sum_{n\in\mathbb Z}x_ne^{in\theta}$. La somme est finie. Pour tout $p\in\mathbb Z$,

$$\widehat{fg}(p)=\sum_{n\in\mathbb Z}x_n\widehat f(p-n)$$

C'est la coordonnée d'indice $p$ de $T_f(x)$. L'inégalité de Bessel obtenue en Q5, appliquée à $fg$, donne

$$\|T_f(x)\|^2\le 2\pi\int_0^{2\pi}|f(\theta)g(\theta)|^2\,d\theta$$

Comme $\int_0^{2\pi}|g(\theta)|^2\,d\theta=2\pi\|x\|^2$, on en déduit

$$\boxed{\|T_f(x)\|\le 2\pi\|f\|_\infty\|x\|}$$

**L'application $T_f$ est donc bornée sur la boule unité de $E'$.**

### Q12

#### Solution

Écrivons $u=(\widehat f(p))_{p\in\mathbb Z}$. La coordonnée d'indice $p$ de $T_f(e_n)$ vaut $u_{p-n}$. Tous ces vecteurs ont donc la même norme $\|u\|$.

Lorsque $n$ tend vers $+\infty$, chaque coordonnée tend vers zéro, car $u$ est de carré sommable.

Si $T_f$ est de rang fini, la suite $(T_f(e_n))_{n\ge0}$ appartient à une boule compacte de son image et admet une sous-suite convergente en norme. Chaque coordonnée de la limite est nulle, puisque $|x_p|\le\|x\|$ pour tout $p$. Comme la norme de la sous-suite est constante, on en déduit $\|u\|=0$.

Pour conclure, établissons l'unicité des coefficients de Fourier d'une fonction continue $2\pi$-périodique. Pour $N\ge1$, le polynôme trigonométrique

$$K_N(t)=\frac{1}{N}\left|\sum_{j=0}^{N-1}e^{ijt}\right|^2$$

est positif au sens large et son intégrale sur $[-\pi,\pi]$ vaut $2\pi$ par orthogonalité. Pour $\delta\le |t|\le\pi$ avec $0<\delta<\pi$, la somme géométrique donne

$$K_N(t)\le \frac{1}{N\sin^2(\delta/2)}$$

Posons

$$F_N(\theta)=\frac{1}{2\pi}\int_{-\pi}^{\pi}K_N(t)f(\theta-t)\,dt$$

L'écart à $f(\theta)$ est l'intégrale normalisée de $K_N(t)(f(\theta-t)-f(\theta))$. Sur $|t|<\delta$, sa contribution est uniformément petite quand $\delta$ est petit, par continuité uniforme et parce que la masse normalisée est au plus un.

Sur le complément, sa contribution est bornée par $2\|f\|_\infty/(N\sin^2(\delta/2))$. Ainsi $F_N$ converge uniformément vers $f$.

Si tous les $\widehat f(p)$ sont nuls, le développement de $K_N$ en exponentielles donne $F_N=0$. En effet, par changement de variable et périodicité,

$$\int_{-\pi}^{\pi}e^{ijt}f(\theta-t)\,dt=e^{ij\theta}\widehat f(j)$$

À la limite, on a donc $f=0$.

Réciproquement, pour $f=0$, le rang est nul. **La fonction nulle est le seul symbole donnant un opérateur $T_f$ de rang fini.**

## Partie IV

### Q13

#### Solution

Puisque $D=2P-\mathrm{id}_E$, on a $D(e_n)=\varepsilon_ne_n$. Le signe $\varepsilon_n$ vaut $1$ pour les indices positifs ou nuls, et $-1$ pour les indices strictement négatifs.

La coordonnée d'indice $p$ du commutateur est donc

$$\bigl(\Delta_f(e_n)\bigr)_p=(\varepsilon_p-\varepsilon_n)u_{p-n}$$

Pour $n\ge0$, il reste seulement les termes d'indice $p<0$,

$$\boxed{\Delta_f(e_n)=-2\sum_{p<0}u_{p-n}e_p}$$

Pour $n<0$, il reste seulement les termes d'indice $p\ge0$,

$$\boxed{\Delta_f(e_n)=2\sum_{p\ge0}u_{p-n}e_p}$$

### Q14

#### Solution

Pour $g_n(\theta)=e^{in\theta}$, on a $\widehat{g_n}(p)=2\pi\delta_{p,n}$. Ainsi $T_{g_n}(e_j)=2\pi e_{j+n}$.

Par la Q13, $\Delta_{g_n}(e_j)$ est nul lorsque $j$ et $j+n$ restent du même côté de la coupure entre $-1$ et $0$.

Si $n>0$, seuls les indices $-n\le j\le-1$ donnent des images non nulles, égales à $4\pi e_{j+n}$. Elles sont libres et au nombre de $n$.

Si $n<0$, seuls les indices $0\le j\le -n-1$ donnent des images non nulles, égales à $-4\pi e_{j+n}$. Elles sont libres et au nombre de $-n$.

Pour $n=0$, le commutateur est nul. Par conséquent,

$$\boxed{\operatorname{rg}\Delta_{g_n}=|n|}$$

### Q15

#### Solution

Séparons les suites à support fini selon que leurs indices sont positifs ou nuls, ou strictement négatifs. Par la Q13, leurs images sont portées par les demi-axes opposés et s'intersectent seulement en zéro. Pour $i,j\ge0$, les deux blocs ont pour coefficients

$$\bigl(\Delta_f(e_j)\bigr)_{-i-1}=-2u_{-i-j-1}$$

$$\bigl(\Delta_f(e_{-j-1})\bigr)_i=2u_{i+j+1}$$

À un facteur non nul près, on reconnaît les opérateurs de Hankel de la partie II formés à partir de $(u_{-m-1})_{m\ge0}$ et $(u_{m+1})_{m\ge0}$. Ces deux suites sont de carré sommable par la Q5.

Le rang total vaut un exactement quand un bloc est nul et l'autre de rang un. Un bloc nul équivaut à l'annulation de sa suite de coefficients, comme le montre sa première colonne. Par la Q7, il existe donc un signe $\varepsilon\in\{-1,1\}$, un $a\ne0$ et un $r$ de module strictement inférieur à un tels que, pour $m\ge0$,

$$u_{\varepsilon(m+1)}=ar^m$$

$$u_{-\varepsilon(m+1)}=0$$

Le coefficient $u_0$ est libre. Par sommation géométrique et unicité des coefficients (Q12), **les fonctions cherchées sont exactement**

$$\boxed{f(\theta)=c+\frac{a}{2\pi}\frac{e^{i\varepsilon\theta}}{1-r e^{i\varepsilon\theta}}}$$

où $c=u_0/(2\pi)$. En effet, la série géométrique qui développe cette expression converge uniformément et donne précisément les coefficients ci-dessus par intégration terme à terme. Réciproquement, toute fonction de cette forme a un bloc nul et un bloc de rang un.

Pour $\varepsilon=1$, la première colonne du bloc non nul est portée par les indices positifs ou nuls et engendre

$$\boxed{\operatorname{Im}\Delta_f=\mathbb C\left(\sum_{j\ge0}r^je_j\right)}$$

Pour $\varepsilon=-1$, elle est portée par les indices strictement négatifs et engendre

$$\boxed{\operatorname{Im}\Delta_f=\mathbb C\left(\sum_{j\ge0}r^je_{-j-1}\right)}$$

## Bilan

La structure des colonnes donne les cas de rang un et relie le rang fini d'un opérateur de Hankel aux récurrences linéaires, donc aux séries génératrices rationnelles. Dans le cas bilatéral, les colonnes translatées gardent une norme fixe, ce qui exclut le rang fini dès que le symbole est non nul. Le commutateur de la dernière partie isole deux blocs de Hankel et ramène sa classification à celle de la Q7.
