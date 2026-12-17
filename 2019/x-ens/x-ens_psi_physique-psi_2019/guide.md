# X-ENS PSI — Physique PSI 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

La composition de physique (XCR) dure quatre heures. Les calculatrices sont interdites.

Le sujet « Ressorts : Conception, caractérisation, milieu de propagation » comporte 40 questions. La première partie étudie la résistance d’un fil métallique, la raideur d’un ressort hélicoïdal, le revenu thermique et la protection du fer par le zinc. La seconde établit l’équation des ondes longitudinales, modélise les pertes et applique ces résultats à un ressort chargé puis à un ressort vertical comprimé.

La partie I se prête à un traitement par blocs indépendants. Q1 à Q4 utilisent le développement limité et la loi de Hooke. Q6 à Q8 associent un bilan mécanique à la loi de torsion. Q9 à Q12 opposent deux régimes de transfert thermique. Q13 à Q16 mobilisent les réactions d’oxydoréduction, la loi de Faraday et la lecture d’une courbe intensité–potentiel.

Pour la partie II, traitez d’abord Q17 à Q19, puis gardez la convention d’effort de Q18 pour écrire les conditions aux limites. Q20 à Q24 donnent des résultats courts sur les bilans d’énergie et le régime sinusoïdal. Gardez du temps pour Q30 à Q33, qui relient les modes propres au modèle usuel, et pour Q34 à Q40, qui enchaînent équilibre sous le poids, décomposition modale et perte de contact. Les questions Q8, Q13, Q17, Q20 et Q29 restent abordables même si un calcul précédent a pris du temps.

## Partie I — Caractérisations et traitements

Les sous-parties sont indépendantes. En I.1, les deux raideurs notées $k$ ont la même unité et décrivent des systèmes différents. Repérez à chaque fois si la déformation étudiée est celle d’une liaison ou celle de tout le ressort hélicoïdal.

### I.1°) Caractérisation d’un ressort hélicoïdal

### I.1°) a) Résistance théorique à la rupture du fil métallique

### Q1

> [!INDICATION]
> À quelle propriété de l'énergie correspond une distance d'équilibre stable ? Développer l'énergie autour de cette distance jusqu'au premier terme non constant.

#### Solution

La distance $a_0$ correspond à un minimum de l'énergie d'interaction $U$. Au voisinage d'un minimum non dégénéré, le terme linéaire s'annule et le développement donne

$$U(a)-U(a_0)\simeq \frac{1}{2}U''(a_0)(a-a_0)^2$$

La force radiale $-U'(a)$ vaut donc approximativement $-k(a-a_0)$, comme pour un ressort de raideur

$$\boxed{k=U''(a_0)}$$

**L'approximation est valable pour de faibles déplacements** $|a-a_0|\ll a_0$, tant que les termes d'ordre supérieur du développement sont négligeables.

> [!METHODE]
> La courbure de l'énergie au minimum mesure l'intensité du rappel. Elle a pour unité le joule par mètre carré, équivalent au newton par mètre.

### Q2

> [!INDICATION]
> Estimer le nombre de liaisons reliant les deux plans. Pour des ressorts en parallèle, comparer leur énergie totale à celle des deux surfaces de rupture.

#### Solution

La section $S$ compte, dans le modèle, $n=S/a_0^2$ liaisons entre les deux plans. Chaque liaison subit le même allongement $a-a_0$ et les forces s'ajoutent.

$$F=nk(a-a_0)$$

L'énergie élastique emmagasinée entre les deux plans est

$$E_{\mathrm{el}}=\frac{1}{2}nk(a-a_0)^2$$

La rupture crée deux surfaces métal–air d'aire $S$. À la limite de rupture, l'énergie élastique atteint $2\gamma S$, soit

$$\frac{F_{\max}^2}{2nk}=2\gamma S$$

D'où

$$\boxed{F_{\max}=\frac{2S}{a_0}\sqrt{\gamma k}}$$

> [!PIEGE]
> Le paramètre $\gamma$ est l'énergie par unité d'aire d'une seule interface. Une coupure du fil expose deux faces.

### Q3

> [!INDICATION]
> Isoler une tranche de longueur initiale $a_0$. Relier sa déformation relative à l'allongement des liaisons, puis identifier le rapport entre contrainte et déformation.

#### Solution

Pour des plans uniformément espacés, la déformation axiale du fil vaut

$$\varepsilon=\frac{a-a_0}{a_0}$$

En divisant la résultante des forces des liaisons par la section, on obtient

$$\sigma=\frac{k(a-a_0)}{a_0^2}$$

Par identification avec $\sigma=E\varepsilon$, il vient

$$\boxed{k=Ea_0}$$

La force limite de la Q2 devient

$$\boxed{F_{\max}=2S\sqrt{\frac{E\gamma}{a_0}}}$$

### Q4

> [!INDICATION]
> Compter les atomes appartenant à une maille en tenant compte des sommets partagés. Écrire ensuite la masse d'une maille de deux façons.

#### Solution

Chaque sommet contribue pour un huitième d'atome et l'atome central appartient à la maille entière. La maille contient ainsi deux atomes de fer. En identifiant les expressions de sa masse,

$$\rho_{\mathrm{Fe}}a_0^3=\frac{2M_{\mathrm{Fe}}}{N_\mathrm A}$$

on en déduit

$$a_0=\left(\frac{2M_{\mathrm{Fe}}}{\rho_{\mathrm{Fe}}N_\mathrm A}\right)^{1/3}$$

$$\boxed{a_0\simeq 2{,}9\times10^{-10}\ \mathrm{m}}$$

Avec $S=5\times10^{-6}\ \mathrm{m^2}$, la formule de la Q3 donne

$$\boxed{F_{\max}\simeq 3{,}8\times10^5\ \mathrm{N}}$$

> [!METHODE]
> Convertir la masse molaire en kilogrammes par mole et la masse volumique en kilogrammes par mètre cube avant de prendre la racine cubique. L'ordre du dixième de nanomètre est cohérent avec une distance interatomique.

### Q5

> [!INDICATION]
> Tester d'abord l'hypothèse de petits déplacements avec la charge calculée. Puis examiner les hypothèses de répartition des efforts et de rupture dans un matériau réel.

#### Solution

Le modèle prévoit à la rupture une déformation

$$\varepsilon_{\mathrm{rupt}}=\frac{F_{\max}}{ES}$$

soit environ $0{,}36$. À cette déformation, le développement harmonique de la Q1 ne permet plus de décrire correctement la force interatomique. Le modèle suppose également une contrainte uniforme et la rupture simultanée des liaisons sur une section entière. **Une fissure ou un défaut concentre la contrainte localement**, ce qui peut amorcer la rupture et la faire progresser à un effort bien plus faible. En outre, la plasticité, notamment par glissement des dislocations, peut conduire à un amincissement local du fil et invalider la loi élastique linéaire sous forte charge.

> [!METHODE]
> Une application numérique peut contrôler les hypothèses dont elle découle. Ici, le rapport $F_{\max}/(ES)$ est justement l'allongement relatif dont on avait supposé la petitesse.

### I.1°) b) Raideur

### Q6

> [!INDICATION]
> Isoler la partie supérieure. Faire d'abord le bilan des forces, puis prendre les moments au centre de la section du fil.

#### Solution

En négligeant le poids et en isolant la partie supérieure, l'équilibre des forces donne la résultante des actions de la partie inférieure sur la section $S$.

$$\boxed{\vec R=-\vec F}$$

Au centre $C$ de la section, cette résultante a un moment nul. Soit $A$ le point d'application de $\vec F$. L'équilibre des moments en $C$ impose

$$\vec M_t=-\overrightarrow{CA}\wedge\vec F$$

La force est axiale et sa ligne d'action est à la distance $D/2$ de $C$. Le moment est tangent au cercle moyen du ressort, donc dirigé le long du fil dans l'approximation d'un faible pas. En norme,

$$\boxed{M_t=F\frac{D}{2}}$$

> [!PIEGE]
> Les deux résultantes se compensent, mais leurs lignes d'action sont décalées. Le couple intérieur est nécessaire pour assurer l'équilibre des moments.

### Q7

> [!INDICATION]
> Utiliser l'angle de torsion fourni par la loi du matériau. Dans la géométrie de la figure 4, repérer la longueur qui convertit cet angle en déplacement axial avant d'intégrer le long du fil.

#### Solution

On note $R=D/2$ le rayon moyen et $F_\parallel$ la force algébrique, positive en traction. Sur la figure 4, la dénivellation $\mathrm ds$ s'obtient en inclinant de $\mathrm d\alpha$ un segment radial de longueur $R$. Au premier ordre, avec $\mathrm d\alpha$ orienté positivement pour un allongement,

$$\mathrm ds=R\,\mathrm d\alpha$$

Le moment de torsion algébrique correspondant vaut $F_\parallel R$. La loi de torsion donne alors

$$\mathrm d\alpha=\frac{F_\parallel R}{GI_0}\,\mathrm d\ell$$

Dans l'approximation de faible pas, la longueur du fil est $\pi ND$. En intégrant la contribution des tronçons,

$$s=\frac{F_\parallel R^2}{GI_0}\int_{\mathrm{fil}}\mathrm d\ell$$

$$s=\frac{F_\parallel\pi ND^3}{4GI_0}$$

En remplaçant $I_0$ par $\pi d^4/32$, il vient

$$\boxed{s=\frac{8ND^3}{Gd^4}F_\parallel}$$

La raideur de l'ensemble est donc

$$\boxed{k=\frac{Gd^4}{8ND^3}}$$

> [!METHODE]
> Le rayon moyen intervient une première fois pour convertir la force axiale en couple, une deuxième pour convertir l'angle en déplacement et une troisième dans la longueur du fil à intégrer. La raideur décroît donc fortement quand le diamètre moyen augmente.

### Q8

> [!INDICATION]
> Calculer le diamètre d'un disque de section $S$, puis utiliser la valeur de $G$ du fer et exprimer les longueurs en unités SI.

#### Solution

Le diamètre $d$ du fil circulaire s'obtient par

$$d=\sqrt{\frac{4S}{\pi}}$$

$$d\simeq2{,}5\ \mathrm{mm}$$

En exprimant la raideur directement en fonction de l'aire $S$,

$$k=\frac{2G_{\mathrm{Fe}}S^2}{\pi^2ND^3}$$

L'application numérique avec $D=2\times10^{-2}\ \mathrm m$ et $N=100$ donne

$$\boxed{k\simeq5{,}1\times10^2\ \mathrm{N\,m^{-1}}}$$

> [!PIEGE]
> Le diamètre moyen $D$ est à distinguer du diamètre $d$ du fil. La puissance quatrième rend ce dernier particulièrement déterminant pour la raideur.

### I.2°) Traitements complémentaires

### I.2°) a) Traitement thermique de revenu

Le premier principe relie la variation de l’énergie interne à la puissance qui traverse la surface. Pour décider si une température unique suffit, comparez le temps de redistribution de la chaleur dans le fil au temps d’échange avec l’air.

### Q9

> [!INDICATION]
> Écrire le premier principe pour le ressort entier. Dans quel cas une seule température suffit-elle pour décrire le solide ?
>
> Une fois le bilan établi, choisir comme inconnue l'écart de température entre l'air et le métal.

#### Solution

On suppose le ressort isotherme à chaque instant. L'air est maintenu à la température $T_r$. Le coefficient d'échange $\alpha$ et la capacité thermique massique $c_p$ du métal sont constants. On néglige le rayonnement et les échanges avec le tapis. Le premier principe appliqué au ressort, de masse $m_\mathrm{r}$ et de surface exposée $S_\mathrm{ext}$, donne

$$m_\mathrm{r}c_p\frac{\mathrm dT}{\mathrm dt}=\alpha S_\mathrm{ext}(T_r-T)$$

L'écart $T_r-T$ décroît exponentiellement avec la constante de temps

$$\tau=\frac{m_\mathrm{r}c_p}{\alpha S_\mathrm{ext}}$$

Pour la condition initiale $T(0)=T_i$, on obtient

$$T_r-T(t)=(T_r-T_i)\exp(-t/\tau)$$

En imposant $T(t_f)=T_f$ avec $T_i<T_f<T_r$, on retrouve la formule de la figure 5, où $P$ désigne la masse en kilogrammes et où le logarithme est naturel.

$$\boxed{t_f=\frac{m_\mathrm{r}c_p}{\alpha S_\mathrm{ext}}\ln\!\left(\frac{T_r-T_i}{T_r-T_f}\right)}$$

> [!METHODE]
> Dans la loi de Newton écrite dans l'énoncé, le flux est positif vers l'air. Le premier principe demande ici le flux entrant dans le métal, qui est positif si le métal est plus froid que l'air. Le quotient qui définit $\tau$ est une capacité thermique divisée par une conductance thermique.
>
> Dans ce modèle, atteindre exactement la température de l'air demanderait un temps infini. La température finale à spécifier est celle que le métal doit atteindre avant de quitter le four.

### Q10

> [!INDICATION]
> Exprimer le volume et l'aire latérale du fil à partir de sa longueur développée. Relier ensuite la durée de chauffe à la durée de traversée du four.

#### Solution

Pour un fil circulaire de longueur développée $\ell_\mathrm{fil}$, la surface exposée est approximativement $\pi d\ell_\mathrm{fil}$, en négligeant les extrémités et en supposant la surface latérale exposée à l'air. Le volume vaut $\pi d^2\ell_\mathrm{fil}/4$. On a donc

$$\frac{m_\mathrm{r}}{S_\mathrm{ext}}=\frac{\rho_\mathrm{Fe}d}{4}$$

Les températures et $\alpha$ étant fixés, l'identification de $L/V_0$ à $t_f$ conduit à

$$\boxed{V_0=\frac{4\alpha L}{\rho_\mathrm{Fe}c_p\ln\!\left(\frac{T_r-T_i}{T_r-T_f}\right)}\,d^{-1}}$$

$$\boxed{n=-1}$$

> [!METHODE]
> Le rapport volume sur surface mesure la quantité de métal à chauffer par unité de surface à travers laquelle l'énergie entre. La longueur du fil disparaît de ce rapport. Ce raisonnement s'applique aussi à un cylindre droit dont la surface latérale échange de la chaleur.

### Q11

> [!INDICATION]
> Déterminer la distance que la chaleur doit parcourir pour atteindre le cœur du fil. Relier cette distance et le temps de diffusion en utilisant la diffusivité thermique.

#### Solution

Si l'échange à la surface est rapide, on peut assimiler la température de cette surface à celle de l'air. La durée de chauffe est alors gouvernée par la diffusion de la chaleur jusqu'à l'axe du fil, sur une distance de l'ordre de son rayon. La diffusivité thermique du fer vaut

$$D_\mathrm{th}=\frac{\lambda_\mathrm{Fe}}{\rho_\mathrm{Fe}c_p}$$

Dans l'équation de la chaleur, $\partial_t T$ est d'ordre $\Delta T/t_\mathrm{diff}$ et le laplacien d'ordre $\Delta T/(d/2)^2$. Il vient

$$t_\mathrm{diff}\sim \frac{(d/2)^2}{D_\mathrm{th}}$$

À températures fixées, la durée nécessaire pour atteindre la température voulue est proportionnelle à cette échelle. Ainsi,

$$V_0\sim \frac{4LD_\mathrm{th}}{d^2}$$

$$\boxed{m=-2}$$

> [!METHODE]
> Le rayon contrôle le trajet thermique, puisque l'air chaud entoure le fil. Le coefficient numérique du temps de chauffe dépend de la température cible et du choix de la température suivie, au centre ou en moyenne. La dépendance quadratique du temps en fonction du diamètre vient de l'équation de diffusion.

### Q12

> [!INDICATION]
> Comparer les échelles de temps des deux modèles et interpréter le cas où le métal s'homogénéise très vite.

#### Solution

Le rapport du temps de diffusion de Q11 et de la constante de temps de Q9 est, en ordre de grandeur,

$$\frac{t_\mathrm{diff}}{\tau}\sim\frac{\alpha d}{\lambda_\mathrm{Fe}}$$

Le quotient est proportionnel au nombre de Biot, que l'on peut définir avec la longueur caractéristique $d/4$ égale au rapport du volume à la surface d'échange.

- Si $\boxed{\alpha d\ll\lambda_\mathrm{Fe}}$, la diffusion interne est rapide devant l'apport de chaleur à travers la surface. Le modèle isotherme de Q9 est adapté.
- Si $\boxed{\alpha d\gg\lambda_\mathrm{Fe}}$, la résistance à l'échange en surface est faible devant celle à la conduction dans le métal. Le modèle de Q11 convient.

Lorsque les deux échelles sont comparables, il faut résoudre la diffusion interne avec la condition d'échange convectif en surface.

> [!METHODE]
> Pour retrouver le bon sens de l'inégalité, imaginer un métal de conductivité très grande. Les gradients internes sont alors faibles et c'est le flux à la surface qui limite la vitesse de chauffe. On peut également comparer les résistances thermiques surfaciques, d'ordres de grandeur $1/\alpha$ et $d/\lambda_\mathrm{Fe}$.

### I.2°) b) Traitement anticorrosion

L’oxydation se produit à l’anode et la réduction à la cathode. Le zinc joue le rôle d’anode sacrificielle après la fabrication. Pendant le dépôt, le ressort sert au contraire de cathode de l’électrolyseur.

### Q13

> [!INDICATION]
> Distinguer l'effet d'un revêtement continu de celui d'un revêtement rayé et mouillé. Comparer les potentiels standard du fer et du zinc.

#### Solution

Une couche continue isole le fer du milieu corrosif. En présence d'un électrolyte, le zinc, dont le potentiel standard d'oxydoréduction est le plus bas, s'oxyde préférentiellement. Si une rayure expose le fer, le zinc en contact électrique avec lui joue le rôle d'**anode sacrificielle**, et le fer est maintenu cathodique. Le revêtement protège donc encore le fer au voisinage d'un petit défaut.

Le zinc se consomme, ce qui limite la durée de la protection. Le revêtement doit être suffisamment épais et adhérent, uniformément appliqué sur une surface propre et rester en contact électrique avec le fer. Un défaut étendu par rapport à la surface de zinc disponible accélère l'épuisement local du zinc.

> [!METHODE]
> Dans une pile de corrosion, localiser l'oxydation du métal à protéger. Le couplage avec un métal moins noble déplace cette réaction vers le métal sacrificiel. Une rayure permet de distinguer cet effet électrochimique de la seule protection par effet de barrière.

### Q14

> [!INDICATION]
> Chercher à quelle électrode les ions zinc doivent recevoir des électrons pour se déposer. En déduire les polarités et fermer la boucle du courant conventionnel.

#### Solution

Le générateur impose le courant suivant dans le circuit extérieur et dans la cuve.

```text
Borne + du générateur → Anode en zinc → Électrolyte → Cathode en fer → Borne −
```

Le courant conventionnel se referme dans le générateur de la borne négative vers la borne positive. La cathode est le ressort relié à la borne négative. Les ions zinc s'y réduisent.

$$\boxed{\mathrm{Zn}^{2+}_{\mathrm{(aq)}}+2e^-\longrightarrow\mathrm{Zn}_{\mathrm{(s)}}}$$

L'anode de zinc est reliée à la borne positive. Le métal y est oxydé, ce qui alimente le bain en ions zinc.

$$\boxed{\mathrm{Zn}_{\mathrm{(s)}}\longrightarrow\mathrm{Zn}^{2+}_{\mathrm{(aq)}}+2e^-}$$

> [!PIEGE]
> Les mots anode et cathode désignent respectivement le siège de l'oxydation et celui de la réduction. Dans l'électrolyseur, le générateur soutire les électrons à l'anode et les fournit à la cathode. Le courant dans les fils est orienté en sens inverse du déplacement des électrons.

### Q15

> [!INDICATION]
> Considérer une couche mince et estimer sa masse avec la surface latérale du fil. Utiliser ensuite la stœchiométrie du dépôt pour compter la charge.
>
> Repérer le potentiel de chaque électrode au courant signé correspondant. Ajouter l'effet de la résistance de la cuve lors du calcul de la tension terminale.

#### Solution

On note $\delta$ l'épaisseur du dépôt, égale à $10\,\mu\mathrm{m}$. Avec une section de fil $S=5\,\mathrm{mm^2}$, son diamètre est

$$d=\sqrt{\frac{4S}{\pi}}$$

Comme les spires sont peu inclinées, la longueur développée est voisine de $\pi DN$. En négligeant les extrémités, on obtient

$$S_\mathrm{ext}\simeq\pi^2dDN$$

$$S_\mathrm{ext}\simeq 5{,}0\times10^{-2}\,\mathrm{m^2}$$

Puisque $\delta\ll d$, la masse de zinc déposée vaut approximativement $\rho_\mathrm{Zn}S_\mathrm{ext}\delta$. Chaque atome de zinc déposé consomme deux électrons. Si tout le courant sert au dépôt, le temps est minimal.

$$t_\mathrm{min}=\frac{2N_\mathrm A e\,\rho_\mathrm{Zn}S_\mathrm{ext}\delta}{M_\mathrm{Zn}I}$$

$$t_\mathrm{min}\simeq 1{,}0\times10^4\,\mathrm s$$

$$\boxed{t_\mathrm{min}\simeq 2{,}9\,\mathrm h}$$

Sur la figure 6 du sujet, on lit à $+1\,\mathrm A$ sur la branche anodique du zinc et à $-1\,\mathrm A$ sur la branche cathodique du dépôt sur le fer

$$E_\mathrm a\simeq-0{,}30\,\mathrm V$$

$$E_\mathrm c\simeq-1{,}60\,\mathrm V$$

L'écart entre ces potentiels d'électrode est d'environ $1{,}3\,\mathrm V$. La tension mesurée entre les bornes métalliques comprend aussi la chute ohmique dans la cuve.

$$U=E_\mathrm a-E_\mathrm c+R_0I$$

$$\boxed{U\simeq6{,}3\,\mathrm V}$$

Dans le modèle de dépôt intégral à courant et tension constants, l'énergie électrique vaut

$$W_\text{élec}=UI t_\mathrm{min}$$

$$\boxed{W_\text{élec}\simeq 6{,}6\times10^4\,\mathrm J}$$

> [!METHODE]
> La surface à recouvrir est celle du fil enroulé. Dérouler mentalement les $N$ spires avant de calculer l'aire. La loi de Faraday traduit ici deux moles d'électrons par mole de zinc solide.
>
> Les deux courbes fournissent les potentiels des interfaces électrode–solution. Leurs abscisses se lisent au même courant en valeur absolue, avec des signes opposés. La résistance de l'électrolyte intervient ensuite par la relation d'Ohm.

### Q16

> [!INDICATION]
> Appliquer la relation de Nernst au couple qui produit le dihydrogène. Ajouter la surtension cathodique, puis comparer le seuil obtenu au potentiel de travail estimé à la question précédente.

#### Solution

À pH 5, on peut écrire la demi-réaction de dégagement du dihydrogène sous la forme

$$2\,\mathrm{H_3O^+}+2e^-\longrightarrow\mathrm{H_2}+2\,\mathrm{H_2O}$$

Avec la convention usuelle $p_{\mathrm H_2}=1\,\mathrm{bar}$, le potentiel d'équilibre donné par la relation de Nernst vaut, à $298\,\mathrm K$,

$$E_{\mathrm{eq},\mathrm H_2}=-0{,}059\,\mathrm V\times\mathrm{pH}$$

À $\mathrm{pH}=5$, il vaut environ $-0{,}30\,\mathrm V$. La surtension cathodique donnée décale le début du dégagement sur le fer.

$$E_\mathrm{seuil}=E_{\mathrm{eq},\mathrm H_2}+\eta_\mathrm c$$

$$E_\mathrm{seuil}\simeq-0{,}95\,\mathrm V$$

Le potentiel cathodique obtenu en supposant un courant intégralement consacré au dépôt est voisin de $-1{,}60\,\mathrm V$, donc inférieur à ce seuil. **Le dégagement de dihydrogène peut concurrencer le dépôt de zinc.** Le courant imposé se partage alors entre le dépôt et la production de dihydrogène. Le rendement en zinc est inférieur à l'unité et la durée de Q15 est une borne inférieure. La courbe de dégagement du dihydrogène serait nécessaire pour chiffrer le partage du courant sur le fer. À mesure que le fer se recouvre, il faudrait aussi connaître la cinétique sur le zinc.

> [!PIEGE]
> Comparer le seuil au potentiel de la cathode par rapport à la référence du diagramme. La tension du générateur comprend aussi le potentiel de l'anode et la chute ohmique. Un seuil de dégagement indique quand une réaction peut contribuer au courant, tandis que la courbe intensité–potentiel permettrait de quantifier cette contribution.

## Partie II — Propagation d’ondes d’élongation dans un ressort

On remplace les spires par un milieu continu uniforme. La variable $x$ est l’abscisse à vide d’un point du ressort. Les efforts sont liés à la déformation locale et les accélérations à la dérivée temporelle du déplacement $\xi(x,t)$.

### II.1°) Équation de propagation

### Q17

> [!INDICATION]
> Dans une association en série, déterminez quelle grandeur est commune aux éléments et quelle grandeur s’additionne.

> [!INDICATION]
> Faites l’association avec plusieurs tronçons identiques et comparez le produit de la raideur par la longueur à vide avant et après l’assemblage.

#### Solution

Sous une force axiale $F$, les deux ressorts montés en série portent le même effort. Leurs allongements s’additionnent.

$$\frac{F}{k_{\mathrm{eq}}}=\frac{2F}{k}$$

$$\boxed{k_{\mathrm{eq}}=\frac{k}{2}}$$

Les longueurs à vide s’additionnent également.

$$\boxed{\ell_{\mathrm{eq}}=2\ell_0}$$

Avec $n$ ressorts identiques en série, la raideur est divisée par $n$ et la longueur à vide est multipliée par $n$. Le produit $\alpha=k\ell_0$ est donc indépendant de la longueur pour des ressorts de même constitution. Dans le modèle continu d’un ressort uniforme, un tronçon de longueur à vide $\ell$ a pour raideur

$$\boxed{k(\ell)=\frac{\alpha}{\ell}}$$

La formule de Q7 est compatible avec ce résultat puisque $\ell_0=Np$. Elle donne

$$\boxed{\alpha=\frac{Gd^4p}{8D^3}}$$

> [!METHODE]
> La souplesse est l’inverse de la raideur. Elle s’additionne en série parce que chaque ressort prend sa part du déplacement sous le même effort. La constante $\alpha$ a la dimension d’une force et dépend de la géométrie locale des spires.

### Q18

> [!INDICATION]
> Écrivez les positions effectives des deux extrémités du tronçon, puis soustrayez sa longueur à vide. Orientez l’effort de chaque extrémité dans le cas où le tronçon est étiré.

#### Solution

Le tronçon repéré par $x$ et $x+\mathrm dx$ occupe l’intervalle dont les extrémités sont $x+\xi(x,t)$ et $x+\mathrm dx+\xi(x+\mathrm dx,t)$. Son allongement vaut

$$\delta\ell=\xi(x+\mathrm dx,t)-\xi(x,t)$$

Au premier ordre en $\mathrm dx$, on a

$$\delta\ell\simeq \partial_x\xi(x,t)\,\mathrm dx$$

La raideur du tronçon est $\alpha/\mathrm dx$. En traction, ses voisins le tirent vers la gauche en $x$ et vers la droite en $x+\mathrm dx$. L’effort axial de la partie située avant $x$ sur celle située après $x$ est donc

$$\boxed{F(x,t)=-\alpha\,\partial_x\xi(x,t)}$$

Par action et réaction, l’effort de la partie située après $x+\mathrm dx$ sur le tronçon vaut $-F(x+\mathrm dx,t)$.

> [!PIEGE]
> Une translation uniforme du ressort donne un déplacement $\xi$ non nul et une déformation nulle. C’est la variation spatiale de $\xi$ qui détermine l’effort intérieur. Le signe de $F$ dépend du côté de la coupe auquel on applique l’effort.

### Q19

> [!INDICATION]
> Isolez une tranche matérielle et utilisez les actions aux deux extrémités établies en Q18. Comparez leur résultante à la masse de la tranche multipliée par son accélération.

#### Solution

La tranche a pour masse $\mu\,\mathrm dx$, où $\mu=m_{\mathrm{ressort}}/\ell_0$. En négligeant le poids, la deuxième loi de Newton en projection axiale donne

$$\mu\,\mathrm dx\,\partial_t^2\xi(x,t)=F(x,t)-F(x+\mathrm dx,t)$$

Au premier ordre en $\mathrm dx$, le membre de droite vaut $-\partial_xF(x,t)\,\mathrm dx$. Avec la loi de Q18, on obtient l’équation de d’Alembert.

$$\boxed{\partial_x^2\xi-\frac{1}{c^2}\partial_t^2\xi=0}$$

$$\boxed{c=\sqrt{\frac{\alpha}{\mu}}}$$

> [!METHODE]
> La coordonnée $x$ étiquette une tranche dans la configuration à vide. Elle reste fixe lorsqu’on dérive sa position par rapport au temps. La masse à employer est donc celle de la tranche repérée, calculée avec la masse linéique dans cette même configuration.

### II.2°) Modélisation des pertes

Une force visqueuse est gouvernée par la vitesse. En régime harmonique, une dérivée devient une multiplication par $i\omega$. Ce passage de la vitesse à la quadrature permet d’introduire une raideur complexe et de relier sa partie imaginaire à l’amortissement.

### Q20

> [!INDICATION]
> Calculez la puissance instantanée de la force de frottement, puis utilisez la moyenne du carré d’une sinusoïde sur une période.

#### Solution

L’action extérieure impose le déplacement $\xi(t)=\xi_0\cos(\omega t)$. La puissance reçue de la force visqueuse par la masse est négative.

$$\mathcal P_f=-\eta\dot{\xi}^{\,2}$$

Sur la période $T=2\pi/\omega$, l’énergie dissipée est l’opposé du travail de cette force.

$$E_f=\eta\omega^2\xi_0^2\int_0^T\sin^2(\omega t)\,\mathrm dt$$

Comme l’intégrale vaut $T/2$, on obtient

$$\boxed{E_f=\pi\eta\omega\,\xi_0^2}$$

> [!METHODE]
> Le travail de frottement est reçu avec un signe négatif par le système mécanique. L’énergie dissipée est comptée positivement. À amplitude fixée, doubler la pulsation multiplie par quatre la puissance moyenne perdue et divise par deux la durée d’un cycle.

### Q21

> [!INDICATION]
> Partez du point le plus à droite et examinez la composante verticale de la vitesse du point représentatif à cet instant.

#### Solution

On représente $F=k\xi+\eta\dot{\xi}$ en fonction de $\xi$. À $t=0$, le point représentatif est à l’extrême droite de l’ellipse, à l’abscisse $\xi_0$ et à l’ordonnée $k\xi_0$. Comme $\dot{\xi}(0)=0$, sa vitesse est alors verticale. La dérivée de l’ordonnée est

$$\dot F(0)=-\eta\omega^2\xi_0$$

Elle est négative pour $\eta>0$ et $\xi_0>0$. **L’ellipse de la figure 7 est parcourue dans le sens horaire.**

> [!METHODE]
> Pour déterminer un sens de parcours, un seul point de la courbe suffit si sa tangente et le sens de la vitesse sont déterminés. Ici, le frottement visqueux place la branche de déplacement décroissant sous la droite élastique.

### Q22

> [!INDICATION]
> Exprimez l’intégrale de $F\,\mathrm d\xi$ sur le cycle. Reliez ensuite le signe de la vitesse à chacune des deux branches de la boucle.

#### Solution

Sur une période, la variation de l’énergie élastique est nulle. La circulation de $F$ s’écrit

$$\oint F\,\mathrm d\xi=\int_0^T\bigl(k\xi\dot{\xi}+\eta\dot{\xi}^{\,2}\bigr)\,\mathrm dt$$

Le premier terme est la dérivée temporelle de $k\xi^2/2$. L’intégrale se réduit donc à $E_f$. La branche haute $F_+(\xi)$ correspond à $\dot{\xi}>0$, la branche basse $F_-(\xi)$ à $\dot{\xi}<0$. Par conséquent,

$$\oint F\,\mathrm d\xi=\int_{-\xi_0}^{\xi_0}\bigl(F_+(\xi)-F_-(\xi)\bigr)\,\mathrm d\xi$$

**Cette intégrale est l’aire de la boucle et vaut $E_f$.**

> [!METHODE]
> Dans le diagramme de la figure 7, l’aire a pour unité le joule. Dans le diagramme contrainte–déformation de la figure 8, la même construction donne une énergie dissipée par unité de volume, car la déformation est sans dimension et la contrainte est une force par unité d’aire.

### Q23

> [!INDICATION]
> Imposez au modèle visqueux équivalent de perdre la même énergie par cycle que le matériau, à amplitude et pulsation données.

#### Solution

Pour une excitation de pulsation $\omega>0$, le frottement visqueux équivalent doit vérifier

$$\pi\eta_{\mathrm{eq}}\omega\xi_0^2=\pi\beta\xi_0^2$$

On en déduit

$$\boxed{\eta_{\mathrm{eq}}=\frac{\beta}{\omega}}$$

> [!PIEGE]
> Le frottement équivalent est réglé pour une excitation sinusoïdale. Le coefficient $\eta_{\mathrm{eq}}$ varie avec la pulsation même si le paramètre hystérétique $\beta$ est indépendant de celle-ci.

### Q24

> [!INDICATION]
> Écrivez la dynamique forcée, puis passez aux amplitudes complexes avec la convention temporelle de la suite de l’énoncé.

#### Solution

Sous une force excitatrice $F_{\mathrm{ext}}$, la masse suit l’équation

$$m\ddot{\xi}+\eta_{\mathrm{eq}}\dot{\xi}+k\xi=F_{\mathrm{ext}}(t)$$

Avec la convention $e^{i\omega t}$, la dérivation temporelle se traduit par une multiplication par $i\omega$. L’équation sur les amplitudes est donc

$$\bigl(-m\omega^2+k+i\omega\eta_{\mathrm{eq}}\bigr)\widehat{\xi}=\widehat F_{\mathrm{ext}}$$

Le coefficient de $\widehat{\xi}$ hors inertie est la raideur complexe.

$$\boxed{\underline{k}=k+i\beta}$$

> [!METHODE]
> La partie réelle multiplie le déplacement en phase. La partie imaginaire donne l’effort en quadrature avec le déplacement, qui a même phase que la vitesse dans cette convention et fournit l’énergie dissipée. Changer le signe de l’exponentielle temporelle change le signe de la partie imaginaire.

### Q25

> [!INDICATION]
> Dans l’équation de Q19 écrite avec $\alpha$ complexe, appliquez les deux dérivées secondes à l’exponentielle de l’onde.

#### Solution

Avec $\alpha=\alpha_r+i\alpha_i$, l’équation s’écrit $\mu\partial_t^2\xi=\alpha\partial_x^2\xi$. Le facteur $e^{i(\omega t-Kx)}$ est multiplié par $-\omega^2$ en le dérivant deux fois par rapport au temps, et par $-K^2$ en le dérivant deux fois par rapport à $x$. Il vient

$$\boxed{K^2=\frac{\mu\omega^2}{\alpha_r+i\alpha_i}}$$

À fréquence positive, la branche progressive vers les $x$ croissants est celle dont la partie réelle est positive.

> [!METHODE]
> Fixez le sens de propagation en suivant un point de phase constante. Pour la branche progressive et un matériau passif, vérifiez aussi que le module décroît dans le sens de propagation.

### Q26

> [!INDICATION]
> Écrivez la phase du signal à partir de la partie réelle de $K$. Examinez la dépendance en fréquence du rapport entre cette partie et $\omega$.

#### Solution

La phase $\omega t-\operatorname{Re}(K)x$ se déplace à la vitesse

$$\boxed{v_\varphi=\frac{\omega}{\operatorname{Re}(K)}}$$

Pour la branche progressive, $\operatorname{Re}(K)/\omega$ est la partie réelle de $\sqrt{\mu/(\alpha_r+i\alpha_i)}$. Cette grandeur est indépendante de $\omega$. **Le milieu est non dispersif dans ce modèle.** En posant $c_r=\sqrt{\alpha_r/\mu}$, on a, au premier ordre en $\alpha_i/\alpha_r$,

$$v_\varphi\simeq c_r$$

Les composantes de Fourier d’une onde réelle subissent le même retard par unité de longueur. Leurs amplitudes peuvent évoluer différemment, comme en Q27 et Q28.

> [!PIEGE]
> Une vitesse de phase commune conserve le déphasage relatif après prise en compte du retard de propagation. Elle laisse ouverte la possibilité d’une déformation du signal par atténuation sélective.

### Q27

> [!INDICATION]
> Développez la racine donnant $K$ au premier ordre en $\alpha_i/\alpha_r$. Séparez ensuite la phase du facteur exponentiel réel.

#### Solution

Pour $\alpha_i>0$ et $\alpha_i/\alpha_r\ll1$, la branche progressive de Q25 donne

$$K\simeq\frac{\omega}{c_r}\left(1-i\frac{\alpha_i}{2\alpha_r}\right)$$

Le module du facteur $e^{i(\omega t-Kx)}$ vaut $e^{\operatorname{Im}(K)x}$. La partie imaginaire de $K$ est négative, d’où une décroissance de l’amplitude en $e^{-x/\delta}$, avec la longueur d’atténuation

$$\boxed{\delta=-\frac{1}{\operatorname{Im}(K)}}$$

$$\delta\simeq\frac{2\alpha_r c_r}{\omega\alpha_i}$$

**Les composantes de fréquence élevée sont atténuées sur une distance plus courte.**

> [!METHODE]
> La longueur $\delta$ correspond à une réduction de l’amplitude d’un facteur $e$. Une grandeur énergétique quadratique décroît alors en $e^{-2x/\delta}$, avec une longueur caractéristique deux fois plus petite.

### Q28

> [!INDICATION]
> Décomposez le créneau en composantes sinusoïdales. Exploitez sa symétrie par translation d’une demi-période, puis comparez les facteurs d’atténuation aux différentes fréquences.

#### Solution

Le créneau est de moyenne nulle et change de signe par translation de $T_0/2$. Avec $\omega_0=2\pi/T_0$ et l’origine temporelle au début du palier positif, sa série de Fourier s’écrit

$$\xi(0,t)=\frac{4\xi_0}{\pi}\sum_{j=0}^{\infty}\frac{\sin\bigl((2j+1)\omega_0t\bigr)}{2j+1}$$

Pour l’onde progressive et en l’absence de réflexion, l’harmonique de rang $2j+1$ est multipliée par $e^{-(2j+1)x/\delta_0}$, où $\delta_0=\delta(\omega_0)$. Toutes les composantes présentent le même retard $x/v_\varphi$. À distance assez grande pour que les termes d’ordre supérieur soient négligeables devant le fondamental, il reste

$$\boxed{\xi(x,t)\simeq\frac{4\xi_0}{\pi}e^{-x/\delta_0}\sin\!\left(\omega_0\left(t-\frac{x}{v_\varphi}\right)\right)}$$

**Le signal prend donc une forme quasi sinusoïdale de période $T_0$, avec une amplitude atténuée.**

> [!METHODE]
> Comparez les composantes au fondamental pour juger de la forme. Le rapport entre l’amplitude de la troisième harmonique et celle du fondamental vaut $e^{-2x/\delta_0}/3$. Les angles du créneau s’effacent progressivement avec cette disparition des hautes fréquences.

### II.3°) Deux applications

La même équation d’onde conduit à des modes différents selon les conditions aux extrémités. Écrivez ces conditions à partir d’un bilan mécanique avant de résoudre l’équation en $x$. Dans le ressort vertical, distinguez la configuration d’équilibre, l’état après compression et le mouvement après le lâcher.

### II.3°) a) Validation de la modélisation usuelle pour un ressort de raideur k

### Q29

> [!INDICATION]
> Suivre un point de phase constante dans chaque terme, puis substituer l'un d'eux dans l'équation d'onde.

#### Solution

On prend $\omega>0$ et $K>0$. La phase du premier terme reste constante lorsque $x$ croît à la vitesse $\omega/K$. Il s’agit donc d’une onde qui se propage vers les abscisses croissantes. La phase du second terme se déplace à la même vitesse en sens inverse.

Dans l'équation d'onde, dériver deux fois en $x$ multiplie chacun des termes par $-K^2$. Dériver deux fois en $t$ multiplie chacun par $-\omega^2$. On en déduit

$$\boxed{\omega=cK}$$

### Q30

> [!INDICATION]
> Traduire d'abord l'immobilité de l'extrémité gauche. Pour l'extrémité droite, isoler la masse $m$ et utiliser la force du ressort donnée en Q18.

#### Solution

En notant $\xi$ le déplacement longitudinal, l'extrémité fixe impose

$$\xi(0,t)=0$$

À droite, la masse subit la force axiale exercée par le ressort. La deuxième loi de Newton donne

$$m\partial_t^2\xi(\ell_0,t)=-\alpha\partial_x\xi(\ell_0,t)$$

La première condition impose $A+B=0$ dans l'écriture de la Q29. L'amplitude spatiale complexe s'écrit alors $C\sin(Kx)$ pour une constante $C$ non nulle. La condition sur la masse donne

$$m\omega^2\sin(K\ell_0)=\alpha K\cos(K\ell_0)$$

Pour une pulsation non nulle, $\cos(K\ell_0)$ ne peut s'annuler dans cette relation. En remplaçant $K$ par $\omega/c$, il vient

$$\boxed{\tan\!\left(\sqrt{\frac{\mu}{\alpha}}\,\omega\ell_0\right)=\frac{\sqrt{\mu\alpha}}{m\omega}}$$

> [!METHODE]
> Une extrémité fixe impose un déplacement nul. Une extrémité libre et sans masse impose un effort nul. La masse attachée ici met en jeu son inertie et relie le déplacement au gradient spatial par la deuxième loi de Newton.

### Q31

> [!INDICATION]
> Utiliser l'argument de la tangente comme abscisse. Comparer les variations des deux membres entre un zéro de la tangente et l'asymptote qui le suit.

#### Solution

Posons $u=\omega\ell_0/c$ et $r=\mu\ell_0/m>0$. L’équation de Q30 devient

$$\tan u=\frac{r}{u}$$

On trace les deux membres en fonction de $u>0$.

Sur chaque intervalle $]n\pi,n\pi+\pi/2[$, avec $n$ entier naturel, la tangente croît de zéro jusqu'à $+\infty$. La courbe $r/u$ est positive et décroissante. Au bord gauche, elle est au-dessus de la tangente, y compris pour $n=0$ où elle tend vers $+\infty$. Au bord droit, elle est sous la tangente. Il existe donc exactement une intersection dans chacun de ces intervalles. Sur les autres demi-branches de la tangente, celle-ci est négative. **Le système possède ainsi une infinité de pulsations propres positives.**

### Q32

> [!INDICATION]
> Se placer sur la première branche de la tangente et comparer l'argument à l'unité. Remplacer ensuite $\alpha$ par son expression en fonction de $k$ et $\ell_0$.

#### Solution

Dans la limite $\mu\ell_0/m\ll1$, la première racine de $u\tan u=r$ est proche de zéro. À l'ordre dominant, $u\tan u\simeq u^2$. En revenant à $\omega$, on trouve

$$\frac{\omega^2\ell_0^2}{c^2}\simeq\frac{\mu\ell_0}{m}$$

Comme $c^2=\alpha/\mu$ et $\alpha=k\ell_0$, on retrouve pour le mode fondamental la pulsation usuelle

$$\boxed{\omega\simeq\omega_0}$$

$$\boxed{\omega_0=\sqrt{\frac{k}{m}}}$$

### Q33

> [!INDICATION]
> Écrire la condition de linéarisation de la tangente à la pulsation $\omega_0$. La traduire en un rapport de masses.

#### Solution

La condition $\omega_0\ell_0/c\ll1$ s'écrit comme une condition sur la longueur ou le temps de propagation.

$$\boxed{\ell_0\ll\frac{c}{\omega_0}}$$

Or, avec les expressions de $c$ et $\omega_0$,

$$\left(\frac{\omega_0\ell_0}{c}\right)^2=\frac{\mu\ell_0}{m}$$

Si $M=\mu\ell_0$ désigne la masse du ressort, la condition équivalente est

$$\boxed{M\ll m}$$

L'inertie du ressort est alors négligeable à l'échelle du mouvement de la masse. Pendant le temps de traversée $\ell_0/c$, sa déformation évolue peu et on peut utiliser une loi de raideur quasi statique pour le mode fondamental.

> [!PIEGE]
> La petitesse de la longueur dépend de l'échelle choisie. Il faut comparer $\ell_0$ à $c/\omega_0$, ou à la longueur d'onde divisée par $2\pi$. Aux fréquences plus élevées, l'inertie répartie et le retard de propagation peuvent redevenir importants.

### II.3°) b) Décollage d’un ressort vertical comprimé

### Q34

> [!INDICATION]
> Faire un bilan des forces sur la tranche de référence $[x,x+\mathrm{d}x]$. Écrire séparément l'action du ressort à gauche et celle à droite en utilisant l'action et la réaction.

#### Solution

Sur la tranche, la partie du ressort située en dessous exerce $F(x,t)$ dans la convention de Q18. La partie au-dessus exerce $-F(x+\mathrm{d}x,t)$. Le poids projeté sur l'axe ascendant vaut $-\mu g\,\mathrm{d}x$. La dynamique s'écrit

$$\mu\,\mathrm{d}x\,\partial_t^2\xi(x,t)=F(x,t)-F(x+\mathrm{d}x,t)-\mu g\,\mathrm{d}x$$

Au premier ordre en $\mathrm{d}x$, en substituant $F=-\alpha\partial_x\xi$, on obtient

$$\boxed{\mu\partial_t^2\xi=\alpha\partial_x^2\xi-\mu g}$$

### Q35

> [!INDICATION]
> Annuler l'accélération et intégrer l'équation en $x$. Fixer une constante avec le déplacement au sol et l'autre avec l'effort en haut du ressort.

#### Solution

À l'équilibre, la Q34 donne

$$\xi_{\mathrm{eq}}''(x)=\frac{\mu g}{\alpha}$$

Le bas est immobile sur le sol, avec $\xi_{\mathrm{eq}}(0)=0$. Le haut est libre, avec $\xi_{\mathrm{eq}}'(\ell_0)=0$. Les deux intégrations donnent

$$\boxed{\xi_{\mathrm{eq}}(x)=\frac{\mu g}{\alpha}\left(\frac{x^2}{2}-\ell_0x\right)}$$

L'allongement total signé est donc

$$\Delta\ell_{\mathrm{eq}}=-\frac{\mu g\ell_0^2}{2\alpha}$$

$$\boxed{\Delta\ell_{\mathrm{eq}}=-\frac{Mg}{2k}}$$

**Le ressort se raccourcit sous son propre poids.** Le raccourcissement est celui que provoquerait une charge égale à la moitié du poids total appliquée au sommet d'un ressort sans masse de même raideur. L'effort de compression décroît linéairement du sol au sommet.

> [!METHODE]
> On peut aussi isoler la partie située entre $x$ et le sommet. La section en $x$ supporte le poids de cette portion, proportionnel à $\ell_0-x$. On retrouve le gradient de déplacement et l'on intègre en fixant le déplacement au sol.

### Q36

> [!INDICATION]
> Soustraire l'équation statique de l'équation dynamique avant de remplacer $\xi-\xi_{\mathrm{eq}}$ par $\varepsilon$.

#### Solution

Le profil $\xi_{\mathrm{eq}}$ est indépendant du temps et vérifie $\alpha\xi_{\mathrm{eq}}''=\mu g$. En soustrayant son équation de celle de $\xi$, le terme de pesanteur s'élimine. On retrouve l'équation homogène de la Q19.

$$\boxed{\partial_t^2\varepsilon=c^2\partial_x^2\varepsilon}$$

### Q37

> [!INDICATION]
> Utiliser l'équilibre avant le lâcher puis imposer les deux déplacements d'extrémité, au sol et au point où l'on comprime le ressort.

#### Solution

Avant le lâcher, la compression est maintenue. L'accélération est nulle et, d'après Q36, $\partial_x^2\varepsilon=0$. Le profil est affine. Il vaut zéro en $x=0$ et $-a$ en $x=\ell_0$, où $a>0$ désigne la compression supplémentaire.

$$\boxed{\varepsilon(x,t)=-\frac{a}{\ell_0}x}$$

Ce profil donne le déplacement initial. La vitesse longitudinale initiale est nulle.

### Q38

> [!INDICATION]
> Substituer le produit $f(x)\cos(\omega t)$ dans l'équation d'onde. Tant que le ressort touche le sol, traduire en conditions sur $f$ l'immobilité du bas et la liberté du haut.

#### Solution

Le profil vérifie l'équation suivante.

$$f''+\frac{\omega^2}{c^2}f=0$$

Pour $\omega>0$, c'est une combinaison d'un cosinus et d'un sinus de nombre d'onde $\omega/c$.

Le bas reste immobile pendant le contact, d'où $f(0)=0$. Au sommet libre, $\partial_x\xi(\ell_0,t)=0$. Comme $\xi_{\mathrm{eq}}'(\ell_0)=0$, il vient $f'(\ell_0)=0$.

Il reste donc $f(x)=C\sin(\omega x/c)$ et, pour $C\ne0$, on doit avoir $\cos(\omega\ell_0/c)=0$. La solution affine associée à $\omega=0$ est nulle sous les deux conditions aux limites.

Pour les entiers $n\ge0$, les pulsations et les modes de vitesse initiale nulle sont

$$\boxed{\omega_n=\frac{(2n+1)\pi c}{2\ell_0}}$$

$$\boxed{\varepsilon_n(x,t)=C_n\sin\!\left(\frac{\omega_n x}{c}\right)\cos(\omega_n t)}$$

> [!METHODE]
> L'extrémité fixe est un nœud du déplacement et l'extrémité libre en est un ventre. La distance entre elles vaut un nombre impair de quarts de longueur d'onde. Cette lecture retrouve la quantification sans calcul supplémentaire.

### Q39

> [!INDICATION]
> Chercher un prolongement périodique du profil initial qui rende naturelles les deux conditions aux limites. Repérer les symétries qui éliminent les cosinus et les harmoniques paires.

#### Solution

On prolonge le profil initial en une fonction $\varphi$ impaire par rapport à $0$ et paire par rapport à $\ell_0$. Ces deux symétries donnent $\varphi(x+2\ell_0)=-\varphi(x)$. La fonction est donc $4\ell_0$-périodique, continue et affine par morceaux. Sa décomposition de Fourier ne comporte que les sinus d'indice impair, précisément ceux de la Q38. En posant $K_n=\omega_n/c$, leur coefficient s'obtient par projection du profil initial.

$$b_n=\frac{2}{\ell_0}\int_0^{\ell_0}\left(-\frac{ax}{\ell_0}\right)\sin(K_n x)\,\mathrm{d}x$$

$$b_n=-\frac{2a(-1)^n}{\ell_0^2K_n^2}$$

La superposition cherchée, valable tant que le contact subsiste, est donc

$$\boxed{\varepsilon(x,t)=\sum_{n=0}^{\infty}b_n\sin(K_n x)\cos(\omega_n t)}$$

Le profil des déplacements converge uniformément puisque les amplitudes décroissent en $1/(2n+1)^2$. La vitesse initiale est nulle à l'intérieur du ressort, où le profil prolongé est localement affine. Le sommet, dont la pente passe de la valeur imposée par la compression à celle d'une extrémité libre, lance un front de décompression au moment du lâcher.

> [!PIEGE]
> Une série uniformément convergente pour le déplacement peut avoir une dérivée qui saute au passage d'un front. La pente au sommet avant le lâcher traduisait l'effort imposé de compression, alors que la pente juste derrière le front traduit la condition de sommet libre.

### Q40

> [!INDICATION]
> Calculer la réaction du sol en isolant la première tranche et remplacer la pente totale par la somme de la pente d'équilibre et de la perturbation.

> [!INDICATION]
> Pour obtenir le seuil, exprimer la superposition de la Q39 à l'aide de deux ondes progressives faites du même profil prolongé. Examiner la pente à la base avant et après le passage du front.

#### Solution

Le sol exerce une réaction verticale $R$ dirigée vers le haut. Sur une tranche accolée au sol, l'effort du ressort au bord supérieur est l'opposé de $F$ défini en Q18. Lorsque l'épaisseur tend vers zéro, l'inertie et le poids de la tranche tendent vers zéro. Il reste

$$R(t)=-\alpha\partial_x\xi(0,t)$$

En utilisant la pente statique trouvée en Q35,

$$\boxed{R(t)=Mg-\alpha\partial_x\varepsilon(0,t)}$$

Le contact peut subsister seulement si $R\ge0$. Pour une réaction continue qui s'annule au décollage, la condition est donc

$$\boxed{\partial_x\varepsilon(0,t_d)=\frac{\mu g\ell_0}{\alpha}}$$

Le signe moins imprimé dans l'énoncé donnerait une réaction égale à deux fois le poids.

Pour évaluer le seuil dans le modèle du lâcher instantané, on utilise le prolongement $\varphi$ de la Q39. Tant que le sol impose un déplacement nul, la solution peut s'écrire

$$\varepsilon(x,t)=\frac{\varphi(x-ct)+\varphi(x+ct)}{2}$$

L'imparité de $\varphi$ entraîne $\partial_x\varepsilon(0,t)=\varphi'(ct)$ aux instants où la pente existe.

Sur $]0,\ell_0[$, cette pente vaut $-a/\ell_0$. Par réflexion paire, elle vaut $+a/\ell_0$ sur $]\ell_0,3\ell_0[$. Le prolongement ne comporte que ces deux pentes.

La réaction sous l'hypothèse de contact saute donc de $Mg+ka$ à $Mg-ka$ à l'arrivée du front, à $t=\ell_0/c$. Le minimum de la réaction ainsi prolongée est $Mg-ka$. Le seuil est

$$\boxed{a_{\min}=\frac{Mg}{k}}$$

Pour $a>a_{\min}$, le sol ne peut fournir la réaction négative qu'exigerait la poursuite du contact. Le ressort décolle dès $t_d=\ell_0/c$. À l'égalité, la réaction peut devenir nulle sans séparation, ce qui constitue le cas marginal.

> [!METHODE]
> Le passage du front donne un saut parce que la charge est retirée instantanément. Si la charge est retirée progressivement et que la réaction est continue, on repère le départ au passage de la réaction par zéro. Le contact est unilatéral dans les deux modèles, puisque le sol peut pousser le ressort tandis qu'il devrait le tirer pour prolonger le mouvement de contact au-dessus du seuil.

> [!METHODE]
> On peut vérifier la séparation juste après le front. Écrire $\varepsilon=U(x-ct)+V(x+ct)$, où $V$ est l'onde incidente à la base. Sa pente vaut alors $a/(2\ell_0)$. La base devenue libre impose $U'+V'=\mu g\ell_0/\alpha$. Sa vitesse vaut donc $c(a/\ell_0-\mu g\ell_0/\alpha)$, dirigée vers le haut au-dessus du seuil.

## Bilan

La torsion du fil donne la raideur du ressort hélicoïdal. Les temps caractéristiques d’échange et de diffusion fixent le régime de chauffe, et le dépôt de zinc dépend de la charge effectivement consacrée à la réduction. Pour les ondes, les pertes atténuent davantage les hautes fréquences. La masse du ressort peut être négligée pour le mode fondamental si elle est petite devant la charge. Elle joue un rôle déterminant dans le décollage, qui survient lorsque le mouvement avec contact exigerait une traction du sol.

- Pour passer d’un modèle local à une grandeur mesurable, identifiez ce qui s’additionne. Les liaisons de Q2 travaillent en parallèle, tandis que les portions du ressort en Q17 travaillent en série. En Q7, on somme les déplacements produits par la torsion le long du fil.
- Pour une chauffe convective, la durée dépend du rapport volume sur surface si la température interne s’homogénéise rapidement. Si l’air impose pratiquement la température de surface, le carré de la distance au cœur du fil fixe l’échelle de diffusion.
- En régime harmonique, calculez séparément le retard à partir de la partie réelle du nombre d’onde et la décroissance à partir de sa partie imaginaire. La comparaison des facteurs d’atténuation explique le passage du créneau à une sinusoïde.
- Dans un problème de modes propres, exprimez les conditions aux limites sur le déplacement ou sur l’effort selon le dispositif. Un contact au sol impose un déplacement nul aussi longtemps que la réaction calculée demeure compatible avec l’appui.
