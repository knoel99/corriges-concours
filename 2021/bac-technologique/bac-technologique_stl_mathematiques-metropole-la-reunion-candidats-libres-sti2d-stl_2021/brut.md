# Bac technologique STL — Mathématiques — Métropole — La Réunion (candidats libres) STI2D & STL 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2021/bac-technologique/bac-technologique_stl_mathematiques-metropole-la-reunion-candidats-libres-sti2d-stl_2021/brut.md) |

## Présentation du sujet

Le document 21-TLPCMAME2 est l’épreuve de spécialité Physique-Chimie et Mathématiques de la série STL. Elle dure trois heures. La calculatrice en mode examen actif ou la calculatrice sans mémoire est autorisée. Le document réponse de la page 13 est à rendre avec la copie.

Les deux premiers exercices étudient la cinétique de décomposition des ions hypochlorite et le vol d’un avion solaire. À l’exercice 3, le candidat choisit quatre des six questions de mathématiques. À l’exercice 4, il choisit entre l’étude de l’acide D-gluconique et d’une biopile (A) et celle du tampon sanguin (B). Toutes les questions sont corrigées ici : les deux premiers exercices, les six questions de l’exercice 3 et les deux options de l’exercice 4.

## Exercice 1 — Pouvoir virucide d’une eau de Javel

### Q1

#### Solution

Le volume de solution est constant et le coefficient stœchiométrique de l’ion hypochlorite dans l’équation vaut 1. La vitesse volumique de réaction est donc la vitesse de disparition de cet ion.

$$\boxed{v(t)=-\frac{\mathrm{d}C}{\mathrm{d}t}(t)}$$

### Q2

#### Solution

Pour une réaction d’ordre 1 par rapport à l’ion hypochlorite, la vitesse est proportionnelle à sa concentration.

$$\boxed{v(t)=kC(t)}$$

La constante $k$ a la dimension de l’inverse d’un temps. Elle s’exprime en $\mathrm{j^{-1}}$ si le temps est compté en jours.

### Q3

#### Solution

En identifiant les deux expressions de $v(t)$, on obtient $-C'(t)=kC(t)$, d’où l’équation différentielle.

$$\boxed{C'(t)+kC(t)=0}$$

### Q4

#### Solution

Les solutions de l’équation $C'=-kC$ sont de la forme $A\mathrm{e}^{-kt}$, où $A$ est une constante. En prenant $t=0$, on trouve $A=C(0)$. La concentration initiale est donc $C_0=C(0)$, soit $0{,}380\ \mathrm{mol\,L^{-1}}$ pour la solution commerciale de l’énoncé.

$$\boxed{C(t)=C_0\mathrm{e}^{-kt}}$$

### Q5

#### Solution

Le graphe 1 montre que les points expérimentaux de $\ln C(t)$ en fonction de $t$ suivent une droite décroissante, comme le prévoit la loi d’ordre 1.

$$\ln C(t)=\ln C_0-kt$$

Le graphe 2 est bien ajusté par la décroissance exponentielle obtenue en Q4. Sur le graphe 3, les points de $v$ en fonction de $C$ sont proches d’une droite passant par l’origine. **Les trois graphes sont compatibles avec l’ordre 1**, notamment avec la proportionnalité entre $v$ et $C$.

### Q6

#### Solution

Le graphe 1 donne pour pente $-0{,}0042$ lorsque $t$ est en jours. Cette pente vaut $-k$. Le graphe 3 donne également $0{,}0042$ comme coefficient de proportionnalité entre la vitesse et la concentration. À $20\,^\circ\mathrm{C}$, on obtient donc

$$\boxed{k=4{,}2\times 10^{-3}\ \mathrm{j^{-1}}}$$

### Q7

#### Solution

Le critère de l’énoncé est $C(t)\geq C_{\min}$. Comme $C$ est strictement décroissante, la durée maximale est la date $t_\ast$ où la concentration atteint le seuil.

$$C_0\mathrm{e}^{-kt_\ast}=C_{\min}$$

En prenant le logarithme népérien puis en isolant $t_\ast$, on obtient

$$t_\ast=\frac{\ln(C_0/C_{\min})}{k}$$

$$t_\ast\approx 383{,}2\ \mathrm{j}$$

Le calcul utilise $C_0/C_{\min}=0{,}380/0{,}076$ et $k=0{,}0042\ \mathrm{j^{-1}}$. Cette date appartient à l’intervalle $[0\,;400]$. **La solution satisfait le critère virucide de l’énoncé pendant environ 380 jours.**

### Q8

#### Solution

L’étiquette indique un délai d’utilisation de trois ans à compter de la fabrication. À $20\,^\circ\mathrm{C}$, le modèle place le franchissement du seuil fixé dans l’énoncé au bout d’un peu plus d’un an. **Le délai de trois ans est donc trop long pour garantir cet usage virucide dans les conditions étudiées.**

## Exercice 2 — Un avion solaire pour la stratosphère

**1. L’avion SolarStratos**

### Q1.1

#### Solution

Deux contraintes sont **la température d’environ $-70\,^\circ\mathrm{C}$** à laquelle l’avion et le pilote sont exposés, et **la faible pression en altitude**, qui impose au pilote une combinaison pressurisée puisque l’habitacle est dépourvu de pressurisation.

### Q1.2

#### Solution

Sur le document réponse DR 1, on complète les quatre flèches suivantes.

| Flèche | Transfert d’énergie |
| --- | --- |
| Soleil → panneaux photovoltaïques | Radiatif (énergie lumineuse) |
| Panneaux photovoltaïques → moteur électrique | Électrique |
| Batterie → moteur électrique | Électrique |
| Moteur électrique → hélice | Mécanique |

### Q1.3

#### Solution

Les pertes correspondent à une **dissipation thermique par effet Joule**. Les conducteurs du moteur s’échauffent au passage du courant électrique du fait de leur résistance.

### Q1.4

#### Solution

On note $G$ l’éclairement solaire moyen et $S_{\mathrm{PV}}$ la surface totale des panneaux. La puissance reçue est

$$P_{\mathrm{Sol}}=G S_{\mathrm{PV}}$$

Pour $G=1200\ \mathrm{W\,m^{-2}}$ et $S_{\mathrm{PV}}=22\ \mathrm{m^2}$, on trouve

$$\boxed{P_{\mathrm{Sol}}=26{,}4\ \mathrm{kW}}$$

### Q1.5

#### Solution

Le rendement d’un panneau est le quotient de la puissance électrique qu’il fournit par la puissance solaire qu’il reçoit. Cette relation s’applique à l’ensemble des panneaux de même rendement.

$$\boxed{\eta=\frac{P_{\mathrm{PV}}}{P_{\mathrm{Sol}}}}$$

$$P_{\mathrm{PV}}=\eta P_{\mathrm{Sol}}$$

Avec $\eta=0{,}24$ et la puissance solaire calculée en Q1.4, la puissance fournie au moteur vaut

$$\boxed{P_{\mathrm{PV}}\approx 6{,}3\ \mathrm{kW}}$$

### Q1.6

#### Solution

La durée de la phase d’ascension et de maintien est $\Delta t=2{,}75\ \mathrm{h}$. À partir de la puissance moyenne des panneaux, on calcule l’énergie qu’ils fournissent.

$$E_{\mathrm{PV}}=P_{\mathrm{PV}}\Delta t$$

En gardant $6{,}336\ \mathrm{kW}$ pour le calcul, le produit donne $17{,}424\ \mathrm{kWh}$.

$$\boxed{E_{\mathrm{PV}}\approx 17\ \mathrm{kWh}}$$

### Q1.7

#### Solution

L’énergie fournie au moteur est la somme des apports électriques des panneaux et des batteries. Pour les $77\ \mathrm{kWh}$ nécessaires, le bilan donne

$$E_{\mathrm{batterie}}=E_{\mathrm{moteur}}-E_{\mathrm{PV}}$$

$$E_{\mathrm{batterie}}\approx(77-17)\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{batterie}}\approx 60\ \mathrm{kWh}}$$

**2. L’avion en vitesse de croisière dans la stratosphère**

### Q2.1

#### Solution

Dans le référentiel terrestre, l’avion se déplace en ligne droite avec une vitesse de norme constante. Son mouvement est donc **rectiligne uniforme**.

### Q2.2

#### Solution

Dans un référentiel galiléen, la somme vectorielle des forces extérieures appliquées à un système de masse constante vaut le produit de sa masse par l’accélération de son centre de masse.

$$\boxed{\sum\vec{F}_{\mathrm{ext}}=m\vec{a}_G}$$

### Q2.3

#### Solution

Dans le référentiel terrestre supposé galiléen, l’accélération est nulle. La deuxième loi de Newton appliquée à l’avion donne

$$\vec{R}_Z+\vec{P}+\vec{T}+\vec{R}_X=\vec{0}$$

Sur l’axe vertical orienté vers le haut, la portance compense le poids.

$$\boxed{R_Z=P}$$

Sur l’axe horizontal orienté dans le sens du vol, la traction compense la traînée.

$$\boxed{T=R_X}$$

Comme le poids vaut $mg$, la relation verticale donne

$$\frac{1}{2}\rho C_Z v^2 S=mg$$

$$S=\frac{2mg}{\rho C_Z v^2}$$

L’application numérique avec la vitesse en $\mathrm{m\,s^{-1}}$ donne

$$S\approx\frac{2\times450\times9{,}7}{7{,}0\times10^{-2}\times1{,}1\times69{,}4^2}\ \mathrm{m^2}$$

$$\boxed{S\approx 23{,}5\ \mathrm{m^2}}$$

Cette surface vaut environ $24\ \mathrm{m^2}$ à deux chiffres significatifs.

### Q2.4

#### Solution

Avec les valeurs du modèle, la surface totale des ailes est supérieure aux $22\ \mathrm{m^2}$ de panneaux.

$$23{,}5\ \mathrm{m^2}>22\ \mathrm{m^2}$$

**Les ailes offrent donc une surface totale suffisante pour accueillir les panneaux.**

## Exercice 3 — Mathématiques

### Q1

#### Solution

En remplaçant $x$ par 0 et en utilisant $\mathrm{e}^0=1$, on obtient

$$g(0)=(2\times 0-1)\mathrm{e}^0$$

$$\boxed{g(0)=-1}$$

### Q2

#### Solution

**2.a.** La dérivée de $2x-1$ est $2$ et celle de $\mathrm{e}^{-x}$ est $-\mathrm{e}^{-x}$. La dérivation du produit donne, pour tout $x$ de $[0\,;+\infty[$,

$$g'(x)=2\mathrm{e}^{-x}-(2x-1)\mathrm{e}^{-x}$$

$$\boxed{g'(x)=(-2x+3)\mathrm{e}^{-x}}$$

**2.b.** L’exponentielle $\mathrm{e}^{-x}$ est strictement positive. Comme $-2x+3$ est strictement négatif pour $x>3/2$, la fonction $g$ est strictement décroissante sur $[3/2\,;+\infty[$. De plus,

$$g\left(\frac{3}{2}\right)=2\mathrm{e}^{-3/2}$$

Ainsi, pour tout $x>3/2$,

$$\boxed{g(x)<2\mathrm{e}^{-3/2}}$$

### Q3

#### Solution

L’angle $9\pi/5$ s’écrit $2\pi-\pi/5$. Par périodicité de période $2\pi$ puis par parité du cosinus,

$$\cos\left(\frac{9\pi}{5}\right)=\cos\left(-\frac{\pi}{5}\right)$$

$$\cos\left(-\frac{\pi}{5}\right)=\cos\left(\frac{\pi}{5}\right)$$

On utilise alors la valeur donnée.

$$\boxed{\cos\left(\frac{\pi}{5}\right)=\frac{\sqrt{5}+1}{4}}$$

### Q4

#### Solution

La fonction $x\mapsto x^2-x$ est une primitive de $x\mapsto 2x-1$ sur $[0\,;2]$. On en déduit

$$I=\left[x^2-x\right]_0^2$$

$$I=(2^2-2)-(0^2-0)$$

$$\boxed{I=2}$$

### Q5

#### Solution

On a $1/\mathrm{e}^2=\mathrm{e}^{-2}$. Comme le logarithme népérien est la fonction réciproque de l’exponentielle,

$$\ln(\mathrm{e}^3)=3$$

$$\ln(\mathrm{e}^{-2})=-2$$

$$A=5\times 3-4\times(-2)$$

$$\boxed{A=23}$$

### Q6

#### Solution

La figure de la page 8 place $C$ entre $B$ et $E$. Le carré donne $BC=CD$ et le triangle rectangle isocèle donne $CE=CD$. Ainsi $CE=3\ \mathrm{cm}$ et $EB=6\ \mathrm{cm}$.

Le point $C$ est le projeté orthogonal de $D$ sur la droite $(EB)$. Les vecteurs $\overrightarrow{EB}$ et $\overrightarrow{EC}$ ont le même sens, d’où

$$\overrightarrow{EB}\cdot\overrightarrow{ED}=\overrightarrow{EB}\cdot\overrightarrow{EC}$$

$$\overrightarrow{EB}\cdot\overrightarrow{EC}=EB\times EC$$

$$\boxed{\overrightarrow{EB}\cdot\overrightarrow{ED}=18\ \mathrm{cm^2}}$$

## Exercice 4 – A — À propos de l’acide D-gluconique

### Q1

#### Solution

Une molécule est **chirale** si elle est **non superposable à son image dans un miroir**.

### Q2

#### Solution

Sur le DR 2, on place un astérisque sur **les carbones 2, 3, 4 et 5**. Chacun est lié à quatre groupes distincts, un hydrogène, un groupe hydroxyle et deux chaînes carbonées différentes. Le carbone 1 est celui du groupe carboxyle, de géométrie plane. Le carbone 6 porte deux hydrogènes identiques.

### Q3

#### Solution

Les atomes directement liés au carbone 5 sont l’oxygène de $\mathrm{OH}$, les carbones 4 et 6 et l’hydrogène. L’oxygène a le plus grand numéro atomique et l’hydrogène le plus petit. Pour départager les deux carbones, on compare les atomes qui leur sont liés en écartant le carbone 5. Les listes ordonnées sont $(\mathrm{O},\mathrm{C},\mathrm{H})$ du côté du carbone 4 et $(\mathrm{O},\mathrm{H},\mathrm{H})$ du côté du carbone 6. La première différence favorise le côté du carbone 4.

L’ordre de priorité est donc $\mathrm{OH}$ en 1, la chaîne vers le carbone 4 en 2, la chaîne vers le carbone 6 en 3 et $\mathrm{H}$ en 4. La liaison à $\mathrm{H}$ est hachurée sur la figure de la page 9. Avec le groupe 4 vers l’arrière, le parcours 1 → 2 → 3 est horaire. **Le carbone 5 est de configuration $R$.**

### Q4

#### Solution

La représentation de Cram simplifiée du carbone 5 dans l’énantiomère s’obtient en échangeant $\mathrm{H}$ et $\mathrm{OH}$ sur le dessin de la page 9. On trace les quatre liaisons à partir du carbone 5 selon la disposition suivante.

| Position autour du carbone 5 | Groupe | Liaison de Cram |
| --- | --- | --- |
| En haut à gauche | $\mathrm{OH}$ | Coin hachuré, vers l’arrière |
| En haut à droite | $\mathrm{H}$ | Coin plein, vers l’avant |
| En bas à gauche | $R_1$ | Trait simple, dans le plan |
| En bas à droite | $R_2$ | Trait simple, dans le plan |

**Le carbone 5 de l’énantiomère est de configuration $S$.**

### Q5

#### Solution

D’après l’article de l’énoncé, la biopile a **des composants biodégradables** et peut **s’alimenter avec le glucose et le dioxygène déjà présents dans l’organisme**, ce qui présente un intérêt pour les dispositifs implantés.

### Q6

#### Solution

Le schéma montre que les électrons quittent l’électrode 1 et arrivent à l’électrode 2 dans le circuit extérieur. **L’électrode 1 est l’anode, borne négative, et l’électrode 2 est la cathode, borne positive.**

### Q7

#### Solution

Le **D-glucose**, de formule $\mathrm{C_6H_{12}O_6}$, est le réactif oxydé à l’électrode 1. Il cède des électrons.

### Q8

#### Solution

Dans la zone de l’abdomen étudiée, le pH est proche de 7 et dépasse le $\mathrm{p}K_A$ du couple, égal à $3{,}9$. La forme basique prédomine. C’est **l’ion gluconate** $\mathrm{C_6H_{11}O_7^-}$.

### Q9

#### Solution

L’oxydation du D-glucose forme principalement l’ion gluconate au pH considéré. On retient la **première proposition**.

$$\boxed{\mathrm{C_6H_{12}O_6}+\mathrm{H_2O}\longrightarrow\mathrm{C_6H_{11}O_7^-}+3\mathrm{H^+}+2\mathrm{e^-}}$$

### Q10

#### Solution

À l’électrode 2, le dioxygène capte les électrons issus du circuit extérieur et se transforme en eau. Il subit une **réduction**.

$$\boxed{\mathrm{O_2}+4\mathrm{H^+}+4\mathrm{e^-}\longrightarrow 2\mathrm{H_2O}}$$

### Q11

#### Solution

On double la demi-équation d’oxydation de Q9 puis on l’ajoute à celle de réduction de Q10. Quatre électrons, deux molécules d’eau et quatre ions $\mathrm{H^+}$ se simplifient.

$$\boxed{2\mathrm{C_6H_{12}O_6}+\mathrm{O_2}\longrightarrow 2\mathrm{C_6H_{11}O_7^-}+2\mathrm{H^+}}$$

### Q12

#### Solution

La durée totale de fonctionnement est $11\times 10\ \mathrm{min}$, soit $6600\ \mathrm{s}$. Pour une intensité constante $I$, la valeur de la charge transférée est $I\Delta t$. La quantité de matière d’électrons se calcule avec la constante de Faraday $F$.

$$n(\mathrm{e^-})=\frac{I\Delta t}{F}$$

Avec $I=5{,}0\times 10^{-6}\ \mathrm{A}$ et $F=96500\ \mathrm{C\,mol^{-1}}$, on obtient

$$\boxed{n(\mathrm{e^-})\approx 3{,}4\times10^{-7}\ \mathrm{mol}}$$

Une mole de glucose fournit deux moles d’électrons. En notant $M$ la masse molaire du glucose, sa masse consommée est

$$m_{\mathrm{glucose}}=\frac{n(\mathrm{e^-})M}{2}$$

Pour $M=180\ \mathrm{g\,mol^{-1}}$, on obtient environ $3{,}1\times10^{-5}\ \mathrm{g}$.

$$\boxed{m_{\mathrm{glucose}}\approx31\ \mathrm{\mu g}}$$

## Exercice 4 – B — Contrôle du pH sanguin

### Q1

#### Solution

La forme acide $\mathrm{H_2O,CO_2(aq)}$ cède un proton à l’eau, ce qui donne l’ion hydrogénocarbonate et l’ion oxonium.

$$\boxed{\mathrm{H_2O,CO_2(aq)}+\mathrm{H_2O(l)}\rightleftharpoons\mathrm{HCO_3^-(aq)}+\mathrm{H_3O^+(aq)}}$$

### Q2

#### Solution

La frontière du diagramme se trouve au $\mathrm{p}K_A$ du couple, égal à $6{,}1$ à $37\,^\circ\mathrm{C}$.

| $\mathrm{pH}<6{,}1$ | $\mathrm{pH}=6{,}1$ | $\mathrm{pH}>6{,}1$ |
| --- | --- | --- |
| $\mathrm{H_2O,CO_2(aq)}$ prédomine | Concentrations égales | $\mathrm{HCO_3^-(aq)}$ prédomine |

Le pH sanguin normal se situe entre $7{,}36$ et $7{,}44$. **L’ion hydrogénocarbonate prédomine** dans cet intervalle.

### Q3

#### Solution

Le pH d’une solution tampon varie peu lors d’un ajout modéré d’acide ou de base et lors d’une dilution modérée. Dans le sang, par exemple lors d’un effort intense, les ions hydrogénocarbonate captent une partie des protons apportés. **Le tampon limite ainsi la baisse du pH sanguin.**

### Q4

#### Solution

En projetant le point $N$ du diagramme de Davenport de la page 12 sur les axes, on lit approximativement les valeurs suivantes.

$$\boxed{\mathrm{pH}_N\approx7{,}40}$$

$$\boxed{[\mathrm{HCO_3^-}]_N\approx24\ \mathrm{mmol\,L^{-1}}}$$

### Q5

#### Solution

On note $C_{A,N}$ la concentration en forme acide $\mathrm{H_2O,CO_2(aq)}$ au point $N$. En passant à la puissance de 10 dans la relation (1), on obtient

$$C_{A,N}=\frac{[\mathrm{HCO_3^-}]_N}{10^{\mathrm{pH}_N-\mathrm{p}K_A}}$$

$$C_{A,N}\approx\frac{24}{10^{7{,}40-6{,}1}}\ \mathrm{mmol\,L^{-1}}$$

$$\boxed{C_{A,N}\approx1{,}2\ \mathrm{mmol\,L^{-1}}}$$

### Q6

#### Solution

Le point $A$ du diagramme a pour abscisse un pH voisin de $7{,}31$, inférieur à la limite normale de $7{,}36$. **Le diagnostic attendu est une acidose.** Une correction du pH est nécessaire pour revenir dans l’intervalle normal.

### Q7

#### Solution

L’hyperventilation favorise l’élimination du dioxyde de carbone et diminue la concentration de la forme acide dissoute $\mathrm{H_2O,CO_2(aq)}$. À concentration d’ions hydrogénocarbonate supposée inchangée, le quotient de la relation (1) augmente et le pH monte. **Elle peut donc être recommandée : dans le modèle du sujet, elle rapproche le pH de l’intervalle normal.** Pour retrouver exactement le point $N$, il faudrait aussi ramener la concentration en ions hydrogénocarbonate à sa valeur normale, soit environ $24\ \mathrm{mmol\,L^{-1}}$.

## Bilan

La cinétique relie la décroissance exponentielle d’une concentration à une loi de vitesse. Le vol solaire combine un bilan énergétique à l’entrée du moteur et un équilibre des forces en croisière. Les questions de mathématiques mobilisent la dérivation, la trigonométrie, les primitives, le logarithme et la projection orthogonale. Les deux options de l’exercice 4 reposent sur la prédominance acide-base, appliquée aux produits d’une biopile ou à la régulation du pH sanguin.
