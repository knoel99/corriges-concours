# Mines-Ponts PSI — Maths 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/00bef6ead2daecbcb5d7da380e7722f4277df189#diff-5c0aac7185430c918e27dc0dde64f191be08c4d7ed7c993796db0ea5bf617431) |

## Présentation du sujet

Le problème « Matrices de Hurwitz » comporte 21 questions en quatre parties. Les trois premières étudient respectivement la réduction réelle des matrices diagonalisables sur $\mathbb C$, les supplémentaires stables et un critère polynomial de Hurwitz. La dernière relie la position des valeurs propres d'une matrice réelle semi-simple à la décroissance des solutions de $X'=MX$.

On prend $\chi_M(X)=\det(XI_n-M)$ et l'on note
$$M(a,b)=\begin{pmatrix}a&b\\-b&a\end{pmatrix}.$$

## Partie I — Matrices semi-simples

### Q1
#### Solution

Le polynôme caractéristique de $A$ est
$$\begin{aligned}
\chi_A(X)&=(X-1)(X-3)+1\\
&=(X-2)^2.
\end{aligned}$$
Si $A$ était diagonalisable sur $\mathbb C$, elle serait semblable à $2I_2$. Elle serait alors égale à $2I_2$. Son coefficient d'indice $(1,2)$ vaut pourtant $1$. **La matrice $A$ n'est pas semi-simple.**

### Q2
#### Solution

On calcule
$$\begin{aligned}
\chi_B(X)&=(X-3)(X-1)+10\\
&=(X-2)^2+9.
\end{aligned}$$
Les valeurs propres $2+3i$ et $2-3i$ sont distinctes : **$B$ est semi-simple**.

Pour $2+3i$, un vecteur propre est $V=(2,-1+3i)^{\mathsf T}$. Soient $U=\Re V$ et $W=\Im V$. En séparant les parties réelle et imaginaire de $BV=(2+3i)V$, on obtient
$$\begin{aligned}
BU&=2U-3W,\\
BW&=3U+2W.
\end{aligned}$$
La matrice de colonnes $U,W$ est
$$Q=\begin{pmatrix}2&0\\-1&3\end{pmatrix}.$$
Son déterminant vaut $6$ et $BQ=QM(2,3)$. Ainsi
$$\boxed{B=QM(2,3)Q^{-1}}$$
avec $(a,b)=(2,3)$.

### Q3
#### Solution

Les deux valeurs propres de $M$ étant distinctes, $M$ est diagonalisable sur $\mathbb C$. Soit $V=U+iW$ un vecteur propre pour $\mu=a+ib$, avec $U,W$ réels. Comme $M$ est réelle, $\overline V$ est propre pour $\overline\mu$.

Les vecteurs $V,\overline V$ sont indépendants et appartiennent tous deux au sous-espace complexe engendré par $U,W$. Ainsi $U,W$ forment une base de $\mathbb C^2$, donc aussi une base réelle de $\mathbb R^2$.

L'identité $MV=\mu V$ donne
$$\begin{aligned}
MU&=aU-bW,\\
MW&=bU+aW.
\end{aligned}$$
Dans la base $(U,W)$, la matrice est $M(a,b)$. **La similitude avec ce bloc est donc réelle.**

### Q4
#### Solution

Une matrice diagonalisable sur $\mathbb R$ l'est sur $\mathbb C$. Si $\chi_M$ possède deux racines conjuguées non réelles, Q3 donne également la semi-simplicité.

Réciproquement, supposons $M$ semi-simple. Si une racine de $\chi_M$ est non réelle, l'autre est sa conjuguée car $\chi_M$ est réel : on est dans le cas ii). Sinon, les deux racines sont réelles. Si elles sont distinctes, deux vecteurs propres réels associés forment une base de $\mathbb R^2$. Si elles sont égales à $\lambda$, la diagonalisabilité complexe impose $M=\lambda I_2$. Dans les deux cas, i) est satisfaite. **L'alternative i) ou ii) est nécessaire et suffisante.**

### Q5
#### Solution

Dans une matrice presque diagonale, le bloc $D$ est déjà diagonal. Chaque bloc $M(a_j,b_j)$ a les deux valeurs propres distinctes $a_j\pm ib_j$, puisque $b_j\ne0$. Par multiplication directe, $(1,\pm i)^{\mathsf T}$ est un vecteur propre pour $a_j\pm ib_j$, avec le même choix de signe.

En réunissant les bases propres complexes des différents blocs, prolongées par zéro sur les autres blocs, on obtient une base propre de $\mathbb C^n$. La diagonalisabilité complexe se conserve par similitude. **Ainsi $N$ est semi-simple.**

### Q6
#### Solution

Soient $\rho_1,\ldots,\rho_s$ les racines réelles distinctes de $\chi_N$, de multiplicités $m_1,\ldots,m_s$. Notons $\mu_j=a_j+ib_j$, pour $1\le j\le h$, ses racines distinctes de partie imaginaire strictement positive, de multiplicités $d_j$. Le polynôme étant réel et unitaire, la conjugaison conserve les multiplicités et
$$\boxed{\chi_N(X)=\prod_{i=1}^{s}(X-\rho_i)^{m_i}\prod_{j=1}^{h}\big[(X-\mu_j)^{d_j}(X-\overline{\mu_j})^{d_j}\big].}$$
En particulier, $\sum_i m_i+2\sum_j d_j=n$.

Supposons $N$ semi-simple. Pour chaque $\rho_i$, une base réelle de $\ker_{\mathbb R}(N-\rho_i I_n)$ est une base du noyau complexe sur $\mathbb C$ : toute solution complexe a ses parties réelle et imaginaire dans le noyau réel, et la liberté réelle de vecteurs réels entraîne leur liberté complexe. Cette base a donc $m_i$ éléments.

Pour chaque $\mu_j$, choisissons une base propre complexe $(V_{j,k})_{1\le k\le d_j}$ de son espace propre. Les conjugués forment une base de l'espace propre de $\overline{\mu_j}$. Dans la base de $\mathbb C^n$ ainsi constituée, remplaçons chaque couple $V_{j,k},\overline{V_{j,k}}$ par $\Re V_{j,k},\Im V_{j,k}$. Le changement est inversible puisque les deux vecteurs initiaux se retrouvent par somme et différence avec $i\Im V_{j,k}$ à partir de $\Re V_{j,k}$. La nouvelle base complexe est constituée de $n$ vecteurs réels : c'est une base de $\mathbb R^n$ sur $\mathbb R$.

Dans cette base, chaque $\rho_i$ fournit $m_i$ entrées diagonales. Par le calcul de Q3, chaque $\mu_j$ fournit $d_j$ blocs $M(a_j,b_j)$. **$N$ est donc semblable sur $\mathbb R$ à une matrice presque diagonale.** Ici $p=\sum_i m_i$ et $q=\sum_j d_j$.

## Partie II — Une caractérisation des matrices diagonalisables de $M_n(\mathbb C)$

### Q7
#### Solution

Si tous les $v_k$ appartenaient à $F$, le sous-espace qu'ils engendrent y serait inclus. Or ils engendrent $E$. Il existe donc $v_k\notin F$.

Si $c v_k\in F$ avec $c\ne0$, on peut diviser par $c$. Cela donnerait $v_k\in F$, ce qui contredit le choix du vecteur. D'où
$$\boxed{F\cap\mathbb C v_k=\{0\}.}$$

### Q8
#### Solution

La droite $\mathbb C v_k$ de Q7 est stable par $u$, car $v_k$ est propre. Elle appartient à $\mathcal A$, donc $1\in L$. Pour tout $H\in\mathcal A$, la somme $F+H$ est directe, si bien que $\dim H\le n-\dim F$. Ainsi $L$ est une partie non vide et finie de $\mathbb N^*$. **Elle possède un maximum $r$, réalisé par un élément de $\mathcal A$.**

### Q9
#### Solution

Soit $H\in\mathcal A$ de dimension $r$. Si $F+H\ne E$, l'un des vecteurs de la base propre, noté $v_k$, est hors de $F+H$. Alors $H'=H\oplus\mathbb C v_k$ est stable par $u$.

Soit $h+c v_k\in F$ avec $h\in H$. Si $c\ne0$, alors $v_k\in F+H$, ce qui contredit le choix de $v_k$. Donc $c=0$. Il reste $h\in F\cap H$, donc $h=0$.

Ainsi $H'\in\mathcal A$ serait de dimension $r+1$, ce qui est impossible. **On a $E=F\oplus H$ et l'on prend $G=H$.**

### Q10
#### Solution

Soit $S$ la somme des espaces propres de $u$. Si $u$ n'était pas diagonalisable, $S$ serait strictement inclus dans $E$. On pourrait alors compléter une base de $S$ jusqu'à $n-1$ vecteurs indépendants. La famille obtenue engendrerait un hyperplan $H$ contenant $S$.

Par hypothèse, $H$ admet un supplémentaire stable, nécessairement une droite $\mathbb C v$. Par stabilité, $u(v)$ est un multiple de $v$. Le générateur $v$ est donc un vecteur propre et appartient à $S$, puis à $H$. Cela contredit le caractère direct de la somme. Ainsi $u$ est diagonalisable.

La réciproque résulte de Q9. Le sous-espace nul et $E$ ont respectivement pour supplémentaires stables $E$ et $\{0\}$. Par passage à l'endomorphisme canoniquement associé : **une matrice de $M_n(\mathbb C)$ est diagonalisable si et seulement si tout sous-espace de $\mathbb C^n$ admet un supplémentaire stable par cette matrice.**

## Partie III — Polynômes de Hurwitz

### Q11
#### Solution

Pour $x\ge0$, tous les termes $a_kx^k$ sont positifs ou nuls et le terme constant est strictement positif. Ainsi $P(x)\ge a_0>0$. **Toute racine réelle de $P$ est strictement négative.**

### Q12
#### Solution

Soit $R$ un diviseur réel d'un polynôme de Hurwitz $S$. Il existe $H\in\mathbb R[X]$ tel que $S=RH$. Toute racine complexe de $R$ annule $S$ et a donc une partie réelle strictement négative. **$R$ est de Hurwitz.** Cela inclut le cas d'un diviseur constant non nul, qui n'a pas de racine.

### Q13
#### Solution

Notons $c>0$ le coefficient dominant. Si l'irréductible $P$ est de degré $1$, il s'écrit $c(X-\rho)$. Comme $\rho<0$, ses deux coefficients sont strictement positifs.

Sinon, $P$ est de degré $2$ et a deux racines $a\pm ib$. On a $a<0$ et $b\ne0$, d'où
$$P(X)=c\bigl(X^2-2aX+a^2+b^2\bigr).$$
Comme $-2a>0$ et $a^2+b^2>0$, **tous les coefficients de $P$ sont strictement positifs**.

### Q14
#### Solution

**Oui.** Pour $n=2$, les racines de $Q$, comptées avec multiplicité, sont
$$2z_1,\quad z_1+z_2,\quad z_1+z_2,\quad 2z_2.$$
Si $z_1,z_2$ sont réels, on applique Q11 à $Q$. Elle donne $2z_1<0$ et $2z_2<0$. Sinon, puisque $P$ est réel, ses racines sont conjuguées. Leur somme est alors une racine réelle de $Q$, égale à $2\Re z_1$, donc strictement négative. Dans les deux cas, $P$ est de Hurwitz.

### Q15
#### Solution

Notons $p=\deg A$ et $q=\deg B$. Leurs coefficients sont notés $a_i$ et $b_j$. Pour $0\le k\le p+q$, le coefficient de $X^k$ dans $AB$ vaut
$$c_k=\sum_{i=\max(0,k-q)}^{\min(p,k)}a_i b_{k-i}.$$
Cette somme est non vide : $i=\min(p,k)$ vérifie $0\le k-i\le q$. Tous ses termes étant strictement positifs, **$c_k>0$ à chaque degré de $0$ à $p+q$.**

### Q16
#### Solution

Les polynômes $P$ et $Q$ définis par les produits du sujet sont unitaires. Si $P$ est de Hurwitz, toutes les sommes $z_k+z_l$ ont une partie réelle strictement négative, donc $Q$ est également de Hurwitz. Tout polynôme réel unitaire de Hurwitz est produit de facteurs irréductibles unitaires qui sont de Hurwitz par Q12. Leurs coefficients sont strictement positifs par Q13, et ceux du produit le sont par applications successives de Q15. Cela vaut pour $P$ et $Q$.

Réciproquement, supposons leurs coefficients strictement positifs. La réalité de $P$ assure que le conjugué de chaque racine $z_k$ est encore une racine. Choisissons un indice $l$ tel que $z_l=\overline{z_k}$. Ainsi $2\Re z_k$ est une racine réelle de $Q$. Par Q11, elle est strictement négative. Toutes les racines de $P$ appartiennent donc au demi-plan ouvert de gauche. **L'équivalence est démontrée.**

## Partie IV — Système différentiel de matrice associée semi-simple

### Q17
#### Solution

Écrivons $M=RTR^{-1}$ avec $R$ réelle inversible. Pour une solution $X$ de $(S)$, posons $Y=R^{-1}X$. La multiplication par $R^{-1}$ est une application linéaire fixe et commute avec la dérivation. On obtient
$$\begin{aligned}
Y'&=R^{-1}MX\\
&=TY.
\end{aligned}$$
Réciproquement, si $Y'=TY$, alors $X=RY$ résout $(S)$. En particulier, pour chaque $i$,
$$\boxed{x_i(t)=\sum_{j=1}^n r_{ij}y_j(t).}$$

### Q18
#### Solution

Le système s'écrit $x'=ax+by$ et $y'=-bx+ay$. En prenant $z=x+iy$, ces deux équations équivalent, par identification des parties réelle et imaginaire, à
$$\boxed{z'=(a-ib)z.}$$
Sa solution de valeur initiale $u+iv$ est $z(t)=(u+iv)e^{(a-ib)t}$. Les coordonnées cherchées sont donc
$$\begin{aligned}
x(t)&=e^{at}\bigl(u\cos(bt)+v\sin(bt)\bigr),\\
y(t)&=e^{at}\bigl(-u\sin(bt)+v\cos(bt)\bigr).
\end{aligned}$$

Pour $B$, utilisons $Q$ de Q2 et posons $J=M(0,1)$. La formule précédente pour le bloc $M(2,3)$ fait intervenir $\cos(3t)I_2+\sin(3t)J$, en facteur de $e^{2t}$. Or $QJQ^{-1}=(B-2I_2)/3$. Par Q17, pour toute valeur initiale $X_0$,
$$\boxed{X(t)=e^{2t}\left(\cos(3t)I_2+\frac{\sin(3t)}{3}(B-2I_2)\right)X_0.}$$

### Q19
#### Solution

La convergence de toutes les coordonnées vers zéro équivaut à celle du vecteur vers zéro ; par Q17, elle se conserve dans les deux sens par changement de base.

Si $M$ est diagonalisable sur $\mathbb R$, les coordonnées dans une base propre sont $u_j e^{\lambda_j t}$. Elles tendent toutes vers zéro pour tout choix des $u_j$ si et seulement si chaque $\lambda_j<0$. Dans l'autre cas de Q4, on passe au bloc $M(a,b)$ de Q3. Par Q18, le module de la solution complexe vaut $e^{at}|z(0)|$, qui tend vers zéro pour toute condition initiale si et seulement si $a<0$.

La condition est donc
$$\boxed{\forall\lambda\in\operatorname{Sp}_{\mathbb C}(M),\quad \Re\lambda<0.}$$
Il n'y a pas de condition supplémentaire sur les parties imaginaires.

### Q20
#### Solution

Soit $\Phi$ une solution de $\Phi'=T\Phi$ et soit $\beta>0$ fourni par (C). Pour $f(t)=e^{2\beta t}\|\Phi(t)\|^2$, on a
$$\begin{aligned}
f'(t)&=2e^{2\beta t}\bigl(\beta\|\Phi(t)\|^2+\langle T\Phi(t),\Phi(t)\rangle\bigr)\\
&\le0.
\end{aligned}$$
Ainsi $f(t)\le f(0)$ pour $t\ge0$. En prenant la racine carrée,
$$\boxed{\|\Phi(t)\|\le e^{-\beta t}\|\Phi(0)\|.}$$
Cette estimation établit $A_3$ pour $(S^*)$. On prend $\alpha=\beta$ et $k=1$.

### Q21
#### Solution

**$A_3\Rightarrow A_2$.** Pour toute solution, le majorant de $A_3$ tend vers zéro puisque $\alpha>0$.

Pour les deux implications suivantes, la semi-simplicité et Q6 permettent d'écrire $M=RTR^{-1}$ avec $T$ presque diagonale.

**$A_2\Rightarrow A_1$.** Si toutes les solutions pour $M$ tendent vers zéro, il en est de même pour $T$ par Q17. Prenons une condition initiale non nulle sur un seul bloc et nulle ailleurs. Sur une droite de valeur propre $\rho$, la norme est multipliée par $e^{\rho t}$. Sur un bloc $M(a,b)$, elle est multipliée par $e^{at}$ d'après Q18. La convergence impose donc $\rho<0$ sur chaque droite et $a<0$ sur chaque plan. Ainsi $\chi_M$ est de Hurwitz.

**$A_1\Rightarrow A_3$.** Posons
$$\beta=-\max_{\lambda\in\operatorname{Sp}_{\mathbb C}(M)}\Re\lambda>0.$$
Notons $u_i$ les coordonnées de $Y$ sur les droites de $T$. Notons $w_j\in\mathbb R^2$ ses composantes sur les plans. Comme $\langle M(a,b)w,w\rangle=a\|w\|^2$, on a
$$\begin{aligned}
\langle TY,Y\rangle
&=\sum_i\rho_i u_i^2+\sum_j a_j\|w_j\|^2\\
&\le-\beta\|Y\|^2.
\end{aligned}$$
Par Q20, les solutions pour $T$ satisfont l'estimation avec $k=1$. Par continuité des applications linéaires en dimension finie, il existe des constantes $c,d>0$ telles que $\|RY\|\le c\|Y\|$ et $\|R^{-1}X\|\le d\|X\|$. Pour toute solution $\Phi$ de $(S)$, appliquons l'estimation à $R^{-1}\Phi$. Pour $t\ge0$, il vient
$$\|\Phi(t)\|\le cd\,e^{-\beta t}\|\Phi(0)\|.$$
C'est $A_3$ avec des constantes indépendantes de la solution. Finalement,
$$\boxed{A_1\ \Longleftrightarrow\ A_2\ \Longleftrightarrow\ A_3.}$$

## Bilan

Une matrice réelle semi-simple se réduit sur $\mathbb R$ en droites propres et en plans associés aux paires de valeurs propres conjuguées. Sur chaque bloc, la partie réelle de la valeur propre fixe le taux exponentiel. Sa stricte négativité sur tout le spectre équivaut à la fois à la convergence de toutes les solutions vers zéro et à une estimation exponentielle uniforme.
