# Bac technologique STI2D — Bac STI2D ITEC 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/11f62323d28dc01929faaa479c89a43cbf3ce8c2#diff-7e70e418d479599f1aec3eb6d0b94b327d7c71754b857eaeb509bb288d763839) |

## Présentation du sujet

L’épreuve de quatre heures porte sur le Complexe International Multisports et Escalade de Troyes. La partie commune (12 points, 2 h 30 indicatives) traite du transport des athlètes, du choix d’un matériau de structure, du renouvellement d’air, du marquage lumineux et du réseau informatique. La partie spécifique ITEC (8 points, 1 h 30 indicative) étudie le corps d’un mousqueton et la caméra motorisée de l’esplanade. Les deux parties sont indépendantes.

## Partie commune

## Partie 1 — Comment le projet du complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

### Q1.1

#### Solution

- **Environnement.** Les circuits courts d’approvisionnement réduisent les distances parcourues par les matériaux de construction et les émissions de GES associées à leur transport.
- **Société.** L’aire multisports adaptée au handisport facilite l’accès à la pratique sportive pour les personnes en situation de handicap.
- **Économie.** Les stages et les compétitions génèrent une activité locale dans l’hébergement, la restauration et le tourisme.

### Q1.2

#### Solution

Pour un véhicule, la consommation sur la distance $d$ se calcule en multipliant la consommation aux 100 km par $d/(100\ \mathrm{km})$.

| Véhicule | Application pour 186 km | Consommation par véhicule |
|---|---:|---:|
| Car | $30{,}5\times186/100$ | **56,73 L de gazole** |
| Van électrique | $20{,}8\times186/100$ | **38,688 kWh d’électricité** |

### Q1.3

#### Solution

Le nombre de véhicules est le quotient du nombre de personnes par la capacité d’un véhicule, arrondi à l’entier supérieur. Il faut **2 cars** ($91/61\approx 1{,}49$) ou **13 vans** ($91/7=13$).

Le coût énergétique est le produit du nombre de véhicules, de la consommation par véhicule et du prix unitaire.

| Mode | Calcul du coût pour 91 personnes | Coût énergétique |
|---|---:|---:|
| Cars | $2\times56{,}73\times1{,}90$ | **215,57 €** |
| Vans | $13\times38{,}688\times0{,}2062$ | **103,71 €** |

### Q1.4

#### Solution

Le car consomme $c=0{,}305\ \mathrm{L\,km^{-1}}$. Le produit par l’énergie fournie par litre $e_{\mathrm{gazole}}$ donne l’énergie finale par kilomètre. Il faut diviser par le rendement de raffinage $\eta$ pour remonter à l’énergie primaire.

$$
e_{\mathrm{p,car}}=\frac{c\,e_{\mathrm{gazole}}}{\eta}
$$

$$
e_{\mathrm{p,car}}=\frac{0{,}305\times9{,}82}{0{,}94}\ \mathrm{kWh_{ep}\,km^{-1}}
$$

$$
\boxed{e_{\mathrm{p,car}}\approx3{,}186\ \mathrm{kWh_{ep}\,km^{-1}}}
$$

À pleine capacité, on divise le résultat par le nombre de places. Pour le trajet réel, on rapporte la consommation kilométrique de l’ensemble des véhicules aux 91 passagers.

| Mode | À pleine capacité (kWhₑₚ/km/passager) | Pour la délégation (kWhₑₚ/km/passager) |
|---|---:|---:|
| Cars | $3{,}186/61\approx 0{,}0522$ | $2\times3{,}186/91\approx 0{,}0700$ |
| Vans | $0{,}71/7\approx 0{,}1014$ | $13\times0{,}71/91\approx 0{,}1014$ |

### Q1.5

#### Solution

Pour $n$ véhicules, l’énergie primaire du trajet est $E_{\mathrm p}=n\,d\,e_{\mathrm p}$. En gardant la valeur non arrondie pour le car, on obtient **1 185,29 kWhₑₚ** pour les deux cars et **1 716,78 kWhₑₚ** pour les treize vans.

### Q1.6

#### Solution

Les deux cars émettent au total $2\times186\times1\,409$ g éq. CO₂, soit **524,15 kg éq. CO₂** en phase d’utilisation. Avec le facteur d’émission fourni, les vans électriques émettent **0 kg éq. CO₂** pendant cette phase.

Les vans ont le coût énergétique le plus bas et les émissions en utilisation les plus faibles. Les cars consomment environ 531 kWhₑₚ de moins. **Le choix des vans est justifié si l’on privilégie le coût et les émissions en utilisation.** Le classement sur le cycle de vie demanderait aussi les données de production de l’énergie, des véhicules et des batteries.

Augmenter le taux de remplissage, éviter les trajets à vide ou recourir au train pour la plus grande partie du déplacement sont d’autres leviers de réduction de l’impact du transport.

## Partie 2 — Comment choisir, dans une démarche d’éco-conception, les matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

### Q2.1

#### Solution

Le DT2 donne une longueur maximale de **7 m en pin massif** et de **45 m en pin lamellé-collé**. Le lamellé-collé permet donc de réaliser le poteau de **12 m** en un seul élément à partir de lamelles assemblées.

### Q2.2

#### Solution

Avec la section $S$ en mètres carrés, le volume est $V=SL$. La masse est $m=\rho V$.

| Matériau (DR1) | Section (m²) | Volume pour 12 m (m³) | Masse (kg) |
|---|---:|---:|---:|
| Bois lamellé-collé | 0,120 | **1,44** | **619,2** |
| Acier de construction | 0,008 | **0,096** | **753,6** |
| Béton armé ultra haute performance | 0,160 | **1,92** | **4 800** |

### Q2.3

#### Solution

La figure 3 donne une charge en tête de $19\,600\ \mathrm N$. La section au pied supporte cette charge et le poids de tout le poteau. Avec $g=9{,}81\ \mathrm{N\,kg^{-1}}$, la contrainte de compression en valeur absolue s’obtient par

$$
\sigma=\frac{F+mg}{S}
$$

| Matériau | Effort au pied (N) | Section (mm²) | Contrainte (MPa) |
|---|---:|---:|---:|
| Bois lamellé-collé | 25 674,35 | 120 000 | **0,214** |
| Acier de construction | 26 992,82 | 8 000 | **3,37** |
| Béton armé ultra haute performance | 66 688 | 160 000 | **0,417** |

### Q2.4

#### Solution

La contrainte admissible avec un coefficient de sécurité $C_s$ vaut $\sigma_{\mathrm{adm}}=R_e/C_s$, où $R_e$ est la limite élastique du DR1.

| Matériau | Contrainte calculée (MPa) | Contrainte admissible pour $C_s=2$ (MPa) | Vérification |
|---|---:|---:|---|
| Bois lamellé-collé | 0,214 | 16 | $0{,}214<16$ |
| Acier de construction | 3,37 | 147,5 | $3{,}37<147{,}5$ |
| Béton armé ultra haute performance | 0,417 | 30 | $0{,}417<30$ |

**Les trois matériaux conviennent en compression simple dans le modèle de l’énoncé.** La masse influe sur la manutention et les charges d’appui. Le bilan carbone, le coût et les contraintes de mise en œuvre comptent également dans le choix du poteau.

### Q2.5

#### Solution

Le classement favorise la masse la plus faible, la contrainte admissible du matériau la plus élevée et le bilan carbone le plus faible. On applique l’échelle de 3 à 1 du DR2.

| Matériau | Masse | Performances mécaniques | Bilan carbone | Total |
|---|---:|---:|---:|---:|
| Bois lamellé-collé | 3 | 1 | 3 | **7** |
| Acier de construction | 2 | 3 | 1 | **6** |
| Béton armé ultra haute performance | 1 | 2 | 2 | **5** |

### Q2.6

#### Solution

La contrainte du bois lamellé-collé (0,214 MPa) est inférieure à sa limite admissible (16 MPa). C’est la solution la plus légère. En multipliant le bilan carbone massique du DR1 par la masse en tonnes, on obtient environ **−29,2 kg éq. CO₂** par poteau de bois, contre **+763 kg** pour le béton armé et **+1 666 kg** pour l’acier. **Le lamellé-collé constitue le meilleur compromis selon les critères du DR2, avec 7 points sur 9.**

## Partie 3 — Comment assurer efficacement le renouvellement d’air dans le bâtiment « CIME » ?

### Q3.1

#### Solution

Le DT3 prescrit $25\ \mathrm{m^3\,h^{-1}}$ par sportif et $18\ \mathrm{m^3\,h^{-1}}$ par spectateur. Le basket compte $2(5+12)=34$ joueurs et remplaçants sur les deux équipes, et le handball en compte $2(7+7)=28$. On retient l’effectif maximal de quatre joueurs pour le tennis.

| Sport (DR3) | Sportifs | Débit pour les sportifs (m³/h) | Spectateurs | Débit pour les spectateurs (m³/h) | Débit total (m³/h) |
|---|---:|---:|---:|---:|---:|
| Tennis | 4 | 100 | 500 | 9 000 | **9 100** |
| Basket | 34 | 850 | 500 | 9 000 | **9 850** |
| Handball | 28 | 700 | 500 | 9 000 | **9 700** |
| Escalade | 4 | 100 | 3 000 | 54 000 | **54 100** |

**Le débit minimal à retenir est de 54 100 m³/h**, en compétition d’escalade.

### Q3.2

#### Solution

D’après le DT4, le débit le plus élevé d’un caisson est de $20\,000\ \mathrm{m^3\,h^{-1}}$ pour le **SIE20**. Il faut au moins trois caissons pour atteindre les $60\,000\ \mathrm{m^3\,h^{-1}}$ de dimensionnement. **Trois SIE20 en parallèle** assurent ce débit nominal.

### Q3.3

#### Solution

Le débit dans un caisson est de $20\,000\ \mathrm{m^3\,h^{-1}}$. La section utile vaut $S=2{,}550\times0{,}935\ \mathrm{m^2}$.

$$
v=\frac{q_v}{S}
$$

$$
v=\frac{20\,000/3\,600}{2{,}550\times0{,}935}\ \mathrm{m\,s^{-1}}
$$

$$
\boxed{v\approx2{,}33\ \mathrm{m\,s^{-1}}}
$$

Cette vitesse est inférieure à la limite de **4 m/s** du DT5 pour une salle de sport. L’équipement respecte donc le critère lié au bruit de circulation de l’air.

### Q3.4

#### Solution

**Le filtre A7** est de classe PM2,5. D’après le DT6, il retient la fraction de magnésie de diamètre $2{,}5\ \mathrm{\mu m}<d<10\ \mathrm{\mu m}$. La capture des particules de diamètre inférieur ou égal à 2,5 µm n’est pas garantie.

Ses dimensions de passage sont de 2 550 mm × 935 mm, son débit nominal de 22 500 m³/h couvre les 20 000 m³/h d’un caisson et sa perte de charge initiale de 85 Pa respecte le plafond de 100 Pa. L’A5 est classé PM10, le B7 est trop étroit et limité à 11 000 m³/h, et les filtres PM1 du tableau atteignent 120 Pa.

### Q3.5

#### Solution

La solution retient **trois caissons SIE20 en parallèle équipés chacun d’un filtre A7**. Les 60 000 m³/h nominaux dépassent les 54 100 m³/h requis dans la configuration la plus chargée. La vitesse de 2,33 m/s et la perte de charge initiale de 85 Pa par filtre respectent les limites fixées. La CTA ainsi dimensionnée répond aux critères de l’étude pour le renouvellement d’air et la filtration de la fraction de magnésie visée.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

### Q4.1

#### Solution

Le marquage lumineux permet **d’afficher uniquement le tracé de la discipline choisie** sur un même sol. La lecture des limites et des repères du terrain est ainsi plus facile pour les sportifs, les arbitres et les spectateurs. L’interface permet de changer de tracé lors du passage à un autre sport.

### Q4.2

#### Solution

Pour une longueur $L$ exprimée en mètres, on compte 320 DEL par mètre et un ruban commercial par tranche de 5 m, arrondi à l’entier supérieur. La puissance des rubans installés est de $8L$ watts. On divise cette puissance par les 400 W nominaux d’un bloc et on arrondit à l’entier supérieur.

Le DT8 limite aussi le courant à 16,5 A sous 24 V, soit $24\times16{,}5=396\ \mathrm W$ par bloc. À charge répartie uniformément, le cas le plus exigeant est le tennis avec $1\,176/3=392\ \mathrm W$ par bloc. Les nombres obtenus respectent donc cette limite.

| Sport (DR4) | Longueur (m) | Nombre de DEL | Rubans de 5 m | Puissance (W) | Blocs 24 V / 400 W |
|---|---:|---:|---:|---:|---:|
| Foot fauteuil | 156 | **49 920** | **32** | **1 248** | **4** |
| Basket fauteuil | 258 | **82 560** | **52** | **2 064** | **6** |
| Hand fauteuil | 217 | **69 440** | **44** | **1 736** | **5** |
| Tennis fauteuil | 147 | **47 040** | **30** | **1 176** | **3** |

### Q4.3

#### Solution

Le DT10 représente une résistance de rappel de 10 kΩ entre la sortie Stop et le 5 V, et un contact normalement ouvert entre la sortie et la masse.

| Bouton « Stop » | État du contact | $V_{\mathrm{Stop}}$ | $\mathrm{NL}_{\mathrm{Stop}}$ |
|---|---|---:|---:|
| Relâché | Ouvert, sortie rappelée au 5 V | **5 V** | **1** |
| Appuyé | Fermé, sortie reliée à la masse | **0 V** | **0** |

### Q4.4

#### Solution

Dans le programme principal du DR5, le losange situé après celui de la boucle infinie porte le test `X = 0 ?`. Si oui, le programme teste les boutons dans l’ordre **Foot, Basket, Hand, Tennis**. Si non, il recommence la boucle principale. Chaque réponse « non » à un test de bouton conduit au test suivant, ou revient à `X = 0 ?` après Tennis.

| Losange à compléter | Action à placer sous l’allumage du voyant, sur la branche « oui » | Affectation suivante |
|---|---|---|
| BP Foot appuyé ? | Allumer les rubans de l’aire de foot fauteuil | `X ← 1` |
| BP Basket appuyé ? | Allumer les rubans de l’aire de basket fauteuil | `X ← 1` |
| BP Hand appuyé ? | Allumer les rubans de l’aire de hand fauteuil | `X ← 1` |
| BP Tennis appuyé ? | Allumer les rubans de l’aire de tennis fauteuil | `X ← 1` |

Les quatre branches actives reviennent ensuite au test de `X`. L’interruption déclenchée par Stop éteint tous les voyants, puis **éteint les rubans de toutes les aires** et affecte **`X ← 0`** avant le retour au programme principal.

### Q4.5

#### Solution

On peut **réduire la puissance par mètre de ruban**, à visibilité suffisante, pour diminuer la puissance totale et franchir un seuil de dimensionnement des blocs. Une **interface tactile** peut présenter les tracés disponibles, permettre leur sélection et afficher le sport en cours avec une commande d’arrêt.

## Partie 5 — Comment le réseau informatique contribue-t-il au fonctionnement des différents systèmes pluritechnologiques du bâtiment « CIME » ?

### Q5.1

#### Solution

Avec le masque 255.255.255.0, chaque équipement reçoit une adresse en 172.16.3.x, avec un dernier octet distinct de ceux des autres équipements et compris entre 1 et 254. Voici une attribution valide.

| Équipement | Adresse IPv4 |
|---|---|
| Automate de traitement de l’air | `172.16.3.1` |
| Automate de chauffage | `172.16.3.2` |
| Automate du plancher lumineux | `172.16.3.3` |
| Automate d’éclairage | `172.16.3.4` |
| Automate de contrôle d’accès | `172.16.3.5` |
| Console de supervision des automates | `172.16.3.6` |

### Q5.2

#### Solution

Le masque /24 réserve 8 bits pour les hôtes. Sur les $2^8$ adresses, on réserve l’adresse de réseau `172.16.3.0` et l’adresse de diffusion `172.16.3.255`. Après les six attributions de Q5.1, **248 adresses restent disponibles** ($256-2-6$).

### Q5.3

#### Solution

Le DT12 indique notamment `172.16.2.1/24` pour la caméra d’accueil. On conserve le préfixe commun `172.16.2` et on met les huit bits du dernier octet à 0 pour le réseau et à 1 pour la diffusion.

- **Adresse du sous-réseau sécurité** · `172.16.2.0`.
- **Adresse de diffusion** · `172.16.2.255`.

### Q5.4

#### Solution

La trame du DT13 est une requête ICMP (type `08`). Le portable du technicien est donc l’émetteur. Son **adresse MAC source est `54:BF:64:87:72:97`**, aux offsets hexadécimaux `06` à `0B`. Son **adresse IPv4 source est `AC 10 01 0A`**, aux offsets `1A` à `1D`. La conversion des quatre octets donne respectivement 172, 16, 1 et 10, soit **`172.16.1.10`**.

### Q5.5

#### Solution

Selon le rapport d’expertise, les machines d’un même sous-réseau /24 peuvent communiquer directement sur le segment Ethernet. Pour joindre un autre /24, il faudrait un routeur configuré pour les relier.

| DR6 | Ordinateur d’accueil | Console de supervision vidéo | Console de supervision des automates |
|---|:---:|:---:|:---:|
| Imprimante | **OUI** | NON | NON |
| Serveur de stockage vidéo | NON | **OUI** | NON |
| Automate d’éclairage | NON | NON | **OUI** |

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment peut-on assurer la sécurité d’un grimpeur ?

### QA.1

#### Solution

Le symbole « doigt ouvert » du DTS1 indique un effort de **7 kN, soit 7 000 N**, selon le grand axe. Dans le modèle du DTS2, les forces appliquées aux extrémités tendent à allonger la poutre. Il faut entourer **Traction** sur le DRS1.

### QA.2

#### Solution

La section droite A–A du DTS3 se décompose en deux ailes rectangulaires de 5 mm × 10 mm et 3 mm × 9 mm et une âme centrale. La largeur de l’âme est de 4 mm ($12-5-3$) et sa hauteur est de 6 mm ($9-2\times1{,}5$), grâce aux deux retraits symétriques.

$$
S=\bigl(5\times10+4\times6+3\times9\bigr)\ \mathrm{mm^2}
$$

$$
\boxed{S=101\ \mathrm{mm^2}}
$$

### QA.3

#### Solution

La contrainte normale moyenne est $\sigma=N/S$. Le quotient de 7 000 N par 101 mm² s’exprime directement en mégapascals.

$$
\boxed{\sigma\approx69{,}3\ \mathrm{MPa}}
$$

### QA.4

#### Solution

La contrainte de dimensionnement s’obtient par $\sigma_{\max}=C_s\sigma$. On multiplie la contrainte de traction de la Q A.3 par 2.

$$
\boxed{\sigma_{\max}\approx138{,}6\ \mathrm{MPa}}
$$

Sur le DTS4, on retient la zone à gauche de 4 €/kg et au-dessus de 138,6 MPa en résistance à la traction. La famille à entourer sur le DRS2 est **Métaux et alliages**.

### QA.5

#### Solution

Le DTS5 indique une contrainte maximale locale de **568 MPa**. Parmi les familles du DTS6, les **alliages d’aluminium de forgeage et de laminage avec traitement thermique** sont les seuls dont l’intervalle de résistance atteint cette valeur (jusqu’à 620 MPa). Il faut y choisir une nuance de résistance en traction au moins égale à 568 MPa.

### QA.6

#### Solution

Parmi les quatre nuances du DRS3, **l’alliage 7075-T6** est à entourer. Sa résistance en traction donnée est de 570 MPa, soit 2 MPa de plus que le maximum du DTS5. Les trois autres nuances restent sous 568 MPa.

### QA.7

#### Solution

De gauche à droite sur le DRS4, les opérations sont **laminage** (barre de section constante), **sciage** (débit en tronçons), **cintrage** (mise en forme courbe) et **forgeage** (obtention du profil final du corps).

## Partie B — Comment est assurée la sécurité du site du « CIME » ?

### QB.1

#### Solution

Les quatre cases du DRS5 se complètent à partir des composants repérés sur le DTS8.

| Fonction | Composant | Énergie à l’entrée de la fonction |
|---|---|---|
| Alimenter | Prise USB | Électrique |
| Distribuer | Carte de commande | Électrique |
| Convertir | Moteur électrique | Électrique |
| Transmettre | Réducteur à engrenages | Mécanique de rotation |

En sortie du réducteur, l’énergie reste mécanique de rotation et la vitesse de rotation est réduite.

### QB.2

#### Solution

**La coque 6 tourne autour de l’axe $Y$ par rapport au socle 1. C’est une liaison pivot d’axe $Y$.** Sur le DRS6, placer le symbole du pivot en vue de côté dans le blanc sous la coque, sur l’axe de la roue 5 solidaire de la coque. Relier l’arbre à 6 et le support du guidage au bâti 1, comme pour le pivot de l’arbre du pignon 2 et du bâti.

### QB.3

#### Solution

**Un guidage par bagues de frottement** offre un bon compromis si l’on suppose une vitesse de rotation modérée et que l’on cherche à limiter le coût. Le DTS7 lui attribue une précision supérieure à celle du contact direct et une bonne aptitude à transmettre les efforts. Son coût est plus favorable que celui d’un guidage par éléments roulants.

### QB.4

#### Solution

**Le capteur 7 tourne autour de l’axe $Z$ par rapport à la coque 6. C’est une liaison pivot d’axe $Z$.** Sur le DRS6, le plan du dessin est $XY$. Placer dans le blanc au centre de la coque le symbole du pivot en vue de bout, centré à l’intersection des axes $X$ et $Y$. Relier une branche à la coque 6 et l’autre au capteur 7.

### QB.5

#### Solution

Les deux pivots ont des axes perpendiculaires et concourants. Leur association donne une **liaison équivalente de type rotule à doigt**, avec deux degrés de liberté en rotation et aucune translation.

### QB.6

#### Solution

La caméra est à $H=22\ \mathrm m$ du sol et vise à la verticale au départ. Le bord opposé dans la largeur est à $\ell=35\ \mathrm m$ de sa projection au sol (DTS9). La largeur est dans le plan $XY$ en position neutre, donc l’angle se mesure autour de $Z$.

$$
\theta_Z=\arctan\left(\frac{\ell}{H}\right)
$$

$$
\boxed{\theta_Z\approx57{,}85^\circ}
$$

### QB.7

#### Solution

Dans le plan $XZ$, la distance horizontale jusqu’au bout de l’esplanade est $L=100\ \mathrm m$. La rotation autour de $Y$ se mesure à partir de la verticale.

$$
\theta_Y=\arctan\left(\frac{L}{H}\right)
$$

$$
\boxed{\theta_Y\approx77{,}59^\circ}
$$

### QB.8

#### Solution

Le pignon 2 entraîne la roue 3, solidaire du pignon 4 qui entraîne la roue 5. Pour les deux engrènements extérieurs, les changements de sens se compensent. En notant $n_i$ le nombre de tours de la pièce $i$ et $Z_i$ son nombre de dents, on a

$$
r=\frac{n_5}{n_2}
$$

$$
r=\frac{Z_2}{Z_3}\,\frac{Z_4}{Z_5}
$$

Chaque étage a un rapport de $12/28$.

$$
\boxed{r=\frac{9}{49}}
$$

La roue 5 entraîne la coque. Pour $n_2=1{,}3$ tour, son angle de rotation vaut $360^\circ rn_2$.

$$
\boxed{\theta_{\mathrm{sortie}}\approx85{,}96^\circ}
$$

### QB.9

#### Solution

L’angle requis de **57,85° autour de $Z$** est inférieur aux **60°** disponibles. L’angle requis de **77,59° autour de $Y$** est inférieur aux **85,96°** fournis par la course de 1,3 tour du pignon 2. Cette course suffit au balayage, mais ne permet pas de valider la totalité du débattement annoncé de $\pm90^\circ$. Atteindre exactement 90° demanderait environ 1,36 tour du pignon 2.

Pour un point de l’esplanade, la rotation de la coque autour de $Y$ dépend de sa distance parcourue dans la longueur. Elle est maximale au bout des 100 m. Le capteur pivote ensuite autour de l’axe $Z$ porté par la coque. Son angle d’inclinaison est maximal pour le bord à 35 m dans le plan de la Q B.6, où sa projection dans le plan $XZ$ se réduit à la hauteur de 22 m. **Les excursions disponibles permettent de balayer toute l’esplanade dans le modèle géométrique du sujet.**

## Bilan

Les cars minimisent la consommation d’énergie primaire, tandis que les vans électriques réduisent le coût énergétique et les émissions en utilisation. Le poteau en lamellé-collé satisfait la vérification de compression avec le meilleur score au DR2. La CTA à trois caissons, le pilotage des rubans et l’adressage par sous-réseaux répondent aux contraintes étudiées. En ITEC, le choix du 7075-T6 s’appuie sur le calcul par éléments finis. Les deux pivots et le réducteur de la caméra permettent le balayage de l’esplanade.
