# Bac technologique STI2D — 8 - Kit Smart Pie - ITEC 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5d8077a496926007879842a8164e8014a86a6d7a#diff-d690074aadd047c5ccdd51f3aec1ce7acf23debc1ce64b6834362fd9844daaf1) |

## Présentation du sujet

Cet oral de contrôle de STI2D (2024-13-ITEC) prévoit une heure de préparation et vingt minutes d’interrogation, dont dix minutes d’exposé. Le kit Smart Pie transforme un vélo existant en vélo à assistance électrique en motorisant sa roue avant. La partie commune étudie sa chaîne de puissance et son autonomie. La partie ITEC porte sur la cinématique de la roue et du réducteur, le choix des matériaux et l’intérêt environnemental, social et économique du kit.

## Partie relative aux enseignements communs

### Q1

#### Solution

Les exigences du DTR1 permettent de compléter la chaîne de puissance du DTR2.

| Repère | Fonction | Constituant |
| --- | --- | --- |
| 1 | Stocker ou alimenter en énergie | **Batterie d’accumulateurs au lithium** |
| 2 | Convertir l’énergie électrique en énergie mécanique | **Moteur électrique sans balais (brushless)** |
| 3 | Adapter l’énergie mécanique | **Réducteur à train épicycloïdal** |

### Q2

#### Solution

La puissance à la roue est obtenue après la conversion par le moteur, de rendement $\eta_{\mathrm{mot}}$, puis après la transmission par le réducteur, de rendement $\eta_{\mathrm{red}}$.

$$P_{\text{élec}} = \frac{P_{\mathrm{roue}}}{\eta_{\mathrm{mot}}\eta_{\mathrm{red}}}$$

$$P_{\text{élec}} = \frac{200}{0{,}80\times 0{,}92}\,\mathrm{W}$$

$$\boxed{P_{\text{élec}} \approx 272\,\mathrm{W}}$$

### Q3

#### Solution

Le DTR1 donne une tension de 24 V et une capacité de 10 A·h.

$$E_{\mathrm{bat}} = U_{\mathrm{bat}}C_{\mathrm{bat}}$$

$$E_{\mathrm{bat}} = 24\times 10\,\mathrm{W\cdot h}$$

$$\boxed{E_{\mathrm{bat}} = 240\,\mathrm{W\cdot h}}$$

D’après le DTR3, **la batterie au lithium est la plus légère et la plus compacte** des trois technologies comparées. Elle se recharge plus vite et supporte environ 1 200 cycles, contre 400 pour le plomb et 500 pour le nickel. Ces avantages conviennent à un vélo utilisé régulièrement, malgré un prix d’achat supérieur et un risque de combustion signalé par le document.

### Q4

#### Solution

On prend $20\,\mathrm{km\cdot h^{-1}}$ comme vitesse moyenne et on applique le facteur de pertes de 1,2 donné dans l’énoncé.

$$A_a = \frac{E_{\mathrm{bat}}V}{P_{\text{élec}}F_p}$$

$$A_a \approx \frac{240\times 20}{272\times 1{,}2}\,\mathrm{km}$$

$$\boxed{A_a \approx 14{,}7\,\mathrm{km}}$$

**L’autonomie estimée est insuffisante pour l’aller-retour de 24 km du DTR1**, dans les conditions de puissance et de vitesse retenues.

## Partie relative à l'enseignement spécifique

### Q5

#### Solution

En roulement sans glissement, la distance parcourue pour un tour correspond au périmètre de la roue, de rayon apparent $R=0{,}339\,\mathrm{m}$.

$$d = 2\pi R$$

$$\boxed{d \approx 2{,}13\,\mathrm{m}}$$

### Q6

#### Solution

Pour exprimer les $20\,\mathrm{km\cdot h^{-1}}$ en mètres par seconde, on divise leur valeur numérique par 3,6.

$$v = \frac{20}{3{,}6}\,\mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 5{,}56\,\mathrm{m\cdot s^{-1}}}$$

Le roulement sans glissement donne la vitesse angulaire de la roue, notée $\omega_3$ sur le DTR4.

$$\omega_3 = \frac{v}{R}$$

$$\boxed{\omega_3 \approx 16{,}4\,\mathrm{rad\cdot s^{-1}}}$$

### Q7

#### Solution

La figure 5 du DTR4 donne 21 dents pour l’arbre moteur 1 et 93 dents pour la roue 3. La relation de Willis fournit le rapport de réduction $r$, défini comme la vitesse angulaire de sortie divisée par celle d’entrée.

$$r = \frac{\omega_3}{\omega_1}$$

$$r = -\frac{Z_1}{Z_3}$$

$$r = -\frac{21}{93}$$

$$\boxed{r \approx -0{,}226}$$

Le signe traduit des sens de rotation opposés pour une orientation commune de l’axe. La vitesse angulaire de l’arbre moteur a pour valeur absolue

$$|\omega_1| = \frac{|\omega_3|}{|r|}$$

$$\boxed{|\omega_1| \approx 72{,}6\,\mathrm{rad\cdot s^{-1}}}$$

### Q8

#### Solution

**On retient la famille des alliages d’aluminium.** Sur le DTR5, elle présente un domaine à droite de la ligne d’équiperformance, où une limite élastique élevée est associée à une masse volumique de l’ordre de $2\,700\,\mathrm{kg\cdot m^{-3}}$. Le domaine des alliages de magnésium, situé plus bas sur le diagramme, reste à gauche de la ligne. Le filtre préalable du sujet tient compte de la recyclabilité et de la bonne coulabilité requise pour le moyeu.

L’abscisse de la figure 6 indique la limite élastique. Une vérification quantitative de la rigidité demanderait le module de Young.

### Q9

#### Solution

Le vélo relève du matériel routier, pour lequel le sujet demande un coefficient de sécurité minimal de 3. Les minima se lisent au bas des échelles de la colonne de droite du DTR6.

| Matériau simulé | Coefficient de sécurité minimal | Critère routier |
| --- | ---: | --- |
| Alliage d’aluminium EN AW-2024 | 0,4352 | Insuffisant |
| Acier AISI 1020 (C20) | 2,055 | Insuffisant |
| Acier AISI 4340 (41 Cr Ni Mo 7-3-2) | 4,074 | Satisfait |

**La couronne doit être réalisée en acier AISI 4340**, seul des trois matériaux simulés à satisfaire le critère sous le chargement étudié.

### Q10

#### Solution

- **Batterie au lithium**. Elle offre une réserve de 240 W·h dans un ensemble compact et léger, et supporte environ 1 200 cycles dans le comparatif du DTR3. L’autonomie calculée sous l’hypothèse de 200 W à la roue reste inférieure aux 24 km exigés.
- **Réducteur épicycloïdal**. La disposition coaxiale permet d’intégrer la transmission au moyeu. Le réducteur diminue la vitesse de rotation et augmente le couple disponible à la roue, avec un rendement de 92 %.
- **Matériaux**. Un alliage d’aluminium allège le moyeu et se prête à la réalisation en fonderie d’après la sélection du DTR5. L’acier AISI 4340 satisfait le coefficient de sécurité requis pour la couronne dentée dans la simulation.

Selon les critères du DTR7, la conversion **prolonge l’usage d’un vélo existant** et peut éviter la fabrication et la mise au rebut liées à son remplacement. Si elle se substitue à des trajets en voiture, elle peut aussi réduire les émissions et la pollution liées aux déplacements. Sur le plan social, l’assistance améliore l’accès aux déplacements domicile-travail en réduisant l’effort nécessaire. Sur le plan économique, conserver le vélo peut limiter le coût d’accès à l’assistance électrique. La fabrication et la fin de vie de la batterie font partie du bilan environnemental.

## Bilan

Le kit permet de réemployer un vélo avec une transmission compacte et une couronne dimensionnée pour le cas simulé. À 20 km/h avec 200 W fournis en continu à la roue, les 14,7 km d’autonomie ne suffisent pas pour l’aller-retour de 24 km. Pour évaluer l’autonomie en conditions réelles, il reste à déterminer la puissance moyenne demandée au moteur sur ce trajet.
