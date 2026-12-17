# ENS PC — Mathématiques-informatique 2008 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, est commune en PC (groupe I) aux ENS de Paris et de Lyon. Ses **29 questions** portent sur les ensembles convexes. La première partie relie les cônes à la programmation linéaire. La deuxième passe des volumes aux points entiers par le théorème de Minkowski. Les deux dernières étudient les réseaux, puis l’approximation des minima successifs par réduction de base.

Les vecteurs sont écrits en colonnes. Les inégalités vectorielles se lisent coordonnée par coordonnée. On note $e_i$ les vecteurs de la base canonique.

## Partie 1 — Lemme de Farkas et théorème de dualité

### Q1.1

#### Solution

Si $Cx\le0$ et $Cy\le0$, la linéarité donne, pour $\lambda,\mu\ge0$,

$$
C(\lambda x+\mu y)\le0.
$$

Si $x=Au$ et $y=Av$ avec $u,v\ge0$, alors

$$
\lambda x+\mu y=A(\lambda u+\mu v).
$$

Les composantes du nouveau vecteur de coefficients sont positives ou nulles. **Les deux ensembles sont des cônes.**

Un cône est convexe en prenant des coefficients de somme $1$. Il est stable par multiplication par un réel positif ou nul en prenant $\mu=0$. Réciproquement, supposons ces deux stabilités vérifiées et prenons $x,y\in K$. Si $s=\lambda+\mu$ est strictement positif, la convexité donne

$$
\frac{\lambda}{s}x+\frac{\mu}{s}y\in K.
$$

La multiplication par $s$ donne la combinaison voulue. Si $s=0$, les deux coefficients sont nuls et la stabilité par multiplication par zéro donne le résultat. **On a donc l’équivalence demandée.**

Enfin, notons $H(c)$ le demi-espace défini par $c\cdot x\le0$. Si les lignes de $C$ sont les $c_j^{\mathsf T}$, la lecture de $Cx\le0$ ligne par ligne donne

$$
\boxed{K=\bigcap_{j=1}^{m}H(c_j).}
$$

### Q1.2

#### Solution

**a)** Pour chaque $x\in K$, l’inégalité $z\cdot x\le1$ définit un convexe en $z$. Leur intersection **$K^*$ est convexe**.

**b)** Si $x\in K$, tout $z\in K^*$ vérifie $x\cdot z\le1$ par symétrie du produit scalaire. Ainsi **$K\subseteq(K^*)^*$**.

**c)** Supposons que $K$ soit un cône et fixons $z\in K^*$. Pour chaque $x\in K$, on a $t(z\cdot x)\le1$ pour tout $t>0$. En divisant par $t$ puis en le faisant tendre vers l’infini, on obtient $z\cdot x\le0$. La réciproque est immédiate. Ainsi

$$
\boxed{K^*=\bigcap_{x\in K}H(x).}
$$

Les inégalités homogènes sont stables par combinaison positive, donc **$K^*$ est un cône**.

**d)** Si les $a_j$ engendrent $K$, il suffit de tester l’inégalité précédente sur les $a_j$, car elle passe à toute combinaison positive. Pour la matrice $A$ de ces colonnes, on obtient le système $A^{\mathsf T}z\le0$, soit

$$
\boxed{K^*=\bigcap_{j=1}^{m}H(a_j).}
$$

Le polaire est polyédral.

**e)** Supposons $K$ défini par $Cx\le0$. Pour chaque ligne $c_j^{\mathsf T}$, on a $c_j\in K^*$. Tout $x\in(K^*)^*$ vérifie donc $c_j\cdot x\le0$ par c) appliqué au cône $K^*$. Ainsi $Cx\le0$. Avec b), il vient

$$
\boxed{(K^*)^*=K.}
$$

### Q1.3

#### Solution

**1. Validité des opérations et arrêts.** On identifie une base à son ensemble $D$ d’indices. Le rang de $A$ assure l’existence d’une première base. La décomposition de $b$ est unique. Si une coordonnée est négative, on prend le plus petit indice $h$ d’une telle coordonnée. La forme $x\mapsto c\cdot x$ de l’étape 3 est celle qui lit la coordonnée d’indice $h$.

La forme s’annule sur l’espace engendré par les colonnes de $D$ autres que $a_h$. Si un indice $k$ vérifie $c\cdot a_k<0$, on prend le plus petit d’entre eux. La colonne $a_k$ est alors hors de cet espace. **L’échange donne encore une base.**

À l’arrêt en étape 2, on prolonge les $\mu_j$ par zéro hors de $D$. On obtient **$b=Ay$ avec $y\ge0$**. À l’arrêt en étape 3, on a

$$
\begin{aligned}
c\cdot b&=\mu_h,\\
\mu_h&<0,\\
A^{\mathsf T}c&\ge0.
\end{aligned}
$$

Par Q1.2 d), **$-c\in K^*$**.

**2. Terminaison.** Une exécution infinie répéterait une base puisqu’il n’y en a qu’un nombre fini. Sur le cycle ainsi obtenu, soit $r$ le plus grand indice qui change de statut. En décalant si nécessaire le point de départ du cycle, on voit $r$ sortir à un pivot $p$, puis rentrer à un pivot $q$.

Notons $D_p$ la base juste avant la sortie de $r$. Les coordonnées de $b$ dans cette base sont les $\mu_j$. Désignons par $c_q$ la forme juste avant le retour de $r$. On a $c_q\cdot b<0$ puisque l’étape 2 du pivot $q$ a désigné un coefficient négatif. Or

$$
c_q\cdot b=\sum_{j\in D_p}\mu_j(c_q\cdot a_j).
$$

* Si $j<r$, on a $\mu_j\ge0$ par minimalité de l’indice sortant en $p$. De même, $c_q\cdot a_j\ge0$ par minimalité de l’indice entrant en $q$.
* Pour $j=r$, les deux facteurs sont strictement négatifs.
* Si $j>r$, la colonne est restée dans la base et ne sort pas en $q$. On a donc $c_q\cdot a_j=0$.

La somme est strictement positive, contradiction. **L’algorithme termine.**

**3. Alternative de Farkas.** Les deux arrêts possibles donnent les deux branches du lemme.

* Il existe $y\ge0$ tel que $Ay=b$.
* Il existe $c$ tel que $c\cdot b<0$ et $A^{\mathsf T}c\ge0$. De plus, $c$ est orthogonal aux $n-1$ colonnes indépendantes de la dernière base autres que $a_h$.

Elles sont incompatibles car, dans le premier cas,

$$
c\cdot b=(A^{\mathsf T}c)\cdot y
$$

est positif ou nul dès que $A^{\mathsf T}c\ge0$. **Une et une seule des deux possibilités est réalisée.**

### Q1.4

#### Solution

**1. Du cône engendré au cône polyédral.** Soit $K$ engendré par les colonnes de $A$. Prenons $b\notin K$. Le lemme de Farkas généralisé donne $c$ tel que $A^{\mathsf T}c\ge0$ et $c\cdot b<0$. Ainsi $-c$ appartient à $K^*$ et son produit scalaire avec $b$ est strictement positif. D’après Q1.2 c), $b$ n’appartient pas au bipolaire. Avec Q1.2 b), on obtient

$$
\boxed{(K^*)^*=K.}
$$

Posons $S=\operatorname{Vect}(a_1,\ldots,a_m)$ et $r=\dim S$. Les équations d’appartenance à $S$ s’écrivent à l’aide d’une base de $S^\perp$, chaque égalité donnant deux inégalités opposées. Si $r=0$, elles suffisent puisque $K=\{0\}$.

Pour $r\ge1$, à chaque famille libre de $r-1$ colonnes, associons les deux vecteurs unitaires de son orthogonal **dans $S$**. Conservons ceux qui vérifient $A^{\mathsf T}z\le0$. On obtient une famille finie $F$ de vecteurs de $K^*$.

Si $b\in S\setminus K$, le rang de la famille augmentée de $b$ vaut $r$. Le lemme donne alors un séparateur $-c$ orthogonal à $r-1$ colonnes indépendantes. Sa projection orthogonale sur $S$ conserve ses produits scalaires avec les colonnes et avec $b$. Elle est donc non nulle et, une fois normalisée, fournit $z\in F$ tel que $z\cdot b>0$. Par conséquent

$$
K=S\cap\bigcap_{z\in F}H(z).
$$

**Le cône $K$ est polyédral.**

**2. Réciproque.** Soit $K$ défini par $Cx\le0$. Si $J$ est engendré par les colonnes de $C^{\mathsf T}$, la question Q1.2 d) donne $J^*=K$.

Comme $J$ est polyédral d’après le premier point, écrivons $J=\{z\mid Dz\le0\}$. Soit $L$ le cône engendré par les colonnes de $D^{\mathsf T}$. Alors $L^*=J$ et, par le premier point, $L=J^*$. Ainsi **$K=L$ est engendré**.

### Q1.5

#### Solution

**Critère de faisabilité.** L’existence de $x$ tel que $Ax\le b$ équivaut à celle de $u,v,s$ positifs ou nuls tels que

$$
\begin{pmatrix}A&-A&I_n\end{pmatrix}
\begin{pmatrix}u\\v\\s\end{pmatrix}=b.
$$

On prend les parties positive et négative de $x$ puis $s=b-Ax$. En sens inverse, on pose $x=u-v$. Pour qu’une forme de vecteur $y$ soit positive ou nulle sur les deux premiers blocs de colonnes, il faut et il suffit que $A^{\mathsf T}y\ge0$ et $-A^{\mathsf T}y\ge0$. Le dernier bloc impose $y\ge0$. Par Farkas, **le système est réalisable si et seulement si $y\cdot b\ge0$ pour tout $y\ge0$ tel que $A^{\mathsf T}y=0$.**

**Dualité.** Notons $P$ l’ensemble des $x$ vérifiant $Ax\le b$. L’ensemble dual $D$ est celui des $y\ge0$ vérifiant $A^{\mathsf T}y=c$. Supposons ces deux ensembles non vides. Pour tout couple réalisable, l’identité

$$
b\cdot y-c\cdot x=y\cdot(b-Ax)
$$

donne $c\cdot x\le b\cdot y$. Cherchons un couple qui vérifie aussi l’inégalité contraire. Il manque un bloc au second membre imprimé. Avec un zéro scalaire à la quatrième ligne et un zéro vectoriel à la dernière, le système complet est

$$
\begin{pmatrix}
 A&0\\
 0&A^{\mathsf T}\\
 0&-A^{\mathsf T}\\
 -c^{\mathsf T}&b^{\mathsf T}\\
 0&-I_n
\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}
\le
\begin{pmatrix}b\\c\\-c\\0\\0_n\end{pmatrix}.
$$

Soient $\alpha,\beta,\gamma,t,\delta$ les cinq multiplicateurs positifs ou nuls annulant les colonnes de la matrice. Posons $h=\beta-\gamma$. Les deux blocs de colonnes donnent

$$
\begin{aligned}
A^{\mathsf T}\alpha&=tc,\\
Ah+tb&=\delta.
\end{aligned}
$$

Il faut montrer que $S=\alpha\cdot b+h\cdot c$ est positif ou nul.

* Si $t>0$, en utilisant les deux relations on a

$$
\begin{aligned}
tS&=t\alpha\cdot b+h\cdot A^{\mathsf T}\alpha\\
&=\alpha\cdot\delta.
\end{aligned}
$$

D’où $S\ge0$.

* Si $t=0$, prenons $x_0$ et $y_0$ réalisables, ce que garantit l’hypothèse. Puisque $A^{\mathsf T}\alpha=0$ et $Ah=\delta$, il vient

$$
S=\alpha\cdot(b-Ax_0)+y_0\cdot\delta.
$$

Les deux termes sont positifs ou nuls.

Le critère donne donc un couple $(x_*,y_*)$ réalisable dont les valeurs coïncident. Tout objectif primal est majoré par $b\cdot y_*$ et tout objectif dual est minoré par $c\cdot x_*$. **Les deux optimums sont atteints** et

$$
\boxed{\max_{x\in P}c\cdot x=\min_{y\in D}b\cdot y.}
$$

## Partie 2 — Corps convexes, normes et premier théorème de Minkowski

### Q2.1

#### Solution

**1. Définition et récurrence.** Pour $x>0$, l’intégrande est équivalent à $t^{x-1}$ en zéro et négligeable devant $t^{-2}$ à l’infini. **L’intégrale converge.** Sur un segment de la demi-droite ouverte, intégrons par parties en dérivant $t^x$ et en prenant pour primitive de $e^{-t}$ la fonction $-e^{-t}$. Comme le terme de bord $-t^xe^{-t}$ tend vers zéro aux deux extrémités, il vient

$$
\boxed{\Gamma(x+1)=x\Gamma(x).}
$$

**2. Produit.** Soient $p,q>0$. L’intégrale

$$
B=\int_0^1(1-v)^{p-1}v^{q-1}\,\mathrm dv
$$

converge par comparaison aux puissances aux deux bornes. Fixons $0<2\delta<R$. Intégrons $e^{-(s+t)}s^{p-1}t^{q-1}$ sur le triangle défini par $s,t\ge\delta$ et $s+t\le R$. Posons $u=s+t$. À $u$ fixé, $t$ parcourt $[\delta,u-\delta]$. Avec $t=uv$, l’intégrale du triangle vaut

$$
I_{\delta,R}=\int_{2\delta}^R e^{-u}u^{p+q-1}
\left(\int_{\delta/u}^{1-\delta/u}(1-v)^{p-1}v^{q-1}\,\mathrm dv\right)\mathrm du.
$$

Prolongeons l’intégrande extérieur par zéro en dessous de $2\delta$. Il est dominé sur $]0,R]$ par $B e^{-u}u^{p+q-1}$, intégrable. Par convergence dominée, lorsque $\delta$ tend vers zéro,

$$
I_{\delta,R}\longrightarrow B\int_0^R e^{-u}u^{p+q-1}\,\mathrm du.
$$

Le triangle contient le carré $[\delta,R/2]^2$ et est inclus dans $[\delta,R]^2$. Par positivité, les intégrales sur ces carrés encadrent $I_{\delta,R}$. Chacune est un produit d’intégrales simples et tend vers $\Gamma(p)\Gamma(q)$ lorsqu’on fait tendre d’abord $\delta$ vers zéro puis $R$ vers l’infini. On en déduit

$$
\boxed{\Gamma(p)\Gamma(q)=\Gamma(p+q)\int_0^1(1-v)^{p-1}v^{q-1}\,\mathrm dv.}
$$

### Q2.2

#### Solution

Par homothétie, pour $R\ge0$,

$$
\boxed{V_{r,n}(R)=R^n V_{r,n}(1).}
$$

Pour $n\ge2$, fixons la dernière coordonnée à $t\in[-1,1]$. La section de la boule unité est alors la boule de dimension $n-1$ et de rayon $(1-|t|^r)^{1/r}$. Par symétrie puis avec $v=t^r$, on obtient

$$
\begin{aligned}
V_{r,n}(1)&=2V_{r,n-1}(1)\int_0^1(1-t^r)^{(n-1)/r}\,\mathrm dt\\
&=\frac{2V_{r,n-1}(1)}{r}\int_0^1(1-v)^{(n-1)/r}v^{1/r-1}\,\mathrm dv.
\end{aligned}
$$

Par Q2.1 avec $p=1+(n-1)/r$ et $q=1/r$, la récurrence s’écrit

$$
V_{r,n}(1)\Gamma(1+n/r)=2\Gamma(1+1/r)V_{r,n-1}(1)\Gamma(1+(n-1)/r).
$$

La boule unité en dimension $1$ est $[-1,1]$. Une récurrence donne donc

$$
\boxed{V_{r,n}(1)=\frac{\bigl(2\Gamma(1+1/r)\bigr)^n}{\Gamma(1+n/r)}.}
$$

Comme $\Gamma(1)=1$, on a $\Gamma(n+1)=n!$. Avec les deux paramètres égaux à $1/2$, le changement $v=\sin^2\theta$ dans l’intégrale de Q2.1 donne $\Gamma(1/2)^2=\pi$. La positivité et la récurrence donnent $2\Gamma(3/2)=\sqrt{\pi}$. Finalement,

$$
\boxed{V_{1,n}(1)=\frac{2^n}{n!}}
$$

$$
\boxed{V_{2,n}(1)=\frac{\pi^{n/2}}{\Gamma(1+n/2)}.}
$$

### Q2.3

#### Solution

Soient $x,y\in\overline K$. Prenons deux suites $(x_k)$ et $(y_k)$ de $K$ convergeant respectivement vers ces points. Pour $t\in[0,1]$, les combinaisons convexes $tx_k+(1-t)y_k$ appartiennent toutes au convexe initial et tendent vers $tx+(1-t)y$. **L’adhérence est convexe.**

Pour $x,y\in K^\circ$, choisissons un même rayon $a>0$ tel que les deux boules ouvertes correspondantes soient incluses dans $K$. Pour $\|h\|_2<a$, la convexité donne

$$
t(x+h)+(1-t)(y+h)\in K.
$$

Cette expression est $tx+(1-t)y+h$, ce qui prouve que **l’intérieur est convexe**.

Supposons maintenant $B(0,a)\subset K$. Pour $0\le t<1$, la convexité appliquée à $x\in K$ et à cette boule donne

$$
B(tx,(1-t)a)\subset K.
$$

Si $x\in\overline K$, on approche $x$ par $x_k\in K$. Pour $k$ assez grand, la distance de $tx_k$ à $tx$ est inférieure à la moitié du rayon précédent. La boule de centre $tx$ et de rayon $(1-t)a/2$ est donc incluse dans $K$. Donc $t\overline K\subset K^\circ$. En particulier, pour $0\le\lambda<1$,

$$
\boxed{\lambda K\subset K^\circ.}
$$

Pour $\lambda>1$, on applique le même résultat à $t=1/\lambda$ puis on multiplie par $\lambda$, d’où

$$
\boxed{\overline K\subset\lambda K.}
$$

### Q2.4

#### Solution

**Existence et propriété (i).** Appelons admissible pour $x$ tout facteur $t>0$ tel que $x\in tK$. Comme le corps est borné et contient l’origine dans son intérieur, il existe $a,R>0$ tels que $B(0,a)\subset K$ et $K\subset B(0,R)$. Pour $x\ne0$, tout facteur strictement supérieur à $\|x\|_2/a$ est admissible, et tout facteur admissible est au moins égal à $\|x\|_2/R$. La jauge $f(x)$, infimum de ces facteurs, est donc finie, strictement positive hors de zéro et vérifie

$$
\begin{aligned}
f(x)&\ge\|x\|_2/R,\\
f(x)&\le\|x\|_2/a.
\end{aligned}
$$

**Propriété (ii).** Fixons $\alpha>0$. Les facteurs admissibles pour $\alpha x$ se déduisent de ceux de $x$ par multiplication par $\alpha$. L’infimum est multiplié par le même facteur, ce qui donne **$f(\alpha x)=\alpha f(x)$**, y compris en zéro.

**Niveaux de la jauge.** Si $x\ne0$, prenons des facteurs admissibles $t_k$ tendant vers $f(x)$. Comme $x/t_k\in K$ et $f(x)>0$, on a

$$
\boxed{x/f(x)\in\overline K.}
$$

Si $f(x)<1$, il existe un facteur admissible inférieur à $1$. Par Q2.3, $x\in K^\circ$. Réciproquement, si $x$ est intérieur, $(1+\eta)x\in K$ pour $\eta>0$ assez petit. Ainsi $f(x)\le1/(1+\eta)$.

Si $f(x)\le1$ et $x\ne0$, le point $x$ est sur le segment joignant zéro au point normalisé. Par convexité, ce segment est inclus dans $\overline K$. Inversement, si $x\in\overline K$, Q2.3 donne $x\in tK$ pour tout $t>1$. Donc $f(x)\le1$. L’origine vérifie directement les deux caractérisations. Ainsi

$$
\boxed{K^\circ=f^{-1}\bigl([0,1[\bigr)}
$$

$$
\boxed{\overline K=f^{-1}\bigl([0,1]\bigr).}
$$

**Propriété (iii).** Pour $x,y$ non nuls, posons $s=f(x)+f(y)$. On a

$$
\frac{x+y}{s}=\frac{f(x)}s\frac{x}{f(x)}+\frac{f(y)}s\frac{y}{f(y)}.
$$

C’est une combinaison convexe de points de $\overline K$. Sa jauge est donc au plus $1$. Par homogénéité et en incluant les cas d’égalité immédiate où l’un des vecteurs est nul,

$$
\boxed{f(x+y)\le f(x)+f(y).}
$$

### Q2.5

#### Solution

L’homogénéité appliquée à l’origine avec le facteur $2$ impose $f(0)=0$. Soit $M$ le maximum des valeurs $f(e_j)$ et $f(-e_j)$ sur tous les indices. C’est un réel strictement positif. En écrivant chaque terme non nul $x_je_j$ comme $|x_j|$ fois le vecteur signé correspondant, on obtient par sous-additivité

$$
\boxed{f(x)\le M\sum_{j=1}^n|x_j|.}
$$

Ce majorant tend vers zéro avec $x$. Puisque $f$ est positive ou nulle, elle est continue en zéro. De plus, $f(x)-f(y)\le f(x-y)$ et l’inégalité permutée donne

$$
|f(x)-f(y)|\le M\|x-y\|_1.
$$

Ainsi **$f$ est continue sur tout l’espace**.

Pour $K=\{x\mid f(x)\le1\}$, la continuité en zéro fournit une boule intérieure centrée en zéro. La sous-additivité et l’homogénéité donnent, pour $0<t<1$,

$$
f(tx+(1-t)y)\le tf(x)+(1-t)f(y).
$$

Ainsi $K$ est convexe. Sur la sphère unité pour la norme $1$, compacte, $f$ atteint un minimum $m>0$ d’après (i). Par homogénéité, $f(x)\ge m\|x\|_1$, donc $K$ est borné.

Fixons $t>0$. L’appartenance de $x$ à $tK$ équivaut à $f(x/t)\le1$. Par homogénéité, cela revient à $t\ge f(x)$. Par passage à l’infimum, **$K$ est un corps convexe de jauge $f$**.

### Q2.6

#### Solution

Dans la suite de cette partie, $K$ est symétrique par rapport à l’origine. Sa jauge est alors une norme puisque $f(-x)=f(x)$.

Reprenons les rayons $a,R$ de Q2.4. Par Cauchy-Schwarz, $K^*$ contient $B(0,1/R)$. Fixons $z\ne0$ dans $K^*$. Testons les vecteurs $x=t z/\|z\|_2$ avec $0<t<a$. On obtient $t\|z\|_2\le1$, donc $\|z\|_2\le1/a$. Le polaire est donc borné. Comme il est convexe par Q1.2 et contient une boule centrée en zéro, c’est un corps convexe.

Pour $s>0$, on a $z\in sK^*$ exactement lorsque $z\cdot x\le s$ pour tout point du corps initial. Le supremum des produits est fini car $K$ est borné, et positif ou nul puisque $0\in K$. L’infimum des majorants strictement positifs vaut donc

$$
\boxed{f^*(z)=\sup_{x\in K}z\cdot x.}
$$

### Q2.7

#### Solution

Le cube $C=[0,1[^n$ est de volume $1$ et ses translatés par les vecteurs entiers forment une partition. Pour $u\in\mathbb Z^n$, ramenons le morceau situé dans $u+C$ dans le cube de référence en posant $S_u=C\cap(K-u)$. Par invariance du volume par translation, $\operatorname{Vol}(S_u)=V_u$. Seul un nombre fini de morceaux est non vide car $K$ est borné. Or

$$
\sum_{u\in\mathbb Z^n}\operatorname{Vol}(S_u)=\operatorname{Vol}(K).
$$

Cette somme dépasse $1$. Deux morceaux $S_u$ et $S_v$ d’indices distincts ont donc un point commun $w$. Les points $z_1=w+u$ et $z_2=w+v$ appartiennent à $K$. Leur différence $u-v$ vérifie

$$
\boxed{z_1-z_2\in\mathbb Z^n\setminus\{0\}.}
$$

### Q2.8

#### Solution

Si $\operatorname{Vol}(K)>2^n$, le volume de $\tfrac12K$ dépasse $1$. Par Q2.7, il existe $u,v\in K$ tels que $z=(u-v)/2$ soit entier et non nul. Par symétrie, $-v\in K$. Le milieu de $u$ et $-v$ appartient donc à $K$ par convexité. Ainsi **$K$ contient un point entier non nul.**

Supposons $K$ fermé et de volume au moins $2^n$. Pour chaque entier $k\ge1$, le cas strict donne un point entier non nul $z_k$ dans $(1+1/k)K$. Tous ces points appartiennent au borné $2K$ par convexité et présence de l’origine. Ils ne prennent donc qu’un nombre fini de valeurs. L’une d’elles, $z$, revient pour une suite d’indices $k_\ell$ tendant vers l’infini. Alors

$$
\frac{z}{1+1/k_\ell}\in K.
$$

La limite $z$ appartient au fermé $K$. **Le premier théorème de Minkowski vaut aussi au seuil pour un corps fermé.**

### Q2.9

#### Solution

Notons $L=\mathbb Z^n\setminus\{0\}$. Par la minoration de Q2.4, les vecteurs de $L$ tels que $f(z)\le f(e_1)$ appartiennent à un borné. Cet ensemble fini contient $e_1$. Il fournit donc un minimum global $m$ de $f$ sur $L$.

Soit $T$ l’ensemble des facteurs strictement positifs pour lesquels $tK$ rencontre $L$. Si $t\in T$, un point de cette intersection est de jauge au plus $t$, donc $m\le t$. Réciproquement, pour $t>m$ et un minimiseur $z$, on a $f(z/t)<1$. Par Q2.4, $z/t\in K^\circ$. Ainsi

$$
\boxed{\inf T=\min_{z\in L}f(z).}
$$

Posons $V=\operatorname{Vol}(K)$. Tout $t>2V^{-1/n}$ donne à $tK$ un volume strictement supérieur à $2^n$. Grâce à Q2.8 et au passage à l’infimum, le minimiseur vérifie

$$
\boxed{f(z)\le 2V^{-1/n}.}
$$

Pour $A$ inversible, $A^{-1}K$ est un corps convexe symétrique de volume $V/|\det A|$. La condition $y\in tA^{-1}K$ équivaut à $Ay\in tK$. La jauge du corps transformé en $y$ vaut donc $f(Ay)$. On trouve donc $y\in L$ tel que

$$
\boxed{f(Ay)\le 2V^{-1/n}|\det A|^{1/n}.}
$$

### Q2.10

#### Solution

Posons $D=|\det A|$. Le cube $[-1,1]^n$ a pour jauge $\|\cdot\|_\infty$ et pour volume $2^n$. Q2.9 fournit $y\in\mathbb Z^n\setminus\{0\}$ tel que $x=Ay$ vérifie, pour chaque $i$,

$$
\boxed{|x_i|\le D^{1/n}.}
$$

En multipliant, **$|x_1\cdots x_n|\le D$**.

Considérons maintenant $f(x)=\|x\|_1/n$. Sa boule unité est la boule de norme $1$ de rayon $n$, de volume $(2n)^n/n!$ par Q2.2. Pour un choix éventuellement différent de $y$ entier non nul, Q2.9 donne

$$
f(Ay)\le\frac{(n!D)^{1/n}}n.
$$

Posons $x=Ay$. Si les $|x_i|$ sont tous strictement positifs, la concavité du logarithme donne $|x_1\cdots x_n|^{1/n}\le f(x)$. Si une coordonnée est nulle, cette inégalité est immédiate. En élevant à la puissance $n$,

$$
\boxed{|x_1\cdots x_n|\le D\,\frac{n!}{n^n}.}
$$

### Q2.11

#### Solution

**Pavé.** Il faut supposer les $c_i$ strictement positifs. Par exemple, en dimension deux avec $(c_1,c_2)=(-1,-1)$, le produit vaut $1$ et les inégalités sont impossibles. Sous l’hypothèse de positivité, la matrice

$$
B=\operatorname{diag}(1/c_1,\ldots,1/c_n)A
$$

a un déterminant de valeur absolue $1$. En lui appliquant la première conclusion de Q2.10, on obtient un vecteur entier $y\ne0$ tel que $\|By\|_\infty\le1$. Pour $x=Ay$, cela donne, pour chaque $i$,

$$
\boxed{|x_i|\le c_i.}
$$

**Approximation simultanée.** Posons $\alpha=(\alpha_1,\ldots,\alpha_n)^{\mathsf T}$. Appliquons le résultat précédent en dimension $n+1$ à la matrice

$$
M=\begin{pmatrix}
1&0\\
\alpha&-I_n
\end{pmatrix}.
$$

Son déterminant vaut $(-1)^n$. Fixons $N>1$. Prenons comme demi-longueurs $N$ puis $n$ fois $N^{-1/n}$. Leur produit vaut $1$. Il existe un vecteur entier non nul $(q,p)$ dont l’image $(q,q\alpha-p)$ vérifie pour chaque $i$

$$
\begin{aligned}
|q|&\le N,\\
|q\alpha_i-p_i|&\le N^{-1/n}.
\end{aligned}
$$

Si $q=0$, tous les $p_i$ sont des entiers de valeur absolue strictement inférieure à $1$, donc nuls, ce qui est exclu. Quitte à changer tous les signes, $1\le q\le N$. On a donc

$$
\boxed{\left|\alpha_i-\frac{p_i}{q}\right|\le\frac{1}{qN^{1/n}}.}
$$

**La borne imprimée $N^{-1-1/n}$ est fausse.** Prenons un entier $N>2^n$ et $\alpha_1=1/(2N)$, les autres coordonnées pouvant être nulles. Considérons un dénominateur entier $q$ tel que $1\le q\le N$. La fraction $p_1/q$ est soit négative ou nulle, soit au moins égale à $1/N$. Ainsi

$$
\left|\alpha_1-\frac{p_1}{q}\right|\ge\frac1{2N}.
$$

Or $N^{1/n}>2$, donc $1/(2N)>N^{-1-1/n}$. Aucune de ces fractions ne convient.

## Partie 3 — Minima successifs et réseaux admissibles

On considère un corps convexe symétrique $K$ de jauge $f$. On prend les infimums définissant les $\lambda_i(K)$ sur les **facteurs positifs**. Sans cette restriction, la symétrie autoriserait des facteurs négatifs arbitrairement grands en valeur absolue.

### Q3.1

#### Solution

Partons de $E_0=\{0\}$. Après $i-1$ choix indépendants, notons $E_{i-1}$ leur espace engendré. Comme il est de dimension $i-1<n$, il existe un vecteur canonique $e$ hors de cet espace. Les points entiers vérifiant $f(x)\le f(e)$ sont en nombre fini par Q2.4. On peut donc choisir $x_i$ qui minimise $f$ parmi tous les points entiers hors de $E_{i-1}$. Posons $a_i=f(x_i)$.

Les $x_i$ sont indépendants par construction et les $a_i$ sont croissants au sens large, puisque les ensembles de candidats décroissent.

Si $tK$ contient $i$ vecteurs entiers indépendants, l’un au moins est hors de $E_{i-1}$. Sa jauge est au plus $t$, d’où $a_i\le t$ et donc $a_i\le\lambda_i(K)$.

Inversement, pour $t>a_i$, chacun des $i$ premiers vecteurs choisis vérifie $f(x_j/t)<1$. D’après Q2.4, ces vecteurs appartiennent à $tK$. En faisant décroître $t$ vers $a_i$, on obtient $\lambda_i(K)\le a_i$. Finalement,

$$
\boxed{f(x_i)=\lambda_i(K).}
$$

Pour un corps ouvert, le seuil de dilatation peut être un infimum non atteint. Par exemple, pour $K=]-1,1[$, le premier minimum vaut $1$, mais $K$ ne contient aucun entier non nul.

### Q3.2

#### Solution

Chaque colonne de $B$ appartient à $A\mathbb Z^n$. En réunissant ses coordonnées entières dans une matrice $Q$, on obtient $B=AQ$. De même $A=BP$ pour une matrice entière $P$. L’inversibilité de $A$ donne $QP=I_n$, donc **$Q^{-1}=P$ est entière**.

Les déterminants de $Q$ et $P$ sont des entiers de produit $1$. On en déduit $\det Q=\pm1$, puis

$$
\boxed{|\det B|=|\det A|.}
$$

Cette valeur commune définit $\det(\Lambda)$.

### Q3.3

#### Solution

Pour $\Lambda=A\mathbb Z^n$, l’admissibilité équivaut à l’absence de vecteur entier non nul dans $A^{-1}K$. Par Q2.8, elle entraîne

$$
\frac{\operatorname{Vol}(K)}{|\det A|}\le2^n.
$$

Il existe des réseaux admissibles puisque $K$ est borné et qu’on peut prendre un multiple assez grand de $\mathbb Z^n$. En prenant l’infimum des déterminants admissibles, il vient

$$
\boxed{2^n\Delta(K)\ge\operatorname{Vol}(K).}
$$

Réciproquement, si $\operatorname{Vol}(K)>2^n$, l’inégalité donne $\Delta(K)>1$. Le réseau $\mathbb Z^n$, de déterminant $1$, ne peut être admissible. On retrouve le cas strict de Q2.8. Pour un corps fermé au seuil, les dilatations de rapports $1+1/k$ et l’extraction d’une valeur entière répétée de Q2.8 redonnent aussi le cas d’égalité.

### Q3.4

#### Solution

Fixons un nombre premier $p$. On note $Y$ l’ensemble des vecteurs entiers dont la première coordonnée n’est pas divisible par $p$. Tout élément du réseau considéré s’écrit $a u+p\sum_{j=2}^n m_je_j$ avec des coefficients entiers. Puisque $u_1=1$, sa première coordonnée est $a$. Un vecteur entier $v$ appartient donc à $\Lambda(p,u)$ si et seulement si, pour chaque indice $j\ge2$,

$$
v_j\equiv v_1u_j\pmod p.
$$

Pour $v\in Y$, la multiplication par $v_1$ permute les restes modulo $p$. En effet, supposons que $p$ divise $v_1(a-b)$. Comme ce nombre premier ne divise pas $v_1$, il divise $a-b$. L’application est donc injective sur un ensemble fini, et bijective. Chaque $u_j$ est déterminé de manière unique dans $\{0,\ldots,p-1\}$.

Ainsi **chaque $v\in Y$ appartient à un unique réseau de la famille**. Il y a $p^{n-1}$ choix de $u$, chacun appartenant à sa propre classe. On obtient la partition

$$
\boxed{Y=\bigsqcup_u\bigl(\Lambda(p,u)\cap Y\bigr).}
$$

### Q3.5

#### Solution

Supposons $n\ge2$ et posons $s=p^{-(n-1)/n}$. Notons $H_p$ le nombre de cubes de la grille de pas $s$ rencontrant $K$. D’après la limite admise, $H_p/p^{n-1}$ tend vers $\operatorname{Vol}(K)<1$. Pour tout nombre premier assez grand, on a donc $H_p<p^{n-1}$.

Soit $N_u$ le nombre de points de $K\cap s(\Lambda(p,u)\cap Y)$. Par la partition de Q3.4,

$$
\sum_u N_u=\#(K\cap sY).
$$

Chaque point compté est le sommet d’origine de son propre cube, qui rencontre donc $K$. La somme est au plus $H_p$, strictement inférieure au nombre de termes. L’un des entiers $N_u$ est donc nul. Pour ce choix de $u$,

$$
\boxed{s^{-1}K\cap(\Lambda(p,u)\cap Y)=\varnothing.}
$$

Le corps étant borné, on peut dès le départ choisir $p$ tel que toutes les coordonnées des points de $K$ soient de valeur absolue inférieure à $p^{1/n}$. Pour $v\in s^{-1}K\cap\Lambda(p,u)$, la première coordonnée est divisible par $p$ puisque $v\notin Y$. Les congruences de Q3.4 entraînent la même divisibilité pour toutes les autres. Or chaque $|v_j|$ est strictement inférieur à $s^{-1}p^{1/n}$, qui vaut $p$. Ainsi $v=0$.

Le réseau $s\Lambda(p,u)$ est admissible pour $K$. La base initiale est triangulaire de diagonale $(1,p,\ldots,p)$. Après multiplication de chaque colonne par $s$, son déterminant vaut

$$
\begin{aligned}
\det(s\Lambda(p,u))&=s^np^{n-1}\\
&=1.
\end{aligned}
$$

Si $n=1$, le pas $s$ reste égal à $1$. Le corps est un intervalle symétrique de longueur strictement inférieure à $1$, donc contenu dans $]-1/2,1/2[$. Le seul réseau de la famille est $\mathbb Z$, qui ne rencontre $K$ qu’en zéro. On a aussi $N_u=0$ puisque $0\notin Y$. **Dans tous les cas, il existe un réseau admissible de déterminant $1$.**

### Q3.6

#### Solution

Soit $a>\operatorname{Vol}(K)$. Le corps $a^{-1/n}K$ a pour volume $\operatorname{Vol}(K)/a<1$. Par Q3.5, il admet un réseau $\Lambda$ admissible de déterminant $1$. Alors $a^{1/n}\Lambda$ est admissible pour $K$ et son déterminant vaut $a$. Ainsi $\Delta(K)\le a$ pour tout tel $a$. En faisant décroître $a$ vers le volume de $K$, on obtient

$$
\boxed{\Delta(K)\le\operatorname{Vol}(K).}
$$

## Partie 4 — Réduction de base de Lovász et Scarf

Pour la base considérée, notons $E_j=\operatorname{Vect}(b_1,\ldots,b_j)$ et $E_0=\{0\}$. Pour $0<\varepsilon<1/2$, posons $d_i=f_i(b_i)$ et $\rho=\tfrac12-\varepsilon$. Les questions Q4.1, Q4.3 et Q4.5 valent pour toute jauge. Pour les comparaisons aux minima et l’arrondi, on conserve **la symétrie de $K$ de la partie 3**. Les contre-exemples ci-dessous justifient cette précision.

### Q4.1

#### Solution

Dans $F_i=\operatorname{Vect}(b_i,\ldots,b_n)$, l’image $\pi_i(K)$ est convexe et bornée par linéarité et continuité de la projection. Prenons une boule centrée en zéro contenue dans $K$. Son intersection avec $F_i$ est fixée point par point par $\pi_i$ et se trouve donc dans l’image. C’est donc un corps convexe de cet espace.

Fixons $t>0$. La condition $\pi_i(x)\in t\pi_i(K)$ signifie qu’il existe dans $tK$ un vecteur de même projection que $x$. Ce vecteur s’écrit $x+u$ avec $u\in E_{i-1}$. Pour chaque antécédent, l’infimum des facteurs possibles vaut $f(x+u)$. Prendre ensuite l’infimum sur tous les $u\in E_{i-1}$ revient exactement à calculer $f_i(x)$. On obtient donc

$$
\boxed{f_i(x)=g_i(\pi_i(x)).}
$$

En particulier $f_i$ est continue et sous-additive par Q2.4 et Q2.5. Elle est majorée par $f$, invariante par translation dans $E_{i-1}$ et nulle exactement sur $E_{i-1}$.

### Q4.2

#### Solution

Écrivons $x=\sum_j m_jb_j$ pour un vecteur entier non nul, et soit $k$ le dernier indice tel que $m_k\ne0$. Comme la famille est une base de $\mathbb Z^n$, les $m_j$ sont entiers. Q4.1 et la symétrie donnent

$$
\begin{aligned}
f(x)&\ge f_k(x)\\
&=f_k(m_k b_k)\\
&=|m_k|d_k\\
&\ge d_k.
\end{aligned}
$$

Si les $d_i$ sont croissants, on en déduit $f(x)\ge d_1$. Cette valeur est réalisée par $b_1$, donc par Q3.1

$$
\boxed{f(b_1)=\lambda_1(K).}
$$

Sans symétrie, prenons $K=[-2,1]\times[-1,1]$ et la base canonique. Les deux $d_i$ valent $1$ alors que $f(-e_1)=1/2$. La conclusion est donc fausse dans cette généralité.

### Q4.3

#### Solution

Pour une paire d’indice $i$, la condition (i) demande que $m=0$ minimise $f_i(b_{i+1}+m b_i)$ sur les entiers. La condition (ii) exige $f_i(b_{i+1})\ge(1-\varepsilon)d_i$.

**Existence des opérations.** Soit $B$ une matrice de base du réseau dont les $i-1$ premières colonnes engendrent $E_{i-1}$. Comme $B^{-1}K$ est borné, il est contenu dans un cube $[-R,R]^n$ avec $R>0$. Si $z\in tK$ pour $t>0$, alors $\|B^{-1}z\|_\infty\le tR$. On en déduit

$$
f(z)\ge\frac{\|B^{-1}z\|_\infty}{R}.
$$

Ajouter un élément de $E_{i-1}$ laisse inchangées les dernières coordonnées dans cette base. Par passage à l’infimum,

$$
\boxed{f_i(z)\ge\frac1R\max_{\ell=i,\ldots,n}|(B^{-1}z)_\ell|.}
$$

Avec la base courante et $z=b_{i+1}+\mu b_i$, cette borne est au moins $|\mu|/R$. Il existe donc un minimum sur $\mathbb Z$. Les additions de multiples entiers et les échanges ont des inverses du même type et préservent la base du réseau.

**Invariant.** Au début du traitement de la paire d’indice $i$, les paires d’indices $j<i$ vérifient les deux conditions de réduction. C’est vrai initialement. L’étape 2 réalise la condition (i) à l’indice $i$ car les translations entières de la nouvelle colonne parcourent les mêmes candidats qu’avant l’addition. Elle préserve les paires antérieures.

Si la condition (ii) est satisfaite, on peut avancer à $i+1$. En cas d’échange, les paires jusqu’à $i-2$ et les espaces qui les définissent sont préservés. L’invariant reste donc vrai après le retour à $\max(1,i-1)$.

**Terminaison.** Une exécution infinie comporterait une infinité d’échanges, puisque chaque passage sans échange augmente l’indice. Soit $i$ le plus petit indice où les échanges sont infiniment fréquents. Plaçons-nous après tous les échanges d’indice strictement inférieur à $i$ et fixons la matrice $B$ de la base à cet instant.

Désormais $E_{i-1}$ reste fixe, puisque les additions préservent tous les espaces engendrés par les premières colonnes et que les échanges restants portent sur des indices au moins égaux à $i$. La fonction $f_i$ reste donc la même, puisqu’elle ne dépend que de $f$ et de $E_{i-1}$. La colonne courante $b_i$ reste hors de $E_{i-1}$. Le vecteur entier $B^{-1}b_i$ possède donc une coordonnée non nulle à partir du rang $i$. La borne précédente donne toujours

$$
d_i\ge1/R.
$$

Entre deux échanges d’indice $i$, la colonne $b_i$ reste fixe si $i=1$. Pour $i>1$, elle ne peut changer que par ajout d’un multiple de $b_{i-1}$, invisible dans $f_i$. À chaque échange d’indice $i$, le test de l’étape 3 impose

$$
d_i^{\mathrm{nouveau}}<(1-\varepsilon)d_i^{\mathrm{ancien}}.
$$

Une infinité de ces diminutions ferait tendre $d_i$ vers zéro, contradiction. **L’algorithme s’arrête et, à l’indice $n$, l’invariant assure que la base est réduite.**

### Q4.4

#### Solution

Puisque $E_i=E_{i-1}+\mathbb R b_i$, on peut d’abord minimiser sur $E_{i-1}$. La fonction de $t$ qui reste est continue par Q4.1 et tend vers l’infini avec $|t|$ par la borne de Q4.3. Ainsi

$$
d_{i+1}=\min_{t\in\mathbb R}f_i(b_{i+1}+t b_i).
$$

Soit $\alpha$ un minimiseur. Prenons un entier $m$ à distance au plus $1/2$ de $\alpha$. La condition (i), puis la sous-additivité et la symétrie, donnent

$$
\begin{aligned}
f_i(b_{i+1})&\le f_i(b_{i+1}+m b_i)\\
&\le d_{i+1}+|m-\alpha|d_i\\
&\le d_{i+1}+\tfrac12d_i.
\end{aligned}
$$

La condition (ii) donne $f_i(b_{i+1})\ge(1-\varepsilon)d_i$. En soustrayant le coût de l’arrondi, on obtient

$$
\boxed{f_{i+1}(b_{i+1})\ge\rho f_i(b_i).}
$$

Pour tout vecteur entier non nul $x$ dont la dernière coordonnée non nulle dans la base est de rang $k$, le calcul de Q4.2 donne $f(x)\ge d_k$. Or $d_k\ge\rho^{k-1}d_1$. Comme $0<\rho<1$ et $k\le n$, on a $f(x)\ge\rho^{n-1}d_1$. En minimisant sur $x$ et en utilisant $b_1$ comme candidat, on trouve

$$
\boxed{\lambda_1(K)\le f(b_1)}
$$

$$
\boxed{f(b_1)\le\rho^{1-n}\lambda_1(K).}
$$

**Si la symétrie est omise**, prenons $\varepsilon=1/4$ et la jauge

$$
f(x,y)=\max\{|x|,y-4x,-y/5\}.
$$

C’est un maximum de formes linéaires, strictement positif hors de zéro, donc une jauge par Q2.5. Dans le plan, la condition (i) est l’unique condition de propreté. La base canonique est ici réduite et propre. En effet, $f(e_1)$ et $f(e_2)$ valent $1$. Tout entier non nul $m$ vérifie $|m|\ge1$, donc $f(m,1)\ge1$.

En revanche, le minimum réel de $f(t,1)$ vaut $1/5$, atteint en $t=1/5$. À gauche, $1-4t$ dépasse $1/5$ et à droite $|t|$ le dépasse. Ainsi $d_2=1/5$ alors que $\rho d_1=1/4$. De plus, $f(-e_2)=1/5$ entraîne $\lambda_1(K)\le1/5$. Les inégalités **$d_2\ge\rho d_1$ et $d_1\le\lambda_1(K)/\rho$ échouent toutes les deux**.

### Q4.5

#### Solution

Les $\mu_{i,j}$ sont des **scalaires entiers**. La matrice qui exprime les $c_i$ dans la base des $b_i$ est triangulaire supérieure, entière, à diagonale unité. Son inverse est entière, car on exprime successivement chaque $b_i$ comme combinaison entière des $c_1,\ldots,c_i$. Il s’agit donc d’une base de $\mathbb Z^n$. Pour chaque $j$,

$$
\operatorname{Vect}(c_1,\ldots,c_j)=E_j.
$$

Les espaces sur lesquels on prend les infimums étant inchangés, **toutes les fonctions $f_i$ sont conservées**. On a aussi $f_i(c_i)=d_i$.

Prenons $c_1=b_1$. Pour chaque $i\ge2$, partons de $v=b_i$. Faisons décroître $j$ de $i-1$ à $1$. À chaque pas, choisissons un entier $\mu_{i,j}$ minimisant $f_j(v+\mu b_j)$ sur les entiers $\mu$. Remplaçons alors $v$ par $v+\mu_{i,j}b_j$. La coordonnée de rang $j$ varie de $\mu$, donc la minoration de Q4.3 assure l’existence du minimum. Posons $c_i=v$ en fin de parcours.

Les ajouts postérieurs au rang $j$ appartiennent à $E_{j-1}$. De même, $c_j-b_j\in E_{j-1}$. Le choix fait au rang $j$ donne donc, pour tout entier $m$,

$$
f_j(c_i+m c_j)\ge f_j(c_i).
$$

**La base obtenue est propre.** Si la base initiale était réduite, on peut choisir zéro au premier pas $j=i-1$ de chaque colonne par la condition (i). Ainsi $c_{i+1}-b_{i+1}\in E_{i-1}$ et on a

$$
\begin{aligned}
f_i(c_{i+1})&=f_i(b_{i+1})\\
&\ge(1-\varepsilon)f_i(c_i).
\end{aligned}
$$

La condition (i) découle de la propreté et la dernière inégalité donne (ii). **La réduction est donc préservée.**

### Q4.6

#### Solution

**Base réduite propre.** Soit $j<i$. En décomposant $E_j$ comme en Q4.4, on voit que le minimum réel de $f_j(b_i+t b_j)$ existe et vaut $f_{j+1}(b_i)$. Arrondissons un minimiseur réel à un entier $m$ à distance au plus $1/2$. La propreté puis l’inégalité triangulaire donnent

$$
\begin{aligned}
f_j(b_i)&\le f_j(b_i+m b_j)\\
&\le f_{j+1}(b_i)+\tfrac12d_j.
\end{aligned}
$$

À partir de $f_i(b_i)=d_i$, une récurrence descendante ajoute à chaque pas le terme $d_j/2$. Ainsi

$$
\boxed{f_j(b_i)\le d_i+\frac12\sum_{k=j}^{i-1}d_k.}
$$

Pour $k\le i$, Q4.4 donne $d_k\le\rho^{k-i}d_i$. Comme $1-\rho\ge1/2$, on a

$$
\frac12d_k\le\bigl(\rho^{k-i}-\rho^{k+1-i}\bigr)d_i.
$$

Après sommation pour $j=1$, le terme $-d_i$ se simplifie avec le terme initial. On a donc, y compris pour $i=1$,

$$
\boxed{f_1(b_i)\le\rho^{1-i}d_i.}
$$

Appliquons maintenant cette estimation à chacun des $k\le i$. On trouve

$$
\begin{aligned}
f(b_k)&\le\rho^{1-k}d_k\\
&\le\rho^{1-k}\rho^{k-i}d_i\\
&=\rho^{1-i}d_i.
\end{aligned}
$$

Les $i$ premiers vecteurs sont entiers et indépendants. Leurs jauges sont toutes majorées par la même quantité. Par Q3.1, ou en dilatant d’un facteur strictement plus grand, on obtient

$$
\boxed{\lambda_i(K)\le\rho^{1-i}f_i(b_i).}
$$

**Base réduite quelconque.** La construction de Q4.5 la rend propre et réduite en conservant $f_i(c_i)=f_i(b_i)$. La dernière estimation se transporte donc à la base initiale.

**Sans symétrie**, l’exemple de Q4.4 donne $f(e_2)=1$, tandis que $d_2+d_1/2=7/10$ et $\rho^{-1}d_2=4/5$. De plus, deux vecteurs entiers indépendants ne peuvent avoir tous deux leur première coordonnée nulle. Comme $f(x,y)\ge|x|$ et que la base canonique a ses deux jauges égales à $1$, on a $\lambda_2(K)=1$. Les trois majorations échouent.

### Q4.7

#### Solution

Prenons les **vecteurs entiers** $x_1,\ldots,x_n$ de Q3.1, de jauges respectives $\lambda_1(K),\ldots,\lambda_n(K)$. Leurs coordonnées $x_{j,k}$ dans la base du réseau sont entières.

Supposons que tous les $x_{j,k}$ soient nuls dès que $j\le i$ et $k\ge i$. Les $i$ premiers vecteurs appartiendraient à $E_{i-1}$, de dimension $i-1$. C’est impossible par indépendance. **Il existe donc des indices $j\le i\le k$ avec $x_{j,k}\ne0$.**

Choisissons $k$ maximal puis l’un des indices $j$ correspondants. Tous les termes d’indice supérieur à $k$ de $x_j$ sont nuls. En projetant et en utilisant Q4.4, on obtient

$$
\begin{aligned}
\lambda_j(K)&=f(x_j)\\
&\ge f_k(x_j)\\
&=|x_{j,k}|d_k\\
&\ge d_k\\
&\ge\rho^{k-i}d_i\\
&\ge\rho^{n-i}d_i.
\end{aligned}
$$

La dernière étape utilise $k\le n$ et $0<\rho<1$. Comme les minima sont croissants, cela donne bien les deux inégalités demandées

$$
\boxed{\lambda_i(K)\ge\lambda_j(K)}
$$

$$
\boxed{\lambda_j(K)\ge\rho^{n-i}f_i(b_i).}
$$

**Portée des hypothèses.** Pour des $x_j$ seulement réels, l’argument de dimension subsiste, mais l’inégalité intermédiaire peut être fausse. Prenons $f(x,y)=|x|+2|y|$ et la base canonique, réduite car $f(m,1)=|m|+2$ et $f(e_1)=1$. Les minima valent $1$ et $2$, puisqu’un vecteur entier de seconde coordonnée non nulle a une jauge au moins égale à $2$ et que la base réalise ces valeurs.

Les vecteurs réels $x_1=(0,1/2)$ et $x_2=(2,0)$ sont indépendants et ont les jauges prescrites. Pour $i=2$, seul $j=1$ convient avec $k=2$. Or $\lambda_1(K)=1$ et $d_2=2$. L’estimation sur $\lambda_i(K)$ reste valable en prenant les vecteurs entiers de Q3.1.

Sans symétrie, l’exemple de Q4.4 contredit déjà la minoration pour $i=1$, car $\lambda_1(K)\le1/5$ alors que $\rho d_1=1/4$.

## Bilan

Le lemme de Farkas donne soit une représentation positive, soit une forme linéaire qui l’exclut. Appliqué aux contraintes des deux problèmes linéaires, il établit l’égalité et l’atteinte des optimums dès que les deux ensembles réalisables sont non vides.

Pour un corps convexe symétrique, le premier théorème de Minkowski et la construction par congruences encadrent le déterminant critique.

$$
\begin{aligned}
\Delta(K)&\ge2^{-n}\operatorname{Vol}(K),\\
\Delta(K)&\le\operatorname{Vol}(K).
\end{aligned}
$$

La réduction de Lovász et Scarf fournit une base pour laquelle, avec $\rho=1/2-\varepsilon$,

$$
\begin{aligned}
\lambda_i(K)&\ge\rho^{n-i}f_i(b_i),\\
\lambda_i(K)&\le\rho^{1-i}f_i(b_i).
\end{aligned}
$$

Le rapport entre les bornes vaut **$\rho^{1-n}$**, indépendamment du rang $i$.
