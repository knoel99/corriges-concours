# Bac technologique STI2D — 1 - Rénovation énergétique d’un habitat - AC 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/31ecad4c6f952fbc63866e6e019b0e6a8b27d155#diff-a028164256e34228a1ba7bdf1008d7d6c2dcd14ddf9f5e33fd5ba7accd7cabd7) |

## Présentation du sujet

L’oral de contrôle d’ingénierie, innovation et développement durable, spécialité architecture et construction, dure 20 minutes après une heure de préparation. Le propriétaire d’une maison à Ingersheim souhaite la louer à deux familles et envisage une ventilation mécanique contrôlée (VMC) plus performante.

Les questions 1 à 5 étudient l’étiquette énergétique du logement, le raccordement de la VMC au réseau local et sa fixation au mur. Les questions 6 à 10 comparent les VMC simple et double flux sur les plans thermique, électrique et économique.

## Partie relative aux enseignements communs

### Q1

#### Solution

Les déperditions annuelles avant travaux $D_{\mathrm{avant}}$ sont la somme des cinq postes du DTR1, dans l’ordre des ponts thermiques baies/parois, des baies, des parois verticales, de la toiture et des planchers bas.

$$
D_{\mathrm{avant}} = (1\,404+28\,091+68\,822+23\,877+18\,260)\ \mathrm{kWh\cdot an^{-1}}
$$

$$
\boxed{D_{\mathrm{avant}} = 140\,454\ \mathrm{kWh\cdot an^{-1}}}
$$

L’indicateur surfacique s’obtient en divisant ce total par la surface $S$ de 274,5 m².

$$
d_{\mathrm{avant}} = \frac{D_{\mathrm{avant}}}{S}
$$

$$
d_{\mathrm{avant}} \simeq 511{,}7\ \mathrm{kWh\cdot m^{-2}\cdot an^{-1}}
$$

Cette valeur dépasse 450 kWh/m²/an. Le DTR2 donne donc une **étiquette G**.

### Q2

#### Solution

Après travaux, les déperditions annuelles $D_{\text{après}}$ sont de 34 006 kWh/an pour la même surface de 274,5 m².

$$
d_{\text{après}} = \frac{D_{\text{après}}}{S}
$$

$$
d_{\text{après}} \simeq 123{,}9\ \mathrm{kWh\cdot m^{-2}\cdot an^{-1}}
$$

Le DTR2 place cette valeur dans la plage de 91 à 150 kWh/m²/an. Le logement obtient donc une **étiquette C** et **pourra être loué après 2025 au regard du critère énergétique de l’énoncé**.

### Q3

#### Solution

La plage des 100 adresses distribuées par le serveur DHCP va de 192.168.1.10 à 192.168.1.109 inclus. L’adresse **192.168.1.70** appartient à cette plage et est libre parmi les adresses du schéma DTR3. Le serveur DHCP peut donc l’attribuer au module Aldes Connect.

Le masque 255.255.255.0 fixe les trois premiers octets comme partie réseau. L’**adresse réseau est 192.168.1.0** et 192.168.1.255 est l’adresse de diffusion.

### Q4

#### Solution

Le côté oblique qui représente l’effort en B est coté à **10,6 cm** dans le DTR5. L’application de l’échelle imprimée donne la lecture suivante.

$$
F_{B,\mathrm{lu}} = (10{,}6 \times 12)\ \mathrm{N}
$$

$$
F_{B,\mathrm{lu}} = 127{,}2\ \mathrm{N}
$$

Le poids indiqué vaut cependant 120 daN, soit 1 200 N. Puisque l’effort en A est horizontal, la composante verticale de l’effort en B équilibre à elle seule ce poids. Un effort de 127,2 N est donc insuffisant. Le côté du poids mesure environ 10 cm sur le triangle. L’échelle cohérente avec ce poids est donc de **12 daN par centimètre**. Elle donne 127,2 daN, soit **environ 127 daN** pour l’effort en B.

### Q5

#### Solution

Pour équilibrer le poids, l’effort du mur sur la VMC en B doit être dirigé vers le haut et la droite d’après le DTR4. En A, le mur agit donc horizontalement vers la gauche. Par action réciproque, la VMC exerce une **traction axiale en A**. En **B, l’effort oblique combine un cisaillement vers le bas et un appui contre le mur**. La « traction oblique » du DTR6 supposerait une composante d’arrachement.

Pour le choix de cheville, l’énoncé borne l’effort à 130 daN. Dans le béton de classe au moins C20/25, le DTR7 donne 110 daN pour la DUOPOWER 8 × 40 et 215 daN pour la DUOPOWER 10 × 50. La **DUOPOWER 10 × 50** est le plus petit modèle adapté à la charge retenue. Le tableau prévoit une vis de 8 mm de diamètre et une distance minimale au bord de 65 mm.

## Partie relative à l'enseignement spécifique

### Q6

#### Solution

La **proposition 1** est correcte. La VMC simple flux extrait mécaniquement l’air vicié et l’air neuf entre par les entrées d’air du logement.

D’après le DTR8, le renouvellement s’effectue entre l’air du local à 18 °C et l’air neuf à −7 °C.

$$
\Delta\theta_{\mathrm{SF}} = \theta_{\mathrm{chaud}}-\theta_{\mathrm{froid}}
$$

$$
\Delta\theta_{\mathrm{SF}} = \bigl(18-(-7)\bigr)\ ^\circ\mathrm{C}
$$

$$
\Delta\theta_{\mathrm{SF}} = 25\ ^\circ\mathrm{C}
$$

Le DTR10 donne la puissance thermique perdue par renouvellement d’air.

$$
P_{\mathrm{SF}} = C\,q_v\,\Delta\theta_{\mathrm{SF}}
$$

$$
P_{\mathrm{SF}} = (0{,}34 \times 250 \times 25)\ \mathrm{W}
$$

$$
\boxed{P_{\mathrm{SF}} = 2\,125\ \mathrm{W}}
$$

La valeur de reprise imposée pour la suite est de 2 100 W.

### Q7

#### Solution

Le DTR9 donne les températures suivantes.

| Repère | Position | Température |
|---|---|---:|
| $\theta_1$ | Prise d’air extérieur | −7 °C |
| $\theta_2$ | Extraction depuis les locaux | 18 °C |
| $\theta_3$ | Insufflation après l’échangeur | 10,5 °C |

L’air insufflé est réchauffé de $\theta_3$ à la température intérieure $\theta_2$ par le chauffage des locaux.

$$
\Delta\theta_{\mathrm{DF}} = \theta_2-\theta_3
$$

$$
\Delta\theta_{\mathrm{DF}} = 7{,}5\ ^\circ\mathrm{C}
$$

Avec 637,5 W en double flux et 2 100 W en simple flux, la diminution de la puissance perdue vaut

$$
P_{\mathrm{SF}}-P_{\mathrm{DF}} = 1\,462{,}5\ \mathrm{W}
$$

Rapportée aux 2 100 W du simple flux, cette diminution correspond à une **réduction des pertes par renouvellement d’air d’environ 70 %**.

### Q8

#### Solution

En fonctionnement continu sur 365 jours, la durée annuelle $t$ est de 8 760 h. D’après le DTR12, la puissance électrique de la VMC double flux vaut 69,1 W, soit 0,0691 kW.

$$
E_{\mathrm{annuelle}} = P_{\text{élec, DF}}\,t
$$

$$
E_{\mathrm{annuelle}} = (0{,}0691 \times 8\,760)\ \mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{annuelle}} \simeq 605{,}3\ \mathrm{kWh}}
$$

La VMC simple flux consomme 95,5 kWh sur un an. La différence est donc

$$
\Delta E_{\text{élec}} = E_{\mathrm{annuelle}}-E_{\mathrm{annuelle,SF}}
$$

$$
\boxed{\Delta E_{\text{élec}} \simeq 509{,}8\ \mathrm{kWh}}
$$

### Q9

#### Solution

Le gain annuel sur le gaz $G_{\mathrm{gaz}}$ et le surcoût annuel d’électricité $C_{\text{élec}}$ s’obtiennent en multipliant les énergies annuelles par leurs tarifs respectifs.

$$
G_{\mathrm{gaz}} = (1\,720 \times 0{,}1043)\ \mathrm{EUR\cdot an^{-1}}
$$

$$
C_{\text{élec}} = (510 \times 0{,}2276)\ \mathrm{EUR\cdot an^{-1}}
$$

Le chauffage au gaz coûte 179,40 € de moins par an et la ventilation coûte 116,08 € d’électricité de plus par an.

$$
G_{\mathrm{net}} = G_{\mathrm{gaz}}-C_{\text{élec}}
$$

$$
\boxed{G_{\mathrm{net}} = 63{,}32\ \mathrm{EUR\cdot an^{-1}}}
$$

Le temps de retour simple rapporte le surcoût initial au gain net annuel.

$$
T_{\mathrm{retour}} = \frac{\Delta C_{\mathrm{installation}}}{G_{\mathrm{net}}}
$$

$$
T_{\mathrm{retour}} \simeq 110{,}55\ \mathrm{ans}
$$

Il faut donc **environ 111 ans** pour récupérer le surcoût d’installation de 7 000 € à gain annuel constant.

### Q10

#### Solution

Le double flux récupère la chaleur de l’air extrait. Il insuffle un air préchauffé, améliore le confort et réduit d’environ 70 % la puissance perdue par renouvellement d’air dans les conditions étudiées. Le besoin annuel de chauffage au gaz baisse de 1 720 kWh.

En contrepartie, le double flux nécessite des gaines d’insufflation et d’extraction, consomme 510 kWh d’électricité de plus par an et ajoute 7 000 € au coût d’installation. **Le gain net de 63,32 €/an et le retour d’environ 111 ans favorisent le simple flux sur le plan économique.** Le double flux présente un intérêt si la priorité est de préchauffer l’air neuf et de réduire le besoin de chauffage.

Le calcul thermique porte sur un débit de 250 m³/h. Le DTR12 indique un maximum de 210 m³/h dans le domaine d’emploi documenté pour la référence étudiée. **La validation de cette référence au débit du calcul reste à établir.**

## Bilan

Les travaux font passer l’habitation de la classe G à la classe C selon le barème du sujet. Une fixation DUOPOWER 10 × 50 répond à la charge de 130 daN retenue pour le béton du DTR7. Le passage au double flux procure un gain thermique, avec un gain financier annuel faible devant le surcoût initial.
