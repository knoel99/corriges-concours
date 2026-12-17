# Bac technologique STI2D — bac STI2D 2I2D EE 2025 - Ferme éolienne 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9535ad788b093bf733110be52941fb7fd9763105#diff-a31da227826cd93c9775f94b41be57aabf799caf7f09f3a7b8bc4097cbf37930) |

## Présentation du sujet

L’épreuve 2I2D du 18 juin 2025, enseignement spécifique Énergies et environnement, dure 4 h. Elle porte sur un parc de cinq éoliennes de 2,4 MW chacune. La partie commune (12 points, 2 h 30 indicatives) étudie le choix de l’implantation, la production annuelle, le financement, la chaîne de puissance, la résistance du mât et la télésurveillance. La partie spécifique (8 points, 1 h 30 indicative) étudie le point de fonctionnement, l’orientation de la nacelle et le couplage au réseau. Les deux parties sont indépendantes et se traitent sur des copies séparées.

## Partie commune

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

### Q1.1

#### Solution

Sur chaque plan du DR1, mesurer la longueur $\ell_{200}$ de la barre représentant 200 m. Le rayon à ouvrir au compas est donné par la relation suivante.

$$
r_{\mathrm{plan}}=\frac{500}{200}\ell_{200}
$$

Tracer six cercles dans le projet 1 et cinq dans le projet 2, chacun centré sur le symbole de l’éolienne correspondante, avec ce même rayon de 2,5 barres d’échelle. **Aucune habitation figurée sur le DR1 ne se trouve à l’intérieur de ces cercles. Les deux projets respectent la distance minimale de 500 m.**

### Q1.2

#### Solution

Chaque critère favorable vaut $+1$ et chaque critère défavorable vaut $-1$. Pour le projet 1, seuls C1.2 (absence d’implantation en zone à enjeu écologique) et C1.5 (compatibilité avec les pratiques agricoles) sont favorables. Le DT1 présente les sept critères du projet 2 comme favorables.

| Projet 1 | C1.1 | C1.2 | C1.3 | C1.4 | C1.5 | C1.6 | C1.7 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pondération | −1 | +1 | −1 | −1 | +1 | −1 | −1 | **−3** |

| Projet 2 | C2.1 | C2.2 | C2.3 | C2.4 | C2.5 | C2.6 | C2.7 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pondération | +1 | +1 | +1 | +1 | +1 | +1 | +1 | **+7** |

### Q1.3

#### Solution

**Le projet 2 est le plus pertinent.** Les deux implantations satisfont la contrainte des 500 m, et le projet 2 obtient le meilleur score. Avec cinq éoliennes, une ligne plus courte et une éolienne décalée vers le nord, il réduit l’emprise au sol, l’effet barrière pour les oiseaux et l’impact visuel au sud-est. Les machines sont aussi plus éloignées du cours d’eau et des zones humides.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

### Q2.1

#### Solution

Le facteur de charge éolien du DT2 est $f_c=0{,}22$. Pour cinq éoliennes de puissance nominale unitaire $P_{\mathrm{nom}}$, la production sur les 8 760 h d’une année de 365 jours est donnée par le facteur de charge appliqué à l’énergie nominale.

$$
E_{\mathrm{an}}=f_c\,(5P_{\mathrm{nom}})\,\Delta t
$$

$$
E_{\mathrm{an}}=0{,}22\times(5\times2{,}4\ \mathrm{MW})\times8\,760\ \mathrm{h}
$$

$$
\boxed{E_{\mathrm{an}}=23\,126{,}4\ \mathrm{MWh}}
$$

### Q2.2

#### Solution

Le nombre de foyers équivalents est le quotient de la production annuelle par la consommation annuelle moyenne $E_{\mathrm{foyer}}$.

$$
n=\frac{E_{\mathrm{an}}}{E_{\mathrm{foyer}}}
$$

$$
n=\frac{23\,126\,400\ \mathrm{kWh}}{3\,200\ \mathrm{kWh}}
$$

$$
\boxed{n=7\,227}
$$

La production correspond donc à la consommation annuelle d’environ **7 200 foyers**, hors eau chaude sanitaire et chauffage.

### Q2.3

#### Solution

Sur le périmètre retenu, les 7 000 foyers consomment annuellement l’équivalent de 22 400 MWh d’après le calcul suivant.

$$
E_{\mathrm{communes}}=7\,000\times 3{,}2\ \mathrm{MWh}
$$

**La production du projet dépasse leurs besoins annuels pour les usages considérés.** L’électricité injectée est renouvelable et peut éviter des émissions de gaz à effet de serre lorsqu’elle se substitue à de l’électricité d’origine fossile. Cette comparaison porte sur une année et la puissance disponible varie avec le vent.

## Partie 3 — Ce projet est-il économiquement viable ?

### Q3.1

#### Solution

Avec $I_0$ l’investissement initial, $M_{\mathrm{an}}$ le coût annuel d’exploitation, d’entretien et de maintenance, et $R_{\mathrm{an}}$ la recette annuelle, les données du DT3 donnent les relations suivantes.

$$
I_0=P_{\text{installée}}\times\text{coût par kW installé}
$$

$$
M_{\mathrm{an}}=0{,}03 I_0
$$

$$
R_{\mathrm{an}}=E_{\mathrm{vendue}}\times\text{prix par MWh}
$$

| Poste du DR3 | Application numérique en euros | Montant |
|---|---|---:|
| Investissement initial | 12 000 kW × 1 500 €/kW | **18 000 k€** |
| Exploitation, entretien et maintenance | 0,03 × 18 000 000 € | **540 k€ par an** |
| Recette d’électricité | 25 000 MWh × 100 €/MWh | **2 500 k€ par an** |

### Q3.2

#### Solution

Sur le DR4, l’abscisse $t$ est le temps en années. Les ordonnées sont les dépenses et les recettes cumulées en k€. Les dépenses démarrent à l’investissement initial et augmentent chaque année du coût de maintenance.

$$
D(t)=18\,000+540t
$$

Les recettes démarrent à l’origine et augmentent du montant annuel des ventes.

$$
R(t)=2\,500t
$$

| Année | Dépenses, en k€ (pointillés) | Recettes, en k€ (trait plein) |
|---:|---:|---:|
| 0 | 18 000 | 0 |
| 5 | 20 700 | 12 500 |
| 9 | 22 860 | 22 500 |
| 10 | 23 400 | 25 000 |
| 15 | 26 100 | 37 500 |

**Tracer la droite des dépenses en pointillés et celle des recettes en trait plein.**

### Q3.3

#### Solution

Le projet atteint le seuil de rentabilité à l’intersection des deux droites, quand la marge annuelle cumulée couvre l’investissement initial.

$$
t_*=\frac{I_0}{R_{\mathrm{an}}-M_{\mathrm{an}}}
$$

$$
t_*=\frac{18\,000}{2\,500-540}\ \mathrm{ans}
$$

$$
\boxed{t_*\approx 9{,}2\ \mathrm{ans}}
$$

**L’installation devient rentable dans sa dixième année d’exploitation.** Le seuil est atteint bien avant la fin de vie de 25 ans. Avec les recettes et frais constants retenus, le bilan à 25 ans est positif de 31 000 k€.

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

### Q4.1

#### Solution

| Étiquette en trait plein au-dessus du flux principal (DR5) | Forme d’énergie |
|---|---|
| À la sortie du rotor, avant l’arbre principal | **Mécanique** |
| À la sortie du multiplicateur, vers la génératrice | **Mécanique** |
| À la sortie de la génératrice, vers le convertisseur | **Électrique** |

La forme reste électrique après le convertisseur et après le transformateur.

### Q4.2

#### Solution

**Au point A, l’énergie du vent est primaire.** Elle provient directement d’une ressource naturelle. **Au point B, l’électricité en sortie de l’éolienne est une énergie secondaire.** Elle résulte de la conversion et entre dans le réseau électrique.

### Q4.3

#### Solution

- **En rouge** — suivre A (vent) → rotor et pales → arbre principal → multiplicateur (train épicycloïdal puis train classique) → génératrice asynchrone → convertisseur → transformateur → B (réseau électrique).
- **En vert** — repasser les deux liaisons de mesure de position angulaire des pales et de la nacelle vers l’unité de contrôle-commande, ainsi que les liaisons fines reliant cette unité au groupe hydraulique, au système de lubrification, au convertisseur et au transformateur.

### Q4.4

#### Solution

Sur le DR6, partir de l’abscisse 5,5 m·s⁻¹, monter jusqu’à la courbe, puis projeter l’intersection sur l’axe des ordonnées. La lecture à l’entrée d’une éolienne donne la valeur suivante.

$$
\boxed{P_v\approx 1\,000\ \mathrm{kW}}
$$

### Q4.5

#### Solution

Les cinq cases grisées du DR5 reprennent les rendements du DT4.

| Bloc | Rendement |
|---|---:|
| Pales $\eta_p$ | **80 %** |
| Multiplicateur $\eta_m$ | **85 %** |
| Génératrice $\eta_g$ | **90 %** |
| Convertisseur $\eta_c$ | **99 %** |
| Transformateur $\eta_t$ | **95 %** |

### Q4.6

#### Solution

Les cinq rendements de la chaîne de puissance se multiplient.

$$
\eta=\eta_p\eta_m\eta_g\eta_c\eta_t
$$

$$
\eta=0{,}80\times0{,}85\times0{,}90\times0{,}99\times0{,}95
$$

$$
\boxed{\eta\approx57{,}6\,\%}
$$

Avec une puissance moyenne du vent de 1 MW par éolienne, l’énergie électrique annuelle d’une machine est obtenue en multipliant la puissance électrique moyenne par la durée.

$$
E_{\text{éolienne}}=\eta\,\overline{P}_v\,\Delta t
$$

$$
E_{\text{éolienne}}=0{,}575586\times 1\ \mathrm{MW}\times 8\,760\ \mathrm{h}
$$

$$
\boxed{E_{\text{éolienne}}\approx5\,042\ \mathrm{MWh}}
$$

### Q4.7

#### Solution

$$
E_{\mathrm{parc}}=5 E_{\text{éolienne}}
$$

$$
\boxed{E_{\mathrm{parc}}\approx25\,211\ \mathrm{MWh\ par\ an}}
$$

L’écart par rapport aux 25 000 MWh annoncés est d’environ 211 MWh, soit 0,84 %. **L’estimation du bureau d’études est cohérente avec ce modèle.**

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

### Q5.1

#### Solution

Le mât est encastré à sa base. Les efforts aérodynamiques sont principalement transversaux à son axe et créent un moment qui le courbe. **La sollicitation principale à retenir est la flexion.**

### Q5.2

#### Solution

**Entourer la zone 1 sur le DR7, au pied du mât.** Près de l’encastrement, les efforts du vent agissent avec le plus grand bras de levier et le moment fléchissant est le plus élevé.

### Q5.3

#### Solution

Le coefficient de sécurité est le rapport de la limite élastique à la contrainte maximale, exprimées dans la même unité.

$$
s=\frac{R_e}{\sigma_{\max}}
$$

$$
s=\frac{6{,}204\times10^8\ \mathrm{Pa}}{7{,}056\times10^7\ \mathrm{Pa}}
$$

$$
\boxed{s\approx 8{,}79}
$$

### Q5.4

#### Solution

Le coefficient de sécurité calculé, 8,79, dépasse le minimum exigé de 3. **Le mât est suffisamment dimensionné pour résister à la flexion sous le chargement étudié.**

### Q5.5

#### Solution

- **Adapter la géométrie à la flexion.** Adopter une forme conique avec une section plus importante au pied et plus faible vers le sommet, où le moment fléchissant est moindre. Vérifier les contraintes de la nouvelle géométrie.
- **Envisager une nuance d’acier moins coûteuse.** À géométrie et contraintes inchangées, choisir une limite élastique d’au moins trois fois la contrainte maximale, soit environ 212 MPa, puis vérifier que la marge de sécurité est conservée.

### Q5.6

#### Solution

Le gain est calculé par rapport au volume de la solution cylindrique.

$$
g_V=\frac{V_{\mathrm{cylindrique}}-V_{\mathrm{conique}}}{V_{\mathrm{cylindrique}}}\times 100\,\%
$$

$$
g_V=\frac{34{,}7-27{,}78}{34{,}7}\times100\,\%
$$

$$
\boxed{g_V\approx19{,}9\,\%}
$$

Les piliers principalement concernés sont **l’environnemental** (moins de ressources et d’énergie mobilisées pour produire l’acier) et **l’économique** (moins de matière à acheter et à transporter).

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

### Q6.1

#### Solution

Sur le DR8, le serveur occupe l’adresse 210.119.73.5 et le routeur côté LAN occupe 210.119.73.1. Appliquer le masque 255.255.255.0 à chacune de ces adresses revient à conserver les trois premiers octets et à mettre le dernier à zéro. On obtient ainsi le réseau 210.119.73.0/24. Chaque éolienne doit recevoir une adresse d’hôte distincte sur ce même réseau. Une attribution possible est donnée ci-dessous.

| Éolienne | Adresse IPv4 |
|---|---|
| 1 | **210.119.73.2** |
| 2 | **210.119.73.3** |
| 3 | **210.119.73.4** |
| 4 | **210.119.73.6** |
| 5 | **210.119.73.7** |

### Q6.2

#### Solution

Les huit bits d’hôte donnent $2^8$ combinaisons. Deux sont réservées, l’adresse du réseau (dernier octet à 0) et la diffusion (dernier octet à 255). Les cinq éoliennes, le routeur côté LAN et le serveur local utilisent sept adresses.

$$
\boxed{N_{\mathrm{restant}}=2^8-2-7}
$$

**Il reste 247 adresses d’hôte disponibles** sur le réseau représenté.

### Q6.3

#### Solution

On additionne les poids des bits à 1 dans l’octet.

$$
N_{10}=2^6+2^5+2^3+2^0
$$

$$
\boxed{N_{10}=105}
$$

La valeur transmise est dix fois la vitesse réelle $n$.

$$
n=\frac{N_{10}}{10}
$$

$$
\boxed{n=10{,}5\ \mathrm{tr}\cdot\mathrm{min}^{-1}}
$$

### Q6.4

#### Solution

Les vingt parcs représentent 100 éoliennes. Sur chaque site, le LAN dispose d’assez d’adresses pour cinq machines et le routeur relie le site au WAN. **Une supervision centralisée est possible en adressant le serveur ou les équipements de chaque site via son routeur.**

L’octet non signé code 256 valeurs, de 0 à 255. Avec dix unités de code par tour par minute, la plage est de 0 à 25,5 tr·min⁻¹ et le pas vaut 0,1 tr·min⁻¹. La vitesse maximale de 13,2 tr·min⁻¹ correspond au code 132. **Le codage couvre la plage jusqu’à 13,2 tr·min⁻¹ avec la résolution demandée.**

## Partie spécifique — Énergies et environnement

## Partie A — La production d’énergie électrique de l’éolienne est-elle optimale ?

### QA.1

#### Solution

**Le paramètre qui distingue les courbes est la vitesse $V$ du vent**, en m·s⁻¹. Chaque courbe du DRS1 donne la puissance mécanique sur l’arbre lent en fonction de sa vitesse angulaire $\omega_L$ pour une valeur fixe de $V$.

### QA.2

#### Solution

Le multiplicateur impose un rapport $m$ entre la vitesse de l’arbre rapide et celle de l’arbre lent.

$$
N_L=\frac{N_R}{m}
$$

$$
N_L=\frac{1\,500}{114{,}6}\ \mathrm{tr}\cdot\mathrm{min}^{-1}
$$

$$
\boxed{N_L\approx 13{,}09\ \mathrm{tr}\cdot\mathrm{min}^{-1}}
$$

### QA.3

#### Solution

Un tour vaut $2\pi$ radians et une minute dure 60 secondes.

$$
\omega_L=\frac{2\pi N_L}{60}
$$

$$
\omega_L=\frac{2\pi}{60}\times\frac{1\,500}{114{,}6}\ \mathrm{rad}\cdot\mathrm{s}^{-1}
$$

$$
\boxed{\omega_L\approx1{,}37\ \mathrm{rad}\cdot\mathrm{s}^{-1}}
$$

Sur le DRS1, placer le point de la courbe $V=11\ \mathrm{m}\cdot\mathrm{s}^{-1}$ situé à cette abscisse. **On lit environ 2,4 MW à l’ordonnée**, ce qui retrouve la valeur indiquée dans cette partie. La courbe représente la puissance mécanique sur l’arbre lent.

### QA.4

#### Solution

Pour chaque vitesse de vent, reporter l’ordonnée du sommet de la courbe correspondante du DRS1 dans le DRS2.

| Vitesse du vent (m·s⁻¹) | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|
| **Puissance mécanique maximale lue (MW)** | **1,04** | **1,48** | **1,95** | **2,53** | **3,2** | **4,0** |

### QA.5

#### Solution

Sur le DRS3, marquer le sommet de chacune des six courbes. Les coordonnées à reporter sont des lectures graphiques.

| Vent (m·s⁻¹) | $\omega_L$ au sommet (rad·s⁻¹) | Puissance mécanique maximale (MW) |
|---:|---:|---:|
| 8 | 1,28 | 1,04 |
| 9 | 1,34 | 1,48 |
| 10 | 1,39 | 1,95 |
| 11 | 1,47 | 2,53 |
| 12 | 1,50 | 3,2 |
| 13 | 1,56 | 4,0 |

### QA.6

#### Solution

Tracer la verticale d’abscisse $\omega_L=1{,}37\ \mathrm{rad}\cdot\mathrm{s}^{-1}$ sur le DRS3 et marquer les six intersections. Les ordonnées lues sont les suivantes.

| Vent (m·s⁻¹) | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|
| **Puissance mécanique à vitesse angulaire constante (MW)** | **0,95** | **1,46** | **1,95** | **2,4** | **2,97** | **3,43** |

### QA.7

#### Solution

À 8 et 9 m·s⁻¹, les sommets sont à gauche de la verticale d’abscisse 1,37 rad·s⁻¹. À 10 m·s⁻¹, le point de fonctionnement est très proche du sommet. De 11 à 13 m·s⁻¹, les sommets sont à droite de la verticale. À 13 m·s⁻¹, on lit environ 3,43 MW à vitesse fixe, contre 4,0 MW au sommet vers 1,56 rad·s⁻¹. **Pour maximiser la puissance à chaque vitesse de vent, il faut ajuster la vitesse de rotation.**

## Partie B — Quel dispositif permet d’améliorer la production d’énergie ?

### QB.1

#### Solution

L’écart est la consigne de position $\theta_g$ diminuée de la position mesurée $\theta_n$.

$$
e=\theta_g-\theta_n
$$

$$
e=28^\circ-15^\circ
$$

$$
\boxed{e=13^\circ}
$$

### QB.2

#### Solution

L’écart de $13^\circ$ dépasse le seuil positif de $12^\circ$. **Le moteur doit tourner dans le sens horaire.** Si la direction du vent reste constante, la nacelle doit parcourir les $13^\circ$ jusqu’à l’alignement.

$$
t_{\mathrm{alignement}}=\frac{|e|}{v_{\mathrm{nacelle}}}
$$

$$
t_{\mathrm{alignement}}=\frac{13^\circ}{0{,}5^\circ\cdot\mathrm{s}^{-1}}
$$

$$
\boxed{t_{\mathrm{alignement}}=26\ \mathrm{s}}
$$

### QB.3

#### Solution

L’état initial est **Moteur à l’arrêt**. Compléter les flèches du DRS4 avec les conditions suivantes pour l’écart $e=\theta_g-\theta_n$.

| Transition | Condition |
|---|---|
| Arrêt → sens anti-horaire (−) | $e<-12^\circ$ |
| Sens anti-horaire (−) → arrêt | $e=0^\circ$ |
| Arrêt → sens horaire (+) | $e>+12^\circ$ |
| Sens horaire (+) → arrêt | $e=0^\circ$ |

### QB.4

#### Solution

Sur le graphe supérieur du DRS5, tracer deux horizontales, l’une à **+12°** et l’autre à **−12°**. Chacune est à quatre fois la distance entre 0° et la graduation de 3° du même côté de l’axe.

### QB.5

#### Solution

Sur le graphe supérieur du DRS5, l’écart franchit $+12^\circ$ à environ 24 s, puis revient à zéro vers 100 s. Il franchit ensuite $-12^\circ$ vers 174 s et revient à zéro vers 250 s. Aligner les changements d’état du graphe inférieur sur ces quatre abscisses.

| Intervalle lu sur le DRS5 | Commande à tracer |
|---|---|
| Du départ au premier franchissement, vers 24 s | **0** |
| Après le franchissement de +12° jusqu’au retour à zéro vers 100 s | **Sens +** |
| De ce retour à zéro au franchissement négatif, vers 174 s | **0** |
| Après le franchissement de −12° jusqu’au retour à zéro vers 250 s | **Sens −** |
| À partir du dernier retour à zéro | **0** |

Relier ces paliers par des sauts verticaux. Une fois lancée, la rotation se poursuit jusqu’au retour de l’écart à zéro.

### QB.6

#### Solution

**L’asservissement oriente la nacelle face au vent lorsque l’écart dépasse la tolérance.** Le rotor capte ainsi davantage d’énergie qu’avec une nacelle mal orientée. Le seuil de démarrage évite de commander le moteur à chaque petite variation de direction.

## Partie C — Comment produire une énergie électrique adaptée au réseau ?

### QC.1

#### Solution

Avec $p$ le nombre de paires de pôles, la relation de synchronisme donne le calcul suivant.

$$
p=\frac{60f}{N_s}
$$

$$
p=\frac{60\times50}{1\,500}
$$

$$
p=2
$$

**La génératrice possède quatre pôles**, soit deux paires.

### QC.2

#### Solution

Dans le modèle sans glissement de l’énoncé, la vitesse de l’arbre rapide suit la vitesse de synchronisme. L’écart maximal en valeur absolue correspond à un écart de fréquence de 1 Hz.

$$
|\Delta N_R|_{\max}=\frac{60}{p}|\Delta f|_{\max}
$$

$$
|\Delta N_R|_{\max}=\frac{60}{2}\times 1\ \mathrm{tr}\cdot\mathrm{min}^{-1}
$$

**L’écart admissible est de ±30 tr·min⁻¹ autour de 1 500 tr·min⁻¹**, soit une plage de 1 470 à 1 530 tr·min⁻¹.

### QC.3

#### Solution

Le rapport du multiplicateur s’applique aussi aux écarts de vitesse.

$$
|\Delta N_L|_{\max}=\frac{|\Delta N_R|_{\max}}{m}
$$

$$
|\Delta N_L|_{\max}=\frac{30}{114{,}6}\ \mathrm{tr}\cdot\mathrm{min}^{-1}
$$

**À deux chiffres significatifs, l’écart admissible sur l’arbre lent est de ±0,26 tr·min⁻¹.**

### QC.4

#### Solution

La précision annoncée de 0,1 tr·min⁻¹ sur l’arbre lent est plus fine que l’écart maximal autorisé de 0,26 tr·min⁻¹ autour de la vitesse nominale. **Le capteur permet donc de contrôler l’écart de vitesse exigé pour le couplage dans le modèle de l’énoncé.**

## Bilan

Le projet à cinq machines respecte la distance minimale et obtient le meilleur bilan d’impact. Les deux estimations annuelles obtenues avec les hypothèses respectives des parties 2 et 4 sont de 23,1 et 25,2 GWh. Le modèle financier donne un retour sur investissement dans la dixième année et le mât satisfait le critère de sécurité pour la flexion étudiée. La partie spécifique montre l’intérêt d’ajuster l’orientation de la nacelle et met en évidence la contrainte de vitesse liée à la fréquence du réseau.
