# Bac technologique STI2D — Corrigé — sti2d nc2018 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a9d84d08cb78ea2836553fd86efd00960813ba24#diff-b4e9be8ac732524c26b6dfa67da6e97f03450592042ab92449a146fc49742f97) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux, d’une durée de 4 heures, étudie le tramway de Reims. La première partie examine le service rendu, le bilan énergétique et environnemental de la rame Citadis 302, sa motorisation et sa supervision. La seconde, indépendante, vérifie le dimensionnement d’un élément du support de caténaire.

## PARTIE 1 — Analyse du fonctionnement d’une rame de tramway Citadis 302

### Q1.1

#### Solution

Les **passagers** et le **pilote** sont les acteurs principaux. Les **stations**, les **rails** et le **réseau électrique** sont les acteurs secondaires non humains. Le lien « include » indique que « Stopper la rame » fait partie du scénario « Autoriser le déplacement ». L’arrêt à la station est obligatoire pour permettre la montée et la descente des passagers.

### Q1.2

#### Solution

| Axe | Apports du tramway |
| --- | --- |
| Environnemental | En remplaçant des bus diesel, la traction électrique évite les gaz d’échappement liés à ces trajets dans les rues desservies. Le dossier souligne aussi la réduction du bruit et les plantations d’arbres, de fleurs et de gazon. |
| Social | L’offre de transport facilite les déplacements. Le réaménagement de l’espace public améliore les cheminements piétons, notamment grâce à des trottoirs élargis. |
| Économique | Le chantier génère de l’activité pour les entreprises de travaux publics. Le réaménagement des circulations peut réduire les encombrements et renforcer l’attractivité des quartiers desservis. |

### Q1.3

#### Solution

Sur le DT4, le palier de vitesse va de $14$ à $94\ \mathrm{s}$. Sa durée vaut $80\ \mathrm{s}$. L’énergie électrique absorbée à puissance constante est le produit de la puissance par la durée.

$$E_{\text{palier}}=P_{\text{palier}}\,\Delta t$$

$$E_{\text{palier}}=214\times80\ \mathrm{kJ}$$

$$E_{\text{palier}}=17\,120\ \mathrm{kJ}$$

Un kilowattheure vaut $3\,600\ \mathrm{kJ}$, d’où **environ 4,76 kWh**.

### Q1.4

#### Solution

L’énergie de freinage est récupérée. Elle est comptée négativement dans l’énergie nette fournie à la rame sur le trajet type.

$$E_{\text{trajet}}=E_{\text{DEM}}+E_{\text{palier}}+E_{\text{FREIN}}$$

$$E_{\text{trajet}}=(5\,495+17\,120-1\,650)\ \mathrm{kJ}$$

$$E_{\text{trajet}}=20\,965\ \mathrm{kJ}$$

$$\boxed{E_{\text{trajet}}\approx5{,}82\ \mathrm{kWh}}$$

### Q1.5

#### Solution

Dans le tableau de l’énoncé, le facteur associé à l’électricité produite en France en 2013 est $f_{\mathrm{CO_2}}=0{,}069\ \mathrm{kg\,CO_2e/kWh}$. Pour le trajet type d’une rame, les émissions liées à la production de l’électricité valent

$$m_{\mathrm{CO_2e}}=f_{\mathrm{CO_2}}\,E_{\text{trajet}}$$

$$\boxed{m_{\mathrm{CO_2e}}\approx0{,}40\ \mathrm{kg\,CO_2e}}$$

### Q1.6

#### Solution

En grammes de $\mathrm{CO_2}$ par kilomètre et par passager, le graphique donne environ **30 pour le métro**, **100 pour le bus**, **140 pour la voiture moyenne** et **315 pour le 4×4 de luxe**. Avec **53 g par kilomètre et par passager**, le tramway émet moins que le bus qu’il remplace et que les deux véhicules particuliers représentés. Le métro a le plus faible niveau d’émissions dans cette comparaison. À Reims, le coût des travaux et les vestiges archéologiques du sous-sol compliqueraient son implantation.

### Q1.7

#### Solution

| Liaison du DR1 | Forme de l’énergie |
| --- | --- |
| Réseau ERDF → transformateur HTB → transformateur HTA → redresseur | Électrique alternative à chaque liaison |
| Redresseur → ligne aérienne → onduleurs 1 et 2 | Électrique continue |
| Onduleur 1 → moteurs 1 et 2 | Électrique alternative |
| Onduleur 2 → moteurs 3 et 4 | Électrique alternative |
| Chaque moteur → son réducteur → son essieu → les roues | Mécanique à chaque liaison |

### Q1.8

#### Solution

Sur le DR2, tracer la verticale d’abscisse $0{,}3$. À cette abscisse, l’intersection avec la courbe à quatre moteurs donne une force maximale d’environ **100 kN**. Les courbes à deux et à un moteur atteignent respectivement environ $50$ et $25\ \mathrm{kN}$. Le besoin au démarrage correspond à l’ordonnée $80\ \mathrm{kN}$. **Seule la configuration à quatre moteurs dépasse ce seuil** dans le cas d’adhérence défavorable retenu.

### Q1.9

#### Solution

À vitesse constante, la force de traction compense la résistance $F=14{,}2\ \mathrm{kN}$. La puissance aux roues vaut $Fv$. Avec quatre moteurs qui se partagent l’effort et un rendement $\eta_R$ pour chaque réducteur, la puissance mécanique fournie par un moteur vaut

$$P_m=\frac{Fv}{4\eta_R}$$

$$P_m=\frac{14\,200\,(38/3{,}6)}{4\times0{,}85}\ \mathrm{W}$$

$$\boxed{P_m\approx44{,}1\ \mathrm{kW}}$$

### Q1.10

#### Solution

Le rendement du moteur rapporte la puissance mécanique fournie à la puissance électrique absorbée.

$$\eta_M=\frac{P_m}{P_{\text{élec}}}$$

$$\eta_M\approx\frac{44{,}1}{47{,}4}$$

$$\boxed{\eta_M\approx0{,}93}$$

### Q1.11

#### Solution

Les rendements du moteur et du réducteur se multiplient.

$$\eta_g=\eta_M\eta_R$$

$$\eta_g\approx0{,}93\times0{,}85$$

$$\boxed{\eta_g\approx0{,}79}$$

### Q1.12

#### Solution

Le schéma donne **35 %** pour la chaîne du bus, du gazole fourni à la station-service jusqu’aux roues, contre environ **79 %** pour l’ensemble moteur–réducteur du tramway. Au point de fonctionnement étudié, la chaîne représentée pour le tramway convertit donc en puissance mécanique utile une part plus importante de la puissance qu’elle reçoit. L’écart tient surtout au moteur à combustion interne du bus, dont une grande part de l’énergie du gazole est perdue en chaleur. Les frontières ne sont toutefois pas identiques. La chaîne du tramway part de l’électricité absorbée par le moteur et ne compte pas les pertes des transformateurs, du redresseur et des onduleurs, que le sujet ne chiffre pas.

### Q1.13

#### Solution

D’après le DT7, le capteur LM92 couvre la plage **de −55 °C à +130 °C**.

### Q1.14

#### Solution

Les exemples de températures positives du DT7 ont leur bit de signe à zéro. Pour une température positive, **$D_{15}=0$**.

### Q1.15

#### Solution

On écarte les bits d’état $D_2$ à $D_0$. Le bit de signe est nul et les douze bits de valeur donnent `0011 1010 1100`, soit `03AC` en hexadécimal. La valeur décimale s’obtient à partir des chiffres hexadécimaux A et C, qui valent respectivement 10 et 12.

$$N=3\times16^2+10\times16+12$$

$$N=940$$

Avec un quantum $q=0{,}0625\ ^\circ\mathrm{C}$, la température lue est

$$\theta=Nq$$

$$\boxed{\theta=58{,}75\ ^\circ\mathrm{C}}$$

### Q1.16

#### Solution

Sur le chronogramme du DR3, chaque niveau est maintenu sur une période $T$. Les fronts se placent aux frontières des créneaux dont les bits diffèrent.

| Rang du bit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bit | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 |
| Niveau | $+V$ | $+V$ | $-V$ | $+V$ | $-V$ | $-V$ | $-V$ | $+V$ | $-V$ | $+V$ |

### Q1.17

#### Solution

Un bit est transmis pendant une durée $T=2\ \mathrm{\mu s}$.

$$D=\frac{1}{T}$$

$$D=\frac{1}{2\times10^{-6}}\ \mathrm{bit\,s^{-1}}$$

$$\boxed{D=500\ \mathrm{kbit\,s^{-1}}}$$

### Q1.18

#### Solution

Le signal du DR3 représente `101111111000000111101`. Un **0** est inséré après le bit d’origine **7**, à l’issue des cinq `1` des rangs 3 à 7. Un **1** est inséré après le bit d’origine **14**, à l’issue des cinq `0` des rangs 10 à 14. Les crochets repèrent les bits ajoutés dans la trame transmise.

```text
1011111 [0] 1100000 [1] 0111101
```

La trame obtenue comporte **23 bits**. Le signal d’origine est tracé jusqu’au rang 21 sur le DR3.

### Q1.19

#### Solution

Le LM92 mesure la température du moteur dans la plage spécifiée et transmet la mesure par I²C à la carte de contrôle. Le bus CAN différentiel l’achemine ensuite vers la supervision embarquée. Le *bit-stuffing* introduit des transitions qui facilitent la synchronisation du récepteur et dont le contrôle permet de repérer des violations de la règle de codage. L’ensemble permet de **suivre la température et de signaler les défauts** au conducteur et à la maintenance.

### Q1.20

#### Solution

Le Citadis 302 renforce l’offre de transport collectif sur des axes où les bus étaient saturés. Sa traction électrique, associée à la récupération au freinage, limite l’énergie électrique nette prélevée à environ **5,82 kWh** sur le trajet type. Avec le mix français retenu dans le sujet, son bilan d’émissions d’usage par passager-kilomètre est plus favorable que celui du bus. Sur les lignes remplacées, il évite les gaz d’échappement des bus diesel, classés cancérogènes par le CIRC (DT2), et il est silencieux (DT3). Il répond donc aussi à l’objectif de santé posé en introduction de la partie 1. Les **quatre moteurs** satisfont le besoin d’effort au démarrage avec l’adhérence étudiée. À $38\ \mathrm{km\,h^{-1}}$, la chaîne moteur–réducteur a un **rendement d’environ 79 %**. La mesure de température et sa transmission permettent la surveillance en exploitation.

## PARTIE 2 — Ligne de contact pour l’alimentation en énergie

### Q2.1

#### Solution

Le DT8 donne une masse linéique $\mu=1{,}52\ \mathrm{kg\,m^{-1}}$ et une portée $L=25\ \mathrm m$. La masse de la caténaire entre deux supports vaut

$$m=\mu L$$

$$m=38\ \mathrm{kg}$$

Son poids a pour intensité

$$P=mg$$

$$P=38\times9{,}81\ \mathrm N$$

$$\boxed{P\approx373\ \mathrm N}$$

### Q2.2

#### Solution

Dans le DT9, l’action de la caténaire est modélisée par une force appliquée en $D$. Elle est verticale et descendante, donc sa seule composante non nulle est $-373\ \mathrm N$ sur l’axe $y$ orienté vers le haut. Son moment en $D$ est nul puisque sa droite d’action passe par $D$. Dans la base du DT9, le torseur s’écrit avec la résultante à gauche et le moment à droite.

$$\left\{\mathcal T_{\text{caténaire}\to 1}\right\}_D=\begin{pmatrix}0&0\\-373&0\\0&0\end{pmatrix}$$

### Q2.3

#### Solution

Le rétreint (2), de poids négligé, subit seulement les deux actions des pivots en $A$ et en $C$. L’équilibre des forces impose des résultantes de même intensité et de sens opposés. À l’équilibre, le moment en $A$ de la force appliquée en $C$ est nul puisque la force en $A$ a elle-même un moment nul en ce point. La droite d’action de la force en $C$ passe donc par $A$. **Les deux forces sont portées par la droite $(AC)$.**

### Q2.4

#### Solution

Sur le DR4, le poids équivalent du bras et de la caténaire est de $1\,230\ \mathrm N$ en $G$. Sa verticale coupe la droite $(AC)$ en $I$. Le bras est en équilibre sous trois forces non parallèles, donc leurs droites d’action sont concourantes en $I$. La réaction en $B$ est ainsi portée par $(BI)$.

À l’échelle de $200\ \mathrm N$ par centimètre, tracer le poids vertical vers le bas sur $6{,}15\ \mathrm{cm}$. Depuis sa pointe, tracer la réaction en $B$ selon $(BI)$ vers le haut et la droite, puis fermer le triangle par l’action en $C$ parallèle à $(AC)$ vers le haut et la gauche. Les longueurs lues sont $8{,}9\ \mathrm{cm}$ pour la réaction en $B$ et $9{,}4\ \mathrm{cm}$ pour l’action en $C$.

$$\boxed{\lVert\vec B_{0\to1}\rVert\approx1\,780\ \mathrm N}$$

$$\boxed{\lVert\vec C_{2\to1}\rVert\approx1\,880\ \mathrm N}$$

### Q2.5

#### Solution

Le rétreint tire le bras vers $A$ au point $C$. Par action et réaction, le bras tire le rétreint en $C$ dans le sens de $A$ vers $C$. L’action en $A$ est opposée. Les forces tendent donc à écarter les deux extrémités du rétreint dans son axe. **Il est sollicité en traction simple.**

### Q2.6

#### Solution

Le maximum de l’échelle des contraintes équivalentes du DT9 vaut environ $26{,}26\times10^6\ \mathrm{N\,m^{-2}}$. Puisqu’un mégapascal correspond à un million de pascals, on lit

$$\boxed{\sigma_{\max}\approx26{,}26\ \mathrm{MPa}}$$

### Q2.7

#### Solution

La limite élastique donnée au DT9 vaut $R_e\approx203{,}94\ \mathrm{MPa}$. Le coefficient de sécurité est le rapport entre cette limite et la contrainte maximale calculée par la simulation.

$$s=\frac{R_e}{\sigma_{\max}}$$

$$s\approx\frac{203{,}94}{26{,}26}$$

$$\boxed{s\approx7{,}77}$$

### Q2.8

#### Solution

La contrainte maximale est environ 7,8 fois plus faible que la limite élastique. **Le rétreint dispose donc d’une marge importante vis-à-vis de la plastification dans le cas de charge étudié.** Cette marge contribue à la sécurité des usagers passant sous le support et au maintien de la caténaire en position.

## Bilan

Sur le trajet type, la récupération au freinage abaisse l’énergie électrique nette à environ 5,82 kWh. Le choix de quatre moteurs répond au besoin d’effort au démarrage, et la supervision exploite les mesures transmises sur le réseau de la rame. Le support de caténaire est vérifié en isolant le bras et le rétreint, puis en comparant la contrainte maximale simulée à la limite élastique.
