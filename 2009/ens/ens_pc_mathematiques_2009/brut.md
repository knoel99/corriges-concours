# ENS PC — Mathématiques 2009 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, commune aux ENS de Paris, Lyon et Cachan, construit un algorithme d’approximation des racines réelles d’un polynôme. La partie A étudie une fonction d’exclusion $m$ construite par la formule de Taylor. La partie B borne les racines à partir des coefficients. La partie C combine ces résultats pour produire une réunion d’intervalles qui contient toutes les racines réelles et dont chaque point en est proche. La calculatrice est interdite.

## A — Fonction d’exclusion associée à un polynôme

Soit $P(X)=\sum_{k=0}^n a_kX^k$ de degré $n\geq 1$. On note $Z$ son ensemble, supposé non vide, de racines réelles. On utilise la fonction

$$
M(x,t)=|P(x)|-\sum_{k=1}^n \frac{|P^{(k)}(x)|}{k!}t^k.
$$

### QA.1

#### Solution

Pour $x$ fixé, chaque terme $t\mapsto |P^{(k)}(x)|t^k/k!$ est croissant au sens large sur $[0,+\infty[$. Celui d’indice $n$ est strictement croissant, car son coefficient vaut $|a_n|>0$. Ainsi $M(x,\cdot)$ est continue et strictement décroissante sur cet intervalle. On a $M(x,0)=|P(x)|$ et $M(x,t)\to-\infty$ quand $t\to+\infty$. Le théorème des valeurs intermédiaires et la stricte décroissance donnent **un unique zéro $m(x)$ positif ou nul**.

L’égalité $M(x,m(x))=0$ donne l’identité de référence.

$$
|P(x)|-\sum_{k=1}^n\frac{|P^{(k)}(x)|}{k!}m(x)^k=0 \tag{1}
$$

### QA.2

#### Solution

Pour $P(X)=X^2-1$, l’équation $M(x,t)=0$ équivaut à

$$
t^2+2|x|t=|x^2-1|.
$$

En complétant le carré puis en prenant la racine carrée positive ou nulle de $(t+|x|)^2$, on obtient

$$
\boxed{m(x)=-|x|+\sqrt{x^2+|x^2-1|}}.
$$

Cette expression est continue sur $\mathbb R$. Sur $]-1,1[$, elle vaut $1-|x|$. Pour $|x|>1$, elle vaut $\sqrt{2x^2-1}-|x|$. Ces expressions sont dérivables sur chacun des quatre intervalles ouverts délimités par $-1$, $0$ et $1$. Sur $]-\infty,-1[$, la dérivée vaut $1+2x/\sqrt{2x^2-1}$. Sur $]1,+\infty[$, elle vaut $-1+2x/\sqrt{2x^2-1}$. Les formules de chaque côté s’étendent de façon dérivable jusqu’à l’extrémité concernée, d’où les pentes latérales suivantes.

- En $-1$, les dérivées à gauche et à droite valent respectivement $-1$ et $1$.
- En $0$, elles valent respectivement $1$ et $-1$.
- En $1$, elles valent respectivement $-1$ et $1$.

### QA.3

#### Solution

Par unicité du zéro de $M(x,\cdot)$ sur $[0,+\infty[$, on a $m(x)=0$ exactement quand $M(x,0)=0$. Or $M(x,0)=|P(x)|$. Ainsi **les zéros de $m$ sont exactement les racines réelles de $P$**.

### QA.4

#### Solution

La formule de Taylor au point $x$ est exacte pour $P$.

$$
P(y)=P(x)+\sum_{k=1}^n\frac{P^{(k)}(x)}{k!}(y-x)^k.
$$

En isolant $P(x)$ et en appliquant l’inégalité triangulaire, on obtient

$$
|P(y)|\geq |P(x)|-\sum_{k=1}^n\frac{|P^{(k)}(x)|}{k!}|y-x|^k.
$$

Le membre de droite est $M(x,|y-x|)$. Si $P(x)\ne 0$ et $|y-x|<m(x)$, la stricte décroissance de $M(x,\cdot)$ donne

$$
M(x,|y-x|)>0.
$$

Ainsi **$P(y)\ne 0$ sur l’intervalle ouvert de centre $x$ et de rayon $m(x)$**.

### QA.5

#### Solution

Si $x\in Z$, alors $m(x)$ et $d(x,Z)$ sont tous deux nuls. Si $x\notin Z$, QA.4 implique que chaque $z\in Z$ vérifie $|x-z|\geq m(x)$. En prenant le minimum sur l’ensemble fini non vide $Z$, il vient

$$
\boxed{m(x)\leq d(x,Z)}.
$$

### QA.6.1

#### Solution

Fixons $\varepsilon>0$ et supposons $m(x)>\varepsilon$. La stricte décroissance de $M(x,\cdot)$, qui s’annule en $m(x)$, donne

$$
M(x,m(x)+\varepsilon)<0.
$$

$$
M(x,m(x)-\varepsilon)>0.
$$

Pour chaque $t$ fixé, l’application $u\mapsto M(u,t)$ est continue, car les dérivées de $P$ et la valeur absolue sont continues. Il existe donc un même $\eta>0$ tel que, pour tout $y$ vérifiant $|y-x|<\eta$, **les deux signes stricts persistent**.

$$
M(y,m(x)+\varepsilon)<0.
$$

$$
M(y,m(x)-\varepsilon)>0.
$$

### QA.6.2

#### Solution

Si $m(x)\leq\varepsilon$, la stricte décroissance en $t$ donne encore $M(x,m(x)+\varepsilon)<0$. Par continuité en la première variable, il existe $\eta>0$ tel que, si $|y-x|<\eta$, alors

$$
\boxed{M(y,m(x)+\varepsilon)<0}.
$$

### QA.6.3

#### Solution

Soit $\delta>0$ et appliquons QA.6.1 ou QA.6.2 avec $\varepsilon=\delta/2$. Pour $y$ suffisamment proche de $x$, la borne supérieure de ces questions et la décroissance de $M(y,\cdot)$ donnent $m(y)<m(x)+\varepsilon$. Si $m(x)>\varepsilon$, la borne inférieure de QA.6.1 donne $m(y)>m(x)-\varepsilon$. Si $m(x)\leq\varepsilon$, on a directement $m(y)\geq m(x)-\varepsilon$, car $m(y)\geq 0$. Dans les deux cas $|m(y)-m(x)|<\delta$. **La fonction $m$ est continue sur $\mathbb R$.**

### QA.7.1

#### Solution

Soustrayons l’égalité (1) en $x$ de la même égalité en $x+h$. Dans chaque différence de produits, ajoutons puis retranchons $|P^{(k)}(x+h)|m(x)^k$. Le terme de différence des coefficients d’indice $n$ est nul, car $P^{(n)}$ est constante. En divisant par $h\ne 0$, il reste

$$
\begin{aligned}
&\frac{|P(x+h)|-|P(x)|}{h}\\
&\ \ -\sum_{k=1}^n |P^{(k)}(x+h)|\frac{m(x+h)^k-m(x)^k}{hk!}\\
&\ \ -\sum_{k=1}^{n-1}\frac{|P^{(k)}(x+h)|-|P^{(k)}(x)|}{hk!}m(x)^k=0.
\end{aligned}
$$

### QA.7.2

#### Solution

Dans la première somme de QA.7.1, la différence des puissances se factorise sous la forme

$$
m(x+h)^k-m(x)^k=(m(x+h)-m(x))\sum_{j=0}^{k-1}m(x+h)^{k-1-j}m(x)^j.
$$

Ainsi le coefficient de $(m(x+h)-m(x))/h$, lorsqu’on isole ce quotient, tend par continuité de $m$ vers

$$
D(x)=\sum_{k=1}^n\frac{|P^{(k)}(x)|}{(k-1)!}m(x)^{k-1}.
$$

Ici $m^0$ désigne la fonction constante $1$. Puisque $P(x)\ne 0$, QA.3 donne $m(x)>0$, et le terme d’indice $n$ assure $D(x)>0$. Pour $0\leq k<n$, chaque $P^{(k)}(x)$ est non nul. La dérivée de $|P^{(k)}|$ en $x$ vaut donc $P^{(k+1)}(x)\operatorname{signe}(P^{(k)}(x))$, avec $P^{(0)}=P$. Les autres quotients de QA.7.1 ont ainsi une limite. En isolant le taux d’accroissement de $m$ et en réindexant la somme du numérateur, on obtient

$$
\boxed{m'(x)=
\frac{P'(x)\operatorname{signe}(P(x))-
\displaystyle\sum_{k=2}^n\frac{P^{(k)}(x)\operatorname{signe}(P^{(k-1)}(x))}{(k-1)!}m(x)^{k-1}}
{\displaystyle\sum_{k=1}^n\frac{|P^{(k)}(x)|}{(k-1)!}m(x)^{k-1}}}.
$$

### QA.7.3

#### Solution

Si $g$ est dérivable en $x$ et $g(x)=0$, son développement à l’ordre un donne

$$
|g(x+h)|=|g'(x)|\,|h|+o(|h|).
$$

Les dérivées latérales de $|g|$ en $x$ valent alors $-|g'(x)|$ à gauche et $|g'(x)|$ à droite. Si $g(x)\ne 0$, les deux valent $\operatorname{signe}(g(x))g'(x)$. En appliquant ces résultats à $P$ et à ses dérivées, tous les quotients autres que celui de $m$ dans QA.7.1 ont une limite de chaque côté. Le coefficient du quotient de $m$ tend toujours vers $D(x)>0$, puisque $P(x)\ne 0$. **Les deux dérivées latérales de $m$ existent.**

Elles peuvent différer. Pour $P(X)=X^2-1$ en $x=0$, on a $P(0)\ne 0$ et $P'(0)=0$. QA.2 donne $m'_-(0)=1$ et $m'_+(0)=-1$.

### QA.7.4

#### Solution

Supposons désormais jusqu’à la fin de la partie A que toutes les racines réelles de $P$ sont simples. Soit $z\in Z$. On a $m(z)=0$ et $P'(z)\ne 0$. En appliquant (1) en $z+h$, puis en factorisant par $m(z+h)$ et en divisant par $|h|$, on trouve

$$
\frac{|P(z+h)|}{|h|}=\frac{m(z+h)}{|h|}
\left(|P'(z+h)|+\sum_{k=2}^n\frac{|P^{(k)}(z+h)|}{k!}m(z+h)^{k-1}\right).
$$

Quand $h\to 0$, le membre de gauche et le facteur entre parenthèses tendent tous deux vers $|P'(z)|>0$, le second par continuité de $m$ en $z$. Il en résulte

$$
\lim_{h\to 0}\frac{m(z+h)}{|h|}=1.
$$

En rétablissant le signe de $h$ au dénominateur du taux d’accroissement, on obtient

$$
\boxed{m'_-(z)=-1}.
$$

$$
\boxed{m'_+(z)=1}.
$$

### QA.8

#### Solution

À tout point où les $P^{(k)}$ pour $0\leq k<n$ sont non nuls, l’inégalité triangulaire majore le module du numérateur de QA.7.2 par $D(x)$. Le terme $|P'(x)|$ correspond à $k=1$ dans cette somme. On a donc $|m'(x)|\leq 1$ en tout tel point.

Pour $x<y$, subdivisons $[x,y]$ aux zéros intérieurs des polynômes $P,P',\ldots,P^{(n-1)}$. Ils sont en nombre fini, chaque polynôme étant non nul. Sur chaque sous-intervalle fermé, $m$ est continue, et elle est dérivable à l’intérieur avec $|m'|\leq 1$. Le théorème des accroissements finis borne le module de la variation de $m$ sur chaque sous-intervalle par sa longueur. On somme ces bornes par l’inégalité triangulaire. Le cas $x=y$ est immédiat et le cas $x>y$ s’obtient par symétrie. On en déduit

$$
\boxed{|m(y)-m(x)|\leq |y-x|}.
$$

### QA.9.1

#### Solution

Pour $x\ne 0$, divisons (1) par $|a_n||x|^n$.

$$
\frac{|P(x)|}{|a_n||x|^n}=
\sum_{k=1}^n\frac{|P^{(k)}(x)|}{k!|a_n||x|^{n-k}}
\left(\frac{m(x)}{|x|}\right)^k.
$$

Lorsque $|x|\to\infty$, le membre de gauche tend vers $1$ et le coefficient de $(m(x)/|x|)^k$ vers $\binom nk$, par les termes dominants de $P$ et de ses dérivées. Les limites admises de $m(x)/|x|$ sont positives ou nulles et finies, puisque QA.5 donne $m(x)\leq |x-z|$ pour n’importe quel $z\in Z$. En passant à la limite dans la somme finie aux deux infinis, on obtient, pour chaque $\ell\in\{m_-,m_+\}$,

$$
\boxed{1-\sum_{k=1}^n\binom nk\ell^k=0}.
$$

### QA.9.2

#### Solution

D’après le binôme de Newton, l’équation précédente s’écrit $(1+\ell)^n=2$. Comme $\ell\geq 0$, elle admet une seule solution possible. Ainsi

$$
\boxed{m_-=2^{1/n}-1}.
$$

$$
\boxed{m_+=2^{1/n}-1}.
$$

### QA.10

#### Solution

La distance à $Z$ est continue, comme minimum d’un nombre fini de fonctions continues. Le quotient $f=m/d(\cdot,Z)$ est donc continu et strictement positif hors de $Z$. Pour chaque $z\in Z$, si $x$ est assez proche de $z$, ce dernier est la racine la plus proche et $d(x,Z)=|x-z|$. QA.7.4 donne alors $f(x)\to 1$ quand $x\to z$ hors de $Z$. Avec la valeur prescrite $f(z)=1$, la fonction $f$ est continue et strictement positive sur $\mathbb R$.

Posons $L=\max_{z\in Z}|z|$. Les inégalités triangulaires donnent $d(x,Z)\geq |x|-L$ et $d(x,Z)\leq |x|+L$, donc $d(x,Z)/|x|\to 1$ aux deux infinis. Par QA.9.2, $f$ y tend vers $c_n=2^{1/n}-1>0$. Il existe donc $T>0$ tel que $f(x)\geq c_n/2$ pour $|x|\geq T$. Sur $[-T,T]$, le minimum de $f$ est strictement positif par continuité et compacité. Pour le polynôme $P$ fixé, prenons

$$
\alpha_n=\min\left(\frac{c_n}{2},\min_{x\in[-T,T]} f(x)\right).
$$

On a $f(x)\geq\alpha_n$ sur $\mathbb R$. En multipliant par $d(x,Z)$ hors de $Z$, et puisque les deux membres sont nuls sur $Z$, on obtient

$$
\boxed{\alpha_n d(x,Z)\leq m(x)}.
$$

## B — Détermination d’un intervalle de $\mathbb R$ contenant toutes les racines de $P$

On note $x_0$ le plus grand module d’une racine réelle de $P$.

### QB.1

#### Solution

Dans cette partie, $a_n=1$ et au moins un coefficient $a_k$ d’indice $k<n$ est non nul. Sur $]0,+\infty[$, posons

$$
H(r)=\frac{Q(r)}{r^n}.
$$

$$
H(r)=1-\sum_{k=0}^{n-1}\frac{|a_k|}{r^{n-k}}.
$$

La fonction $H$ est continue et strictement croissante, car chaque terme soustrait est décroissant au sens large et au moins un l’est strictement. Elle tend vers $-\infty$ en $0^+$ et vers $1$ en $+\infty$. Elle admet donc un unique zéro $\rho>0$, qui est aussi **l’unique zéro strictement positif de $Q$**.

### QB.2

#### Solution

Pour toute racine réelle $z$, l’égalité $P(z)=0$ et l’inégalité triangulaire donnent

$$
|z|^n\leq\sum_{k=0}^{n-1}|a_k||z|^k.
$$

Si $z\ne 0$, on a donc $H(|z|)\leq 0$. Or $Q(r)>0$ donne $H(r)>0$, d’où $|z|<r$ par stricte croissance de $H$. Si $z=0$, on a aussi $|z|<r$. En particulier

$$
\boxed{x_0\leq r}.
$$

Le même raisonnement avec $Q(r)\geq 0$ donne $|z|\leq r$.

### QB.3

#### Solution

Soit $S=\sum_{k=0}^{n-1}|a_k|$. Si une racine $z$ satisfait $|z|>1$, alors $|z|^k\leq |z|^{n-1}$ pour $k\leq n-1$. L’inégalité de QB.2 donne

$$
|z|^n\leq S|z|^{n-1}.
$$

En divisant par $|z|^{n-1}$, on obtient $|z|\leq S$. Les autres racines ont un module au plus égal à $1$. Ainsi

$$
\boxed{x_0\leq\max(1,S)}.
$$

### QB.4

#### Solution

Prenons $c=1$ et appliquons QB.3 au polynôme unitaire $(X-1)P(X)$, qui contient toutes les racines de $P$. Son coefficient de $X^n$ vaut $a_{n-1}-1$ et son terme constant vaut $-a_0$. Le coefficient de $X^k$ vaut $a_{k-1}-a_k$ pour $1\leq k\leq n-1$. La somme de leurs modules est

$$
T=|a_{n-1}-1|+\sum_{k=1}^{n-1}|a_k-a_{k-1}|+|a_0|.
$$

Cette somme est au moins égale au module de la somme de ces coefficients. Cette dernière vaut $-1$, car $(X-1)P(X)$ s’annule en $1$ et son coefficient dominant vaut $1$. Ainsi $\max(1,T)=T$, et

$$
\boxed{x_0\leq |a_{n-1}-1|+\sum_{k=1}^{n-1}|a_k-a_{k-1}|+|a_0|}.
$$

### QB.5

#### Solution

Tous les $a_k$ sont ici strictement positifs, avec $a_n=1$. Pour écrire la borne de l’énoncé, posons

$$
r=\max\left(\{a_0/a_1\}\cup\{2a_{k-1}/a_k : 2\leq k\leq n\}\right).
$$

Le second ensemble est vide si $n=1$. Avec $b_k=a_k r^k$, le choix de $r$ donne $b_0\leq b_1$. Pour $2\leq k\leq n$, il donne $2b_{k-1}\leq b_k$. Montrons par récurrence que $\sum_{j=0}^{k-1}b_j\leq b_k$ pour $1\leq k\leq n$. Le cas $k=1$ est acquis. Si la propriété est vraie au rang $k-1$, la somme au rang $k$ est au plus $2b_{k-1}$, donc au plus $b_k$.

Au rang $n$, c’est exactement $Q(r)\geq 0$, puisque $b_n=r^n$. La version large de QB.2 conclut.

$$
\boxed{x_0\leq r}.
$$

### QB.6

#### Solution

Pour $P_1(X)=(X+1)(X+2)$, les coefficients sous le terme dominant sont $a_1=3$ et $a_0=2$. QB.4 donne $2+1+2=5$, tandis que QB.5 donne $\max(6,2/3)=6$. **QB.4 est meilleure pour $P_1$.**

Pour $P_2(X)=(X+2)(X+3)$, ils sont $a_1=5$ et $a_0=6$. QB.4 donne $4+1+6=11$, tandis que QB.5 donne $\max(10,6/5)=10$. **QB.5 est meilleure pour $P_2$.**

## C — Algorithme d’exclusion

On choisit $R>0$ tel que $Z\subseteq[-R,R]$. Le balayage part de $y_0=-R$ et de $F_{0,\varepsilon}=\varnothing$. L’ensemble cible $Z_\varepsilon$ est l’union des intervalles fermés de rayon $\varepsilon/\alpha_n$ centrés aux racines.

### QC.1

#### Solution

Selon QA.9.2, $m(t)/t$ tend vers $2^{1/n}-1>0$ quand $t\to+\infty$, donc $m(t)\to+\infty$. Pour chaque $y_j$, la recherche d’un entier $k$ tel que $m(y_j+k\varepsilon)\geq\varepsilon/2$ aboutit. Dans la branche directe l’incrément est au moins $\varepsilon/2$. Dans l’autre branche il est au moins $\varepsilon$. Par récurrence

$$
y_j\geq -R+j\varepsilon/2.
$$

Tout entier $n_0>4R/\varepsilon$ convient. **L’algorithme peut s’arrêter au premier indice $n_0$ tel que $y_{n_0}>R$.**

### QC.2

#### Solution

Les intervalles $[y_j,y_{j+1}[$ pour $0\leq j<n_0$ recouvrent $[-R,R]$. Si le pas est direct, tout $u$ de cet intervalle satisfait $|u-y_j|<m(y_j)$, donc $P(u)\ne 0$ par QA.4.

Dans la branche de recherche sur la grille, une racine $z\in[y_j,y_{j+1}[$ doit satisfaire $y_{j+1}-z\geq m(y_{j+1})$, toujours par QA.4, cette fois au centre $y_{j+1}$. Elle se trouve donc dans $[y_j,y_{j+1}-m(y_{j+1})]$, qui est ajouté à $F_{j+1,\varepsilon}$. Si le bord droit de cet intervalle est à gauche de $y_j$, aucune racine ne se trouve dans le pas considéré. Les ensembles $F_{j,\varepsilon}$ sont croissants pour l’inclusion. Chaque racine est donc présente à l’arrêt.

$$
\boxed{Z\subseteq F_{n_0,\varepsilon}}.
$$

### QC.3

#### Solution

Seule la branche de recherche sur la grille ajoute des points. Considérons un intervalle ajouté avec $y_{j+1}=y_j+k\varepsilon$. Les points $c_i=y_j+i\varepsilon$ pour $0\leq i<k$ vérifient tous $m(c_i)<\varepsilon/2$, par le test d’entrée dans la branche et le choix minimal de $k$. Le bord droit de l’intervalle ajouté vérifie

$$
y_{j+1}-m(y_{j+1})\leq c_{k-1}+\varepsilon/2.
$$

Tout point $u$ de cet intervalle est donc à distance au plus $\varepsilon/2$ d’un $c_i$. Entre deux points successifs de la grille, on prend le plus proche, et au-delà du dernier, on prend $c_{k-1}$. Par QA.8,

$$
m(u)\leq m(c_i)+|u-c_i|.
$$

Le membre de droite est strictement inférieur à $\varepsilon$. Par QA.10, on obtient $d(u,Z)<\varepsilon/\alpha_n$. Le minimum définissant cette distance est atteint, donc $u$ appartient à l’un des $B_{i,\varepsilon}$. Ainsi

$$
\boxed{F_{n_0,\varepsilon}\subseteq Z_\varepsilon}.
$$

### QC.4

#### Solution

En chaque point d’évaluation $u$, construisons par dichotomie un minorant $\ell(u)$ de $m(u)$ à $\varepsilon/4$ près. La stricte décroissance de $M(u,\cdot)$ permet de partir de $[0,T]$ avec $M(u,T)\leq 0$, en augmentant $T>0$ jusqu’à ce que ce soit le cas. On conserve un intervalle contenant le zéro et on s’arrête dès que sa longueur est au plus $\varepsilon/4$. Son extrémité gauche $\ell(u)$ vérifie

$$
\ell(u)\leq m(u).
$$

$$
m(u)\leq\ell(u)+\varepsilon/4.
$$

Dans l’algorithme, utilisons partout $\ell$ à la place de $m$, gardons le seuil $\varepsilon/2$ et prenons un pas de grille $\varepsilon/2$. La recherche finit car $\ell(u)\to+\infty$ quand $u\to+\infty$. Chaque incrément est au moins $\varepsilon/2$, donc le balayage finit aussi. Puisque chaque rayon utilisé est un minorant du vrai rayon d’exclusion, la preuve de QC.2 conserve toutes les racines.

Dans un pas sur la grille, posons $c_i=y_j+i\varepsilon/2$ pour $0\leq i\leq k$, où $c_k=y_{j+1}$ est le premier point accepté. On a

$$
c_k-\ell(c_k)\leq c_{k-1}.
$$

Tout point de l’intervalle conservé, si celui-ci est non vide, est donc à distance au plus $\varepsilon/4$ d’un point rejeté $c_i$ d’indice $i<k$. En ce point, $m(c_i)\leq\ell(c_i)+\varepsilon/4<3\varepsilon/4$. La propriété de Lipschitz donne $m(u)<\varepsilon$ sur l’intervalle conservé. Comme en QC.3, QA.10 donne alors $u\in Z_\varepsilon$. **L’algorithme approché conserve les deux inclusions pour le même $Z_\varepsilon$.**

## Bilan

Le développement de Taylor fournit un rayon d’exclusion, et les racines simples permettent de comparer ce rayon à la distance aux racines. Les bornes tirées des coefficients donnent une zone de recherche initiale. Le balayage conserve toutes les racines et localise chaque point retenu à une distance au plus $\varepsilon/\alpha_n$ de l’une d’elles.
