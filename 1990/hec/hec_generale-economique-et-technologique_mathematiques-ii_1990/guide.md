# HEC Générale, économique et technologique — Mathématiques II 1990 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures du 4 mai 1990 pose une question de coût : **où évaluer une fonction croissante pour localiser son zéro ?** La continuité de $\varphi$ et les signes opposés de $\varphi(a)$ et $\varphi(b)$ donnent un zéro intérieur par le théorème des valeurs intermédiaires. La stricte croissance le rend unique et, surtout, permet de traduire un résultat d’évaluation en information de position :
$$\varphi(x)\ge0\quad\Longleftrightarrow\quad w\le x.$$

- **Partie I.** L’étude d’une fonction réelle classera les coûts asymptotiques de plusieurs algorithmes. La difficulté de calcul tient au point $x=1$, qu’il faut traiter à part.
- **Partie II.** Une recherche dans des boîtes donne un modèle de coût discret. Cette partie courte est accessible indépendamment des calculs de dérivées.
- **Partie III.** La précision est imposée. On distingue le nombre d’étapes, déterministe, du nombre d’évaluations dans une étape, aléatoire.
- **Partie IV.** Le budget est imposé. Le nombre d’étapes est encore déterministe, mais c’est maintenant la largeur finale qui est aléatoire. Cette partie est indépendante des précédentes.
- **Dernier feuillet.** La précision est écrite $(b-a)/m$ : on peut comparer les coûts exacts pour de petits entiers, puis faire tendre $m$ vers l’infini.

**Gestion du temps.** Commencer par assurer les limites de I, la loi de II et les formules de largeur. Si la factorisation de I bloque, il reste possible de faire les calculs de probabilités de III et toute la partie IV. Réserver du temps pour justifier l’indépendance en IV : elle ne découle pas de la seule égalité des lois.

Dans les deux corrigés, les repères locaux du sujet figurent au début des solutions. On note $L_0=b-a$ la largeur initiale.

## Partie I — Étude d’une fonction

On cherche à comparer les valeurs de $f$ aux entiers $p\ge2$. Il n’est pas nécessaire de résoudre explicitement l’équation qui détermine le minimum : il suffira de situer ce minimum par rapport à $2$.

### Q1
> [!INDICATION]
> Distinguer les points où le quotient est défini du point où une valeur spéciale a été donnée. En ce dernier point, reconnaître le taux d’accroissement du logarithme.

#### Solution

**I.1.a.** Le produit $x\ln x$ ne s’annule sur $]0,+\infty[$ qu’en $1$. Ailleurs, le quotient de l’énoncé est continu. Pour étudier le raccord en $1$, écrivons
$$f(x)=\frac{x+2}{x}\,\frac{x-1}{\ln x}.$$
La première fraction tend vers $3$. Puisque $\ln'(1)=1$, la seconde tend vers $1$. Le produit tend vers la valeur prescrite $f(1)=3$ : **le raccord est continu**.

### Q2
> [!INDICATION]
> Déterminer le signe du dénominateur en plus de sa limite. Il n’y a pas d’indétermination si le numérateur a une limite non nulle.

#### Solution

**I.1.b.** En $0^+$, le produit $(x+2)(x-1)$ tend vers $-2$. Par croissance comparée, $x\ln x\to0$, et ce produit est négatif pour $0<x<1$. Le quotient est donc positif et de module arbitrairement grand :
$$\boxed{\lim_{x\to0^+}f(x)=+\infty}$$

### Q3
> [!INDICATION]
> À l’infini, remplacer le polynôme du numérateur par son terme dominant.

#### Solution

**I.1.c.** Le numérateur est $x^2+x-2$, équivalent à $x^2$. Après division par $x\ln x$, on obtient $f(x)\sim x/\ln x$. Le logarithme croît moins vite que $x$, d’où
$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q4
> [!INDICATION]
> Chercher dans $f(1+s)$ le coefficient de $s$, et non plus seulement le terme constant.

> [!INDICATION]
> Le dénominateur contient un facteur qui s’annule à l’ordre un. Prévoir un terme de plus dans le développement de $\ln(1+s)$ avant de simplifier.

#### Solution

**I.2.** Écrivons le numérateur $(3+s)s$ et utilisons
$$\ln(1+s)=s-\tfrac12s^2+o(s^2).$$
Après multiplication par $1+s$, le dénominateur vaut $s+s^2/2+o(s^2)$. Pour $s\ne0$, on simplifie par $s$ puis on développe l’inverse :
$$\begin{aligned}
f(1+s)&=(3+s)\big(1-\tfrac12s+o(s)\big)\\
&=3-\tfrac12s+o(s).
\end{aligned}$$
La différence avec $f(1)$, divisée par $s$, admet donc une limite. **La dérivée existe et $f'(1)=-1/2$.**

> [!PIEGE]
> L’équivalent $\ln(1+s)\sim s$ suffisait pour la continuité. Il ne fournit pas le coefficient du terme linéaire après division.

### Q5
> [!INDICATION]
> Simplifier d’abord le numérateur par le facteur $x$ du dénominateur. Après dérivation, isoler les facteurs dont le signe est connu.

#### Solution

**I.3.a.** Pour $x\ne1$, on dérive le quotient de $x+1-2/x$ par $\ln x$. La règle du quotient donne
$$f'(x)=\frac{(1+2/x^2)\ln x-(x+1-2/x)/x}{(\ln x)^2}.$$
En multipliant numérateur et dénominateur par $x^2$, on peut factoriser le coefficient de $\ln x$ :
$$f'(x)=\frac{x^2+2}{x^2(\ln x)^2}\left(\ln x-\frac{x^2+x-2}{x^2+2}\right).$$
Le premier facteur est strictement positif. Ainsi **la fonction dont il faut étudier le signe est**
$$\boxed{g(x)=\ln x-\frac{x^2+x-2}{x^2+2}}$$

### Q6
> [!INDICATION]
> Dériver séparément le logarithme et la fraction. Garder le carré du dénominateur factorisé pour en lire le signe.

#### Solution

**I.3.b.** Pour la fraction rationnelle, le numérateur de la dérivée se calcule ainsi :
$$(2x+1)(x^2+2)-2x(x^2+x-2)=-x^2+8x+2.$$
Il reste à soustraire cette dérivée à $1/x$. On trouve
$$\begin{aligned}
g'(x)&=\frac{(x^2+2)^2-x(-x^2+8x+2)}{x(x^2+2)^2}\\
&=\frac{x^4+x^3-4x^2-2x+4}{x(x^2+2)^2}.
\end{aligned}$$
Pour tout $x>0$, y compris $x=1$, le dénominateur est positif. **Le polynôme du numérateur, noté $h$, donne le signe de $g'$.**

### Q7
> [!INDICATION]
> Utiliser les deux racines données en une fois, puis identifier le quotient, de degré deux.

#### Solution

**I.3.c.** Les facteurs issus de $1$ et de $-2$ ont pour produit $(x-1)(x+2)=x^2+x-2$. On vérifie par division ou multiplication que
$$h(x)=(x^2+x-2)(x^2-2).$$
La différence de deux carrés donne la décomposition complète :
$$\boxed{h(x)=(x-1)(x+2)(x-\sqrt{2})(x+\sqrt{2})}$$

### Q8
> [!INDICATION]
> Pour le tableau sur le domaine de $g$, écarter les racines négatives de $h$. Ne pas oublier les limites aux deux bornes ouvertes.

#### Solution

**I.4.a.** Sur $x>0$, les facteurs $x+2$ et $x+\sqrt{2}$ sont positifs. Le produit des deux autres est positif avant $1$, négatif de $1$ à $\sqrt{2}$, puis positif. Pour les limites, la fraction rationnelle de $g$ reste bornée aux deux extrémités ; c’est donc $\ln x$ qui décide. Enfin, $g(1)=0$ et, pour $x=\sqrt{2}$, la fraction vaut $\sqrt{2}/4$.

| $x$ | $0^+$ | | $1$ | | $\sqrt{2}$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $g(x)$ | $-\infty$ | $\nearrow$ | $0$ | $\searrow$ | $\frac12\ln 2-\frac{\sqrt{2}}4$ | $\nearrow$ | $+\infty$ |

On sait déjà, sans valeur approchée du logarithme, que le minimum local est strictement négatif : $g$ y est arrivée en décroissant strictement depuis la valeur $0$.

### Q9
> [!INDICATION]
> Compter les zéros sur chaque intervalle de monotonie, puis tester la borne supérieure proposée pour le second zéro.

> [!INDICATION]
> Pour une comparaison exacte au point $2$, on peut comparer $\ln x$ et $2(x-1)/(x+1)$ sur $[1,2]$ en dérivant leur différence.

#### Solution

**I.4.b.** Avant $1$, $g$ croît strictement jusqu’à $0$ et n’atteint donc pas $0$ plus tôt. De $1$ à $\sqrt{2}$, elle devient strictement négative. Enfin elle croît strictement de $g(\sqrt{2})<0$ à $+\infty$. Sur ce dernier intervalle, continuité et stricte monotonie donnent exactement une racine $t$.

Pour resserrer l’encadrement, on calcule $g(2)=\ln 2-2/3$. La fonction auxiliaire
$$D(x)=\ln x-\frac{2(x-1)}{x+1}$$
est nulle en $1$ et a pour dérivée $(x-1)^2/[x(x+1)^2]$. Elle est strictement croissante entre $1$ et $2$, si bien que $g(2)=D(2)>0$. Le changement de signe a donc lieu **strictement entre $\sqrt{2}$ et $2$**.

### Q10
> [!INDICATION]
> Reporter le signe de $g$ sur la dérivée de $f$ seulement là où la formule de dérivation du quotient est valable.

> [!INDICATION]
> Pour l’ordonnée du minimum, remplacer $\ln t$ à l’aide de l’équation qui définit $t$.

#### Solution

**I.5.a.** Hors de $1$, $g$ est négative avant $t$ et positive après $t$. Cela donne le même signe pour $f'$. Au point écarté, I.2 donne directement $f'(1)=-1/2$. Il n’y a donc aucune interruption dans la décroissance de $f$ en traversant $1$.

Comme $t>1$, on peut utiliser $(t+2)(t-1)=(t^2+2)\ln t$ dans la formule de $f$. Après simplification, $f(t)=t+2/t$.

| $x$ | $0^+$ | | $1$ | | $t$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $-1/2$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $3$ | $\searrow$ | $t+2/t$ | $\nearrow$ | $+\infty$ |

> [!PIEGE]
> Le zéro $1$ de $g$ ne donne pas une tangente horizontale à la courbe de $f$ : le facteur par lequel on multiplie $g$ dans I.3.a n’est pas défini en $1$.

### Q11
> [!INDICATION]
> Placer d’abord l’asymptote, le point de raccord et le minimum. Pour orienter la branche de droite, comparer $f(x)$ à $x$.

#### Solution

**I.5.b.** Le tracé ne comporte qu’une courbe continue, située dans le demi-plan $x>0$. Voici comment la tracer sans résoudre numériquement $g(t)=0$ :

1. Au voisinage de l’axe $x=0$, faire descendre la courbe depuis $+\infty$ ; cet axe est son asymptote verticale.
2. La faire passer par $(1,3)$ avec la tangente oblique $y=3-(x-1)/2$.
3. Entre les abscisses $\sqrt{2}$ et $2$, placer le point le plus bas, $(t,t+2/t)$, à tangente horizontale.
4. Repartir en croissant. Comme $f(x)\sim x/\ln x$, la hauteur tend vers $+\infty$, mais $f(x)/x\to0$ : la branche a la direction horizontale, **sans asymptote horizontale**.

### Q12
> [!INDICATION]
> Repérer sur quelle branche du tableau précédent se trouvent tous les entiers considérés.

#### Solution

**I.6.** L’expression de $c_p$ est exactement celle de $f(x)$ évaluée en $p$. Or le minimum est atteint avant $2$, et $f$ est strictement croissante ensuite. Pour tout entier $p\ge2$, on a donc $f(p+1)>f(p)$. **Le plus petit des $c_p$ est $c_2=2/\ln 2$.**

## Partie II — Étude d’une variable aléatoire

L’élément important n’est pas seulement le support de la loi, mais le poids double de sa dernière valeur. **Rappel de cours :** l’espérance est une moyenne pondérée, et la variance se calcule par $\mathbb E(Z^2)-\mathbb E(Z)^2$.

### Q13
> [!INDICATION]
> Pour utiliser la somme des premiers entiers, compter une fois toutes les valeurs du support puis ajouter ce qui manque pour la dernière.

#### Solution

**II.1.a.** Les valeurs $1,\ldots,p-2$ ont chacune la probabilité $1/p$. La valeur $p-1$ a la probabilité $2/p$. Avec le même dénominateur $p$ partout, on obtient
$$\begin{aligned}
\mathbb E(Z)&=\frac{1}{p}\left(\sum_{j=1}^{p-1}j+(p-1)\right)\\
&=\frac{(p-1)(p+2)}{2p}.
\end{aligned}$$
Nous noterons ce coût moyen $\mu_p$. La forme $\mu_p=(p+1)/2-1/p$ sera utile pour comparer deux entiers successifs.

### Q14
> [!INDICATION]
> Reprendre la même décomposition des poids, mais cette fois pour la variable $Z^2$. N’élever au carré ni les probabilités ni leur dénominateur.

#### Solution

**II.1.b.** On compte une somme de carrés et une copie supplémentaire du dernier carré. La formule pour $\sum_{j=1}^{p-1}j^2$ donne
$$\mathbb E(Z^2)=\frac{(p-1)p(2p-1)/6+(p-1)^2}{p}.$$
On soustrait maintenant le carré de l’espérance. En mettant $(p-1)/(12p^2)$ en facteur, il reste le polynôme $p^3+p^2-12p+12$, divisible par $p-2$. Ainsi,
$$\boxed{\operatorname{Var}(Z)=\frac{(p-1)(p-2)(p^2+3p-6)}{12p^2}}$$
**Contrôle :** pour $p=2$, la loi donne toute la masse à $1$. On trouve bien $\mathbb E(Z)=1$ et $\operatorname{Var}(Z)=0$.

### Q15
> [!INDICATION]
> Établir la correspondance « numéro de boîte contenant l’objet → nombre de boîtes ouvertes ». Examiner séparément les deux derniers numéros.

#### Solution

**II.2.** Appelons $J$ le numéro recherché. Si $J\le p-1$, on s’arrête à la découverte de l’objet, après $J$ ouvertures. Si $J=p$, les $p-1$ premières boîtes sont vides ; cela suffit pour localiser l’objet, qui se trouve nécessairement dans la seule boîte fermée. Par conséquent,
$$Y=\min(J,p-1).$$
Pour $1\le j\le p-2$, une seule position de l’objet donne le coût $j$, donc sa probabilité est $1/p$. Pour le coût $p-1$, il y a les deux positions $p-1$ et $p$, d’où la probabilité $2/p$. C’est précisément la loi de $Z$, avec **$\mu_p$ boîtes ouvertes en moyenne**.

> [!METHODE]
> Pour trouver la loi d’un coût, énumérer les situations initiales donnant le même coût. La situation initiale peut être équiprobable sans que le coût le soit.

## Partie III — Étude d’un premier type d’algorithme

Une étape de $A_p$ découpe l’intervalle en $p$ morceaux égaux. Il y a deux comptages distincts : combien d’étapes produisent la largeur désirée, et combien de tests permettent de choisir un morceau dans une étape ?

### Q16
> [!INDICATION]
> Nommer tous les points de la grille, y compris les deux extrémités qui ne sont pas testées.

> [!INDICATION]
> Si un test est positif ou nul, chercher ce qui garantit la borne à sa gauche. Si aucun ne l’est, utiliser l’extrémité droite de l’intervalle initial.

#### Solution

**III.1.** Posons $x_j=u+j(v-u)/p$. En particulier, $x_0=u$ et $x_p=v$. Le test en $x_k$ indique si $w$ est à gauche de ce point, au sens large.

- **Premier test positif ou nul en $x_k$.** On sait que $w\le x_k$. Si $k>1$, le résultat négatif en $x_{k-1}$ garantit $x_{k-1}<w$. Si $k=1$, on connaît déjà $u\le w$. Le morceau retenu $[x_{k-1},x_k]$ contient donc le zéro.
- **Aucun test positif ou nul.** Le dernier test effectué est en $x_{p-1}$ et donne $x_{p-1}<w$. On sait par ailleurs $w\le x_p$. Il reste exactement le dernier morceau.

Les bornes de sortie sont deux points consécutifs de la grille. Elles satisfont donc à la fois l’inclusion de l’encadrement et la formule exacte de largeur :
$$\boxed{u\le u'\le w\le v'\le v}$$
$$\boxed{v'-u'=(v-u)/p}$$
Lorsque $u<w$ au départ, la borne gauche reste strictement inférieure à $w$, même si un test vaut exactement zéro : ce point de test devient alors la borne droite.

### Q17
> [!INDICATION]
> Écrire la relation entre les largeurs de deux étapes consécutives. Quelle suite reconnaît-on ?

#### Solution

**III.2.a.** La largeur $L_i=b_i-a_i$ vérifie $L_i=L_{i-1}/p$ pour toute étape exécutée. Ainsi, par récurrence,
$$\boxed{L_i=(b-a)p^{-i}}$$
Ce résultat ne dépend pas de la position de $w$ dans le morceau : il s’agit d’une largeur certaine, et non d’une largeur moyenne.

### Q18
> [!INDICATION]
> Résoudre l’inégalité d’arrêt pour l’indice réel, puis prendre le premier entier qui la vérifie. Tester mentalement le cas où le seuil calculé est déjà entier.

#### Solution

**III.2.b.** Après simplification par $b-a>0$, on demande $p^{-i}<\varepsilon$. En prenant le logarithme, puis en divisant par $\ln p>0$, on obtient $i>-\ln\varepsilon/\ln p$. Pour tout réel $s$, l’entier immédiatement supérieur **au sens strict** est $\lfloor s\rfloor+1$. D’où
$$\boxed{n=\left\lfloor 1-\frac{\ln\varepsilon}{\ln p}\right\rfloor}$$

> [!PIEGE]
> Avec $p=2$ et $\varepsilon=1/4$, deux divisions produisent exactement le quart de la largeur initiale. Il faut une troisième division. Le plafond du seuil logarithmique donnerait ici une étape de trop peu.

### Q19
> [!INDICATION]
> À partir de la deuxième étape, l’intervalle est lui-même aléatoire. Fixer d’abord une histoire précise de morceaux retenus.

> [!INDICATION]
> Sous une loi uniforme, la probabilité conditionnelle d’un sous-intervalle dans un intervalle connu se lit comme un rapport de longueurs.

#### Solution

**III.3.a.** Soit $I$ un intervalle obtenu après une suite fixée de $i-1$ décisions, avec $I=[a,b]$ pour $i=1$. Cette histoire correspond à l’événement $w\in I$, aux points de découpage près, qui ont probabilité nulle. Pour tout morceau $J$ de $I$, l’uniformité initiale entraîne
$$\mathbb P(w\in J\mid w\in I)=\frac{\operatorname{longueur}(J)}{\operatorname{longueur}(I)}.$$
En particulier, chacun des $p$ nouveaux morceaux a la probabilité conditionnelle $1/p$. Le morceau de rang $j$ demande $j$ tests s’il n’est pas le dernier ; le dernier est identifié par élimination après $p-1$ tests. On retrouve donc, pour chaque histoire, **le modèle des boîtes de II.2**. Comme cette loi conditionnelle est toujours la même, c’est aussi la loi de $Y_i$ sans condition.

### Q20
> [!INDICATION]
> Le nombre d’étapes est connu avant de commencer. Quelle propriété permet de calculer l’espérance d’une somme sans calculer sa loi ?

#### Solution

**III.3.b.** À chaque rang $i$, le nombre moyen d’évaluations est $\mu_p$. La variable $V_p(\varepsilon)$ compte toutes les évaluations, et non pas toutes les étapes. On a donc
$$\begin{aligned}
\overline V_p(\varepsilon)&=\mathbb E\left(\sum_{i=1}^nY_i\right)\\
&=n\mu_p.
\end{aligned}$$
En remplaçant les deux facteurs par leurs valeurs :
$$\boxed{\overline V_p(\varepsilon)=\frac{(p-1)(p+2)}{2p}\left\lfloor1+\frac{\ln(1/\varepsilon)}{\ln p}\right\rfloor}$$

> [!METHODE]
> L’indépendance n’est pas nécessaire pour additionner des espérances. Elle le serait, en général, pour factoriser une espérance de produit.

### Q21
> [!INDICATION]
> Encadrer l’erreur commise en supprimant la partie entière. Comparer cette erreur au nombre d’étapes lorsque la précision devient fine.

#### Solution

**III.3.c.** Écrivons $s=\ln(1/\varepsilon)/\ln p$. Comme $s<1+\lfloor s\rfloor\le s+1$, on a
$$0<\overline V_p(\varepsilon)-\mu_p s\le\mu_p.$$
À $p$ fixé, la borne de droite est constante, alors que $s\to+\infty$. En divisant par $\mu_p s$, on voit que le rapport du coût exact à $\mu_p s$ tend vers $1$. Or
$$\frac{\mu_p}{\ln p}=\frac{(p-1)(p+2)}{2p\ln p}=\frac{c_p}{2}.$$
Ainsi **le coût moyen est équivalent à $(c_p/2)(-\ln\varepsilon)$ lorsque $\varepsilon\to0^+$.**

### Q22
> [!INDICATION]
> Dans le terme principal, isoler ce qui dépend vraiment du choix de $p$. Revenir à l’application finale de la partie I.

#### Solution

**III.3.d.** La quantité $-\ln\varepsilon$ est la même pour tous les algorithmes. Comparer leurs termes principaux revient donc à comparer les $c_p$. Comme cette suite est strictement croissante à partir de $2$, **le choix optimal pour l’approximation est $p=2$**. Le coût approché est alors $\ln(1/\varepsilon)/\ln 2$.

Ce résultat compare des coûts moyens en régime de haute précision. Il ne dit pas que, si l’on garde la partie entière, $p=2$ gagne pour n’importe quel seuil. Le dernier feuillet permet de voir la différence sur des exemples exacts.

## Partie IV — Étude d’un second type d’algorithme

Dans $B_q$, une étape ne coûte qu’une évaluation. En contrepartie, les deux morceaux n’ont pas nécessairement la même longueur. Il faut maintenant suivre à la fois la probabilité d’une branche et son effet sur la largeur.

### Q23
> [!INDICATION]
> Réécrire le barycentre $\gamma$ comme un déplacement à partir de $\alpha$. Calculer les deux distances aux extrémités avant de raisonner sur les signes.

#### Solution

**IV.1.** Notons $L=\beta-\alpha$. On a $\gamma=\alpha+qL$, donc $\gamma-\alpha=qL$ et $\beta-\gamma=(1-q)L$. Les deux distances sont strictement positives.

Si $\varphi(\gamma)\ge0$, le zéro est au plus égal à $\gamma$. L’algorithme conserve $[\alpha,\gamma]$, de largeur $qL$. Si $\varphi(\gamma)<0$, le zéro est strictement à droite de $\gamma$. On conserve alors $[\gamma,\beta]$, de largeur $(1-q)L$. Dans les deux cas, l’intervalle est inclus dans le précédent, contient $w$ et vérifie
$$\boxed{\beta'-\alpha'\le L\max(q,1-q)}$$
Pour le statut de la borne gauche : si $\alpha<w$ à l’entrée, on a bien $\alpha'<w$ à la sortie. C’est un invariant de l’itération initialisée en $a<w$. En revanche, pour un encadrement arbitraire permettant $\alpha=w$, on ne peut garantir que $\alpha'\le w$ ; dans ce cas particulier, l’algorithme conserve précisément $\alpha'=\alpha$.

### Q24
> [!INDICATION]
> Recenser les sorties en distinguant le morceau retenu de la *longueur* du morceau retenu. Deux morceaux distincts peuvent-ils donner la même valeur ?

#### Solution

**IV.2.a.** Chaque branche est possible puisque $0<q<1$ et que $w$ est uniforme. Les deux longueurs que l’on peut observer sont $qL$ et $(1-q)L$. Elles sont distinctes si $q\ne1/2$. Pour $q=1/2$, il reste toujours la moitié de l’intervalle, quelle que soit la branche : **le support de $R_{1/2}$ est le singleton $\{L/2\}$.**

### Q25
> [!INDICATION]
> Pour chacune des valeurs distinctes de la largeur, mesurer la portion de l’intervalle initial qui la produit.

#### Solution

**IV.2.b.** Le test est positif ou nul lorsque $w$ se situe dans $[\alpha,\gamma]$. La probabilité de cet événement est $(\gamma-\alpha)/L=q$. L’autre branche a la probabilité complémentaire $1-q$. On obtient donc, si $q\ne1/2$ :

| Valeur de $R_q$ | $qL$ | $(1-q)L$ |
|---|---:|---:|
| Probabilité | $q$ | $1-q$ |

Pour $q=1/2$, les branches ont encore chacune probabilité $1/2$, mais leurs masses s’additionnent sur la **même** largeur : $\mathbb P(R_{1/2}=L/2)=1$.

### Q26
> [!INDICATION]
> Dans la moyenne, la proportion de chaque morceau intervient de deux manières : lesquelles ?

#### Solution

**IV.2.c.** Le morceau de proportion $q$ est choisi avec probabilité $q$ et donne une largeur $qL$. Sa contribution à la moyenne est donc $q^2L$. La seconde contribution se calcule de la même façon. Il vient
$$\begin{aligned}
\mathbb E(R_q)&=L\big(q^2+(1-q)^2\big)\\
&=(2q^2-2q+1)(\beta-\alpha).
\end{aligned}$$
Pour $q=1/2$, on retrouve la moitié de la largeur de départ. En général, on ne peut pas faire la demi-somme des longueurs : les morceaux les plus longs sont aussi les plus probables.

### Q27
> [!INDICATION]
> Représenter le résultat de l’étape par une constante plus un multiple de l’indicatrice de la branche gauche.

#### Solution

**IV.2.d.** Soit $I$ l’indicatrice de l’événement $w\le\gamma$. Elle suit une loi de Bernoulli de paramètre $q$. Pour $q\ne1/2$, les deux valeurs de la largeur peuvent être regroupées dans la formule
$$R_q=(1-q)L+(2q-1)LI.$$
La constante ne contribue pas à la variance. Le coefficient de $I$ intervient au carré et $\operatorname{Var}(I)=q(1-q)$. Par conséquent,
$$\boxed{\operatorname{Var}(R_q)=q(1-q)(2q-1)^2(\beta-\alpha)^2}$$
Si $q=1/2$, la largeur ne varie pas : **sa variance est nulle**, ce que redonne le facteur $(2q-1)^2$.

### Q28
> [!INDICATION]
> Le point de test dépend des décisions antérieures. Fixer ces décisions et regarder la position relative de $\gamma_i$ dans l’intervalle ainsi déterminé.

#### Solution

**IV.3.a.** Une histoire de $i-1$ décisions fixe un intervalle $I=[\alpha_{i-1},\beta_{i-1}]$. À des bornes de probabilité nulle près, cette histoire signifie exactement que $w$ appartient à $I$, puisqu’à chaque étape on a choisi le morceau contenant $w$. Conditionnellement à cette histoire, $w$ est donc uniforme sur $I$.

L’événement $X_i=1$ signifie $w\le\gamma_i$. Sa probabilité conditionnelle est la longueur de la partie gauche de $I$ divisée par la longueur de $I$, soit $q$. Elle ne dépend pas de l’histoire. La formule des probabilités totales donne alors $\mathbb P(X_i=1)=q$, et **tous les $X_i$ ont la loi de Bernoulli de paramètre $q$**.

### Q29
> [!INDICATION]
> L’égalité des lois marginales ne suffit pas. Calculer la probabilité d’une suite *ordonnée* de décisions, puis compter les suites ayant le même nombre de $1$.

#### Solution

**IV.3.b.** Pour une suite $(e_1,\ldots,e_N)$ de zéros et de uns, multiplions la probabilité de la première décision par les probabilités des décisions suivantes conditionnellement au passé. D’après IV.3.a, chaque $1$ apporte le facteur $q$ et chaque $0$ le facteur $1-q$, quelle que soit sa place. Si la suite contient $k$ fois $1$, sa probabilité est donc
$$q^k(1-q)^{N-k}.$$
Cette factorisation prouve l’indépendance des variables. Pour avoir $S_N=k$, il faut choisir les $k$ places des $1$, ce qui donne $\binom Nk$ suites disjointes. Ainsi
$$\mathbb P(S_N=k)=\binom Nk q^k(1-q)^{N-k}\qquad(0\le k\le N).$$
On reconnaît **la loi binomiale $\mathcal B(N,q)$**.

> [!PIEGE]
> Les intervalles successifs sont emboîtés, et non indépendants. Ce sont les décisions gauche/droite qui sont indépendantes, parce que la proportion conditionnelle reste la même à chaque nœud.

### Q30
> [!INDICATION]
> Dans une suite de décisions, suivre les facteurs multiplicatifs de largeur. L’ordre de ces facteurs importe-t-il ?

> [!INDICATION]
> Avant de transférer les probabilités de la loi binomiale, vérifier si deux nombres différents de branches gauches peuvent produire la même largeur.

#### Solution

**IV.3.c.** Sur $S_N=k$, il y a $k$ branches gauches, de facteur $q$, et $N-k$ branches droites, de facteur $1-q$. La multiplication de ces facteurs donne
$$T_q=L_0q^k(1-q)^{N-k}.$$
Tous les $k$ de $0$ à $N$ sont possibles puisque $q$ et $1-q$ sont non nuls. L’ensemble des valeurs de $T_q$ est donc l’ensemble des nombres ci-dessus.

Pour $q\ne1/2$, quand $k$ augmente d’une unité, la largeur est multipliée par $q/(1-q)$, strictement positif et différent de $1$. Les valeurs sont donc toutes distinctes. Connaître la largeur revient alors à connaître $k$, ce qui donne
$$\boxed{\mathbb P\big(T_q=L_0q^k(1-q)^{N-k}\big)=\binom Nk q^k(1-q)^{N-k}}$$
Pour $q=1/2$, au contraire, **tous les chemins donnent $T_q=L_0/2^N$**. Le nombre de branches gauches reste aléatoire, mais la largeur ne l’est plus.

### Q31
> [!INDICATION]
> Écrire le moment d’ordre $r$ à partir de la loi obtenue. Ne pas oublier le facteur issu de la probabilité, en plus de celui issu de la largeur élevée à la puissance $r$.

> [!INDICATION]
> Reconnaître un développement du binôme. Utiliser le même calcul avec deux valeurs de $r$.

#### Solution

**IV.3.d.** Pour $q\ne1/2$ et $r$ égal à $1$ ou à $2$, on multiplie la puissance $r$ de la largeur associée à $k$ par la probabilité binomiale correspondante. On obtient
$$\begin{aligned}
\mathbb E(T_q^r)
&=L_0^r\sum_{k=0}^N\binom Nk (q^{r+1})^k\big((1-q)^{r+1}\big)^{N-k}\\
&=L_0^r\big(q^{r+1}+(1-q)^{r+1}\big)^N.
\end{aligned}$$
Notons $A=q^2+(1-q)^2$ et $D=q^3+(1-q)^3$. Le calcul avec $r=1$ donne l’espérance ; avec $r=2$, il donne le moment dont on doit retrancher le carré de cette espérance. Finalement,
$$\boxed{\mathbb E(T_q)=(b-a)A^N}$$
$$\boxed{\operatorname{Var}(T_q)=(b-a)^2\big(D^N-A^{2N}\big)}$$
Au milieu de l’intervalle des paramètres, $q=1/2$ donne $A=1/2$ et $D=1/4$. Les deux termes de la variance sont alors égaux. On retrouve l’espérance $(b-a)/2^N$ et la variance nulle, comme le prédit la largeur certaine de IV.3.c.

> [!METHODE]
> Un produit de facteurs indépendants se prête au calcul des moments : ici, le facteur d’une étape a pour moment d’ordre $r$ la quantité $q^{r+1}+(1-q)^{r+1}$. L’indépendance explique aussi pourquoi ce terme se retrouve à la puissance $N$.

### Q32
> [!INDICATION]
> Écarter les opérations qui ne modifient pas l’ordre des valeurs positives. Mettre le polynôme restant sous forme canonique.

#### Solution

**IV.4.** Pour un même $N$, tous les algorithmes effectuent exactement $N$ évaluations. Il faut donc minimiser la **largeur** moyenne, et non le nombre de tests. Dans $L_0 A^N$, le facteur $L_0$ est positif et la puissance $N$ conserve l’ordre. Or
$$q^2+(1-q)^2=\tfrac12+2(q-\tfrac12)^2.$$
Le terme carré est nul uniquement pour $q=1/2$. **La coupe au milieu est l’unique minimiseur dans la famille $B_q$.** Elle a ici un avantage supplémentaire : la valeur minimale de la moyenne, $L_0/2^N$, est obtenue pour chaque position de la racine, sans dispersion autour de cette moyenne.

## Feuillet 5/5 — Reprise de l’algorithme $A_p$ avec la précision $L_0/m$

Ce feuillet reprend le découpage en $p$ morceaux égaux, cette fois avec un entier $m\ge2$ et une largeur demandée **strictement** inférieure à $L_0/m$. On peut lire les premières questions en remplaçant $\varepsilon$ par $1/m$ dans la partie III ; la suite compare notamment un choix de $p$ fixé à un choix de $p$ dépendant de $m$.

### Q33
> [!INDICATION]
> Le changement de précision modifie-t-il une seule étape du découpage, ou seulement le rang auquel on s’arrête ?

#### Solution

**2.a.** Tant que l’on poursuit l’algorithme, l’intervalle retenu est l’un des $p$ morceaux égaux du précédent. À partir de $L_0=b-a$, une étape donne $L_0/p$, puis une autre $L_0/p^2$. La récurrence de rapport $1/p$ donne en général
$$\boxed{b_i-a_i=\frac{b-a}{p^i}}$$

### Q34
> [!INDICATION]
> Comparer les deux dénominateurs positifs $p^i$ et $m$, en faisant attention au sens de l’inégalité.

#### Solution

**2.b.** Pour obtenir une largeur plus petite que $(b-a)/m$, il faut $p^i>m$ et non $p^i\ge m$. Comme la fonction logarithme est strictement croissante et que $\ln p>0$, il faut dépasser strictement le seuil $\ln m/\ln p$. D’où
$$\boxed{n=1+\left\lfloor\frac{\ln m}{\ln p}\right\rfloor}$$
C’est aussi la partie entière de $1+\ln m/\ln p$. En particulier, si $m=p^j$, le rang $j$ n’est pas le rang d’arrêt ; c’est le rang où l’on atteint l’égalité de largeurs.

### Q35
> [!INDICATION]
> L’arrêt vient de la largeur, pas du contenu du morceau. Reprendre l’analyse d’une étape de recherche dans les boîtes.

#### Solution

**3.a.** Pour toute étape $i\le n$, conditionnons par les choix de morceaux précédents. Le zéro est uniforme sur le morceau courant. Le rang du morceau suivant est donc uniforme entre $1$ et $p$. Mais le coût est le rang **plafonné** à $p-1$, puisque l’on ne teste pas la dernière extrémité. On en déduit la probabilité $1/p$ pour chaque coût de $1$ à $p-2$ et $2/p$ pour le coût $p-1$. Comme ces poids ne dépendent pas de l’histoire, **$Y_i$ a bien la loi de II.2**.

### Q36
> [!INDICATION]
> Introduire un symbole différent pour le coût total aléatoire et pour sa moyenne. Dans lequel des deux intervient directement le coût moyen d’une étape ?

#### Solution

**3.b.** Le coût total est $V_p(m)=Y_1+\cdots+Y_n$. Pour sa moyenne $\overline V_p(m)$, chaque terme contribue pour $\mu_p$, et il y a exactement $n$ termes. Par conséquent,
$$\boxed{\overline V_p(m)=\frac{(p-1)(p+2)}{2p}\left(1+\left\lfloor\frac{\ln m}{\ln p}\right\rfloor\right)}$$
Le premier facteur est le coût moyen de *recherche du morceau*. Le second est le nombre de *subdivisions* nécessaires. Augmenter $p$ peut faire varier ces facteurs en sens opposés.

### Q37
> [!INDICATION]
> Lorsque $p$ dépasse $m$, vérifier directement la précision obtenue à la première étape.

> [!INDICATION]
> Une fois le nombre d’étapes déterminé, comparer deux valeurs successives de $p$ à l’aide de la forme de $\mu_p$ comportant le terme $-1/p$.

#### Solution

**3.c.** Pour $p\ge m+1$, la première largeur $L_0/p$ est déjà strictement inférieure à $L_0/m$. Il est inutile de recommencer l’algorithme. Son coût moyen est donc celui de cette seule étape :
$$\overline V_p(m)=\mu_p=\frac{p+1}{2}-\frac1p.$$
En passant de $p$ à $p+1$, ce coût augmente de $1/2+1/[p(p+1)]$, quantité strictement positive. On peut aussi comparer directement avec le premier choix de cette plage :
$$\overline V_p(m)-\overline V_{m+1}(m)=(p-m-1)\left(\frac12+\frac1{p(m+1)}\right).$$
**Parmi les $p\ge m+1$, le meilleur est donc $m+1$.**

### Q38
> [!INDICATION]
> Pour limiter la recherche à une plage finie, il n’est pas nécessaire de savoir quel choix gagne à l’intérieur de cette plage.

#### Solution

**3.d.** Le domaine initial est l’ensemble infini des entiers $p\ge2$. Mais tout entier strictement supérieur à $m+1$ est dominé par $m+1$ d’après 3.c. On peut donc l’éliminer. Sur l’ensemble restant $\{2,\ldots,m+1\}$, la fonction de coût atteint un minimum car l’ensemble est fini et non vide. **Tout minimiseur est compris entre $2$ et $m+1$, bornes incluses.**

### Q39
> [!INDICATION]
> Les deux choix extrêmes simplifient deux facteurs différents dans la formule de 3.b.

#### Solution

**4.a.** Pour $p=2$, une évaluation suffit toujours pour choisir entre les deux moitiés. Le coût total est donc égal au nombre d’étapes, d’où
$$\boxed{\overline V_2(m)=1+\left\lfloor\frac{\ln m}{\ln 2}\right\rfloor}$$
Pour $p=m+1$, une seule étape suffit, mais son coût est variable. Sa moyenne se calcule en remplaçant $p$ par $m+1$ dans $\mu_p$ :
$$\boxed{\overline V_{m+1}(m)=\frac{m(m+3)}{2(m+1)}}$$
Ce deuxième coût n’a aucune raison d’être entier : c’est une espérance de nombre d’évaluations.

### Q40
> [!INDICATION]
> Pour le coût en base $2$, situer chaque $m$ entre deux puissances de $2$ plutôt que d’arrondir un logarithme à la calculatrice.

#### Solution

**4.b.** Pour les valeurs demandées, la partie entière de $\ln m/\ln 2$ vaut $1$ pour $m=2,3$, et $2$ pour $m=4,5,6$. On ajoute une unité avant de comparer au coût en une seule étape. En posant $\Delta=\overline V_2(m)-\overline V_{m+1}(m)$ :

| $m$ | $\overline V_2(m)$ | $\overline V_{m+1}(m)$ | $\Delta$ | Signe |
|---:|---:|---:|---:|:---:|
| $2$ | $2$ | $5/3$ | $1/3$ | $+$ |
| $3$ | $2$ | $9/4$ | $-1/4$ | $-$ |
| $4$ | $3$ | $14/5$ | $1/5$ | $+$ |
| $5$ | $3$ | $10/3$ | $-1/3$ | $-$ |
| $6$ | $3$ | $27/7$ | $-6/7$ | $-$ |

**La dichotomie n’est pas systématiquement meilleure pour les petits $m$.** En particulier, le passage de $3$ à $4$ lui impose une étape supplémentaire alors qu’elle ne gagne aucune étape lors du passage de $4$ à $5$.

### Q41
> [!INDICATION]
> Pour une comparaison à long terme, chercher les ordres de grandeur plutôt que le signe exact d’une expression avec partie entière.

#### Solution

**4.c.** La différence entre $\overline V_2(m)$ et $\ln m/\ln 2$ est comprise entre $0$ et $1$. Par conséquent, $\overline V_2(m)\sim\ln m/\ln 2$. Pour l’autre choix, les termes de plus haut degré de la fraction en 4.a donnent $\overline V_{m+1}(m)\sim m/2$. Puisque $\ln m/m\to0$, on obtient
$$\lim_{m\to+\infty}\frac{\overline V_2(m)}{\overline V_{m+1}(m)}=0.$$
Le rapport est donc strictement inférieur à $1$ à partir d’un certain rang. **La recherche en une seule étape finit par coûter davantage que la dichotomie.**

### Q42
> [!INDICATION]
> Partir de la définition de la partie entière. Sa différence avec le réel est bornée, même lorsque le réel devient très grand.

#### Solution

**5.a.** On a $x-1<\lfloor x\rfloor\le x$. Pour $x>0$, on divise par $x$ sans changer le sens des inégalités :
$$1-\frac1x<\frac{\lfloor x\rfloor}{x}\le1.$$
Les deux bornes tendent vers $1$ lorsque $x\to+\infty$. **La partie entière de $x$ est donc équivalente à $x$ dans cette limite.**

### Q43
> [!INDICATION]
> Garder $p$ constant. Déterminer l’équivalent du nombre d’étapes avant de multiplier par le coût moyen de l’une d’elles.

#### Solution

**5.b.** Posons $s_m=\ln m/\ln p$. Pour $p$ fixé, ce nombre tend vers $+\infty$. Le résultat précédent donne $\lfloor s_m\rfloor/s_m\to1$, et l’addition de $1$ au numérateur ne change pas la limite. Ainsi $n\sim s_m$. En reportant cet équivalent dans $\overline V_p(m)=\mu_p n$, on trouve
$$\boxed{\lim_{m\to+\infty}\frac{\overline V_p(m)}{\ln m}=\frac{(p-1)(p+2)}{2p\ln p}=\frac{c_p}{2}}$$

> [!PIEGE]
> On n’applique pas cet équivalent à $p=m+1$ : dans ce cas, $s_m$ ne tend pas vers l’infini. C’est pourquoi le choix variable de la question 4 a été calculé séparément.

### Q44
> [!INDICATION]
> Pour un concurrent fixé, comparer les limites des deux coûts après division par la même quantité positive.

> [!INDICATION]
> Pour obtenir de surcroît un seuil valable pour tous les concurrents, utiliser la borne inférieure sur les coefficients de tous les $p\ge3$, puis majorer l’erreur d’arrondi du seul choix $p=2$.

#### Solution

**5.c.** Fixons $p\ge3$. Par I.6, $c_p>c_2$. La question précédente entraîne
$$\lim_{m\to+\infty}\frac{\overline V_p(m)-\overline V_2(m)}{\ln m}=\frac{c_p-c_2}{2}>0.$$
Comme $\ln m>0$, cela prouve $\overline V_2(m)<\overline V_p(m)$ pour $m$ suffisamment grand.

On peut préciser le sens de l’optimalité sans confondre une comparaison à $p$ fixé avec une comparaison simultanée. La formule exacte donne, pour tout $p\ge3$,
$$\overline V_p(m)>\frac{c_p}{2}\ln m\ge\frac{c_3}{2}\ln m.$$
Pour $p=2$, le coût d’une étape vaut $1$ ; l’arrondi ajoute au plus une évaluation au terme principal :
$$\overline V_2(m)\le\frac{c_2}{2}\ln m+1.$$
Dès que $(c_3-c_2)\ln m/2>1$, ces deux bornes suffisent pour comparer la dichotomie à **tous** les $p\ge3$. Ainsi **$A_2$ est bien l’unique choix de coût moyen minimal à précision suffisamment fine**, malgré les exceptions observées pour de petites valeurs de $m$.

## Bilan

| Famille | Ce que l’on fixe | Ce que l’on compare | Conclusion |
|---|---|---|---|
| $A_p$ | Une largeur strictement inférieure à un seuil | Le nombre moyen d’évaluations | À haute précision, le coefficient du coût logarithmique est minimal pour $p=2$. |
| $B_q$ | Exactement $N$ évaluations | La largeur moyenne après ces évaluations | Le minimum exact est atteint pour $q=1/2$ ; la largeur est alors certaine. |

Trois réflexes sont transposables. D’abord, pour un arrêt strict, chercher le premier entier **au-delà** du seuil réel. Ensuite, dans un découpage successif, conditionner sur les morceaux déjà choisis avant d’invoquer l’uniformité. Enfin, distinguer une limite à paramètre fixé d’une comparaison valable pour tous les paramètres : ici, c’est l’écart strict $c_3-c_2$ et le contrôle de l’arrondi qui permettent la dernière conclusion.
