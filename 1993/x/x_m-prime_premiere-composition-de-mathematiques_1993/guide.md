# X M prime — Première composition de mathématiques 1993 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures. Elle porte sur une courbe plane simple, fermée et régulière, vue comme l'image d'une fonction complexe d'une variable réelle. Le résultat est une forme du théorème de Jordan pour ces courbes. La démonstration mobilise l'analyse d'une variable, la compacité et la géométrie du plan complexe.

- **Partie I, Q1.** Le paramétrage par longueur d'arc fixe la vitesse et conserve le caractère simple du tracé.
- **Partie II, Q2 à Q6.** Une estimation locale de la tangente et une séparation des points éloignés en paramètre servent à dégager deux points de référence dans le complémentaire.
- **Partie III, Q7 à Q11.** On mesure la variation d'argument sur un tour de la courbe. Le calcul délicat de Q9 compare cette variation aux deux points de référence.

Q1 à Q4 s'appuient sur des arguments courts de dérivation, d'inversion et de compacité. Q6 vaut la peine d'être dessinée au brouillon en plaçant $z$, le point le plus proche et la normale. En Q9, traiter d'abord l'intégrale éloignée, puis réserver du temps au changement d'échelle dans la seconde. Q10 et Q11 se rédigent rapidement en citant précisément les résultats déjà établis.

## I

**Rappel de cours.** Pour une courbe de classe $\mathcal C^1$, la longueur parcourue sur $[a,b]$ est l'intégrale de la vitesse $|f'|$. Si cette vitesse est strictement positive, la longueur cumulée croît. Le théorème de la bijection réciproque de classe $\mathcal C^1$ permet ensuite de prendre cette longueur comme nouveau paramètre.

### Q1

> [!INDICATION]
> Pour a), chercher une grandeur cumulée dont la dérivée est la vitesse de $f$. Quel sens doit avoir la conversion entre l'ancien et le nouveau paramètre ?

> [!INDICATION]
> Pour a) et b), calculer l'accroissement de cette grandeur quand l'ancien paramètre augmente de $T$. Utiliser ensuite l'hypothèse sur les égalités $f(s)=f(t)$.

> [!INDICATION]
> Pour c), dériver la composition de la longueur cumulée avec un reparamétrage quelconque. Qu'imposent le module de la dérivée et sa continuité ?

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

> [!METHODE]
> Pour construire l'inverse sur tout $\mathbb R$, le minorant positif de la vitesse est décisif. Une primitive de dérivée positive est strictement croissante, mais sa surjectivité dépend de ses limites aux deux infinis.

> [!METHODE]
> La translation du paramètre change le point de départ du parcours. Le signe change son orientation. Le même argument montre que ces deux choix épuisent les possibilités.

## II

**Rappel de cours.** Le produit scalaire réel de deux vecteurs représentés par $v,w\in\mathbb C$ est $\operatorname{Re}(v\overline w)$. La multiplication par $i$ fait tourner un vecteur de $\pi/2$. Sur un compact, une fonction continue est uniformément continue et atteint ses extrema. Ici, la périodicité permet de chercher ces extrema et de contrôler les écarts sur des intervalles bornés.

### Q2

> [!INDICATION]
> Dériver le carré de la distance et traduire l'annulation de la dérivée en produit scalaire. Comparer le minimum et le maximum, puis examiner à part le cas où ils coïncident.

#### Solution

Soit $z\in\mathbb C\setminus\Gamma$. La fonction $P(t)=|z-g(t)|^2$ est de classe $\mathcal C^1$ et $L$-périodique. Elle atteint sur $[0,L]$ son minimum et son maximum globaux sur $\mathbb R$. Aux paramètres où ces extrema sont atteints, sa dérivée s'annule. Or

$$P'(t)=2\operatorname{Re}\bigl((g(t)-z)\overline{g'(t)}\bigr).$$

Si $P$ est non constante, les valeurs extrêmes sont distinctes, donc les points correspondants de $\Gamma$ aussi. Si $P$ est constante, tous les paramètres conviennent et l'on peut choisir $0$ et $L/2$, dont les images sont distinctes par Q1. **Dans les deux cas, les deux droites sont orthogonales aux tangentes correspondantes.**

> [!PIEGE]
> Un maximum sur $[0,L]$ peut être atteint au bord. Ici il reste un maximum sur $\mathbb R$ par périodicité, ce qui justifie l'annulation de la dérivée. Pour le centre d'un cercle, la fonction de distance est constante et chaque point de la courbe donne une normale passant par le centre.

### Q3

> [!INDICATION]
> Pour a), appliquer l'uniforme continuité sur un compact. La même translation de $s$ et $t$ par un multiple de $L$ laisse l'écart de leurs dérivées inchangé.

> [!INDICATION]
> Pour b), écrire le reste sous forme intégrale. Sur l'intervalle d'intégration, contrôler chaque différence de tangentes par a).

#### Solution

**a)** La dérivée $g'$ est continue et $L$-périodique. Par continuité uniforme sur $[-L,2L]$, on peut choisir $\alpha\in]0,L/2[$ tel que $|g'(s)-g'(t)|<K$ dès que $s,t\in[-L,2L]$ et $|s-t|<\alpha$. En translatant les deux paramètres d'un même multiple de $L$, on ramène $t$ dans $[0,L[$ et $s$ dans $[-L,2L]$. **La propriété vaut ainsi pour tous les paramètres réels distants de moins de $\alpha$.**

**b)** Pour $0<|s-t|<\alpha$, le théorème fondamental de l'analyse donne

$$g(s)-g(t)-(s-t)g'(t)=\int_t^s\bigl(g'(u)-g'(t)\bigr)\,\mathrm du.$$

Sur le segment de paramètres entre $s$ et $t$, le module de l'intégrande a un maximum strictement inférieur à $K$ par a). L'inégalité triangulaire donne

$$\boxed{|g(s)-g(t)-(s-t)g'(t)|<K|s-t|.}$$

> [!METHODE]
> Pour une fonction seulement $\mathcal C^1$, la continuité de la dérivée contrôle le reste après le terme linéaire. L'intégrale prend aussi en charge le cas $s<t$ grâce à la valeur absolue. Le choix uniforme de $\alpha$ permet d'utiliser la même estimation autour de chaque point de la courbe.

### Q4

> [!INDICATION]
> Ramener les deux paramètres dans $[0,L]$. Pour $|s-t|\le L$, examiner la distance à $0$ et la distance à un tour complet.

> [!INDICATION]
> Sur l'ensemble ainsi délimité, montrer qu'un minimum est atteint, puis traduire une éventuelle distance géométrique nulle en relation sur les paramètres.

#### Solution

Par périodicité, on peut prendre $s,t$ dans $[0,L]$. Sur ce carré la condition $|s-t+nL|\ge\alpha$ pour tout $n\in\mathbb Z$ équivaut à $\alpha\le |s-t|\le L-\alpha$. L'ensemble de ces couples est compact et non vide puisque $\alpha<L/2$. La fonction continue $(s,t)\mapsto |g(s)-g(t)|$ y atteint son minimum. Toute annulation impliquerait $s-t\in L\mathbb Z$, ce que les bornes sur $|s-t|$ excluent. **Ainsi $\beta>0$.**

> [!METHODE]
> L'écart entre deux paramètres d'une courbe périodique se mesure sur un tour. Deux paramètres voisins de $0$ et de $L$ peuvent être proches modulo $L$. Les deux bornes sur $|s-t|$ expriment la séparation géométriquement pertinente. La compacité et l'injectivité modulo $L$ transforment cette séparation des paramètres en une séparation des points du plan.

### Q5

> [!INDICATION]
> Partir d'un point commun supposé. La distance $\varepsilon$ est trop petite pour que les paramètres satisfassent la condition de Q4.

> [!INDICATION]
> Après réduction de l'écart des paramètres modulo $L$, diviser par $g'(t)$. Comparer le déplacement, purement imaginaire, à l'approximation par l'écart réel des paramètres.

#### Solution

Pour $\sigma\in\{-1,1\}$ et $0<\varepsilon<\beta$, notons $\Gamma_\varepsilon^\sigma$ l'image du paramétrage suivant.

$g_\varepsilon^\sigma(t)=g(t)+\sigma i\varepsilon g'(t).$

Supposons $g(s)=g_\varepsilon^\sigma(t)$. Comme $|g(s)-g(t)|=\varepsilon$, Q4 assure l'existence d'un $n\in\mathbb Z$ tel que $h=s-t+nL$ vérifie $|h|<\alpha$. Par périodicité, $g(s)=g(t+h)$. On a $h\ne0$ puisque $\varepsilon>0$. Q3.b et $|g'(t)|=1$ impliquent

$$|\sigma i\varepsilon-h|<K|h|.$$

Or $|\sigma i\varepsilon-h|=\sqrt{\varepsilon^2+h^2}\ge |h|$, ce qui contredit $K<1$. **Les intersections $\Gamma_\varepsilon^+\cap\Gamma$ et $\Gamma_\varepsilon^-\cap\Gamma$ sont toutes deux vides.**

> [!METHODE]
> Q4 écarte les rencontres entre points éloignés en paramètre. Q3.b contrôle les rencontres entre points proches. Dans le repère tangent, le terme principal $h$ est réel et le déplacement normal est imaginaire. Leur différence a un module au moins égal à $|h|$, tandis que le reste est plus petit.

### Q6

> [!INDICATION]
> Choisir un point de $\Gamma$ à distance minimale de $z$. Pourquoi le segment qui s'en approche depuis $z$ reste-t-il dans le complémentaire avant d'atteindre ce point ?

> [!INDICATION]
> La droite trouvée en Q2 est une normale. Combiner un déplacement le long de cette normale et un parcours à décalage normal fixé en utilisant Q5.

#### Solution

Pour $z\in\mathbb C\setminus\Gamma$, soit $p=g(t)$ un point de $\Gamma$ à distance minimale $d=|z-p|>0$ de $z$, obtenu par compacité. Par le calcul de Q2, $z-p$ est orthogonal à $g'(t)$, d'où, pour un signe $\sigma\in\{-1,1\}$,

$$z=p+\sigma id\,g'(t).$$

Le segment joignant $z$ à $p$, privé de $p$, est dans le complémentaire. En effet, chacun de ses points est à distance strictement inférieure à $d$ de $z$. Posons $r=\min(d,\varepsilon)$ et joignons $z$ au point $p+\sigma irg'(t)$ sur ce segment. On rejoint ensuite $g_\varepsilon^\sigma(t)$ en faisant varier le rayon de $r$ à $\varepsilon$, ce qui reste dans le complémentaire par Q5 appliquée à chaque rayon de $[r,\varepsilon]$. Enfin, le chemin $u\mapsto g_\varepsilon^\sigma((1-u)t)$, pour $u\in[0,1]$, va de $g_\varepsilon^\sigma(t)$ à $z^\sigma$ dans le complémentaire, encore par Q5. **La concaténation donne l'arc demandé.**

> [!PIEGE]
> La minimalité de $|z-p|$ certifie que le segment d'approche est libre jusqu'à $p$. Elle apporte une information supplémentaire par rapport à la seule orthogonalité. Le raccord se fait à rayon strictement positif, ce qui garde chaque point de l'arc dans le complémentaire.

> [!METHODE]
> Pour suivre le tracé décalé, sa continuité suffit. Le paramétrage fournit directement l'arc du point de raccord au point repère, même si certains points de l'arc sont parcourus plusieurs fois.

## III

**Rappel de cours.** Si un nombre complexe non nul se déplace le long d'un chemin, un argument continu peut évoluer au-delà d'un intervalle de longueur $2\pi$. Pour un trajet fermé, la variation totale est un multiple entier de $2\pi$. Dans cette partie, on construit l'argument sur un intervalle, puis on étudie comment la variation totale dépend du point autour duquel on l'observe.

Dans Q7 à Q10, on suit le raisonnement par l'absurde du sujet. On suppose qu'un arc $\gamma$ dans $\mathbb C\setminus\Gamma$ vérifie $\gamma(0)=z^+$ et $\gamma(1)=z^-$.

### Q7

> [!INDICATION]
> Dériver l'identité $h\overline h=1$ pour déterminer la partie réelle de $h'/h$.

> [!INDICATION]
> Si $h=e^{ik}$, exprimer $k'$ en fonction de $h$. Après intégration, vérifier l'équation en dérivant $he^{-ik}$.

#### Solution

En dérivant $h\overline h=1$, on obtient $\operatorname{Re}(h'\overline h)=0$. Comme $1/h=\overline h$, le quotient $h'/h$ est imaginaire pur. On pose

$$\boxed{k(t)=a-i\int_0^t\frac{h'(u)}{h(u)}\,\mathrm du.}$$

Cette fonction est réelle, de classe $\mathcal C^1$, et $k(0)=a$. La dérivée de $h e^{-ik}$ est nulle puisque $ik'=h'/h$. Sa valeur en $0$ est $1$, donc $h=e^{ik}$. Si $\widetilde k$ est une autre solution, $\widetilde k-k$ est continue et à valeurs dans $2\pi\mathbb Z$. Elle est constante sur $[0,L]$ et nulle en $0$. **La solution est unique.**

> [!METHODE]
> Le quotient $h'/h$ est une dérivée logarithmique. Ici, son intégrale construit l'argument après fixation d'une valeur au départ. L'unicité utilise que deux arguments d'un même nombre diffèrent d'un multiple de $2\pi$, et que ce multiple reste constant si les deux arguments évoluent continûment.

### Q8

> [!INDICATION]
> Écrire $h_s$ comme le quotient d'un nombre complexe non nul par son module. Calculer le quotient de la dérivée par la fonction.

> [!INDICATION]
> Sur une période, regarder la contribution du logarithme du module. Pour les deux extrémités, faire attention au signe du déplacement normal lorsqu'on soustrait le point $\gamma(s)$.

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

Le choix continu de $a_s$ annoncé dans l'énoncé se justifie par l'uniforme continuité de $s\mapsto h_s(0)$. On subdivise $[0,1]$ en segments assez courts pour que, sur chacun, le quotient de $h_s(0)$ par sa valeur à l'extrémité gauche soit dans le demi-plan de partie réelle positive. L'argument de ce quotient s'obtient par l'arctangente du rapport des parties imaginaire et réelle. En l'ajoutant à l'argument déjà choisi à l'extrémité gauche, on prolonge ce choix continûment. Dans le calcul de $n_s$, la valeur initiale s'élimine.

> [!METHODE]
> En divisant par $2\pi$, on obtient l'indice de la courbe orientée autour de $z$. L'intégrale sur un tour élimine la variation du logarithme du module et conserve la variation de l'argument. La fermeture de la courbe explique ensuite la valeur entière de l'indice.

### Q9

> [!INDICATION]
> Pour a), Q4 s'applique sur le premier intervalle. Sur le second, centrer et tourner la courbe pour que son point de référence soit $0$ et sa tangente dirigée par $1$.

> [!INDICATION]
> Après avoir réduit les deux fractions au même dénominateur, dilater la variable autour de $0$ à l'échelle de $\varepsilon$. Utiliser Q3.b pour contrôler les deux facteurs du dénominateur, y compris quand l'intervalle dilaté s'agrandit.

> [!INDICATION]
> Pour b), recoller les deux intervalles par périodicité. La variation d'argument se calcule pour chaque point du complémentaire. Comment sa quantification permet-elle de passer d'une limite à une valeur pour tout rayon admissible ?

#### Solution

**a)** Notons $D_\varepsilon$ l'intégrande commun aux deux expressions du sujet,

$$D_\varepsilon(u)=\frac{g'(u)}{g(u)-g(0)-i\varepsilon g'(0)}-\frac{g'(u)}{g(u)-g(0)+i\varepsilon g'(0)}.$$

Pour $u\in[\alpha,L-\alpha]$, Q4 donne $|g(u)-g(0)|\ge\beta$. Après réduction au même dénominateur, le numérateur de $D_\varepsilon$ est de module $2\varepsilon$ et chacun des deux facteurs du dénominateur est de module au moins $\beta-\varepsilon$. La convergence vers zéro est uniforme sur ce segment, d'où

$$\boxed{\lim_{\varepsilon\to0^+}\int_\alpha^{L-\alpha}D_\varepsilon(u)\,\mathrm du=0.}$$

Pour le second segment, posons $w(u)=(g(u)-g(0))/g'(0)$. Alors $w(0)=0$, $w'(0)=1$ et $|w'|=1$. Par Q3.b, prolongée aux bornes par continuité, $|w(u)-u|\le K|u|$ sur $[-\alpha,\alpha]$. On en déduit

$$|w(u)\pm i\varepsilon|\ge (1-K)\sqrt{u^2+\varepsilon^2}.$$

La substitution cible la zone où la partie linéaire $u$ est du même ordre que $\varepsilon$. Pour obtenir une borne uniforme dans cette zone, comparer $w(u)\pm i\varepsilon$ à $u\pm i\varepsilon$. L'erreur est au plus $K|u|$, donc au plus $K$ fois le module du modèle $\sqrt{u^2+\varepsilon^2}$.

En faisant le changement de variable $u=\varepsilon v$, on obtient

$$\int_{-\alpha}^{\alpha}D_\varepsilon(u)\,\mathrm du=\int_{-\alpha/\varepsilon}^{\alpha/\varepsilon}B_\varepsilon(v)\,\mathrm dv$$

où

$$B_\varepsilon(v)=\frac{2i\,w'(\varepsilon v)}{\bigl(w(\varepsilon v)/\varepsilon-i\bigr)\bigl(w(\varepsilon v)/\varepsilon+i\bigr)}.$$

Sur cet intervalle, on a

$$|B_\varepsilon(v)|\le\frac{2}{(1-K)^2(1+v^2)}.$$

Sur chaque segment fixe $[-A,A]$, la continuité de $w'$ donne $w'(\varepsilon v)\to1$ uniformément. De plus, $w(\varepsilon v)/\varepsilon\to v$ uniformément car l'erreur y est majorée par $A\sup_{|u|\le\varepsilon A}|w'(u)-1|$. Ainsi $B_\varepsilon$ converge uniformément sur ce segment vers $2i/(1+v^2)$. Par la borne précédente, pour $A\ge1$, les intégrales sur les parties où $|v|>A$ sont majorées en module par $4/((1-K)^2 A)$, indépendamment de $\varepsilon$. Le même contrôle des queues vaut pour l'intégrande limite. On fait tendre $\varepsilon$ vers zéro à $A$ fixé, puis $A$ vers l'infini. La primitive $\arctan$ donne

$$\boxed{\lim_{\varepsilon\to0^+}\int_{-\alpha}^{\alpha}D_\varepsilon(u)\,\mathrm du=2i\pi.}$$

Pour rendre le passage à la limite explicite, on choisit d'abord $A$ assez grand pour rendre petites les deux queues du majorant. On prend ensuite $\varepsilon$ assez petit pour que $[-A,A]$ soit tout entier dans l'intervalle dilaté et que la convergence uniforme y contrôle l'erreur d'intégration.

**b)** L'intégrande $D_\varepsilon$ est $L$-périodique. Son intégrale sur $[0,L]$ est donc la somme des deux intégrales de a), par translation de $[L-\alpha,L]$ sur $[-\alpha,0]$.

Pour $\eta\in]0,\beta[$, posons $z_\eta^\pm=g(0)\pm i\eta g'(0)$ et $J(\eta)=N(z_\eta^+)-N(z_\eta^-)$. Ces arguments de $N$ sont dans le complémentaire par Q5. Sur chaque sous-segment compact de $]0,\beta[$, les dénominateurs des intégrandes définissant $J$ sont continus et leurs modules ont un minimum strictement positif sur le produit avec $[0,L]$. La fonction $J$ est donc continue. Comme elle est à valeurs dans $2\pi\mathbb Z$, elle est constante sur $]0,\beta[$. D'après Q8 et a),

$$\lim_{\eta\to0^+}J(\eta)=2\pi.$$

Puisque $n_0-n_1=J(\varepsilon)$, **la valeur cherchée est $2\pi$ pour tout $\varepsilon\in]0,\beta[$.**

> [!PIEGE]
> Une limite quand le rayon tend vers zéro ne donne pas à elle seule la valeur au rayon choisi dans l'énoncé. La continuité sur tout $]0,\beta[$ et les valeurs dans $2\pi\mathbb Z$ sont nécessaires pour obtenir la même valeur à chaque rayon.

> [!METHODE]
> Pour contrôler le signe, on peut tester les conventions sur $g(t)=e^{it}$. En $t=0$, la multiplication de $g'(0)$ par $i$ pointe vers le centre. Le point $z^+$ est donc à l'intérieur de ce cercle pour $\varepsilon$ assez petit. Le sens du parcours compte puisque renverser le paramètre échange les deux points repères et change le signe de chaque variation d'argument.

### Q10

> [!INDICATION]
> Dans la formule de Q8, chercher un minorant positif des modules des dénominateurs valable pour tous $s$ et $t$. Combiner la continuité obtenue et le fait que la courbe se referme.

#### Solution

Le module de $g(t)-\gamma(s)$ est continu et strictement positif sur le compact $[0,1]\times[0,L]$. Il y est donc minoré par une constante strictement positive. Par continuité de l'intégrale de Q8, la fonction $s\mapsto n_s$ est continue. Elle est à valeurs dans $2\pi\mathbb Z$, donc constante sur $[0,1]$. Cela impose $n_0=n_1$, en contradiction avec Q9.b. **Il n'existe aucun arc dans $\mathbb C\setminus\Gamma$ de $z^+$ à $z^-$.**

> [!METHODE]
> Une fonction réelle continue sur un intervalle et à valeurs dans un ensemble discret est constante, par le théorème des valeurs intermédiaires. Ici, $\gamma$ est seulement continue. La dérivée dans l'intégrale porte sur le paramétrage de la courbe, et la continuité de l'intégrale suffit pour suivre la variation d'argument le long de $\gamma$.

### Q11

> [!INDICATION]
> Pour a), exprimer Q6 et Q10 en termes d'appartenance aux composantes connexes par arcs.

> [!INDICATION]
> Pour b), enfermer $\Gamma$ dans un disque et relier deux points quelconques de l'extérieur sans pénétrer dans le disque.

#### Solution

**a)** Par Q6, chaque composante connexe par arcs du complémentaire contient $z^+$ ou $z^-$. Par Q10, ces deux points appartiennent à des composantes distinctes. **Le complémentaire possède exactement deux composantes connexes par arcs.**

**b)** Comme $\Gamma$ est compacte, elle est contenue dans un disque fermé de rayon $R$ centré en $0$. L'extérieur de ce disque est connexe par arcs. En effet, on peut relier deux points de cet extérieur en les joignant radialement à un même cercle de rayon supérieur ou égal à leurs deux modules, puis en suivant un arc de cercle. Cet extérieur est donc inclus dans une seule composante du complémentaire, qui est non bornée. L'autre composante est entièrement contenue dans le disque fermé. **Il y a exactement une composante bornée.**

> [!METHODE]
> Le dénombrement comporte deux étapes. On prouve d'abord que tout point rejoint un représentant pour obtenir une borne supérieure. On distingue ensuite les représentants pour atteindre cette borne. Pour la question de bornitude, l'extérieur d'un disque concentre tous les points de module assez grand dans une même composante.

## Bilan

**Méthodes à retenir**

- Q1 montre comment transformer une longueur intégrée en paramètre et déterminer une période minimale à partir d'une relation de translation.
- Q3 à Q5 donnent un exemple de preuve qui traite séparément les écarts de paramètres proches et éloignés. L'estimation locale vient de la dérivée, la séparation à distance vient de la compacité.
- Q7 à Q10 construisent un invariant entier à partir d'une intégrale et le comparent en deux points. Le changement d'échelle de Q9 sert aussi dans les problèmes de concentration d'intégrales.

**Prérequis à revoir**

Travailler l'inversion d'une fonction à dérivée strictement positive, le produit scalaire en notation complexe, les bornes uniformes sur un compact et les intégrales dépendant d'un paramètre. Pour Q9, savoir utiliser $\arctan$ comme primitive de $1/(1+v^2)$ et contrôler les queues de cette intégrale.

**Questions classiques à refaire**

Reprendre Q2 en traitant d'emblée le cas d'une distance constante. Refaire Q7 en contrôlant l'argument initial, puis Q9.a en rédigeant séparément la convergence sur un segment fixe et la borne uniforme sur les queues. Dans Q10, repérer exactement où intervient la compacité de $[0,1]\times[0,L]$.
