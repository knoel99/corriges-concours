# Bac technologique STI2D — Corrigé — bac STI2D 2I2D ITEC 2025 - Ferme éolienne 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6ef61cc312413396972b0b3b177d7c7c0a3fec11#diff-9bcfeff62184df09592b7650b379eb0909b726e9ef16057bb662c7a0168b42f2) |

## Présentation du sujet

L’épreuve de 2I2D du 18 juin 2025 porte sur un projet de ferme éolienne en Auvergne-Rhône-Alpes. Elle dure **4 heures** et comporte **45 questions** réparties en deux études indépendantes.

- **Partie commune** — 2 h 30, 12 points, Q1.1 à Q6.4. On compare deux implantations, puis on étudie la production, la rentabilité, la chaîne de puissance, la résistance du mât et la surveillance à distance.
- **Innovation technologique et éco-conception (ITEC)** — 1 h 30, 8 points, QA.1 à QC.4. On vérifie la vitesse du rotor, la course et l’effort du vérin de calage, puis la tenue de la liaison entre une pale et le moyeu.

Les tableaux et les consignes de tracé ci-dessous donnent les éléments à reporter sur les documents réponses DR1 à DR8 et DRS1 à DRS6.

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

### Q1.1

#### Solution

Sur le DR1, 1 cm représente 200 m. Le rayon correspondant à la distance minimale de 500 m vaut

$$
\begin{aligned}
r_{\text{plan}} &= \frac{d_{\min}}{200\,\mathrm{m/cm}}\\
&= \frac{500}{200}\,\mathrm{cm}\\
&= 2{,}5\,\mathrm{cm}.
\end{aligned}
$$

On trace un cercle de ce rayon autour de chaque centre E1 à E6 du projet 1, puis E1 à E5 du projet 2. Aucun symbole d’habitation ne se trouve à l’intérieur des disques. **Les deux implantations respectent la distance minimale.**

### Q1.2

#### Solution

Les deux lignes du DR2 reprennent dans l’ordre les critères C1.1 à C1.7 et C2.1 à C2.7 du DT1. Un effet favorable vaut $+1$ et un effet défavorable vaut $-1$.

| Projet | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | −1 | +1 | −1 | −1 | +1 | −1 | −1 | **−3** |
| 2 | +1 | +1 | +1 | +1 | +1 | +1 | +1 | **+7** |

Les deux projets évitent les zones à enjeu écologique et restent compatibles avec les activités agricoles. Le premier est défavorisé par l’effet barrière pour les oiseaux, l’emprise au sol, la proximité des milieux humides, l’impact visuel et la proximité de la vallée de la Mâtre. Son score est donc $2-5$, tandis que les sept critères sont favorables au second projet.

### Q1.3

#### Solution

**On retient le projet 2, à cinq éoliennes.** À conformité réglementaire égale, il obtient $+7$ contre $-3$. La largeur du parc passe de 1 600 à 1 100 m et une machine est décalée au nord. Cette disposition réduit l’effet barrière pour les oiseaux et l’impact visuel depuis le sud-est. Elle éloigne aussi les machines de la Mâtre.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

### Q2.1

#### Solution

Les cinq machines de 2,4 MW totalisent **12 MW**. Le DT2 donne un facteur de charge éolien $f_c$ de 22 % sur une année de 8 760 h.

$$
\begin{aligned}
E_{\text{nominale}} &= 5P_{\text{nom}}\,\Delta t\\
&= 5\times 2{,}4\times 365\times 24\,\mathrm{MWh}\\
&= 105\,120\,\mathrm{MWh}.
\end{aligned}
$$

$$
\begin{aligned}
E_{\text{produite}} &= f_c E_{\text{nominale}}\\
&= 0{,}22\times 105\,120\,\mathrm{MWh}\\
&= \boxed{23\,126{,}4\,\mathrm{MWh}}.
\end{aligned}
$$

### Q2.2

#### Solution

La consommation annuelle retenue par foyer, hors chauffage et production d’eau chaude sanitaire, est de 3 200 kWh, soit 3,2 MWh.

$$
\begin{aligned}
N_{\text{foyers}} &= \frac{E_{\text{produite}}}{E_{\text{foyer}}}\\
&= \frac{23\,126{,}4}{3{,}2}\\
&= \boxed{7\,227}.
\end{aligned}
$$

### Q2.3

#### Solution

Pour les usages retenus, les 7 000 foyers des communes voisines consomment chaque année $7\,000\times 3{,}2$ MWh, soit **22 400 MWh**. La production estimée dépasse cette consommation de **726,4 MWh**, l’équivalent de 227 foyers.

La ferme couvre donc l’équivalent de ces besoins sur l’année et augmente la part d’électricité renouvelable de la région. Elle peut ainsi réduire le recours aux énergies fossiles. La production variant avec le vent, ce bilan annuel ne garantit pas une alimentation autonome à chaque instant.

## Partie 3 — Ce projet est-il économiquement viable ?

### Q3.1

#### Solution

Le DT3 fixe l’investissement à 1 500 € par kW installé, les frais annuels à 3 % de cet investissement et le prix de vente à 100 € par MWh. Pour le DR3, on retient les **25 000 MWh par an** imposés par l’étude financière et une puissance installée de 12 000 kW.

On note $c$ le coût par kW et $P$ la puissance installée en kW. Le prix de vente $t$ s’applique à l’énergie annuelle $E$ exprimée en MWh.

| Poste pour le parc | Expression en k€ | Calcul en k€ | Montant |
|---|---|---:|---:|
| Investissement initial $I$ | $cP/1\,000$ | $1\,500\times 12\,000/1\,000$ | **18 000 k€** |
| Exploitation et maintenance annuelles $M$ | $0{,}03 I$ | $0{,}03\times 18\,000$ | **540 k€** |
| Recettes annuelles $R_a$ | $tE/1\,000$ | $100\times 25\,000/1\,000$ | **2 500 k€** |

La première année, investissement compris, les dépenses atteignent **18 540 k€**.

### Q3.2

#### Solution

Après $n$ années, les dépenses cumulées comprennent l’investissement et $n$ années de maintenance. Les recettes cumulées proviennent de $n$ années de vente. En k€, les deux droites du DR4 ont pour équations

$$
\begin{aligned}
D(n) &= I+Mn\\
&= 18\,000+540n\\
R(n) &= R_a n\\
&= 2\,500n.
\end{aligned}
$$

On place les points suivants et on les relie en respectant la légende.

| Année $n$ | 0 | 5 | 10 | 15 |
|---|---:|---:|---:|---:|
| **Recettes en trait plein** (k€) | 0 | 12 500 | 25 000 | 37 500 |
| **Dépenses en pointillés** (k€) | 18 000 | 20 700 | 23 400 | 26 100 |

### Q3.3

#### Solution

Au seuil de rentabilité, les recettes cumulées égalent les dépenses cumulées.

$$
\begin{aligned}
2\,500n_* &= 18\,000+540n_*\\
n_* &= \frac{18\,000}{2\,500-540}\\
&\approx \boxed{9{,}2\,\text{ans}}.
\end{aligned}
$$

Les recettes dépassent les dépenses **au cours de la dixième année**. Sur les 25 ans de fonctionnement prévus, le solde cumulé en k€ vaut

$$
\begin{aligned}
R(25)-D(25) &= (2\,500-540)\times 25-18\,000\\
&= 31\,000.
\end{aligned}
$$

**Le projet est rentable dans le modèle du DT3.**

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

### Q4.1

#### Solution

De l’entrée vers la sortie du DR5, on complète les trois étiquettes en traits pleins.

| Liaison | Forme d’énergie |
|---|---|
| Rotor → arbre principal | **Mécanique** de rotation |
| Multiplicateur → rotor de la génératrice | **Mécanique** de rotation |
| Stator de la génératrice → convertisseur | **Électrique** |

Le multiplicateur augmente la vitesse de rotation et diminue le couple transmis. La génératrice assure la conversion mécanique-électrique.

### Q4.2

#### Solution

En **A**, l’énergie cinétique du vent est une **énergie primaire**, disponible dans la nature. En **B**, l’électricité injectée sur le réseau est une **énergie secondaire**, issue de la conversion de l’énergie du vent.

### Q4.3

#### Solution

Sur le DR5, on suit en **rouge** le trajet principal de la puissance de A à B.

1. Vent → pales et moyeu du rotor → arbre principal.
2. Arbre principal → train épicycloïdal → train classique du multiplicateur.
3. Multiplicateur → rotor puis stator de la génératrice asynchrone → convertisseur → transformateur → réseau électrique.

En **vert**, on relie les deux mesures de position angulaire, celle des pales et celle de la nacelle, à l’unité de contrôle-commande. On colorie aussi les quatre liaisons d’information entre cette unité et le groupe hydraulique, le système de lubrification, le convertisseur et le transformateur.

### Q4.4

#### Solution

Sur le DR6, on trace la verticale d’abscisse $5{,}5\,\mathrm{m\,s^{-1}}$ jusqu’à la courbe, puis l’horizontale jusqu’à l’axe des puissances. La puissance du vent à l’entrée d’une machine vaut environ

$$
\boxed{P_v \approx 1\,000\,\mathrm{kW}}.
$$

### Q4.5

#### Solution

D’après le DT4, les cases grisées du DR5 reçoivent les rendements suivants.

| Bloc | Repère du DT4 | Rendement |
|---|---:|---:|
| Pales ($\eta_p$) | 17 | **0,80** |
| Multiplicateur ($\eta_m$) | 13 | **0,85** |
| Génératrice asynchrone ($\eta_g$) | 10 | **0,90** |
| Convertisseur ($\eta_c$) | 18 | **0,99** |
| Transformateur ($\eta_t$) | 21 | **0,95** |

### Q4.6

#### Solution

Les cinq rendements des blocs en série se multiplient.

$$
\begin{aligned}
\eta &= \eta_p\,\eta_m\,\eta_g\,\eta_c\,\eta_t\\
&= 0{,}80\times 0{,}85\times 0{,}90\times 0{,}99\times 0{,}95\\
&= 0{,}575586\\
&\approx \boxed{57{,}6\,\%}.
\end{aligned}
$$

Pour une puissance moyenne du vent de 1 MW, en retenant le rendement arrondi à 0,576, une éolienne produit en un an

$$
\begin{aligned}
E_1 &= \eta P_v\,\Delta t\\
&\approx 0{,}576\times 1\times 8\,760\,\mathrm{MWh}\\
&\approx \boxed{5\,046\,\mathrm{MWh}}.
\end{aligned}
$$

### Q4.7

#### Solution

En reprenant la production unitaire arrondie de Q4.6, on obtient pour les cinq machines

$$
\begin{aligned}
E_{\text{parc}} &= 5E_1\\
&\approx 5\times 5\,046\,\mathrm{MWh}\\
&\approx \boxed{25\,230\,\mathrm{MWh}}.
\end{aligned}
$$

L’écart relatif aux 25 000 MWh prévus est de $230/25\,000$, soit **0,92 %**. L’estimation du bureau d’études est donc cohérente avec le modèle de la chaîne de puissance.

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

### Q5.1

#### Solution

Les forces horizontales du vent sur le rotor et sur le mât créent un moment par rapport au pied encastré. Le mât se courbe sous l’action de ces efforts transversaux. La sollicitation étudiée est la **flexion**.

### Q5.2

#### Solution

Sur le DR7, on entoure la **zone 1, au pied du mât**. C’est dans cette zone que la simulation indique les contraintes les plus fortes. Le bras de levier des actions du vent par rapport à la section étudiée y est maximal.

### Q5.3

#### Solution

La limite élastique et la contrainte maximale sont exprimées en pascals. Leur rapport est sans unité.

$$
\begin{aligned}
s &= \frac{R_e}{\sigma_{\max}}\\
&= \frac{6{,}204\times10^8}{7{,}056\times10^7}\\
&\approx \boxed{8{,}8}.
\end{aligned}
$$

### Q5.4

#### Solution

Le coefficient obtenu, 8,8, dépasse le minimum de 3. **Le mât est correctement dimensionné pour la flexion due au vent dans le cas étudié.**

### Q5.5

#### Solution

Deux modifications permettraient de réduire la quantité d’acier.

- **Diminuer l’épaisseur de paroi** dans les zones les moins contraintes.
- **Réduire progressivement le diamètre vers le sommet** en conservant une base plus large dans la zone la plus sollicitée.

Chaque modification change la résistance en flexion. Une nouvelle simulation doit confirmer que le coefficient de sécurité reste au moins égal à 3.

### Q5.6

#### Solution

Le volume d’acier économisé par mât est de $34{,}7-27{,}78$ m³, soit **6,92 m³**. Le cylindre creux sert de référence pour calculer la réduction relative.

$$
\begin{aligned}
g_V &= \frac{V_{\text{cyl}}-V_{\text{con}}}{V_{\text{cyl}}}\\
&= \frac{6{,}92}{34{,}7}\\
&\approx 0{,}1994\\
&\approx \boxed{19{,}94\,\%}.
\end{aligned}
$$

La forme conique économise **environ 20 % d’acier**. Le gain concerne le **pilier environnemental** par la réduction des matières premières à extraire et le **pilier économique** par la baisse du coût d’achat de l’acier, à prix unitaire égal.

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

### Q6.1

#### Solution

Avec le masque **255.255.255.0**, les trois premiers octets du réseau local du DR8 sont 210.119.73. Le routeur côté LAN occupe l’adresse 210.119.73.1 et le serveur l’adresse 210.119.73.5. Une attribution possible est la suivante.

| Éolienne | Adresse IPv4 proposée |
|---|---|
| E1 | 210.119.73.11 |
| E2 | 210.119.73.12 |
| E3 | 210.119.73.13 |
| E4 | 210.119.73.14 |
| E5 | 210.119.73.15 |

### Q6.2

#### Solution

Les huit bits du dernier octet offrent 256 combinaisons. On réserve 210.119.73.0 pour le réseau et 210.119.73.255 pour la diffusion. Cinq éoliennes, le serveur et l’interface locale du routeur utilisent sept adresses.

$$
\begin{aligned}
N_{\text{libres}} &= 2^8-2-(5+1+1)\\
&= \boxed{247}.
\end{aligned}
$$

Il reste **247 adresses disponibles sur ce site**.

### Q6.3

#### Solution

Les bits à 1 ont pour poids 64, 32, 8 et 1.

$$
\begin{aligned}
(01101001)_2 &= 2^6+2^5+2^3+2^0\\
&= (105)_{10}.
\end{aligned}
$$

La valeur codée vaut dix fois la fréquence réelle exprimée en tours par minute.

$$
\begin{aligned}
N_{\text{réel}} &= \frac{105}{10}\,\mathrm{tr\,min^{-1}}\\
&= \boxed{10{,}5\,\mathrm{tr\,min^{-1}}}.
\end{aligned}
$$

### Q6.4

#### Solution

Les 20 sites de cinq machines regroupent **100 éoliennes**. Chaque réseau local dispose de suffisamment d’adresses pour ses cinq machines et son serveur. Les routeurs permettent au centre de surveillance de communiquer avec les différents sites.

Un octet non signé code les entiers de 0 à 255. Au pas de 0,1 tour par minute, il représente des vitesses jusqu’à 25,5 tours par minute. La vitesse maximale de 13,2 tours par minute donne le code $10\times 13{,}2$, soit **132**, inférieur à 255. **La surveillance des vingt parcs est possible et le codage couvre la plage demandée avec la résolution requise.**

## Partie A — La vitesse de rotation du rotor est-elle conforme aux données du bureau d’études ?

### QA.1

#### Solution

- **Résistance mécanique.** L’effort centrifuge croît avec le carré de la vitesse angulaire. Une rotation excessive sollicite fortement la pale et sa fixation, avec un risque de fissuration ou de rupture.
- **Acoustique.** La vitesse élevée du bout de pale augmente le bruit aérodynamique et les nuisances sonores pour les riverains.

### QA.2

#### Solution

Le DTS1 donne un vent nominal de $11\,\mathrm{m\,s^{-1}}$. Sur le DRS1, la verticale passant par 11 atteint le début du palier à **2 400 kW**, soit **2,4 MW**. Il s’agit bien de la puissance électrique maximale.

À ce point, le rotor tourne à 13,2 tours par minute. Un tour correspond à $2\pi$ radians et une minute à 60 secondes.

$$
\begin{aligned}
\omega_{\max} &= \frac{2\pi N_{\max}}{60}\\
&= \frac{2\pi\times 13{,}2}{60}\,\mathrm{rad\,s^{-1}}\\
&\approx \boxed{1{,}38\,\mathrm{rad\,s^{-1}}}.
\end{aligned}
$$

### QA.3

#### Solution

Le rotor est en **rotation autour d’un axe fixe par rapport à la nacelle**, passant par O et perpendiculaire au plan du DRS2. La trajectoire du point M en bout de pale est un **cercle de centre O**. Son rayon vaut la moitié du diamètre du rotor donné dans le DTS1.

$$
\begin{aligned}
OM &= \frac{D_{\text{rotor}}}{2}\\
&= \frac{116{,}8}{2}\,\mathrm{m}\\
&= \boxed{58{,}4\,\mathrm{m}}.
\end{aligned}
$$

### QA.4

#### Solution

Avec la vitesse angulaire arrondie de QA.2, la vitesse tangentielle maximale en M vaut

$$
\begin{aligned}
V_t &= OM\,\omega_{\max}\\
&\approx 58{,}4\times 1{,}38\,\mathrm{m\,s^{-1}}\\
&\approx \boxed{80{,}6\,\mathrm{m\,s^{-1}}}.
\end{aligned}
$$

Sur le DRS2, M est au sommet du cercle et le rotor tourne dans le sens horaire. On trace en M une flèche **horizontale vers la droite**, perpendiculaire à $OM$, de longueur $80{,}6/20$ cm, soit **4,03 cm**.

$$
\begin{aligned}
V_t &\approx 80{,}6\times 3{,}6\,\mathrm{km\,h^{-1}}\\
&\approx \boxed{290\,\mathrm{km\,h^{-1}}}.
\end{aligned}
$$

### QA.5

#### Solution

Le DTS1 fixe la vitesse de coupure à $20\,\mathrm{m\,s^{-1}}$, soit $72\,\mathrm{km\,h^{-1}}$. Pour la vitesse en bout de pale imposée de 290 km/h, le rapport des vitesses, ou TSR, vaut

$$
\begin{aligned}
\lambda &= \frac{V_t}{V_{\text{vent}}}\\
&= \frac{290}{20\times 3{,}6}\\
&\approx \boxed{4{,}03}.
\end{aligned}
$$

### QA.6

#### Solution

La vitesse en bout de pale, proche de 290 km/h, reste inférieure au plafond de 300 km/h. Le rapport des vitesses dépasse 3, ce qui classe l’éolienne parmi les machines **rapides**. **Les deux exigences du bureau d’études sont satisfaites.**

## Partie B — Les composants hydrauliques du dispositif de calage sont-ils correctement dimensionnés ?

**Comment garantir une plage de réglage de 90° ?**

### QB.1

#### Solution

| Situation du DTS1 | Vitesse du vent | Calage de la pale |
|---|---:|---|
| Démarrage | $3\,\mathrm{m\,s^{-1}}$ | **0°** pour favoriser la mise en rotation |
| Coupure | $20\,\mathrm{m\,s^{-1}}$ | **90° au minimum** pour la mise en drapeau et l’arrêt du rotor |

### QB.2

#### Solution

Le schéma cinématique DTS2 donne les quatre arêtes du graphe des liaisons du DRS3.

| Solides reliés | Liaison | Point | Direction d’axe |
|---|---|:---:|:---:|
| Moyeu 16 et corps de vérin 19a | Pivot | A | $\vec z_0$ |
| Corps 19a et tige 19b | Pivot glissant | B | $\vec x_1$ |
| Tige 19b et pale 17 | Pivot | D | $\vec z_0$ |
| Pale 17 et moyeu 16 | Pivot | C | $\vec z_0$ |

Les **trois pivots** ont des axes parallèles. Le **pivot glissant** autorise la translation de la tige suivant l’axe du vérin ainsi que sa rotation autour de cet axe.

### QB.3

#### Solution

A et C sont fixes dans le repère du moyeu. Sur le DRS4, on construit la position à 90° en deux temps.

1. On fait tourner $[CD]$ d’un quart de tour autour de C dans le sens antihoraire indiqué. **D′** est l’intersection de la demi-droite de calage à 90° et du cercle de centre C et de rayon $CD$. Il se situe au-dessus et à gauche de C.
2. On trace la droite $(AD')$, nouvel axe du vérin. Le point B repère le guidage sur le corps de vérin, qui pivote autour de A. On trace un arc de cercle de centre A et de rayon $AB$. Son intersection avec le segment $[AD']$ donne **B′, entre A et D′**.

La construction conserve $CD'=CD$ et $AB'=AB$. La longueur de tige apparente diminue de $BD$ à $B'D'$.

### QB.4

#### Solution

Sur le DRS4, la tige apparente mesure environ 7,2 cm en position sortie ($BD$) et 2,6 cm en position rentrée ($B'D'$). La différence vaut 4,6 cm sur le plan. Un centimètre sur le plan représentant 20 cm réels, la course nécessaire est

$$
\begin{aligned}
c_{\min} &= 20\,(BD-B'D')_{\text{plan}}\\
&\approx 20\times(7{,}2-2{,}6)\,\mathrm{cm}\\
&\approx 92\,\mathrm{cm}\\
&\approx \boxed{920\,\mathrm{mm}}.
\end{aligned}
$$

### QB.5

#### Solution

Le champ 06 du DTS3 donne la course du vérin **CD H2 MT4/100/70/950**. Il dispose de **950 mm**, soit 30 mm de plus que les 920 mm nécessaires. **La plage de réglage de 90° est accessible.**

## Partie B (suite) — L’effort du vérin est-il suffisant pour régler la position de la pale ?

### QB.6

#### Solution

La conduite 1 amène l’huile de la pompe au distributeur et la conduite 4 assure le retour du distributeur au réservoir. Le distributeur inverse les rôles des conduites 2 et 3. Les flèches à reporter sur le DRS5 sont les suivantes.

| Conduite | Position 1 | Position 2 |
|---|---|---|
| 1 | ↑ De la pompe au distributeur | ↑ De la pompe au distributeur |
| 2 | ↑ Vers la chambre côté fond | ↓ De la chambre côté fond au distributeur |
| 3 | ↓ De la chambre côté tige au distributeur | ↑ Vers la chambre côté tige |
| 4 | → Vers le réservoir | → Vers le réservoir |
| Case à cocher | **La tige sort** | **La tige rentre** |

En position 1, l’huile arrive côté fond par les conduites 1 puis 2 et revient par 3 puis 4. En position 2, elle arrive côté tige par 1 puis 3 et revient par 2 puis 4.

### QB.7

#### Solution

Les champs 04 et 05 de la référence donnent un **diamètre de piston de 100 mm** et un **diamètre de tige de 70 mm**. On les note respectivement $D$ et $d$.

En sortie de tige, la pression s’exerce sur le disque entier.

$$
\begin{aligned}
S_1 &= \frac{\pi D^2}{4}\\
&= \frac{\pi\times100^2}{4}\,\mathrm{mm^2}\\
&\approx \boxed{7\,854\,\mathrm{mm^2}}.
\end{aligned}
$$

En rentrée, la tige occupe une partie de la face du piston. La surface utile est une couronne.

$$
\begin{aligned}
S_2 &= \frac{\pi(D^2-d^2)}{4}\\
&= \frac{\pi(100^2-70^2)}{4}\,\mathrm{mm^2}\\
&= 1\,275\pi\,\mathrm{mm^2}\\
&\approx \boxed{4\,005{,}5\,\mathrm{mm^2}}.
\end{aligned}
$$

### QB.8

#### Solution

La pression de 250 bar correspond à 25 MPa, soit $25\,\mathrm{N\,mm^{-2}}$. En négligeant les frottements et la pression de retour, l’effort disponible en rentrée vaut

$$
\begin{aligned}
F_2 &= pS_2\\
&= 25\times1\,275\pi\,\mathrm{N}\\
&\approx 100\,138\,\mathrm{N}\\
&\approx \boxed{100{,}1\,\mathrm{kN}}.
\end{aligned}
$$

À pression identique, $S_1>S_2$ entraîne $F_1>F_2$. La rentrée est donc le cas le moins favorable pour l’effort disponible. **L’effort de rentrée dépasse déjà le minimum de 80 kN retenu dans le corrigé fourni.** Cela suffit pour vérifier la capacité à fournir cet effort dans les deux sens.

### QB.9

#### Solution

**Le vérin convient pour la course et l’effort de rentrée étudiés.** Sa course de 950 mm dépasse les 920 mm requis. En rentrée, l’effort de 100,1 kN dépasse les 80 kN de référence tout en restant sous la limite de 110 kN.

Le plafond de 110 kN fixé par l’énoncé concerne aussi la sortie de tige. À la pleine pression de 250 bar, la poussée théorique vaut

$$
\begin{aligned}
F_1 &= pS_1\\
&= 25\times2\,500\pi\,\mathrm{N}\\
&\approx 196\,\mathrm{kN}.
\end{aligned}
$$

La poussée théorique dépasse donc 110 kN. **Le choix du vérin pour les deux sens exige que l’effort en sortie soit limité à 110 kN.** Le schéma ne précise pas si cette limitation est assurée.

## Partie C — La liaison moyeu/pale résiste-t-elle à l’effort axial ?

### QC.1

#### Solution

D’après le DTS1, une pale a une masse de 8,3 tonnes, soit 8 300 kg. Son poids vaut

$$
\begin{aligned}
P &= mg\\
&= 8\,300\times 9{,}81\,\mathrm{N}\\
&= \boxed{81\,423\,\mathrm{N}}.
\end{aligned}
$$

Sur les deux vues du DRS6, on trace **en vert, depuis G, une flèche verticale vers le bas**. À l’échelle de 40 000 N par centimètre, sa longueur est de $81\,423/40\,000$ cm, soit **2,04 cm**.

### QC.2

#### Solution

Le centre de gravité G décrit un cercle de rayon $OG$ égal à 15,4 m. Avec la vitesse angulaire de QA.2 arrondie à $1{,}38\,\mathrm{rad\,s^{-1}}$, on obtient

$$
\begin{aligned}
F_{\text{cent}} &= m\,OG\,\omega_{\max}^2\\
&\approx 8\,300\times15{,}4\times1{,}38^2\,\mathrm{N}\\
&\approx \boxed{243\,420\,\mathrm{N}}.
\end{aligned}
$$

Sur le DRS6, la flèche rouge part de G et s’éloigne du centre O suivant l’axe de la pale. Elle pointe **vers le bas en position basse et vers le haut en position haute**. Sa longueur est de $243\,420/40\,000$ cm, soit **6,09 cm**.

### QC.3

#### Solution

Dans le modèle de l’énoncé, l’effort du moyeu sur la pale équilibre le poids et la force centrifuge.

$$
\vec E_{\text{moyeu/pale}} = -\left(\vec P+\vec F_{\text{cent}}\right).
$$

En position haute, les deux forces sont opposées. En position basse, elles ont même sens et s’ajoutent.

$$
\begin{aligned}
E_{\text{haut}} &= F_{\text{cent}}-P\\
&\approx 161\,997\,\mathrm{N}\\
E_{\text{bas}} &= F_{\text{cent}}+P\\
&\approx 243\,420\,\mathrm{N}+81\,423\,\mathrm{N}\\
&\approx \boxed{324\,843\,\mathrm{N}}.
\end{aligned}
$$

**La position basse est la plus sollicitée.** L’axe $\vec x$ pointe alors vers le bas. L’action du moyeu sur la pale s’écrit

$$
\boxed{\vec E_{\text{moyeu/pale}}\approx -324\,843\,\mathrm{N}\,\vec x}.
$$

On trace sur la vue de gauche du DRS6 une flèche **bleue, appliquée en E, verticale vers le haut**, de longueur $324\,843/40\,000$ cm, soit **8,12 cm**.

### QC.4

#### Solution

L’effort axial maximal, environ 324,8 kN, reste inférieur à la limite de 1 000 kN. Le coefficient de sécurité vaut

$$
\begin{aligned}
s &= \frac{E_{\text{limite}}}{E_{\max}}\\
&\approx \frac{1\,000}{324{,}843}\\
&\approx \boxed{3{,}08}.
\end{aligned}
$$

**La liaison résiste à l’effort axial étudié**, avec un coefficient de sécurité voisin de 3.

## Bilan

Le projet à cinq éoliennes de 2,4 MW respecte la contrainte d’implantation et obtient le meilleur bilan d’impact. La production estimée par le facteur de charge équivaut à la consommation annuelle de **7 227 foyers** hors chauffage et eau chaude sanitaire. Avec l’hypothèse de vente de 25 000 MWh par an, l’investissement est récupéré en **9,2 ans**.

Le mât satisfait au critère de flexion. Le profil conique économise **environ 20 % d’acier**. Le réseau et le codage permettent la surveillance prévue. Le rotor est de type rapide et respecte la limite de 300 km/h. Le vérin assure la course de 920 mm et l’effort en rentrée. Sa validation pour les deux sens dépend de la limitation de l’effort en sortie. La liaison moyeu/pale est la plus sollicitée en position basse et respecte la limite de 1 000 kN.
