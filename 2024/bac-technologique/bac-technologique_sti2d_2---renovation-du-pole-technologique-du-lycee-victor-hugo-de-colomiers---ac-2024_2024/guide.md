# Bac technologique STI2D — 2 - Rénovation du pôle technologique du lycée Victor Hugo de Colomiers - AC 2024 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · Claude Opus 5.5 Max standard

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
| Résolution | nettement plus fine que 0,5 °C | bit de poids faible : 2⁻⁴ °C = 0,0625 °C (tableau 1) | huit fois plus fine que la précision exigée |
| Transmission | information exploitable par la régulation | code numérique sur deux octets, lu par une entrée numérique de microcontrôleur | pas de conversion analogique-numérique à ajouter |

L'identifiant unique de 64 bits permet en outre au microcontrôleur de distinguer plusieurs capteurs branchés sur une même liaison (bus 1-Wire), par exemple pour mesurer la température en plusieurs points du Fablab.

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

Pour aller plus loin, si l'examinateur demande une température négative : le DS18B20 code alors la valeur en complément à deux sur 16 bits, ce qui met les cinq bits S à 1. À −10 °C, on obtient −10 × 16 = −160, codé 1111 1111 0110 0000, soit 0xFF60.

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
> Pour la charge totale, additionner les poids du DTR3 et comparer à 1 480 daN. Si le résultat ne colle pas, recalculer le poids de la longrine à partir de la coupe A-A et d'un poids volumique usuel du béton armé.

#### Solution

**Longueur de profilé aluminium.** Sur la figure 2 (cotes en cm), la baie mesure 299 cm de large et 390 cm de haut. Le cadre en douglas (10 cm de face vue) forme les deux poteaux et la traverse haute ; les profilés aluminium (5 cm de face vue) forment le châssis et ses divisions. Chaînes de cotes :

- largeur : 10 + 5 + 103 + 5 + 78 + 5 + 78 + 5 + 10 = 299 cm ;
- hauteur : 10 + 5 + 115 + 5 + 250 + 5 = 390 cm, le vitrage haut, non coté, mesurant donc 115 cm.

Chaque longueur est comptée une seule fois :

| Élément aluminium | Nombre | Longueur unitaire | Origine |
|---|---|---|---|
| Montants de rive | 2 | 380 cm | du dessous de la traverse en douglas au sol : 390 − 10 |
| Traverses haute, intermédiaire et basse | 3 | 269 cm | entre les montants : 103 + 5 + 78 + 5 + 78 |
| Meneaux de la partie basse | 2 | 250 cm | hauteur des vitrages bas |

$$\begin{aligned}
L &= 2 \times 3{,}80 + 3 \times 2{,}69 + 2 \times 2{,}50 \\
&= 7{,}60 + 8{,}07 + 5{,}00 \\
&= 20{,}67\ \text{m}
\end{aligned}$$

Avec le poids linéique du DTR3 :

$$\begin{aligned}
P_{alu} &= 3{,}285 \times 20{,}67 \\
&\approx 67{,}9\ \text{daN}
\end{aligned}$$

$$\boxed{P_{alu} \approx 68\ \text{daN}}$$

Si l'on compte deux fois les recouvrements aux assemblages (traverses de 279 cm passant devant les montants), on trouve 20,97 m et 68,9 daN : le résultat reste voisin de 68 daN.

**Charge totale.** La charge transmise au sol est le poids de la baie (cadre, vitrage, profilés) et de la longrine en béton armé qui la porte. Avec les quatre valeurs du DTR3 telles qu'elles sont imprimées :

$$\begin{aligned}
P &= 171{,}6 + 574{,}4 + 67{,}9 + 1\,487 \\
&\approx 2\,301\ \text{daN}
\end{aligned}$$

ce qui ne redonne pas les 1 480 daN annoncés. Or la ligne « poids du béton : 1 487 daN » ne peut pas être le poids de la seule longrine. D'après la coupe A-A, celle-ci a une section de 30 cm × 30 cm et s'étend sur la largeur de la baie, 2,99 m :

$$\begin{aligned}
V &= 0{,}30 \times 0{,}30 \times 2{,}99 \\
&\approx 0{,}269\ \text{m}^3
\end{aligned}$$

Un poids de 1 487 daN supposerait environ 5 500 daN par mètre cube, plus du double du poids volumique du béton armé. Avec la valeur usuelle de 25 kN·m⁻³, soit 2 500 daN·m⁻³ (donnée non fournie par le sujet) :

$$\begin{aligned}
P_{longrine} &= 2\,500 \times 0{,}269 \\
&\approx 673\ \text{daN}
\end{aligned}$$

$$\begin{aligned}
P &= 171{,}6 + 574{,}4 + 67{,}9 + 672{,}8 \\
&\approx 1\,487\ \text{daN}
\end{aligned}$$

On retrouve, au daN près, le nombre imprimé dans le DTR3 : cette ligne donne vraisemblablement le poids total de la baie et de sa longrine, que l'énoncé arrondit à 1 480 daN (écart de 0,5 %).

$$\boxed{P \approx 1\,480\ \text{daN}}$$

**Le profilé aluminium pèse environ 68 daN ; avec une longrine d'environ 673 daN, la charge totale vaut environ 1 487 daN, cohérente avec la valeur P = 1 480 daN retenue pour la suite.**

Remarque : le DTR3 contient un second écart, sans effet sur la méthode. La surface vitrée de la figure 2 vaut environ 9,6 m² (2,59 m × 2,50 m en partie basse, 2,69 m × 1,15 m en partie haute). Avec la masse surfacique de 42 kg·m⁻² du DTR4, le vitrage pèserait environ 400 daN, et non 574,4 daN. On utilise la valeur du DTR3, comme le demande l'énoncé.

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
> 14 800 N divisés par 0,897 m² donnent des pascals : il faut encore diviser par 10⁶ pour obtenir des mégapascals. Oublier de passer des daN aux N, ou prendre la surface d'appui du profilé au lieu de celle de la longrine, fausse le résultat d'un facteur 10 ou plus.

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
> Repérer quand la courbe Sg d'Immoblade passe sous la droite des 30 %, quand elle repasse au-dessus et quand elle est minimale : autour de quelle date de l'année ces instants sont-ils symétriques ?

#### Solution

Lecture de la figure 3 (facteur solaire à 9 h, heure solaire, au fil d'une année) :

| Période | Vitrage standard, Sg | Vitrage à contrôle solaire, Sg | Immoblade, vitrage seul, Sg | Immoblade, fenêtre entière, Sw |
|---|---|---|---|---|
| Décembre, janvier | 60 % | 30 % | 64 à 70 % | 50 à 54 % |
| Mars, avril | 60 % | 30 % | baisse de 55 % à 18 % environ | baisse de 45 % à 21 % environ |
| Mai à juillet | 60 % | 30 % | 12 à 18 % (12 à 14 % en juin) | 20 à 22 % |
| Septembre | 60 % | 30 % | hausse de 30 % à 55 % environ | hausse de 30 % à 43 % environ |
| Octobre | 60 % | 30 % | 56 à 63 % environ | 44 à 49 % environ |

Comparaison :

- **Vitrage standard** : facteur solaire élevé et constant (60 %). Il laisse entrer les apports solaires gratuits en hiver, mais aussi beaucoup de chaleur en été : risque de surchauffe.
- **Vitrage à contrôle solaire** : facteur constant de 30 %. Il protège en été, mais divise par deux les apports gratuits en hiver, ce qui augmente le besoin de chauffage.
- **Vitrage Immoblade** : facteur variable avec la saison. En hiver, Sg dépasse celui du vitrage standard (64 à 70 % contre 60 %). De mai à juillet, il descend vers 12 à 15 %, deux fois moins que le vitrage à contrôle solaire et quatre à cinq fois moins que le vitrage standard. La courbe est à peu près symétrique par rapport au solstice d'été : elle passe sous 30 % début avril et repasse au-dessus fin août. La protection dépend donc de la hauteur du soleil, sans pièce mobile ni apport d'énergie : c'est une protection solaire passive et saisonnière.
- **Fenêtre entière Immoblade (Sw)** : même évolution, avec une amplitude réduite (environ 20 % en été, 50 à 54 % en hiver).

Interprétation de la symétrie : à 9 h solaire, le soleil a la même hauteur à deux dates placées symétriquement autour du solstice d'été. Un facteur solaire symétrique révèle une protection réglée par la hauteur du soleil, et non par la température extérieure. C'est pourquoi septembre, encore chaud, est moins protégé que juin : le soleil y est aussi bas qu'en mars.

**Le vitrage Immoblade réunit les avantages des deux vitrages traditionnels : il laisse entrer le soleil d'hiver comme un vitrage standard et protège mieux qu'un vitrage à contrôle solaire de mai à juillet. Sa protection diminue en septembre et en octobre (Sg de 30 % à plus de 55 %).**

> [!METHODE]
> Pour comparer des solutions sur des courbes : un tableau périodes × solutions avec quelques valeurs lues, puis, pour chaque solution, ce qu'elle apporte et ce qu'elle coûte.

> [!PIEGE]
> « Plus le facteur solaire est petit, mieux c'est » n'est vrai qu'en été. Avec ses 30 % constants, le vitrage à contrôle solaire prive le bâtiment d'apports gratuits en hiver : c'est précisément ce défaut que le vitrage saisonnier évite. Autre piège : comparer le Sw d'Immoblade aux Sg des autres vitrages ; on compare Sg avec Sg.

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

Remarque pour l'oral : le modèle traite la lame d'argon comme une couche immobile qui ne transmet la chaleur que par conduction. Dans une lame réelle, la convection du gaz et le rayonnement s'y ajoutent ; le coefficient Ug réel d'un double vitrage est donc plus élevé que ce calcul, et les fabricants le déterminent par des méthodes normalisées.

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
&= 0{,}07 + 0{,}694 \\
&\approx 0{,}764\ \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}
\end{aligned}$$

$$\boxed{U_w \approx 0{,}76\ \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}}$$

Le pont thermique du châssis aluminium augmente le coefficient d'environ 10 % par rapport au vitrage seul (0,07/0,69), mais Uw reste faible : la baie isole bien.

Remarque : la relation Uw = Uc + Ug est une simplification propre au sujet. Le calcul normalisé d'une fenêtre (norme NF EN ISO 10077-1) pondère les coefficients du vitrage et du châssis par leurs surfaces, puis ajoute le pont thermique linéique de l'intercalaire en rive de vitrage.

> [!PIEGE]
> Ajouter 0,07 à la résistance de 1,44 au lieu de l'ajouter à Ug. Contrôle d'ordre de grandeur : Uw doit être un peu supérieur à Ug, puisque le châssis ajoute des pertes.

### Q9

> [!INDICATION]
> Rassembler deux arguments : ce que la baie laisse entrer par le rayonnement solaire en été (question 5) et ce qu'elle laisse passer par conduction (question 8).

> [!INDICATION]
> Chiffrer la comparaison avec les vitrages traditionnels par des rapports de facteurs solaires, relier le résultat au label HPE rénovation, puis nuancer avec les mois où le Fablab a chaud.

#### Solution

- **Apports solaires (question 5).** En juin, Sg vaut environ 13 % pour le vitrage Immoblade, contre 60 % pour le vitrage standard et 30 % pour le vitrage à contrôle solaire. Pour un même ensoleillement, il transmet environ 4,5 fois moins d'énergie solaire que le vitrage standard (60/13) et environ 2 fois moins que le vitrage à contrôle solaire (30/13).
- **Échanges par conduction (question 8).** Avec Uw ≈ 0,76 W·m⁻²·K⁻¹, la baie isole bien. Quand il fait plus chaud dehors que dedans, elle limite aussi la chaleur qui entre à travers elle : moins de 8 W par mètre carré de baie pour 10 °C d'écart.
- **Conséquences.** Le Fablab surchauffe moins, la climatisation fonctionne moins et consomme moins d'énergie : le choix aide à respecter le plafond de consommation du label HPE rénovation et son exigence de confort d'été. Contrairement au vitrage à contrôle solaire, ce gain d'été ne se paie pas en hiver : le vitrage laisse alors entrer le soleil (Sg supérieur à 60 % en décembre et janvier) et son Uw faible limite les déperditions.
- **Limites.** La protection est maximale de mai à juillet. En septembre et en octobre, mois chauds pour le Fablab, Sg remonte de 30 % à plus de 55 % : la climatisation installée reste utile à ces périodes. Les courbes ne décrivent en outre que 9 h solaire.

**Conclusion : en été, le vitrage Immoblade protège le Fablab de la surchauffe nettement mieux que les vitrages traditionnels, tout en isolant bien (Uw ≈ 0,76 W·m⁻²·K⁻¹). Le choix de la baie vitrée est validé, la climatisation restant un appoint en septembre et en octobre.**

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
| Q3 | 20,67 m de profilé, environ 68 daN ; charge d'environ 1 487 daN, soit les 1 480 daN annoncés (DTR3 lu comme un total) |
| Q4 | σ ≈ 0,0165 MPa < 0,07 MPa, marge d'environ 4 |
| Q5 | Immoblade : Sg de 64 à 70 % en hiver, de 12 à 15 % en été ; standard 60 %, contrôle solaire 30 % |
| Q6 | e = 8 mm, λ = 0,1 W·m⁻¹·K⁻¹, résistance du verre FE 0,08 m²·K·W⁻¹ |
| Q7 | paroi vitrée 1,44 m²·K·W⁻¹, Ug ≈ 0,69 W·m⁻²·K⁻¹ |
| Q8 | Uw ≈ 0,76 W·m⁻²·K⁻¹ |
| Q9 | baie validée ; climatisation utile en septembre et octobre |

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
6. Conclusion (1 min 30) : baie validée, limite de septembre et d'octobre.

**Prérequis à revoir.** Numération binaire et hexadécimale ; caractéristiques d'un capteur ; conversions entre daN, N, Pa et MPa ; lecture de plans cotés ; résistance thermique, coefficient U, facteur solaire ; principes du confort d'été.

**Questions transposables.** Codage d'une mesure par un capteur numérique ; descente de charges simplifiée jusqu'au sol ; résistance et coefficient U d'une paroi multicouche (mur, toiture, vitrage) ; comparaison de protections solaires au fil des saisons.
