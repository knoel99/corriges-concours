# Bac technologique STI2D — 2 - Rénovation du pôle technologique du lycée Victor Hugo de Colomiers - AC 2024 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · Claude Opus 5.5 Max standard

## Présentation du sujet

Oral de contrôle de l'épreuve d'ingénierie, innovation et développement durable (2I2D) du baccalauréat STI2D, enseignement spécifique architecture et construction (AC), session 2024, sujet 2024-29-AC : une heure de préparation, puis vingt minutes d'interrogation dont dix minutes d'exposé ; calculatrice autorisée, aucun document.

Le support est la rénovation du bâtiment 16 (pôle technologique et Fablab) du lycée Victor Hugo de Colomiers, visée au label HPE rénovation. Problématique : valider le choix d'une baie vitrée du Fablab. Le sujet compte neuf questions.

- **Partie commune (Q1 à Q4)** : capteur de température DS18B20 de la climatisation et codage de sa mesure ; poids d'une baie vitrée et contrainte transmise à un sol argileux.
- **Partie spécifique AC (Q5 à Q9)** : facteur solaire du vitrage Immoblade, résistance thermique de la paroi vitrée, coefficients Ug et Uw, intérêt du vitrage en été.

Les cotes de la figure 2 et les courbes de la figure 3 ont été lues sur le PDF du sujet. Les valeurs tirées de la figure 3 sont des lectures graphiques, à environ trois points près.

## Partie relative aux enseignements communs

### Q1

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

### Q2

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

Contrôle : le bit de poids faible valant 1/16 °C, le code lu comme un entier vaut la température multipliée par 16, comme dans le tableau 2 (25,0625 × 16 = 401 = 0x0191) :

$$\begin{aligned}
28 \times 16 &= 448 \\
&= 1 \times 256 + 12 \times 16 + 0 \\
&= \text{0x01C0}
\end{aligned}$$

**À 28 °C, le capteur délivre 0000 0001 1100 0000 en binaire, soit 0x01C0 en hexadécimal.**

### Q3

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

### Q4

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

## Partie relative à l'enseignement spécifique

### Q5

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

**Le vitrage Immoblade réunit les avantages des deux vitrages traditionnels : il laisse entrer le soleil d'hiver comme un vitrage standard et protège mieux qu'un vitrage à contrôle solaire de mai à juillet. Sa protection diminue en septembre et en octobre (Sg de 30 % à plus de 55 %).**

### Q6

#### Solution

- Conductivité thermique (DTR5, tableau 4) : λ = 0,1 W·m⁻¹·K⁻¹.
- Épaisseur (DTR6) : un feuilleté 44.2 est formé de deux verres de 4 mm séparés par deux films de polymère (PVB ou EVA). Les films, très minces, sont négligés, comme dans la ligne « verre blanc » du tableau 4, qui est aussi un 44.2 compté pour 8 mm. Donc e = 4 + 4 = 8 mm = 0,008 m.

$$\begin{aligned}
R_{FE} &= \frac{e}{\lambda} \\
&= \frac{0{,}008}{0{,}1}
\end{aligned}$$

$$\boxed{R_{FE} = 0{,}08\ \text{m}^2\cdot\text{K}\cdot\text{W}^{-1}}$$

### Q7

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

### Q8

#### Solution

$$\begin{aligned}
U_w &= U_c + U_g \\
&= 0{,}07 + 0{,}694 \\
&\approx 0{,}764\ \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}
\end{aligned}$$

$$\boxed{U_w \approx 0{,}76\ \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}}$$

Le pont thermique du châssis aluminium augmente le coefficient d'environ 10 % par rapport au vitrage seul (0,07/0,69), mais Uw reste faible : la baie isole bien.

### Q9

#### Solution

- **Apports solaires (question 5).** En juin, Sg vaut environ 13 % pour le vitrage Immoblade, contre 60 % pour le vitrage standard et 30 % pour le vitrage à contrôle solaire. Pour un même ensoleillement, il transmet environ 4,5 fois moins d'énergie solaire que le vitrage standard (60/13) et environ 2 fois moins que le vitrage à contrôle solaire (30/13).
- **Échanges par conduction (question 8).** Avec Uw ≈ 0,76 W·m⁻²·K⁻¹, la baie isole bien. Quand il fait plus chaud dehors que dedans, elle limite aussi la chaleur qui entre à travers elle : moins de 8 W par mètre carré de baie pour 10 °C d'écart.
- **Conséquences.** Le Fablab surchauffe moins, la climatisation fonctionne moins et consomme moins d'énergie : le choix aide à respecter le plafond de consommation du label HPE rénovation et son exigence de confort d'été. Contrairement au vitrage à contrôle solaire, ce gain d'été ne se paie pas en hiver : le vitrage laisse alors entrer le soleil (Sg supérieur à 60 % en décembre et janvier) et son Uw faible limite les déperditions.
- **Limites.** La protection est maximale de mai à juillet. En septembre et en octobre, mois chauds pour le Fablab, Sg remonte de 30 % à plus de 55 % : la climatisation installée reste utile à ces périodes. Les courbes ne décrivent en outre que 9 h solaire.

**Conclusion : en été, le vitrage Immoblade protège le Fablab de la surchauffe nettement mieux que les vitrages traditionnels, tout en isolant bien (Uw ≈ 0,76 W·m⁻²·K⁻¹). Le choix de la baie vitrée est validé, la climatisation restant un appoint en septembre et en octobre.**

## Bilan

- Capteur DS18B20 adapté : étendue de −55 °C à 125 °C, précision de ± 0,5 °C garantie entre −10 °C et 85 °C, résolution de 0,0625 °C, sortie numérique.
- 28 °C : 0000 0001 1100 0000 en binaire, soit 0x01C0 (code = température × 16).
- Profilé aluminium : 20,67 m, soit environ 68 daN. Charge totale d'environ 1 487 daN, soit les 1 480 daN annoncés, en lisant le « poids du béton » du DTR3 comme le poids total (longrine seule : environ 673 daN).
- Contrainte sous la longrine : σ ≈ 0,0165 MPa < 0,07 MPa ; le sol convient, avec une marge d'environ 4.
- Facteur solaire Immoblade : 64 à 70 % en hiver, 12 à 15 % en été, contre 60 % et 30 % constants pour les vitrages traditionnels.
- Verre FE : 0,08 m²·K·W⁻¹ ; paroi vitrée : 1,44 m²·K·W⁻¹ ; Ug ≈ 0,69 W·m⁻²·K⁻¹ ; Uw ≈ 0,76 W·m⁻²·K⁻¹.
- Problématique : la baie vitrée Immoblade est validée (sol suffisant, confort d'été, performance énergétique), avec une protection solaire moindre en septembre et en octobre.
