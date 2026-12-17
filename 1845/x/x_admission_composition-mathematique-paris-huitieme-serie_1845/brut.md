# École polytechnique — Composition de mathématiques (Paris, 8e série) 1845 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |
| Contribution (validation) (tour 1) | GPT-6.2 Astra | high · ultrafast | 04/12/2026 | — |

## Lieu des milieux des cordes égales d'une ellipse

Dans les axes de l'ellipse, posons $Q(x,y)=x^2/a^2+y^2/b^2$, où $a\geq b>0$ et $Q=1$ sur l'ellipse. Fixons la demi-longueur $h>0$ de la corde. Son milieu $M=(x,y)$ et sa direction unitaire $\mathbf v=(u,v)$ donnent les deux points $(x\pm hu,y\pm hv)$. En soustrayant puis en additionnant leurs équations, on obtient les conditions nécessaires et suffisantes
$$\frac{xu}{a^2}+\frac{yv}{b^2}=0,\qquad
Q(x,y)+h^2\left(\frac{u^2}{a^2}+\frac{v^2}{b^2}\right)=1.$$
Hors du centre, la première détermine la direction à un signe près. Un vecteur directeur est $(-y/b^2,x/a^2)$. Après normalisation et substitution dans la seconde condition, il vient
$$\boxed{(1-Q(x,y))\left(\frac{x^2}{a^4}+\frac{y^2}{b^4}\right)
=\frac{h^2}{a^2b^2}\,Q(x,y).}$$
Réciproquement, si un point non nul satisfait cette relation, la direction unitaire obtenue en normalisant $(-y/b^2,x/a^2)$ fournit les deux extrémités cherchées. Au centre, la corde est un diamètre. Sa demi-longueur varie de $b$ à $a$. Il faut donc **ajouter le centre si et seulement si $b\leq h\leq a$**, bien que l'équation polynomiale y soit toujours satisfaite.

On peut construire le lieu direction par direction. Pour $\mathbf v=(u,v)$ donné, la première condition place les milieux sur le diamètre $xu/a^2+yv/b^2=0$. On y intersecte l'ellipse homothétique $Q(x,y)=1-h^2(u^2/a^2+v^2/b^2)$ lorsque le second membre est positif. S'il est nul il reste le seul centre, s'il est négatif il n'y a pas de corde dans cette direction. Ainsi, pour $0<h<b$ toutes les directions donnent deux milieux opposés. De $h=b$ à $h=a$, certaines directions peuvent donner le centre et les directions admissibles se restreignent. Pour $h=a$ avec $a>b$ il ne reste que le grand diamètre. Pour $h>a$ le lieu est vide. Dans le cas circulaire $a=b=R$, le lieu devient le cercle de rayon $\sqrt{R^2-h^2}$ pour $0<h<R$, puis le centre pour $h=R$.

## Continuité de l'exponentielle, du logarithme et de la racine d'une fonction algébrique

Soit $a>1$. Les nombres $a^{1/n}$ tendent vers $1$. En effet, si $a^{1/n}\geq1+\varepsilon$ pour $n$ arbitrairement grand, alors $a\geq(1+\varepsilon)^n\geq1+n\varepsilon$, ce qui est impossible. Pour $|h|\leq1/n$, on a $a^{-1/n}\leq a^h\leq a^{1/n}$. Ainsi $a^h\to1$ quand $h\to0$, puis $a^{x+h}=a^xa^h\to a^x$. Pour $0<a<1$, appliquer le résultat à $1/a$ puis prendre le réciproque. Pour $a=1$, la fonction est constante. **L'exponentielle de base positive est continue sur la droite réelle.**

Pour $x_0>0$, posons $y_0=\log_a x_0$ avec $a>1$. Les bornes $a^{y_0-\varepsilon}<x_0<a^{y_0+\varepsilon}$ encadrent encore $x$ lorsque $x$ est assez proche de $x_0$. Par croissance, $|\log_a x-y_0|<\varepsilon$. Cela prouve la continuité du logarithme sur les réels strictement positifs, notamment pour le logarithme naturel. Les bases entre zéro et un s'obtiennent en changeant le signe du logarithme de base réciproque.

Soit $m$ un entier positif. La fonction $s\mapsto s^m$ est continue et strictement croissante sur $\mathbb R$ si $m$ est impair et sur $[0,\infty[$ dans tous les cas. Son inverse réel choisi sur ces domaines est continu, par le même argument d'encadrement. À zéro du côté positif, $0\leq t<\varepsilon^m$ entraîne $0\leq\sqrt[m]{t}<\varepsilon$.

Enfin, une fonction $f$ formée de polynômes par des opérations algébriques est continue partout où ces opérations et les branches choisies sont définies et continues. Pour une expression rationnelle, cela exclut les zéros du dénominateur. Pour une fonction définie implicitement par une relation algébrique, on suit une branche déterminée sur l'intervalle considéré. En composant avec la racine précédente, **$x\mapsto\sqrt[m]{f(x)}$ est continue sur cette branche dans son domaine réel**, avec la condition $f(x)\geq0$ pour le radical réel usuel d'ordre pair. Une sélection arbitraire entre plusieurs valeurs à chaque abscisse ne permet aucune conclusion de continuité.
