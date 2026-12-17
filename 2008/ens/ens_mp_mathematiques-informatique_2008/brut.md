# ENS MP — Mathématiques-informatique 2008 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de quatre heures, sans calculatrice, comporte **29 questions**. La première partie donne un algorithme de décision pour les cônes et en déduit la dualité en programmation linéaire. La deuxième relie le volume d’un corps convexe à la présence de points entiers. Les deux dernières étudient les réseaux admissibles et l’approximation des minima successifs par réduction de base.

On écrit les vecteurs en colonnes, on note $A^{\mathsf T}$ la transposée de $A$ et on comprend les inégalités vectorielles composante par composante. La norme sans indice est euclidienne.

## Partie 1. Lemme de Farkas et théorème de dualité

### Q1.1

#### Solution

Prenons deux scalaires $\lambda,\mu$ positifs ou nuls. Si $Cx\le 0$ et $Cy\le 0$, la linéarité donne $C(\lambda x+\mu y)\le 0$. Prenons ensuite $x=Au$ et $y=Av$ à coefficients positifs ou nuls. Le vecteur $\lambda x+\mu y$ admet pour coefficients $\lambda u+\mu v$, encore positifs ou nuls. **Les deux ensembles sont des cônes.**

Tout cône est convexe et stable par multiplication par un réel positif ou nul. Réciproquement, pour un ensemble ayant ces deux propriétés, le milieu de deux éléments lui appartient, donc aussi le double de ce milieu. La stabilité par addition et par multiplication positive donne la propriété de cône.

Enfin, si les lignes de $C$ sont les $c_i^{\mathsf T}$, le cône polyédral est exactement l’intersection des demi-espaces $c_i\cdot x\le 0$.

### Q1.2

#### Solution

**a)** Le polaire est l’intersection, pour $x\in K$, des demi-espaces $z\cdot x\le 1$. Il est convexe.

**b)** La symétrie du produit scalaire donne $K\subseteq (K^*)^*$.

**c)** Supposons que $K$ soit un cône et prenons $z\in K^*$. Pour tout $x\in K$ et tout $t>0$, on a $t(z\cdot x)\le 1$. En faisant tendre $t$ vers l’infini, on obtient $z\cdot x\le 0$. La réciproque est immédiate. Ainsi **le polaire est le cône des $z$ tels que $z\cdot x\le 0$ pour tout $x\in K$**. Ces contraintes sont stables par combinaison linéaire à coefficients positifs ou nuls.

**d)** Pour un cône engendré, il est nécessaire de tester chaque générateur. Cela suffit car une combinaison à coefficients positifs ou nuls de produits scalaires négatifs ou nuls reste négative ou nulle. Ainsi $K^*$ est le cône polyédral défini par $A^{\mathsf T}z\le 0$.

**e)** Reprenons la représentation $Cx\le 0$ de Q1.1. Chaque normale $c_i$ appartient à $K^*$. D’après c), tout élément du bipolaire satisfait donc toutes les inégalités de $C$. Avec b), **le bipolaire de ce cône est $K$**.

### Q1.3

#### Solution

**1. Validité et arrêts.** On repère une base par l’ensemble $D$ des indices de ses colonnes et on écrit $b=\sum_{j\in D}\mu_j a_j$. Le rang assure l’existence d’une première base. Les coordonnées de $b$ sont uniques, tout comme la forme linéaire $x\mapsto c\cdot x$ qui extrait la coordonnée d’indice $h$. En particulier $c\cdot b=\mu_h$.

À l’arrêt en étape 2, les coefficients sont tous positifs ou nuls, donc $b\in K$. À l’arrêt en étape 3, on a $c\cdot b<0$ et $A^{\mathsf T}c\ge 0$, donc $-c\in K^*$. Si $k$ est choisi, sa coordonnée $c\cdot a_k$ est strictement négative. Ainsi $a_k$ est hors du sous-espace engendré par les colonnes conservées et l’échange fournit une base.

**2. Terminaison.** Une exécution infinie répéterait une base parmi un nombre fini de possibilités. Sur le cycle ainsi obtenu, soit $r$ le plus grand indice dont la présence varie. En parcourant le cycle à partir d’un départ de $r$ en $p$, considérons sa prochaine rentrée en $q$. Notons $c_q$ la forme de l’étape 3 en $q$. On développe

$$
c_q\cdot b=\sum_{j\in D_p}\mu_j^{(p)}(c_q\cdot a_j).
$$

- Pour $j<r$, les deux facteurs sont positifs ou nuls par minimalité de l’indice sortant en $p$ et de l’indice entrant en $q$.
- Pour $j=r$, les deux facteurs sont strictement négatifs.
- Pour $j>r$, la colonne reste dans la base et ne sort pas en $q$, donc le second facteur est nul.

La somme est strictement positive, alors que l’étape 2 en $q$ impose $c_q\cdot b<0$. **L’algorithme termine.**

**3. Alternative.** Le premier arrêt donne $b=Ay$ avec $y\ge 0$ en complétant les coordonnées par des zéros. Le second fournit le séparateur $c$ ci-dessus, orthogonal aux $n-1$ colonnes de la base autres que $a_h$. Les deux issues s’excluent car $c\cdot(Ay)=(A^{\mathsf T}c)\cdot y$ serait positif ou nul. C’est le **lemme de Farkas**.

### Q1.4

#### Solution

**1. Du système de générateurs aux inégalités.** Soit $b$ hors du cône engendré $K$. La version générale de Farkas, avec changement de signe, fournit $z\in K^*$ tel que $z\cdot b>0$. Ainsi $b$ est hors du bipolaire. Avec Q1.2 b), on a

$$
\boxed{(K^*)^*=K}.
$$

Soit $E$ l’espace engendré par les colonnes, de dimension $d$. On impose l’appartenance à $E$ par les deux sens des inégalités d’orthogonalité à une base de $E^\perp$. Si $d=0$, ces contraintes imposent $x=0$, ce qui suffit.

Soit maintenant $b$ dans $E$ mais hors du cône. L’ajout de $b$ aux colonnes ne change pas le rang $d$. On peut donc choisir $z$ orthogonal à $d-1$ colonnes indépendantes. Sa projection orthogonale sur $E$ conserve tous les produits scalaires utiles, dont celui avec $b$, strictement positif. Après normalisation, il reste dans $E$ au plus deux normales unitaires par choix de ces colonnes, puisque leur orthogonal dans $E$ est une droite.

Gardons celles qui vérifient $A^{\mathsf T}z\le 0$. Les demi-espaces $z\cdot x\le 0$ correspondants sont en nombre fini et contiennent $K$. Tout point de $E$ extérieur au cône est exclu par au moins l’un d’eux. **Le cône $K$ est polyédral.**

**2. Des inégalités aux générateurs.** Partons d’un cône $K$ défini par $Cx\le 0$. Soit $J$ le cône engendré par les transposées des lignes de $C$. Alors $K=J^*$. Le point 1 donne une description polyédrale de $J$. Le cône $L$ engendré par les normales de cette description vérifie $J=L^*$. Ainsi $K$ est le bipolaire du cône engendré $L$, donc **$K=L$ est engendré**.

### Q1.5

#### Solution

Décomposons le vecteur libre en différence de deux vecteurs à coordonnées positives ou nulles, $x=u-v$. Écrire $Ax\le b$ revient alors à écrire $b=Au-Av+s$ pour un écart $s\ge 0$. Pour la matrice $\begin{pmatrix}A&-A&I_n\end{pmatrix}$, Farkas teste les vecteurs dont les produits avec toutes les colonnes sont positifs ou nuls. Les deux premiers blocs imposent l’orthogonalité aux colonnes de $A$, le dernier impose la positivité au sens large des composantes.

**Le système est réalisable si et seulement si $y\cdot b\ge 0$ pour tout $y\ge 0$ tel que $A^{\mathsf T}y=0$.**

Supposons les deux problèmes réalisables. Pour tout couple admissible du primal et du dual, on a $c\cdot x=y\cdot Ax$, donc $c\cdot x\le b\cdot y$. Cherchons un couple satisfaisant aussi l’inégalité opposée. En distinguant les deux blocs nuls du second membre, le système s’écrit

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

Soient $u,v,w,t,s$ les multiplicateurs positifs ou nuls des cinq blocs, avec $t$ scalaire. Pour annuler la matrice, ils doivent vérifier

$$
\begin{aligned}
A^{\mathsf T}u&=tc,\\
A(v-w)+tb&=s.
\end{aligned}
$$

Le produit avec le second membre vaut $D=b\cdot u+c\cdot(v-w)$.

- Si $t>0$, les deux égalités donnent $tD=u\cdot s$, donc $D\ge 0$.
- Si $t=0$, choisissons des points admissibles $x_0,y_0$ dans les deux problèmes. Alors $D=u\cdot(b-Ax_0)+y_0\cdot s$, somme de termes positifs ou nuls.

Le critère donne un couple admissible à objectifs égaux. L’inégalité valable pour tous les couples prouve que chacun des deux optimums est atteint. Pour les domaines admissibles $P$ et $D_0$ du primal et du dual, on a donc

$$
\boxed{\max_{x\in P} c\cdot x=\min_{y\in D_0} b\cdot y}.
$$

## Partie 2. Corps convexes, normes et premier théorème de Minkowski

### Q2.1

#### Solution

**1.** Pour $x>0$, l’intégrande est équivalent à $t^{x-1}$ en zéro et négligeable devant $t^{-2}$ à l’infini. L’intégrale converge. Une intégration par parties sur un segment, suivie du passage aux bornes où $t^xe^{-t}$ tend vers zéro, donne

$$
\boxed{\Gamma(x+1)=x\Gamma(x)}.
$$

**2.** Pour $p,q>0$, intégrons $e^{-s-t}s^{p-1}t^{q-1}$ sur le triangle positif $s+t<R$. Ce triangle contient le carré de côté $R/2$ issu de l’origine et est contenu dans celui de côté $R$, aux bords près. Sur chaque carré, l’intégrale se factorise. Par positivité et encadrement, l’intégrale $I_R$ sur le triangle tend vers $\Gamma(p)\Gamma(q)$.

Posons $u=s+t$. À $u$ fixé, $t$ varie de zéro à $u$. Le changement $t=uv$ donne alors

$$
\begin{aligned}
I_R&=\int_0^R e^{-u}\int_0^u (u-t)^{p-1}t^{q-1}\,dt\,du\\
&=\int_0^R e^{-u}u^{p+q-1}\,du\int_0^1(1-v)^{p-1}v^{q-1}\,dv.
\end{aligned}
$$

Pour justifier l’échange d’ordre, on impose d’abord $s,t\ge\eta$ avec $\eta>0$. Pour $u>2\eta$, l’intégrale en $v$ est alors limitée à $[\eta/u,1-\eta/u]$. Elle est majorée par l’intégrale complète, finie car les exposants aux deux bornes dépassent $-1$. Elle est nulle pour $u<2\eta$. Quand $\eta$ décroît vers zéro, la convergence dominée s’applique en $u$, avec pour majorant un multiple de $e^{-u}u^{p+q-1}$. À la limite en $R$,

$$
\boxed{\Gamma(p)\Gamma(q)=\Gamma(p+q)\int_0^1(1-v)^{p-1}v^{q-1}\,dv}.
$$

### Q2.2

#### Solution

L’homothétie de rapport $R$ donne $V_{r,n}(R)=R^nV_{r,n}(1)$. Supposons $n\ge 2$. Pour $|t|\le 1$, la section de dernière coordonnée $t$ a pour rayon $(1-|t|^r)^{1/r}$. En posant $u=t^r$ pour $t$ positif, puis en utilisant Q2.1, on obtient

$$
\begin{aligned}
\frac{V_{r,n}(1)}{V_{r,n-1}(1)}&=2\int_0^1(1-t^r)^{(n-1)/r}\,dt\\
&=\frac{2}{r}\int_0^1(1-u)^{(n-1)/r}u^{1/r-1}\,du\\
&=\frac{2\Gamma(1+1/r)\Gamma(1+(n-1)/r)}{\Gamma(1+n/r)}.
\end{aligned}
$$

Partant de $V_{r,1}(1)=2$, le produit se simplifie en

$$
\boxed{V_{r,n}(1)=\frac{\bigl(2\Gamma(1+1/r)\bigr)^n}{\Gamma(1+n/r)}}.
$$

On a $\Gamma(1)=1$. Dans Q2.1, en prenant les deux paramètres égaux à $1/2$, la substitution $v=\sin^2\theta$ donne $\Gamma(1/2)^2=\pi$. Ainsi

$$
\begin{aligned}
V_{1,n}(1)&=\frac{2^n}{n!},\\
V_{2,n}(1)&=\frac{\pi^{n/2}}{\Gamma(1+n/2)}.
\end{aligned}
$$

### Q2.3

#### Solution

Les combinaisons convexes de deux suites de points de $K$ passent à la limite, donc $\overline K$ est convexe. Si deux boules de même rayon sont incluses dans $K$, toute combinaison convexe de leurs centres admet une boule de même rayon dans $K$, en ajoutant le même déplacement aux deux centres. En choisissant le plus petit des rayons disponibles, on obtient la convexité de $K^\circ$.

Supposons $B(0,r)\subset K$ et prenons $x_m\in K$ tendant vers $x$. Pour $0\le t<1$, la convexité donne $B(tx_m,(1-t)r)\subset K$. Pour $m$ assez grand cette boule contient celle de centre $tx$ et de rayon $(1-t)r/2$. Ainsi

$$
\boxed{t\overline K\subseteq K^\circ}.
$$

En particulier $tK\subseteq K^\circ$. Pour $\lambda>1$, le choix $t=1/\lambda$ donne $\overline K\subseteq\lambda K$.

### Q2.4

#### Solution

Prenons deux rayons strictement positifs $r$ et $R$. On les choisit de sorte que $K$ contienne la boule fermée centrée en zéro de rayon $r$ et soit inclus dans celle de rayon $R$. Pour $x\ne 0$, le facteur $\|x\|/r$ convient et tout facteur admissible est au moins $\|x\|/R$. La jauge est finie, strictement positive hors de zéro, et

$$
\begin{aligned}
f(x)&\ge \|x\|/R,\\
f(x)&\le \|x\|/r.
\end{aligned}
$$

Pour $\alpha>0$, les facteurs admissibles pour $\alpha x$ s’obtiennent en multipliant ceux de $x$ par ce même scalaire. Ainsi **$f(\alpha x)=\alpha f(x)$**.

Pour $x\ne 0$, une suite de facteurs admissibles tendant vers $f(x)$ donne $x/f(x)\in\overline K$. Par Q2.3, si $f(x)<1$ on a $x\in K^\circ$. Inversement, si $x$ est intérieur, un multiple $(1+\eta)x$ avec $\eta>0$ appartient encore au corps. Il en résulte $f(x)<1$.

Si $f(x)\le 1$, la convexité de $\overline K$ donne $x\in\overline K$. Réciproquement, $x\in\overline K$ implique $x\in\lambda K$ pour tout $\lambda>1$. En prenant l’infimum, on trouve $f(x)\le 1$. Le cas nul est immédiat. Ainsi **l’intérieur est défini par $f(x)<1$ et l’adhérence par $f(x)\le 1$**.

Soient $x,y$ non nuls. Le vecteur $(x+y)/(f(x)+f(y))$ est une combinaison convexe de $x/f(x)$ et $y/f(y)$. Il appartient donc à $\overline K$. Par homogénéité, et aussi si un vecteur est nul,

$$
\boxed{f(x+y)\le f(x)+f(y)}.
$$

### Q2.5

#### Solution

L’homogénéité donne $f(0)=0$. Soit $M$ le maximum des valeurs $f(e_i)$ et $f(-e_i)$ dans la base canonique. En décomposant $x$ suivant les vecteurs signés et en appliquant (ii) et (iii), on obtient

$$
\boxed{f(x)\le M\sum_i |x_i|}.
$$

D’où la continuité en zéro. On majore $f(x)-f(y)$ par $f(x-y)$ puis on échange les deux points. On trouve $|f(x)-f(y)|\le M\|x-y\|_1$, donc la continuité partout.

L’ensemble $K$ défini par $f(x)\le 1$ est convexe par (ii) et (iii), et contient un voisinage de zéro. Sur la sphère euclidienne compacte, $f$ admet un minimum $m>0$ par (i). Ainsi $f(x)\ge m\|x\|$, d’où la bornitude de $K$. Enfin, pour tout facteur strictement positif, l’appartenance de $x$ à $\lambda K$ équivaut à $f(x)\le\lambda$. **Le corps convexe $K$ a pour jauge $f$.**

### Q2.6

#### Solution

Jusqu’à la fin de cette partie, $K$ est symétrique par rapport à l’origine.

Avec les rayons de Q2.4, tout $z$ de norme au plus $1/R$ appartient au polaire par Cauchy-Schwarz. Inversement, pour $z$ non nul dans le polaire, on teste le point $rz/\|z\|$ du corps, ce qui donne $\|z\|\le 1/r$. Ainsi $K^*$ est un corps convexe, symétrique comme $K$.

Pour un facteur strictement positif, la condition $z\in\lambda K^*$ signifie que $z\cdot x\le\lambda$ pour tout $x\in K$. La borne supérieure de ces produits est finie et positive ou nulle puisque $K$ est borné et contient zéro. En prenant l’infimum des majorants strictement positifs,

$$
\boxed{f^*(z)=\sup_{x\in K} z\cdot x}.
$$

### Q2.7

#### Solution

Les cubes $a+C$, pour $a\in\mathbb Z^n$ et $C=[0,1)^n$, forment une partition. Un nombre fini d’entre eux rencontre $K$. En ramenant les morceaux par translation dans $C$, on obtient les ensembles $E_a=C\cap(K-a)$ de volumes $V_a$. La somme de leurs volumes vaut $\operatorname{Vol}(K)>1$.

Si ces ensembles étaient deux à deux disjoints, leur réunion dépasserait le volume du cube unité qui la contient. Deux d’entre eux, d’indices distincts $a$ et $b$, ont un point commun $u$. Alors $z_1=u+a$ et $z_2=u+b$ appartiennent à $K$. **Leur différence $a-b$ est entière et non nulle.**

### Q2.8

#### Solution

Si $\operatorname{Vol}(K)>2^n$, le volume de $K/2$ dépasse $1$. Q2.7 donne deux points distincts $u,v$ de $K/2$ de différence entière. Par symétrie, $2u$ et $-2v$ appartiennent à $K$. Par convexité, leur milieu $u-v$ aussi. Ainsi

$$
\boxed{K\cap\mathbb Z^n\ne\{0\}}.
$$

Supposons le corps fermé de volume $2^n$. Pour chaque entier $m$ strictement positif, le dilaté $(1+1/m)K$ contient un entier non nul $z_m$. Tous appartiennent au borné $2K$. Une même valeur $z$ apparaît donc une infinité de fois. Le long de cette sous-suite, $z/(1+1/m)$ appartient à $K$ et tend vers $z$. La fermeture donne $z\in K$.

### Q2.9

#### Solution

Les sous-niveaux de $f$ sont bornés par Q2.4. Celui de hauteur $f(e_1)$ contient au moins un vecteur entier non nul et seulement un nombre fini de tels vecteurs. Le minimum $m$ de $f$ sur ces points est donc le minimum global sur les entiers non nuls.

Si $\lambda K$ contient un tel point, alors $\lambda\ge m$. Pour tout $\lambda>m$, un minimiseur $z$ vérifie $f(z/\lambda)<1$. Il appartient donc à $\lambda K$. En posant $S$ égal à l’ensemble des facteurs strictement positifs donnant une intersection non triviale, il vient

$$
\boxed{\inf S=\min_{z\in\mathbb Z^n\setminus\{0\}} f(z)}.
$$

Par Q2.8, tout facteur strictement supérieur à $2\operatorname{Vol}(K)^{-1/n}$ convient. On obtient $f(z)\le 2\operatorname{Vol}(K)^{-1/n}$ pour un entier non nul.

Soit $A$ inversible. Le corps $A^{-1}K$ a pour jauge $y\mapsto f(Ay)$ et pour volume $\operatorname{Vol}(K)/|\det A|$. Il existe donc $y\in\mathbb Z^n\setminus\{0\}$ tel que

$$
\boxed{f(Ay)\le 2\left(\frac{|\det A|}{\operatorname{Vol}(K)}\right)^{1/n}}.
$$

### Q2.10

#### Solution

Le cube $[-1,1]^n$ a pour volume $2^n$ et pour jauge la norme infinie. Posons $D=|\det A|$. Q2.9 fournit $x=Ay$ pour un vecteur entier $y$ non nul, avec $|x_i|\le D^{1/n}$ pour chaque coordonnée. Par multiplication, **$|x_1\cdots x_n|\le D$**.

La boule unité de $f(x)=\|x\|_1/n$ a pour volume $2^nn^n/n!$ d’après Q2.2. Q2.9 donne cette fois un vecteur $x=Ay$ tel que $f(x)\le (Dn!/n^n)^{1/n}$. Si une coordonnée s’annule, le produit est nul. Sinon la concavité du logarithme appliquée aux $|x_i|$ donne l’inégalité arithmético-géométrique. Dans les deux cas,

$$
\begin{aligned}
|x_1\cdots x_n|&\le f(x)^n\\
&\le \boxed{D\,\frac{n!}{n^n}}.
\end{aligned}
$$

### Q2.11

#### Solution

**Pavé.** Il faut supposer les $c_i$ strictement positifs. Par exemple, deux valeurs égales à $-1$ ont pour produit $1$ et rendent les contraintes impossibles. Sous cette hypothèse de positivité, la matrice $\operatorname{diag}(1/c_1,\ldots,1/c_n)A$ a un déterminant de valeur absolue $1$. Q2.10 donne donc un entier $y$ non nul tel que **$|(Ay)_i|\le c_i$ pour tout $i$**.

**Approximation simultanée.** En dimension $n+1$, considérons la matrice de déterminant $1$

$$
T=\begin{pmatrix}I_n&-\alpha\\0&1\end{pmatrix}.
$$

Choisissons les demi-côtés $N^{-1/n}$ dans les $n$ premières directions et $N$ dans la dernière. Leur produit vaut un. On trouve un couple entier $(p,q)$ non nul vérifiant $|p_i-q\alpha_i|\le N^{-1/n}$ et $|q|\le N$. Comme $N^{-1/n}<1$, l’égalité $q=0$ forcerait $p=0$. Quitte à changer tous les signes, $1\le q\le N$. On en déduit, pour chaque $i$,

$$
\boxed{\left|\alpha_i-\frac{p_i}{q}\right|\le\frac{1}{qN^{1/n}}}.
$$

**La borne imprimée $N^{-1-1/n}$ est fausse.** Prenons $N=3^n$ et $\alpha_1=1/(2N)$. Pour tout dénominateur autorisé, la fraction $p_1/q$ est négative ou nulle, ou bien au moins égale à $1/N$. L’erreur vaut donc au moins $1/(2N)$, strictement plus que le $1/(3N)$ demandé.

## Partie 3. Minima successifs et réseaux admissibles

On prend l’infimum définissant $\lambda_i(K)$ sur les facteurs **strictement positifs**. Le corps $K$ est symétrique. Sa jauge $f$ est donc une norme.

### Q3.1

#### Solution

Partons de $E_0=\{0\}$. Après $i-1$ choix indépendants, soit $E_{i-1}$ leur espace engendré. Un vecteur de la base canonique est hors de ce sous-espace propre. En se limitant au sous-niveau de sa jauge, qui ne contient qu’un nombre fini d’entiers, on peut choisir un entier $x_i$ de jauge minimale hors de $E_{i-1}$. On ajoute sa direction à $E_{i-1}$ pour former $E_i$.

Les valeurs $d_i=f(x_i)$ sont croissantes au sens large car les ensembles de candidats décroissent. Si $0<t<d_i$, tous les entiers de $tK$ appartiennent à $E_{i-1}$. Si $t>d_i$, les $i$ premiers vecteurs choisis appartiennent à $tK$ par Q2.4. Par définition de l’infimum,

$$
\boxed{\lambda_i(K)=f(x_i)}.
$$

Ces vecteurs sont indépendants par construction. Pour un corps ouvert, le seuil peut ne pas convenir lui-même, comme le montre $K=(-1,1)$ au seuil $1$.

### Q3.2

#### Solution

Chaque colonne de $B$ a des coordonnées entières dans la base $A$ du réseau. On a donc $B=AQ$ avec $Q$ entière. L’inclusion inverse fournit $A=BP$ avec $P$ entière. L’inversibilité de $A$ donne $QP=I_n$. Ainsi $P$ est l’inverse de $Q$. Le produit de leurs déterminants entiers vaut $1$, donc $|\det Q|=1$. Ainsi

$$
\boxed{|\det B|=|\det A|}.
$$

Cette valeur commune définit $\det(\Lambda)$.

### Q3.3

#### Solution

Les réseaux $s\mathbb Z^n$ sont admissibles pour $s$ assez grand par bornitude de $K$. Pour tout réseau admissible $A\mathbb Z^n$, le corps $A^{-1}K$ ne contient aucun entier non nul. Q2.8 impose donc $\operatorname{Vol}(K)/|\det A|\le 2^n$. Par passage à l’infimum,

$$
\boxed{2^n\Delta(K)\ge\operatorname{Vol}(K)}.
$$

Réciproquement, si le volume dépasse $2^n$, cette inégalité donne $\Delta(K)>1$. Le réseau $\mathbb Z^n$, de déterminant $1$, ne peut être admissible. On retrouve le théorème de Minkowski, avec le cas d’égalité pour $K$ fermé par le passage à la limite de Q2.8.

### Q3.4

#### Solution

La première coordonnée de $v$ impose le coefficient $v_1$ de $u$ dans toute écriture sur la base donnée. Les autres coordonnées imposent exactement les congruences

$$
v_i\equiv v_1u_i\pmod p
$$

pour $i$ de $2$ à $n$. Pour $v\in Y$, la première coordonnée n’est pas divisible par $p$. Sa classe est donc inversible modulo ce nombre premier. Il y a donc pour chaque $u_i$ un unique représentant dans $\{0,\ldots,p-1\}$. Ces conditions suffisent puisque les différences $v_i-v_1u_i$ sont alors des multiples de $p$.

Chaque $u$ appartient lui-même à $Y$ et à son réseau. On a donc **une partition de $Y$ en $p^{n-1}$ classes non vides** $\Lambda(p,u)\cap Y$.

### Q3.5

#### Solution

Pour $n\ge 2$, posons $h=p^{-(n-1)/n}$. Chaque point de $K\cap hY$ est le sommet initial d’un cube distinct de la grille rencontrant $K$. Comme $\operatorname{Vol}(K)<1$, la limite admise donne, pour tout nombre premier assez grand,

$$
\#(K\cap hY)<p^{n-1}.
$$

L’une des classes de Q3.4, dilatée par $h$, ne rencontre donc pas $K$. Pour son paramètre $u$, le cardinal demandé est nul.

Choisissons aussi $p$ assez grand pour que chaque coordonnée des points de $K$ soit en valeur absolue strictement inférieure à $p^{1/n}$. Un vecteur de $h^{-1}K\cap\Lambda(p,u)$ est hors de $Y$. Sa première coordonnée est multiple de $p$, donc toutes les autres aussi par Q3.4. Or elles sont toutes strictement inférieures à $p$ en valeur absolue. Ce vecteur est nul.

Par conséquent $h\Lambda(p,u)$ est admissible. La matrice de base initiale étant triangulaire de diagonale $1,p,\ldots,p$, le réseau dilaté a pour déterminant $h^np^{n-1}$, soit **$1$**.

Pour $n=1$, le pas reste égal à $1$. L’intervalle symétrique de longueur inférieure à $1$ ne contient aucun entier non nul. Le réseau unique de la construction est $\mathbb Z$, qui convient directement.

### Q3.6

#### Solution

Notons $V=\operatorname{Vol}(K)$. Pour $0<t<V^{-1/n}$, le corps $tK$ a un volume inférieur à $1$. D’après Q3.5, il admet un réseau admissible $\Lambda$ de déterminant $1$. Alors $t^{-1}\Lambda$ est admissible pour $K$ et son déterminant vaut $t^{-n}$. On a donc $\Delta(K)\le t^{-n}$. En faisant croître $t$ vers $V^{-1/n}$, on obtient

$$
\boxed{\Delta(K)\le\operatorname{Vol}(K)}.
$$

## Partie 4. Réduction de base de Lovász et Scarf

On note $E_j$ l’espace engendré par les $j$ premiers vecteurs de la base, avec $E_0=\{0\}$. On pose $d_i=f_i(b_i)$ et $\delta=1/2-\epsilon$, de sorte que $0<\delta<1/2$. Pour les comparaisons aux minima et les estimations par arrondi, on conserve la **symétrie de $K$** de la partie 3. Dans les contre-exemples sans symétrie, les minima désignent encore les seuils de dimension pour les dilatations positives.

### Q4.1

#### Solution

Le noyau de $\pi_i$ est $E_{i-1}$. L’image $\pi_i(K)$ est convexe et bornée. Elle contient une boule relative autour de zéro, car $\pi_i$ fixe les vecteurs de son image et $K$ contient une boule autour de zéro.

Les antécédents de $\pi_i(x)$ forment la classe $x+E_{i-1}$. Pour tout facteur strictement positif, $\pi_i(x)$ appartient à $t\pi_i(K)$ exactement quand cette classe rencontre $tK$. L’infimum des facteurs admissibles pour la classe est l’infimum des jauges des représentants. Ainsi

$$
\begin{aligned}
g_i(\pi_i(x))&=\inf_{u\in E_{i-1}} f(x+u)\\
&=\boxed{f_i(x)}.
\end{aligned}
$$

En particulier $f_i$ est continue, sous-additive, constante sur chaque classe modulo $E_{i-1}$ et nulle exactement sur cet espace. On a $f_i\le f$ et $d_i>0$.

### Q4.2

#### Solution

Soit $x$ entier non nul, de dernière coordonnée non nulle $m_k$ dans la base du réseau. Ce coefficient est entier. La symétrie et Q4.1 donnent

$$
\begin{aligned}
f(x)&\ge f_k(x)\\
&=|m_k|d_k\\
&\ge d_k.
\end{aligned}
$$

Si les $d_i$ sont croissants, tout tel $x$ vérifie $f(x)\ge d_1$. Comme $b_1$ est lui-même entier non nul, **$f(b_1)=\lambda_1(K)$**.

Sans symétrie, sur $K=[-2,1]$ avec $b_1=1$, la condition d’ordre est automatique. Pourtant $f(1)=1$ alors que $f(-1)=1/2$.

### Q4.3

#### Solution

La fonction $t\mapsto f_i(b_{i+1}+t b_i)$ est continue et tend vers l’infini lorsque $|t|$ tend vers l’infini. En effet, dans l’image de $\pi_i$, la droite a une direction non nulle et la jauge y est minorée par un multiple strictement positif de la norme euclidienne. Le minimum sur les entiers existe. Chaque ajout d’un multiple entier d’une colonne à une autre, comme chaque échange, conserve une base du réseau.

**Invariant.** À l’entrée en étape 2, les deux conditions de réduction sont satisfaites à tous les rangs $j<i$. C’est vrai au départ. La minimisation établit (i) au rang $i$ sans modifier les rangs antérieurs. Si le test (ii) réussit, on peut avancer. Sinon l’échange préserve les paires de rang $j<i-1$, ce qui justifie le recul. À la sortie, toutes les paires conviennent.

**Terminaison.** Une exécution infinie comporterait une infinité d’échanges. Soit $i$ le plus petit rang échangé infiniment souvent. Après les derniers échanges de rang inférieur, $E_{i-1}$ est fixe. Dans la base obtenue à cet instant, considérons l’application $T$ qui extrait les coordonnées de rangs $i$ à $n$. On garde cette application fixe. Elle est nulle sur $E_{i-1}$ et envoie tout entier hors de cet espace sur un entier non nul.

Choisissons $a>0$ tel que $f(x)\ge a\|x\|$. Pour un tel entier $z$ et tout $u\in E_{i-1}$, on a $\|T(z+u)\|\ge 1$. La norme d’opérateur donne donc

$$
f_i(z)\ge a/\|T\|.
$$

Entre deux échanges au rang $i$, la colonne $b_i$ ne peut changer que par ajout d’un élément de $E_{i-1}$. Sa valeur projetée $d_i$ reste inchangée. À chaque échange de ce rang, le nouveau $d_i$ est strictement inférieur à $(1-\epsilon)$ fois l’ancien. Il tendrait vers zéro, en contradiction avec la minoration uniforme. **L’algorithme s’arrête et rend une base réduite**, même sans symétrie.

### Q4.4

#### Solution

En décomposant $E_i$ suivant $E_{i-1}$ et $b_i$, on obtient

$$
d_{i+1}=\min_{\alpha\in\mathbb R} f_i(b_{i+1}+\alpha b_i).
$$

Le minimum existe par Q4.3. Prenons un minimiseur $\alpha$ et un entier $m$ à distance au plus $1/2$ de celui-ci. Les conditions de réduction, la sous-additivité et la symétrie donnent

$$
\begin{aligned}
(1-\epsilon)d_i&\le f_i(b_{i+1})\\
&\le f_i(b_{i+1}+m b_i)\\
&\le d_{i+1}+|m-\alpha|d_i\\
&\le d_{i+1}+d_i/2.
\end{aligned}
$$

Ainsi **$d_{i+1}\ge\delta d_i$**. Pour tout entier non nul de dernier indice $k$, Q4.2 donne $f(x)\ge d_k$. Par itération, $d_k\ge\delta^{k-1}d_1$, donc $f(x)\ge\delta^{n-1}d_1$. Comme $d_1=f(b_1)$, on conclut

$$
\begin{aligned}
\lambda_1(K)&\le f(b_1),\\
f(b_1)&\le\lambda_1(K)\delta^{1-n}.
\end{aligned}
$$

**Sans symétrie**, prenons $\epsilon=1/4$ et la jauge

$$
f(x,y)=\max\{|x|,y-7x,-y/8\}.
$$

Elle vérifie Q2.5, étant positive hors de zéro, homogène pour les facteurs positifs et sous-additive. Les deux vecteurs canoniques ont pour jauge $1$ et $f(m,1)\ge 1$ pour tout entier $m$. La base canonique est donc réduite et propre. Pourtant $d_2=1/8$, car $\max(|t|,1-7t)$ est minimal en $t=1/8$. Sur l’axe vertical, tout entier non nul a pour jauge au moins $1/8$. Hors de cet axe, tout entier a pour jauge au moins $1$. Les minima sont donc $1/8$ et $1$. Ils sont réalisés par $-e_2$ et $e_1$. Ainsi $d_2<\delta d_1$ et $f(e_1)>\lambda_1/\delta$.

### Q4.5

#### Solution

Les coefficients $\mu_{i,j}$ sont des **entiers scalaires**. La matrice des $c_i$ dans la base des $b_i$ est triangulaire supérieure à diagonale unité. Elle est entière d’inverse entière par remontée. La nouvelle famille est une base du réseau et chaque espace $E_j$ est conservé. Les fonctions $f_i$ restent donc identiques. De plus $f_i(c_i)=d_i$.

Construisons les $c_i$ par ordre croissant de $i$. Posons $c_1=b_1$. Pour chaque indice suivant, partons de $v=b_i$. Parcourons les rangs $j$ de $i-1$ à $1$. À chaque rang, remplaçons $v$ par $v+m c_j$ en minimisant $f_j(v+m c_j)$ sur les entiers. Le minimum existe comme en Q4.3 puisque $c_j$ est hors de $E_{j-1}$. Les modifications ultérieures se font dans $E_{j-1}$ et laissent donc acquise la minimalité au rang $j$. Le vecteur final $c_i$ est de la forme voulue et **la base est propre**.

Supposons la base initiale réduite. Au rang $j=i-1$, la différence $c_{i-1}-b_{i-1}$ appartient à $E_{i-2}$. Le minimum vaut donc déjà $f_{i-1}(b_i)$. Cette valeur est conservée jusqu’à la fin. Ainsi (ii) subsiste et (i) découle de la propreté. **La base reste réduite.**

### Q4.6

#### Solution

Pour $j<i$, le minimum de $f_j(b_i+t b_j)$ sur les réels est $d'=f_{j+1}(b_i)$. En arrondissant un minimiseur comme en Q4.4 et en utilisant la propreté, on obtient $f_j(b_i)\le d'+d_j/2$. Posons $S_j=d_j+\cdots+d_{i-1}$. Par récurrence descendante depuis $i$,

$$
\boxed{f_j(b_i)\le d_i+\frac12 S_j}.
$$

Or Q4.4 donne $d_k\le\delta^{k-i}d_i$ pour $k<i$. La somme géométrique donne alors

$$
\begin{aligned}
f_1(b_i)&\le d_i\left(1+\frac{\delta^{1-i}-1}{2(1-\delta)}\right)\\
&\le d_i\delta^{1-i},
\end{aligned}
$$

car $2(1-\delta)\ge 1$. De plus, les $d_k\delta^{1-k}$ sont croissants par Q4.4. Les $i$ premiers vecteurs indépendants ont donc tous une jauge au plus égale à $d_i\delta^{1-i}$. Par la caractérisation de Q3.1,

$$
\boxed{\lambda_i(K)\le d_i\delta^{1-i}}.
$$

La transformation de Q4.5 conserve les $d_i$ et donne une base à la fois propre et réduite. La dernière inégalité vaut donc pour toute base réduite. Sans symétrie, dans l’exemple de Q4.4, $f(e_2)=1$ dépasse aussi bien $d_2+d_1/2$ que $d_2/\delta$. La dernière borne échoue également puisque $\lambda_2=1$ alors que $d_2/\delta=1/2$.

### Q4.7

#### Solution

Prenons les $x_j$ **entiers** de Q3.1. Les $i$ premiers sont indépendants et ne peuvent donc tous appartenir à $E_{i-1}$. Parmi leurs coordonnées non nulles, choisissons le plus grand indice de colonne $k$, puis une ligne $j\le i$ où $x_{j,k}\ne 0$. Alors $k\ge i$. Toutes les coordonnées de cette ligne au-delà de $k$ sont nulles et $|x_{j,k}|\ge 1$. Ainsi

$$
\begin{aligned}
\lambda_i(K)&\ge\lambda_j(K)\\
&=f(x_j)\\
&\ge f_k(x_j)\\
&=|x_{j,k}|d_k\\
&\ge d_k\\
&\ge\delta^{k-i}d_i\\
&\ge\delta^{n-i}d_i.
\end{aligned}
$$

**L’intégralité est nécessaire pour la borne intermédiaire.** Pour $f(x,y)=|x|+2|y|$, la base canonique est réduite et les minima valent $1$ et $2$. Les vecteurs réels $(0,1/2)$ et $(2,0)$ sont indépendants et réalisent ces valeurs. Pour $i=2$, seule la première ligne a une deuxième coordonnée non nulle. L’inégalité demandée imposerait $1\ge 2$. Sans symétrie, la borne finale échoue déjà pour $i=1$ dans l’exemple de Q4.4.

## Bilan

Le pivot de Q1.3 produit une décomposition positive ou un certificat de séparation. Il conduit à la dualité. Le premier théorème de Minkowski et la construction modulaire encadrent le déterminant critique entre $\operatorname{Vol}(K)/2^n$ et $\operatorname{Vol}(K)$.

Pour un corps symétrique et une base réduite, les jauges projetées donnent l’encadrement des minima successifs

$$
\begin{aligned}
\lambda_i(K)&\ge\delta^{n-i}f_i(b_i),\\
\lambda_i(K)&\le\delta^{1-i}f_i(b_i).
\end{aligned}
$$

Le rapport des deux bornes est $\delta^{1-n}$, indépendant du rang $i$.
