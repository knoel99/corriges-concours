# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/912d3344cf850e4c301688b6ebb8d106e99ffcc9#diff-16db35b34684f63e81542970af444f64833efa265b7f39284575d6b6fb6e7d72) |

## Présentation du sujet

L’épreuve du jeudi 20 juin 2024 dure quatre heures. Les deux parties sont obligatoires et se traitent sur des copies séparées. Les sciences de l’ingénieur (3 h indicatives, coefficient 12) portent sur une attelle motorisée de rééducation de l’épaule. Les sciences physiques (1 h indicative, coefficient 4) comportent deux exercices, sur un accélérateur de protons et sur un chargeur solaire. Les documents-réponses DR1 et DR2 accompagnent la copie de sciences de l’ingénieur.

## Partie 1 — Sciences de l’ingénieur

L’attelle de rééducation d’épaule mobilise passivement le bras du patient. L’étude porte sur le bloc-moteur d’épaule M1 et sur le suivi des exercices.

## Sous-partie 1 — Aptitude à la mise en mouvement du bras du patient

### Q1.1

#### Solution

La liaison entre le sous-ensemble mobile S1 et le bâti S0 est un **pivot d’axe $(O,\vec z)$**. Le mouvement de S1 par rapport à S0 est une **rotation autour de cet axe**.

### Q1.2

#### Solution

Les forces de normes $F_A$ et $F_B$ exercées en A et B, ainsi que le poids appliqué en G, sont dirigées suivant $-\vec y$. Leurs moments en O projetés sur $\vec z$ sont négatifs.

Les distances sont projetées suivant $\vec x$. On note ces projections $d_A$, $d_B$ et $d_G$. Le pivot idéal a un moment axial nul et le couple moteur agit dans le sens positif.

Le théorème du moment statique projeté sur $\vec z$ donne

$$
C_{\mathrm{MR1}}-d_A F_A-d_B F_B-d_G mg=0
$$

D’où, avec les distances exprimées en mètres,

$$
C_{\mathrm{MR1}}=0{,}400\times40+0{,}410\times20+0{,}435\times3{,}1\times10
$$

$$
\boxed{C_{\mathrm{MR1}}\simeq37{,}7\,\mathrm{N\cdot m}}
$$

### Q1.3

#### Solution

Sur la figure 6 du PDF, le point le plus haut de la courbe est légèrement sous la graduation $40\,\mathrm{N\cdot m}$. En le projetant sur les axes, on lit un **couple maximal d’environ $39\,\mathrm{N\cdot m}$** pour une **position angulaire d’environ $95^\circ$**.

### Q1.4

#### Solution

En prenant la mesure expérimentale comme référence,

$$
\varepsilon=\frac{\lvert C_{\mathrm{MR1,exp}}-C_{\mathrm{MR1}}\rvert}{C_{\mathrm{MR1,exp}}}\times100\,\%
$$

$$
\varepsilon\simeq\frac{\lvert39-37{,}7\rvert}{39}\times100\,\%
$$

$$
\boxed{\varepsilon\simeq3{,}3\,\%}
$$

Cet écart est inférieur à 5 %. **Le modèle est valide selon le critère du sujet pour ce chargement.** Des frottements dans la liaison et des incertitudes sur les mesures ou les efforts modélisés peuvent contribuer à l’écart.

### Q1.5

#### Solution

Le bras articulé tourne à $175\,^\circ\mathrm{\cdot min^{-1}}$. Pour convertir sa vitesse, on utilise $\pi/180$ radians par degré et $60$ secondes par minute.

$$
\omega_{\mathrm{MR1}}=175\,\frac{\pi}{180\times60}\,\mathrm{rad\cdot s^{-1}}
$$

$$
\boxed{\omega_{\mathrm{MR1}}\simeq5{,}09\times10^{-2}\,\mathrm{rad\cdot s^{-1}}}
$$

Le rapport de réduction $r$ de la figure 7 vaut $1/6000$ et correspond à la vitesse de sortie divisée par la vitesse d’entrée. Un tour représente $360^\circ$.

$$
N_{\mathrm{M1}}=\frac{175}{360\,r}\,\mathrm{tr\cdot min^{-1}}
$$

$$
\boxed{N_{\mathrm{M1}}\simeq2\,916{,}7\,\mathrm{tr\cdot min^{-1}}}
$$

On retrouve les $2\,916\,\mathrm{tr\cdot min^{-1}}$ annoncés dans la question à moins d’un tour par minute près.

### Q1.6

#### Solution

Avec le rendement $\eta_r$ du réducteur, le rapport des puissances mécaniques s’écrit

$$
\eta_r=\frac{C_{\mathrm{MR1}}\omega_{\mathrm{MR1}}}{C_{\mathrm{M1}}\omega_{\mathrm{M1}}}
$$

En remplaçant le rapport des vitesses angulaires par $r$, on obtient

$$
C_{\mathrm{M1}}=\frac{C_{\mathrm{MR1}}r}{\eta_r}
$$

L’application numérique utilise le couple de dimensionnement de $44\,\mathrm{N\cdot m}$ et le rendement de 24 % de la figure 7.

$$
C_{\mathrm{M1}}=\frac{44}{6000\times0{,}24}\,\mathrm{N\cdot m}
$$

$$
\boxed{C_{\mathrm{M1}}\simeq30{,}6\times10^{-3}\,\mathrm{N\cdot m}}
$$

### Q1.7

#### Solution

Le couple demandé d’environ $30{,}6\,\mathrm{mN\cdot m}$ est inférieur au couple nominal de $87\,\mathrm{mN\cdot m}$. La vitesse demandée d’environ $2\,917\,\mathrm{tr\cdot min^{-1}}$ est inférieure à la vitesse nominale de $6\,300\,\mathrm{tr\cdot min^{-1}}$ (figure 7). **Les deux comparaisons valident le choix du moteur pour le dimensionnement étudié.**

## Sous-partie 2 — Correction de vitesse angulaire

### Q1.8

#### Solution

Le décalage de $-70^\circ$ vaut

$$
\mathrm{dec\_angle}=-70\,\frac{\pi}{180}\,\mathrm{rad}
$$

$$
\boxed{\mathrm{dec\_angle}\simeq-1{,}22\,\mathrm{rad}}
$$

Pour passer des radians aux degrés, on multiplie par $180/\pi$. Pour passer d’une vitesse par seconde à une vitesse par minute, on multiplie par 60. Le coefficient qui transforme une vitesse en radians par seconde en une vitesse en degrés par minute est donc

$$
K=60\,\frac{180}{\pi}
$$

$$
\boxed{K\simeq3\,438}
$$

### Q1.9

#### Solution

Sur la figure 10, on lit le minimum de la courbe pleine de vitesse sur l’axe de gauche. Il est d’environ $140\,^\circ\mathrm{\cdot min^{-1}}$, vers 29 s. Pour une consigne $\omega_{\mathrm c}$ de $175\,^\circ\mathrm{\cdot min^{-1}}$,

$$
\varepsilon_{\mathrm v}=\frac{\omega_{\mathrm c}-\omega_{\min}}{\omega_{\mathrm c}}\times100\,\%
$$

$$
\varepsilon_{\mathrm v}\simeq\frac{175-140}{175}\times100\,\%
$$

$$
\boxed{\varepsilon_{\mathrm v}\simeq20\,\%}
$$

**La tolérance de 5 % est dépassée.** On peut augmenter automatiquement la tension moyenne du moteur lorsque le courant augmente sous l’effet du couple résistant. Cette compensation limite la chute de vitesse.

### Q1.10

#### Solution

Placer le signe **+** à l’entrée $U_V$ et le signe **+** à l’entrée $U_{\mathrm{compens}}$ du bloc A sur le DR1.

$$
\boxed{U_{\mathrm{corr}}=U_V+U_{\mathrm{compens}}}
$$

La tension mesurée $U_R$ augmente avec le courant moteur. Après amplification, sa contribution augmente la tension de commande.

### Q1.11

#### Solution

Le signal MLI est à $12\,\mathrm V$ pendant la fraction $\delta_{90}$ de la période et à $0\,\mathrm V$ le reste du temps. Sa tension moyenne vaut $U_{\mathrm{alim}}\delta_{90}$. D’où

$$
\delta_{90}=\frac{U_{\mathrm{corr,mot}}}{U_{\mathrm{alim}}}
$$

$$
\delta_{90}=\frac{6{,}9}{12}
$$

$$
\boxed{\delta_{90}=57{,}5\,\%}
$$

### Q1.12

#### Solution

Sur la figure 12, le creux de la courbe pleine, lu sur l’axe de droite vers 24 à 25 s, donne environ $172{,}7\,^\circ\mathrm{\cdot min^{-1}}$. La chute maximale par rapport à la vitesse à vide $\omega_0$ vaut

$$
\varepsilon_{\mathrm v}=\frac{\omega_0-\omega_{\min}}{\omega_0}\times100\,\%
$$

$$
\varepsilon_{\mathrm v}\simeq\frac{175-172{,}7}{175}\times100\,\%
$$

$$
\boxed{\varepsilon_{\mathrm v}\simeq1{,}3\,\%}
$$

### Q1.13

#### Solution

La tolérance est de $\pm5\,\%$ autour de $175\,^\circ\mathrm{\cdot min^{-1}}$. La plage autorisée va de $166{,}25\,^\circ\mathrm{\cdot min^{-1}}$ à $183{,}75\,^\circ\mathrm{\cdot min^{-1}}$. Sur la figure 12, la vitesse simulée reste entre environ $172{,}7\,^\circ\mathrm{\cdot min^{-1}}$ et $175\,^\circ\mathrm{\cdot min^{-1}}$. **La compensation statique satisfait l’exigence de vitesse pour l’exercice simulé.**

## Sous-partie 3 — Gestion et suivi des mouvements

### Q1.14

#### Solution

Dans la colonne « Flexion/Extension » de la figure 14, la ligne « Limite inférieure » donne une plage de $20^\circ$ à $175^\circ$. La borne basse est $20^\circ$. Ligne 8 du DR2, écrire **`L_BASSE = 20`**.

### Q1.15

#### Solution

Ligne 15 du DR2, écrire **`clav ← acqClavier()`** pour lire le code de la touche au début du traitement.

### Q1.16

#### Solution

Ligne 20 du DR2, écrire **`limiteInf ← limiteInf - 1`**. Le test qui suit ramène la valeur à `L_BASSE` si celle-ci est franchie.

### Q1.17

#### Solution

Le CAN de 10 bits dispose de $2^{10}$ codes. Sur une plage de $0$ à $5\,\mathrm V$,

$$
q=\frac{U_{\max}-U_{\min}}{2^{10}}
$$

$$
q=\frac{5}{1024}\,\mathrm V
$$

$$
\boxed{q\simeq4{,}88\times10^{-3}\,\mathrm V}
$$

La caractéristique linéaire du potentiomètre (figure 16) donne, pour $\beta$ exprimé en degrés,

$$
U_\beta=\frac{5}{200}\,\beta\,\mathrm V
$$

$$
\boxed{U_{20^\circ}=0{,}50\,\mathrm V}
$$

$$
\boxed{U_{180^\circ}=4{,}50\,\mathrm V}
$$

Avec le quantum non arrondi, on obtient

$$
\frac{U_{20^\circ}}{q}=102{,}4
$$

$$
\frac{U_{180^\circ}}{q}=921{,}6
$$

Par arrondi à l’entier le plus proche, **$N_{20^\circ(10)}=102$** et **$N_{180^\circ(10)}=922$**. Les seuils de décision entre deux codes restent indéterminés. Avec une quantification par partie entière, les codes seraient 102 et 921.

### Q1.18

#### Solution

La prescription prévoit 120 exercices et un enregistrement par exercice. On ajoute la ligne d’en-tête une fois. En comptant 64 octets au maximum par enregistrement, on obtient

$$
V_{\max}=152+30\times4\times64
$$

$$
\boxed{V_{\max}=7\,832\,\text{octets}}
$$

Ce volume représente environ $7{,}8\,\mathrm{ko}$. La clé de $2\,\mathrm{Go}$ offre une capacité de $2\times10^9$ octets, **largement suffisante**, y compris pour une prescription de durée usuelle supérieure.

### Q1.19

#### Solution

Chaque octet nécessite 11 bits sur la liaison UART, soit 1 bit de départ, 8 bits de données, 1 bit de parité et 1 bit d’arrêt. Pour 64 octets, on transmet donc 704 bits. Au débit binaire $D$ donné,

$$
t_{\mathrm{transfert}}=\frac{64\times11}{D}
$$

$$
t_{\mathrm{transfert}}=\frac{704}{9\,600}\,\mathrm s
$$

$$
\boxed{t_{\mathrm{transfert}}\simeq73\,\mathrm{ms}}
$$

Sous l’hypothèse de l’énoncé, **ce délai est très court à l’échelle d’un retrait manuel de la clé USB**.

### Q1.20

#### Solution

**L’attelle permet un suivi d’un patient au fil des séances.** Le réglage des limites personnalise l’exercice et le capteur fournit la position angulaire. Les enregistrements CSV sur la clé dédiée au patient permettent de conserver les données des séances, de comparer les amplitudes et d’ajuster les limites lors des séances suivantes. Le faible volume par enregistrement et le transfert d’environ 73 ms sont compatibles avec ce suivi.

## Partie 2 — Sciences physiques

Les deux exercices sont notés sur 10 points chacun.

## Exercice A — Les accélérateurs de particules au service de la médecine

### Q1

#### Solution

La force électrique sur le proton vérifie

$$
\vec F_{\mathrm e}=q\vec E
$$

La charge $q$ du proton étant positive, la norme vaut

$$
\boxed{F_{\mathrm e}=qE}
$$

### Q2

#### Solution

La force électrique accélère le proton initialement au repos de O vers A. **Les deux vecteurs sont horizontaux et dirigés vers A, suivant le sens positif de l’axe $x$.** Les deux flèches partent de M et se superposent. On choisit des échelles indépendantes pour le champ $\vec E$ et la force $\vec F_{\mathrm e}$.

```text
          y
          ↑
          │           E        │
source ── O · · · •───→────→ · A ──→ x
          │       M        Fₑ  │
      armature O           armature A
```

### Q3

#### Solution

Le champ électrique est dirigé de l’armature positive vers l’armature négative. Il pointe de O vers A, donc **l’armature en O est positive et celle en A est négative**.

### Q4

#### Solution

La force électrique est constante et de même sens que le déplacement $\overrightarrow{OA}$. Le produit scalaire vaut donc

$$
\boxed{W_{O\to A}(\vec F_{\mathrm e})=qEL}
$$

### Q5

#### Solution

En négligeant le poids, le théorème de l’énergie cinétique donne

$$
E_{\mathrm c}(A)-E_{\mathrm c}(O)=qEL
$$

Le proton étant initialement au repos, $E_{\mathrm c}(O)$ est nul. On en déduit

$$
E=\frac{E_{\mathrm c}(A)}{qL}
$$

$$
E=\frac{6{,}4\times10^{-12}}{1{,}6\times10^{-19}\times1{,}0}\,\mathrm{V\cdot m^{-1}}
$$

$$
\boxed{E=4{,}0\times10^7\,\mathrm{V\cdot m^{-1}}}
$$

### Q6

#### Solution

La norme de la force électrique vaut

$$
F_{\mathrm e}=qE
$$

$$
F_{\mathrm e}=1{,}6\times10^{-19}\times4{,}0\times10^7\,\mathrm N
$$

$$
\boxed{F_{\mathrm e}=6{,}4\times10^{-12}\,\mathrm N}
$$

La norme du poids vaut

$$
P=mg
$$

$$
P=1{,}7\times10^{-27}\times9{,}8\,\mathrm N
$$

$$
\boxed{P\simeq1{,}7\times10^{-26}\,\mathrm N}
$$

Le rapport $F_{\mathrm e}/P$ est d’environ $3{,}8\times10^{14}$. **Le poids est bien négligeable devant la force électrique.**

### Q7

#### Solution

Dans le modèle classique, $E_{\mathrm c}(A)=mv_A^2/2$. On isole la vitesse

$$
v_A=\sqrt{\frac{2E_{\mathrm c}(A)}{m}}
$$

$$
v_A=\sqrt{\frac{2\times6{,}4\times10^{-12}}{1{,}7\times10^{-27}}}\,\mathrm{m\cdot s^{-1}}
$$

$$
\boxed{v_A\simeq8{,}7\times10^7\,\mathrm{m\cdot s^{-1}}}
$$

Cette vitesse représente environ $0{,}29\,c$. **Le modèle classique fournit une estimation. Une détermination précise demande de tenir compte des effets relativistes.**

## Exercice B — Chargeur solaire

### Q1

#### Solution

Par **effet photovoltaïque**, un photon suffisamment énergétique absorbé par le silicium peut libérer un électron mobile et laisser un trou. Le champ électrique interne de la cellule sépare ces charges. Leur collecte aux contacts permet d’alimenter le circuit extérieur fermé.

### Q2

#### Solution

Avec $1\,\mathrm{eV}$ correspondant à $1{,}60\times10^{-19}\,\mathrm J$, le seuil d’énergie vaut

$$
\Delta E=1{,}12\times1{,}60\times10^{-19}\,\mathrm J
$$

On utilise la relation de Planck puis la relation entre fréquence et longueur d’onde dans le vide.

$$
f_{\mathrm S}=\frac{\Delta E}{h}
$$

$$
\boxed{f_{\mathrm S}\simeq2{,}70\times10^{14}\,\mathrm{Hz}}
$$

$$
\lambda_{\mathrm S}=\frac{c}{f_{\mathrm S}}
$$

$$
\boxed{\lambda_{\mathrm S}\simeq1{,}1\,\mu\mathrm m}
$$

### Q3

#### Solution

Un photon peut libérer un électron si sa fréquence est au moins $f_{\mathrm S}$, donc si sa longueur d’onde est au plus $\lambda_{\mathrm S}$. Le rayonnement solaire comporte notamment de la lumière visible, de longueurs d’onde inférieures à $1{,}1\,\mu\mathrm m$. **Une partie du spectre solaire fournit donc des photons assez énergétiques pour faire fonctionner le panneau.**

### Q4

#### Solution

Sur l’intervalle observé, le taux de charge augmente de 10 points en cinq intervalles de $2{,}0\,\mathrm{min}$, soit 10 min. En supposant que ce rythme se maintient de 0 à 100 %,

$$
\Delta t_{\mathrm{charge}}=\frac{100}{60-50}\times5\,\Delta t
$$

$$
\boxed{\Delta t_{\mathrm{charge}}\simeq100\,\mathrm{min}}
$$

La durée estimée est **1 h 40 min**, par extrapolation.

### Q5

#### Solution

À $I=0{,}84\,\mathrm A$, la charge électrique transférée pendant la durée estimée vaut

$$
Q_{\mathrm{transf}}=I\,\Delta t_{\mathrm{charge}}
$$

$$
Q_{\mathrm{transf}}=0{,}84\times\frac{100}{60}\,\mathrm{Ah}
$$

$$
Q_{\mathrm{transf}}\simeq1{,}4\times10^3\,\mathrm{mAh}
$$

La fiche technique du téléphone (figure 3) indique $Q_{\mathrm{nom}}=3\,227\,\mathrm{mAh}$. Fournir cette charge à la même intensité donnerait

$$
t_{\mathrm{nom}}=\frac{Q_{\mathrm{nom}}}{I}
$$

$$
t_{\mathrm{nom}}\simeq230\,\mathrm{min}
$$

**La durée extrapolée de 100 min est nettement inférieure à cette estimation à courant constant.** Elle est fondée sur la seule plage de 50 à 60 %. En outre, le courant a été mesuré à l’entrée du téléphone et le courant dans sa batterie peut être différent.

### Q6

#### Solution

On assimile le panneau à un rectangle. Son aire $S$ est le produit de sa longueur par sa largeur. Les dimensions indiquées sont $24{,}2\,\mathrm{cm}$ et $17{,}8\,\mathrm{cm}$ (figure 1).

$$
S=0{,}242\times0{,}178\,\mathrm{m^2}
$$

$$
S\simeq4{,}31\times10^{-2}\,\mathrm{m^2}
$$

L’éclairement énergétique $\Phi$ donne la puissance reçue par unité de surface.

$$
P_{\text{reçue}}=\Phi S
$$

$$
P_{\text{reçue}}=570\times0{,}242\times0{,}178\,\mathrm W
$$

$$
\boxed{P_{\text{reçue}}\simeq24{,}6\,\mathrm W}
$$

### Q7

#### Solution

La puissance électrique fournie au téléphone est

$$
P_{\mathrm{utile}}=UI
$$

$$
P_{\mathrm{utile}}=4{,}8\times0{,}84\,\mathrm W
$$

$$
\boxed{P_{\mathrm{utile}}\simeq4{,}0\,\mathrm W}
$$

### Q8

#### Solution

Le rendement est le rapport de la puissance électrique utile à la puissance lumineuse reçue. Avec les valeurs intermédiaires avant arrondi,

$$
\eta=\frac{P_{\mathrm{utile}}}{P_{\text{reçue}}}
$$

$$
\eta=\frac{4{,}8\times0{,}84}{570\times0{,}242\times0{,}178}
$$

$$
\boxed{\eta\simeq16{,}4\,\%}
$$

**Le rendement obtenu est inférieur d’environ 6 points au rendement annoncé de $22{,}4\,\%$.** La mesure concerne le panneau alimentant ce téléphone dans les conditions de l’essai. L’éclairage, la température et le point de fonctionnement peuvent différer des conditions de la mesure normalisée.

## Bilan

- **Attelle**. Le modèle de couple est compatible avec l’essai et le dimensionnement du motoréducteur. La compensation ramène la chute de vitesse maximale d’environ 20 % à 1,3 %. L’enregistrement sur la clé USB permet le suivi des séances.
- **Accélérateur**. Le champ fournit au proton l’énergie demandée. Sa force domine le poids, et la vitesse calculée atteint environ 29 % de la célérité de la lumière.
- **Chargeur solaire**. Le rayonnement solaire contient des longueurs d’onde adaptées au silicium. Le rendement estimé pour la charge étudiée est d’environ 16,4 %.
