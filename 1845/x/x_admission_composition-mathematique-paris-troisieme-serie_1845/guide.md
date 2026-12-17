# École polytechnique — Composition de mathématiques (Paris, 3e série) 1845 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |
| Contribution (validation) (tour 1) | GPT-6.2 Astra | high · ultrafast | 04/12/2026 | — |
| Révision (tour 1) | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

La troisième série parisienne étudie un point qui partage une sécante dans un rapport donné, puis la portée de la règle des signes de Descartes. Les axes portés par les côtés de l'angle dispensent de calculer son ouverture. Pour les racines, une translation de l'inconnue permet de transformer un renseignement de signe en renseignement de position.

## Lieu du point de division d'une sécante

> [!INDICATION]
> Prendre les côtés de l'angle pour axes obliques. Écrire les deux coordonnées de $M$ à partir des intercepts de la sécante.

> [!INDICATION]
> Comment exprimer que cette sécante passe par le point fixe ? Conserver les conditions qui évitent des intercepts nuls ou infinis.

#### Solution

Dans le repère oblique $(OX,OY)$, écrivons $A=(a,b)$, $B=(p,0)$ et $C=(0,q)$. Pour $p,q\ne0$, la sécante a pour équation $X/p+Y/q=1$. Posons $\lambda=n/(m+n)$ et $\mu=m/(m+n)$ pour un partage intérieur, $m,n>0$. Puisque $BM/MC=m/n$, on a $M=\lambda B+\mu C$, soit $x=\lambda p$, $y=\mu q$. La condition $A\in BC$ devient
$$\frac{\lambda a}{x}+\frac{\mu b}{y}=1,\qquad
\boxed{(x-\lambda a)(y-\mu b)=\lambda\mu ab.}$$
Si $ab\ne0$, c'est une hyperbole de centre $(\lambda a,\mu b)$ dont les asymptotes $x=\lambda a$ et $y=\mu b$ sont parallèles aux côtés de l'angle. La réciproque se vérifie pour tout point de cette hyperbole d'abscisse et d'ordonnée non nulles. Il suffit de poser $p=x/\lambda$ et $q=y/\mu$. Si les côtés sont les demi-droites et non leurs supports entiers, on retient exclusivement les points $x>0$, $y>0$. Le point $O$, introduit par l'écriture polynomiale, correspondrait à des intercepts confondus et ne fournit pas de sécante admissible.

Si $a=0$ et $b\ne0$, toute sécante non confondue avec un axe coupe $OY$ en $A$. Le lieu se réduit à $y=\mu b$ avec $x\ne0$, sous les mêmes restrictions de demi-droites. Si $b=0$ et $a\ne0$, il se réduit à $x=\lambda a$, $y\ne0$. Si $A=O$, aucune sécante non confondue avec un côté ne donne deux intercepts distincts. Si l'on autorise $M$ sur toute la sécante avec le rapport de longueurs ordinaires $BM/MC=m/n$, il existe aussi un partage extérieur lorsque $m\ne n$. Il donne une seconde équation de même forme, avec $\lambda=n/(n-m)$ et $\mu=-m/(n-m)$. Pour des côtés pris comme demi-droites, conserver alors $x/\lambda>0$ et $y/\mu>0$, qui sont les conditions sur les intercepts. Pour $m=n$, seul le milieu donne un partage fini.

> [!PIEGE]
> En axes obliques, les deux asymptotes ne sont généralement pas perpendiculaires. La forme produit égal à une constante ne suffit donc pas à qualifier l'hyperbole d'équilatère.

## Règle des signes de Descartes et détermination numérique des racines

> [!INDICATION]
> Que borne le nombre de variations dans les coefficients ? Que gagne-t-on en appliquant la règle à $P(X+a)$ au lieu de $P(X)$ ?

#### Solution

Dans la suite des coefficients non nuls de $P$ rangés par puissances décroissantes, notons $V(P)$ le nombre de changements de signe. La règle de Descartes affirme que le nombre de racines positives, comptées avec multiplicité, est au plus $V(P)$ et diffère de lui d'un entier pair. Les racines négatives se comptent de la même façon avec $P(-X)$. Les zéros à l'origine sont d'abord retirés en factorisant la puissance de $X$ correspondante. Ainsi une seule variation garantit exactement une racine positive, tandis que deux variations permettent zéro ou deux racines.

La règle devient un procédé de localisation lorsque les bornes se révèlent exactes. En particulier, si toutes les racines d'un polynôme de degré $d$ sont réelles, après retrait des racines nulles, les bornes positive et négative sont simultanément exactes. En effet, pour deux coefficients consécutifs non nuls séparés par un écart de degrés $k$, leurs contributions cumulées aux variations de $P(X)$ et $P(-X)$ valent $1$ si $k$ est impair et $0$ ou $2$ si $k$ est pair. Dans tous les cas elles sont au plus $k$. En sommant, on obtient $V(P)+V(P(-X))\leq d$. La règle fournit l'inégalité opposée lorsque les $d$ racines sont réelles et non nulles.

Dès lors, pour une valeur $a$ qui n'est pas racine, le nombre des racines supérieures à $a$ est exactement $V(P(X+a))$. En comparant cette valeur à deux bornes successives, puis en divisant l'intervalle en deux, on localise toutes les racines réelles avec la précision désirée. Une racine rencontrée exactement se retire par division. Exemple, $P=X^2-5X+5$ possède deux racines réelles d'après son discriminant $5$. Les polynômes $P(X+1)=X^2-3X+1$, $P(X+2)=X^2-X-1$, $P(X+3)=X^2+X-1$ et $P(X+4)=X^2+3X+1$ donnent successivement $2,1,1,0$ variations. Il y a donc une racine entre $1$ et $2$ et une entre $3$ et $4$. La subdivision peut se poursuivre. **La règle contribue à une détermination numérique dans ces cas, tandis qu'un simple comptage initial des signes ne livre pas les valeurs des racines.**

> [!METHODE]
> Avant d'interpréter la différence de deux variations comme un nombre exact de racines dans un intervalle, justifier pourquoi les bornes de Descartes y sont atteintes.

## Bilan

Le rapport des segments fixe des coordonnées proportionnelles aux deux intercepts. La vérification réciproque exclut les points ajoutés en chassant les dénominateurs. Pour les racines, la translation conserve leur réalité et déplace l'origine du comptage, ce qui donne des bornes numériques successives.
