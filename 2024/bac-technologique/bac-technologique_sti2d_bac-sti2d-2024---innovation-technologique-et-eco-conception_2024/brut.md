# Bac technologique STI2D — Bac STI2D 2024 - Innovation Technologique et Eco-Conception 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1079a6ac0b0af840d2b8402a1920e30e03d7621c#diff-06e41e4e2c41d3d8bb4f5943f76eae26f81bdce8e9c4835877f85ad844bd6b53) |

## Présentation du sujet

L’épreuve étudie Téléo, le téléphérique urbain reliant l’Université Paul Sabatier (UPS) et l’Oncopole via le CHU de Rangueil. La partie commune porte sur le service de transport, l’efficacité énergétique, l’accessibilité, la vidéoprotection et la ventilation. La partie spécifique étudie les efforts exercés sur le véhicule, le dimensionnement du câble tracteur et la remise en vitesse des véhicules en sortie de gare. Les deux parties sont indépendantes et comptent respectivement pour 12 et 8 points.

## Partie commune — Téléo, le téléphérique urbain de Toulouse

## Partie 1 — Le téléphérique de Toulouse Téléo est-il une solution de mobilité urbaine durable et environnementale ?

### Q1.1

#### Solution

D’après le DT2, **la voiture est le moyen de transport majoritaire en 2019**, avec 63 % des déplacements. Sa part passe de 65 % en 2008 à 63 % en 2019, soit **une baisse de 2 points de pourcentage**. Celle des transports en commun passe de 8 % à 9 %, soit **une hausse de 1 point**.

### Q1.2

#### Solution

L’exigence « Permettre un débit » du DT1 fixe le débit à **1 500 personnes par heure et par sens**, avec possibilité de passer à **2 000 personnes par heure et par sens** par simple ajout de cabines. Elle indique aussi une vitesse maximale de **7,5 m·s⁻¹** sur la liaison de **3 km**.

Le bloc « Cabine tricâble (3S) » du DT1 indique **15 à 20 cabines**, chacune prévue pour **34 personnes au maximum**, avec 20 places assises et une place accessible aux PMR.

Le DT3 donne à la télécabine tricâble **3S** une capacité maximale de **4 500 voyageurs par heure et par sens**, compatible avec les deux débits. Elle accepte des cabines de 35 places au maximum, ce qui permet les cabines de 34 personnes de Téléo. Elle atteint 7,5 m·s⁻¹ et c’est la seule typologie du tableau qui atteint une longueur de 3 km. **Le 3S répond à l’ensemble de ces critères.**

### Q1.3

#### Solution

Le temps de trajet est la somme du temps de déplacement et de l’arrêt au CHU.

$$
t_{\text{Téléo}}=\frac{d}{v}+t_{\text{arrêt}}
$$

Le parcours de 3 000 m à 7,5 m·s⁻¹ prend 400 s. Avec l’arrêt de 20 s, le trajet dure 420 s, soit **7 min**.

Le gain est la durée en voiture diminuée de celle en téléphérique.

$$
\Delta t=t_{\mathrm{voiture}}-t_{\text{Téléo}}
$$

On gagne donc **7 min en temps normal** (14 − 7) et **21 min en heure de pointe** (28 − 7).

### Q1.4

#### Solution

Le DT4 donne 300 g de CO₂ par kilomètre et par passager pour la voiture et 10 g pour le téléphérique sur la même base.

$$
r=\frac{e_{\mathrm{voiture}}}{e_{\text{téléphérique}}}
$$

Le quotient 300 divisé par 10 donne **30**. La valeur correspond au facteur **30** annoncé par Tisséo dans le DT5.

### Q1.5

#### Solution

**Téléo dessert trois pôles en suivant un tracé de 3 km**, contre 7,4 km par la route entre les terminus. Selon le calcul de la Q1.3, il réduit le temps de parcours de 7 à 21 min selon la circulation. **Le mode de transport par câble émet 30 fois moins de CO₂ par kilomètre et par passager** selon le DT4. Le report de trajets en voiture vers Téléo réduit ainsi les émissions calculées pour ces déplacements.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

### Q2.1

#### Solution

L’entraînement principal comprend **deux moteurs** et **trois poulies en contact avec le câble tracteur**. **Deux poulies peuvent être motrices**, chacune étant associée à l’un des moteurs M1 et M2. La troisième poulie sert à la déviation et à la tension du câble.

### Q2.2

#### Solution

De gauche à droite, inscrire les libellés suivants dans les quatre cadres du DR1.

1. **Énergie électrique** à l’entrée du variateur dans les deux systèmes.
2. **Énergie électrique modulée** du variateur vers le moteur dans les deux systèmes.
3. **Énergie mécanique de rotation** du moteur asynchrone vers le réducteur dans le système 1.
4. **Énergie mécanique de rotation adaptée** en sortie du réducteur dans le système 1 et en sortie du moteur brushless en prise directe dans le système 2.

### Q2.3

#### Solution

Les rendements des composants en série se multiplient.

$$
r_1=\eta_{\mathrm{variateur}}\eta_{\mathrm{asynchrone}}\eta_{\text{réducteur}}
$$

$$
r_1=0{,}97\times0{,}96\times0{,}92
$$

$$
\boxed{r_1\approx85{,}67\,\%}
$$

$$
r_2=\eta_{\mathrm{variateur}}\eta_{\mathrm{brushless}}
$$

$$
r_2=0{,}97\times0{,}95
$$

$$
\boxed{r_2=92{,}15\,\%}
$$

**Le système 2 à entraînement direct est le plus avantageux.** Son rendement supérieur réduit la puissance électrique nécessaire pour fournir une même puissance mécanique à la poulie.

### Q2.4

#### Solution

Sur le graphe « Vitesse 2 » du DT7, la vitesse maximale se lit sur le plateau et la durée du trajet à l’abscisse du retour final à vitesse nulle à Oncopole. Pour la colonne Vitesse 2 du DR3, inscrire les valeurs suivantes.

1. **6,8 m·s⁻¹** pour la vitesse maximale.
2. **500 s environ** pour la durée du trajet, soit 8 min 20 s.
3. **<** pour la comparaison avec le trajet routier en temps normal, qui dure 14 min, soit 840 s.

### Q2.5

#### Solution

En l’absence de glissement sur la poulie motrice, la vitesse du câble vaut le produit du rayon de la poulie par sa vitesse angulaire.

$$
\omega_2=\frac{v_2}{D/2}
$$

Avec une vitesse de 6,8 m·s⁻¹ et un rayon de 2,275 m, on reporte sur le DR3 la valeur suivante.

$$
\boxed{\omega_2\approx2{,}99\ \mathrm{rad\,s^{-1}}}
$$

### Q2.6

#### Solution

Le moteur étant en prise directe, la puissance mécanique fournie est celle transmise à la poulie.

$$
P_2=C\,\omega_2
$$

Avec un couple de 307 kN·m et la vitesse angulaire calculée avant arrondi, le produit $307\times(6{,}8/2{,}275)$ donne bien le résultat annoncé.

$$
\boxed{P_2\approx917{,}6\ \mathrm{kW}}
$$

### Q2.7

#### Solution

Le rendement global de 95 % donné pour ce calcul est le rapport de la puissance mécanique utile sur la puissance électrique absorbée.

$$
P_{\mathrm{a2}}=\frac{P_2}{\eta}
$$

Le quotient de 917,6 kW par 0,95 donne la valeur à reporter sur le DR3.

$$
\boxed{P_{\mathrm{a2}}\approx965{,}89\ \mathrm{kW}}
$$

### Q2.8

#### Solution

Pour les deux heures quotidiennes à la vitesse 2, l’énergie électrique consommée vaut le produit de la puissance absorbée par la durée.

$$
E_2=P_{\mathrm{a2}}\,t_2
$$

En reprenant la puissance calculée à la Q2.7 avant arrondi et en la multipliant par 2 h, on obtient la valeur à reporter sur le DR3.

$$
\boxed{E_2\approx1\,931{,}79\ \mathrm{kWh}}
$$

### Q2.9

#### Solution

L’économie d’énergie quotidienne est la différence entre la consommation à vitesse maximale constante et celle à deux vitesses.

$$
\Delta E=E_{\mathrm{max}}-E_{\mathrm{V1/V2}}
$$

$$
\Delta E=3\,631\ \mathrm{kWh}
$$

L’économie financière est le produit de cette énergie par le prix unitaire.

$$
\Delta c=p_{\mathrm{kWh}}\,\Delta E
$$

À 0,075 € par kWh, l’économie à reporter au DR3 est de **272,33 € par jour** après arrondi au centime.

### Q2.10

#### Solution

L’entraînement direct améliore le rendement et la réduction de vitesse en heures normales diminue la puissance nécessaire à couple constant. La gestion à deux vitesses économise **3 631 kWh par jour**, soit **environ 19 %** de la consommation journalière à vitesse maximale constante.

Le trajet dure **9 min 20 s à V1** et **8 min 20 s à V2**. Il reste plus rapide que les 14 min en voiture en temps normal. Il satisfait aussi les objectifs de durée de parcours du DT1, inférieurs à 12 min en période de faible affluence et à 10 min en heure de pointe. **Les deux choix économisent de l’énergie tout en préservant le temps de trajet demandé.**

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

### Q3.1

#### Solution

Le plan DT8 et les seuils du DR4 donnent les vérifications suivantes.

- **Situation — Oui.** Les places adaptées sont regroupées du côté de la gare, près de l’accès aux quais.
- **Nombre — Oui.** Deux rangées de cinq places adaptées sont repérables sur le plan. Les 10 places représentent 2 % des 500 places du parking.
- **Caractéristiques dimensionnelles — Oui.** Le dévers maximal de 1,75 % est inférieur au seuil de 2 %. La largeur de 3,30 m et la longueur de 5 m atteignent les deux minima demandés.
- **Atteinte et usage — Oui.** Les bornes basses des accès sont équipées d’un interphone vidéo qui permet de voir le conducteur.

### Q3.2

#### Solution

D’après le DT9, l’altitude passe de 144,414 m au profil 1N à 145,649 m au profil 6N. La dénivellation est donc de **1,235 m**. La somme des cinq distances horizontales est la suivante, en convertissant les cotes de millimètres en mètres.

$$
L=\frac{7\,310+4\,700+7\,680+4\,700+7\,680}{1\,000}\ \mathrm{m}
$$

$$
L=32{,}070\ \mathrm{m}
$$

La pente moyenne est le rapport de la dénivellation à la distance horizontale, exprimé en pourcentage.

$$
p=100\,\frac{H}{L}
$$

Le calcul avec 1,235 m et 32,070 m donne **une pente moyenne d’environ 3,85 %**.

### Q3.3

#### Solution

Les critères du DR4 sont vérifiés sur le parking et la pente de la rampe nord sur le tronçon étudié, **3,85 %**, est inférieure à la limite de **6 %**. **La zone est conforme pour les critères d’accessibilité vérifiés par le sujet.**

## Partie 4 — Comment identifier une personne à distance ?

### Q4.1

#### Solution

Les quatre caméras du CHU doivent posséder des adresses distinctes et libres dans le réseau **172.20.0.0/16**. Voici un remplissage possible du DR2.

- V_CHU01 → **172.20.0.31/16**
- V_CHU02 → **172.20.0.32/16**
- V_CHU03 → **172.20.0.33/16**
- V_CHU04 → **172.20.0.34/16**

### Q4.2

#### Solution

IPv4 comporte 32 bits. Un masque /16 en laisse 16 pour les hôtes. On réserve une adresse de réseau et une adresse de diffusion.

$$
N_{\text{hôtes}}=2^{32-16}-2
$$

$$
\boxed{N_{\text{hôtes}}=65\,534}
$$

**Le masque /16 permet d’adresser les 280 caméras** et laisse des adresses disponibles pour les autres équipements du réseau.

### Q4.3

#### Solution

En vue de dessus, la ligne de visée perpendiculaire aux portes partage le champ horizontal de 70° en deux angles de 35°. Dans chacun des triangles rectangles, la demi-largeur vaut la distance aux portes multipliée par la tangente du demi-angle.

$$
\ell=2d\tan\left(\frac{\theta}{2}\right)
$$

Avec 6 m et un angle total de 70°, on trouve **une largeur d’environ 8,4 m**.

### Q4.4

#### Solution

La largeur surveillée de 8,5 m donnée pour cette question représente 850 cm. Il faut la répartir sur les 2 688 pixels horizontaux.

$$
\ell_{\mathrm{pixel}}=\frac{\ell_{\mathrm{zone}}}{N_{\mathrm{pixels}}}
$$

Le quotient de 850 cm par 2 688 donne **environ 0,32 cm par pixel**.

### Q4.5

#### Solution

Le DT1 impose **l’identification des personnes dans de bonnes conditions**. D’après le DT10, il faut donc **au moins 40 pixels horizontaux** sur la largeur du visage.

### Q4.6

#### Solution

Le nombre de pixels correspondant à la largeur du visage est le quotient suivant.

$$
N_{\mathrm{visage}}=\frac{\ell_{\mathrm{visage}}}{\ell_{\mathrm{pixel}}}
$$

Un visage de 16 cm occupe 50 pixels à raison de 0,32 cm par pixel. **Les 50 pixels obtenus dépassent le seuil de 40 pixels**. L’exigence d’identification dans de bonnes conditions est donc vérifiée pour cette configuration.

## Partie 5 — Comment assurer le confort thermique des passagers d’une cabine ?

### Q5.1

#### Solution

Par temps chaud, l’exigence du DT1 limite l’écart $T_{\mathrm{int}}-T_{\mathrm{ext}}$ à **+2 °C en fonctionnement normal** et à **+5 °C en arrêt prolongé**.

### Q5.2

#### Solution

Sur le DR5, l’avant est à gauche en fonctionnement normal. Compléter les zones pointillées selon les indications suivantes.

- **Normal avec passagers.** Tracer une flèche entrante à la grille haute avant et une flèche sortante à la grille haute arrière. Ajouter une flèche entrante à chacun des deux VB. Marquer le VEX à l’arrêt.
- **Arrêt prolongé avec passagers.** Tracer des flèches entrantes aux deux grilles hautes et aux deux VB. Au niveau du VEX, tracer une flèche sortante vers le haut.

Les grilles basses déjà fléchées sur le DR5 assurent l’entrée d’air à l’avant et la sortie à l’arrière en mode normal. En arrêt prolongé, l’air entre par les deux grilles basses.

### Q5.3

#### Solution

Les ventilateurs bas suivent la détection de passagers en modes NORMAL et ARRÊT PROLONGÉ. Ils sont **toujours activés en EXTRACTION** et **toujours arrêtés en PARKING**.

```text
B1  B0  DP  |  VB  VEX
------------+---------
 0   0   0  |   0    0
 0   0   1  |   1    0
 0   1   0  |   0    0
 0   1   1  |   1    1
 1   0   0  |   1    1
 1   0   1  |   1    1
 1   1   0  |   0    0
 1   1   1  |   0    0
```

### Q5.4

#### Solution

Les actions à écrire dans les cases du DR6 sont déterminées par la branche suivie.

- **NORMAL avec passagers** → Activer VB et arrêter VEX.
- **NORMAL sans passager** → Arrêter VB et arrêter VEX.
- **ARRÊT PROLONGÉ avec passagers** → Activer VB et activer VEX.
- **ARRÊT PROLONGÉ sans passager** → Arrêter VB et arrêter VEX.
- **EXTRACTION** → Activer VB et activer VEX.
- **PARKING**, branche « non » du test EXTRACTION → Arrêter VB et arrêter VEX.

Les deux branches du mode NORMAL se rejoignent sur la même case **« Arrêter VEX »**.

### Q5.5

#### Solution

L’écart se calcule en retranchant aux températures du DT11 la température extérieure de 37,5 °C.

$$
\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}
$$

Les écarts en mode normal puis en arrêt prolongé se lisent comme suit.

- **Essai 1, sans spoiler** — +1,0 °C et +6,5 °C.
- **Essai 2, spoiler arrière seul** — +0,5 °C et +5,2 °C.
- **Essai 3, spoiler avant seul** — +1,0 °C et +5,2 °C.
- **Essai 4, deux spoilers** — +0,2 °C et +4,5 °C.

Les quatre essais satisfont la limite de +2 °C en fonctionnement normal. **Seul le montage des deux spoilers** respecte également la limite de +5 °C à l’arrêt prolongé.

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment diminuer les efforts sur le groupe moteur ?

### QA.1

#### Solution

Téléo est un **téléphérique débrayable tricâble 3S à mouvement unidirectionnel continu**. Deux câbles porteurs fixes soutiennent et guident le véhicule par ses galets. Un câble tracteur mobile entraîne le chariot par sa pince débrayable.

### QA.2

#### Solution

Sur le véhicule isolé, constitué du chariot, de la suspente et de la cabine chargée, s’exercent trois actions extérieures retenues par le modèle.

- **Le poids** $\vec P$ de l’ensemble, appliqué en $G$.
- **L’action des deux câbles porteurs sur les galets**, de résultante $\vec F_A$ ramenée en $A$.
- **L’action du câble tracteur sur la pince**, de résultante $\vec F_B$ ramenée en $B$.

### QA.3

#### Solution

Le poids total est celui du véhicule à vide augmenté de celui des passagers.

$$
P=(m_{\mathrm{vide}}+n\,m_{\mathrm{passager}})g
$$

Avec un véhicule de 4 000 kg et 34 passagers de 80 kg, la masse totale vaut 6 720 kg. À 9,81 m·s⁻², elle donne le poids suivant.

$$
\boxed{P\approx65\,923\ \mathrm{N}}
$$

### QA.4

#### Solution

Sur le DRS1, tracer **depuis $G$ un vecteur vertical vers le bas**, dans le sens opposé à l’axe $y$ du repère. La valeur de 67 000 N imposée pour cette construction donne **la même longueur que la flèche étalon de 67 000 N**, soit environ 25 mm sur le PDF imprimé au format d’origine.

### QA.5

#### Solution

Dans le plan du dessin, le galet roule sur le câble porteur avec un **contact ponctuel, modélisé sans frottement**. La réaction est donc **normale à la tangente commune au contact**. Ramenée au point $A$, sa résultante $\vec F_A$ est perpendiculaire à la pente et dirigée **du câble vers les galets**, vers le haut selon $y_1$.

### QA.6

#### Solution

En projetant l’équilibre suivant la normale à la pente, la réaction des câbles porteurs équilibre la composante normale du poids. La force du câble tracteur est tangentielle à la pente.

$$
F_A=P\cos\alpha
$$

Pour le poids de 67 000 N imposé à la construction et l’angle de 23°, on obtient la valeur suivante.

$$
\boxed{F_A\approx61\,674\ \mathrm{N}}
$$

### QA.7

#### Solution

Sur le DRS1, mesurer la flèche $\vec F_B$ et la flèche étalon avec la même échelle. Si leurs longueurs sont $\ell_B$ et $\ell_{\text{étalon}}$, la force s’obtient par proportionnalité.

$$
F_B=67\,000\ \mathrm{N}\,\frac{\ell_B}{\ell_{\text{étalon}}}
$$

La flèche $\vec F_B$ représente environ 0,39 fois la flèche étalon, soit **environ 26 000 N par lecture graphique**. La projection du poids suivant la pente, $67\,000\sin(23^\circ)$ en newtons, donne environ 26 200 N et confirme l’ordre de grandeur.

### QA.8

#### Solution

La force du câble est tangentielle à la poulie motrice et son bras de levier est le rayon. L’arbre moteur étant en prise directe, le couple moteur a la même valeur que le couple de la poulie.

$$
C=F_B\,\frac{D}{2}
$$

La force de 26 000 N, appliquée à un rayon de 2,275 m, donne le couple suivant.

$$
\boxed{C=59\,150\ \mathrm{N\,m}}
$$

### QA.9

#### Solution

Le couple associé à une cabine dépend de la **pente de la portée qu’elle emprunte**. À vitesse constante, sa valeur absolue est proportionnelle à la composante tangentielle du poids.

$$
|C|=R\,P\,|\sin\alpha|
$$

En montée, la pesanteur s’oppose au déplacement et le couple à fournir est **moteur**. En descente, la pesanteur favorise le déplacement et le couple d’équilibrage est **de retenue**. Dans les deux cas, plus la pente est forte, plus le couple est élevé en valeur absolue. La contribution est nulle sur une portée horizontale dans le modèle sans frottement.

### QA.10

#### Solution

Les cabines qui descendent contribuent à entraîner le câble en mouvement alors que les cabines qui montent le freinent. **Répartir les cabines sur les deux brins et sur les différentes portées permet de compenser une partie des couples dus au poids et de réduire l’effort demandé au moteur.**

## Partie B — Comment dimensionner le câble tracteur d’un téléphérique urbain ?

### QB.1

#### Solution

Dans le modèle initial de l’énoncé, seuls les torons, en acier hautes caractéristiques d’après le DTS2, reprennent l’effort de traction. Le DTS1 donne pour cet acier une résistance de référence de 1 770 MPa. On la divise par le coefficient de sécurité imposé.

$$
\sigma_{\mathrm{adm}}=\frac{R_e}{C_s}
$$

$$
\boxed{\sigma_{\mathrm{adm}}=354\ \mathrm{MPa}}
$$

### QB.2

#### Solution

La contrainte normale est l’effort normal divisé par la section totale résistante des six torons.

$$
S_{\min}=\frac{F_{\max}}{\sigma_{\mathrm{adm}}}
$$

Avec la force de 320 000 N et la contrainte admissible de 354 N·mm⁻², on trouve la section minimale suivante.

$$
\boxed{S_{\min}\approx904\ \mathrm{mm^2}}
$$

### QB.3

#### Solution

Les quatre références de 654 à 837 mm² ont une section insuffisante. Les trois autres satisfont le seuil. Le modèle de 922 mm² est le plus léger des trois, avec une masse linéique de 8,29 kg·m⁻¹. Le câble retenu est donc **6x31WSRx48**, de diamètre 48 mm.

### QB.4

#### Solution

La relation de comportement élastique donne l’allongement relatif.

$$
\varepsilon=\frac{\sigma}{E}
$$

On prend 170 MPa pour la contrainte et 115 000 MPa pour le module de Young équivalent.

$$
\boxed{\varepsilon\approx1{,}48\times10^{-3}}
$$

L’allongement relatif est sans dimension et représente **environ 0,148 %**.

### QB.5

#### Solution

La longueur initiale de la boucle est de 6 000 m. L’allongement total vaut le produit de cette longueur par la déformation relative calculée à la question précédente.

$$
\Delta L=\varepsilon L_0
$$

$$
\boxed{\Delta L\approx8{,}87\ \mathrm{m}}
$$

### QB.6

#### Solution

La poulie déplaçable agit sur deux brins, ce qui permet de reprendre 16 m d’allongement avec une course de 8 m. L’allongement trouvé est inférieur à cette capacité. Il correspond à la course suivante.

$$
x=\frac{\Delta L}{2}
$$

L’allongement calculé avant arrondi donne une course nécessaire **d’environ 4,43 m**, inférieure aux 8 m disponibles. **La course de la poulie est suffisante.**

### QB.7

#### Solution

Les repères du DTS5 pour la simulation à 320 000 N donnent les valeurs suivantes de la contrainte équivalente (von Mises).

- **Torons en acier** (repère dans un toron) — $3{,}50\times10^2\ \mathrm{MPa}$, soit **350 MPa**.
- **Âme en polycarbonate** (repère au centre) — $1{,}302\times10^0\ \mathrm{MPa}$, soit **1,302 MPa**.

### QB.8

#### Solution

Le DTS1 donne 72 MPa pour la résistance de référence du polycarbonate. Le coefficient de sécurité de l’âme s’obtient en la divisant par la contrainte relevée sur le DTS5.

$$
C_{s,\text{âme}}=\frac{R_{e,\mathrm{PC}}}{\sigma_{\text{âme}}}
$$

Le quotient de 72 MPa par 1,302 MPa donne **un coefficient d’environ 55,3**, supérieur à 5.

### QB.9

#### Solution

Le **6x31WSRx48** est le plus léger des câbles proposés répondant au dimensionnement des torons. Sous la charge simulée, la contrainte relevée dans les torons, 350 MPa, reste inférieure aux 354 MPa admissibles. Le coefficient de sécurité de l’âme dépasse également 5. L’allongement étudié de 8,87 m est compensable par le chariot tendeur. **Le choix du câble satisfait donc les critères de résistance, de masse et de compensation de l’allongement étudiés.** L’âme et le remplissage inter-torons en polycarbonate limitent aussi les vibrations et le bruit selon le DTS2.

## Partie C — Comment accélérer progressivement un véhicule à l’arrêt en gare pour atteindre la vitesse du câble tracteur ?

### QC.1

#### Solution

Un moteur entraîne le premier pneu du lanceur. De pneu en pneu, le mouvement de rotation est transmis par **des ensembles de poulies et courroies**. La différence de rayons entre poulie menante et poulie menée augmente la vitesse de rotation à chaque étage.

### QC.2

#### Solution

Sans glissement, les vitesses tangentielles au contact de la courroie sont égales.

$$
\omega_{\mathrm{menante}}R_{\mathrm{menante}}=\omega_{\text{menée}}R_{\text{menée}}
$$

Le rapport de la vitesse de sortie à la vitesse d’entrée est donc le rapport des rayons menant et mené.

$$
r=\frac{R_{\mathrm{menante}}}{R_{\text{menée}}}
$$

En divisant 0,18 m par 0,15 m, on obtient **un rapport d’amplification de 1,2**.

### QC.3

#### Solution

La vitesse du véhicule est celle de la périphérie du pneu au contact avec la traverse.

$$
\boxed{V_{\text{véhicule}}=R_{\mathrm{pneu}}\,\omega_{\mathrm{pneu}}}
$$

Le rayon du pneu vaut 0,20 m d’après le DTS4.

### QC.4

#### Solution

La relation précédente donne la vitesse angulaire à atteindre au dernier pneu.

$$
\omega_{\mathrm{pneu}}=\frac{V_{\text{véhicule}}}{R_{\mathrm{pneu}}}
$$

En divisant 7,5 m·s⁻¹ par 0,20 m, on obtient la valeur suivante.

$$
\boxed{\omega_{\mathrm{pneu}}=37{,}5\ \mathrm{rad\,s^{-1}}}
$$

### QC.5

#### Solution

Pour $n$ pneus, les $n-1$ rapports successifs se multiplient.

$$
r_n=1{,}2^{n-1}
$$

La vitesse angulaire minimale du premier pneu s’obtient en divisant la vitesse angulaire à atteindre au dernier par le rapport total.

$$
\omega_{1,\min}=\frac{\omega_{\mathrm{dernier}}}{r_n}
$$

- **15 pneus.** Le rapport $1{,}2^{14}$ vaut **environ 12,84**. Le premier pneu doit tourner à **au moins 2,92 rad·s⁻¹** à l’arrondi près.
- **20 pneus.** Le rapport $1{,}2^{19}$ vaut **environ 31,95**. Le premier pneu doit tourner à **au moins 1,17 rad·s⁻¹** à l’arrondi près.

### QC.6

#### Solution

Le moteur du premier pneu peut tourner à 20 tr·min⁻¹ au maximum. Avec $N_{\max}$ en tours par minute, sa vitesse angulaire maximale s’écrit comme suit.

$$
\omega_{\max}=\frac{2\pi N_{\max}}{60}
$$

À 20 tr·min⁻¹, on obtient **2,09 rad·s⁻¹**. Le lanceur à 15 pneus demande au moins 2,92 rad·s⁻¹ et dépasse cette limite. Le lanceur à 20 pneus demande au moins 1,17 rad·s⁻¹ et reste dans la plage du moteur. **Il faut retenir le lanceur à 20 pneus** pour atteindre 7,5 m·s⁻¹.

## Bilan

Le Téléo associe un tracé direct et un système tricâble adapté au débit attendu. L’entraînement direct et la modulation de la vitesse réduisent la consommation électrique. Les contrôles portent aussi sur l’accessibilité du parking, la résolution requise pour l’identification et le rôle des deux spoilers dans le confort thermique. En partie spécifique, la répartition des cabines réduit les efforts dus au poids, le câble **6x31WSRx48** répond au dimensionnement étudié et le **lanceur à 20 pneus** atteint la vitesse du câble avec le moteur disponible.
