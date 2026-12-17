# École préparatoire · Section des sciences · Mathématiques 1829 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## 1. Bornes des racines réelles

**1.1. Racines positives.** Soit $P$ un polynôme réel de degré $n\geq1$. On peut le rendre unitaire en divisant par son coefficient dominant. Cherchons $K\geq 0$ tel que tous les coefficients de $P(K+z)$ soient positifs. Alors $P(K+z)>0$ pour tout $z\geq0$. Toute racine positive est donc strictement inférieure à $K$. Ce procédé finit par aboutir. Le coefficient de $z^j$ est $P^{(j)}(K)/j!$, polynôme en $K$ à coefficient dominant positif pour $j<n$, et le coefficient de $z^n$ vaut 1. On peut donc essayer des entiers $K$ croissants.

Une borne immédiate fournit aussi un point de départ. Soit $M$ la plus grande valeur absolue des coefficients négatifs de $P$ (zéro s'il n'y en a pas). Pour $x>1$,
$$
P(x)\geq x^n-M(1+x+\cdots+x^{n-1}).
$$
Si $M>0$ et $x\geq1+M$, le membre de droite est au moins $x^n-(x^n-1)=1$. Si $M=0$, le polynôme est positif pour tout $x>0$. Cette borne dépend uniquement des coefficients. La translation permet souvent de la resserrer.

**1.2. Racines négatives.** Posons $Q(t)=(-1)^nP(-t)$. Le polynôme $Q$ est unitaire. Si $L$ majore strictement ses racines positives, alors $-L$ minore strictement les racines négatives de $P$.

**Application à l'équation du sujet.** Les pages 292 et 318 de l'édition de Caroline Ehrhardt placent $x^3-12$ au numérateur de la première fraction. On suppose $x\neq0$ et $x^2\neq2$. En multipliant par $x^2(x^2-2)$, on obtient
$$
x^2(x^3-12)=4x(x^2-2)-3(x^2-2)+3x^2,
\qquad P(x)=x^5-4x^3-12x^2+8x-6=0.
$$
Les identités
$$
P(3+z)=z^5+15z^4+86z^3+222z^2+233z+45,
$$
$$
-P(-1-z)=z^5+5z^4+6z^3+10z^2+25z+23
$$
donnent $-1<x<3$ pour toute racine réelle. Comme $P(2)=-38$ et $P(3)=45$, il existe une racine entre 2 et 3, où l'équation rationnelle est définie. Trois est donc le plus petit majorant entier strict des racines positives. On peut préciser le résultat du côté négatif. Pour $0\leq t\leq1$, on a $12t^2-4t^3\geq8t^2$ dans $-P(-t)=t^5-4t^3+12t^2+8t+6$. Pour $t\geq1$, la seconde identité ci-dessus donne la positivité. Ainsi l'équation du sujet n'a aucune racine négative.

**Variante attestée dans la copie classée première à l'écrit.** À la page 321, Évariste Galois travaille sur un premier membre $x^3-12/(x^2-2)$. Le même produit donne alors $H(x)=x^7-2x^5-4x^3-12x^2+8x-6$. Pour vérifier les bornes $-2$ et $3$ qu'il retient, on peut écrire les coefficients dans l'ordre des puissances décroissantes. Ceux de $H(3+z)$ valent $(1,21,187,915,2651,4515,4121,1503)$, ceux de $-H(-2-z)$ valent $(1,14,82,260,476,500,296,102)$. Tous sont strictement positifs. Le changement de degré vient de la position de la barre de fraction.

## 2. Asymptotes et construction de la conique

**Méthode directe.** Écrivons l'équation générale sous la forme $Ay^2+Bxy+Cx^2+Dy+Ex+F=0$. Une asymptote non verticale $y=mx+b$ correspond à une branche $y=mx+b+o(1)$ lorsque $|x|\to\infty$. L'annulation successive des coefficients de $x^2$ puis de $x$ impose
$$
Am^2+Bm+C=0,\qquad (2Am+B)b+Dm+E=0.
$$
Pour une racine simple $m$, on obtient $b=-(Dm+E)/(2Am+B)$. Ces deux conditions suffisent. En substituant $y=mx+b+u$, il reste une équation de la forme $Au^2+[(2Am+B)x+2Ab+D]u+c=0$. Comme le coefficient de $u$ croît en valeur absolue, une solution tend vers zéro (si $A\neq0$, rationaliser la petite racine de l'équation quadratique). Si $A=0$, on résout directement en $u$. Pour une direction verticale, on cherche $x=my+b$ par le même calcul avec les rôles de $x$ et $y$ échangés. Pour une conique non dégénérée, deux directions réelles distinctes caractérisent l'hyperbole. L'ellipse n'en a aucune. Dans le cas d'une direction double, l'équation de degré un en $x$ ne peut s'annuler pour une parabole non dégénérée, qui n'a donc pas d'asymptote droite.

**Application.** Ici les pentes annulent $m^2-4m+3=(m-1)(m-3)$. Les ordonnées à l'origine sont respectivement $3/2$ et $-7/2$. L'hyperbole admet donc les asymptotes
$$
d_1:\ y=x+\tfrac32,\qquad d_2:\ y=3x-\tfrac72.
$$
Elles se coupent en $O=(5/2,4)$, centre de symétrie. En effet, en $X=x-5/2$, $Y=y-4$, l'équation devient $3X^2-4XY+Y^2=-17/4$, invariante par $(X,Y)\mapsto(-X,-Y)$. Dans les coordonnées initiales, $(y-x-3/2)(y-3x+7/2)=-17/4$. Les branches occupent donc les deux secteurs dans lesquels ces facteurs sont de signes opposés.

**Diamètres.** Une corde parallèle à $(u,v)$ a pour extrémités $M\pm t(u,v)$. Soustraire les deux équations donne la droite des milieux
$$
(3u-2v)X+(v-2u)Y=0.
$$
Pour les cordes verticales, la droite des milieux est $Y=2X$, soit $y=2x-1$. Réciproquement les cordes de direction $(1,2)$ ont pour milieux des points de $X=0$, soit $x=5/2$. Ces deux diamètres sont conjugués. La formule décrit toute direction de cordes autre qu'une direction asymptotique.

**Axes et sommets.** Les axes sont les bissectrices de $d_1$ et $d_2$. On les construit en égalant les distances signées aux deux droites, avec les deux signes possibles,
$$
\frac{Y-X}{\sqrt2}=\pm\frac{Y-3X}{\sqrt{10}}.
$$
On obtient $Y=m_\pm X$ avec $m_\pm=(1\pm\sqrt5)/2$. L'axe transverse a pour pente $m_+$ et traverse les deux secteurs occupés. Ses sommets sont $O\pm a(1,m_+)/\sqrt{1+m_+^2}$, où $a=\sqrt{17/[4(\sqrt5-2)]}$. Pour le vérifier, substituer $(X,Y)=s(1,m_+)/\sqrt{1+m_+^2}$ dans l'équation centrée. Le coefficient de $s^2$ vaut $2-\sqrt5$. Sur l'autre bissectrice il vaut $2+\sqrt5$ et aucune intersection réelle n'est possible.

![Figure 1 — Hyperbole, deux asymptotes, axes et sommets dans un repère de même échelle sur les deux axes.](figures/hyperbole.svg)
