# Mines-Ponts MP — Maths 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e7e0ac59db5ae40fba6655e1433c1b624c8bad95#diff-f572f63a4d09a8b6eaef927dcfcf03e4102267391e33c147a6f4259a7a7c3dba) |

## Présentation du sujet

Comment dénombrer les partitions d'un très grand entier sans les énumérer ? Pour une taille de part $k$, les multiplicités possibles sont $0,1,2,\ldots$ : elles sont codées par les puissances $1,z^k,z^{2k},\ldots$. Le produit de ces séries géométriques contient donc l'information cherchée. La difficulté est de retrouver, à partir de ce produit, non seulement l'ordre de grandeur de $p_n$, mais sa **constante multiplicative exacte**.

- **A et B (Q1–Q7)** : construire le produit sur le disque unité, identifier ses coefficients, puis isoler $p_n$ par une intégrale sur un cercle de rayon $e^{-t}$.
- **C (Q8–Q9)** : borner le module de l'intégrande en fonction de l'écart à l'angle nul.
- **D (Q10–Q12)** : approcher des sommes par des intégrales avec un reste. Ces estimations fixeront l'échelle angulaire pertinente.
- **E (Q13–Q21)** : relier les dérivées d'une fonction caractéristique aux moments d'une loi géométrique. Un contrôle du moment d'ordre quatre permet de comparer une fonction caractéristique centrée à une exponentielle gaussienne.
- **F et G (Q22–Q27)** : appliquer cette comparaison facteur par facteur, intégrer la limite et rassembler les constantes.

**Gestion des trois heures.** Une répartition possible est de consacrer 40 minutes à A–B, 35 à C–D, 45 à E, 50 à F–G et 10 à la relecture. Les questions Q1–Q5, Q12–Q15, Q19 et Q22 offrent des entrées directes. Si la majoration de Q23 bloque, son résultat permet de reprendre en Q24. Il est utile de réserver du temps à Q27 : une fois les estimations acquises, la conclusion ne demande qu'un changement de variable et un calcul de constantes.

## Partie A — Fonctions $L$ et $P$

On travaille dans $D=\{z\in\mathbb C:|z|<1\}$. La série $L$ joue le rôle d'un logarithme, mais tout se démontre avec des séries et des dérivées de fonctions d'une **variable réelle**.

### Q1
> [!INDICATION]
> Pour la convergence, comparer les modules à une série de référence. Pour la somme réelle, chercher une série plus simple dont celle de l'énoncé soit la primitive nulle en zéro.

#### Solution
Fixons $z\in D$. La série des $|z|^n$ converge et $|z^n/n|\le |z|^n$ pour $n\ge1$. Cela prouve la convergence absolue de la série définissant $L(z)$.

Si $x\in(-1,1)$, tout point du segment entre $0$ et $x$ est de module au plus $|x|<1$. On peut donc intégrer terme à terme la série géométrique $\sum_{j\ge0}s^j$ sur ce segment :
$$\begin{aligned}
L(x)&=\int_0^x\sum_{j\ge0}s^j\,ds\\
&=\int_0^x\frac{ds}{1-s}\\
&=-\ln(1-x).
\end{aligned}$$
La valeur en $0$ fixe la constante de la primitive.

### Q2
> [!INDICATION]
> Fixer $z$ et faire varier seulement $t$. Quel majorant indépendant de $t$ obtient-on après une dérivation de chaque terme ?

> [!INDICATION]
> Dans la dérivée du produit proposé, garder l'exponentielle en facteur, puis utiliser la valeur du produit en un point.

#### Solution
La dérivée du terme $(tz)^n/n$ par rapport à $t$ est $t^{n-1}z^n$. Sur $[0,1]$, son module est au plus $|z|^n$, terme d'une série convergente. La série initiale converge notamment en $t=0$. Le théorème de dérivation terme à terme s'applique donc et donne
$$\frac{d}{dt}L(tz)=z\sum_{m\ge0}(tz)^m=\frac{z}{1-tz}.$$
La dérivée du produit s'écrit alors
$$\frac{d}{dt}\big((1-tz)e^{L(tz)}\big)=e^{L(tz)}\left(-z+(1-tz)\frac{z}{1-tz}\right)=0.$$
Le produit est constant sur l'intervalle et sa valeur initiale est $1$. En prenant $t=1$, il vient
$$\boxed{e^{L(z)}=\frac1{1-z}}$$

> [!METHODE]
> Pour établir une identité sur le disque à partir de sa valeur à l'origine, on peut la suivre sur le segment $t\mapsto tz$. Ici, cela évite tout choix de logarithme complexe.

### Q3
> [!INDICATION]
> Utiliser d'abord les modules des coefficients de $L$. Pour sommer ensuite sur les puissances de $z$, chercher une majoration géométrique en $n$.

#### Solution
Posons $r=|z|<1$. Les coefficients de $L$ étant positifs, l'inégalité triangulaire et Q1 donnent
$$|L(z)|\le L(r)=-\ln(1-r).$$
Pour la deuxième assertion, il faut une majoration qui décroisse avec $n$. Dans la série de $L(z^n)$, remplaçons simplement $1/j$ par $1$ :
$$\begin{aligned}
|L(z^n)|&\le \sum_{j\ge1}r^{nj}\\
&=\frac{r^n}{1-r^n}\\
&\le\frac{r^n}{1-r}.
\end{aligned}$$
À $z$ fixé, le dernier majorant est sommable en $n$. La somme des $L(z^n)$ existe donc absolument et son exponentielle $P(z)$ ne s'annule pas. En notant $F_N(z)=\prod_{k=1}^{N}(1-z^k)^{-1}$, Q2 donne
$$F_N(z)=\exp\left(\sum_{k=1}^NL(z^k)\right).$$
Par continuité de l'exponentielle, **$F_N(z)\to P(z)$**. C'est ce passage par les produits finis qu'on exploitera en B et en F.

## Partie B — Développement de $P$ en série entière

Le coefficient de $z^n$ est d'abord identifié dans un produit **fini**. Deux limites sont ensuite à distinguer : la stabilisation du coefficient à $n$ fixé et la convergence de la série de tous les coefficients.

### Q4
> [!INDICATION]
> Dans une somme de termes positifs ou nuls, borner séparément chaque terme. Pour comparer deux longueurs de listes, chercher une injection dont on pourra préciser l'image.

#### Solution
Une liste $(a_1,\ldots,a_N)$ représente $a_k$ parts de taille $k$ pour chaque $k$. La relation $\sum_{k=1}^Nka_k=n$ entraîne $ka_k\le n$. Il n'y a donc, pour chaque coordonnée, qu'un nombre fini de choix, et $\mathcal P_{n,N}$ est fini.

L'application qui ajoute un zéro en dernière position ne change pas la somme représentée et est injective. Cela donne $p_{n,N}\le p_{n,N+1}$. Son image est exactement l'ensemble des listes de longueur $N+1$ n'utilisant pas de part de taille $N+1$. Or, si $N+1>n$, aucune partition de $n$ ne peut utiliser une telle part. L'application est alors surjective.

Ainsi le cardinal est **constant à partir de $N=\max(n,1)$**. Pour $n=0$, la seule possibilité est la liste nulle : $p_0=1$.

### Q5
> [!INDICATION]
> Initialiser avec une seule taille de part. À l'étape de récurrence, fixer le nombre de parts de la nouvelle taille et déterminer la somme qu'il reste à représenter.

#### Solution
Pour $N=1$, on doit prendre $a_1=n$. Le cardinal est donc $1$ pour tout $n$, et la série génératrice est $(1-z)^{-1}$.

Supposons connue la série de $F_N$. Dans une liste de longueur $N+1$ et de poids $n$, la dernière coordonnée $j$ peut aller de $0$ à $\lfloor n/(N+1)\rfloor$. Une fois $j$ choisi, les $N$ premières coordonnées forment une liste de poids $n-(N+1)j$, et toute telle liste convient. Par conséquent,
$$p_{n,N+1}=\sum_{j=0}^{\lfloor n/(N+1)\rfloor}p_{n-(N+1)j,N}.$$
D'autre part, passer de $F_N$ à $F_{N+1}$ revient à multiplier par $\sum_{j\ge0}z^{(N+1)j}$. Le produit de Cauchy fait apparaître exactement la somme précédente pour coefficient de $z^n$. Les deux séries sont absolument convergentes pour $|z|<1$ (on applique l'hypothèse de récurrence aussi en $|z|$). La récurrence établit ainsi
$$\boxed{\prod_{k=1}^N\frac1{1-z^k}=\sum_{n\ge0}p_{n,N}z^n}$$

### Q6
> [!INDICATION]
> Une stabilisation à $n$ fixé ne justifie pas encore le passage à la limite sous la somme en $n$. Examiner plutôt ce que chaque nouvelle taille de part ajoute au coefficient.

> [!INDICATION]
> Pour la somme des modules, travailler au point réel $|z|$ et tronquer d'abord l'indice $N$. Utiliser le télescopage avant de chercher un majorant.

#### Solution
Notons $r=|z|$ et $\Delta_{n,N}=p_{n,N+1}-p_{n,N}$. Ces différences sont positives ou nulles par Q4, y compris au premier rang avec la convention $p_{n,0}=0$. Pour $M\ge1$,
$$\begin{aligned}
\sum_{N=0}^{M-1}\sum_{n\ge0}|\Delta_{n,N}z^n|
&=\sum_{n\ge0}r^n\sum_{N=0}^{M-1}\Delta_{n,N}\\
&=\sum_{n\ge0}p_{n,M}r^n\\
&=F_M(r).
\end{aligned}$$
La limite en $M$ vaut $P(r)$ par Q3 et est finie. La famille double est donc absolument sommable. On peut désormais sommer ses termes complexes dans l'un ou l'autre ordre :

- en groupant les rangs $0\le N<M$ comme ci-dessus, mais au point $z$, on trouve $F_M(z)$, de limite $P(z)$ ;
- à $n$ fixé, la somme en $N$ télescope et la stabilisation de Q4 donne $p_nz^n$.

Il en résulte $P(z)=\sum_{n\ge0}p_nz^n$ dans $D$. Le rayon est donc au moins $1$. Mais pour tout $n\ge1$, les $n$ parts de taille $1$ donnent une partition. Le terme $p_n$ ne tend donc pas vers zéro et la série ne converge pas en $z=1$. **Le rayon de convergence est exactement $1$.**

> [!PIEGE]
> Le rang auxiliaire $N=0$ obéit ici à la convention de l'énoncé, même pour $n=0$. C'est pourquoi le télescopage restitue aussi le terme constant de la série.

### Q7
> [!INDICATION]
> Sur le cercle de rayon $e^{-t}$, quelle opération annule toutes les fréquences entières sauf la fréquence $n$ ?

#### Solution
Pour $t>0$, Q6 s'écrit sur ce cercle
$$P(e^{-t+i\theta})=\sum_{k\ge0}p_ke^{-kt}e^{ik\theta}.$$
Le module de chaque terme est au plus $p_ke^{-kt}$, et la somme des majorants est $P(e^{-t})<\infty$. On peut donc multiplier par $e^{-in\theta}$ et intégrer terme à terme sur $[-\pi,\pi]$. Pour $k\ne n$, l'exponentielle $e^{i(k-n)\theta}$ y est d'intégrale nulle ; pour $k=n$, l'intégrale vaut $2\pi$. On récupère ainsi
$$p_n=\frac{e^{nt}}{2\pi}\int_{-\pi}^{\pi}e^{-in\theta}P(e^{-t+i\theta})\,d\theta.$$
La valeur $P(e^{-t})$ est strictement positive, par exemple d'après sa série à coefficients positifs et de terme constant $1$. On peut la mettre en facteur :
$$\boxed{p_n=\frac{e^{nt}P(e^{-t})}{2\pi}\int_{-\pi}^{\pi}e^{-in\theta}\frac{P(e^{-t+i\theta})}{P(e^{-t})}\,d\theta}$$

> [!METHODE]
> Dans cette formule (1), le rayon est encore libre. Diviser $P(e^{-t+i\theta})$ par $P(e^{-t})$ dans l'intégrale sépare un facteur réel, qui porte la croissance de $p_n$, et un quotient dont il faudra étudier les oscillations.

## Partie C — Contrôle de $P$

L'intégrale de Q7 porte sur tous les angles. On cherche des bornes valables sur tout l'intervalle, même là où une approximation par développement limité serait injustifiée.

### Q8
> [!INDICATION]
> Pour estimer le module du quotient, utiliser l'exponentielle de Q2 et passer à la partie réelle de son exposant. Examiner le signe des termes obtenus.

> [!INDICATION]
> Chaque facteur du produit $F_N(xe^{i\theta})$ a sa propre puissance de $x$ et son propre angle. Les identifier avant de multiplier les inégalités.

#### Solution
Par Q2, le quotient $(1-x)/(1-xe^{i\theta})$ est l'exponentielle de $L(xe^{i\theta})-L(x)$. Le logarithme **réel** de son module vaut donc
$$\Re L(xe^{i\theta})-L(x)=\sum_{m\ge1}\frac{x^m}{m}\big(\cos(m\theta)-1\big).$$
Tous les termes sont négatifs ou nuls. En ne conservant que le premier, on obtient un majorant, puis, par croissance de l'exponentielle,
$$\left|\frac{1-x}{1-xe^{i\theta}}\right|\le e^{-x(1-\cos\theta)}.$$
Utilisons maintenant $x^k$ et $k\theta$ au lieu de $x$ et $\theta$. La multiplication des bornes jusqu'à $N$ donne
$$\left|\frac{F_N(xe^{i\theta})}{F_N(x)}\right|\le\exp\left(-\sum_{k=1}^N x^k(1-\cos(k\theta))\right).$$
Le membre de gauche passe à la limite par Q3. À droite, on peut ajouter le terme $k=0$, qui est nul, puis sommer les deux séries géométriques :
$$\sum_{k\ge0}x^k(1-\cos(k\theta))=\frac1{1-x}-\Re\frac1{1-xe^{i\theta}}.$$
D'où la borne recherchée :
$$\boxed{\left|\frac{P(xe^{i\theta})}{P(x)}\right|\le\exp\left(-\frac1{1-x}+\Re\frac1{1-xe^{i\theta}}\right)}$$

### Q9
> [!INDICATION]
> Rendre réel le dénominateur de l'inverse complexe. Dans son module au carré, faire apparaître $1-\cos\theta$ plutôt que $\cos\theta$.

> [!INDICATION]
> Le dénominateur de la minoration contient une somme de deux termes. Les comparer pour obtenir une borne utile dans chacun des deux régimes.

#### Solution
Écrivons $d=1-x$ et $\delta=1-\cos\theta$. Le module au carré de $1-xe^{i\theta}$ vaut $d^2+2x\delta$. Multiplier par le conjugué au numérateur et au dénominateur donne alors
$$\Re\frac1{1-xe^{i\theta}}=\frac{1-x\cos\theta}{d^2+2x\delta}.$$
Le numérateur de la différence avec $1/d$, après réduction au même dénominateur, se simplifie en $x(1+x)\delta$. Ainsi
$$B:=\frac1{1-x}-\Re\frac1{1-xe^{i\theta}}
=\frac{x(1+x)\delta}{d(d^2+2x\delta)}.$$
Supprimer le facteur $1+x\ge1$ donne la minoration demandée. Il reste à l'exploiter sans perdre tout contrôle lorsque $d$ est petit.

- Si $x\delta\le d^2$, alors $d^2+2x\delta\le3d^2$. Il vient $B\ge x\delta/(3d^3)\ge\delta/(6d^3)$ grâce à $x\ge1/2$.
- Si $x\delta>d^2$, alors $d^2+2x\delta\le3x\delta$. Le numérateur compense cette fois le facteur $x\delta$ du dénominateur, d'où $B\ge1/(3d)$.

D'après Q8, le quotient en module est au plus $e^{-B}$. La borne est donc **$e^{-(1-\cos\theta)/(6(1-x)^3)}$ dans le premier cas, et $e^{-1/(3(1-x))}$ dans le second**.

> [!PIEGE]
> Il s'agit d'une alternative et non de deux bornes simultanées. En particulier, à $\theta=0$, le quotient vaut $1$ : seule la première borne peut convenir.

## Partie D — Intermède : quelques estimations de sommes

Les sommes $S_{n,\alpha}(t)$ contiennent les valeurs d'une même fonction aux points $kt$. Pour obtenir une estimation assez précise du centrage en F, il faut aussi contrôler l'erreur de l'approximation par une intégrale.

### Q10
> [!INDICATION]
> Séparer les deux extrémités. En zéro, isoler le quotient ayant une singularité seulement apparente ; à l'infini, calculer la dérivée logarithmique de la fonction positive.

#### Solution
Posons $g(x)=(1-e^{-x})/x$ pour $x>0$. La série entière de l'exponentielle donne le prolongement
$$g(x)=\sum_{j\ge0}\frac{(-1)^jx^j}{(j+1)!}.$$
En particulier, $g(0)=1$. Au voisinage de $0$, $g$ ne s'annule pas et $\varphi_{n,\alpha}=e^{-\alpha x}/g^n$ se prolonge en une fonction de classe $C^\infty$. La fonction et sa dérivée sont donc bornées près de zéro.

Au voisinage de l'infini, le dénominateur de $\varphi_{n,\alpha}$ tend vers $1$, si bien que $\varphi_{n,\alpha}(x)=O(x^ne^{-\alpha x})$. Pour la dérivée, on a sur $x>0$
$$\frac{\varphi'_{n,\alpha}(x)}{\varphi_{n,\alpha}(x)}
=\frac{n}{x}-\alpha-\frac{n}{e^x-1}.$$
Cette expression reste bornée à l'infini. La dérivée est donc également un $O(x^ne^{-\alpha x})$. Comme $\alpha>0$, ce majorant est intégrable à l'infini. Avec la continuité à l'intérieur de l'intervalle, cela prouve les deux intégrabilités.

> [!PIEGE]
> L'équivalent $\varphi_{n,\alpha}(x)\sim1$ en zéro ne se dérive pas. C'est le prolongement régulier, et non le seul équivalent, qui contrôle la dérivée à cette extrémité.

### Q11
> [!INDICATION]
> À $t$ fixé, examiner d'abord le terme général quand $k$ tend vers l'infini. Pour l'identité, intégrer par parties sur une seule maille, en utilisant un facteur qui s'annule à gauche.

> [!INDICATION]
> Estimer l'erreur de chaque maille par sa largeur multipliée par une intégrale. Vérifier que la somme de ces intégrales est indépendante du maillage.

#### Solution
À $t>0$ fixé, le dénominateur du terme général tend vers $1$ lorsque $k\to\infty$. La série converge par comparaison à celle des $k^ne^{-\alpha kt}$, et sa somme est strictement positive.

Notons $\varphi=\varphi_{n,\alpha}$. En évaluant $(x-kt)\varphi(x)$ aux extrémités de la maille, on trouve
$$\int_{kt}^{(k+1)t}(x-kt)\varphi'(x)\,dx
=t\varphi((k+1)t)-\int_{kt}^{(k+1)t}\varphi(x)\,dx.$$
La formule vaut aussi pour $k=0$ grâce au prolongement de Q10. La somme des modules des termes de gauche est majorée par $t\int_0^\infty|\varphi'(x)|\,dx$ : sur chaque maille, $0\le x-kt\le t$. On peut ainsi sommer sur toutes les mailles. La somme des valeurs prises à droite, multipliées par $t$, est
$$t\sum_{j\ge1}\varphi(jt)=t^{n+1}S_{n,\alpha}(t).$$
On obtient bien l'identité exacte
$$\int_0^\infty\varphi(x)\,dx
=t^{n+1}S_{n,\alpha}(t)-\sum_{k\ge0}\int_{kt}^{(k+1)t}(x-kt)\varphi'(x)\,dx.$$
La somme corrective est $O(t)$ puisque $\int|\varphi'|$ est finie et indépendante de $t$. Après division par $t^{n+1}$,
$$\boxed{S_{n,\alpha}(t)=t^{-(n+1)}\int_0^\infty\frac{x^ne^{-\alpha x}}{(1-e^{-x})^n}\,dx+O(t^{-n})}$$

> [!METHODE]
> Pour une somme de rectangles sur une demi-droite, une dérivée intégrable fournit un contrôle global : l'erreur absolue sur l'intégrale est au plus le pas multiplié par l'intégrale de la valeur absolue de la dérivée.

### Q12
> [!INDICATION]
> Développer seulement le facteur géométrique sous l'intégrale. Pour justifier l'échange entre somme et intégrale, calculer les intégrales des termes positifs.

#### Solution
Indépendamment des sommes de Q11, pour chaque $x>0$ on a
$$\frac{xe^{-x}}{1-e^{-x}}=\sum_{k=1}^\infty xe^{-kx}.$$
Par le changement de variable $v=kx$, l'intégrale du $k$-ième terme est $k^{-2}\int_0^\infty ve^{-v}\,dv$. Une intégration par parties donne la valeur $1$ pour cette dernière intégrale. Ainsi la somme des intégrales des valeurs absolues vaut $\sum_{k\ge1}1/k^2$, qui converge. Le théorème d'intégration terme à terme et la valeur admise de cette somme donnent
$$\boxed{\int_0^\infty\frac{xe^{-x}}{1-e^{-x}}\,dx=\frac{\pi^2}{6}}$$
Cette constante interviendra dans $m_t$ ; l'autre intégrale, admise après Q12, interviendra dans $\sigma_t^2$.

## Partie E — Contrôle des fonctions caractéristiques

On note $\Phi_X(\theta)=\mathbb E(e^{i\theta X})$, notation regroupant les espérances du cosinus et du sinus. Pour une variable centrée, le terme linéaire de cette fonction disparaît : la comparaison avec une gaussienne se fera à partir du terme quadratique.

### Q13
> [!INDICATION]
> Écrire l'espérance comme une somme pondérée et examiner les modules avant la sommation.

#### Solution
Sur les valeurs possibles $a$ de $X$, les termes sont $e^{i\theta a}\mathbb P(X=a)$. Leurs modules sont les probabilités $\mathbb P(X=a)$, dont la somme vaut $1$. Par l'inégalité triangulaire,
$$\boxed{|\Phi_X(\theta)|\le1}$$
Cette borne ne suppose l'existence d'aucun moment de $X$.

### Q14
> [!INDICATION]
> Partir de la masse de probabilité au rang $r\ge1$. Décaler l'indice pour reconnaître une série géométrique de premier indice zéro.

#### Solution
Ici $X$ compte le rang du premier succès : sa loi est $\mathbb P(X=r)=pq^{r-1}$ pour $r\in\mathbb N^*$, avec $q=1-p$. Par définition de l'espérance,
$$\begin{aligned}
\Phi_{aX+b}(\theta)
&=\sum_{r\ge1}p q^{r-1}e^{i(ar+b)\theta}\\
&=p e^{i(a+b)\theta}\sum_{j\ge0}(qe^{ia\theta})^j.
\end{aligned}$$
Le module de la raison est strictement inférieur à $1$, quels que soient $a$ et $\theta$. On obtient
$$\boxed{\Phi_{aX+b}(\theta)=\frac{p e^{i(a+b)\theta}}{1-qe^{ia\theta}}}$$

> [!PIEGE]
> Une géométrique portée par $\{0,1,\ldots\}$ aurait un facteur de phase différent. En Q23, le facteur $e^{ik\theta}$ dû au premier rang se combine avec le facteur de centrage $e^{-ik\theta\mathbb E(Z_k)}$ pour donner $e^{-ik\theta(\mathbb E(Z_k)-1)}$.

### Q15
> [!INDICATION]
> Que produit une dérivation de $e^{ir\theta}$ ? Chercher un majorant utilisable à la fois pour les moments et pour la dérivation de la série.

#### Solution
Pour un entier $k\ge0$, le rapport de deux termes successifs de la série $\sum_{r\ge1}r^k p q^{r-1}$ tend vers $q<1$. La série converge, ce qui établit l'existence de $\mathbb E(X^k)$.

Dans la série de $\Phi_X$, la dérivée d'ordre $k$ du terme de rang $r$ est $pq^{r-1}(ir)^ke^{ir\theta}$. Son module vaut précisément $r^kpq^{r-1}$, indépendamment de $\theta$. La série de ces dérivées converge donc normalement sur $\mathbb R$ pour chaque $k$. En appliquant successivement le théorème de dérivation terme à terme, on obtient une fonction de classe $C^\infty$ et
$$\Phi_X^{(k)}(\theta)=\sum_{r\ge1}pq^{r-1}(ir)^k e^{ir\theta}.$$
Évaluer en $\theta=0$ retire la phase et donne **$\Phi_X^{(k)}(0)=i^k\mathbb E(X^k)$**.

### Q16
> [!INDICATION]
> Utiliser la forme rationnelle de Q14 et isoler la variable $w=qe^{i\theta}$. Après dérivation, ramener tous les termes à une puissance commune de $1-w$.

#### Solution
Pour $k=0$, Q14 avec $a=1$ et $b=0$ donne le numérateur polynomial $P_0=1$. Supposons la forme annoncée obtenue au rang $k$. Pour $w=qe^{i\theta}$, la dérivée de $w$ est $iw$. La dérivation de $P_k(w)$ par rapport à $\theta$, effectuée monôme par monôme, donne $iwP_k'(w)$.

Dérivons la formule au rang $k$ par rapport à $\theta$ à l'aide des règles du produit et du quotient. Au dénominateur $(1-w)^{k+2}$, le nouveau numérateur s'écrit
$$\begin{aligned}
P_{k+1}(w)
&=(1-w)P_k(w)+w(1-w)P_k'(w)+(k+1)wP_k(w)\\
&=(1+kw)P_k(w)+w(1-w)P_k'(w).
\end{aligned}$$
On obtient à nouveau un polynôme ; la récurrence ne fait intervenir ni $p$ ni $q$. De plus, en $w=0$, elle conserve la valeur $1$. La formule est donc démontrée à tout ordre :
$$\boxed{\Phi_X^{(k)}(\theta)=p i^k e^{i\theta}\frac{P_k(qe^{i\theta})}{(1-qe^{i\theta})^{k+1}}}$$
Les premiers rangs donnent $P_1(w)=1$ et $P_2(w)=1+w$ ; ils serviront au calcul exact de la variance.

### Q17
> [!INDICATION]
> Calculer la dérivée en zéro par les deux questions précédentes. Quelle factorisation d'un polynôme exploite la valeur imposée à l'origine ?

#### Solution
En $\theta=0$, le dénominateur de Q16 est $p^{k+1}$ et le facteur initial $p$ en simplifie une puissance. Q15 donne alors
$$\mathbb E(X^k)=\frac{P_k(q)}{p^k}.$$
Il faut contrôler la **différence** entre le numérateur et $1$, et non seulement la taille du numérateur. Comme $P_k(0)=1$, il existe un polynôme $R_k$ tel que $P_k(w)-1=wR_k(w)$. Il est borné sur le compact $[0,1]$ tout entier, donc uniformément par rapport au paramètre $q$. Avec $C_k=1+\max_{s\in[0,1]}|R_k(s)|$, il vient
$$\boxed{\left|\mathbb E(X^k)-p^{-k}\right|\le C_kq\,p^{-k}}$$
L'ajout de $1$ assure la stricte positivité de $C_k$, même lorsque $R_k$ est nul.

### Q18
> [!INDICATION]
> Développer le moment centré par la formule du binôme. Avant de majorer les termes en valeur absolue, repérer les contributions qui se compensent.

#### Solution
Puisque $P_1=1$, l'espérance vaut $\mu=1/p$. Dans le développement de $\mathbb E((X-\mu)^4)$, si chaque moment $\mathbb E(X^j)$ était remplacé par $\mu^j$, on obtiendrait le développement de $(\mu-\mu)^4$, donc zéro. En retranchant cette somme nulle, on fait apparaître exactement les erreurs contrôlées en Q17 :
$$\mathbb E((X-\mu)^4)
=\sum_{j=0}^4\binom4j(-\mu)^{4-j}\big(\mathbb E(X^j)-\mu^j\big).$$
Au rang $j$, la puissance $p^{-(4-j)}$ venant de $\mu^{4-j}$ se combine avec $p^{-j}$ de Q17. Chaque terme est ainsi majoré en module par $\binom4j C_j q/p^4$. On peut prendre pour $K$ la somme des $\binom4j C_j$, constante strictement positive indépendante de $p$, et conclure :
$$\boxed{\mathbb E((X-\mathbb E(X))^4)\le K\frac{q}{p^4}}$$

> [!METHODE]
> Une majoration des moments bruts avant simplification ne donnerait qu'un contrôle en $p^{-4}$. Le facteur $q$ gagné par centrage assurera une décroissance en $k$ lorsque $q=e^{-kt}$.

### Q19
> [!INDICATION]
> Vérifier l'existence des moments avant de les comparer. Pour le moment d'ordre trois, chercher deux facteurs auxquels appliquer Cauchy-Schwarz.

#### Solution
Pour tout réel $y$ et pour $j=2,3$, on a $|y|^j\le1+|y|^4$ : distinguer $|y|\le1$ et $|y|>1$. Ainsi $Y^2$ et $|Y|^3$ sont d'espérance finie.

La variable $Y^2$ est de carré intégrable. En appliquant Cauchy-Schwarz à $Y^2$ et à la constante $1$, on obtient
$$\mathbb E(Y^2)\le\big(\mathbb E(Y^4)\big)^{1/2}.$$
Ensuite, $|Y|^3=|Y|\cdot Y^2$ donne, toujours par Cauchy-Schwarz,
$$\begin{aligned}
\mathbb E(|Y|^3)&\le\big(\mathbb E(Y^2)\big)^{1/2}\big(\mathbb E(Y^4)\big)^{1/2}\\
&\le\big(\mathbb E(Y^4)\big)^{3/4}.
\end{aligned}$$
Le centrage n'a pas servi ici ; il sera utilisé dès la question suivante.

### Q20
> [!INDICATION]
> Utiliser une formule de Taylor dont le reste peut être majoré en module sur tout un segment. Dans l'application aléatoire, quel effet le centrage a-t-il sur l'espérance du terme linéaire ?

#### Solution
Appliquons la formule de Taylor à l'ordre deux à $s\mapsto e^{isu}$ entre $0$ et $1$. Elle donne
$$e^{iu}=1+iu-\frac{u^2}{2}+\frac{(iu)^3}{2}\int_0^1(1-s)^2 e^{isu}\,ds.$$
L'exponentielle sous l'intégrale est de module $1$ et l'intégrale de $(1-s)^2$ vaut $1/3$. On en déduit, pour tout réel $u$,
$$\left|e^{iu}-1-iu+\frac{u^2}{2}\right|\le\frac{|u|^3}{6}.$$
Substituons $u=\theta Y$. Le reste est intégrable par Q19. Dans son espérance, le terme en $i\theta\mathbb E(Y)$ est nul. En prenant le module de l'espérance, majoré par l'espérance du module, on obtient
$$\begin{aligned}
\left|\Phi_Y(\theta)-1+\frac{\theta^2}{2}\mathbb E(Y^2)\right|
&\le\frac{|\theta|^3}{6}\mathbb E(|Y|^3)\\
&\le\frac{|\theta|^3}{6}\big(\mathbb E(Y^4)\big)^{3/4}.
\end{aligned}$$
La majoration demandée avec $1/3$ au lieu de $1/6$ s'ensuit.

> [!PIEGE]
> Un simple développement limité en zéro ne donne pas une borne pour toutes les valeurs de $\theta Y$, car $Y$ peut être non bornée. Le reste intégral fournit ici une inégalité globale.

### Q21
> [!INDICATION]
> La fonction caractéristique et l'exponentielle à approcher ont le même terme quadratique. Les comparer chacune à ce polynôme commun.

#### Solution
Posons $v=\theta^2\mathbb E(Y^2)/2\ge0$. Q20 a déjà estimé la distance de $\Phi_Y(\theta)$ à $1-v$. Pour comparer à son tour $e^{-v}$ à $1-v$, Taylor à l'ordre un donne
$$e^{-v}-(1-v)=\int_0^v(v-s)e^{-s}\,ds.$$
Le reste est positif ou nul et au plus $v^2/2$. Or, d'après Q19,
$$\frac{v^2}{2}=\frac{\theta^4}{8}\big(\mathbb E(Y^2)\big)^2\le\frac{\theta^4}{8}\mathbb E(Y^4).$$
En additionnant les deux bornes grâce à l'inégalité triangulaire, il vient
$$\boxed{\left|\Phi_Y(\theta)-e^{-\theta^2\mathbb E(Y^2)/2}\right|\le\frac{|\theta|^3}{3}\big(\mathbb E(Y^4)\big)^{3/4}+\frac{\theta^4}{8}\mathbb E(Y^4)}$$
L'intérêt de l'exponentielle par rapport au seul polynôme $1-v$ est que les exponentielles se multiplient en additionnant les variances dans leurs exposants.

## Partie F — Convergence vers une gaussienne

On revient à $P$ avec $m_t=S_{1,1}(t)$ et $\sigma_t=\sqrt{S_{2,1}(t)}$. Le quotient de deux produits va être écrit comme limite d'un produit de fonctions caractéristiques. Deux contrôles différents sont nécessaires : l'erreur à $u=\sigma_t\theta$ fixé et la domination quand $u$ parcourt un intervalle qui s'agrandit.

### Q22
> [!INDICATION]
> Passer d'un produit à l'autre en ne remplaçant qu'un seul facteur à chaque étape.

#### Solution
Pour $0\le k\le n$, notons $A_k$ le produit dont les $k$ premiers facteurs sont les $z_j$ et les $n-k$ derniers les $u_j$. Ainsi $A_0=\prod_j u_j$ et $A_n=\prod_j z_j$. Deux produits successifs ne diffèrent qu'au rang $k$ :
$$A_k-A_{k-1}=\left(\prod_{j<k}z_j\right)(z_k-u_k)\left(\prod_{j>k}u_j\right).$$
Les produits vides valent $1$. Comme tous les facteurs extérieurs à la différence ont un module au plus $1$, on a $|A_k-A_{k-1}|\le |z_k-u_k|$. La relation télescopique entre $A_n$ et $A_0$ donne alors
$$\boxed{\left|\prod_{k=1}^nz_k-\prod_{k=1}^nu_k\right|\le\sum_{k=1}^n|z_k-u_k|}$$

### Q23
> [!INDICATION]
> Pour chaque facteur géométrique, séparer ce qui vient du premier rang de la loi et ce qui vient de la soustraction de l'espérance. Identifier la somme des phases qui subsistent.

> [!INDICATION]
> Comparer d'abord deux produits **finis** par Q22. Identifier séparément la somme des variances et les deux sommes d'erreurs de Q21.

#### Solution
Fixons $t>0$ et posons $r_k=e^{-kt}$. Le paramètre de $Z_k$ est $1-r_k$. Les polynômes $P_1$ et $P_2$ de Q16 donnent
$$\mathbb E(Z_k)=\frac1{1-r_k},\qquad
\mathbb E(Z_k^2)=\frac{1+r_k}{(1-r_k)^2}.$$
En soustrayant le carré de l'espérance, on obtient $\operatorname{Var}(Z_k)=r_k/(1-r_k)^2$.

**Identification du produit.** Dans Q14, appliquer la transformation affine de pente $k$ et d'ordonnée à l'origine $-k/(1-r_k)$. La phase au numérateur provient de la somme de ces deux nombres, soit $-kr_k/(1-r_k)$. Ainsi
$$\Phi_{Y_k}(\theta)=e^{-i\theta kr_k/(1-r_k)}\frac{1-r_k}{1-r_ke^{ik\theta}}.$$
Dans le produit pour $1\le k\le N$, les quotients donnent $F_N(e^{-t+i\theta})/F_N(e^{-t})$, dont la limite est $P(e^{-t+i\theta})/P(e^{-t})$. La somme dans l'exposant de phase converge puisque
$$\sum_{k\ge1}\frac{kr_k}{1-r_k}=S_{1,1}(t)=m_t.$$
On obtient donc **$\prod_{k=1}^N\Phi_{Y_k}(\theta)\to h(t,\theta)$**.

**Contrôle de l'erreur.** Notons $v_k=\mathbb E(Y_k^2)$ et $M_k=\mathbb E(Y_k^4)$. Que $Y_k$ soit centrée et que sa variance soit $k^2\operatorname{Var}(Z_k)$ donnent
$$\sum_{k\ge1}v_k=\sum_{k\ge1}\frac{k^2r_k}{(1-r_k)^2}=\sigma_t^2.$$
Par Q18, appliquée avant la multiplication par $k$,
$$M_k\le K\frac{k^4r_k}{(1-r_k)^4}.$$
Q13 assure $|\Phi_{Y_k}(\theta)|\le1$ ; le facteur de comparaison $e^{-v_k\theta^2/2}$ est lui aussi de module au plus $1$. Par Q22 puis Q21,
$$\left|\prod_{k=1}^N\Phi_{Y_k}(\theta)-\exp\left(-\frac{\theta^2}{2}\sum_{k=1}^Nv_k\right)\right|
\le\frac{|\theta|^3}{3}\sum_{k=1}^NM_k^{3/4}+\frac{\theta^4}{8}\sum_{k=1}^NM_k.$$
Dans la première somme, la puissance $3/4$ transforme $k^4r_k$ en $k^3e^{-3kt/4}$ et le dénominateur en $(1-e^{-kt})^3$. C'est pourquoi intervient précisément $S_{3,3/4}$. Dans la seconde somme, on reconnaît $S_{4,1}$. Les deux sommes majorantes convergent d'après Q11. En passant à la limite, puis en remplaçant $1/3$ et $1/8$ par $1$, on trouve (2) :
$$\boxed{|h(t,\theta)-e^{-\sigma_t^2\theta^2/2}|\le K^{3/4}|\theta|^3 S_{3,3/4}(t)+K\theta^4 S_{4,1}(t)}$$

> [!PIEGE]
> Aucune indépendance des $Z_k$ n'est requise. Il s'agit d'une identité entre un produit de nombres complexes et le quotient construit à partir de $P$, et non d'une hypothèse sur la loi jointe des variables.

### Q24
> [!INDICATION]
> Appliquer Q11 avec les quatre couples d'indices intervenant dans le centrage, l'échelle et l'erreur. Pour le centrage, conserver le reste et pas seulement l'équivalent.

> [!INDICATION]
> Une fois $\theta$ remplacé par $u/\sigma_t$, comparer les puissances de $t$ dans chaque terme de (2). Traiter ensuite le facteur de phase de $j$.

#### Solution
Pour $S_{2,1}$, l'intégrale qui figure dans Q11 est celle admise après Q12. Comme $\sigma_t^2=S_{2,1}(t)$,
$$\sigma_t^2=\frac{\pi^2}{3t^3}+O(t^{-2}).$$
La racine carrée est positive, d'où
$$\boxed{\sigma_t\sim\frac{\pi}{\sqrt3\,t^{3/2}}}$$
Pour $S_{1,1}$, Q12 et le reste de Q11 donnent
$$m_t=\frac{\pi^2}{6t^2}+O(t^{-1}).$$
Pour $S_{3,3/4}$ et $S_{4,1}$, les valeurs des intégrales importent peu : leur finitude suffit. Les sommes correspondantes sont respectivement $O(t^{-4})$ et $O(t^{-5})$.

Fixons maintenant $u$. Le choix $\theta=u/\sigma_t$ rend le terme gaussien de (2) exactement égal à $e^{-u^2/2}$. Quant aux erreurs, $\sigma_t^{-3}=O(t^{9/2})$ et $\sigma_t^{-4}=O(t^6)$ donnent
$$\begin{aligned}
|u/\sigma_t|^3S_{3,3/4}(t)&=O_u(t^{1/2}),\\
(u/\sigma_t)^4S_{4,1}(t)&=O_u(t).
\end{aligned}$$
Ces termes tendent bien vers zéro, donc $h(t,u/\sigma_t)\to e^{-u^2/2}$.

Il reste une différence entre $j(t,u)$ et cette valeur de $h$ : le facteur $\exp(iu(m_t-\pi^2/(6t^2))/\sigma_t)$. Son argument tend vers zéro, car le numérateur après soustraction des termes principaux est $O_u(t^{-1})$, alors que $\sigma_t$ est de l'ordre de $t^{-3/2}$. Le facteur tend vers $1$ et
$$\boxed{\lim_{t\to0^+}j(t,u)=e^{-u^2/2}}$$

> [!PIEGE]
> L'équivalent $m_t\sim\pi^2/(6t^2)$ ne suffirait pas seul : une erreur négligeable devant $t^{-2}$ peut rester grande devant $\sigma_t$. C'est le $O(t^{-1})$ de Q11 qui règle la question de la phase.

### Q25
> [!INDICATION]
> Pour la première inégalité, examiner le quotient par $\theta^2$ sur tout l'intervalle, en comblant le point manquant. Pour la suite, poser $x=e^{-t}$ dans les deux cas de Q9.

> [!INDICATION]
> Dans le second cas de Q9, l'exposant ne dépend pas de l'angle. Utiliser la borne $|\theta|\le\pi$ et l'ordre de grandeur de $\sigma_t$ pour réintroduire l'angle.

#### Solution
La fonction $\theta\mapsto(1-\cos\theta)/\theta^2$ a pour limite $1/2$ en zéro. Une fois prolongée par cette valeur, elle est continue et strictement positive sur $[-\pi,\pi]$ : le seul angle de l'intervalle dont le cosinus vaut $1$ est zéro. Son minimum $\alpha$ est strictement positif. On a bien
$$1-\cos\theta\ge\alpha\theta^2\qquad(-\pi\le\theta\le\pi).$$

Choisissons $t_0\le\ln 2$ assez petit pour que $\sigma_t\le C t^{-3/2}$ sur $(0,t_0]$ avec une constante $C>0$, ce que permet Q24. Pour $x=e^{-t}$, on a alors $x\ge1/2$, comme l'exige Q9. De plus, $1-x\le t$. Enfin, le centrage exponentiel de $h$ est de module $1$ et ne modifie aucune borne de module.

**Premier cas de Q9.** L'exposant positif qui est précédé du signe moins dans la borne vérifie
$$\begin{aligned}
\frac{1-\cos\theta}{6(1-x)^3}
&\ge\frac{\alpha\theta^2}{6t^3}\\
&\ge\frac{\alpha}{6C^2}(\sigma_t\theta)^2.
\end{aligned}$$
On peut donc prendre $\beta=\alpha/(6C^2)$.

**Second cas de Q9.** L'exposant positif est au moins $1/(3t)$. D'autre part,
$$(\sigma_t|\theta|)^{2/3}\le (C\pi)^{2/3}t^{-1}.$$
Ainsi $\gamma=1/(3(C\pi)^{2/3})$ convient. On a obtenu, dans tous les cas, l'une des deux inégalités
$$\boxed{|h(t,\theta)|\le e^{-\beta(\sigma_t\theta)^2}\quad\text{ou}\quad |h(t,\theta)|\le e^{-\gamma(\sigma_t|\theta|)^{2/3}}}$$

> [!METHODE]
> L'exposant $2/3$ vient du changement d'échelle : élever $t^{-3/2}$ à cette puissance produit précisément le $t^{-1}$ disponible dans le second cas.

### Q26
> [!INDICATION]
> La convergence dominée s'applique sur un domaine fixe. Comment y replacer les intégrales sans en changer la valeur ?

> [!INDICATION]
> Le régime de Q25 peut dépendre de $t$ et de $u$. Construire un majorant intégrable qui fonctionne sans savoir quel régime s'applique.

#### Solution
Sur $\mathbb R$, posons
$$f_t(u)=\mathbf 1_{[-\pi\sigma_t,\pi\sigma_t]}(u)\,j(t,u).$$
L'intégrale de $f_t$ sur la droite est celle de l'énoncé. Comme $\sigma_t\to+\infty$, tout $u$ fixé est dans l'intervalle pour $t$ assez petit. Par Q24, $f_t(u)\to e^{-u^2/2}$.

Sur l'intervalle d'intégration, le module de $j(t,u)$ vaut celui de $h(t,u/\sigma_t)$. L'alternative de Q25 donne donc, sur toute la droite pour $0<t\le t_0$,
$$|f_t(u)|\le e^{-\beta u^2}+e^{-\gamma |u|^{2/3}}.$$
La somme convient quelle que soit l'alternative réalisée. Le premier terme est intégrable. Pour le second, sur la demi-droite positive, le changement de variable $s=u^{2/3}$ donne
$$\int_0^\infty e^{-\gamma u^{2/3}}\,du=\frac32\int_0^\infty s^{1/2}e^{-\gamma s}\,ds<\infty.$$
Le majorant est indépendant de $t$. La convergence normale de Q7 donne la continuité de $j(t,\cdot)$ pour chaque $t$, donc $f_t$ est continue par morceaux. On peut appliquer la convergence dominée (aux parties réelle et imaginaire). L'intégrale gaussienne admise fournit alors
$$\boxed{\lim_{t\to0^+}\int_{-\pi\sigma_t}^{\pi\sigma_t}j(t,u)\,du=\int_{\mathbb R}e^{-u^2/2}\,du=\sqrt{2\pi}}$$

> [!PIEGE]
> La seule borne $|j|\le1$ ne conviendrait pas : la fonction constante $1$ n'est pas intégrable sur $\mathbb R$. La décroissance obtenue en partie C est donc nécessaire à ce passage à la limite.

## Partie G — La conclusion

Il reste à revenir de l'angle normalisé $u$ au coefficient $p_n$. Le choix du rayon va faire coïncider **exactement** la fréquence $n$ de Fourier et le terme utilisé pour définir $j$.

### Q27
> [!INDICATION]
> Réécrire l'intégrande de (1) à l'aide de $h$, puis comparer sa phase avec celle de $j$. Faire le changement de variable avant de remplacer les facteurs par leurs équivalents.

> [!INDICATION]
> Regrouper séparément les termes exponentiels et les facteurs algébriques. Conserver le jacobien du changement d'angle.

#### Solution
Fixons $n\ge1$ et prenons $t=\pi/\sqrt{6n}$. On a l'égalité $n=\pi^2/(6t^2)$, plus précise qu'un équivalent. L'intégrande de (1) se réécrit donc
$$\begin{aligned}
e^{-in\theta}\frac{P(e^{-t+i\theta})}{P(e^{-t})}
&=e^{i(m_t-n)\theta}h(t,\theta)\\
&=j(t,\sigma_t\theta).
\end{aligned}$$
Le changement de variable $u=\sigma_t\theta$ dans (1) donne
$$p_n=\frac{e^{nt}P(e^{-t})}{2\pi\sigma_t}
\int_{-\pi\sigma_t}^{\pi\sigma_t}j(t,u)\,du.$$
Quand $n\to\infty$, le paramètre $t$ tend vers $0^+$. Par Q26, l'intégrale tend vers la constante non nulle $\sqrt{2\pi}$. D'autre part, on admet dans cette partie
$$P(e^{-t})\sim\sqrt{\frac{t}{2\pi}}\exp\left(\frac{\pi^2}{6t}\right).$$
Les deux racines contenant $2\pi$ se simplifient, et il reste
$$p_n\sim\frac{\sqrt t}{2\pi\sigma_t}\exp\left(nt+\frac{\pi^2}{6t}\right).$$
Calculons les deux facteurs séparément. Pour l'exponentielle, les deux termes de l'exposant sont égaux :
$$nt+\frac{\pi^2}{6t}=2nt=\pi\sqrt{\frac{2n}{3}}.$$
Pour le préfacteur, Q24 puis la valeur de $t^2$ donnent
$$\begin{aligned}
\frac{\sqrt t}{2\pi\sigma_t}&\sim\frac{\sqrt3\,t^2}{2\pi^2}\\
&=\frac{1}{4\sqrt3\,n}.
\end{aligned}$$
On obtient la formule de Hardy et Ramanujan :
$$\boxed{p_n\sim\frac{\exp\!\left(\pi\sqrt{2n/3}\right)}{4\sqrt3\,n}\qquad(n\to\infty)}$$

## Bilan

Trois distinctions permettent de reconstruire la preuve.

- **Un coefficient et toute la série.** La stabilisation de $p_{n,N}$ explique le dénombrement ; la sommabilité de Q6 justifie l'identité entre fonctions. Pour un autre produit générateur, chercher d'abord ce que compte un facteur fini.
- **Une limite locale et une limite d'intégrales.** Le contrôle des moments fournit l'approximation gaussienne à $u$ fixé en Q24. Ce n'est pas encore Q26 : les bornes de module de Q9 et Q25 empêchent les grands $|u|$ de contribuer à la limite.
- **Un équivalent et une précision de centrage.** L'échelle $\sigma_t$ ne demande qu'un équivalent, mais l'erreur sur $m_t$ doit être petite *devant cette échelle*. C'est la raison du reste explicite dans la comparaison somme-intégrale de Q11.

Pour retravailler le sujet, Q6, Q11 et Q23 constituent trois exercices transposables : permuter des sommes par contrôle absolu, estimer une erreur de quadrature sur une demi-droite, puis transformer une erreur de produit en somme d'erreurs.
