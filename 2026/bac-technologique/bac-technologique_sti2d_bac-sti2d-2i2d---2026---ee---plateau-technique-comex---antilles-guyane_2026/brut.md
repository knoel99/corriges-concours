# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - EE - Plateau technique COMEX - Antilles Guyane 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6197ca22477e1d16cd482b29f03c870210690e2d#diff-f2a205330ca968a341df73aecfac020eed1d525fd0dae365b950b07f2be57432) |

## Présentation du sujet

L’épreuve du 17 juin 2026 porte sur le plateau technique de la Compagnie Maritime d’Expertises (COMEX) à Marseille. Elle dure 3 h 30 et comporte deux parties indépendantes.

- **Partie commune, 14 points, 2 h 30 conseillées.** Les 26 questions traitent de la valorisation de l’eau des petits bassins, de la vidéo à haute vitesse, du pont roulant et du dimensionnement des radiers.
- **Enseignement spécifique Énergies et environnement, 6 points, 1 h conseillée.** Les 12 questions traitent du choix du moteur de levage et de l’éclairage du caisson hyperbare CX1800.

Les parties se traitent sur des copies séparées. Le DR1 et le DR2 sont à rendre avec la copie.

## Partie 1 — Quelle est la meilleure solution pour valoriser l’eau des petits bassins ?

### Q1.1

#### Solution

D’après le DT1, la base mesure $8\ \mathrm{m}$ par $4\ \mathrm{m}$. La hauteur d’eau est de $3{,}75\ \mathrm{m}$.

$$
V=L\ell h
$$

$$
V=8\times4\times3{,}75\ \mathrm{m^3}
$$

**Le volume d’eau d’un petit bassin est de 120 m³.**

### Q1.2

#### Solution

Pour un remplissage, $V_{\mathrm{L}}=120\,000\ \mathrm{L}$. En notant $c$ le prix par mètre cube et $k$ le facteur d’émission en grammes par litre, on obtient le coût et la masse de CO₂ en kilogrammes.

$$
C_{\mathrm{remplissage}}=cV
$$

$$
\boxed{C_{\mathrm{remplissage}}=531{,}60\ \text{euros}}
$$

$$
m_{\mathrm{remplissage}}=\frac{kV_{\mathrm{L}}}{1\,000}
$$

$$
\boxed{m_{\mathrm{remplissage}}=15{,}6\ \mathrm{kg}}
$$

Pour les deux remplissages, le coût de l’eau vaut **1 063,20 € par an** ($2\times531{,}60$) et les émissions s’élèvent à **31,2 kg de CO₂ par an** ($2\times15{,}6$) pour un bassin.

### Q1.3

#### Solution

Le croisement des températures du DT2 et des intervalles du DT3 donne les cadences suivantes. Dans la colonne des cycles du DR1, seules les cases d’avril, juillet, septembre et novembre sont à remplir.

| Nombre de cycles par jour | Mois |
| ---: | --- |
| 1 | Janvier, février, mars |
| 2 | Avril, mai, juin, octobre, novembre, décembre |
| 3 | Juillet, août, septembre |

### Q1.4

#### Solution

La puissance de la pompe est **1,5 kW** selon le DT1. Avec $n$ cycles par jour, chaque mois compte 30 jours et un cycle dure 4 h.

$$
E_{\mathrm{mois}}=P\,n\,t_{\mathrm{cycle}}\,n_{\mathrm{jours}}
$$

$$
E_{\mathrm{mois}}=1{,}5\times30\times4n\ \mathrm{kWh}
$$

| Mois à compléter dans le DR1 | Énergie mensuelle (kWh) |
| --- | ---: |
| Mars | 180 |
| Mai, décembre | 360 |
| Août | 540 |

Les valeurs de **360 kWh** déjà inscrites pour juin et octobre correspondent à deux cycles par jour.

### Q1.5

#### Solution

Les mois restant à ajouter sont mars, mai, juin, août, octobre et décembre.

$$
E_{\mathrm{autres}}=(180+360+360+540+360+360)\ \mathrm{kWh}
$$

$$
E_{\mathrm{autres}}=2\,160\ \mathrm{kWh}
$$

En ajoutant les $2\,160\ \mathrm{kWh}$ fournis pour les six mois indiqués dans l’énoncé, on obtient

$$
\boxed{E_{\mathrm{an}}=4\,320\ \mathrm{kWh}}
$$

### Q1.6

#### Solution

Pour cette question, l’énoncé fixe $E_{\mathrm{an}}$ à $4\,500\ \mathrm{kWh}$. Avec le prix unitaire $c_e$ de 0,20 € par kWh, le coût électrique est

$$
C_{\text{électricité}}=E_{\mathrm{an}}c_e
$$

$$
\boxed{C_{\text{électricité}}=900\ \text{euros}}
$$

Les produits coûtent 750 € par an. Le total pour un bassin est donc

$$
C_{\mathrm{traitement}}=C_{\text{électricité}}+C_{\mathrm{produits}}
$$

$$
\boxed{C_{\mathrm{traitement}}=1\,650\ \text{euros par an}}
$$

### Q1.7

#### Solution

Pour un mois dont l’énergie consommée est $E_{\mathrm{mois}}$ et le facteur du DT4 est $k_{\mathrm{mois}}$, la masse de CO₂ en grammes est

$$
m_{\mathrm{mois}}=E_{\mathrm{mois}}k_{\mathrm{mois}}
$$

En juin, par exemple, on multiplie 360 kWh par 11 g de CO₂ par kWh. Le tableau récapitule les douze mois, y compris les données correspondant aux cases grisées du DR1. Dans la colonne du CO₂, seules les valeurs de juin et d’octobre sont à reporter.

| Mois | Cycles par jour | Énergie (kWh) | CO₂ (g) |
| --- | ---: | ---: | ---: |
| Janvier | 1 | 180 | 2 520 |
| Février | 1 | 180 | 2 160 |
| Mars | 1 | 180 | 1 980 |
| Avril | 2 | 360 | 3 240 |
| Mai | 2 | 360 | 2 520 |
| Juin | 2 | 360 | **3 960** |
| Juillet | 3 | 540 | 7 020 |
| Août | 3 | 540 | 8 640 |
| Septembre | 3 | 540 | 6 480 |
| Octobre | 2 | 360 | **4 320** |
| Novembre | 2 | 360 | 5 760 |
| Décembre | 2 | 360 | 4 680 |
| **Total annuel** | | **4 320** | **53 280** |

La pompe de traitement d’un bassin entraîne donc **53,28 kg de CO₂ par an**.

### Q1.8

#### Solution

| Solution | Coût annuel pour un bassin | CO₂ annuel pour un bassin |
| --- | ---: | ---: |
| Renouvellement après chaque essai | 1 063,20 € | 31,2 kg |
| Traitement par recirculation | 1 650 € | 53,28 kg |

**Le renouvellement est le plus économique et émet le moins de CO₂ selon le bilan demandé.** Il permet aussi de valoriser l’eau vidangée selon le DT1. Après l’essai, elle est recueillie dans une citerne et mise à disposition des pompiers en cas d’incendie.

## Partie 2 — La caméra mise à disposition est-elle adaptée pour réaliser des séquences vidéo à haute vitesse ?

### Q2.1

#### Solution

Le nombre de pixels d’une image est $N_{\mathrm{pix}}=H\times V$. Les trois couleurs codées chacune sur 12 bits donnent 36 bits par pixel. Le débit brut pour une fréquence d’images $f$ est

$$
D=N_{\mathrm{pix}}\times36\times f
$$

| Résolution | Pixels par image | Images par seconde | Bits par pixel | Débit (bit/s) |
| --- | ---: | ---: | ---: | ---: |
| 2 560 × 1 600 | 4 096 000 | 800 | 36 | 117 964 800 000 |
| 1 920 × 1 080 | 2 073 600 | 1 540 | 36 | 114 960 384 000 |
| 1 280 × 720 | 921 600 | 3 270 | 36 | 108 490 752 000 |
| 640 × 480 | 307 200 | 8 430 | 36 | 93 229 056 000 |

### Q2.2

#### Solution

Le mode le plus exigeant est **2 560 × 1 600 pixels à 800 images par seconde**. En divisant son débit en bit/s par $10^9$, on obtient

$$
\boxed{D_{\max}=117{,}9648\ \mathrm{Gbit\cdot s^{-1}}}
$$

soit environ **118 Gbit/s**.

### Q2.3

#### Solution

Pour $D=118\ \mathrm{Gbit\cdot s^{-1}}$ et une durée $t$ de 7,5 s, la taille brute $S$ est

$$
S=Dt
$$

$$
\boxed{S=885\ \mathrm{Gbit}}
$$

Cette quantité correspond à

$$
S_{\mathrm{Go}}=\frac{885}{8}\ \mathrm{Go}
$$

$$
\boxed{S_{\mathrm{Go}}=110{,}625\ \mathrm{Go}}
$$

### Q2.4

#### Solution

La mémoire intégrée du DT5 a une capacité $S_{\mathrm{RAM}}$ de **72 Go**. Pour ramener 110,625 Go à 72 Go, le taux minimal de réduction de la taille est

$$
\tau_{\min}=\frac{S_{\mathrm{brut}}-S_{\mathrm{RAM}}}{S_{\mathrm{brut}}}
$$

$$
\boxed{\tau_{\min}\approx34{,}9\ \%}
$$

Au seuil, le fichier stocké représente environ **65,1 %** de la taille brute, soit un facteur de compression taille brute sur taille stockée d’environ **1,54**.

### Q2.5

#### Solution

La Phantom VEO-E 340L dispose du mode **2 560 × 1 600 pixels à 800 images par seconde**, avec **12 bits par couleur RVB**, comme le demande le DT1. Le constructeur annonce **7,5 s** d’enregistrement dans ce mode avec la mémoire maximale. Le DT5 indique la prise en charge de formats compressés. La réduction d’environ **34,9 %** nécessaire pour les 72 Go est inférieure au maximum de **60 %** fixé par le DT1.

Une réduction de 34,9 % exactement laisserait environ 72,017 Go. Avec 35 % de réduction, la taille passe à $110{,}625\times0{,}65\approx71{,}91\ \mathrm{Go}$.

**La caméra est adaptée si le mode choisi ramène la séquence à 72 Go au plus sans dépasser 60 % de réduction.**

## Partie 3 — Le pont roulant respecte-t-il la norme NF EN 15011 ?

### Q3.1

#### Solution

Le DT1 fixe une **capacité nominale de 5 tonnes** et demande de **lever et déplacer l’équipement spécifique de 4 800 kg**.

### Q3.2

#### Solution

En comptant l’équipement et les élingues, la masse suspendue dans ce premier calcul est

$$
m_{\mathrm{suspendue}}=m_{\mathrm{utile}}+m_{\text{élingues}}
$$

$$
m_{\mathrm{suspendue}}=4\,820\ \mathrm{kg}
$$

La capacité nominale est de $5\,000\ \mathrm{kg}$. **La charge utile est compatible dans la vérification demandée**, avec une marge de **180 kg** pour les autres charges suspendues.

### Q3.3

#### Solution

En notant $\mu$ la masse linéique et $L_{\text{câble}}$ la longueur du câble, on obtient

$$
m_{\text{câble}}=\mu L_{\text{câble}}
$$

$$
m_{\text{câble}}=0{,}8\times20\ \mathrm{kg}
$$

**La masse du câble de traction est de 16 kg.**

### Q3.4

#### Solution

Le crochet de **désignation 13-8** est le premier du DT6 dont la charge maximale d’utilisation (CMU) atteint 4 800 kg ou plus. Sa CMU est de **5 300 kg** et sa masse est de **4,8 kg**.

### Q3.5

#### Solution

La condition sur la masse d’essai statique est

$$
\mathrm{CES}>1{,}25m_N+m_{\mathrm{crochet}}+m_{\text{câble}}
$$

Le membre de droite donne le seuil de masse.

$$
\mathrm{CES}_{\mathrm{seuil}}=(1{,}25\times5\,000+4{,}8+16)\ \mathrm{kg}
$$

$$
\boxed{\mathrm{CES}_{\mathrm{seuil}}=6\,270{,}8\ \mathrm{kg}}
$$

**Il faut retenir une masse d’essai supérieure à 6 270,8 kg**, soit au moins 6 271 kg si elle est exprimée en kilogrammes entiers. Les 6 300 kg donnés pour la suite satisfont cette condition.

### Q3.6

#### Solution

La charge totale CT comprend la masse du chariot et les $6\,300\ \mathrm{kg}$ imposés pour la charge d’essai statique.

$$
\mathrm{CT}=m_{\mathrm{chariot}}+\mathrm{CES}
$$

$$
\boxed{\mathrm{CT}=6\,450\ \mathrm{kg}}
$$

Le poids correspondant est

$$
P_{\mathrm{CT}}=\mathrm{CT}\,g
$$

$$
\boxed{P_{\mathrm{CT}}=63\,274{,}5\ \mathrm{N}}
$$

### Q3.7

#### Solution

L’effort ponctuel est dirigé verticalement sur une poutre horizontale. La charge transversale courbe la portée entre ses appuis dans le plan vertical. Le rail est donc principalement sollicité en **flexion**.

### Q3.8

#### Solution

L’extrémité haute de l’échelle « URES (mm) » de la simulation de la portée 4 affiche $5{,}966\times10^0$. La flèche maximale lue est donc

$$
\boxed{f_4=5{,}966\ \mathrm{mm}}
$$

### Q3.9

#### Solution

Le DT7 donne $L_1=6\,496\ \mathrm{mm}$ et $L_4=6\,275\ \mathrm{mm}$. Avec les flèches de calcul de 5 et 6 mm, les indices valent

$$
I_{s1}=\frac{6\,496}{5}
$$

$$
\boxed{I_{s1}=1\,299{,}2}
$$

$$
I_{s4}=\frac{6\,275}{6}
$$

$$
\boxed{I_{s4}\approx1\,045{,}8}
$$

**Les deux indices dépassent 1 000.** Les deux portées sont plus rigides que ce que recommande la plage indiquée. Les faibles flèches sont favorables à la précision de positionnement de la charge. Le résultat indique un surdimensionnement au regard du seul critère de rigidité étudié.

## Partie 4 — Quelle épaisseur de radier faut-il choisir pour assurer la stabilité structurelle des petits bassins ?

### Q4.1

#### Solution

Pour $m_{\mathrm{eau}}=158\,000\ \mathrm{kg}$ et $g=9{,}81\ \mathrm{m\cdot s^{-2}}$, le poids vaut

$$
N=m_{\mathrm{eau}}g
$$

$$
\boxed{N=1\,549{,}98\ \mathrm{kN}}
$$

soit environ **1 550 kN**.

### Q4.2

#### Solution

La pression moyenne sur la surface extérieure $S$ du bassin vaut

$$
p=\frac{N}{S}
$$

Pour $N=1\,550\ \mathrm{kN}$ répartis sur $40\ \mathrm{m^2}$, on obtient

$$
\boxed{p=38{,}75\ \mathrm{kPa}}
$$

### Q4.3

#### Solution

La pression de 38,75 kPa se situe dans la plage supérieure à 35 kPa et inférieure ou égale à 60 kPa. Sur la ligne « Rocailleux » du DT9, l’épaisseur de radier en béton armé correspondante est **45 cm**.

### Q4.4

#### Solution

Le DT1 prévoit une épaisseur de **47 cm** par radier. Elle dépasse de 2 cm les 45 cm requis par le DT9. **Les deux petits bassins satisfont le critère de stabilité structurelle vérifié dans cette étude.**

## Partie A — Quel moteur choisir pour le levage du pont roulant ?

### QA.1

#### Solution

La course va du fond du bassin au niveau du sol, puis du sol à la position haute du crochet. D’après le DTS1, ces deux longueurs verticales sont de 10 m et 5 m.

$$
H_{\max}=H_1+H_2
$$

$$
\boxed{H_{\max}=15\ \mathrm{m}}
$$

En 7 min, soit 420 s, la vitesse moyenne de montée est

$$
v=\frac{H_{\max}}{t}
$$

$$
\boxed{v\approx0{,}0357\ \mathrm{m\cdot s^{-1}}}
$$

### QA.2

#### Solution

La charge maximale de 6 700 kg exerce une force verticale vers le bas sur le crochet. En montée uniforme, sa valeur est

$$
F=m_{\max}g
$$

$$
\boxed{F=65\,727\ \mathrm{N}}
$$

Le crochet exerce sur la charge une force de même valeur dirigée vers le haut. La puissance utile pour soulever la charge est

$$
P_4=Fv
$$

$$
\boxed{P_4\approx2{,}35\ \mathrm{kW}}
$$

### QA.3

#### Solution

D’après le DTS3, $P_3$ est la puissance reçue par le tambour. Son rendement $\eta_{\mathrm{tambour}}$ vaut 92 % et sa puissance utile en sortie est $P_4$.

$$
P_3=\frac{P_4}{\eta_{\mathrm{tambour}}}
$$

$$
\boxed{P_3\approx2{,}55\ \mathrm{kW}}
$$

### QA.4

#### Solution

Le rayon du tambour vaut $100\ \mathrm{mm}$, soit $0{,}100\ \mathrm{m}$, d’après le DTS3. La relation de l’énoncé donne

$$
\Omega_3=\frac{v}{r}
$$

$$
\boxed{\Omega_3\approx0{,}357\ \mathrm{rad\cdot s^{-1}}}
$$

La fréquence de rotation en tours par minute vaut

$$
N_3=\frac{60\Omega_3}{2\pi}
$$

$$
\boxed{N_3\approx3{,}41\ \mathrm{tr\cdot min^{-1}}}
$$

### QA.5

#### Solution

Le rapport de réduction $i$ est le quotient de la vitesse d’entrée par la vitesse de sortie. Avec $i=438{,}67$ et la valeur imposée $N_3=3{,}4\ \mathrm{tr\cdot min^{-1}}$, on obtient

$$
N_2=iN_3
$$

$$
\boxed{N_2\approx1\,491\ \mathrm{tr\cdot min^{-1}}}
$$

Le réducteur délivre 2,55 kW avec un rendement $\eta_{\text{réducteur}}$ de 0,70. La puissance d’entrée est

$$
P_2=\frac{P_3}{\eta_{\text{réducteur}}}
$$

$$
\boxed{P_2\approx3{,}64\ \mathrm{kW}}
$$

### QA.6

#### Solution

Le DTS4 indique pour **IEC 112 type M4** une puissance nominale de **4,00 kW** et une vitesse nominale de **1 450 tr/min**. Le moteur couvre le besoin de 3,64 kW. Sa vitesse nominale est proche des 1 491 tr/min calculés, avec un écart d’environ 2,8 %. À la vitesse nominale $N_{\mathrm{nom}}$, le tambour effectue $N_{\mathrm{nom}}/i$ tours par minute et enroule $2\pi r$ mètres de câble par tour. La durée de montée en secondes vaut donc

$$
t=\frac{60H_{\max}i}{2\pi r N_{\mathrm{nom}}}
$$

$$
t=\frac{60\times15\times438{,}67}{2\pi\times0{,}100\times1\,450}\approx433\ \mathrm{s}
$$

**Le modèle convient si une montée en 7 min 13 s est admise.** Pour garantir une montée en 7 min, il reste à vérifier la vitesse effective en charge.

## Partie B — Quelle solution est envisagée pour éclairer le caisson hyperbare CX1800 ?

### QB.1

#### Solution

Le plan d’éclairage du DTS5 indique **243 lx à 1,2 m** du ruban. L’intensité lumineuse se déduit de l’éclairement lu.

$$
I=Ed^2
$$

$$
I=243\times1{,}2^2\ \mathrm{cd}
$$

$$
\boxed{I\approx350\ \mathrm{cd}}
$$

### QB.2

#### Solution

Le bandeau est au sommet du caisson et le livre au centre. Leur distance est le rayon du caisson de diamètre 1,8 m, soit **0,90 m** selon le DTS6.

$$
E=\frac{I}{d^2}
$$

Avec l’intensité de 350 cd demandée, on obtient

$$
\boxed{E\approx432\ \mathrm{lx}}
$$

Cette valeur dépasse les 300 lx demandés sur le livre. **L’éclairement permet la lecture dans les conditions de l’étude.**

### QB.3

#### Solution

La longueur interne du caisson est $L_{\mathrm{int}}=2{,}6\ \mathrm{m}$ d’après le DTS6. Un tronçon mesure $\ell=0{,}0357\ \mathrm{m}$.

$$
\frac{L_{\mathrm{int}}}{\ell}\approx72{,}83
$$

Un total de 73 tronçons occuperait $2{,}6061\ \mathrm{m}$ et dépasserait la longueur disponible. La partie entière du quotient donne **72 tronçons installables**.

### QB.4

#### Solution

Avec 72 tronçons de longueur $\ell$, la longueur installée vaut

$$
L=72\ell
$$

$$
\boxed{L=2{,}5704\ \mathrm{m}}
$$

Le DTS5 donne une puissance linéique $p_{\mathrm{lin}}$ de 10 W par mètre. La puissance du ruban vaut

$$
P=p_{\mathrm{lin}}L
$$

$$
\boxed{P\approx25{,}7\ \mathrm{W}}
$$

### QB.5

#### Solution

Le ruban du DTS5 fonctionne sous **24 V continus**. Il consomme le courant

$$
I_{\mathrm{ruban}}=\frac{P}{U}
$$

$$
\boxed{I_{\mathrm{ruban}}\approx1{,}07\ \mathrm{A}}
$$

Le DTS7 donne pour la **GPV-35-24V** une sortie de 24 V continus et des limites nominales de 1,5 A et 36 W. **L’alimentation convient** puisque sa tension est celle du ruban et que le courant de 1,07 A et la puissance de 25,7 W restent inférieurs aux capacités de cette sortie.

### QB.6

#### Solution

L’alimentation est **IP67** d’après le DTS7. Le DTS8 associe au premier chiffre, **6**, l’étanchéité totale à la poussière. Le second chiffre, **7**, indique la protection contre une entrée d’eau en cas d’immersion temporaire, jusqu’à 1 m pendant 30 min. Sur ce plateau d’essais en milieu aquatique, cette protection se justifie par le risque d’immersion accidentelle de l’alimentation dans ces limites.

## Bilan

D’après les coûts et les émissions calculés, le renouvellement avec récupération de l’eau est préférable au traitement par recirculation. Avec 35 % de réduction, la séquence à haute vitesse tient dans les 72 Go de la caméra. Les deux indices du pont roulant dépassent la plage de rigidité recommandée, et les radiers de 47 cm satisfont le critère d’épaisseur de l’étude.

Dans la partie spécifique, le moteur IEC 112 M4 offre la puissance requise pour le levage et une vitesse nominale proche de la vitesse calculée. Le ruban LED atteint environ 432 lx sur le livre. Les 72 tronçons installés peuvent être alimentés par la GPV-35-24V, de protection IP67.
