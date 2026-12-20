# BTS Environnement nucléaire — sous e42 bts environnement nucleaire juin 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/03008b65216947723db101324ffa7c5c2825d065#diff-38b2da46b558e359b310b3aec83b669bf2d880e0e49bbfc172e380e4299e6586) |

## Présentation du sujet

La sous-épreuve U42 dure quatre heures et a pour coefficient 3. Elle étudie la mise en place de trois blocs transformateurs Augier lors d’un remplacement de générateurs de vapeur. La partie A porte sur l’intégration des transformateurs, le dimensionnement de la charpente, le bridage et le profil anti-ballant. Les deux études de la partie B portent sur les protections électriques et la commande d’un variateur du pont polaire.

Les 30 questions sont traitées dans l’ordre du sujet. Chaque solution indique le repère à retrouver dans l’énoncé ou sur le document-réponse.

## Partie A — Analyse et dimensionnement des composants mécaniques

### Q1

#### Solution

**A1.1.** **Approcher** le transformateur du caisson (A21), le **positionner** dans le caisson (A22), puis le **brider en position** (A23). Ces trois étapes décomposent la fonction A2 du DT3.

### Q2

#### Solution

**A1.2.** La fonction A21 concerne les **blocs n° 2 et n° 3**, dont les transformateurs sont approchés au pont polaire avec contrôle anti-ballant. Le DT3 indique un acheminement par roulage sur la dalle pour le n° 1.

### Q3

#### Solution

**A1.3.** Cases à compléter sur le DR1 d’après les DT4 à DT7.

| Case du DR1 | Élément ou disposition |
|---|---|
| S2211 | Caillebotis en appui sur les longerons et les traverses, support des rails amovibles. |
| S2221 | Rails fixes **RF** dans le caisson. |
| S2223 | Cavaliers de bridage **CA** des rails fixes sur les traverses. |
| S22232 (FT2232) | Ajouter la traverse **T2** sous les galets gauches. |
| S22412 | Longeron extérieur **L2** côté mur. |
| S22422 | Doublages **D1** de T1 et **D2** de T2. |
| S231 | Quatre pattes de bridage **Z** sur les entretoises des rails fixes, serrées côté galets par les écrous de fixation des galets. |

### Q4

#### Solution

**A2.1.** Pour une force verticale de module $F$ à l’abscisse $a$ sur la traverse d’appuis A et B de portée $L$, le moment maximal est atteint dans la section sous la charge. Le formulaire de la page 4 donne son module.

$$M(a)=\frac{Fa(L-a)}{L}$$

Le produit $a(L-a)$ est maximal pour $a=L/2$. **La position défavorable est le milieu C, à $1\,095\ \mathrm{mm}$ de A.**

### Q5

#### Solution

**A2.2.** Le transformateur repose par deux files de galets sur les deux traverses doublées T1 + D1 et T2 + D2. On répartit symétriquement la surcharge totale entre elles.

$$\boxed{F=\frac{1\,345\times10}{2}\ \mathrm{N}}$$

**Une traverse supporte une surcharge de $6\,725\ \mathrm{N}$.**

### Q6

#### Solution

**A2.3.** Avec la charge centrée, chaque appui reprend $F/2$. Le moment fléchissant maximal est en C.

$$M_{\max}=\frac{FL}{4}$$

$$\boxed{M_{\max}\simeq 3{,}68\ \mathrm{kN}\cdot\mathrm{m}}$$

La hauteur de la section doublée est de $200\ \mathrm{mm}$. La fibre extrême est à $0{,}100\ \mathrm{m}$ de l’axe neutre et le moment quadratique $I_{Gz}$ vaut $8{,}57\times10^{-6}\ \mathrm{m^4}$.

$$|\sigma|_{\max}=\frac{M_{\max}|y|_{\max}}{I_{Gz}}$$

$$\boxed{|\sigma|_{\max}\simeq43{,}0\ \mathrm{MPa}}$$

### Q7

#### Solution

**A2.4.** Le coefficient de sécurité sur la contrainte normale est le rapport de la limite élastique du S235 à la contrainte maximale.

$$s=\frac{R_e}{|\sigma|_{\max}}$$

$$s\simeq5{,}47$$

La limite de flèche vaut $2\,190/200$, soit $10{,}95\ \mathrm{mm}$. **Le doublage convient sous la répartition retenue.** Le coefficient dépasse 5 et la flèche donnée, $1{,}25\ \mathrm{mm}$, est inférieure à la limite.

### Q8

#### Solution

**A3.1.** Ouvrir une encoche en U sur l’aile haute de chacune des deux pattes arrière, dans l’axe du roulage et du côté de l’entrée du caisson. Les deux ailes basses restent boulonnées sur l’entretoise arrière des rails fixes.

```text
                       ______________________
                      /                     /
                     /____                 /
 Tige du galet  --->      )               /    aile haute
                   ______/               /
                  /_____________________/
                  |                     |      âme
              ____|_____________________|
             /     o               o   /       aile basse
            /_________________________/        fixée à l’entretoise RF
```

La patte opposée est symétrique, avec l’ouverture également tournée vers l’arrivée du transformateur. La tige de fixation du galet entre dans l’encoche par translation, sous la rondelle de l’écrou desserré. En position contre les butées BP, le serrage immobilise l’ensemble. La modification permet de boulonner les pattes sur l’entretoise avant l’insertion.

### Q9

#### Solution

**A4.1.** À la fin de la première accélération, le chariot est au palier de demi-vitesse sur la courbe de la page 5.

$$V_D=\frac{14}{60}\ \mathrm{m}\cdot\mathrm{s}^{-1}$$

$$\boxed{V_D\simeq0{,}2333\ \mathrm{m}\cdot\mathrm{s}^{-1}}$$

$$V_B=\frac{V_D}{2}$$

$$\boxed{V_B\simeq0{,}1167\ \mathrm{m}\cdot\mathrm{s}^{-1}}$$

### Q10

#### Solution

**A4.2.** Le chariot part du repos et l’accélération constante sur AB vaut $0{,}10\ \mathrm{m}\cdot\mathrm{s}^{-2}$.

$$t_1=\frac{V_B}{a}$$

$$\boxed{t_1\simeq1{,}167\ \mathrm{s}}$$

### Q11

#### Solution

**A4.3.** Le début C de la seconde accélération est séparé de A d’une demi-période d’oscillation libre. Les deux accélérations de même pente durent chacune $t_1$, car elles produisent le même gain de vitesse.

$$\boxed{t_2=\frac{T}{2}}$$

$$t_2=5{,}115\ \mathrm{s}$$

$$t_3=t_2+t_1$$

$$\boxed{t_3\simeq6{,}282\ \mathrm{s}}$$

### Q12

#### Solution

**A4.4.** L’aire sous la courbe jusqu’à $t_3$ est la somme d’un triangle sur AB, d’un rectangle sur BC et d’un trapèze sur CD.

$$x_3=\frac{V_Bt_1}{2}+V_B(t_2-t_1)+\frac{V_B+V_D}{2}(t_3-t_2)$$

Avec les vitesses issues de $14\ \mathrm{m}\cdot\mathrm{min}^{-1}$ et $t_3$ fixé à $6{,}280\ \mathrm{s}$ pour cette question, les trois déplacements valent environ $0{,}0681$, $0{,}4606$ et $0{,}2039\ \mathrm{m}$.

$$\boxed{x_3\simeq0{,}733\ \mathrm{m}}$$

### Q13

#### Solution

**A4.5.** Le déplacement DE s’obtient en retranchant du trajet total les déplacements AD et EF. Sur DE, la vitesse est constante et vaut $V_D$.

$$t_4-t_3=\frac{15\ \mathrm{m}-x_3-1{,}193\ \mathrm{m}}{V_D}$$

$$\boxed{t_4-t_3\simeq56{,}03\ \mathrm{s}}$$

Avec le $t_3$ imposé à la question précédente et une durée de freinage $T$ lue sur le profil de la partie A4, on obtient les temps suivants.

$$\boxed{t_4\simeq62{,}31\ \mathrm{s}}$$

$$t_5=t_4+T$$

$$\boxed{t_5\simeq72{,}54\ \mathrm{s}}$$

## Partie B — Mise en place automatisée et raccordement des blocs AUGIER

## B1 — Justification des protections électriques des blocs AUGIER

### Q14

#### Solution

**B1.1.1.** Le câble RGV B121 est en **cuivre** et comporte **cinq conducteurs de $25\ \mathrm{mm^2}$ chacun**, dont un vert-jaune de protection. La liaison triphasée est constituée des trois phases, du neutre et du conducteur PE. Le DT10 indique **27 m** de câble entre RGV 002TB et RGV 034CR.

### Q15

#### Solution

**B1.1.2.** Selon le modèle additif de l’énoncé, la somme des impédances données est la suivante.

$$Z_{\Sigma}=Z_a+Z_c$$

$$Z_{\Sigma}=40{,}3\times10^{-3}\ \Omega$$

Si cette somme désigne l’impédance de boucle entre phases, le modèle donne directement le courant suivant.

$$I_{\mathrm{cc}}=\frac{400\ \mathrm{V}}{Z_{\Sigma}}$$

$$\boxed{I_{\mathrm{cc}}\simeq9{,}93\ \mathrm{kA}}$$

Si les impédances sont données **par phase**, deux phases sont parcourues en série pour un défaut biphasé. Le défaut triphasé équilibré se calcule, lui, avec la tension simple.

$$I_{\mathrm{cc,2}}=\frac{400\ \mathrm{V}}{2Z_{\Sigma}}$$

$$I_{\mathrm{cc,2}}\simeq4{,}96\ \mathrm{kA}$$

$$I_{\mathrm{cc,3}}=\frac{400\ \mathrm{V}}{\sqrt{3}Z_{\Sigma}}$$

$$I_{\mathrm{cc,3}}\simeq5{,}73\ \mathrm{kA}$$

**Dans ces lectures, le pouvoir de coupure de 25 kA de 201JA est supérieur au courant calculé pour le défaut en aval du câble.**

### Q16

#### Solution

**B1.2.1.** Au secondaire du RGV 002 TR, le point étoile est directement relié à la terre. Les masses du tableau RGV 002TB portent leur propre liaison à la terre sur le DT10. Le schéma représente donc un **régime TT au secondaire**. Le couplage Dyn11 du DT9 est cohérent avec un primaire en triangle et un secondaire en étoile à neutre sorti.

### Q17

#### Solution

**B1.2.2.** La puissance apparente vaut $400\ \mathrm{kVA}$ et la tension composée nominale au primaire est de $6{,}6\ \mathrm{kV}$.

$$I_{1n}=\frac{S}{\sqrt{3}\,U_1}$$

$$\boxed{I_{1n}\simeq35{,}0\ \mathrm{A}}$$

### Q18

#### Solution

**B1.2.3.** Dans le tableau DT11, la tension de service de $6{,}6\ \mathrm{kV}$ correspond à la série de tension nominale $7{,}2\ \mathrm{kV}$. Le premier calibre proposé au-dessus de $35{,}0\ \mathrm{A}$ est **63 A**. La référence **avec percuteur** est **55814**, à raison d’un fusible par phase.

### Q19

#### Solution

**B1.2.4.** Le DT11 indique un pouvoir de coupure de $50\ \mathrm{kA}$ efficaces pour ce modèle. **Il est supérieur au courant de court-circuit primaire estimé à $16\ \mathrm{kA}$.**

### Q20

#### Solution

**B1.2.5.** On porte le courant d’appel estimé sur l’axe horizontal logarithmique du DT11.

$$I_{\mathrm{appel}}=10I_{1n}$$

$$I_{\mathrm{appel}}\simeq350\ \mathrm{A}$$

L’intersection avec la courbe du fusible de 63 A se projette sur l’axe des temps **entre $1{,}5\ \mathrm{s}$ et $2\ \mathrm{s}$ environ**. Une pointe assimilée à une surintensité constante de 350 A doit être plus brève que ce temps de fusion moyen lu sur l’abaque.

## B2 — Gestion d’un des quatre variateurs des moteurs du pont polaire

### Q21

#### Solution

**B2.1.1.** Le DR2 donne un diamètre de galet $D$ de $0{,}63\ \mathrm{m}$ et un rapport de réduction $R$ de $1/203{,}6$. Pour les vitesses angulaires du galet et du rotor, puis la fréquence de rotation du rotor, on utilise les relations suivantes.

$$\omega_g=\frac{2V_g}{D}$$

$$\omega_r=\frac{\omega_g}{R}$$

$$n=\frac{\omega_r}{2\pi}$$

À 50 Hz, la vitesse synchrone du moteur est de $1\,500\ \mathrm{tr}\cdot\mathrm{min}^{-1}$, soit $25\ \mathrm{tr}\cdot\mathrm{s}^{-1}$. Le moteur a **deux paires de pôles**, et son glissement nominal est celui-ci.

$$g=\frac{1\,500-1\,440}{1\,500}$$

$$g=0{,}04$$

Avec $n_s=f_s/p$ et $n=(1-g)n_s$, la fréquence et la tension de consigne s’obtiennent par les relations suivantes.

$$f_s=\frac{pn}{1-g}$$

$$U=10\frac{f_s-\mathrm{LSP}}{\mathrm{HSP}-\mathrm{LSP}}$$

Le numérateur de la formule de fréquence sur le DR2 doit donc comporter $p n$. Pour les trois consignes du document, avec $\mathrm{LSP}=0\ \mathrm{Hz}$ et $\mathrm{HSP}=50\ \mathrm{Hz}$, on complète ainsi le tableau.

| $V_g$ ($\mathrm{m}\cdot\mathrm{s}^{-1}$) | $\omega_g$ ($\mathrm{rad}\cdot\mathrm{s}^{-1}$) | $\omega_r$ ($\mathrm{rad}\cdot\mathrm{s}^{-1}$) | $n$ ($\mathrm{tr}\cdot\mathrm{s}^{-1}$) | $f_s$ (Hz) | $U$ (V) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0,116 | 0,37 | ≈ 75,4 | 12 | 25 | 5 |
| 0,233 | 0,74 | 150,79 | 24 | 50 | 10 |

Sans le palier intermédiaire, les deux rampes de $1{,}160\ \mathrm{s}$ du DR4 donnent **Acc = $2{,}320\ \mathrm{s}$**. La rampe de E à F, repérée de $t_4$ à $t_5$ sur le profil de la page 7, donne **Dec = $10{,}229\ \mathrm{s}$**.

### Q22

#### Solution

**B2.1.2.** Le DR2 donne $7\,500\ \mathrm{W}$ de puissance utile, un rendement de 0,98 et un facteur de puissance de 0,86. La tension composée nominale vaut $400\ \mathrm{V}$.

$$P_{\mathrm{abs}}=\frac{P_u}{\eta}$$

$$I_n=\frac{P_{\mathrm{abs}}}{\sqrt{3}\,U_n\cos\varphi}$$

Le réglage thermique suit le courant nominal du moteur. Les trois cases du DR2 sont donc les suivantes.

| $P_{\mathrm{abs}}$ (W) | $I_n$ (A) | Réglage $I_{\mathrm{th}}$ (A) |
|---:|---:|---:|
| 7 653 | 12,84 | **12,8** |

### Q23

#### Solution

**B2.2.** Sur le DR3, relier les points suivants.

| Liaison | Bornes à relier |
|---|---|
| Consigne analogique | Broche 1 de la voie de sortie 10 de l’automate (%QW0.10) vers AI1 du variateur. Relier le 0 V de référence analogique à COM. |
| Commun des sorties de sens | +24 V du variateur vers la borne 25 du module DMZ28DR. |
| Avant | Borne 22 (%Q2.1) vers LI1. |
| Arrière | Borne 23 (%Q2.2) vers LI2. |

Sur le module d’entrées, raccorder l’alimentation 24 V aux bornes 17 (+24 V) et 18 (0 V). Chaque contact reçoit le +24 V de cette alimentation. L’autre borne du contact rejoint l’entrée affectée ci-dessous.

| Contact | Adresse | Borne |
|---|---|---:|
| Rearm | %I1.2 | 3 |
| Manubar_auto | %I1.7 | 8 |
| Bp_av | %I1.10 | 11 |
| Bp_ar | %I1.13 | 14 |
| Au_barre, contact à ouverture | %I1.14 | 15 |

### Q24

#### Solution

**B2.3.1.** La **branche gauche** du DR4 est celle du **mode manuel**. La **branche droite** est celle du **mode automatique anti-ballant**. Le retour de l’étape 22 à l’étape 1 se fait lorsque le sélecteur quitte le mode automatique, soit quand **Mode vaut 0**. La transition de 28 à 29 intervient après la décélération **de $10\,229\ \mathrm{ms}$ à partir de l’activation de X28**.

### Q25

#### Solution

**B2.3.2.1.** Sur le DR5, une graduation représente $100\ \mathrm{ms}$. En prenant pour origine l’axe de gauche et en prolongeant le redémarrage du comptage figuré sur le DR5, on trace les signaux comme suit.

| Signal | Intervalles ou événements où le signal est à 1 |
|---|---|
| %X1 | Après le réarmement jusqu’à $0{,}30\ \mathrm{s}$, puis de $1{,}00$ à $1{,}10\ \mathrm{s}$ et de $2{,}80\ \mathrm{s}$ au passage en automatique vers $2{,}85\ \mathrm{s}$. |
| %X2 | De $0{,}30$ à $0{,}50\ \mathrm{s}$ lors de l’appui avant, puis de $1{,}10$ à $2{,}30\ \mathrm{s}$ lors de l’appui arrière en manuel. |
| %TM0.IN | De $0{,}30$ à $1{,}00\ \mathrm{s}$ et de $1{,}10$ à $2{,}80\ \mathrm{s}$, par X2 puis X3. Le nouvel appui en automatique le fait remonter via X23 vers $2{,}90\ \mathrm{s}$. |
| %TM0.Q = %M250 | Impulsion à $1{,}00\ \mathrm{s}$, puis niveau 1 de $1{,}60$ à $2{,}30\ \mathrm{s}$ pendant X2, puis impulsion à $2{,}80\ \mathrm{s}$. |
| %X3 | De $0{,}50$ à $1{,}00\ \mathrm{s}$, puis de $2{,}30$ à $2{,}80\ \mathrm{s}$. |

Les impulsions marquent les franchissements de 3 vers 1. Le premier appui avant dure seulement $0{,}20\ \mathrm{s}$, de sorte que la sortie avant reste à 0. La sortie arrière est active de $1{,}60$ à $2{,}30\ \mathrm{s}$ en manuel.

Le tracé prérempli redémarre le comptage à l’entrée de X3. Le listing DT12 maintient l’entrée du TON à 1 lors du passage de X2 à X3. Si l’on suit seulement le listing, sans repartir de zéro, X3 s’achève dès $0{,}80\ \mathrm{s}$ ; au second passage à $2{,}30\ \mathrm{s}$, %TM0.Q est déjà à 1 et X3 ne dure qu’un cycle automate.

### Q26

#### Solution

**B2.3.2.2.** À la retombée de %Q2.0, le frein à manque de courant s’applique alors que la vitesse du moteur est encore élevée. **Le frein statique travaille en frottement en mouvement**, avec risque d’échauffement, d’usure accélérée et de détérioration. **La charge suspendue se met à osciller** sous l’effet des changements rapides de vitesse, aggravés par le serrage prématuré du frein.

### Q27

#### Solution

**B2.4.1.** Repérer le front du signal « frein statique » sur le tracé inférieur de la page 10. Au même instant, le tracé tachymétrique est à environ un demi-carreau au-dessus de son niveau à l’arrêt. Cela représente environ $25\ \mathrm{V}$ sur le calibre de $50\ \mathrm{V}$ par carreau.

$$N=\frac{U_{\mathrm{tachy}}}{0{,}06\ \mathrm{V}/(\mathrm{tr}\cdot\mathrm{min}^{-1})}$$

**La vitesse du moteur à l’activation du frein est de l’ordre de $400\ \mathrm{tr}\cdot\mathrm{min}^{-1}$.**

### Q28

#### Solution

**B2.4.2.** Affecter le relais programmable à la fonction **seuil de fréquence atteint**, soit **r2 = FtA** dans le DT8. Régler **Ftd** à une faible fréquence positive correspondant à la vitesse jugée quasi nulle. Le contact normalement ouvert R2A–R2C se ferme au-dessus de ce seuil et s’ouvre en dessous. L’automate obtient l’indication de vitesse quasi nulle en inversant l’état de son entrée reliée à ce contact lorsque le variateur est en service.

### Q29

#### Solution

**B2.5.1.** Un convertisseur de 8 bits dispose de **256 codes**, numérotés de 0 à 255.

$$q=\frac{10{,}24\ \mathrm{V}}{2^8}$$

$$\boxed{q=0{,}040\ \mathrm{V}}$$

La première tension non nulle, correspondant au code 1, vaut **40 mV**.

### Q30

#### Solution

**B2.5.2.** La consigne analogique employée par le DR2 vaut $5\ \mathrm{V}$ à demi-vitesse, $10\ \mathrm{V}$ à pleine vitesse et $0\ \mathrm{V}$ pour demander l’arrêt. Le code à écrire est le quotient de la tension voulue par le quantum $q$.

$$C_1=\frac{5\ \mathrm{V}}{q}$$

$$\boxed{C_1=125}$$

$$C_2=\frac{10\ \mathrm{V}}{q}$$

$$\boxed{C_2=250}$$

La constante de décélération vaut **0**. Compléments à inscrire au DR4.

| Étape | Action |
|---|---|
| 24 | Affecter à Consi_vitesse la valeur Vitesse_moitie, soit Constante1 (125). |
| 26 | Affecter à Consi_vitesse la valeur Vitesse_max, soit Constante2 (250). |
| 28 | Affecter 0 à Consi_vitesse pour lancer la rampe de décélération. |

## Bilan

La traverse doublée satisfait les deux critères mécaniques avec une surcharge centrée de $6\,725\ \mathrm{N}$ par traverse. L’aire du profil de vitesse donne un trajet de 15 m en environ 72,54 s pour la partie A4. Les pouvoirs de coupure du disjoncteur et des fusibles dépassent les courants de défaut calculés ou donnés pour les cas étudiés. La commande distingue la consigne de vitesse, l’état du mouvement et l’alimentation du frein.
