# X MP — Première composition de mathématiques 1998 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures et se déroule sans calculatrice. Les quinze questions suivent quatre étapes.

- **Q1 à Q5.** Calculer les premières sommes $L_p$ et contrôler les restes jusqu’au cercle unité. Q5 introduit une sommation par parties qui resservira en Q12.
- **Q6 à Q8.** Étudier la série de Dirichlet sur l’axe réel, justifier ses dérivées et sommer une famille double pour obtenir le développement de Taylor.
- **Q9 à Q12.** Regrouper des tuples selon leur dernier indice et déterminer quelles listes d’exposants permettent de sommer en $1$. La récurrence de Q11 est le passage le plus délicat.
- **Q13 à Q15.** Transformer une intégrale itérée en une série multiple. Il faut traiter le calcul pour $t<1$ puis le passage à la borne $t=1$.

Q1 à Q4, Q6 et Q11a donnent des résultats courts à établir dès la première lecture. Gardez du temps pour détailler le passage de Q11b du rang $k$ au rang $k-1$, puis réutilisez à chaque étape de la dernière partie le même argument d’intégrabilité.

## Première partie

**Rappel de cours.** Une série entière se dérive terme à terme à l’intérieur de son rayon. La somme géométrique fournit aussi des sommes partielles explicites. Sur le cercle unité, où les modules des puissances valent $1$, la sommation par parties exploite l’oscillation de ces puissances.

### Q1

> [!INDICATION]
> Calculez le rapport de deux termes consécutifs en module et repérez les valeurs de $|z|$ pour lesquelles le critère de d’Alembert tranche.

#### Solution

Le rapport des coefficients successifs vaut

$$\frac{(n+1)^{-p}}{n^{-p}}=\left(\frac{n}{n+1}\right)^p$$

Il tend vers $1$. Par la règle de d’Alembert, la série converge absolument pour $|z|<1$ et diverge pour $|z|>1$. Son rayon est donc

$$\boxed{R_p=1}$$

### Q2

> [!INDICATION]
> Reconnaissez la série géométrique dans $L_0$. Pour $L_1$, dérivez dans l’intervalle de convergence.

> [!INDICATION]
> Après la dérivation, fixez la constante d’intégration en regardant la valeur à l’origine.

#### Solution

La série géométrique donne, pour $|x|<1$,

$$\boxed{L_0(x)=\frac{x}{1-x}}$$

La dérivation terme à terme de $L_1$ dans son intervalle de convergence donne

$$L_1'(x)=\sum_{n=1}^\infty x^{n-1}$$

Cette somme vaut $1/(1-x)$. Comme $L_1(0)=0$, on obtient

$$\boxed{L_1(x)=-\ln(1-x)}$$

> [!METHODE]
> Un facteur $n$ au dénominateur apparaît lorsqu’on intègre un monôme de degré $n-1$. Dans ce sens, on peut aussi partir de la série géométrique, l’intégrer de $0$ à $x$ et retrouver $L_1$.

### Q3

> [!INDICATION]
> Suivez l’effet de la dérivation sur la puissance de $x$ et sur l’exposant de $n$. Traitez la valeur en $0$ en lisant un coefficient.

#### Solution

Pour $p\ge 1$, on dérive la série entière sur $]-1,1[$.

$$L_p'(x)=\sum_{n=1}^\infty \frac{x^{n-1}}{n^{p-1}}$$

Il en résulte

$$\boxed{xL_p'(x)=L_{p-1}(x)}$$

Pour $x\ne0$, on en déduit $L_p'(x)=L_{p-1}(x)/x$. En $0$, le coefficient de degré $1$ donne $\boxed{L_p'(0)=1}$.

### Q4

> [!INDICATION]
> Identifiez une série de Riemann et traduisez le seuil de convergence pour un exposant entier.

#### Solution

D’après le critère des séries de Riemann, la somme $\sum_{n=1}^\infty n^{-p}$ est finie si et seulement si $p>1$. Pour les entiers considérés, **la condition est $p\ge2$**.

### Q5

> [!INDICATION]
> En a), exprimez une puissance à l’aide de deux sommes $A_n$ successives. Décalez un indice pour faire apparaître les poids intérieurs et les deux termes de bord.

> [!INDICATION]
> En b), bornez les sommes géométriques à l’aide de $|1-z|$. Pour contrôler le reste, faites télescoper les différences des poids.

#### Solution

**a)** Par définition, $z^n=A_n(z)-A_{n-1}(z)$. Notons $R_{q,r}(z)=\sum_{n=q}^r z^n/n$. En substituant la différence dans cette somme et en décalant l’indice de la seconde contribution, on trouve

$$R_{q,r}(z)=-\frac{A_{q-1}(z)}q+\sum_{n=q}^{r-1}\left(\frac1n-\frac1{n+1}\right)A_n(z)+\frac{A_r(z)}r$$

On peut donc choisir $u_{q-1}=-1/q$ et $u_r=1/r$. Pour $q\le n<r$, on prend $u_n=1/n-1/(n+1)$. Ce choix convient aussi pour $q=r$, où la somme intermédiaire est vide.

**b)** Pour $|z|\le1$ et $z\ne1$, la somme géométrique donne

$$A_n(z)=\frac{z(1-z^n)}{1-z}$$

En particulier $|A_n(z)|\le2/|1-z|$. L’identité du a) reste valable sur le disque fermé. Les différences $1/n-1/(n+1)$ sont positives. Leur somme de $q$ à $r-1$ vaut $1/q-1/r$. Ainsi

$$|R_{q,r}(z)|\le\frac{4}{q|1-z|}$$

Le critère de Cauchy donne **la convergence pour tout $z$ du disque fermé privé de $1$ et la convergence uniforme sur toute partie de ce disque à distance strictement positive de $1$**. Cela inclut tout disque fermé de centre $0$ et de rayon inférieur à $1$, ainsi que tout arc fermé du cercle unité évitant $1$.

> [!METHODE]
> Dans une sommation par parties, une suite porte les oscillations et l’autre fournit des différences que l’on peut sommer. Pour obtenir un résultat uniforme, la borne sur les sommes partielles de la première suite doit être commune à tous les paramètres considérés.

> [!PIEGE]
> Au voisinage de $1$, la borne géométrique dépend fortement de $z$. On fixe une distance minimale à $1$ avant d’utiliser le critère de Cauchy uniforme.

## Deuxième partie

**Rappel de cours.** Sur chaque segment, la convergence normale des séries de dérivées permet de dériver terme à terme si la série de départ converge en un point. On peut itérer ce résultat en contrôlant chaque ordre. Pour une famille double positive, la somme se calcule dans l’un ou l’autre ordre, avec une valeur finie ou infinie. Pour une famille signée, la sommabilité des valeurs absolues justifie l’échange.

### Q6

> [!INDICATION]
> Écrivez $n^{-z}$ sous forme exponentielle et prenez le module avant d’appliquer le critère des séries de Riemann.

#### Solution

Par définition, $n^{-z}=\exp(-z\ln n)$, avec le logarithme réel de l’entier positif $n$. On a

$$|n^{-z}|=n^{-\operatorname{Re}z}$$

D’après le critère de Riemann, **la série converge absolument si et seulement si $\operatorname{Re}z>1$**.

### Q7

> [!INDICATION]
> Sur un intervalle éloigné de $1$, calculez d’abord la dérivée d’ordre $k$ d’un terme. Identifiez le facteur qui gêne la comparaison à une série de Riemann.

> [!INDICATION]
> Absorbez la puissance de $\ln n$ dans une petite puissance de $n$, en gardant un exposant final strictement supérieur à $1$.

#### Solution

Posons $g_n(x)=n^{-x}$. Pour tout entier $k\ge0$,

$$g_n^{(k)}(x)=\frac{(-\ln n)^k}{n^x}$$

Au rang $k=0$, la puissance de degré zéro vaut $1$, y compris pour $n=1$.

Fixons $a>1$ et posons $\eta=(a-1)/2$. Pour $x\ge a$, l’inégalité $u^k/k!\le e^u$ appliquée à $u=\eta\ln n$ donne

$$|g_n^{(k)}(x)|\le \frac{k!}{\eta^k\,n^{(a+1)/2}}$$

L’exposant $(a+1)/2$ est strictement supérieur à $1$. Les séries de fonctions et de toutes leurs dérivées convergent donc normalement sur $[a,+\infty[$. Le théorème de dérivation terme à terme, appliqué sur les segments de $]1,+\infty[$, montre que $f$ est de classe $C^\infty$ avec

$$\boxed{f^{(k)}(x)=\sum_{n=1}^\infty \frac{(-\ln n)^k}{n^x}}$$

> [!METHODE]
> Pour majorer des dérivées d’ordre fixé sur un segment, choisissez d’abord la borne inférieure $a$ du paramètre. La marge entre $a$ et $1$ permet de compenser les facteurs logarithmiques. Ici, prendre $\eta=(a-1)/2$ laisse une marge strictement positive.

### Q8

> [!INDICATION]
> Pour la sommabilité, prenez les valeurs absolues avant de choisir l’ordre des sommations. Reconnaissez d’abord une exponentielle à $n$ fixé.

> [!INDICATION]
> Dans le domaine ainsi trouvé, comparez les deux résultats obtenus selon l’indice par lequel vous commencez la sommation.

#### Solution

**a)** On a $u_{n,k}=(-h\ln n)^k/(k!n^x)$. Pour $n$ fixé, la série exponentielle donne

$$\sum_{k=0}^\infty |u_{n,k}|=n^{-(x-|h|)}$$

La famille des valeurs absolues est positive. Sa somme est finie exactement quand la somme de ces lignes est finie. Le critère de Riemann donne donc **la sommabilité si et seulement si $|h|<x-1$**.

**b)** Supposons $|h|<x-1$. Par Q7, la somme en $n$ de la colonne d’indice $k$ est $f^{(k)}(x)h^k/k!$. La sommabilité du a) garantit la convergence absolue de la série de ces sommes. Le rayon de Taylor est donc au moins $x-1$. En sommant d’abord en $k$, on obtient

$$\sum_{k=0}^\infty u_{n,k}=\frac{e^{-h\ln n}}{n^x}$$

Comme $x+h>1$, la somme en $n$ de cette expression est $f(x+h)$. Ainsi

$$\boxed{\sum_{k=0}^\infty\frac{f^{(k)}(x)}{k!}\,h^k=f(x+h)}$$

Pour $h$ réel fixé, les termes $u_{n,k}$ d’une même colonne ont un signe constant en $n$. Par conséquent

$$\sum_{k=0}^\infty\left|\frac{f^{(k)}(x)}{k!}h^k\right|=\sum_{(n,k)\in\mathbb N^*\times\mathbb N}|u_{n,k}|$$

La série des modules converge exactement pour $|h|<x-1$ d’après le a). Le rayon est donc exactement $x-1$.

> [!PIEGE]
> La convergence des sommes prises dans un premier ordre laisse ouverte la question de l’autre ordre. Pour les termes signés, vérifiez la sommabilité des valeurs absolues avant de permuter les sommes.

## Troisième partie

**Rappel de cours.** Une famille sommable peut être regroupée par paquets. Pour des poids positifs, la somme des paquets se calcule même quand elle est infinie. La comparaison intégrale d’une série positive décroissante peut fournir un encadrement de son reste, ce qui permet ici de réduire le nombre d’indices.

### Q9

> [!INDICATION]
> Regroupez les tuples qui ont le même exposant de $z$. Comptez les possibilités pour leurs autres indices et majorez chaque poids.

> [!INDICATION]
> Une fois la sommabilité acquise, identifiez le coefficient de $z^n$ en additionnant les poids du paquet correspondant.

#### Solution

On note $I$ l’ensemble des tuples d’entiers strictement positifs $n_1<\cdots<n_k$.

À dernier indice $n_k=n$ fixé, il y a $\binom{n-1}{k-1}$ choix des indices précédents. Chaque dénominateur $n_1^{p_1}\cdots n_k^{p_k}$ est au moins égal à $1$. Par conséquent

$$\sum_{(n_1,\ldots,n_k)\in I}\left|\frac{z^{n_k}}{n_1^{p_1}\cdots n_k^{p_k}}\right|\le\sum_{n=k}^\infty n^{k-1}|z|^n$$

La majorante converge pour $|z|<1$. La famille est donc sommable et le regroupement selon $n_k$ donne

$$\boxed{L_{p_1,\ldots,p_k}(z)=\sum_{n=k}^\infty a_n z^n}$$

Pour $n\ge k$, le coefficient vaut

$$\boxed{a_n=\frac1{n^{p_k}}\sum_{0<n_1<\cdots<n_{k-1}<n}\prod_{j=1}^{k-1}\frac1{n_j^{p_j}}}$$

Pour $n<k$, le coefficient est nul. Si $k=1$, la somme intérieure comporte le seul tuple vide, de produit $1$.

> [!METHODE]
> Dans une famille de monômes, regrouper par degré permet de faire deux calculs à la fois. Le nombre de termes dans un paquet, associé à la borne sur leurs poids, donne un majorant de la série des modules. Le calcul exact des poids de ce même paquet donne le coefficient.

### Q10

> [!INDICATION]
> Pour la borne supérieure du rayon, conservez dans chaque coefficient la contribution d’un seul tuple. Choisissez des indices initiaux qui restent fixes quand $n$ augmente.

#### Solution

Pour chaque $n\ge k$, le tuple $(1,2,\ldots,k-1,n)$ est admissible. Sa contribution donne

$$a_n\ge \frac1{n^{p_k}}\prod_{j=1}^{k-1}\frac1{j^{p_j}}$$

Pour $|z|>1$, cette borne multipliée par $|z|^n$ tend vers $+\infty$. Le terme général $a_nz^n$ ne tend donc pas vers $0$. Avec Q9, cela donne **un rayon de convergence égal à $1$**.

### Q11

> [!INDICATION]
> Pour a), comparez chaque terme à deux aires obtenues sur des intervalles de longueur $1$ situés de part et d’autre de son indice.

> [!INDICATION]
> Pour b), commencez la sommation par le dernier indice. Quand le reste est fini, utilisez les deux bornes du a) pour faire réapparaître une somme à un indice de moins.

#### Solution

**a)** La fonction $t\mapsto t^{-p}$ est décroissante. Son intégrale sur $[n,n+1]$ vaut au plus $n^{-p}$. Sur $[n-1,n]$, elle vaut au moins $n^{-p}$.

Pour $p\ge2$ et $m\ge1$, la sommation puis le calcul des intégrales donnent les deux bornes demandées.

$$\frac1{(p-1)(m+1)^{p-1}}\le\sum_{n=m+1}^\infty\frac1{n^p}$$

$$\sum_{n=m+1}^\infty\frac1{n^p}\le\frac1{(p-1)m^{p-1}}$$

**b)** La condition de convergence est que, pour chaque $j$ de $1$ à $k$,

$$\boxed{\sum_{i=k-j+1}^{k} p_i>j}$$

Pour $k=1$, c’est Q4. Supposons $k\ge2$ et le critère établi au rang $k-1$.

Si $p_k\le1$, on fixe un tuple admissible des $k-1$ premiers indices. La somme en $n_k>n_{k-1}$ diverge, ce qui entraîne la divergence de la somme totale de termes positifs. La condition échoue alors pour $j=1$.

Supposons $p_k\ge2$. Le a) encadre le reste $\sum_{n>m}n^{-p_k}$. Comme $m+1\le2m$, on obtient deux bornes qui sont des multiples strictement positifs de $m^{1-p_k}$, avec des constantes indépendantes de $m$.

En sommant d’abord en $n_k$, on ramène donc la convergence à celle de la somme au rang $k-1$ pour les exposants $(p_1,\ldots,p_{k-2},p_{k-1}+p_k-1)$. Pour $1\le j\le k-1$, notons $S_j'$ la somme des $j$ derniers exposants de cette liste.

$$S_j'=\sum_{i=k-j}^{k}p_i-1$$

L’hypothèse de récurrence demande que cette expression dépasse $j$. Ce sont exactement les conditions de longueurs $2$ à $k$ pour la liste initiale. Celle de longueur $1$ est satisfaite par $p_k\ge2$. Cela achève la récurrence.

> [!PIEGE]
> Pour plusieurs indices, la condition sur le seul dernier exposant peut être insuffisante. Prenez $(p_1,p_2)=(0,2)$. Le coefficient de degré $n$ vaut $(n-1)/n^2$ pour $n\ge2$. Sa somme diverge par comparaison à la série harmonique. Le test de longueur $2$ rend compte de cette divergence.

> [!METHODE]
> Les deux bornes du reste servent à démontrer une équivalence de convergence. Après élimination du dernier indice, le nouvel exposant combine les deux derniers et perd une unité. Réécrire chaque inégalité du problème réduit dans les variables initiales évite de manquer une condition.

### Q12

> [!INDICATION]
> Écrivez les coefficients à l’aide d’une somme harmonique partielle. Retrouvez les deux propriétés des poids de Q5 qui permettaient de borner le reste.

> [!INDICATION]
> Pour étudier la monotonie, calculez la différence de deux coefficients successifs en exprimant la nouvelle somme harmonique à partir de l’ancienne.

#### Solution

**Oui.** Notons $H_m=\sum_{j=1}^m1/j$ avec $H_0=0$. Par Q9, le coefficient de $z^n$ dans $L_{1,1}(z)$ est

$$a_n=\frac{H_{n-1}}n$$

L’inégalité $H_m\le1+\ln m$ pour $m\ge1$, obtenue par comparaison intégrale, donne $a_n\to0$. Pour $n\ge2$, on a

$$a_n-a_{n+1}=\frac{H_{n-1}-1}{n(n+1)}$$

La différence est positive ou nulle. Pour $r\ge q\ge2$, posons $R_{q,r}(z)=\sum_{n=q}^{r}a_nz^n$. On applique la transformation de Q5 avec ces coefficients.

$$R_{q,r}(z)=-a_qA_{q-1}(z)+\sum_{n=q}^{r-1}(a_n-a_{n+1})A_n(z)+a_r A_r(z)$$

La somme des différences vaut $a_q-a_r$, d’où, pour $|z|\le1$ et $z\ne1$,

$$|R_{q,r}(z)|\le\frac{4a_q}{|1-z|}$$

**La série entière regroupée converge sur le disque fermé privé de $1$ et uniformément sur toute partie à distance strictement positive de $1$.**

À partir du rang $2$, on a $a_n\ge1/n$. La série diverge donc en $1$ et converge conditionnellement aux autres points du cercle unité. Sur tout le cercle, la somme des valeurs absolues de la famille à deux indices vaut $\sum_{n=2}^\infty a_n$ et diverge.

> [!METHODE]
> Au bord du disque, distinguez les termes de la famille indexée par les tuples et les termes de la série ordonnée par degré. Les valeurs absolues testent la sommabilité de la famille, tandis que la régularité des coefficients regroupés permet ici d’utiliser les oscillations de $z^n$.

## Quatrième partie

**Rappel de cours.** Un produit de séries entières se calcule par produit de Cauchy à l’intérieur du disque commun de convergence. Pour traiter une intégrale jusqu’au bord, on étudie séparément l’intégrabilité à la borne et la continuité de la somme obtenue en développant à l’intérieur.

### Q13

> [!INDICATION]
> Calculez l’intégrale intérieure et étudiez séparément son quotient par $x$ aux deux bornes de l’intervalle.

> [!INDICATION]
> Reconnaissez ensuite la dérivée d’une fonction de la première partie. Pour atteindre $t=1$, vérifiez la continuité de la somme à cette borne.

#### Solution

Pour une fonction $g$ continue sur $[0,1]$, introduisons, sur $0<x<1$,

$$K_g(x)=\frac1x\int_0^x\frac{g(y)}{y-1}\,dy$$

En $0$, la moyenne intégrale tend vers $-g(0)$, qui définit le prolongement continu. En posant $M=\sup_{[0,1]}|g|$, on a

$$|K_g(x)|\le M\frac{-\ln(1-x)}x$$

Pour $x\ge1/2$, le membre de droite est majoré par $2M[-\ln(1-x)]$, intégrable au voisinage de $1$. Ainsi, la fonction

$$T(g)(t)=\int_0^t K_g(x)\,dx$$

est définie et continue sur $[0,1]$, avec une intégrale extérieure absolument convergente en $t=1$. L’intégrale intérieure est évaluée seulement pour $x<1$.

Pour Q13, on prend $g=1$. Le calcul de l’intégrale intérieure et Q2 donnent

$$K_1(x)=\frac{\ln(1-x)}x$$

Par Q3, cette expression vaut $-L_2'(x)$ sur $]0,1[$. Comme $L_2(0)=0$, l’intégration donne $\Phi_1(t)=-L_2(t)$ pour $0\le t<1$.

La série de $L_2$ converge normalement sur $[0,1]$ par Q4. Par continuité, on obtient sur tout $[0,1]$

$$\boxed{\Phi_1(t)=-L_2(t)}$$

> [!PIEGE]
> Près de $0$, interprétez le quotient par $x$ comme une moyenne intégrale. À l’autre extrémité, c’est l’intégrale extérieure qu’il faut faire converger. Une majoration intégrable de son intégrande suffit, même si l’intégrale intérieure tend vers $-\infty$ quand $x$ tend vers $1$ en Q13.

### Q14

> [!INDICATION]
> Reprenez le majorant de Q13 avec une fonction continue au numérateur. Sur un segment qui s’arrête avant $1$, développez le noyau en série géométrique.

> [!INDICATION]
> Suivez le degré après chaque intégration et après la division par $x$. Regroupez le produit par degré en conservant la contrainte sur l’ancien indice.

#### Solution

La fonction $\Phi_1$ est continue sur $[0,1]$. D’après Q13, $K_{\Phi_1}$ est intégrable sur $[0,t]$ pour chaque $t\in[0,1]$. On a donc $\Phi_2=T(\Phi_1)$.

Pour le calcul, considérons une fonction $g$ continue sur $[0,1]$. On suppose qu’elle admet sur $[0,1[$ un développement $g(y)=\sum_{j=0}^\infty c_j y^j$ de rayon au moins $1$. Pour $n\ge1$, posons

$$C_n=\sum_{j=0}^{n-1}c_j$$

En multipliant par la série géométrique, on obtient

$$\frac{g(y)}{y-1}=-\sum_{n=1}^\infty C_n y^{n-1}$$

Pour tout $0<t<1$, le produit des séries et les deux intégrations terme à terme se justifient par convergence normale sur $[0,t]$. Après la première intégration, la division par $x$ redonne une série entière de rayon au moins $1$, avec le prolongement en $0$ de Q13. On a donc, pour $0\le t<1$,

$$T(g)(t)=-\sum_{n=1}^\infty C_n\frac{t^n}{n^2}$$

Pour $g=\Phi_1$, le terme constant est nul. On a $c_j=-1/j^2$ pour $j\ge1$. Il vient

$$\Phi_2(t)=\sum_{0<j<n}\frac{t^n}{j^2n^2}$$

C’est la série $L_{2,2}(t)$. La convergence en $1$ de la somme de ses coefficients découle de Q11. La série converge donc normalement sur $[0,1]$. Par continuité de $\Phi_2$ et de cette somme, on a sur $[0,1]$

$$\boxed{\Phi_2(t)=L_{2,2}(t)}$$

> [!METHODE]
> Dans le produit avec la série géométrique, un ancien monôme de degré $j$ contribue au terme de degré $n-1$ pour chaque $n>j$. Le même entier $n$ apparaît au dénominateur lors de chacune des deux intégrations, puisque la division par $x$ ramène entre les deux le degré à $n-1$.

### Q15

> [!INDICATION]
> Réutilisez la formule de Q14 qui donne l’action de l’intégrale itérée sur les coefficients d’une série entière.

> [!INDICATION]
> Dans l’hérédité, repérez la contrainte entre le nouvel indice et le dernier indice du tuple initial. Pour l’égalité à la borne, pensez au critère de Q11.

#### Solution

La récurrence s’écrit $\Phi_{k+1}=T(\Phi_k)$. D’après Q13 et la continuité de $\Phi_1$, elle définit des fonctions continues sur $[0,1]$ à tous les rangs.

Montrons par récurrence que, pour chaque $k\ge1$,

$$\boxed{\Phi_k(t)=(-1)^k L_{\underbrace{2,\ldots,2}_{k\text{ indices}}}(t)}$$

Le rang $1$ est Q13. Supposons la formule vraie au rang $k$. D’après Q9, le coefficient $c_j$ de $\Phi_k$ se calcule à partir des tuples dont le dernier indice vaut $j$. Il est égal à la somme de leurs poids multipliée par $(-1)^k$. Par conséquent

$$C_n=(-1)^k\sum_{0<n_1<\cdots<n_k<n}\prod_{i=1}^{k}\frac1{n_i^2}$$

La formule de Q14 ajoute le facteur $-t^n/n^2$. On retrouve donc $(-1)^{k+1}L_{2,\ldots,2}(t)$ avec $k+1$ indices, pour $0\le t<1$.

Comme tous les exposants valent $2$, Q11 donne la convergence normale sur $[0,1]$ par sommabilité des coefficients. La continuité prolonge l’identité à $t=1$.

> [!METHODE]
> Pour une récurrence avec une intégrale impropre, établissez d’abord que l’opérateur conserve l’espace de fonctions choisi, ici les fonctions continues sur $[0,1]$. La récurrence sur l’expression explicite peut alors s’appuyer à chaque rang sur cette propriété.

## Bilan

- **Contrôler les restes.** Pour les séries oscillantes, recherchez des sommes partielles bornées et un poids de signe constant décroissant vers zéro. Q5 et Q12 illustrent comment passer d’une borne ponctuelle à une convergence uniforme sur des ensembles bien choisis.
- **Justifier les échanges.** Pour les dérivations et intégrations terme à terme à l’intérieur du domaine, cherchez une majoration par une série numérique convergente sur chaque segment concerné. Un calcul de la somme des valeurs absolues justifie les permutations de sommes en Q8 et Q9.
- **Réduire une somme multiple.** Le regroupement par dernier indice donne les coefficients. Pour tester la convergence en $1$, Q11 montre comment éliminer un indice grâce à un encadrement du reste.
- **Passer à une borne singulière.** Dans Q13 à Q15, combinez le contrôle de l’intégrale impropre et la convergence normale de la série jusqu’à la borne. Revoyez la comparaison intégrale, les produits de Cauchy, la sommation par parties et le théorème de dérivation des séries de fonctions.
