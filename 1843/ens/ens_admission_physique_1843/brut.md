# École normale — Physique 1843 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## 1° — Chaleur échangée et méthode des mélanges

À pression constante et sans changement d'état, un corps de masse $m$ reçoit, en passant de $T_1$ à $T_2$, la chaleur
$$Q=m\int_{T_1}^{T_2}c_p(T)\,\mathrm dT.$$
Si la chaleur spécifique varie peu, $Q=mc_p(T_2-T_1)$. Le signe distingue le gain de la perte. La quantité dépend de la masse, de la substance, de son état, des températures extrêmes et des conditions de transformation. Un changement d'état ajoute un terme de chaleur latente. Une mesure calorimétrique compare la chaleur inconnue à celle qui est reçue ou cédée par un corps étalon.

Dans la méthode des mélanges, on dispose d'un calorimètre dont la capacité $K$, accessoires inclus, est connue. On peut l'étalonner par mélange d'eaux de masses et de températures connues. Dans le calorimètre contenant une masse $m_e$ d'eau à $T_e$, on introduit rapidement un solide sec de masse $m_s$ initialement uniforme à $T_s>T_e$. Après agitation, l'ensemble atteint $T_f$. En négligeant les pertes pendant le transfert et vers l'extérieur, le bilan donne
$$m_s c_s(T_s-T_f)=(m_ec_e+K)(T_f-T_e),\qquad
\boxed{c_s=\frac{(m_ec_e+K)(T_f-T_e)}{m_s(T_s-T_f)}.}$$
L'eau qui accompagnerait un solide sortant d'un bain chaud apporterait une chaleur supplémentaire et fausserait la mesure.

Pour un liquide inconnu, on peut le placer directement dans le calorimètre à $T_\ell$ et y introduire un solide étalon de masse $m_s$, de chaleur spécifique connue $c_s$, à $T_s>T_\ell$. Après équilibre,
$$m_sc_s(T_s-T_f)=(m_\ell c_\ell+K)(T_f-T_\ell),\qquad
\boxed{c_\ell=\frac{1}{m_\ell}\left(\frac{m_sc_s(T_s-T_f)}{T_f-T_\ell}-K\right).}$$
Cette disposition ne mélange pas deux liquides et écarte ainsi la chaleur de dilution. Les corps ne doivent pas réagir entre eux. Pour un mélange direct avec un liquide étalon, la même conservation s'applique si la chaleur de mélange est négligeable. Dans les deux montages, si les chaleurs spécifiques dépendent de la température, la mesure donne une valeur moyenne sur l'intervalle parcouru.

## 2° — Foyer d'une sphère réfringente

La sphère de rayon $R$ et d'indice $n$ est dans l'air, d'indice pris égal à $1$. L'axe est orienté dans le sens de propagation. Un rayon incident parallèle à l'axe arrive à la hauteur $h>0$. À la première face, la normale dirigée vers le centre fait avec l'axe un angle algébrique $-h/R$ au premier ordre. La réfraction ramenée aux petits angles donne au rayon dans le verre la pente
$$u=-\frac{h}{R}+\frac{h}{nR}=-\frac{(n-1)h}{nR}.$$
Il parcourt axialement $2R$ au premier ordre. Sa hauteur à la deuxième face est $h'=h+2Ru=h(2-n)/n$. La normale sortante y a pour pente $h'/R$. Le second passage, du verre vers l'air, donne
$$u'=\frac{h'}{R}+n\left(u-\frac{h'}R\right)
=-\frac{2(n-1)h}{nR}.$$
Le rayon émergent rencontre l'axe à la distance algébrique $d=-h'/u'$ comptée du sommet de sortie. Ainsi
$$\boxed{d=\frac{R(2-n)}{2(n-1)}.}$$
Pour le verre de l'énoncé, $n=3/2$, d'où **$d=R/2$ au-delà de la sphère**, soit $3R/2$ depuis son centre. Pour $1<n<2$ le foyer est extérieur. À $n=2$ il coïncide avec le sommet de sortie. Pour $n>2$ le foyer des prolongements émergents est en amont de cette face. À $n=1$, les rayons restent parallèles. Cette construction s'applique aux rayons proches de l'axe, comme le demande le sujet.
