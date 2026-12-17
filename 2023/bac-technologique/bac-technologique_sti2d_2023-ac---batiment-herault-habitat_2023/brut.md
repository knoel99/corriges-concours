# Bac technologique STI2D — 2023-AC - Bâtiment Hérault habitat 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ac93d8ce3e41bd1f5b89a9cbf1731f313932c7b9#diff-161142397a7b466349000441d09e8d40d9776d22169f195431aeb8dda3b3bf68) |

## Présentation du sujet

Cet oral de contrôle de la session 2023, en architecture et construction, porte sur le siège de Hérault habitat à Montpellier. L’épreuve dure 20 minutes, après une heure de préparation, avec 10 minutes pour exposer les conclusions. Les questions 1 à 5 étudient l’installation photovoltaïque en toiture du bâtiment R+5. Les questions 6 à 10 vérifient les performances énergétiques du bâtiment et de sa façade.

## Partie relative aux enseignements communs

### Q1

#### Solution

Le diagramme du DTR1 impose des **panneaux en toiture pour une puissance crête totale de 49,28 kWc**. Le maître d’œuvre propose 176 modules de 280 Wc. Le convertisseur doit comporter des onduleurs de puissance adaptée et de rendement minimal de 95 %. Les panneaux doivent être invisibles depuis un point de vue extérieur de même altitude. La faible hauteur des acrotères limite leur inclinaison à 10°.

Avant la commande, il faut vérifier que **le nombre de modules retenu et la puissance crête unitaire du modèle permettent d’atteindre 49,28 kWc**.

### Q2

#### Solution

Pour $N$ modules, la puissance crête minimale par module vaut le quotient de la puissance visée $P_{\mathrm{cible}}$ par leur nombre.

$$
P_{\mathrm{module,min}} = \frac{P_{\mathrm{cible}}}{N}
$$

$$
P_{\mathrm{module,min}} \approx 286{,}5\ \mathrm{Wc}
$$

La valeur de 285 Wc du tableau 1 est donc insuffisante. La première puissance proposée qui convient est 290 Wc. Avec 172 modules, la puissance totale vaut $172\times290\ \mathrm{Wc}$, soit **49,88 kWc**. Il faut commander **172 modules JA SOLAR JAM6(K)-60-290/PR**.

### Q3

#### Solution

| Entrée du tableau 2 | Justification |
| --- | --- |
| **Montpellier** | C’est la ville du projet. Le choix de la station détermine les données d’irradiation utilisées par CALSOL. |
| **Inclinaison de 5°** | Le plan des modules est presque horizontal. Les 5° respectent la limite de 10° du DTR1, liée à la faible hauteur des acrotères et à la contrainte de visibilité. |
| **Orientation de +45°** | Les modules sont modélisés face au sud-ouest, en cohérence avec l’implantation de la figure 6 et sa flèche du nord. Avec le sud à 0°, un angle positif de 45° se compte vers l’ouest. |
| **Albédo de 0,2** | Le modèle prend une réflectivité de 20 % pour le sol environnant. Cette hypothèse représente des surfaces relativement peu réfléchissantes et sert à estimer la contribution réfléchie. |

L’affichage en kWh·m⁻² cumulés permet de lire l’irradiation annuelle globale dans le plan des modules.

### Q4

#### Solution

Le DTR3 donne une irradiation annuelle globale dans le plan des modules $H_{\mathrm{IGP}}$ de 1 524 kWh·m⁻²·an⁻¹. Dans le modèle simplifié du sujet, on assimile la surface des modules $S$ aux 252,84 m² de cellules indiqués sur la figure 3. Le DTR2 donne un rendement de 17,74 % pour les modules de 290 Wc. Le rendement de l’onduleur est de 98,2 %. La fraction de pertes $p$ due au câblage et à la température vaut 0,10, d’où un facteur de conservation de 0,90.

$$
E_F = H_{\mathrm{IGP}}\,S\,\eta_{\mathrm{PV}}\,\eta_{\mathrm{ond}}\,(1-p)
$$

$$
E_F = 1\,524 \times 252{,}84 \times 0{,}1774 \times 0{,}982 \times 0{,}90\ \mathrm{kWh}
$$

$$
\boxed{E_F \approx 60\,400\ \mathrm{kWh}\ \text{sur un an}}
$$

La conversion donnée dans l’énoncé s’écrit, avec $S_{\mathrm{sol}}$ la surface de référence du bâtiment,

$$
E_{\mathrm{prod,calcul}} = \frac{2{,}30\,E_F}{S_{\mathrm{sol}}}
$$

En divisant par 2 940 m², on obtient environ 47,3 kWhep·m⁻²·an⁻¹. **L’énoncé fixe 50 kWhep·m⁻²·an⁻¹ pour la suite.**

### Q5

#### Solution

La part $f$ se calcule en rapportant la production primaire surfacique retenue $E_{\mathrm{prod}}$ à la consommation primaire surfacique moyenne des bureaux $C_{\mathrm{moy}}$.

$$
f = \frac{E_{\mathrm{prod}}}{C_{\mathrm{moy}}}
$$

$$
f = \frac{50}{157}
$$

**La production équivaut à environ 32 % de la consommation moyenne de référence**, soit près d’un tiers. Elle compense une part importante de cette consommation dans le bilan annuel et réduit les achats d’électricité lorsque la production est autoconsommée.

## Partie relative à l'enseignement spécifique

### Q6

#### Solution

Le Bbio, ou besoin bioclimatique, caractérise les besoins conventionnels de chauffage, de refroidissement et d’éclairage artificiel qui résultent de la conception du bâtiment. Il est exprimé en points. Le tableau 3 donne un Bbio de 87,8 points, pour un maximum de 168 points.

$$
\boxed{87{,}8 < 168}
$$

**Le critère Bbio de la RT 2012 est satisfait.**

### Q7

#### Solution

Dans cette question, les consommations et la production sont exprimées en kWhep·m⁻²·an⁻¹. Le DTR4 définit le Cep demandé comme le total des cinq postes de la figure 7.

$$
C_{\mathrm{ep}} = C_{\mathrm{chauffage}} + C_{\mathrm{refroidissement}} + C_{\mathrm{ECS}} + C_{\text{éclairage}} + C_{\mathrm{auxiliaires}}
$$

$$
C_{\mathrm{ep}} = 16{,}70 + 23{,}30 + 5{,}00 + 12{,}10 + 21{,}50
$$

$$
\boxed{C_{\mathrm{ep}} = 78{,}60}
$$

Le plafond réglementaire indiqué est de 144. **Le critère Cep de la RT 2012 est satisfait** puisque 78,60 est inférieur à 144.

Pour le bilan BEPOS 2013 du DTR1, on ajoute la consommation supplémentaire des usagers, estimée à 100, puis on retranche la production retenue, égale à 50.

$$
B_{\mathrm{BEPOS}} = C_{\mathrm{ep}} + C_{\mathrm{usagers}} - E_{\mathrm{prod}}
$$

$$
B_{\mathrm{BEPOS}} = 78{,}60 + 100 - 50
$$

$$
\boxed{128{,}60 < 130}
$$

**L’écart est inférieur au seuil autorisé de 130 kWhep·m⁻²·an⁻¹. Le bâtiment satisfait l’exigence de bilan BEPOS 2013 du cahier des charges.**

### Q8

#### Solution

- **Réduction des ponts thermiques.** L’isolant extérieur peut rester continu devant les nez de dalle et les jonctions entre murs et planchers. Cette continuité réduit les déperditions et les besoins de chauffage.
- **Meilleure utilisation de l’inertie du béton.** Les murs en béton, du côté intérieur de l’isolant, emmagasinent puis restituent de la chaleur. Ils amortissent les variations de température intérieure et peuvent limiter les pointes de chauffage ou de refroidissement.

### Q9

#### Solution

L’étiquette de l’isolant ISOFAÇADE 30P indique une épaisseur de 180 mm et une conductivité de 0,030 W·m⁻¹·K⁻¹. Avec la relation $R=e/\lambda$, on retrouve la résistance déclarée.

$$
R_{\mathrm{isolant}} = \frac{0{,}180}{0{,}030}\ \mathrm{m^2\cdot K\cdot W^{-1}}
$$

$$
R_{\mathrm{isolant}} = 6{,}00\ \mathrm{m^2\cdot K\cdot W^{-1}}
$$

L’isolant seul dépasse déjà les 5,40 m²·K·W⁻¹ demandés. Les couches et les résistances superficielles s’additionnent pour la façade.

$$
R_{\text{façade}} = R_{\mathrm{si}} + R_{\mathrm{se}} + R_{\text{plâtre}} + R_{\text{béton}} + R_{\mathrm{isolant}} + R_{\mathrm{air}}
$$

$$
R_{\text{façade}} = \left(0{,}17 + \frac{0{,}013}{0{,}25} + \frac{0{,}160}{1{,}75} + 6{,}00 + 0{,}15\right)\mathrm{m^2\cdot K\cdot W^{-1}}
$$

$$
\boxed{R_{\text{façade}} \approx 6{,}46\ \mathrm{m^2\cdot K\cdot W^{-1}}}
$$

**La façade satisfait l’exigence de résistance thermique.**

### Q10

#### Solution

Dans le scénario de cette question, la consommation totale, usages des occupants inclus, est de 178 kWhep·m⁻²·an⁻¹. Le bilan réel est la différence entre cette consommation $C_{\mathrm{tot}}$ et la production $E_{\mathrm{prod}}$.

$$
B_{\text{réel}} = C_{\mathrm{tot}} - E_{\mathrm{prod}}
$$

$$
B_{\text{réel}} = (178-50)\ \mathrm{kWh_{ep}\cdot m^{-2}\cdot an^{-1}}
$$

$$
\boxed{B_{\text{réel}} = 128\ \mathrm{kWh_{ep}\cdot m^{-2}\cdot an^{-1}}}
$$

**Le bâtiment reste en deçà de la mention « BEPOS réelle », qui exige un solde nul ou négatif.** Il faut combler le déficit par des économies de consommation, par un supplément de production ou par les deux. Le réglage des horaires de chauffage, de refroidissement et d’éclairage, ainsi que la réduction des consommations des équipements des usagers, diminuent le premier terme. Le recours à des modules plus efficaces ou l’ajout de panneaux sur des surfaces bien exposées, par exemple des ombrières si le site le permet, augmente le second terme.

## Bilan

Les 172 modules atteignent la puissance crête demandée. Les critères Bbio, Cep et résistance de façade sont satisfaits et le bilan entre dans l’écart autorisé par le cahier des charges BEPOS 2013. Le bilan annuel avec les consommations réelles supposées présente un déficit de 128 kWhep·m⁻²·an⁻¹.
