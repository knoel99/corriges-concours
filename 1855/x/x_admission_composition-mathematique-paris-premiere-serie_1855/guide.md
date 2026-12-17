# École polytechnique — Composition de mathématiques (Paris, 1re série) 1855 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

La surface est donnée par une équation de degré trois. L’identité obtenue sur une droite détermine d’abord toutes les droites possibles. Dans un plan qui contient l’une d’elles, la même équation se factorise ensuite en une équation de droite et une équation de degré deux.

## Droites contenues dans la surface

> [!INDICATION]
> Choisir comme paramètre une des coordonnées qui varie sur la droite.

> [!INDICATION]
> Identifier séparément les coefficients des trois puissances non constantes du paramètre.

### Solution

Supposons d’abord $a\ne0$. Les coordonnées jouant des rôles symétriques, on peut prendre une coordonnée variable pour paramètre, par exemple $x=t$, $y=mt+n$, $z=pt+q$. L’identité $x^3+y^3+z^3=a^3$ pour tout $t$ impose
$$1+m^3+p^3=0,\quad m^2n+p^2q=0,\quad mn^2+pq^2=0,\quad n^3+q^3=a^3.$$
Si $m$ et $p$ sont non nuls, la deuxième égalité donne $q=-m^2 n/p^2$. Ici $n\ne0$, sinon $n=q=0$ et $a=0$. La troisième égalité devient $mn^2(1+m^3/p^3)=0$, d’où $m^3+p^3=0$, ce qui contredit la première. Une des deux pentes est donc nulle. Si $m=0$, on a $p=-1$, $q=0$, $n=a$. L’autre cas s’en déduit en échangeant $y$ et $z$. Avec les permutations de la coordonnée variable, on obtient exactement les **trois droites réelles**
$$\boxed{z=a,\ y=-x\ ;\qquad y=a,\ z=-x\ ;\qquad x=a,\ z=-y.}$$
La substitution vérifie les trois. Sur les nombres complexes, le même calcul autorise, dans chacun des trois groupes, une coordonnée constante $\xi a$ et une relation du type $y=-\eta x$, où $\xi^3=\eta^3=1$. Cela donne $3\times3\times3=27$ droites distinctes.

Si $a=0$, on obtient un cône. Lorsque $mp\ne0$, les mêmes identités forcent cette fois $n=q=0$. Si $m$ ou $p$ vaut zéro, les identités donnent encore $n=q=0$. Les droites sont donc exactement les génératrices **passant par l’origine**, de directions non nulles $(u,v,w)$ telles que $u^3+v^3+w^3=0$.

> [!METHODE]
> Paramétrer la droite par x est permis dès que x varie dessus. L’échange des axes récupère aussi les droites dont x est constant.

> [!PIEGE]
> La surface de niveau zéro est singulière à l’origine et contient une infinité de génératrices. La division par un coefficient lié à a doit être réservée au cas non nul.

## Intersection avec les plans passant par une de ces droites

> [!INDICATION]
> Pour la droite de cote constante, choisir une coordonnée qui s’annule sur elle et une coordonnée qui la parcourt.

> [!INDICATION]
> Écrire le faisceau des plans à l’aide de cette première coordonnée et de la différence de cote. Traiter aussi le plan oublié par une écriture à pente finie.

### Solution

Prenons, pour $a\ne0$, la droite $L$ d’équations $s=x+y=0$, $z=a$, et posons $d=x-y$. Tout plan passant par $L$ s’écrit $z=a+ks$, sauf le plan $s=0$. Comme $4(x^3+y^3)=s^3+3sd^2$, dans le plan de paramètre $k$ l’équation de la section est
$$s\big[(1+4k^3)s^2+3d^2+12ak^2s+12a^2k\big]=0.$$
**La section est $L$ réunie à la conique définie par le facteur entre crochets.** Pour la préciser, posons $D=1+4k^3$ et $k_0=-1/\sqrt[3]{4}$. Si $D\ne0$, l’équation de la conique s’écrit
$$D\left(s+\frac{6ak^2}{D}\right)^2+3d^2=-\frac{12a^2k(1+k^3)}{D}.$$
Pour $k<k_0$, elle est une hyperbole, sauf pour $k=-1$ où elle dégénère en deux droites $d=\pm(s-2a)$, les deux autres droites de la surface. Pour $k=k_0$, le terme en $s^2$ disparaît et le coefficient de $s$ est non nul, donnant une parabole. Pour $k_0<k<0$, on obtient une ellipse. Pour $k=0$, le lieu réel du facteur quadratique se réduit au point $s=d=0$ déjà sur $L$. Pour $k>0$, ce facteur n’a aucun zéro réel.

Dans le plan exceptionnel $s=0$, l’équation est $z^3=a^3$, donc la section réelle est seulement $L$. Les plans passant par chacune des deux autres droites se traitent par permutation des coordonnées.

Si $a=0$, un plan contenant une génératrice passe par l’origine. Choisissons une direction $U=(u_i)$ sur cette génératrice et une direction indépendante $V=(v_i)$ du plan. Au point $tU+hV$ la section a pour équation
$$h\left(3t^2\sum_i u_i^2v_i+3th\sum_i u_iv_i^2+h^2\sum_i v_i^3\right)=0.$$
Le premier facteur est la génératrice donnée. Les zéros réels du second facteur homogène décrivent les autres directions de génératrices de cette section, avec leurs multiplicités. Ils se trouvent par une seule équation du second degré en $t/h$ pour $h\ne0$.

> [!METHODE]
> Après division par le facteur d’une droite connue, compléter le carré permet de distinguer les sections réelles vides, réduites ou non dégénérées. Vérifier séparément la valeur annulant le coefficient du carré.

## Bilan

Les coefficients d’une identité polynomiale caractérisent les droites de la surface entière. Les sections planes montrent ensuite comment une même droite peut accompagner une ellipse, une hyperbole, une parabole ou d’autres droites.
