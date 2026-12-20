# BTS Audiovisuel — e3 bts mav metiers du son — son corrige 2017 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0fbdae6a0757166061ec868372ea45d5ae7f8b9a#diff-1ef539fa716b6213c48de4e08e0d911303ea6ee3fadf2f6b3a0583ca4d78084b) |

## Présentation du sujet

L’épreuve U3 de physique et technologie des équipements et supports (MVPTESS) porte sur la fabrication et la diffusion d’un journal télévisé bilingue. Elle dure six heures, à raison de trois heures par partie sur deux copies séparées, et comporte 80 questions. Les repères imprimés figurent sous les titres de question.

La technologie traite de la prise de son d’un reportage, de la captation du plateau, du départ antenne et de la sonorisation. La physique étudie les écrans, l’éclairage et la salle d’écoute.

## Première partie — Technologie des équipements et supports

## 1. Reportage : prise de son multicanale d’un décollage de fusée

### Q1

*Repère du sujet 1.1*

#### Solution

L’annexe 1 donne **120 dB SPL** comme niveau maximal de pression acoustique, spécifié pour **1 % de distorsion harmonique totale**.

### Q2

*Repère du sujet 1.2*

#### Solution

Dans le modèle en champ libre avec propagation sphérique, la pression efficace décroît en $1/r$. Le niveau à la distance $r$ est donc

$$
L_p(r)=192\,\mathrm{dB\ SPL}-20\log_{10}\!\left(\frac{r}{1\,\mathrm m}\right)\,\mathrm{dB}
$$

À la limite admissible, la baisse est de 72 dB. La distance minimale selon le modèle vaut

$$
r_{\min}=(1\,\mathrm m)\,10^{72/20}
$$

$$
\boxed{r_{\min}\simeq3{,}98\,\mathrm{km}}
$$

### Q3

*Repère du sujet 1.3*

#### Solution

Pour la distance d’installation de 5 000 m et une célérité de 340 m/s, le temps de propagation est

$$
t=\frac{d}{c}
$$

$$
\boxed{t\simeq14{,}7\,\mathrm s}
$$

### Q4

*Repère du sujet 1.4*

#### Solution

Il faut **avancer la piste son d’environ 14,7 s**, puis ajuster le décalage au montage pour faire coïncider le transitoire d’allumage et la première image de la mise à feu.

### Q5

*Repère du sujet 1.5*

#### Solution

La sortie du WMS-5 a une impédance de **120 Ω** (annexe 1) et l’entrée micro XLR de la 633 présente **4 kΩ** (annexe 4).

$$
\frac{Z_{\mathrm{in}}}{Z_{\mathrm{s}}}\simeq33{,}3
$$

L’entrée charge peu le microphone. **L’adaptation en tension est satisfaisante** et l’impédance de sortie (120 Ω) reste très inférieure aux 600 Ω pour lesquels l’entrée micro est conçue (annexe 4).

### Q6

*Repère du sujet 1.6*

#### Solution

Pour le vidéogramme, on choisit **48 kHz**. Cette fréquence usuelle en vidéo permet les dix pistes demandées ensuite. Aux fréquences de 96 ou 192 kHz, l’annexe 3 indique une limite de six pistes.

### Q7

*Repère du sujet 1.7*

#### Solution

On enregistre **cinq canaux** pour le WMS-5, avant gauche, avant droite, centre, arrière gauche et arrière droite. Le schéma de l’annexe 2 les repère L, R, C, LS et RS.

### Q8

*Repère du sujet 1.8*

#### Solution

Pour dix pistes PCM de 24 bits à 48 kHz, le débit utile est

$$
D=Nbf_e
$$

$$
D=11\,520\,000\,\mathrm{bit/s}
$$

La capacité décimale de 1 Go correspond à $8\times10^9$ bits. En négligeant les en-têtes et le formatage,

$$
t_{\max}=\frac{C}{D}
$$

$$
\boxed{t_{\max}\simeq694{,}4\,\mathrm s}
$$

Cela représente environ **11 min 34 s**.

### Q9

*Repère du sujet 1.9*

#### Solution

Avec $p_0=20\,\mu\mathrm{Pa}$, la pression efficace pour 120 dB SPL est

$$
p=p_0\,10^{L_p/20}
$$

$$
p=20\,\mathrm{Pa}
$$

La sensibilité vaut 44,7 mV/Pa. La tension efficace en sortie du microphone est

$$
U_{\mathrm s}=Sp
$$

$$
\boxed{U_{\mathrm s}=0{,}894\,\mathrm V}
$$

Cela donne environ **+1,24 dBu**. L’entrée micro accepte au plus 0 dBu, soit 0,775 V efficaces. **Elle risque donc de saturer**. Un atténuateur compatible avec l’alimentation fantôme, dimensionné avec une marge, ramène le signal dans la plage admise. On peut aussi utiliser une alimentation fantôme externe et une entrée au niveau ligne approprié.

### Q10

*Repère du sujet 1.10*

#### Solution

Le WMS-5 utilise des **capsules à condensateur polarisées en continu**. La membrane mobile fait varier la capacité, d’où une **transduction électrostatique**. L’annexe 1 indique une alimentation fantôme de 48 V (tolérance ±4 V).

### Q11

*Repère du sujet 1.11*

#### Solution

Il faut **protéger le microphone de la pluie et de la condensation**, l’acclimater avant de le mettre en service et le ranger au sec, par exemple dans une boîte avec dessiccateur. Pour la prise, on emploie une protection extérieure compatible avec le microphone et on garde les connecteurs secs.

### Q12

*Repère du sujet 1.12*

#### Solution

Les trois canaux frontaux et les deux canaux d’ambiance sont destinés à **l’écoute multicanale 5.0**. Ils peuvent former les cinq canaux principaux d’un mixage 5.1 une fois le LFE ajouté séparément.

### Q13

*Repère du sujet 1.13*

#### Solution

Un couple MS (*Mid-Side*) associe deux capsules coïncidentes. La capsule médiane M, ici cardioïde, vise l’avant. La capsule latérale S est bidirectionnelle, axe à 90° de M. Pour une polarité positive à gauche, on obtient les deux relations suivantes.

$$
L=M+kS
$$

$$
R=M-kS
$$

La sommation mono redonne $2M$ et le coefficient $k$ permet d’ajuster la largeur stéréo au mixage. La coïncidence donne une image précise construite surtout par différences de niveau. **Avantages** : compatibilité mono, localisation précise et largeur réglable au mixage. **Inconvénients** : peu d’indices temporels de largeur et d’ambiance, donc peu d’effet de salle, et rendu des graves limité.

### Q14

*Repère du sujet 1.14*

#### Solution

On note $M'$ le cardioïde orienté vers l’arrière. Avec $S$ positif à gauche du dispositif et à normalisation près, le schéma de l’annexe 2 donne

$$
L=M+S
$$

$$
R=M-S
$$

$$
C=M
$$

$$
L_{\mathrm S}=M'+S
$$

$$
R_{\mathrm S}=M'-S
$$

### Q15

*Repère du sujet 1.15*

#### Solution

**Avantage** : le matriçage livre **cinq canaux directement prêts à enregistrer et à diffuser**. **Inconvénients** : il occupe cinq pistes au lieu des trois signaux de capsules, et la part latérale ne s’ajuste plus directement au mixage. Pour retrouver la liberté d’ajuster séparément la part latérale au mixage, on dématrice les sorties, en tenant compte des gains. Avec les gains de Q14, on peut récupérer $M$ par le centre, puis

$$
S=\frac{L-R}{2}
$$

$$
M'=\frac{L_{\mathrm S}+R_{\mathrm S}}{2}
$$

### Q16

*Repère du sujet 1.16*

#### Solution

**LFE** signifie *Low-Frequency Effects*. C’est le canal d’effets de basses fréquences du mixage, le « .1 » du 5.1. Dans le sujet, le contenu destiné à cette voie est limité à 85 Hz.

### Q17

*Repère du sujet 1.17*

#### Solution

L’annexe 1 annonce une réponse du WMS-5 à partir de **50 Hz**. **Oui, la bande commune de 50 à 85 Hz peut alimenter le LFE**. La fiche ne garantit pas de captation exploitable en dessous de 50 Hz.

### Q18

*Repère du sujet 1.18*

#### Solution

On somme, avec des gains adaptés et une marge de niveau, les canaux retenus pour les effets de grave. On fait ensuite passer ce mélange dans un **filtre passe-bas à 85 Hz** et on l’affecte à la voie LFE.

### Q19

*Repère du sujet 1.19*

#### Solution

Un repli stéréo possible conserve la gauche et la droite frontales, répartit la voie centrale à parts égales et réinjecte chaque ambiance dans le côté correspondant. Par exemple, avec $a=b=1/\sqrt2$ et en laissant de côté le LFE, on obtient les deux sorties suivantes.

$$
L_{\mathrm{st}}=L+aC+bL_{\mathrm S}
$$

$$
R_{\mathrm{st}}=R+aC+bR_{\mathrm S}
$$

On ajuste le gain général selon la marge disponible.

### Q20

*Repère du sujet 1.20*

#### Solution

**Non, par phasage** : sous l’hypothèse de capsules coïncidentes, la sommation n’introduit **aucun filtrage en peigne dû à un délai inter-capsules**. Les contributions directes captées au même point arrivent simultanément. Selon le mixage, la modification des poids des voies et de leur équilibre spectral peut toutefois changer le timbre perçu.

## 2. Plateau : captation microphonique

### Q21

*Repère du sujet 2.1*

#### Solution

Les diagrammes polaires de l’annexe 5 sont proches du cercle, avec quelques écarts dans l’aigu. La sensibilité dépend peu de l’angle d’arrivée. Le COS11 est **omnidirectionnel**.

### Q22

*Repère du sujet 2.2*

#### Solution

L’absence de resserrement marqué du diagramme dans l’aigu traduit des **dimensions de capsule faibles devant les longueurs d’onde** sur l’essentiel de la plage. Ce microphone miniature se fixe près du col. C’est un **micro-cravate**.

### Q23

*Repère du sujet 2.3*

#### Solution

La courbe d’amplitude présente son maximum **aux environs de 6 kHz**, dans une bosse assez large de l’aigu. Cette zone porte notamment les **consonnes sifflantes**, par exemple [s] et [z].

### Q24

*Repère du sujet 2.4*

#### Solution

Pour 6 kHz et une célérité de 340 m/s,

$$
\lambda=\frac{c}{f}
$$

$$
\boxed{\lambda\simeq5{,}7\,\mathrm{cm}}
$$

Un vêtement léger et peu absorbant est mince devant cette longueur d’onde. **On attend une faible altération de l’intelligibilité**, à condition que le tissu laisse suffisamment passer les aigus et ne frotte pas contre le microphone.

### Q25

*Repère du sujet 2.5*

#### Solution

**Le COS11 convient à la prise de parole** sur un plateau d’acoustique maîtrisée. Placé près de la bouche, il favorise le son direct. Son caractère omnidirectionnel limite les variations de niveau et de timbre avec l’orientation, et sa réponse dans l’aigu préserve les consonnes. La proximité aide aussi à limiter la part des bruits de plateau captés.

### Q26

*Repère du sujet 2.6*

#### Solution

La bande s’étend sur $862-470$, soit 392 MHz, répartis entre $69-21+1$, soit 49 canaux. La largeur d’un canal est

$$
B=\frac{392\,\mathrm{MHz}}{49}
$$

$$
\boxed{B=8\,\mathrm{MHz}}
$$

### Q27

*Repère du sujet 2.7*

#### Solution

Le canal 1 de la banque 6 est à **608,000 MHz**. Cette fréquence se trouve dans le canal TV 38, qui s’étend de 606 à 614 MHz. Le relevé d’occupation de Strasbourg de l’annexe 6 montre ce canal libre. **Le choix est possible dans la situation de l’épreuve.**

## 3. Plateau : traitement et départs audios

### Q28

*Repère du sujet 3.1*

#### Solution

Le multiplexeur insère les données audio des huit flux AES3 dans les espaces de données auxiliaires de la liaison HD-SDI. **La sortie transporte la vidéo et le son dans le même flux SDI**. Le son ainsi transporté est dit embarqué (*embedded*).

### Q29

*Repère du sujet 3.2*

#### Solution

Une trame AES3 comporte deux sous-trames de 32 bits et 24 bits audio utiles par sous-trame. Pour une fréquence d’échantillonnage de 48 kHz, les débits de trame et de données audio sont respectivement

$$
D_{\mathrm{brut}}=2\times32f_e
$$

$$
\boxed{D_{\mathrm{brut}}=3{,}072\,\mathrm{Mbit/s}}
$$

$$
D_{\mathrm{net}}=2\times24f_e
$$

$$
\boxed{D_{\mathrm{net}}=2{,}304\,\mathrm{Mbit/s}}
$$

### Q30

*Repère du sujet 3.3*

#### Solution

Le bloc MIXER MAIN décode le flux Dolby E français en quatre paires AES : gauche/droite, centre/LFE, ambiances gauche/droite et une paire AD. On lit donc **huit canaux pour ce flux**, dont six pour le 5.1 et deux pour l’audiodescription.

### Q31

*Repère du sujet 3.4*

#### Solution

À durée et paramètres PCM comparables, le flux Dolby E de huit voies occupe le support équivalent à deux voies PCM. Le rapport de réduction du débit est

$$
r=\frac{8}{2}
$$

On obtient **un rapport de 4 pour 1**.

### Q32

*Repère du sujet 3.5*

#### Solution

Un groupe contient 22 échantillons de luminance et 11 échantillons pour chacune des deux composantes de différence de couleur. En 1080/50i, les dimensions temporelles complètes sont de 2 640 périodes par ligne et 1 125 lignes par image, avec 25 images complètes par seconde. La luminance est donc échantillonnée à 74,25 MHz. Dans la notation 22:11:11, l’unité vaut le vingt-deuxième de cette cadence, soit 3,375 MHz. Avec des mots de 10 bits,

$$
D_{\mathrm{HD\text{-}SDI}}=(22+11+11)\times10\times3{,}375\times10^6\,\mathrm{bit/s}
$$

$$
\boxed{D_{\mathrm{HD\text{-}SDI}}=1{,}485\,\mathrm{Gbit/s}}
$$

### Q33

*Repère du sujet 3.6*

#### Solution

Le format 1080/50i délivre 50 trames entrelacées par seconde, soit 25 images complètes par seconde. Sur la zone active, il y a un échantillon de luminance par pixel et un demi-échantillon par pixel pour chacune des deux chrominances.

$$
D_{\text{vidéo}}=1920\times1080\times25\times\left(1+\tfrac12+\tfrac12\right)\times10\,\mathrm{bit/s}
$$

$$
\boxed{D_{\text{vidéo}}=1{,}0368\,\mathrm{Gbit/s}}
$$

L’écart avec le débit de liaison est de **448,2 Mbit/s**. Il correspond aux intervalles hors image active, qui accueillent notamment la synchronisation et des données auxiliaires telles que l’audio.

### Q34

*Repère du sujet 3.7*

#### Solution

Le synoptique comporte **huit emplacements AES3**, dont l’un est marqué « Spare ». Le débit net total correspondant à ces huit emplacements est

$$
D_{\mathrm{audio,net}}=8D_{\mathrm{net,AES3}}
$$

$$
\boxed{D_{\mathrm{audio,net}}=18{,}432\,\mathrm{Mbit/s}}
$$

### Q35

*Repère du sujet 3.8*

#### Solution

L’entrée du MIXER MAIN montre quatre paires PCM, trois flux Dolby E (FR, VO et GE) et un emplacement de réserve. En comptant deux voies par paire PCM, huit par flux Dolby E au maximum et deux pour la réserve utilisée en PCM, le calcul donne 34 voies.

$$
N_{\text{capacité}}=4\times2+3\times8+2
$$

**Les 34 canaux constituent une capacité selon cette convention.** Les voies de programme documentées sont huit en PCM, huit dans le Dolby E FR et six dans le Dolby E VO. Le synoptique donne donc **22 voies identifiables, auxquelles s’ajoutent les voies du Dolby E GE dont le détail manque**. La réserve seule n’atteste aucun canal de programme.

### Q36

*Repère du sujet 3.9*

#### Solution

En PCM linéaire, les huit flux AES3 offrent au plus **16 voies**, à raison de deux par flux. Ce nombre est inférieur aux 22 voies déjà identifiables dans le synoptique. **L’entrée ne suffit donc pas à elle seule pour transmettre toutes les voies en LPCM.** Le Dolby E permet de les transporter sous forme codée dans le nombre de paires disponible.

### Q37

*Repère du sujet 3.10*

#### Solution

L’AERO AIR réalise notamment la **réduction de bruit multibande**, l’égalisation paramétrique, le contrôle automatique de gain global et par bande et la **limitation de crête par anticipation**. Il peut aussi produire un 5.1 à partir d’une stéréo, fournir une réduction stéréo de contrôle en Lt/Rt ou Lo/Ro et traiter une source locale pour l’ajouter en voix hors champ ou la substituer au programme.

### Q38

*Repère du sujet 3.11*

#### Solution

La figure 2C de l’annexe 12 fixe un maximum de **−3 dBTP** pour les crêtes vraies. La figure 2B définit la sonie à court terme (*short term*) sur 3 s. Pour le dialogue d’un programme long, comme le JT, l’excursion est de ±7 LU autour de −23 LUFS, soit **de −30 à −16 LUFS**. Pour un programme court, l’excursion est limitée à +3 LU, soit **−20 LUFS au maximum**.

## 4. Sonorisation et sécurité électrique

### Q39

*Repère du sujet 4.1*

#### Solution

Les quatre enceintes PS8 ont une impédance nominale de 8 Ω chacune, avec une puissance d’amplification conseillée de 200 à 500 W. Sous 8 Ω en mode non ponté, le NXAMP 4×1 offre quatre voies de 600 W et le 4×4 quatre voies de 1 900 W. **Le 4×1 suffit**. On utilise le réglage de protection des PS8 et une limitation adaptée à leur puissance.

### Q40

*Repère du sujet 4.2*

#### Solution

Dans cette configuration du 4×4, une voie débite 4 000 W sur 2 Ω. Pour une charge résistive,

$$
U_{\mathrm{eff}}=\sqrt{PR}
$$

$$
U_{\mathrm{eff}}=\sqrt{4\,000\times2}\,\mathrm V
$$

$$
\boxed{U_{\mathrm{eff}}\simeq89{,}4\,\mathrm V}
$$

### Q41

*Repère du sujet 4.3*

#### Solution

**Le contact direct présente un danger** dans le cas étudié. La sortie peut atteindre 89,4 V efficaces, au-dessus du seuil de 50 V alternatifs en milieu sec retenu dans l’énoncé.

### Q42

*Repère du sujet 4.4*

#### Solution

On utilise des **connecteurs haut-parleur speakON à contacts protégés et verrouillage**. L’enceinte PS8 présente des embases NL4MP à quatre pôles dans l’annexe 10.

## Deuxième partie — Physique

## 1. Étude des écrans de diffusion et de l’éclairage du plateau

## 1.1. Étude du réglage colorimétrique

### Q43

*Repère du sujet 1.1.1*

#### Solution

**D65** est un illuminant normalisé représentatif de la lumière du jour. Sa **température de couleur proximale est d’environ 6 504 K**, usuellement arrondie à 6 500 K. Cette température se rapporte au corps noir de chromaticité voisine.

### Q44

*Repère du sujet 1.1.2*

#### Solution

Le signal de luminance est

$$
E_Y=0{,}2126E_R+0{,}7152E_G+0{,}0722E_B
$$

Les coefficients sont positifs et leur somme vaut 1. Comme chaque commande est au plus égale à 1, la luminance normalisée ne peut atteindre 1 que si les trois commandes valent 1. Ainsi,

$$
\boxed{(E_{R1},E_{G1},E_{B1})=(1,1,1)}
$$

### Q45

*Repère du sujet 1.1.3*

#### Solution

Pour les trois commandes égales à 1,

$$
D=0{,}6442+1{,}192+1{,}2033
$$

Le dénominateur vaut 3,0395, tandis que les numérateurs de $x$ et $y$ valent respectivement 0,9504 et 1.

$$
x=\frac{0{,}9504}{3{,}0395}
$$

$$
y=\frac{1}{3{,}0395}
$$

On retrouve **$x\simeq0{,}3127$ et $y\simeq0{,}3290$**, à la précision des coefficients.

### Q46

*Repère du sujet 1.1.4*

#### Solution

Sur le DR1, placer $x$ en abscisse et $y$ en ordonnée.

| Point | $x$ | $y$ |
|---|---:|---:|
| R | 0,640 | 0,330 |
| G | 0,300 | 0,600 |
| B | 0,150 | 0,060 |
| D65 | 0,3127 | 0,3290 |
| M | 0,425 | 0,400 |
| E | 1/3 | 1/3 |

Depuis E, D65 est légèrement à gauche et en dessous, vers le **bleu-cyan**. M est nettement à droite et au-dessus, vers le **jaune-orangé**. Le blanc M à 3 200 K paraît plus chaud.

## 1.2. Emplacement des projecteurs d’éclairage

### Q47

*Repère du sujet 1.2.1*

#### Solution

Sur le DR2, les bords du miroir sont à 0,40 m et 2,50 m de haut. On place $C'$ à 1,60 m de haut, 7 m derrière l’écran, symétrique de C. On trace les droites de $C'$ vers les deux bords et on les prolonge du côté du plateau. Ces prolongements sont les deux rayons incidents extrêmes. Depuis les bords, les rayons réfléchis rejoignent C. On hachure entre les prolongements du côté du plateau, au-dessus du sol.

À l’aplomb de P, situé à $3{,}50+1{,}80$, soit 5,30 m de l’écran, la limite haute du secteur a pour hauteur

$$
z_{\mathrm{haut}}=2{,}50+\frac{2{,}50-1{,}60}{7}\times5{,}30
$$

$$
z_{\mathrm{haut}}\simeq3{,}18\,\mathrm m
$$

Le projecteur, à 4 m, est **au-dessus du champ réfléchi**.

### Q48

*Repère du sujet 1.2.2*

#### Solution

L’image virtuelle $P'$ du projecteur est à 4 m de haut, 5,30 m derrière l’écran. Sur le DR2, on trace $CP'$ et le prolongement vertical du miroir. Leur intersection, située à une distance horizontale de 7 m de C, a pour hauteur

$$
z=1{,}60+(4-1{,}60)\frac{7}{7+5{,}30}
$$

$$
\boxed{z\simeq2{,}97\,\mathrm m}
$$

Le point de réflexion requis se situe environ 47 cm au-dessus du bord supérieur. **Le reflet de P ne peut donc pas atteindre C par l’écran.**

## 2. Étude de la télécommande des projecteurs du plateau TV

## 2.1. Étude du protocole DMX-512A

### Q49

*Repère du sujet 2.1.1*

#### Solution

Le nombre de codes différents sur $n$ bits est $2^n$. Le mode 1 offre **256 codes sur 8 bits**, de 0 à 255 inclus.

### Q50

*Repère du sujet 2.1.2*

#### Solution

Dans le mot binaire 1000 0000, seul le bit de poids $2^7$ est à 1. La valeur décimale est **128**. En supposant une commande linéaire entre les codes extrêmes 0 et 255 pour 0 et 1 000 lx,

$$
E(k)=E_{\max}\frac{k}{255}
$$

$$
\boxed{E(128)\simeq502\,\mathrm{lx}}
$$

### Q51

*Repère du sujet 2.1.3*

#### Solution

Le pourcentage de pleine échelle est

$$
p=\frac{128}{255}\times100\,\%
$$

On obtient **environ 50,2 %**, soit **environ 500 lx**, avec un écart de 2 lx dans le modèle linéaire. La valeur exacte de 500 lx se situerait entre les codes 127 et 128.

### Q52

*Repère du sujet 2.1.4*

#### Solution

Deux octets donnent 16 bits. Le mode 2 offre **65 536 codes**, de 0 à 65 535 inclus.

### Q53

*Repère du sujet 2.1.5*

#### Solution

Pour la commande linéaire, le changement du bit de poids faible fait varier le code d’une unité. Les $2^n$ codes délimitent $2^n-1$ intervalles. Le quantum d’éclairement vaut

$$
q_n=\frac{E_{\max}-E_{\min}}{2^n-1}
$$

$$
\boxed{q_1\simeq3{,}92\,\mathrm{lx}}
$$

$$
\boxed{q_2\simeq0{,}0153\,\mathrm{lx}}
$$

### Q54

*Repère du sujet 2.1.6*

#### Solution

Autour de 500 lx, le seuil de perception indiqué vaut

$$
\Delta E_{\mathrm{seuil}}=0{,}05\times500\,\mathrm{lx}
$$

Il vaut **25 lx**. Les pas de 3,92 lx et de 0,0153 lx sont tous deux en dessous. **Le mode 8 bits suffit pour ce réglage autour de 500 lx.**

### Q55

*Repère du sujet 2.1.7*

#### Solution

La durée d’un bit en NRZ est $T_b=4\,\mu\mathrm s$. Le débit est

$$
D_b=\frac{1}{T_b}
$$

$$
\boxed{D_b=250\,\mathrm{kbit/s}}
$$

### Q56

*Repère du sujet 2.1.8*

#### Solution

Un caractère de canal comprend un bit de départ, huit bits de données et deux bits d’arrêt.

$$
T_{\mathrm{trame}}=(1+8+2)T_b
$$

$$
\boxed{T_{\mathrm{trame}}=44\,\mu\mathrm s}
$$

### Q57

*Repère du sujet 2.1.9*

#### Solution

Le paquet commence par un *break* de 22 bits, une fin de *break* de 2 bits et la trame 0 de 11 bits. Il contient ensuite les 512 trames de 11 bits des circuits.

$$
T_{\mathrm{paquet}}=(22+2)T_b+(1+512)T_{\mathrm{trame}}
$$

Avec l’en-tête de 140 µs et les 512 trames de données de 22 528 µs au total,

$$
\boxed{T_{\mathrm{paquet}}=22{,}668\,\mathrm{ms}}
$$

### Q58

*Repère du sujet 2.1.10*

#### Solution

Chaque circuit reçoit une valeur par paquet. La fréquence de rafraîchissement vaut

$$
f_r=\frac{1}{T_{\mathrm{paquet}}}
$$

$$
\boxed{f_r\simeq44{,}1\,\mathrm{Hz}}
$$

### Q59

*Repère du sujet 2.1.11*

#### Solution

Pour la suite, l’énoncé fixe $f_r$ à 44 Hz. Pendant une seconde, avec le code 0 comme état de départ, il y a **44 paliers nouveaux**, chacun de durée voisine de 22,7 ms.

### Q60

*Repère du sujet 2.1.12*

#### Solution

En mode 8 bits, le code idéal au rang $j$ est $255j/44$. On l’arrondit à l’entier le plus proche.

| Rang | Code idéal | Code transmis |
|---:|---:|---:|
| 1 | 5,795 | **6** |
| 2 | 11,591 | **12** |
| 3 | 17,386 | **17** |

Le rang 44 donne le code 255. Si la rampe est réalisée en 16 bits, le même calcul avec le maximum 65 535 donne les codes **1 489, 2 979 et 4 468**.

### Q61

*Repère du sujet 2.1.13*

#### Solution

Une rampe linéaire partage le plein éclairement en 44 marches idéales.

$$
p_{\mathrm{pas}}=\frac{100\,\%}{44}
$$

Chaque marche représente **2,27 % de la pleine échelle**, soit environ 2 %. Les marches réelles de 5 ou 6 codes en 8 bits représentent environ 1,96 % ou 2,35 % de cette pleine échelle.

### Q62

*Repère du sujet 2.1.14*

#### Solution

Avec la comparaison à pleine échelle retenue dans l’exercice, le pas d’environ 2,27 % est inférieur à 5 %. **La montée paraît continue selon ce critère.** Autour de 500 lx, le plus grand pas réel de six codes vaut environ 23,5 lx et reste inférieur au seuil de 25 lx. Si le seuil est défini par rapport au palier précédent, le rapport varie pendant la rampe et ce raisonnement ne garantit pas une montée imperceptible près du noir.

## 3. Étude acoustique de la salle d’écoute

### Q63

*Repère du sujet 3.1*

#### Solution

Le **5** désigne les cinq canaux principaux, gauche, centre, droite, ambiance gauche et ambiance droite. Le **.1** désigne le canal LFE, reproduit par le caisson dans cette installation. Les calculs demandés portent sur les cinq enceintes principales.

### Q64

*Repère du sujet 3.2*

#### Solution

La référence de 0 dBu est une **tension efficace de 0,775 V**. Le niveau de tension correspondant à $U_{\mathrm{eff}}$ est

$$
L_U=20\log_{10}\!\left(\frac{U_{\mathrm{eff}}}{0{,}775\,\mathrm V}\right)\,\mathrm{dBu}
$$

### Q65

*Repère du sujet 3.3*

#### Solution

L’annexe 16 indique qu’une entrée de −6 dBu donne **100 dB SPL à 1 m** pour le réglage de référence de l’enceinte.

### Q66

*Repère du sujet 3.4*

#### Solution

Le niveau d’entrée augmente de

$$
\Delta L_U=4-(-6)
$$

soit 10 dB. À distance et réglage inchangés, le régime linéaire supposé dans l’exercice donne la même hausse en niveau de pression acoustique.

$$
N'(1)=(100+10)\,\mathrm{dB\ SPL}
$$

On vérifie **110 dB SPL à 1 m**.

### Q67

*Repère du sujet 3.5*

#### Solution

On veut ramener le niveau individuel à 1 m de 110 à 86 dB SPL. L’atténuation à régler est

$$
N_a=(110-86)\,\mathrm{dB}
$$

$$
\boxed{N_a=24\,\mathrm{dB}}
$$

La variation du gain est **−24 dB** pour chaque enceinte.

### Q68

*Repère du sujet 3.6*

#### Solution

Les deux commutateurs fournissent des atténuations de 10 et 20 dB. Le réglage rotatif ajoute jusqu’à 12 dB d’atténuation. L’atténuation maximale est

$$
A_{\max}=(10+20+12)\,\mathrm{dB}
$$

$$
\boxed{A_{\max}=42\,\mathrm{dB}}
$$

**24 dB sont réalisables** en sélectionnant la base de 20 dB et en ajustant les 4 dB restants au rotatif.

### Q69

*Repère du sujet 3.7*

#### Solution

Sur chaque enceinte, on place le **commutateur 6 (−10 dB) sur OFF**, le **commutateur 7 (−20 dB) sur ON** et l’**ajustable sur −4 dB**. Les deux réglages actifs donnent un gain de −24 dB.

### Q70

*Repère du sujet 3.8*

#### Solution

Sur le DR3, tracer les points suivants et les relier dans l’ordre des fréquences. Mettre la fréquence en abscisse logarithmique et le temps de réverbération en ordonnée, en secondes.

| Fréquence (Hz) | 125 | 250 | 500 | 1 000 | 2 000 | 4 000 |
|---|---:|---:|---:|---:|---:|---:|
| $TR_{60}$ avant correction (s) | **0,60** | **0,38** | **0,35** | **0,32** | **0,30** | **0,30** |

La courbe descend rapidement sur les deux premières bandes et se stabilise vers 0,30 s.

### Q71

*Repère du sujet 3.9*

#### Solution

Le **temps de réverbération $TR_{60}$** est la durée nécessaire pour que le niveau acoustique de la salle **baisse de 60 dB** après l’arrêt de la source en régime établi.

### Q72

*Repère du sujet 3.10*

#### Solution

On utilise le tracé demandé en 3.8. La limite haute vaut 0,391 s à 125 Hz et 0,368 s à partir de 250 Hz. Les points à **125 et 250 Hz** dépassent ces limites, alors que le point à 500 Hz est en dessous. **Le problème se situe dans le grave, jusqu’aux environs de 300 Hz d’après le tracé**, avec une limite dépendante de la liaison des points.

### Q73

*Repère du sujet 3.11*

#### Solution

Les **fréquences propres** sont les fréquences auxquelles la salle peut entretenir des modes de vibration acoustique déterminés par sa géométrie et ses conditions aux parois. Un signal qui excite un de ces modes peut produire une résonance, avec des zones de pression forte et faible.

### Q74

*Repère du sujet 3.12*

#### Solution

Le plafond incliné est **non parallèle au sol**. La hauteur varie avec la position. Le modèle de deux parois parallèles ne fournit donc pas de série de modes axiaux purement verticaux à partir d’une hauteur unique.

### Q75

*Repère du sujet 3.13*

#### Solution

Sur une dimension $d$, le mode axial d’ordre $k$ a pour fréquence

$$
f_k=\frac{kc}{2d}
$$

Pour le mode longitudinal d’ordre 5, $d$ vaut 6,3 m.

$$
f_{5,0,0}=\frac{5\times340}{2\times6{,}3}\,\mathrm{Hz}
$$

$$
\boxed{f_{5,0,0}\simeq135\,\mathrm{Hz}}
$$

Pour le mode transversal d’ordre 4, $d$ vaut 4,6 m.

$$
f_{0,4,0}=\frac{4\times340}{2\times4{,}6}\,\mathrm{Hz}
$$

$$
\boxed{f_{0,4,0}\simeq148\,\mathrm{Hz}}
$$

### Q76

*Repère du sujet 3.14*

#### Solution

Plusieurs modes horizontaux, dont ceux à **135 et 148 Hz**, se trouvent dans la zone où le temps de réverbération est trop élevé. Leur faible amortissement prolonge leur décroissance et peut faire ressortir certaines notes du grave. Le traitement vise à rendre ces bandes plus absorbantes.

### Q77

*Repère du sujet 3.15*

#### Solution

À 125 Hz, on calcule l’aire équivalente d’une paroi par le produit de sa surface $S_i$ et de son coefficient d’absorption $\alpha_i$. On ajoute les aires $A_j$ des autres éléments, déjà données par groupe dans le tableau 2.

$$
A=\sum_i\alpha_i S_i+\sum_j A_j
$$

| Contribution | Aire équivalente (m²) |
|---|---:|
| Sol | 4,350 |
| Plafond | 2,610 |
| Vitre | 0,135 |
| Mur de façade | 0,535 |
| Porte | 0,180 |
| Mur côté porte | 0,825 |
| Mur face à la porte traité | 8,601 |
| Mur du fond traité | 5,311 |
| Personnes | 0,500 |
| Sièges | 0,280 |
| Mobilier | 3,000 |
| Pièges à basses | 8,650 |

$$
\boxed{A=34{,}977\,\mathrm{m}^2}
$$

L’aire équivalente est d’environ **35 m²**.

### Q78

*Repère du sujet 3.16*

#### Solution

Avec $V$ en mètres cubes et $A$ en mètres carrés, la formule de Sabine donne

$$
TR_{60}=0{,}16\frac{V}{A}
$$

$$
TR_{60}=0{,}16\frac{84}{35}\,\mathrm s
$$

$$
\boxed{TR_{60}\simeq0{,}38\,\mathrm s}
$$

### Q79

*Repère du sujet 3.17*

#### Solution

Sur le DR3, placer les points ci-dessous et les relier dans l’ordre des fréquences, sur les mêmes axes que pour la courbe avant correction.

| Fréquence (Hz) | 125 | 250 | 500 | 1 000 | 2 000 | 4 000 |
|---|---:|---:|---:|---:|---:|---:|
| $TR_{60}$ après correction (s) | **0,38** | **0,31** | **0,30** | **0,33** | **0,33** | **0,34** |

La baisse est la plus nette à 125 Hz, où le temps passe de **0,60 s à 0,38 s**.

### Q80

*Repère du sujet 3.18*

#### Solution

À 125 Hz, le temps optimal est de 0,34 s. L’intervalle à ±15 % est **de 0,289 s à 0,391 s** et le résultat est de 0,38 s. Aux autres fréquences du tableau, la cible de 0,32 s donne **de 0,272 s à 0,368 s**. Les cinq résultats correspondants vont de 0,30 s à 0,34 s. **La correction est efficace au regard du temps de réverbération des six bandes étudiées.**

## Bilan

Le reportage peut être capté en double MS sous réserve de la marge d’entrée et du recalage au montage. Le départ antenne embarque l’audio dans le HD-SDI et le Dolby E augmente le nombre de voies transportées. Sur le plateau, le projecteur reste hors du champ réfléchi et la commande 8 bits convient autour de 500 lx. La correction acoustique ramène les six bandes étudiées dans la tolérance de réverbération.
