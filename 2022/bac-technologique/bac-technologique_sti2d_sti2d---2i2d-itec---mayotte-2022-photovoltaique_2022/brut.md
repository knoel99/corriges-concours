# Bac technologique STI2D — 2I2D ITEC, Mayotte 2022 — Centrale photovoltaïque de Porette de Nérone · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9abd7d240991a5c047e7d4b30b3eeaea5ee0f10a#diff-c7f73898ff1cccee985816ee41ff0b0ffcb0710efb873161acbc77f37cbf3206) |

## Présentation du sujet

L’épreuve de quatre heures étudie la centrale photovoltaïque de Porette de Nérone, située en Corse. La partie commune (12 points, 2 h 30 indicatives) traite de l’implantation, de l’orientation des panneaux, de la répartition des blocs et de la production électrique, avec un choix entre l’ancrage des portiques (partie 4) et la mesure du vent (partie 5). Les deux options sont corrigées ici.

La partie spécifique ITEC (8 points, 1 h 30 indicative) vérifie la motorisation du système de suivi, la résistance des poteaux et le choix du matériau.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

### Q1.1

#### Solution

Trois critères du DT1 favorisent l’implantation.

- **Un ensoleillement élevé** dans le climat méditerranéen de la Corse. La carte situe l’île dans la classe de production de 1 200 à 1 400 kWh par kWc et par an.
- **Un terrain de plaine peu pentu**, le critère de sélection étant une pente inférieure à 6°.
- **Un poste source à moins de 5 km**, ce qui réduit la longueur du raccordement électrique.

### Q1.2

#### Solution

La tonne équivalent pétrole (tep) est une unité d’énergie. Elle permet de comparer la production de la centrale à l’énergie qu’aurait fournie une quantité de pétrole et de mettre sur la même base des productions de sources différentes. Si $e_{\mathrm{tep}}$ vaut 11,63 MWh par tep, le nombre annuel de tep est donné par

$$N_{\mathrm{tep}}=\frac{E_{\mathrm{ann}}}{e_{\mathrm{tep}}}$$

Pour une production d’environ 5 700 MWh par an, on obtient

$$\boxed{N_{\mathrm{tep}}\approx 490\ \mathrm{tep/an}}$$

### Q1.3

#### Solution

On multiplie la productivité maximale $p_2$ des biocarburants de deuxième génération par la surface $S$ du terrain.

$$E_2=S\,p_2$$

$$E_2=7{,}8\times 7{,}5\ \mathrm{tep/an}$$

$$\boxed{E_2=58{,}5\ \mathrm{tep/an}\ \text{au maximum}}$$

### Q1.4

#### Solution

Le nombre d’habitants équivalents est le rapport de l’énergie produite à la consommation annuelle moyenne $e_{\mathrm{hab}}$ d’un habitant. La production de 5 700 MWh correspond à 5 700 000 kWh par an.

$$N_{\mathrm{hab}}=\frac{E_{\mathrm{ann}}}{e_{\mathrm{hab}}}$$

$$N_{\mathrm{hab}}\approx\frac{5\,700\,000}{2\,300}$$

**La centrale couvre l’équivalent de la consommation annuelle d’environ 2 480 habitants**, soit environ 520 de plus que les 1 957 habitants d’Aléria.

### Q1.5

#### Solution

Le prix de rachat $p$ s’applique à l’énergie moyenne annuelle de 5 680 000 kWh.

$$R_{\mathrm{an}}=p\,E_{\mathrm{ann}}$$

$$R_{\mathrm{an}}=0{,}15\times 5\,680\,000\ \text{euros}$$

Chaque dépense récurrente et chaque recette annuelle est multipliée par vingt pour remplir les colonnes correspondantes du DR1.

| Poste du DR1 | Investissement | Dépenses annuelles | Dépenses sur 20 ans | Recettes annuelles | Recettes sur 20 ans |
| --- | ---: | ---: | ---: | ---: | ---: |
| Construction de la centrale | 11 800 000 € | — | — | — | — |
| Compensation financière | 110 000 € | — | — | — | — |
| Enfouissement de la ligne | 390 000 € | — | — | — | — |
| Taxe locale | — | 106 500 € | 2 130 000 € | — | — |
| Maintenance | — | 83 500 € | 1 670 000 € | — | — |
| Rachat EDF | — | — | — | 852 000 € | 17 040 000 € |
| **Total** | **12 300 000 €** | **190 000 €** | **3 800 000 €** | **852 000 €** | **17 040 000 €** |

### Q1.6

#### Solution

Le gain est la différence entre les recettes et l’ensemble des coûts sur vingt ans.

$$G_{20}=R_{20}-D_{20}-I_0$$

$$G_{20}=(17\,040\,000-3\,800\,000-12\,300\,000)\ \text{euros}$$

$$\boxed{G_{20}=940\,000\ \text{euros}}$$

Au rythme annuel moyen de l’étude, le délai de remboursement de l’investissement est

$$t_{\mathrm{amort}}=\frac{I_0}{R_{\mathrm{an}}-D_{\mathrm{an}}}$$

$$t_{\mathrm{amort}}\approx 18{,}6\ \mathrm{ans}$$

**L’investissement est amorti avant la fin des vingt ans de rachat garanti.**

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

### Q2.1

#### Solution

Sur le DR2, **relier le repère 9 h au point A**, situé au bord haut du panneau 1. Prolonger la droite au-delà de A vers le panneau 2, dans le sens est-ouest de propagation de la lumière.

### Q2.2

#### Solution

Le rayon issu du repère 9 h et passant par A coupe le panneau 2 en un point $I$. Le rayon passant par le bord bas du panneau 1 passe sous le panneau 2. **La zone à hachurer sur le panneau 2 s’étend de $I$ à son bord bas**, et le segment de son bord haut à $I$ reste éclairé.

La largeur des rangées étant constante, le rapport des surfaces est celui des longueurs mesurées le long du panneau.

$$\frac{S_{\mathrm{ecl}}}{S_{\mathrm{tot}}}=\frac{\ell_{\mathrm{ecl}}}{\ell_{\mathrm{tot}}}$$

Le tracé laisse **environ 38 % de la surface éclairée et 62 % dans l’ombre**. L’ombrage réduit la production des modules touchés.

### Q2.3

#### Solution

Tracer la droite passant par A et par le bord bas du panneau 2. Quand le Soleil est dans ce prolongement, le rayon limite rase le bord bas et toute la surface du panneau 2 est éclairée. La droite coupe la trajectoire apparente du Soleil **au voisinage du repère 10 h**.

### Q2.4

#### Solution

Pour chaque inclinaison essayée sur le DR3, relier le repère 9 h au bord haut du panneau 1 dans cette position et prolonger le rayon vers le panneau 2 réglé au même angle. À **environ $-20^\circ$**, le rayon rase le bord bas du panneau 2 à la précision du dessin. C’est l’inclinaison limite lue parmi les positions repérées. La position à $-10^\circ$ laisse aussi le panneau éclairé, avec davantage de marge.

### Q2.5

#### Solution

Sur le créneau matinal représenté, le **backtracking** réduit l’inclinaison pour supprimer l’ombre portée **de 9 h à environ 10 h**. À cette heure, l’ombre disparaît même à $-45^\circ$ (Q2.3). Le **tracking** peut donc reprendre **vers 10 h** pour le reste de la matinée et se poursuivre jusqu’au dernier repère du DR3, **14 h**. Le système oriente les panneaux aussi perpendiculairement que possible aux rayons, dans la limite de $\pm45^\circ$.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

### Q3.1

#### Solution

Le nombre de panneaux par bloc est le produit du nombre de lignes et du nombre de panneaux par ligne.

$$n_{\mathrm{p/bloc}}=n_{\mathrm{lignes}}\,n_{\mathrm{p/ligne}}$$

$$\boxed{n_{\mathrm{p/bloc}}=117}$$

Chaque bloc comporte neuf lignes de treize panneaux.

### Q3.2

#### Solution

La surface d’un bloc est donnée par

$$S_{\mathrm{bloc}}=L_{\mathrm{bloc}}\,l_{\mathrm{bloc}}$$

Avec 50 m et 15 m pour dimensions, on obtient

$$\boxed{S_{\mathrm{bloc}}=750\ \mathrm{m^2}}$$

Le quotient des surfaces donne le nombre théorique de blocs.

$$n_{\mathrm{th}}=\frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}}$$

$$n_{\mathrm{th}}=\frac{78\,000}{750}$$

**La limite théorique est de 104 blocs.**

### Q3.3

#### Solution

Sur le DR4, la bande 1 offre une longueur utile de 510 m après retrait des deux passages latéraux de 10 m de la longueur cotée de 530 m. Le bord oblique retranche ensuite 55 m par bande, en prenant la limite la plus contraignante sur ses 50 m de largeur. La bande 4 perd en plus 180 m du côté droit d’après la cote du plan.

Les blocs sont orientés comme le bloc 001. Leur dimension le long de chaque bande est de 15 m. On place dans chaque bande la partie entière de la longueur utile divisée par 15 m.

| Bande | Longueur utile | Blocs entiers |
| --- | ---: | ---: |
| 1 | 510 m | 34 |
| 2 | 455 m | 30 |
| 3 | 400 m | 26 |
| 4 | 165 m | 11 |
| **Total** | | **101** |

### Q3.4

#### Solution

Le nombre total de panneaux est le produit du nombre de blocs implantés et du nombre de panneaux par bloc.

$$n_{\mathrm{p,tot}}=n_{\mathrm{blocs}}\,n_{\mathrm{p/bloc}}$$

$$\boxed{n_{\mathrm{p,tot}}=11\,817}$$

On retrouve ainsi, avec 101 blocs de 117 panneaux, **les 11 817 modules du DT2**.

## Partie 4 — Comment assurer l’ancrage des portiques en cas de vent extrême ?

### Q4.1

#### Solution

Les treize actions aérodynamiques de même direction et de même sens s’additionnent.

$$F_p=n_{\mathrm{p/ligne}}F_a$$

$$\boxed{F_p=13\ \mathrm{kN}}$$

### Q4.2

#### Solution

Le poteau intermédiaire reprend la moitié de la charge du portique.

$$F_{\mathrm{am}}=\frac{F_p}{2}$$

$$\boxed{F_{\mathrm{am}}=6{,}5\ \mathrm{kN}}$$

Avec l’inclinaison de 45°, les intensités des composantes sont

$$F_t=F_{\mathrm{am}}\cos 45^\circ$$

$$F_v=F_{\mathrm{am}}\sin 45^\circ$$

**Les deux intensités valent environ 4,60 kN.** Sur le schéma, $\vec F_t$ est dirigée suivant $+\vec x$ et $\vec F_v$ suivant $-\vec y$.

### Q4.3

#### Solution

Pour un vent de face, la composante verticale est dirigée **vers le bas** et comprime le poteau. Pour un vent arrière, le sens de la résultante aérodynamique s’inverse. La composante verticale est alors dirigée **vers le haut**, ce qui sollicite le poteau et son ancrage à l’arrachement.

### Q4.4

#### Solution

La droite d’action de $\vec F_t$ est horizontale et passe par O. Sa distance à E, le bras de levier, vaut donc $OE=1{,}5\ \mathrm{m}$. En poussant le sommet du poteau vers la droite, la force tend à le faire tourner autour de E dans le sens horaire, compté négativement.

$$M_{E,z}=-OE\,F_t$$

$$\boxed{M_{E,z}\approx-6{,}9\ \mathrm{kN\cdot m}}$$

Le moment a une intensité de **6,9 kN·m**. Le sol doit exercer un moment opposé sur la partie enterrée.

### Q4.5

#### Solution

**L’enfoncement de 1,5 m** permet au sol de reprendre l’effort horizontal et de s’opposer au basculement du poteau. Il permet aussi de mobiliser une résistance à l’arrachement lorsque la composante verticale est dirigée vers le haut.

## Partie 5 — Comment mesurer la vitesse du vent pour piloter le tracker ?

### Q5.1

#### Solution

La vitesse de déclenchement doit être lue en mètres par seconde sur le DR5.

$$v=\frac{90}{3{,}6}\ \mathrm{m\cdot s^{-1}}$$

À l’abscisse de 25 m·s⁻¹, la droite du DR5 donne **une tension de 5,0 V**.

### Q5.2

#### Solution

Les 256 codes sur huit bits vont de 0 à 255. Les deux codes extrêmes étant associés à 0 V et à 10 V, la plage contient 255 intervalles.

$$q=\frac{U_{\max}-U_{\min}}{2^8-1}$$

$$\boxed{q\approx39{,}2\ \mathrm{mV}}$$

### Q5.3

#### Solution

Le DR5 associe 10 V à 50 m·s⁻¹. La sensibilité $k$ de l’anémomètre vaut donc 0,20 V par m·s⁻¹. Un pas de tension $q$ représente un pas de vitesse

$$\Delta v=\frac{q}{k}$$

$$\Delta v\approx0{,}196\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{\Delta v\approx0{,}71\ \mathrm{km\cdot h^{-1}}}$$

Même avec une erreur de conversion d’un pas entier, l’écart reste inférieur à 3 km·h⁻¹. **La résolution du convertisseur est suffisante.**

### Q5.4

#### Solution

Le masque 255.255.255.0 fixe 24 bits pour le réseau et laisse 8 bits pour l’hôte. On retranche l’adresse de réseau et celle de diffusion aux 256 valeurs du dernier octet.

$$n_{\mathrm{hotes}}=2^8-2$$

$$\boxed{n_{\mathrm{hotes}}=254}$$

### Q5.5

#### Solution

L’application du masque 255.255.255.0 aux deux adresses donne le même résultat.

| Équipement | Adresse IP | Adresse réseau |
| --- | --- | --- |
| Station météo 1 | 192.168.200.201 | 192.168.200.0 |
| Contrôleur principal | 192.168.200.100 | 192.168.200.0 |

**Les deux équipements sont sur le même sous-réseau et peuvent communiquer directement sur le LAN.**

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

### Q6.1

#### Solution

Le DT2 indique 11 817 modules, six onduleurs et trois postes de transformation. Les modules produisent du courant continu. Les onduleurs le convertissent en courant alternatif, dont les transformateurs élèvent ensuite la tension. Le DR6 se complète ainsi.

| Éléments | Nombre | Entrée | Sortie |
| --- | ---: | --- | --- |
| Modules photovoltaïques | 11 817 | Rayonnement solaire | DC |
| Onduleurs | 6 | DC | AC |
| Transformateurs | 3 | AC | AC |

### Q6.2

#### Solution

Le module du DT3 mesure **1 559 mm × 1 046 mm**, pour une épaisseur de 46 mm. La surface exposée est le produit de ses deux dimensions de face.

$$S_{\mathrm{PV}}=L\,l$$

$$S_{\mathrm{PV}}=1{,}559\times1{,}046\ \mathrm{m^2}$$

$$\boxed{S_{\mathrm{PV}}\approx1{,}63\ \mathrm{m^2}}$$

### Q6.3

#### Solution

On multiplie l’éclairement énergétique $G$ de 1 000 W·m⁻² par la surface du panneau.

$$P_{\mathrm{RP}}=G\,S_{\mathrm{PV}}$$

$$\boxed{P_{\mathrm{RP}}\approx1{,}63\ \mathrm{kW}}$$

Le rendement est la puissance électrique nominale de 320 W divisée par la puissance radiative reçue.

$$\eta_{\mathrm{PV}}=\frac{P_{\mathrm{nom}}}{P_{\mathrm{RP}}}$$

$$\boxed{\eta_{\mathrm{PV}}\approx19{,}6\,\%}$$

### Q6.4

#### Solution

- **Figure 1, association en série.** Le pôle négatif du premier panneau est relié au pôle positif du second.
- **Figure 2, association en parallèle.** Les deux pôles positifs sont reliés entre eux et les deux pôles négatifs entre eux.

### Q6.5

#### Solution

Les tensions des treize modules de chaque chaîne s’additionnent. Les neuf chaînes en parallèle ont la même tension, et leurs courants s’additionnent au bloc de jonctions.

$$U_{\mathrm{bloc}}=13\,U_{\mathrm{module}}$$

$$\boxed{U_{\mathrm{bloc}}=711{,}1\ \mathrm{V}}$$

$$I_{\mathrm{bloc}}=9\,I_{\mathrm{module}}$$

$$\boxed{I_{\mathrm{bloc}}=52{,}74\ \mathrm{A}}$$

### Q6.6

#### Solution

On affecte d’abord 16 blocs à chacun des six onduleurs, puis on distribue les cinq blocs restants à cinq onduleurs distincts.

$$101=5\times 17+16$$

Dans le DR7, on peut inscrire **17 blocs sur chacune des lignes des onduleurs 1 à 5, et 16 blocs sur celle de l’onduleur 6**.

### Q6.7

#### Solution

Les dix-sept blocs du départ le plus chargé sont en parallèle sur l’entrée de l’onduleur.

$$I_{\max}=17\,I_{\mathrm{bloc}}$$

$$\boxed{I_{\max}\approx897\ \mathrm{A}}$$

La tension d’entrée en charge reste d’environ 711 V, dans la plage continue de 500 à 820 V donnée dans le DT2. La puissance électrique d’entrée au point de fonctionnement étudié vaut

$$P_{\mathrm{entree}}=U_{\mathrm{bloc}}I_{\max}$$

$$\boxed{P_{\mathrm{entree}}\approx638\ \mathrm{kW}}$$

**L’onduleur doit pouvoir prendre en charge environ 640 kW côté continu** pour exploiter toute cette puissance. La puissance de sortie alternative dépend du rendement de conversion.

## Partie A — La chaîne de puissance permet-elle de manœuvrer l’ensemble des panneaux par grand vent ?

L’étude porte sur le retour à l’horizontale des neuf lignes entraînées par le même motoréducteur.

## Sous-partie A1 — Quels efforts exerce un vent de 90 km/h sur les panneaux photovoltaïques ?

### QA.1.1

#### Solution

La courbe de la résultante aérodynamique du DTS1 est au plus bas **pour un panneau presque horizontal**, aux incidences proches de 0°. Au premier point, situé à 0,1°, la résultante est de l’ordre de 360 N. La position horizontale minimise donc la sollicitation globale des panneaux dans la configuration de vent étudiée.

### QA.1.2

#### Solution

Pour une incidence de 45°, les lectures sur le DTS1 donnent les intensités suivantes.

| Action | Intensité lue |
| --- | ---: |
| Traînée $F_{\mathrm{tr}}$ | environ 750 N |
| Portance $F_{\mathrm{po}}$ | environ 750 N |
| Résultante aérodynamique $F_a$ | environ 1 060 N |

La traînée est dirigée vers $+\vec x$ et la portance vers $-\vec y$. Dans le modèle de la force appliquée au centre de poussée P, le moment en P est nul. Les deux colonnes du torseur sont respectivement en N et en N·m.

$$
\boxed{\{\mathcal{T}_{\mathrm{vent}\to\mathrm{panneau}}\}_{P}
\simeq
\begin{pmatrix}
750 & 0\\
-750 & 0\\
0 & 0
\end{pmatrix}}
$$

### QA.1.3

#### Solution

Placer P sur $[AB]$, au quart du segment mesuré depuis A vers B.

$$AP=\frac{AB}{4}$$

$$\boxed{AP=389{,}75\ \mathrm{mm}}$$

Au point P, tracer les trois vecteurs en divisant leur intensité en newtons par 200 pour obtenir la longueur en centimètres sur le DRS1.

| Vecteur | Direction sur le DRS1 | Longueur à tracer |
| --- | --- | ---: |
| $\vec F_{\mathrm{tr}}$ | Horizontale, vers la droite | environ 3,75 cm |
| $\vec F_{\mathrm{po}}$ | Verticale, vers le bas | environ 3,75 cm |
| $\vec F_a$ | Diagonale de leur parallélogramme, vers le bas et la droite | environ 5,3 cm |

### QA.1.4

#### Solution

À l’abscisse 45°, la courbe inférieure du DTS1 donne **un couple résistant $C_r$ d’environ 410 N·m par panneau**.

### QA.1.5

#### Solution

Les treize couples résistants s’ajoutent sur la ligne de production.

$$C_u=n_{\mathrm{p/ligne}}C_r$$

$$\boxed{C_u\approx5\,330\ \mathrm{N\cdot m}}$$

## Sous-partie A2 — Quelle est la puissance nécessaire pour déplacer les panneaux photovoltaïques par grand vent ?

### QA.2.1

#### Solution

Un déplacement de 45° représente un huitième de tour. Il doit s’effectuer en 30 s, soit 0,50 min. La vitesse moyenne minimale en tours par minute vaut

$$N_u=\frac{\Delta\theta/360^\circ}{\Delta t_{\mathrm{min}}}$$

$$\boxed{N_u=0{,}25\ \mathrm{tr\cdot min^{-1}}}$$

On convertit ensuite cette vitesse en radians par seconde.

$$\omega_u=\frac{2\pi N_u}{60}$$

$$\boxed{\omega_u\approx0{,}0262\ \mathrm{rad\cdot s^{-1}}}$$

### QA.2.2

#### Solution

La puissance mécanique utile d’une ligne est le produit du couple imposé de 5 330 N·m par la vitesse angulaire.

$$P_u=C_u\,\omega_u$$

$$\boxed{P_u\approx140\ \mathrm{W}}$$

### QA.2.3

#### Solution

D’après le DTS2, avec une vis à deux filets, le rapport de réduction est le quotient du nombre de filets par le nombre de dents qu’aurait la roue complète. Cette roue aurait 500 dents.

$$R=\frac{2}{Z_{\mathrm{roue}}}$$

$$\boxed{R=0{,}004}$$

**Le rendement vaut 0,64 (64 %) et le mécanisme est irréversible selon le DTS2.**

### QA.2.4

#### Solution

Un système réversible permettrait au couple exercé par le vent sur les panneaux d’entraîner le secteur denté, puis la vis et l’arbre de commande. **Les panneaux pourraient ainsi quitter leur position commandée** sous une rafale, en sollicitant la transmission et le motoréducteur.

### QA.2.5

#### Solution

La puissance amont $P_m$ doit compenser les pertes du réducteur à roue et vis sans fin. Avec $P_u$ fixé à 140 W et le rendement de 0,64, on obtient

$$P_m=\frac{P_u}{\eta}$$

$$\boxed{P_m\approx219\ \mathrm{W}\ \text{par ligne}}$$

### QA.2.6

#### Solution

La puissance à répartir entre les lignes est de 3 000 W à la sortie du motoréducteur. Le nombre de lignes entières est donné par

$$n_{\max}=\left\lfloor\frac{P_N}{P_m}\right\rfloor$$

Le quotient par 218,75 W vaut environ 13,71. **Le motoréducteur peut donc manœuvrer au plus 13 lignes selon le bilan de puissance.**

### QA.2.7

#### Solution

Le réducteur à roue et vis sans fin applique le rapport $R$ à la vitesse de sortie du motoréducteur, soit 65 tr·min⁻¹.

$$N_{\mathrm{structure}}=R\,N_N$$

$$\boxed{N_{\mathrm{structure}}=0{,}26\ \mathrm{tr\cdot min^{-1}}}$$

Pour parcourir un huitième de tour à cette vitesse, le temps en secondes est

$$t_{\mathrm{retour}}=60\,\frac{1/8}{N_{\mathrm{structure}}}$$

$$\boxed{t_{\mathrm{retour}}\approx28{,}8\ \mathrm{s}}$$

### QA.2.8

#### Solution

Avec les 140 W utiles par ligne retenus par l’énoncé, les neuf lignes demandent ensemble une puissance à l’amont des réducteurs donnée par

$$P_9=9\,P_m$$

$$P_9\approx1{,}97\ \mathrm{kW}$$

**Les 3 kW permettent de manœuvrer simultanément les neuf lignes.** Le retour de 45° à l’horizontale prend environ 29 s à vitesse nominale, **dans la limite imposée de 30 s**.

## Partie B — La structure porteuse peut-elle résister aux conditions météorologiques extrêmes ?

### QB.1

#### Solution

Le poteau central reprend la moitié de la résultante des treize efforts de 1 057 N.

$$F_{\mathrm{central}}=\frac{13 F_a}{2}$$

$$F_{\mathrm{central}}=6\,870{,}5\ \mathrm{N}$$

**La valeur de 6 871 N du modèle est l’arrondi au newton.**

### QB.2

#### Solution

La base de la partie émergée est modélisée par un **encastrement**. La partie enterrée du poteau et le sol qui l’entoure sont supposés bloquer les translations et la rotation de la section à la base du modèle.

### QB.3

#### Solution

Le maximum de la contrainte équivalente de von Mises lu sur le DTS5 est de $8{,}459\times10^7$ Pa.

$$\boxed{\sigma_{\max}=84{,}59\ \mathrm{MPa}}$$

On calcule le coefficient de sécurité à partir de la limite élastique de 204 MPa.

$$C_s=\frac{R_e}{\sigma_{\max}}$$

$$\boxed{C_s\approx2{,}41}$$

**Le coefficient obtenu dépasse les 2 exigés.**

### QB.4

#### Solution

La légende des déplacements du DTS5 donne la flèche maximale.

$$\boxed{f_{\max}=4{,}317\ \mathrm{mm}}$$

Elle reste inférieure aux 5 mm autorisés. **Le critère de flèche est respecté.**

### QB.5

#### Solution

**Le poteau satisfait les deux critères du cahier des charges dans la simulation.** Sous le chargement de 6 871 N incliné à 45°, le coefficient de sécurité est supérieur à 2 et le déplacement maximal reste inférieur à 5 mm.

## Partie C — Comment minimiser l’impact environnemental de la structure porteuse et résister aux conditions météorologiques extrêmes ?

### QC.1

#### Solution

Sur le DRS2, **entourer le domaine pointé par le libellé « Acier non allié »**, dans le groupe bleu-vert vers le haut et la gauche du diagramme prix–limite élastique.

### QC.2

#### Solution

Les deux axes du DRS2 et les deux axes du DTS3 fournissent les quatre critères.

| Document | Critères |
| --- | --- |
| DRS2 | **Prix** en €/kg et **limite élastique** en MPa |
| DTS3 | **Empreinte carbone du recyclage** en kg de CO₂ par kg de matériau et **tenue en atmosphère marine** |

### QC.3

#### Solution

La galvanisation améliore **la résistance à la corrosion en atmosphère marine**. La couche de zinc forme une barrière et se corrode préférentiellement, ce qui protège l’acier.

## Bilan

La centrale associe une implantation compatible avec le relief et l’accès au réseau, un réglage des panneaux qui tient compte de l’ombre portée et une répartition des blocs qui limite la charge maximale par onduleur. La mise en sécurité repose sur la position horizontale, la tenue de la motorisation et le respect des limites de contrainte et de déplacement du poteau dans le cas simulé.
