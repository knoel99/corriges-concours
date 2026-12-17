# Bac technologique STI2D — Bac STI2D 2I2D ITEC 2025 - Station de traitement des eaux usées 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c70aa8cb7058173dbdcf7ce93f93e37845bfe7d7#diff-03ef985cdb1b4e9c0854417487a043836d857e940d7bc5d80b1ec766bfdb3e33) |

## Présentation du sujet

L’épreuve du 10 septembre 2025 (25-2D2IDITECME3) dure 4 h. La partie commune vaut 12 points et porte sur l’implantation et le fonctionnement de la station de traitement des eaux usées de la Feyssine. La partie spécifique ITEC vaut 8 points et porte sur la poche de raclage et les mécanismes d’un dégrilleur pour refus grossiers.

## Partie commune — Analyse des performances de la station de traitement des eaux usées de la Feyssine avec unité de méthanisation

## Partie 1 — Comment la station de la Feyssine permet de répondre aux besoins de la métropole ?

### Q1.1

#### Solution

De 2006 à 2010, la DBO₅ entrante de Saint-Fons dépasse chaque année la charge nominale (DT1). **La station est donc en surcharge avant 2011.** La mise en service de la Feyssine permet de délester Saint-Fons et de traiter la pollution supplémentaire liée à la croissance de la population. D’après le DT1, la charge entrante de Saint-Fons redescend sous la charge nominale de 2011 à 2013.

### Q1.2

#### Solution

Le plan DT3 permet de vérifier les quatre exigences d’implantation du DT2.

| Exigence | Caractéristique du site |
|---|---|
| Accès des semi-remorques | Proximité du boulevard périphérique à deux fois deux voies |
| Rejet des effluents traités | Terrain en bordure du Rhône |
| Collecte des effluents | Collecteur d’égout à proximité |
| Limitation des nuisances | Station à l’écart des zones d’habitation repérées sur le plan |

**Le terrain de la Feyssine satisfait les exigences d’implantation présentées.**

### Q1.3

#### Solution

On multiplie la surface par équivalent-habitant par la capacité $N$ de la station, l’énergie par kilogramme de DBO₅ par la masse $m_{\mathrm{DBO_5}}$ éliminée, et le coût par équivalent-habitant par $N$.

| Case du DR1 | Expression | Application numérique | Valeur à reporter |
|---|---|---|---:|
| Surface du filtre planté de roseaux | $S=sN$ | $10\times 300\,000$ | **3 000 000 m²** |
| Énergie des boues activées à aération prolongée | $E=e\,m_{\mathrm{DBO_5}}$ | $3{,}2\times 17\,100$ | **54 720 kWh** |
| Investissement du biofiltre | $C=cN$ | $2\,142\times 300\,000$ € | **642,6 M€** |

### Q1.4

#### Solution

Le filtre planté de roseaux requiert 3 000 000 m², au-delà des 400 000 m² disponibles. Le traitement par boues activées à aération prolongée (318 000 m²) et le biofiltre (75 000 m²) respectent la contrainte de surface. **On retient le traitement par boues activées à aération prolongée.** Parmi ces deux solutions, c’est celle qui demande le moins d’investissement (68,4 M€ contre 642,6 M€) et d’énergie (54 720 kWh contre 76 950 kWh).

## Partie 2 — Comment la digestion des boues permet d’améliorer les performances d’une STEU dans une démarche de développement durable ?

### Q2.1

#### Solution

Dans le DT5, le seul flux d’énergie représenté pour la **STEU de type 1** est l’électricité entrante, qui alimente le traitement de l’eau et celui des boues.

La **STEU de type 2** reçoit de l’électricité et du gaz du réseau GRDF. Les flux sortants sont l’énergie chimique du biogaz réinjecté et l’énergie thermique dissipée par la torchère en cas de surpression. Une part du biogaz fournit de l’énergie au chauffage du digesteur à l’intérieur de la station.

### Q2.2

#### Solution

Les émissions $I_{\text{élec}}$ s’obtiennent en multipliant l’énergie annuelle consommée $E_{\text{élec}}$ par le facteur d’émission $f_{\text{élec}}$.

$$
I_{\text{élec}}=E_{\text{élec}}f_{\text{élec}}
$$

Le produit de 6 160 000 kWh/an par 0,1 kg éq. CO₂/kWh donne **616 000 kg éq. CO₂/an**, à reporter sur la ligne (1) du DR2 pour le type 1.

### Q2.3

#### Solution

Le crédit d’émissions lié au biogaz injecté est le produit de l’énergie annuelle injectée $E_{\mathrm{bio}}$ par le facteur d’émissions évitées $f_{\mathrm{bio}}$, pris avec un signe négatif dans le bilan.

$$
I_{\mathrm{bio}}=-E_{\mathrm{bio}}f_{\mathrm{bio}}
$$

Avec 5 296 000 kWh/an et 0,2 kg éq. CO₂/kWh, ce crédit vaut **−1 059 200 kg éq. CO₂/an**. Ligne (4) du DR2, le type 1 ne produit pas de gaz et son impact est nul. Le type 2 injecte **5 296 000 kWh/an** et reçoit ce crédit.

### Q2.4

#### Solution

On additionne les cinq postes signés de chaque colonne du DR2. Les nombres ci-dessous sont exprimés en kg éq. CO₂/an.

| Type de STEU | Somme des cinq postes | Total à reporter |
|---|---|---:|
| Type 1, sans digestion | $616\,000+0+89\,005+0+575\,600$ | **1 280 605** |
| Type 2, avec digestion | $760\,000+1\,284\,700+9\,767-1\,059\,200-106\,000$ | **889 267** |

**La digestion réduit le bilan annuel de 391 338 kg éq. CO₂, soit environ 30,6 %.** Le biogaz injecté, la valorisation des boues séchées comme combustible et la diminution des trajets de transport compensent les émissions supplémentaires liées aux consommations d’électricité et de gaz.

La digestion réduit aussi les nuisances olfactives pour les riverains et la vente du biogaz filtré peut procurer une recette à la station.

## Partie 3 — Comment la maîtrise de l’information permet de garantir la sécurité des personnes ?

### Q3.1

#### Solution

Le masque 255.255.0.0 fixe 16 bits de réseau. Les 16 bits d’hôte offrent $2^{16}$ combinaisons, dont deux sont réservées à l’adresse du réseau et à l’adresse de diffusion.

$$
N_{\text{hôtes}}=2^{16}-2
$$

**Le réseau peut adresser 65 534 hôtes.** La conversion de chaque octet du DT6 donne les valeurs suivantes.

| Octet binaire | Décomposition | Décimal |
|---|---|---:|
| 10101100 | $128+32+8+4$ | 172 |
| 00010000 | $16$ | 16 |
| 00110010 | $32+16+2$ | 50 |
| 11001000 | $128+64+8$ | 200 |

**L’adresse de la borne n°1 est 172.16.50.200.**

### Q3.2

#### Solution

On peut attribuer **172.16.50.201** à la borne n°2 en réservant cette adresse à cette seule borne. Elle appartient au réseau 172.16.0.0/16 et à la plage réservée aux bornes Wi-Fi, de 172.16.50.0 à 172.16.50.255 (DT6). Elle est distincte de celle de la borne n°1.

### Q3.3

#### Solution

La plage réservée compte 256 adresses et permet d’adresser les 150 bornes prévues pour couvrir le site. Les détecteurs multigaz portés par les agents peuvent ainsi transmettre une alerte au poste de supervision en temps réel. **L’installation répond au besoin de surveillance du risque d’intoxication et permet une intervention rapide en cas d’alerte.**

## Partie 4 — Comment justifier l’utilisation d’un séparateur de boues biologiques ?

### Q4.1

#### Solution

On complète le DR3 en suivant la chaîne de puissance de la centrifugeuse.

| Liaison dans la chaîne | Énergie transportée |
|---|---|
| Alimentation → variateur de vitesse | Électrique (case déjà renseignée) |
| Variateur de vitesse → moteur | **Électrique** |
| Moteur → multiplicateur à arbres parallèles | **Mécanique de rotation** |
| Multiplicateur → bol et vis conique | **Mécanique de rotation** |

### Q4.2

#### Solution

Un tour vaut $2\pi$ radians et une minute vaut 60 secondes. Pour une fréquence $n$ en tours par minute,

$$
\Omega_{\mathrm{bol}}=\frac{2\pi n}{60}
$$

Pour $n=2\,600\ \mathrm{tr\cdot min^{-1}}$, on obtient **272 rad·s⁻¹**.

### Q4.3

#### Solution

On reprend la valeur imposée de $300\ \mathrm{rad\cdot s^{-1}}$ et les données de masse volumique, de volume et de rayon du DT7.

$$
F_{\mathrm{cb}}=\rho_{\mathrm{boues}}V_{\mathrm{bol}}R_{\mathrm{bol}}\Omega_{\mathrm{bol}}^2
$$

$$
F_{\mathrm{cb}}=1\,200\times 1\times 0{,}335\times 300^2\ \mathrm{N}
$$

$$
\boxed{F_{\mathrm{cb}}=36\,180\ \mathrm{kN}}
$$

### Q4.4

#### Solution

La force calculée sur les boues (36 180 kN) dépasse celle sur l’eau (30 200 kN) de 5 980 kN, soit environ 20 % de la force appliquée à l’eau. Les boues, plus denses, se concentrent contre la paroi du bol, où la vis peut les racler et les évacuer. **La centrifugation permet ainsi de séparer l’eau des boues et d’augmenter leur siccité.**

## Partie 5 — Peut-on valider l’implantation d’une torchère ?

### Q5.1

#### Solution

Pour le fût de diamètre extérieur $D$ et d’épaisseur $e$, le diamètre intérieur est

$$
D_{\mathrm{int}}=D-2e
$$

Avec $D=1{,}500\ \mathrm{m}$ et $e=0{,}010\ \mathrm{m}$, le diamètre intérieur est de 1,480 m. Le volume de matière est le produit de l’aire de la couronne par la hauteur $H$.

$$
V=\frac{\pi H}{4}\bigl(D^2-D_{\mathrm{int}}^2\bigr)
$$

Pour une hauteur de 7 m, on trouve **$V\simeq 0{,}328\ \mathrm{m^3}$**.

### Q5.2

#### Solution

La masse du fût vérifie

$$
m_{\text{fût}}=\rho_{\mathrm{inox}}V
$$

Avec $\rho_{\mathrm{inox}}=8\,000\ \mathrm{kg\cdot m^{-3}}$, on trouve **$m_{\text{fût}}\simeq 2\,621\ \mathrm{kg}$**. Les quatre cornières se partagent le poids du fût et des équipements, en supposant une répartition uniforme.

$$
P_c=\frac{(m_{\text{fût}}+m_{\text{équip}})g}{4}
$$

Pour 1 250 kg d’équipements, **chaque cornière doit supporter environ 9,49 kN**.

### Q5.3

#### Solution

La dalle du DT8 mesure 4,00 m par 2,50 m. Sa surface $S=Ll$ est de **10,0 m²**. On rapporte le poids de la dalle équipée à cette surface pour obtenir la contrainte moyenne.

$$
\sigma_{\mathrm{sol}}=\frac{P_{\text{dalle équipée}}}{S}
$$

Pour un poids de 200 000 N, on obtient **$\sigma_{\mathrm{sol}}=20\,000\ \mathrm{Pa}$**, soit **0,020 MPa**. Cette contrainte est inférieure à la limite de 0,1 MPa. **Le sol peut supporter la dalle équipée dans les conditions de l’étude.**

### Q5.4

#### Solution

**L’installation de la torchère est pertinente et compatible avec la capacité portante du sol étudiée.** La combustion complète du méthane excédentaire le transforme en dioxyde de carbone et en eau. Le méthane ayant un pouvoir de réchauffement bien supérieur à celui du CO₂, cette combustion réduit l’impact climatique du rejet par rapport à l’émission directe de méthane.

## Partie enseignement spécifique — Innovation technologique et éco-conception

## Partie A — Comment minimiser l’impact écologique du matériau choisi ?

### QA.1

#### Solution

Le bilan hors recyclage cumule les postes matériau, fabrication, transport, utilisation et élimination. Le transport et l’élimination sont négligeables dans le DTS3. Pour l’acier inoxydable,

$$
I_{\text{sans recyclage}}=(580+112+753)\ \mathrm{kg}\ \text{de}\ \mathrm{CO_2}
$$

Les trois bilans du DTS3 sont les suivants.

| Matériau | Impact sans recyclage (kg de CO₂) | Crédit de recyclage (kg de CO₂) | Impact avec recyclage (kg de CO₂) |
|---|---:|---:|---:|
| Acier inoxydable | **1 445** | −393 | **1 052** |
| Alliage nickel-chrome | 2 300 | −1 060 | 1 240 |
| Superalliage à base de nickel | 2 236 | −975 | 1 261 |

**L’acier inoxydable est le matériau le moins impactant dans les deux scénarios.** Pour cet acier, le gain relatif $f_{\mathrm{rec}}$ rapporté à l’impact hors recyclage vaut

$$
f_{\mathrm{rec}}=\frac{393}{1\,445}
$$

Le recyclage représente donc **environ 27,2 % de gain**.

### QA.2

#### Solution

Le coefficient de sécurité $C_s$ ramène la limite élastique $R_e$ à la contrainte admissible

$$
\sigma_{\mathrm{adm}}=\frac{R_e}{C_s}
$$

Avec $R_e=170\ \mathrm{MPa}$ et $C_s=2$, on obtient **85 MPa**. On compare les maxima de Von Mises lus sur les échelles du DTS5.

| Épaisseur | Maximum (MPa) | Respect du seuil de 85 MPa |
|---|---:|---|
| 5 mm | 227 | Non |
| 7 mm | 117 | Non |
| 9 mm | 74,9 | Oui |
| 12 mm | 50,2 | Oui |

**On choisit 9 mm**, la plus faible épaisseur qui respecte le critère mécanique.

### QA.3

#### Solution

Le gain de masse relatif est le rapport de la masse économisée à la masse initiale.

$$
f_m=\frac{\Delta m}{m_{\mathrm{initiale}}}
$$

Pour 30 kg économisés sur 150 kg, le gain est de **20 %**. Les postes chiffrés qui varient avec la masse sont le matériau (580 kg de CO₂) et la fabrication (112 kg de CO₂). Le transport et l’élimination sont négligeables, et l’utilisation est indépendante de la masse.

$$
\Delta I=f_m\bigl(I_{\text{matériau}}+I_{\text{fabrication}}\bigr)
$$

En appliquant 20 % à la somme de ces deux postes, on économise **138,4 kg de CO₂**. Rapporté au total de 1 400 kg de CO₂ imposé pour la suite de l’étude, le gain vaut **environ 9,9 %**.

### QA.4

#### Solution

**L’acier inoxydable en 9 mm** combine l’empreinte carbone la plus faible des matériaux étudiés et la plus faible épaisseur admissible dans la simulation. L’allègement réduit les postes liés à la quantité de matière. Le recyclage en fin de vie représente un levier supplémentaire.

## Partie B — Comment valider l’efficacité du dégrilleur ?

### QB.1

#### Solution

Avec les rendements $\eta_m$, $\eta_r$ et $\eta_{\mathrm{treuil}}$ du DTS6, on complète le DRS1.

| Case du DRS1 | Expression, si calculée | Valeur à reporter |
|---|---|---:|
| Puissance électrique $P_e$ | | 2,2 kW |
| Rendement du moteur | | 72 % |
| Rendement du réducteur | | 96 % |
| Rendement du treuil | | 100 % |
| Rendement global $\eta_t$ | $\eta_m\eta_r\eta_{\mathrm{treuil}}$ | **69,12 %** |
| Puissance en sortie du moteur $P_m$ | $\eta_m P_e$ | **1,584 kW** |
| Puissance en sortie du réducteur $P_r$ | $\eta_r P_m$ | **1,521 kW** |
| Puissance en sortie du treuil $P_t$ | $\eta_{\mathrm{treuil}}P_r$ | **1,521 kW** |

### QB.2

#### Solution

La puissance mécanique de l’arbre moteur est le produit du couple $C_m$ par la vitesse angulaire. Le rapport sortie sur entrée du réducteur est de $1/75$.

$$
\omega_m=\frac{P_m}{C_m}
$$

Avec 1 584 W et 10 N·m, on trouve **$\omega_m=158{,}4\ \mathrm{rad\cdot s^{-1}}$**.

$$
\omega_r=\frac{\omega_m}{75}
$$

La vitesse angulaire en sortie du réducteur vaut **$2{,}11\ \mathrm{rad\cdot s^{-1}}$**.

### QB.3

#### Solution

Pour un câble enroulé sur une couche, la distance de l’axe du treuil au centre du câble est la somme du rayon du tambour et du rayon du câble.

$$
R_{\mathrm{enr}}=\frac{D_{\mathrm{treuil}}+d_{\text{câble}}}{2}
$$

Avec des diamètres de 220 mm et 8 mm, **$R_{\mathrm{enr}}=114\ \mathrm{mm}$**. La vitesse du boggie accroché au câble est celle de défilement du câble.

$$
V_{5/1}=R_{\mathrm{enr}}\omega_r
$$

Pour 0,114 m et la vitesse de 2 rad·s⁻¹ imposée pour la suite, on obtient **$V_{5/1}=0{,}228\ \mathrm{m\cdot s^{-1}}$**.

### QB.4

#### Solution

La course entre l’écrêtement (176,22 m) et le radier (165,82 m) vaut 10,40 m (DTS7). Pour la vitesse de 0,25 m·s⁻¹ imposée par l’énoncé, l’étape 2 dure

$$
t_2=\frac{h}{V_{5/1}}
$$

soit **41,6 s**. Le cycle comprend deux parcours de cette durée et deux basculements de 5 s.

$$
T_{\mathrm{cycle}}=t_1+t_2+t_3+t_4
$$

**Le cycle dure 93,2 s.** La durée est inférieure aux 120 s du cahier des charges (DTS8).

### QB.5

#### Solution

Pour une montée à la vitesse retenue de 0,25 m·s⁻¹, l’effort disponible s’obtient en divisant la puissance de 1 500 W par la vitesse.

$$
F_t=\frac{P_t}{V_{5/1}}
$$

On obtient **6 000 N**. La masse des déchets s’ajoute aux 150 kg de la poche et aux 50 kg des autres éléments suspendus.

$$
m_{\text{déchets max}}=\frac{F_t}{g}-m_{\mathrm{poche}}-m_{\mathrm{suspendus}}
$$

La masse maximale calculée est **d’environ 412 kg de déchets**. Le treuil permet donc la remontée des 300 kg de déchets demandés en fonctionnement normal (DTS8).

## Partie C — Comment valider le fonctionnement de la poche de raclage ?

### QC.1

#### Solution

Le palonnier (9) pivote autour de $C$ par rapport au bâti (1). **La trajectoire de $B$ est un arc du cercle de centre $C$ et de rayon $CB$.**

Sur le DRS2, on trace ce cercle au compas puis on prolonge la demi-droite issue de $A$ passant par $B$. Le point $B'$ est la seconde intersection avec le cercle, au-delà de $B$ lorsque la tige sort.

Sur le PDF à la taille de la page, **la longueur $BB'$ tracée mesure environ 44,6 mm**. À l’échelle 1:3, la course réelle $c$ est le triple de la longueur $\ell_{\mathrm{dessin}}$.

$$
c=3\ell_{\mathrm{dessin}}
$$

**La course réelle est d’environ 134 mm.**

### QC.2

#### Solution

Pour une course de 134 mm parcourue par la tige à 30 mm·s⁻¹, le temps d’ouverture se calcule par

$$
t=\frac{c}{V}
$$

**Il vaut environ 4,5 s**, ce qui satisfait le maximum de 5 s fixé par le DTS8. Le retour sur la même course prend la même durée avec une vitesse de rentrée de même valeur.

### QC.3

#### Solution

De la configuration 1 à la configuration 2, le rouleau dévie le câble central alors que la poche est maintenue fermée dans la simulation. **$\Delta L_1=+490\ \mathrm{mm}$** est la longueur supplémentaire qu’exigerait ce cheminement.

De la configuration 2 à la configuration 3, le rouleau garde sa position et la poche pivote en position ouverte. **$\Delta L_2=-490\ \mathrm{mm}$** mesure le raccourcissement du cheminement dû au déplacement de l’accroche sur la poche. Il compense l’augmentation calculée précédemment, et les configurations 1 et 3 ont la même longueur de câble.

### QC.4

#### Solution

Avec $\Delta L=490\ \mathrm{mm}$ et $R=470\ \mathrm{mm}$ (DTS10), on applique la relation de l’énoncé.

$$
\cos\alpha=1-\frac{1}{2}\left(\frac{\Delta L}{R}\right)^2
$$

$$
\boxed{\cos\alpha\simeq 0{,}4565}
$$

La fonction arccosinus donne **$\alpha\simeq 62{,}8^\circ$**. L’angle de basculement appartient à l’intervalle de 60° à 75° requis par le DTS8.

### QC.5

#### Solution

Le poids du contrepoids de masse $m=65\ \mathrm{kg}$ s’applique en $G$ et a pour norme

$$
P=mg
$$

soit **637,65 N**. Le schéma donne $L_h=300\ \mathrm{mm}$ pour le poids et $L_v=25\ \mathrm{mm}$ pour la réaction. L’équilibre des moments en $H$ impose

$$
PL_h=FL_v
$$

$$
F=P\frac{L_h}{L_v}
$$

**La grille exerce sur la poche une force de réaction de 7 652 N environ.**

### QC.6

#### Solution

Les $n$ zones identiques d’aire $s$ donnent la surface de contact totale

$$
S=ns
$$

Pour 36 zones de 420 mm² chacune, on obtient **15 120 mm²**, soit **0,015 12 m²**. La pression moyenne de contact se calcule par

$$
p=\frac{F}{S}
$$

Avec la réaction de la grille calculée précédemment, **$p\simeq 0{,}506\ \mathrm{MPa}$**. Cette pression respecte l’intervalle de **0,4 à 1 MPa** du DTS8.

## Bilan

Le site de la Feyssine satisfait les exigences d’implantation, et la digestion des boues abaisse le bilan carbone calculé. Le réseau de supervision répond au besoin de surveillance du risque gaz, la centrifugation épaissit les boues et la contrainte sur le sol autorise l’implantation étudiée. Le dégrilleur peut être équipé d’une poche en acier inoxydable de 9 mm. Dans les conditions de l’épreuve, son cycle, sa capacité de levage, son angle d’ouverture et sa pression de contact respectent les critères vérifiés.
