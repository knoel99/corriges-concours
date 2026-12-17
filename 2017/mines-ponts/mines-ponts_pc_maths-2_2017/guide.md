# Mines-Ponts PC — Maths 2 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Combien de tirages avec remise faut-il attendre, dans une urne à $n$ boules, pour revoir un numéro ? Le sujet calcule cette espérance en reliant les probabilités de tirages sans répétition à une somme exponentielle tronquée. La difficulté est que le point où l’on évalue l’exponentielle varie avec le rang de troncature.

- **I — Exponentielle tronquée (Q1 à Q7).** Une formule de Taylor transforme le reste de la série en intégrale. La position de la borne $x$ par rapport au maximum de $u\mapsto ue^{-u}$ détermine la majoration utile.
- **II — Méthode de Laplace (Q8 à Q11).** Au voisinage d’un maximum, un développement limité fait apparaître une gaussienne. Il faut passer de cette approximation locale à un équivalent d’intégrale.
- **III — Formule de Stirling (Q12 à Q15).** On applique la méthode précédente à une représentation intégrale de $n!$, sans supposer connu son équivalent.
- **IV — Formule de Bernstein (Q16 et Q17).** Le maximum est maintenant à une borne du domaine d’intégration. Cette différence détermine la constante de l’équivalent.
- **V — Première répétition (Q18 à Q23).** Un algorithme repère le premier doublon ; les probabilités conditionnelles permettent ensuite de calculer l’espérance cherchée.

**Gestion des 3 heures.** Une répartition possible est de consacrer 35 minutes à I, 40 à II, 30 à III, 20 à IV et 40 à V, en gardant 15 minutes de relecture. Le point technique est la domination uniforme de Q9 à Q11. En cas de blocage, les questions Q18 à Q22 se traitent sans les résultats d’analyse ; seule Q23 fait le raccord. Les changements de variable de Q6, Q12 et Q16 sont courts mais méritent une vérification des facteurs et des bornes.

## Partie I — Exponentielle tronquée

Dans cette partie, $n$ joue deux rôles : il fixe le nombre de termes conservés et il apparaît dans l’argument $nx$. On notera $c_n=n^{n+1}/n!$ pour isoler le facteur qui se retrouve devant les intégrales.

### Q1
> [!INDICATION]
> Fixer $n$ et $x$. Quel est alors l’indice de sommation dans le développement en série de l’exponentielle ?

#### Solution

La série exponentielle $\sum_{k\ge0}z^k/k!$ converge absolument pour tout réel $z$. On peut donc prendre $z=nx$ et scinder la série après le terme de rang $n$. La première somme est $T_n(x)$ ; la seconde existe et définit $R_n(x)$. D’où
$$\boxed{T_n(x)+R_n(x)=e^{nx}.}$$
Cela couvre $n=0$ : seul le terme constant vaut $1$, et le reste est nul.

### Q2
> [!INDICATION]
> Partir du polynôme de Taylor en $0$ de la fonction $F:t\mapsto e^{nt}$, évalué en $x$. Quelle dérivée intervient dans le reste intégral ?

> [!INDICATION]
> Dans le noyau du reste, prendre pour nouvelle variable la distance de $t$ à l’extrémité $x$.

#### Solution

La formule de Taylor avec reste intégral à l’ordre $n$ s’écrit
$$F(x)-\sum_{k=0}^n\frac{F^{(k)}(0)}{k!}x^k
=\frac1{n!}\int_0^x(x-t)^n F^{(n+1)}(t)\,dt.$$
Ici, $F^{(k)}(0)=n^k$ pour $k\ge1$ et $F(0)=1$. Le membre de gauche est donc $R_n(x)$ par Q1. Dans le membre de droite, $F^{(n+1)}(t)=n^{n+1}e^{nt}$, d’où
$$R_n(x)=c_n\int_0^x(x-t)^ne^{nt}\,dt.$$
Posons $u=x-t$. Le signe de $dt=-du$ compense l’inversion des bornes, et $e^{nt}$ devient $e^{nx}e^{-nu}$. Ainsi
$$\boxed{R_n(x)=e^{nx}\frac{n^{n+1}}{n!}\int_0^x(ue^{-u})^n\,du.}$$
L’identité vaut encore pour $n=0$ puisque les deux membres valent zéro.

> [!METHODE]
> Le reste intégral conserve la dépendance en la variable d’intégration. Ici, c’est ce qui permet de faire apparaître une puissance d’une même fonction, puis d’étudier son maximum.

### Q3
> [!INDICATION]
> Dans le quotient, simplifier d’abord les factorielles. Pour la puissance qui subsiste, passer au logarithme.

> [!INDICATION]
> Si la limite d’un quotient de termes positifs est strictement inférieure à $1$, comparer la suite à une suite géométrique à partir d’un certain rang.

#### Solution

Écrivons $a_n=c_ny^n$. Pour $n\ge1$,
$$\begin{aligned}
\frac{a_{n+1}}{a_n}
&=y\,\frac{(n+1)^{n+2}}{(n+1)n^{n+1}}\\
&=y\left(1+\frac1n\right)^{n+1}.
\end{aligned}$$
Le logarithme de la puissance est $(n+1)\ln(1+1/n)$, qui tend vers $1$. Ainsi
$$\boxed{\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=ey.}$$
Si $0<y<e^{-1}$, prenons $q$ strictement compris entre $ey$ et $1$. Il existe un rang $N$ au-delà duquel $a_{n+1}\le q a_n$. Par itération, $a_n\le a_Nq^{n-N}$ pour $n\ge N$, donc **$c_ny^n\to0$**.

### Q4
> [!INDICATION]
> Étudier les variations de la fonction élevée à la puissance $n$ dans Q2. Sur un intervalle de longueur finie, comment majorer l’intégrale à l’aide de son maximum ?

#### Solution

Posons $h(u)=ue^{-u}$. Sa dérivée $h'(u)=(1-u)e^{-u}$ est strictement positive pour $0\le u<1$. Comme $x<1$, le maximum de $h$ sur $[0,x]$ est atteint en $x$ et vaut $M=xe^{-x}$. Il est strictement inférieur à $h(1)=e^{-1}$.

La formule de Q2, divisée par $e^{nx}$, donne alors
$$0\le\frac{R_n(x)}{e^{nx}}\le x c_nM^n.$$
Le facteur $x$ est fixe, et Q3 avec $y=M$ prouve que le majorant tend vers zéro. Donc $R_n(x)=o(e^{nx})$. D’après Q1, la fraction conservée dans $T_n(x)$ tend vers $1$ :
$$\boxed{T_n(x)\sim e^{nx}\qquad(0<x<1).}$$

> [!PIEGE]
> On a montré que le reste est petit **devant $e^{nx}$**, pas qu’il tend vers zéro. Le facteur $e^{nx}$ ne doit pas disparaître de la conclusion.

### Q5
> [!INDICATION]
> Chercher une relation de récurrence entre les intégrales à deux indices consécutifs. Vérifier séparément la convergence, le terme de bord et l’initialisation.

#### Solution

Notons $G_n=\int_0^{+\infty}t^ne^{-t}\,dt$. Il n’y a pas de difficulté en $0$. À l’infini, $t^ne^{-t/2}$ tend vers zéro, donc $t^ne^{-t}$ est dominé, à partir d’un certain point, par $e^{-t/2}$. Cela justifie la convergence.

Pour $n=0$, l’intégration de $e^{-t}$ donne $G_0=1$. Pour $n\ge1$, sur $[0,B]$, dérivons $t^n$ et intégrons $e^{-t}$ :
$$\int_0^B t^ne^{-t}\,dt
=\left[-t^ne^{-t}\right]_0^B+n\int_0^B t^{n-1}e^{-t}\,dt.$$
Le crochet tend vers zéro pour $B\to+\infty$. Ainsi $G_n=nG_{n-1}$. C’est la récurrence de la factorielle avec la même valeur initiale, donc
$$\boxed{\int_0^{+\infty}t^ne^{-t}\,dt=n!.}$$

### Q6
> [!INDICATION]
> Transformer l’intégrale de Q5 pour retrouver le noyau de Q2 sur toute la demi-droite. Quelle portion manque-t-il à l’intégrale représentant le reste ?

#### Solution

Comme $n\ge1$, on peut poser $t=nu$ dans Q5. Le facteur $t^n$ apporte $n^n$ et $dt$ apporte un facteur $n$ supplémentaire :
$$n!=n^{n+1}\int_0^{+\infty}(ue^{-u})^n\,du.$$
Ainsi $c_n\int_0^{+\infty}h(u)^n\,du=1$. Par Q2, l’intégrale normalisée prise seulement sur $[0,x]$ est $e^{-nx}R_n(x)$. Sa partie complémentaire vaut donc $1-e^{-nx}R_n(x)$, soit $e^{-nx}T_n(x)$ par Q1. On obtient
$$\boxed{T_n(x)=e^{nx}\frac{n^{n+1}}{n!}\int_x^{+\infty}(ue^{-u})^n\,du.}$$

### Q7
> [!INDICATION]
> Sur $[x,+\infty[$ avec $x>1$, repérer le maximum du noyau. Pourquoi la borne « longueur de l’intervalle fois maximum » n’est-elle plus utilisable ?

> [!INDICATION]
> Parmi les $n$ facteurs identiques, en garder un sous l’intégrale et majorer seulement les autres par leur maximum.

#### Solution

La fonction $h$ est strictement décroissante pour $u>1$. Pour $u\ge x$, elle est donc majorée par $M=h(x)$, avec $0<M<e^{-1}$. Pour conserver un majorant intégrable à l’infini, on écrit
$$h(u)^n\le M^{n-1}h(u).$$
Une primitive de $ue^{-u}$ est $-(u+1)e^{-u}$, de sorte que $\int_x^{+\infty}h(u)\,du=(x+1)e^{-x}$. Par Q6,
$$0\le\frac{T_n(x)}{e^{nx}}\le \frac{(x+1)e^{-x}}{M}\,c_nM^n.$$
Le facteur devant $c_nM^n$ ne dépend pas de $n$. Il résulte de Q3 que
$$\boxed{T_n(x)=o(e^{nx})\qquad(x>1).}$$

> [!METHODE]
> Sur un intervalle infini, réserver un facteur intégrable permet de tirer parti d’un maximum sans intégrer une constante sur toute une demi-droite. Pour $x=1$, la difficulté est différente : le maximum vaut exactement $e^{-1}$ et Q3 ne permet plus de conclure.

## Partie II — Méthode de Laplace

Les puissances $f^n$ s’atténuent loin du maximum de $f$. L’objectif est de trouver la largeur de la zone qui contribue à l’intégrale, puis de justifier qu’après un changement d’échelle on peut intégrer la limite.

### Q8
> [!INDICATION]
> Avant de développer $f$, exploiter la position de son maximum. Composer ensuite le développement obtenu avec celui du logarithme au voisinage de $1$.

#### Solution

On a $f(0)=1$, tandis que les valeurs en tous les autres points sont strictement inférieures à $1$. Le maximum est atteint en un point intérieur et $f$ est dérivable ; donc **$f'(0)=0$**. Taylor-Young à l’ordre deux, avec $f''(0)=-1$, donne
$$f(x)=1-\frac{x^2}{2}+o(x^2).$$
Dans $\ln(1+s)=s+o(s)$, prenons $s=f(x)-1$. Comme $s$ est équivalent à $-x^2/2$, on obtient
$$\ln f(x)=-\frac{x^2}{2}+o(x^2).$$
En divisant par $-x^2$, il vient
$$\boxed{\lim_{x\to0}\varphi(x)=\frac12.}$$

### Q9
> [!INDICATION]
> Distinguer un petit intervalle autour de $0$, où Q8 renseigne sur $\varphi$, et le compact qui reste, où $f$ n’atteint pas son maximum.

> [!INDICATION]
> Pour inclure une extrémité où $f$ s’annule, chercher sur ce compact un maximum de $f$, plutôt que d’y prendre directement son logarithme.

#### Solution

Par Q8, il existe $\delta\in]0,1[$ tel que $\varphi(x)\ge1/4$ pour $|x|\le\delta$, en convenant que $\varphi(0)=1/2$.

Sur le compact $K=[-1,-\delta]\cup[\delta,1]$, la fonction continue $f$ atteint un maximum $m$. Tout point de $K$ est différent de $0$ et, y compris aux extrémités, $f$ y est strictement inférieure à $1$. Ainsi $m<1$ ; de plus $m>0$ car $f(\delta)>0$. Pour $\delta\le |x|<1$, on en déduit $-\ln f(x)\ge-\ln m>0$. Comme $x^2\le1$, la division par $x^2$ ne diminue pas cette borne positive.

Par conséquent $a=\min(1/4,-\ln m)$ est un minorant strictement positif de $\varphi$ sur $]-1,1[$. En réécrivant la définition de $\varphi$, on obtient $f(x)\le e^{-ax^2}$ pour $0<|x|<1$. En $0$, il y a égalité ; aux deux extrémités, on passe à la limite par continuité. Finalement,
$$\boxed{\forall x\in[-1,1],\qquad f(x)\le e^{-ax^2}.}$$

> [!PIEGE]
> La stricte positivité d’une fonction continue sur un **intervalle ouvert** ne garantit pas que son infimum est strictement positif. Ici, l’hypothèse sur $f(-1)$ et $f(1)$ empêche précisément de retrouver la valeur $1$ aux bords.

### Q10
> [!INDICATION]
> Fixer $u$ avant de faire tendre $n$ vers l’infini. À partir de quel moment $u$ est-il strictement à l’intérieur du support ?

> [!INDICATION]
> Pour traiter la puissance d’un nombre qui tend vers $1$, exprimer son logarithme au moyen de $\varphi$.

#### Solution

Sur $[-\sqrt n,\sqrt n]$, $g_n$ est continue comme puissance d’une composée de fonctions continues. Sur les deux intervalles extérieurs, elle est constante nulle. Aux points de raccord, les limites latérales existent mais peuvent différer : on a bien la **continuité par morceaux**.

Pour $u\ne0$ fixé, dès que $n>u^2$, le point $u/\sqrt n$ est dans $]-1,1[\setminus\{0\}$. On peut donc écrire
$$\begin{aligned}
\ln g_n(u)
&=n\ln f\left(\frac{u}{\sqrt n}\right)\\
&=-u^2\varphi\left(\frac{u}{\sqrt n}\right).
\end{aligned}$$
Le second facteur tend vers $1/2$ d’après Q8. Par continuité de l’exponentielle, et puisque $g_n(0)=1$ pour tout $n$, il vient
$$\boxed{g_n(u)\longrightarrow e^{-u^2/2}\quad\text{pour tout }u\in\mathbb R.}$$

### Q11
> [!INDICATION]
> Exprimer l’intégrale de $g_n$ sur $\mathbb R$ à l’aide de celle de $f^n$ sur $[-1,1]$. Quel facteur vient du changement d’échelle ?

> [!INDICATION]
> La convergence simple ne suffit pas à passer à la limite dans les intégrales. Appliquer la borne de Q9 au point $u/\sqrt n$ avant d’élever à la puissance $n$.

#### Solution

Sur le support, Q9 donne $g_n(u)\le(e^{-au^2/n})^n$. Hors du support, $g_n$ est nulle. On a donc sur toute la droite
$$0\le g_n(u)\le e^{-au^2}.$$
La fonction de droite est intégrable puisque $a>0$, et elle ne dépend pas de $n$. Les fonctions sont continues par morceaux et la convergence simple est établie en Q10. Le théorème de convergence dominée donne, avec la valeur admise de l’intégrale de Gauss,
$$\int_{\mathbb R}g_n(u)\,du\longrightarrow\sqrt{2\pi}.$$
Or, en posant $u=\sqrt n\,x$, on a exactement
$$\int_{\mathbb R}g_n(u)\,du=\sqrt n\int_{-1}^1 f(x)^n\,dx.$$
La limite étant non nulle, cela se traduit par l’équivalent
$$\boxed{\int_{-1}^1 f(x)^n\,dx\sim\sqrt{\frac{2\pi}{n}}.}$$

Sur $[0,+\infty[$, la même domination et la même convergence s’appliquent. La limite de l’intégrale sur cette demi-droite est $\sqrt{2\pi}/2$, par parité de la gaussienne. On obtient la formule (1) :
$$\boxed{\int_0^1 f(x)^n\,dx\sim\sqrt{\frac{\pi}{2n}}.}$$

> [!PIEGE]
> Rien ne dit que $f$ est paire. L’intégrale sur $[0,1]$ n’est pas nécessairement la moitié de celle sur $[-1,1]$ pour $n$ fixé. C’est la **fonction limite** qui est paire.

## Partie III — Formule de Stirling

L’intégrale de Q5 porte sur une demi-droite, alors que Q11 concerne un segment centré au maximum. Il faut donc recentrer l’intégrande et contrôler ce qu’on laisse en dehors du segment.

### Q12
> [!INDICATION]
> Repérer le maximum de $t^ne^{-t}$ pour $t>0$. Choisir une variable qui place ce maximum en $0$ et transforme $t^n$ en un multiple de $(1+x)^n$.

#### Solution

Le logarithme de l’intégrande est $n\ln t-t$, de dérivée $n/t-1$. Son maximum est atteint en $t=n$. Posons donc $t=n(1+x)$ : l’ancienne borne $0$ correspond à $x=-1$, et le maximum à $x=0$. Dans l’intégrale, $t^n$ fournit $n^n(1+x)^n$, l’exponentielle fournit $e^{-n}e^{-nx}$ et $dt=n\,dx$. D’après Q5,
$$n!=n^{n+1}e^{-n}\int_{-1}^{+\infty}(1+x)^ne^{-nx}\,dx.$$
On coupe à $x=1$. Avec
$$\begin{aligned}
I_n&=\int_{-1}^1(1+x)^ne^{-nx}\,dx,\\
J_n&=\int_1^{+\infty}(1+x)^ne^{-nx}\,dx,
\end{aligned}$$
on a bien
$$\boxed{n!=n^{n+1}e^{-n}(I_n+J_n).}$$

### Q13
> [!INDICATION]
> Fixer $x\ge1$ et comparer la fonction puissance $s\mapsto s^x$ à sa tangente en $1$. Évaluer la comparaison en $2$.

> [!INDICATION]
> Après majoration de $1+x$, regrouper les exponentielles de l’intégrande avant d’intégrer sur la demi-droite.

#### Solution

Pour $x\ge1$, la fonction $s\mapsto s^x$ est convexe sur $]0,+\infty[$. Sa tangente au point d’abscisse $1$ a pour équation $y=1+x(s-1)$. En prenant $s=2$, on trouve
$$\boxed{1+x\le 2^x\qquad(x\ge1).}$$
Ainsi $(1+x)^ne^{-nx}$ est majoré par $2^{nx}e^{-nx}$, soit $e^{-n(1-\ln 2)x}$. Le coefficient $1-\ln 2$ étant strictement positif, on peut intégrer :
$$\begin{aligned}
J_n&\le\int_1^{+\infty}e^{-n(1-\ln 2)x}\,dx\\
&=\frac{e^{-n(1-\ln 2)}}{n(1-\ln 2)}.
\end{aligned}$$
Finalement,
$$\boxed{0\le J_n\le\frac{(2/e)^n}{n(1-\ln 2)}.}$$

> [!METHODE]
> Une borne linéaire suffit aussi : $1+x\le2x$ puisque $x\ge1$. Comme $2xe^{-x}\le2/e$ sur cet intervalle, on peut majorer l’intégrande par $(2/e)^{n-1}\,2xe^{-x}$. L’intégrale du dernier facteur vaut $4/e$, d’où $J_n\le2(2/e)^n$. L’important pour la suite est la décroissance exponentielle.

### Q14
> [!INDICATION]
> Identifier la fonction indépendante de $n$ qui est élevée à la puissance $n$. Vérifier sa courbure au maximum, mais aussi ses valeurs et son signe sur tout le segment.

#### Solution

On a $I_n=\int_{-1}^1F(x)^n\,dx$ avec $F(x)=(1+x)e^{-x}$. La fonction est de classe $C^2$ et ses dérivées sont
$$\begin{aligned}
F'(x)&=-xe^{-x},\\
F''(x)&=(x-1)e^{-x}.
\end{aligned}$$
La première dérivée montre la stricte croissance jusqu’à $0$ puis la stricte décroissance. Le maximum est $F(0)=1$, avec $F''(0)=-1$. La fonction est strictement positive à l’intérieur du segment. Enfin, $F(-1)=0$ et $F(1)=2/e<1$ : la valeur nulle à gauche est autorisée par l’hypothèse H4.

Les quatre hypothèses sont donc satisfaites, et Q11 donne
$$\boxed{I_n\sim\sqrt{\frac{2\pi}{n}}.}$$

### Q15
> [!INDICATION]
> Pour négliger $J_n$ dans une somme, il ne suffit pas qu’il tende vers zéro. À quelle échelle faut-il comparer sa majoration ?

#### Solution

Comme $2/e<1$, la borne de Q13 entraîne $\sqrt n\,J_n\to0$. Or $\sqrt n\,I_n$ tend vers la constante non nulle $\sqrt{2\pi}$ d’après Q14. Ainsi $J_n=o(I_n)$ et la somme $I_n+J_n$ est équivalente à $I_n$.

Dans l’identité de Q12, il vient
$$n!\sim n^{n+1}e^{-n}\sqrt{\frac{2\pi}{n}}.$$
En regroupant $n^ne^{-n}$ et en simplifiant le facteur restant, on trouve la formule de Stirling :
$$\boxed{n!\sim\sqrt{2\pi n}\left(\frac ne\right)^n.}$$

## Partie IV — Formule de Bernstein

Pour $x=1$, l’intégrale du reste s’arrête exactement au maximum de $ue^{-u}$. On va placer ce maximum à l’origine pour utiliser le résultat de Laplace sur un demi-intervalle.

### Q16
> [!INDICATION]
> Dans la formule de Q2 avec $x=1$, mesurer la distance à la borne supérieure. Suivre le facteur exponentiel extérieur pendant la substitution.

#### Solution

Pour $n\ge1$, Q2 donne
$$R_n(1)=e^n c_n\int_0^1u^ne^{-nu}\,du.$$
Posons $t=1-u$. Quand $u$ croît de $0$ à $1$, $t$ décroît de $1$ à $0$, et $du=-dt$. La puissance devient $(1-t)^n$, tandis que le produit $e^n e^{-n(1-t)}$ se réduit à $e^{nt}$. Il reste
$$\boxed{R_n(1)=\frac{n^{n+1}}{n!}\int_0^1(1-t)^ne^{nt}\,dt.}$$

### Q17
> [!INDICATION]
> Comparer la base de la puissance de Q16 avec la fonction de Q14 après un changement de signe. Quelle version du résultat de Laplace correspond aux bornes de l’intégrale ?

> [!INDICATION]
> Évaluer séparément le facteur contenant $n!$. Pour revenir du reste à la somme tronquée, rapporter ensuite les deux quantités à la série entière.

#### Solution

La base est $H(t)=(1-t)e^t$. Elle est définie sur $[-1,1]$ par $H(t)=F(-t)$ avec la fonction $F$ de Q14. La réflexion conserve le maximum en $0$ et la dérivée seconde en ce point ; les valeurs aux extrémités s’échangent. Les hypothèses H1 à H4 restent donc vérifiées. Comme Q16 n’intègre que sur $[0,1]$, la formule (1) donne
$$\int_0^1 H(t)^n\,dt\sim\sqrt{\frac{\pi}{2n}}.$$
De son côté, la formule de Stirling de Q15 donne
$$\frac{n^{n+1}}{n!}\sim e^n\sqrt{\frac{n}{2\pi}}.$$
Dans le produit, les racines de $n$ se compensent et la constante est $1/2$. Ainsi
$$\boxed{R_n(1)\sim\frac{e^n}{2}.}$$

Pour passer à $T_n(1)$, divisons Q1 par $e^n$. La fraction correspondant au reste tend vers $1/2$ ; celle correspondant à la somme tend donc vers $1-1/2$. On obtient la formule de Bernstein :
$$\boxed{T_n(1)\sim\frac{e^n}{2}.}$$

> [!PIEGE]
> Une soustraction d’équivalents est en général illicite si leurs termes dominants s’annulent. Ici, le passage à la limite après division par $e^n$ donne une constante **non nulle**, ce qui justifie l’équivalent final.

## Partie V — Première répétition

Les tirages sont indépendants et uniformes sur les $n$ numéros. L’événement le plus simple à décrire n’est pas « il y a répétition au rang $k$ », mais « après $k$ tirages, il n’y a encore eu aucune répétition ».

### Q18
> [!INDICATION]
> Parcourir les tirages dans leur ordre d’apparition en mémorisant, pour chaque numéro possible, s’il a déjà été rencontré. Distinguer le numéro de la boule de son rang de tirage.

#### Solution

Un tableau de booléens convient puisque les numéros possibles sont connus. Sa longueur est celle de la liste, soit $n+1$ : la case d’indice $0$ reste inutilisée.

```python
def premiere_repetition(liste):
    vu = [False] * len(liste)
    for rang, boule in enumerate(liste, start=1):
        if vu[boule]:
            return rang
        vu[boule] = True
```

Au début de chaque tour, les cases vraies sont exactement celles des numéros rencontrés aux tours précédents. Si le test réussit, c’est donc la première répétition ; sinon, la mise à jour conserve cette propriété. Avec $n+1$ tirages pour $n$ numéros, une répétition est inévitable, donc la fonction renvoie toujours un rang sur les entrées prévues. Le temps et l’espace utilisés sont en $O(n)$.

> [!PIEGE]
> `start=1` fait compter les **tirages** à partir de $1$. Dans l’exemple du sujet, la boule répétée porte le numéro $2$, mais la fonction doit renvoyer $5$.

### Q19
> [!INDICATION]
> Pour prouver une stricte positivité, il suffit d’imposer un début de suite qui réalise l’événement. Il n’est pas nécessaire de dénombrer tous les débuts possibles.

#### Solution

Soit $k$ entre $2$ et $n+1$. Puisque $k-1\le n$, on peut imposer que les $k-1$ premiers tirages donnent dans l’ordre les numéros $1,2,\ldots,k-1$. Imposons ensuite que le tirage de rang $k$ donne $1$. Aucun tirage ultérieur n’est imposé.

Cet événement est inclus dans $\{X=k\}$. Chacune des $k$ valeurs imposées a pour probabilité $1/n$, et les tirages sont indépendants. Ainsi
$$\boxed{P(X=k)\ge\left(\frac1n\right)^k>0.}$$
Il s’agit d’une minoration : d’autres suites de tirages peuvent donner le même rang de première répétition.

### Q20
> [!INDICATION]
> Comparer par inclusion les événements correspondant aux deux seuils successifs. Vérifier que la probabilité par laquelle on conditionne n’est pas nulle.

#### Solution

Écrivons $A_k=\{X>k\}$. Ne pas avoir répété après $k+1$ tirages implique ne pas avoir répété après $k$ tirages ; ainsi $A_{k+1}\subset A_k$. Pour $0\le k\le n-1$, on a $P(A_k)>0$ car $A_k$ contient $\{X=n+1\}$, de probabilité positive par Q19. Cette justification vaut aussi pour $k=0$, où $A_0$ est l’événement certain.

Par définition,
$$P(A_{k+1}\mid A_k)=\frac{P(A_{k+1}\cap A_k)}{P(A_k)}.$$
L’intersection au numérateur est $A_{k+1}$, d’où
$$\boxed{P(X>k+1)=P(X>k+1\mid X>k)\,P(X>k).}$$

### Q21
> [!INDICATION]
> Fixer les valeurs des $k$ premiers tirages en les supposant toutes distinctes. Compter les choix favorables au tirage suivant. Ce nombre dépend-il des numéros déjà sortis ou seulement de leur nombre ?

#### Solution

Si les $k$ numéros déjà sortis sont distincts, le prochain tirage doit éviter exactement ces $k$ numéros pour maintenir l’absence de répétition. Conditionnellement à chaque suite fixée de $k$ valeurs distinctes, $U_{k+1}$ reste uniforme par indépendance. La probabilité de succès est donc $(n-k)/n$ pour chacune de ces suites, et par conséquent aussi conditionnellement à leur réunion $A_k$. Pour $k=0$, aucun numéro n’est à éviter et cette proportion vaut $1$.

Posons $p_k=P(A_k)$. D’après Q20,
$$p_{k+1}=\frac{n-k}{n}p_k\qquad(0\le k\le n-1).$$
On part de $p_0=1$. Pour obtenir $p_k$, on multiplie les $k$ facteurs correspondant aux indices de $0$ à $k-1$. Ainsi
$$p_k=\prod_{j=0}^{k-1}\frac{n-j}{n}.$$
Le numérateur est le produit des $k$ premiers facteurs de $n!$ dans l’ordre décroissant. En incluant le produit vide pour $k=0$, on obtient
$$\boxed{P(X>k)=\frac{n!}{n^k(n-k)!}\qquad(0\le k\le n).}$$

> [!METHODE]
> On pourrait en déduire la loi ponctuelle : pour répéter pour la première fois au rang $k$, il faut d’abord $k-1$ tirages distincts, puis choisir l’un des $k-1$ numéros déjà sortis. Mais pour l’espérance, les probabilités de dépassement déjà calculées suffisent.

### Q22
> [!INDICATION]
> Sur une issue où $X$ prend la valeur entière $m$, combien des indicatrices des événements $\{X>k\}$ valent $1$ ?

#### Solution

La variable $X$ est entière et comprise entre $2$ et $n+1$. Si $X=m$, les seuils strictement dépassés parmi $0,\ldots,n$ sont $0,\ldots,m-1$. Ils sont au nombre de $m$, d’où l’identité entre variables aléatoires
$$X=\sum_{k=0}^n\mathbf 1_{\{X>k\}}.$$
La somme est finie et l’espérance d’une indicatrice est la probabilité de son événement. Par linéarité,
$$\boxed{\mathbb E[X]=\sum_{k=0}^nP(X>k).}$$

> [!PIEGE]
> Avec un dépassement **strict**, il faut commencer la somme en $k=0$. Commencer en $k=1$ ferait perdre une unité sur chaque issue.

### Q23
> [!INDICATION]
> Reporter Q21 dans la somme de Q22. Choisir comme nouvel indice l’entier dont on prend la factorielle au dénominateur.

> [!INDICATION]
> Après avoir sorti les facteurs indépendants du nouvel indice, reconnaître une somme de la partie I. Deux résultats asymptotiques du sujet sont alors utilisables.

#### Solution

La formule des probabilités de dépassement donne une somme finie exacte. Le changement d’indice $j=n-k$ renverse l’ordre des termes ; en particulier $n^{-k}=n^j/n^n$. Il vient
$$\begin{aligned}
\mathbb E[X]
&=\sum_{k=0}^n\frac{n!}{n^k(n-k)!}\\
&=\frac{n!}{n^n}\sum_{j=0}^n\frac{n^j}{j!}.
\end{aligned}$$
La somme a pour dernier indice $n$ et pour argument exponentiel $n$ : c’est précisément $T_n(1)$. Ainsi
$$\mathbb E[X]=\frac{n!}{n^n}T_n(1).$$
Par Stirling, le facteur $n!/n^n$ est équivalent à $\sqrt{2\pi n}\,e^{-n}$. Par Bernstein, $T_n(1)$ est équivalent à $e^n/2$. Les exponentielles se compensent, laissant
$$\boxed{\mathbb E[X]\sim\sqrt{\frac{\pi n}{2}}.}$$

## Bilan

- **Trouver l’échelle d’un maximum.** Près de $0$, le terme dominant de $\ln f(x)$ est $-x^2/2$. Pour que $n\ln f(x)$ reste d’ordre un, il faut regarder $x$ à l’échelle $1/\sqrt n$. C’est l’origine du changement de variable de Laplace.
- **Distinguer approximation et domination.** Le développement limité donne la convergence simple après changement d’échelle. La minoration globale de $\varphi$ fournit séparément le majorant intégrable qui autorise à passer à la limite. Le facteur $1/2$ de Bernstein vient de l’intégration de la gaussienne sur une seule demi-droite.
- **Choisir les bons événements.** L’absence de répétition se prolonge par un choix parmi les numéros restants. Le produit obtenu en Q21 se prête directement au calcul de l’espérance par indicatrices, sans détour par la loi ponctuelle.
- **Contrôler l’ordre de grandeur.** Dans le produit de Q21, l’inégalité $1-z\le e^{-z}$ donne $P(X>k)\le \exp(-k(k-1)/(2n))$ pour $0\le k\le n$. Il devient donc peu probable de dépasser un rang très supérieur à $\sqrt n$, en accord avec l’équivalent de Q23.
