# Bac technologique STI2D — Bac STI2D ITEC 2024 - Parc photovoltaïque flottant 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fe86e6f29c23275464ed7348a2003369e6989800#diff-2b2eebdfd8fed3e45978ae5507495442244459ce25722f49affe91fc16ba3996) |

## Présentation du sujet

**Nature de l'épreuve.** Épreuve d'enseignement de spécialité « Ingénierie, innovation et développement durable » du baccalauréat technologique STI2D, enseignement spécifique Innovation technologique et éco-conception (ITEC), session 2024 (jeudi 12 septembre 2024). Durée 4 heures, calculatrice autorisée. Deux parties indépendantes, à rédiger sur des copies séparées, et des documents réponses (DR, DRS) à rendre même vierges.

**Support.** Le parc photovoltaïque flottant de Saint-Élix-le-Château (Haute-Garonne) : deux îlots de flotteurs portant 34 000 panneaux SunPower Maxeon 3 de 425 Wc, inclinés à 11°, sur le lac du Vignoble (27,6 ha). Le fil rouge est le développement durable : bilan carbone, occupation des sols, préservation du milieu aquatique, choix des matériaux.

**Découpage et notions mobilisées.**

- **Partie commune** (12 points, 2 h 30 conseillées, 28 questions) :
  - Partie 1 (Q1.1 à Q1.6) : facteurs d'émission, proportionnalité, taux d'occupation, analyse multicritère ;
  - Partie 2 (Q2.1 à Q2.8) : puissance crête et vieillissement, diagramme de blocs internes (IBD) et nature des flux, onduleur, paramétrage d'une simulation PVGIS, ratio d'optimisation ;
  - Partie 3 (Q3.1 à Q3.6) : IBD de solutions concurrentes, aires composées, évaporation, poussée d'Archimède ;
  - Partie 4 (Q4.1 à Q4.5) : lecture d'une fiche Météo-France et d'une courbe, tableau de corrélation, projection d'une force, dimensionnement par excès ;
  - Partie 5 (Q5.1 à Q5.3) : nature des flux (MEI), adressage IPv4 et masque, LAN et WAN.
- **Partie spécifique ITEC** (8 points, 1 h 30 conseillée, 17 questions) :
  - Partie A (QA.1 à QA.7) : trigonométrie, isolement d'un solide, principe fondamental de la statique, solide soumis à deux forces, sollicitation simple, coefficient de sécurité ;
  - Partie B (QB.1 à QB.5) : choix multicritère d'un matériau, analyse du cycle de vie ;
  - Partie C (QC.1 à QC.5) : cinématique d'un mouvement de rotation, lecture de courbes, $V = R\omega$.

**Difficulté et gestion du temps.** Le sujet est long mais sans piège calculatoire : la difficulté tient à la lecture des documents (DT3 en petit format, DTS1 très coté, courbes du DT12 et du DRS5), aux conversions d'unités (ha en m², mm² en m², cm en m, N en daN) et à l'utilisation de l'échelle du tracé en QA.4. Compter environ 5 minutes par question dans chaque partie. **Questions abordables à ne pas laisser passer** : Q1.1 à Q1.4, Q2.1, Q2.2, Q2.6, Q2.7, Q3.2, Q3.5, Q4.1, Q4.4, Q4.5, Q5.2, QA.2, QA.5 à QA.7, QB.1 à QB.4, QC.4. Les questions d'argumentation (Q1.6, Q2.8, Q3.3, QB.5) rapportent si l'on s'appuie sur des valeurs calculées.

**Source des valeurs.** Les figures (DT3, DT8, DT10, DT11, DT12, DT13, DTS1, DTS3, DTS6, DTS7, DRS5) ont été lues sur le PDF du sujet ; les lectures graphiques sont signalées.

## Partie commune — Partie 1 : le parc photovoltaïque flottant permet-il de réduire l'impact environnemental ?

Cette partie chiffre le bénéfice carbone du parc, vérifie le taux de recouvrement du lac, puis compare le parc flottant à un parc au sol.

**Rappels de cours.**

- Un **facteur d'émission** s'exprime en t CO₂eq/MWh : l'émission vaut le produit de l'énergie produite par ce facteur, $M = e \times W$.
- **Unités de surface** : 1 ha = 10 000 m² = 0,01 km² ; 1 m² = 10⁶ mm².
- Une **analyse multicritère** compare des solutions critère par critère (+, 0, −) puis fait un bilan ; elle ne vaut que par les justifications de chaque note.

### Q1.1
> [!INDICATION]
> Dans le DT1, regarder la colonne « Impact CO₂ » plutôt que la colonne des proportions.

#### Solution
D'après le DT1, seules trois filières ont un impact CO₂ non nul : **le charbon (0,986 t CO₂eq/MWh), le fioul (0,777 t CO₂eq/MWh) et le gaz (0,429 t CO₂eq/MWh)**, c'est-à-dire les énergies fossiles. Elles ne représentent ensemble que 0,7 % + 0,4 % + 6,3 % = 7,4 % de la production d'électricité française en 2021.

> [!PIEGE]
> Le DT1 attribue un impact nul à la bioénergie dans son modèle. Il ne détaille pas le bilan carbone des différentes filières sur leur cycle de vie.

### Q1.2
> [!INDICATION]
> La ligne « Gaz » du DR1 donne le modèle de calcul : énergie de la filière, puis émission.

> [!INDICATION]
> Énergie de la filière = proportion × production du parc ; émission = impact unitaire × énergie. Les tonnes évitées sont celles que le mix aurait émises pour la même production.

#### Solution
On répartit la production annuelle du parc, $P = 15\,450$ MWh, selon les proportions du DT1, puis on multiplie chaque énergie par l'impact unitaire de sa filière.

| Filière | Proportion | W : énergie produite (MWh/an) | M : émission annuelle (t CO₂eq) |
|---|---|---|---|
| Gaz (donné) | 6,3 % | 0,063 × 15 450 = 973,35 | 0,429 × 973,35 = 417,56715 ≈ 417,57 |
| Charbon | 0,7 % | 0,007 × 15 450 = 108,15 | 0,986 × 108,15 ≈ 106,64 |
| Fioul | 0,4 % | 0,004 × 15 450 = 61,80 | 0,777 × 61,80 ≈ 48,02 |

Le DR1 affiche 417,56 t pour le gaz par troncature. En conservant les valeurs non arrondies, on obtient la masse totale émise par les filières carbonées sur un an.

$$\begin{aligned}
M_{\text{tot}} &= 417{,}56715 + 106{,}6359 + 48{,}0186 \\
&= 572{,}22165\ \text{t CO}_2\text{eq}
\end{aligned}$$

Le solaire ayant un impact nul en exploitation (DT1), produire ces 15 450 MWh avec la centrale plutôt qu'avec le mix français évite ces émissions :

$$\boxed{M_{\text{évitée}} \approx 572\ \text{t de CO}_2\text{eq par an}}$$

> [!PIEGE]
> Le DR1 écrit « 417,56 Tonnes de CO2 eq / MWh » : c'est une masse, en tonnes, pas un facteur d'émission. Écrire l'unité juste sur sa copie.

### Q1.3
> [!INDICATION]
> Proportion recouverte = surface des îlots / surface du plan d'eau ; les deux sont en hectares, pas de conversion.

> [!INDICATION]
> Chercher dans le DT3 la contrainte « Occuper une surface limitée », puis relier le résultat à la photosynthèse évoquée au-dessus de la question.

#### Solution
$$\begin{aligned}
\tau &= \frac{S_{\text{îlots}}}{S_{\text{lac}}} \\
&= \frac{12}{27{,}6} \\
&\approx 0{,}435
\end{aligned}$$

**Le parc recouvre environ 43,5 % du plan d'eau.** Le cahier des charges (DT3, exigence Id 25 « Occuper une surface limitée ») impose d'occuper moins de 50 % de la surface totale du plan d'eau : 43,5 % < 50 %, **l'exigence est respectée**.

Plus de la moitié du lac, soit 27,6 − 12 = 15,6 ha, reste découverte. La lumière qui y pénètre permet la photosynthèse des algues et des plantes aquatiques, ce qui contribue à l'oxygénation de l'eau. La distance de 20 m aux berges dépend de l'implantation des îlots et ne se déduit pas du seul taux de recouvrement.

> [!METHODE]
> « Vérifier une exigence » appelle toujours trois temps : la valeur calculée, la valeur du cahier des charges avec sa référence (Id), la comparaison conclue par une phrase.

### Q1.4
> [!INDICATION]
> Le parc de Cintegabelle donne un rendement surfacique (MWh par hectare) : l'appliquer à la production de Saint-Élix.

#### Solution
Le parc au sol de Cintegabelle produit 6 700 MWh sur 7,19 ha. Pour produire autant que Saint-Élix, il faudrait, par proportionnalité :

$$\begin{aligned}
S_{\text{sol}} &= 7{,}19 \times \frac{15\,450}{6\,700} \\
&\approx 16{,}6\ \text{ha}
\end{aligned}$$

| | Parc au sol de Cintegabelle | Parc flottant de Saint-Élix |
|---|---|---|
| Surface occupée par le parc (ha) | 7,19 | 12 (sur l'eau) |
| Production annuelle du parc (MWh) | 6 700 | 15 450 |
| Surface de terres cultivables utilisées pour produire 15 450 MWh (ha) | ≈ 16,6 | 0 |

Le parc flottant n'occupe aucune terre cultivable (les postes de transformation, d'environ 15 m² chacun, sont négligeables) :

$$\boxed{S_{\text{épargnée}} \approx 16{,}6\ \text{ha de terres cultivables}}$$

Remarque : rapporté à la surface occupée, le parc flottant produit aussi davantage, environ 1 290 MWh/ha contre 930 MWh/ha au sol.

> [!PIEGE]
> Ne pas comparer directement 7,19 ha et 12 ha : les deux parcs n'ont pas la même production. Il faut d'abord ramener le parc au sol à 15 450 MWh.

### Q1.5
> [!INDICATION]
> S'inspirer des signes déjà inscrits pour l'impact visuel. Utiliser les commentaires du DR3 et le résultat de la Q1.4 pour évaluer les autres critères.

> [!INDICATION]
> Pour la température, penser au coefficient de température de la puissance donné au DT5.

#### Solution
| Critère | Parc flottant | Parc au sol | Commentaire |
|---|---|---|---|
| Influence de la température ambiante sur la production | + | − | L'eau refroidit les panneaux et augmente leur production ; au sol, l'échauffement réduit la puissance (−0,27 %/°C, DT5). |
| Occupation des surfaces cultivables | + | − | Le parc flottant valorise un plan d'eau inexploité et n'occupe aucune terre cultivable ; pour la même production de 15 450 MWh, un parc au sol comme celui de Cintegabelle occuperait environ 16,6 ha de terres cultivables (Q1.4). |
| Impact sur la faune et la flore | 0 | 0 | Nuisances limitées dans les deux cas, compensées par des mesures imposées. |
| Impact visuel | + | − | (donné) |
| Maintenance de l'installation | − | + | Accès facile au sol ; sur l'eau, passerelles flottantes et milieu humide compliquent les interventions. |
| Bilan | 3 +, 1 − | 1 +, 3 − | |

**Le parc flottant est le moins impactant** : il est favorable sur trois critères sur cinq et défavorable sur un seul, la maintenance, qui est une contrainte d'exploitation plutôt qu'un impact sur l'environnement.

> [!METHODE]
> Un commentaire de tableau multicritère reprend un résultat chiffré du sujet (ici les 16,6 ha) : c'est ce qui distingue une justification d'une opinion.

### Q1.6
> [!INDICATION]
> Argumenter, c'est peser le pour et le contre puis conclure : rassembler les résultats chiffrés des questions précédentes.

> [!INDICATION]
> Côté limites, se demander ce que l'impact « 0 » du DT1 ne compte pas, et ce que l'installation fait au milieu aquatique.

#### Solution
**Arguments favorables.**

- En exploitation, le photovoltaïque n'émet pas de CO₂ (DT1). Par rapport au mix français, le parc évite environ 572 t CO₂eq par an (Q1.2). S'il remplaçait une production entièrement au gaz, l'économie atteindrait 0,429 × 15 450 ≈ 6 630 t CO₂eq par an, et environ 15 200 t pour le charbon.
- Il n'entre pas en concurrence avec l'agriculture : environ 16,6 ha de terres cultivables épargnés (Q1.4), sur un plan d'eau jusque-là inexploité.
- Le recouvrement limité à 43,5 % laisse passer la lumière nécessaire à la photosynthèse sur la partie découverte (Q1.3). L'ombrage limite l'évaporation (Q3.3), le refroidissement par l'eau améliore le rendement et la faible hauteur (44 cm) réduit l'impact visuel.

**Limites.**

- L'impact nul du DT1 ne compte que l'exploitation : fabrication des panneaux, des flotteurs en plastique et des câbles, transport et fin de vie ont un coût environnemental.
- Le milieu aquatique doit être protégé des polluants (DT3, exigence Id 23) et du réchauffement des eaux (Id 22) ; la maintenance sur l'eau est plus contraignante.
- La production est intermittente : rien la nuit, et en janvier une rangée produit environ 2,7 fois moins qu'en juillet (DT8 : 516,8 kWh contre 1 410,9 kWh).

**Conclusion.** Par rapport aux moyens fossiles, **le parc flottant réduit fortement les impacts environnementaux** (émissions de CO₂) ; par rapport à un parc au sol, il épargne en plus les terres cultivables. Ses impacts résiduels tiennent surtout au cycle de vie des équipements, que le choix des matériaux permet de limiter.

> [!PIEGE]
> Une réponse qui ne donne que des avantages reste incomplète : « permette (ou non) » appelle une nuance. Le nucléaire et l'hydraulique ont aussi un impact nul dans le DT1 : face à eux, l'argument décisif n'est plus le CO₂.

## Partie commune — Partie 2 : comment optimiser la production d'énergie électrique dans l'espace disponible du plan d'eau ?

Cette partie vérifie la puissance installée, décrit la chaîne d'énergie de la centrale, puis exploite une simulation PVGIS pour justifier l'inclinaison de 11°.

**Rappels de cours.**

- La **puissance crête** (Wc) est la puissance d'un panneau dans les conditions normalisées de test (éclairement de 1 000 W/m², cellules à 25 °C). Elle diminue avec le vieillissement des cellules.
- **Domaines de tension** pour une tension nominale $U$ en volts. En alternatif, la BT correspond à $50 < U \leq 1\,000$ et la HTA à $1\,000 < U \leq 50\,000$. En continu, la BT correspond à $120 < U \leq 1\,500$.
- L'**onduleur** convertit le continu en alternatif ; le **transformateur** ne fonctionne qu'en alternatif et change la valeur de la tension.
- Dans un **IBD** (SysML), les ports portent des flèches indiquant le sens du flux ; chaque flux est identifié par sa nature.

### Q2.1
> [!INDICATION]
> Puissance crête totale = nombre de panneaux × puissance nominale d'un panneau ; lire la colonne SPR-MAX3-425 du DT5.

#### Solution
Le panneau SPR-Max3-425 a une puissance nominale de 425 Wc, avec une tolérance de +5/−0 % (DT5).

$$\begin{aligned}
P_c &= N \times P_{\text{panneau}} \\
&= 34\,000 \times 425 \\
&= 14\,450\,000\ \text{Wc}
\end{aligned}$$

$$\boxed{P_c = 14{,}45\ \text{MWc}}$$

La tolérance étant positive, c'est une valeur minimale : la puissance crête réelle dépasse les 13 MWc annoncés par le client.

### Q2.2
> [!INDICATION]
> Le DT4 donne un pourcentage garanti à 25 ans ; le DT3 donne la puissance exigée après 25 ans (exigence « Produire de l'énergie électrique »).

#### Solution
Le constructeur garantit au moins 92,0 % de la puissance nominale au bout de 25 ans (DT4) :

$$\begin{aligned}
P_{C25} &= 0{,}92 \times P_c \\
&= 0{,}92 \times 14{,}45 \\
&\approx 13{,}29\ \text{MWc}
\end{aligned}$$

$$\boxed{P_{C25} \approx 13{,}3\ \text{MWc}}$$

Le cahier des charges (DT3, exigence Id 1.3) demande une puissance installée d'au moins 13 MWc après 25 ans de fonctionnement : 13,3 MWc ≥ 13 MWc, **l'installation est conforme**. Le DT4 donne directement la puissance minimale garantie à 25 ans. Le taux annuel maximal de 0,25 % ne suffit pas à justifier une perte linéaire de 25 × 0,25 % de la puissance nominale.

> [!METHODE]
> Pour vérifier une puissance minimale à une échéance donnée, utiliser la garantie du constructeur à cette échéance, rapportée à la puissance nominale.

### Q2.3
> [!INDICATION]
> Comparer avec le diagramme de nuit, déjà orienté : de jour, quel bloc fournit l'énergie, et lesquels la reçoivent ?

> [!INDICATION]
> Repérer la dérivation qui alimente les auxiliaires et déterminer le sens du flux sur cette branche lorsque la centrale produit.

#### Solution
Le jour, l'énergie électrique va des panneaux vers le réseau ; les auxiliaires sont alimentés par la production. Flèches à placer sur les ports du DR4 (fonctionnement de jour) :

- Chaîne de panneaux → Onduleur ;
- Onduleur → Transformateur 400 V/20 kV ;
- Transformateur → Poste de livraison 20 kV ;
- Poste de livraison → Réseau de distribution 20 kV (flèche entrante vers le bas sur le réseau) ;
- Poste de livraison → Auxiliaire (flèche vers le bas sous le poste, flèche vers la gauche sur l'auxiliaire, comme la nuit).

Par rapport au fonctionnement de nuit, seul le flux entre le réseau et le poste de livraison change de sens.

### Q2.4
> [!INDICATION]
> Suivre la conversion le long de la chaîne : les panneaux produisent du continu, le transformateur porte la mention 400 V/20 kV.

#### Solution
Identifiants des flux sur le DR4 :

- entre la chaîne de panneaux et l'onduleur : **énergie électrique DC BT** (courant continu des panneaux en série, tension système au plus 1 000 V, DT5) ;
- entre l'onduleur et le transformateur : **énergie électrique AC BT** (400 V alternatif) ;
- entre le poste de livraison et le réseau de distribution : **énergie électrique AC HTA** (20 kV alternatif).

**Rôle de l'onduleur** : les panneaux produisent un courant continu, alors que le transformateur et le réseau public fonctionnent en alternatif (un transformateur ne fonctionne pas en continu). L'onduleur **convertit le courant continu en courant alternatif** à 50 Hz, synchronisé sur le réseau, ce qui permet d'élever la tension puis d'injecter l'énergie.

> [!PIEGE]
> Ne pas confondre l'onduleur (continu → alternatif) avec le transformateur (alternatif → alternatif de tension différente), ni avec un redresseur (alternatif → continu).

### Q2.5
> [!INDICATION]
> Les deux premières lignes se cochent avec le DT5 (type de cellules) et la description de la structure ; les trois dernières se calculent ou se lisent dans l'énoncé de la question.

> [!INDICATION]
> La puissance crête à saisir est celle de la rangée simulée, pas celle du parc.

#### Solution
| Paramètre PVGIS | Valeur |
|---|---|
| Technologie d'un panneau | **Silicium monocristallin** (DT5 : 112 cellules monocristallines Maxeon) |
| Position de montage | **À l'air libre** (structure flottante indépendante, non intégrée à un bâtiment) |
| Puissance crête (kWc) | 20 × 0,425 = **8,5 kWc** |
| Inclinaison (°) | **11** |
| Azimut (°) | **15** (valeur donnée p. 7 pour le DR5). PVGIS compte les angles depuis le sud, positivement vers l'ouest. Un décalage de 15° vers l'est, comme le suggère le DT8, se saisit donc −15°. |

> [!PIEGE]
> Saisir 14 450 kWc (le parc) au lieu de 8,5 kWc (la rangée de 20 panneaux) fausse toute la simulation.

### Q2.6
> [!INDICATION]
> Repérer la colonne de production électrique en kWh et lire la ligne « Total » demandée.

#### Solution
Ligne « Total » du DT8 (inclinaison 11°) :

$$\boxed{E_{an} = 10\,002{,}5\ \text{kWh}}$$

On reporte ce total dans la première colonne du DR6. Les douze valeurs mensuelles de la colonne $E_m$ donnent pourtant 11 967,5 kWh, soit 1 965 kWh de plus. Pour les Q2.7 et Q2.8, on conserve les 10 002,5 kWh imprimés, puisque la consigne demande de relever le total.

> [!PIEGE]
> Les 1 488,5 kWh/m² affichés sur la ligne « Total » se rapportent à l'irradiation reçue par unité de surface. La production électrique se lit en kWh.

### Q2.7
> [!INDICATION]
> $R_A = E_{an}/D_p$, avec $D_p$ en mètres. Vérifier l'unité des distances du DR6 en la comparant à la figure 4.

#### Solution
Le DR6 indique des mètres, mais la figure 4 cote $D_p$ en centimètres. Vu les dimensions des panneaux, on interprète 158, 205 et 251 comme des centimètres, soit 1,58 m, 2,05 m et 2,51 m. On calcule $R_A = E_{an}/D_p$.

$$\begin{aligned}
R_{A,11} &= \frac{10\,002{,}5}{1{,}58} \\
&\approx 6\,331\ \text{kWh}\cdot\text{m}^{-1}
\end{aligned}$$

$$\begin{aligned}
R_{A,22} &= \frac{12\,673}{2{,}05} \\
&\approx 6\,182\ \text{kWh}\cdot\text{m}^{-1}
\end{aligned}$$

$$\begin{aligned}
R_{A,35} &= \frac{13\,053}{2{,}51} \\
&\approx 5\,200\ \text{kWh}\cdot\text{m}^{-1}
\end{aligned}$$

| Angle α (°) | 11 | 22 | 35 |
|---|---|---|---|
| Distance Dp (m) | 1,58 | 2,05 | 2,51 |
| Énergie Ean (kWh) | 10 002,5 | 12 673 | 13 053 |
| Ratio RA (kWh·m⁻¹) | **≈ 6 331** | **≈ 6 182** | **≈ 5 200** |

Avec l'unité « m » prise à la lettre dans le DR6, on obtiendrait respectivement 63,31, 61,82 et 52,00 kWh/m. Le classement reste le même.

> [!PIEGE]
> Le quotient doit porter sur des longueurs exprimées en mètres. Si les données sont en centimètres, diviser la distance par 100 avant de calculer le ratio.

### Q2.8
> [!INDICATION]
> Comparer l'évolution de $E_{an}$ et celle de $R_A$ quand α augmente : pourquoi faut-il écarter davantage les rangées inclinées ?

> [!INDICATION]
> La surface du lac est la ressource limitée : quel critère mesure le mieux la production par unité de surface occupée ?

#### Solution
Dans les trois configurations du DR6, plus une rangée est inclinée, plus elle produit (de 10 003 à 13 053 kWh entre 11° et 35°), mais plus son ombre portée est longue : il faut écarter davantage les rangées (de 1,58 à 2,51 m). Sur un plan d'eau de surface limitée, le critère pertinent est l'énergie produite par mètre de plan d'eau occupé : **le ratio RA est maximal à 11°** (environ 2,4 % de plus qu'à 22° et 22 % de plus qu'à 35°). À largeur de rangée fixée, on peut ainsi installer davantage de rangées sur la même surface. À nombre de rangées fixé, c'est en revanche la configuration à 35° qui produit le plus.

**Paramètres influents** : l'inclinaison α et la distance entre rangées $D_p$ (ombrage mutuel), l'orientation (azimut proche du sud), la température des panneaux (refroidis par l'eau) et leur rendement. Parmi les trois configurations étudiées, le choix de 11° optimise la production dans l'espace disponible ; il limite aussi la hauteur du parc (44 cm), la prise au vent et l'impact visuel.

> [!METHODE]
> Optimiser sous contrainte, c'est choisir le bon ratio : ici l'énergie par mètre de lac et non l'énergie par rangée. La meilleure rangée isolée (35°) n'est pas le meilleur parc.

## Partie commune — Partie 3 : comment maintenir des modules photovoltaïques en surface d'un plan d'eau en toute sécurité et en minimisant les impacts environnementaux ?

Cette partie compare les solutions de maintien, chiffre l'ombre portée sur l'eau et vérifie la flottaison d'un module.

**Rappels de cours.**

- Une **aire composée** se calcule par addition et soustraction de formes simples : rectangle $L \times l$, disque $\pi d^2/4$.
- **Poussée d'Archimède** : un corps flottant à l'équilibre déplace un volume d'eau dont le poids égale son propre poids, $\rho\, V_{\text{immergé}}\, g = m g$. Pour un flotteur à parois verticales, $V_{\text{immergé}} = S \times h_i$.

### Q3.1
> [!INDICATION]
> Suivre sur le DT9 le chemin des efforts, des panneaux jusqu'à ce qui supporte l'ensemble, en reprenant les noms du document.

#### Solution
D'après le DT9 :

- **Solution n°2, centrale sur pilotis** : Panneaux solaires → Fixations → Plancher → **Pilotis** → **Fonds de l'étang** (milieu extérieur, hors de la frontière du système).
- **Solution n°3, centrale suspendue** : Panneaux solaires → Fixations → **Plancher** → Câbles → **Piliers** → Rives gauche et droite.

> [!METHODE]
> Dans un IBD, le dernier bloc hors du cadre pointillé appartient au milieu extérieur (plan d'eau, fonds de l'étang, rives) : il reprend les efforts sans faire partie du système.

### Q3.2
> [!INDICATION]
> Le rectangle S a pour côtés 1 812 mm et la somme des deux cotes horizontales.

> [!INDICATION]
> Compter les ouvertures de chaque type dans le rectangle du DT10 avant de retrancher leurs aires. Convertir en m² avant de multiplier par 34 000.

#### Solution
Le rectangle couvre la largeur du panneau et celle de l'allée de flotteurs :

$$\begin{aligned}
S &= (1\,046 + 758) \times 1\,812 \\
&= 3\,268\,848\ \text{mm}^2
\end{aligned}$$

$$\boxed{S \approx 3{,}27\ \text{m}^2}$$

Dans le rectangle du DT10, on compte **deux ouvertures oblongues** de surface $S_1$ chacune et **quatre bandes rectangulaires** de surface $S_2$ chacune. On les retranche toutes pour obtenir la surface de masque.

$$\begin{aligned}
S_m &= S - 2S_1 - 4S_2 \\
&= 3\,268\,848 - 2 \times 63\,248 - 4 \times 35\,140 \\
&= 3\,001\,792\ \text{mm}^2
\end{aligned}$$

$$\boxed{S_m \approx 3{,}00\ \text{m}^2}$$

Pour les 34 000 panneaux, on garde la valeur non arrondie en mètres carrés.

$$\begin{aligned}
S_{mt} &= 34\,000 \times 3{,}001\,792 \\
&= 102\,060{,}928\ \text{m}^2
\end{aligned}$$

$$\boxed{S_{mt} \approx 10{,}2\ \text{ha}}$$

Le masque représente environ 37 % des 27,6 ha du lac. Il est inférieur à l'emprise de 12 ha des îlots (Q1.3) puisque les ouvertures laissent passer la lumière.

> [!PIEGE]
> 1 m² = 10⁶ mm² (et non 10³) : 3 268 848 mm² font 3,27 m². Une erreur de conversion donne une surface de masque absurde, plus grande que le lac.

### Q3.3
> [!INDICATION]
> Reprendre un à un les facteurs d'évaporation listés au-dessus de la question et dire comment la centrale agit sur chacun.

#### Solution
La centrale agit sur les facteurs d'évaporation listés :

- **Surface exposée** — Les panneaux et les flotteurs masquent environ 10,2 ha, soit 37 % du lac (Q3.2).
- **Apport de chaleur** — Les panneaux interceptent le rayonnement solaire, si bien que l'eau ombragée se réchauffe moins.
- **Vent** — Les îlots peuvent ralentir le renouvellement de l'air au ras de l'eau.
- **Humidité de l'air** — L'air moins renouvelé sous les panneaux peut se charger en vapeur d'eau, ce qui ralentit l'évaporation.
- **Type de matériau** — Les flotteurs en plastique étanche réduisent la surface de contact direct entre l'eau et l'air.

**La centrale limite donc l'évaporation et préserve la ressource en eau du lac.**

> [!METHODE]
> Quand l'énoncé fournit une liste de facteurs, la réponse attendue la reprend point par point, en s'appuyant sur un résultat chiffré (ici les 10,2 ha de masque).

### Q3.4
> [!INDICATION]
> Surface grisée = rectangle extérieur − évidement central.

> [!INDICATION]
> L'évidement est oblong : un rectangle de largeur $d$ et de longueur $a$ (partie droite repérée par les pointillés), fermé par deux demi-disques de diamètre $d$, soit un disque entier.

#### Solution
La surface grisée est le rectangle extérieur privé de l'évidement oblong central, formé d'un rectangle $a \times d$ et de deux demi-disques de diamètre $d$ :

$$\begin{aligned}
S_{\text{évidement}} &= a \times d + \frac{\pi d^2}{4} \\
&= 631 \times 315 + \frac{\pi \times 315^2}{4} \\
&\approx 198\,765 + 77\,931 \\
&\approx 276\,696\ \text{mm}^2
\end{aligned}$$

$$\begin{aligned}
S_a &= L \times l - S_{\text{évidement}} \\
&\approx 1\,890 \times 980 - 276\,696 \\
&\approx 1\,575\,504\ \text{mm}^2
\end{aligned}$$

$$\boxed{S_a \approx 1{,}58\ \text{m}^2}$$

La Q3.5 impose ensuite la valeur approchée de 1,60 m².

> [!PIEGE]
> Oublier les deux demi-disques (évidement pris comme un simple rectangle $a \times d$) donne environ 1,65 m². La valeur 1,60 m² fournie à la question suivante sert de contrôle.

### Q3.5
> [!INDICATION]
> Isoler $h_i$ dans l'égalité poussée = poids ; $g$ se simplifie. Résultat en mètres, puis en millimètres.

#### Solution
À l'équilibre, la poussée de l'eau compense le poids (la surface de la relation de l'énoncé est la surface d'appui $S_a$) :

$$\rho \times S_a \times h_i \times g = m \times g$$

$$\begin{aligned}
h_i &= \frac{m}{\rho \times S_a} \\
&= \frac{34{,}4}{1\,000 \times 1{,}60} \\
&= 0{,}0215\ \text{m}
\end{aligned}$$

$$\boxed{h_i = 21{,}5\ \text{mm}}$$

> [!PIEGE]
> L'énoncé écrit « S1 » dans la formule de la poussée ; il s'agit de la surface d'appui $S_a$ = 1,60 m², pas de la surface hachurée $S_1$ de la Q3.2.

### Q3.6
> [!INDICATION]
> Comparer la hauteur d'immersion à l'épaisseur du flotteur (figure 6).

#### Solution
**Oui, la structure reste en surface.** La hauteur d'immersion (21,5 mm) est bien inférieure à l'épaisseur du flotteur (150 mm). Il reste environ 128,5 mm de franc-bord. Le flotteur ne serait totalement immergé que pour une masse de 1 000 × 1,60 × 0,150 = 240 kg, soit environ sept fois la masse de l'ensemble. La flottaison est donc vérifiée pour le module de 34,4 kg à l'équilibre.

## Partie commune — Partie 4 : comment stabiliser la position de la centrale sur le lac ?

Cette partie dimensionne l'ancrage de l'îlot Sud : effort maximal du vent, capacité d'un pieu vissé, nombre de pieux.

**Rappels de cours.**

- **Projection d'une force** : une force $T$ inclinée d'un angle α sur l'horizontale a une composante horizontale $T\cos\alpha$.
- **Dimensionnement** : un nombre de pièces se calcule par division puis s'arrondit toujours à l'entier **supérieur** ; une valeur lue dans un tableau se prend du côté de la sécurité.
- 1 m/s = 3,6 km/h.

### Q4.1
> [!INDICATION]
> Dans la fiche climatologique, chercher la ligne des records de rafales et la colonne « Année ».

#### Solution
Fiche climatologique de Palaminy (DT11), ligne « La rafale maximale de vent » :

$$\boxed{v_{max} = 33{,}7\ \text{m}\cdot\text{s}^{-1}}$$

relevée en décembre 2011, soit 33,7 × 3,6 ≈ 121 km/h.

> [!PIEGE]
> La « vitesse du vent moyennée sur 10 mn » (2 m/s en moyenne annuelle) n'est pas une rafale : c'est la rafale maximale qui dimensionne l'ancrage.

### Q4.2
> [!INDICATION]
> Placer 33,7 m/s en abscisse du DT12 et lire l'ordonnée ; encadrer la lecture entre deux points sûrs de la courbe.

#### Solution
Sur la courbe du DT12, pour $v = 33{,}7$ m/s, la force se lit entre 165 kN (30 m/s) et 225 kN (35 m/s) :

$$\boxed{F_v \approx 210\ \text{kN}}$$

(lecture graphique, à ±5 kN près).

> [!METHODE]
> Sur une courbe non linéaire (ici l'effort croît comme le carré de la vitesse), une interpolation linéaire entre deux points proches suffit pour une lecture, mais pas pour extrapoler loin.

### Q4.3
> [!INDICATION]
> 6 700 N·m n'est pas dans le tableau : laquelle des deux valeurs voisines garantit que la capacité annoncée est réellement atteinte ?

#### Solution
Le couple mesuré, 6 700 N·m, se situe entre deux lignes du tableau : 6 404 N·m (2 000 psi) et 7 294 N·m (2 250 psi). On retient **la valeur immédiatement inférieure, 6 404 N·m** : le couple réellement obtenu la dépasse, la capacité correspondante est donc assurée. Prendre 7 294 N·m reviendrait à attribuer au pieu une capacité liée à un couple qui n'a pas été atteint. C'est le **choix sécuritaire**.

### Q4.4
> [!INDICATION]
> Arrachement = traction : lire la colonne « Capacité en tension », en kN, sur la ligne retenue à la question précédente.

#### Solution
Pour 6 404 N·m, colonne « Capacité en tension » du tableau L5K-200 (DT13) :

$$\boxed{T_{A\,L5K} = 47{,}3\ \text{kN}}$$

Cette force correspond au poids d'une masse d'environ 4 821 kg. Le DT13 inclut déjà un facteur de sécurité d'au moins 2.

> [!PIEGE]
> La colonne « Capacité en compression » (94,5 kN) concerne la portance, pas l'arrachement.

### Q4.5
> [!INDICATION]
> Appliquer la relation donnée $T_A \cos 12^\circ$ (calculatrice en degrés), puis diviser l'effort du vent par la capacité d'un pieu.

#### Solution
$$\begin{aligned}
T_{H\,L5K} &= T_{A\,L5K} \times \cos 12^\circ \\
&= 47{,}3 \times \cos 12^\circ \\
&\approx 46{,}3\ \text{kN}
\end{aligned}$$

En supposant l'effort réparti également entre les $n$ pieux, il faut $n\,T_{H\,L5K} \geq F_v$.

$$\begin{aligned}
n &\geq \frac{F_v}{T_{H\,L5K}} \\
&\approx \frac{210}{46{,}3} \\
&\approx 4{,}54
\end{aligned}$$

On arrondit à l'entier supérieur : **il faut 5 Techno Pieux** pour reprendre l'effort horizontal du vent sur l'îlot Sud.

> [!PIEGE]
> Arrondir 4,54 à 4 laisserait l'ancrage sous-dimensionné. Le résultat (5 pieux) ne change pas pour une lecture de $F_v$ entre 200 et 230 kN.

## Partie commune — Partie 5 : comment structurer le réseau de communication ?

Cette partie identifie la nature des échanges avec la supervision, puis exploite l'adressage IPv4 du réseau de la centrale.

**Rappels de cours.**

- Les flux d'un système sont de trois natures : **matière, énergie, information**.
- **Masque /n** : les n premiers bits de l'adresse désignent le réseau. Un /27 laisse 5 bits pour les hôtes, soit 32 adresses dont la première (adresse du réseau) et la dernière (diffusion) sont réservées : $2^5 - 2 = 30$ hôtes.
- **Plages privées** : 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 ; elles ne circulent pas sur Internet. Un **LAN** couvre un site ; un **WAN** relie des sites distants ; le **routeur** fait le lien.

### Q5.1
> [!INDICATION]
> Lire le message échangé entre la centrale et le logiciel SCADA dans le diagramme de séquence : que transporte-t-il ?

#### Solution
Dans le DT7, la centrale transmet au logiciel SCADA le message « Récupérer les informations numérisées » : c'est un **flux d'information** (données numériques de production et de mesure), et non un flux d'énergie ou de matière.

### Q5.2
> [!INDICATION]
> Avec le masque /27, déterminer l'adresse du réseau et l'adresse de diffusion, puis choisir une adresse libre entre les deux.

#### Solution
Le réseau local est 172.16.64.0/27 : masque 255.255.255.224, soit 32 adresses de 172.16.64.0 (adresse du réseau) à 172.16.64.31 (adresse de diffusion). Les adresses utilisables vont de .1 à .30 ; sont déjà prises .2 (serveur DNS), .6 (station météo) et .30 (routeur).

**Proposition : caméra 2 = 172.16.64.10/27** (masque 255.255.255.224, passerelle 172.16.64.30). Toute adresse libre de .1 à .29, différente de celles déjà attribuées (y compris celle de la caméra 1), convient.

> [!PIEGE]
> 172.16.64.32 ou au-delà sort du sous-réseau /27 ; 172.16.64.0 et 172.16.64.31 sont réservées ; une adresse déjà attribuée crée un conflit.

### Q5.3
> [!INDICATION]
> Distinguer les clients du serveur et du routeur sur la figure 8. Repérer ensuite les réseaux desservis par les deux interfaces du routeur.

#### Solution
La figure 8 montre **trois clients sur le LAN**, les deux caméras et la station météo. Le serveur DNS et le routeur ont d'autres rôles. Le schéma étant partiel, on ignore le nombre total de clients du site. Le masque /27 offre $2^5 - 2 = 30$ adresses d'hôtes, dont une pour le routeur et une pour le serveur DNS. Il reste donc au plus 28 adresses pour des clients, y compris les trois représentés.

Les deux types de réseau :

- **LAN** (réseau local) — Le réseau Ethernet de la centrale se limite au site et utilise le sous-réseau privé 172.16.64.0/27 (plage privée 172.16.0.0/12).
- **WAN** (réseau étendu) — Le routeur relie la centrale à des sites distants via Internet. Le schéma attribue à son interface WAN l'adresse 203.0.113.1/30, réservée à la documentation.

Le routeur interconnecte les deux réseaux : c'est par lui que les données de la centrale rejoignent le logiciel SCADA distant.

> [!METHODE]
> Pour distinguer LAN et WAN, repérer l'étendue de chaque réseau et le rôle du routeur. Le caractère privé ou public d'une adresse ne suffit pas à déterminer le type de réseau.

## Partie spécifique ITEC — Partie A : comment s'assurer que le système de fixation des panneaux sur la structure flottante est bien adapté ?

Cette partie vérifie l'inclinaison du panneau, fait le bilan des actions qui s'exercent sur lui, puis contrôle la résistance d'une biellette par simulation.

**Rappels de cours.**

- **Trigonométrie du triangle rectangle** : $\sin\alpha$ = côté opposé / hypoténuse.
- **Principe fondamental de la statique** : un solide en équilibre a une somme des forces nulle et une somme des moments nulle.
- **Solide en équilibre sous deux forces** — Les deux forces sont directement opposées, portées par la droite qui joint leurs points d'application.
- **Coefficient de sécurité** : $s = R_e/\sigma_{max}$, où $R_e$ est la limite d'élasticité et $\sigma_{max}$ la contrainte maximale calculée ; il doit être au moins égal au minimum imposé.

### QA.1
> [!INDICATION]
> Former un triangle rectangle : l'hypoténuse est le panneau (cote 1 000), le côté vertical est la dénivellation entre ses deux extrémités.

> [!INDICATION]
> Biellettes verticales et alignement de B, C et de l'extrémité supérieure : les cotes verticales s'additionnent le long de la biellette. Utiliser l'entraxe de la biellette (dessin de définition) et les cotes 64,72 et 59,43.

#### Solution
Lecture du DTS1 : les liaisons A et B sont au même niveau sur le flotteur ; l'extrémité inférieure du panneau est à 59,43 mm au-dessus de ce niveau ; la biellette, verticale, a un entraxe BC = 190 mm (dessin de définition) ; l'extrémité supérieure du panneau, alignée avec B et C, est à 64,72 mm au-dessus de C. Les cotes verticales s'ajoutent le long de la droite (BC), d'où la dénivellation entre les deux extrémités du panneau :

$$\begin{aligned}
h &= 190 + 64{,}72 - 59{,}43 \\
&= 195{,}29\ \text{mm}
\end{aligned}$$

Le panneau mesure 1 000 mm entre ses extrémités (cote 1 000,00) :

$$\begin{aligned}
\sin\alpha &= \frac{h}{1\,000} \\
&\approx 0{,}195\,3
\end{aligned}$$

$$\boxed{\alpha \approx 11{,}3^\circ}$$

L'angle est compris entre 10,5° et 11,5° : **l'installation du panneau est conforme**.

> [!PIEGE]
> La cote 1 000 est mesurée le long du panneau : c'est l'hypoténuse, d'où un sinus (et non une tangente). La cote 145,00 ne sert pas à ce calcul.

### QA.2
> [!INDICATION]
> Faire le bilan des actions extérieures : la pesanteur, l'air, et chaque liaison avec un autre solide.

#### Solution
Le panneau isolé est soumis à **quatre forces extérieures** : son poids (en G), l'action du vent (en D), l'action du flotteur par l'articulation A et l'action des biellettes par l'articulation C.

> [!PIEGE]
> Les actions intérieures au panneau ne comptent pas. Inclure le poids du panneau, dont la masse de 18 kg est la seule prise en compte.

### QA.3
> [!INDICATION]
> Nommer chaque force sur le modèle de la force donnée : point d'application, puis « solide qui agit → solide qui subit ».

#### Solution
- En A : $\vec{F}_{A\ \text{flotteur}\to\text{panneau}}$ ;
- En C : $\vec{F}_{C\ \text{biellettes}\to\text{panneau}}$ ;
- En G : $\vec{P}$, poids du panneau, $\vec{F}_{G\ \text{pesanteur}\to\text{panneau}}$ (vertical vers le bas, 18 × 9,81 ≈ 177 N).

### QA.4
> [!INDICATION]
> La masse de la biellette est négligée et ses deux articulations sont parfaites. Appliquer la propriété du solide en équilibre sous deux forces.

> [!INDICATION]
> Pour le sens en C₁, regarder sur le DRS1 l'action des biellettes sur le panneau en C, puis appliquer le principe des actions réciproques. Convertir 302 N en daN avant d'appliquer l'échelle.

#### Solution
La biellette 1 isolée a une masse négligée et deux articulations parfaites : elle est soumise à **deux forces**. À l'équilibre, ces deux forces sont **directement opposées** : même droite d'action (B₁C₁, verticale), même norme (302 N), sens opposés.

- En C₁ : $\vec{F}_{C1\ \text{panneau}\to\text{biellette1}}$, verticale **vers le bas**, 302 N. Le vent plaque le panneau vers le bas et les biellettes le soutiennent en C (action vers le haut sur le DRS1) ; par action réciproque, le panneau appuie sur la biellette.
- En B₁ : $\vec{F}_{B1\ \text{flotteur}\to\text{biellette1}}$, verticale **vers le haut**, 302 N.

Longueur des vecteurs à l'échelle 1 mm = 1,5 daN :

$$\begin{aligned}
\ell &= \frac{30{,}2\ \text{daN}}{1{,}5\ \text{daN/mm}} \\
&\approx 20\ \text{mm}
\end{aligned}$$

> [!METHODE]
> Pour un solide en équilibre sous deux forces, tracer d'abord la droite joignant les deux points d'application. Les deux vecteurs ont la même longueur et des sens opposés.

### QA.5
> [!INDICATION]
> Les forces aux extrémités tendent-elles à allonger ou à raccourcir la biellette ?

#### Solution
Les deux forces sont dirigées l'une vers l'autre, vers l'intérieur de la biellette : **la biellette est sollicitée en compression** (cohérent avec le chargement du DTS3, appliqué vers le bas sur l'alésage supérieur).

> [!PIEGE]
> Si les forces s'éloignaient l'une de l'autre, ce serait de la traction. Le sens trouvé en QA.4 décide de la réponse.

### QA.6
> [!INDICATION]
> Les deux valeurs se lisent sur l'échelle de von Mises du DTS3 : la limite d'élasticité est signalée par une flèche, la contrainte maximale est le haut de l'échelle.

#### Solution
Sur le DTS3 : limite d'élasticité de l'alliage 2024 $R_e = 75{,}83$ MPa ; contrainte de von Mises maximale $\sigma_{max} = 11{,}10$ MPa, au voisinage de l'alésage supérieur.

$$\begin{aligned}
s &= \frac{R_e}{\sigma_{max}} \\
&= \frac{75{,}83}{11{,}10} \\
&\approx 6{,}83
\end{aligned}$$

$$\boxed{s \approx 6{,}8}$$

> [!PIEGE]
> L'échelle est en notation scientifique : 1,110e+01 signifie 11,10 et 7,583e+01 signifie 75,83 (en N/mm², c'est-à-dire en MPa).

### QA.7
> [!INDICATION]
> Comparer $s$ à la valeur minimale exigée en précisant le cas de charge étudié.

#### Solution
Pour le vent de 150 km/h étudié, $s \approx 6{,}8 \geq 2$. **La biellette est correctement dimensionnée au regard du critère de résistance imposé.** Cette simulation statique ne permet pas de conclure sur la fatigue ou la corrosion.

## Partie spécifique ITEC — Partie B : quel matériau choisir pour les flotteurs afin de réduire l'impact environnemental ?

Cette partie procède en deux filtres : critères technologiques (DTS2), puis analyse du cycle de vie (DTS4, DTS5).

**Rappels de cours.**

- Un **choix de matériau** compare chaque propriété à un seuil (minimum ou maximum) du cahier des charges.
- L'**analyse du cycle de vie** (ACV) évalue les impacts d'un produit de l'extraction des matières à la fin de vie, avec plusieurs indicateurs (empreinte carbone, énergie, acidification de l'air, eutrophisation de l'eau…). L'eutrophisation est l'enrichissement excessif d'une eau en nutriments, qui favorise la prolifération des algues.

### QB.1
> [!INDICATION]
> Lire les lignes PE-HD et PETP du DTS2, puis comparer chaque valeur au seuil indiqué sous le nom du critère : « mini » ou « maxi ».

#### Solution
| Critère technologique | PVC | PEHD | PETP |
|---|---|---|---|
| Module de Young E (mini 1 000 MPa) | 3 000 MPa (+) | 1 150 MPa (+) | 3 500 MPa (+) |
| Étanchéité : absorption d'eau (maxi 0,2 %) | 0,2 % (+) | 0,01 % (+) | 0,25 % (−) |
| Masse volumique (« densité » du DRS3, maxi 1,36 g/cm³) | 1,36 (+) | 0,95 (+) | 1,39 (−) |
| Température maxi d'utilisation (60 °C) | 60 °C (+) | 90 °C (+) | 100 °C (+) |
| Température mini d'utilisation (mini −15 °C) | −16 °C (+) | −50 °C (+) | −20 °C (+) |
| Bilan | 5 +, 0 − | **5 +, 0 −** | **3 +, 2 −** |

> [!PIEGE]
> Pour la température minimale, « mieux » signifie plus froid : −50 °C et −20 °C conviennent car ils sont inférieurs à −15 °C.

### QB.2
> [!INDICATION]
> S'appuyer sur le bilan du tableau et nommer les critères qui éliminent un matériau.

#### Solution
**Les deux matériaux retenus sont le PVC et le PEHD**, qui satisfont les cinq critères. Le PETP est écarté : il absorbe trop d'eau (0,25 % > 0,2 %) et il est trop dense (1,39 g/cm³ > 1,36 g/cm³).

### QB.3
> [!INDICATION]
> Les rubriques du DTS4 correspondent chacune à une étape ; les citer dans l'ordre chronologique de la vie du flotteur.

#### Solution
Les études couvrent les **cinq étapes du cycle de vie** (DTS4) :

1. **élaboration du matériau** (production du PVC rigide) ;
2. **fabrication** (moulage par injection, en Asie) ;
3. **transport** (16 000 km par bateau) ;
4. **utilisation** (30 ans, en Europe) ;
5. **fin de vie** (25 % recyclé, 24 % incinéré, 51 % en décharge).

### QB.4
> [!INDICATION]
> Relever les lignes « TOTAL » du DTS5, avec leurs unités.

#### Solution
| Indicateur | PEHD | PVC |
|---|---|---|
| Empreinte carbone (kg CO₂eq) | 70 | **140** |
| Énergie totale consommée (MJ) | 1 400 | **2 300** |
| Acidification de l'air (kg SO₂eq) | 0,53 | **1,1** |
| Eutrophisation de l'eau (kg PO₄eq) | 0,035 | **0,075** |
| Impact financier (dollars américains) | 33 | **68,10** |

> [!PIEGE]
> Relever les totaux, pas la valeur d'une seule étape (par exemple 65 kg CO₂eq pour la seule fabrication).

### QB.5
> [!INDICATION]
> Les deux matériaux satisfont aux mêmes exigences techniques. Comparer leurs indicateurs d'impact et chiffrer l'écart.

#### Solution
**Le PEHD est le matériau le plus adapté.** Le PEHD et le PVC satisfont tous deux aux cinq critères de la QB.1. Par rapport au PVC, le PEHD divise environ par deux l'empreinte carbone et l'acidification de l'air. Il réduit de plus de moitié l'eutrophisation de l'eau, critère essentiel pour un flotteur posé sur un lac. La consommation d'énergie diminue d'environ 39 % et le coût d'environ 52 %. De plus, sa masse volumique (0,95 g/cm³), inférieure à celle de l'eau (1 g/cm³), favorise la flottaison. Il n'absorbe pratiquement pas d'eau (0,01 %) et il supporte le mieux le froid (−50 °C).

> [!METHODE]
> Un choix de matériau se justifie en deux temps : un filtre éliminatoire (propriétés requises), puis un classement sur l'objectif de la partie (ici l'impact environnemental), chiffré.

## Partie spécifique ITEC — Partie C : la liaison entre les flotteurs d'accès est-elle adaptée aux conditions de houle ?

Cette partie décrit l'oscillation d'un flotteur d'accès, relève sa vitesse maximale, puis calcule la vitesse de glissement dans l'articulation.

**Rappels de cours.**

- Dans un triangle rectangle, $\cos\beta$ = côté adjacent / hypoténuse.
- **Mouvement de rotation** d'axe fixe : un point à la distance $R$ de l'axe a une vitesse $V = R\,\omega$ ($V$ en m/s, $R$ en m, $\omega$ en rad/s).
- **Composition des vitesses** : la vitesse relative de deux solides en un point est la différence de leurs vitesses par rapport au sol.

### QC.1
> [!INDICATION]
> Repérer le triangle rectangle dont l'hypoténuse relie les deux pivots du flotteur 2. Ses deux autres côtés suivent la verticale et l'horizontale.

> [!INDICATION]
> β est mesuré à partir de la verticale. La hauteur des vagues est donc le côté adjacent. Vérifier l'unité de la cote 60 à l'aide de la courbe du DRS5.

#### Solution
En position 1, le flotteur 2 relie le creux à la crête. Le DTS6 donne un entraxe de 1 m et une hauteur de vague cotée « 60 » sans unité. On l'interprète comme 60 cm, soit 0,60 m, ce que permet de vérifier le DRS5. L'angle β est mesuré entre la verticale et le flotteur.

$$\begin{aligned}
\cos\beta &= \frac{0{,}60}{1} \\
&= 0{,}60
\end{aligned}$$

$$\boxed{\beta \approx 53{,}1^\circ}$$

Cette valeur correspond au minimum de la courbe de β du DRS5 (environ 53°).

> [!PIEGE]
> Utiliser le sinus donnerait 36,9° : c'est l'angle avec l'horizontale, pas β. La courbe du DRS5 permet de vérifier.

### QC.2
> [!INDICATION]
> En position 2, le flotteur descend de la crête avec la même pente : il est symétrique de la position 1 par rapport à l'horizontale.

#### Solution
En position 2, le flotteur 2 descend depuis la crête : il fait avec la verticale ascendante l'angle 180° − 53,13° = 126,87° (maximum de la courbe de β, environ 127°). Le débattement est l'écart entre les deux positions :

$$\begin{aligned}
\theta &= 126{,}87^\circ - 53{,}13^\circ \\
&= 73{,}74^\circ
\end{aligned}$$

$$\boxed{\theta \approx 73{,}7^\circ}$$

Autrement dit, le flotteur passe d'une inclinaison de +36,87° à −36,87° par rapport à l'horizontale.

### QC.3
> [!INDICATION]
> Repérer les extremums de la courbe de ω, noter les instants correspondants, puis lire β à ces mêmes instants sur la courbe du haut.

#### Solution
Sur le DRS5, la vitesse de rotation $\omega_{\text{flotteur2/sol}}$ est sinusoïdale : elle est maximale en valeur absolue à **t = 0,25 s et t = 1,25 s**, où **ωMAXI = +4 rad/s** (passage de la position 1 à la position 2), et à **t = 0,75 s**, où **ω = −4 rad/s** (retour vers la position 1).

À ces instants, la courbe de β passe par **βMAXI = 90°**. **La vitesse maximale est atteinte quand le flotteur 2 est horizontal**, à mi-course entre les positions 1 et 2.

Contrôle de cohérence — Le flotteur parcourt θ ≈ 1,29 rad en 0,5 s. La vitesse angulaire moyenne sur ce trajet est donc d'environ 2,6 rad/s, inférieure au maximum de 4 rad/s lu sur la courbe.

> [!METHODE]
> Dans une oscillation sinusoïdale, la valeur absolue de la vitesse est maximale à mi-course et nulle aux positions extrêmes. Vérifier ici la correspondance entre les deux courbes en lisant leurs graduations de temps respectives.

### QC.4
> [!INDICATION]
> Le point A est sur la surface de contact de la liaison : son rayon se déduit du diamètre coté sur le DTS7.

> [!INDICATION]
> Appliquer $V = R\,\omega$ avec la vitesse de rotation relative donnée et $R$ en mètres.

#### Solution
D'après le DTS7, le contact entre les deux flotteurs se fait sur le diamètre Ø100 mm de la liaison pivot : le point A est à $R = 50$ mm de l'axe. Dans le mouvement de rotation du flotteur 1 par rapport au flotteur 2 autour de cet axe :

$$\begin{aligned}
V_{A\in 1/2} &= R \times \omega_{1/2} \\
&= 0{,}050 \times 8 \\
&= 0{,}4\ \text{m}\cdot\text{s}^{-1}
\end{aligned}$$

$$\boxed{V_{\text{frottement}} = 0{,}4\ \text{m}\cdot\text{s}^{-1}}$$

C'est cohérent avec la composition du DTS7 : les deux flotteurs tournent en sens opposés à 4 rad/s chacun, d'où 0,05 × 4 + 0,05 × 4 = 0,4 m/s.

> [!PIEGE]
> Prendre le diamètre (0,1 m) au lieu du rayon double le résultat ; garder 50 mm sans conversion donne 400, qui n'est pas en m/s.

### QC.5
> [!INDICATION]
> Comparer à la limite de 1 m/s fixée dans la présentation de la partie C, en rappelant que le calcul a été fait au pire instant.

#### Solution
La vitesse de frottement maximale, 0,4 m/s, est inférieure à la limite de 1 m/s (marge d'un facteur 2,5). **La liaison pivot respecte donc le critère de vitesse de frottement pendant toute l'oscillation étudiée.** Ce seul contrôle ne permet pas d'exclure toute usure prématurée.

## Bilan

**Méthodes à retenir.**

- Vérifier une exigence : valeur calculée, valeur du cahier des charges avec sa référence, comparaison et phrase de conclusion (Q1.3, Q2.2, QA.1, QA.7, QC.5).
- Raisonner par proportionnalité pour comparer deux installations à production égale (Q1.2, Q1.4).
- Choisir le bon ratio pour optimiser sous contrainte : énergie par mètre de plan d'eau plutôt qu'énergie par rangée (Q2.7, Q2.8).
- Lire les tableaux et les courbes du côté de la sécurité, puis arrondir un nombre de pièces à l'entier supérieur (Q4.3 à Q4.5).
- En statique, commencer par repérer les solides soumis à deux forces (QA.4, QA.5).
- Choisir un matériau en deux filtres : propriétés éliminatoires, puis impacts du cycle de vie (partie B).

**Prérequis à revoir.** Conversions d'unités (ha, m², mm², cm et m, daN, km/h et m/s) ; aires composées ; poussée d'Archimède ; domaines de tension BT et HTA, rôle de l'onduleur et du transformateur ; adressage IPv4 avec masque ; trigonométrie du triangle rectangle ; principe fondamental de la statique et coefficient de sécurité ; relation $V = R\omega$.

**Questions classiques transposables.** Le bilan carbone par facteurs d'émission (Q1.2), le taux de recouvrement (Q1.3), la puissance crête garantie après vieillissement (Q2.2), les flux d'un IBD de chaîne photovoltaïque (Q2.3, Q2.4), le paramétrage d'une simulation PVGIS (Q2.5), la flottaison (Q3.5), le dimensionnement d'un ancrage (Q4.5), le choix d'une adresse IP dans un sous-réseau (Q5.2), le solide soumis à deux forces et le coefficient de sécurité (QA.4 à QA.7), l'analyse du cycle de vie (QB.3 à QB.5), la vitesse de glissement dans une articulation (QC.4).

**Résultats de référence.** 572 t CO₂eq évitées par an ; 43,5 % du lac recouvert ; 16,6 ha de terres épargnés.

$P_c$ = 14,45 MWc et $P_{C25}$ ≈ 13,3 MWc ; $E_{an}$ = 10 002,5 kWh ; RA ≈ 6 331, 6 182 et 5 200 kWh/m.

$S_{mt}$ ≈ 10,2 ha ; $S_a$ ≈ 1,58 m² ; $h_i$ = 21,5 mm ; $F_v$ ≈ 210 kN et 5 pieux.

α ≈ 11,3° ; $s$ ≈ 6,8 ; PEHD ; β ≈ 53,1°, θ ≈ 73,7°, 4 rad/s et 0,4 m/s.
