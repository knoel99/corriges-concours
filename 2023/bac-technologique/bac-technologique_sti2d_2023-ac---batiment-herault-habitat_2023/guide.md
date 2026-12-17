# Bac technologique STI2D — 2023-AC - Bâtiment Hérault habitat 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ac93d8ce3e41bd1f5b89a9cbf1731f313932c7b9#diff-defe8b1b00600de53399e610f30bd42d0aee5f28f3de6c506e14a26ff989a030) |

## Présentation du sujet

Cet oral de contrôle de STI2D, en architecture et construction, étudie le nouveau siège de Hérault habitat à Montpellier. Le bâtiment compte six niveaux et sa toiture du R+5 est équipée de panneaux photovoltaïques. Le dossier demande de dimensionner cette installation, d’estimer sa production annuelle, puis de vérifier le bilan énergétique et la résistance thermique de la façade.

L’épreuve comporte une heure de préparation et 20 minutes d’interrogation, dont 10 minutes pour exposer les conclusions. Les cinq premières questions mobilisent les puissances nominales, la lecture d’une simulation d’irradiation et les rendements. Les cinq suivantes font intervenir les indicateurs du bâtiment, les transferts thermiques et le bilan entre consommation et production. La difficulté tient surtout au choix des données dans les annexes et au périmètre des comparaisons.

Pendant la préparation, repérer d’abord les exigences du DTR1 et les données numériques des autres annexes. Prévoir quelques minutes pour relire les unités et organiser l’exposé autour des conclusions sur les modules, la façade et les deux bilans BEPOS. Les questions 2, 5 et 6 se traitent rapidement une fois les valeurs repérées.

## Partie relative aux enseignements communs

La puissance crête, exprimée en watts-crête, caractérise les modules dans des conditions d’essai normalisées. L’énergie annuelle dépend du gisement solaire sur le plan des modules, de leur surface captante et des rendements de l’installation.

### Q1

> [!INDICATION]
> Suivre dans le DTR1 la branche qui conduit à la production d’électricité, puis chercher ailleurs dans le diagramme les contraintes portant sur l’implantation des panneaux.

> [!INDICATION]
> Identifier la grandeur qui dépend à la fois du nombre de panneaux et du modèle commandé.

#### Solution

L’exigence de production d’électricité du DTR1 prévoit une installation photovoltaïque **en toiture**, dont la puissance crête totale doit atteindre **49,28 kWc**. La solution proposée par le maître d’œuvre compte **176 modules de 280 Wc**. Le convertisseur doit être équipé d’onduleurs de puissance adaptée et de **rendement minimal de 95 %**.

Le diagramme impose aussi que les panneaux soient invisibles depuis un point de vue extérieur de même altitude. Pour tenir compte de la faible hauteur des acrotères, il fixe **une inclinaison maximale de 10°**.

**La vérification prioritaire avant la commande porte sur la puissance crête totale.** Si l’entreprise change le nombre de modules, elle doit recalculer la puissance disponible avec le modèle qu’elle propose.

### Q2

> [!INDICATION]
> Écrire la puissance de l’ensemble en fonction de l’effectif et de la puissance d’un module. En déduire la puissance minimale que doit afficher le tableau 1.

#### Solution

La proposition du maître d’œuvre donne la puissance visée.

$$
P_{\mathrm{cible}} = 176\times280\ \mathrm{Wc}
$$

$$
P_{\mathrm{cible}} = 49\,280\ \mathrm{Wc}
$$

Pour $N$ modules identiques, la puissance crête totale $P_{\mathrm{c}}$ s’obtient en additionnant les puissances nominales des modules.

$$
P_{\mathrm{c}} = N\,P_{\mathrm{module}}
$$

La puissance unitaire doit donc atteindre le quotient suivant.

$$
P_{\mathrm{module,min}} = \frac{P_{\mathrm{cible}}}{N}
$$

$$
P_{\mathrm{module,min}} = \frac{49\,280}{172}\ \mathrm{Wc}
$$

$$
P_{\mathrm{module,min}} \approx 286{,}5\ \mathrm{Wc}
$$

Le tableau 1 propose successivement 280, 285, 290, 295 et 300 Wc. À 285 Wc, 172 modules produiraient une puissance crête totale de 49,02 kWc. Le modèle de 290 Wc est le premier à franchir le seuil.

$$
P_{\mathrm{c}} = 172\times290\ \mathrm{Wc}
$$

$$
\boxed{P_{\mathrm{c}} = 49{,}88\ \mathrm{kWc}}
$$

Il faut donc commander **172 modules JA SOLAR JAM6(K)-60-290/PR**. La marge sur la puissance demandée est de 0,60 kWc.

### Q3

> [!INDICATION]
> Relier chaque paramètre à son origine dans le dossier. Chercher la localisation du bâtiment, la contrainte sur les acrotères et la flèche du nord du plan.

> [!INDICATION]
> Chercher à partir de quelle direction CALSOL compte l’azimut, puis interpréter le signe de l’azimut et la valeur de l’albédo.

#### Solution

| Entrée de CALSOL | Valeur et justification |
| --- | --- |
| **Ville** | Le bâtiment est situé à **Montpellier**. La station associée fournit les données solaires servant à estimer l’irradiation locale. |
| **Inclinaison du plan** | Les **5°** sont mesurés par rapport à l’horizontale. Cette faible inclinaison respecte les 10° maximaux du DTR1 et contribue à limiter la hauteur apparente des panneaux au-dessus de la toiture. |
| **Orientation du plan** | Dans le repère de CALSOL, **+45°** signifie un écart de 45° du sud vers l’ouest, donc une exposition **sud-ouest**. Sur la figure 6, la flèche du nord pointe vers le haut et la gauche du plan. Le sud-ouest correspond ainsi à la direction vers le bas du dessin, perpendiculaire aux rangées représentées. Le sens d’exposition est celui retenu dans le tableau 2. |
| **Albédo du sol** | **0,2** représente la fraction du rayonnement incident que le sol renvoie, soit **20 %**. La simulation retient ainsi un environnement relativement peu réfléchissant. Une partie de ce rayonnement peut parvenir aux modules. |

L’option d’affichage en **kWh·m⁻² cumulés** permet de relever le cumul annuel dans la dernière colonne. L’irradiation globale sur le plan des modules tient compte des contributions directe, diffuse et réfléchie.

### Q4

> [!INDICATION]
> Choisir la ligne d’irradiation globale associée à la géométrie réelle des panneaux. Multiplier la donnée surfacique par la surface qui reçoit le rayonnement.

> [!INDICATION]
> Suivre la chaîne de la figure 3 en passant de l’énergie solaire reçue à l’électricité fournie au réseau. Pour chaque perte, déterminer la fraction qui reste disponible.

#### Solution

Le tableau 2 donne **1 524 kWh·m⁻²·an⁻¹** pour l’irradiation globale dans le plan des modules, notée $H_{\mathrm{IGP}}$. La figure 3 donne une surface totale de cellules $S$ de 252,84 m². Leur produit donne l’énergie solaire que cette surface reçoit sur un an.

$$
E_{\mathrm{solaire}} = H_{\mathrm{IGP}}\,S
$$

$$
E_{\mathrm{solaire}} \approx 385\,328\ \mathrm{kWh}
$$

Le tableau 1 indique un rendement de **17,74 %** pour le module JAM6(K)-60-290/PR. Ce rendement se rapporte au module entier. Le calcul simplifié assimile la surface des modules à celle de leurs cellules. À ce rendement nominal, l’énergie électrique en courant continu avant déduction des pertes supplémentaires est

$$
E_{\mathrm{CC}} = \eta_{\mathrm{PV}}\,E_{\mathrm{solaire}}
$$

$$
E_{\mathrm{CC}} \approx 68\,357\ \mathrm{kWh}
$$

Les pertes de câblage et de température représentent une fraction $p$ de 0,10. Il reste 90 % de cette énergie après leur prise en compte. L’onduleur transforme le courant continu en courant alternatif et conserve 98,2 % de l’énergie qui lui parvient. On en déduit l’énergie électrique finale annuelle.

$$
E_F = H_{\mathrm{IGP}}\,S\,\eta_{\mathrm{PV}}\,\eta_{\mathrm{ond}}\,(1-p)
$$

$$
E_F = 1\,524 \times 252{,}84 \times 0{,}1774 \times 0{,}982 \times 0{,}90\ \mathrm{kWh}
$$

$$
\boxed{E_F \approx 60\,400\ \mathrm{kWh}\ \text{sur un an}}
$$

Pour exprimer cette production en énergie primaire par mètre carré de surface de référence, l’énoncé donne le coefficient 2,30 et la surface au sol $S_{\mathrm{sol}}$ de 2 940 m².

$$
E_{\mathrm{prod,calcul}} = \frac{2{,}30\,E_F}{S_{\mathrm{sol}}}
$$

On trouve environ 47,3 kWhep·m⁻²·an⁻¹. **L’énoncé retient 50 kWhep·m⁻²·an⁻¹ pour la suite de l’étude.**

> [!PIEGE]
> Les 1 490 kWh·m⁻²·an⁻¹ de la ligne IGH concernent le plan horizontal. La ligne IGP concerne le plan incliné étudié. Pour passer à l’énergie primaire par mètre carré de bâtiment, la surface au dénominateur est celle de référence du bâtiment.

### Q5

> [!INDICATION]
> Repérer la production retenue pour la suite et la consommation moyenne de comparaison. Choisir le dénominateur en lisant le pourcentage comme une « part de la consommation ».

#### Solution

Les deux données sont exprimées en énergie primaire par mètre carré et par an. Le quotient est donc sans unité et mesure la part de la consommation moyenne que la production compenserait sur une année.

$$
f = \frac{E_{\mathrm{prod}}}{C_{\mathrm{moy}}}
$$

$$
f = \frac{50}{157}
$$

$$
f \approx 0{,}318
$$

**La production représente environ 32 % de la consommation moyenne de référence.** C’est près d’un tiers. La production locale réduit les prélèvements du réseau quand elle coïncide avec les besoins électriques du bâtiment. Les excédents peuvent alimenter le réseau. Le ratio calculé ici est un bilan annuel établi sur une consommation moyenne de bureaux.

## Partie relative à l'enseignement spécifique

Le Bbio mesure les besoins liés à la conception du bâtiment. La RT 2012 fixe aussi un plafond pour le Cep, qui traduit une consommation d’énergie primaire. La qualité thermique de la façade agit sur les besoins, et le bilan BEPOS tient aussi compte de la production photovoltaïque.

### Q6

> [!INDICATION]
> Chercher les deux colonnes de la ligne Bbio du tableau 3. Relier cet indicateur aux besoins que l’enveloppe, l’orientation et les baies rendent plus ou moins importants.

#### Solution

Le **besoin bioclimatique Bbio** caractérise les besoins conventionnels liés au chauffage, au refroidissement et à l’éclairage artificiel. Il traduit la performance de la conception, en amont du choix des systèmes. Par exemple, une enveloppe isolante limite le besoin de chauffage, et un bon éclairage naturel réduit le besoin d’éclairage artificiel. Les protections solaires peuvent aussi limiter les besoins de refroidissement en été.

Le tableau 3 donne un Bbio de 87,8 points et un Bbio maximal de 168 points.

$$
\boxed{87{,}8 < 168}
$$

**Le critère Bbio de la RT 2012 est respecté**, avec une marge de 80,2 points.

### Q7

> [!INDICATION]
> Utiliser la note du tableau 3 pour délimiter les usages à additionner. Chercher leurs valeurs dans la figure 7.

> [!INDICATION]
> Pour la seconde vérification, lire l’équation de bilan dans le DTR1 et relever les deux données qui complètent la comparaison.

#### Solution

Le **Cep demandé par le DTR4** est la somme des consommations des cinq usages réglementés. Toutes les grandeurs énergétiques de cette question sont exprimées en kWhep·m⁻²·an⁻¹.

| Usage de la figure 7 | Consommation |
| --- | ---: |
| Chauffage | 16,70 |
| Refroidissement | 23,30 |
| Eau chaude sanitaire (ECS) | 5,00 |
| Éclairage | 12,10 |
| Auxiliaires | 21,50 |

$$
C_{\mathrm{ep}} = C_{\mathrm{chauffage}} + C_{\mathrm{refroidissement}} + C_{\mathrm{ECS}} + C_{\text{éclairage}} + C_{\mathrm{auxiliaires}}
$$

$$
C_{\mathrm{ep}} = 16{,}70 + 23{,}30 + 5{,}00 + 12{,}10 + 21{,}50
$$

$$
\boxed{C_{\mathrm{ep}} = 78{,}60}
$$

Le DTR1 et le tableau 3 fixent le plafond du Cep à 144.

$$
78{,}60 < 144
$$

**Les critères Cep et Bbio étudiés de la RT 2012 sont satisfaits.**

Le bilan BEPOS 2013 du cahier des charges élargit le calcul aux usages des occupants, évalués à 100. Il retranche ensuite la production photovoltaïque fixée à 50 par l’énoncé. Le résultat se compare à l’écart autorisé de 130.

$$
B_{\mathrm{BEPOS}} = C_{\mathrm{ep}} + C_{\mathrm{usagers}} - E_{\mathrm{prod}}
$$

$$
B_{\mathrm{BEPOS}} = 78{,}60 + 100 - 50
$$

$$
\boxed{128{,}60 < 130}
$$

**L’exigence de bilan BEPOS 2013 du cahier des charges est satisfaite**, avec une marge de 1,40 kWhep·m⁻²·an⁻¹.

> [!METHODE]
> Écrire le périmètre de chaque bilan avant de calculer. Le seuil Cep s’applique à la somme des cinq usages du diagramme. L’écart autorisé pour BEPOS 2013 s’applique au bilan incluant les occupants et la production.

### Q8

> [!INDICATION]
> Situer l’isolant par rapport aux nez de dalle et aux murs en béton. Examiner à la fois les chemins de fuite de la chaleur et la place de la masse du bâtiment par rapport à l’isolant.

#### Solution

- **Continuité de la couche isolante.** En enveloppant la façade, l’isolant extérieur peut passer devant les jonctions entre les planchers et les murs. Le flux de chaleur vers l’extérieur est réduit à ces endroits qui constitueraient autrement des ponts thermiques. Cela diminue les déperditions en période de chauffage.
- **Inertie thermique utile du béton.** Avec l’isolant à l’extérieur, le béton est du côté du volume intérieur. Il peut stocker une partie de la chaleur quand la température s’élève et la restituer quand elle baisse. Cela amortit ou décale les variations intérieures et peut réduire les pointes de chauffage et de refroidissement.

### Q9

> [!INDICATION]
> Sur l’étiquette de l’isolant, distinguer la conductivité de la résistance déclarée. Utiliser l’épaisseur et la conductivité pour vérifier la résistance.

> [!INDICATION]
> Suivre le trajet de la chaleur de l’air intérieur à l’air extérieur. Relever les couches traversées et les résistances figurant aux deux surfaces de la paroi.

#### Solution

Pour une couche homogène, la résistance thermique surfacique $R$ dépend de l’épaisseur $e$, convertie en mètres, et de la conductivité $\lambda$ en W·m⁻¹·K⁻¹.

$$
R = \frac{e}{\lambda}
$$

Le DTR5 indique 180 mm d’isolant ISOFAÇADE 30P et une conductivité de 0,030 W·m⁻¹·K⁻¹.

$$
R_{\mathrm{isolant}} = \frac{0{,}180}{0{,}030}\ \mathrm{m^2\cdot K\cdot W^{-1}}
$$

$$
R_{\mathrm{isolant}} = 6{,}00\ \mathrm{m^2\cdot K\cdot W^{-1}}
$$

Cette résistance, également déclarée sur l’étiquette, dépasse à elle seule les 5,40 m²·K·W⁻¹ exigés pour la façade. Pour calculer la résistance de la paroi entière, on additionne les résistances surfaciques des couches successives et celles des échanges aux surfaces intérieure et extérieure.

| Élément traversé | Résistance en m²·K·W⁻¹ |
| --- | ---: |
| Échanges aux deux surfaces | 0,17 |
| Plâtre de 13 mm | $0{,}013/0{,}25$ |
| Béton de 160 mm | $0{,}160/1{,}75$ |
| Isolant | 6,00 |
| Lame d’air | 0,15 |

$$
R_{\text{façade}} = R_{\mathrm{si}} + R_{\mathrm{se}} + R_{\text{plâtre}} + R_{\text{béton}} + R_{\mathrm{isolant}} + R_{\mathrm{air}}
$$

$$
R_{\text{façade}} = \left(0{,}17 + \frac{0{,}013}{0{,}25} + \frac{0{,}160}{1{,}75} + 6{,}00 + 0{,}15\right)\mathrm{m^2\cdot K\cdot W^{-1}}
$$

$$
\boxed{R_{\text{façade}} \approx 6{,}46\ \mathrm{m^2\cdot K\cdot W^{-1}}}
$$

**La façade est conforme à l’exigence**, avec une marge d’environ 1,06 m²·K·W⁻¹. L’isolant fournit l’essentiel de la résistance.

> [!PIEGE]
> La lame d’air a déjà sa résistance donnée dans l’énoncé. Les 0,17 m²·K·W⁻¹ correspondent à la somme des deux résistances superficielles et s’ajoutent une seule fois.

### Q10

> [!INDICATION]
> Repartir de la consommation totale supposée et appliquer le seuil que l’énoncé donne pour la mention « BEPOS réelle ».

> [!INDICATION]
> Identifier les deux termes du bilan sur lesquels agir. Penser aux consommations des occupants et à la surface de toiture déjà utilisée.

#### Solution

La consommation totale de 178 kWhep·m⁻²·an⁻¹ inclut les usages des occupants. La production retenue est de 50 kWhep·m⁻²·an⁻¹. Pour atteindre la mention « BEPOS réelle » au sens de l’énoncé, leur différence $B_{\text{réel}}$ doit être nulle ou négative.

$$
B_{\text{réel}} = C_{\mathrm{tot}} - E_{\mathrm{prod}}
$$

$$
B_{\text{réel}} = (178-50)\ \mathrm{kWh_{ep}\cdot m^{-2}\cdot an^{-1}}
$$

$$
\boxed{B_{\text{réel}} = 128\ \mathrm{kWh_{ep}\cdot m^{-2}\cdot an^{-1}}}
$$

**Le bâtiment est en deçà de la mention « BEPOS réelle ».** Il lui manque 128 kWhep·m⁻²·an⁻¹. La marge obtenue en Q7 est calculée par rapport à l’écart autorisé par le cahier des charges BEPOS 2013. Ici, le seuil est zéro.

Deux leviers peuvent se cumuler.

- **Réduire les consommations.** Adapter les horaires du chauffage, du refroidissement et de l’éclairage à l’occupation. Limiter les apports solaires d’été ou le fonctionnement des auxiliaires quand les besoins baissent. Réduire aussi les consommations liées aux occupants, par exemple avec des équipements efficaces et la mise hors tension des appareils inutilisés. L’économie de 0,9 kWhep·m⁻²·an⁻¹ attribuée à la façade donne l’ordre de grandeur d’une amélioration isolée.
- **Accroître la production renouvelable.** Améliorer la production par mètre carré de toiture avec des modules plus efficaces. Une extension de la surface captante, sur des ombrières par exemple, dépend des surfaces disponibles et de leur ensoleillement.

Si $x$ est l’économie de consommation et $y$ le supplément de production, tous deux en kWhep·m⁻²·an⁻¹, la condition de réussite est

$$
\boxed{x+y\geq 128}
$$

À production constante, la consommation totale devrait ainsi être ramenée à 50. À consommation constante, la production devrait atteindre 178.

## Bilan

Le dimensionnement photovoltaïque part de la puissance crête exigée et de la puissance unitaire d’un module. Pour le bilan annuel, choisir l’irradiation du plan des modules, multiplier par la surface captante et appliquer les rendements de la chaîne. Avant de comparer l’énergie produite à une consommation, harmoniser la période, la surface de référence et le type d’énergie.

Pour une paroi multicouche, convertir les épaisseurs en mètres, calculer les résistances et ajouter celles des deux surfaces. Pour un bilan de bâtiment, identifier les usages pris en compte, la production déduite et le seuil associé. Ce réflexe permet d’expliquer à l’oral pourquoi le bilan étudié satisfait le cahier des charges BEPOS 2013 et pourquoi le bâtiment reste en déficit dans le scénario de « BEPOS réelle ».
