# Bac technologique STI2D — Polynésie 2023 · École (SIN) · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bc488af477dd2ccb1430ecdcf9653879abd1aff0#diff-22dd0e1303166f3c589d3d8b909cf58471c5a70a6e857e6c64f1a0b0af1e4ec6) |

## Présentation du sujet

L’épreuve d’Ingénierie, innovation et développement durable dure 4 heures et prend pour support la rénovation de l’école maternelle Charles de Gaulle de Mons-en-Barœul. La partie commune (12 points, 2 h 30 indicatives) étudie l’isolation d’une salle de classe et l’éclairage d’une salle de jeux. La partie spécifique SIN (8 points, 1 h 30 indicative) traite de l’acquisition de la luminosité, de la commande des luminaires par bus DALI et du réglage à distance.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

### Q1.1

#### Solution

- **Environnemental.** Limiter les déperditions thermiques réduit les besoins de chauffage et la consommation de ressources énergétiques.
- **Sociétal.** Les travaux rendent le réfectoire accessible depuis l’école aux personnes à mobilité réduite.
- **Économique.** Le DT1 fixe un objectif de baisse de 30 à 50 % de la facture énergétique de l’école.

### Q1.2

#### Solution

L’école est un **bâtiment existant construit après 1948**. Le DT1 donne une surface de plancher de $1\,500\,\mathrm{m^2}$, supérieure au seuil de $1\,000\,\mathrm{m^2}$, et un coût des travaux supérieur à 25 % de la valeur du bâti. Le chemin correspondant sur l’organigramme du DT2 conduit à la **RT globale de l’existant**.

### Q1.3

#### Solution

Le **besoin bioclimatique** $B_{\mathrm{bio}}$ (chauffage, rafraîchissement et éclairage liés à la conception du bâti) doit rester sous sa référence. Le DT4 contrôle l’isolation globale avec $U_{\text{bât}}$, qui doit rester au plus égal à sa valeur maximale. Pour la **consommation d’énergie primaire** $C_{\mathrm{ep}}$, le projet doit atteindre une baisse d’au moins 30 % par rapport à l’état initial et rester sous la consommation de référence. En **confort d’été**, la température opérative maximale $T_{\mathrm{ic}}$ sur un jour chaud en période d’occupation doit être inférieure à la référence. Des performances minimales par composant s’ajoutent à ces critères.

| Scénario DT4 | Baisse du $C_{\mathrm{ep}}$ initial | $C_{\mathrm{ep}}$ projet (kWh d’énergie primaire par m²) | $C_{\mathrm{ep}}$ de référence (même unité) | Conformité |
|---|---:|---:|---:|---|
| 1 | 32,58 % | 171,04 | 144,26 | Le projet dépasse la référence. |
| 2 | 60,81 % | 99,43 | 133,47 | Tous les critères du DT4 sont satisfaits. |

**On retient le scénario 2**, qui ajoute une VMC double flux et le remplacement des systèmes d’éclairage aux travaux d’isolation et de menuiserie.

### Q1.4

#### Solution

Pour une couche homogène d’épaisseur $e$ et de conductivité thermique $\lambda$, la résistance thermique surfacique vaut

$$R=\frac{e}{\lambda}$$

| Composant du DR1 | Calcul (m²·K·W⁻¹) | Résistance (m²·K·W⁻¹) |
|---|---:|---:|
| Béton plein armé | $0{,}20/2{,}3$ | **0,087** |
| Polystyrène expansé | $0{,}05/0{,}05$ | **1,00** |
| Panneau sandwich en mousse rigide | $0{,}14/0{,}022$ | **6,36** |

### Q1.5

#### Solution

Les couches traversées en série et les résistances superficielles donnent

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\mathrm{panneau}}+R_e$$

La lame d’air et la vêture de brique sont écartées du calcul selon la convention du DR1, car l’ensemble est perméable à l’air.

$$\boxed{R_{\mathrm{therm}}\approx 7{,}62\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

Le DT5 indique un minimum de $2{,}3\ \mathrm{m^2\cdot K\cdot W^{-1}}$ pour le mur rénové. **Le critère de résistance thermique est satisfait.**

### Q1.6

#### Solution

Sur le DR2, placer **B à gauche** (comparateur, régulation et radiateur), **C en haut à droite** (capacité thermique de l’air et mesure de sa température) et **A en bas à droite** (température extérieure et transfert à travers la paroi).

| Paramètre du DR2 | Type |
|---|---|
| Conductivité thermique de la paroi | **Interne**, propriété de la paroi |
| Épaisseur de la paroi | **Interne**, paramètre de la paroi |
| Variations de la température extérieure | **Externe**, imposée au modèle |
| Variations de la température intérieure | **Interne**, calculée par le modèle |

### Q1.7

#### Solution

Dans les deux simulations du DT6, la température intérieure oscille entre 18 et 20 °C. Après travaux, la classe refroidit plus lentement. Sur les 12 heures simulées, on compte **23 impulsions avant rénovation et 5 après**. Avec une durée moyenne de 305 s par impulsion, les temps de marche valent respectivement 7 015 s et 1 525 s.

$$R_t=\frac{t_{\mathrm{avant}}}{t_{\text{après}}}$$

$$R_t=\frac{7\,015}{1\,525}$$

$$\boxed{R_t\approx 4{,}6}$$

Au DT4, dans la colonne **Chauffage** du scénario 2, on relève 188,176 et 53,841 kWh d’énergie primaire par m². La surface étant la même avant et après travaux, le rapport des valeurs par m² est celui des énergies.

$$R_c=\frac{E_{\mathrm{avant}}}{E_{\text{après}}}$$

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\approx 3{,}50}$$

La simulation de la classe donne une réduction du temps de marche d’environ 78 %, et l’étude globale donne une réduction de la consommation primaire de chauffage d’environ 71 %. À puissance de chauffage constante, le temps de marche est proportionnel à l’énergie délivrée par les radiateurs dans le modèle. Celui-ci ramène la classe à la capacité thermique de son air, aux déperditions par la paroi modélisée et à une régulation tout ou rien, sous un profil extérieur imposé pendant 12 heures. L’étude globale tient compte du bâtiment entier, notamment de la toiture, des menuiseries et du renouvellement d’air, ainsi que du climat et de l’occupation dans le calcul réglementaire.

### Q1.8

#### Solution

La surcharge admissible fixée par le DT1 est de $10\ \mathrm{kg\cdot m^{-2}}$. Le panneau en mousse rigide et aluminium pèse $4{,}48\ \mathrm{kg\cdot m^{-2}}$ et respecte le seuil. Le panneau en laine de roche et acier pèse $19{,}5\ \mathrm{kg\cdot m^{-2}}$ et dépasse le seuil.

À unité fonctionnelle identique (un mètre carré de paroi pendant 50 ans), l’indicateur de changement climatique vaut 6,99 kg éq. CO₂ pour la mousse et 47,7 kg éq. CO₂ pour la laine de roche. La mousse rigide a aussi la conductivité la plus faible, $0{,}022$ contre $0{,}043\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}$. À épaisseur égale, elle donne donc une résistance plus élevée. **Le panneau en mousse rigide avec parements aluminium convient pour les trois critères.**

### Q1.9

#### Solution

**L’isolation par l’extérieur avec le panneau en mousse rigide répond au cahier des charges étudié.** Sa masse respecte la limite du DT1 et la paroi rénovée dépasse le minimum de résistance thermique. L’ITE ralentit le refroidissement de la classe et diminue les besoins de chauffage, ce qui contribue au confort d’hiver et à la baisse de la facture. Le panneau retenu a l’impact le plus faible sur le changement climatique selon le DT7. À l’échelle de l’école, la conformité à la RT globale est obtenue dans le scénario 2, avec les autres travaux de rénovation.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie DEL est-il nécessaire ?

### Q1.10

#### Solution

Au DT8, pour les lampes comparées, la DEL coûte davantage à l’achat, puis son coût cumulé augmente le plus lentement. Au bout de dix ans, le graphique donne **environ 20 € pour la DEL**, contre 25 € pour la fluocompacte et près de 80 € pour l’halogène. La DEL tient les dix années tracées sans rachat. Les deux autres technologies nécessitent des remplacements. **Le coût global et la durée d’usage favorisent donc le choix des DEL.**

### Q1.11

#### Solution

Le DT9 indique un **flux initial de 2 200 lm** et un **angle d’ouverture de 120°**. Pour une distance $d$ de 2,8 m, la relation du sujet donne

$$E=\frac{\Phi\cos(\alpha/2)}{d^2}$$

$$E=\frac{2\,200\cos(60^\circ)}{2{,}8^2}\ \mathrm{lx}$$

$$\boxed{E\approx 140\ \mathrm{lx}}$$

### Q1.12

#### Solution

On utilise la valeur de $E$ avant arrondi.

$$S=\frac{\Phi}{E}$$

$$\boxed{S\approx 15{,}68\ \mathrm{m^2}}$$

### Q1.13

#### Solution

Le DT1 requiert **300 lx sur les plans d’activité**. Un luminaire fournit environ 140 lx dans le modèle, ce qui impose de superposer les contributions de plusieurs luminaires.

$$f=\frac{E_{\text{exigé}}}{E_{\mathrm{luminaire}}}$$

$$\boxed{f\approx 2{,}14}$$

Sur les cartes du DT10, l’implantation 1 reste sous 300 lx au centre et la 2 atteint ce seuil localement, avec des zones intermédiaires plus sombres. L’implantation 3 présente une zone centrale continue délimitée par l’isolux de 350 lx. L’implantation 4 apporte davantage de lumière, avec davantage de luminaires. **L’implantation 3, avec 41 luminaires, est la moins équipée qui satisfait le critère dans la zone principale d’activité.**

### Q1.14

#### Solution

En appelant $S_{\mathrm{salle}}$ la surface de la salle et $S$ la surface éclairée par un luminaire, on calcule

$$N_{\mathrm{th}}=f\frac{S_{\mathrm{salle}}}{S}$$

$$N_{\mathrm{th}}=\frac{2{,}15\times 215}{15{,}68}$$

$$N_{\mathrm{th}}\approx 29{,}48$$

En arrondissant à l’entier supérieur, on obtient **30 luminaires au minimum dans le modèle théorique**.

### Q1.15

#### Solution

Le DT9 donne une efficacité lumineuse initiale de **107 lm·W⁻¹**. Par rapport aux tubes fluorescents à 80 lm·W⁻¹, le gain relatif d’efficacité vaut

$$g=\frac{\eta_{\mathrm{DEL}}-\eta_{\mathrm{fluo}}}{\eta_{\mathrm{fluo}}}$$

$$\boxed{g=33{,}75\ \%}$$

### Q1.16

#### Solution

La puissance absorbée par un luminaire est de 20,5 W (DT9). Les 30 luminaires totalisent 615 W, soit 0,615 kW. Les horaires donnent $5\times 10\times 36$ heures d’ouverture par an, soit 1 800 h.

$$E_{\mathrm{sans\ gestion}}=P_{\mathrm{totale}}t_{\mathrm{ouverture}}$$

$$E_{\mathrm{sans\ gestion}}=1\,107\ \mathrm{kWh}$$

Une économie de 60 % ramène la consommation à 40 % de cette valeur.

$$E_{\mathrm{avec\ gestion}}=0{,}40\,E_{\mathrm{sans\ gestion}}$$

$$\boxed{E_{\mathrm{avec\ gestion}}=442{,}8\ \mathrm{kWh\ par\ an}}$$

La gestion évite la consommation de 664,2 kWh par an. L’économie annuelle est le produit de l’énergie économisée $\Delta E$ par le prix unitaire $p$.

$$\Delta C=p\,\Delta E$$

À 0,20 € le kWh, l’économie annuelle vaut **132,84 €**.

### Q1.17

#### Solution

Le DT1 demande un éclairement de 300 lx sur les plans d’activité et une gestion intelligente. **Les DEL avec l’implantation 3 assurent l’éclairement requis au centre de la salle** d’après le DT10. La commande exploite les apports de lumière naturelle par les puits de lumière, les horaires et la présence pour limiter l’éclairage artificiel aux besoins. L’économie de la Q1.16 chiffre l’effet attendu de cette gestion dans l’hypothèse à 30 appareils. La baisse de 30 à 50 % de la facture de l’école s’évalue sur l’ensemble des usages du bâtiment.

## Partie spécifique — Gestion de l’éclairage de la salle de jeux avec un bus DALI

## Partie A — Comment acquérir l’information de luminosité pour piloter le système d’éclairage ?

### QA.1

#### Solution

De gauche à droite, le DRS1 se complète ainsi.

| Fonction | Constituants |
|---|---|
| **Acquérir** | Capteur de luminosité et de présence et boutons variateurs, avec interfaces DALI |
| **Traiter** | Contrôleur DALI |
| **Communiquer** | Bus à deux fils « Ligne DALI » reliant le contrôleur aux interfaces, notamment celles des gradateurs |

### QA.2

#### Solution

| Nom | Désignation d’après le DTS2 | Type retenu |
|---|---|---|
| `P` | État de présence | **Booléen** (`True` ou `False`) |
| `L` | Éclairement ambiant mesuré, de 0 à 10 000 lx | **Entier** pour un codage en lux entiers |
| `E` | État du bouton variateur | **Booléen** (`ON` ou `OFF`) |
| `V` | Consigne de niveau lumineux, de 0 à 10 000 | **Entier** pour une consigne par pas d’une unité |

Le diagramme fixe les plages de `L` et `V`. Si la représentation conserve une partie décimale, un type réel convient pour ces deux valeurs.

### QA.3

#### Solution

Avec $E_x$ en lux et $I_p$ en microampères, la loi de la photodiode donne

$$I_p=\frac{E_x}{100}$$

$$\boxed{I_p(0\ \mathrm{lx})=0\ \mu\mathrm{A}}$$

$$\boxed{I_p(1\,000\ \mathrm{lx})=10\ \mu\mathrm{A}}$$

Le schéma équivalent donne $V_{\mathrm{out}}=R_F I_p$. Pour obtenir 5 V à 1 000 lx, on prend

$$R_F=\frac{V_{\mathrm{out,max}}}{I_{p,\mathrm{max}}}$$

$$\boxed{R_F=5{,}0\times 10^5\ \Omega}$$

Le filtre passe-bas de coupure 15 Hz **atténue les fluctuations rapides et les parasites** de façon à conserver les variations lentes utiles à la régulation.

### QA.4

#### Solution

Les dix bits donnent **1 024 valeurs possibles**, de 0 à 1 023.

$$q=\frac{P_e}{2^n}$$

$$q=\frac{5}{1\,024}\ \mathrm{V}$$

$$\boxed{q\approx 4{,}88\ \mathrm{mV}}$$

Pour une tension d’entrée de 100 mV,

$$N_{100}=\frac{U_e}{q}$$

$$N_{100}=\frac{0{,}100}{5/1\,024}$$

$$N_{100}=20{,}48$$

La partie entière est 20, somme de $2^4$ et de $2^2$. **Le mot sur 10 bits est `0000010100`.**

### QA.5

#### Solution

Les bits à 1 occupent les positions 7, 5, 4 et 2, comptées à partir de 0 depuis la droite.

$$\left(0010110100\right)_2=2^7+2^5+2^4+2^2$$

$$\boxed{\left(0010110100\right)_2=180_{10}}$$

Au DTS3, on part de 180 sur l’axe vertical des valeurs décimales, on rejoint la courbe puis on projette sur l’axe horizontal. **Le niveau d’éclairement relatif est d’environ 30 %.**

### QA.6

#### Solution

- **Acquisition.** La photodiode transforme l’éclairement en courant. Le capteur de présence et les boutons variateurs fournissent l’état d’occupation et les commandes manuelles représentées au DTS2.
- **Conditionnement.** Le montage à amplificateur fournit une tension dans la plage de 0 à 5 V et le filtre réduit les fluctuations rapides.
- **Conversion.** Le CAN intégré fournit un mot binaire que le microcontrôleur peut exploiter.
- **Traitement.** Le contrôleur tient compte de l’éclairement, de la présence et de la demande manuelle pour déterminer un niveau de commande.
- **Transmission.** Le bus DALI achemine la commande numérique aux gradateurs, qui modulent la puissance délivrée aux luminaires concernés.

## Partie B — Comment piloter le système à distance ?

### QB.1

#### Solution

Le DTS4 indique une interface **Ethernet Gigabit**, le **Wi-Fi bibande 2,4 et 5 GHz** avec prise en charge du 802.11ac, ainsi que le **Bluetooth 5.0 et le Bluetooth Low Energy (BLE)**. La passerelle est reliée au réseau de l’école par Ethernet.

### QB.2

#### Solution

Une adresse de classe B a un préfixe binaire `10`. Avec le masque de classe B, 14 bits de réseau restent libres et 16 bits sont disponibles pour la partie hôte.

$$\boxed{N_{\text{réseaux}}=2^{14}}$$

Soit **16 384 réseaux**. On retire une adresse de réseau et une adresse de diffusion par réseau.

$$N_{\text{hôtes}}=2^{16}-2$$

Soit **65 534 hôtes par réseau**, comme dans le DTS5.

### QB.3

#### Solution

Le masque `255.255.0.0` fixe les deux premiers octets à `172.16`. L’adresse de réseau est `172.16.0.0` et celle de diffusion `172.16.255.255`. La plage d’adresses utilisables va de **`172.16.0.1` à `172.16.255.254`** incluses.

Dans le DTS6, l’adresse MAC `28-47-E6-D5-62-44` correspond à **`172.16.48.41`**. Le statut `Static` et l’échéance `N/A` indiquent une attribution fixe à cette adresse MAC dans la table du service DHCP. Cette IP appartient à la plage privée du réseau local.

### QB.4

#### Solution

Le formulaire du DTS7 porte l’attribut `method="get"`. La méthode utilisée est **GET**.

### QB.5

#### Solution

GET ajoute à l’URL les couples `nom=valeur` du formulaire, après `?` et séparés par `&`. L’attribut `action` désigne **`save_seuil.php`**. Les champs de l’aperçu du DTS7 valent 250 pour `Z1` et 300 pour `Z2`. En suivant la présentation de l’exemple du DTS8, les URL sont les suivantes.

| Bouton | URL |
|---|---|
| **Valider** | `http://www.serverdali.fr/save_seuil.php?Z1=250&Z2=300&btn=Valider` |
| **Annuler** | `http://www.serverdali.fr/save_seuil.php?Z1=250&Z2=300&btn=Annuler` |

Les deux boutons soumettent le formulaire et seul le bouton actionné fournit la valeur de `btn`. Le script côté serveur peut ainsi distinguer les deux actions.

### QB.6

#### Solution

**Le navigateur règle les seuils des deux zones via le formulaire Web.** Le Raspberry Pi 4, raccordé par Ethernet et repérable par son adresse IP fixe, assure la passerelle vers le bus à deux fils grâce à la carte AL DALI HAT. Les réglages issus du réseau sont pris en compte pour commander les gradateurs DALI de la zone concernée.

## Bilan

L’ITE en mousse rigide porte la résistance thermique surfacique du mur à 7,62 m²·K·W⁻¹. La RT globale est satisfaite par le scénario 2. Les DEL à gradation assurent les 300 lx dans la zone centrale avec l’implantation 3. Pour 30 luminaires, le modèle de gestion donne une consommation annuelle de 442,8 kWh et une économie annuelle de 132,84 €. Le pilotage met en relation l’acquisition locale de la luminosité, le bus DALI et le réglage des seuils par une passerelle Ethernet.
