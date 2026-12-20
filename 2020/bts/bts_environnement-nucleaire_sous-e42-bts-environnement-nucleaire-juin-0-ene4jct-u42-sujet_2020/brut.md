# BTS Environnement nucléaire — sous e42 bts environnement nucleaire juin 0 — ene4jct u42 sujet 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2020/bts/bts_environnement-nucleaire_sous-e42-bts-environnement-nucleaire-juin-0-ene4jct-u42-sujet_2020/brut.md) |

## Présentation du sujet

La sous-épreuve U42 « Détermination et justification de choix techniques » dure quatre heures et a pour coefficient 3. Elle étudie le remplacement de la vanne papillon RRA 013 VP par le modèle 7600-8, après la détérioration de l’ancien disque obturateur.

La partie A porte sur les fonctions du circuit de refroidissement du réacteur à l’arrêt (RRA) et de la vanne. La partie B vérifie la résistance de l’axe, puis étudie l’actionneur et sa puissance. La partie C traite de la mesure de débit, du choix de l’automate et du raccordement de la chaîne de température.

## Partie A — Analyse et compréhension

### QA1

#### Solution

Sur l’actigramme A-0 du DR1, les flux et la fonction du circuit RRA sont les suivants.

| Emplacement | Inscription |
| --- | --- |
| Flèche entrante à gauche | Eau chaude du circuit primaire, prélevée dans la branche chaude de la boucle 2 |
| Bloc A-0 | **Refroidir l’eau du circuit primaire pour évacuer la puissance résiduelle du réacteur à l’arrêt** |
| Flèche sortante à droite | Eau refroidie, refoulée dans les branches froides des boucles 1 et 3 |
| Énergie | Électricité pour le pompage et air comprimé pour la commande de la vanne étudiée |
| Données de contrôle et de réglage | Conditions de mise en service à l’arrêt, consignes de débit et de température |
| Moyen | Circuit RRA |

### QA2

#### Solution

La fonction principale est de **moduler le débit d’eau dans la branche équipée de la vanne**, en faisant varier l’ouverture du papillon. La matière d’œuvre entrante est l’eau du circuit RRA en amont de la vanne. La matière d’œuvre sortante est l’eau du même circuit en aval de la vanne, au débit réglé.

### QA3

#### Solution

En fonctionnement normal, la vanne est actionnée par **l’énergie pneumatique de l’air comprimé**. Le volant permet une manœuvre mécanique manuelle en cas d’urgence.

### QA4

#### Solution

| Emplacement dans l’actigramme du DR1 | Inscription |
| --- | --- |
| Flèche entrante à gauche | Eau du circuit RRA en amont de la vanne |
| Bloc | **Régler le débit d’eau du circuit RRA** |
| Flèche sortante à droite | Eau du circuit RRA en aval, au débit réglé |
| Flèche supérieure de gauche | Énergie pneumatique fournie par l’air comprimé |
| Données de contrôle et de réglage | Ordre d’ouverture issu de la régulation de débit |
| Moyen | Vanne RRA 013 VP |

## Partie B — Étude du pompage des effluents du circuit RRA

## Partie B1 — Étude du disque obturateur repère 2 de la vanne RRA 013 VP

### QB1.1

#### Solution

La pression uniforme $p$ s’exerce perpendiculairement au disque fermé de diamètre $d_2$. La norme de la résultante vaut

$$
F_{P/2}=\frac{p\pi d_2^2}{4}
$$

Avec $p=2{,}0\times10^6\ \mathrm{Pa}$ et $d_2=0{,}198\ \mathrm{m}$, on obtient

$$
\boxed{F_{P/2}\simeq61{,}6\ \mathrm{kN}}
$$

### QB1.2

#### Solution

L’axe est cisaillé dans deux plans. Chaque section circulaire de diamètre $d_3=25{,}4\ \mathrm{mm}$ a une aire $\pi d_3^2/4$, soit environ $507\ \mathrm{mm^2}$. L’aire totale est

$$
S_3=2\frac{\pi d_3^2}{4}
$$

$$
\boxed{S_3\simeq1{,}01\times10^3\ \mathrm{mm^2}}
$$

### QB1.3

#### Solution

Avec l’effort de cisaillement imposé de $60\ \mathrm{kN}$, la contrainte moyenne sur les deux sections est

$$
\tau=\frac{F_{\mathrm{cisaillement}}}{S_3}
$$

En conservant l’aire avant arrondi, on obtient

$$
\boxed{\tau\simeq59{,}2\ \mathrm{MPa}}
$$

### QB1.4

#### Solution

Le DT1 bis identifie l’axe 3 en acier inoxydable **X6 Cr 17**. Le DT4 fait correspondre cette nuance au numéro **1.4016** (AISI 430) et donne sa limite conventionnelle d’élasticité à 0,2 %.

$$
\boxed{R_e=260\ \mathrm{MPa}}
$$

### QB1.5

#### Solution

Pour le coefficient de sécurité $k=2$, la limite pratique au glissement vaut

$$
R_{\mathrm{pg}}=\frac{0{,}5R_e}{k}
$$

$$
R_{\mathrm{pg}}=65\ \mathrm{MPa}
$$

Puisque $59{,}2\ \mathrm{MPa}<65\ \mathrm{MPa}$, **l’axe satisfait le critère de résistance au cisaillement** dans le modèle de l’énoncé.

## Partie B2 — Étude de l’actionneur du disque

### QB2.1

#### Solution

Dans le DT5, la force tangentielle $\vec F_B$ est perpendiculaire à $AB$. Le bras de levier vaut $AB=78\ \mathrm{mm}$. Pour un couple de norme $C_A=50\ \mathrm{N}\cdot\mathrm{m}$, on a

$$
F_B=\frac{C_A}{AB}
$$

$$
\boxed{F_B\simeq641\ \mathrm{N}}
$$

### QB2.2

#### Solution

Le DT5 donne un angle de $27^\circ$ entre $\vec F_B$ et le sens positif de $z$. La projection demandée vaut

$$
B_{221/206,z}=F_B\cos(27^\circ)
$$

$$
\boxed{\vec B_{221/206}\simeq571\ \mathrm{N}\,\vec e_z}
$$

L’effort est dirigé vers le haut sur le schéma. La norme de l’effort du ressort retenue pour la suite est $571\ \mathrm N$.

### QB2.3

#### Solution

Sur le DR2, tracer l’arc de centre A et de rayon $AB$. Placer B’ sur cet arc après une rotation de $72^\circ$ dans le sens qui abaisse B. Au départ, $AB$ est incliné d’environ $45^\circ$ au-dessus de l’horizontale dirigée vers la gauche. À l’arrivée, $AB'$ est incliné de $27^\circ$ sous cette horizontale, ce qui correspond au DT5.

La trajectoire de C est verticale. Tracer le cercle de centre B’ et de rayon $BC$ pour conserver la longueur de la barre. Son intersection supérieure avec l’axe $z$ donne C’, sous C. Avec l’approximation de barre verticale, l’abaissement de C est celui de B.

$$
\Delta l\simeq AB\bigl(\sin(45^\circ)+\sin(27^\circ)\bigr)
$$

Le segment $CC'$ mesure environ $15\ \mathrm{mm}$ sur le DR2 à l’échelle 1:6. La course réelle vaut donc

$$
\boxed{\Delta l\simeq90\ \mathrm{mm}}
$$

### QB2.4

#### Solution

Avec la relation force–course donnée par le sujet, la raideur vaut

$$
k=\frac{\lVert\vec C_{\mathrm{ressort}/201}\rVert}{\Delta l}
$$

Pour $571\ \mathrm{N}$ et une course d’environ $90\ \mathrm{mm}$, on obtient

$$
\boxed{k\simeq6{,}3\ \mathrm{N}\cdot\mathrm{mm}^{-1}}
$$

### QB2.5

#### Solution

À l’échelle 1:6 du DT6, l’épaisseur du fil est voisine de $3\ \mathrm{mm}$ sur le dessin et le diamètre extérieur du ressort de $20\ \mathrm{mm}$. On lit donc $d\simeq18\ \mathrm{mm}$ et $D_{\mathrm{ext}}\simeq120\ \mathrm{mm}$ en grandeur réelle. Le diamètre moyen passe par les centres des sections du fil.

$$
D=D_{\mathrm{ext}}-d
$$

$$
D\simeq102\ \mathrm{mm}
$$

On compte environ 18 tours sur le tracé, soit de l’ordre de 16 à 18 spires utiles suivant la lecture des extrémités en appui. En isolant le module de Coulomb dans la relation de l’énoncé, on obtient

$$
G=\frac{8knD^3}{d^4}
$$

Avec $k\simeq6{,}3\ \mathrm{N}\cdot\mathrm{mm}^{-1}$, la lecture du plan conduit à

$$
\boxed{G\simeq(8\ \text{à}\ 9)\times10^3\ \mathrm{MPa}}
$$

Ce résultat est près de dix fois inférieur au module d’un acier, voisin de $8\times10^4\ \mathrm{MPa}$. Il ne peut donc pas être retenu comme propriété du matériau. Le calcul est très sensible au diamètre du fil, élevé à la puissance quatre : avec $n\simeq18$ et $D\simeq102\ \mathrm{mm}$, un fil de $10$ à $11\ \mathrm{mm}$ en vraie grandeur, soit environ $1{,}7$ à $1{,}8\ \mathrm{mm}$ sur le dessin au 1:6, redonne l’ordre de grandeur de l’acier. La lecture de $d$ sur le DT6 et le comptage des spires sont donc à reprendre avant de conclure sur le ressort.

### QB2.6

#### Solution

Dans le DT6, la largeur de la plaque 201 dans la coupe axiale est d’environ $62\ \mathrm{mm}$ sur le dessin. Le diamètre pressurisé réel $d_{201}$ est donc voisin de $0{,}37\ \mathrm m$ à l’échelle 1:6. Avec $p_{\mathrm{air}}=2{,}4\times10^5\ \mathrm{Pa}$, l’effort de l’air vaut

$$
F_{\mathrm{air}/201}=p_{\mathrm{air}}\frac{\pi d_{201}^2}{4}
$$

$$
\boxed{F_{\mathrm{air}/201}\simeq2{,}6\times10^4\ \mathrm{N}}
$$

La force est dirigée vers le bas, vers la butée d’ouverture.

## Partie B3 — Étude de la commande du disque

### QB3.1

#### Solution

L’amplitude du déplacement angulaire est $72^\circ$, soit $2\pi/5\ \mathrm{rad}$. Sur la durée maximale de $60\ \mathrm{s}$, la vitesse angulaire moyenne en valeur absolue vaut

$$
\omega=\frac{\theta}{t}
$$

$$
\boxed{\omega\simeq2{,}09\times10^{-2}\ \mathrm{rad}\cdot\mathrm{s}^{-1}}
$$

### QB3.2

#### Solution

Pour des liaisons parfaites, la puissance minimale au disque, au couple $C=50\ \mathrm{N}\cdot\mathrm{m}$, vaut

$$
P_{\mathrm{utile}}=C\omega
$$

$$
\boxed{P_{\mathrm{utile}}\simeq1{,}05\ \mathrm W}
$$

### QB3.3

#### Solution

Le rendement est le rapport de la puissance utile à la puissance fournie au mécanisme. Pour $\eta=0{,}5$, on obtient

$$
P_{\mathrm{fournie}}=\frac{P_{\mathrm{utile}}}{\eta}
$$

$$
\boxed{P_{\mathrm{fournie}}\simeq2{,}1\ \mathrm W}
$$

## Partie C — Étude de la partie commande de la nouvelle vanne

### QC1.1

#### Solution

- **Transmission sur de longues distances.** Le même courant parcourt toute la boucle. L’effet de la résistance des fils reste faible tant que l’émetteur dispose d’une tension suffisante.
- **Bonne immunité aux perturbations** dans les conditions usuelles de câblage industriel.
- **Zéro vivant.** Le débit nul correspond à $4\ \mathrm{mA}$. Un courant voisin de zéro peut signaler une coupure de boucle ou une perte d’alimentation.
- **Alimentation possible par les deux mêmes fils** avec un transmetteur conçu pour fonctionner en boucle deux fils.

### QC1.2

#### Solution

Le **Promag 50P** (DT11 et DT12) est un débitmètre électromagnétique pour liquides. C’est le seul modèle comparé dont la gamme annoncée, de 0 à $9\,600\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$ selon le diamètre, couvre le débit nominal de $910\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$. Il fournit une sortie 4–20 mA.

Les Promag 10D et D 400 sont limités à $4\,700\ \mathrm{dm^3}\cdot\mathrm{min}^{-1}$, soit $282\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$. Les Promag 10H, 50H et H 100 sont limités à $600\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$. La variante du 50P est à dimensionner selon le diamètre nominal, la pression locale et la température de service de la conduite.

### QC1.3

#### Solution

Sur le graphe de la page 10, monter à la verticale depuis $120\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$ jusqu’à la droite, puis se reporter horizontalement sur l’axe des courants. On lit **environ $6{,}1\ \mathrm{mA}$**.

L’interpolation affine entre $(Q_{\min},I_{\min})$ et $(Q_{\max},I_{\max})$ donne

$$
I=I_{\min}+(I_{\max}-I_{\min})\frac{Q-Q_{\min}}{Q_{\max}-Q_{\min}}
$$

Avec $I_{\min}=4\ \mathrm{mA}$, $I_{\max}=20\ \mathrm{mA}$ et la plage de débit 0 à $910\ \mathrm{m^3}\cdot\mathrm{h}^{-1}$, on obtient

$$
\boxed{I(120)\simeq6{,}11\ \mathrm{mA}}
$$

### QC1.4

#### Solution

Le module **TSX AEZ 802** (DT7, page 20) offre les **huit entrées** demandées, une résolution de **12 bits** et une gamme d’entrée en courant **4–20 mA**.

### QC1.5

#### Solution

Le **TSX 37 22 001** (DT8) s’alimente en $100$ à $240\ \mathrm{V}$ alternatif, ce qui inclut le réseau $230\ \mathrm{V}$. Sa sortie analogique intégrée 0–10 V répond au besoin de sortie analogique. Il reçoit la carte **TSX AEZ 802** sur un emplacement libre. Le débitmètre et la sortie du RMPT70BD, configurée en 4–20 mA, utilisent deux de ses voies. Une alimentation $24\ \mathrm{V}$ continu alimente le RMPT70BD.

### QC1.6

#### Solution

Les TSX 37-05, 37-08 et 37-10 présentent des entrées-sorties intégrées tout ou rien et un emplacement disponible en configuration de base. La carte à huit entrées en courant y occupe cet emplacement. Le TSX 37 21 001 dispose de trois emplacements et demande une carte de sortie analogique en plus du module d’entrée. Le TSX 37 22 101 exige une alimentation de $24\ \mathrm{V}$ continu.

Le **TSX 37 22 001** combine l’alimentation directe en $230\ \mathrm{V}$ alternatif, trois emplacements disponibles en configuration de base et la sortie analogique intégrée. Ses voies intégrées sont données sur 8 bits dans le DT7. La résolution de 12 bits requise pour le débit est apportée par le TSX AEZ 802.

### QC1.7

#### Solution

Sur le DR3, compléter les liaisons suivantes.

| Liaison | Raccordement |
| --- | --- |
| Réseau vers alimentation 24 V continu | Relier X2 (phase) à L et X1 (neutre) à N. Utiliser X3 pour la borne de terre de l’alimentation si elle en possède une. |
| Alimentation du RMPT70BD | Relier le +24 V à A1 et le retour 0 V à A2 selon le repérage usuel du module. |
| Sonde PT100 trois fils | Raccorder les deux fils du même côté de l’élément résistif aux bornes prévues pour ce côté dans le montage trois fils. Relier le troisième fil à l’entrée prévue pour l’autre côté. |
| Sortie du RMPT70BD | Relier Vo à l’entrée positive d’une voie courant du TSX AEZ 802 et 0V au commun de cette voie. |
| Réglage | **Noircir la case de droite, 4–20 mA**, et paramétrer la voie du TSX pour cette gamme. |

Le DR3 nomme les fils RL1 à RL3 et les bornes IP1 à IP4. L’affectation exacte des fils aux bornes reste indéterminée dans le dossier, qui donne les caractéristiques du convertisseur aux DT13 et DT14 sans son schéma de raccordement trois fils.

## Bilan

Le calcul de cisaillement donne **$59{,}2\ \mathrm{MPa}$** pour une limite pratique de **$65\ \mathrm{MPa}$**. L’actionneur présente une course d’environ **$90\ \mathrm{mm}$** et demande une puissance minimale d’environ **$2{,}1\ \mathrm W$** avec le rendement retenu. Le **Promag 50P** et le **TSX AEZ 802** assurent la mesure et l’acquisition pour le **TSX 37 22 001**.
