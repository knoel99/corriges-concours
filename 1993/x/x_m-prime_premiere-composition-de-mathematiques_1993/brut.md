# X M prime — Première composition de mathématiques 1993 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie le complémentaire d'une courbe plane simple, fermée et régulière. La partie I construit un paramétrage par longueur d'arc. La partie II montre que chaque point du complémentaire peut être joint à l'un de deux points situés de part et d'autre de la courbe, le long d'une même normale. La partie III utilise une variation d'argument pour distinguer leurs composantes, puis établit qu'exactement une composante est bornée.

## I

### Q1

#### Solution

**a)** Posons

$$F(x)=\int_0^x |f'(u)|\,\mathrm du.$$

La fonction $|f'|$ est continue, $T$-périodique et strictement positive. Son minimum $m$ sur $[0,T]$ est donc un minorant strictement positif sur $\mathbb R$. Comme $F'\ge m$, la fonction $F$ est strictement croissante et tend vers $-\infty$ en $-\infty$ et vers $+\infty$ en $+\infty$. Son inverse $\varphi=F^{-1}$ est de classe $\mathcal C^1$. Pour $g=f\circ\varphi$, la dérivation de $F\circ\varphi$ donne

$$|g'(t)|=1.$$

Posons $L=F(T)>0$. La périodicité de $F'$ donne, pour tout $j\in\mathbb Z$,

$$F(x+jT)=F(x)+jL.$$

Si $g(s)=g(t)$, alors $\varphi(s)-\varphi(t)\in T\mathbb Z$ par l'hypothèse sur $f$. La relation de translation de $F$ entraîne $s-t\in L\mathbb Z$. Réciproquement, cette même relation et l'injectivité de $F$ montrent que si $s-t=jL$, alors $\varphi(s)=\varphi(t)+jT$, d'où $g(s)=g(t)$. Cela prouve les propriétés (i) et (ii), avec $L$ comme plus petite période positive.

**b)** Sur $[0,T[$, la courbe $\Gamma$ est parcourue exactement une fois par $f$. Sa longueur s'obtient en intégrant $|f'|$ sur $[0,T]$, ce qui donne $F(T)$. Ainsi

$$\boxed{\operatorname{longueur}(\Gamma)=L.}$$

**c)** Pour toute fonction $\varphi$ satisfaisant les conditions, la règle de la chaîne et la condition de vitesse donnent $\big|(F\circ\varphi)'(t)\big|=1$. Cette dérivée est continue, donc de signe constant. Les reparamétrages cherchés sont exactement

$$\boxed{\varphi(t)=F^{-1}(\sigma t+c)}$$

avec $\sigma\in\{-1,1\}$ et $c\in\mathbb R$. En effet, les compositions obtenues à partir de $F^{-1}$ par les changements de variable $t\mapsto\sigma t+c$ conservent les trois propriétés. Deux reparamétrages diffèrent donc par une translation du paramètre, éventuellement combinée à un renversement de son sens.

## II

### Q2

#### Solution

Soit $z\in\mathbb C\setminus\Gamma$. La fonction $P(t)=|z-g(t)|^2$ est de classe $\mathcal C^1$ et $L$-périodique. Elle atteint sur $[0,L]$ son minimum et son maximum globaux sur $\mathbb R$. Aux paramètres où ces extrema sont atteints, sa dérivée s'annule. Or

$$P'(t)=2\operatorname{Re}\bigl((g(t)-z)\overline{g'(t)}\bigr).$$

Si $P$ est non constante, les valeurs extrêmes sont distinctes, donc les points correspondants de $\Gamma$ aussi. Si $P$ est constante, tous les paramètres conviennent et l'on peut choisir $0$ et $L/2$, dont les images sont distinctes par Q1. **Dans les deux cas, les deux droites sont orthogonales aux tangentes correspondantes.**

### Q3

#### Solution

**a)** La dérivée $g'$ est continue et $L$-périodique. Par continuité uniforme sur $[-L,2L]$, on peut choisir $\alpha\in]0,L/2[$ tel que $|g'(s)-g'(t)|<K$ dès que $s,t\in[-L,2L]$ et $|s-t|<\alpha$. En translatant les deux paramètres d'un même multiple de $L$, on ramène $t$ dans $[0,L[$ et $s$ dans $[-L,2L]$. **La propriété vaut ainsi pour tous les paramètres réels distants de moins de $\alpha$.**

**b)** Pour $0<|s-t|<\alpha$, le théorème fondamental de l'analyse donne

$$g(s)-g(t)-(s-t)g'(t)=\int_t^s\bigl(g'(u)-g'(t)\bigr)\,\mathrm du.$$

Sur le segment de paramètres entre $s$ et $t$, le module de l'intégrande a un maximum strictement inférieur à $K$ par a). L'inégalité triangulaire donne

$$\boxed{|g(s)-g(t)-(s-t)g'(t)|<K|s-t|.}$$

### Q4

#### Solution

Par périodicité, on peut prendre $s,t$ dans $[0,L]$. Sur ce carré la condition $|s-t+nL|\ge\alpha$ pour tout $n\in\mathbb Z$ équivaut à $\alpha\le |s-t|\le L-\alpha$. L'ensemble de ces couples est compact et non vide puisque $\alpha<L/2$. La fonction continue $(s,t)\mapsto |g(s)-g(t)|$ y atteint son minimum. Toute annulation impliquerait $s-t\in L\mathbb Z$, ce que les bornes sur $|s-t|$ excluent. **Ainsi $\beta>0$.**

### Q5

#### Solution

Pour $\sigma\in\{-1,1\}$ et $0<\varepsilon<\beta$, notons $\Gamma_\varepsilon^\sigma$ l'image du paramétrage suivant.

$g_\varepsilon^\sigma(t)=g(t)+\sigma i\varepsilon g'(t).$

Supposons $g(s)=g_\varepsilon^\sigma(t)$. Comme $|g(s)-g(t)|=\varepsilon$, Q4 assure l'existence d'un $n\in\mathbb Z$ tel que $h=s-t+nL$ vérifie $|h|<\alpha$. Par périodicité, $g(s)=g(t+h)$. On a $h\ne0$ puisque $\varepsilon>0$. Q3.b et $|g'(t)|=1$ impliquent

$$|\sigma i\varepsilon-h|<K|h|.$$

Or $|\sigma i\varepsilon-h|=\sqrt{\varepsilon^2+h^2}\ge |h|$, ce qui contredit $K<1$. **Les intersections $\Gamma_\varepsilon^+\cap\Gamma$ et $\Gamma_\varepsilon^-\cap\Gamma$ sont toutes deux vides.**

### Q6

#### Solution

Pour $z\in\mathbb C\setminus\Gamma$, soit $p=g(t)$ un point de $\Gamma$ à distance minimale $d=|z-p|>0$ de $z$, obtenu par compacité. Par le calcul de Q2, $z-p$ est orthogonal à $g'(t)$, d'où, pour un signe $\sigma\in\{-1,1\}$,

$$z=p+\sigma id\,g'(t).$$

Le segment joignant $z$ à $p$, privé de $p$, est dans le complémentaire. En effet, chacun de ses points est à distance strictement inférieure à $d$ de $z$. Posons $r=\min(d,\varepsilon)$ et joignons $z$ au point $p+\sigma irg'(t)$ sur ce segment. On rejoint ensuite $g_\varepsilon^\sigma(t)$ en faisant varier le rayon de $r$ à $\varepsilon$, ce qui reste dans le complémentaire par Q5 appliquée à chaque rayon de $[r,\varepsilon]$. Enfin, le chemin $u\mapsto g_\varepsilon^\sigma((1-u)t)$, pour $u\in[0,1]$, va de $g_\varepsilon^\sigma(t)$ à $z^\sigma$ dans le complémentaire, encore par Q5. **La concaténation donne l'arc demandé.**

## III

Dans Q7 à Q10, on suit le raisonnement par l'absurde du sujet. On suppose qu'un arc $\gamma$ dans $\mathbb C\setminus\Gamma$ vérifie $\gamma(0)=z^+$ et $\gamma(1)=z^-$.

### Q7

#### Solution

En dérivant $h\overline h=1$, on obtient $\operatorname{Re}(h'\overline h)=0$. Comme $1/h=\overline h$, le quotient $h'/h$ est imaginaire pur. On pose

$$\boxed{k(t)=a-i\int_0^t\frac{h'(u)}{h(u)}\,\mathrm du.}$$

Cette fonction est réelle, de classe $\mathcal C^1$, et $k(0)=a$. La dérivée de $h e^{-ik}$ est nulle puisque $ik'=h'/h$. Sa valeur en $0$ est $1$, donc $h=e^{ik}$. Si $\widetilde k$ est une autre solution, $\widetilde k-k$ est continue et à valeurs dans $2\pi\mathbb Z$. Elle est constante sur $[0,L]$ et nulle en $0$. **La solution est unique.**

### Q8

#### Solution

Pour $z\notin\Gamma$, posons $q_z(t)=g(t)-z$ et $\rho_z(t)=|q_z(t)|>0$. La fonction $h=q_z/\rho_z$ est de classe $\mathcal C^1$ et de module $1$. On a

$$\frac{h'(t)}{h(t)}=\frac{g'(t)}{g(t)-z}-\frac{\rho_z'(t)}{\rho_z(t)}.$$

Le dernier terme est la dérivée de $\log\rho_z(t)$, dont l'intégrale sur $[0,L]$ est nulle par périodicité. Ainsi, la variation d'argument donnée par Q7, indépendante de l'argument initial, est

$$N(z)=-i\int_0^L\frac{g'(t)}{g(t)-z}\,\mathrm dt.$$

Comme $h(L)=h(0)$, cette variation appartient à $2\pi\mathbb Z$. En prenant $z=\gamma(s)$, le paramétrage normalisé est exactement $h_s$ et l'on obtient

$$\boxed{n_s=-i\int_0^L\frac{g'(t)}{g(t)-\gamma(s)}\,\mathrm dt.}$$

En particulier,

$$\boxed{n_0=-i\int_0^L\frac{g'(t)}{g(t)-g(0)-i\varepsilon g'(0)}\,\mathrm dt.}$$

$$\boxed{n_1=-i\int_0^L\frac{g'(t)}{g(t)-g(0)+i\varepsilon g'(0)}\,\mathrm dt.}$$

### Q9

#### Solution

**a)** Notons $D_\varepsilon$ l'intégrande commun aux deux expressions du sujet,

$$D_\varepsilon(u)=\frac{g'(u)}{g(u)-g(0)-i\varepsilon g'(0)}-\frac{g'(u)}{g(u)-g(0)+i\varepsilon g'(0)}.$$

Pour $u\in[\alpha,L-\alpha]$, Q4 donne $|g(u)-g(0)|\ge\beta$. Après réduction au même dénominateur, le numérateur de $D_\varepsilon$ est de module $2\varepsilon$ et chacun des deux facteurs du dénominateur est de module au moins $\beta-\varepsilon$. La convergence vers zéro est uniforme sur ce segment, d'où

$$\boxed{\lim_{\varepsilon\to0^+}\int_\alpha^{L-\alpha}D_\varepsilon(u)\,\mathrm du=0.}$$

Pour le second segment, posons $w(u)=(g(u)-g(0))/g'(0)$. Alors $w(0)=0$, $w'(0)=1$ et $|w'|=1$. Par Q3.b, prolongée aux bornes par continuité, $|w(u)-u|\le K|u|$ sur $[-\alpha,\alpha]$. On en déduit

$$|w(u)\pm i\varepsilon|\ge (1-K)\sqrt{u^2+\varepsilon^2}.$$

En faisant le changement de variable $u=\varepsilon v$, on obtient

$$\int_{-\alpha}^{\alpha}D_\varepsilon(u)\,\mathrm du=\int_{-\alpha/\varepsilon}^{\alpha/\varepsilon}B_\varepsilon(v)\,\mathrm dv$$

où

$$B_\varepsilon(v)=\frac{2i\,w'(\varepsilon v)}{\bigl(w(\varepsilon v)/\varepsilon-i\bigr)\bigl(w(\varepsilon v)/\varepsilon+i\bigr)}.$$

Sur cet intervalle, on a

$$|B_\varepsilon(v)|\le\frac{2}{(1-K)^2(1+v^2)}.$$

Sur chaque segment fixe $[-A,A]$, la continuité de $w'$ donne $w'(\varepsilon v)\to1$ uniformément. De plus, $w(\varepsilon v)/\varepsilon\to v$ uniformément car l'erreur y est majorée par $A\sup_{|u|\le\varepsilon A}|w'(u)-1|$. Ainsi $B_\varepsilon$ converge uniformément sur ce segment vers $2i/(1+v^2)$. Par la borne précédente, pour $A\ge1$, les intégrales sur les parties où $|v|>A$ sont majorées en module par $4/((1-K)^2 A)$, indépendamment de $\varepsilon$. Le même contrôle des queues vaut pour l'intégrande limite. On fait tendre $\varepsilon$ vers zéro à $A$ fixé, puis $A$ vers l'infini. La primitive $\arctan$ donne

$$\boxed{\lim_{\varepsilon\to0^+}\int_{-\alpha}^{\alpha}D_\varepsilon(u)\,\mathrm du=2i\pi.}$$

**b)** L'intégrande $D_\varepsilon$ est $L$-périodique. Son intégrale sur $[0,L]$ est donc la somme des deux intégrales de a), par translation de $[L-\alpha,L]$ sur $[-\alpha,0]$.

Pour $\eta\in]0,\beta[$, posons $z_\eta^\pm=g(0)\pm i\eta g'(0)$ et $J(\eta)=N(z_\eta^+)-N(z_\eta^-)$. Ces arguments de $N$ sont dans le complémentaire par Q5. Sur chaque sous-segment compact de $]0,\beta[$, les dénominateurs des intégrandes définissant $J$ sont continus et leurs modules ont un minimum strictement positif sur le produit avec $[0,L]$. La fonction $J$ est donc continue. Comme elle est à valeurs dans $2\pi\mathbb Z$, elle est constante sur $]0,\beta[$. D'après Q8 et a),

$$\lim_{\eta\to0^+}J(\eta)=2\pi.$$

Puisque $n_0-n_1=J(\varepsilon)$, **la valeur cherchée est $2\pi$ pour tout $\varepsilon\in]0,\beta[$.**

### Q10

#### Solution

Le module de $g(t)-\gamma(s)$ est continu et strictement positif sur le compact $[0,1]\times[0,L]$. Il y est donc minoré par une constante strictement positive. Par continuité de l'intégrale de Q8, la fonction $s\mapsto n_s$ est continue. Elle est à valeurs dans $2\pi\mathbb Z$, donc constante sur $[0,1]$. Cela impose $n_0=n_1$, en contradiction avec Q9.b. **Il n'existe aucun arc dans $\mathbb C\setminus\Gamma$ de $z^+$ à $z^-$.**

### Q11

#### Solution

**a)** Par Q6, chaque composante connexe par arcs du complémentaire contient $z^+$ ou $z^-$. Par Q10, ces deux points appartiennent à des composantes distinctes. **Le complémentaire possède exactement deux composantes connexes par arcs.**

**b)** Comme $\Gamma$ est compacte, elle est contenue dans un disque fermé de rayon $R$ centré en $0$. L'extérieur de ce disque est connexe par arcs. En effet, on peut relier deux points de cet extérieur en les joignant radialement à un même cercle de rayon supérieur ou égal à leurs deux modules, puis en suivant un arc de cercle. Cet extérieur est donc inclus dans une seule composante du complémentaire, qui est non bornée. L'autre composante est entièrement contenue dans le disque fermé. **Il y a exactement une composante bornée.**

## Bilan

La reparamétrisation à vitesse unité et l'injectivité modulo la période permettent de contrôler les déplacements normaux, localement par l'estimation de Q3 et à distance par compacité. Le plus proche point fournit ensuite un arc vers l'un des deux points repères. Le saut de $2\pi$ de la variation d'argument distingue leurs composantes, et la connexité par arcs de l'extérieur d'un disque permet de compter les composantes bornées.
