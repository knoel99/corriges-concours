# X P prime — Deuxième composition de mathématiques 1994 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce problème de quatre heures étudie une surface paramétrée de l’espace, les courbes obtenues en fixant l’un des paramètres et l’écriture locale de la surface comme un graphe. On note $\mathcal R=[-\pi/2,\pi/2]\times[-\pi,\pi]$ et $\mathcal M=F(\mathcal R)$.

## Partie I

### Q1

#### Solution

On introduit le rayon $r=2+\sin u\cos v$ et les vecteurs du repère cylindrique.

$$e_r(v)=(\cos 2v,\sin 2v,0)$$

$$e_\theta(v)=(-\sin 2v,\cos 2v,0)$$

Posons $w(v)=\cos v\,e_r(v)+\sin v\,e_3$ et $w_\perp(v)=-\sin v\,e_r(v)+\cos v\,e_3$. On a $F(u,v)=2e_r(v)+\sin u\,w(v)$. Comme $e_r'(v)=2e_\theta(v)$, la dérivation donne

$$\boxed{F_u(u,v)=\cos u\,w(v)}$$

$$\boxed{F_v(u,v)=2r\,e_\theta(v)+\sin u\,w_\perp(v)}$$

Les trois vecteurs $w(v)$, $w_\perp(v)$ et $e_\theta(v)$ forment une base orthonormée. Par conséquent,

$$\boxed{\lVert F_u(u,v)\rVert^2=\cos^2u}$$

$$\boxed{\lVert F_v(u,v)\rVert^2=4r^2+\sin^2u}$$

$$\boxed{\bigl(F_u(u,v)\mid F_v(u,v)\bigr)=0}$$

### Q2

#### Solution

Le rayon de la projection horizontale appartient à $[1,3]$. L’égalité des deux projections impose donc l’égalité des rayons et des angles polaires modulo $2\pi$. On a ainsi $v'=v+k\pi$ pour un entier $k$. En comparant le rayon moins $2$ et la hauteur, on obtient

$$\sin u'\,(\cos v',\sin v')=\sin u\,(\cos v,\sin v)$$

Le changement d’angle multiplie le vecteur unitaire par $(-1)^k$. Comme le sinus est injectif sur $[-\pi/2,\pi/2]$, on trouve $u'=(-1)^k u$.

Réciproquement, ce double changement conserve le rayon, l’angle polaire et la hauteur. **Tous les antécédents** s’obtiennent en prenant les entiers $k$ tels que $v+k\pi$ reste dans $[-\pi,\pi]$, puis en posant

$$\boxed{(u',v')=\bigl((-1)^k u,v+k\pi\bigr)}$$

### Q3

#### Solution

Soit $\theta\in[-\pi,\pi]$ un angle polaire. On peut choisir $v=\theta/2$.

Tout autre choix d’antécédent angulaire diffère d’un multiple de $\pi$ et laisse inchangé l’intervalle des valeurs du rayon, puisque $\sin u$ prend toutes les valeurs de $[-1,1]$. Comme $\cos(\theta/2)\geqslant 0$, la projection est la région polaire

$$\boxed{r\in[\,2-\cos(\theta/2),\,2+\cos(\theta/2)\,]}$$

Les courbes intérieure et extérieure se rejoignent uniquement en $P=(-2,0)$. Sur l’axe des abscisses, la projection contient $P$ et le segment qui va de $(1,0)$ à $(3,0)$. La région est symétrique par rapport à cet axe.

Croquis schématique de la région projetée. Les pointillés et le trait double marquent la zone projetée. Le losange marque $P$.

```text
               ↑
          ·····│·········
       ········│············
     ··········│··············
    ···········│················
   ····        │   ··············
   ··          │     ·············
   ·           │     ·············
──◆────────────┼──────════════════─→
   ·           │     ·············
   ··          │     ·············
   ····        │   ··············
    ···········│················
     ··········│··············
       ········│············
          ·····│·········
               │
```

### Q4

#### Solution

La valeur absolue de $F_3(u,v)=\sin u\sin v$ est au plus $1$. L’égalité exige que chacun des deux paramètres vaille $\pi/2$ ou son opposé.

$$\boxed{\max_{\mathcal R}F_3=1}$$

Ce maximum est atteint exactement aux deux couples où $u$ et $v$ ont le même signe.

$$\boxed{\min_{\mathcal R}F_3=-1}$$

Ce minimum est atteint exactement aux deux couples où ils ont des signes opposés.

Sur le rectangle des paramètres, les autres extrema locaux sont les points de hauteur nulle avec $u\neq 0$ sur les côtés $v=\pm\pi$.

Près de $v=\pi$, $\sin v$ est positif à l’intérieur du rectangle. Ces points sont donc des minima locaux pour $u>0$ et des maxima locaux pour $u<0$. Près de $v=-\pi$, le signe de $\sin v$ est inversé et les rôles s’échangent.

Ailleurs, hors des extrema globaux, on peut faire varier la hauteur dans les deux sens en faisant varier $u$ ou $v$, ou les deux si les deux sinus s’annulent.

### Q5

#### Solution

**a)** Comme $\sin u$ parcourt $[-1,1]$, $\mathcal C_b$ est le segment d’extrémités $2e_r(b)\pm w(b)$.

Sa projection horizontale est le segment radial d’extrémités $(2\pm\cos b)e_r(b)$. Pour $b=\pm\pi/2$, ces deux extrémités coïncident en $(-2,0,0)$.

**b)** Le vecteur reliant les extrémités est $2w(b)$. Comme $w(b)$ est unitaire, **la longueur de $\mathcal C_b$ vaut $2$**.

### Q6

#### Solution

Pour $|u|<\pi/2$, les deux dérivées de Q1 sont orthogonales et non nulles. L’angle polaire de la projection, choisi localement au voisinage de $2v$, détermine le paramètre $v$ sur une branche locale. Si $p=(x,y,z)$ appartient à la surface, avec $\rho=\sqrt{x^2+y^2}$, on récupère alors l’autre paramètre par

$$\sin u=(\rho-2)\cos v+z\sin v$$

En effet, tout antécédent dont l’angle diffère d’un multiple de $\pi$ se ramène à cette branche par le changement de Q2. Le sinus s’inverse au voisinage du paramètre considéré. On dispose donc d’un paramétrage local régulier de toute la surface près du point, y compris au raccord $v=\pm\pi$ en prolongeant les formules trigonométriques. **Le plan tangent passe par $F(u,v)$ et a pour directions $F_u(u,v)$ et $F_v(u,v)$.**

Pour $u=0$, ces deux vecteurs sont $w(v)$ et $4e_\theta(v)$. Leur produit vectoriel normalisé donne

$$\boxed{N(v)=(-\sin v\cos 2v,-\sin v\sin 2v,\cos v)}$$

## Partie II

Pour $a\in[-\pi/2,\pi/2]$, la courbe $\mathcal D_a$ est l’image de l’application $\psi_a\colon v\mapsto F(a,v)$ sur $[-\pi,\pi]$.

### Q7

#### Solution

Si les deux courbes coïncident, $F(a,0)$ possède un antécédent de première coordonnée $a'$. Par Q2, $a'$ vaut $a$ ou $-a$.

Réciproquement, pour tout $v\in[-\pi,\pi]$, on peut décaler l’angle de $\pi$ ou de $-\pi$ en restant dans cet intervalle. Le point obtenu avec le paramètre $-a$ est le même par Q2. On obtient l’inclusion inverse en échangeant les deux courbes.

**L’égalité des courbes a lieu exactement lorsque**

$$\boxed{a'\in\{a,-a\}}$$

### Q8

#### Solution

**a)** On a $F(0,v)=2e_r(v)$. **La courbe $\mathcal D_0$ est le cercle de centre $O$ et de rayon $2$ du plan $(e_1,e_2)$.**

**b)** Supposons qu’il existe un champ continu de normales unitaires $V$ sur ce cercle. La fonction suivante est continue sur $[0,\pi]$ et prend ses valeurs dans $\{-1,1\}$, donc elle est constante.

$$\varepsilon(v)=\bigl(V(F(0,v))\mid N(v)\bigr)$$

Or $F(0,\pi)=F(0,0)$ tandis que $N(\pi)=-N(0)$. Il en résulte $\varepsilon(\pi)=-\varepsilon(0)$, ce qui contredit la constance. **Le choix continu demandé est impossible.**

### Q9

#### Solution

Pour $v\in[-\pi,0]$, le décalage de $\pi$ conserve $e_r(v)$ et change $w(v)$ en son opposé. Ainsi

$$\frac{F(a,v)+F(a,v+\pi)}{2}=F(0,v)$$

Ces milieux parcourent $\mathcal D_0$. Tout plan contenant $\mathcal D_a$ contient donc le cercle central et coïncide avec le plan $z=0$.

Or $F_3(a,\pi/2)=\sin a$. Cette coordonnée s’annule uniquement pour $a=0$ dans l’intervalle prescrit, et $\mathcal D_0$ est bien plane. **La seule valeur possible est $a=0$.**

### Q10

#### Solution

Par le décalage utilisé en Q7, tout point de $\mathcal M$ possède un antécédent avec $u\geqslant 0$. Pour $m=(x,y,z)\in\mathcal M$, posons $\rho=\sqrt{x^2+y^2}$. Si $m=F(u,v)$, on a

$$\sqrt{(\rho-2)^2+z^2}=|\sin u|$$

La fonction suivante est donc définie et continue sur $\mathcal M$.

$$f(m)=\arcsin\!\left(\sqrt{(\rho-2)^2+z^2}\right)$$

Elle vérifie $f(F(u,v))=|u|$. En prenant les représentants avec $u\geqslant 0$, on obtient, pour tout $a\in[0,\pi/2]$,

$$f^{-1}(\{a\})=\mathcal D_a$$

**a)** Le complémentaire est l’image d’un rectangle convexe.

$$\mathcal M\setminus\mathcal D_0=F\bigl(]0,\pi/2]\times[-\pi,\pi]\bigr)$$

L’image par $F$ d’un segment reliant deux antécédents dans ce rectangle fournit un chemin entre les deux points correspondants. **Le complémentaire est connexe au sens de l’énoncé.**

**b)** Pour $0<a<\pi/2$, le complémentaire est la réunion des deux ensembles

$$E_-=F\bigl([0,a[\times[-\pi,\pi]\bigr)$$

$$E_+=F\bigl(]a,\pi/2]\times[-\pi,\pi]\bigr)$$

Chacun est non vide et connexe par le même argument de convexité. Ils sont disjoints, car $f<a$ sur le premier et $f>a$ sur le second. Sur un chemin qui joindrait les deux, $f$ prendrait la valeur $a$ par le théorème des valeurs intermédiaires. Ce chemin rencontrerait donc $\mathcal D_a$.

**Le complémentaire possède exactement les deux composantes connexes par arcs $E_-$ et $E_+$.**

### Q11

#### Solution

D’après Q1, la longueur du chemin paramétré $\psi_a$ est

$$\ell(a)=\int_{-\pi}^{\pi}\sqrt{\sin^2a+4(2+\sin a\cos v)^2}\,\mathrm dv$$

L’intégrande est continu sur le rectangle compact $\mathcal R$. Sa continuité uniforme implique celle de $\ell$ sur $[-\pi/2,\pi/2]$.

Pour $a\neq 0$, Q2 montre que $\psi_a$ est injective sur $[-\pi,\pi[$. Elle parcourt son image une seule fois et **$L(a)=\ell(a)$**. Pour $a=0$, le chemin parcourt deux fois le cercle. On calcule alors la longueur de l’image sur un seul tour.

$$\boxed{L(0)=\int_0^\pi 4\,\mathrm dv}$$

$$\boxed{L(0)=4\pi}$$

Comme $\ell(0)=8\pi$, on a

$$\boxed{\lim_{a\to 0}L(a)=8\pi}$$

**La longueur de la courbe image est continue pour $a\neq 0$ et discontinue en $0$.** La longueur $\ell$ du chemin avec multiplicité est continue partout.

## Partie III

On étudie la projection $g(u,v)=(F_1(u,v),F_2(u,v))$. Dans les calculs du plan, $e_r(v)$ et $e_\theta(v)$ désignent aussi les vecteurs à deux coordonnées correspondants.

### Q12

#### Solution

Les colonnes de $Dg(0,v_0)$ sont les projections de $F_u(0,v_0)$ et de $F_v(0,v_0)$ données en Q1.

$$Dg(0,v_0)=\begin{pmatrix}\cos v_0\cos 2v_0&-4\sin 2v_0\\ \cos v_0\sin 2v_0&4\cos 2v_0\end{pmatrix}$$

Le repère polaire étant orthonormé direct, le déterminant vaut

$$\boxed{J(0,v_0)=4\cos v_0}$$

### Q13

#### Solution

**a)** Soit $p_0=g(0,v_0)$. Pour $p=(x,y)$ près de $p_0$, le produit scalaire $(p\mid e_r(v_0))$ est strictement positif. On peut donc poser

$$v(p)=v_0+\frac12\arctan\!\left(\frac{(p\mid e_\theta(v_0))}{(p\mid e_r(v_0))}\right)$$

C’est le demi-angle de $p$ choisi au voisinage de $v_0$. Si $v_0\neq\pm\pi/2$, son cosinus reste non nul près de $p_0$. En notant $\rho(p)=\lVert p\rVert$, on pose

$$u(p)=\arcsin\!\left(\frac{\rho(p)-2}{\cos v(p)}\right)$$

Le quotient est voisin de $0$. Ces formules sont différentiables et inversent le rayon et l’angle de $g$ au voisinage du point considéré. **L’application $g$ est localement injective et admet la réciproque différentiable $h(p)=(u(p),v(p))$.**

Pour $v_0=\pm\pi$, on utilise le prolongement trigonométrique de $g$ sur un voisinage ouvert, puis on restreint l’inverse à l’image du voisinage relatif dans $\mathcal R$.

**b)** Par les expressions précédentes,

$$(F_3\circ h)(p)=(\rho(p)-2)\tan v(p)$$

Aux bornes $v_0=\pm\pi$, on différencie le prolongement construit en a). Au point $p_0$, le facteur $\rho(p)-2$ s’annule et le gradient de $\rho$ vaut $e_r(v_0)$. La règle du produit donne

$$\boxed{\partial_x(F_3\circ h)(p_0)=\tan v_0\cos 2v_0}$$

$$\boxed{\partial_y(F_3\circ h)(p_0)=\tan v_0\sin 2v_0}$$

### Q14

#### Solution

Le point étudié est $F(0,0)=(2,0,0)$. Par Q6, son plan tangent est $z=0$. Près de ce point, toute la surface relève de la branche $v$ proche de $0$, d’après le choix local de Q6.

Pour $p=(x,y)$ voisin de $(2,0)$, posons $\rho=\sqrt{x^2+y^2}$. La formule de l’angle moitié donne $\tan v=y/(\rho+x)$, donc le graphe s’écrit

$$\boxed{z=\frac{(\rho-2)y}{\rho+x}}$$

Le dénominateur est strictement positif. La surface est au-dessus du plan lorsque $\rho-2$ et $y$ sont de même signe, au-dessous lorsqu’ils sont de signes opposés.

Dans le plan tangent, l’intersection locale est la réunion d’un arc du cercle $\rho=2$ et d’un segment de la droite $y=0$. En $(2,0,0)$, la tangente au cercle est parallèle à $e_2$ et le segment est parallèle à $e_1$. **Le point est un point selle de la surface.**

## Bilan

La lecture du rayon, de l’angle et de la hauteur détermine les antécédents de $F$. Le changement simultané $u\mapsto -u$ et $v\mapsto v+\pi$ explique le raccord de la surface et le retournement de la normale le long du cercle central. La projection horizontale fournit enfin une représentation locale par un graphe qui traverse son plan tangent.
