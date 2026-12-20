# BTS CIM — e4 bts cim juin 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/29ab517b7fbb64a9457f36cdbbdb6aa3afc1201d#diff-a4838ca5a03c8f63588801743ae661c1461a95b1f00623bec60aa4727c5026f9) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique dure 4 h, coefficient 2. Le chargeur de composants montés en surface (CMS) doit présenter chaque composant sous la tête de préhension, puis récupérer le film protecteur sans déplacer la bande.

Les 31 questions portent sur le réglage du pas et sa mémorisation (Q1 à Q6), la transmission, la commande et l’implantation de l’entraînement (Q7 à Q27), puis le pincement et la tension de l’opercule (Q28 à Q31). Les tracés demandés sur DR1 à DR7 sont donnés sous forme de branchements, de suites de bits et de croquis cotés ou commentés à reporter.

## Activité 1 — Module de réglage du pas d’avance de la bande de composants CMS

### Q1

#### Solution

Sur **DR1**, initialiser `Cpt_BPJ` à 0. Si l’appui sur BPVert ne dépasse pas 2 s, aller à la fin sans sauvegarde. Sinon, entrer dans la boucle suivante.

```text
BPVert relâché ?
  Non → BPJaune appuyé ?
          Non → revenir au test de BPVert
          Oui → si Cpt_BPJ < 2, faire Cpt_BPJ ← Cpt_BPJ + 1
                BPJaune relâché ?
                  Non → répéter ce dernier test
                  Oui → revenir au test de BPVert
  Oui → Cpt_BPJ = 1 ?
          Oui → choisir 2 mm et générer 1 flash sur la LED jaune
          Non → choisir 4 mm et générer 2 flashs sur la LED jaune
        Sauvegarder le pas choisi, puis terminer.
```

L’attente du relâchement évite de compter plusieurs fois un même appui. Le compteur plafonne à 2, donc **deux pressions ou plus donnent 4 mm**. Sans pression jaune après validation du vert, le tracé de DR1 mène aussi à la branche « Non » du test final. Le texte ne spécifie pas ce cas.

### Q2

#### Solution

On complète **FP3 sur DR2** par un transistor NPN en commutation, à émetteur commun.

```text
                      +5 V
                        │
                      R_LED
                        │
                    anode LED
                   cathode LED
                        │
                        C
                       ╱
P1.2 ─── R_B ─── B ──┤    NPN
                       ↘
                        E
                        │
                    0 V commun
```

Au niveau haut, le courant de base limité par $R_B$ sature le transistor si la commande est suffisante. La LED s’allume. Au niveau bas, le transistor est bloqué et la LED est éteinte. La résistance série fixe le courant direct selon

$$
R_{\mathrm{LED}}=\frac{5\,\mathrm V-U_F-U_{CE\,\mathrm{sat}}}{I_F}.
$$

### Q3

#### Solution

Pour une pièce, DT4 donne les caractéristiques suivantes.

```text
LED                      Intensité       Montage          Prix HT
D1 KPH-1608YC            80 mcd à 20 mA  CMS 1,6 × 0,8 mm 0,0844 €
D2 MULTICOMP 703-0088    50 mcd à 20 mA  Traversant 3 mm  0,206 €
D3 LYT67K-K2M1-26-Z    22,4 mcd à  2 mA  CMS              0,273 €
```

D3 reste sous les 40 mcd exigés. **Si l’intitulé jaune de D1 fait foi, on choisit D1**, la plus compacte et la moins chère, avec une intensité double du minimum. Toutefois, son tableau indique « Rouge » et 630 nm. **Sans confirmation de la couleur de D1, on retient D2**, seule LED explicitement jaune dans son tableau à atteindre le seuil, au prix d’un montage plus encombrant.

### Q4

#### Solution

On retient **Q3, NXP BC846**. Ce NPN en boîtier SOT-23 admet 100 mA et 65 V, pour un besoin de 20 mA et de 5 V. Son gain indiqué est de 110. Sur DR2, sa base (1) rejoint la résistance de commande, son émetteur (2) la masse et son collecteur (3) la cathode de la LED.

Pour cinq pièces, le prix unitaire HT est de 0,031 €, contre 0,393 € pour le BC547B (Q2) et 0,352 € pour le MJD31CT4 (Q4). Le premier est traversant, le second surdimensionné à 3 A. Le BC856 (Q1), moins cher, est un PNP incompatible avec le montage demandé.

### Q5

#### Solution

On utilise la **X24C44** de DT7 et de DR2. De haut en bas, une affectation des quatre traits de DR2 est la suivante.

```text
Microcontrôleur                   X24C44
Lecture             ←──── DO ──── broche 4
Ordres et données   ───── DI ───→ broche 3
Horloge série       ───── SK ───→ broche 2
Sélection           ───── CE ───→ broche 1
```

DI reçoit l’instruction, l’adresse éventuelle et le mot à écrire. DO est à haute impédance hors lecture. CE sélectionne la mémoire au niveau haut.

### Q6

#### Solution

L’adresse du pas est 6, soit `0110` sur quatre bits. La valeur 400 correspond à 4 mm en centièmes de millimètre.

$$
400=2^8+2^7+2^4.
$$

Le mot écrit du poids fort au poids faible est `0000 0001 1001 0000`. DR3 transmet l’adresse de $A_3$ à $A_0$, puis, après le code opération, la donnée de $D_0$ à $D_{15}$.

```text
Trame    Coups SK    Champ                     DI de gauche à droite
  1        1 à 5     Départ et adresse         1 0110
  1        6 à 8     WRITE déjà imprimé        011
  1        9 à 24    Donnée                    0000 1001 1000 0000

  2        1 à 5     Départ et bits libres     1 XXXX
  2        6 à 8     STO                       001
```

La trame d’écriture complète est **`10110011 0000100110000000`**. Le stockage peut être commandé par **`10000001`** en choisissant les bits indifférents à zéro.

CE reste haut pendant chaque trame et repasse à zéro entre deux instructions. Si nécessaire, on autorise au préalable les écritures par WREN (`1 XXXX 100`). **WRITE** écrit le mot en RAM à l’adresse 6. **STO** transfère le contenu de la RAM en EEPROM sans renvoyer le mot.

## Activité 2 — Module d’entraînement de la bande de composants CMS

### Q7

#### Solution

On choisit **la solution 2 de TD4**. La vis sans fin entraîne la roue solidaire de la roue à picots. Un angle d’hélice de roue suffisamment faible permet au frottement de s’opposer à l’entraînement de la vis par la roue. Les couples coniques et les engrenages droits des solutions 1 et 3 restent réversibles.

### Q8

#### Solution

Pour le contact acier sur bronze lubrifié, DT6 indique un coefficient de frottement $f$ de 0,09.

$$
\varphi=\arctan f
$$

$$
\varphi\simeq 5{,}14^\circ
$$

L’angle $\beta_R$ de 5° est strictement inférieur à cet angle. **L’irréversibilité est vérifiée** avec les valeurs du sujet, avec une marge d’environ 0,14°.

### Q9

#### Solution

Une heure compte 3 600 s. Pour la cadence horaire $N_h$ de 40 000 composants,

$$
N_c=\frac{N_h}{3\,600}
$$

$$
\boxed{N_c\simeq 11{,}11\ \text{composants par seconde}}
$$

### Q10

#### Solution

À chaque composant correspond une avance d’un pas de 4 mm. À vitesse constante,

$$
V_{\mathrm{bande}}=pN_c
$$

$$
\boxed{V_{\mathrm{bande}}\simeq 44{,}44\ \mathrm{mm\,s^{-1}}}
$$

### Q11

#### Solution

L’entraînement par obstacle impose l’égalité des vitesses de la bande et de la périphérie de la roue de diamètre $D$ égal à 57 mm.

$$
\omega_{\mathrm{picots}}=\frac{2V_{\mathrm{bande}}}{D}
$$

$$
\boxed{\omega_{\mathrm{picots}}\simeq 1{,}56\ \mathrm{rad\,s^{-1}}}
$$

### Q12

#### Solution

La roue 2 et la vis 3 tournent ensemble, de même que la roue 4 et la roue à picots. En valeurs absolues, pour le rapport sortie sur entrée,

$$
r_g=\frac{Z_1}{Z_2}\frac{Z_{\mathrm{vis}\,3}}{Z_4}
$$

Le pignon de 12 dents entraîne la roue de 18 dents. La vis à un filet fait avancer la roue 4 d’une dent par tour.

$$
r_g=\frac{12}{18}\times\frac{1}{60}
$$

$$
\boxed{r_g=\frac{1}{90}}
$$

### Q13

#### Solution

La vitesse angulaire du moteur se déduit de la réduction.

$$
\omega_m=\frac{\omega_{\mathrm{picots}}}{r_g}
$$

$$
\omega_m\simeq 140{,}35\ \mathrm{rad\,s^{-1}}
$$

La conversion en tours par minute donne

$$
N_m=\frac{60\,\omega_m}{2\pi}
$$

$$
\boxed{N_m\simeq 1\,340\ \mathrm{tr\,min^{-1}}}
$$

L’avance par tour moteur vaut $\pi D/90$, soit 1,99 mm, en accord avec les 2 mm nominaux de TD7.

### Q14

#### Solution

Les deux guidages L1 et L2 interviennent chacun une fois entre l’arbre moteur et la bande.

$$
\eta_g=\eta_1\eta_2\eta_3\eta_4^2
$$

$$
\eta_g=0{,}9\times0{,}5\times0{,}9\times0{,}95^2
$$

$$
\boxed{\eta_g\simeq 36{,}55\,\%}
$$

### Q15

#### Solution

La bande soumise à une traction de 4 N reçoit la puissance

$$
P_{\mathrm{bande}}=F_{\mathrm{bande}}V_{\mathrm{bande}}.
$$

Avec une vitesse de 0,04444 m/s, on obtient 0,178 W. La puissance mécanique à l’arbre moteur vaut $P_{\mathrm{bande}}/\eta_g$, soit 0,486 W. Comme cette puissance est le produit du couple par la vitesse angulaire du moteur,

$$
C_m=\frac{F_{\mathrm{bande}}V_{\mathrm{bande}}}{\eta_g\omega_m}
$$

$$
\boxed{C_m\simeq 3{,}47\ \mathrm{mN\,m}}
$$

### Q16

#### Solution

Sur le diagramme de DT8, le point d’abscisse 3,47 mN·m et d’ordonnée 1 340 tr/min se trouve dans la zone rouge de fonctionnement permanent. **Le moteur MAXON RE016 convient en régime établi** sous l’hypothèse de vitesse constante. Le calcul exclut les pointes de couple au démarrage.

### Q17

#### Solution

Sur **DR4**, on câble la fourche U3 avec une sortie sur le collecteur du phototransistor.

```text
+V ── R6 ── 1 (anode)    U3    2 (cathode) ── 0 V

+V ── R5 ──┬── 4 (collecteur)  U3  3 (émetteur) ── 0 V
           └── P1.3 de CI1
```

R6 limite le courant de l’émetteur lumineux. **Fente en face du faisceau**, le phototransistor conduit et P1.3 est au niveau bas. **Disque opaque**, R5 ramène P1.3 au niveau haut. On détecte un passage de la fente par tour.

### Q18

#### Solution

Le RE016 demande **24 V et 299 mA en charge**, avec 23 mA à vide et 2 A au blocage. L’AT89C52 admet au maximum 6,6 V d’alimentation, 10 mA par broche et 15 mA pour l’ensemble du port 1. DT8 indique 2,4 V pour le niveau haut de sortie. Même à vide, le courant dépasse la limite par broche. **FP13 est nécessaire** pour commuter l’alimentation du moteur à partir des ordres logiques.

### Q19

#### Solution

La **structure n° 1, pont en H**, permet une impulsion d’avance puis une brève impulsion inverse pour ramener la came contre le pion après le dépassement décrit dans DT9. Les diagonales Q3–Q2 et Q4–Q1 imposent des polarités opposées au moteur. On coupe une diagonale avant d’établir l’autre. La structure n° 2 n’impose qu’une seule polarité.

### Q20

#### Solution

Sur **DR4**, la résistance de mesure R50 est en série dans le retour du courant moteur. Le diviseur R51–R52 fournit la référence au comparateur U1:A.

```text
Retour FP14 ──┬── R50 (0,47 Ω, 1 W) ── 0 V
              └── broche 3 (+) de U1:A

+5 V ── R51 ──┬── R52 (22 kΩ) ── 0 V
              └── broche 2 (−) de U1:A

U1:A    4 au +5 V     11 au 0 V     1 vers FP12
```

Les tensions de mesure et de référence ont le même zéro. La première croît avec le courant moteur.

$$
U_{R50}=R_{50}I_m
$$

**La sortie passe au niveau haut lorsque $U_{R50}$ dépasse $U_{\mathrm{ref}}$**, ce qui signale la surcharge à FP12.

### Q21

#### Solution

DT8 donne un **courant de blocage de 2 A**. À 60 % de cette valeur,

$$
I_{\mathrm{surcharge}}=0{,}60\,I_{\mathrm{blocage}}
$$

$$
\boxed{I_{\mathrm{surcharge}}=1{,}20\ \mathrm A}
$$

### Q22

#### Solution

La puissance dissipée par effet Joule au seuil demandé est

$$
P_{50}=R_{50}I_{\mathrm{surcharge}}^2.
$$

Avec 0,47 Ω et 1,20 A,

$$
\boxed{P_{50}=0{,}6768\ \mathrm W}
$$

**Le calibre de 1 W convient au seuil de surcharge.** Une résistance de 0,5 W serait insuffisante.

### Q23

#### Solution

La loi d’Ohm appliquée à la résistance de mesure donne

$$
U_{R50}=R_{50}I_{\mathrm{surcharge}}.
$$

$$
\boxed{U_{R50}=0{,}564\ \mathrm V}
$$

### Q24

#### Solution

On impose 0,564 V au point milieu du pont diviseur. En isolant la résistance supérieure dans la relation de TD11, on obtient

$$
R_{51}=R_{52}\left(\frac{U_{\mathrm{alim}}}{U_{\mathrm{ref}}}-1\right).
$$

Avec 22 kΩ pour R52 et 5 V d’alimentation,

$$
\boxed{R_{51}\simeq 173{,}04\ \mathrm{k\Omega}}
$$

### Q25

#### Solution

Les valeurs E12 voisines sont 150 et 180 kΩ. On choisit **180 kΩ**, valeur la plus proche, qui abaisse légèrement le seuil. En effet,

$$
I_{\mathrm{seuil}}=\frac{U_{\mathrm{alim}}R_{52}}{R_{50}(R_{51}+R_{52})}
$$

$$
\boxed{I_{\mathrm{seuil}}\simeq 1{,}16\ \mathrm A}
$$

Avec 150 kΩ, on obtiendrait 1,36 A, au-delà des 1,20 A prescrits.

### Q26

#### Solution

On applique DT10 au pignon 1 et à la roue 2 en utilisant les dentures du mécanisme, 12 et 18 dents, et le module de 0,5 mm.

$$
a_1=\frac{m(Z_1+Z_2)}{2}
$$

$$
\boxed{a_1=7{,}50\ \mathrm{mm}}
$$

Pour la roue et la vis sans fin, le module réel est de 0,5 mm. La roue a 60 dents et la vis un filet. L’angle d’hélice de la roue vaut 5°.

$$
a_2=\frac{m_n}{2}\left(\frac{Z_v}{\sin\beta_R}+\frac{Z_R}{\cos\beta_R}\right)
$$

$$
a_2=\frac{0{,}5}{2}\left(\frac{1}{\sin5^\circ}+\frac{60}{\cos5^\circ}\right)\mathrm{mm}
$$

$$
\boxed{a_2\simeq 17{,}93\ \mathrm{mm}}
$$

### Q27

#### Solution

Sur **DR5**, on prend comme origine le point d’entraînement $T$ marqué sur la bande. On mesure les distances verticales $d$ vers le bas à partir de cette horizontale. Le centre de la roue à picots est à un rayon sous $T$. La vis passe sous la roue 4 et l’arbre moteur au-dessus de la vis selon TD6.

Les cotes à reporter à l’échelle 1:1 sont les suivantes.

- **L2**, roue 4 et roue à picots. Le rayon $D/2$ place l’axe à **28,50 mm** sous la bande.
- **L1**, roue 2 et vis 3. La distance $D/2+a_2$ vaut **46,43 mm**.
- **S1**, centrage du moteur. La distance $D/2+a_2-a_1$ vaut **38,93 mm**.

```text
 d         Face                                     Gauche
 0       bande ───────────────────────── T ────      rainure
                                         ┆
             E2     L3                   ┆             E2
            ────     ┆          P1       ┆            ────
28,50                ┆           │       + L2        ─────── L2
                     ┆           │                      ┆ L3
38,93       disque  came ─── S1 ─┤ 1                    + S1
46,43                              2 ── vis ── L1       + L1
```

Les croix figurent les axes vus en bout. Les positions horizontales du croquis sont schématiques.

- **L2**, pivot d’axe $z$. Tracer la croix à la verticale de $T$ en face, puis l’axe suivant l’épaisseur dans la vue de gauche. Aligner les picots avec les perforations.
- **L1**, pivot d’axe $x$. Tracer l’axe horizontal passant par la vis à l’aplomb de la roue 4. Reporter sa trace en vue de gauche sous celle de S1.
- **E1**, encastrement. Tracer l’axe de S1 (centrage de diamètre 5 mm) parallèle à L1 et le plan d’appui P1 perpendiculaire à l’arbre, côté pignon. En vue de gauche, placer la croix de S1 sur la face d’appui, à mi-épaisseur du logement de 15 mm. Placer le pignon 1 dans le plan de la roue 2.
- **E2**, encastrement. Tracer un méplat horizontal au-dessus du disque, en face et de profil, pour porter la fourche. Centrer le disque de 1 mm dans l’ouverture de 2 mm. La face extérieure du disque est à 54,70 mm de P1 vers la gauche (DT11).
- **L3**, pivot glissant d’axe $y$. Tracer la verticale du pion sur la came, entre disque et carter. De profil, l’axe du pion passe dans le plan médian de la came, à l’aplomb de l’arbre.

L’ensemble doit rester dans l’enveloppe de **185 × 67 × 15 mm**. On reporte les cotes sur les vues orthogonales, la perspective seule étant au 1:2. La longueur de SE3 n’étant pas cotée, l’abscisse absolue de P1 reste un choix d’implantation.

## Activité 3 — Module d’entraînement de l’opercule

### Q28

#### Solution

On isole le levier avec sa contre-molette. Le poids est négligé. Le pivot parfait en A transmet une force et son moment autour de l’axe du pivot est nul. On reporte les trois actions extérieures sur **DR6**.

```text
                      24 mm
             A ───────────────── C ↑ poussée du ressort
             │ ↘ réaction du pivot
       18 mm │
          ↖  │
           ╲ │
            ╲│
             B   contact de 20 N à 31° de la verticale
```

La ligne d’action en B coupe la verticale de A à 18 mm sous A. Son bras de levier est donc $18\sin 31^\circ$ en millimètres. L’axe du ressort est à 24 mm à droite de A. En comptant positifs les moments antihoraires, l’équilibre donne, en N·mm,

$$
24 F_{\mathrm{ressort}}-18 F_{\mathrm{presseur}}\sin 31^\circ=0.
$$

$$
F_{\mathrm{ressort}}=\frac{18\times20\sin31^\circ}{24}\ \mathrm N
$$

$$
\boxed{F_{\mathrm{ressort}}\simeq 7{,}73\ \mathrm N}
$$

### Q29

#### Solution

Le ressort de torsion doit exercer en A le même moment que le ressort de compression en C. Avec $h$ égal à 24 mm,

$$
C_A=F_{\mathrm{ressort}}h
$$

$$
\boxed{C_A\simeq 185{,}4\ \mathrm{N\,mm}}
$$

Le sens est **antihoraire** sur DR6. Avec l’effort conventionnel de 8 N imposé pour le dimensionnement, le produit par le même bras de 24 mm donne

$$
\boxed{C_{\mathrm{dim}}=192\ \mathrm{N\,mm}}.
$$

### Q30

#### Solution

On applique la consigne de TD14 en retenant 8 N et son couple équivalent de 192 N·mm. Pour une flèche de 10 mm,

$$
K_1=\frac{F_{\mathrm{ressort}}}{f}
$$

$$
\boxed{K_1=0{,}80\ \mathrm{N\,mm^{-1}}}
$$

L’angle de travail vaut $22\pi/180$ rad, soit environ 0,384 rad.

$$
K_2=\frac{C_{\mathrm{dim}}}{\alpha}
$$

$$
\boxed{K_2\simeq 500\ \mathrm{N\,mm\,rad^{-1}}}
$$

Si l’on conserve directement le couple non arrondi de Q29 pour la torsion, on trouve 483 N·mm par radian.

### Q31

#### Solution

Sur **DR7**, on propose un coulisseau vertical portant le galet, avec un ressort de compression préchargé et un capteur optique fixé à la platine.

```text
                        Platine fixe
                   ──────────┬──────────
                            /\/\   ressort préchargé
                             ↓
       guide fixe      ║ coulisseau ║── drapeau ↕ [capteur fixe]
                       ║     │      ║
  vers les molettes          │                vers I
                     ╲       │       ╱
                      ╲      │      ╱
                       ╲   ( ⊙ )   ╱   galet libre en rotation
                        ╲___╰─╯___╱
                          opercule
```

La **glissière verticale** relie le tendeur à la platine. Un **pivot d’axe normal au dessin** laisse tourner le galet sur le tendeur. Le ressort pousse le galet vers le bas entre les deux brins. Le drapeau solidaire du coulisseau se déplace devant le capteur sur une course de **10 mm**, différence entre les deux niveaux de TD15.

En position basse F, à 15 mm sous I, le film est détendu. La commande accélère la récupération. En position haute F′, à 5 mm sous I, le film est tendu. La commande ralentit ou arrête la récupération. Le déplacement du galet absorbe ainsi les variations de longueur entre deux avances.

## Bilan

À la cadence maximale, la bande avance à **44,4 mm/s**. La réduction de **90 pour 1** et le rendement de **36,55 %** conduisent à un point moteur admissible en continu. La commande inverse permet le recalage sur la butée et la résistance de 180 kΩ fixe le seuil nominal de coupure à **1,16 A**.

Les entraxes sont **7,50 mm** et **17,93 mm**. Le ressort du levier assure le pincement de l’opercule. Le galet mobile et la commande de récupération limitent les à-coups.
