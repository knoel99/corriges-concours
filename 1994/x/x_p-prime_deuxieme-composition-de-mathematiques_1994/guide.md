# X P prime — Deuxième composition de mathématiques 1994 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Le problème de quatre heures porte sur une bande paramétrée de l’espace. Le paramètre $v$ fait tourner la direction horizontale d’un angle $2v$, tandis que $\sin u$ mesure un déplacement signé dans un plan passant par l’axe vertical. Le domaine est $\mathcal R=[-\pi/2,\pi/2]\times[-\pi,\pi]$ et la surface est $\mathcal M=F(\mathcal R)$.

- La partie I construit les outils de calcul. Les dérivées partielles donnent le plan tangent, tandis que le rayon et l’angle polaire permettent de retrouver les paramètres et de dessiner la projection.
- La partie II exploite les différents parcours de la même surface. Elle demande de reconnaître des courbes, de suivre une normale le long d’un cercle, d’étudier des chemins et de calculer des longueurs.
- La partie III utilise le rayon et une branche locale de l’angle pour fabriquer une réciproque, puis étudier le signe de la hauteur par rapport au plan tangent.

Les calculs de Q1, Q4 et Q5 donnent des points d’appui rapides. Soigner Q2 dès le début permet de résoudre plusieurs questions de la partie II. Le raisonnement de Q8 et la longueur de Q11 demandent de distinguer un point de la surface de la manière dont il est parcouru. La dernière partie est courte une fois l’inversion locale explicitée.

## Partie I

**Rappel de cours.** En coordonnées cylindriques, le vecteur radial a pour dérivée le vecteur orthoradial multiplié par la dérivée de l’angle. Ici l’angle vaut $2v$, ce qui explique le facteur $2$. Pour un paramétrage local, deux dérivées partielles linéairement indépendantes engendrent le plan tangent. Leur produit vectoriel, divisé par sa norme, donne une normale unitaire.

### Q1

> [!INDICATION]
> Regarder la projection de $F$ dans le plan horizontal. Introduire un vecteur radial de même direction et le vecteur unitaire qui lui est orthogonal dans ce plan.

> [!INDICATION]
> Dériver en tenant compte de la rotation du repère avec $v$. Pour les normes et le produit scalaire, regrouper les termes selon les directions orthogonales.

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

> [!METHODE]
> Le repère tourne avec $v$ alors que $u$ agit à repère fixé. Pour refaire le calcul, on peut séparer dans $F_v$ la variation du rayon, la rotation horizontale et la variation de la hauteur. Le terme de rotation est orthogonal aux deux autres, ce qui simplifie immédiatement la norme.

### Q2

> [!INDICATION]
> Comparer d’abord les projections horizontales. Comme leur rayon est strictement positif, l’égalité des projections impose une congruence sur les angles.

> [!INDICATION]
> Regrouper ensuite le rayon diminué de $2$ et la troisième coordonnée dans un vecteur du plan. Examiner leur changement lorsque $v$ est décalé d’un multiple de $\pi$.

#### Solution

Le rayon de la projection horizontale appartient à $[1,3]$. L’égalité des deux projections impose donc l’égalité des rayons et des angles polaires modulo $2\pi$. On a ainsi $v'=v+k\pi$ pour un entier $k$. En comparant le rayon moins $2$ et la hauteur, on obtient

$$\sin u'\,(\cos v',\sin v')=\sin u\,(\cos v,\sin v)$$

Le changement d’angle multiplie le vecteur unitaire par $(-1)^k$. Comme le sinus est injectif sur $[-\pi/2,\pi/2]$, on trouve $u'=(-1)^k u$.

Réciproquement, ce double changement conserve le rayon, l’angle polaire et la hauteur. **Tous les antécédents** s’obtiennent en prenant les entiers $k$ tels que $v+k\pi$ reste dans $[-\pi,\pi]$, puis en posant

$$\boxed{(u',v')=\bigl((-1)^k u,v+k\pi\bigr)}$$

Ainsi, pour $0<v<\pi$, les choix sont $v$ et $v-\pi$. Pour $-\pi<v<0$, ils sont $v$ et $v+\pi$.

Quand $v$ vaut $-\pi$, $0$ ou $\pi$, ces trois valeurs sont admissibles. La formule fixe le signe du premier paramètre pour chacune. Quand $u=0$, ce changement de signe laisse évidemment le premier paramètre égal à zéro.

### Q3

> [!INDICATION]
> Pour un angle polaire fixé, déterminer les valeurs de $v$ compatibles. Puis faire parcourir à $\sin u$ tout son intervalle.

> [!INDICATION]
> Tracer les deux rayons extrêmes en fonction de l’angle et regarder sur quel rayon ils se rejoignent.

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

Pour placer les deux contours sur les demi-axes verticaux, prendre $\theta=\pm\pi/2$. Les rayons sont alors $2-\sqrt{2}/2$ et $2+\sqrt{2}/2$. Pour $\theta=\pm\pi$, les deux rayons valent $2$.

> [!METHODE]
> Lorsqu’un angle est connu et que le rayon dépend d’un second paramètre, tracer les valeurs minimale et maximale du rayon sur chaque demi-droite. Remplir l’intervalle entre ces valeurs après avoir vérifié que toutes les valeurs intermédiaires sont prises.

### Q4

> [!INDICATION]
> Majorer séparément la valeur absolue des deux facteurs de $F_3$. Puis examiner quand chacun atteint sa borne et utiliser les signes du produit.

#### Solution

La valeur absolue de $F_3(u,v)=\sin u\sin v$ est au plus $1$. L’égalité exige que chacun des deux paramètres vaille $\pi/2$ ou son opposé.

$$\boxed{\max_{\mathcal R}F_3=1}$$

Ce maximum est atteint exactement aux deux couples où $u$ et $v$ ont le même signe.

$$\boxed{\min_{\mathcal R}F_3=-1}$$

Ce minimum est atteint exactement aux deux couples où ils ont des signes opposés.

Sur le rectangle des paramètres, les autres extrema locaux sont les points de hauteur nulle avec $u\neq 0$ sur les côtés $v=\pm\pi$.

Près de $v=\pi$, $\sin v$ est positif à l’intérieur du rectangle. Ces points sont donc des minima locaux pour $u>0$ et des maxima locaux pour $u<0$. Près de $v=-\pi$, le signe de $\sin v$ est inversé et les rôles s’échangent.

Ailleurs, hors des extrema globaux, on peut faire varier la hauteur dans les deux sens en faisant varier $u$ ou $v$, ou les deux si les deux sinus s’annulent.

Par exemple, le couple $(\pi/2,-\pi/2)$ donne le minimum, et $(-\pi/2,-\pi/2)$ donne le maximum. La présence des deux bornes en $u$ est essentielle pour que ces valeurs soient atteintes.

### Q5

> [!INDICATION]
> Écrire $F(u,b)$ comme un point fixe auquel on ajoute un vecteur de direction fixe multiplié par $\sin u$.

> [!INDICATION]
> Projeter la direction sur le plan horizontal, puis utiliser la norme de la direction initiale pour calculer la longueur du segment dans l’espace.

#### Solution

**a)** Comme $\sin u$ parcourt $[-1,1]$, $\mathcal C_b$ est le segment d’extrémités $2e_r(b)\pm w(b)$.

Sa projection horizontale est le segment radial d’extrémités $(2\pm\cos b)e_r(b)$. Pour $b=\pm\pi/2$, ces deux extrémités coïncident en $(-2,0,0)$.

**b)** Le vecteur reliant les extrémités est $2w(b)$. Comme $w(b)$ est unitaire, **la longueur de $\mathcal C_b$ vaut $2$**.

La projection peut raccourcir le segment. Le vecteur projeté qui relie les deux extrémités est $2\cos b\,e_r(b)$, de longueur $2|\cos b|$. Cette formule donne aussi la longueur nulle du segment réduit à un point.

### Q6

> [!INDICATION]
> Utiliser les normes et l’orthogonalité de Q1. Pour passer du paramétrage au voisinage sur la surface, choisir une branche de l’angle polaire au voisinage du point étudié.

> [!INDICATION]
> Pour $u=0$, simplifier les deux directions tangentes avant de calculer une normale. Dans la base cylindrique, examiner les produits vectoriels entre vecteurs de base.

#### Solution

Pour $|u|<\pi/2$, les deux dérivées de Q1 sont orthogonales et non nulles. L’angle polaire de la projection, choisi localement au voisinage de $2v$, détermine le paramètre $v$ sur une branche locale. Si $p=(x,y,z)$ appartient à la surface, avec $\rho=\sqrt{x^2+y^2}$, on récupère alors l’autre paramètre par

$$\sin u=(\rho-2)\cos v+z\sin v$$

En effet, tout antécédent dont l’angle diffère d’un multiple de $\pi$ se ramène à cette branche par le changement de Q2. Le sinus s’inverse au voisinage du paramètre considéré. On dispose donc d’un paramétrage local régulier de toute la surface près du point, y compris au raccord $v=\pm\pi$ en prolongeant les formules trigonométriques. **Le plan tangent passe par $F(u,v)$ et a pour directions $F_u(u,v)$ et $F_v(u,v)$.**

Pour $u=0$, ces deux vecteurs sont $w(v)$ et $4e_\theta(v)$. Leur produit vectoriel normalisé donne

$$\boxed{N(v)=(-\sin v\cos 2v,-\sin v\sin 2v,\cos v)}$$

> [!METHODE]
> L’angle local se lit sur une projection de rayon strictement positif. La hauteur et le rayon donnent ensuite ensemble le coefficient de $w(v)$ dans le plan engendré par $e_r(v)$ et $e_3$. Cette reconstruction fonctionne même quand $\cos v=0$, car elle utilise aussi le terme en $\sin v$.

## Partie II

Pour $a\in[-\pi/2,\pi/2]$, la courbe $\mathcal D_a$ est l’image de l’application $\psi_a\colon v\mapsto F(a,v)$ sur $[-\pi,\pi]$.

**Rappels de cours.** Dans un ensemble convexe, le segment entre deux points fournit un chemin. L’image de ce segment par une application continue est un chemin dans l’ensemble image. Sur tout chemin, une fonction réelle continue prend les valeurs intermédiaires entre celles des extrémités. Pour un chemin de classe $\mathcal C^1$, la longueur est l’intégrale de la norme du vecteur vitesse.

### Q7

> [!INDICATION]
> Si les courbes coïncident, choisir un point de la première et appliquer Q2 à ses antécédents. Pour la réciproque, chercher un décalage de $v$ qui conserve l’angle horizontal, puis comparer les déplacements radial et vertical.

#### Solution

Si les deux courbes coïncident, $F(a,0)$ possède un antécédent de première coordonnée $a'$. Par Q2, $a'$ vaut $a$ ou $-a$.

Réciproquement, pour tout $v\in[-\pi,\pi]$, on peut décaler l’angle de $\pi$ ou de $-\pi$ en restant dans cet intervalle. Le point obtenu avec le paramètre $-a$ est le même par Q2. On obtient l’inclusion inverse en échangeant les deux courbes.

**L’égalité des courbes a lieu exactement lorsque**

$$\boxed{a'\in\{a,-a\}}$$

On peut prendre concrètement $v'=v-\pi$ pour $v\geqslant 0$ et $v'=v+\pi$ pour $v<0$.

Dans les deux cas, l’angle horizontal est conservé et le changement de signe de $a$ compense le changement de signe de $w$.

### Q8

> [!INDICATION]
> Pour reconnaître $\mathcal D_0$, regarder séparément le rayon, l’angle et la hauteur lorsque $u=0$.

> [!INDICATION]
> Si un choix continu existe, comparer la normale qu’il donne à $N(v)$ à l’aide d’un produit scalaire. Examiner deux valeurs de $v$ qui terminent un seul tour.

#### Solution

**a)** On a $F(0,v)=2e_r(v)$. **La courbe $\mathcal D_0$ est le cercle de centre $O$ et de rayon $2$ du plan $(e_1,e_2)$.**

**b)** Supposons qu’il existe un champ continu de normales unitaires $V$ sur ce cercle. La fonction suivante est continue sur $[0,\pi]$ et prend ses valeurs dans $\{-1,1\}$, donc elle est constante.

$$\varepsilon(v)=\bigl(V(F(0,v))\mid N(v)\bigr)$$

Or $F(0,\pi)=F(0,0)$ tandis que $N(\pi)=-N(0)$. Il en résulte $\varepsilon(\pi)=-\varepsilon(0)$, ce qui contredit la constance. **Le choix continu demandé est impossible.**

> [!PIEGE]
> L’angle en coordonnées cartésiennes est $2v$. Le parcours d’un tour s’achève donc après une variation de $\pi$ en $v$. En comparant les valeurs aux extrémités de $[-\pi,\pi]$, on aurait examiné deux tours et manqué le retournement de la normale.

### Q9

> [!INDICATION]
> Un plan affine contient le milieu de deux de ses points. Associer des valeurs de $v$ pour lesquelles les déplacements par rapport au cercle central s’opposent, puis examiner les hauteurs.

#### Solution

Pour $v\in[-\pi,0]$, le décalage de $\pi$ conserve $e_r(v)$ et change $w(v)$ en son opposé. Ainsi

$$\frac{F(a,v)+F(a,v+\pi)}{2}=F(0,v)$$

Ces milieux parcourent $\mathcal D_0$. Tout plan contenant $\mathcal D_a$ contient donc le cercle central et coïncide avec le plan $z=0$.

Or $F_3(a,\pi/2)=\sin a$. Cette coordonnée s’annule uniquement pour $a=0$ dans l’intervalle prescrit, et $\mathcal D_0$ est bien plane. **La seule valeur possible est $a=0$.**

> [!METHODE]
> Pour une question de planéité, la présence de trois points non alignés fixe le seul plan candidat. Ici, les milieux des paires de points fournissent même un cercle entier qui fixe ce plan.

### Q10

> [!INDICATION]
> Pour a), chercher des antécédents de même signe en $u$, afin de pouvoir les relier par un segment du domaine des paramètres.

> [!INDICATION]
> Pour b), récupérer $|u|$ à partir du rayon et de la hauteur. Penser à la norme du vecteur formé du rayon diminué de $2$ et de la coordonnée verticale.

> [!INDICATION]
> Répartir les points suivant que la valeur trouvée est inférieure ou supérieure à $a$. Pour exclure un chemin entre les deux ensembles, appliquer le théorème des valeurs intermédiaires.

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

> [!METHODE]
> Construire les chemins dans l’espace des paramètres évite de les chercher directement sur la surface. L’ensemble $E_-$ contient le cercle central. L’ensemble $E_+$ contient la courbe obtenue pour $u=\pi/2$. Pour montrer qu’aucun chemin ne passe d’un ensemble à l’autre, la fonction continue $f$ mesure la valeur qu’il devrait franchir.

### Q11

> [!INDICATION]
> Utiliser la norme de la dérivée en $v$ obtenue en Q1 pour écrire la longueur du chemin paramétré.

> [!INDICATION]
> Pour la longueur de l’image, vérifier combien de fois ce chemin passe par un même point. Examiner séparément $a=0$ en suivant l’angle polaire.

> [!INDICATION]
> Pour la continuité de l’intégrale sur l’intervalle fixe, regarder la continuité uniforme de l’intégrande sur le rectangle fermé des paramètres.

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

> [!PIEGE]
> L’intégrale de la vitesse compte tous les passages. Pour comparer des longueurs de courbes images, contrôler l’injectivité sur une période avec Q2, en tenant compte de l’égalité des deux extrémités du chemin.

La continuité de $\ell$ se quantifie aussi avec l’inégalité triangulaire inverse. L’intégrande est la norme du vecteur de coordonnées $\sin a$ et $4+2\sin a\cos v$.

À $v$ fixé, la différence des deux vecteurs associés à $a$ et à $b$ a une norme au plus $\sqrt{5}|\sin a-\sin b|$. En intégrant,

$$|\ell(a)-\ell(b)|\leqslant 2\pi\sqrt{5}\,|\sin a-\sin b|$$

## Partie III

**Rappel de cours.** Le jacobien est le déterminant de la matrice des dérivées partielles. Pour un graphe $z=Z(x,y)$, les dérivées partielles de $Z$ donnent les pentes du plan tangent. Pour connaître la position du graphe par rapport à ce plan, il faut étudier le signe de l’écart en hauteur dans un voisinage.

On étudie la projection $g(u,v)=(F_1(u,v),F_2(u,v))$. Dans les calculs du plan, $e_r(v)$ et $e_\theta(v)$ désignent aussi les vecteurs à deux coordonnées correspondants.

### Q12

> [!INDICATION]
> Projeter les vecteurs dérivés de Q1 sur le plan horizontal à $u=0$. Calculer le déterminant dans le repère polaire direct.

#### Solution

Les colonnes de $Dg(0,v_0)$ sont les projections de $F_u(0,v_0)$ et de $F_v(0,v_0)$ données en Q1.

$$Dg(0,v_0)=\begin{pmatrix}\cos v_0\cos 2v_0&-4\sin 2v_0\\ \cos v_0\sin 2v_0&4\cos 2v_0\end{pmatrix}$$

Le repère polaire étant orthonormé direct, le déterminant vaut

$$\boxed{J(0,v_0)=4\cos v_0}$$

Dans la base polaire, les deux colonnes sont portées chacune par un vecteur de base. Leurs coefficients respectifs sont $\cos v_0$ et $4$.

On lit ainsi directement que la projection perd le rang $2$ pour $v_0=\pm\pi/2$. À ces angles, la variation en $u$ est purement verticale.

### Q13

> [!INDICATION]
> Près de $g(0,v_0)$, chercher une expression de $v$ avec l’angle de la projection, puis de $u$ avec son rayon. Veiller au choix de l’angle près de $v_0$.

> [!INDICATION]
> Dans la hauteur $F_3$, remplacer $\sin u$ au moyen du rayon. Au moment de différencier, repérer le facteur qui s’annule en $g(0,v_0)$.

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

> [!METHODE]
> L’arctangente donne ici l’écart d’angle par rapport à la direction de $p_0$. Le dénominateur positif garantit le choix de la bonne branche. Dans la dérivation de la hauteur au point $p_0$, le terme contenant la dérivée de $v(p)$ disparaît puisque le rayon vaut alors $2$.

### Q14

> [!INDICATION]
> Déterminer d’abord le plan tangent à partir de Q6. Puis écrire la hauteur en fonction du rayon et du demi-angle à l’aide de Q13.

> [!INDICATION]
> Regarder le signe de la hauteur en fonction de la position à l’intérieur ou à l’extérieur du cercle central et du signe de l’ordonnée.

#### Solution

Le point étudié est $F(0,0)=(2,0,0)$. Par Q6, son plan tangent est $z=0$. Près de ce point, toute la surface relève de la branche $v$ proche de $0$, d’après le choix local de Q6.

Pour $p=(x,y)$ voisin de $(2,0)$, posons $\rho=\sqrt{x^2+y^2}$. La formule de l’angle moitié donne $\tan v=y/(\rho+x)$, donc le graphe s’écrit

$$\boxed{z=\frac{(\rho-2)y}{\rho+x}}$$

Le dénominateur est strictement positif. La surface est au-dessus du plan lorsque $\rho-2$ et $y$ sont de même signe, au-dessous lorsqu’ils sont de signes opposés.

Dans le plan tangent, l’intersection locale est la réunion d’un arc du cercle $\rho=2$ et d’un segment de la droite $y=0$. En $(2,0,0)$, la tangente au cercle est parallèle à $e_2$ et le segment est parallèle à $e_1$. **Le point est un point selle de la surface.**

On peut aussi exhiber deux approches du point. Pour $t$ petit non nul, les points de paramètres $(t,t)$ et $(t,-t)$ ont des hauteurs opposées. Leurs valeurs sont respectivement $\sin^2t$ et $-\sin^2t$.

> [!METHODE]
> Une fois le plan tangent écrit sous la forme $z=0$, l’équation exacte de la hauteur permet de déterminer à la fois l’intersection avec le plan et le côté occupé dans chacun des secteurs. Ici, le dénominateur positif réduit l’étude aux signes de deux facteurs simples.

## Bilan

- **Projection et fibres.** Commencer par écrire le rayon et l’angle polaire. Le rayon strictement positif permet de comparer les angles. Vérifier ensuite la hauteur pour retrouver tous les antécédents.
- **Normale et longueur.** Suivre un tour du cercle central pour tester la continuité de la normale. Pour une longueur, vérifier d’abord la multiplicité du parcours avant d’interpréter l’intégrale de la vitesse.
- **Connexité par chemins.** Relier les antécédents dans un domaine convexe pour construire les chemins. Pour établir une séparation, chercher une fonction continue qui imposerait le franchissement d’une courbe retirée.
- **Graphe local.** Revoir le choix d’une branche d’angle, la formule de l’angle moitié et la règle du produit. La dernière question combine ces outils pour obtenir une équation exacte et un tableau de signes.
