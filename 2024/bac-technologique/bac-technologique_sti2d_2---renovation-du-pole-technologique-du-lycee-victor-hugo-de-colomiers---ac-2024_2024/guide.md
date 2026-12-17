# Bac technologique STI2D — 2 - Rénovation du pôle technologique du lycée Victor Hugo de Colomiers - AC 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/451a3985588be32999da5faa5cd2a0f7aabf15b8#diff-d391172d87e5b14dfabcde72855de496fd68df4f43de15dd10dd46395fdaaf93) |

## Présentation du sujet

**Nature de l'épreuve.** Oral de contrôle de l'épreuve d'ingénierie, innovation et développement durable (2I2D) du baccalauréat STI2D, enseignement spécifique architecture et construction (AC), session 2024, sujet 2024-29-AC, coefficient 16. Le questionnaire et le dossier sont remis au début d'une heure de préparation (calculatrice autorisée, aucun document). L'interrogation dure vingt minutes : dix minutes d'exposé des conclusions, puis les questions de l'examinateur sur la résolution du problème posé.

**Support et problématique.** La région Occitanie rénove le bâtiment 16 du lycée Victor Hugo de Colomiers (salles de classe, salles informatiques, magasin, ateliers de STS, Fablab), sans modifier son emprise au sol, pour atteindre le label HPE rénovation. Ce label impose une consommation d'énergie primaire inférieure à 100 kWh·m⁻²·an⁻¹ et un niveau minimal de confort en été. L'étude doit **valider le choix d'une baie vitrée** du Fablab.

**Découpage et notions.**

| Partie | Questions | Ce qu'on fait | Notions mobilisées |
|---|---|---|---|
| Enseignements communs | Q1–Q2 | valider le capteur de température de la climatisation, coder une mesure | étendue de mesure, précision, résolution ; binaire, hexadécimal, virgule fixe |
| Enseignements communs | Q3–Q4 | peser la baie et vérifier le sol argileux | lecture d'un plan coté, poids linéique, daN, Pa et MPa, contrainte P/S |
| Spécifique AC | Q5 | comparer trois vitrages au fil de l'année | facteur solaire Sg et Sw, apports d'hiver, confort d'été |
| Spécifique AC | Q6–Q8 | calculer l'isolation de la baie | résistance e/λ, résistances superficielles, couches en série, Ug et Uw |
| Spécifique AC | Q9 | conclure | argumentation chiffrée à partir de Q5 et Q8 |

**Difficulté.** Les calculs sont courts, comme le prévoit le règlement de l'épreuve. Les points délicats sont ailleurs : lire le plan coté sans oublier ni compter deux fois un profilé (Q3), constater que les données du DTR3 ne redonnent pas la valeur annoncée et l'expliquer (Q3), lire des courbes saisonnières en raisonnant différemment l'hiver et l'été (Q5), et construire une conclusion qui réponde à la problématique (Q9).

**Gestion de l'heure.** Une répartition possible : 25 minutes pour la partie commune (dont une dizaine pour la Q3), 25 minutes pour la partie spécifique, 10 minutes pour préparer l'exposé (plan sur une feuille, résultats encadrés, conclusion rédigée). Les questions Q2, Q6, Q7 et Q8 sont rapides et sûres : à traiter en priorité si le temps manque.

**Source.** Les cotes de la figure 2 et les courbes de la figure 3 ont été lues sur le PDF du sujet. Les valeurs de la figure 3 sont des lectures graphiques, à environ trois points près ; à l'oral, on annonce qu'il s'agit de lectures.

> [!JURY]
> Le règlement rappelé en page 1 du sujet prévoit dix minutes d'exposé des conclusions de la préparation, puis des questions de l'examinateur relatives à la résolution du problème posé. L'exposé doit donc conduire à une réponse claire à la problématique (la baie vitrée est-elle validée, et pourquoi ?), pas à une simple lecture des neuf réponses.

## Partie relative aux enseignements communs

Cette partie vérifie deux choix techniques du Fablab : le capteur qui informe la régulation de la climatisation (Q1–Q2), puis l'aptitude du sol argileux à porter une baie vitrée et sa longrine (Q3–Q4).

**Rappels de cours.**

- Un capteur se choisit sur son **étendue de mesure** (plage des grandeurs mesurables), sa **précision** (écart maximal garanti entre la valeur fournie et la valeur vraie, souvent sur une plage plus étroite que l'étendue) et sa **résolution** (plus petite variation détectable ; pour un capteur numérique, le poids du bit de poids faible).
- En **virgule fixe**, chaque bit a un poids 2ⁿ, avec n négatif pour la partie fractionnaire. Un chiffre **hexadécimal** code exactement quatre bits (0000 → 0, 1001 → 9, 1010 → A, 1111 → F).
- **Unités** : 1 daN = 10 N ; 1 Pa = 1 N·m⁻² ; 1 MPa = 10⁶ Pa = 1 N·mm⁻². La **contrainte** moyenne sous une fondation vaut σ = P/S ; on la compare à la capacité portante du sol.

### Q1

> [!INDICATION]
> Dresser un tableau : chaque exigence du besoin (plage de mesure, précision, transmission à la régulation) en face de la caractéristique correspondante du DTR1.

> [!INDICATION]
> Pour la précision, regarder sur quelle plage le constructeur garantit ± 0,5 °C et la comparer à la plage utile. Le tableau 1 donne aussi, par le poids du dernier bit, la résolution du capteur.

#### Solution

Besoin : mesurer la température du Fablab entre 0 °C et 40 °C avec une précision de ± 0,5 °C, et transmettre la mesure au système de régulation du climatiseur.

| Critère | Besoin | DS18B20 (DTR1) | Bilan |
|---|---|---|---|
| Étendue de mesure | 0 °C à 40 °C | −55 °C à 125 °C | la plage utile est contenue dans l'étendue de mesure |
| Précision | ± 0,5 °C | ± 0,5 °C de −10 °C à 85 °C | la plage 0–40 °C est contenue dans la plage −10–85 °C : la précision exigée est garantie partout |
| Résolution | aucun seuil imposé | bit de poids faible : 2⁻⁴ °C = 0,0625 °C (tableau 1) | 0,5 °C correspond à huit pas de codage |
| Transmission | information exploitable par la régulation | code numérique sur deux octets, lu par une entrée numérique de microcontrôleur | pas de conversion analogique-numérique à ajouter |

L'identifiant unique de 64 bits permet en outre au microcontrôleur de distinguer plusieurs capteurs branchés sur une même liaison, par exemple pour mesurer la température en plusieurs points du Fablab.

**Le DS18B20 est adapté : il couvre la plage 0–40 °C, y garantit la précision de ± 0,5 °C demandée, avec une résolution de 0,0625 °C, et fournit directement une information numérique au microcontrôleur de la régulation.**

> [!PIEGE]
> Ne pas confondre précision et résolution. Le capteur fournit la température au seizième de degré, mais il n'est juste qu'à ± 0,5 °C près : c'est la précision qui se compare aux ± 0,5 °C du besoin, et seulement sur la plage où le constructeur la garantit (−10 °C à 85 °C, et non toute l'étendue de mesure).

> [!METHODE]
> Pour justifier le choix d'un composant : confronter critère par critère le cahier des charges et la documentation, puis conclure par une phrase qui reprend chaque critère vérifié.

### Q2

> [!INDICATION]
> Le tableau 1 donne le poids de chacun des seize bits : décomposer 28 en somme de puissances de 2 et placer les 1 aux bons poids.

> [!INDICATION]
> Pour contrôler, lire le code d'un exemple du tableau 2 comme un entier et le comparer à la température correspondante : quel facteur les relie ?

#### Solution

D'après le tableau 1, le mot de 16 bits comprend 5 bits de signe, 7 bits de partie entière (poids 2⁶ à 2⁰) et 4 bits de partie fractionnaire (poids 2⁻¹ à 2⁻⁴). À 28 °C, la température est positive (bits S à 0) et sa partie fractionnaire est nulle :

$$\begin{aligned}
28 &= 16 + 8 + 4 \\
&= 2^4 + 2^3 + 2^2
\end{aligned}$$

| Poids | S | S | S | S | S | 2⁶ | 2⁵ | 2⁴ | 2³ | 2² | 2¹ | 2⁰ | 2⁻¹ | 2⁻² | 2⁻³ | 2⁻⁴ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

Par groupes de quatre bits : 0000 → 0, 0001 → 1, 1100 → C, 0000 → 0.

Contrôle : le bit de poids faible valant 1/16 °C, le code lu comme un entier vaut la température multipliée par 16. C'est ce que montrent les exemples du tableau 2 : 25,0625 × 16 = 401 = 0x0191 et 85 × 16 = 1 360 = 0x0550.

$$\begin{aligned}
28 \times 16 &= 448 \\
&= 1 \times 256 + 12 \times 16 + 0 \\
&= \text{0x01C0}
\end{aligned}$$

**À 28 °C, le capteur délivre 0000 0001 1100 0000 en binaire, soit 0x01C0 en hexadécimal.**

Pour aller plus loin, si l'examinateur demande une température négative : le DS18B20 code alors la valeur en complément à deux sur 16 bits, ce qui met les cinq bits S à 1. À −10 °C, on obtient −10 × 16 = −160. Pour écrire cet entier négatif en complément à deux sur 16 bits, on ajoute 2¹⁶. On code donc 65 536 − 160 = 65 376, soit 1111 1111 0110 0000 ou 0xFF60. Cette convention pour les températures négatives n'est pas précisée dans le DTR1.

> [!PIEGE]
> Oublier les quatre bits de partie fractionnaire et écrire 0001 1100, soit 0x001C : le capteur indiquerait alors 1,75 °C. Le bit de poids 2⁰ est le cinquième en partant de la droite.

> [!METHODE]
> Conversion binaire vers hexadécimal : couper le mot en groupes de quatre bits à partir de la droite, puis traduire chaque groupe par un chiffre de 0 à F.

### Q3

> [!INDICATION]
> Sur la figure 2, distinguer ce qui est en douglas (10 cm de face vue) de ce qui est en aluminium (5 cm), et vérifier que les cotes s'additionnent bien en 299 cm de large et 390 cm de haut.

> [!INDICATION]
> Lister les profilés aluminium par familles (montants de rive, traverses, meneaux), compter chaque longueur une seule fois, puis multiplier par le poids linéique du DTR3.

> [!INDICATION]
> Pour la charge totale, additionner les poids et comparer à 1 480 daN. Quel poids de béton faudrait-il pour retrouver la charge annoncée à partir du poids de la baie seule ?

#### Solution

**Longueur de profilé aluminium.** Sur la figure 2 (cotes en cm), la baie mesure 299 cm de large et 390 cm de haut. Le cadre en douglas (10 cm de face vue) forme les deux poteaux et la traverse haute ; les profilés aluminium (5 cm de face vue) forment le châssis et ses divisions. Chaînes de cotes :

- largeur : 10 + 5 + 103 + 5 + 78 + 5 + 78 + 5 + 10 = 299 cm ;
- hauteur : 10 + 5 + 115 + 5 + 250 + 5 = 390 cm, le vitrage haut, non coté, mesurant donc 115 cm.

Chaque longueur est comptée une seule fois :

| Élément aluminium | Nombre | Longueur unitaire | Origine |
|---|---|---|---|
| Traverse haute | 1 | 279 cm | entre les poteaux en douglas, 299 − 2 × 10 |
| Montants de rive | 2 | 375 cm | sous la traverse haute en aluminium, 390 − 10 − 5 |
| Traverse intermédiaire | 1 | 269 cm | entre les montants de rive, 103 + 5 + 78 + 5 + 78 |
| Meneaux de la partie basse | 2 | 255 cm | jusqu'à la longrine, 250 + 5 |
| Tronçons de la traverse basse | 3 | 103 cm, 78 cm et 78 cm | entre les montants et les meneaux, soit 259 cm au total |

$$\begin{aligned}
L &= 2 \times 3{,}75 + 2 \times 2{,}55 + 2{,}79 + 2{,}69 + 2{,}59 \\
&= 7{,}50 + 5{,}10 + 8{,}07 \\
&= 20{,}67\ \text{m}
\end{aligned}$$

Avec le poids linéique du DTR3 :

$$\begin{aligned}
P_{alu} &= 3{,}285 \times 20{,}67 \\
&\approx 67{,}9\ \text{daN}
\end{aligned}$$

$$\boxed{P_{alu} \approx 68\ \text{daN}}$$

Compter trois traverses de 279 cm, deux montants de 380 cm et deux meneaux de 250 cm donnerait 20,97 m et 68,9 daN. On compterait alors deux fois six jonctions de 5 cm.

**Charge totale.** La charge transmise au sol est le poids de la baie (cadre, vitrage, profilés) et de la longrine en béton armé qui la porte. Le DTR3 donne 1 487 daN pour le béton seul. En ajoutant ce poids à celui de la baie, on obtient

$$\begin{aligned}
P_{\text{baie}} &\approx 171{,}6 + 574{,}4 + 67{,}9 \\
&= 813{,}9\ \text{daN} \\
P_{\text{DTR3}} &\approx 813{,}9 + 1\,487 \\
&= 2\,300{,}9\ \text{daN}
\end{aligned}$$

La charge annoncée de 1 480 daN est donc incompatible avec le DTR3. Pour l'obtenir, il faudrait que la longrine pèse

$$\begin{aligned}
P_{\text{béton requis}} &\approx 1\,480 - 813{,}9 \\
&= 666{,}1\ \text{daN}
\end{aligned}$$

**Vérification de l'ordre de grandeur.** La coupe A-A donne une section de 30 cm × 30 cm. En prenant pour longueur la largeur de la baie, soit 2,99 m, on obtient

$$\begin{aligned}
V &= 0{,}30 \times 0{,}30 \times 2{,}99 \\
&= 0{,}2691\ \text{m}^3
\end{aligned}$$

Un poids de 1 487 daN supposerait environ 5 500 daN par mètre cube, plus du double du poids volumique du béton armé. Avec la valeur usuelle de 25 kN·m⁻³, soit 2 500 daN·m⁻³ (donnée non fournie par le sujet) :

$$\begin{aligned}
P_{\text{béton estimé}} &= 2\,500 \times 0{,}2691 \\
&= 672{,}75\ \text{daN}
\end{aligned}$$

$$\begin{aligned}
P_{\text{estimé}} &\approx 813{,}9 + 672{,}75 \\
&\approx 1\,487\ \text{daN}
\end{aligned}$$

Les 1 487 daN imprimés pourraient ainsi correspondre au total, mais le dossier ne permet pas de le confirmer. L'écart avec 1 480 daN est d'environ 0,5 %.

**Le profilé aluminium pèse environ 68 daN. Les données du DTR3 conduisent à environ 2 301 daN pour l'ensemble. Pour la question 4, on retient la charge de 1 480 daN donnée par l'énoncé.**

Remarque sur le poids du vitrage. La surface vitrée visible sur la figure 2 vaut environ 9,57 m² (2,59 m × 2,50 m en partie basse, 2,69 m × 1,15 m en partie haute). Avec les 42 kg·m⁻² du DTR4, cela représente environ 402 kg, soit 394 daN pour g = 9,81 N·kg⁻¹. Même en prenant toute la surface de la baie (2,99 m × 3,90 m), on obtiendrait au plus 481 daN. On conserve pour le calcul les 574,4 daN du DTR3, comme le demande l'énoncé.

> [!METHODE]
> Métré de profilés : vérifier d'abord chaque chaîne de cotes (la somme doit redonner la cote d'ensemble), puis dresser un tableau élément, nombre, longueur unitaire. L'examinateur peut alors suivre le calcul et le contrôler.

> [!PIEGE]
> Quand une valeur « à retrouver » ne sort pas, ne pas arranger le calcul pour tomber dessus. À l'oral, on présente le calcul honnête, on signale l'écart et on propose une explication chiffrée : c'est exactement ce qu'on attend d'un technicien face à un dossier.

### Q4

> [!INDICATION]
> Sur la coupe A-A, repérer la surface réellement en contact avec le sol : ce n'est pas le profilé de la fenêtre.

> [!INDICATION]
> Convertir en unités SI avant de diviser : des newtons sur des mètres carrés donnent des pascals ; des newtons sur des millimètres carrés donnent directement des mégapascals.

#### Solution

La baie repose sur la longrine ; c'est la sous-face de la longrine qui est en contact avec le sol (coupe A-A) : 0,30 m de large sur 2,99 m de long.

$$\begin{aligned}
S &= 0{,}30 \times 2{,}99 \\
&= 0{,}897\ \text{m}^2
\end{aligned}$$

Avec P = 1 480 daN = 14 800 N :

$$\begin{aligned}
\sigma &= \frac{P}{S} \\
&= \frac{14\,800}{0{,}897} \\
&\approx 1{,}65 \times 10^{4}\ \text{Pa}
\end{aligned}$$

$$\boxed{\sigma \approx 0{,}0165\ \text{MPa}}$$

En N/mm², on obtient directement 14 800 N divisés par 300 mm × 2 990 mm = 897 000 mm², soit 0,0165 N/mm² = 0,0165 MPa. Rapport à la capacité portante du sol argileux :

$$\frac{0{,}07}{0{,}0165} \approx 4{,}2$$

**σ ≈ 0,0165 MPa < 0,07 MPa : le sol argileux supporte la baie et sa longrine, la contrainte n'atteignant pas le quart de sa capacité portante.** Même avec la somme littérale de 2 301 daN de la question 3, on trouverait σ ≈ 0,026 MPa, encore inférieure à 0,07 MPa : la conclusion ne dépend pas de l'incohérence du DTR3.

> [!METHODE]
> Conclure une vérification de résistance : comparer la sollicitation à la limite admissible, puis chiffrer la marge (rapport de la limite à la sollicitation). « 0,0165 MPa < 0,07 MPa, soit une marge d'environ 4 » vaut mieux que « c'est bon ».

> [!PIEGE]
> 14 800 N divisés par 0,897 m² donnent des pascals : il faut encore diviser par 10⁶ pour obtenir des mégapascals. Oublier de passer des daN aux N divise la contrainte calculée par 10. Prendre une surface d'appui plus petite que celle de la longrine surestime la contrainte dans un rapport qui dépend des surfaces.

## Partie relative à l'enseignement spécifique

Cette partie évalue la baie vitrée sous l'angle thermique : les apports solaires au fil de l'année (Q5), l'isolation de la paroi vitrée puis de la fenêtre (Q6 à Q8), enfin la synthèse pour le confort d'été (Q9).

**Rappels de cours.**

- Le **facteur solaire** (Sg pour le vitrage seul, Sw pour la fenêtre entière) est la part de l'énergie solaire incidente qui entre dans le local, directement ou après absorption par le vitrage. Faible, il protège de la surchauffe d'été ; élevé, il apporte en hiver une chaleur gratuite.
- **Résistance thermique** d'une couche homogène : R = e/λ, avec e en m, λ en W·m⁻¹·K⁻¹ et R en m²·K·W⁻¹. Les échanges entre l'air et les faces de la paroi sont représentés par les **résistances superficielles** Rsi et Rse, qui dépendent de l'orientation de la paroi et du sens du flux.
- Les couches traversées l'une après l'autre sont **en série** : leurs résistances s'ajoutent. Le **coefficient de transmission surfacique** vaut U = 1/R, et le flux traversant une paroi de surface S vaut Φ = U·S·ΔT. Plus U est petit, plus la paroi isole.

### Q5

> [!INDICATION]
> Repérer les quatre courbes : deux droites horizontales (vitrages traditionnels, facteur solaire constant) et deux courbes Immoblade (vitrage seul Sg, fenêtre entière Sw).

> [!INDICATION]
> Comparer saison par saison en gardant le besoin en tête : en hiver, un facteur solaire élevé est un avantage ; en été, c'est un inconvénient.

> [!INDICATION]
> Repérer les dates où Sg d'Immoblade coupe les droites des 30 % et des 60 %. Comment se classent les trois vitrages en juin, en septembre et en octobre ?

#### Solution

Lecture de la figure 3 (facteur solaire à 9 h, heure solaire, au fil d'une année) :

| Période | Vitrage standard, Sg | Vitrage à contrôle solaire, Sg | Immoblade, vitrage seul, Sg | Immoblade, fenêtre entière, Sw |
|---|---|---|---|---|
| Décembre, janvier | 60 % | 30 % | 63 à 70 % | 50 à 54 % |
| Février | 60 % | 30 % | baisse de 63 % à 55 % | baisse de 51 % à 46 % |
| Mars, avril | 60 % | 30 % | baisse de 55 % à 20 % | baisse de 46 % à 24 % |
| Mai à juillet | 60 % | 30 % | 12 à 20 % (12 à 14 % en juin) | 20 à 23 % |
| Août | 60 % | 30 % | hausse de 15 % à 31 % | hausse de 21 % à 32 % |
| Septembre | 60 % | 30 % | hausse de 32 % à 51 % | hausse de 32 % à 43 % |
| Octobre | 60 % | 30 % | hausse de 52 % à 63 % | hausse de 44 % à 49 % |
| Novembre | 60 % | 30 % | hausse de 63 % à 68 % | hausse de 50 % à 53 % |

Comparaison :

- **Vitrage standard** : facteur solaire élevé et constant (60 %). Il laisse entrer les apports solaires gratuits en hiver, mais aussi beaucoup de chaleur en été : risque de surchauffe.
- **Vitrage à contrôle solaire** : facteur constant de 30 %. Il protège en été, mais divise par deux les apports gratuits en hiver, ce qui augmente le besoin de chauffage.
- **Vitrage Immoblade** : facteur variable avec la saison. En décembre et janvier, Sg dépasse celui du vitrage standard (63 à 70 % contre 60 %). De la mi-mai à la fin juillet, il reste entre 12 et 15 %, soit au plus la moitié du facteur du vitrage à contrôle solaire et le quart de celui du vitrage standard. La courbe est à peu près symétrique par rapport au solstice d'été. Elle passe sous 30 % vers le 10 avril et repasse au-dessus fin août. Cette évolution est cohérente avec une protection solaire passive et saisonnière qui dépend de la hauteur du soleil.
- **Fenêtre entière Immoblade (Sw)** : même évolution, avec une amplitude réduite (environ 21 % en juin, 50 à 54 % en décembre et janvier).

À 9 h solaire, le soleil est à peu près à la même hauteur à deux dates équidistantes du solstice d'été. La remontée de Sg en septembre s'explique ainsi par un soleil plus bas qu'en juin, même si la température extérieure reste élevée.

**Le vitrage Immoblade favorise les apports solaires en hiver et protège mieux que les deux autres vitrages en juin. À 9 h solaire, il laisse passer plus d'énergie que le vitrage à contrôle solaire en septembre et en octobre. Son facteur solaire atteint même les 60 % du vitrage standard vers le 20 octobre, puis les dépasse.**

> [!METHODE]
> Pour comparer des solutions sur des courbes : un tableau périodes × solutions avec quelques valeurs lues, puis, pour chaque solution, ce qu'elle apporte et ce qu'elle coûte.

> [!PIEGE]
> Un facteur solaire faible est utile quand on veut éviter la surchauffe. En période de chauffage, les 30 % constants du vitrage à contrôle solaire réduisent de moitié les apports gratuits par rapport au vitrage standard. Autre piège : comparer le Sw d'Immoblade aux Sg des autres vitrages ; on compare Sg avec Sg.

### Q6

> [!INDICATION]
> λ se lit directement dans le tableau 4. Pour l'épaisseur, décoder l'appellation « 44.2 » à l'aide du DTR6.

> [!INDICATION]
> Convertir l'épaisseur en mètres avant d'appliquer R = e/λ.

#### Solution

- Conductivité thermique (DTR5, tableau 4) : λ = 0,1 W·m⁻¹·K⁻¹.
- Épaisseur (DTR6) : un feuilleté 44.2 est formé de deux verres de 4 mm séparés par deux films de polymère (PVB ou EVA). Les films, très minces, sont négligés, comme dans la ligne « verre blanc » du tableau 4, qui est aussi un 44.2 compté pour 8 mm. Donc e = 4 + 4 = 8 mm = 0,008 m.

$$\begin{aligned}
R_{FE} &= \frac{e}{\lambda} \\
&= \frac{0{,}008}{0{,}1}
\end{aligned}$$

$$\boxed{R_{FE} = 0{,}08\ \text{m}^2\cdot\text{K}\cdot\text{W}^{-1}}$$

Contrôle par l'épaisseur nominale du DTR4 : un film de PVB mesure habituellement 0,38 mm, donc un 44.2 fait 8,76 mm, et 8,76 + 20 + 8,76 ≈ 37,5 mm, soit les 38 mm annoncés.

Remarque : un traitement faiblement émissif est une couche très mince déposée sur le verre. Il ne change pas la conductivité du verre ; il réduit le rayonnement infrarouge échangé à travers la lame de gaz. Le tableau 4 traduit cet effet, de façon simplifiée, par une conductivité équivalente de 0,1 W·m⁻¹·K⁻¹ : on l'utilise telle quelle.

> [!PIEGE]
> Lire « 44.2 » comme 44,2 mm, ou ne compter qu'une feuille de 4 mm. Les deux premiers chiffres sont les épaisseurs des deux verres, le chiffre après le point le nombre de films. Autre piège : laisser e en millimètres, ce qui donne 80 au lieu de 0,08.

### Q7

> [!INDICATION]
> Choisir dans le tableau 3 la ligne qui correspond à une baie vitrée verticale.

> [!INDICATION]
> Écrire la somme des résistances dans l'ordre de traversée du flux, de l'air extérieur à l'air intérieur, sans oublier les deux résistances superficielles.

#### Solution

La baie est une paroi verticale traversée par un flux de chaleur horizontal (DTR5, tableau 3) : Rsi = 0,13 m²·K·W⁻¹ et Rse = 0,04 m²·K·W⁻¹. La composition 44.2 / 20 Ar / 44.2 FE (DTR4, de l'extérieur vers l'intérieur) met en série le verre blanc 44.2 (R = 0,01 m²·K·W⁻¹), la lame d'argon de 20 mm (R = 1,18 m²·K·W⁻¹) et le verre blanc FE 44.2 (question 6) :

$$\begin{aligned}
R_{paroi} &= R_{se} + R_{verre} + R_{argon} + R_{FE} + R_{si} \\
&= 0{,}04 + 0{,}01 + 1{,}18 + 0{,}08 + 0{,}13 \\
&= 1{,}44\ \text{m}^2\cdot\text{K}\cdot\text{W}^{-1}
\end{aligned}$$

Les valeurs du tableau 4 sont cohérentes avec R = e/λ : 0,008/0,87 ≈ 0,01 pour le verre blanc et 0,020/0,017 ≈ 1,18 pour l'argon.

$$\begin{aligned}
U_g &= \frac{1}{R_{paroi}} \\
&= \frac{1}{1{,}44} \\
&\approx 0{,}694\ \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}
\end{aligned}$$

$$\boxed{U_g \approx 0{,}69\ \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}}$$

Un mètre carré de vitrage laisse passer environ 0,69 W par kelvin d'écart entre l'intérieur et l'extérieur. La lame d'argon fournit à elle seule 82 % de la résistance (1,18/1,44).

Remarque pour l'oral. Le modèle traite la lame d'argon comme une couche immobile qui ne transmet la chaleur que par conduction. En réalité, il peut aussi y avoir de la convection dans le gaz et du rayonnement entre les vitres. Le calcul donne donc le coefficient Ug du modèle proposé. Le dossier ne fournit pas de mesure de la valeur réelle.

> [!METHODE]
> « Montrer que » : écrire la formule littérale, remplacer chaque terme en citant sa source (tableau 3, tableau 4, question 6), retrouver la valeur annoncée, puis poursuivre avec la valeur de l'énoncé.

> [!PIEGE]
> Oublier Rsi et Rse (on trouverait 1,27 m²·K·W⁻¹), ou prendre la ligne « paroi horizontale, flux vers le bas » (Rsi = 0,17 m²·K·W⁻¹), qui concerne un plancher.

### Q8

> [!INDICATION]
> Appliquer la relation rappelée par l'énoncé : ici, ce sont les coefficients U qui s'ajoutent, et non les résistances.

#### Solution

$$\begin{aligned}
U_w &= U_c + U_g \\
&= 0{,}07 + \frac{1}{1{,}44} \\
&\approx 0{,}764\ \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}
\end{aligned}$$

$$\boxed{U_w \approx 0{,}76\ \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}}$$

Le pont thermique du châssis aluminium augmente le coefficient d'environ 10 % par rapport au vitrage seul (0,07/0,69), mais Uw reste faible : la baie isole bien.

Remarque : la relation Uw = Uc + Ug est une simplification propre au sujet. Dans le calcul normalisé (NF EN ISO 10077-1), on multiplie les coefficients du vitrage et du châssis par leurs surfaces respectives et le coefficient linéique du bord du vitrage par sa longueur. On divise la somme de ces trois termes par la surface de la fenêtre.

> [!PIEGE]
> Ajouter 0,07 à la résistance de 1,44 au lieu de l'ajouter à Ug. Contrôle d'ordre de grandeur : Uw doit être un peu supérieur à Ug, puisque le châssis ajoute des pertes.

### Q9

> [!INDICATION]
> Rassembler deux arguments en distinguant les apports solaires (question 5) des échanges dus à la différence de température entre l'intérieur et l'extérieur (question 8).

> [!INDICATION]
> Chiffrer la comparaison avec les vitrages traditionnels par des rapports de facteurs solaires, relier le résultat au label HPE rénovation, puis nuancer avec les mois où le Fablab a chaud.

#### Solution

- **Apports solaires (question 5).** En juin à 9 h solaire, Sg vaut environ 13 % pour le vitrage Immoblade, contre 60 % pour le vitrage standard et 30 % pour le vitrage à contrôle solaire. À surface et ensoleillement identiques, les apports solaires sont donc divisés par environ 4,6 par rapport au vitrage standard (60/13) et par 2,3 par rapport au vitrage à contrôle solaire (30/13).
- **Échanges dus à l'écart de température (question 8).** Avec Uw ≈ 0,76 W·m⁻²·K⁻¹, la baie isole bien. S'il fait 10 °C de plus dehors que dedans, le flux thermique entrant par unité de surface vaut environ 0,76 × 10 = 7,6 W·m⁻². Le dossier ne donne pas les coefficients Uw des deux autres fenêtres pour comparer leur isolation.
- **Conséquences.** La réduction des apports solaires en juin peut limiter la surchauffe du Fablab et le recours à la climatisation. En décembre et janvier, le vitrage préserve les apports solaires (Sg supérieur à 60 %) et le faible Uw de la baie limite les déperditions.
- **Limites.** En septembre, Sg remonte d'environ 32 % à 51 %, puis de 52 % à 63 % en octobre. À 9 h solaire, le vitrage à contrôle solaire (30 %) protège donc mieux pendant ces deux mois. L'avantage d'Immoblade sur le vitrage standard (60 %) disparaît vers le 20 octobre.

**Le choix d'Immoblade se justifie par sa protection solaire en juin et la bonne isolation de la baie. La protection diminue à la rentrée. Les courbes à 9 h solaire et le seul coefficient Uw ne suffisent pas à garantir le confort sur toute la journée ni le respect du plafond annuel du label HPE rénovation.**

> [!METHODE]
> Conclusion d'une étude technique : rappeler la question, donner les résultats chiffrés qui y répondent, trancher (validé ou non), puis nuancer (limites, conditions de validité).

> [!PIEGE]
> Ne conclure qu'avec Uw. Un vitrage très isolant mais à fort facteur solaire peut faire surchauffer un local en été : le rayonnement entre, puis la chaleur reste piégée. En été, l'argument principal est le facteur solaire ; Uw le complète.

## Bilan

**Résultats.**

| Question | Résultat |
|---|---|
| Q1 | DS18B20 adapté : étendue, précision garantie sur 0–40 °C, résolution de 0,0625 °C, sortie numérique |
| Q2 | 28 °C donne 0000 0001 1100 0000, soit 0x01C0 |
| Q3 | 20,67 m de profilé, environ 68 daN. Le DTR3 donne un total d'environ 2 301 daN. On retient les 1 480 daN de l'énoncé pour la Q4. |
| Q4 | σ ≈ 0,0165 MPa < 0,07 MPa, marge d'environ 4 |
| Q5 | À 9 h solaire, Sg d'Immoblade vaut 63 à 70 % en décembre et janvier, 12 à 14 % en juin et 32 à 63 % en septembre et octobre. Le standard reste à 60 % et le contrôle solaire à 30 %. |
| Q6 | e = 8 mm, λ = 0,1 W·m⁻¹·K⁻¹, résistance du verre FE 0,08 m²·K·W⁻¹ |
| Q7 | paroi vitrée 1,44 m²·K·W⁻¹, Ug ≈ 0,69 W·m⁻²·K⁻¹ |
| Q8 | Uw ≈ 0,76 W·m⁻²·K⁻¹ |
| Q9 | Choix justifié en juin. En septembre et octobre, le vitrage à contrôle solaire protège mieux à 9 h solaire. |

**Méthodes à retenir.**

- Choix d'un capteur : étendue de mesure, précision sur sa plage de validité, résolution, nature de la sortie.
- Codage en virgule fixe : code = valeur × 2ᵏ, k étant le nombre de bits fractionnaires ; conversion vers l'hexadécimal par groupes de quatre bits.
- Métré : chaînes de cotes contrôlées, tableau des éléments, aucun double comptage.
- Vérification d'un sol : σ = P/S sur la surface d'appui réelle, en unités SI, puis marge chiffrée.
- Thermique du vitrage : facteur solaire (raisonner l'été et l'hiver), R = e/λ, résistances en série avec Rsi et Rse, U = 1/R.
- Face à une donnée incohérente : calcul honnête, écart signalé, explication chiffrée, puis valeur de l'énoncé pour la suite.

**Proposition d'exposé de dix minutes.**

1. Contexte et problématique (1 min) : rénovation HPE du bâtiment 16, baie du Fablab à valider.
2. Capteur de la climatisation (2 min) : tableau de compatibilité, code 0x01C0 pour 28 °C.
3. Structure (2 min) : métré des profilés, charge totale, écart du DTR3 signalé, contrainte et marge.
4. Apports solaires (2 min) : comparaison des trois vitrages, comportement saisonnier d'Immoblade.
5. Isolation (1 min 30) : paroi vitrée de 1,44 m²·K·W⁻¹, Ug et Uw.
6. Conclusion (1 min 30) sur l'intérêt de la baie en juin et ses limites en septembre et en octobre.

**Prérequis à revoir.** Numération binaire et hexadécimale ; caractéristiques d'un capteur ; conversions entre daN, N, Pa et MPa ; lecture de plans cotés ; résistance thermique, coefficient U, facteur solaire ; principes du confort d'été.

**Questions transposables.** Codage d'une mesure par un capteur numérique ; descente de charges simplifiée jusqu'au sol ; résistance et coefficient U d'une paroi multicouche (mur, toiture, vitrage) ; comparaison de protections solaires au fil des saisons.
