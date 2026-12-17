# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c137cf35c4062644ed2dfc7ae57f221810dadae0#diff-21ac388291f0ad0cf83149888e61818c515d2b5e36138cd0ef2429d273b1eed2) |

## Présentation du sujet

L’épreuve 21-SCIPCJ2ME2 dure quatre heures. La partie de sciences de l’ingénieur (trois heures indicatives, coefficient 12) étudie l’autonomie énergétique et la propulsion du navire Energy Observer. Les sous-parties 1 et 2 sont obligatoires. Le candidat choisit ensuite entre le pilotage des ailes (sous-partie 3) et la gestion de l’énergie (sous-partie 4). La partie de sciences physiques (une heure indicative, coefficient 4) propose trois exercices dont deux sont à traiter. Les deux parties sont à rédiger sur des copies séparées. Le corrigé couvre toutes les options.

## Partie 1 — Sciences de l’ingénieur

## Sous-partie 1 — Autonomie énergétique de l’Energy Observer

### Q1.1

#### Solution

Les **panneaux photovoltaïques** alimentent électriquement le bateau à partir du rayonnement solaire. En hydrogénération, les **hélices** entraînent les moteurs réversibles, qui fonctionnent en générateurs. Les ailes Oceanwings exploitent l’énergie du vent pour propulser le bateau et permettent ainsi ce mode de production en navigation.

Le stockage à court terme est assuré par les **batteries lithium-ion** (parc principal de 400 V et parc de bord de 24 V). Le stockage à long terme est assuré par l’**hydrogène comprimé** dans des réservoirs. Le surplus électrique permet de produire cet hydrogène par électrolyse après dessalement de l’eau de mer. La **pile à combustible** convertit ensuite l’énergie chimique de l’hydrogène en électricité.

### Q1.2

#### Solution

À 4 h 53, la pile s’arrête et le taux de charge du parc 400 V est d’environ **80 %** (figure 5). La capacité énergétique du parc principal vaut 112 kWh (figure 3). Pour un taux de charge $s$ exprimé en fraction,

$$E_{\text{début}}=sE_{\max}$$

$$\boxed{E_{\text{début}}\simeq89{,}6\ \mathrm{kWh}}$$

### Q1.3

#### Solution

De 4 h 53 à 11 h 50, le parc de batteries alimente seul la propulsion selon les hypothèses de la question. Le taux de charge passe d’environ 80 % à 30 %.

$$E_{\mathrm{moteurs}}=(s_{\text{début}}-s_{\text{fin}})E_{\max}$$

$$\boxed{E_{\mathrm{moteurs}}\simeq56\ \mathrm{kWh}}$$

La décharge dure 6 h 57, soit 6,95 h.

$$P_{\mathrm{moteurs}}=\frac{E_{\mathrm{moteurs}}}{\Delta t}$$

$$\boxed{P_{\mathrm{moteurs}}\simeq8{,}1\ \mathrm{kW}}$$

### Q1.4

#### Solution

Pendant les trois fonctionnements de la pile, celle-ci recharge les batteries et alimente les moteurs. La figure 5 donne les durées et les variations de charge suivantes.

| Fonctionnement de la pile | Durée | Taux de charge |
| --- | --- | --- |
| Jour 2, de 1 h 48 à 8 h 06 | 6 h 18 | 30 % à 80 % |
| Jour 2 à 22 h au jour 3 à 4 h 53 | 6 h 53 | 30 % à 80 % |
| Jour 3, de 11 h 50 à l’arrivée à 12 h 50 | 1 h | 30 % à environ 40 % |

La durée cumulée est de 14 h 11. Les batteries récupèrent deux fois 50 points de charge et une fois environ 10 points.

$$E_{\mathrm{recharge}}=E_{\max}\sum_i\Delta s_i$$

$$E_{\mathrm{recharge}}\simeq123{,}2\ \mathrm{kWh}$$

Avec la puissance de propulsion de 7,7 kW fixée pour ce bilan, on obtient

$$E_{\mathrm{pile}}=E_{\mathrm{recharge}}+P_{\mathrm{moteurs}}\Delta t_{\mathrm{pile}}$$

$$E_{\mathrm{pile}}\simeq\left(123{,}2+7{,}7\left(14+\frac{11}{60}\right)\right)\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{pile}}\simeq232\ \mathrm{kWh}}$$

### Q1.5

#### Solution

À 13 h le jour 1, le parc affiche environ 85 % de charge. À 12 h 50 le jour 3, il affiche environ 40 % (figure 5). On applique ces fractions à la capacité de 112 kWh.

$$\boxed{E_i\simeq95\ \mathrm{kWh}}$$

$$\boxed{E_f\simeq45\ \mathrm{kWh}}$$

Sur les 47 h 50 de traversée, la propulsion à 7,7 kW consomme environ 368 kWh. On ajoute les 60 kWh de vie à bord.

$$E_{\text{consommée}}=P_{\mathrm{moteurs}}\Delta t_{\text{traversée}}+E_{\mathrm{vie}}$$

$$E_{\text{consommée}}\simeq428\ \mathrm{kWh}$$

Les panneaux et la pile fournissent environ 377 kWh. Le reste provient de la diminution du stock dans les batteries.

$$E_{\mathrm{disponible}}=E_{\mathrm{solaire}}+E_{\mathrm{pile}}+E_i-E_f$$

$$E_{\mathrm{disponible}}\simeq427\ \mathrm{kWh}$$

Le bilan s’équilibre à la précision des lectures. **Le bateau est autonome sur cette traversée avec ses apports et ses stocks embarqués.** Il termine avec environ 40 % de charge dans le parc principal.

### Q1.6

#### Solution

En série, les tensions des panneaux s’additionnent. En parallèle, les intensités des branches s’additionnent. En suivant les connexions de la figure 6, on obtient les valeurs suivantes dans les conditions de l’énoncé.

| Montage | Association | Tension (V) | Intensité (A) |
| --- | --- | --- | --- |
| A | Deux branches en parallèle de trois panneaux en série | $3\times17{,}1=51{,}3$ | $2\times5{,}9=11{,}8$ |
| B | Six panneaux en parallèle | 17,1 | $6\times5{,}9=35{,}4$ |
| C | Six panneaux en série | $6\times17{,}1=102{,}6$ | 5,9 |

**Le montage A** dépasse simultanément 50 V et 11 A.

## Sous-partie 2 — Propulser mieux et consommer moins

### Q1.7

#### Solution

**Avec apport solaire**, le premier jour, le taux mesuré culmine vers 95 à 96 %, quelques points au-dessus du taux simulé qui atteint environ 90 %. En milieu de deuxième journée, les deux taux sont proches, autour de 70 à 78 %. Ils s’écartent ensuite. Vers 21 h 02, on lit environ 55 % de charge mesurée et 65 % de charge simulée.

**Sans apport solaire**, les deux courbes montrent une décharge suivie d’une recharge par la pile. Les pentes de décharge sont du même ordre, particulièrement au début de la première nuit. La simulation fait remonter les batteries à 80 % plus rapidement après le déclenchement de la pile. En deuxième soirée, la courbe mesurée atteint 30 % plus tôt que la simulation.

Les écarts peuvent provenir de la modélisation de l’électricité effectivement produite pour un éclairement donné, de la puissance de propulsion supposée constante, des usages à bord et des rendements des transferts d’énergie.

### Q1.8

#### Solution

L’écart de 28 kWh est rapporté aux 210 kWh mesurés.

$$\varepsilon=\frac{|E_{\text{simulée}}-E_{\text{mesurée}}|}{E_{\text{mesurée}}}$$

$$\boxed{\varepsilon\simeq13{,}3\,\%}$$

**Le modèle est validé selon le critère de cette question**, puisque l’écart est inférieur à 15 %.

### Q1.9

#### Solution

Garder le même parcours, la même durée et les mêmes seuils de charge permet de comparer les deux versions pour un même service rendu. La réduction de consommation de près d’un tiers est une **hypothèse** sur le fonctionnement conjoint des ailes et des moteurs. L’économie réelle dépend du vent apparent, du cap, de l’état de la mer et de la part du trajet pendant laquelle les ailes peuvent contribuer. Une durée imposée permet d’évaluer l’économie à temps de trajet égal. Un gain de vitesse ou un bilan intégrant l’hydrogénération nécessiterait de modéliser ces conditions de fonctionnement.

### Q1.10

#### Solution

Sur la figure 10, le bateau sans ailes atteint deux fois le seuil de 30 % et effectue deux recharges par la pile. Avec les ailes, le creux de la première nuit reste au-dessus du seuil et la pile intervient une seule fois. À l’arrivée, la charge est d’environ **68 % avec les ailes**, contre **32 % sans les ailes**.

$$\Delta E_f=(s_{f,\mathrm{avec}}-s_{f,\mathrm{sans}})E_{\max}$$

$$\boxed{\Delta E_f\simeq40\ \mathrm{kWh}}$$

Dans cette simulation, **l’assistance vélique réduit le recours à la pile tout en laissant une réserve électrique plus élevée à l’arrivée**.

### Q1.11

#### Solution

| Apport | 2018 | 2019 |
| --- | --- | --- |
| Solaire | 44 % | 35 % |
| Hydrogène | 56 % | 19 % |
| Hydrogénération | 0 % | 2 % |
| Oceanwings | 0 % | 44 % |

La propulsion vélique, évaluée par son effet sur la consommation des moteurs, constitue **le premier apport en 2019**. L’hydrogénération compte pour 2 % supplémentaires. La part de l’hydrogène diminue de **37 points de pourcentage**. Ces valeurs comparent des parts du mix énergétique de chaque année.

## Sous-partie 3 — Piloter les ailes

### Q1.12

#### Solution

| Repère de la figure 15 | Énergie | Grandeur d’effort | Grandeur de flux |
| --- | --- | --- | --- |
| A, moteur vers système vis-écrou | Mécanique de rotation | Couple $C$ (N·m) | Vitesse angulaire $\omega$ (rad·s⁻¹) |
| B, système vis-écrou vers structure cinématique | Mécanique de translation | Force axiale $F$ (N) | Vitesse linéaire $v$ (m·s⁻¹) |
| C, structure cinématique vers volet | Mécanique de rotation | Couple $C_{\mathrm{VS}}$ (N·m) | Vitesse angulaire $\omega_{\mathrm{VS}}$ (rad·s⁻¹) |

### Q1.13

#### Solution

Le graphe du DR1 est une boucle fermée suivant les quatre arêtes ci-dessous. VS désigne le volet secondaire et son levier.

| Solides reliés | Liaison |
| --- | --- |
| Bôme et corps du vérin | Rotule de centre B |
| Corps et tige du vérin | Glissière d’axe longitudinal du vérin, dirigé suivant AB |
| Tige du vérin et VS | Rotule de centre A |
| VS et bôme | Pivot d’axe $(O,\vec z)$ |

Dans le modèle plan, les rotules en A et B autorisent une rotation autour de l’axe passant par leur centre et normal au plan.

### Q1.14

#### Solution

| Solide mobile / solide de référence | Mouvement |
| --- | --- |
| VS / bôme | Rotation autour de $(O,\vec z)$ |
| Tige / corps du vérin | Translation rectiligne suivant l’axe du vérin |
| Corps du vérin / bôme | Rotation autour de $(B,\vec z)$ dans le plan du mécanisme |

**Pour VS par rapport à la bôme**, A décrit un arc de cercle de centre O et de rayon OA. **Pour la tige par rapport au corps du vérin**, A décrit un segment de droite dirigé suivant l’axe du vérin.

### Q1.15

#### Solution

Sur le DR2, repérer les centres A et B dans chaque position extrême. Tracer les segments [AB] et mesurer chacun entre les deux centres.

```text
Vérin rentré  B +--------------------+ A
Vérin sorti   B +-----------------------------+ A
```

On lit environ **55 mm** entre les centres en position rentrée et **79 mm** en position sortie sur le dessin. À l’échelle 1/10, la différence des longueurs réelles est dix fois la différence mesurée.

$$c_{\text{vérin}}=10\left(AB_{\text{sorti,dessin}}-AB_{\text{rentré,dessin}}\right)$$

$$\boxed{c_{\text{vérin}}\simeq240\ \mathrm{mm}}$$

### Q1.16

#### Solution

On isole le volet secondaire avec son levier dans la position extrême étudiée. Le théorème du moment dynamique projeté sur $\vec z$ donne une somme des moments nulle puisque le volet est maintenu immobile. Le pivot parfait en O a un moment nul selon cet axe. Pour une force appliquée en un point de coordonnées $(x,y,0)$, son moment algébrique en O est $xF_y-yF_x$.

Avec $F$ la composante suivant $+\vec x$ de l’action de la tige, les moments, calculés en N·mm, sont

$$M_{O,z}(\mathrm{tige})=215F$$

$$M_{O,z}(\mathrm{vent})=318(-2506)-124(912)$$

On en déduit la force.

$$215F+318(-2506)-124(912)=0$$

$$F=\frac{318\times2506+124\times912}{215}\ \mathrm N$$

$$\boxed{F\simeq4{,}23\ \mathrm{kN}}$$

La tige exerce en A une force horizontale suivant **$+\vec x$**.

### Q1.17

#### Solution

La course requise est d’environ 240 mm pour 600 mm disponibles. L’effort requis dans la configuration extrême est d’environ 4 230 N pour une capacité de 6 500 N en poussée ou en traction. **Le vérin satisfait les deux critères de dimensionnement étudiés.**

## Sous-partie 4 — Gérer les stratégies de consommation et de production

### Q1.18

#### Solution

Le débit le plus défavorable de la plage imposée est le plus faible, soit 125 kbit·s⁻¹. Pour une trame de longueur maximale,

$$t_{\mathrm{trame}}=\frac{N_{\mathrm{bits}}}{D}$$

$$\boxed{t_{\mathrm{trame}}=1{,}024\ \mathrm{ms}}$$

### Q1.19

#### Solution

L’EMS diffuse une requête commune. Les 30 stations répondent successivement, soit 31 trames au total. En prenant la durée maximale calculée pour chacune,

$$\Delta t=(1+30)t_{\mathrm{trame}}$$

$$\boxed{\Delta t=31{,}744\ \mathrm{ms}}$$

### Q1.20

#### Solution

La droite en pointillés de la figure 21 passe par 80 % à l’origine et par 30 % à $t_{\mathrm{lim}}=7\ \mathrm{h}$. Si $t$ est en millisecondes et $s(t)$ désigne la valeur numérique du pourcentage de charge, alors

$$t_{\mathrm{lim}}=25\,200\,000\ \mathrm{ms}$$

$$\boxed{s(t)=80-\frac{50}{25\,200\,000}t}$$

Le délai de 31,744 ms ajoute une très faible décharge après l’instant auquel le taux atteint 30 %.

$$s(t_{\mathrm{lim}}+\Delta t)=30-\frac{50}{25\,200\,000}\times31{,}744$$

**Le taux de charge réel est d’environ 29,99994 %**, soit un écart d’environ $6{,}3\times10^{-5}$ point de pourcentage sous le seuil.

### Q1.21

#### Solution

Au retour de l’information, le taux de charge reste pratiquement égal à 30 %. **La latence calculée occasionne une décharge négligeable pour la batterie.** Même au débit minimal de l’étude, le temps de communication est très court devant les sept heures de décharge modélisée. **Le bus CAN est suffisamment rapide pour cette décision de l’EMS.**

### Q1.22

#### Solution

| Transition de la figure 22 | Condition |
| --- | --- |
| 1, du régime 1 au régime 2 | L’apport solaire devient inférieur au besoin de la propulsion. |
| 2, du régime 2 au régime 3 | La charge de la batterie passe sous 30 %. |
| 3, du régime 3 au régime 1 | La charge de la batterie dépasse 80 %. |

## Partie 2 — Sciences physiques

## Exercice A — Étude de la deuxième loi de Kepler

### Q1

#### Solution

**Le schéma a est correct.** Les aires balayées près du périhélie P et de l’aphélie A pendant la même durée $\Delta t$ doivent être égales. Comme le rayon Soleil-planète est plus court au périhélie, l’arc parcouru y est plus long. La vitesse y est donc plus grande, ce que représente la flèche de vitesse plus longue en P sur le schéma a.

### Q2

#### Solution

Au périhélie et à l’aphélie, la vitesse est perpendiculaire au segment Soleil-planète. Pour une durée suffisamment courte, l’aire balayée est celle du triangle rectangle de base $R$ et de hauteur $v\Delta t$ à l’approximation de l’énoncé.

$$\boxed{\mathcal A\simeq\frac{Rv\Delta t}{2}}$$

### Q3

#### Solution

On associe le rayon minimal du périhélie à la vitesse maximale et le rayon maximal de l’aphélie à la vitesse minimale. Pour $\Delta t=1\ \mathrm{s}$, les valeurs sont

$$\mathcal A_{\mathrm{T,P}}\simeq\frac{147\times10^6\times30{,}3}{2}\ \mathrm{km^2}$$

$$\mathcal A_{\mathrm{T,A}}\simeq\frac{152\times10^6\times29{,}3}{2}\ \mathrm{km^2}$$

**Les deux aires valent environ $2{,}23\times10^9\ \mathrm{km^2}$ à la précision des données.** Le tableau est compatible avec la deuxième loi de Kepler.

### Q4

#### Solution

Pour Mars, en utilisant les données du périhélie et la même durée d’une seconde,

$$\mathcal A_{\mathrm{M,P}}\simeq\frac{207\times10^6\times26{,}5}{2}\ \mathrm{km^2}$$

On obtient environ $2{,}74\times10^9\ \mathrm{km^2}$ au périhélie comme à l’aphélie, avec $249\times10^6\ \mathrm{km}$ et $22{,}0\ \mathrm{km\,s^{-1}}$ pour ce dernier calcul. **Mars balaie en une seconde une aire supérieure à celle de la Terre.** La loi des aires s’applique à chaque orbite.

### Q5

#### Solution

Dans le référentiel héliocentrique supposé galiléen, la force gravitationnelle exercée par le Soleil est centripète. L’accélération tangentielle est nulle et la composante normale de l’accélération vaut $v^2/R$. Pour une planète de masse $m$, la deuxième loi de Newton projetée vers le centre donne

$$m\frac{v^2}{R}=\frac{GM_Sm}{R^2}$$

$$\boxed{v=\sqrt{\frac{GM_S}{R}}}$$

### Q6

#### Solution

Sur un cercle, l’aire balayée est celle d’un secteur angulaire, avec un angle $\Delta\theta$ exprimé en radians.

$$\mathcal A=\frac12 R^2\Delta\theta$$

$$\Delta\theta=\frac{v\Delta t}{R}$$

En remplaçant $v$ par l’expression trouvée en Q5,

$$\boxed{\mathcal A=\frac{\Delta t}{2}\sqrt{GM_SR}}$$

### Q7

#### Solution

À durée fixée, l’aire est proportionnelle à $\sqrt R$, avec pour coefficient positif $\Delta t\sqrt{GM_S}/2$. **C’est le graphique a**, une droite croissante passant par l’origine.

## Exercice B — Autonomie et confort d’une voiture électrique

### Q1

#### Solution

À la vitesse fixée, les 40 kWh permettent de parcourir 242 km sans chauffage. L’énergie de propulsion est proportionnelle à la distance. Pour les 200 km parcourus avec chauffage, on retranche au stock initial la part consacrée à la propulsion.

$$E_{\mathrm{chauffage}}=E_{\max}\left(1-\frac{d_{\mathrm{avec}}}{d_{\mathrm{sans}}}\right)$$

$$\boxed{E_{\mathrm{chauffage}}\simeq6{,}9\ \mathrm{kWh}}$$

### Q2

#### Solution

Avec les hypothèses du modèle, toute l’énergie de chauffage augmente l’énergie interne de la masse d’air $\rho V$.

$$E_{\mathrm{chauffage}}=\rho Vc\,\Delta T$$

Avec $c=1{,}0\times10^3\ \mathrm{J\,kg^{-1}\,K^{-1}}$ et $1\ \mathrm{kWh}=3{,}6\times10^6\ \mathrm J$, on trouve

$$\Delta T=\frac{E_{\mathrm{chauffage}}}{\rho Vc}$$

$$\Delta T\simeq\frac{6{,}94\times3{,}6\times10^6}{1{,}3\times2{,}6\times1{,}0\times10^3}\ \mathrm K$$

$$\boxed{\Delta T\simeq7{,}4\times10^3\ \mathrm K}$$

Une telle augmentation est incompatible avec un habitacle chauffé. En réalité, de l’énergie s’échappe par les parois et le renouvellement d’air, et les matériaux de l’habitacle emmagasinent aussi une partie de la chaleur.

### Q3

#### Solution

Le transfert thermique spontané est dirigé **de l’air de l’habitacle à 20 °C vers l’air extérieur à 5 °C**. La flèche traverse donc la paroi du milieu chaud vers le milieu froid.

### Q4

#### Solution

**Le schéma B convient.** Quand la voiture roule, l’écoulement d’air extérieur favorise les échanges thermiques à la surface de la carrosserie par convection forcée. À températures intérieure et extérieure fixées, le flux sortant est plus grand qu’à l’arrêt.

### Q5

#### Solution

Dans l’équation différentielle donnée, $dT_{\mathrm{hab}}/dt$ a pour dimension une température divisée par un temps, et $T_{\mathrm{ext}}-T_{\mathrm{hab}}$ a la dimension d’une température. **$\tau$ a donc la dimension d’un temps.** C’est le temps caractéristique du refroidissement. Après une durée $\tau$, l’écart à la température extérieure est divisé par $e$.

**$\tau$ diminue lorsque la vitesse du véhicule augmente**, car les échanges thermiques avec l’extérieur sont plus rapides.

### Q6

#### Solution

À longue durée, le terme exponentiel tend vers zéro et l’air de l’habitacle se met à la température extérieure. À l’instant de la coupure du chauffage, l’exponentielle vaut 1.

$$\boxed{B=T_{\mathrm{ext}}}$$

$$T_i=A+B$$

$$\boxed{A=T_i-T_{\mathrm{ext}}}$$

### Q7

#### Solution

La température part de **20 °C** et tend vers **5 °C**. La pente, négative, se rapproche de zéro à mesure que l’écart avec l’extérieur diminue. À $t=\tau$, la température vaut

$$T_{\mathrm{hab}}(\tau)=T_{\mathrm{ext}}+\frac{T_i-T_{\mathrm{ext}}}{e}$$

$$T_{\mathrm{hab}}(\tau)\simeq10{,}5\,^{\circ}\mathrm C$$

Cette température est atteinte au bout d’environ **14 min** sur la courbe. À ce stade, il reste environ 37 % de l’écart de température initial.

## Exercice C — Enregistrement sonore en stéréophonie

### Q1

#### Solution

Sur la médiatrice, les deux enceintes identiques apportent chacune la même intensité sonore $I_1$. En l’absence d’interférences, les intensités s’ajoutent.

$$I_{1+2}=2I_1$$

En appliquant la définition du niveau sonore $L=10\log_{10}(I/I_0)$,

$$\boxed{L_{1+2}=L_1+10\log_{10}2}$$

**Le niveau augmente d’environ 3 dB.**

### Q2

#### Solution

Sur la médiatrice, les chemins depuis les deux enceintes ont même longueur. Les ondes, émises en phase et à la même fréquence, arrivent donc en phase. **Les interférences sont constructives.**

### Q3

#### Solution

Deux ondes de même fréquence émises en phase interfèrent destructivement lorsqu’elles arrivent en opposition de phase. En notant $\delta=|D_1-D_2|$ la différence de marche,

$$\boxed{\delta=\left(k+\frac12\right)\lambda}$$

Avec $\delta$ pris positif ou nul, on choisit $k$ entier positif ou nul. L’atténuation est totale si les amplitudes reçues sont égales.

### Q4

#### Solution

La différence de marche vaut $|3{,}34-3{,}00|\ \mathrm{m}$, soit $0{,}34\ \mathrm{m}$. Pour cette différence de marche fixée, la longueur d’onde $\lambda=2\delta/(2k+1)$ est maximale pour le plus petit entier admissible, $k=0$.

$$\lambda_1=2|D_1-D_2|$$

$$\boxed{\lambda_1=0{,}68\ \mathrm m}$$

### Q5

#### Solution

Avec $c=v_{\mathrm{son}}=340\ \mathrm{m\,s^{-1}}$, on utilise la relation $f=c/\lambda$ dans la condition d’interférence destructive.

$$f_k=\frac{(2k+1)c}{2\delta}$$

Ici, $c/(2\delta)$ vaut 500 Hz. Les quatre premières fréquences atténuées sont donc **500 Hz, 1 500 Hz, 2 500 Hz et 3 500 Hz**.

### Q6

#### Solution

En allant vers O, intersection de l’axe de déplacement et de la médiatrice, les deux distances aux enceintes se rapprochent. La différence de marche décroît. Pour une valeur fixée de $k$, la fréquence d’atténuation varie comme $1/\delta$. **Les fréquences perturbées augmentent et sortent progressivement du domaine audible.** En O, les deux chemins sont égaux et les composantes émises en phase interfèrent constructivement.

### Q7

#### Solution

Hors de la médiatrice, les composantes communes aux deux enceintes émises en phase arrivent avec un déphasage qui dépend de la fréquence. Certaines fréquences sont atténuées, d’autres renforcées. **Le spectre perçu et le timbre sont modifiés**, et l’effet change avec la position d’écoute. La restitution de la scène sonore peut donc varier quand l’auditeur se déplace.

## Bilan

L’étude d’Energy Observer associe un bilan d’énergie (Q1.2 à Q1.5), la validation d’un modèle par comparaison avec des mesures (Q1.7 à Q1.11) et la vérification d’un choix technique, mécanique (Q1.12 à Q1.17) ou informatique (Q1.18 à Q1.22). En physique, les calculs reposent sur la deuxième loi de Newton associée à la géométrie (exercice A), le bilan thermique et l’approche exponentielle de l’équilibre (exercice B), puis les différences de marche et le niveau sonore (exercice C).
