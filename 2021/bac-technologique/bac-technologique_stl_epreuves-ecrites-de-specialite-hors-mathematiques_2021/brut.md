# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b9bf4428e40ac37436b868c8c0931c6db881cc6f#diff-853683971381bc3d7d96b4e62a6fe9e0807e7fbb0eb0bd8706cb0d88819b9e3d) |

## Présentation du sujet

Le sujet « La maison écologique » relève de la spécialité sciences physiques et chimiques en laboratoire (21-TLSPCLME2, session 2021, durée de 3 h). Le candidat traite la partie 1 sur 8 points et indique les deux parties qu’il choisit parmi A, B et C, chacune sur 6 points. La correction couvre les quatre parties indépendantes.

La partie 1 étudie la récupération d’eau de pluie et la mesure du niveau par ultrasons. La partie A porte sur les équilibres acide-base du dioxyde de carbone dissous. La partie B analyse les ions chlorure de l’eau du robinet par titrage. La partie C traite de la synthèse d’un constituant du fluide caloporteur et du rendement du corps de chauffe.

## Partie 1 — Étude du volume d’eau de pluie dans la cuve

### Q1.1

#### Solution

Sur la carte du document 1, on lit environ $700\,\mathrm{mm}$ de précipitations annuelles à Auxerre, soit $0{,}700\,\mathrm{m}$. Pour le toit ondulé en pente de $50\,\mathrm{m^2}$, le coefficient de restitution vaut $0{,}80$. Le filtre bien entretenu a un rendement hydraulique de $0{,}90$.

$$
V_{\max}=p\,S_{\mathrm{toit}}\,K_{\mathrm T}\,K_{\mathrm F}
$$

$$
V_{\max}\simeq 0{,}700\times 50\times 0{,}80\times 0{,}90\,\mathrm{m^3}
$$

On trouve $25{,}2\,\mathrm{m^3}$, soit **environ $25\,\mathrm{m^3}$ d’eau récupérable par an**.

### Q1.2

#### Solution

$$
V_{\mathrm{cuve}}=S_{\mathrm{cuve}}H
$$

$$
V_{\mathrm{cuve}}=5{,}00\times 1{,}00\,\mathrm{m^3}
$$

Le nombre de remplissages équivalents est le rapport du volume annuel à la capacité de la cuve.

$$
N=\frac{V_{\max}}{V_{\mathrm{cuve}}}
$$

$$
N\simeq\frac{25{,}2}{5{,}00}
$$

Le volume annuel représente **environ cinq remplissages complets**, à condition de disposer de la capacité de la cuve au fur et à mesure des pluies.

### Q1.3

#### Solution

Ce sont des **ondes mécaniques**. Les salves sonores sont des variations de pression qui se propagent dans un milieu matériel, ici l’air entre la sonde et la surface de l’eau.

### Q1.4

#### Solution

La fréquence de $40\,\mathrm{kHz}$ est supérieure à la limite de $20\,\mathrm{kHz}$ du domaine audible indiquée dans le document 5. Les ondes sont donc des **ultrasons**.

### Q1.5

#### Solution

Le signal parcourt l’aller et le retour entre la sonde et la surface de l’eau. En A, la surface de l’eau est plus près de la sonde qu’en B, donc le retard de l’écho est plus court. L’écart horizontal entre les débuts des salves est plus petit sur l’oscillogramme 2 que sur le 1, à la même sensibilité. On associe **A à l’oscillogramme 2 et B à l’oscillogramme 1**.

### Q1.6

#### Solution

Dans le document 6, les débuts de la salve émise et de la salve reçue sont séparés de 4 divisions horizontales. On multiplie le nombre $N_{\mathrm{div}}$ de divisions par la durée $s_h$ d’une division.

$$
\Delta t=N_{\mathrm{div}}s_h
$$

$$
\Delta t=4\times 1{,}00\,\mathrm{ms}
$$

On lit **un retard de $4{,}00\,\mathrm{ms}$**.

### Q1.7

#### Solution

Le son parcourt la distance $2h$ dans l’air pendant la durée $\Delta t$. On en déduit la distance entre la sonde et l’eau.

$$
h=\frac{c\Delta t}{2}
$$

$$
h=\frac{340\times 4{,}00\times10^{-3}}{2}\,\mathrm m
$$

On trouve bien **$h=68{,}0\,\mathrm{cm}$**.

### Q1.8

#### Solution

La surface de l’eau se trouve à une hauteur $h_{\mathrm{eau}}$ au-dessus du fond.

$$
h_{\mathrm{eau}}=H-h
$$

$$
h_{\mathrm{eau}}=1{,}00\,\mathrm m-0{,}680\,\mathrm m
$$

Le niveau est à $32\,\mathrm{cm}$ du fond, au-dessus du point de pompage situé à $25{,}0\,\mathrm{cm}$. **Le niveau d’eau est suffisant pour le pompage.**

### Q1.9

#### Solution

La durée `t` correspond à l’aller-retour et est mesurée en microsecondes. On la multiplie par $10^{-6}$ pour l’exprimer en secondes. Le produit par la célérité `v` donne alors une longueur en mètres. On divise par 2 pour obtenir l’aller seul, puis on multiplie par $10^2$ pour exprimer la distance en centimètres.

$$
h_{\mathrm{cm}}=\frac{v\,t\,10^{-6}}{2}\times 10^2
$$

Le facteur de conversion global est $10^{-4}$. On retrouve la ligne 17, **`h=v*t/2/10000`**.

### Q1.10

#### Solution

Pour les 15 mesures, le document 8 donne l’incertitude-type sur la moyenne.

$$
u(h)=\frac{\sigma}{\sqrt n}
$$

$$
u(h)=\frac{0{,}64}{\sqrt{15}}\,\mathrm{cm}
$$

On obtient **$u(h)\simeq 0{,}17\,\mathrm{cm}$**, soit environ $1{,}7\,\mathrm{mm}$.

### Q1.11

#### Solution

- **Sonde commerciale.** La bonne étanchéité et la robustesse facilitent l’usage en cuve. Les mesures se consultent par Bluetooth. La sonde coûte environ 1 000 € et son incertitude-type annoncée de 10 mm est à prendre en compte près du seuil de pompage.
- **HC-SR04.** Le dispositif coûte environ 50 € hors ordinateur. L’incertitude-type statistique de la moyenne vaut environ 1,7 mm dans l’essai. L’affichage du montage testé requiert un ordinateur relié au microcontrôleur. Une mesure isolée de 65,5 cm s’écarte des autres, proches de 68 cm. L’étanchéité du montage reste à vérifier pour la cuve.

Les 1,7 mm caractérisent la moyenne de la série de laboratoire. Les 10 mm sont la valeur annoncée par le constructeur de la sonde commerciale pour la mesure de hauteur.

## Partie A — Étude de l’acidité de l’eau de pluie récupérée dans la cuve

### QA.1

#### Solution

On peut utiliser **du papier pH**, en comparant la couleur obtenue à l’échelle du fabricant. Un pH-mètre étalonné permet aussi de mesurer le pH.

### QA.2

#### Solution

Un acide de Brønsted peut céder un proton $\mathrm{H^+}$. La forme dissoute $\mathrm{CO_2,H_2O}$ peut céder un proton pour former l’ion hydrogénocarbonate $\mathrm{HCO_3^-}$. C’est donc **l’acide de ce couple**.

### QA.3

#### Solution

Les frontières du diagramme sont les $\mathrm{p}K_a$ des couples.

$$
\mathrm{p}K_a=-\log_{10}K_a
$$

$$
\mathrm{p}K_{a1}=-\log_{10}\left(4{,}3\times10^{-7}\right)
$$

$$
\mathrm{p}K_{a2}=-\log_{10}\left(5{,}0\times10^{-11}\right)
$$

On obtient les frontières **6,37** et **10,30**. Le pH augmente de gauche à droite.

```text
                   6,37                10,30
────────────────────┼────────────────────┼────────────────────→ pH
     CO₂,H₂O        │      HCO₃⁻         │      CO₃²⁻
```

À chaque frontière, les deux formes voisines sont en concentrations égales.

### QA.4

#### Solution

Le pH de l’eau de pluie, $4{,}8$, est inférieur à $6{,}37$. Parmi les espèces carbonées étudiées, **$\mathrm{CO_2,H_2O}$ prédomine**.

### QA.5

#### Solution

La forme acide cède un proton à une molécule d’eau, qui devient un ion oxonium.

$$
\boxed{\mathrm{CO_2,H_2O(aq)}+\mathrm{H_2O(l)}\rightleftharpoons\mathrm{HCO_3^-(aq)}+\mathrm{H_3O^+(aq)}}
$$

### QA.6

#### Solution

En prenant les valeurs numériques des concentrations à l’équilibre en $\mathrm{mol\,L^{-1}}$, et avec l’eau liquide comme solvant, on obtient

$$
\boxed{K_{a1}=\frac{[\mathrm{HCO_3^-}]_{\mathrm{eq}}\,[\mathrm{H_3O^+}]_{\mathrm{eq}}}{[\mathrm{CO_2,H_2O}]_{\mathrm{eq}}}}
$$

### QA.7

#### Solution

Dans la même convention de concentration, la définition du pH donne

$$
[\mathrm{H_3O^+}]_{\mathrm{eq}}=10^{-\mathrm{pH}}
$$

On isole le quotient demandé dans l’expression de $K_{a1}$.

$$
\frac{[\mathrm{HCO_3^-}]_{\mathrm{eq}}}{[\mathrm{CO_2,H_2O}]_{\mathrm{eq}}}=\frac{K_{a1}}{10^{-\mathrm{pH}}}
$$

$$
\frac{[\mathrm{HCO_3^-}]_{\mathrm{eq}}}{[\mathrm{CO_2,H_2O}]_{\mathrm{eq}}}\simeq \frac{4{,}3\times10^{-7}}{10^{-4{,}8}}
$$

Le quotient vaut environ $0{,}027$, en dessous de $0{,}040$. **L’eau est très acide selon le critère du sujet.**

## Partie B — Analyse des ions chlorure dans l’eau du robinet

### QB.1

#### Solution

On prélève l’échantillon avec une **pipette jaugée de $50{,}00\,\mathrm{mL}$**, munie d’une propipette.

### QB.2

#### Solution

```text
Burette graduée fixée sur un support
Solution de nitrate d’argent contenant les ions Ag⁺
                    │
                  Robinet
                    ↓ ajout goutte à goutte
Bécher contenant 50,00 mL d’eau du robinet ramenée à pH 7
Ions Cl⁻ de l’échantillon et ions CrO₄²⁻ des trois gouttes d’indicateur
Barreau aimanté dans le bécher
Agitateur magnétique sous le bécher
```

### QB.3

#### Solution

Avant l’équivalence, les ions argent ajoutés précipitent préférentiellement avec les ions chlorure et forment le chlorure d’argent blanc $\mathrm{AgCl(s)}$. Une fois les ions chlorure consommés, le premier léger excès d’ions argent forme avec le chromate un précipité rouge de chromate d’argent.

$$
2\,\mathrm{Ag^+(aq)}+\mathrm{CrO_4^{2-}(aq)}\longrightarrow\mathrm{Ag_2CrO_4(s)}
$$

L’apparition de la teinte orangée prévue dans le protocole **repère l’équivalence**. Le chromate de potassium est l’indicateur coloré.

### QB.4

#### Solution

L’équation support est

$$
\mathrm{Ag^+(aq)}+\mathrm{Cl^-(aq)}\longrightarrow\mathrm{AgCl(s)}
$$

Les proportions stœchiométriques sont de 1 pour 1. À l’équivalence, pour un volume $V$ d’échantillon, on a

$$
C_{\mathrm{Cl^-}}V=C_{\mathrm{Ag^+}}V_e
$$

$$
C_{\mathrm{Cl^-}}=\frac{C_{\mathrm{Ag^+}}V_e}{V}
$$

$$
C_{\mathrm{Cl^-}}=\frac{2{,}0\times10^{-3}\times 4{,}6}{50{,}00}\,\mathrm{mol\,L^{-1}}
$$

Le résultat avant arrondi est $1{,}84\times10^{-4}\,\mathrm{mol\,L^{-1}}$. La concentration en masse s’en déduit.

$$
C_m=M_{\mathrm{Cl}}C_{\mathrm{Cl^-}}
$$

$$
C_m\simeq 35{,}5\times 1{,}84\times10^{-4}\,\mathrm{g\,L^{-1}}
$$

On trouve environ $6{,}5\,\mathrm{mg\,L^{-1}}$, en dessous de la limite de $250\,\mathrm{mg\,L^{-1}}$. **L’échantillon respecte le critère de l’énoncé pour les ions chlorure.**

### QB.5

#### Solution

- **Irritation de la peau ou des yeux par projection de solution de chromate.** Porter une blouse, des gants adaptés et des lunettes de protection.
- **Toxicité pour le milieu aquatique en cas de rejet.** Recueillir les mélanges et précipités du dosage dans un récipient prévu pour les déchets chimiques contenant du chrome et de l’argent.

## Partie C — Étude du fluide caloporteur dans le chauffe-eau solaire

### C.1 — Étude du propylène glycol

### QC.1.1

#### Solution

Le propylène glycol porte deux groupes hydroxyle sur des carbones saturés. La **fonction alcool** est donc présente deux fois. Il s’agit du propane-1,2-diol.

### QC.1.2

#### Solution

Le **spectre n° 1** présente une large bande d’absorption entre $3200$ et $3600\,\mathrm{cm^{-1}}$, caractéristique de la liaison $\mathrm{O{-}H}$ d’un alcool engagé dans des liaisons hydrogène.

Il présente aussi des bandes dans le domaine des liaisons $\mathrm{C{-}H}$ de carbones tétraédriques, entre $2800$ et $3000\,\mathrm{cm^{-1}}$. La forte absorption du spectre n° 2 vers $1700\,\mathrm{cm^{-1}}$ indique un carbonyle, absent de la molécule étudiée.

### QC.1.3

#### Solution

Le carbone chargé positivement est lié à $\mathrm{H}$, $\mathrm{CH_3}$ et $\mathrm{CH_2OH}$. Il porte trois doublets liants et aucun doublet non liant. En VSEPR, il est de type $AX_3$ et possède une **géométrie trigonale plane**, avec des angles proches de $120^\circ$.

### QC.1.4

#### Solution

Sur le document-réponse, les deux flèches courbes se tracent sur les réactifs.

Le schéma reprend le réactif de l’annexe avec la liaison $\mathrm{C{-}Br}$ à l’horizontale. Seul le doublet libre qui participe à la réaction est représenté.

$$
\begin{array}{l}
\mathrm{H{-}}\overset{-}{\mathrm{O}}\overset{\displaystyle\curvearrowright}{\mathord{:}\;\underset{\displaystyle\vert}{\mathrm{C}}}\mathrm{H_2}\overset{\displaystyle\curvearrowright}{\mathrm{{-}Br}}\\
\phantom{\mathrm{H{-}O}\mathord{:}\;}\mathrm{CH(OH)CH_3}
\end{array}
$$

1. Du **doublet libre de l’oxygène** de l’ion hydroxyde $\mathrm{HO^-}$ vers le **carbone terminal de droite**, porteur du brome.
2. Du **trait de la liaison $\mathrm{C{-}Br}$** vers **l’atome de brome**, qui part sous forme de $\mathrm{Br^-}$.

L’ion hydroxyde attaque du côté opposé au brome. La formation de la liaison $\mathrm{C{-}O}$ et la rupture de la liaison $\mathrm{C{-}Br}$ sont simultanées. Pour le 2-bromopropan-1-ol nommé dans l’énoncé, les mêmes flèches s’appliquent au carbone central, qui porte alors le brome.

### C.2 — Étude du chauffage du fluide caloporteur

### QC.2.1

#### Solution

La source primaire d’énergie est **le Soleil**. Le corps de chauffe absorbe l’énergie de son rayonnement.

### QC.2.2

#### Solution

Le corps de chauffe cède de l’énergie au fluide par **transfert thermique**. La chaleur passe par conduction au contact de la paroi et est transportée par convection forcée dans le fluide mis en mouvement par la pompe.

### QC.2.3

#### Solution

Le volume écoulé en une durée $\Delta t$ vaut $D_V\Delta t$. La masse correspondante est

$$
m=\rho_{\mathrm{fluide}}D_V\Delta t
$$

$$
m=1{,}02\times 20{,}0\times 1{,}00\,\mathrm{kg}
$$

Il circule **$20{,}4\,\mathrm{kg}$** de fluide en une heure.

### QC.2.4

#### Solution

$$
Q=mc(\theta_s-\theta_e)
$$

$$
Q=20{,}4\times3900\times(35{,}2-14{,}9)\,\mathrm J
$$

Le fluide reçoit **environ $1{,}62\times10^6\,\mathrm J$** en une heure.

### QC.2.5

#### Solution

La puissance thermique reçue est l’énergie reçue par unité de temps.

$$
P_{\text{reçue}}=\frac{Q}{\Delta t}
$$

$$
P_{\text{reçue}}\simeq\frac{1{,}615\times10^6}{3600}\,\mathrm W
$$

Le fluide reçoit une puissance thermique **d’environ $449\,\mathrm W$**.

### QC.2.6

#### Solution

On rapporte la puissance thermique reçue par le fluide à la puissance absorbée par le corps de chauffe.

$$
\eta=\frac{P_{\text{reçue}}}{P_{\text{absorbée}}}
$$

$$
\eta\simeq\frac{449}{830}
$$

Le rendement est **d’environ $54\,\%$**, ce qui est voisin de $55\,\%$.

### QC.2.7

#### Solution

**Environ $54\,\%$ de la puissance absorbée par le corps de chauffe est transmise au fluide.** En régime établi, les $46\,\%$ restants correspondent aux pertes thermiques vers l’environnement.

## Bilan

Le toit et la pluviométrie retenus donnent environ cinq remplissages annuels de la cuve. Le retard de l’écho permet de déterminer la distance à la surface puis de vérifier que le point de pompage est immergé. La pluie est très acide selon le critère de la partie A. L’eau du robinet titrée respecte la limite en ions chlorure. Le corps de chauffe transmet au fluide un peu plus de la moitié de la puissance qu’il absorbe.
