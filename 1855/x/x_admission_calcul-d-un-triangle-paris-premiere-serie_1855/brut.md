# École polytechnique — Calcul d’un triangle (Paris, 1re série) 1855 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Longueurs des trois côtés

Notons $\alpha,\beta,\gamma$ les angles au centre qui mesurent les côtés opposés respectivement aux sommets d’angles $A,B,C$. Pour un triangle sphérique formé d’arcs mineurs, ces mesures appartiennent à $(0,\pi)$. La loi des cosinus pour les angles donne
$$\cos A=-\cos B\cos C+\sin B\sin C\cos\alpha.$$
On en déduit $\alpha$ par l’arccosinus, puis $\beta$ et $\gamma$ par permutation circulaire. Les longueurs des arcs sont $a=R\alpha$, $b=R\beta$, $c=R\gamma$, avec les angles au centre en radians.

Les données sont $A=120^\circ\,2'\,6{,}8''$, $B=89^\circ\,8'\,38{,}7''$, $C=90^\circ\,16'\,7{,}2''$ et $R=2\,715{,}28\ \mathrm m$. Par exemple,
$$\alpha=\arccos\!\left(\frac{\cos A+\cos B\cos C}{\sin B\sin C}\right)
\simeq 2{,}09516165.$$
Les deux autres angles au centre valent environ $1{,}55082863$ et $1{,}58485150$. Ainsi, en arrondissant au centimètre,
$$\boxed{a\simeq 5\,688{,}95\ \mathrm m,\quad b\simeq 4\,210{,}93\ \mathrm m,\quad c\simeq 4\,303{,}32\ \mathrm m.}$$
