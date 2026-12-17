# X-ENS PC — Mathématiques 2014 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

La composition de mathématiques dure quatre heures et se traite sans calculatrice. Les trois parties sont indépendantes. Chacune illustre une façon de contrôler une intégrale lorsqu’un paramètre devient grand, ou lorsqu’une période devient petite.

- **I — Intégrales à phase réelle (Q1 à Q4).** On mesure la contribution du minimum de la phase. Les dilatations, la convergence dominée et le développement limité au bord conduisent à l’équivalent de Stirling.
- **II — Fonctions périodiques (Q5 à Q8).** La moyenne d’une oscillation rapide apparaît d’abord par les coefficients de Fourier, puis par un découpage en périodes. Cette seconde approche permet de traiter le forçage continu de l’équation différentielle.
- **III — Intégrales oscillantes (Q9 à Q11).** On intègre par parties lorsque la dérivée de la phase est éloignée de zéro. Si elle peut s’annuler, on ajuste la taille du voisinage où l’on renonce à exploiter les oscillations.

Les dilatations de Q1, la récurrence de Q4(a), les premières étapes de Q7 et l’intégration par parties de Q9(a) donnent des points d’entrée directs. Les justifications de régularité en Q3, la reconstruction en Q5 et l’estimation uniforme de Q11 demandent davantage de temps. En cas de blocage, Q7 peut être abordée indépendamment de Q5 et Q6, et Q10 se traite sans les opérateurs de Q9.

## Partie I — Intégrales à phase réelle

Les changements de variable ramènent la phase à un modèle linéaire ou quadratique. On applique ensuite un théorème de convergence à une intégrale dont le domaine est fixe.

**Rappels de cours.** Pour la convergence dominée, on contrôle séparément la limite à argument fixé et une majoration intégrable commune aux intégrandes. Dans un changement de variable, la dérivée de l’inverse intervient dans l’amplitude. Sur un segment, la dérivée à une borne se comprend du côté du segment.

### Q1

> [!INDICATION]
> Chercher dans chaque cas une dilatation telle que le paramètre disparaisse de l’exponentielle. Suivre aussi la variation de la borne supérieure et le facteur issu de la différentielle.

> [!INDICATION]
> Prolonger l’amplitude transformée par zéro sur la demi-droite. Pour la limite ponctuelle, fixer l’argument avant de faire tendre $t$ vers l’infini. Pour la domination, exploiter la norme uniforme de $g$ sur son segment.

#### Solution

**(a)** Pour $t>0$, on pose $g_t(u)=g(u/t)$ sur $[0,td]$. On prolonge cette fonction par zéro au-delà du segment. Le changement de variable $u=tx$ donne

$$
t\int_0^d e^{-tx}g(x)\,\mathrm{d}x=\int_0^{+\infty}e^{-u}g_t(u)\,\mathrm{d}u.
$$

Pour chaque $u\ge0$, on finit par avoir $u\le td$. L’argument $u/t$ tend alors vers zéro. Par continuité, $g_t(u)$ converge vers $g(0)$.

Le produit $e^{-u}g_t(u)$ est dominé par $\|g\|_\infty e^{-u}$, intégrable sur $[0,+\infty[$.

Par convergence dominée, l’intégrale de droite tend vers $g(0)$, car l’intégrale de $e^{-u}$ sur cette demi-droite vaut $1$. Comme $g(0)\ne0$,

$$
\boxed{\int_0^d e^{-tx}g(x)\,\mathrm{d}x\underset{t\to+\infty}{\sim}\frac{g(0)}{t}}.
$$

**(b)** On pose cette fois $\widetilde g_t(u)=g(u/\sqrt t)$ sur $[0,d\sqrt t]$ et on prolonge par zéro au-delà. Avec le changement de variable $u=\sqrt t\,x$, on obtient

$$
\sqrt t\int_0^d e^{-tx^2}g(x)\,\mathrm{d}x=\int_0^{+\infty}e^{-u^2}\widetilde g_t(u)\,\mathrm{d}u.
$$

Pour chaque $u$ fixé, $\widetilde g_t(u)$ tend vers $g(0)$. La domination par $\|g\|_\infty e^{-u^2}$ et la valeur de l’intégrale gaussienne rappelée dans l’énoncé donnent

$$
\boxed{\int_0^d e^{-tx^2}g(x)\,\mathrm{d}x\underset{t\to+\infty}{\sim}\frac{\sqrt\pi\,g(0)}{2\sqrt t}}.
$$

> [!METHODE]
> Dans un modèle à phase $x^p$, la dilatation $u=t^{1/p}x$ isole l’échelle $t^{-1/p}$. Le prolongement par zéro donne un domaine d’intégration commun, même si la nouvelle borne tend vers l’infini.

> [!PIEGE]
> La convergence de $g_t(u)$ vaut à $u$ fixé. Lorsque $u$ croît avec $t$, l’argument de la fonction peut rester proche de $d$. C’est la domination intégrable par le poids exponentiel qui permet le passage à la limite.

### Q2

> [!INDICATION]
> Déduire la monotonie de $\Phi$ du signe de sa dérivée et déterminer l’image du segment à partir des deux bornes.

> [!INDICATION]
> Extraire le facteur qui contient la valeur de la phase en $a$. Après substitution, écrire l’amplitude à l’aide de l’inverse de $\Phi$ et vérifier qu’elle satisfait les hypothèses de Q1(a).

#### Solution

**(a)** La fonction $\Phi$ est de classe $\mathcal C^1$ sur $[a,b]$. Sa dérivée $\varphi'$ est strictement positive, donc $\Phi$ est strictement croissante.

Par continuité, elle réalise une bijection de $[a,b]$ sur $[0,\beta]$, où

$$
\boxed{\beta=\varphi(b)-\varphi(a)}.
$$

**(b)** La dérivée de $\Phi$ ne s’annulant pas, son inverse est de classe $\mathcal C^1$, avec des dérivées unilatérales aux bornes. On pose

$$
A(u)=\frac{f(\Phi^{-1}(u))}{\varphi'(\Phi^{-1}(u))}.
$$

L’amplitude $A$ est continue sur $[0,\beta]$ et $A(0)=f(a)/\varphi'(a)\ne0$. Par le changement de variable $u=\Phi(x)$,

$$
F(t)=e^{-t\varphi(a)}\int_0^\beta e^{-tu}A(u)\,\mathrm{d}u.
$$

D’après Q1(a), l’intégrale transformée est équivalente à $A(0)/t$. La valeur de $A(0)$ est déterminée par le jacobien au bord et l’on rétablit le facteur exponentiel extrait avant le changement de variable.

$$
\boxed{F(t)\underset{t\to+\infty}{\sim}\frac{e^{-t\varphi(a)}f(a)}{\varphi'(a)t}}.
$$

> [!METHODE]
> Pour passer de l’intégrale au modèle de Q1, conserver les trois éléments séparément jusqu’au calcul final. La valeur de la phase au minimum donne le facteur exponentiel, le changement d’échelle donne la puissance de $t$ et le jacobien donne le facteur $1/\varphi'(a)$.

### Q3

> [!INDICATION]
> Au voisinage de $a$, le premier terme utile du développement de $\varphi(x)-\varphi(a)$ est d’ordre deux. Partir du quotient définissant la dérivée à droite de $\psi$.

> [!INDICATION]
> Pour établir la continuité de la dérivée, développer aussi $\varphi'(x)$ et étudier la dérivée de la racine pour $x>a$. Utiliser son signe pour la bijection.

> [!INDICATION]
> Dans la dernière sous-question, choisir la nouvelle variable de sorte que l’écart de phase devienne son carré. Déterminer avec soin le facteur provenant de la dérivée de l’inverse à l’origine.

#### Solution

**(a)** La fonction $\varphi$ est strictement croissante sur $[a,b]$, donc la racine $\psi=\sqrt{\varphi-\varphi(a)}$ est bien définie. Elle est continue sur le segment et de classe $\mathcal C^1$ sur $]a,b]$.

Posons $\kappa=\varphi''(a)>0$. Pour $h\to0^+$, Taylor-Young donne

$$
\varphi(a+h)-\varphi(a)=\frac{\kappa}{2}h^2+o(h^2).
$$

Comme $\psi(a)=0$, il s’ensuit que $\psi(a+h)/h$ tend vers $\sqrt{\kappa/2}$. Pour établir la continuité de $\psi'$ en $a$, on a aussi

$$
\varphi'(a+h)=\kappa h+o(h).
$$

Pour $x>a$, $\psi'(x)=\varphi'(x)/(2\psi(x))$. Les deux développements donnent donc

$$
\lim_{x\to a^+}\psi'(x)=\frac{\kappa}{2\sqrt{\kappa/2}}.
$$

Cette limite coïncide avec la dérivée à droite calculée précédemment. Ainsi $\psi$ est de classe $\mathcal C^1$ sur $[a,b]$ et

$$
\boxed{\psi'(a)=\sqrt{\frac{\varphi''(a)}2}}.
$$

**(b)** La formule de $\psi'$ et sa valeur en $a$ montrent que la dérivée est strictement positive sur tout le segment. Par continuité et stricte croissance, $\psi$ est bijective de $[a,b]$ sur $[0,\beta]$, avec

$$
\boxed{\beta=\sqrt{\varphi(b)-\varphi(a)}}.
$$

**(c)** L’inverse de $\psi$ est de classe $\mathcal C^1$ sur $[0,\beta]$. Le changement de variable $u=\psi(x)$ donne

$$
F(t)=e^{-t\varphi(a)}\int_0^\beta e^{-tu^2}\frac{f(\psi^{-1}(u))}{\psi'(\psi^{-1}(u))}\,\mathrm{d}u.
$$

L’amplitude est continue et vaut $f(a)/\psi'(a)\ne0$ en $u=0$. Q1(b) donne

$$
\boxed{F(t)\underset{t\to+\infty}{\sim}\sqrt{\frac{\pi}{2\varphi''(a)}}\,\frac{e^{-t\varphi(a)}f(a)}{\sqrt t}}.
$$

> [!PIEGE]
> Le quotient $\psi(a+h)/h$ établit la dérivabilité au bord. La continuité de la dérivée exige aussi une limite de $\psi'(a+h)$. Utiliser le développement de $\varphi'$ fourni par sa propre dérivabilité en $a$.

### Q4

> [!INDICATION]
> Intégrer par parties en dérivant la puissance et en primitivant l’exponentielle. Examiner le terme de bord près de zéro puis près de l’infini.

> [!INDICATION]
> Dilater la variable pour faire apparaître une phase indépendante de $n$. Identifier son unique point critique et vérifier chaque hypothèse du Résultat 1, y compris l’intégrabilité sur la demi-droite.

#### Solution

**(a)** Pour $n\ge1$, l’intégrande $x^{n-1}e^{-x}$ est borné au voisinage de zéro et intégrable à l’infini par décroissance exponentielle. On a $\Gamma(1)=1$. Dans l’intégration par parties de $\Gamma(n+1)$, le terme $x^n e^{-x}$ s’annule aux deux extrémités, d’où

$$
\Gamma(n+1)=n\Gamma(n).
$$

Par récurrence,

$$
\boxed{\Gamma(n)=(n-1)!}
$$

pour tout $n\ge1$.

**(b)** Pour $n\ge1$, le changement de variable $x=ny$ donne

$$
\Gamma(n+1)=n^{n+1}\int_0^{+\infty}e^{-n(y-\ln y)}\,\mathrm{d}y.
$$

Pour la phase $\varphi(y)=y-\ln y$, la dérivée $1-1/y$ s’annule seulement en $c=1$. On a $\varphi(1)=1$ et $\varphi''(1)=1$.

Avec l’amplitude constante $1$, la condition d’intégrabilité du Résultat 1 est satisfaite, puisque $e^{-\varphi(y)}=ye^{-y}$. Le Résultat 1 donne

$$
\int_0^{+\infty}e^{-n(y-\ln y)}\,\mathrm{d}y\underset{n\to+\infty}{\sim}\sqrt{2\pi}\,\frac{e^{-n}}{\sqrt n}.
$$

En multipliant par $n^{n+1}$ et en utilisant Q4(a), on obtient

$$
\boxed{n!\underset{n\to+\infty}{\sim}\sqrt{2\pi}\,n^{n+1/2}e^{-n}}.
$$

> [!METHODE]
> La dilatation place le point critique en un point fixe. Le facteur issu de la puissance $x^n$ est $n^n$. La différentielle apporte un facteur $n$, d’où la puissance $n^{n+1}$. Le terme $e^{-n}$ vient ensuite de la valeur de la phase au minimum.

## Partie II — Fonctions périodiques

Le coefficient $c_0(\psi)$ est la moyenne de $\psi$ sur une période. Pour voir comment il se détache, on peut suivre les modes de Fourier séparément ou regrouper les oscillations par périodes complètes.

**Rappels de cours.** Une série de fonctions converge normalement quand la série de leurs normes uniformes converge. Sur un segment, la convergence uniforme permet d’intégrer terme à terme. Pour une fonction périodique continue, la moyenne est indépendante du point de départ de la période.

### Q5

> [!INDICATION]
> Intégrer par parties sur une période entière. Le produit au bord est périodique parce que l’indice $n$ est entier.

> [!INDICATION]
> Pour sommer les modules, appliquer Cauchy-Schwarz d’abord sur un ensemble fini d’indices. La formule de Parseval suggérée par le sujet contrôle le facteur qui contient les coefficients de $\phi'$.

> [!INDICATION]
> Pour retrouver la fonction à partir de ses coefficients, moyenner ses sommes de Fourier. Chercher un noyau positif en développant le carré du module d’une somme géométrique, puis étudier sa masse à distance de l’origine.

#### Solution

**(a)** Pour $n\in\mathbb Z$, une intégration par parties donne

$$
c_n(\phi')=\frac{[e^{-inx}\phi(x)]_0^{2\pi}}{2\pi}+in\,c_n(\phi).
$$

Le crochet est nul par périodicité. Pour $n\ne0$,

$$
\boxed{c_n(\phi)=\frac{c_n(\phi')}{in}}.
$$

**(b)** La formule de Parseval indiquée dans le sujet donne la borne finie suivante, pour tout entier $N\ge1$.

$$
\sum_{|n|\le N}|c_n(\phi')|^2\le\frac1{2\pi}\int_0^{2\pi}|\phi'(x)|^2\,\mathrm{d}x.
$$

Cette inégalité s’obtient directement en développant l’intégrale du carré du module de $\phi'(x)-\sum_{|n|\le N}c_n(\phi')e^{inx}$ et en utilisant l’orthogonalité des exponentielles. Notons $E_N$ l’ensemble des indices entiers non nuls de module au plus $N$. Par Q5(a) et Cauchy-Schwarz,

$$
\sum_{n\in E_N}|c_n(\phi)|\le
\left(\sum_{n\in E_N}|c_n(\phi')|^2\right)^{1/2}
\left(\sum_{n\in E_N}\frac1{n^2}\right)^{1/2}.
$$

Le membre de droite est borné indépendamment de $N$. En ajoutant le terme d’indice zéro, **la série $\sum_{n\in\mathbb Z}|c_n(\phi)|$ converge**.

**(c)** Pour $N\ge1$, considérons le polynôme trigonométrique positif

$$
K_N(u)=\frac1N\left|\sum_{k=0}^{N-1}e^{iku}\right|^2.
$$

Le carré produit les termes $e^{i(k-\ell)u}$ pour $0\le k,\ell<N$. Pour une différence $n=k-\ell$ de module inférieur à $N$, il y a $N-|n|$ couples. On trouve

$$
K_N(u)=\sum_{|n|<N}\left(1-\frac{|n|}{N}\right)e^{inu}.
$$

Son intégrale sur $[-\pi,\pi]$ vaut donc $2\pi$, car chacun des modes non constants a une intégrale nulle.

Dans la formule de la somme géométrique, le numérateur $1-e^{iNu}$ est de module au plus $2$. Le dénominateur $1-e^{iu}$ est de module $2|\sin(u/2)|$. Pour $0<\eta<\pi$, il vient, si $\eta\le |u|\le\pi$,

$$
K_N(u)\le\frac{1}{N\sin^2(\eta/2)}.
$$

Posons $P_N(x)=(2\pi)^{-1}\int_{-\pi}^{\pi}\phi(x-u)K_N(u)\,\mathrm{d}u$. Sur $|u|<\eta$, le module de $\phi(x-u)-\phi(x)$ est au plus $\|\phi'\|_\infty\eta$. Sur le reste, il est au plus $2\|\phi\|_\infty$. Par positivité et normalisation de $K_N$,

$$
\|P_N-\phi\|_\infty\le \|\phi'\|_\infty\eta+\frac{2\|\phi\|_\infty}{N\sin^2(\eta/2)}.
$$

On choisit d’abord $\eta$ pour rendre le premier terme aussi petit que souhaité. Pour cet $\eta$ fixé, le second s’annule à la limite $N\to+\infty$. Comme la borne est indépendante de $x$, on obtient la convergence uniforme de $P_N$ vers $\phi$.

D’autre part, en intégrant chaque terme de $K_N$ et en utilisant la périodicité,

$$
P_N(x)=\sum_{|n|<N}\left(1-\frac{|n|}{N}\right)c_n(\phi)e^{inx}.
$$

Par Q5(b), la série $\sum_{n\in\mathbb Z}c_n(\phi)e^{inx}$ converge normalement. Les polynômes $P_N$ convergent aussi uniformément vers cette somme. En effet, les poids tendent vers $1$ sur toute somme finie et le reste est majoré par la queue de $\sum_n |c_n(\phi)|$. La série représente donc $\phi$ et l’inégalité triangulaire donne

$$
\boxed{\|\phi\|_\infty\le\sum_{n\in\mathbb Z}|c_n(\phi)|}.
$$

> [!METHODE]
> Pour relier des coefficients à la fonction, la preuve construit un noyau de masse concentrée près de zéro. La positivité donne le contrôle près de zéro par la régularité de $\phi$. La formule géométrique donne le contrôle loin de zéro en fonction de $N$.

> [!PIEGE]
> La convergence normale construit une fonction continue à partir des coefficients. Pour identifier cette fonction à $\phi$, il faut encore un argument de reconstruction. Ici, les mêmes moyennes convergent uniformément vers les deux fonctions.

### Q6

> [!INDICATION]
> Isoler le terme d’indice zéro de la série de Fourier. Justifier l’intégration terme à terme à l’aide du résultat de convergence de Q5.

> [!INDICATION]
> Pour chaque $n\ne0$, chercher une primitive de $e^{inx/\varepsilon}$ et intégrer par parties. Regarder ce que devient le terme de bord et vérifier que les majorations sont sommables.

#### Solution

**(a)** Par Q5, la série de Fourier de $\psi$ converge normalement et représente $\psi$. On peut donc intégrer terme à terme après composition par $x\mapsto x/\varepsilon$ et multiplication par $f$. En isolant le mode constant,

$$
J_\varepsilon-c_0(\psi)\int_a^b f(x)\,\mathrm{d}x
=\sum_{n\in\mathbb Z^*}c_n(\psi)\int_a^b e^{inx/\varepsilon}f(x)\,\mathrm{d}x.
$$

Pour chaque $n\ne0$, l’intégration par parties, avec $f(a)=f(b)=0$, donne

$$
\int_a^b e^{inx/\varepsilon}f(x)\,\mathrm{d}x
=-\frac{\varepsilon}{in}\int_a^b e^{inx/\varepsilon}f'(x)\,\mathrm{d}x.
$$

Le module du membre de gauche est ainsi au plus $\varepsilon(b-a)\|f'\|_\infty/|n|$. On en déduit

$$
\boxed{\left|J_\varepsilon-c_0(\psi)\int_a^b f(x)\,\mathrm{d}x\right|\le
\varepsilon(b-a)\|f'\|_\infty\sum_{n\in\mathbb Z^*}\frac{|c_n(\psi)|}{|n|}}.
$$

**(b)** La série qui figure dans la borne converge par Q5(b), car $|n|\ge1$. La borne tend vers zéro, donc

$$
\boxed{\lim_{\varepsilon\to0^+}J_\varepsilon=c_0(\psi)\int_a^b f(x)\,\mathrm{d}x}.
$$

> [!METHODE]
> Le mode constant sort directement de l’intégrale. Pour les autres modes, la primitive introduit un facteur $\varepsilon/|n|$, et le support compact de $f$ annule le terme de bord.

### Q7

> [!INDICATION]
> Traiter séparément les intervalles complets et la portion finale. La longueur de cette portion se lit dans l’encadrement de la partie entière.

> [!INDICATION]
> Sur une cellule complète, geler $f$ à la borne de gauche et contrôler l’écart par les accroissements finis. Après le changement de variable $y=x/\varepsilon$, la borne de gauche peut être arbitraire. Comparer la longueur de l’intervalle obtenu à la période de $\psi$.

> [!INDICATION]
> Dans la somme obtenue en Q7(d), chercher le facteur qu’il faut extraire pour faire apparaître une somme de Riemann. Vérifier que le dernier morceau ne modifie pas la limite.

#### Solution

On pose $h=2\pi\varepsilon$. On note $K_\varepsilon=\{k\in\mathbb N : k<N_\varepsilon\}$ l’ensemble des indices des intervalles complets.

**(a)** Par la définition de la partie entière, le reste $b-x^\varepsilon_{N_\varepsilon}$ est positif ou nul et vérifie

$$
b-x^\varepsilon_{N_\varepsilon}<h.
$$

Ainsi **$x^\varepsilon_{N_\varepsilon}\to b$ lorsque $\varepsilon\to0^+$**.

**(b)** La fonction $\psi$ est bornée par continuité et périodicité. On a

$$
\left|\int_{x^\varepsilon_{N_\varepsilon}}^b\psi(x/\varepsilon)f(x)\,\mathrm{d}x\right|
\le h\|\psi\|_\infty\|f\|_\infty.
$$

**L’intégrale du dernier tronçon tend vers zéro.**

**(c)** Pour $x\in[x^\varepsilon_k,x^\varepsilon_{k+1}]$, l’inégalité des accroissements finis donne $|f(x)-f(x^\varepsilon_k)|\le\|f'\|_\infty|x-x^\varepsilon_k|$. Ainsi

$$
\boxed{|f(x)-f(x^\varepsilon_k)|\le2\pi\varepsilon\|f'\|_\infty}.
$$

**(d)** L’intégrale d’une fonction continue $2\pi$-périodique sur tout intervalle de longueur $2\pi$ est la même. En effet, pour $y_0\in\mathbb R$, la dérivée de $y_0\mapsto\int_{y_0}^{y_0+2\pi}\psi(y)\,\mathrm{d}y$ vaut $\psi(y_0+2\pi)-\psi(y_0)$ et s’annule.

Cette invariance s’applique même lorsque $a/\varepsilon$ n’est pas un multiple de $2\pi$.

En posant $y=x/\varepsilon$, on obtient donc, pour chaque intervalle complet,

$$
\int_{x^\varepsilon_k}^{x^\varepsilon_{k+1}}\psi(x/\varepsilon)\,\mathrm{d}x
=\varepsilon\int_0^{2\pi}\psi(y)\,\mathrm{d}y.
$$

On multiplie par $f(x^\varepsilon_k)$ et on somme.

$$
\boxed{\sum_{k\in K_\varepsilon}\int_{x^\varepsilon_k}^{x^\varepsilon_{k+1}}
\psi(x/\varepsilon)f(x^\varepsilon_k)\,\mathrm{d}x
=\left(\int_0^{2\pi}\psi(y)\,\mathrm{d}y\right)\varepsilon
\sum_{k\in K_\varepsilon}f(x^\varepsilon_k)}.
$$

**(e)** Pour chaque intervalle complet, Q7(c) et le calcul de Q7(d) appliqué à $|\psi|$ majorent le module de l’intégrale d’erreur par $h\|f'\|_\infty\varepsilon\int_0^{2\pi}|\psi(y)|\,\mathrm{d}y$. En sommant et en utilisant $N_\varepsilon h\le b-a$,

$$
\boxed{\left|\sum_{k\in K_\varepsilon}\int_{x^\varepsilon_k}^{x^\varepsilon_{k+1}}
\psi(x/\varepsilon)\bigl(f(x)-f(x^\varepsilon_k)\bigr)\,\mathrm{d}x\right|
\le\varepsilon(b-a)\|f'\|_\infty\int_0^{2\pi}|\psi(y)|\,\mathrm{d}y}.
$$

**(f)** La somme $S_\varepsilon=h\sum_{k\in K_\varepsilon}f(x^\varepsilon_k)$ converge vers $\int_a^b f(x)\,\mathrm{d}x$. En effet, la comparaison cellule par cellule de Q7(c) et la majoration du dernier tronçon donnent

$$
\left|S_\varepsilon-\int_a^b f(x)\,\mathrm{d}x\right|
\le h(b-a)\|f'\|_\infty+h\|f\|_\infty.
$$

Par Q7(b) et Q7(e), l’écart entre $J_\varepsilon$ et l’expression de Q7(d), soit $c_0(\psi)S_\varepsilon$, tend vers zéro. Finalement,

$$
\boxed{\lim_{\varepsilon\to0^+}J_\varepsilon
=\left(\frac1{2\pi}\int_0^{2\pi}\psi(y)\,\mathrm{d}y\right)\left(\int_a^b f(x)\,\mathrm{d}x\right)}.
$$

> [!METHODE]
> Pour lire le calcul, suivre les deux approximations successives. La première remplace chaque valeur de $f$ par la valeur à gauche de la cellule et conserve l’intégrale exacte de $\psi(x/\varepsilon)$. La seconde reconnaît, dans la somme des valeurs de $f$, son intégrale de Riemann. Les deux erreurs se contrôlent avec le même pas $h$.

### Q8

> [!INDICATION]
> Revenir au théorème de Cauchy pour une équation linéaire à second membre continu. Pour la variation des constantes, partir des deux solutions élémentaires de l’équation homogène.

> [!INDICATION]
> Une fois la solution écrite sous forme intégrale, considérer $t$ comme fixé. Repérer l’amplitude et la fonction périodique pour appliquer Q7(f). Tenir compte de l’orientation si $t<0$.

#### Solution

**(a)** L’équation est linéaire du second ordre à coefficients constants, avec second membre $t\mapsto g(t/\varepsilon)$ continu sur $\mathbb R$. Le théorème de Cauchy linéaire assure **l’existence et l’unicité d’une solution sur $\mathbb R$** pour les données initiales prescrites.

**(b)** On cherche $u_\varepsilon(t)=A(t)\cos t+B(t)\sin t$ sous la condition $A'(t)\cos t+B'(t)\sin t=0$. L’équation impose $-A'(t)\sin t+B'(t)\cos t=g(t/\varepsilon)$. La résolution de ce système donne

$$
A'(t)=-g(t/\varepsilon)\sin t.
$$

$$
B'(t)=g(t/\varepsilon)\cos t.
$$

Les conditions initiales donnent $A(0)=\alpha$ et $B(0)=0$. On intègre ces dérivées entre $0$ et $t$ puis on utilise la formule de $\sin(t-s)$.

$$
\boxed{u_\varepsilon(t)=\alpha\cos t+\int_0^t \sin(t-s)g(s/\varepsilon)\,\mathrm{d}s}.
$$

**(c)** Posons $\overline g=(2\pi)^{-1}\int_0^{2\pi}g(y)\,\mathrm{d}y$. Pour $t>0$, Q7(f) s’applique à la fonction $s\mapsto\sin(t-s)$ sur $[0,t]$. Pour $t<0$, on l’applique sur $[t,0]$ puis on inverse le signe de l’intégrale.

Pour $t=0$, l’intégrale est nulle. Dans tous les cas, le terme intégral tend vers $\overline g\int_0^t\sin(t-s)\,\mathrm{d}s$. Cette intégrale orientée, sans le facteur $\overline g$, vaut $1-\cos t$. Donc, pour tout $t\in\mathbb R$,

$$
\boxed{\lim_{\varepsilon\to0^+}u_\varepsilon(t)=\alpha\cos t+\overline g(1-\cos t)}.
$$

> [!PIEGE]
> La régularité nécessaire à Q7 porte sur $s\mapsto\sin(t-s)$. La fonction rapide $g$ doit seulement être continue et périodique pour cette étape. À temps négatif, le changement d’orientation concerne toute la contribution du second membre.

## Partie III — Intégrales oscillantes

La phase contrôle la vitesse de rotation de l’exponentielle complexe. Le module de l’intégrande fournit une estimation par la longueur sur un petit intervalle. Sur les intervalles où la phase varie suffisamment vite, l’intégration par parties fournit une estimation en fonction de cette vitesse.

**Rappels de cours.** Si une fonction réelle $\mathcal C^1$ est monotone, l’intégrale du module de sa dérivée vaut le module de sa variation totale. Le théorème des accroissements finis appliqué à $\varphi'$ relie les écarts de valeurs de $\varphi'$ à une borne inférieure de $|\varphi''|$.

### Q9

> [!INDICATION]
> Écrire $Lg=g$ comme une équation linéaire du premier ordre. Chercher le facteur exponentiel qui transforme son membre de gauche en une dérivée.

> [!INDICATION]
> Dans l’identité intégrale, transférer la dérivée de $g$ sur l’autre facteur. Pour itérer, vérifier ce que cette opération change au support de $h$ et repérer les facteurs qui contiennent $\lambda$.

#### Solution

**(a)(i)** L’équation $Lg=g$ équivaut à $g'=i\lambda\varphi'g$, donc à $(e^{-i\lambda\varphi}g)'=0$. Les solutions sont exactement les fonctions suivantes, où $C$ est une constante complexe.

$$
\boxed{g(x)=C e^{i\lambda\varphi(x)}}
$$

**(a)(ii)** L’intégration par parties s’applique à $g'$ et $h/(i\lambda\varphi')$. Le terme aux bornes s’annule puisque $h(a)=h(b)=0$. Par la définition de $M$,

$$
\boxed{\int_a^b h(x)Lg(x)\,\mathrm{d}x=\frac1\lambda\int_a^b g(x)Mh(x)\,\mathrm{d}x}.
$$

**(b)** L’opérateur $M$ conserve la classe $\mathcal C^\infty$ et la nullité hors du compact où $f$ peut être non nulle. La fonction $g=e^{i\lambda\varphi}$ vérifie $Lg=g$. On applique donc Q9(a)(ii) successivement avec $h=f,Mf,\ldots,M^{N-1}f$. Il vient

$$
I(\lambda)=\lambda^{-N}\int_a^b e^{i\lambda\varphi(x)}M^N f(x)\,\mathrm{d}x.
$$

Puisque $\varphi$ est réelle, l’exponentielle est de module $1$. On obtient

$$
\boxed{|I(\lambda)|\le\lambda^{-N}\int_a^b |M^N f(x)|\,\mathrm{d}x}.
$$

Comme $M$ est indépendant de $\lambda$, l’intégrale fournit la constante $\gamma_N$ cherchée.

> [!METHODE]
> Les dérivations successives peuvent faire intervenir des puissances du réciproque de $\varphi'$ et des dérivées de la phase. Pour une phase fixée, ces fonctions sont régulières sur le segment. La même propriété de support fait disparaître le bord à chaque étape.

### Q10

> [!INDICATION]
> Écrire l’exponentielle comme un multiple de sa dérivée. Après intégration par parties, utiliser la monotonie de $1/\varphi'$ pour contrôler l’intégrale du module de sa dérivée par les extrémités.

> [!INDICATION]
> Pour la deuxième sous-question, changer simultanément la phase et le paramètre en gardant leur produit constant.

#### Solution

**(a)** Posons $q=1/\varphi'$. La fonction $q$ est monotone, de signe fixe et de module inférieur ou égal à $1$. Une intégration par parties donne

$$
\int_a^b e^{i\lambda\varphi(x)}\,\mathrm{d}x=
\frac{[q(x)e^{i\lambda\varphi(x)}]_a^b}{i\lambda}
-\frac1{i\lambda}\int_a^b q'(x)e^{i\lambda\varphi(x)}\,\mathrm{d}x.
$$

Par monotonie, $\int_a^b|q'(x)|\,\mathrm{d}x=|q(b)-q(a)|$. Comme les deux valeurs aux bornes ont le même signe, la somme $|q(a)|+|q(b)|+|q(b)-q(a)|$ vaut $2\max(|q(a)|,|q(b)|)$ et est au plus $2$. On peut donc prendre $c_1=2$.

$$
\boxed{\left|\int_a^b e^{i\lambda\varphi(x)}\,\mathrm{d}x\right|\le\frac{c_1}{\lambda}}.
$$

**(b)** La phase $\varphi/\delta$ vérifie les hypothèses de Q10(a). On lui applique la borne avec le paramètre $\lambda\delta$.

$$
\boxed{\left|\int_a^b e^{i\lambda\varphi(x)}\,\mathrm{d}x\right|\le\frac{c_1}{\lambda\delta}}.
$$

> [!PIEGE]
> L’absence de zéro de $\varphi'$ suffit à écrire l’intégration par parties. La monotonie sert à obtenir une constante uniforme en contrôlant la variation de $1/\varphi'$. Comme ses valeurs ont le même signe, une éventuelle phase décroissante donne la même borne.

### Q11

> [!INDICATION]
> Étudier l’image de $[a,b]$ par $\varphi'$ et y chercher le point le plus proche de zéro. Appliquer ensuite le théorème des accroissements finis entre $c$ et $x$. Examiner aussi le cas où la phase n’a aucun point critique sur le segment.

> [!INDICATION]
> Découper le segment selon la distance à $c$. Au centre, estimer avec le module de l’exponentielle. À l’extérieur, utiliser Q10(b), puis choisir le seuil de découpage pour équilibrer les contributions.

> [!INDICATION]
> Pour introduire $f$, chercher une primitive de l’exponentielle qui s’annule en $a$. Utiliser la portée uniforme de Q11(d) avant d’intégrer par parties.

#### Solution

**(a)** La fonction $\varphi''$ est continue et ne s’annule pas, donc garde un signe strict sur $[a,b]$. Le théorème des accroissements finis donne la stricte monotonie de $\varphi'$. Dans l’intervalle $\varphi'([a,b])$, le point le plus proche de zéro est unique. C’est zéro s’il appartient à l’intervalle, et l’extrémité la plus proche de zéro sinon. **Son unique antécédent $c$ est le minimiseur de $|\varphi'|$.**

**(b)** Si $\varphi'(c)=0$, la relation suivante est immédiate. Sinon, $\varphi'(x)$ a le signe de $\varphi'(c)$ et son module est supérieur ou égal à celui de $\varphi'(c)$, ce qui donne encore

$$
|\varphi'(x)|=|\varphi'(c)|+|\varphi'(x)-\varphi'(c)|.
$$

Par le théorème des accroissements finis et l’hypothèse $|\varphi''|\ge1$, on a $|\varphi'(x)-\varphi'(c)|\ge|x-c|$, d’où

$$
\boxed{|\varphi'(x)|\ge |x-c|}.
$$

**(c)** Sur $[a,b]\cap[c-\delta,c+\delta]$, la longueur est au plus $2\delta$ et l’intégrande est de module $1$. Le reste se compose d’au plus deux intervalles. Sur chacun, $\varphi'$ est monotone et $|\varphi'|\ge\delta$ par Q11(b). Q10(b) et l’inégalité triangulaire donnent

$$
\boxed{\left|\int_a^b e^{i\lambda\varphi(x)}\,\mathrm{d}x\right|
\le\frac{2c_1}{\lambda\delta}+2\delta}.
$$

**(d)** Le premier terme décroît avec $\delta$ et l’autre croît. Pour que les deux contributions soient égales, on résout

$$
\frac{c_1}{\lambda\delta}=\delta.
$$

On choisit donc $\delta=\sqrt{c_1/\lambda}$. Les deux termes valent alors chacun $2\sqrt{c_1}\lambda^{-1/2}$, ce qui permet de prendre $c_2=4\sqrt{c_1}$.

$$
\boxed{\left|\int_a^b e^{i\lambda\varphi(x)}\,\mathrm{d}x\right|
\le c_2\lambda^{-1/2}}.
$$

**(e)** Posons $H(x)=\int_a^x e^{i\lambda\varphi(s)}\,\mathrm{d}s$. Q11(d) vaut sur tout sous-segment $[a,x]$ avec la même constante $c_2$. Cette estimation inclut le cas de la borne de gauche, où la primitive s’annule. Ainsi

$$
|H(x)|\le c_2\lambda^{-1/2}.
$$

Par intégration par parties,

$$
I(\lambda)=H(b)f(b)-\int_a^b H(x)f'(x)\,\mathrm{d}x.
$$

On obtient en prenant les modules

$$
\boxed{|I(\lambda)|\le c_2\lambda^{-1/2}\left(|f(b)|+\int_a^b |f'(x)|\,\mathrm{d}x\right)}.
$$

> [!METHODE]
> Le voisinage central coûte sa longueur. Sur le complément, la minoration de la dérivée apporte l’inverse de $\lambda\delta$. Équilibrer les deux majorants donne l’exposant $1/2$. Pour l’amplitude, l’intégration par parties reporte une dérivée sur $f$ et ne requiert qu’une estimation uniforme de la primitive.

> [!PIEGE]
> Le minimiseur $c$ peut être une extrémité et vérifier $\varphi'(c)\ne0$. Construire le voisinage par intersection avec $[a,b]$ permet de garder la même longueur maximale et d’appliquer la même preuve.

## Bilan

- **Intégrales à phase réelle.** Localiser le minimum et identifier l’ordre du premier terme non nul de l’écart de phase. Revoir les changements de variable au bord, Taylor-Young et la convergence dominée. Q1 et Q3 montrent comment déterminer à la fois la puissance de $t$ et son coefficient. Q4 reprend cette démarche sur une phase dont le minimum est intérieur, en utilisant le résultat admis par le sujet.
- **Moyenne périodique.** Dans la voie Fourier, distinguer la sommabilité des coefficients, la reconstruction de la fonction et l’intégration des modes. Dans la voie des périodes complètes, estimer la fin du segment, geler l’amplitude et reconnaître la somme de Riemann. Q7 et Q8 se réutilisent pour un forçage périodique rapide à moyenne connue.
- **Intégrales oscillantes.** Repérer où l’on peut diviser par $\varphi'$ et contrôler les termes de bord. Q9 illustre l’itération avec une amplitude à support compact. Q10 et Q11 montrent comment obtenir une constante uniforme en contrôlant une variation totale, puis en équilibrant deux estimations. La dernière intégration par parties montre comment transférer la borne à une amplitude $\mathcal C^1$.
