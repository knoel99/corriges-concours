# Bac technologique STI2D — Le sujet de Nouvelle Calédonie STI2D au format Pdf pour une lecture rapide 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2015/bac-technologique/bac-technologique_sti2d_le-sujet-de-nouvelle-caledonie-sti2d-au-format-pdf-pour-une-lecture-rapide_2015/brut.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (4 h, coefficient 8) porte sur le robot de traite autonome Astronaut A3 et son intégration dans une exploitation de 250 vaches. Les deux parties sont indépendantes. La première étudie la traite, la gestion de la ferme et son bilan énergétique. La seconde vérifie la tenue de la charpente sous le poids de 70 panneaux photovoltaïques.

## Partie 1 — Augmenter la productivité de la ferme tout en limitant les impacts environnementaux

## 1.1 Utilisation d’un robot de traite, comment préserver la qualité du lait ?

### Q1.1.1

#### Solution

Le diagramme d’exigences DT1 fixe deux objectifs pour la qualité du lait.

- **Réduire la lipolyse** pour limiter la formation d’acides gras libres. Il faut atténuer les chocs thermiques entre la sortie de traite (environ 30 °C dans le DT1) et le stockage à 4 °C, éviter les chocs mécaniques dans les tubulures et sécher les conduites après rinçage pour limiter la présence d’eau.
- **Limiter l’apparition de germes pathogènes** en supprimant les résidus de lait dans les tubulures. Le lavage des circuits et la désinfection des mamelles et des manchons trayeurs y contribuent.

Pour la santé des animaux, les deux exigences sont **d’éviter la contamination d’une vache à l’autre** et **d’assurer le suivi individuel de chaque animal**.

### Q1.1.2

#### Solution

Les six sous-systèmes du DT2 sont **le box, le bras de traite, l’unité de traite, l’armoire de commande, le traitement du lait et le nettoyage**.

Le détail de l’unité de traite du DT3 donne les repères suivants.

| Repère | Élément | Repère | Élément |
|---|---|---|---|
| 1 | Capot du bras inférieur | 5 | Capot de traite |
| 2 | Bras | 6 | Bec pulvérisateur des trayons |
| 3 | Capot du bras | 7 | Quatre gobelets trayeurs |
| 4 | Brosses | 8 | Système de détection des trayons TDS |

Le DT2 rattache à cette unité les soins avant et après la traite, la détection laser du pis, les quatre gobelets et la pompe à vide.

## 1.2 Comment rendre autonome la traite d’une vache ?

### Q1.2.1

#### Solution

La glissière du chariot et les deux pivots du DT4 imposent les mouvements suivants.

| Mouvement relatif | Nature du mouvement | Actionneur |
|---|---|---|
| Chariot par rapport au bâti, 1/0 | Translation rectiligne horizontale suivant $x$ | Vérin V1 |
| Bras supérieur par rapport au chariot, 2/1 | Rotation autour de l’axe passant par A et parallèle à $x$ | Deux vérins V2 |
| Bras par rapport au bras supérieur, 3/2 | Rotation autour de l’axe passant par B et parallèle à $x$ | Vérin V3 |

### Q1.2.2

#### Solution

La mise à zéro à vide compense le poids propre de la plateforme. À l’équilibre, les quatre efforts verticaux ascendants compensent le poids de la vache, dirigé vers le bas. En notant $P$ sa norme, on obtient

$$\boxed{P=P_1+P_2+P_3+P_4}$$

### Q1.2.3

#### Solution

La somme des quatre mesures donne le poids de la vache.

$$
\begin{aligned}
P&=(1\,670+1\,770+1\,425+1\,520)\ \mathrm{N}\\
&=6\,385\ \mathrm{N}
\end{aligned}
$$

Dans le repère d’origine $C_4$, les capteurs $C_1$ et $C_3$ sont à l’abscisse 2 500 mm. Les capteurs $C_1$ et $C_2$ sont à l’ordonnée 880 mm. Les relations du sujet donnent, en millimètres,

$$
\begin{aligned}
X_v&=2\,500\,\frac{P_1+P_3}{P}\\
&=2\,500\,\frac{1\,670+1\,425}{6\,385}\\
&\approx 1\,211{,}8
\end{aligned}
$$

$$
\begin{aligned}
Y_v&=880\,\frac{P_1+P_2}{P}\\
&=880\,\frac{1\,670+1\,770}{6\,385}\\
&\approx 474{,}1
\end{aligned}
$$

La projection du centre de gravité se trouve donc à **1 212 mm suivant $x$ et 474 mm suivant $y$**.

### Q1.2.4

#### Solution

Lorsque la vache avance, $P_1+P_3$ augmente à poids total constant. L’abscisse **$X_v$ augmente**. Le **vérin V1** déplace le chariot en translation suivant $x$ et entraîne le bras dans le sens de l’avance.

### Q1.2.5

#### Solution

Les quatre capteurs permettent de suivre la position de la vache par la répartition de son poids. Le chariot suit l’avance de l’animal, les vérins V2 et V3 ajustent la position de l’unité dans le plan transversal et le laser TDS localise les trayons. **Le robot peut ainsi positionner les gobelets puis accompagner les mouvements de l’animal pendant la traite.**

## 1.3 Comment gérer les différents outils de la ferme ?

### Q1.3.1

#### Solution

Un robot peut traire 150 vaches. Deux robots en prennent en charge jusqu’à 300, ce qui suffit pour les 250 vaches. Le préfixe `/24` réserve les trois premiers octets à l’identifiant du réseau. D’après les plages du DT5 et les adresses privées du DT6, on obtient le plan suivant.

| Élément | Réponse |
|---|---|
| Deux robots, dans la plage de `10.4.1.2` à `10.4.1.10` | **`10.4.1.2` et `10.4.1.3`** par exemple |
| Masque | **`255.255.255.0`** |
| Adresse du réseau | **`10.4.1.0`** |
| Type | **Privé**, dans le bloc `10.0.0.0/8` |
| Plage d’extension pour les caméras | **`10.4.1.81` à `10.4.1.254`** incluses |
| Quatre adresses possibles | `10.4.1.81`, `10.4.1.82`, `10.4.1.83` et `10.4.1.84` |

### Q1.3.2

#### Solution

Dans la trame 10, le transport est assuré par **TCP** (port source HTTP 80). Le champ `Src` de l’en-tête IPv4 indique **`109.27.63.109`**. L’adresse `192.168.1.14` est celle du destinataire.

Les trois octets encadrés sont `32 34 32` en hexadécimal. Dans la table ASCII du DT5, ils représentent respectivement les caractères `2`, `4` et `2`. Le relevé porte donc sur **242 vaches**.

### Q1.3.3

#### Solution

L’efficacité lumineuse est le rapport du flux lumineux $\Phi$ en lumens à la puissance active $P$ en watts.

$$\eta_{\mathrm{lum}}=\frac{\Phi}{P}$$

Le projecteur de 400 W est plus efficace que celui de 250 W si

$$\frac{\Phi_{400}}{400}>\frac{\Phi_{250}}{250}$$

La condition sur son flux s’écrit alors

$$\Phi_{400}>\frac{400}{250}\,\Phi_{250}$$

Il faut donc choisir **le 400 W si son flux dépasse 1,6 fois celui du 250 W**, et **le 250 W si le rapport est inférieur à 1,6**. À égalité, les efficacités sont identiques. Le DT7 ne donne que les puissances, la tension et les intensités. **Faute de flux lumineux, il est impossible de départager les deux projecteurs sur ce critère.**

Sur le DR1, le caractère de départ est `:` et l’adresse reprend les deux caractères `1` et `8` du boîtier. Leurs codes ASCII en hexadécimal donnent la ligne suivante.

| START | Adresse | Fonction | Données | LCR | END |
|---|---|---|---|---|---|
| **`3A`** | **`31 38`** | `XXXX` | `XXXX` | `XXXX` | `0D0A` |

### Q1.3.4

#### Solution

Les réservations du réseau permettent d’**ajouter les deux robots et les quatre caméras**. La supervision à distance et l’historique individuel facilitent le suivi du troupeau et l’adaptation des rations et des intervalles de traite. La programmation lampe par lampe tient compte de la lumière naturelle et limite les allumages inutiles. **La productivité peut ainsi progresser en maîtrisant la consommation d’éclairage.** Le gain moyen de 6 à 10 % cité dans le sujet concerne les effets d’une bonne luminosité.

## 1.4 Comment diminuer l’empreinte carbone du fonctionnement de la ferme ?

**Mise en place d’un champ solaire**

### Q1.4.1

#### Solution

À l’irradiance de $1\,000\ \mathrm{W\,m^{-2}}$, les paramètres du module Kyocera FD135GH-2P sont les suivants, dans l’ordre de saisie du DT11.

| Paramètre | Valeur à saisir |
|---|---:|
| Courant de court-circuit | 8,37 A |
| Tension à circuit ouvert | 22,1 V |
| Tension au point de puissance maximale | 17,7 V |
| Intensité au point de puissance maximale | 7,63 A |
| Nombre de cellules | 36 |
| Température des cellules | 25 °C |

Au point de puissance maximale, on retrouve la puissance nominale du module.

$$
\begin{aligned}
P_{\max}&=U_{\mathrm{m}} I_{\mathrm{m}}\\
&=17{,}7\times7{,}63\ \mathrm{W}\\
&\approx135\ \mathrm{W}
\end{aligned}
$$

Pour compléter le **DR2**, on lit le courant de court-circuit $I_{\mathrm{cc}}$ à tension nulle et la tension à circuit ouvert $U_{\mathrm{co}}$ à courant nul sur les courbes des DT8 et DT11. La première ligne est celle du DR2. Les autres sont des lectures graphiques approchées.

| Irradiance en W/m² | DT8 $I_{\mathrm{cc}}$ | DT8 $U_{\mathrm{co}}$ | Simulation $I_{\mathrm{cc}}$ | Simulation $U_{\mathrm{co}}$ |
|---:|---:|---:|---:|---:|
| 1 000 | 8,4 A | 22 V | 8,5 A | 22,5 V |
| 600 | 5,0 A | 21,7 V | 5,0 A | 21,7 V |
| 200 | 1,7 A | 20,5 V | 1,7 A | 20,6 V |

Sur la première ligne, les écarts relatifs sont d’environ 1,2 % en courant et 2,3 % en tension. Les écarts aux deux autres irradiances sont de l’ordre de la précision de lecture. **Le modèle est satisfaisant pour les grandeurs comparées.**

### Q1.4.2

#### Solution

Le sommet le plus élevé de la courbe du DT9 donne **environ 72 W pour 9,5 V**. L’autre sommet ne fournit qu’environ 33 W vers 20 V. L’algorithme **MPPT** de l’onduleur recherche et suit le point de fonctionnement qui fournit la puissance maximale lorsque l’éclairement ou l’ombrage varie.

### Q1.4.3

#### Solution

On note $T$ le test de température $\mathrm{tst}>\mathrm{VseuilTemp}$.

On note $L$ le test de luminosité $\mathrm{pho}>\mathrm{VseuilLux}$.

Le flotteur vaut 1 quand la cuve est vide. La condition d’activation de la pompe sur **DR3** est donc

$$\boxed{A=T\land L\land\overline{\mathrm{flo}}}$$

Le cycle dure 300 s, dont 90 s de marche. Il reste 210 s d’arrêt.

| État du DR3 | Valeurs à inscrire |
|---|---|
| Arrêt, à l’entrée | `timer1` initialisé à **90 s** et `timer2` à **210 s** |
| Marche cycle | **`pmp = 1`** pendant le décompte de `timer1` |
| Arrêt cycle | **`pmp = 0`** pendant le décompte de `timer2` |

### Q1.4.4

#### Solution

On prend les 3,85 kWh par mètre carré et par jour comme l’énergie solaire incidente journalière par unité de surface $H$. Avec la surface utile $S$ et le rendement global $\eta$, la production électrique sur 365 jours vaut

$$
\begin{aligned}
E_{\mathrm{PV}}&=365\,H S\eta\\
&=365\times 3{,}85\times 74\times 0{,}1125\ \mathrm{kWh}
\end{aligned}
$$

$$\boxed{E_{\mathrm{PV}}\approx 11\,699\ \mathrm{kWh}}$$

## Mise en place d’un échangeur thermique

### Q1.4.5

#### Solution

L’échangeur abaisse la température du lait de 35 °C à 20 °C. La baisse de température vaut donc 15 °C. En négligeant les pertes, l’eau reçoit la chaleur cédée par le lait.

$$
\begin{aligned}
E_j&=m C\,\Delta\theta\\
&=1\,751\,000\times 3\,750\times 15\ \mathrm{J}\\
&=\boxed{98\,493\,750\,000\ \mathrm{J}}
\end{aligned}
$$

Un kilowattheure correspondant à $3{,}6\times 10^6\ \mathrm{J}$, le transfert annuel en énergie thermique vaut

$$
\begin{aligned}
E_j&=\frac{98\,493\,750\,000}{3{,}6\times10^6}\ \mathrm{kWh}\\
&\approx\boxed{27\,359\ \mathrm{kWh}}
\end{aligned}
$$

### Q1.4.6

#### Solution

Le tank doit abaisser la température de 16 °C avec l’échangeur, contre 31 °C sans celui-ci. Le gain porte sur 15 °C pour chaque kilogramme de lait. Avec la consommation spécifique $c_{\mathrm{tank}}$ en Wh par kilogramme et par degré, le gain annuel en kWh vaut

$$
\begin{aligned}
G_{\mathrm{tank}}&=\frac{m\,c_{\mathrm{tank}}\,\Delta\theta}{1\,000}\\
&=\frac{1\,751\,000\times 0{,}9\times15}{1\,000}\\
&=23\,638{,}5
\end{aligned}
$$

Le groupe frigorifique économise donc **environ 23 639 kWh électriques par an**.

## Synthèse

### Q1.4.7

#### Solution

Pour $N$ vaches et une surconsommation annuelle par vache $e$, on obtient

$$
\begin{aligned}
E_{\mathrm{sup}}&=N e\\
&=250\times365\ \mathrm{kWh}\\
&=\boxed{91\,250\ \mathrm{kWh}}
\end{aligned}
$$

### Q1.4.8

#### Solution

La somme de la production photovoltaïque et de l’économie électrique du tank est d’environ 35 337 kWh sur un an. En retenant l’estimation de 35 000 kWh donnée pour l’ensemble panneaux et refroidisseur, le pourcentage compensé vaut

$$
\begin{aligned}
p&=100\,\frac{E_{\mathrm{apport}}}{E_{\mathrm{sup}}}\\
&=100\,\frac{35\,000}{91\,250}\\
&\approx\boxed{38{,}4\,\%}
\end{aligned}
$$

**L’installation présente un intérêt réel.** Elle **compense un peu plus du tiers de la surconsommation** et va dans le sens de l’objectif de réduction de l’empreinte carbone de la ferme. Elle laisse toutefois un solde de **56 250 kWh par an**. Le refroidisseur réduit directement la consommation du tank. L’électricité photovoltaïque est intégralement injectée sur le réseau, donc la compensation s’apprécie sur le bilan énergétique annuel.

## Partie 2 — La structure du bâtiment peut-elle supporter l’ajout des panneaux photovoltaïques ?

## 2.1 Modélisation du bâtiment sans les panneaux photovoltaïques

### Q2.1.1

#### Solution

Le coefficient de sécurité est le rapport entre la limite d’élasticité de l’acier $R_e$ et la contrainte maximale de von Mises $\sigma_0$. Les deux valeurs sont exprimées en pascals.

$$
\begin{aligned}
s&=\frac{R_e}{\sigma_0}\\
&=\frac{275\times10^6}{26\,955\,320}\\
&\approx\boxed{10{,}2}
\end{aligned}
$$

### Q2.1.2

#### Solution

Sur la figure supérieure du **DR4**, il faut entourer **le faîtage et les extrémités des deux traverses qui s’y rejoignent**, dans la zone la plus sombre. Le déplacement vertical extrême indiqué par l’échelle $U_Z$ est de **−5,835 mm**, soit une flèche de **5,835 mm vers le bas**.

## 2.2 Ajout de panneaux photovoltaïques

### Q2.2.1

#### Solution

Chaque panneau a une masse de 10,9 kg (DT8). Pour les 70 panneaux, on trouve

$$
\begin{aligned}
M&=70\,m_{\mathrm{panneau}}\\
&=70\times 10{,}9\ \mathrm{kg}\\
&=\boxed{763\ \mathrm{kg}}
\end{aligned}
$$

Les dix panneaux disposés dans la longueur du bâtiment occupent $10\times1{,}499$ m, soit 14,99 m à partir du pignon. Les sept panneaux dans le sens de la pente couvrent $7\times0{,}708$ m, soit 4,956 m sur un seul versant. Les sections espacées de 2 m situées sous le champ sont celles d’abscisses 0, 2, 4, 6, 8, 10, 12 et 14 m. On retient donc **huit traverses**, une par section concernée.

Le poids total des panneaux vaut

$$
\begin{aligned}
P_{\mathrm{PV}}&=Mg\\
&=763\times9{,}81\ \mathrm{N}\\
&=7\,485{,}03\ \mathrm{N}
\end{aligned}
$$

On répartit uniformément ce poids sur les $n$ traverses de longueur $\ell$ cotée à 5 m. La surcharge verticale descendante par unité de longueur vaut alors

$$
\begin{aligned}
q&=\frac{Mg}{n\ell}\\
&=\frac{7\,485{,}03}{8\times5}\ \mathrm{N\,m^{-1}}\\
&\approx\boxed{187\ \mathrm{N\,m^{-1}}}
\end{aligned}
$$

### Q2.2.2

#### Solution

Sur le DT12 avec panneaux, le maximum de contrainte se situe au voisinage du renfort de la jonction poteau-traverse.

$$\boxed{\sigma_1=32\,988\,584\ \mathrm{N\,m^{-2}}}$$

Sur la figure inférieure du **DR4**, il faut entourer **la zone sombre au voisinage du faîtage**, à la jonction des deux traverses. Le déplacement vertical extrême est de **−7,104 mm**, soit une flèche de **7,104 mm vers le bas**.

### Q2.2.3

#### Solution

On rapporte chaque augmentation à la valeur sans panneaux. Pour la contrainte maximale, on trouve

$$
\begin{aligned}
p_\sigma&=100\,\frac{\sigma_1-\sigma_0}{\sigma_0}\\
&=100\,\frac{32\,988\,584-26\,955\,320}{26\,955\,320}\\
&\approx\boxed{22{,}38\,\%}
\end{aligned}
$$

Pour les flèches $f_0$ et $f_1$ prises en valeur absolue, on obtient

$$
\begin{aligned}
p_f&=100\,\frac{f_1-f_0}{f_0}\\
&=100\,\frac{7{,}104-5{,}835}{5{,}835}\\
&\approx\boxed{21{,}75\,\%}
\end{aligned}
$$

Les deux hausses restent inférieures à 25 %. **La pose des 70 panneaux est admissible au regard des deux critères du sujet et des charges modélisées.**

## Bilan

La pesée, la détection des trayons et les trois mouvements du bras permettent la traite automatique. L’exploitation peut étendre son réseau et adapter l’éclairage. Les panneaux et le prérefroidissement compensent **38,4 %** de l’énergie supplémentaire liée aux robots. La contrainte et la flèche de la charpente augmentent respectivement de **22,38 %** et de **21,75 %**, sous le plafond de 25 %.
