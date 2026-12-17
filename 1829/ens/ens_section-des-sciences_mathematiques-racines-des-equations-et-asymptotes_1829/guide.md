# École préparatoire · Section des sciences · Mathématiques 1829 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Les candidats disposent de six heures. Les deux questions exigent une méthode générale puis une application. Un détail de lecture change le résultat du premier calcul. Le texte du sujet publié par Caroline Ehrhardt (p. 292 et 318) et la transcription de la copie de Galois (p. 321) placent différemment la barre d'une fraction. Pour comparer vos résultats à ceux de cette copie, gardez les deux expressions sur votre brouillon.

## 1. Bornes des racines

> [!INDICATION]
> Comment garantir qu'un polynôme garde un signe au-delà de $K$ ? Écrivez $x=K+z$ avec $z\geq0$. Pour traiter les racines négatives, réfléchissez la droite réelle autour de zéro.

### Solution

**1.1.** Rendons le polynôme $P$ unitaire. Les coefficients de $P(K+z)$ sont $P^{(j)}(K)/j!$. Pour $K$ suffisamment grand, ils sont tous strictement positifs, car chacun est constant positif ou tend vers $+\infty$. Dès que cette condition est remplie, aucune somme des termes de $P(K+z)$ pour $z\geq0$ ne peut être nulle. Cela donne une borne stricte. Une autre borne, $1+M$, utilise la plus grande valeur absolue $M$ des coefficients négatifs. Pour $M>0$ et $x\geq1+M$, les termes négatifs ont ensemble une valeur absolue au plus $M(x^n-1)/(x-1)\leq x^n-1$. Le terme dominant suffit donc à les compenser. Sans coefficient négatif, toute valeur strictement positive donne directement $P(x)>0$.

**1.2.** Appliquez la même démarche à $Q(t)=(-1)^nP(-t)$. Une racine $t>0$ de $Q$ correspond à $x=-t<0$ de $P$. Une majoration $t<L$ devient $x>-L$.

**Application.** La première fraction du sujet est $(x^3-12)/(x^2-2)$. Écartez $0$ et $\pm\sqrt2$. En multipliant par $x^2(x^2-2)$, relevez dans le second membre $-3(x^2-2)+3x^2=6$. Il reste
$$
P(x)=x^5-4x^3-12x^2+8x-6.
$$
Le terme constant de $P(2+z)$ vaut $-38$, celui de $P(3+z)$ vaut $45$. Il existe donc une racine dans $(2,3)$. Les autres coefficients de $P(3+z)$, écrits de $z$ à $z^5$, valent $233,222,86,15,1$. Le signe des six coefficients établit la majoration de toutes les racines par 3. Pour la borne inférieure, les coefficients de $Q(1+z)$ dans l'ordre croissant sont $23,25,10,6,5,1$. On obtient $x>-1$. Même dans $[-1,0]$, il n'y a pas de racine. En effet, dans $Q(t)$ le terme $12t^2$ domine $4t^3$ pour $0\leq t\leq1$, et les autres termes sont positifs ou nuls, avec un terme constant égal à 6.

> [!PIEGE]
> La copie de Galois place $x^3$ devant la fraction. On arrive alors à $H(x)=x^7-2x^5-4x^3-12x^2+8x-6$. Une vérification rapide des bornes données dans cette copie consiste à développer $H(3+z)$ et $-H(-2-z)$. Leurs coefficients, des plus hautes puissances aux constantes, sont $(1,21,187,915,2651,4515,4121,1503)$ et $(1,14,82,260,476,500,296,102)$. Les deux lectures sont repérables dès la multiplication du premier membre par le dénominateur commun, qui introduit respectivement $x^5$ ou $x^7$.

## 2. Déterminer les asymptotes et tracer les branches

> [!INDICATION]
> Comparez les termes de même degré après substitution de $y=mx+b$ dans la conique. Quelle équation détermine $m$ ? Une fois $m$ fixé, à quel ordre intervient $b$ ?

### Solution

Dans $Ay^2+Bxy+Cx^2+Dy+Ex+F=0$, le terme en $x^2$ donne $Am^2+Bm+C=0$, puis le terme en $x$ donne $(2Am+B)b+Dm+E=0$. Si $m$ est simple, le second coefficient permet de diviser et fixe $b$. Après substitution de $y=mx+b+u$, on retrouve $Au^2+[(2Am+B)x+2Ab+D]u+c=0$, avec $c$ constant. Une solution $u$ tend vers zéro. Pour $A\neq0$, c'est la petite racine obtenue en rationalisant la formule du second degré. Si $A=0$, la formule linéaire en $u$ donne immédiatement la limite. Le test s'applique à une direction verticale en échangeant $x$ et $y$. Une ellipse réelle n'a pas de direction asymptotique réelle. Pour une parabole non dégénérée, la direction double fait disparaître le coefficient de $b$ alors que le terme linéaire subsiste.

Dans le sujet, $(m-1)(m-3)=0$ et $b=-(2m+1)/(2m-4)$. On place sur le dessin les droites $y=x+3/2$ et $y=3x-7/2$. Leur point commun $O=(5/2,4)$ est le centre. La vérification s'effectue à l'aide de $X=x-5/2$, $Y=y-4$. Il reste $(Y-X)(Y-3X)=-17/4$. À mesure qu'un facteur devient grand, l'autre tend vers zéro, ce qui vérifie également les deux asymptotes dans cet exemple.

> [!INDICATION]
> Pour trouver le milieu d'une corde, écrivez ses extrémités sous la forme $(X,Y)\pm t(u,v)$. Que reste-t-il en soustrayant leurs équations ?

### Solution et construction

La soustraction élimine les termes pairs en $t$. Après division par $4t$, le milieu vérifie $(3u-2v)X+(v-2u)Y=0$. Ainsi les milieux des cordes verticales sont sur $Y=2X$, et ceux des cordes de pente 2 sur $X=0$. Cela fournit les diamètres conjugués $y=2x-1$ et $x=5/2$.

Pour les axes de symétrie, utilisez les bissectrices des asymptotes. Une distance à une droite se calcule en divisant la valeur absolue de son équation par la norme de son vecteur normal. On obtient $(Y-X)/\sqrt2=\pm(Y-3X)/\sqrt{10}$, donc deux pentes $m_\pm=(1\pm\sqrt5)/2$. Leur produit vaut $-1$. Dans le secteur où le produit des facteurs est négatif, la bissectrice a la pente $m_+$. Mesurez sur cette droite, de part et d'autre du centre, la distance $a=\sqrt{17/[4(\sqrt5-2)]}$. Ces deux points sont les sommets. En remplaçant $(X,Y)$ par $s(1,m_+)/\sqrt{1+m_+^2}$ dans l'équation centrée, on lit $(2-\sqrt5)s^2=-17/4$ et l'on retrouve $s=\pm a$. Par chaque sommet, tracez une branche tangente à la perpendiculaire à l'axe transverse et se rapprochant des deux asymptotes.

![Figure 1 — Construction à l'échelle de l'hyperbole avec son centre, ses deux axes, ses asymptotes et ses sommets.](figures/hyperbole.svg)

## Bilan

Le changement $x=K+z$ donne une preuve valable sur toute une demi-droite. Pour la conique, la direction se lit au degré deux et le décalage se lit au degré un. Le test final consiste à multiplier les deux équations des asymptotes. Tous les coefficients de degré positif doivent reproduire ceux de l'équation initiale.
