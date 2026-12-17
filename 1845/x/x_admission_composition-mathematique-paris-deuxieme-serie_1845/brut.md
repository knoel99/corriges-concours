# École polytechnique — Composition de mathématiques (Paris, 2e série) 1845 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |
| Contribution (validation) (tour 1) | GPT-6.2 Astra | high · ultrafast | 04/12/2026 | — |
| Révision (tour 1) | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Lieu du point $M$

Prenons $A=(a,0)$ et $B=(0,b)$, avec $a,b>0$, les demi-droites $AX$ et $BY$ orientées vers les abscisses et ordonnées croissantes. Posons $\theta=\angle MAX$. Puisque $\angle MBY=2\theta\leq\pi$, il faut $x\geq a$. Les cas $\theta=0$ et $\theta=\pi/2$ exigeraient $BM$ vertical et donc $x=0$, ce qui les exclut. On a ainsi $x>a$, $y\ne0$, et, pour $t=\tan\theta>0$ et $\varepsilon=\operatorname{sgn}y$,
$$y=\varepsilon t(x-a),\qquad \frac{y-b}{x}=\cot(2\theta)=\frac{1-t^2}{2t}.$$
En résolvant ces deux équations linéaires en $x,y$, on trouve le paramétrage du lieu
$$\boxed{x=\frac{2bt+2\varepsilon at^2}{(2\varepsilon+1)t^2-1},
\qquad y=\varepsilon t(x-a),\quad t>0,\quad x>a.}$$
La valeur annulant le dénominateur pour $\varepsilon=1$ donne des droites parallèles distinctes. Les inégalités définissent sans ambiguïté les arcs à retenir. Plus précisément, avec $t_0=(b+\sqrt{a^2+b^2})/a$, l'arc supérieur correspond à $1/\sqrt3<t<t_0$ et l'arc inférieur à $t>t_0$. En effet
$$x-a=\frac{a+2bt-at^2}{(2\varepsilon+1)t^2-1}.$$
L'extrémité commune en limite $t=t_0$ est $A$, exclu car l'angle y serait indéfini. Le fait que $x>0$ assure que $BM$ pointe vers la droite. Sa direction faisant avec $BY$ un angle dans $(0,\pi)$ est alors uniquement déterminée par sa cotangente. Tout point indiqué par le paramétrage satisfait donc exactement la relation initiale.

On peut aussi tracer le lieu par les cubiques
$$2|y|(x-a)(y-b)=x\big((x-a)^2-y^2\big),\qquad x>a,\quad y\ne0.$$
À chaque choix de signe de $y$ correspond un arc. Si $b=0$ et $a>0$, les mêmes deux arcs subsistent avec $t_0=1$. Si $a=0$ et $b>0$, la formule donne seulement l'arc supérieur, pour $t>1/\sqrt3$. S'y ajoutent les points $x=0$, $y<b$, $y\ne0$. L'angle en $A=O$ vaut alors $\pi/2$ et la demi-droite $BM$ est opposée à $BY$. Enfin, si $A=B=O$, une demi-droite de direction $\varphi$ doit vérifier $\angle MOY=2\angle MOX$. Dans l'intervalle $[-\pi/2,\pi/2]$, cette égalité donne $\varphi=\pi/6$ ou $\varphi=-\pi/2$. L'origine est exclue dans les deux cas.

## Construction des tables et théorie des logarithmes

Pour $a>0$, $a\ne1$, le logarithme de $x>0$ en base $a$ est l'unique réel $y$ tel que $a^y=x$. L'unicité provient de la stricte monotonie de l'exponentielle et l'existence de sa continuité et de ses limites extrêmes. On en tire
$$\log_a(xy)=\log_a x+\log_a y,\quad
\log_a(x/y)=\log_a x-\log_a y,\quad
\log_a(x^r)=r\log_a x.$$
En outre, $\log_a1=0$, $\log_a a=1$ et $\log_a x=\ln x/\ln a$. La fonction est croissante si $a>1$, décroissante si $0<a<1$.

Pour une table décimale, écrire $x=10^ku$ avec $1\leq u<10$. Il suffit de tabuler $\log_{10}u$, la mantisse, car la caractéristique est l'entier $k$. On peut construire la table sans disposer déjà de logarithmes. Entre deux nombres positifs de logarithmes connus, la moyenne géométrique a pour logarithme la moyenne arithmétique. Partant de $1$ et $10$, de logarithmes $0$ et $1$, on intercale leurs racines géométriques successives. Après $N$ subdivisions sur la branche contenant $u$, la largeur de l'encadrement de $\log_{10}u$ vaut $2^{-N}$. Cela justifie le calcul des entrées à précision prescrite.

Un procédé par séries consiste à poser $z=(u-1)/(u+1)$, qui vérifie $|z|<1$, puis à calculer
$$\ln u=2\left(z+\frac{z^3}{3}+\frac{z^5}{5}+\cdots\right).$$
Cette formule résulte de l'intégration de $2/(1-z^2)$. Après $N$ termes, le reste en valeur absolue est au plus $2|z|^{2N+1}/[(2N+1)(1-z^2)]$. Diviser le résultat par $\ln10$, obtenu par le même calcul, fournit le logarithme décimal. Pour des arguments proches, une interpolation entre deux entrées donne une approximation, à condition d'accorder le pas de la table à la précision souhaitée. Pour multiplier deux nombres, on lit leurs logarithmes, on les ajoute puis on retrouve le nombre de logarithme donné. La division et l'extraction de racine se ramènent de même à une soustraction et à une division.
