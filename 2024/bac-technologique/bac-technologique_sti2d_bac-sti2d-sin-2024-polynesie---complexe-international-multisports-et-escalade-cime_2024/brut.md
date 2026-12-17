# Bac technologique STI2D — Bac STI2D SIN 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c084f23f82cf25fd5525a04efdf671ce4256af3c#diff-3969b8c6c46c7d7a0410f0f7581ecacbbae23d69f4bd4c5b63e6abd4a650d834) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable porte sur le Complexe International Multisports et Escalade (CIME), construit dans l’Aube. Elle dure quatre heures et comprend deux parties indépendantes à traiter sur des copies séparées. La partie commune (12 points, 2 h 30 indicatives) couvre le transport, la structure, la ventilation, le plancher lumineux et le réseau. La partie spécifique Systèmes d’information et numérique (8 points, 1 h 30 indicative) porte sur la régulation thermique et les alertes de maintenance par SMS.

## Partie 1 — Comment le projet du complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

### Q1.1

#### Solution

- **Environnemental** — Le recours à des circuits courts pour approvisionner le chantier limite les émissions liées au transport des matériaux.
- **Sociétal** — L’aire multisports et les installations accessibles permettent aux personnes en situation de handicap de pratiquer et de suivre des activités sportives.
- **Économique** — Les stages et les compétitions attirent des équipes et des visiteurs qui font travailler l’hébergement et la restauration du territoire.

### Q1.2

#### Solution

La consommation pour un véhicule s’obtient en multipliant sa consommation aux 100 km par le rapport entre la distance parcourue et 100 km. Pour les 186 km de l’aller, on trouve

$$C_{\mathrm{car}}=\frac{186}{100}\times 30{,}5\ \mathrm{L}$$

$$\boxed{C_{\mathrm{car}}=56{,}73\ \mathrm{L}}$$

$$C_{\mathrm{van}}=\frac{186}{100}\times 20{,}8\ \mathrm{kWh}$$

$$\boxed{C_{\mathrm{van}}=38{,}688\ \mathrm{kWh}}$$

### Q1.3

#### Solution

Avec $N=\lceil n_{\mathrm{personnes}}/n_{\mathrm{places}}\rceil$, il faut **2 cars** ($\lceil91/61\rceil$) ou **13 vans** ($\lceil91/7\rceil$). Le coût en énergie est le produit du nombre de véhicules, de la consommation par véhicule et du prix unitaire.

$$K_{\mathrm{cars}}=2\times 56{,}73\times 1{,}90\ \text{euros}$$

$$\boxed{K_{\mathrm{cars}}\simeq 215{,}57\ \text{euros}}$$

$$K_{\mathrm{vans}}=13\times 38{,}688\times 0{,}2062\ \text{euros}$$

$$\boxed{K_{\mathrm{vans}}\simeq 103{,}71\ \text{euros}}$$

### Q1.4

#### Solution

Le car consomme $30{,}5/100$ L par kilomètre. Le gazole délivre $9{,}82\ \mathrm{kWh}$ par litre, et le rendement de la raffinerie vaut $0{,}94$. Il faut donc diviser l’énergie délivrée par ce rendement.

$$e_{\mathrm{car}}=\frac{(30{,}5/100)\times 9{,}82}{0{,}94}\ \mathrm{kWh_{ep}\cdot km^{-1}}$$

$$\boxed{e_{\mathrm{car}}\simeq 3{,}186\ \mathrm{kWh_{ep}\cdot km^{-1}}}$$

Pour la délégation, on divise l’énergie primaire par kilomètre de la flotte par 91 voyageurs.

| Mode | Calcul par passager transporté | Consommation par passager et par kilomètre |
|---|---:|---:|
| Cars | $2e_{\mathrm{car}}/91$ | **$0{,}0700\ \mathrm{kWh_{ep}\cdot km^{-1}}$** |
| Vans | $13\times 0{,}71/91$ | **$0{,}1014\ \mathrm{kWh_{ep}\cdot km^{-1}}$** |

À pleine capacité, le chiffre du car serait de $e_{\mathrm{car}}/61$, soit $0{,}0522\ \mathrm{kWh_{ep}}$ par place et par kilomètre. Les vans roulent pleins dans le scénario étudié.

### Q1.5

#### Solution

L’énergie primaire de la flotte vaut $E_{\mathrm{ep}}=Nde$, avec $e$ la consommation par véhicule et par kilomètre.

$$E_{\mathrm{cars}}=2\times 186\times\frac{(30{,}5/100)\times 9{,}82}{0{,}94}\ \mathrm{kWh_{ep}}$$

$$\boxed{E_{\mathrm{cars}}\simeq 1\,185{,}3\ \mathrm{kWh_{ep}}}$$

$$E_{\mathrm{vans}}=13\times 186\times 0{,}71\ \mathrm{kWh_{ep}}$$

$$\boxed{E_{\mathrm{vans}}=1\,716{,}78\ \mathrm{kWh_{ep}}}$$

### Q1.6

#### Solution

Les deux cars émettent $2\times186\times1\,409$ g éq. CO₂, soit **524,1 kg éq. CO₂** sur le trajet. Le tableau attribue aux vans **0 kg éq. CO₂ en phase d’utilisation**. Les vans coûtent **103,71 €** en énergie pour l’aller, contre **215,57 €** pour les cars. Les cars consomment moins d’énergie primaire (**1 185,3 kWhₑₚ** contre **1 716,8 kWhₑₚ**).

**Les vans sont le choix le moins coûteux et le moins émetteur en circulation.** Si le critère environnemental retenu est la seule consommation d’énergie primaire, les cars sont préférables. Le bilan global dépend aussi de la production d’électricité, de la fabrication des véhicules et de leur taux de remplissage. Réduire les trajets à vide, organiser des départs groupés ou utiliser le train sur le tronçon principal peut réduire l’impact du déplacement.

## Partie 2 — Comment choisir, dans une démarche d’éco-conception, les matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

### Q2.1

#### Solution

Le DT2 donne une longueur maximale de **7 m en pin massif** et de **45 m en pin lamellé collé**. **Un poteau de 12 m peut être réalisé en lamellé collé.** L’assemblage des lamelles dans le sens des fibres permet d’atteindre la longueur requise.

### Q2.2

#### Solution

Pour $L=12\ \mathrm{m}$, le volume est $V=SL$ avec $S$ en $\mathrm{m^2}$. La masse vaut $m=\rho V$. On utilise $1\ \mathrm{mm^2}=10^{-6}\ \mathrm{m^2}$.

| Poteau (DR1) | Section convertie (m²) | Masse volumique (kg·m⁻³) | Volume (m³) | Masse (kg) |
|---|---:|---:|---:|---:|
| Bois lamellé collé | 0,120 | 430 | **1,44** | **619,2** |
| Acier de construction | 0,008 | 7 850 | **0,096** | **753,6** |
| Béton armé ultra haute performance | 0,160 | 2 500 | **1,92** | **4 800** |

### Q2.3

#### Solution

La section au pied reprend l’effort extérieur $F=19\,600\ \mathrm{N}$ (figure 3) et le poids propre du poteau. Avec $g=9{,}81\ \mathrm{m\cdot s^{-2}}$ et $S$ en $\mathrm{mm^2}$, la contrainte de compression en valeur absolue s’écrit

$$\sigma=\frac{F+mg}{S}$$

| Poteau (DR1) | Poids propre (N) | Effort total au pied (N) | Contrainte (MPa) |
|---|---:|---:|---:|
| Bois lamellé collé | 6 074 | 25 674 | **0,214** |
| Acier de construction | 7 393 | 26 993 | **3,374** |
| Béton armé ultra haute performance | 47 088 | 66 688 | **0,417** |

### Q2.4

#### Solution

Pour chaque matériau, la contrainte admissible est la limite élastique $R_e$ divisée par le coefficient de sécurité $s$.

$$\sigma_{\mathrm{adm}}=\frac{R_e}{s}$$

| Poteau | Contrainte calculée (MPa) | Contrainte admissible avec $s=2$ (MPa) | Vérification |
|---|---:|---:|:---:|
| Bois lamellé collé | 0,214 | 16 | Conforme |
| Acier de construction | 3,374 | 147,5 | Conforme |
| Béton armé ultra haute performance | 0,417 | 30 | Conforme |

**Les trois poteaux satisfont le critère de résistance en compression** du modèle. La masse, le bilan carbone, le coût et la mise en œuvre peuvent donc aussi guider le choix.

### Q2.5

#### Solution

Dans le DR2, la plus petite masse et le plus faible bilan carbone sont les mieux classés. Le critère mécanique est classé ici par contrainte admissible décroissante, à coefficient de sécurité identique. Les valeurs du DR1 donnent le même ordre de classement carbone, que l’on compare une tonne de chaque matériau ou les trois poteaux de masses différentes.

| Matériau (DR2) | Masse | Performances mécaniques | Bilan carbone | Total |
|---|---:|---:|---:|---:|
| Bois lamellé collé | 3 | 1 | 3 | **7** |
| Acier de construction | 2 | 3 | 1 | **6** |
| Béton armé ultra haute performance | 1 | 2 | 2 | **5** |

### Q2.6

#### Solution

**Le bois lamellé collé offre le meilleur compromis avec 7 points.** Le poteau pèse 619,2 kg, le moins des trois, et son bilan donné par le DR1 est de −47,2 kg éq. CO₂ par tonne. Sa contrainte de compression de $0{,}214\ \mathrm{MPa}$ reste très inférieure à la limite admissible de $16\ \mathrm{MPa}$. La résistance est donc suffisante dans le modèle de compression simple.

## Partie 3 — Comment assurer efficacement le renouvellement d’air dans le bâtiment « CIME » ?

### Q3.1

#### Solution

Dans le DR3, le volume d’air renouvelé par heure est un débit. Le DT3 prescrit $25\ \mathrm{m^3\cdot h^{-1}}$ par sportif et $18\ \mathrm{m^3\cdot h^{-1}}$ par spectateur. Pour les sports collectifs, les effectifs de joueurs et remplaçants sont comptés pour les deux équipes. Pour le tennis, le DR3 retient le cas de quatre joueurs.

$$Q_{\mathrm{air}}=25n_{\mathrm{sportifs}}+18n_{\mathrm{spectateurs}}$$

| Sport (DR3) | Joueurs et remplaçants | Débit pour sportifs (m³/h) | Spectateurs | Débit pour spectateurs (m³/h) | Total (m³/h) |
|---|---:|---:|---:|---:|---:|
| Tennis, à quatre | 4 | 100 | 500 | 9 000 | **9 100** |
| Basket | $2(5+12)$ soit 34 | 850 | 500 | 9 000 | **9 850** |
| Handball | $2(7+7)$ soit 28 | 700 | 500 | 9 000 | **9 700** |
| Escalade | 4 | 100 | 3 000 | 54 000 | **54 100** |

**Le débit minimal retenu est de 54 100 m³/h**, imposé par l’escalade en configuration internationale. Si les effectifs du DT3 sont lus comme le total d’une rencontre, les lignes basket et handball donnent respectivement 9 425 et 9 350 m³/h. Le cas dimensionnant reste l’escalade.

### Q3.2

#### Solution

Le SIE20 est le modèle au plus grand débit du DT4, avec $20\,000\ \mathrm{m^3\cdot h^{-1}}$ par caisson.

$$N=\left\lceil\frac{60\,000}{20\,000}\right\rceil$$

**Trois caissons SIE20 en parallèle** assurent ensemble $60\,000\ \mathrm{m^3\cdot h^{-1}}$. Deux caissons fourniraient au maximum $40\,000\ \mathrm{m^3\cdot h^{-1}}$.

### Q3.3

#### Solution

Pour un caisson, on utilise la section intérieure et le débit unitaire en $\mathrm{m^3\cdot s^{-1}}$.

$$S=2{,}550\times 0{,}935\ \mathrm{m^2}$$

$$v=\frac{Q_v}{S}$$

$$v=\frac{20\,000}{3\,600\times 2{,}550\times 0{,}935}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v\simeq 2{,}33\ \mathrm{m\cdot s^{-1}}}$$

Cette vitesse est inférieure à la valeur maximale de **4 m/s** du DT5 pour une salle de sport. **Selon ce critère, la vitesse d’air est compatible avec les rencontres sportives.**

### Q3.4

#### Solution

**Le filtre A7 de classe PM2,5** correspond à la section de 2 550 mm × 935 mm. Il est donné pour 22 500 m³/h, au-dessus des 20 000 m³/h du caisson, et sa perte de charge initiale de 85 Pa respecte le plafond de 100 Pa. Le DT6 lui attribue la filtration des particules de plus de 2,5 µm. Il retient donc la fraction des particules de magnésie située au-dessus de ce seuil. Le filtre A5 de classe PM10 cible les particules de plus de 10 µm. Le filtre UF7, plus fin, dépasse la perte de charge autorisée avec 120 Pa.

### Q3.5

#### Solution

**La solution retient trois caissons SIE20 en parallèle, chacun équipé d’un filtre A7.** Le débit installé de 60 000 m³/h couvre le besoin maximal de 54 100 m³/h. La vitesse moyenne de 2,33 m/s respecte la valeur du DT5 et les 85 Pa du filtre A7 respectent le plafond fixé tout en permettant de retenir une partie des particules fines de magnésie.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

### Q4.1

#### Solution

**Seul le tracé du sport pratiqué est allumé.** Les joueurs, notamment les sportifs malvoyants, repèrent plus facilement les limites utiles et risquent moins de confondre les lignes de différents terrains. La même aire reste utilisable pour plusieurs sports.

### Q4.2

#### Solution

Pour une longueur installée $L$ en mètres, le DT7 donne 320 DEL par mètre, 5 m par ruban et 8 W par mètre. Le DT8 donne 400 W par alimentation à 24 V. Les deux nombres d’équipements sont arrondis à l’entier supérieur.

$$n_{\mathrm{DEL}}=320L$$

$$n_{\mathrm{rubans}}=\left\lceil\frac{L}{5}\right\rceil$$

$$P=(8\ \mathrm{W\cdot m^{-1}})L$$

$$n_{\mathrm{blocs}}=\left\lceil\frac{P}{400\ \mathrm W}\right\rceil$$

| Sport (DR4) | Longueur installée (m) | Nombre de DEL | Rubans de 5 m | Puissance (W) | Blocs 24 V |
|---|---:|---:|---:|---:|---:|
| Foot fauteuil électrique | 156 | **49 920** | **32** | **1 248** | **4** |
| Basket fauteuil | 258 | **82 560** | **52** | **2 064** | **6** |
| Hand fauteuil | 217 | **69 440** | **44** | **1 736** | **5** |
| Tennis fauteuil | 147 | **47 040** | **30** | **1 176** | **3** |

Le DT8 limite aussi le courant de sortie à 16,5 A par bloc, soit $24\times16{,}5=396\ \mathrm W$. En divisant chaque puissance par 396 W et en arrondissant à l’entier supérieur, on retrouve **4, 6, 5 et 3 blocs**.

### Q4.3

#### Solution

D’après le DT10, la résistance R1 de 10 kΩ relie la sortie Stop à +5 V. Le bouton est normalement ouvert et relie la sortie à la masse à l’appui.

| BP Stop | État du contact | $V_{\mathrm{Stop}}$ | $NL_{\mathrm{Stop}}$ |
|---|---|---:|---:|
| Relâché | Ouvert | **5 V** | **1** |
| Appuyé | Fermé | **0 V** | **0** |

### Q4.4

#### Solution

Sur le DR5, après l’initialisation de la boucle principale, le premier losange vide demande **« X = 0 ? »**. Si oui, suivre les tests ci-dessous dans l’ordre. Si non, revenir à la boucle extérieure « Tant que 1 ».

| Losange suivant | Branche Oui, après l’allumage du voyant déjà indiqué | Branche Non |
|---|---|---|
| BP Foot appuyé ? | Allumer les rubans du foot fauteuil, puis affecter 1 à X. | Tester BP Basket. |
| BP Basket appuyé ? | Allumer les rubans du basket fauteuil, puis affecter 1 à X. | Tester BP Hand. |
| BP Hand appuyé ? | Allumer les rubans du hand fauteuil, puis affecter 1 à X. | Tester BP Tennis. |
| BP Tennis appuyé ? | Allumer les rubans du tennis fauteuil, puis affecter 1 à X. | Revenir au test de X. |

Les quatre branches Oui rejoignent également le test de X. Pour l’interruption provoquée par Stop, après **« Éteindre toutes les DEL »**, inscrire **« Éteindre les rubans DEL de toutes les aires »**, puis **« X ← 0 »** et revenir au programme principal.

### Q4.5

#### Solution

**Réduire la puissance électrique par mètre de ruban** diminue la puissance totale à fournir. On peut utiliser des rubans plus efficaces à luminosité de marquage suffisante. Une **tablette à interface tactile contrastée**, qui affiche les sports disponibles et une commande d’arrêt explicite, peut remplacer le pupitre de sélection.

## Partie 5 — Comment le réseau informatique contribue-t-il au fonctionnement des différents systèmes pluri technologiques du bâtiment « CIME » ?

### Q5.1

#### Solution

Dans le réseau `172.16.3.0/24`, les adresses d’hôtes vont de `172.16.3.1` à `172.16.3.254`. Voici une affectation avec le masque `255.255.255.0` et une adresse distincte par matériel.

| Matériel | Adresse IPv4 proposée |
|---|---|
| Automate de traitement de l’air | **`172.16.3.1`** |
| Automate de chauffage | **`172.16.3.2`** |
| Automate du plancher lumineux | **`172.16.3.3`** |
| Automate d’éclairage | **`172.16.3.4`** |
| Automate de contrôle d’accès | **`172.16.3.5`** |
| Console de supervision des automates | **`172.16.3.6`** |

### Q5.2

#### Solution

Le préfixe /24 laisse 8 bits d’hôte. Sur les $2^8$ adresses, on retire l’adresse du réseau, l’adresse de diffusion et les 6 adresses attribuées en Q5.1 aux équipements figurant au DT12.

$$\boxed{N_{\mathrm{libres}}=2^8-2-6}$$

**Il reste 248 adresses d’hôtes disponibles.**

### Q5.3

#### Solution

Les appareils de sécurité du DT12 portent des adresses `172.16.2.x`, comme la console vidéo `172.16.2.100`. Avec le masque /24, on met le dernier octet à 0 pour le réseau et à 255 pour la diffusion. **Réseau `172.16.2.0` et diffusion `172.16.2.255`.**

### Q5.4

#### Solution

La capture DT13 contient une requête ICMP (type `08`). L’émetteur est donc l’ordinateur qui lance le ping.

| Champ source | Position en hexadécimal dans la trame | Valeur |
|---|---|---|
| Adresse MAC | `0006` à `000B` | **`54:BF:64:87:72:97`** |
| Adresse IPv4 | `001A` à `001D` | **`AC 10 01 0A`** |

On convertit les octets séparément. `AC` vaut $10\times16+12$, `10` vaut 16, `01` vaut 1 et `0A` vaut 10. L’adresse est **`172.16.1.10`**.

### Q5.5

#### Solution

Le scénario de l’expertise suppose l’absence de routeur. Les communications IPv4 sont donc possibles entre les équipements d’un même sous-réseau /24.

| DR6 | Ordinateur - Accueil | Console de supervision vidéo | Console de supervision des automates |
|---|:---:|:---:|:---:|
| Imprimante | **OUI** | NON | NON |
| Serveur de stockage vidéo | NON | **OUI** | NON |
| Automate dédié à l’éclairage | NON | NON | **OUI** |

## Partie A — Comment élaborer une loi de commande permettant d’optimiser le confort thermique ?

### QA.1

#### Solution

D’après les DTS1 et DTS2, l’acquisition utilise le capteur **LM35**. Son étendue de mesure va de **−50 °C à +150 °C**, sa précision indiquée à 25 °C est de **±0,5 °C** et sa sensibilité est de **10 mV/°C**.

$$\boxed{V_{s1}(T_{\mathrm{amb}})=(0{,}010\ \mathrm{V/{}^\circ C})T_{\mathrm{amb}}}$$

La tension croît de **−0,50 V** à −50 °C jusqu’à **+1,50 V** à 150 °C.

### QA.2

#### Solution

Le DTS3 donne l’expression de la sortie de l’adaptateur de dynamique.

$$V_{s2}=2{,}5V_{s1}+1{,}25\ \mathrm V$$

$$V_{s2}(T_{\mathrm{amb}})=(0{,}025\ \mathrm{V/{}^\circ C})T_{\mathrm{amb}}+1{,}25\ \mathrm V$$

Sur le DRS1, placer et relier les points des deux séries. Les deux courbes sont des segments de droite sur la plage de température étudiée.

| $T_{\mathrm{amb}}$ (°C) | −50 | 0 | 50 | 100 | 150 |
|---|---:|---:|---:|---:|---:|
| $V_{s1}$ (V) | **−0,50** | 0 | 0,50 | 1,00 | **1,50** |
| $V_{s2}$ (V) | **0** | 1,25 | 2,50 | 3,75 | **5,00** |

### QA.3

#### Solution

Le CAN de 10 bits a une tension de pleine échelle de $5\ \mathrm V$. Selon la convention de l’énoncé, on utilise la partie entière du quotient par le quantum.

$$q=\frac{V_{\mathrm{ref}}}{2^{10}-1}$$

$$\boxed{q\simeq 4{,}888\ \mathrm{mV}}$$

$$N=\left\lfloor\frac{V_{s2}}{q}\right\rfloor$$

| $T_{\mathrm{amb}}$ (°C) | $V_{s1}$ (V) | $V_{s2}$ (V) | $N$ décimal | $N$ binaire sur 10 bits | $N$ hexadécimal |
|---|---:|---:|---:|---|---|
| 8 | 0,080 | 1,450 | **296** | `0100101000` | `128` |
| 18 | 0,180 | 1,700 | **347** | `0101011011` | `15B` |
| 23 | 0,230 | 1,825 | **373** | `0101110101` | `175` |

$$\Delta T=\frac{150-(-50)}{2^{10}-1}\ \mathrm{{}^\circ C}$$

$$\boxed{\Delta T\simeq 0{,}196\ \mathrm{{}^\circ C}}$$

**Le pas du CAN est compatible avec la précision demandée de ±0,5 °C.** Avec la troncature imposée, l’erreur de quantification seule est inférieure à un pas. Le LM35 tolère déjà ±0,5 °C d’erreur à 25 °C. En cumulant les erreurs, la précision de ±0,5 °C sur toute la chaîne reste à établir.

### QA.4

#### Solution

En dessous de 15 °C, la commande est à 100 %. Entre 15 °C et la consigne de 18 °C, le rapport cyclique décroît linéairement. À partir de 18 °C, il vaut 0. Dans la bande proportionnelle, avec les températures exprimées en degrés Celsius,

$$\alpha=\frac{18-T_{\mathrm{amb}}}{3}$$

Le DTS4 associe $0\le\alpha\le1$ à une sortie $s_6$ de 0 à 10 V.

$$s_6=(10\ \mathrm V)\alpha$$

| $T_{\mathrm{amb}}$ (°C) | Rapport cyclique $\alpha$ (%) | Tension $s_6$ (V) |
|---|---:|---:|
| 14 | **100** | **10** |
| 16 | **66,7** | **6,67** |
| 18 | **0** | **0** |

### QA.5

#### Solution

Pour une année de 365 jours, il y a quatre sauvegardes par heure. Le DTS5 indique un en-tête unique de 45 octets et 28 octets par enregistrement, fins de ligne CR et LF incluses.

$$n_{\mathrm{an}}=365\times24\times\frac{60}{15}$$

$$\boxed{n_{\mathrm{an}}=35\,040}$$

$$M_1=45+28n_{\mathrm{an}}$$

$$\boxed{M_1=981\,165\ \text{octets}}$$

Le fichier unique est limité à 4 Go par FAT32, soit $4\times 10^9$ octets dans la convention du sujet. Pour $a$ années complètes, sa taille en octets est $45+28n_{\mathrm{an}}a$.

$$\boxed{a_{\max}=\left\lfloor\frac{4\times 10^9-45}{28\times35\,040}\right\rfloor}$$

**Le fichier peut contenir 4 076 années complètes** dans ce modèle de stockage.

### QA.6

#### Solution

Le DTS6 montre qu’en régulation proportionnelle la puissance diminue progressivement quand la température se rapproche de la consigne. La température se stabilise vers **17,7 °C**, avec un écart statique de **0,3 °C**. En tout ou rien, la puissance alterne entre 0 % et 100 % et la température oscille entre environ 17 et 19 °C. **La loi proportionnelle améliore le confort en limitant ces fluctuations.**

## Partie B — Comment mettre en œuvre un système de communication fiable pour avertir le service de maintenance d’une défaillance technique ?

### QB.1

#### Solution

Le terminal Siemens TC35i utilise **l’EGSM 900 MHz à 2 W** (classe 4) et **le GSM 1 800 MHz à 1 W** (classe 1). On le pilote par **des commandes AT**. Les signaux TX3 et RX2 du terminal transitent sur **une liaison série asynchrone RS-232**, d’après le DTS7.

### QB.2

#### Solution

| Fonction demandée | Commande AT (DTS8) |
|---|---|
| Interroger l’état de la carte SIM et saisir son code PIN | **`AT+CPIN?`** puis, si nécessaire, **`AT+CPIN="1234"`** avec le code d’exemple du sujet |
| Régler le format du SMS | **`AT+CMGF=1`** pour le mode texte |
| Sélectionner le jeu de caractères | **`AT+CSCS="GSM"`** |
| Envoyer un SMS | **`AT+CMGS="+33xxxxxxxxx"`**, puis le texte du SMS et l’octet 26 pour valider |

### QB.3

#### Solution

Le caractère A est codé `0x41` et le caractère T `0x54` (DTS9). Pour chaque caractère, on transmet un bit de départ à 0, les huit bits de données du poids faible au poids fort, puis un bit d’arrêt à 1. Le DRS4 montre deux trames consécutives. La liaison est au repos au niveau logique 1, à 5 V sur TX1 et à −10 V sur TX2.

Chaque colonne fixe le niveau sur une durée $\Delta t_{\mathrm{bit}}$. Les tensions sont en volts. Tracer les paliers lus de gauche à droite pour A, puis pour T.

| Caractère et signal | Départ | $b_0$ | $b_1$ | $b_2$ | $b_3$ | $b_4$ | $b_5$ | $b_6$ | $b_7$ | Arrêt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A — TX1 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 5 |
| A — TX2 | +10 | −10 | +10 | +10 | +10 | +10 | +10 | −10 | +10 | −10 |
| T — TX1 | 0 | 0 | 0 | 5 | 0 | 5 | 0 | 5 | 0 | 5 |
| T — TX2 | +10 | +10 | +10 | −10 | +10 | −10 | +10 | −10 | +10 | −10 |

$$\Delta t_{\mathrm{bit}}=\frac{1}{9\,600}\ \mathrm s$$

$$\boxed{\Delta t_{\mathrm{bit}}\simeq 104{,}17\ \mathrm{\mu s}}$$

$$\Delta t_{\mathrm{trame\text{-}A}}=10\Delta t_{\mathrm{bit}}$$

$$\boxed{\Delta t_{\mathrm{trame\text{-}A}}\simeq 1{,}042\ \mathrm{ms}}$$

$$\Delta t_{\mathrm{commande\ AT}}=20\Delta t_{\mathrm{bit}}$$

$$\boxed{\Delta t_{\mathrm{commande\ AT}}\simeq 2{,}083\ \mathrm{ms}}$$

### QB.4

#### Solution

Sur le DRS5, on lit onze intervalles. Pour chacun, on forme le XOR du bit courant et du bit précédent, qui vaut 0 avant le premier intervalle. Pour le tracé modulé, le schéma de la page 31 associe au 0 une oscillation lente (L) et au 1 une oscillation rapide (R).

```text
Intervalle         1   2   3   4   5   6   7   8   9  10  11
Bit original       0   1   1   0   1   0   0   1   1   0   1
Après XOR          0   1   0   1   1   1   0   1   0   1   1
Fréquence          L   R   L   R   R   R   L   R   L   R   R
Demi-ondes         -  +-   +  -+  -+  -+   -  +-   +  -+  -+
```

**La suite modifiée est `01011101011`.** Chaque chiffre donne le palier sur l’intervalle correspondant. Pour reproduire le croquis du sujet avec la même phase initiale, partir de zéro vers $V_{\mathrm{MIN}}$. Tracer une demi-onde pour L et deux demi-ondes pour R, avec « + » vers $V_{\mathrm{MAX}}$ et « − » vers $V_{\mathrm{MIN}}$. Relier les demi-ondes lors des passages par zéro, sans saut de phase. Le document permet ce tracé de principe.

### QB.5

#### Solution

Dans `setup()`, les quatre cases du DRS6 reçoivent les arguments des appels suivants, dans cet ordre.

```cpp
TC35iSerial.println("AT");
TC35iSerial.println("AT+CPIN=\"1234\"");
TC35iSerial.println("AT+CMGF=1");
TC35iSerial.println("AT+CSCS=\"GSM\"");
```

Dans la branche déclenchée par le défaut, les trois cases se complètent par les appels suivants. Le numéro reste sous la forme du gabarit fourni.

```cpp
TC35iSerial.println("AT+CMGS=\"+33xxxxxxxxx\"");
TC35iSerial.println("Dysfonctionnement de la CTA");
TC35iSerial.write(26);
```

Les appels `updateTC35iSerial()` et le délai d’initialisation restent à leur place sur le DRS6. **L’octet 26 correspond à Ctrl+Z**, qui valide l’envoi.

### QB.6

#### Solution

Le réglage commun à 9 600 bit/s, avec 8 bits de données et un bit d’arrêt, convient à l’échange local de messages courts. Les niveaux RS-232 et les bits de départ et d’arrêt permettent de transmettre et de délimiter chaque caractère. Le réglage sans parité laisse certaines erreurs sur les données indétectables au niveau de la trame. L’absence de contrôle de flux permet une perte de caractères si le récepteur est saturé.

**Une fiabilité accrue est souhaitable pour une alerte de maintenance.** Le programme peut vérifier la réponse du modem après l’envoi, traiter les erreurs et réessayer après un délai borné. Un accusé de réception du service de maintenance permettrait de vérifier la prise en compte de l’alerte.

## Bilan

Dans le modèle étudié, le bois lamellé collé répond à l’exigence mécanique avec le meilleur classement d’éco-conception. Trois caissons SIE20 équipés de filtres A7 fournissent le débit de ventilation prévu. Le plancher lumineux sélectionne un seul tracé à la fois et les trois sous-réseaux restent distincts dans la configuration sans routeur. La commande proportionnelle stabilise la température près de sa consigne et le modem assure le canal de transmission de l’alerte.
