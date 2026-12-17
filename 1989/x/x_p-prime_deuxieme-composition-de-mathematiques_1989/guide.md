# X P prime — Deuxième composition de mathématiques 1989 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette composition de quatre heures mène des moyennes de Cesàro au théorème de Fejér. La partie I demande de prouver des résultats sur les suites et de construire des contre-exemples. La partie II se sert d’une identité de sommation pour passer aux séries, puis introduit les coefficients de Fourier par l’orthogonalité. Dans la partie III, le noyau de Fejér et un lissage par convolution permettent de démontrer la convergence uniforme des moyennes. Les dernières questions concluent à la convergence des sommes de Fourier dans un cas particulier.

Les premières questions, le calcul de la masse des noyaux et la concavité du sinus sont des points d’entrée accessibles. La partie III est la plus longue. Gardez du temps pour les deux indices à choisir dans les dernières preuves de convergence, le paramètre de lissage en III.4a et le rang de comparaison en III.5d. Si le calcul des noyaux bloque, leurs expressions sont données par le sujet et permettent de travailler la suite. Avant de lire une solution, essayez de relancer votre recherche avec la première indication.

## Partie I

**Rappel de cours.** Pour montrer qu’une moyenne tend vers une limite, séparez un nombre fixe de premiers termes et une queue où l’erreur est petite. Pour étudier la réciproque, la monotonie permet souvent de minorer plusieurs termes avec la valeur au rang final. La moyenne d’une suite positive reste positive.

Pour toute suite $a$, on note

$$(Ta)_n=\frac{1}{n+1}\sum_{k=0}^{n}a_k.$$

L’opérateur $T^2$ est la composée de $T$ avec lui-même.

### Q1a

> [!INDICATION]
> Séparer les premiers termes, en nombre fixé, de ceux qui sont tous proches de la limite.

> [!INDICATION]
> Évaluer la contribution de chaque groupe à l’écart de la moyenne. Réutiliser ensuite le résultat avec $Ta$ en entrée.

#### Solution

Supposons que $a$ tende vers $\ell$. Pour tout $\varepsilon>0$, choisissons $N$ tel que $|a_k-\ell|\le\varepsilon$ pour tout $k\ge N$. Pour $n\ge N$,

$$|(Ta)_n-\ell|\le\frac{1}{n+1}\sum_{k=0}^{N-1}|a_k-\ell|+\varepsilon.$$

La somme du début est fixe, donc le premier terme tend vers zéro. Ainsi **$Ta$ tend vers $\ell$**. Appliqué à la suite $Ta$, le même résultat montre que **si $Ta$ tend vers $\ell$, alors $T^2a$ tend vers $\ell$**.

> [!METHODE]
> La coupure $N$ dépend de la précision demandée. Elle est fixée avant d’envoyer $n$ vers l’infini. Ainsi, même si les premiers termes sont grands, leur contribution moyenne s’efface.

### Q1b

> [!INDICATION]
> Chercher une suite périodique qui prend deux valeurs distinctes. Régler leur moyenne sur la limite demandée et examiner l’effet d’une paire incomplète.

#### Solution

Prenons $a_n=\ell+(-1)^n$. Les sous-suites d’indices pairs et impairs ont des limites distinctes. La somme partielle des $(-1)^k$ vaut $0$ ou $1$, d’où

$$|(Ta)_n-\ell|\le\frac{1}{n+1}.$$

**La suite diverge et converge en moyenne vers $\ell$.**

### Q1c

> [!INDICATION]
> Choisir d’abord l’allure de $Ta$, en s’aidant du contre-exemple précédent.

> [!INDICATION]
> Chaque terme de $a$ est la différence de deux sommes partielles consécutives. Exprimer ces sommes à l’aide des valeurs de $Ta$.

#### Solution

Prenons $a_n=\ell+(2n+1)(-1)^n$. Pour $k\ge 1$, le terme $(2k+1)(-1)^k$ est la différence entre $(k+1)(-1)^k$ et $k(-1)^{k-1}$. La somme, premier terme compris, donne

$$\sum_{k=0}^n(2k+1)(-1)^k=(n+1)(-1)^n.$$

Ainsi $(Ta)_n=\ell+(-1)^n$. D’après Q1b, **$Ta$ diverge et $T^2a$ tend vers $\ell$**.

On peut retrouver l’exemple en prescrivant d’abord $\beta_n=\ell+(-1)^n$. Pour $n\ge1$, les sommes partielles que $a$ doit réaliser conduisent à

$$a_n=(n+1)\beta_n-n\beta_{n-1}.$$

Le premier terme doit être $\beta_0$. Cette construction donne la formule de la solution sur tous les rangs.

> [!METHODE]
> Pour reconstruire une suite à partir de ses moyennes, commencez par reconstruire ses sommes partielles en multipliant chaque moyenne par le nombre de termes. Le même principe permet en partie II de construire une série dont les sommes partielles ont un comportement imposé.

### Q1d

> [!INDICATION]
> Fixer un seuil réel. À partir d’un certain rang, tous les termes dépassent ce seuil d’au moins une unité. Séparer à nouveau les premiers termes de la queue.

#### Solution

Si $a_n\to+\infty$, fixons $M\in\mathbb R$ et choisissons $N$ tel que $a_k\ge M+1$ pour tout $k\ge N$. Pour $n\ge N$,

$$(Ta)_n\ge\frac{\sum_{k=0}^{N-1}a_k}{n+1}+\frac{n-N+1}{n+1}(M+1).$$

Le minorant tend vers $M+1$. Comme $M$ est arbitraire, **$Ta$ tend vers $+\infty$**. En appliquant ce résultat à $Ta$, **$T^2a$ tend vers $+\infty$**.

### Q2a

> [!INDICATION]
> Appliquer Cauchy–Schwarz à la somme des racines en faisant apparaître le vecteur dont toutes les coordonnées valent $1$.

#### Solution

Par Cauchy–Schwarz, appliquée aux $n+1$ termes $\sqrt{a_k}$ et aux $n+1$ termes égaux à $1$,

$$\bigl((T\sqrt a)_n\bigr)^2\le (Ta)_n.$$

**Si $(Ta)_n$ tend vers zéro, la moyenne des $\sqrt{a_k}$ tend vers zéro.**

### Q2b

> [!INDICATION]
> Un sens suit de Q1a. Pour l’autre, chercher une minoration de la moyenne par une constante strictement positive fois le terme au rang $n$.

> [!INDICATION]
> La décroissance permet de remplacer $a_k$ par $a_n$ dans un minorant. Pour les poids, comparer $\sqrt{k/n}$ et $k/n$.

#### Solution

Posons $w_n=\sqrt n\,a_n$. Si $w_n\to0$, alors $(Tw)_n\to0$ par Q1a. Réciproquement, pour $n\ge1$ et $0\le k\le n$, la décroissance donne $a_k\ge a_n$. De plus, $\sqrt k\ge k/\sqrt n$. Ainsi

$$(Tw)_n\ge\frac{a_n}{(n+1)\sqrt n}\sum_{k=0}^{n}k.$$

Le membre de droite vaut $w_n/2$. Comme $w_n\ge0$, **la convergence ordinaire de $w$ vers zéro équivaut à sa convergence en moyenne vers zéro**.

### Q2c

> [!INDICATION]
> Pour chaque moyenne intermédiaire de rang $j$ inférieur ou égal à $n$, utiliser le même minorant $a_n$.

> [!INDICATION]
> Simplifier la somme des poids jusqu’à $j$, puis prendre la moyenne de ces minorants sur $j$.

#### Solution

Posons $w_n=n a_n$. La convergence de $w$ vers zéro entraîne celle de $T^2w$ vers zéro par Q1a. Pour la réciproque, si $0\le j\le n$, la décroissance de $a$ donne

$$(Tw)_j\ge\frac{a_n}{j+1}\sum_{k=0}^{j}k.$$

Le minorant vaut $j a_n/2$. En moyennant sur $j$ de $0$ à $n$, on obtient

$$(T^2w)_n\ge\frac{n a_n}{4}.$$

Par positivité de $w$, **sa convergence ordinaire vers zéro équivaut à sa convergence en moyenne itérée vers zéro**.

> [!PIEGE]
> La décroissance porte sur $a$. Le produit $n a_n$ peut augmenter. Revenir à $a_k$ dans la somme maintient l’hypothèse au bon endroit. Pour la moyenne itérée, la minoration doit être valable à tous les rangs intermédiaires $j$.

## Partie II

**Rappel de cours.** La convergence d’une série est celle de la suite de ses sommes partielles. On peut réordonner des sommes finies sans hypothèse. Pour étudier les coefficients de Fourier, utilisez le produit scalaire intégral sur une période. Les sinus et cosinus de fréquences entières forment une famille orthogonale pour ce produit scalaire.

On note $s_n=\sum_{k=0}^n u_k$ et $v_n=n u_n$.

### Q1a

> [!INDICATION]
> Dans la somme des $s_j$ jusqu’à $n$, compter le nombre d’apparitions d’un terme fixé $u_k$.

#### Solution

L’échange de deux sommes finies donne

$$\sum_{j=0}^n s_j=\sum_{k=0}^n(n+1-k)u_k.$$

La différence avec $(n+1)s_n$ vaut $\sum_{k=0}^n k u_k$. Après division par $n+1$,

$$\boxed{s-Ts=Tv.}$$

> [!METHODE]
> Dessiner au brouillon le triangle des indices $0\le k\le j\le n$. En sommant suivant $k$ en premier, on lit $s_j$. En fixant $k$ et en comptant les $j$, on lit le poids $n+1-k$.

### Q1b

> [!INDICATION]
> Si $s$ converge, que sait-on de la limite de $Ts$ par la partie I ? Comparer les deux limites dans l’identité précédente.

#### Solution

Si $s$ tend vers $\ell$, alors $Ts$ tend vers $\ell$ par I.1a. D’après Q1a, **$Tv$ tend vers zéro**.

### Q1c

> [!INDICATION]
> Écrire $s$ comme somme des deux suites moyennées. Pour l’autre implication, identifier la question précédente qui s’applique à une série convergente.

#### Solution

Supposons que $Ts$ tende vers $\ell$. Si $Tv$ tend vers zéro, l’égalité $s=Ts+Tv$ donne $s_n\to\ell$. Si la série converge, Q1b donne $Tv\to0$. **La série converge exactement lorsque $v$ converge en moyenne vers zéro. Sa somme vaut alors $\ell$.**

### Q2a

> [!INDICATION]
> Choisir une suite $s$ qui oscille mais dont la moyenne converge, puis prendre ses différences successives pour construire $u$.

> [!INDICATION]
> Utiliser Q1a pour étudier la moyenne de $v$ à partir du comportement des deux sous-suites de $s$.

#### Solution

Choisissons $u_0=1$ et $u_n=2(-1)^n$ pour $n\ge1$. Pour ces indices, $u_n$ est la différence entre $(-1)^n$ et $(-1)^{n-1}$. Ainsi $s_n=(-1)^n$ pour tout $n$. Par I.1b, $Ts$ tend vers zéro. L’égalité $Tv=s-Ts$ implique que $(Tv)_{2n}$ tend vers $1$ et que $(Tv)_{2n+1}$ tend vers $-1$. **$s$ converge en moyenne et $v$ diverge en moyenne.**

### Q2b

> [!INDICATION]
> Étudier directement le terme $n u_n$. Pour les sommes partielles, remplacer $n+1$ par $n+2$ dans le dénominateur de façon à obtenir une comparaison intégrale.

> [!INDICATION]
> Identifier une primitive de $1/(t\ln t)$ sur $[2,+\infty[$. Une fois la limite de $s$ trouvée, revenir aux résultats de la partie I.

#### Solution

On a

$$u_n=\frac{1}{(n+1)\ln(n+2)}.$$

Ainsi $0\le v_n\le 1/\ln(n+2)$ et, par I.1a, **$Tv$ tend vers zéro**. D’autre part,

$$u_n\ge\frac{1}{(n+2)\ln(n+2)}.$$

La fonction $t\mapsto 1/(t\ln t)$ est positive et décroissante sur $[2,+\infty[$. Par comparaison avec l’intégrale,

$$\sum_{k=0}^n\frac{1}{(k+2)\ln(k+2)}\ge\int_{2}^{n+3}\frac{dt}{t\ln t}.$$

L’intégrale vaut $\ln(\ln(n+3))-\ln(\ln 2)$ et tend vers $+\infty$. Par I.1d, **$(Ts)_n$ tend vers $+\infty$**.

### Q2c

> [!INDICATION]
> Appliquer une seconde moyenne à l’identité de Q1a. Comparer les limites des deux termes du membre de droite.

> [!INDICATION]
> Pour tester la réciproque, reprendre l’exemple de Q2b et distinguer une limite finie d’une divergence vers $+\infty$.

#### Solution

En appliquant $T$ à Q1a,

$$T^2v=Ts-T^2s.$$

Si $Ts$ tend vers une limite finie, alors $T^2s$ tend vers la même limite et **$T^2v$ tend vers zéro**. **La réciproque est fausse.** Dans Q2b, $Tv$ tend déjà vers zéro et $Ts$ tend vers $+\infty$.

> [!PIEGE]
> La convergence en moyenne exige une limite réelle. La divergence vers $+\infty$ fournit ici le contre-exemple.

### Q3a

> [!INDICATION]
> Regrouper les deux coefficients dans une intégrale avec $e^{-int}$. Chercher une petite translation de la variable qui change le signe de cette exponentielle.

> [!INDICATION]
> Écrire l’intégrale de départ et l’intégrale translatée sur le même intervalle. Utiliser la continuité uniforme pour majorer la différence des deux valeurs de $f$.

#### Solution

Soit $f$ continue et $2\pi$-périodique. Pour $n\ge1$, posons

$$c_n=\frac{1}{2\pi}\int_{-\pi}^{\pi}f(t)e^{-int}\,dt.$$

On a $a_n=2\operatorname{Re}c_n$ et $b_n=-2\operatorname{Im}c_n$. Avec $h_n=\pi/n$, la translation de l’intégrale sur une période et l’égalité $e^{inh_n}=-1$ donnent

$$c_n=\frac{1}{4\pi}\int_{-\pi}^{\pi}\bigl(f(t)-f(t+h_n)\bigr)e^{-int}\,dt.$$

La périodicité et la continuité assurent la continuité uniforme de $f$ sur $\mathbb R$. L’intégrande tend donc uniformément vers zéro en module. **Les coefficients $a_n$ et $b_n$ tendent vers zéro.**

Pour appliquer la continuité uniforme, on peut translater ensemble les deux arguments $t$ et $t+h_n$ d’un même multiple de $2\pi$. Pour $n$ assez grand, les arguments ainsi ramenés dans un intervalle compact commun restent à distance $h_n$. Le théorème de Heine donne alors un contrôle indépendant de $t$.

### Q3b

> [!INDICATION]
> Appliquer le théorème de Pythagore à la projection sur les premiers sinus et cosinus. Examiner ce qu’il donne sur la somme des carrés des coefficients.

> [!INDICATION]
> Dans la moyenne des $k a_k^2$, fixer un rang $N$ de coupure. Pour les termes après $N$, utiliser $k/(n+1)\le1$. Faire de même pour les $b_k$.

> [!INDICATION]
> Les suites avec des valeurs absolues sont les racines carrées des suites déjà étudiées. Pour la décroissance, vérifier à quelle suite il faut appliquer I.2b.

#### Solution

Sur $[-\pi,\pi]$, les cosinus et sinus des fréquences $1$ à $N$ sont orthogonaux deux à deux. Ils sont aussi orthogonaux à la fonction constante $1$. Notons $P_N$ la projection de $f$ sur l’espace qu’ils engendrent avec cette constante. Avec la normalisation de l’énoncé,

$$P_N(t)=\frac{a_0}{2}+\sum_{k=1}^N(a_k\cos(kt)+b_k\sin(kt)).$$

Par orthogonalité,

$$\frac{1}{\pi}\int_{-\pi}^{\pi}f(t)^2\,dt=\frac{1}{\pi}\int_{-\pi}^{\pi}(f(t)-P_N(t))^2\,dt+\frac{a_0^2}{2}+\sum_{k=1}^N(a_k^2+b_k^2).$$

Les sommes partielles des séries $\sum_{k\ge1}a_k^2$ et $\sum_{k\ge1}b_k^2$ sont donc majorées et ces séries convergent. Pour $n\ge N$,

$$\frac{1}{n+1}\sum_{k=0}^{n} k a_k^2\le\frac{1}{n+1}\sum_{k=1}^{N}k a_k^2+\sum_{k>N}a_k^2.$$

On choisit $N$ pour rendre la queue arbitrairement petite, puis on fait tendre $n$ vers l’infini. La même majoration s’applique aux $b_k$. Par I.2a, les suites de termes $\sqrt n\,|a_n|$ et $\sqrt n\,|b_n|$ convergent aussi en moyenne vers zéro. **Les quatre suites annoncées convergent donc en moyenne vers zéro.**

Si $(|a_n|)$ est décroissante, I.2b donne $\sqrt n\,|a_n|\to0$. On en déduit **$a_n=o(n^{-1/2})$**, puis $n a_n^2\to0$. Si $(|b_n|)$ est décroissante, on obtient **$b_n=o(n^{-1/2})$**, puis $n b_n^2\to0$.

Dans l’identité quadratique, le terme constant contribue pour $a_0^2/2$ car sa valeur est $a_0/2$ et l’intervalle a longueur $2\pi$. Les carrés des sinus et cosinus de fréquence non nulle ont chacun une intégrale égale à $\pi$. On obtient ainsi l’inégalité de Bessel par un calcul sur un espace de dimension finie.

> [!METHODE]
> Dans la décomposition orthogonale, les carrés des normes s’additionnent. Le carré de la norme de $f$ contrôle donc toutes les sommes partielles des carrés des coefficients. Pour estimer la queue de la moyenne pondérée, c’est le facteur $k/(n+1)$ qui doit rester borné par $1$.

## Partie III

**Rappel de cours.** L’intégrale d’une fonction périodique sur un intervalle de longueur égale à une période est indépendante de son point de départ. Pour une fonction continue et périodique, la norme uniforme et la continuité uniforme sur la droite se ramènent à l’étude sur un compact. Dans une intégrale de convolution, un changement de variable permet de placer la dépendance en $x$ dans le facteur qui est dérivable.

On note $\|f\|_\infty$ la norme uniforme sur $\mathbb R$. Les moyennes de Fourier sont définies par

$$\sigma_n(f)=\frac{1}{n+1}\sum_{j=0}^{n}S_j(f).$$

### Q1

> [!INDICATION]
> Insérer les intégrales des coefficients dans la somme partielle. Regrouper les deux produits trigonométriques du même indice en un seul cosinus.

> [!INDICATION]
> Multiplier la somme de cosinus par $2\sin(u/2)$ avec $u=t-x$. Utiliser ensuite la même idée pour la somme des sinus de demi-fréquences qui intervient dans la moyenne.

#### Solution

La formule d’addition du cosinus et les définitions des coefficients donnent

$$S_n(f)(x)=\frac{1}{\pi}\int_{-\pi}^{\pi}f(t)D_n(t-x)\,dt,$$

où

$$D_n(u)=\frac12+\sum_{k=1}^{n}\cos(ku).$$

Si $u\notin2\pi\mathbb Z$, on multiplie par $2\sin(u/2)$ et on utilise

$$2\sin(u/2)\cos(ku)=\sin((k+1/2)u)-\sin((k-1/2)u).$$

La somme se télescope, y compris le terme constant après multiplication. Ainsi

$$\boxed{S_n(f)(x)=\frac{1}{\pi}\int_{-\pi}^{\pi}f(t)\frac{\sin((2n+1)(t-x)/2)}{2\sin((t-x)/2)}\,dt.}$$

Pour calculer la moyenne des $D_j$, on utilise

$$2\sin(u/2)\sin((j+1/2)u)=\cos(ju)-\cos((j+1)u).$$

En sommant pour $0\le j\le n$ puis en écrivant $1-\cos((n+1)u)$ sous la forme d’un carré de sinus, on obtient

$$\sum_{j=0}^n D_j(u)=\frac{\sin^2((n+1)u/2)}{2\sin^2(u/2)}.$$

Il s’ensuit

$$\boxed{\sigma_n(f)(x)=\frac{1}{\pi(n+1)}\int_{-\pi}^{\pi}f(t)\frac{\sin^2((n+1)(t-x)/2)}{2\sin^2((t-x)/2)}\,dt.}$$

Aux multiples de $2\pi$, les quotients sont prolongés par continuité, puisqu’ils coïncident avec les sommes trigonométriques.

> [!PIEGE]
> Le terme constant dans la somme de Fourier est $a_0/2$. Avec un facteur $1/\pi$ devant l’intégrale, le noyau de la somme partielle commence donc par $1/2$. Tester sur la constante $1$ permet de contrôler les facteurs de normalisation.

### Q2a

> [!INDICATION]
> Calculer les coefficients de Fourier de la constante. Remplacer ensuite $f$ par cette constante dans la formule intégrale de $\sigma_n$.

#### Solution

Pour $f\equiv1$, le coefficient $a_0$ vaut $2$ et tous les autres coefficients sont nuls. Chaque $S_k(f)$ vaut donc $1$, et **$\sigma_n(1)\equiv1$**. En appliquant la deuxième formule de Q1,

$$\boxed{\int_{-\pi}^{\pi}\frac{\sin^2((n+1)(t-x)/2)}{2\sin^2((t-x)/2)}\,dt=\pi(n+1).}$$

### Q2b

> [!INDICATION]
> Passer à la valeur absolue sous l’intégrale et utiliser la positivité du noyau. La question précédente donne la masse qui multiplie la norme de $f$.

#### Solution

Notons $K_n$ le noyau normalisé dans la formule de $\sigma_n$.

$$K_n(u)=\frac{\sin^2((n+1)u/2)}{2\pi(n+1)\sin^2(u/2)}.$$

Ce noyau est positif ou nul et son intégrale sur une période vaut $1$ par Q2a. Pour tout réel $x$,

$$|\sigma_n(f)(x)|\le\|f\|_\infty\int_{-\pi}^{\pi}K_n(t-x)\,dt.$$

On en déduit **$\|\sigma_n(f)\|_\infty\le\|f\|_\infty$**.

### Q3a

> [!INDICATION]
> Vérifier la continuité de la fonction et celle de sa dérivée aux deux raccords. Exploiter ensuite la parité du polynôme pour la normalisation.

#### Solution

Sur $]-\pi,\pi[$, on a $\varphi(t)=\lambda(t^2-\pi^2)^2$. Sur le complément, $\varphi$ est nulle. Le polynôme et sa dérivée $4\lambda t(t^2-\pi^2)$ s’annulent en $-\pi$ et en $\pi$. Les raccords se font donc avec valeur et dérivée nulles. **$\varphi$ est de classe $\mathcal C^1$ sur $\mathbb R$.**

Par parité et intégration du polynôme,

$$\int_{-\pi}^{\pi}(t^2-\pi^2)^2\,dt=2\left(\frac{\pi^5}{5}-\frac{2\pi^5}{3}+\pi^5\right).$$

Le membre de droite vaut $16\pi^5/15$. La normalisation donne

$$\boxed{\lambda=\frac{15}{16\pi^5}.}$$

### Q3b

> [!INDICATION]
> Poser $u=pt$ et comparer le nouvel intervalle d’intégration au support de $\varphi$.

#### Solution

Par le changement de variable $u=pt$,

$$\int_{-\pi}^{\pi}p\varphi(pt)\,dt=\int_{-p\pi}^{p\pi}\varphi(u)\,du.$$

Pour $p\ge2$, l’intervalle d’intégration contient le support de $\varphi$. **L’intégrale vaut $1$.** Cela vaut aussi pour $p=1$.

### Q3c

> [!INDICATION]
> La périodicité se voit directement dans la définition. Pour la dérivation, faire un changement de variable pour que $f$ ne dépende plus de $x$ dans l’intégrande.

> [!INDICATION]
> Pour justifier la dérivation sous l’intégrale, borner $x$ dans un petit voisinage et repérer un intervalle fixe où se concentre l’intégration.

#### Solution

Par définition,

$$f_p(x)=\int_{-\pi}^{\pi} f(x-t)p\varphi(pt)\,dt.$$

Cette intégrale est invariante par remplacement de $x$ par $x+2\pi$, grâce à la périodicité de $f$. Comme $\varphi(pt)$ est nul pour $|t|>\pi/p$, on peut intégrer sur $\mathbb R$ puis poser $y=x-t$.

$$f_p(x)=\int_{\mathbb R} f(y)p\varphi(p(x-y))\,dy.$$

Pour $x$ dans un voisinage borné d’un point quelconque, l’intégrande et sa dérivée par rapport à $x$ sont nuls hors d’un compact commun en $y$. Sur ce compact ils sont continus en $(x,y)$, donc la dérivation sous l’intégrale donne

$$f_p'(x)=\int_{\mathbb R}f(y)p^2\varphi'(p(x-y))\,dy.$$

Cette dérivée est continue par le même contrôle local. **$f_p$ est $2\pi$-périodique et de classe $\mathcal C^1$.**

> [!METHODE]
> À l’étape de la dérivation, la fonction $f$ est seulement continue. Le changement de variable fait porter la dérivée sur $\varphi$. Pour une intégrale à support mobile, on choisit un compact commun aux valeurs voisines de $x$ avant de dériver.

### Q3d

> [!INDICATION]
> Grâce à la masse du noyau, écrire $f_p(x)-f(x)$ comme une moyenne d’écarts. Repérer les valeurs de $t$ qui interviennent dans cette moyenne.

> [!INDICATION]
> La continuité uniforme permet de choisir un même contrôle de ces écarts pour tous les $x$.

#### Solution

Le noyau $t\mapsto p\varphi(pt)$ est positif ou nul, de masse $1$ et porté par $[-\pi/p,\pi/p]$. Ainsi

$$\|f_p-f\|_\infty\le\sup_{\substack{x\in\mathbb R\\|t|\le\pi/p}}|f(x-t)-f(x)|.$$

Par continuité uniforme de $f$, **$f_p$ converge uniformément vers $f$ sur $\mathbb R$**.

Le module de continuité $\omega_f(r)$ est le supremum des écarts de valeurs de $f$ entre des points distants d’au plus $r$. L’estimation donne ici

$$\|f_p-f\|_\infty\le\omega_f(\pi/p).$$

L’effet du lissage se lit donc dans la largeur de son support et dans la régularité de $f$.

### Q4a

> [!INDICATION]
> Pour $g=f_p$, recentrer le noyau et utiliser sa masse pour intégrer la différence entre $g(x+u)$ et $g(x)$.

> [!INDICATION]
> Découper selon que $|u|$ est petit ou séparé de zéro. Près de zéro, utiliser la dérivée de $g$. Ailleurs, borner le dénominateur du noyau loin de zéro.

> [!INDICATION]
> Pour revenir à $f$, insérer $\sigma_n(f_p)$ et $f_p$ dans la différence à estimer. Utiliser l’inégalité de Q2b sur $f-f_p$.

#### Solution

Fixons $p\ge1$ et posons $g=f_p$. Dans la formule de Q1, on pose $u=t-x$ et on ramène l’intégrale à $[-\pi,\pi]$ par périodicité. La masse de $K_n$ vaut $1$, donc

$$\sigma_n(g)(x)-g(x)=\int_{-\pi}^{\pi}(g(x+u)-g(x))K_n(u)\,du.$$

Fixons $0<\delta<\pi$. La dérivée de $g$ est continue et périodique, donc bornée. Sur $|u|\le\delta$, l’écart est majoré par $\|g'\|_\infty\delta$. Sur $\delta\le |u|\le\pi$, on a

$$K_n(u)\le\frac{1}{2\pi(n+1)\sin^2(\delta/2)}.$$

En intégrant ces majorations,

$$\|\sigma_n(g)-g\|_\infty\le\|g'\|_\infty\delta+\frac{2\|g\|_\infty}{(n+1)\sin^2(\delta/2)}.$$

On choisit $\delta$ assez petit puis $n$ assez grand. **Pour chaque $p$, $\sigma_n(f_p)$ converge uniformément vers $f_p$.**

Par linéarité et Q2b,

$$\|\sigma_n(f)-f\|_\infty\le 2\|f_p-f\|_\infty+\|\sigma_n(f_p)-f_p\|_\infty.$$

On fixe $p$ pour rendre le premier terme arbitrairement petit par Q3d, puis on fait tendre $n$ vers l’infini. **$\sigma_n(f)$ converge uniformément vers $f$.**

Pour expliciter l’ordre des choix, fixons une erreur $\varepsilon>0$. On choisit $p$ de sorte que $2\|f_p-f\|_\infty<\varepsilon/2$. Pour ce $p$, la convergence de $\sigma_n(f_p)$ permet de prendre $n$ assez grand pour rendre le dernier terme inférieur à $\varepsilon/2$. Toute la majoration est alors uniforme en $x$.

Le découpage de l’intégrale a aussi une version directe pour une fonction continue et périodique. La continuité uniforme majore l’écart sur $|u|\le\delta$ par $\omega_f(\delta)$. La majoration sur le complément reste la même.

> [!METHODE]
> Dans la première estimation, la coupure se choisit avant $n$. Dans la seconde, le lissage se choisit avant $n$. Chaque choix maintient fixées les constantes qui peuvent dépendre de la coupure ou de la fonction lissée.

### Q4b

> [!INDICATION]
> Évaluer les sommes de Fourier au point où tous les sinus s’annulent et tous les cosinus valent $1$.

> [!INDICATION]
> Identifier $s$, $Ts$ et $v$ dans les notations de la partie II. Chercher le résultat qui demande seulement la convergence en moyenne de $s$.

#### Solution

Posons $u_0=a_0/2$ et $u_k=a_k$ pour $k\ge1$. La somme partielle $s_n$ de cette série vaut $S_n(f)(0)$, et $(Ts)_n=\sigma_n(f)(0)$ tend vers $f(0)$ par Q4a. Le résultat de II.2c s’applique. Puisque $v_n=n a_n$ y compris à l’indice $0$, **la suite de terme général $n a_n$ converge en moyenne itérée vers zéro**.

### Q5a

> [!INDICATION]
> Le point d’évaluation varie avec $n$. Encadrer l’erreur en ce point par l’erreur uniforme, puis utiliser l’imparité à l’origine.

#### Solution

Posons $x_n=\pi/(2(n+1))$. On a $x_n\to0$ et $f(0)=0$ par imparité. Ainsi

$$|\sigma_n(f)(x_n)|\le\|\sigma_n(f)-f\|_\infty+|f(x_n)|.$$

Les deux termes tendent vers zéro par Q4a et par continuité. **$\sigma_n(f)(x_n)$ tend vers zéro.**

> [!PIEGE]
> Le point $x_n$ dépend de $n$. Pour passer à la limite le long de ces points, on utilise la borne d’erreur uniforme, valable simultanément pour toutes les abscisses.

### Q5b

> [!INDICATION]
> Étudier le signe de la dérivée seconde et comparer le graphe à la corde entre les extrémités de l’intervalle.

#### Solution

Le sinus est concave sur $[0,\pi/2]$ puisque sa dérivée seconde est $-\sin x\le0$. Le graphe est au-dessus de la corde joignant $(0,0)$ et $(\pi/2,1)$. Sur cet intervalle,

$$\boxed{\sin x\ge\frac{2x}{\pi}.}$$

### Q5c

> [!INDICATION]
> Écrire la moyenne de Fourier comme somme pondérée et l’évaluer au point de Q5a. Vérifier que tous les arguments des sinus sont dans l’intervalle de Q5b.

> [!INDICATION]
> Utiliser le signe des coefficients pour conserver le sens de l’inégalité en sommant les minorations.

#### Solution

L’imparité de $f$ implique que les $a_k$ sont nuls. Dans la moyenne des $S_j(f)$, le terme d’indice $k$ figure $n+1-k$ fois, d’où

$$\sigma_n(f)(x)=\sum_{k=1}^n\left(1-\frac{k}{n+1}\right)b_k\sin(kx).$$

Pour $k\le n$, on a $kx_n\in[0,\pi/2]$. Par Q5b, $\sin(kx_n)\ge k/(n+1)$. Comme les poids et les $b_k$ sont positifs ou nuls, l’expression pondérée est positive ou nulle et vérifie

$$\frac{1}{n+1}\sum_{k=0}^{n}\left(1-\frac{k}{n+1}\right)k b_k\le\sigma_n(f)(x_n).$$

Par Q5a, **l’expression pondérée tend vers zéro**.

Le choix de $x_n$ ramène les premiers sinus dans la zone où la corde donne un minorant linéaire. C’est ce qui convertit les valeurs de $\sigma_n(f)$ en information sur les coefficients $k b_k$. Chaque terme du minorant contribue avec le même signe.

### Q5d

> [!INDICATION]
> Les poids ne sont pas tous bien minorés quand le rang de la moyenne est $n$. Chercher un rang plus grand tel que les poids des seuls indices jusqu’à $n$ soient uniformément séparés de zéro.

#### Solution

Notons $W_m$ l’expression pondérée de Q5c à l’indice $m$. À l’indice $m=2n+1$, les poids $1-k/(m+1)$ sont au moins $1/2$ jusqu’à $k=n$. La positivité de tous les termes donne

$$W_{2n+1}\ge\frac{1}{4(n+1)}\sum_{k=0}^{n}k b_k.$$

On a $W_{2n+1}\to0$ par Q5c. **La suite $(n b_n)$ converge en moyenne vers zéro.**

> [!METHODE]
> Pour contrôler une somme jusqu’à $n$ à partir d’une moyenne pondérée, cherchez un rang où chaque terme utile reçoit un poids comparable à $1/(n+1)$. La positivité permet alors d’écarter les termes ajoutés.

### Q5e

> [!INDICATION]
> Calculer coefficient par coefficient l’écart entre la somme partielle et sa moyenne. Majorer le sinus en module, puis identifier la somme qui contrôle la norme uniforme.

#### Solution

La différence entre $S_n(f)$ et $\sigma_n(f)$ s’écrit

$$S_n(f)(x)-\sigma_n(f)(x)=\frac{1}{n+1}\sum_{k=1}^{n}k b_k\sin(kx).$$

Comme $b_k\ge0$,

$$\|S_n(f)-\sigma_n(f)\|_\infty\le\frac{1}{n+1}\sum_{k=1}^n k b_k.$$

Le majorant tend vers zéro par Q5d. Avec Q4a, on conclut que **$S_n(f)$ converge uniformément vers $f$ sur $\mathbb R$**.

## Bilan

- **Moyennes et séries.** Savoir couper une somme en un début fixe et une queue, inverser une moyenne par différences et exploiter une hypothèse de décroissance. L’identité de II.1a permet ensuite de distinguer la convergence des sommes partielles de leur convergence en moyenne.
- **Coefficients de Fourier.** Retrouver l’inégalité de Bessel par orthogonalité sur une période. Retenir aussi la translation d’une demi-période de l’exponentielle pour contrôler un coefficient par la continuité uniforme de la fonction.
- **Convergence uniforme.** Pour un noyau positif de masse $1$, estimer l’écart à la fonction en séparant une zone proche de zéro et son complément. Lorsque la convergence est d’abord établie pour des fonctions lissées, utiliser la contraction pour passer à la limite dans l’approximation.
- **Poids de Fejér.** Avec des coefficients de sinus positifs ou nuls, l’évaluation en un point proche de zéro contrôle une moyenne pondérée. Le changement de rang de III.5d permet de réutiliser cette information pour la moyenne ordinaire, puis pour l’écart aux sommes partielles.
