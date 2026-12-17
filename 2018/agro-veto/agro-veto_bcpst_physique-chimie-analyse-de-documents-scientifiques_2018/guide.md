# Agro-Véto BCPST — Physique-chimie, analyse de documents scientifiques 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Partie 1 — De la lame au palet

### 1.1 a) Vitesse dans le film

Les conditions d’adhérence imposent $V_x(0)=0$ et $V_x(h)=v$. Le profil étant affine, $\vec V(z)=(vz/h)\vec u_x$.

> Tracer les vitesses des deux parois aux altitudes correspondantes et joindre leurs extrémités. La pente du profil représente le taux de cisaillement.

### 1.1 b) Contrainte sur la paroi supérieure

L’eau immédiatement sous la paroi supérieure est plus lente que la paroi. La force exercée par le liquide sur celle-ci, par unité d’aire, vaut $-\eta(\partial V_x/\partial z)\vec u_x=-(\eta v/h)\vec u_x$, en pascals.

### 1.1 c) Force et puissance sur un carré

La contrainte est uniforme. Sur l’aire $a^2$, $\vec F=-(\eta va^2/h)\vec u_x$. Sa puissance sur le plan mobile est $\vec F\cdot\vec v=-\eta v^2a^2/h$. Le signe négatif traduit une perte d’énergie mécanique.

### 1.2 a) Bilan des forces du palet

Le poids $m\vec g$ s’applique au centre de masse. La glace exerce la réaction normale $\vec N$ vers le haut et le frottement $\vec T$ opposé au glissement. L’accélération verticale est nulle, donc $N=mg$. Le schéma représente les forces pour un mouvement vers la droite.

![Figure 1 — Forces appliquées au palet en translation.](figures/forces-palet.svg)

### 1.2 b) Frottement visqueux

La projection horizontale donne $m\,dv/dt=-\alpha v$. Avec $v(0)=v_0$, la solution est $v(t)=v_0\exp(-t/\tau)$, où $\tau=m/\alpha$. La courbe décroît vers zéro avec une tangente initiale de pente $-v_0/\tau$.

### 1.2 c) Frottement à coefficient constant

Tant que le palet glisse vers $+x$, $\vec T=-fmg\vec u_x$. L’intensité est $0{,}02\times0{,}170\times9{,}8=0{,}0333\ \mathrm N$.

### 1.2 d) Vitesse et arrêt

L’équation devient $dv/dt=-fg$. Jusqu’à $t_s=v_0/(fg)\simeq102\ \mathrm s$, $v(t)=v_0-fgt$. Le palet reste ensuite immobile. La figure compare les allures en utilisant le temps caractéristique de chaque modèle.

![Figure 2 — Vitesse en fonction du temps réduit pour chacun des deux modèles.](figures/vitesses-palet.svg)

> Prolonger la droite sous l’axe des temps reviendrait à faire repartir le palet en sens inverse sous l’effet du seul frottement.

### 1.2 e) Distance de freinage

Le poids et la réaction normale ont un travail nul sur le trajet horizontal. Le théorème de l’énergie cinétique donne $0-mv_0^2/2=-fmgD$. On obtient $D=v_0^2/(2fg)\simeq1{,}02\times10^3\ \mathrm m$. Cette grande distance dépend notamment de la valeur constante de $f$ imposée par le modèle.

### 1.3 a) Pression sous la lame

La surface apparente d’une lame est $S=0{,}150\times0{,}003=4{,}50\times10^{-4}\ \mathrm{m^2}$. Un seul patin porte le poids, donc $Mg/S\simeq1{,}31\ \mathrm{MPa}$. La courbe de fusion se trouve alors très près de $273\ \mathrm K$, soit à peine au-dessous de $0\,^\circ\mathrm C$. À cette échelle, le graphe ne permet guère de préciser la décimale.

### 1.3 b) Aire qu’exigerait la fusion à −10 °C

Les sommets des aspérités se touchent alors que des creux séparent les deux surfaces. À $263\ \mathrm K$, la figure 1b indique environ $110$ à $120\ \mathrm{MPa}$. La surface qui transmettrait cette pression serait $Mg/P\simeq5\times10^{-6}\ \mathrm{m^2}$, soit environ $1{,}1\,\%$ de la surface apparente de la lame.

### 1.3 c) Limite du diagramme

Le point triple A, où se rejoignent le liquide et deux phases solides, est le minimum de la frontière du liquide sur le diagramme. Ses coordonnées sont $251{,}165\ \mathrm K$ (environ $-22\,^\circ\mathrm C$) et $209{,}9\ \mathrm{MPa}$.

### 1.3 d) Témoignage à −25 °C

À cette température, le diagramme ne permet pas de produire de l’eau liquide stable par une compression isotherme. Le témoignage d’un patineur qui pouvait glisser à $-25\,^\circ\mathrm C$ exclut donc ce mécanisme comme explication générale.

## Partie 2 — Pression, chaleur et frottement

### 2.1 a) Équilibre à 100 MPa

À pression constante $100\ \mathrm{MPa}$, la figure 1b donne une température de coexistence voisine de $264\ \mathrm K$, inférieure à la température initiale de $270\ \mathrm K$.

### 2.1 b) Énergie de changement d’état

Pour la fusion de la masse $m$ à la température de coexistence, le transfert d’enthalpie est $mL>0$. Avec $m$ en kilogrammes, il vaut environ $3{,}33\times10^5m$ joules. Un bilan couvrant aussi une variation de température comporterait un terme de chaleur sensible.

### 2.1 c) Prédiction et thermocouple

Dans le scénario proposé, la température finale de coexistence est inférieure à la température initiale, et la fusion absorbe de l’énergie. Or, dans le document 7, l’interface se réchauffe en mouvement, se réchauffe davantage lors de l’accélération, puis se refroidit après l’arrêt. Cette évolution contredit l’attribution de l’effet observé à la seule fusion par pression.

> Distinguer une lecture du diagramme à pression fixée et une mesure de température pendant le glissement. Leur comparaison porte ici sur le sens de variation.

### 2.2 a) Travail sur une aspérité, puis sur toute la lame

Pour un déplacement $a$ dans la direction du mouvement, la force de la question 1.1 c) fournit $W_1=-\eta va^3/h$. Les $n$ contacts étant identiques, $W=nW_1=-n\eta va^3/h$.

### 2.2 b) Chaleur dissipée

La vitesse restant constante, l’action motrice doit fournir l’énergie perdue par frottement. Le cisaillement visqueux la dissipe dans le milieu. La chaleur reçue est $Q_1=-W_1=\eta va^3/h$ par aspérité et $Q=nQ_1>0$ pour l’ensemble.

### 2.3 a) Chaleur latente sous un contact

Le volume liquide formé est $a^2h$. Sa masse est $\rho_e a^2h$, avec $\rho_e$ la masse volumique de l’eau liquide. Pour de la glace initialement à sa température de fusion, $Q_1=\rho_e L a^2h$ dans l’hypothèse proposée.

### 2.3 b) Épaisseur lubrifiante

En égalant les deux expressions de $Q_1$, $h^2=\eta va/(\rho_e L)$. La racine positive donne $h=\sqrt{\eta va/(\rho_e L)}$. À taille de contact fixée, le film s’épaissit comme $\sqrt v$.

### 2.3 c) Force totale

En sommant les contraintes de cisaillement, $T=n\eta va^2/h$. La substitution de $h$ donne $T=n a^{3/2}\sqrt{\rho_e\eta Lv}$.

### 2.3 d) Coefficient de frottement

Puisque $na^2=N/H=mg/H$, on a $a=[mg/(nH)]^{1/2}$. Le quotient $T/(mg)$ devient
$$
f=n^{1/4}H^{-3/4}(mg)^{-1/4}\sqrt{\rho_e\eta Lv}.
$$

### 2.4 a) Limite des vitesses élevées

Posons $\Delta T=T_F-T_0\geq0$, $B=\Delta T\sqrt{\lambda\rho c/(8v)}$, $C=\rho_e\eta Lv$ et $K=n^{1/4}H^{-3/4}N^{-1/4}$. Le document 8 s’écrit $f=K(B+\sqrt{B^2+C})$. Pour $B^2\ll C$, on retrouve $f\simeq K\sqrt C$, la loi de 2.3 d). La condition sur la vitesse est
$$
v\gg v_*=\Delta T\sqrt{\frac{\lambda\rho c}{8\rho_e\eta L}}.
$$

> Le petit terme se compare à un autre terme de même dimension sous le radical. Le terme extérieur $B$ devient alors petit devant $\sqrt C$ également.

### 2.4 b) Limite inverse

Pour $v\ll v_*$ à $\Delta T>0$, $C\ll B^2$ et les deux termes s’additionnent. D’où $f\simeq2KB=K\Delta T\sqrt{\lambda\rho c/(2v)}$. Une partie de la chaleur produite diffuse par conduction dans la glace sous la surface. Cette perte était négligée en 2.3.

### 2.4 c) Pentes expérimentales

À géométrie et température fixées, les lois prédisent $f\propto v^{-1/2}$ et $f\propto v^{1/2}$. En coordonnées logarithmiques ces régimes ont les pentes $-1/2$ et $+1/2$. Des portions des séries des figures 4a et 4b suivent ces tendances. Les résultats glace sur glace de la figure 4c montrent une décroissance puis une remontée, avec une transition étalée.

### 2.4 d) Rôle de la température et de la vitesse

La vitesse de transition augmente avec $T_F-T_0$. Le régime décroissant est donc favorisé sur de la glace froide et pour les faibles vitesses. Le régime croissant apparaît plus facilement près de la fusion ou quand la vitesse augmente. Les séries froides de 4a, les séries plus chaudes de 4b et la remontée à grande vitesse en 4c sont qualitativement compatibles. Les matériaux changent aussi entre certaines séries, ce qui limite la comparaison quantitative.

### 2.4 e) Élimination de la charge et du nombre de contacts

Comme $N=Hna^2$, le facteur $K$ se simplifie en $1/(H\sqrt a)$. La loi peut donc se mettre sous la forme
$$
f=\frac{1}{H\sqrt a}\left[
\Delta T\sqrt{\frac{\lambda\rho c}{8v}}
+\sqrt{\frac{\Delta T^2\lambda\rho c}{8v}+\rho_e\eta Lv}
\right].
$$
À vitesse, température et matériaux fixés, la dépendance géométrique est $a^{-1/2}$.

### 2.4 f) Aire réelle déduite de la dureté

À température constante $H$ est fixé, donc $S_r=N/H=Mg/H$ croît proportionnellement à la masse. À $-10\,^\circ\mathrm C$, la figure 3 donne environ $65\ \mathrm{MPa}$. Pour $60\ \mathrm{kg}$, $S_r\simeq9{,}0\times10^{-6}\ \mathrm{m^2}$, soit $9\ \mathrm{mm^2}$ ou environ $2\,\%$ des $450\ \mathrm{mm^2}$ apparents.

### 2.4 g) Deux pressions différentes

En 1.3 b), on cherchait l’aire assez petite pour atteindre la pression de fusion à $-10\,^\circ\mathrm C$. La dureté mesurée est sensiblement plus faible que cette pression. À charge identique, la surface déduite de la dureté est donc plus grande. Le modèle de contact ne prédit pas la fusion sous l’effet de cette seule pression à cette température.

### 2.4 h) Nombre ou taille des contacts

La figure 5 montre un coefficient à peu près constant lorsque la charge varie, pour chacun des deux métaux pris séparément. Si $a$ est fixé, $n$ croît avec $N$ et la loi de 2.4 e) prédit bien $f$ constant. Si $n$ est fixé, $a\propto N^{1/2}$ et $f\propto N^{-1/4}$. Les données favorisent donc le premier scénario dans la gamme explorée.

## Partie 3 — Bilan physique

### 3.1) Comparaison des mécanismes

L’hypothèse de compression s’appuie sur la pente négative de la courbe de fusion de la glace Ih et sur la concentration de la charge aux aspérités. Elle rencontre trois limites concrètes. À $-10\,^\circ\mathrm C$, la pression de contact estimée par la dureté est insuffisante. À $-25\,^\circ\mathrm C$, la phase liquide stable est inaccessible sur le diagramme à température constante. Enfin, la température de l’interface augmente lorsque le patin accélère.

La dissipation visqueuse fournit une source d’énergie compatible avec ce réchauffement. Le partage de cette énergie entre fusion et conduction rend compte des deux tendances de $f(v)$. Le modèle suppose toutefois un film continu sous des contacts idéalisés, un mouvement déjà établi et une conduction négligeable dans la lame. Le thermocouple mesure une température locale à son échelle et ne prouve pas directement la présence, l’épaisseur ou la continuité d’un film sous chaque aspérité.

### 3.2) Autres effets à départager

Le polissage et les rayures modifient l’aire de contact et la part de résistance due à la déformation de la glace. Le mouillage de la lame et les forces capillaires peuvent modifier la répartition de l’eau. Des impuretés dissoutes peuvent aussi abaisser la température de fusion. Pour isoler le premier effet, on peut comparer des lames de même matériau et de rugosités mesurées différentes, à température, vitesse et charge identiques.

> Pour une proposition expérimentale, associer chaque phénomène à une grandeur que l’on peut faire varier et à une observation permettant de le distinguer des autres.

## Références

[Sujet du concours](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/physiqueads2018_pour_publication_def.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pc_ads_2018.pdf)
