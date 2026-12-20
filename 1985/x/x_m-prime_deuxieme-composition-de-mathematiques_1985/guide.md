# X M prime — Deuxième composition de mathématiques 1985 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a37e00e1f9d661a205725628a6ccc318ebd37b6#diff-5cc437824efe3198091c0812a1900ea1334824d23d36c78d7a51092733b122a1) |

## Présentation du sujet

Cette épreuve de quatre heures étudie l’ensemble $E$ des réels pour lesquels converge l’intégrale ci-dessous. Pour $x\in E$, on pose

$$\varphi(x)=\int_0^{+\infty} f(t)e^{-x\lambda(t)}\,dt.$$

La fonction $f$ est intégrable sur tout segment de $\mathbb R_+$ et $\lambda$ est positive, croissante au sens large et non bornée. En particulier, $\lambda(t)\to+\infty$. Pour $A\ge 0$, on note

$$F_A(x)=\int_0^A f(t)e^{-x\lambda(t)}\,dt.$$

Le poids est borné et monotone en $t$ sur chaque segment, ce qui assure l’existence de ces intégrales tronquées. La partie I traite le cas $f\ge 0$, la partie II autorise les changements de signe, et la partie III donne des conditions pour retrouver la convergence en $x=0$ à partir de la limite de $\varphi$ à droite.

La partie I repose sur la comparaison d’intégrandes et le choix d’une troncature. Les questions I.1 et I.5 sont des points d’entrée rapides. Dans I.2, la suite des masses sur des intervalles disjoints donne des exemples adaptés à n’importe quelle vitesse de croissance de $\lambda$.

En partie II, prenez le temps d’établir la formule de II.1.b, qui est utilisée dans les deux questions de continuité. Les trois exemples suivants permettent de distinguer domaine de convergence, convergence absolue et limite de la transformée au bord. En partie III, consacrez l’essentiel du temps au contrôle de la queue de l’intégrale en III.1.b. Les deux contre-exemples réutilisent ensuite le calcul de II.3. Le sujet est long (douze questions, vingt-huit items), et sa difficulté croît d’une partie à l’autre.

Chaque partie reprend la numérotation de l’énoncé à partir de 1. Les lettres a, b et c désignent les sous-questions à l’intérieur d’une même solution.

## Partie I

Dans cette partie, $f$ est positive ou nulle. On peut donc accumuler les masses intervalle par intervalle et contrôler les restes sans hypothèse de continuité sur $\lambda$.

**Rappel de cours.** Pour $g\ge0$ intégrable sur tout segment, les intégrales $\int_0^A g(t)\,dt$ croissent avec $A$. Leur limite est finie exactement quand elles sont majorées. Pour une intégrale dépendant d’un paramètre, la continuité de chaque intégrale tronquée se transmet à la limite sur une plage de paramètres où le reste tend uniformément vers zéro.

Sur un segment $[0,A]$, l’inégalité des accroissements finis appliquée à $x\mapsto e^{-x\lambda(t)}$ donne, pour $|x|\le M$ et $|x_0|\le M$,

$$|e^{-x\lambda(t)}-e^{-x_0\lambda(t)}|\le \lambda(A)e^{M\lambda(A)}|x-x_0|.$$

On peut intégrer cette majoration contre $|f(t)|$ pour obtenir directement la continuité de $F_A$.

### Q1

> [!INDICATION]
> Fixez un paramètre pour lequel l’intégrale converge. Comparez les exponentielles pour les paramètres plus grands et utilisez le signe de $f$.

> [!INDICATION]
> Si l’ensemble est minoré, examinez les points situés de part et d’autre de sa borne inférieure.

#### Solution

Si $x\in E$ et $y\ge x$, la positivité de $f$ et de $\lambda$ donne

$$f(t)e^{-y\lambda(t)}\le f(t)e^{-x\lambda(t)}.$$

Par comparaison, $y\in E$. Un tel ensemble non vide est $\mathbb R$ s’il est non minoré.

Dans le cas minoré, posons $a=\inf E$. Pour tout $y>a$, la définition de l’infimum fournit $x\in E$ avec $x<y$, d’où $y\in E$. La forme de la demi-droite dépend de l’appartenance de sa borne à l’ensemble.

$$\boxed{E\in\{\mathbb R,\ ]a,+\infty[,\ [a,+\infty[\}}$$

> [!METHODE]
> Une comparaison qui transmet la convergence de $x$ à tout $y\ge x$ ramène la description du domaine à deux questions. Le domaine a-t-il une borne inférieure réelle ? Cette borne est-elle incluse ?

### Q2

> [!INDICATION]
> Pour a et b, cherchez un terme quadratique en $\lambda(t)$ qui domine le terme linéaire du poids. Pour b, imposez aussi une décroissance intégrable en $t$.

> [!INDICATION]
> Pour c, placez des créneaux de longueur fixe là où $\lambda$ a dépassé des niveaux entiers successifs. Étudiez le poids sur ces créneaux selon le signe de $x$.

> [!INDICATION]
> Choisissez la masse des créneaux pour commander séparément la sommabilité en zéro et l’effet du poids pour les paramètres négatifs.

#### Solution

**a.** Prenons $f(t)=e^{\lambda(t)^2}$. Pour $x$ fixé, $\lambda(t)^2-x\lambda(t)\ge 0$ dès que $t$ est assez grand. L’intégrande est alors au moins égal à $1$, donc **$E=\varnothing$**.

**b.** Prenons $f(t)=e^{-t-\lambda(t)^2}$. En complétant le carré, on obtient, pour tout $x\in\mathbb R$,

$$f(t)e^{-x\lambda(t)}\le e^{x^2/4}e^{-t}.$$

Le majorant est intégrable sur $\mathbb R_+$, donc **$E=\mathbb R$**.

**c.** Choisissons par récurrence une suite d’entiers positifs $(T_n)_{n\ge1}$. Imposons $T_{n+1}\ge T_n+2$ et $\lambda(T_n)\ge n$, ce que permet la croissance vers l’infini de $\lambda$.

Pour une suite positive $(w_n)$, posons $f=w_n$ sur $[T_n,T_n+1[$ et $f=0$ ailleurs. Cette fonction est en escalier sur chaque segment.

En zéro, la masse du $n$-ième créneau vaut $w_n$. Pour $x>0$, sa contribution pondérée est au plus $w_ne^{-xn}$. Pour $x<0$, elle est au moins $w_ne^{|x|n}$.

- Avec $w_n=1$, les masses pondérées sont sommables pour $x>0$. Elles ne tendent pas vers zéro pour $x\le 0$. On obtient **$E=]0,+\infty[$**.
- Avec $w_n=n^{-2}$, les masses sont sommables pour $x\ge0$. Pour $x<0$, le minorant $n^{-2}e^{|x|n}$ tend vers $+\infty$, d’où **$E=[0,+\infty[$**.

> [!PIEGE]
> Pour b, un facteur $e^{-\lambda(t)^2}$ donne une forte décroissance en $\lambda$, qui peut correspondre à une décroissance très lente en $t$. Le facteur $e^{-t}$ assure l’intégrabilité quelle que soit cette vitesse. En c, les fonctions en escalier assurent l’intégrabilité locale dès leur construction, même sous les hypothèses générales sur $\lambda$.

### Q3

> [!INDICATION]
> Séparez la continuité de l’intégrale sur un segment et la petitesse du reste sur une plage de paramètres.

> [!INDICATION]
> Sur cette plage, utilisez une seule valeur de $x$ pour majorer la queue. Près d’un point intérieur, cherchez cette valeur à sa gauche.

#### Solution

**a.** La fonction $\lambda$ est bornée sur $[0,A]$. Le poids $e^{-x\lambda(t)}$ dépend donc continûment du paramètre, uniformément en la variable d’intégration au voisinage de chaque $x_0$. Ainsi $F_A$ est continue.

Si $x_0\in E$, alors pour $x\ge x_0$,

$$|\varphi(x)-F_A(x)|\le \int_A^{+\infty} f(t)e^{-x_0\lambda(t)}\,dt.$$

Le majorant tend vers zéro quand $A\to+\infty$. La convergence des intégrales tronquées est donc uniforme sur $[x_0,+\infty[$. **$\varphi$ est continue à droite en $x_0$.**

**b.** Pour $x_0$ intérieur à $E$, choisissons $b\in E$ avec $b<x_0$.

L’estimation précédente en $b$ donne la convergence uniforme des $F_A$ sur $[b,+\infty[$, d’où la **continuité en $x_0$**.

> [!METHODE]
> La comparaison contrôle simultanément toutes les queues à droite du paramètre choisi. En décalant ce paramètre vers la gauche, on couvre un voisinage entier du point où on veut établir la continuité.

### Q4

> [!INDICATION]
> Faites tendre le paramètre vers la borne inférieure avec une borne de troncature fixe. Utilisez ensuite la monotonie par rapport à la troncature.

> [!INDICATION]
> Pour b, reliez le caractère non majoré de $\varphi$ à sa monotonie sur la demi-droite.

#### Solution

**a.** Soit $M$ un majorant de $\varphi$ sur $E$. Pour tout $x>a$, la positivité de l’intégrande donne $F_A(x)\le M$.

À troncature fixée, la continuité de $F_A$ en $a$ donne $F_A(a)\le M$. Comme $F_A(a)$ croît avec $A$, il admet une limite finie. **Ainsi $a\in E$.**

**b.** Si $a\notin E$, la contraposée de la question précédente montre que $\varphi$ est non majorée sur $E$. La comparaison des intégrandes montre aussi que $\varphi$ est décroissante au sens large. Il s’ensuit que

$$\boxed{\lim_{x\downarrow a}\varphi(x)=+\infty}.$$

> [!PIEGE]
> Erreur fréquente : faire tendre $x$ vers $a$ directement dans l’intégrale impropre, ce qui suppose déjà la convergence en $a$, c’est-à-dire ce qu’il faut démontrer.
> On passe à la limite seulement sur les intégrales arrêtées $F_A$, continues, dont la valeur en $a$ est majorée par $M$ ; la positivité fait ensuite croître $A$.

### Q5

> [!INDICATION]
> Fixez un nombre fini de termes et comparez leur somme pondérée à la somme totale, avant de faire tendre le paramètre vers zéro.

> [!INDICATION]
> Une fois la convergence de la série sans poids acquise, comparez-la dans l’autre sens à la somme pondérée.

#### Solution

Notons $S(x)$ la somme de la série pondérée pour $x>0$ et $\ell$ sa limite à droite en zéro.

Pour tout $x\ge0$, désignons par $S_N(x)$ la somme partielle jusqu’au rang $N$. Par positivité, pour $x>0$,

$$S_N(x)\le S(x).$$

En faisant tendre $x$ vers zéro à $N$ fixé, on obtient $S_N(0)\le\ell$. Les sommes partielles en zéro, croissantes et majorées, convergent vers un réel $S\le\ell$.

Pour $x>0$, chaque facteur $e^{-x\alpha_n}$ est au plus $1$, donc $S(x)\le S$. À la limite, $\ell\le S$. Ainsi

$$\boxed{\sum_n u_n=\ell}.$$

> [!METHODE]
> Cette preuve est la version discrète de I.4. Le passage à la limite porte d’abord sur une somme finie, dont chaque terme est continu en $x$. La positivité fournit les deux comparaisons qui identifient la somme.

## Partie II

Avec un intégrande de signe quelconque, une intégrale peut converger grâce aux oscillations. La primitive de l’intégrande fait entrer ces compensations dans l’intégration par parties.

**Rappel de cours.** Une intégration par parties contrôle le reste de l’intégrale d’un produit lorsqu’un facteur admet une primitive bornée et que l’autre décroît vers zéro. Écrivons ce calcul sur $[A,B]$ pour le produit de $\cos t$ et d’un poids $w$ de classe $\mathcal C^1$.

La contribution du bord en $B$ tend vers zéro lorsque $B\to+\infty$. Le terme intégré est borné à l’aide de

$$\int_A^{+\infty}|w'(t)|\,dt=w(A).$$

Avec la primitive $\sin t$, la queue de l’intégrale est donc bornée en module par $2w(A)$. La même estimation vaut pour $\sin t$, avec la primitive $-\cos t$.

Le critère de Cauchy donne un test de divergence complémentaire. Si $\int_0^{+\infty} g(t)\,dt$ converge, alors $\int_A^B g(t)\,dt$ tend uniformément vers zéro pour $B\ge A$ quand $A$ tend vers l’infini. Il suffit donc d’exhiber des intervalles de plus en plus éloignés sur lesquels l’intégrale reste éloignée de zéro.

### Q1

> [!INDICATION]
> Pour a, reconnaissez le poids $y\lambda'(t)e^{-y\lambda(t)}$ comme une dérivée au signe près.

> [!INDICATION]
> Pour b, intégrez par parties sur un segment en prenant une primitive de l’intégrande au paramètre $x$. Examinez le terme de bord.

#### Solution

**a.** Pour $y>0$, posons $k_y(t)=y\lambda'(t)e^{-y\lambda(t)}$. Ce poids est positif ou nul, car $\lambda$ est croissante et donc $\lambda'\ge0$. Il est l’opposé de la dérivée de $t\mapsto e^{-y\lambda(t)}$, d’où

$$\int_0^{+\infty} k_y(t)\,dt=e^{-y\lambda(0)}.$$

Comme $|Gk_y|\le\|G\|_\infty k_y$, **$\psi(y)=\int_0^{+\infty}G(t)k_y(t)\,dt$ converge absolument**.

**b.** Soit $x\in E$. La fonction $G_x(T)=F_T(x)$ est continûment dérivable, bornée et de limite $\varphi(x)$. Pour $y>0$, l’intégration par parties donne (le terme en $t=0$ est nul, car $G_x(0)=F_0(x)=0$)

$$F_A(x+y)=G_x(A)e^{-y\lambda(A)}+\int_0^A G_x(t)k_y(t)\,dt.$$

Le terme de bord tend vers zéro et le second terme converge d’après a. Ainsi $x+y\in E$ et

$$\boxed{\varphi(x+y)=\int_0^{+\infty}G_x(t)k_y(t)\,dt}.$$

On retrouve le même raisonnement d’ordre qu’en I.1. **$E$ est vide, égal à $\mathbb R$, ou une demi-droite de la forme $]a,+\infty[$ ou $[a,+\infty[$.**

> [!METHODE]
> La primitive $G_x$ est bornée parce qu’elle a une limite finie. L’intégrale de II.1.a peut donc traiter la convergence en $x+y$ même lorsque l’intégrale en $x$ est seulement semi-convergente.

### Q2

> [!INDICATION]
> Dans a, soustrayez de $G$ sa limite. Séparez un segment fixe et une queue sur laquelle l’écart est petit.

> [!INDICATION]
> Dans b et c, appliquez la représentation de II.1.b. Pour c, partez d’un paramètre strictement à gauche du point considéré et estimez la queue de cette représentation.

#### Solution

**a.** Supposons $G(t)\to\ell$. On a

$$\psi(y)-\ell e^{-y\lambda(0)}=\int_0^{+\infty}(G(t)-\ell)k_y(t)\,dt.$$

Fixons $\varepsilon>0$. Pour $T$ assez grand, $|G(t)-\ell|\le\varepsilon$ dès que $t\ge T$.

La contribution de $[T,+\infty[$ est, en module, au plus $\varepsilon$, car la masse totale de $k_y$ est au plus $1$.

Pour la contribution de $[0,T]$, on a

$$\left|\int_0^T (G(t)-\ell)k_y(t)\,dt\right|\le\|G-\ell\|_\infty\bigl(e^{-y\lambda(0)}-e^{-y\lambda(T)}\bigr).$$

Cette quantité tend vers zéro lorsque $y\downarrow0$. Comme $e^{-y\lambda(0)}\to1$, on obtient **$\psi(y)\to\ell$**.

**b.** Si $x\in E$, on applique a à $G_x$, dont la limite est $\varphi(x)$. La représentation de II.1.b donne **$\varphi(x+y)\to\varphi(x)$ lorsque $y\downarrow0$**.

**c.** Si $x_0$ est intérieur à $E$, choisissons $b\in E$ avec $b<x_0$. Écrivons $x=b+y$.

Prenons $y$ dans un voisinage de $x_0-b$ où $y\ge\delta>0$. D’après II.1.b, $\varphi(b+y)$ est la limite des intégrales tronquées de $G_bk_y$, continues en $y$ (le noyau dépend continûment du paramètre et reste borné sur les segments). Pour la queue, on dispose de l’estimation uniforme suivante.

$$\left|\int_A^{+\infty}G_b(t)k_y(t)\,dt\right|\le\|G_b\|_\infty e^{-\delta\lambda(A)}.$$

En effet, $\int_A^{+\infty}k_y(t)\,dt=e^{-y\lambda(A)}$. Ce majorant tend vers zéro, ce qui prouve la **continuité de $\varphi$ en $x_0$**.

> [!METHODE]
> Dans a, la masse du poids sur tout segment fixe tend vers zéro et sa masse totale tend vers $1$. La moyenne voit ainsi surtout les grandes valeurs de $t$, où $G(t)$ est proche de sa limite. En c, le paramètre $y$ reste au-dessus d’une constante positive, ce qui donne un contrôle uniforme des queues.

### Q3

> [!INDICATION]
> Pour déterminer le domaine, comparez aux exponentielles pour $x>0$. Pour exclure les autres paramètres, choisissez des intervalles éloignés sur lesquels le cosinus reste positif et minoré.

> [!INDICATION]
> Calculez une primitive sous la forme $e^{-xt}(A\cos t+B\sin t)$. Comparez la limite obtenue à l’appartenance de la borne à $E$.

#### Solution

**a.** Ici, $\lambda(t)=t$ et $f(t)=\cos t$. Pour $x>0$, on a $|\cos t|e^{-xt}\le e^{-xt}$.

Supposons $x\le0$. Sur chacun des intervalles $J_n=[2\pi n,2\pi n+\pi/3]$, on a $\cos t\ge 1/2$ et $e^{-xt}\ge 1$. L’intégrale sur $J_n$ est donc au moins $\pi/6$.

Cela contredit le critère de Cauchy pour l’intégrale impropre. **$E=]0,+\infty[$ est ouvert et non fermé dans $\mathbb R$.**

**b.** Une primitive de $e^{-xt}\cos t$ est $e^{-xt}(\sin t-x\cos t)/(1+x^2)$. Elle tend vers zéro à l’infini pour $x>0$, donc

$$\boxed{\varphi(x)=\frac{x}{1+x^2}}.$$

En particulier, **$\lim_{x\downarrow0}\varphi(x)=0$**. La fonction est bornée sur $E$, puisque $2x\le 1+x^2$, alors que $0\notin E$. L’hypothèse $f\ge 0$ de I.4.a est donc essentielle.

**c.** **Oui, pour tout $x\in E$**, par la majoration exponentielle de a.

> [!METHODE]
> Pour une intégrale oscillante, des intégrales sur de courts intervalles éloignés suffisent à réfuter le critère de Cauchy. On choisit ici des intervalles où le cosinus garde son signe et où le poids possède une minoration simple.

### Q4

> [!INDICATION]
> En a, faites un changement de variable pour la convergence absolue et réutilisez les intervalles de II.3 pour exclure les autres paramètres.

> [!INDICATION]
> En b, faites apparaître un facteur $x$ par intégration par parties. Pour majorer uniformément l’intégrale restante, séparez la singularité en $0$ de la queue oscillante.

> [!INDICATION]
> En c, décomposez le facteur rationnel de façon à retrouver la transformée étudiée en b. Contrôlez uniformément la queue du terme restant jusqu’en $x=0$.

#### Solution

**a.** Ici, $\lambda(t)=\sqrt t$. Pour $x>0$, le changement de variable $u=\sqrt t$ donne

$$\int_0^{+\infty}e^{-x\sqrt t}\,dt=\int_0^{+\infty}2u e^{-xu}\,du.$$

Cette intégrale converge, ce qui assure la convergence absolue. Pour $x\le0$, sur les intervalles $J_n$ de II.3.a, le poids est au moins $1$ et $\cos t\ge 1/2$. Le critère de Cauchy exclut ces $x$, donc **$E=]0,+\infty[$**.

**b.** En intégrant par parties à partir d’une borne strictement positive puis en la faisant tendre vers zéro, on trouve, pour $x>0$,

$$\varphi(x)=\frac{x}{2}\int_0^{+\infty}\sin t\,t^{-1/2}e^{-x\sqrt t}\,dt.$$

Le bord inférieur tend vers zéro car $\sin t\to0$. Sur $[0,1]$, le module de l’intégrande est majoré par $t^{-1/2}$, dont l’intégrale vaut $2$.

Sur $[1,+\infty[$, le poids $w_x(t)=t^{-1/2}e^{-x\sqrt t}$ décroît vers zéro. Une intégration par parties avec la primitive $-\cos t$ de $\sin t$ borne la queue en module par $2w_x(1)\le2$.

L’intégrale est donc bornée indépendamment de $x>0$, d’où **$\lim_{x\downarrow0}\varphi(x)=0$**.

**c.** Puisque $t/(1+t)=1-1/(1+t)$, l’intégrale demandée est $\varphi(x)-B(x)$, avec

$$B(x)=\int_0^{+\infty}\frac{\cos t}{1+t}e^{-x\sqrt t}\,dt.$$

Pour $x\ge0$, le poids $v_x(t)=e^{-x\sqrt t}/(1+t)$ décroît vers zéro. Une intégration par parties avec $\sin t$ borne la queue à partir de $A>0$ par $2v_x(A)\le 2/(1+A)$.

L’intégrale qui définit $B$ converge donc aussi pour $x=0$. La convergence uniforme des intégrales tronquées, continues en $x$, donne $B(x)\to B(0)$.

D’après b, la limite demandée existe et vaut $-B(0)$. Ainsi

$$\boxed{\lim_{x\downarrow0}\int_0^{+\infty}\frac{t\cos t}{1+t}e^{-x\sqrt t}\,dt=-\int_0^{+\infty}\frac{\cos t}{1+t}\,dt}.$$

> [!PIEGE]
> La dérivée de $\sqrt t$ est singulière en $0$. Pour l’intégration par parties de b, travaillez d’abord sur $[\eta,A]$ avec $\eta>0$. Le terme de bord inférieur est au plus $|\sin\eta|$ en module et le terme intégré est dominé près de zéro par $t^{-1/2}$. Cela justifie le passage à la limite au bord inférieur.

### Q5

> [!INDICATION]
> En a, appliquez une intégration par parties avec la primitive du cosinus. Examinez le signe de l’exposant dans le poids.

> [!INDICATION]
> En b, comparez la somme des masses sur les intervalles de II.3 à une série de Riemann.

> [!INDICATION]
> En c, reprenez la formule intégrée par parties de a. Exploitez une primitive bornée du sinus pour contrôler l’intégrale restante quand $x$ tend vers zéro.

#### Solution

**a.** Avec $\lambda(t)=\ln(1+t)$, le poids est $(1+t)^{-x}$. Pour $x>0$, on intègre par parties avec la primitive $\sin t$ de $\cos t$. Le terme de bord tend vers zéro et on obtient

$$\varphi(x)=x\int_0^{+\infty}\frac{\sin t}{(1+t)^{x+1}}\,dt.$$

L’intégrale du second membre est absolument convergente pour $x>0$. Pour $x\le 0$, le poids est au moins $1$ et le critère de Cauchy appliqué sur les $J_n$ de II.3.a exclut la convergence. Ainsi **$E=]0,+\infty[$**.

**b.** Si $x>1$, le poids lui-même est intégrable. Pour $0<x\le1$, on a

$$\int_{J_n}|\cos t|(1+t)^{-x}\,dt\ge \frac{\pi}{6}(1+2\pi n+\pi/3)^{-x}.$$

La série de ces minorants diverge par comparaison avec la série de Riemann d’exposant $x$. **La convergence absolue a lieu exactement pour $x>1$.**

**c.** Le poids $w(t)=(1+t)^{-x-1}$ décroît de $1$ à $0$. En intégrant par parties avec $-\cos t$, on obtient

$$\left|\int_0^{+\infty}\frac{\sin t}{(1+t)^{x+1}}\,dt\right|\le 2.$$

En reportant dans la formule de a, on obtient **$\lim_{x\downarrow0}\varphi(x)=0$**.

> [!PIEGE]
> En b, l’estimation supérieure $|\cos t|\le1$ prouve la convergence pour $x>1$. Pour prouver la divergence aux autres paramètres du domaine, il faut une estimation inférieure sur des intervalles de longueur fixe, puis additionner leurs contributions.

## Partie III

Cette partie examine dans quelles conditions la limite de la transformée en $0^+$ donne la valeur de l’intégrale non pondérée. On retrouve les hypothèses générales du début du sujet, avec $f$ localement intégrable et $\lambda$ croissante.

**Rappel de cours.** Pour $s\ge0$, la convexité de l’exponentielle donne $1-e^{-s}\le s$. Appliquée avec $s=x\lambda(t)$, cette inégalité permet d’exploiter la petitesse du produit $f(t)\lambda(t)$.

Pour la queue, la comparaison $\lambda(t)\ge Kt$ permet de se ramener au paramètre $u=xt$ et à une intégrale indépendante de $x$.

### Q1

> [!INDICATION]
> Pour a, appliquez $1-e^{-s}\le s$ avec $s=x\lambda(t)$. Séparez un segment fixe et la portion restante jusqu’à $1/x$.

> [!INDICATION]
> Pour b, comparez l’intégrale tronquée sans poids à $\varphi(x)$. Sur la queue après $1/x$, combinez $H_1$ et $H_2$, puis changez d’échelle.

> [!INDICATION]
> Pour c, cherchez un majorant intégrable de $|f|$ à l’infini en utilisant la minoration en $t^\alpha$.

#### Solution

Dans cette partie, $E$ contient $]0,+\infty[$ et $\varphi(x)\to\ell\in\mathbb R$ lorsque $x\downarrow0$.

On suppose ici $f(t)\lambda(t)\to0$ d’après $H_1$. D’après $H_2$, on a $\lambda(t)\ge Kt$ pour $t$ assez grand, avec $K>0$.

**a.** Posons

$$D(x)=\int_0^{1/x}\bigl(1-e^{-x\lambda(t)}\bigr)f(t)\,dt.$$

Pour $s\ge0$, on a $0\le 1-e^{-s}\le s$.

Pour $\varepsilon>0$, choisissons $T>0$ tel que $|f(t)\lambda(t)|\le\varepsilon$ dès que $t\ge T$. Si $1/x\ge T$, alors

$$|D(x)|\le x\int_0^T |f(t)\lambda(t)|\,dt+\varepsilon.$$

L’intégrale sur le segment est finie. En faisant tendre $x$ vers zéro puis $\varepsilon$ vers zéro, on obtient **$D(x)\to0$**.

**b.** Augmentons $T$ pour que $H_2$ s’applique pour tout $t\ge T$.

Si $1/x\ge T$, on a $|f(t)|\le\varepsilon/(Kt)$ et $e^{-x\lambda(t)}\le e^{-Kxt}$ pour $t\ge 1/x$. Avec $u=xt$,

$$\int_{1/x}^{+\infty}|f(t)|e^{-x\lambda(t)}\,dt\le \frac{\varepsilon}{K}\int_1^{+\infty}\frac{e^{-Ku}}{u}\,du.$$

Le coefficient de $\varepsilon$ est fini et indépendant de $x$. La queue pondérée tend donc vers zéro. Or

$$\int_0^{1/x} f(t)\,dt=\varphi(x)+D(x)-\int_{1/x}^{+\infty} f(t)e^{-x\lambda(t)}\,dt.$$

Le membre de droite tend vers $\ell$. Comme $1/x$ parcourt tous les réels positifs et tend vers l’infini quand $x\downarrow0$, **$0\in E$ et $\varphi(0)=\ell$**.

**c.** Sous $H'_2$, on a $\lambda(t)\ge Kt^\alpha$ pour $t$ assez grand, avec $\alpha>1$.

D’après $H_1$, le produit $f\lambda$ est borné en module à l’infini par une constante $C$, donc

$$|f(t)|\le \frac{C}{Kt^\alpha}.$$

La comparaison donne directement **la convergence absolue de $\int_0^{+\infty} f(t)\,dt$**.

> [!METHODE]
> La coupure $1/x$ équilibre les deux estimations. Avant la coupure, multiplier la longueur de l’intervalle par $x$ donne un facteur borné. Après la coupure, le changement d’échelle $u=xt$ fixe le début de la queue à $1$.

### Q2

> [!INDICATION]
> Pour a, reprenez un exemple de la partie II où la limite de la transformée est finie malgré l’exclusion du bord.

> [!INDICATION]
> Pour b, transportez l’exemple du cosinus par un changement de variable croissant, plus lent que $t$. Cherchez une dérivée assez petite pour vérifier $H_1$.

#### Solution

**a.** Prenons $f(t)=\cos t$ et $\lambda(t)=t$. Par II.3, $E=]0,+\infty[$ et $\varphi(x)\to0$ quand $x\downarrow0$.

La condition $H_2$ vaut avec $K=1$. Aux points $t=2\pi n$, le produit $f(t)\lambda(t)$ vaut $2\pi n$, ce qui exclut $H_1$.

On a donc un exemple avec **$0\notin E$**.

**b.** Prenons $\lambda(t)=\ln(1+t)$ et $f(t)=\cos(\ln(1+t))/(1+t)$. Ce choix satisfait $H_1$, car

$$|f(t)\lambda(t)|\le \frac{\ln(1+t)}{1+t}.$$

La condition $H_2$ échoue puisque $\lambda(t)/t\to0$.

Par le changement de variable $u=\ln(1+t)$, l’intégrale de définition devient celle de II.3. Pour $x>0$, on a donc $\varphi(x)=x/(1+x^2)$, de limite nulle en zéro. Au paramètre $x=0$, on a

$$\int_0^A f(t)\,dt=\sin\bigl(\ln(1+A)\bigr).$$

Cette quantité oscille lorsque $A\to+\infty$, donc **$0\notin E$**.

> [!METHODE]
> Dans b, la forme $f(t)=\lambda'(t)\cos(\lambda(t))$ conserve l’intégrale en cosinus après changement de variable. Ici $\lambda'(t)$ décroît assez vite pour que $\lambda'(t)\lambda(t)$ tende vers zéro. Pour vérifier l’oscillation de la primitive, on peut prendre $A=e^{2\pi n+\pi/2}-1$ puis $A=e^{2\pi n+3\pi/2}-1$.

## Bilan

- **Comparaison et passage à la limite.** Pour refaire I.3 à I.5, entraînez-vous à distinguer ce qui est établi pour une intégrale tronquée ou une somme finie et ce qui demande un contrôle du reste.
- **Intégration par parties et oscillations.** Les preuves de II.1 et II.5 sont transposables aux poids décroissants et aux fonctions admettant une primitive bornée. Revoyez le critère de Cauchy et la comparaison avec les séries de Riemann pour prouver les divergences.
- **Comportement au bord.** Reprenez II.3 et III.2 pour distinguer l’existence d’une limite de la transformée et la convergence de l’intégrale au paramètre limite. Refaites ensuite la coupure de III.1 pour retrouver les endroits précis où $H_1$ et $H_2$ interviennent.
