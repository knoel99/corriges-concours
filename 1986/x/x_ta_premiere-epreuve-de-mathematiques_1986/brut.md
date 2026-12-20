# X TA — Première épreuve de mathématiques 1986 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/56ea105beb6c2f4f6e7ba39e0363f07880d3fa4a#diff-a69c0344617e3d11774e050af4803aef3777bca9779706f0e490e836b0806f12) |

## Présentation du sujet

L’épreuve de quatre heures étudie, pour $n\in\mathbb N$, les intégrales

$$
I_n(x)=\int_0^\pi\frac{\cos(nt)}{1-x\cos t}\,\mathrm dt.
$$

Les questions 1 à 3 déterminent leur domaine de définition et calculent leur valeur sur $]-1,1[$ par récurrence puis par séries de Fourier. La question 4 traite les valeurs admissibles de $x$ hors de cet intervalle à l’aide d’une division euclidienne. La question 5 revient sur $]-1,1[$ pour développer $I_n$ en série entière et étudier ses variations.

## Questions

### Q1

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

### Q2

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

### Q3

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

### Q4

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

### Q5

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

## Bilan

Sur $]-1,1[$, la récurrence et l’orthogonalité de Fourier donnent la même expression explicite. Hors de cet intervalle, la convergence repose sur l’annulation du numérateur au zéro du dénominateur. La division euclidienne fournit les valeurs correspondantes. Le signe des coefficients de la série entière, combiné à la parité, détermine les variations et la concavité.
