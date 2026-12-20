# BTS Environnement nucléaire — sous e42 bts environnement nucleaire juin 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f7d0686aa581d6dbb05269e6d4a2031c82bb090f#diff-3622e9139beb878e9cecce8f3b913b0d0a19d92c420fce21412329056520e600) |

## Présentation du sujet

L’unité U4.2, « Détermination et justification de choix techniques » (4 h, coefficient 3), porte sur un **broyeur de déchets de très faible activité**. Deux rangées de couteaux contrarotatifs réduisent le volume des déchets avant leur chute dans un fût. Un presseur hydraulique facilite leur prise.

Les 21 questions concernent successivement le levage du corps de coupe, la motorisation, la détection d’un bourrage et la commande du débourrage et du presseur. Les tracés, grilles et listes de repères donnent les réponses à reporter sur DR1 à DR5.

## 1 — Étude de la manutention du broyeur

### Q1.1

#### Solution

L’écart horizontal entre une fourche et l’ancrage correspondant vaut la moitié de la différence des entraxes.

$$
\begin{aligned}
a &= \frac{1\,330-e}{2} \\
a &= \frac{1\,330-600}{2} \\
a &= 365\ \mathrm{mm}
\end{aligned}
$$

À déport fixé, l’angle avec la verticale diminue lorsque la longueur augmente. La limite de $45^\circ$ donne donc la longueur minimale.

$$
\begin{aligned}
L_{\min} &= \frac{a}{\sin 45^\circ} \\
L_{\min} &\simeq 516{,}19\ \mathrm{mm}
\end{aligned}
$$

Il faut **au moins 517 mm** pour une longueur exprimée au millimètre entier.

### Q1.2

#### Solution

Pour les élingues de $1\,000\ \mathrm{mm}$, on obtient

$$
\begin{aligned}
\beta &= \arcsin\left(\frac{a}{L}\right) \\
\beta &= \arcsin(0{,}365) \\
\beta &\simeq 21{,}4^\circ
\end{aligned}
$$

**L’inclinaison respecte la limite de 45°** par rapport à la verticale.

### Q1.3

#### Solution

La masse du corps de coupe sans motoréducteur est de $3\,200\ \mathrm{kg}$. Avec la pesanteur de l’énoncé, le poids est vertical, dirigé vers le bas, de norme

$$
\begin{aligned}
P &= mg \\
P &= 3\,200\times 10\ \mathrm{N} \\
P &= \boxed{32\,000\ \mathrm{N}}
\end{aligned}
$$

### Q1.4

#### Solution

**DR1 — Bilan sur le demi-bloc.** Les deux tensions ont la même norme $F$ et font chacune un angle de $21{,}4^\circ$ avec la verticale. Le demi-poids agit en $G$.

```text
Force        Point    Sens              Direction       Norme (N)
f1/0         A1       Haut et droite    Élingue 1           8 593
f2/0         B1       Haut et gauche    Élingue 2           8 593
Demi-poids   G        Bas               Verticale         16 000
```

Dans le modèle symétrique, les trois supports sont concourants sur la verticale de $G$. Le bilan des forces du demi-bloc s’écrit

$$
\vec f_{1/0}+\vec f_{2/0}+\frac{\vec P}{2}=\vec 0
$$

Les composantes horizontales se compensent. L’équilibre vertical impose

$$
\begin{aligned}
2F\cos\beta &= \frac{P}{2} \\
F &= \frac{P}{4\cos\beta} \\
F &\simeq 8\,593\ \mathrm{N}
\end{aligned}
$$

À l’échelle de DR1, tracer le demi-poids sur **64 mm** vers le bas. Par ses extrémités, mener les parallèles aux deux élingues et fermer le triangle des forces. Chaque côté oblique mesure **34,4 mm** environ. Les ancrages $A_2$ et $B_2$ supportent le même effort par symétrie.

### Q1.5

#### Solution

Le coefficient de sécurité s’applique à la tension d’une élingue. La capacité minimale exprimée en kilogrammes vaut

$$
\begin{aligned}
\mathrm{CMU}_{\min} &= \frac{3F}{g} \\
\mathrm{CMU}_{\min} &\simeq 2\,578\ \mathrm{kg}
\end{aligned}
$$

Il faut donc une capacité d’au moins **2,58 t par point d’ancrage** en arrondissant au centième de tonne supérieur.

### Q1.6

#### Solution

Le premier calibre suffisant de DT1 est **3 000 kg**, associé à la couleur jaune et au code C. La référence 4821 correspond aux sangles doubles à deux boucles standard.

**On retient les quatre élingues jaunes de 1 000 mm, référence 4821, code C.** Le tableau de stock de DT1 en recense exactement quatre à cette longueur.

### Q1.7

#### Solution

La manille droite à axe à œil de **référence 5220, code F**, a une CMU de **3 250 kg**. Elle couvre la charge calculée et la capacité de l’élingue choisie. Le code E est limité à $2\,000\ \mathrm{kg}$.

## 2 — Étude de la motorisation du broyeur

### Q2.1

#### Solution

Le repère **015220** de l’éclaté DT3 correspond, dans la nomenclature DT2, au **motoréducteur 22 kW 311 R3 81.1 FZ P180 BO LM BN180L4 B5**.

- **013240** est le pignon moteur de module 10, marqué Z21, soit **21 dents**.
- **013240 01** est le pignon mené de module 10, marqué Z41, soit **41 dents**.

### Q2.2

#### Solution

Avec les données de calcul de Q2.1, soit $22{,}2\ \mathrm{kW}$ et $1\,400\ \mathrm{tr/min}$, la puissance mécanique vérifie $P_m=C_m\omega_m$.

$$
\begin{aligned}
\omega_m &= \frac{2\pi N_m}{60} \\
\omega_m &\simeq 146{,}61\ \mathrm{rad/s} \\
C_m &= \frac{P_m}{\omega_m} \\
C_m &\simeq 151{,}4\ \mathrm{N\,m}
\end{aligned}
$$

En sortie du réducteur, la puissance vaut $\eta_r P_m$ et la vitesse angulaire vaut $r\omega_m$.

$$
\begin{aligned}
C_r &= \frac{\eta_r}{r}C_m \\
C_r &= 0{,}94\times 81{,}1\times\frac{22\,200\times 60}{2\pi\times 1\,400}\ \mathrm{N\,m} \\
C_r &\simeq 11\,544\ \mathrm{N\,m}
\end{aligned}
$$

**Le couple passe de 151,4 N·m à 11,54 kN·m.**

### Q2.3

#### Solution

Pour l’effort tangentiel appliqué en $M$, le bras de levier est $OM=0{,}14025\ \mathrm{m}$. Avec le couple imposé sur la roue menée, on trouve

$$
\begin{aligned}
T_{c/t} &= \frac{C_{01}}{OM} \\
T_{c/t} &= \frac{22\,000}{0{,}14025}\ \mathrm{N} \\
T_{c/t} &\simeq 156\,863\ \mathrm{N}
\end{aligned}
$$

Le couteau exerce donc **environ 157 kN** sur la tôle, vers le bas pour le couteau supérieur du croquis. La réaction de la tôle est opposée.

### Q2.4

#### Solution

La surface de coupe indiquée sur DT2 mesure $49\times 5{,}5\ \mathrm{mm^2}$. On prend la longueur $L=49\ \mathrm{mm}$, confirmée par la vue de côté. La section d’inox cisaillée est $Le$. Le sujet fixe $s=2$ et $R_c=500\ \mathrm{N/mm^2}$.

$$
\begin{aligned}
T_{c/t} &> Le\,sR_c \\
e &< \frac{T_{c/t}}{L\,sR_c} \\
e &< \frac{22\,000}{0{,}14025\times49\times2\times500}\ \mathrm{mm}
\end{aligned}
$$

La borne vaut environ **3,20 mm**. La condition est stricte. Pour des tôles d’épaisseur entière en millimètres, on retient **3 mm au maximum**. La cote de 40 mm du détail A donnerait une borne moins restrictive, voisine de 3,92 mm, et le même choix au millimètre entier.

## 3 — Étude du réglage du dispositif de contrôle du bourrage (1)

Le seuil de bourrage est fixé à 54 A en marche avant. Le traitement doit commencer si le blocage persiste au-delà de 0,8 s.

## 3.1 — Le moteur du broyeur M1

### Q3.1

#### Solution

DT6 indique un réseau triphasé de 400 V à 50 Hz. Dans DT4, la ligne de **22 kW et 144 N·m** désigne le moteur BN 180L 4. La colonne du courant nominal sous 400 V donne

$$
\boxed{I_n=44\ \mathrm{A}}
$$

## 3.2 — La protection thermique par disjoncteur

### Q3.2.1

#### Solution

À la ligne 22 kW sous 400/415 V de DT4, on choisit pour D1 le **disjoncteur magnétothermique GV3P50**. Sa plage de réglage thermique est **37 à 50 A**. Elle contient le courant nominal de M1, qui fixe le réglage.

$$
\boxed{I_r=44\ \mathrm{A}}
$$

Le seuil magnétique indiqué pour cette référence est de 700 A.

### Q3.2.2

#### Solution

L’abscisse à placer sur DR2 est le multiple du courant de réglage

$$
\begin{aligned}
x &= \frac{I_{\mathrm{bourrage}}}{I_r} \\
x &= \frac{54}{44} \\
x &\simeq 1{,}23
\end{aligned}
$$

Entre les repères 1,05 et 1,5, tracer la verticale d’abscisse 1,23 jusqu’à la courbe triphasée équilibrée à chaud, puis l’horizontale vers l’axe des temps. On lit **de l’ordre d’un quart d’heure**, entre les graduations 10 et 20 minutes sur cette branche très raide.

C’est le **déclencheur thermique** qui réagit. Les 54 A sont très inférieurs au seuil magnétique. **D1 est trop lent pour déclencher le débourrage à 0,8 s** et reste chargé de protéger le moteur.

## 3.3 — La détection par module de surveillance associé à l’automate programmable Zélio

### Q3.3.1

#### Solution

Les calibres 40 et 50 A saturent avant 54 A. On choisit **60 A**. Sur la plage de 0 à 60 A, le convertisseur fournit 0 à 10 V.

$$
\begin{aligned}
U_s &= \frac{10\ \mathrm{V}}{60\ \mathrm{A}}\,I_{\mathrm{moteur}} \\
U_s(54\ \mathrm{A}) &= 9\ \mathrm{V}
\end{aligned}
$$

Ainsi, **le seuil de 54 A correspond à 9 V**. Au-delà de 60 A, la sortie reste à 10 V.

### Q3.3.2

#### Solution

L’entrée **IC du Zélio SR3 B261BD est configurée en analogique 0–10 V**. Les liaisons à tracer sur DR3 d’après DT5 à DT7 sont les suivantes.

```text
Phase 3L1 (KM1/KM2) ──> IN [ fenêtre de C1 ] OUT ──> L1 (DEM)

+24 V ──┬── borne 1 de C1
        └── + du Zélio
  0 V ──┬── borne 3 de C1
        └── − du Zélio

C1   7 (0–10 V) ─────── IC du Zélio
C1   9 (0 V)    ─────── commun − des entrées analogiques
```

Seul le conducteur 3L1 traverse le capteur, sans contact électrique avec son bornier. La borne 8, sortie en courant, reste libre. DT5 représente les fils de mesure sous un blindage relié à la terre, sur 10 m au maximum.

### Q3.3.3

#### Solution

Le calibre 60 A impose la troisième ligne de plage d’entrée du tableau DR2. La sortie est en tension, de 0 à 10 V, et le courant moteur mesuré est alternatif.

```text
        SW1   SW2   SW3   SW4   SW5
ON       X           X           X
OFF            X           X
```

Dans l’ordre SW1 à SW5, le réglage est **ON, OFF, ON, OFF, ON**.

## 4 — Étude du réglage du dispositif de contrôle du bourrage (2)

Les deux GRAFCET de DR4 distinguent le blocage du moteur et le défaut de désarmement des disjoncteurs.

## 4.1 — Étude du cycle de fonctionnement. Étude de la gestion de défauts du bourrage

### Q4.1.1

#### Solution

**DR4 — Gsd_m.** La surveillance du blocage ne s’exerce qu’en broyage. À la détection du blocage, l’étape 21 lance la temporisation 1 de 0,8 s et met M100 à 0.

**Réceptivités**

- **21 → 24, branche gauche.** Réceptivité : `/Moteur bloqué`. Le moteur se débloque avant que le blocage ne dépasse 0,8 s.
- **21 → 22.** Réceptivité : `Moteur bloqué` et `fin tempo 1`. Le moteur reste bloqué et la temporisation 1 est terminée.
- **22 → 23.** La machine est à l’arrêt et la temporisation 2 de 3 s est terminée.
- **23 → 24.** Réceptivité imprimée sur DR4 : `fin tempo 3`. Le broyeur est déjà en marche arrière à cette étape.
- **Sortie de 24.** Réceptivité à compléter sur DR4 : `1` (retour sans condition à la surveillance). La marche avant du broyeur est rétablie (M3).

**Actions**

- **Étape 23.** Commander le débourrage en **marche arrière**, `Broy_AR` (Q2), et lancer la temporisation 3 de 2,5 s.
- **Étape 24.** Reprendre ou maintenir le broyage en **marche avant**, `Broy_AV` (Q1), et affecter 1 à M100.

En quittant 23, l’ordre arrière cesse. La reprise avant intervient après arrêt de l’inversion, sans simultanéité des deux ordres. Si le blocage se reproduit en marche avant, un nouveau cycle commence.

### Q4.1.2

#### Solution

**DR4 — Gsd_dd.** Le signal `def_dnd` apparaît si le deuxième essai immédiat de désarmement échoue lui aussi. L’étape 200 incrémente le compteur C1 une fois par front montant de ce signal. La présélection de DT8 vaut 3.

**Réceptivités**

- **200 → 201.** `M100` et $\mathrm{C1}>0$. Le retour à la normale interrompt une série d’un ou deux défauts.
- **200 → 202.** `/M100` et $\mathrm{C1}\geq 3$. Le compteur atteint sa présélection sans reprise normale.
- **202 → retour direct à 200.** Appui sur `Bp_debourrage` (i5) au plus tard 2 min après l’activation de 202.
- **202 → 203.** Deux minutes se sont écoulées depuis l’activation de 202 sans appui sur le bouton.

L’étape 201 remet le compteur à zéro, ce qui interrompt la série. Au **troisième défaut consécutif**, 202 allume le voyant « ORDRE DE DÉBOURRAGE » et remet C1 à zéro. À défaut d’intervention dans les **120 s**, 203 affecte 1 à « arrêt sur défaut désarmement ». Les retours de 201 et 203 ont la réceptivité 1.

## 4.2 — Étude du circuit hydraulique

### Q4.2.1

#### Solution

**DR5 — Nomenclature du circuit de DT9.**

1. **Vérin hydraulique double effet à simple tige.** Il convertit l’énergie hydraulique en mouvement de descente et de remontée du presseur.
2. **Limiteur de débit unidirectionnel réglable avec clapet anti-retour.** Il règle le débit dans un sens et laisse le passage libre dans l’autre. Les deux limiteurs règlent les vitesses de descente et de remontée.
3. **Pressostat réglable.** Il commute un contact électrique au franchissement d’un seuil de pression sur la conduite côté fond.
4. **Électrodistributeur 4/3 à deux bobines, centré par ressorts, centre tandem.** Il oriente le débit vers l’une ou l’autre chambre. Au neutre, il isole les chambres et relie la pompe au réservoir.
5. **Limiteur de pression réglable.** Il dérive l’huile vers le réservoir lorsque la pression atteint le tarage et limite ainsi la pression du circuit.
6. **Prise de pression à clapet anti-retour.** Elle permet de contrôler la pression de refoulement. Le clapet obture la prise en l’absence d’appareil de mesure.
7. **Groupe hydraulique avec réservoir, filtre d’aspiration, moteur et pompe.** Le moteur de 1,5 kW entraîne la pompe qui aspire l’huile filtrée et fournit 8,4 L/min. Le réservoir stocke l’huile et recueille les retours.

### Q4.2.2

#### Solution

La coupure met les deux bobines hors tension. Les ressorts ramènent le **distributeur 4 au centre**. Dans cette position, l’orifice de pression P communique avec le retour T et les deux voies A et B du vérin sont obturées.

L’huile est emprisonnée dans les chambres. **Le vérin 1 s’arrête et conserve sa position** dans le modèle sans fuite du schéma.

## Bilan

Le levage conduit à quatre élingues jaunes de 1 m et de 3 t chacune. Pour l’inox étudié, l’épaisseur limite calculée est voisine de 3,20 mm. Le module C1 fournit 9 V à 54 A, ce qui permet au Zélio de traiter un blocage prolongé bien avant le déclenchement thermique. Le cycle prévoit 3 s d’arrêt et 2,5 s d’inversion. Le retour au centre du distributeur immobilise le presseur en cas de coupure.
