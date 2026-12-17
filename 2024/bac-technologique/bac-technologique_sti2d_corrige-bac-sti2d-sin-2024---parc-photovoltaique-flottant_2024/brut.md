# Bac technologique STI2D — Corrigé — Bac STI2D SIN 2024 - Parc photovoltaïque flottant 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/408172b4d30dac2bbf2e78942e0dcc0546e02abe#diff-b064303d616f307acb5cbae1c53f0f22deb0ddb59dbf7a7c09e954c9f037cfd4) |

## Présentation du sujet

La centrale de Saint-Élix-le-Château réunit 34 000 panneaux sur deux îlots du lac du Vignoble. L’étude porte sur la production d’électricité, l’usage du plan d’eau et la surveillance du parc.

L’épreuve de 4 h comporte deux parties indépendantes. La **partie commune** (2 h 30, 12 points) traite de l’environnement, de l’énergie, de la flottaison, de l’ancrage et du réseau. La **partie spécifique SIN** (1 h 30, 8 points) étudie l’acquisition et la transmission des mesures, le diagnostic de production et la vidéosurveillance.

## Partie commune

Les deux îlots occupent 12 ha sur un lac de 27,6 ha. Leur production annuelle de 15 450 MWh sert de référence pour comparer les modes de production.

## Partie 1 — Le parc photovoltaïque flottant permet-il de réduire l’impact environnemental ?

### Q1.1

#### Solution

Dans le mix électrique français de 2021 du DT1, les trois filières dont le facteur d’émission est non nul utilisent **le charbon, le fioul et le gaz**.

### Q1.2

#### Solution

Pour une production annuelle $P$ de 15 450 MWh, la part $p_i$ de chaque filière, écrite en fraction, donne son énergie $W_i$. Son facteur d’émission $f_i$ donne ensuite la masse correspondante.

$$W_i=p_i P$$

$$M_i=f_i W_i$$

**DR1 — Émissions pour un an de production**

| Filière | Part | Énergie (MWh) | Facteur (t éq. CO₂/MWh) | Masse (t éq. CO₂) |
|---|---:|---:|---:|---:|
| Gaz | 6,3 % | 973,35 | 0,429 | 417,57 |
| Charbon | 0,7 % | 108,15 | 0,986 | 106,64 |
| Fioul | 0,4 % | 61,80 | 0,777 | 48,02 |

La masse annuelle du mix pour ces 15 450 MWh se calcule avec les produits non arrondis.

$$M_{\mathrm{tot}}=M_{\mathrm{gaz}}+M_{\text{charbon}}+M_{\mathrm{fioul}}$$

$$M_{\mathrm{tot}}=(417{,}56715+106{,}6359+48{,}0186)\ \mathrm{t}$$

$$M_{\mathrm{tot}}\approx572{,}22\ \mathrm{t}$$

Le DT1 attribue un facteur nul au solaire. À production égale, **le parc évite donc environ 572,2 t éq. CO₂ par an** dans cette comparaison.

### Q1.3

#### Solution

La surface occupée comprend les panneaux et les flotteurs des deux îlots.

$$p=\frac{S_{\text{îlots}}}{S_{\mathrm{lac}}}$$

$$p=\frac{12}{27{,}6}$$

$$\boxed{p\approx43{,}5\,\%}$$

**Le parc couvre moins de 50 % du lac**, comme l’impose le DT3. Les 15,6 ha laissés libres permettent à la lumière de pénétrer dans l’eau et favorisent la photosynthèse.

### Q1.4

#### Solution

À production annuelle par hectare constante pour la centrale au sol, la surface nécessaire pour obtenir l’énergie de Saint-Élix vaut

$$S_{\mathrm{sol}}=S_{\text{Cintegabelle}}\frac{E_{\text{Saint-Élix}}}{E_{\text{Cintegabelle}}}$$

$$S_{\mathrm{sol}}=7{,}19\times\frac{15\,450}{6\,700}\ \mathrm{ha}$$

**DR2 — Comparaison à énergie produite égale**

| Grandeur | Cintegabelle, au sol | Saint-Élix, sur l’eau |
|---|---:|---:|
| Surface du parc existant | 7,19 ha | 12 ha |
| Production annuelle | 6 700 MWh | 15 450 MWh |
| Terres cultivables mobilisées pour 15 450 MWh par an | 16,58 ha | 0 ha |

**L’implantation flottante épargne environ 16,58 ha de terres cultivables.**

### Q1.5

#### Solution

**DR3 — Évaluation des deux installations**

| Critère | Flottant | Au sol | Justification |
|---|:---:|:---:|---|
| Température et production | + | − | L’eau rafraîchit les panneaux, ce qui favorise la production. |
| Occupation des terres cultivables | + | − | À énergie annuelle égale, les îlots occupent le lac et préservent 16,58 ha de terres. |
| Faune et flore | 0 | 0 | Les nuisances sont limitées dans les deux cas, avec des mesures compensatoires telles que haies et nichoirs. |
| Impact visuel | + | − | Les îlots dépassent l’eau de 44 cm au plus. Les panneaux au sol inclinés à 30° sont plus visibles. |
| Maintenance | − | + | Les passerelles et l’humidité rendent les interventions sur l’eau plus difficiles. |

**Le parc flottant est le moins impactant selon cette grille.** Il présente trois avantages, un critère neutre et un inconvénient lié à l’entretien.

### Q1.6

#### Solution

**Oui, pour les critères étudiés.** Par rapport au mix du DT1, les 572,2 t éq. CO₂ évitées par an dépassent l’objectif de réduction de 12 t par an du DT3. Par rapport au parc terrestre, la centrale préserve environ 16,6 ha cultivables. Elle laisse plus de la moitié du lac libre, même si elle modifie localement l’éclairement de l’eau. Le calcul des émissions porte sur la production électrique selon le DT1 et ne couvre pas tout le cycle de vie.

## Partie 2 — Comment optimiser la production d’énergie électrique dans l’espace disponible du plan d’eau ?

### Q2.1

#### Solution

Chaque panneau SPR-Max3-425 fournit une puissance crête nominale de 425 Wc. Pour $N$ panneaux identiques,

$$P_c=N P_{\mathrm{module}}$$

$$P_c=34\,000\times425\ \mathrm{Wc}$$

$$\boxed{P_c=14{,}45\ \mathrm{MWc}}$$

La puissance installée dépasse de 1,45 MWc les 13 MWc annoncés.

### Q2.2

#### Solution

Le DT4 garantit au moins 92 % de la puissance initiale après 25 ans.

$$P_{c25}=0{,}92\,P_c$$

$$P_{c25}=0{,}92\times14{,}45\ \mathrm{MWc}$$

$$\boxed{P_{c25}=13{,}294\ \mathrm{MWc}}$$

**L’exigence de 13 MWc au minimum à 25 ans est respectée**, avec une marge de 294 kWc.

### Q2.3

#### Solution

Sur le DR4, **le jour, la centrale injecte de l’énergie dans le réseau**. Les flèches vont des panneaux jusqu’au réseau de distribution.

```text
Chaîne de panneaux
        ↓
     Onduleur
        ↓
Transformateur 400 V / 20 kV
        ↓
 Poste de livraison
        ↓
Réseau de distribution 20 kV
```

Le trajet d’alimentation des auxiliaires indiqué sur le DR4 correspond au fonctionnement de nuit. Il va du réseau vers les auxiliaires via le poste de livraison.

### Q2.4

#### Solution

| Liaison du DR4 | Nature du flux |
|---|---|
| Panneaux vers onduleur | **DC BT** — continu basse tension |
| Onduleur vers transformateur | **AC BT** — alternatif basse tension, 400 V |
| Transformateur vers poste de livraison puis réseau | **AC HTA** — alternatif haute tension, 20 kV |

**L’onduleur convertit le continu des panneaux en alternatif synchronisé avec le réseau.** Le transformateur élève ensuite la tension de 400 V à 20 kV.

### Q2.5

#### Solution

La puissance crête de la rangée vaut $P_{\text{rangée}}=20\,P_{\mathrm{module}}$, soit 8 500 Wc. Le DT5 indique des cellules monocristallines et les modules sont installés sur flotteurs.

**DR5 — Paramètres de la simulation PVGIS**

| Paramètre | Valeur à sélectionner ou à saisir |
|---|---|
| Technologie | Silicium monocristallin |
| Montage | À l’air libre |
| Puissance crête | 8,5 kWc |
| Inclinaison | 11° |
| Azimut | 15° |

### Q2.6

#### Solution

Pour une rangée de 20 panneaux inclinés à 11°, la ligne « Total » de la colonne $E_m$ du DT8 donne la valeur à reporter sur le DR6.

$$\boxed{E_{\mathrm{an}}=10\,002{,}5\ \mathrm{kWh}}$$

### Q2.7

#### Solution

La figure 4 cote le pas en centimètres. On divise donc les valeurs 158, 205 et 251 du DR6 par 100 pour obtenir les distances en mètres. Le ratio d’une rangée vaut

$$R_A=\frac{E_{\mathrm{an}}}{D_p}$$

Pour la première configuration, on obtient

$$R_A(11^\circ)=\frac{10\,002{,}5}{1{,}58}\ \mathrm{kWh\,m^{-1}}$$

**DR6 — Production annuelle rapportée au pas entre rangées**

| Inclinaison | $D_p$ (m) | $E_{\mathrm{an}}$ (kWh) | $R_A$ (kWh par mètre) |
|---|---:|---:|---:|
| 11° | 1,58 | 10 002,5 | **6 330,7** |
| 22° | 2,05 | 12 673 | **6 182,0** |
| 35° | 2,51 | 13 053 | **5 200,4** |

### Q2.8

#### Solution

La rangée à 35° produit le plus d’énergie à elle seule, mais son espacement de 2,51 m limite le nombre de rangées. À 11°, l’ombre portée est plus courte et les rangées peuvent être rapprochées. **À emprise disponible fixée et à longueur de rangée identique, le couple 11° et 1,58 m maximise la production par mètre parmi les trois configurations.**

## Partie 3 — Comment maintenir des modules photovoltaïques en surface d’un plan d’eau en toute sécurité et en minimisant les impacts environnementaux ?

### Q3.1

#### Solution

Le DR7 se complète en suivant la transmission des efforts depuis les panneaux jusqu’au support final.

- **Solution 2, sur pilotis** — Panneaux → fixations → plancher → **pilotis** → **fond de l’étang**.
- **Solution 3, suspendue** — Panneaux → fixations → **plancher** → câbles → **piliers** → rives gauche et droite.

### Q3.2

#### Solution

La largeur du rectangle du DT10 est la somme des deux largeurs cotées. Avec les dimensions en mètres,

$$S=(l_1+l_2)L$$

$$S=(1{,}046+0{,}758)\times1{,}812\ \mathrm{m^2}$$

$$S=3{,}268848\ \mathrm{m^2}$$

Deux ouvertures de surface $S_1$ et quatre de surface $S_2$ laissent passer la lumière. La surface masquée par un ensemble vaut donc

$$S_m=S-2S_1-4S_2$$

$$S_m=(3{,}268848-2\times0{,}063248-4\times0{,}035140)\ \mathrm{m^2}$$

$$S_m=3{,}001792\ \mathrm{m^2}$$

**Chaque rectangle de 3,27 m² masque environ 3,00 m².** En conservant la surface unitaire non arrondie pour le parc entier,

$$S_{mt}=N S_m$$

$$S_{mt}=34\,000\times3{,}001792\ \mathrm{m^2}$$

**Le masque total est d’environ 102 000 m², soit 10,2 ha.**

### Q3.3

#### Solution

**La centrale limite l’évaporation.** Les panneaux et les flotteurs réduisent la surface directement ensoleillée. Les flotteurs blancs réfléchissent une partie du rayonnement, ce qui réduit l’apport de chaleur. Sous les modules, le vent renouvelle moins vite l’air au contact de l’eau. Cet air reste plus humide, ce qui freine l’évaporation.

### Q3.4

#### Solution

Le flotteur comporte une ouverture formée d’un rectangle de dimensions $a$ et $d$ et de deux demi-disques de diamètre $d$. La surface d’appui est donc

$$S_a=L\ell-ad-\frac{\pi d^2}{4}$$

$$S_a=\left(1{,}890\times0{,}980-0{,}631\times0{,}315-\frac{\pi\times0{,}315^2}{4}\right)\mathrm{m^2}$$

$$\boxed{S_a\approx1{,}576\ \mathrm{m^2}}$$

### Q3.5

#### Solution

Avec la surface imposée de 1,60 m², le volume d’eau déplacé est $S_a h_i$. À l’équilibre, la poussée d’Archimède compense le poids.

$$\rho S_a h_i g=mg$$

$$h_i=\frac{m}{\rho S_a}$$

$$h_i=\frac{34{,}4}{1\,000\times1{,}60}\ \mathrm{m}$$

$$\boxed{h_i=21{,}5\ \mathrm{mm}}$$

### Q3.6

#### Solution

**La structure flotte à la charge étudiée.** L’immersion de 21,5 mm est inférieure aux 150 mm d’épaisseur du flotteur. Il reste donc 128,5 mm au-dessus de l’eau à l’équilibre.

## Partie 4 — Comment stabiliser la position de la centrale sur le lac, éviter sa dérive ?

### Q4.1

#### Solution

La ligne « La rafale maximale de vent » de la fiche de Palaminy (DT11) donne, pour le record relevé en décembre 2011,

$$\boxed{V_{\max}=33{,}7\ \mathrm{m\,s^{-1}}}$$

### Q4.2

#### Solution

Sur le DT12, on reporte 33,7 m/s en abscisse et on lit l’ordonnée à l’intersection de la verticale avec la courbe. Pour le vent de nord-ouest sur l’îlot Sud, on obtient un effort entre 200 et 225 kN. On retient

$$\boxed{F_v\approx214\ \mathrm{kN}}$$

### Q4.3

#### Solution

Le couple moyen mesuré de 6 700 N·m se situe entre les lignes 6 404 et 7 294 N·m du DT13. On retient **6 404 N·m**, la valeur tabulée immédiatement inférieure, afin de ne pas surestimer la résistance du pieu d’essai L5K-200.

### Q4.4

#### Solution

Sur cette ligne du DT13, la capacité en compression est de 94,5 kN. L’arrachement sollicite le pieu en traction. La colonne « Capacité en tension » donne

$$\boxed{T_{A,\mathrm{L5K}}=47{,}3\ \mathrm{kN}}$$

### Q4.5

#### Solution

L’angle de 12° est mesuré par rapport à l’horizontale. La composante mobilisable par pieu est donc

$$T_H=T_{A,\mathrm{L5K}}\cos(12^\circ)$$

$$T_H=47{,}3\cos(12^\circ)\ \mathrm{kN}$$

$$\boxed{T_H\approx46{,}3\ \mathrm{kN}}$$

Pour que la somme des composantes horizontales compense le vent, il faut $nT_H\geq F_v$.

$$\frac{F_v}{T_H}=\frac{214}{47{,}3\cos(12^\circ)}$$

$$\frac{F_v}{T_H}\approx4{,}63$$

**Il faut au minimum cinq pieux** pour le cas étudié. Quatre reprennent environ 185 kN et cinq environ 231 kN.

## Partie 5 — Comment structurer le réseau de communication ?

### Q5.1

#### Solution

Le logiciel de supervision SCADA reçoit **un flux d’informations numériques**. Le DT7 indique qu’il récupère les données de production numérisées avant de les afficher à l’exploitant.

### Q5.2

#### Solution

Le masque `/27` vaut `255.255.255.224`. Sur le réseau `172.16.64.0/27`, les adresses d’hôtes vont de `172.16.64.1` à `172.16.64.30`. Les terminaisons 2, 6 et 30 sont déjà affectées au serveur DNS, à la station météo et au routeur.

**Une adresse possible pour la caméra 2 est `172.16.64.5/27`**, sous réserve qu’elle soit libre.

### Q5.3

#### Solution

La figure 8 montre **trois clients** au sens de l’énoncé, les deux caméras et la station météo. Avec le serveur DNS, il y a quatre équipements terminaux représentés. Le routeur relie les deux réseaux.

- Le **LAN**, réseau local Ethernet, relie les équipements du site et permet la consultation sur place.
- Le **WAN**, réseau étendu, donne accès à Internet par le routeur et permet la supervision à distance.

## Partie spécifique — Systèmes d’information et numérique

Les pyranomètres fournissent les mesures d’irradiance nécessaires au suivi des panneaux. Le superviseur compare ensuite la puissance attendue à la puissance mesurée. Deux caméras complètent la surveillance du site.

## Partie A — Le choix du capteur d’irradiance est-il judicieux ?

### QA.1

#### Solution

Le pyranomètre SR20-D2 dispose de deux sorties (DTS1).

- La sortie **analogique de 4 à 20 mA** représente une irradiance de **0 à 1 600 W/m²**.
- La sortie **numérique Modbus RTU sur RS-485** transmet l’irradiance et la température du boîtier.

### QA.2

#### Solution

La caractéristique du DRS1 est le **segment** reliant les deux extrémités de l’échelle. Avec $I_c$ en mA et $E$ en W/m², la relation est affine.

$$I_c=I_{\min}+\frac{I_{\max}-I_{\min}}{E_{\max}}E$$

$$\boxed{I_c=4+0{,}010\,E}$$

| Irradiance $E$ (W/m²) | 0 | 800 | 1 600 |
|---|---:|---:|---:|
| Courant $I_c$ (mA) | 4 | 12 | 20 |

```text
     Ic (mA)
20   │                               ●
     │                           ╱
16   │                       ●
     │                   ╱
12   │               ●
     │           ╱
 8   │       ●
     │   ╱
 4   ●
     │
 0   └───────┬───────┬───────┬───────┬──→ E (W/m²)
     0      400     800    1 200   1 600
```

### QA.3

#### Solution

Pour une irradiance de 825 W/m², la caractéristique donne

$$I_c=(4+0{,}010\times825)\ \mathrm{mA}$$

$$I_c=12{,}25\ \mathrm{mA}$$

Le voltmètre mesure la tension aux bornes de la résistance de **120 Ω** précisée en A.3.

$$U_e=RI_c$$

$$U_e=120\times12{,}25\times10^{-3}\ \mathrm{V}$$

$$\boxed{U_e=1{,}47\ \mathrm{V}}$$

Le courant maximal de 20 mA correspond à 1 600 W/m².

$$U_{e,\max}=RI_{\max}$$

$$U_{e,\max}=120\times20\times10^{-3}\ \mathrm{V}$$

$$\boxed{U_{e,\max}=2{,}40\ \mathrm{V}}$$

### QA.4

#### Solution

À irradiance nulle, la tension vaut 0,48 V. Elle atteint 2,40 V en pleine échelle. Pour $U_e$ en volts et $E$ en W/m², la caractéristique s’écrit

$$U_e=0{,}48+0{,}0012\,E$$

**Chaque tension de cette plage correspond à une seule irradiance.** Le capteur placé dans le plan du module convient donc à la mesure nécessaire au diagnostic.

## Partie B — Comment transmettre l’information de température dans la zone photovoltaïque ?

### QB.1

#### Solution

Sur le DRS2, les deux SR20-D2 sont raccordés **en parallèle à la même alimentation et à la même paire RS-485**.

| Liaison | SR20-D2 n° 1 | SR20-D2 n° 2 |
|---|---|---|
| Alimentation externe +10 V | Alimentation + | Alimentation + |
| Retour 0 V | Alimentation − | Alimentation − |
| RS-485 B/B′ du maître | Donnée + | Donnée + |
| RS-485 A/A′ du maître | Donnée − | Donnée − |
| Blindage de la paire | Écran | Écran |

Le commun du bus est relié au 0 V de l’alimentation et mis à la terre en un seul point, côté maître. L’écran entoure la paire de données.

### QB.2

#### Solution

**La transmission est en semi-duplex (half-duplex).** Le maître et les capteurs utilisent la même paire pour émettre et recevoir. Le maître envoie sa demande, puis l’esclave interrogé répond à son tour.

### QB.3

#### Solution

Le maître interroge l’esclave n° 2, d’adresse hexadécimale `40`. Celui-ci renvoie un registre de 16 bits, soit deux octets de données, `08` et `C2`.

| Case du DRS3 | Valeur hexadécimale |
|---|:---:|
| Adresse dans la requête | **`40`** |
| Adresse dans la réponse | **`40`** |
| Nombre d’octets de données renvoyés | **`02`** |

### QB.4

#### Solution

L’octet `C2` s’écrit `1100 0010` en binaire, poids fort à gauche. On transmet le bit de poids faible en premier. Les données contiennent trois bits à 1, donc **le bit de parité paire vaut 1**.

**DRS4 — Niveaux successifs, du premier au dernier intervalle de bit**

| Départ | b₀ | b₁ | b₂ | b₃ | b₄ | b₅ | b₆ | b₇ | Parité | Arrêt |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |

Le tracé utilise D pour le départ, P pour la parité et A pour l’arrêt.

```text
      D  b0  b1  b2  b3  b4  b5  b6  b7   P   A
1 ──┐       ┌───┐               ┌───────────────
    │       │   │               │
0   └───────┘   └───────────────┘                → temps
```

La ligne est au niveau 1 avant le bit de départ.

### QB.5

#### Solution

Un caractère série contient un bit de départ, huit bits de données, un bit de parité et un bit d’arrêt, soit **11 bits**. À un débit $D$ de 19 200 bit/s, sa durée vaut

$$T=\frac{N}{D}$$

$$T=\frac{11}{19\,200}\ \mathrm{s}$$

$$\boxed{T\approx572{,}9\ \mathrm{\mu s}}$$

La réponse contient un octet d’adresse, un de fonction, un de comptage, deux de données et deux de contrôle CRC. Ses sept octets représentent 77 bits transmis avec l’encadrement série.

$$D_R=7T$$

$$D_R=\frac{77}{19\,200}\ \mathrm{s}$$

$$\boxed{D_R\approx4{,}01\ \mathrm{ms}}$$

### QB.6

#### Solution

L’octet de poids fort `08` et l’octet de poids faible `C2` forment le mot hexadécimal `08C2`.

$$n=8\times16^2+12\times16+2$$

$$n=2\,242$$

Avec une résolution de 0,01 °C par unité, la température du boîtier est

$$T_B=n\times0{,}01\ ^\circ\mathrm{C}$$

$$\boxed{T_B=22{,}42\ ^\circ\mathrm{C}}$$

### QB.7

#### Solution

**Le maître interroge les capteurs par Modbus RTU sur un bus RS-485 à deux fils, en semi-duplex à 19 200 bit/s.** L’adresse désigne le capteur interrogé. La parité paire contrôle chaque caractère et le CRC sert à détecter des erreurs dans la trame. La réponse de température occupe le bus pendant environ 4 ms, hors requête et temps d’attente.

## Partie C — Comment identifier un problème de production électrique sur un module photovoltaïque ?

### QC.1

#### Solution

On relève les maxima des cinq courbes puissance-tension du DTS3. Reportés en fonction de l’irradiance, ils sont proches d’une droite passant par l’origine. La puissance maximale attendue est **presque proportionnelle à l’irradiance**. À la température de référence, le module délivre 395 W pour 1 000 W/m².

$$k=\frac{P_{\text{réf}}}{E_{\text{réf}}}$$

$$k=\frac{395}{1\,000}\ \mathrm{m^2}$$

Le modèle donne, pour $E$ en W/m² et $P_a$ en watts,

$$\boxed{P_a\approx0{,}395\,E}$$

**DRS5 — Maxima lus sur le DTS3 et valeurs du modèle**

| $E$ (W/m²) | 0 | 200 | 400 | 600 | 800 | 1 000 | 1 200 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Maximum lu (W) | — | ≈ 70 | ≈ 160 | ≈ 230 | ≈ 325 | ≈ 395 | — |
| $P_a$ du modèle (W) | 0 | 79 | 158 | 237 | 316 | 395 | 474 |

On trace le segment de l’origine au point correspondant à 1 000 W/m², puis son prolongement en pointillés jusqu’à 1 200 W/m².

```text
     Pa (W)
474  │                                   ○
     │                                ·
395  │                             ●
     │                          ╱
316  │                       ●
     │                    ╱
237  │                 ●
     │              ╱
158  │           ●
     │        ╱
 79  │     ●
     │  ╱
  0  ●─────┬─────┬─────┬─────┬─────┬─────┬──→ E (W/m²)
     0    200   400   600   800  1 000 1 200
```

### QC.2

#### Solution

Le DRS6 complété pour un cycle de contrôle donne l’algorithme suivant.

```text
Début
    Répéter
        Lire Int
    Jusqu’à Int = 1
    Mesurer E
    Mesurer Ip
    Mesurer Up
    Pa ← E × k
    Pp ← Up × Ip
    Si Pp < 0,90 × Pa alors
        Afficher « Production trop faible »
    Fin si
Fin
```

**L’alerte est émise uniquement en dessous de 90 % de la puissance attendue.**

### QC.3

#### Solution

À irradiance constante de 1 000 W/m², l’écart de température est de 10 °C. Avec le coefficient relatif $\gamma$ de −0,36 % par degré,

$$\Delta P=\gamma\,P_{a25}\,\Delta T$$

$$\Delta P=\frac{-0{,}36}{100}\times395\times10\ \mathrm{W}$$

$$\Delta P=-14{,}22\ \mathrm{W}$$

La **perte est de 14,22 W**. La nouvelle puissance et son seuil d’alerte valent

$$P_{a35}=P_{a25}+\Delta P$$

$$\boxed{P_{a35}=380{,}78\ \mathrm{W}}$$

$$P_{\mathrm{seuil}}=0{,}90\,P_{a35}$$

$$\boxed{P_{\mathrm{seuil}}\approx342{,}7\ \mathrm{W}}$$

### QC.4

#### Solution

**Une baisse de puissance ne suffit pas à établir un défaut.** Une moindre irradiance réduit la puissance disponible. À irradiance inchangée, l’échauffement des cellules la réduit également. Il faut comparer la puissance mesurée à celle attendue pour l’irradiance et la température des cellules au même instant.

## Partie D — Comment surveiller le site 24 h sur 24 ?

### QD.1

#### Solution

La barre de longueur $l_0$ sur le plan représente 500 m. Pour un rayon de longueur mesurée $l_i$ sur la même reproduction,

$$R_i=500\,\frac{l_i}{l_0}\ \mathrm{m}$$

Avec 2,2 cm pour la barre et respectivement 2,4 cm et 3,5 cm pour les rayons, on obtient

$$R_1=500\times\frac{2{,}4}{2{,}2}\ \mathrm{m}$$

$$\boxed{R_1\approx545{,}5\ \mathrm{m}}$$

$$R_2=500\times\frac{3{,}5}{2{,}2}\ \mathrm{m}$$

$$\boxed{R_2\approx795{,}5\ \mathrm{m}}$$

Ces portées dépendent de la précision de la lecture graphique.

### QD.2

#### Solution

Les deux caméras identiques doivent convenir au rayon le plus grand, soit environ 796 m. D’après le DTS5, l’objectif de 35 mm ne reconnaît un véhicule que jusqu’à 686 m. Celui de **50 mm** permet la **détection d’un humain à 1 471 m** et la **reconnaissance d’un véhicule à 980 m**.

La première référence satisfaisant les deux critères est **`DH-TPC-BF8621P/N-B50Z45`**, à installer en deux exemplaires.

### QD.3

#### Solution

Pour $n_x$ colonnes, $n_y$ lignes et trois octets par pixel RVB, la taille brute vaut

$$S=n_x n_y\times3$$

$$S=1\,280\times1\,024\times3\ \text{octets}$$

On obtient 3 932 160 octets, soit **3,93216 Mo par image** en unités décimales.

### QD.4

#### Solution

Avec une cadence $f$ de 25 images par seconde et un facteur de compression $c$ de 110, le débit d’une caméra est

$$D_v=\frac{Sf}{c}$$

$$D_v=\frac{3{,}93216\times25}{110}\ \mathrm{Mo/s}$$

$$\boxed{D_v\approx0{,}8937\ \mathrm{Mo/s}}$$

### QD.5

#### Solution

Chaque carte de 256 Go offre une capacité $C$ de 256 000 Mo. Pour une caméra, en conservant le débit non arrondi,

$$t=\frac{C}{D_v}$$

$$t=\frac{256\,000\times110}{3{,}93216\times25\times3\,600}\ \mathrm{h}$$

$$\boxed{t\approx79{,}57\ \mathrm{h}}$$

### QD.6

#### Solution

**La surveillance sur 24 h est possible dans les conditions étudiées.** Le modèle hybride dispose d’une voie visible et d’une voie thermique utilisable la nuit, avec détection d’incendie et alarme. Les deux portées requises sont couvertes.

Le volume journalier d’une caméra vaut

$$V_{\mathrm{jour}}=D_v\times24\times3\,600$$

$$V_{\mathrm{jour}}\approx77\,213\ \mathrm{Mo}$$

Ces 77,2 Go tiennent sur la carte de 256 Go. Pour poursuivre l’enregistrement au-delà des 79,6 h disponibles, il faut transférer les images ou écraser les plus anciennes.

## Bilan

La centrale couvre **43,5 % du lac** et garantit encore **13,294 MWc à 25 ans**. L’inclinaison de 11° permet de rapprocher les rangées. L’immersion calculée est de **21,5 mm** et l’îlot Sud requiert **cinq pieux** pour l’effort de vent étudié.

Le système de supervision relie la production aux conditions de mesure. À 35 °C et 1 000 W/m², le module de 395 Wc déclenche une alerte en dessous de **342,7 W**. La capacité d’enregistrement estimée atteint **79,6 h par caméra**.
