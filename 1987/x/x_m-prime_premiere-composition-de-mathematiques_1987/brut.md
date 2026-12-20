# X M prime — Première composition de mathématiques 1987 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1aab79388afad8f294ad649171b20ab48525de1a#diff-48fc563149d164386ec082c5c506d76f609d1d078db4a7ea3fcd8d9e053af3f0) |

## Présentation du sujet

Cette épreuve de quatre heures étudie les matrices construites à partir des coefficients de Fourier d'une fonction continue, positive ou nulle. La partie I établit leur caractère hermitien et encadre leur spectre. La partie II calcule le déterminant lorsque la fonction est un polynôme trigonométrique de degré au plus un. La partie III en déduit la répartition asymptotique des valeurs propres. La numérotation est reprise à l'intérieur de chaque partie.

## Partie I

### Q1

#### Solution

Fixons $n\geq 0$. La réalité de $f$ donne, pour tout entier $p$,

$$
c_{-p}=\overline{c_p}.
$$

L'entrée en ligne $q$ et colonne $p$ vaut $c_{p-q}$. Elle est le conjugué de l'entrée symétrique. Ce placement rend exacte l'identité $H_n(f)(z)=(z\mid A_n(f)(z))$ ; le placement transposé a mêmes valeurs propres et même déterminant. Ainsi **$A_n(f)$ est hermitien et $H_n(f)$ est la forme quadratique hermitienne associée**.

Posons $S_z(\theta)=\sum_{p=0}^{n}z_p e^{-ip\theta}$. En développant le module au carré, on obtient

$$
|S_z(\theta)|^2 =\sum_{p,q=0}^{n}z_p\overline{z_q}e^{-i(p-q)\theta}.
$$

L'intégration contre $f(\theta)/(2\pi)$ donne donc

$$
\boxed{H_n(f)(z)=\frac{1}{2\pi}\int_{0}^{2\pi} f(\theta)\left|\sum_{p=0}^{n}z_p e^{-ip\theta}\right|^2\,\mathrm d\theta}.
$$

### Q2.a

#### Solution

Soit $P(X)=\sum_{p=0}^{n}z_pX^p$. Pour $z\ne 0$, ce polynôme est non nul et de degré au plus $n$. Les zéros recherchés correspondent aux racines de $P$ de la forme $e^{-i\theta}$.

L'application $\theta\mapsto e^{-i\theta}$ est injective sur $[0,2\pi[$, d'où au plus $n$ zéros.

Pour $n\geq 1$, $P(X)=X^n-1$ donne exactement $n$ zéros sur cet intervalle. Pour $n=0$, un polynôme constant non nul ne s'annule jamais. **Le maximum est $n$.**

### Q2.b

#### Solution

Puisque $f$ est continue, positive ou nulle et non identiquement nulle, elle est strictement positive sur un intervalle ouvert non vide contenu dans $]0,2\pi[$. Si $z\ne 0$, la somme exponentielle de Q1 s'annule en au plus $n$ points. Il existe donc un point de cet intervalle où l'intégrande est strictement positif, puis un sous-intervalle par continuité. L'intégrande étant positif ou nul partout, $H_n(f)(z)>0$. **La forme $H_n(f)$ est définie positive.**

### Q3.a

#### Solution

Pour la fonction constante $1$, le coefficient de Fourier d'indice zéro vaut $1$ et tous les autres valent $0$. Il en résulte

$$
\boxed{H_n(1)(z)=\sum_{p=0}^{n}|z_p|^2}.
$$

On encadre $f$ par $m$ et $M$ dans l'intégrale de Q1. Avec $H_n(1)(z)=\|z\|^2$, les deux bornes sont

$$
\boxed{m\|z\|^2\leq H_n(f)(z)}.
$$

$$
\boxed{H_n(f)(z)\leq M\|z\|^2}.
$$

### Q3.b

#### Solution

Les écarts aux deux bornes sont donnés par les mêmes intégrales que dans Q1 avec les poids $f-m$ et $M-f$. Si $f$ est non constante, ces deux poids sont continus, positifs ou nuls et chacun strictement positif sur un intervalle. L'argument de Q2.b rend les deux écarts strictement positifs dès que $z\ne 0$.

Si $f$ est constante ou si $z=0$, les deux bornes sont atteintes. **Les deux inégalités sont strictes exactement lorsque $f$ est non constante et $z\ne 0$.**

### Q4

#### Solution

Si $f$ est constante de valeur $m=M$, l'endomorphisme est $m\,\mathrm{Id}$. **Sa seule valeur propre est $m$, de multiplicité $n+1$.**

Dans le cas non constant, pour un vecteur propre $z\ne 0$ associé à $\lambda$, on a $H_n(f)(z)=\lambda\|z\|^2$. Q3.b donne

$$
\boxed{\lambda\in\,]m,M[}.
$$

En particulier, **toutes les valeurs propres sont strictement positives**, y compris lorsque $m=0$.

## Partie II

### Q1.a

#### Solution

Posons $r=\sqrt{a_1^2+b_1^2}$. Les seuls coefficients de Fourier éventuellement non nuls sont

$$
c_0=a_0.
$$

$$
c_1=a_1-i b_1.
$$

$$
c_{-1}=a_1+i b_1.
$$

La matrice est tridiagonale, avec $a_0$ sur la diagonale, $c_1$ au-dessus et $c_{-1}$ au-dessous. Avec $D_{-1}(f)=1$ par convention et $D_0(f)=a_0$, le développement par la première ligne donne, pour $n\geq 1$,

$$
D_n(f)=a_0D_{n-1}(f)-r^2D_{n-2}(f).
$$

En effet, dans le mineur du coefficient $c_1$, la première colonne a pour seule entrée éventuellement non nulle $c_{-1}$. Les deux facteurs hors diagonale ont pour produit $r^2$. L'équation caractéristique de la récurrence est celle du sujet. Si ses racines $\alpha$ et $\beta$ sont distinctes, la suite suivante vérifie la récurrence et les deux valeurs initiales

$$
\boxed{D_n(f)=\frac{\alpha^{n+2}-\beta^{n+2}}{\alpha-\beta}}.
$$

Si $\alpha=\beta$, les relations $a_0=2\alpha$ et $r^2=\alpha^2$ donnent, par substitution dans la même récurrence,

$$
\boxed{D_n(f)=(n+2)\alpha^{n+1}}.
$$

### Q1.b

#### Solution

Supposons $r>0$. Choisissons $\delta$ tel que $\cos\delta=a_1/r$ et $\sin\delta=b_1/r$. On obtient

$$
f(\theta)=a_0+2r\cos(\theta-\delta).
$$

Cette formule vaut aussi lorsque $r=0$, avec $\delta=0$. Comme $f$ est positive ou nulle et non identiquement nulle, $a_0\geq 2r$ et $a_0>0$. Le discriminant $a_0^2-4r^2$ est donc positif ou nul.

La somme des racines est $a_0$ et leur produit est $r^2$. Ainsi $\alpha\geq\beta\geq 0$ et $\alpha>0$.

Les extrêmes de $f$ valent $a_0-2r$ et $a_0+2r$, donc

$$
\boxed{m=(\sqrt{\alpha}-\sqrt{\beta})^2}.
$$

$$
\boxed{M=(\sqrt{\alpha}+\sqrt{\beta})^2}.
$$

### Q1.c

#### Solution

Dans les deux cas de Q1.a, on a

$$
D_n(f)=\alpha^{n+1}\sum_{j=0}^{n+1}\left(\frac{\beta}{\alpha}\right)^j.
$$

Puisque $\beta/\alpha\in[0,1]$, la somme est comprise entre $1$ et $n+2$. Sa racine d'ordre $n+1$ tend vers $1$, car $\ln(n+2)/(n+1)\to 0$. Ainsi

$$
\boxed{\lim_{n\to+\infty}D_n(f)^{1/(n+1)}=\alpha}.
$$

### Q2.a

#### Solution

Pour $|\rho|\leq 1$, notons $g_\rho(\psi)=1-2\rho\cos\psi+\rho^2$. Pour $\rho=1$,

$$
g_1(\psi)=4\sin^2(\psi/2).
$$

Au voisinage de zéro, $g_1(\psi)\sim\psi^2$. Au voisinage de $2\pi$, on a $g_1(\psi)\sim(2\pi-\psi)^2$. Le logarithme diffère donc respectivement de $2\ln\psi$ et de $2\ln(2\pi-\psi)$ par un terme borné.

L'intégrabilité de $|\ln x|$ au voisinage de zéro établit la convergence absolue de $I(1)$. Comme $g_{-1}(\psi)=g_1(\psi+\pi)$, le même argument s'applique au zéro situé en $\pi$. **Les intégrales impropres $I(1)$ et $I(-1)$ sont absolument convergentes.**

### Q2.b

#### Solution

Pour tout $\rho\in[-1,1]$, un produit donne

$$
g_\rho(\psi)g_\rho(\psi+\pi)=g_{\rho^2}(2\psi).
$$

Prenons les logarithmes en dehors des éventuels zéros et intégrons sur une période. La translation de $\pi$ conserve l'intégrale. Le changement de variable $u=2\psi$ fait parcourir deux périodes, que compense le facteur $1/2$ du changement de variable. Q2.a justifie ces opérations également aux extrémités. On a donc

$$
\boxed{I(\rho)=\tfrac12 I(\rho^2)}.
$$

Pour $|\rho|<1$, l'itération donne

$$
I(\rho)=2^{-j}I\bigl(\rho^{2^j}\bigr).
$$

Comme $\rho^{2^j}\to 0$, la fonction $\ln g_{\rho^{2^j}}$ tend uniformément vers zéro, donc $I(\rho^{2^j})$ reste borné. Le facteur $2^{-j}$ tend vers zéro : il en résulte $I(\rho)=0$.

Pour $\rho=1$, la relation donne $I(1)=I(1)/2$, donc $I(1)=0$ puisque cette intégrale est finie. Pour $\rho=-1$, elle donne alors $I(-1)=I(1)/2=0$. Finalement, pour tout $\rho\in[-1,1]$,

$$
\boxed{I(\rho)=0}.
$$

### Q2.c

#### Solution

Avec la phase $\delta$ de Q1.b, posons $\rho=-r/\alpha$. Comme $r^2=\alpha\beta$ et $0\leq\beta\leq\alpha$, on a $\rho\in[-1,0]$. Les relations entre les racines donnent

$$
f(\theta)=\alpha\,g_\rho(\theta-\delta).
$$

En effet, le terme constant est $\alpha+r^2/\alpha=a_0$ et le coefficient du cosinus est $2r$. On intègre le logarithme sur une période en interprétant l'intégrale comme impropre aux éventuels zéros de $f$. Par Q2.a et Q2.b,

$$
\boxed{\int_0^{2\pi}\ln f(\theta)\,\mathrm d\theta=2\pi\ln\alpha}.
$$

### Q2.d

#### Solution

Les $n+1$ valeurs propres $\lambda_r$ sont comptées avec multiplicité. Elles sont toutes strictement positives par Q4 de la partie I. Leur produit est $D_n(f)$. Ainsi

$$
\frac{1}{n+1}\sum_{r=0}^{n}\ln\lambda_r=\ln\!\left(D_n(f)^{1/(n+1)}\right).
$$

La limite vaut $\ln\alpha$ par Q1.c et $\alpha>0$. Q2.c donne l'égalité cherchée

$$
\boxed{\lim_{n\to+\infty}\frac{1}{n+1}\sum_{r=0}^{n}\ln\lambda_r =\frac{1}{2\pi}\int_{0}^{2\pi}\ln f(\theta)\,\mathrm d\theta}.
$$

## Partie III

### Q1.a

#### Solution

Notons $p_{n,k}$ le coefficient $p_k$ de l'énoncé afin de faire apparaître sa dépendance en $n$.

$$
p_{n,k}=\frac{(-1)^{k-1}}{k(n+1)}\sum_{r=0}^{n}\lambda_r^k.
$$

Comme les $\lambda_r$ appartiennent à $[m,M]$, on a

$$
|p_{n,k}|\leq \frac{M^k}{k}.
$$

La série converge absolument pour $|t|<1/M$. Notons $\Phi_n(t)$ sa somme. En développant $\ln(1+t\lambda_r)$ et en échangeant la somme finie en $r$ avec la série, on trouve

$$
\Phi_n(t)=\frac{1}{n+1}\sum_{r=0}^{n}\ln(1+t\lambda_r).
$$

Par linéarité des coefficients de Fourier et par le calcul de $A_n(1)$,

$$
A_n(1+tf)=\mathrm{Id}+t A_n(f).
$$

Ses valeurs propres sont les $1+t\lambda_r$, toutes strictement positives car $|t|M<1$. Leur produit est $D_n(1+tf)$, d'où

$$
\boxed{\Phi_n(t)=\frac{1}{n+1}\ln D_n(1+tf)}.
$$

### Q1.b

#### Solution

Pour $|t|<1/M$, la fonction $1+tf$ est strictement positive et reste un polynôme trigonométrique de degré au plus un. Les résultats de la partie II s'appliquent à cette fonction. Par Q1.c et Q2.c de la partie II, le logarithme de la limite de la racine d'ordre $n+1$ du déterminant est la moyenne de $\ln(1+tf)$. Ainsi $\Phi_n(t)$ converge vers

$$
\boxed{\Phi(t)=\frac{1}{2\pi}\int_0^{2\pi}\ln(1+tf(\theta))\,\mathrm d\theta}.
$$

Fixons $s\in\,]0,1/M[$. Pour $|t|\leq s$, le terme d'ordre $k$ de la série du logarithme est majoré en valeur absolue par $(sM)^k/k$. La série converge donc uniformément en $\theta$ et en $t$ sur ce domaine. On intègre terme à terme pour obtenir

$$
\Phi(t)=\sum_{k=1}^{+\infty}p_k^\ast t^k.
$$

$$
\boxed{p_k^\ast=\frac{(-1)^{k-1}}{2\pi k}\int_0^{2\pi} f(\theta)^k\,\mathrm d\theta}.
$$

### Q1.c

#### Solution

Posons $d_{n,j}=p_{n,j}-p_j^\ast$. La borne commune des coefficients donne $|d_{n,j}|\leq 2M^j/j$.

Fixons $t$ avec $0<t<1/M$. Après avoir isolé le terme de degré $k$ dans la série de $\Phi_n-\Phi$ et divisé par $t^k$, la majoration géométrique de la queue donne

$$
|d_{n,k}|\leq \frac{|\Phi_n(t)-\Phi(t)|}{t^k} +\sum_{j=1}^{k-1}|d_{n,j}|t^{j-k} +\frac{2M^{k+1}t}{1-Mt}.
$$

Pour $k=1$, la somme finie est vide. Pour $k>1$, supposons que $d_{n,j}$ tend vers zéro pour tout $j<k$. Dans les deux cas, Q1.b donne

$$
\limsup_{n\to+\infty}|d_{n,k}|\leq \frac{2M^{k+1}t}{1-Mt}.
$$

En faisant tendre $t$ vers zéro, on obtient $d_{n,k}\to 0$, ce qui établit la convergence par récurrence. On multiplie ensuite la convergence $p_{n,k}\to p_k^\ast$ par $(-1)^{k-1}k$ pour conclure

$$
\boxed{\lim_{n\to+\infty}\frac{1}{n+1}\sum_{r=0}^{n}\lambda_r^k =\frac{1}{2\pi}\int_0^{2\pi}f(\theta)^k\,\mathrm d\theta}.
$$

### Q2

#### Solution

Pour une fonction $G$ sur $[m,M]$ dont le composé avec $f$ est intégrable, notons

$$
L_n(G)=\frac{1}{n+1}\sum_{r=0}^{n}G(\lambda_r).
$$

$$
L(G)=\frac{1}{2\pi}\int_0^{2\pi}G(f(\theta))\,\mathrm d\theta.
$$

Q1.c donne $L_n(P)\to L(P)$ pour tout polynôme $P$, par linéarité et parce que la fonction constante de valeur $1$ a la même moyenne des deux côtés.

Pour $F$ continue sur $[m,M]$ et $P$ polynomial, on a

$$
|L_n(F)-L(F)|\leq 2\|F-P\|_\infty+|L_n(P)-L(P)|.
$$

En prenant la limite supérieure en $n$ puis en approchant uniformément $F$ par des polynômes, comme l'autorise l'énoncé, on conclut

$$
\boxed{\lim_{n\to+\infty}\frac{1}{n+1}\sum_{r=0}^{n}F(\lambda_r) =\frac{1}{2\pi}\int_0^{2\pi}F(f(\theta))\,\mathrm d\theta}.
$$

### Q3.a

#### Solution

Soit $\chi=\mathbf 1_{[a,b]}$ avec $m<a<b<M$. Notons $d(x,E)$ la distance du point $x$ à l'ensemble $E$.

Pour $\varepsilon>0$, considérons les fonctions continues suivantes sur $[m,M]$.

$$
\ell_\varepsilon(x)=\min\!\left(1,\frac{d(x,\mathbb R\setminus]a,b[)}{\varepsilon}\right).
$$

$$
u_\varepsilon(x)=\max\!\left(0,1-\frac{d(x,[a,b])}{\varepsilon}\right).
$$

On a $\ell_\varepsilon\leq\chi$ et $\chi\leq u_\varepsilon$. Par Q2 et monotonie,

$$
L(\ell_\varepsilon)\leq\liminf_{n\to+\infty}L_n(\chi).
$$

$$
\limsup_{n\to+\infty}L_n(\chi)\leq L(u_\varepsilon).
$$

Comme $m<M$, la fonction $f$ est un cosinus déphasé d'amplitude non nulle. Les antécédents de $a$ et de $b$ dans $[0,2\pi]$ forment donc un ensemble fini. En particulier, $\chi\circ f$ est intégrable.

Recouvrons ces antécédents par des intervalles ouverts de longueur totale arbitrairement petite. Sur le complémentaire compact, $f(\theta)$ reste à distance strictement positive de $\{a,b\}$.

Pour $\varepsilon$ assez petit, les deux fonctions composées avec $f$ y coïncident avec $\chi\circ f$. Sur les intervalles de recouvrement, les écarts sont bornés par $1$. Ainsi les deux intégrales normalisées tendent vers $L(\chi)$ lorsque $\varepsilon\to 0$. L'encadrement donne

$$
\boxed{\lim_{n\to+\infty}\frac{1}{n+1}\sum_{r=0}^{n}\chi(\lambda_r) =\frac{1}{2\pi}\int_0^{2\pi}\chi(f(\theta))\,\mathrm d\theta}.
$$

### Q3.b

#### Solution

Pour $\chi=\mathbf 1_{\{a\}}$ avec $a\in\,]m,M[$, on utilise le minorant continu nul et le majorant continu

$$
u_\varepsilon(x)=\max\!\left(0,1-\frac{|x-a|}{\varepsilon}\right).
$$

L'ensemble des antécédents de $a$ dans $[0,2\pi]$ est fini. En les recouvrant comme en Q3.a, on obtient $L(u_\varepsilon)\to 0$. L'intégrale de $\chi\circ f$ vaut elle aussi zéro, car cette fonction est nulle en dehors d'un ensemble fini. D'après Q2,

$$
\boxed{\lim_{n\to+\infty}\frac{\#\{r\in\{0,\ldots,n\}\mid \lambda_r=a\}}{n+1}=0}.
$$

L'égalité de Q3.a vaut donc également pour un singleton.

### Q3.c

#### Solution

Chaque indice $r$ représente une valeur propre avec sa multiplicité. Ainsi $L_n(\chi)$ est exactement la proportion cherchée pour $\chi=\mathbf 1_{[a,b]}$. L'intégrande $\chi(f(\theta))$ est l'indicatrice de l'image réciproque de $[a,b]$. Celle-ci est une réunion finie d'intervalles sur une période. En notant $\operatorname{long}$ leur longueur totale, Q3.a donne

$$
\boxed{\tau=\frac{\operatorname{long}\!\bigl(f^{-1}([a,b])\cap[0,2\pi[\bigr)}{2\pi}}.
$$

### Q3.d

#### Solution

Ouvrir l'intervalle $[a,b]$ retire exactement les valeurs propres égales à $a$ ou à $b$. Par Q3.b, les proportions correspondantes tendent toutes deux vers zéro. **La limite reste $\tau$.** Dans la formule de Q3.c, le retrait des antécédents des deux bornes conserve également la longueur totale.

### Q3.e

#### Solution

Les valeurs données conduisent à $f(\theta)=1+\cos\theta$, avec $a=1$ et $b=3/2$. La condition $f(\theta)\in[1,3/2]$ équivaut à $\cos\theta\in[0,1/2]$. Sur $[0,2\pi[$, l'image réciproque est

$$
f^{-1}([1,3/2])\cap[0,2\pi[=[\pi/3,\pi/2]\cup[3\pi/2,5\pi/3].
$$

La longueur totale est $\pi/3$. La proportion limite vaut

$$
\boxed{\tau=\frac16}.
$$

Cela représente environ $16{,}7\,\%$ des valeurs propres.

## Bilan

Le déterminant tridiagonal tend, après extraction de sa racine d'ordre $n+1$, vers la moyenne géométrique de $f$. La répartition asymptotique du spectre se lit en mesurant la longueur des ensembles où $f$ prend ses valeurs dans l'intervalle considéré.
