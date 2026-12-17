# BTS CIM — Épreuve E4 — Gant bionique, session 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bf5eb1c0a93396ae41893724afb776a0cf386880#diff-5b7c7405f048dfe264a8234da52e419b4935caf538c150768a4331acc3b15522) |

## Présentation du sujet

L'épreuve E4 de conception préliminaire d'un système microtechnique dure **4 h** et son coefficient est **2**. Le gant bionique assiste la préhension grâce à cinq tendons commandés indépendamment. Le bloc porté sur le dos contient les unités de traction et leur alimentation.

Les 36 questions portent successivement sur le tendon, la chaîne cinématique, la batterie, la mesure de position et l'interface de commande. Les références DT renvoient au dossier technique de la version complète du sujet de 2025. Les références DR désignent les cinq documents réponses.

## Problématique 1 — Associer un matériau aux tendons synthétiques et déterminer les grandeurs d'actionnement (force et course) des tendons au niveau des unités de traction

### Q1

#### Solution

La fonction FP1 (DT4) impose 75 N par main, à 5 % près. On répartit cet effort uniformément sur les cinq doigts.

$$F_{\mathrm{doigt}}=\frac{F_{\mathrm{main}}}{5}$$

$$\boxed{F_{\mathrm{doigt}}=15\ \mathrm{N}}$$

La tolérance correspond à 0,75 N par doigt. L'effort peut donc varier de **14,25 à 15,75 N** par doigt.

### Q2

#### Solution

En traction élastique, l'allongement sous une force $F$ vaut

$$\Delta l=\frac{F l}{E S}$$

À longueur et section identiques, le module de Young le plus élevé minimise cet allongement. D'après le DT8, on retient le **polyéthylène haut module (HMPE)**, de module **116 GPa**.

### Q3

#### Solution

La section circulaire du tendon de diamètre 0,5 mm vaut

$$S=\frac{\pi d^2}{4}$$

$$S\simeq 0{,}1963\ \mathrm{mm^2}$$

Avec une longueur de 1 400 mm et un module de 116 000 N/mm², on obtient

$$\Delta l=\frac{15\times 1\,400}{116\,000\times \pi(0{,}5)^2/4}\ \mathrm{mm}$$

$$\boxed{\Delta l\simeq 0{,}92\ \mathrm{mm}}$$

### Q4

#### Solution

Sur le DR1 à l'échelle 1/1, on suit l'axe du trait vert du tendon artificiel entre ses deux extrémités. En additionnant les longueurs des tronçons, on estime les trajets à **140 mm doigt déplié** et **56 mm doigt plié**. Sur le dessin du doigt plié, les quatre brins mesurent approximativement 18, 18, 7 et 13 mm. Le trajet raccourcit à la fermeture. La longueur à reprendre au gant vaut donc

$$x_{\mathrm{gant}}=L_{\text{déplié}}-L_{\text{plié}}$$

$$\boxed{x_{\mathrm{gant}}\simeq 84\ \mathrm{mm}}$$

### Q5

#### Solution

L'unité doit également reprendre l'allongement du tendon en charge. Le coefficient de majoration porte sur la course totale.

$$c_{\min}=1{,}5\left(x_{\mathrm{gant}}+\Delta l\right)$$

$$c_{\min}\simeq 1{,}5(84+0{,}92)\ \mathrm{mm}$$

$$\boxed{c_{\min}\simeq 127{,}4\ \mathrm{mm}}$$

Pour cette lecture du dessin, on prévoit **128 mm** en arrondissant au millimètre supérieur. La course de 150 mm retenue ensuite convient.

Les éléments de correction donnent des estimations de 135 mm et 45 mm en Q4, soit 90 mm de déplacement. Avec cette lecture et un allongement arrondi à 1 mm, la course minimale est de 136,5 mm.

### Q6

#### Solution

En l'absence de frottement dans la gaine, la force d'actionnement nominale est **15 N**. La contrainte normale est uniforme dans le modèle de traction simple.

$$\sigma=\frac{F}{S}$$

$$\sigma_{\mathrm{nom}}=\frac{15}{\pi(0{,}5)^2/4}\ \mathrm{N/mm^2}$$

$$\boxed{\sigma_{\mathrm{nom}}\simeq 76{,}4\ \mathrm{MPa}}$$

À la borne haute de FP1, elle atteint environ **80,2 MPa**. La résistance à la traction du HMPE indiquée au DT8 est de 3 600 MPa, soit environ 47 fois la contrainte nominale. **La tenue à la rupture est vérifiée en traction simple.** Pour vérifier l'absence de déformation permanente sur toute la plage, il faudrait aussi établir

$$R_e\geq \frac{15{,}75\ \mathrm{N}}{S}$$

**Le DT8 ne donne pas la limite élastique $R_e$.** Cette seconde vérification reste donc conditionnelle.

## Problématique 2 — Dimensionner les composants de la chaîne cinématique des unités de traction garantissant les grandeurs d'actionnement (force et course) des tendons

## 2.1 — Validation et dimensionnement de la transformation de mouvement par un système vis-écrou à billes

### Q7

#### Solution

Sur le DR1, une croix signale un avantage retenu d'après le DT8. Un tiret laisse la case vide lorsque le critère est défavorable ou que l'avantage n'est pas établi.

```text
Solution               Simplicité  Rendement  Fiabilité  Rigidité  Compacité
─────────────────────  ──────────  ─────────  ─────────  ────────  ─────────
Tambour d'enroulement           ×          —          —         —          —
Pignon-crémaillère              ×          —          —         —          —
Levier                          ×          —          —         —          —
Vis-écrou classique             ×          —          —         ×          ×
Vis-écrou à billes              ×          ×         ×*         ×          ×
Moteur linéaire                 ×          —          ×         ×          —
Pignon-courroie                 —          ×          —         —          —
```

La croix étoilée traduit une appréciation qualitative. Le roulement des billes limite l'usure par glissement qui pénalise la vis classique. Le DT8 attribue au moteur linéaire l'absence d'usure, mais relève son encombrement. **La vis à billes réunit très bon rendement, rigidité et compacité**, au prix d'un surcoût.

### Q8

#### Solution

Pour le diamètre nominal de 5 mm, la ligne $5\times 2$ du DT9 donne **un pas de 2 mm par tour**. En développant une spire sur le cylindre de diamètre $D$, on obtient

$$\tan\alpha=\frac{p}{\pi D}$$

$$\alpha=\arctan\left(\frac{2}{5\pi}\right)$$

$$\boxed{\alpha\simeq 7{,}26^\circ}$$

### Q9

#### Solution

Sur l'abaque du DT10, la verticale d'abscisse $7{,}3^\circ$ coupe la courbe intermédiaire des vis à billes, repérée par $\mu=0{,}005$. La projection sur l'axe des rendements donne

$$\boxed{\eta_{\mathrm{vis}}\simeq 0{,}96}$$

### Q10

#### Solution

La vis entraîne l'écrou en translation. Pour un tour, le travail utile est $Fp$ et le travail reçu est $2\pi C_{\mathrm{vis}}$. Le cas 1 du DT10 donne, pour un pas en mètres,

$$C_{\mathrm{vis}}=\frac{Fp}{2\pi\eta_{\mathrm{vis}}}$$

$$C_{\mathrm{vis}}=\frac{15\times 0{,}002}{2\pi\times 0{,}96}\ \mathrm{N\,m}$$

$$\boxed{C_{\mathrm{vis}}\simeq 4{,}97\ \mathrm{mN\,m}}$$

### Q11

#### Solution

FP1 fixe à 1,5 s la durée maximale de serrage (DT4). Pour la course imposée de 150 mm, la vitesse moyenne minimale du crochet vaut

$$v_{\min}=\frac{c}{t_{\max}}$$

$$\boxed{v_{\min}=100\ \mathrm{mm\,s^{-1}}}$$

L'écrou parcourt 2 mm par tour. La vis doit donc effectuer 50 tours par seconde en moyenne.

$$N_{\mathrm{vis}}=\frac{60v_{\min}}{p}$$

$$\boxed{N_{\mathrm{vis}}=3\,000\ \mathrm{tr/min}}$$

## 2.2 — Détermination des grandeurs d'entraînement du moteur à partir de la transmission de puissance par poulies-courroie

### Q12

#### Solution

Chaque minute, le même nombre de crans de la courroie passe sur les deux poulies. La poulie motrice a 21 dents et celle de la vis en a 40. Pour le rapport sortie sur entrée, en valeur absolue,

$$r=\frac{N_{\mathrm{vis}}}{N_m}$$

$$r=\frac{Z_m}{Z_v}$$

$$r=\frac{21}{40}$$

$$\boxed{r=0{,}525}$$

La transmission réduit la vitesse dans un rapport d'environ **1,90**.

### Q13

#### Solution

Pour la fréquence imposée de 3 000 tr/min à la vis,

$$N_m=\frac{N_{\mathrm{vis}}}{r}$$

$$N_m=\frac{3\,000}{0{,}525}\ \mathrm{tr/min}$$

$$\boxed{N_m\simeq 5\,714\ \mathrm{tr/min}}$$

### Q14

#### Solution

Le rendement de la transmission par courroie est de 0,95. La puissance disponible sur la vis vérifie

$$C_{\mathrm{vis}}\omega_{\mathrm{vis}}=\eta_{\mathrm{courroie}}C_m\omega_m$$

Avec le couple de **5 mN·m** imposé sur la vis,

$$C_m=\frac{r C_{\mathrm{vis}}}{\eta_{\mathrm{courroie}}}$$

$$C_m=\frac{0{,}525\times 5}{0{,}95}\ \mathrm{mN\,m}$$

$$\boxed{C_m\simeq 2{,}76\ \mathrm{mN\,m}}$$

## 2.3 — Choix de la motorisation et de sa commande

### Q15

#### Solution

On vérifie les critères du constructeur au point demandé, soit 3 mN·m et 6 200 tr/min. La tension nominale doit être au plus égale à 15 V, le couple strictement inférieur à $C_d/2$ et la vitesse strictement supérieure à $N_0/2$. Le DT13 permet de compléter le DR2.

```text
Faulhaber        Tension  Cd/2 (mN·m)  Couple  N0/2 (tr/min)  Vitesse
─────────────  ─────────  ───────────  ──────  ─────────────  ───────
SR 1016 012    Oui, 12 V         1,16     Non          7 050      Non
CXR 1741       Oui, 12 V        13,95     Oui          3 800      Oui
CR 2657 012    Oui, 12 V          139     Oui          3 150      Oui
S/G 1624 012S  Oui, 12 V        2,115     Non          6 500      Non
```

Pour les deux candidats restants, la droite couple-vitesse à tension nominale donne l'estimation

$$N(C_m)\simeq N_0\left(1-\frac{C_m}{C_d}\right)$$

À 3 mN·m, on obtient environ 6 780 tr/min pour le CXR et 6 230 tr/min pour le CR. Le **Faulhaber 1741U012CXR** offre plus de marge en vitesse et occupe moins de place, avec un diamètre de 17 mm et une longueur de 41 mm contre 26 et 57 mm pour le CR.

### Q16

#### Solution

Sur le DR2, on trace la verticale passant par la troisième petite graduation après zéro, à **3 mN·m**. On marque le point de fonctionnement **P à l'intersection avec la droite noire décroissante** $N(C_m)$.

### Q17

#### Solution

L'horizontale issue de P coupe l'échelle noire des vitesses un peu au-dessous de 7 000 tr/min. La lecture graphique donne

$$\boxed{N\simeq 6\,850\ \mathrm{tr/min}}$$

### Q18

#### Solution

La vitesse lue sous 3 mN·m dépasse de 650 tr/min environ les **6 200 tr/min** demandés. Elle dépasse aussi la moitié de la vitesse à vide, soit **3 800 tr/min**. **Les deux conditions de vitesse sont remplies.**

### Q19

#### Solution

Au blocage, la vitesse est nulle. On se place à l'extrémité droite de la caractéristique de vitesse, vers 28 mN·m. À cette abscisse, on reporte le point de la droite rouge en pointillés sur l'échelle du courant, à gauche.

$$\boxed{I_{\max}\simeq 2{,}0\ \mathrm{A}}$$

### Q20

#### Solution

Le moteur fonctionne sous 12 V et son courant de blocage est voisin de 2 A. Le DRV8800 admet **36 V au maximum et 2,8 A en crête** (DT16). Le calcul à rotor arrêté, avec la résistance d'induit de 5,8 Ω du DT14, confirme l'ordre de grandeur.

$$I_{\mathrm{bloc}}=\frac{U_m}{R_{\mathrm{induit}}}$$

$$I_{\mathrm{bloc}}\simeq 2{,}07\ \mathrm{A}$$

Le courant estimé reste inférieur à 2,8 A. **Le DRV8800 convient en tension et en courant de pointe** pour ce moteur. La valeur de crête ne justifie pas de maintenir le moteur alimenté en butée.

## 2.4 — Représentation des solutions constructives d'une unité de traction

### Q21

#### Solution

**Proposition pour le DR3.** Sur la coupe C-C à l'échelle 2/1, le support avant se situe à droite, côté poulies. Les croquis de principe ci-dessous sont sans échelle.

```text
Coupe C-C schématique, côté poulies à droite

                      crochet guidé dans la fente
                              ┌─┴─┐
                              │○ ○│  axes crochet/chape
                              └─┬─┘
           support AR           │ chape           support AV
             ┌┤┌───── tube ─────┴────────── tube ─────┐├┐
    vis ───[palier libre]═════[écrou]═══════════[palier fixe]─(40 d.)
             └┤└──────────────────────────────────────┘├┘        ║
                                                       │         ║
                       codeur──moteur──bride──platine──┤─────(21 d.)
                                                courroie dans le plan
                                                des deux dentures
```

- **Guidage de la vis.** Conserver les deux roulements et les portées serrées de diamètre 5 mm, ajustement H7/p6 indiqué pour les bagues intérieures. À l'avant, retenir la bague intérieure entre l'anneau d'arrêt côté filets et une entretoise appuyée par le moyeu de la poulie. Retenir la bague extérieure entre un épaulement du support et un couvercle vissé. À l'arrière, immobiliser la bague intérieure par le serrage sur la portée et prévoir un ajustement glissant pour la bague extérieure, avec du jeu axial en bout de logement. Les arrêts de chaque bague dégagent l'autre bague.
- **Supports sur le corps.** Mettre chaque support en appui plan sur le bout du tube et le centrer par un emboîtement court épousant le profil intérieur. Placer quatre vis autotaraudeuses par support dans les quatre alvéoles d'angle du DR3. Les corps des vis traversent les supports avec jeu. Une coupe locale passant par une alvéole montre le logement de tête et l'engagement des filets. Les filets prennent dans le profilé (DT12). Pour un profilé en métal tendre, choisir un bout plat de type F.
- **Moteur.** Sur la partie basse du support avant, rapporter une platine réglable. Positionner le moteur sur cette platine par appui plan de la bride et centrage court du bossage de diamètre 6 mm. Fixer la bride par trois vis M1,6 à 120°, en utilisant un taraudage sur deux sur le cercle de diamètre 10 mm du DT14. Limiter la longueur engagée à 3,5 mm et loger les têtes dans la platine pour dégager la poulie.
- **Transmission.** Sur l'arbre moteur de 2 mm, placer la poulie de 21 dents à alésage 2 mm (DT11, suffixe 021DF3002). Sur le bout de vis réduit à environ 3 mm d'après le DR3, placer celle de 40 dents à alésage 3 mm (suffixe 040DF3003). Immobiliser la poulie menée par emmanchement serré H7/p6 sur le diamètre 3 mm. Centrer la poulie motrice sur le diamètre 2 mm et l'immobiliser par une vis de pression radiale prenant sur la partie cylindrique effectivement engagée dans son moyeu. Aligner les dentures, dégager les faces des supports et monter entre les flasques la courroie non croisée de **72 dents, pas 1 mm, largeur 3 mm** (DT11). Régler l'entraxe en déplaçant la platine porte-moteur, puis la bloquer sur le support par deux vis traversant des lumières parallèles à la ligne des centres.
- **Écrou et crochet.** Loger l'écrou cylindrique de la vis $5\times 2$ (diamètre 10 g6, longueur 14 mm, DT9) dans une douille de chape alésée à 10 H7. Le retenir entre épaulement et anneau d'arrêt et empêcher sa rotation par une languette dans sa rainure de largeur 2 mm. Prolonger la chape par deux joues qui encadrent le crochet. Engager deux axes transversaux dans ses perçages et les retenir axialement dans les joues. Dégager le pied du crochet pour laisser passer la vis et l'écrou. Les flancs du coulisseau guidés avec jeu dans la fente du tube interdisent sa rotation tout en laissant libres les **150 mm de course**.

```text
Coupes locales des paliers, en haut de la vis
La bague extérieure est notée BE, la bague intérieure BI.

Arrière, de l'extérieur du tube vers les filets
  fond du support │ jeu axial │ BE coulissante │ jeu axial │
                                 ○
                     portée Ø5 ─ BI serrée ──────────── filets
  L'alésage guide radialement la BE sur toute sa largeur.

Avant, des filets vers la poulie
     épaulement du support │ BE fixe  │ couvercle vissé
                               ○
  anneau d'arrêt sur la vis │ BI serrée│ entretoise │ moyeu
            filets ────────── portée Ø5 ───────────── bout Ø3
  L'entretoise et le couvercle portent sur des bagues distinctes.

Fixation des supports, coupe passant par une des quatre alvéoles
  extérieur → [tête]─[passage avec jeu dans le support]─[filet dans le tube]
  Sur la vue de bout, les quatre alvéoles se placent aux coins du profilé.

Liaison écrou/crochet, vue suivant l'axe de la vis
                │ crochet │
     ┌── tube ─┐│         │┌── tube ─┐  jeu dans la fente
     │         └┤ joue  joue├┘         │
     │          ├── axe ──┤          │  deux axes alignés dans la longueur
     │          │   ◉ ├───┤          │  écrou ◉ et languette dans sa rainure
     └──────────┴─────────┴──────────┘
  Dans l'axe de la vis, l'épaulement et l'anneau d'arrêt
  de la douille encadrent l'écrou.
```

Pour disposer les poulies sur le dessin, viser environ **20,5 mm d'entraxe** avec la courroie de 72 mm. La platine doit pouvoir rapprocher les axes jusqu'à la position de montage, puis les écarter pour tendre la courroie.

## Problématique 3 — Choisir la batterie en rapport avec l'autonomie indiquée dans le cahier des charges tout en minimisant l'encombrement

### Q22

#### Solution

La charge débitée pendant un cycle de 18 s est la somme des aires des quatre rectangles du chronogramme.

$$Q_{\mathrm{cycle}}=\sum_k I_k\,\Delta t_k$$

$$Q_{\mathrm{cycle}}=(0{,}10\times 10+2{,}6\times 1+0{,}50\times 5+0{,}20\times 2)\ \mathrm{A\,s}$$

$$Q_{\mathrm{cycle}}=6{,}5\ \mathrm{C}$$

$$\langle I\rangle=\frac{Q_{\mathrm{cycle}}}{T_{\mathrm{cycle}}}$$

$$\boxed{\langle I\rangle\simeq 0{,}361\ \mathrm{A}}$$

### Q23

#### Solution

La fonction FC5 (DT5) prévoit une autonomie de 6 à 8 h. Pour **8 h** avec le courant moyen de **0,40 A** retenu après essais,

$$Q_{\min}=\langle I\rangle_{\mathrm{usuel}}\,t_{\max}$$

$$\boxed{Q_{\min}=3{,}20\ \mathrm{Ah}}$$

Cette charge représente **11 520 C**.

### Q24

#### Solution

FC5 demande une batterie lithium-ion de 15 V au maximum. Les trois batteries du DT13 présentent une tension nominale de 14,4 V, inférieure au plafond de 15 V, et une capacité supérieure à 3,20 Ah. En notant $L$, $b$ et $h$ les trois dimensions de chaque batterie, on compare les volumes des boîtes qui les enveloppent.

$$V_{\mathrm{env}}=L b h$$

```text
Modèle     Capacité (Ah)  Dimensions (mm)  Volume (cm³)
─────────  ─────────────  ───────────────  ────────────
RRC2024             6,60   167 × 107 × 21           375
RRC2054-2           6,90    150 × 77 × 22           254
RRC2054             3,45     85 × 77 × 22           144
```

On choisit **la RRC2054**, la plus compacte. Avec sa capacité nominale, l'autonomie théorique est

$$t=\frac{Q_{\mathrm{bat}}}{\langle I\rangle_{\mathrm{usuel}}}$$

$$\boxed{t\simeq 8{,}63\ \mathrm{h}}$$

## Problématique 4 — Valider le choix des composants de la chaîne d'information pour capter la position des tendons

## 4.1 — Validation du choix du capteur de position

### Q25

#### Solution

Avec $n$ impulsions par tour sur une voie, le pas angulaire vaut

$$\Delta\theta=\frac{360^\circ}{n}$$

Une résolution de 1° ou plus fine demande **au moins 360 impulsions par tour**. D'après le DT14, le premier codeur convenable est l'**IE2-512**, à **512 impulsions par tour et par voie**.

$$\boxed{\Delta\theta\simeq 0{,}703^\circ}$$

### Q26

#### Solution

Le TD6 impose **155 tours moteur** pour la course complète. Pour $k_m$ tours moteur et $n$ impulsions par tour, le nombre d'impulsions sur chacune des voies A et B vaut

$$n_{\mathrm{course}}=n\,k_m$$

$$n_{\mathrm{course}}=512\times 155$$

$$\boxed{n_{\mathrm{course}}=79\,360\ \text{impulsions par voie}}$$

Avec le rapport de Q12, on obtiendrait pour 75 tours de vis

$$k_m=\frac{75\times 40}{21}$$

Cela représente environ **142,86 tours moteur**, en désaccord avec les 155 tours imposés pour cette question.

## 4.2 — Prise d'origine du système

### Q27

#### Solution

On compare les fronts de même nature du DR4 à ceux du DT14.

- **Cas 1, retour à l'origine.** La tension moteur est négative. Les fronts de B précèdent ceux de A. Le sens est **antihoraire**.
- **Cas 3, déplacement vers le serrage.** La tension moteur est positive. Les fronts de A précèdent ceux de B. Le sens est **horaire**.

### Q28

#### Solution

En utilisant la ligne « Freinage lent ou arrêt » du DT16 pour le deuxième intervalle, on obtient le tableau suivant. X désigne un état indifférent pour la ligne utilisée.

```text
Entrée    1. Retour     2. Freinage lent     3. Serrage
──────    ─────────     ────────────────     ──────────
PHASE         0                 1                 1
ENABLE        1                 0                 1
MODE          X                 1                 X
nSLEEP        1                 1                 1
```

En phase 2, la ligne de freinage lent indique X sur PHASE. **On choisit 1** car la dernière ligne du DT16 associe aussi la valeur 0 au freinage rapide dans cette configuration. Les bornes du moteur sont alors mises en court-circuit, avec une tension nulle. On peut laisser MODE à 1 pendant les trois intervalles.

### Q29

#### Solution

Tant que la commande de retour reste active, **l'absence de fronts sur A et B** pendant une durée supérieure au délai maximal normal entre transitions indique l'arrêt du moteur. Le microcontrôleur peut relancer une temporisation à chaque front et déclencher le freinage lent à son expiration. Les deux voies sont figées à 1 sur le DR4, mais leurs niveaux dépendent de la position d'arrêt.

### Q30

#### Solution

Le DRV8800 donne accès à la tension aux bornes de la résistance de mesure placée entre SENSE et la masse (DT16).

$$U_{\mathrm{SENSE}}=R_{\mathrm{SENSE}}\,I_m$$

Lorsque l'arbre s'immobilise, la force contre-électromotrice s'annule et l'intensité tend vers le courant de blocage. Le microcontrôleur peut **détecter un dépassement persistant d'un seuil de courant**, après le transitoire de démarrage, puis commander le freinage lent.

## Problématique 5 — Proposer une interface homme-machine pour visualiser le niveau de charge de la batterie et acquérir le niveau de force de serrage à atteindre conformément à FC2

## 5.1 — Visualisation du niveau de batterie

### Q31

#### Solution

Le DR4 impose des tests stricts, par seuils décroissants. Les trois losanges à compléter reçoivent, de gauche à droite, **796, 767 et 735**. Le code entier 736 correspond à 20 % et doit allumer une LED blanche. Ainsi, le test `NCAN > 735` réserve la branche rouge aux codes inférieurs à 736.

Les valeurs de PORTB ci-dessous sont décimales. Elles mettent à 1 jusqu'à quatre bits de poids faible pour les LED blanches, ou le cinquième bit seul pour la LED rouge. Les libellés `$15` et `$16` du sujet donnent donc les masques hexadécimaux `0x0F` et `0x10`.

```text
Lire NCAN
Si NCAN > 828 alors
    PORTB ← 15
Sinon si NCAN > 796 alors
    PORTB ← 7
Sinon si NCAN > 767 alors
    PORTB ← 3
Sinon si NCAN > 735 alors
    PORTB ← 1
Sinon
    PORTB ← 16
Fin si
```

Les codes 828, 796 et 767 restent dans la plage immédiatement inférieure, conformément à la convention du premier test prérempli sur le DR4.

## 5.2 — Acquisition de la force de serrage

### Q32

#### Solution

Sur le graphique logarithmique du DT15, le point d'abscisse 20 N se situe entre 0,7 et 0,8 kΩ en ordonnée. On retient la lecture approchée

$$\boxed{R(20\ \mathrm{N})\simeq 0{,}75\ \mathrm{k\Omega}}$$

### Q33

#### Solution

Le courant d'entrée de l'amplificateur est nul. Le même courant traverse le capteur $R$ et la résistance $R_1$ reliée à la masse.

$$I=\frac{V_{dd}}{R+R_1}$$

La tension $V_+$ est celle aux bornes de $R_1$.

$$\boxed{V_+=V_{dd}\frac{R_1}{R+R_1}}$$

### Q34

#### Solution

L'amplificateur est monté en suiveur. En régime linéaire, la relation du DT15 donne

$$V_{\mathrm{OUT}}(R+R_1)=V_{dd}R_1$$

$$R_1=\frac{V_{\mathrm{OUT}}}{V_{dd}-V_{\mathrm{OUT}}}\,R$$

Pour une alimentation de 5 V et une sortie de 4 V à 20 N,

$$R_1\simeq\frac{4}{5-4}\times 0{,}75\ \mathrm{k\Omega}$$

$$\boxed{R_1\simeq 3{,}0\ \mathrm{k\Omega}}$$

### Q35

#### Solution

À force fixée, la tension de sortie augmente avec $R_1$. On prend la plus grande valeur E12 inférieure ou égale à la valeur calculée.

$$\boxed{R_1=2{,}7\ \mathrm{k\Omega}}$$

Pour cette valeur, à 20 N,

$$V_{\mathrm{OUT}}\simeq 5\,\frac{2{,}7}{0{,}75+2{,}7}\ \mathrm{V}$$

$$\boxed{V_{\mathrm{OUT}}\simeq 3{,}91\ \mathrm{V}}$$

La valeur suivante, 3,3 kΩ, donnerait environ 4,07 V et dépasserait le plafond. Le capteur voit sa résistance décroître avec la force. La sortie atteint donc son maximum à 20 N sur la plage étudiée.

## 5.3 — Acquisition de la force souhaitée par l'opérateur

### Q36

#### Solution

Sur le DR5, placer les deux boutons normalement ouverts côté +5 V et les résistances de rappel de 56 kΩ côté masse. Chaque entrée a son propre point de raccordement.

```text
+5 V ── bouton « + » ──●──── PA0
                       │
                   R2 (56 kΩ)
                       │
                      0 V

+5 V ── bouton « − » ──●──── PA1
                       │
                   R1 (56 kΩ)
                       │
                      0 V
```

**Au repos**, chaque résistance ramène son entrée à 0 V, état logique 0. **À l'appui**, le contact porte l'entrée correspondante à +5 V, état logique 1.

## Bilan

Chaque unité fournit **15 N** et dispose d'une course de **150 mm**. La vis à billes de pas 2 mm demande environ **5 mN·m à 3 000 tr/min**. Le moteur 1741U012CXR et la courroie à poulies de 21 et 40 dents satisfont ces besoins. La RRC2054 couvre les **8 h** visées au courant moyen retenu.

La position est suivie par un IE2-512 et la force par un capteur résistif associé à **2,7 kΩ**. Avant de valider le système réel, il reste à confirmer la limite élastique du tendon et à vérifier la correspondance entre tours moteur et course.
