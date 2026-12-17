# Bac technologique STI2D — 2023-SIN - Eclairage chemin cité scolaire 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ced11c12177a01d120456a644bc54109b1b77be3#diff-2e1f1d13c9461abe41f792bbca398a05516aa3229c5b46c54c0d54112883f90c) |

## Présentation du sujet

Cet oral de contrôle de STI2D étudie l’éclairage d’un nouvel accès piéton à la cité scolaire Sud d’Amiens. La partie commune vérifie l’autonomie énergétique des candélabres solaires. La partie SIN étudie leur programmation par liaison série, leur adressage IPv4 et les conséquences du choix d’une alimentation autonome. Le sujet prévoit une heure de préparation et vingt minutes d’interrogation, dont dix minutes d’exposé.

## Partie relative aux enseignements communs

### Q1

#### Solution

Le DTR1 identifie **le rayonnement du Soleil** comme la source d’énergie primaire. Le panneau photovoltaïque le convertit en énergie électrique, stockée par la batterie.

Le DTR2 fixe un espacement maximal de 20 m entre les lanternes. L’exigence Id 1.6 prévoit pour cela **16 candélabres**.

### Q2

#### Solution

Le DTR3 donne les dimensions du module, soit 1 195 mm de longueur, 541 mm de largeur et 35 mm d’épaisseur. La surface se calcule à partir de la longueur $L$ et de la largeur $\ell$.

$$
S = L\,\ell
$$

Le produit $1\,195 \times 541$ donne

$$
\boxed{S = 646\,495\ \mathrm{mm}^{2}}
$$

### Q3

#### Solution

Dans le DTR4, la ligne « Globale (IGP) » et la colonne « déc » donnent

$$
\boxed{I_{\mathrm{GP}} = 0{,}89\ \mathrm{kWh}\,\mathrm{m}^{-2}\,\mathrm{jour}^{-1}}
$$

### Q4

#### Solution

L’énergie solaire quotidienne reçue par la surface imposée de $0{,}65\ \mathrm{m}^{2}$ vaut

$$
E_T = I_{\mathrm{GP}}\,S
$$

Le produit $0{,}89 \times 0{,}65$ donne $0{,}5785\ \mathrm{kWh}\,\mathrm{jour}^{-1}$, soit

$$
\boxed{E_T \simeq 0{,}58\ \mathrm{kWh}\,\mathrm{jour}^{-1}}
$$

Le rendement $\eta$ du module de 85 Wc vaut $13{,}1\,\%$ d’après le DTR3. L’énergie électrique produite par le panneau vaut

$$
E_s = \eta\,E_T
$$

En multipliant $0{,}5785$ par $0{,}131$, on obtient

$$
\boxed{E_s \simeq 0{,}076\ \mathrm{kWh}\,\mathrm{jour}^{-1}}
$$

Le panneau produit ainsi environ **76 Wh par jour en moyenne en décembre**.

### Q5

#### Solution

À pleine puissance, les douze LED de 1 W consomment ensemble

$$
P = 12\,P_{\mathrm{LED}}
$$

$$
P = 12\ \mathrm{W}
$$

Avec les 85 Wh disponibles et en négligeant les pertes, la durée d’éclairage vaut

$$
t = \frac{E_{\mathrm{batterie}}}{P}
$$

Le quotient $85/12$ donne **7 h 05 min**. Pour assurer 10 h d’éclairage à cette puissance, il faudrait

$$
E_{10} = P\,t_{10}
$$

$$
E_{10} = 120\ \mathrm{Wh}
$$

Il manque **35 Wh** pour atteindre les 10 h du DTR2. **L’exigence Id 1.4 n’est donc pas satisfaite à pleine puissance avec l’énergie accumulée ce jour-là.**

## Partie relative à l’enseignement spécifique

### Q6

#### Solution

Sur la figure 5, après le bit de départ à 0 et avant le bit d’arrêt à 1, on lit les niveaux `1 1 1 1 0 0 1 0`. La liaison transmet le bit de poids faible en premier. En écrivant le bit de poids fort à gauche, la donnée $N$ vaut

$$
\boxed{N = (0100\,1111)_2}
$$

Les groupes de quatre bits `0100` et `1111` valent respectivement 4 et F en hexadécimal.

$$
\boxed{N = (\mathrm{4F})_{16}}
$$

Le calcul $4 \times 16 + 15$ donne

$$
\boxed{N = 79}
$$

La table ASCII du DTR5 associe ce code au **caractère « O » majuscule**.

### Q7

#### Solution

Entre les deux curseurs de la figure 6, l’oscilloscope indique

$$
\boxed{T_{\mathrm{bit}} = 104{,}0\ \mu\mathrm{s}}
$$

Le débit binaire est l’inverse de la durée d’un bit.

$$
D = \frac{1}{T_{\mathrm{bit}}}
$$

Le quotient de 1 par $104{,}0 \times 10^{-6}$ donne

$$
\boxed{D \simeq 9{,}615 \times 10^{3}\ \mathrm{bits}\,\mathrm{s}^{-1}}
$$

### Q8

#### Solution

Le DTR6 associe une durée de bit de $104{,}167\ \mu\mathrm{s}$ à la vitesse normalisée **9 600 bauds**. Le signal binaire transporte un bit par symbole, soit un débit binaire normalisé $D_n$ de 9 600 bits par seconde.

Une trame de dix bits transmet un seul octet utile. Elle comprend un bit de départ, huit bits de données et un bit d’arrêt. Avec des trames consécutives, le débit utile vaut

$$
D_{\mathrm{utile}} = \frac{D_n}{10}
$$

$$
\boxed{D_{\mathrm{utile}} = 960\ \text{octets par seconde}}
$$

### Q9

#### Solution

Le masque `255.255.255.0` réserve les 24 premiers bits au réseau et les 8 derniers aux hôtes. On conserve donc `192.168.0` dans les deux adresses.

- **Adresse du réseau `192.168.0.0`**, avec les huit bits d’hôte à 0.
- **Adresse de diffusion `192.168.0.255`**, avec les huit bits d’hôte à 1.

Sur les $2^8$ adresses du sous-réseau, les adresses de réseau et de diffusion sont réservées.

$$
N_{\mathrm{max}} = 2^{8} - 2
$$

Le réseau peut accueillir **254 candélabres au maximum** si toutes les adresses d’hôtes leur sont attribuées.

### Q10

#### Solution

| Point de vue | Candélabre autonome | Candélabre relié au réseau électrique |
| --- | --- | --- |
| Économique | Il évite le raccordement électrique et les travaux associés. Le panneau et la batterie alourdissent l’investissement et la batterie doit être remplacée en fin de vie. | Le raccordement a un coût qui dépend de la distance au réseau et des travaux nécessaires. Le fonctionnement entraîne une dépense d’électricité. |
| Environnemental | Le panneau utilise une ressource renouvelable sur place. Il faut tenir compte de la fabrication du panneau et de la batterie, ainsi que de leur fin de vie. | L’impact de l’électricité consommée dépend de sa production. Le raccordement peut nécessiter une tranchée et des câbles. |
| Sociétal | Il facilite l’éclairage de cheminements piétons éloignés d’une alimentation électrique. La sécurité d’usage dépend de la durée d’éclairage effectivement assurée en hiver. | Tant que le réseau est alimenté, l’éclairage peut être maintenu sur la durée programmée indépendamment de l’ensoleillement local. Les travaux de raccordement peuvent gêner temporairement les usagers. |

**Sur ce chemin, l’alimentation solaire facilite l’implantation. Avec la charge du 21 décembre, la durée d’éclairage à pleine puissance reste inférieure aux 10 h exigées.**

## Bilan

Les documents prévoient 16 candélabres solaires. En décembre, le module fournit en moyenne environ 76 Wh par jour. Avec les 85 Wh annoncés pour le 21 décembre, les LED fonctionnent 7 h 05 min à pleine puissance. La liaison série normalisée à 9 600 bauds transporte jusqu’à 960 octets utiles par seconde. Le plan d’adressage IPv4 peut accueillir les 16 candélabres.
