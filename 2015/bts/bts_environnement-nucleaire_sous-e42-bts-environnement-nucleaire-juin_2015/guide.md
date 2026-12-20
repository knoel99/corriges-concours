# BTS Environnement nucléaire — sous e42 bts environnement nucleaire juin 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f7d0686aa581d6dbb05269e6d4a2031c82bb090f#diff-a8527485491e59ad39b7af0cf2ba6c55c4dc7658f9acda595f24eef83d0acf99) |

## Présentation du sujet

L’épreuve U4.2, « Détermination et justification de choix techniques » (4 h, coefficient 3, calculatrice autorisée), suit la mise en service d’un broyeur de déchets de très faible activité. Le corps de coupe est livré séparément. En service, le presseur maintient les déchets au contact de deux rangées de couteaux contrarotatifs. Les fragments tombent dans un fût.

Le sujet compte **21 questions**. Les durées conseillées occupent les quatre heures, contrôle des réponses compris.

1. **Manutention, 60 min.** Calculer l’angle, construire le triangle des forces sur DR1 et consulter le stock.
2. **Motorisation, 35 min.** Suivre la puissance jusqu’au couteau et trouver une épaisseur limite.
3. **Détection du bourrage, 85 min.** Consacrer 10 min au moteur, 25 min au disjoncteur et 50 min au convertisseur, avec DR2 et DR3.
4. **Cycle et hydraulique, 60 min.** Réserver 40 min aux deux GRAFCET de DR4 et 20 min au circuit de DR5.

La difficulté principale tient aux changements d’échelle. Un même bourrage se traduit par un courant moteur, une abscisse sans unité sur DR2 et une tension d’entrée de l’automate. Si un calcul bloque, Q2.1 et Q3.1 sont des lectures directes. Le couple fourni en Q2.3 permet de poursuivre sans le résultat de Q2.2.

## 1 — Étude de la manutention du broyeur

On cherche d’abord la géométrie de chaque élingue. Elle détermine la fraction de sa tension qui soutient le corps de coupe.

**Rappel de cours.** Une élingue tendue exerce une traction suivant sa propre direction. Si elle fait un angle $\beta$ avec la verticale, sa composante verticale vaut $F\cos\beta$ et la valeur absolue de sa composante horizontale vaut $F\sin\beta$.

### Q1.1

> [!INDICATION]
> Relever les deux entraxes sur la vue de face. La différence entre ces dimensions se répartit de part et d’autre de la charge.

> [!INDICATION]
> À déport horizontal fixé, chercher dans quel sens varie l’angle lorsque l’on allonge l’élingue. Utiliser la valeur extrême autorisée.

#### Solution

Chaque déport vaut $a$. Avec les distances en millimètres et $e=600\ \mathrm{mm}$, on obtient

$$
\begin{aligned}
2a+e &= 1\,330 \\
a &= \frac{1\,330-600}{2} \\
a &= 365
\end{aligned}
$$

Le déport est le côté opposé à l’angle $\beta$ et l’élingue est l’hypoténuse. La relation $\sin\beta=a/L$ montre qu’allonger l’élingue réduit cet angle. La longueur minimale correspond donc à l’angle maximal.

$$
\begin{aligned}
L_{\min} &= \frac{a}{\sin\beta_{\max}} \\
L_{\min} &= \frac{365}{\sin 45^\circ}\ \mathrm{mm} \\
L_{\min} &\simeq 516{,}19\ \mathrm{mm}
\end{aligned}
$$

**Au millimètre entier, il faut au moins 517 mm.**

> [!PIEGE]
> Une longueur de 516 mm serait légèrement trop courte. Pour une dimension minimale à respecter, contrôler le sens de l’arrondi.

### Q1.2

> [!INDICATION]
> Reprendre le même triangle avec la longueur préconisée. Chercher l’angle dont le sinus correspond au rapport des deux longueurs.

#### Solution

En prenant $L=1\,000\ \mathrm{mm}$ et en réglant la calculatrice en degrés, on trouve

$$
\begin{aligned}
\beta &= \arcsin\left(\frac{a}{L}\right) \\
\beta &= \arcsin\left(\frac{365}{1\,000}\right) \\
\beta &\simeq 21{,}4^\circ
\end{aligned}
$$

**L’élingue fait 21,4° avec la verticale.** Cet angle est inférieur à 45°, comme prévu puisque 1 m dépasse la longueur minimale.

### Q1.3

> [!INDICATION]
> Identifier le colis levé au moment de la livraison. Relever sa masse et la valeur de la pesanteur sur la page 2.

#### Solution

Les $6\,500\ \mathrm{kg}$ comprennent notamment le châssis et la motorisation. Le corps de coupe seul a une masse de $3\,200\ \mathrm{kg}$. Son poids s’applique en son centre de gravité, verticalement vers le bas.

$$
\begin{aligned}
P &= mg \\
P &= 3\,200\times 10\ \mathrm{N} \\
P &= 32\,000\ \mathrm{N}
\end{aligned}
$$

Le poids du colis vaut donc **32 kN**.

### Q1.4

> [!INDICATION]
> Sur DR1, isoler la moitié du bloc associée aux points $A_1$ et $B_1$. Quelle fraction du poids précédent faut-il placer en $G$ ?

> [!INDICATION]
> Pour le tracé, partir de la force connue et fermer le triangle par deux parallèles aux supports des tensions. Pour le calcul, projeter la somme des forces sur l’axe vertical.

#### Solution

**Modèle statique.** À l’équilibre, la somme des forces et la somme de leurs moments sont nulles. Les trois forces appliquées au demi-bloc sont coplanaires et non parallèles. Leurs supports doivent donc se couper sur la verticale de $G$.

Les tensions ont une norme commune $F$. Les composantes horizontales se compensent, car les deux élingues tirent vers l’intérieur. Sur l’axe $y$ orienté vers le haut, il reste

$$
\begin{aligned}
F\cos\beta+F\cos\beta-\frac{P}{2} &= 0 \\
F &= \frac{P}{4\cos\beta} \\
F &= \frac{32\,000}{4\sqrt{1-0{,}365^2}}\ \mathrm{N} \\
F &\simeq 8\,593\ \mathrm{N}
\end{aligned}
$$

**Tableau de DR1.**

```text
Force        Point    Sens              Direction       Norme (N)
f1/0         A1       Haut et droite    Élingue 1           8 593
f2/0         B1       Haut et gauche    Élingue 2           8 593
Demi-poids   G        Bas               Verticale         16 000
```

Chaque élingue fait un angle de 21,4° avec la verticale.

**Construction à l’échelle de 10 mm pour 2 500 N.**

1. Tracer un vecteur vertical descendant de 64 mm, de l’origine $U$ à l’extrémité $V$. Il représente le demi-poids.
2. De $V$, tracer la demi-droite parallèle à l’élingue 1 vers le haut et la droite. Par $U$, mener la parallèle à l’élingue 2. Appeler $W$ leur intersection.
3. Fermer le triangle avec les vecteurs $\overrightarrow{VW}$ et $\overrightarrow{WU}$. Chacun mesure environ 34,4 mm. Les reporter respectivement en $A_1$ et $B_1$, puis placer le demi-poids en $G$.

Le tracé donne environ 8,6 kN. Par symétrie avec l’autre demi-bloc, **chacun des quatre ancrages reprend une tension de 8,59 kN**.

> [!METHODE]
> Vérifier le résultat avec les projections du triangle. Chaque côté oblique doit remonter de 32 mm, soit 8 000 N. Sa longueur doit donc être un peu supérieure à 32 mm.

### Q1.5

> [!INDICATION]
> Repérer l’unité de la CMU dans DT1. Appliquer le coefficient de sécurité à la norme de la force transmise par une seule élingue, puis convertir.

#### Solution

Le coefficient 3 couvre, dans le calcul demandé, le risque de décharge d’un brin. La traction de dimensionnement et la masse équivalente correspondante sont

$$
\begin{aligned}
F_{\mathrm{dim}} &= 3F \\
F_{\mathrm{dim}} &\simeq 25\,779\ \mathrm{N} \\
\mathrm{CMU}_{\min} &= \frac{F_{\mathrm{dim}}}{g} \\
\mathrm{CMU}_{\min} &\simeq 2\,578\ \mathrm{kg}
\end{aligned}
$$

La capacité à rechercher dans DT1 est donc d’au moins **2,58 t par élingue** à l’arrondi supérieur.

> [!PIEGE]
> Diviser la masse du bloc par quatre puis multiplier par trois donnerait 2 400 kg. Cette valeur ne tient compte que de la composante verticale. Le brin travaille suivant une direction inclinée.

### Q1.6

> [!INDICATION]
> Utiliser les trois zones de DT1. Le dessin de l’élingue donne la référence, le tableau des capacités fournit le code et le tableau de stock indique si le jeu est disponible.

#### Solution

La sangle double à deux boucles standard est référencée 4821. L’inclinaison est déjà prise en compte dans la traction. On la compare à la capacité de chaque brin. Le modèle vert de 2 000 kg est insuffisant. La sangle jaune de 3 000 kg convient.

Le stock à l’intersection de « Jaune » et « 1 000 mm » contient exactement le jeu voulu. **On retient quatre élingues jaunes de 1 000 mm, code C, référence 4821, de CMU unitaire 3 000 kg.**

### Q1.7

> [!INDICATION]
> Repérer le tableau des manilles à axe à œil et y chercher la première capacité supérieure à la charge de dimensionnement par ancrage.

#### Solution

Pour la manille droite à axe à œil, le code E offre 2 000 kg. Le code F couvre les 2 578 kg requis et même la capacité de l’élingue. **On choisit la référence 5220, code F, de CMU 3 250 kg.**

> [!METHODE]
> Les lettres de code sont propres à chaque famille du catalogue. Pour passer de l’élingue à la manille, conserver la charge de dimensionnement et relire la ligne des capacités de l’accessoire.

## 2 — Étude de la motorisation du broyeur

On passe de la puissance du moteur à la force qu’un seul couteau peut exercer, puis à la section de tôle qu’il peut cisailler.

**Rappel de cours.** Pour un arbre en rotation, la puissance mécanique est le produit du couple par la vitesse angulaire en radians par seconde. Le rendement d’un réducteur relie les puissances de sortie et d’entrée. Son rapport de réduction relie les vitesses.

### Q2.1

> [!INDICATION]
> Partir de l’éclaté DT3 pour trouver les trois repères, puis les chercher dans la nomenclature DT2. Dans la désignation d’un pignon, repérer la lettre qui précède le nombre de dents.

#### Solution

Le réducteur situé en bout d’arbre porte le repère **015220**. La première ligne de la nomenclature donne la désignation complète du **motoréducteur 22 kW 311 R3 81.1 FZ P180 BO LM BN180L4 B5**.

Le module 10 concerne la taille de la denture. Le nombre de dents se lit après Z.

- **013240**, pignon moteur BDR220 marqué Z21, possède **21 dents**.
- **013240 01**, pignon mené BDR220 marqué Z41, possède **41 dents**.

Les deux roues sont en prise extérieure, ce qui explique la rotation en sens contraires des deux rangées de couteaux.

### Q2.2

> [!INDICATION]
> Reprendre les valeurs numériques de Q2.1. Convertir la puissance en watts et la fréquence de rotation en tours par seconde avant d’utiliser la relation de puissance.

> [!INDICATION]
> Écrire séparément la puissance et la vitesse angulaire à la sortie du réducteur. Leur quotient donne le couple recherché.

#### Solution

**Sur l’arbre moteur.** La question fixe une puissance de calcul de $22{,}2\ \mathrm{kW}$ et une fréquence de rotation de $1\,400\ \mathrm{tr/min}$. Chaque tour correspond à $2\pi$ radians.

$$
\begin{aligned}
\omega_m &= \frac{2\pi N_m}{60} \\
\omega_m &= \frac{2\pi\times 1\,400}{60}\ \mathrm{rad/s} \\
\omega_m &\simeq 146{,}61\ \mathrm{rad/s}
\end{aligned}
$$

$$
\begin{aligned}
C_m &= \frac{P_m}{\omega_m} \\
C_m &= \frac{22\,200\times 60}{2\pi\times 1\,400}\ \mathrm{N\,m} \\
C_m &\simeq 151{,}4\ \mathrm{N\,m}
\end{aligned}
$$

**À la sortie du réducteur.** Il reste 94 % de la puissance. La vitesse est divisée par 81,1.

$$
\begin{aligned}
P_r &= \eta_r P_m \\
P_r &= 20\,868\ \mathrm{W} \\
\omega_r &= r\omega_m \\
\omega_r &\simeq 1{,}808\ \mathrm{rad/s}
\end{aligned}
$$

En gardant les valeurs non arrondies pour le quotient, on obtient

$$
\begin{aligned}
C_r &= \frac{P_r}{\omega_r} \\
C_r &= \frac{\eta_r}{r}C_m \\
C_r &\simeq 11\,544\ \mathrm{N\,m}
\end{aligned}
$$

**Le moteur fournit 151,4 N·m et la sortie du réducteur 11,54 kN·m.** La vitesse diminue bien davantage que la puissance, ce qui explique l’augmentation du couple.

> [!PIEGE]
> L’engrenage de 21 et 41 dents se trouve en aval du réducteur. Introduire son rapport à cette étape donnerait le couple sur un autre arbre.

### Q2.3

> [!INDICATION]
> Utiliser le couple explicitement fourni pour cette question. Pour relier un effort tangentiel à son moment autour de l’axe, relever la distance entre l’axe et le point d’application.

#### Solution

On suppose qu’un seul couteau transmet les $22\,000\ \mathrm{N\,m}$ disponibles sur la roue 013240 01. L’effort tangentiel est perpendiculaire au rayon. Son bras de levier mesure $140{,}25\ \mathrm{mm}$, soit $0{,}14025\ \mathrm{m}$.

$$
\begin{aligned}
C_{01} &= OM\,T_{c/t} \\
T_{c/t} &= \frac{C_{01}}{OM} \\
T_{c/t} &= \frac{22\,000}{0{,}14025}\ \mathrm{N} \\
T_{c/t} &\simeq 156\,863\ \mathrm{N}
\end{aligned}
$$

**L’effort de coupe est d’environ 157 kN.** Sur la figure de la page 6, le couteau supérieur pousse la tôle vers le bas. La tôle exerce sur ce couteau un effort opposé de même norme.

> [!METHODE]
> Vérifier les unités par le calcul inverse. Une force de 157 kN appliquée à environ 0,14 m de l’axe produit bien un couple proche de 22 kN·m.

### Q2.4

> [!INDICATION]
> Distinguer la surface de la dent dessinée sur DT2 de la section d’acier qui se rompt. Dans cette dernière, quelle dimension dépend de l’objet introduit ?

> [!INDICATION]
> Isoler l’épaisseur dans l’inégalité du sujet. Garder les longueurs en millimètres pour les associer à la résistance en newtons par millimètre carré.

#### Solution

DT2 donne une face de coupe de $49\times 5{,}5\ \mathrm{mm^2}$. La vue de côté et la nomenclature confirment l’épaisseur de 49 mm du couteau. On retient donc une longueur de coupe $L=49\ \mathrm{mm}$. La hauteur de 5,5 mm appartient au couteau. Pour la tôle, l’aire cisaillée vaut $Le$.

L’effort requis inclut le coefficient de sécurité $s=2$. Avec $R_c=500\ \mathrm{N/mm^2}$, le produit $LsR_c$ représente l’effort requis par millimètre d’épaisseur.

$$
\begin{aligned}
T_{c/t} &> Le\,sR_c \\
e &< \frac{T_{c/t}}{L\,sR_c}
\end{aligned}
$$

La borne s’obtient en conservant l’effort non arrondi de Q2.3.

$$
\begin{aligned}
e_{\mathrm{lim}} &= \frac{22\,000}{0{,}14025\times49\times2\times500}\ \mathrm{mm} \\
e_{\mathrm{lim}} &\simeq 3{,}2013\ \mathrm{mm}
\end{aligned}
$$

**L’épaisseur doit rester sous cette borne, voisine de 3,20 mm.** Pour des épaisseurs entières, la limite à afficher est **3 mm**. À 3 mm, le besoin est de 147 000 N. À 4 mm, il passe à 196 000 N, au-delà des 156 863 N disponibles.

Le détail A de DT2 porte aussi une cote de 40 mm. Si cette longueur seule était engagée, le même calcul donnerait 3,92 mm environ. Prendre la longueur de 49 mm indiquée pour la surface de coupe couvre le cas le plus exigeant et aboutit au même choix en millimètres entiers.

> [!PIEGE]
> Diviser l’effort par la résistance et par le coefficient de sécurité donne une aire en millimètres carrés. Il reste à la diviser par la longueur effectivement cisaillée pour obtenir une épaisseur.

## 3 — Étude du réglage du dispositif de contrôle du bourrage (1)

Le cahier des charges associe un seuil de courant à une durée de blocage. On va comparer le temps de réaction de D1 à la durée tolérée, puis établir la correspondance entre courant moteur et tension lue par l’automate.

## 3.1 — Le moteur du broyeur M1

### Q3.1

> [!INDICATION]
> Identifier la tension du réseau sur DT6. Dans DT4, croiser la puissance utile et le couple utile pour sélectionner la ligne, puis lire la colonne du courant à cette tension.

#### Solution

DT6 indique une alimentation triphasée de 400 V à 50 Hz. La ligne du moteur BN 180L 4 de DT4 réunit les caractéristiques demandées, 22 kW et 144 N·m à 1 460 tr/min. La colonne $I_n$ sous 400 V donne

$$
\boxed{I_n=44\ \mathrm{A}}
$$

**Contrôle par les puissances.** En triphasé équilibré, on relie la puissance utile au courant de ligne et à la tension entre phases $U$. À pleine charge, DT4 donne un rendement de 89,9 % et un facteur de puissance de 0,80.

$$
\begin{aligned}
P_u &= \eta_m\sqrt{3}\,U I_n\cos\varphi \\
I_n &= \frac{P_u}{\eta_m\sqrt{3}\,U\cos\varphi} \\
I_n &\simeq \frac{22\,000}{0{,}899\times\sqrt{3}\times400\times0{,}80}\ \mathrm{A} \\
I_n &\simeq 44{,}2\ \mathrm{A}
\end{aligned}
$$

Ce contrôle confirme les 44 A du tableau, à l’arrondi des données près.

> [!PIEGE]
> Le dessin de raccordement DR3 porte une mention de 41 A près de M1. Q3.1 renvoie précisément à DT4 et DT6. La ligne du catalogue et le bilan de puissance concordent sur la valeur retenue.

## 3.2 — La protection thermique par disjoncteur

**Rappel de cours.** Le déclencheur thermique réagit à l’échauffement lié à une surcharge. Son délai diminue lorsque la surcharge augmente. Le déclencheur magnétique répond beaucoup plus vite à une très forte surintensité. Le point de fonctionnement sur la courbe permet de distinguer ces deux régimes.

### Q3.2.1

> [!INDICATION]
> Dans le second tableau de DT4, sélectionner d’abord la colonne correspondant au réseau, puis la ligne de puissance. Contrôler que la plage de réglage contient le courant de Q3.1.

#### Solution

Pour D1, la ligne 22 kW sous 400/415 V indique le **GV3P50**.

- Sa plage de réglage thermique de **37 à 50 A** couvre le courant nominal de M1.
- On règle le thermique sur le courant nominal, soit **44 A** pour $I_r$.
- Le déclenchement magnétique est donné pour **700 A**.

Le modèle précédent, GV3P40, s’arrête à 40 A. Le calibre supérieur, GV3P65, commence à 48 A. Aucun des deux ne permet le réglage voulu.

> [!PIEGE]
> Les 54 A caractérisent le défaut à traiter. Les utiliser pour régler le thermique déplacerait le point de référence de toute la courbe.

### Q3.2.2

> [!INDICATION]
> Lire la légende de l’axe horizontal de DR2. Former un rapport de deux courants avant de placer le point.

> [!INDICATION]
> Suivre la courbe à chaud indiquée sur le document. En revenant vers l’axe vertical, vérifier dans laquelle des trois zones d’unités tombe l’intersection.

#### Solution

Le courant de bourrage vaut 54 A. DR2 gradue les abscisses en multiples de $I_r$.

$$
\begin{aligned}
x &= \frac{I_{\mathrm{bourrage}}}{I_r} \\
x &= \frac{54}{44} \\
x &\simeq 1{,}23
\end{aligned}
$$

**Tracé sur DR2.**

1. Placer 1,23 entre les graduations 1,05 et 1,5, un peu à gauche du milieu de cet intervalle sur l’échelle logarithmique.
2. Élever une verticale jusqu’à la courbe de fonctionnement triphasé équilibré à chaud.
3. Revenir horizontalement vers l’axe des durées. On se trouve dans la zone des **minutes**, entre les graduations 10 et 20, soit **de l’ordre d’un quart d’heure**. La pente et l’épaisseur du trait limitent la précision.

À 54 A, la surcharge n’est que d’environ 23 % par rapport au réglage. Elle relève de la branche **thermique**. Le seuil magnétique de 700 A est très éloigné.

Même une lecture de 10 minutes représenterait 600 secondes. Le cahier des charges demande de réagir dès que le blocage dépasse 0,8 seconde. **D1 protège le moteur contre les surcharges prolongées. La commande de débourrage exige une détection plus rapide.**

> [!METHODE]
> Comparer d’abord les courants pour identifier le déclencheur concerné. Comparer ensuite les durées dans la même unité pour juger si le dispositif convient.

## 3.3 — La détection par module de surveillance associé à l’automate programmable Zélio

Le module C1 transforme le courant d’une phase en tension. Le Zélio peut ainsi comparer la mesure à un seuil et vérifier combien de temps le dépassement persiste en marche avant.

### Q3.3.1

> [!INDICATION]
> Écarter les calibres pour lesquels la sortie aurait déjà atteint sa valeur maximale au courant de bourrage.

> [!INDICATION]
> Sur la plage de mesure, la droite passe par l’origine et par le point de pleine échelle. Calculer sa pente avec les unités.

#### Solution

Avec le calibre 40 A, la sortie est identique à 40 A et à 54 A. Le calibre 50 A présente le même problème dès 50 A. **On retient le calibre 60 A**, qui laisse le seuil dans la zone linéaire.

Pour un courant compris entre 0 et 60 A, on note $k$ le coefficient de conversion.

$$
\begin{aligned}
k &= \frac{U_{\max}}{I_{\max}} \\
k &= \frac{10\ \mathrm{V}}{60\ \mathrm{A}} \\
k &= \frac{1}{6}\ \mathrm{V/A}
\end{aligned}
$$

La loi de conversion et la tension de seuil s’en déduisent.

$$
\begin{aligned}
U_s &= k I_{\mathrm{moteur}} \\
U_s(54\ \mathrm{A}) &= \frac{54}{6}\ \mathrm{V} \\
U_s(54\ \mathrm{A}) &= 9\ \mathrm{V}
\end{aligned}
$$

**La tension de seuil est 9 V.** Au-delà de 60 A, la sortie est saturée à 10 V et la diode clignote.

> [!METHODE]
> Un contrôle simple consiste à comparer les fractions de pleine échelle. Le courant de bourrage représente 90 % de 60 A. La tension doit donc représenter 90 % de 10 V.

### Q3.3.2

> [!INDICATION]
> Distinguer sur DR3 le fil de phase, l’alimentation commune des deux appareils et la paire de fils portant la mesure. Suivre la phase repérée par le symbole de C1 sur DT6.

> [!INDICATION]
> La sortie du convertisseur fournit une grandeur continue. Chercher sur DT5 la borne commune à laquelle l’entrée de mesure compare son potentiel.

#### Solution

**Choix de l’entrée.** Une entrée tout ou rien (TOR) distingue deux états. Ici, la valeur de la tension renseigne sur l’intensité. DT7 affecte cette mesure à **IC**, que l’on configure en **entrée analogique 0–10 V** sur le Zélio SR3 B261BD.

**Raccordements de DR3.** DT6 place le convertisseur en aval des contacteurs de sens de marche. DR3 interrompt le trait de la première phase pour y représenter la traversée de C1.

```text
Phase 3L1 (KM1/KM2) ──> IN [ fenêtre de C1 ] OUT ──> L1 (DEM)

+24 V ──┬── borne 1 de C1
        └── + du Zélio
  0 V ──┬── borne 3 de C1
        └── − du Zélio

C1   7 (0–10 V) ─────── IC du Zélio
C1   9 (0 V)    ─────── commun − des entrées analogiques
```

Le fil 3L1 traverse seul la fenêtre, sans connexion au bornier de C1. La borne 8, sortie en milliampères, reste libre. Pour le retour de mesure, utiliser le commun − à droite de IG. DT5 représente une paire blindée de 10 m au maximum, avec le blindage relié à la terre.

> [!PIEGE]
> Distinguer la borne 3, retour de l’alimentation de C1, de la borne 9, référence de sa sortie. Une liaison limitée au seul fil 7 vers IC ne reproduit pas le schéma de mesure de DT5.

### Q3.3.3

> [!INDICATION]
> Regrouper les cinq interrupteurs par fonction dans le tableau de DR2. Pour le choix AC ou DC, regarder la grandeur qui traverse la fenêtre du capteur.

#### Solution

Dans la notice de DR2, la ligne contenant 60 A fixe SW1 et SW2. La sortie 0–10 V fixe SW3 et SW4. Enfin, SW5 correspond au courant moteur alternatif de 50 Hz.

```text
        SW1   SW2   SW3   SW4   SW5
ON       X           X           X
OFF            X           X
```

**De SW1 à SW5, on obtient ON, OFF, ON, OFF, ON.** L’alimentation auxiliaire de 24 V est continue, tandis que la phase moteur transporte le courant alternatif mesuré.

## 4 — Étude du réglage du dispositif de contrôle du bourrage (2)

Le premier GRAFCET gère le sens de rotation du broyeur. Le second compte les défauts de désarmement et gère l’appel d’un opérateur. La dernière étude concerne le mouvement du presseur.

## 4.1 — Étude du cycle de fonctionnement. Étude de la gestion de défauts du bourrage

**Rappel de cours.** Une étape active autorise ses actions. Une transition est franchie lorsque ses étapes précédentes sont actives et que sa condition logique, appelée réceptivité, est vraie. Une action continue cesse lorsque l’étape se désactive. Une affectation mémorisée conserve sa valeur jusqu’à une nouvelle affectation.

### Q4.1.1

> [!INDICATION]
> Suivre sur DR4 deux situations distinctes. Dans la première, l’obstacle cède presque aussitôt. Dans la seconde, le moteur reste bloqué. Repérer l’étape à laquelle les deux chemins se rejoignent.

> [!INDICATION]
> Pour chaque sens de rotation, distinguer dans DT8 la sortie qui commande le moteur et le bit interne qui représente l’état de rotation. Lire aussi les actions déjà portées sur DR4.

#### Solution

Le blocage est surveillé en marche avant. Quand « moteur bloqué » devient vrai, l’étape 21 met M100 à 0 et lance la temporisation 1 de 0,8 s. La décision porte sur la **persistance** du blocage.

**Réceptivités de Gsd_m à reporter sur DR4.**

- **21 → 24, à gauche.** Réceptivité : `/Moteur bloqué`. Le moteur se débloque avant que le blocage ne dépasse 0,8 s. La commande revient directement au broyage.
- **21 → 22, à droite.** Réceptivité : `Moteur bloqué` et `fin tempo 1`. Le moteur est toujours bloqué et la temporisation 1 est écoulée. L’étape 22 commande l’arrêt et lance la temporisation 2.
- **22 → 23.** La machine est à l’arrêt et la temporisation 2 de 3 s est terminée.
- **23 → 24.** Réceptivité imprimée sur DR4 : `fin tempo 3`. La marche arrière est déjà active à cette étape.
- **Sortie de 24.** Réceptivité à compléter sur DR4 : `1` (retour sans condition à la surveillance). La marche avant est rétablie (M3). La surveillance reprend.

**Actions à compléter.**

- **Étape 23.** Commander la marche arrière par `Broy_AR` (Q2). La temporisation 3 de **2,5 s** démarre à cette étape. La surveillance du bourrage en marche avant est alors inactive.
- **Étape 24.** Commander la marche avant par `Broy_AV` (Q1) et remettre M100 à 1, comme indiqué sur DR4. En quittant 23, l’ordre arrière cesse. Le broyeur s’arrête avant de repartir en avant. Sur le chemin direct, le broyage se poursuit sans inversion.

Le texte prévoit un arrêt après l’inversion sans en préciser la durée. DR4 ne fournit aucune temporisation supplémentaire entre 23 et 24. Les deux commandes de sens restent exclusives.

> [!METHODE]
> Tester le GRAFCET avec deux chronologies. Un blocage de 0,5 s fait suivre le chemin 21 → 24. Pour un blocage persistant, l’arrêt est demandé au terme des 0,8 s. Si l’arrêt est acquis à temps, l’arrière commence à 3,8 s et se termine à 6,3 s, hors délais mécaniques. Un nouvel obstacle en marche avant relance la surveillance.

### Q4.1.2

> [!INDICATION]
> Identifier ce que le compteur doit compter. Relire la condition d’apparition de `def_dnd` et observer la flèche placée devant ce signal à l’étape 200.

> [!INDICATION]
> Distinguer deux causes de remise à zéro. Une série peut être interrompue par la marche normale ou atteindre sa présélection. Pour la sortie de 202, prendre l’entrée dans cette étape comme origine des temps.

#### Solution

**Défaut comptabilisé.** Un premier échec de désarmement entraîne immédiatement un second essai au cours de la même tâche. Le signal `def_dnd` n’apparaît qu’après ce deuxième échec. À l’étape 200, son front montant déclenche l’incrémentation du compteur C1. Si le signal reste vrai pendant plusieurs cycles de l’automate, on a toujours compté un seul défaut.

DT8 donne une présélection de trois défauts. M100 vaut 1 en fonctionnement normal. Dans DR4, `/M100` désigne son complément. On appelle $X_{202}$ l’activité de l’étape 202 et $t_{202}$ le temps écoulé depuis son activation.

**Réceptivités de Gsd_dd.**

- **200 → 201.** `M100` et $\mathrm{C1}>0$. Une reprise normale interrompt la série après un ou deux défauts.
- **200 → 202.** `/M100` et $\mathrm{C1}\geq 3$. Le compteur atteint sa présélection sans retour à la normale.
- **202 → retour direct à 200.** Appui sur `Bp_debourrage` (i5) dans le délai, avec $t_{202}\leq 120\ \mathrm{s}$.
- **202 → 203.** L’échéance des 120 s à partir de $X_{202}$ est atteinte sans appui dans le délai.

En 201, la remise à zéro efface les défauts antérieurs. Le test de compteur non nul évite de parcourir sans cesse la boucle 200 → 201 → 200 en marche normale.

À l’entrée en **202**, l’automate allume le voyant « ORDRE DE DÉBOURRAGE » et remet immédiatement le compteur à zéro. Un appui au plus tard à l’échéance des deux minutes est pris en compte. Sans cet appui, **203 affecte 1 à « arrêt sur défaut désarmement »**. Les retours de 201 et de 203 vers 200 ont la réceptivité constante 1. Le retour à l’étape de surveillance ne supprime pas l’ordre d’arrêt mémorisé.

> [!PIEGE]
> Le compteur C1 de DT8 et le convertisseur C1 de DT6 ont le même repère. Le compteur reçoit des fronts de défaut de désarmement. Un dépassement de 54 A, à lui seul, ne constitue pas un tel front.

## 4.2 — Étude du circuit hydraulique

Le bouton à action maintenue commande la descente du presseur. DT9 représente la centrale et ses organes de distribution. On lit le mouvement du vérin en suivant l’huile depuis la pompe jusqu’aux chambres, puis au retour.

**Rappel de cours.** À section de piston donnée, le débit règle la vitesse et la pression détermine l’effort disponible. Sur un distributeur, chaque case représente une position. Les flèches indiquent les passages et les extrémités barrées indiquent des voies fermées.

### Q4.2.1

> [!INDICATION]
> Délimiter d’abord l’ensemble en pointillés au bas de DR5. Remonter la conduite de refoulement jusqu’au distributeur et repérer les composants qui se trouvent sur des dérivations.

> [!INDICATION]
> Comparer les deux symboles identiques près du vérin. Distinguer également le symbole qui fournit une information électrique de celui qui ouvre un passage d’huile vers le réservoir.

#### Solution

**Nomenclature à reporter sur DR5, page 24.**

1. **Vérin double effet à simple tige.** L’huile agit alternativement sur les deux faces du piston. La sortie de tige fait descendre le presseur et sa rentrée le relève.
2. **Limiteur de débit unidirectionnel réglable.** Un étrangleur règle le débit dans un sens. Un clapet anti-retour monté en parallèle laisse circuler l’huile librement dans l’autre sens. Les deux limiteurs permettent de régler séparément les vitesses du vérin.
3. **Pressostat réglable.** La pression de la conduite côté fond agit sur un contact électrique. Le changement d’état signale le franchissement du seuil réglé.
4. **Distributeur 4/3 à deux électroaimants et centrage par ressorts, centre tandem.** Il met une chambre sous pression et relie l’autre au retour. En inversant les voies, il inverse le mouvement. Au centre, il isole les chambres et met la pompe en communication avec le réservoir.
5. **Limiteur de pression réglable, ou soupape de décharge.** Lorsque la pression atteint le tarage, il dérive de l’huile vers le réservoir pour limiter la pression de refoulement.
6. **Prise de pression munie d’un clapet anti-retour.** Elle permet de raccorder un appareil de mesure sur la ligne de pression de la pompe. Le clapet ferme la prise lorsqu’elle est inutilisée.
7. **Groupe hydraulique avec réservoir, filtre d’aspiration, moteur et pompe.** Le moteur électrique de 1,5 kW entraîne la pompe. Celle-ci aspire l’huile filtrée dans le réservoir et fournit 8,4 L/min. Le réservoir collecte l’huile de retour.

Pour différencier le pressostat 3 du limiteur 5, suivre les liaisons. Le premier fournit un signal électrique. Le second possède une conduite de retour au réservoir.

> [!METHODE]
> Pour nommer un distributeur, compter les raccordements hydrauliques extérieurs, puis les cases. Ici on distingue la pression P, le retour T et les deux raccords A et B du vérin. Les trois cases correspondent à deux mouvements et à une position neutre.

### Q4.2.2

> [!INDICATION]
> Imaginer les deux électroaimants privés de tension. Repérer la case que les ressorts ramènent en face des quatre conduites.

> [!INDICATION]
> Lire séparément le chemin entre la pompe et le réservoir et les passages qui permettraient à l’huile de quitter les chambres du vérin.

#### Solution

La disparition de l’alimentation électrique supprime l’action des bobines EV1 et EV2. Les deux ressorts recentrent le tiroir du **distributeur 4**. La case centrale de DT9 montre deux dispositions simultanées.

- En bas, un passage en U relie P à T. La conduite de refoulement communique avec le réservoir.
- En haut, les voies A et B sont barrées. Aucune des deux chambres du vérin ne peut se vider par le distributeur.

Dans le modèle hydraulique sans fuite, **le vérin 1 s’immobilise à la position atteinte lors de la coupure**. Il n’y a pas de rentrée automatique de la tige. Les ressorts agissent sur le tiroir du distributeur.

> [!PIEGE]
> Le passage libre entre P et T ne renseigne pas à lui seul sur le mouvement de la charge. Ce sont les deux obturations du côté du vérin qui justifient le maintien théorique en position.

## Bilan

- **Statique.** Chaque brin fournit 8 kN verticalement pour 8,59 kN de traction. Le catalogue conduit à quatre élingues de 3 t.
- **Coupe.** Diviser la puissance par la vitesse angulaire donne le couple. Diviser le couple du couteau par son bras de levier donne 157 kN, soit une limite voisine de 3,20 mm pour la coupe de 49 mm.
- **Mesure.** Les 54 A correspondent à 1,23 fois le réglage thermique et à 9 V sur l’entrée IC. Le délai du thermique se lit en minutes.
- **Automatisme.** Après 0,8 s de blocage persistant viennent 3 s d’arrêt et 2,5 s d’inversion. L’appel opérateur dépend de trois défauts de désarmement consécutifs.
- **Hydraulique.** Les ressorts imposent la case centrale. Les deux chambres fermées expliquent l’immobilisation du presseur.

Pour réviser, refaire le tracé de DR1, placer le point de DR2 et parcourir DR4 avec deux défauts suivis d’un retour à la normale, puis avec trois défauts consécutifs. Le premier scénario doit effacer le compte. Seul le second doit appeler l’opérateur.
