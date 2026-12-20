# X TA — Première épreuve de mathématiques 1986 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/56ea105beb6c2f4f6e7ba39e0363f07880d3fa4a#diff-9d847f6a6f80b13a18a1a8cf2b55f94f278a9689113e34369bec695f0c0672cf) |

## Présentation du sujet

L’épreuve de quatre heures étudie, pour $n\in\mathbb N$, les intégrales

$$
I_n(x)=\int_0^\pi\frac{\cos(nt)}{1-x\cos t}\,\mathrm dt.
$$

Le dénominateur peut s’annuler pour certains $x$. La première difficulté est de déterminer si ce zéro provoque une divergence ou si le numérateur l’annule. Les questions suivantes exploitent plusieurs façons de lire le facteur trigonométrique $\cos(nt)$.

- **Q1 et Q2.** On isole les singularités, puis le changement de variable de l’angle moitié et une formule d’addition donnent une récurrence en $n$.
- **Q3.** Deux séries géométriques complexes fournissent une série de Fourier. L’orthogonalité des cosinus redonne alors $I_n$.
- **Q4.** Le reste d’une série en $1/y$ fournit le reste d’une division polynomiale. Ce passage de l’analyse à l’algèbre prépare le calcul aux valeurs isolées de $x$.
- **Q5.** Le binôme de Newton donne une série en puissances de $x$. Le signe de ses coefficients permet de passer au tableau de variations et au dessin.

En cas de blocage en Q4, la Q5a peut être abordée directement en linéarisant $\cos^p t$. Les calculs de Q2a et Q3a sont de bons points d’appui. La dernière question demande un tracé commun, qui se prépare en relevant d’abord les symétries et les limites aux bords de $]-1,1[$.

## Questions

### Q1

> [!INDICATION]
> Commencer par localiser les zéros de $1-x\cos t$ sur le segment d’intégration. Traiter séparément les deux extrémités, où la dérivée du dénominateur peut s’annuler.

> [!INDICATION]
> À un zéro intérieur, comparer les premiers termes du numérateur et du dénominateur. Pour ranger les valeurs isolées de $x$, apparier les angles de part et d’autre de $\pi/2$.

> [!INDICATION]
> Pour b), chercher la substitution affine qui échange les bornes et change le signe de $\cos t$.

#### Solution

**a) Convergence.** Pour $|x|<1$, le dénominateur est minoré par $1-|x|>0$ et l’intégrande est continu.

Pour $x=1$, l’intégrande est équivalent à $2/t^2$ au voisinage de $0$. Pour $x=-1$, il est équivalent à $2(-1)^n/(\pi-t)^2$ au voisinage de $\pi$. L’intégrale diverge dans les deux cas.

Si $|x|>1$, le dénominateur a un unique zéro $\theta=\arccos(1/x)$ sur $]0,\pi[$. Sa dérivée en $\theta$ vaut $x\sin\theta$, qui est non nul.

Si $\cos(n\theta)\ne 0$, l’intégrande est équivalent à $\cos(n\theta)/(x\sin\theta\,(t-\theta))$ et les intégrales de part et d’autre de $\theta$ divergent.

Si $\cos(n\theta)=0$, le quotient se prolonge par continuité en $\theta$ avec la valeur $-n\sin(n\theta)/(x\sin\theta)$. L’intégrale converge alors, l’intégrande étant continu sur $[0,\pi]$.

Pour $n\ge 1$, les zéros de $\cos(nt)$ dans $]0,\pi[$ sont les angles suivants, pour $k$ allant de $1$ à $n$.

$$
\theta_k=\frac{(2k-1)\pi}{2n}.
$$

Ceux de $]0,\pi/2[$ correspondent à $1\le k\le\lfloor n/2\rfloor$. La réflexion $\theta\mapsto\pi-\theta$ fournit les autres angles admissibles, puisque l’angle droit ne peut donner de $x$ fini.

On note $E_n$ l’ensemble des $\pm1/\cos\theta_k$ pour les indices qui donnent un angle dans $]0,\pi/2[$. Le domaine est donc

$$
\boxed{D_n=]-1,1[\ \cup E_n.}
$$

Pour $n=0$, le numérateur vaut $1$ et **$D_0=]-1,1[$**.

**b) Parité.** Le domaine est symétrique. Sous le changement de variable $t=\pi-u$, on a $\cos(\pi-u)=-\cos u$ et $\cos(n(\pi-u))=(-1)^n\cos(nu)$. Par conséquent, sur $D_n$,

$$
\boxed{I_n(-x)=(-1)^nI_n(x).}
$$

Ainsi, $I_n$ est paire pour $n$ pair et impaire pour $n$ impair.

> [!METHODE]
> Pour un quotient au voisinage d’un zéro simple du dénominateur, les développements au premier ordre suffisent. Si le numérateur s’annule aussi, le quotient tend vers le rapport des dérivées. À une extrémité comme $t=0$ pour $x=1$, le premier terme non nul de $1-\cos t$ est d’ordre $2$. On compare alors à une puissance de $t$ sur un voisinage à droite.

> [!PIEGE]
> Au voisinage d’un pôle intérieur, les deux limites impropres doivent exister séparément. Faire tendre les deux coupures vers le pôle à la même vitesse peut masquer une divergence logarithmique.

### Q2

> [!INDICATION]
> Pour a), poser $u=\tan(t/2)$ dans $I_0$. Dans $I_1$, chercher à faire apparaître le dénominateur au numérateur après multiplication par $x$.

> [!INDICATION]
> Pour b), additionner les cosinus des fréquences voisines et reprendre la même manipulation qu’en a). Observer ce que devient le terme sans dénominateur quand $n\ge1$.

> [!INDICATION]
> Pour c), tester une suite géométrique. Sa raison se lit sur les deux premières valeurs. Vérifier l’équation que cette raison doit satisfaire et traiter séparément la valeur où la récurrence ne détermine plus le terme suivant.

#### Solution

**a) Calcul de $I_0$ et $I_1$.** On fixe $|x|<1$. On note $s=\sqrt{1-x^2}$ et $r=x/(1+s)$.

Avec $u=\tan(t/2)$, on a $\cos t=(1-u^2)/(1+u^2)$ et $\mathrm dt=2\,\mathrm du/(1+u^2)$. Il vient

$$
I_0(x)=2\int_0^{+\infty}\frac{\mathrm du}{(1-x)+(1+x)u^2}.
$$

En posant $v=u\sqrt{(1+x)/(1-x)}$, puis en intégrant $1/(1+v^2)$, on obtient

$$
\boxed{I_0(x)=\frac{\pi}{s}.}
$$

Comme $x\cos t=1-(1-x\cos t)$, on a $xI_1(x)=I_0(x)-\pi$. Pour $x\ne0$, l’identité $1-s=x^2/(1+s)$ donne $I_1(x)=\pi r/s$.

À $x=0$, l’intégrale de $\cos t$ sur $[0,\pi]$ est nulle. Ainsi,

$$
\boxed{I_1(x)=\frac{\pi r}{s}.}
$$

**b) Relation de récurrence.** Pour $n\ge 1$, l’identité d’addition des cosinus donne

$$
I_{n+1}(x)+I_{n-1}(x)=2\int_0^\pi\frac{\cos(nt)\cos t}{1-x\cos t}\,\mathrm dt.
$$

On multiplie par $x$ et on utilise $\int_0^\pi\cos(nt)\,\mathrm dt=0$. Il vient

$$
\boxed{x\bigl(I_{n+1}(x)+I_{n-1}(x)\bigr)=2I_n(x).}
$$

**c) Calcul de $I_n$.** On a $x(1+r^2)=2r$ en remplaçant $r$ par $x/(1+s)$ et en utilisant $s^2=1-x^2$.

Pour $x\ne 0$, la suite $\bigl(\pi r^n/s\bigr)_{n\ge0}$ vérifie donc la récurrence avec les valeurs initiales de la question a). La récurrence détermine alors chaque terme.

À $x=0$, l’intégrale vaut $\pi$ à l’indice zéro et s’annule aux autres indices. Avec la convention $r^0=1$, la formule s’écrit pour tout $n\ge 0$ et $|x|<1$.

$$
\boxed{I_n(x)=\frac{\pi}{\sqrt{1-x^2}}
\left(\frac{x}{1+\sqrt{1-x^2}}\right)^n.}
$$

> [!METHODE]
> Le changement de variable $u=\tan(t/2)$ rationalise $\cos t$ et la différentielle en même temps. La tangente de l’angle moitié tend vers $+\infty$ au bord droit. On effectue d’abord la substitution sur $[0,b]$ avec $b<\pi$.
>
> On fait ensuite tendre $b$ vers $\pi$. Ici, les deux coefficients $1-x$ et $1+x$ sont positifs, ce qui permet de ramener la primitive à $\arctan$.

**Rappel de cours.** Pour une récurrence linéaire d’ordre deux, quand le coefficient du terme suivant est non nul, deux valeurs initiales suffisent. Ici, le test d’une suite géométrique conduit à l’équation $xq^2-2q+x=0$. Le calcul de $I_1/I_0$ indique quel candidat vérifier. La preuve par récurrence suffit ensuite, puisque le candidat satisfait les deux conditions initiales. À $x=0$, on garde l’intégrale pour déterminer $I_0$.

### Q3

> [!INDICATION]
> Pour a), écrire le dénominateur comme le produit de deux facteurs du premier degré en $z$, conjugués lorsque $z$ est réel. Utiliser les séries géométriques, puis vérifier le cas des angles multiples de $\pi$.

> [!INDICATION]
> Pour b), après la substitution demandée, regrouper $e^a$ et $e^{-a}$ pour reconnaître les fonctions hyperboliques.

> [!INDICATION]
> Pour c), commencer avec $x>0$ et comparer les deux dénominateurs. Penser à multiplier la série par un cosinus de fréquence fixée avant de l’intégrer.

#### Solution

**a) Développements en série entière.** On note $D_t(z)=1-2z\cos t+z^2$. On a $D_t(z)=(1-ze^{it})(1-ze^{-it})$. Pour $|z|<1$, le produit des deux séries géométriques, absolument convergentes, donne

$$
\boxed{\frac{1}{D_t(z)}=\sum_{m=0}^\infty S_m(t)z^m.}
$$

Le coefficient $S_m(t)$ est la somme $\sum_{j=0}^m e^{i(m-2j)t}$. En sommant cette progression géométrique lorsque $t\notin\pi\mathbb Z$ et en évaluant directement la somme pour $t\in\pi\mathbb Z$, on obtient

$$
S_m(t)=
\begin{cases}
\dfrac{\sin((m+1)t)}{\sin t} & \text{si }t\notin\pi\mathbb Z,\\
(m+1)(-1)^{m\ell} & \text{si }t=\ell\pi\text{ avec }\ell\in\mathbb Z.
\end{cases}
$$

D’autre part, une mise au même dénominateur donne

$$
\frac{1-z^2}{D_t(z)}=\frac{1}{1-ze^{it}}+\frac{1}{1-ze^{-it}}-1.
$$

En développant les deux inverses, on trouve

$$
\boxed{\frac{1-z^2}{D_t(z)}=1+2\sum_{m=1}^\infty z^m\cos(mt).}
$$

**b) Série de Fourier.** Soit $a>0$ et $z=e^{-a}$. Les identités $D_t(z)=2z(\cosh a-\cos t)$ et $1-z^2=2z\sinh a$ donnent

$$
\boxed{\frac{1}{\cosh a-\cos t}=\frac{1}{\sinh a}
\left(1+2\sum_{m=1}^{\infty}e^{-ma}\cos(mt)\right).}
$$

La série est normalement convergente en $t$, par comparaison avec la série géométrique de raison $e^{-a}$. L’orthogonalité des sinus et des cosinus sur une période identifie les coefficients de Fourier par intégration terme à terme.

**c) Calcul de $I_n$ par orthogonalité.** On reprend les notations de Q2. Si $0<x<1$, on choisit $a>0$ tel que $\cosh a=1/x$. On en déduit $x\sinh a=s$.

Comme $e^{-a}=\cosh a-\sinh a$, on obtient $e^{-a}=(1-s)/x$. Cette expression vaut $r$ d’après Q2.

On divise le développement de b) par $x$, puis on le multiplie par $\cos(nt)$. On intègre terme à terme sur $[0,\pi]$. Les produits de cosinus de fréquences distinctes ont une intégrale nulle.

Pour $n=0$, seul le terme constant contribue, avec un facteur $\pi$.

Pour $n\ge 1$, seul le terme de fréquence $n$ contribue, avec un facteur $\pi/2$ qui compense le $2$ du coefficient. On retrouve

$$
\boxed{I_n(x)=\frac{\pi r^n}{s}.}
$$

La parité de Q1 étend la formule à $-1<x<0$. À $x=0$, on intègre directement le cosinus, avec la même convention $r^0=1$.

**Rappel de cours.** Pour $m$ et $n$ strictement positifs, la formule produit-somme exprime le produit des deux cosinus comme la demi-somme de ceux de fréquences $m-n$ et $m+n$. Tout cosinus de fréquence entière non nulle a une intégrale nulle sur $[0,\pi]$.

Si $m=n>0$, la demi-somme contient la constante $1/2$, d’où la norme carrée $\pi/2$. Le cosinus de fréquence nulle est la fonction constante $1$ et sa norme carrée vaut $\pi$.

Dans la convention de Fourier $a_0/2+\sum_{m\ge1}(a_m\cos(mt)+b_m\sin(mt))$, le terme constant se lit donc comme $a_0/2$.

> [!METHODE]
> Pour extraire une fréquence d’une série, vérifier la convergence uniforme sur l’intervalle d’intégration avant d’utiliser l’orthogonalité. Ici le majorant $2e^{-ma}/\sinh a$ est indépendant de $t$ pour chaque $a>0$ fixé. Cette vérification autorise la multiplication par le cosinus voulu, qui reste borné par $1$, et le passage de l’intégrale à travers la somme.

> [!PIEGE]
> La formule avec $\cosh a=1/x$ requiert $x>0$. Pour $x<0$, revenir à la symétrie de Q1 avant d’étendre le résultat.

### Q4

> [!INDICATION]
> Pour a), poser $h=1/y$ et réindexer la queue de la série. Retrouver la récurrence des coefficients en multipliant la série de Q3a par son dénominateur.

> [!INDICATION]
> Pour b), développer le quotient en puissances décroissantes de $y$. Distinguer les termes qui forment un polynôme de ceux dont le produit par le diviseur est calculé en a).

> [!INDICATION]
> Pour c), écrire les cosinus avec $z=e^{it}$ et fixer l’angle $\theta$ qui apparaît dans le paramètre $x$. Faire apparaître le diviseur de b) avec cet angle fixé, puis exploiter l’intégrale de la partie réelle du quotient.

#### Solution

**a) Produit avec le reste de la série.** Les coefficients de Q3a ont pour premiers termes $S_0(t)=1$ et $S_1(t)=2\cos t$. En multipliant la série par $D_t(z)$ et en identifiant les coefficients, on obtient, pour $m\ge 2$,

$$
S_m(t)=2\cos t\,S_{m-1}(t)-S_{m-2}(t).
$$

Soit $|y|>1$, $h=1/y$ et $F(h)=\sum_{j=0}^{\infty}S_{p+1+j}(t)h^j$. La borne $|S_m(t)|\le m+1$ assure la convergence absolue.

Par la récurrence, le produit $D_t(h)F(h)$ n’a de termes que de degrés $0$ et $1$. Le terme constant vaut $S_{p+1}(t)$, et le coefficient de $h$ vaut $S_{p+2}(t)-2\cos t\,S_{p+1}(t)$, soit $-S_p(t)$.

Comme $D_t(y)=y^2D_t(h)$ et que la somme demandée vaut $hF(h)$, le produit cherché, pour $0<t<\pi$, est

$$
\boxed{D_t(y)\sum_{m=p+1}^{\infty}\frac{\sin((m+1)t)}{\sin t}\,y^{p-m}
=\frac{y\sin((p+2)t)-\sin((p+1)t)}{\sin t}.}
$$

**b) Division euclidienne.** Le développement de Q3a en $1/y$ donne pour $|y|>1$

$$
\frac{y^{p+2}}{D_t(y)}=\sum_{m=0}^{\infty}S_m(t)y^{p-m}.
$$

On sépare les termes d’indices $0$ à $p$ et on multiplie par $D_t(y)$. D’après a), le produit avec la queue vaut $S_{p+1}(t)y-S_p(t)$. Ce calcul ne repose que sur la récurrence des $S_m$ : il vaut donc pour tout $t$ réel, y compris $t\in\pi\mathbb Z$, où la forme en sinus n’a pas de sens.

Comme l’égalité polynomiale obtenue vaut pour tout $y>1$, elle vaut identiquement. Le premier polynôme est donné en puissances décroissantes et le second est de degré inférieur à $2$. Ce sont le quotient et le reste,

$$
\boxed{Q_{p,t}(X)=\sum_{m=0}^{p}S_m(t)X^{p-m}.}
$$

$$
\boxed{R_{p,t}(X)=S_{p+1}(t)X-S_p(t).}
$$

**c) Valeurs isolées du domaine.** Soient $n\ge2$ et $1\le k\le\lfloor n/2\rfloor$. On pose $\theta=(2k-1)\pi/(2n)$ et $c=\cos\theta$. L’intégrale $I_n(1/c)$ converge par Q1.

Pour $t\ne\theta$ dans $[0,\pi]$, on pose $z=e^{it}$. Alors $D_\theta(z)=2z(\cos t-c)$ et

$$
\frac{\cos(nt)}{1-(1/c)\cos t}=-2c\,\Re\!\left(\frac{z^{n+1}}{D_\theta(z)}\right).
$$

On applique b) avec $p=n-1$. Puisque $\cos(n\theta)=0$, la formule d’addition du sinus donne $S_n(\theta)=cS_{n-1}(\theta)$. Le reste vaut donc $S_{n-1}(\theta)(cz-1)$. Or $z^{-1}=e^{-it}$, si bien que

$$
\Re\!\left(\frac{cz-1}{D_\theta(z)}\right)
=\frac{c-\cos t}{2(\cos t-c)}.
$$

Cette partie réelle vaut $-1/2$. La partie réelle de $Q_{n-1,\theta}(e^{it})$ a pour intégrale $\pi S_{n-1}(\theta)$ sur $[0,\pi]$, puisque seule sa constante contribue. On obtient $I_n(1/c)=-\pi cS_{n-1}(\theta)$. Comme $\sin(n\theta)=(-1)^{k-1}$, il vient

$$
\boxed{I_n\!\left(\frac{1}{\cos\theta}\right)=(-1)^k\pi\cot\theta.}
$$

**Rappel de cours.** Quand une série est multipliée par un polynôme de degré deux, le coefficient d’une puissance donnée est une combinaison d’au plus trois coefficients voisins. Pour la queue réindexée en a), la récurrence annule cette combinaison à partir du degré $2$. Les degrés $0$ et $1$ subsistent parce que des termes précédents manquent dans la queue.

> [!METHODE]
> Une division selon les puissances décroissantes se lit dans un développement au voisinage de l’infini. Les puissances de degré positif ou nul donnent le quotient. On multiplie ensuite la partie en puissances strictement négatives par le diviseur pour retrouver le reste. L’égalité finale porte sur des polynômes. Il suffit qu’elle soit établie pour une infinité de réels pour pouvoir l’appliquer à $z=e^{it}$ en c).

Pour c), le passage sur le cercle unité transforme le dénominateur de degré deux en $2z(\cos t-c)$. Le facteur $\cos t-c$ est réel, ce qui permet de sortir son inverse de la partie réelle. Après division, seul le terme constant du quotient influence l’intégrale, mais le reste a lui aussi une contribution constante. La simplification de sa partie réelle évite d’intégrer séparément des expressions singulières.

> [!PIEGE]
> À l’angle $t=\theta$, c’est le quotient trigonométrique de départ qui se prolonge. Le quotient complexe peut conserver un pôle dans sa partie imaginaire. Prendre la partie réelle avant l’intégration préserve la simplification.

### Q5

> [!INDICATION]
> Pour a), développer $\cos^p t$ par le binôme de Newton et repérer quelles fréquences survivent après multiplication par $\cos(nt)$. Vérifier à part la fréquence nulle. Pour b), chercher à faire apparaître tous ces moments dans une série géométrique.

> [!INDICATION]
> Pour c), distinguer l’indice $n$ qui varie de celui qui est fixé dans la limite. Factoriser la différence avec la formule de Q2, puis exprimer $s$ en fonction de $r$.

> [!INDICATION]
> Pour d), dériver sur $]0,1[$ la série de b) et étudier le signe des termes. Utiliser ensuite la parité pour dessiner les branches de gauche et les premiers coefficients pour placer les tangentes en $0$.

#### Solution

**a) Moments trigonométriques.** Le binôme de Newton appliqué à $(e^{it}+e^{-it})^p$, puis la prise de partie réelle, donnent

$$
\cos^p t=2^{-p}\sum_{j=0}^{p}\binom pj\cos((p-2j)t).
$$

Si $n\ge1$, seuls les indices tels que $p-2j=\pm n$ subsistent par orthogonalité. Lorsqu’ils existent, les deux coefficients binomiaux sont égaux et chaque intégrale associée vaut $\pi/2$. Pour $n=0$, seul $p-2j=0$ contribue, avec une intégrale égale à $\pi$. Ainsi,

$$
\boxed{\int_0^\pi\cos(nt)\cos^p t\,\mathrm dt=
\begin{cases}
\dfrac{\pi}{2^p}\binom{p}{(p-n)/2} & \text{si }p\ge n\text{ et }p-n\text{ est pair},\\
0 & \text{sinon}.
\end{cases}}
$$

**b) Série entière de $I_n$.** Pour $|x|<1$, la série géométrique $\sum_{p\ge0}x^p\cos^p t$ converge normalement sur $[0,\pi]$, car chaque terme est majoré en valeur absolue par $|x|^p$.

On la multiplie par $\cos(nt)$ et on l’intègre terme à terme. D’après a), on ne conserve que les indices $p=n+2j$. On trouve

$$
\boxed{I_n(x)=\pi\sum_{j=0}^{\infty}\binom{n+2j}{j}\left(\frac{x}{2}\right)^{n+2j}.}
$$

Le rayon vaut $1$ : il est au moins $1$ puisque la série converge pour $|x|<1$, et s’il était supérieur à $1$, la somme serait continue en $1$, donc bornée au voisinage de $1$, alors que Q2 donne $I_n(x)\to+\infty$ quand $x\to1^-$.

**c) Suite et limite.** Pour $0<x<1$, la formule de Q2 donne une suite géométrique de raison $r\in]0,1[$, car $r=x/(1+s)<x<1$. **Elle décroît strictement vers $0$.** Pour $n$ fixé, on a

$$
I_n(x)-I_{n+1}(x)=\pi r^n\frac{1-r}{s}.
$$

L’identité $s=(1-r^2)/(1+r^2)$ découle de $r^2=(1-s)/(1+s)$. Par suite,

$$
I_n(x)-I_{n+1}(x)=\pi r^n\frac{1+r^2}{1+r}.
$$

Lorsque $x\to1^-$, on a $r\to1$, d’où

$$
\boxed{\lim_{x\to1^-}\bigl(I_n(x)-I_{n+1}(x)\bigr)=\pi.}
$$

**d) Variations, concavité et tracé.** Sur $]0,1[$, on dérive la série de b) terme à terme. Ses coefficients sont positifs aux puissances présentes, et il existe des termes de degré au moins $2$ pour tout $n$. Il s’ensuit que $I_n'(x)>0$ et $I_n''(x)>0$ sur cet intervalle. La parité de Q1 donne les signes sur $]-1,0[$.

| Indice | Variations sur $]-1,1[$ | Concavité | Valeur en $0$ |
|---|---|---|---|
| $n$ pair | Décroît sur $]-1,0]$, puis croît sur $[0,1[$ | Strictement convexe sur $]-1,1[$ | Minimum égal à $\pi$ à l’indice zéro et à $0$ sinon |
| $n$ impair | Croît strictement sur $]-1,1[$ | Strictement concave à gauche de $0$, strictement convexe à droite, avec un point d’inflexion en $0$ | $0$ |

Pour $n$ pair, la stricte convexité sur tout l’intervalle découle de la croissance stricte de $I_n'$ sur chaque demi-intervalle et de sa continuité en $0$. La dérivée seconde en $0$ est nulle pour les indices pairs $n\ge4$.

La pente en $0$ vaut $\pi/2$ pour $n=1$ et $0$ dans tous les autres cas.

Toutes les courbes tendent vers $+\infty$ en $1^-$. En $-1^+$, la limite vaut $+\infty$ pour les indices pairs et $-\infty$ pour les indices impairs. Les droites $x=\pm1$ sont donc des asymptotes verticales.

Pour $0<x<1$, les cinq courbes sont au-dessus de l’axe horizontal. L’ordre de bas en haut est $I_4, I_3, I_2, I_1, I_0$.

Sur $]-1,0[$, l’ordre de bas en haut avec l’axe horizontal est $I_1, I_3, 0, I_4, I_2, I_0$.

Pour affiner le dessin, à $x=4/5$ on lit $r=1/2$ dans la formule de Q2 et

$$
\frac{I_n(4/5)}{\pi}=\frac{5}{3\cdot 2^n}.
$$

Le tracé ci-dessous utilise l’ordonnée $I_n(x)/\pi$. Les lettres $A$ à $E$ repèrent respectivement les indices $0$ à $4$. Les deux verticales latérales matérialisent les asymptotes $x=\pm1$, et la verticale centrale l’axe $x=0$. L’astérisque signale plusieurs courbes dans une même case du dessin.

```text
 2.4 |* AA                               |                               AAB*|
     |*  A                               |                               A B*|
 2.0 |*C AA                              |                              AA **|
     |EC  AAA                            |                            AAA B**|
     |EC    AAA                          |                          AAA   BC*|
     |EC      AAAAA                      |                      AAAAA    BB**|
     |ECC         AAAAAAAAA              |              AAAAAAAAA       BBC*E|
 1.0 |EECC                AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA             BBBCC*E|
     | E CC                              |                          BBB CCD* |
     | EE CC                             |                       BBBB  CCD*E |
     |  EE CCCC                          |                 BBBBBBB  CCC*D*E  |
     |   EEEE CCCCCCCCC                  |      BBBBBBBBBBBBCCCCCC***D**EE   |
 0.0 -------EEEE***************************************************EEEE-------
     |     DDDDDD      BBBBBBBBBBBB      |                                   |
     |   DDD     BBBBBBB                 |                                   |
     |  DD    BBBB                       |                                   |
     | DD   BBB                          |                                   |
-1.0 | D  BBB                            |                                   |
     | D BB                              |                                   |
     |DDBB                               |                                   |
     |D B                                |                                   |
     |DBB                                |                                   |
-2.0 |DB                                 |                                   |
     |DB                                 |                                   |
     |DB                                 |                                   |
     |*B                                 |                                   |
     |*                                  |                                   |
-3.0 |*                                  |                                   |
-3.2 |*                                  |                                   |
     -1                                  0                                   1
```

**Rappel de cours.** Une série entière peut être dérivée terme à terme sur l’intervalle ouvert de convergence. Sur chaque segment intérieur à cet intervalle, les séries dérivées convergent uniformément. Ici, pour $n=0$, le terme constant disparaît dès la première dérivation et la puissance $2$ prend le relais. Pour $n=1$, le terme linéaire disparaît à la seconde dérivation et la puissance $3$ garantit encore la stricte positivité à droite.

> [!PIEGE]
> En c), les deux fonctions tendent vers $+\infty$ lorsque $x\to1^-$ et la différence se calcule en factorisant avant de passer à la limite. En d), lorsqu’une dérivée seconde s’annule en un point, observer son signe de part et d’autre. Pour les indices pairs, elle garde le même signe autour de $0$, tandis que pour les indices impairs elle change de signe.

**Construction du tracé.** On peut aussi utiliser $u=r(x)$ comme paramètre commun. Lorsque $u$ parcourt $]-1,1[$, l’abscisse et l’ordonnée normalisée s’écrivent

$$
x=\frac{2u}{1+u^2}.
$$

$$
\frac{I_n(x)}{\pi}=\frac{1+u^2}{1-u^2}\,u^n.
$$

Pour placer les points, choisir $u$ parmi $1/3, 1/2, 2/3$. Ces valeurs donnent, dans l’ordre, les abscisses $3/5, 4/5, 12/13$.

À chaque abscisse, calculer l’ordonnée de la première courbe puis la multiplier successivement par $u$ pour les quatre autres. Reporter les points à gauche en appliquant la symétrie propre à chaque indice.

À l’origine, les courbes des indices $2,3,4$ ont la même tangente. Leurs premiers termes non nuls sont respectivement de degré $2,3,4$. Ce sont ces ordres qui les distinguent au voisinage de $0$.

## Bilan

- **Convergence impropre.** Localiser les zéros du dénominateur et comparer les ordres d’annulation. La distinction entre un pôle et une singularité amovible se réutilise dans l’étude de quotients de fonctions.
- **Récurrences et Fourier.** Un produit par $\cos t$ relie deux fréquences voisines. Pour extraire un coefficient, factoriser d’abord le dénominateur en complexes, contrôler la convergence et exploiter l’orthogonalité.
- **Division euclidienne.** Lire le quotient dans les puissances non négatives d’un développement à l’infini, puis calculer exactement le produit du diviseur par la queue de la série.
- **Séries entières et graphes.** Revoir la dérivation terme à terme, les liens entre parité et dérivées et les critères de convexité. Le premier terme non nul donne l’allure près de l’origine. Les limites, les symétries et un point exact par branche suffisent à fixer l’échelle du tracé.
