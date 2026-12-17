# X-ENS PSI — Maths PSI 1997 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette composition de quatre heures porte sur l’équation autonome $u'=f(u)$, avec donnée initiale $u(0)=u_0$. Le champ $f$ est localement lipschitzien. L’épreuve conduit d’un calcul de limite à la démonstration de propriétés valables pour des systèmes non linéaires.

- **Partie I, Q1 à Q10.** Deux schémas d’Euler approchent la solution d’un système linéaire. Le cas scalaire complexe mobilise les développements limités et l’écriture polaire. Le cas matriciel utilise les séries, la sous-multiplicativité et la dérivation de produits.
- **Partie II, Q11 à Q20.** L’équation intégrale et une estimation de Grönwall contrôlent les solutions exactes et approchées. Une borne commune sur les polygones d’Euler permet de construire une solution locale, puis de caractériser sa durée maximale.
- **Partie III, Q21 à Q29.** La distance à un fermé mesure l’erreur de tangence des pas d’Euler. Dans le cas convexe, la projection relie cette tangence au cône normal. Le critère obtenu donne la préservation de la positivité et de l’ordre.

Les trois parties peuvent s’aborder séparément. Q1, Q5, Q11 et Q21 mobilisent des techniques directes. Réserver du temps pour Q16–Q18 et Q25–Q27, où le choix d’une borne uniforme ou le passage à une sous-suite doit être justifié. Dans le guidé, les repères imprimés figurent au début de chaque solution.

## Partie I — Approximations dans le cas linéaire

La première partie construit la solution du système linéaire par une série de matrices, puis compare cette solution à deux suites définies par des puissances. Le paramètre $s$ de Q9 et Q10 relie une approximation triviale en $s=0$ à l’approximation cherchée en $s=1$.

**Rappels de cours.** Au voisinage de $0$, les fonctions $\ln(1+x)$ et $\arctan x$ ont pour terme linéaire $x$. Dans un espace normé de dimension finie, une série dont la série des normes converge a une somme. Pour dériver une série de fonctions, on contrôle la convergence uniforme de la série des dérivées sur les segments, puis on utilise sa convergence en un point de chaque segment. Dans les produits matriciels, une puissance se dérive comme une puissance scalaire lorsque la matrice commute avec sa dérivée.

### Q1

> [!INDICATION]
> Avant de développer, vérifier que les deux bases sont positives à partir d’un certain rang. Quel changement transforme la puissance en produit ?

> [!INDICATION]
> Dans le développement du logarithme, suivre l’ordre du reste après multiplication par $n$.

#### Solution

**I-1.a** — Soit $t\ge 0$. On considère $r_n=(1+ta_n/n)^n$ et $s_n=(1-ta_n/n)^{-n}$. La suite $(a_n)$ est bornée, donc les deux bases sont strictement positives pour $n$ assez grand dans le cas réel.

Le développement de $\ln(1+x)$ en $0$ donne

$$\ln r_n=ta_n+O(n^{-1}).$$

$$\ln s_n=ta_n+O(n^{-1}).$$

Par continuité de l’exponentielle, **les deux suites tendent vers $e^{ta}$**. La suite $(s_n)$ est définie à partir d’un certain rang, ce qui suffit pour sa limite.

> [!METHODE]
> Face à une base proche de $1$ et à un exposant qui grandit, mettre le logarithme à l’échelle de l’exposant. Ici, la convergence de $(a_n)$ assure à la fois l’existence du logarithme à partir d’un certain rang et un reste tendant vers zéro. Le même raisonnement s’applique avec l’exposant négatif.

### Q2

> [!INDICATION]
> Former le carré du module des deux bases avant d’élever à la puissance.

> [!INDICATION]
> Mettre chaque carré sous la forme $1\pm tb_n/n$ avec $b_n$ réel et revenir à la question précédente.

#### Solution

**I-1.b** — En multipliant chaque base par sa conjuguée, on obtient

$$r_n\overline{r_n}=\left(1+\frac{t}{n}\left(2\operatorname{Re}a_n+\frac{t}{n}|a_n|^2\right)\right)^n.$$

$$s_n\overline{s_n}=\left(1-\frac{t}{n}\left(2\operatorname{Re}a_n-\frac{t}{n}|a_n|^2\right)\right)^{-n}.$$

Les deux suites réelles entre parenthèses intérieures tendent vers $2\operatorname{Re}a$. **Les deux produits tendent vers $e^{2t\operatorname{Re}a}$** d’après Q1.

> [!METHODE]
> La conjugaison ramène une limite complexe à une limite réelle sur laquelle on dispose déjà d’un résultat. Vérifier que le terme en $|a_n|^2$, après avoir factorisé $t/n$, tend vers zéro. Pour la base du schéma implicite, conserver le signe extérieur qui permet de réutiliser la formule à exposant $-n$.

### Q3

> [!INDICATION]
> À partir d’un certain rang, situer les deux bases dans un même demi-plan où l’argument peut être choisi continûment.

> [!INDICATION]
> Exprimer l’argument à l’aide du quotient de la partie imaginaire par la partie réelle, puis utiliser le développement de l’arctangente en zéro.

#### Solution

**I-1.c** — Pour $n$ assez grand, les parties réelles des deux bases sont strictement positives. On peut donc choisir leurs arguments dans $]-\pi/2,\pi/2[$ sous la forme

$$\rho_n=\arctan\!\left(\frac{t\operatorname{Im}a_n}{n+t\operatorname{Re}a_n}\right).$$

$$\theta_n=\arctan\!\left(\frac{-t\operatorname{Im}a_n}{n-t\operatorname{Re}a_n}\right).$$

Aux autres rangs, on prend un argument quelconque si la base est non nulle, et un réel quelconque si elle est nulle. Ainsi, à tout rang,

$$1+\frac{ta_n}{n}=\left|1+\frac{ta_n}{n}\right|e^{i\rho_n}.$$

$$1-\frac{ta_n}{n}=\left|1-\frac{ta_n}{n}\right|e^{i\theta_n}.$$

Comme $\arctan x=x+o(x)$ en $0$, on obtient

$$\boxed{\lim_{n\to\infty}n\rho_n=t\operatorname{Im}a.}$$

$$\boxed{\lim_{n\to\infty}n\theta_n=-t\operatorname{Im}a.}$$

> [!PIEGE]
> Un argument est défini modulo $2\pi$. Le choix d’un argument petit est essentiel pour faire converger les réels $n\rho_n$ et $n\theta_n$. Si la partie imaginaire est nulle à certains rangs, le développement de l’arctangente reste valable en écrivant $\arctan x=x+o(x)$.

### Q4

> [!INDICATION]
> Reconstituer chaque nombre complexe à partir de son module et de son facteur de phase. Suivre le signe de l’exposant pour $s_n$.

#### Solution

**I-1.d** — D’après Q2, les modules de $r_n$ et $s_n$ tendent vers $e^{t\operatorname{Re}a}$. Leurs facteurs de phase sont respectivement $e^{in\rho_n}$ et $e^{-in\theta_n}$.

D’après Q3, tous deux tendent vers $e^{it\operatorname{Im}a}$. **Ainsi $r_n$ et $s_n$ tendent encore vers $e^{ta}$.**

> [!PIEGE]
> Le calcul du carré du module fournit la taille de la limite. La direction dans le plan complexe vient de la phase. Pour $s_n$, l’inversion conjugue le facteur de phase d’un nombre de module $1$, ce qui explique le signe dans $e^{-in\theta_n}$.

### Q5

> [!INDICATION]
> Majorer la différence de deux sommes partielles par une queue de la série exponentielle scalaire.

#### Solution

**I-2.a** — Notons $E_m$ la somme partielle d’indice $m$. Pour $m>n$, la sous-multiplicativité donne

$$\|E_m-E_n\|\le\sum_{j>n}\frac{\|B\|^j}{j!}.$$

La série scalaire exponentielle converge. Les sommes partielles matricielles forment donc une suite de Cauchy dans l’espace complet $M_N(\mathbb K)$. **Sa limite est $e^B=\sum_{j\ge 0}B^j/j!$.**

> [!METHODE]
> Dans un espace de matrices de dimension finie, toute suite de Cauchy converge pour la norme choisie. La sous-multiplicativité permet de majorer le terme d’indice $j$ par $\|B\|^j/j!$. On retrouve ainsi, côté scalaire, une série dont la convergence est connue.

### Q6

> [!INDICATION]
> Passer à la limite dans la majoration des sommes partielles. Pour le second produit, majorer séparément chacun des deux facteurs.

#### Solution

**I-2.b** — L’inégalité triangulaire appliquée aux sommes partielles, puis le passage à la limite, donnent

$$\boxed{\|e^B\|\le e^{\|B\|}.}$$

En utilisant ce résultat pour $-B$, on trouve $\|e^{-B}(I_N+B)\|\le e^{\|B\|}(1+\|B\|)$. L’inégalité $1+x\le e^x$ donne

$$\boxed{\|e^{-B}(I_N+B)\|\le e^{2\|B\|}.}$$

> [!METHODE]
> La normalisation $\|I_N\|=1$ permet d’écrire $\|I_N+B\|\le 1+\|B\|$. L’inégalité $1+x\le e^x$ convertit cette borne en une exponentielle, ce qui permet de regrouper les estimations de produits.

### Q7

> [!INDICATION]
> Travailler sur un segment borné en $t$ et chercher un majorant uniforme de la série des dérivées.

> [!INDICATION]
> Après dérivation, décaler l’indice de sommation pour faire apparaître l’exponentielle de départ.

#### Solution

**I-2.c** — Sur tout segment $[-L,L]$ avec $L>0$, la série définissant $e^{tB}$ converge normalement, par le majorant scalaire $\sum_{j\ge 0}(L\|B\|)^j/j!$. La série des dérivées converge normalement par le majorant $\|B\|\sum_{j\ge 0}(L\|B\|)^j/j!$. La dérivation terme à terme donne une application de classe $\mathcal C^1$ et

$$\boxed{\frac{\mathrm d}{\mathrm dt}e^{tB}=Be^{tB}.}$$

Pour $f(x)=Ax$, **la fonction $u(t)=e^{tA}u_0$ est une solution sur $[0,+\infty[$** puisqu’elle vérifie $u'=Au$ et prend la valeur $u_0$ en $0$.

> [!PIEGE]
> La convergence de la série en chaque $t$ autorise sa définition, tandis que le passage à la dérivée repose sur la convergence uniforme de la série dérivée sur chaque segment. La convergence normale est un moyen commode de l’établir à l’aide des mêmes majorants scalaires.

### Q8

> [!INDICATION]
> Dériver les deux produits en utilisant la question précédente pour $t$ et pour $-t$.

> [!INDICATION]
> Identifier les facteurs qui commutent et évaluer le second produit en une valeur simple de $t$.

#### Solution

**I-2.d** — Les séries d’exponentielles en $B$ commutent avec $B$, par passage à la limite à partir de leurs sommes partielles. La dérivation des produits donne

$$\frac{\mathrm d}{\mathrm dt}\bigl[e^{-tB}(I_N+tB)\bigr]=-t e^{-tB}B^2.$$

$$\frac{\mathrm d}{\mathrm dt}\bigl[e^{-tB}e^{tB}\bigr]=0.$$

Le deuxième produit vaut $I_N$ en $0$. En l’évaluant en $1$, on obtient

$$\boxed{e^{-B}e^B=I_N.}$$

> [!METHODE]
> La commutation vient ici du fait que chaque exponentielle se construit avec des puissances de la même matrice $B$. Cette justification autorise le changement d’ordre des facteurs dans la dérivée. Le calcul du produit constant donne l’inverse sans recourir à la formule générale d’exponentielle d’une somme.

### Q9

> [!INDICATION]
> Regrouper les termes de la dérivée en factorisant la puissance d’exposant $n-1$.

> [!INDICATION]
> Comparer ensuite les valeurs de $G$ en $0$ et en $1$ par une intégrale, puis revenir à $R_n$.

#### Solution

**I-3.a** — Fixons $T>0$ fini et posons $D_s=I_N+sTA/n$ et $a=T\|A\|$. Les facteurs de $G(s)=e^{-sTA}D_s^n$ commutent avec $A$. En dérivant, les deux termes se regroupent en $e^{-sTA}TA D_s^{n-1}(I_N-D_s)$, d’où

$$G'(s)=-\frac{sT^2}{n}e^{-sTA}A^2D_s^{n-1}.$$

Sur $[0,1]$, on a $\|D_s\|\le e^{sa/n}$ et $\|e^{-sTA}\|\le e^{sa}$. Il vient

$$\|G'(s)\|\le \frac{s a^2 e^{2a}}{n}.$$

Comme $G(0)=I_N$ et $e^{TA}G(1)=R_n$, l’intégration sur $[0,1]$ donne, avec $M=a^2e^{3a}/2$,

$$\boxed{\|R_n-e^{TA}\|\le \frac{M}{n}.}$$

**Ainsi $R_n\longrightarrow e^{TA}$.**

> [!METHODE]
> Le facteur $e^{-sTA}$ neutralise le terme principal du schéma. Après dérivation de $D_s^n$, la différence $I_N-D_s$ fait apparaître le facteur $1/n$.
>
> Les puissances de $D_s$ restent bornées en utilisant $\|D_s\|\le e^{sa/n}$, même lorsque leur exposant croît avec $n$.

### Q10

> [!INDICATION]
> Construire l’inverse par une somme géométrique et dériver l’identité qui le définit.

> [!INDICATION]
> Pour $H$, écrire d’abord la puissance comme une puissance positive de l’inverse. Dans la dérivée, faire apparaître la différence entre l’inverse et $I_N$.

#### Solution

**I-3.b** — Si $A=0$, l’inverse est constamment $I_N$ et $S_n=I_N$. Supposons $A\ne 0$.

Pour $0\le t\|A\|\le 1/2$, la série géométrique $\sum_{j\ge 0}(tA)^j$ converge en norme. Le produit de sa somme avec $I_N-tA$ vaut $I_N$, par passage à la limite dans l’identité de la somme finie.

Ainsi, en notant $P(t)=(I_N-tA)^{-1}$, on a $\|P(t)\|\le (1-t\|A\|)^{-1}$. Comme $-\ln(1-x)=\int_0^x(1-y)^{-1}\,\mathrm dy\le 2x$ sur $[0,1/2]$,

$$\boxed{\|P(t)\|\le e^{2t\|A\|}.}$$

L’inverse est dérivable sur l’ouvert où le déterminant est non nul, par la formule de la comatrice. En dérivant $(I_N-tA)P(t)=I_N$ et en utilisant la commutation de $P(t)$ avec $A$, on obtient

$$\boxed{P'(t)=A(I_N-tA)^{-2}.}$$

Pour $n\ge 2a$ avec $a=T\|A\|$, la fonction $H(s)=e^{-sTA}P(sT/n)^n$ est définie sur $[0,1]$. La règle du produit et la dérivée de $P$ donnent d’abord

$$H'(s)=e^{-sTA}TA P(sT/n)^n\bigl(P(sT/n)-I_N\bigr).$$

On utilise ensuite $P(sT/n)-I_N=(sT/n)AP(sT/n)$ pour obtenir

$$H'(s)=\frac{sT^2}{n}e^{-sTA}A^2P(sT/n)^{n+1}.$$

La norme du dernier facteur est au plus $e^{2sa(n+1)/n}$, d’où $\|H'(s)\|\le s a^2 e^{5a}/n$. On a $H(0)=I_N$ et $e^{TA}H(1)=S_n$. En intégrant comme en Q9,

$$\|S_n-e^{TA}\|\le \frac{a^2e^{6a}}{2n}.$$

**Ainsi $S_n\longrightarrow e^{TA}$.**

> [!PIEGE]
> L’inverse peut manquer pour certains petits indices. Fixer d’abord $n$ assez grand pour que $sT\|A\|/n$ reste au plus $1/2$ sur tout $[0,1]$. La borne exponentielle de l’inverse a un exposant d’ordre $1/n$, ce qui maintient le contrôle après élévation à une puissance d’ordre $n$.

## Partie II — Existence, unicité et prolongement

La deuxième partie contrôle des trajectoires dans une boule où le champ possède une constante de Lipschitz commune. La taille de cette boule et le temps d’existence local interviennent ensuite dans l’argument de prolongement.

**Rappels de cours.** L’intégrale d’une fonction vectorielle continue se construit coordonnée par coordonnée. Sa norme se majore par l’intégrale de la norme. Sur un segment, une limite uniforme de fonctions continues est continue, et l’intégrale est continue pour la norme uniforme. Une boule fermée et bornée est compacte en dimension finie. Pour une équation autonome, translater le temps d’une solution conserve la même équation.

### Q11

> [!INDICATION]
> Pour passer de l’équation différentielle à l’identité intégrale, intégrer entre l’instant initial et $t$. Pour la réciproque, préciser la régularité de l’intégrande.

#### Solution

**II-1** — Si $u$ est solution de (1), on intègre $u'=f(u)$ entre $0$ et $t$.

Réciproquement, si $u$ est continue, $f\circ u$ l’est également. Le théorème fondamental de l’analyse montre alors que la relation intégrale ci-dessous rend $u$ de classe $\mathcal C^1$ et donne $u'=f(u)$.

On a donc l’équivalence demandée avec la continuité de $u$ et la relation, pour tout $t\in[0,T[$,

$$\boxed{u(t)=u(0)+\int_0^t f(u(s))\,\mathrm ds.}$$

> [!METHODE]
> La formulation intégrale a un sens dès que $u$ est continue. C’est celle que vérifient les polygones d’Euler à un défaut près, y compris aux sommets où la pente change. Lorsque ce défaut tend vers zéro, le théorème fondamental de l’analyse redonne une solution différentiable.

### Q12

> [!INDICATION]
> Appeler $g$ le membre de droite de l’inégalité. Dériver le produit de $g$ par le facteur exponentiel qui compense le terme en $g$.

> [!INDICATION]
> Repérer où le signe de $\beta_0$ intervient. Tester l’énoncé littéral sur une fonction constante strictement positive.

#### Solution

**II-2** — **L’énoncé est faux pour $\beta_0<0$.** Sur $[0,3[$, prenons $\alpha(t)=1$, $\alpha_0=4$ et $\beta_0=-1$.

L’hypothèse est satisfaite car $1\le 4-t$. En $t=2$, la conclusion donnerait $1\le 4e^{-2}$, alors que $e^2>4$.

Pour $\beta_0\ge 0$, posons $g(t)=\alpha_0+\beta_0\int_0^t\alpha(s)\,\mathrm ds$. On a $g'=\beta_0\alpha$, donc l’hypothèse $\alpha\le g$ donne

$$g'(t)-\beta_0g(t)\le 0.$$

La fonction $t\mapsto e^{-\beta_0t}g(t)$ est décroissante et vaut $\alpha_0$ en $0$. En utilisant $\alpha\le g$, on trouve

$$\boxed{\alpha(t)\le\alpha_0e^{\beta_0t}.}$$

> [!PIEGE]
> L’inégalité $\alpha\le g$ est utilisée après multiplication par $\beta_0$. Le signe de ce coefficient est donc une hypothèse de la version intégrale de Grönwall employée ici. Dans les questions suivantes, le coefficient vient toujours d’une constante de Lipschitz ou d’une borne de croissance positive.

### Q13

> [!INDICATION]
> Fixer un segment de temps compact, puis enfermer les deux trajectoires dans une même boule.

> [!INDICATION]
> Soustraire les deux équations intégrales et reconnaître l’inégalité obtenue en Q12.

#### Solution

**II-3** — Sur $[0,\tau]$ avec $\tau<T$, soit $R$ le maximum des normes de $u$ et $\widehat u$ sur ce segment, et $k_\tau=k(R)$.

En soustrayant leurs relations intégrales, on obtient pour $t\in[0,\tau]$

$$\|u(t)-\widehat u(t)\|\le\|u(0)-\widehat u(0)\|+k_\tau\int_0^t\|u(s)-\widehat u(s)\|\,\mathrm ds.$$

Comme $k_\tau\ge0$, Q12 donne

$$\boxed{\|u(t)-\widehat u(t)\|\le\|u(0)-\widehat u(0)\|e^{k_\tau t}.}$$

**Deux solutions de même donnée initiale coïncident sur leur intervalle commun**, puisque $\tau$ est arbitraire.

> [!METHODE]
> Un champ localement lipschitzien fournit une constante par boule. La continuité des trajectoires sur $[0,\tau]$ donne exactement la boule requise. Une fois la stabilité prouvée sur ce segment, on peut choisir $\tau$ aussi proche de l’extrémité de l’intervalle d’existence qu’on le souhaite.

### Q14

> [!INDICATION]
> Écrire la relation approchée pour chaque courbe en introduisant son propre résidu.

> [!INDICATION]
> Sur $[0,\tau]$, uniformiser la borne des résidus avant d’appliquer la même estimation qu’en Q13.

#### Solution

**II-4** — Avec le même choix de $R$ et de $k_\tau$, la soustraction des relations intégrales approchées ajoute deux résidus de norme au plus $\varepsilon t$. Pour $0\le t\le\tau$, on a donc

$$\|u(t)-\widehat u(t)\|\le\|u(0)-\widehat u(0)\|+2\varepsilon\tau+k_\tau\int_0^t\|u(s)-\widehat u(s)\|\,\mathrm ds.$$

D’après Q12,

$$\boxed{\|u(t)-\widehat u(t)\|\le\bigl(\|u(0)-\widehat u(0)\|+2\varepsilon\tau\bigr)e^{k_\tau t}.}$$

Plus généralement, pour deux défauts $\varepsilon$ et $\widehat\varepsilon$, le même calcul remplace $2\varepsilon\tau$ par $(\varepsilon+\widehat\varepsilon)\tau$.

> [!METHODE]
> L’estimation traite à la fois l’écart des données initiales et l’écart à l’équation. On peut ainsi comparer deux approximations dont les pas et les défauts diffèrent. L’annulation de l’écart initial dans Q16 laisse uniquement la somme des deux défauts.

### Q15

> [!INDICATION]
> Sur chaque pas, calculer la distance de l’interpolant au sommet de gauche et en déduire une borne sur l’écart des champs.

> [!INDICATION]
> Dans l’intégrale du défaut, séparer les pas entiers et la fraction éventuelle du dernier pas.

#### Solution

**II-5** — Posons $h=T/n$. Sur $[jh,(j+1)h]$ avec $0\le j<n$, l’interpolant s’écrit

$$u_n(s)=x_j+(s-jh)f(x_j).$$

C’est un segment entre $x_j$ et $x_{j+1}$, donc $\|u_n(s)\|\le R_n$ par convexité de la boule. Sur ce pas,

$$\|f(x_j)-f(u_n(s))\|\le k_nM_n(s-jh).$$

Écrivons $t=mh+r$ avec $0\le r<h$, en prenant $m=n$ et $r=0$ à l’extrémité. La somme des intégrales de la pente $f(x_j)$ sur les pas parcourus vaut $u_n(t)-u_0$. En intégrant l’inégalité précédente,

$$\left\|u_n(t)-u_0-\int_0^t f(u_n(s))\,\mathrm ds\right\|\le \frac{k_nM_n}{2}(mh^2+r^2).$$

Puisque $mh^2+r^2\le ht$, **$u_n$ est une solution $\varepsilon_n$-approchée**, avec

$$\boxed{\varepsilon_n=\frac{T}{2n}k_nM_n.}$$

Si $\varepsilon_n=0$, le défaut s’annule et Q11 donne une solution exacte.

> [!PIEGE]
> La pente d’Euler est constante sur chaque pas. L’écart entre la pente et le champ évalué sur le segment est majoré par une fonction linéaire du temps écoulé dans le pas. Intégrer cette fonction donne le facteur $1/2$, y compris sur le dernier pas s’il est incomplet.

### Q16

> [!INDICATION]
> Choisir la boule de rayon indiqué et majorer les déplacements discrets tant que les sommets y restent.

> [!INDICATION]
> Comparer deux polygones avec Q14, en utilisant une seule constante de Lipschitz pour les deux.

#### Solution

**II-6** — Posons $R=1+2\|u_0\|$ et $\mathcal F(R)=\sup_{\|x\|\le R}\|f(x)\|$, qui est finie par continuité et compacité. Si $\mathcal F(R)=0$, les polygones sont constants, le défaut est nul et la solution stationnaire convient pour tout $T$ fini. Pour $\mathcal F(R)>0$, prenons la durée (6),

$$T=\frac{1+\|u_0\|}{\mathcal F(R)}.$$

Par récurrence, $\|x_j\|\le\|u_0\|+jh\mathcal F(R)$ pour $0\le j\le n$. En effet, la borne au rang $j$ est au plus $R$, ce qui permet de majorer le déplacement suivant par $h\mathcal F(R)$.

Ainsi $R_n\le R$ et $M_n\le\mathcal F(R)$. La croissance de $k$ et Q15 donnent

$$\boxed{\varepsilon_n\le\frac{C}{n}.}$$

On peut prendre $C=(1+\|u_0\|)k(R)/2$. Le choix de $k(R)$ est uniforme pour toutes les paires de polygones, dont la donnée initiale est la même. En appliquant Q14 avec les deux défauts et en passant à la borne $T$ par continuité, on obtient

$$\|u_n-u_m\|_{\infty,[0,T]}\le T(\varepsilon_n+\varepsilon_m)e^{k(R)T}.$$

Les polygones convergent uniformément vers une fonction continue $u$ à valeurs dans la boule fermée de rayon $R$. Sur cette boule,

$$\|f\circ u_n-f\circ u\|_{\infty,[0,T]}\le k(R)\|u_n-u\|_{\infty,[0,T]}.$$

On peut donc passer à la limite dans la relation intégrale approchée. Le défaut tend vers zéro et $u(0)=u_0$. **D’après Q11, la limite résout (1)–(2) sur $[0,T[$.**

> [!METHODE]
> La récurrence utilise la longueur maximale d’un déplacement et le temps total disponible. La durée (6) est calibrée pour que la somme de ces longueurs reste au plus égale à la marge entre $\|u_0\|$ et le rayon de la boule. Cette borne commune rend uniforme le contrôle du défaut et permet aussi le passage à la limite sous l’intégrale.

### Q17

> [!INDICATION]
> Pour tout instant situé strictement avant le supremum des durées, chercher une solution qui le dépasse. Comparer les solutions obtenues sur leurs intersections.

#### Solution

**II-7.a** — L’existence locale de Q16 implique $T(u_0)>0$. Pour tout $t<T(u_0)$, il existe une solution définie sur un intervalle $[0,T'[$ tel que $t<T'$. Q13 assure l’accord sur les intersections de tous ces intervalles. Leurs solutions définissent donc une même fonction sur $[0,T(u_0)[$, localement égale à l’une d’elles et vérifiant (1)–(2). **Cette solution est unique sur $[0,T(u_0)[$**, de nouveau par Q13.

> [!METHODE]
> Le supremum des durées peut être fini ou infini. Dans les deux cas, chaque instant strictement inférieur au supremum appartient à un intervalle où une solution a déjà été construite. L’unicité sur les recouvrements transforme cette famille en une seule solution sur la réunion.

### Q18

> [!INDICATION]
> Nier la divergence de la norme et travailler avec une suite de temps qui tend vers l’extrémité maximale.

> [!INDICATION]
> En utilisant (6), chercher une durée de redémarrage qui dépend de la borne commune sur les données, puis choisir un temps de départ assez proche de l’extrémité.

#### Solution

**II-7.b** — Supposons $T_*=T(u_0)<+\infty$.

Si $\|u(t)\|$ ne tend pas vers $+\infty$ lorsque $t\uparrow T_*$, il existe $B\ge 0$ et des temps $t_j\uparrow T_*$ tels que $\|u(t_j)\|\le B$.

La formule (6) appliquée à toute donnée de norme au plus $B$ donne une durée d’existence au moins égale à

$$\delta=\frac{1}{\mathcal F(1+2B)}$$

si le dénominateur est positif. Si ce dernier est nul, les données considérées donnent des solutions stationnaires et toute durée finie peut servir de $\delta$. En effet, pour une donnée $x$ de norme au plus $B$, on a $1+\|x\|\ge1$ et $\mathcal F(1+2\|x\|)\le\mathcal F(1+2B)$.

Pour $j$ assez grand, $t_j+\delta>T_*$. On translate la solution de donnée $u(t_j)$ pour la faire commencer en $t_j$.

Par unicité appliquée à partir de $t_j$, elle coïncide avec $u$ sur le recouvrement. Leur recollement prolonge alors $u$ au-delà de $T_*$, ce qui contredit la définition de $T_*$. On conclut que

$$\boxed{\lim_{t\uparrow T_*}\|u(t)\|=+\infty.}$$

> [!PIEGE]
> Pour démontrer que la norme tend vers l’infini, il faut exclure toute suite de valeurs bornées près de l’extrémité. Un redémarrage sur cette suite suffit. La durée locale est uniforme et l’unicité garantit l’accord avec l’ancienne trajectoire sur le recouvrement après translation du temps.

### Q19

> [!INDICATION]
> Supposer le temps maximal fini et exploiter la monotonie de $L$ jusqu’à cette valeur.

#### Solution

**II-7.c** — Si $T_*$ était fini, la croissance de $L$ donnerait $\|u(t)\|\le L(T_*)$ pour tout $t<T_*$. Cette borne contredit Q18. **On a donc $T(u_0)=+\infty$.**

> [!METHODE]
> Le critère de prolongement demande une borne sur chaque intervalle de temps fini. Une estimation peut donc croître avec le temps et rester suffisante pour montrer l’existence sur $[0,+\infty[$.

### Q20

> [!INDICATION]
> Pour la première hypothèse, majorer la relation intégrale sur un segment de temps.

> [!INDICATION]
> Pour la seconde, chercher une quantité dont la dérivée fait apparaître le produit scalaire avec $f(u)$.

#### Solution

**II-8** — On peut remplacer les constantes $C_1,C_2$ par leurs parties positives et les noter de nouveau $C_1,C_2$. Sous l’hypothèse de croissance de $\|f\|$, la relation intégrale donne sur $[0,\tau]$ avec $\tau<T(u_0)$

$$\|u(t)\|\le\|u_0\|+C_2\tau+C_1\int_0^t\|u(s)\|\,\mathrm ds.$$

Q12 appliquée puis évaluée en $t=\tau$ donne, pour tout $\tau<T(u_0)$,

$$\|u(\tau)\|\le(\|u_0\|+C_2\tau)e^{C_1\tau}.$$

Le membre de droite définit une fonction croissante sur $[0,+\infty[$. **Q19 donne l’existence globale**, avec unicité par Q13.

Sous l’hypothèse radiale $\langle x,f(x)\rangle\le C_1\|x\|^2+C_2$, choisissons $b>0$ tel que $\|x\|\le b\|x\|_2$ par équivalence des normes. Pour $w(t)=\|u(t)\|_2^2$, on a $w'(t)=2\langle u(t),f(u(t))\rangle$. Il vient

$$w'(t)\le 2 C_1 b^2 w(t)+2 C_2.$$

En intégrant sur $[0,t]$, puis en appliquant Q12 sur $[0,\tau]$ avec le terme constant $w(0)+2C_2\tau$, on obtient

$$\|u(\tau)\|\le b\sqrt{\bigl(\|u_0\|_2^2+2C_2\tau\bigr)e^{2C_1 b^2\tau}}.$$

Cette borne est encore croissante en $\tau$, d’où **l’existence et l’unicité globales**. Pour vérifier la généralisation, prenons $a>0$ tel que $a\|x\|_2\le\|x\|$. Sous l’hypothèse de croissance de $\|f\|$, Cauchy–Schwarz donne

$$\langle x,f(x)\rangle\le a^{-2}\bigl(C_1\|x\|^2+C_2\|x\|\bigr).$$

L’inégalité $r\le(1+r^2)/2$ pour $r\ge0$ absorbe le terme linéaire et fournit l’hypothèse radiale avec de nouvelles constantes.

> [!METHODE]
> La norme de l’introduction intervient dans les hypothèses, tandis que le produit scalaire est euclidien. On dérive le carré de la norme euclidienne, puis on utilise les constantes d’équivalence pour revenir à la norme de l’énoncé. Le carré a aussi l’avantage d’être dérivable lorsque la solution passe par zéro.

## Partie III — Ensembles invariants pour (1)–(2)

Dans cette partie, on travaille avec la norme euclidienne pour passer de la distance à un fermé aux produits scalaires avec les vecteurs normaux. L’existence d’un point le plus proche sert pour tout fermé non vide. La convexité donne ensuite l’unicité et la caractérisation de ce point.

**Rappels de cours.** Une suite bornée en dimension finie possède une sous-suite convergente. Sur un segment fermé borné, toute fonction continue atteint son minimum. La dérivée à droite d’une fonction à valeurs réelles en un minimum situé au bord gauche est positive ou nulle. Pour une trajectoire dérivable, le pas tangent $u(t)+hf(u(t))$ approche $u(t+h)$ avec une erreur $o(h)$.

### Q21

> [!INDICATION]
> Comparer deux queues successives de la suite. Utiliser ensuite la définition de la borne supérieure pour obtenir un terme assez proche du supremum dans une queue choisie.

> [!INDICATION]
> Dans $\mathbb R^N$, conserver à chaque extraction les convergences déjà obtenues.

#### Solution

**III-1** — La suite $L_n=\sup_{p\ge n}a_p$ est décroissante et minorée, donc converge vers un réel $L$. En posant $n_0=0$, choisissons par récurrence $n_j\ge n_{j-1}+1$ tel que

$$a_{n_j}>L_{n_{j-1}+1}-\frac1j.$$

Puisque $a_{n_j}\le L_{n_{j-1}+1}$ par définition de la borne supérieure, **$a_{n_j}\longrightarrow L$** par encadrement. Dans $\mathbb R^N$, on extrait successivement une sous-suite convergente pour chacune des $N$ coordonnées, à partir de l’extraction précédente. **La dernière sous-suite converge dans $\mathbb R^N$.**

> [!PIEGE]
> Le supremum peut rester hors de l’ensemble des valeurs de la suite. Pour obtenir des indices strictement croissants, choisir le terme suivant dans la queue qui commence juste après l’indice précédent. Le contrôle par le supremum de cette queue suffit pour obtenir la convergence voulue.

### Q22

> [!INDICATION]
> Comparer le point d’Euler à la solution issue de $u_0$ au même instant.

> [!INDICATION]
> Utiliser la dérivée à droite en $0$ pour contrôler l’erreur de cette comparaison.

#### Solution

**III-2** — Pour $u_0\in F$, l’invariance donne $U(t,u_0)\in F$. Comme $\frac{\mathrm d}{\mathrm dt}U(0,u_0)=f(u_0)$ à droite, on a

$$d(u_0+t f(u_0),F)\le\|u_0+t f(u_0)-U(t,u_0)\|_2.$$

La distance est positive ou nulle et le majorant est $o(t)$ quand $t\downarrow0$. On obtient la condition (7) en tout $u_0\in F$,

$$\boxed{\lim_{t\downarrow0}\frac{d(u_0+t f(u_0),F)}{t}=0.}$$

> [!METHODE]
> La tangence s’exprime par une distance d’ordre inférieur à la taille du pas. Cette formulation convient à un fermé quelconque, y compris lorsqu’il n’existe aucune équation simple pour sa frontière. La trajectoire fournit ici directement un point concurrent pour la distance.

### Q23

> [!INDICATION]
> Prendre une suite de points de $F$ dont les distances à $x$ tendent vers l’infimum. Vérifier que ces points restent dans une boule.

> [!INDICATION]
> Pour un convexe, comparer le point minimisant à un déplacement le long d’un segment contenu dans $F$. Revenir ensuite au développement du carré pour la réciproque.

#### Solution

**III-3** — Soit $(y_n)$ une suite de points de $F$ telle que $\|x-y_n\|_2$ tende vers $d(x,F)$. Si $F$ est borné, Q21 fournit une sous-suite convergente.

Sa limite appartient à $F$ par fermeture et réalise la distance par continuité de la norme. Le même argument vaut si $F$ est seulement fermé et non vide, car $(y_n)$ est déjà bornée par l’inégalité triangulaire.

Supposons de plus $F$ convexe et soit $x_F$ un point qui réalise la distance.

Pour tout $y\in F$, la fonction $t\mapsto\|x-x_F-t(y-x_F)\|_2^2$ sur $[0,1]$ a un minimum en $0$. Sa dérivée à droite en $0$ est donc positive ou nulle, ce qui donne (8),

$$\boxed{\langle x-x_F,y-x_F\rangle\le 0.}$$

Réciproquement, si un point $x_F\in F$ vérifie cette inégalité pour tout $y\in F$, le développement du carré donne

$$\|x-y\|_2^2\ge\|x-x_F\|_2^2+\|y-x_F\|_2^2.$$

**Le point $x_F$ réalise la distance et il est l’unique minimiseur.**

> [!METHODE]
> La fermeture permet de conserver le point limite dans $F$. La convexité intervient au moment d’autoriser un déplacement vers tout $y\in F$. La dérivée à droite donne une condition nécessaire, puis le développement quadratique fait apparaître le terme strictement positif qui impose l’unicité.

### Q24

> [!INDICATION]
> Décrire le cône normal comme une intersection d’ensembles définis par des inégalités linéaires en $p$.

> [!INDICATION]
> Approcher le pas d’Euler par un point de $F$ et décomposer le produit scalaire avec $p$.

#### Solution

**III-4** — Pour $z\in F$, $N(z)$ est l’intersection des demi-espaces fermés $\{p:\langle p,y-z\rangle\le 0\}$ pour $y\in F$. Chacun contient $0$ et est stable par combinaison linéaire à coefficients positifs. **Ainsi $N(z)$ est un cône convexe fermé non vide.**

Supposons (7).

Fixons $u_0\in F$, $p\in N(u_0)$ et notons $z_t$ la projection de $u_0+t f(u_0)$ sur $F$ pour $t>0$.

Comme $\langle p,z_t-u_0\rangle\le0$, Cauchy–Schwarz donne

$$t\langle p,f(u_0)\rangle\le\|p\|_2\,d(u_0+t f(u_0),F).$$

On divise par $t$ et on applique (7), d’où la condition (9),

$$\boxed{\langle p,f(u_0)\rangle\le0.}$$

> [!METHODE]
> Le produit scalaire avec un vecteur normal compare le déplacement à la direction extérieure. Pour le déplacement vers le point projeté, son signe vient de la définition du cône. Le déplacement restant se contrôle par Cauchy–Schwarz et par la distance du pas d’Euler à $F$.

### Q25

> [!INDICATION]
> Pour comparer deux tailles de pas, ramener le point projeté du pas le plus grand vers $u_0$ par convexité.

> [!INDICATION]
> Diviser le vecteur allant du point projeté au point d’Euler par la taille du pas. Dans la caractérisation de la projection, tester aussi le point $u_0$.

#### Solution

**III-5** — Supposons (9) et fixons $u_0\in F$.

Notons $v=f(u_0)$ et $z_\lambda$ la projection de $u_0+\lambda v$ sur $F$, pour $\lambda>0$.

Pour $0<\lambda\le\mu$, le point $u_0+(\lambda/\mu)(z_\mu-u_0)$ appartient à $F$. En le prenant comme concurrent, on obtient

$$\frac{d(u_0+\lambda v,F)}{\lambda}\le\frac{d(u_0+\mu v,F)}{\mu}.$$

Ce quotient croissant admet une limite à droite en $0$, comprise entre $0$ et $\|v\|_2$ car $u_0\in F$. Posons

$$p_\lambda=\frac{u_0+\lambda v-z_\lambda}{\lambda}.$$

On a $\|p_\lambda\|_2\le\|v\|_2$, donc $z_\lambda\to u_0$. D’après Q21, il existe une suite $\lambda_j\downarrow0$ le long de laquelle $p_{\lambda_j}$ converge vers un vecteur $p$.

La caractérisation (8), appliquée à $z_{\lambda_j}$ puis passée à la limite, donne $\langle p,y-u_0\rangle\le 0$ pour tout $y\in F$. Ainsi $p\in N(u_0)$.

L’inégalité (8) testée avec $y=u_0$ donne $\langle p_\lambda,u_0-z_\lambda\rangle\le0$. En remplaçant $u_0-z_\lambda$ par $\lambda(p_\lambda-v)$, on trouve

$$\|p_\lambda\|_2^2\le\langle p_\lambda,v\rangle.$$

À la limite, $\|p\|_2^2\le\langle p,v\rangle$, et (9) donne $\langle p,v\rangle\le0$. Donc $p=0$. Le quotient des distances est $\|p_\lambda\|_2$. **Sa limite est donc nulle, ce qui prouve (7).**

> [!PIEGE]
> La condition (9) s’applique à un vecteur du cône normal en $u_0$. Les vecteurs issus de la projection sont d’abord normaux en $z_\lambda$. Le passage à la limite dans l’inégalité de projection les ramène au bon point. La monotonie du quotient permet ensuite de conclure à partir d’une seule sous-suite.

### Q26

> [!INDICATION]
> Multiplier par un facteur intégrant et ajouter le terme strictement décroissant proposé par le sujet.

> [!INDICATION]
> Si la fonction ainsi obtenue prend une valeur supérieure à sa valeur initiale, étudier un point de minimum sur le segment qui les relie.

#### Solution

**III-6** — Fixons $\lambda>0$ et posons $w_\lambda(t)=e^{-\gamma t}v(t)-\lambda t$.

Pour chaque $t$, notons $\ell_t$ la limite du quotient de $v$ le long de la suite $(h_n)$ donnée par (10). Par continuité de $v$ et dérivabilité de l’exponentielle,

$$\lim_{n\to\infty}\frac{w_\lambda(t+h_n)-w_\lambda(t)}{h_n}=e^{-\gamma t}(\ell_t-\gamma v(t))-\lambda.$$

Comme $\ell_t\le\gamma v(t)$, cette limite est strictement négative.

Si $w_\lambda(b)>w_\lambda(0)$ pour un $b<T$, un minimiseur de $w_\lambda$ sur $[0,b]$ est situé en un point $s<b$.

Pour $h_n$ assez petit issu de (10) en $s$, on a $s+h_n\le b$ et $w_\lambda(s+h_n)<w_\lambda(s)$, ce qui est impossible.

Ainsi $w_\lambda(t)\le w_\lambda(0)$ pour tout $t<T$. En laissant $\lambda\downarrow0$, on conclut

$$\boxed{v(t)\le v(0)e^{\gamma t}.}$$

> [!METHODE]
> La correction linéaire en $t$ fournit une pente strictement négative le long de certains petits pas. Un minimum situé avant l’extrémité du segment est alors impossible. La continuité suffit pour disposer d’un minimum et l’argument s’applique sans supposer $v$ dérivable.

### Q27

> [!INDICATION]
> Pour $t$ fixé, comparer $u(t+h)$ à un point de $F$ proche du pas d’Euler issu de $z_t$.

> [!INDICATION]
> Travailler sur un intervalle de temps compact pour uniformiser la constante de Lipschitz. Sur la suite tangentielle, examiner comment obtenir la limite ordinaire demandée en (10).

#### Solution

**III-7** — Si $F$ est vide, l’invariance est immédiate. Sinon, pour une solution $u$ partant de $F$, posons $v(t)=d(u(t),F)$.

La distance à $F$ est $1$-lipschitzienne pour la norme euclidienne, par l’inégalité triangulaire suivie d’un passage à l’infimum.

Fixons $\tau$ strictement inférieur au temps d’existence et choisissons $z_t\in F$ réalisant $v(t)$ pour $t\in[0,\tau]$. Posons $M_\tau=\sup_{s\in[0,\tau]}\|u(s)\|_2$.

Avec $z_*\in F$ fixé, on a

$$\|z_t\|_2\le 2M_\tau+\|z_*\|_2.$$

En effet, $\|z_t\|_2\le\|u(t)\|_2+v(t)$ et $v(t)\le\|u(t)-z_*\|_2$. Les $z_t$ et les $u(t)$ sont donc dans une même boule euclidienne. L’hypothèse (3) et l’équivalence des normes donnent une constante $\gamma\ge0$ de Lipschitz pour $f$ sur cette boule, en norme euclidienne.

Pour $t<\tau$ et $h>0$ assez petit, choisissons $z_{t,h}\in F$ à distance minimale de $z_t+hf(z_t)$.

En majorant $v(t+h)$ par $\|u(t+h)-z_{t,h}\|_2$ et en intercalant $u(t)+hf(u(t))$, puis $z_t+hf(z_t)$, on obtient

$$v(t+h)\le v(t)+h\gamma v(t)+o(h)+d(z_t+hf(z_t),F).$$

Le terme $o(h)$ vient de la dérivabilité de $u$ en $t$. Le terme $\gamma h v(t)$ provient quant à lui du contrôle de $h\|f(u(t))-f(z_t)\|_2$.

On utilise donc la tangence en $z_t$, où l’hypothèse s’applique puisque $z_t\in F$, et on transporte l’estimation jusqu’au point $u(t)$ par la propriété lipschitzienne du champ.

Sur la suite $h\downarrow0$ fournie par l’hypothèse de tangence en $z_t$, le dernier terme est $o(h)$. Les quotients $(v(t+h)-v(t))/h$ sont bornés par la propriété lipschitzienne de la distance et la dérivabilité de $u$.

On peut donc extraire de cette suite une sous-suite le long de laquelle ils convergent vers un réel au plus $\gamma v(t)$. C’est (10) sur $[0,\tau[$. Comme $v(0)=0$, Q26 donne $v(t)=0$ pour $t<\tau$.

**La fermeture de $F$ et le choix arbitraire de $\tau$ prouvent l’invariance.**

> [!PIEGE]
> La tangence est donnée séparément en chaque $z_t$. Elle fournit des petits pas adaptés à cet instant, ce qui suffit pour Q26. En revanche, la constante $\gamma$ doit être commune à tous les instants du segment. L’extraction finale concerne les quotients d’accroissement, bornés grâce à la propriété lipschitzienne de la distance.

### Q28

> [!INDICATION]
> Examiner séparément, dans un pas d’Euler, les coordonnées initialement nulles et celles qui sont strictement positives.

> [!INDICATION]
> Pour la nécessité, partir d’un point du bord et regarder la dérivée à droite d’une coordonnée nulle en cet instant.

#### Solution

**III-8-a** — Pour $F=[0,+\infty[^N$, si $F$ est invariant et $x\in F$ vérifie $x_i=0$, la composante $i$ de la solution de donnée $x$ reste positive ou nulle.

Sa dérivée à droite en $0$ est donc $f_i(x)\ge0$.

Réciproquement, supposons $f_i(x)\ge0$ pour chaque $x\in F$ et chaque indice $i$ tel que $x_i=0$.

Alors $x+hf(x)\in F$ pour tout $h>0$ assez petit. En effet, les composantes nulles deviennent positives ou nulles et les composantes strictement positives restent strictement positives pour $h$ assez petit. Q27 s’applique donc.

**En dimension 1, la condition est $f(0)\ge0$.**

**En dimension 2, elle est constituée des conditions $f_1(0,x_2)\ge0$ pour $x_2\ge0$ et $f_2(x_1,0)\ge0$ pour $x_1\ge0$.**

> [!METHODE]
> Pour l’orthant positif, les seules contraintes à contrôler à un point fixé sont celles qui y sont saturées. Une coordonnée déjà strictement positive reste positive pendant un pas assez court. Comme il y a un nombre fini de coordonnées, un même pas assez petit convient à toutes.

### Q29

> [!INDICATION]
> Écrire l’ordre comme l’appartenance à un fermé de l’espace produit, puis regarder les coordonnées où les deux données sont égales.

> [!INDICATION]
> Pour récupérer une dérivée partielle, comparer deux données différant seulement selon une coordonnée distincte de celle où l’écart est initialement nul.

#### Solution

**III-8-b** — Sur $\mathbb R^{2N}$, considérons le fermé $D=\{(x,y):x\le y\}$ et le champ localement lipschitzien $(x,y)\mapsto(f(x),f(y))$. La trajectoire du couple de données $(x,y)$ est $(U(t,x),U(t,y))$ sur leur intervalle commun. L’invariance de $D$ équivaut à la conservation de l’ordre.

Il suffit que pour tout $(x,y)\in D$ et tout indice $i$ tel que $x_i=y_i$, on ait $f_i(x)\le f_i(y)$. En effet, après un pas d’Euler $h>0$ assez petit, les écarts initialement nuls sont positifs ou nuls et les écarts strictement positifs le restent. Q27 s’applique au champ produit. La condition est aussi nécessaire, en prenant la dérivée à droite en $0$ d’un écart initialement nul qui reste positif ou nul.

En dimension $1$, $x_i=y_i$ signifie $x=y$, donc la condition est toujours satisfaite. **L’ordre est toujours conservé en dimension $1$.**

En dimension $2$, si $\partial_j f_i\ge0$ pour $j\ne i$, le théorème des accroissements finis montre que $f_i$ est croissante en la coordonnée $j$ lorsque la coordonnée $i$ est fixée.

La condition sur les écarts nuls est donc satisfaite.

Réciproquement, supposons l’ordre conservé. Fixons $x\in\mathbb R^2$ et $j\ne i$. Pour $h>0$, posons $y=x+he_j$.

Les deux points vérifient $x\le y$ et $x_i=y_i$.

La condition nécessaire donne $f_i(y)\ge f_i(x)$. En divisant par $h$ la différence et en faisant tendre $h$ vers $0$, on obtient $\partial_j f_i(x)\ge0$.

**En dimension $2$, pour $f$ différentiable, l’ordre est donc conservé si et seulement si les dérivées partielles hors diagonale sont positives ou nulles partout.**

> [!METHODE]
> Sur le système produit, les inégalités d’ordre portent sur les différences $y_i-x_i$. En dimension deux, quand une différence est nulle, il ne reste qu’une autre coordonnée à faire varier. En dimension un, deux trajectoires qui se rencontrent peuvent aussi être comparées à l’aide de l’unicité à partir de l’instant de rencontre.

## Bilan

- **Convergence d’un schéma linéaire.** Pour une puissance scalaire, traiter séparément le module et l’argument si la base est complexe. Pour une puissance matricielle, une interpolation qui fait apparaître un facteur $1/n$ dans la dérivée permet de comparer directement le schéma à l’exponentielle.
- **Existence et durée de vie.** La formulation intégrale accueille à la fois les solutions exactes et les polygones d’Euler. Le même argument de stabilité donne l’unicité et le caractère de Cauchy des polygones. Refaire Q16 et Q18 en identifiant ce qui dépend de la donnée initiale, ce qui dépend seulement d’une boule et ce qui est uniforme en $n$.
- **Invariance.** Diviser la distance d’un pas tangent par sa longueur. La projection donne un point de comparaison et, dans un convexe, une inégalité de signe. Pour appliquer le critère dans un orthant ou à l’ordre, repérer les coordonnées où une contrainte est saturée au point de départ.
