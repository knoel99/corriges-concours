# Bac technologique STI2D — Mathématiques (septembre) 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/006f9a27dd1916a05132489df3ca781cd126511a#diff-98a5d70255a0fe264490bcaad353118011df428c5af68458cac058c366d043da) |

## Présentation du sujet

L’épreuve de spécialité de physique-chimie et mathématiques dure 3 heures et autorise la calculatrice dans les conditions indiquées sur la couverture. Elle est notée sur 20, dont 14 points en physique-chimie et 6 en mathématiques.

- **Exercice 1 (4 points), Une horloge au jus d’orange.** Fonctionnement d’une pile et évolution de son pH.
- **Exercice 2 (6 points), Le talkie-walkie.** Antenne, transmission d’un son et niveau sonore.
- **Exercice 3 (4 points), Mathématiques.** Quatre questions à choisir parmi six.
- **Exercice 4 (6 points), au choix.** Bilan énergétique d’un VTT à assistance électrique (A) ou étude de produits ménagers (B).

Les six questions de l’exercice 3 et les deux variantes de l’exercice 4 sont corrigées ici.

## Exercice 1 · Partie A — Étude de la pile

### Q1

#### Solution

Les deux électrodes plongent dans le même jus d’orange et sont reliées aux bornes de l’horloge.

```text
                  e- --->             e- --->
         +----------------[ horloge ]-----------------+
         |                                            |
    Mg (-), anode                               Cu (+), cathode
         |                                            |
   |~~~~~|~~~~~~~~~~ surface du jus d'orange ~~~~~~~~~|~~~~~|
   |     |                                            |     |
   |                     jus d'orange                       |
   +--------------------------------------------------------+
```

Le magnésium s’oxyde à l’anode et les ions hydrogène se réduisent à la cathode de cuivre. **Dans le circuit extérieur, les électrons vont de l’anode de magnésium (−) à la cathode de cuivre (+) en traversant l’horloge.**

### Q2

#### Solution

On additionne les demi-équations. Les deux électrons cédés par le magnésium sont captés lors de la réduction des ions hydrogène.

$$
\boxed{\mathrm{Mg(s)}+2\,\mathrm{H^+(aq)}\longrightarrow \mathrm{Mg^{2+}(aq)}+\mathrm{H_2(g)}}
$$

### Q3

#### Solution

La réaction consomme des ions $\mathrm{H^+}$, ce qui abaisse leur concentration dans le jus d’orange. Comme le pH est l’opposé du logarithme décimal de cette concentration exprimée en $\mathrm{mol\,L^{-1}}$, **le pH augmente pendant le fonctionnement de la pile**.

### Q4

#### Solution

La durée de fonctionnement à courant constant s’obtient en divisant la capacité électrique $Q$ par l’intensité $I$.

$$
t_{\mathrm{LR6}}=\frac{Q}{I}
$$

$$
t_{\mathrm{LR6}}=\frac{2\,800\,\mathrm{mA\,h}}{0{,}3\,\mathrm{mA}}
$$

$$
\boxed{t_{\mathrm{LR6}}\simeq 9{,}3\times 10^3\,\mathrm{h}}
$$

On divise la durée obtenue avant arrondi par les $21\,\mathrm{h}$ d’une pile au jus d’orange.

$$
N\simeq \frac{9\,333{,}3}{21}
$$

Le quotient vaut environ $444{,}4$. **Il faut donc 445 piles au jus d’orange utilisées successivement pour couvrir la durée calculée avec les valeurs nominales.**

## Exercice 1 · Partie B — Étude mathématique

### Q1

#### Solution

L’exponentielle vaut 1 en zéro.

$$
f(0)=6{,}571-2{,}671
$$

$$
\boxed{f(0)=3{,}9}
$$

Au démarrage, **le pH modélisé du jus d’orange est de 3,9**, comme dans l’expérience.

### Q2.a

#### Solution

Sur le graphique, la droite horizontale d’ordonnée 5 coupe $\mathcal C_f$ à une abscisse d’environ $140\,\mathrm{min}$. **Le pH atteint donc 5 au bout d’environ 2 h 20 min.**

### Q2.b

#### Solution

L’égalité $f(t)=5$ donne, après isolement de l’exponentielle,

$$
\mathrm{e}^{-t/261}=\frac{6{,}571-5}{2{,}671}
$$

Les deux membres sont positifs. En prenant leur logarithme népérien, on obtient l’unique solution

$$
t=261\ln\left(\frac{2{,}671}{1{,}571}\right)
$$

$$
t\simeq 138{,}52\,\mathrm{min}
$$

**À la minute près, le pH atteint 5 après 139 min, soit 2 h 19 min.** Ce résultat est compatible avec la lecture graphique.

### Q3

#### Solution

Quand $t$ tend vers $+\infty$, $-t/261$ tend vers $-\infty$ et l’exponentielle tend vers 0.

$$
\boxed{\lim_{t\to+\infty} f(t)=6{,}571}
$$

Après les $21\,\mathrm{h}$ de fonctionnement, soit $1\,260\,\mathrm{min}$, le modèle donne un pH d’environ $6{,}5496$, qui s’arrondit à $6{,}5$ au dixième. **La limite est compatible avec le pH final mesuré de 6,5.**

## Exercice 2 · 1. Antenne de la radio

### Q1.1

#### Solution

La porteuse du canal 3 a pour fréquence $446{,}03125\times 10^6\,\mathrm{Hz}$. La longueur d’une antenne demi-onde vaut la moitié de la longueur d’onde.

$$
\ell=\frac{c}{2f_3}
$$

$$
\ell=\frac{3{,}00\times10^8}{2\times446{,}03125\times10^6}\,\mathrm{m}
$$

$$
\boxed{\ell\simeq 0{,}336\,\mathrm{m}}
$$

### Q1.2

#### Solution

Le brin visible sur la photographie paraît nettement plus court que $33{,}6\,\mathrm{cm}$, compte tenu de la taille de la main qui tient l’appareil. **Une antenne dipolaire demi-onde paraît donc peu vraisemblable.** La comparaison est qualitative, la photo étant dépourvue d’échelle.

## Exercice 2 · 2. Transmission d’un son musical

### Q2.1

#### Solution

Le motif se répète et présente plusieurs bosses et creux d’amplitudes différentes à chaque période. Sa forme est non sinusoïdale. **C’est un son complexe.**

### Q2.2

#### Solution

Sur le tracé temporel, huit périodes séparent le premier et le neuvième grand maximum, sur environ $7{,}5\,\mathrm{ms}$.

$$
T\simeq \frac{7{,}5\,\mathrm{ms}}{8}
$$

$$
T\simeq 0{,}94\,\mathrm{ms}
$$

$$
f_0=\frac{1}{T}
$$

$$
f_0\simeq 1{,}06\,\mathrm{kHz}
$$

Dans le tableau, la fréquence la plus proche est $1\,046\,\mathrm{Hz}$. **La note jouée est do5.**

### Q2.3

#### Solution

Le spectre comporte plusieurs raies, ce qui confirme la présence de plusieurs composantes et donc **un son complexe**. La première raie de fréquence positive est située vers $1{,}06\,\mathrm{kHz}$. Elle correspond au fondamental et confirme que **la note est do5**.

### Q2.4

#### Solution

La raie non nulle la plus à droite du spectre fixe la fréquence maximale des composantes visibles.

$$
\boxed{f_m\simeq 5{,}3\,\mathrm{kHz}}
$$

### Q2.5

#### Solution

La bande passante $B$ est l’écart de fréquence entre les porteuses des canaux 4 et 3.

$$
B=f_4-f_3
$$

$$
B=(446{,}04375-446{,}03125)\,\mathrm{MHz}
$$

$$
B=12{,}5\,\mathrm{kHz}
$$

Le seuil de transmission sans déformation donné dans le sujet est

$$
2f_m\simeq 10{,}6\,\mathrm{kHz}
$$

Le sujet prend la note la plus aiguë pour estimer la fréquence maximale de toute mélodie de l’instrument. Puisque $B>2f_m$, **la bande passante du canal 3 suffit à transmettre sans déformation toute mélodie de cet instrument dans ce modèle**.

## Exercice 2 · 3. Sonnerie du talkie-walkie

### Q3.1

#### Solution

On combine la relation liant le niveau sonore à l’intensité et celle liant l’intensité à la puissance.

$$
P=4\pi R_1^2 I_0\,10^{L_1/10}
$$

$$
P=4\pi(0{,}50)^2\times10^{-12}\times 10^{87/10}\,\mathrm{W}
$$

$$
\boxed{P\simeq1{,}6\times10^{-3}\,\mathrm{W}}
$$

### Q3.2

#### Solution

À puissance constante, l’intensité varie en raison inverse du carré de la distance. Le passage de $0{,}50\,\mathrm{m}$ à $5{,}0\,\mathrm{m}$ divise donc l’intensité par 100.

$$
L_2-L_1=10\log\left(\frac{I_2}{I_1}\right)
$$

$$
L_2-L_1=10\log(10^{-2})
$$

Le niveau diminue de $20\,\mathrm{dB}$ à partir des $87\,\mathrm{dB}$ mesurés.

$$
\boxed{L_2=67\,\mathrm{dB}}
$$

## Exercice 3 — Mathématiques

### Q1.1

#### Solution

**Réponse b.** $\ln(35)=\ln(5)+\ln(7)$.

### Q1.2

#### Solution

**Réponse d.** $\mathrm{e}^{20}=\mathrm{e}^{5}\times\mathrm{e}^{15}$.

### Q2.1

#### Solution

Au départ, $x=0$ et $\ln(1)=0$.

$$
f(0)=28\ln(1)+70
$$

**La fréquence cardiaque initiale est de 70 battements par minute.**

### Q2.2

#### Solution

L’égalité $f(x)=185$ équivaut à

$$
\ln(x+1)=\frac{185-70}{28}
$$

En prenant l’exponentielle des deux membres, on trouve

$$
x=\mathrm{e}^{115/28}-1
$$

$$
x\simeq59{,}77
$$

Cette valeur appartient à l’intervalle de la course. **Le coureur atteint 185 battements par minute après environ 60 m.**

### Q3.1

#### Solution

Une solution constante $y_*$ vérifie

$$
0=-0{,}2y_*+44
$$

On obtient $y_*=220$. En posant $u=y-220$, l’équation devient $u'=-0{,}2u$, dont les solutions sont les fonctions $t\mapsto C\mathrm{e}^{-0{,}2t}$ avec $C$ réel. En ajoutant la solution constante, on obtient toutes les solutions sur l’intervalle imposé.

$$
\boxed{y(t)=220+C\mathrm{e}^{-0{,}2t}}
$$

### Q3.2

#### Solution

La condition initiale impose

$$
25=220+C
$$

On trouve $C=-195$. Pour tout $t\ge 0$, la température en degrés Celsius est donnée par

$$
\boxed{f(t)=220-195\mathrm{e}^{-0{,}2t}}
$$

### Q4.1

#### Solution

On calcule le module à partir des parties réelle et imaginaire.

$$
|z|=\sqrt{(\sqrt{3})^2+(-1)^2}
$$

$$
|z|=2
$$

Un argument $\theta$ de $z$ vérifie

$$
\cos\theta=\frac{\sqrt{3}}{2}
$$

$$
\sin\theta=-\frac{1}{2}
$$

On peut prendre $\theta=-\pi/6$. La forme exponentielle est donc

$$
\boxed{z=2\mathrm{e}^{-\mathrm{i}\pi/6}}
$$

### Q4.2

#### Solution

On absorbe le signe négatif de $z'$ dans son argument en ajoutant $\pi$ à $\pi/4$. On choisit l’argument équivalent $-3\pi/4$.

$$
z'=\sqrt{2}\,\mathrm{e}^{-3\mathrm{i}\pi/4}
$$

Pour le quotient, le module est $2/\sqrt{2}$ et un argument est la différence des arguments.

$$
-\frac{\pi}{6}-\left(-\frac{3\pi}{4}\right)=\frac{7\pi}{12}
$$

$$
\boxed{\frac{z}{z'}=\sqrt{2}\,\mathrm{e}^{7\mathrm{i}\pi/12}}
$$

### Q5

#### Solution

À l’instant de demi-vie $t_{1/2}$, il reste la moitié de la quantité initiale. Comme $N(0)>0$, l’égalité $N(t_{1/2})=N(0)/2$ donne

$$
\mathrm{e}^{-0{,}086t_{1/2}}=\frac{1}{2}
$$

En prenant le logarithme népérien, on obtient

$$
t_{1/2}=\frac{\ln 2}{0{,}086}
$$

La valeur est d’environ $8{,}06\,\mathrm{jours}$. **La demi-vie arrondie à l’unité est de 8 jours.**

### Q6.1

#### Solution

On dérive deux fois.

$$
f'(x)=\cos x-\sin x
$$

$$
f''(x)=-\sin x-\cos x
$$

$$
\boxed{f''(x)+f(x)=0}
$$

**La fonction $f$ est solution de l’équation différentielle sur $\mathbb R$.**

### Q6.2

#### Solution

La formule du cosinus d’une différence donne

$$
\sqrt{2}\cos\left(x-\frac{\pi}{4}\right)=\sqrt{2}\left(\cos x\cos\frac{\pi}{4}+\sin x\sin\frac{\pi}{4}\right)
$$

Le sinus et le cosinus de $\pi/4$ valent tous deux $1/\sqrt{2}$. Ainsi, pour tout réel $x$,

$$
\boxed{f(x)=\sqrt{2}\cos\left(x-\frac{\pi}{4}\right)}
$$

## Exercice 4 – A — Quelques caractéristiques d’un VTT à assistance électrique

### Q1

#### Solution

Pour une durée $\Delta t$ de $1\,800\,\mathrm{s}$,

$$
v=\frac{d}{\Delta t}
$$

$$
v=\frac{7{,}54\times10^3\,\mathrm{m}}{1\,800\,\mathrm{s}}
$$

$$
\boxed{v\simeq4{,}19\,\mathrm{m\,s^{-1}}}
$$

### Q2.1

#### Solution

Le poids est dirigé vers le bas. Avec un axe vertical orienté vers le haut, seule la différence d’altitude entre le départ et l’arrivée intervient.

$$
\boxed{W_{\vec P}=-mg\Delta z}
$$

### Q2.2

#### Solution

$$
W_{\vec P}=-85\times 9{,}8\times 5{,}8\times10^2\,\mathrm{J}
$$

$$
\boxed{W_{\vec P}\simeq-4{,}8\times10^5\,\mathrm{J}}
$$

Le travail est négatif puisque l’altitude augmente. **Le poids fournit un travail résistant.**

### Q3.1

#### Solution

L’assistance standard ajoute 160 % de la puissance musculaire.

$$
P_{\text{apportée}}=(1+1{,}60)P_{\mathrm{musculaire}}
$$

$$
\boxed{P_{\text{apportée}}=288{,}6\,\mathrm{W}}
$$

Pour une puissance constante sur la durée $\Delta t$,

$$
\boxed{E_{\text{apportée}}=P_{\text{apportée}}\Delta t}
$$

### Q3.2

#### Solution

En modélisant la montée par un déplacement à vitesse constante $v$, la puissance dissipée par l’air vaut $kv^3$. L’énergie dissipée, comptée positivement, est

$$
\boxed{E_{\mathrm{air}}=kv^3\Delta t}
$$

### Q3.3

#### Solution

À vitesse constante, l’énergie cinétique reste constante. L’énergie à fournir couvre le gain d’énergie potentielle de pesanteur et la dissipation due à l’air.

$$
E_{\text{nécessaire}}=mg\Delta z+kv^3\Delta t
$$

Pour $30\,\mathrm{min}$, en gardant la vitesse avant arrondi, on obtient

$$
E_{\text{nécessaire}}\simeq 5{,}162\times10^5\,\mathrm{J}
$$

$$
E_{\text{apportée}}\simeq 5{,}195\times10^5\,\mathrm{J}
$$

L’énergie apportée est supérieure à l’énergie nécessaire. **Dans ce modèle, le vététiste peut atteindre le sommet en 30 min.**

### Q4

#### Solution

**La résistance au roulement, supposée négligeable dans le calcul, a pu augmenter l’énergie nécessaire.** Sur un chemin irrégulier, une partie de la puissance disponible sert à compenser cette résistance, ce qui peut allonger la durée malgré un effort musculaire moyen de $111\,\mathrm{W}$.

## Exercice 4 – B · 1. Solution commerciale d’acide chlorhydrique

### Q1.1

#### Solution

Les pictogrammes signalent des risques de corrosion et d’irritation. **Manipuler sous hotte, avec une blouse, des lunettes de protection et des gants adaptés aux produits corrosifs.**

### Q1.2

#### Solution

Le facteur de dilution est le rapport du volume final au volume prélevé.

$$
V_{\text{prélevé}}=\frac{V_{\mathrm{final}}}{5}
$$

$$
\boxed{V_{\text{prélevé}}=20{,}0\,\mathrm{mL}}
$$

Sous hotte, avec les protections indiquées, prélever la solution commerciale avec une **pipette jaugée de 20,0 mL équipée d’une propipette**. Verser lentement le prélèvement, en agitant doucement, dans une **fiole jaugée de 100,0 mL** contenant déjà de l’eau distillée. Laisser revenir à température ambiante, compléter avec de l’eau distillée jusqu’au trait de jauge, boucher et homogénéiser.

### Q1.3

#### Solution

À 32 %, la concentration massique $c_m$ est de $370{,}88\,\mathrm{g\,L^{-1}}$. La masse molaire de $\mathrm{HCl}$ vaut $36{,}5\,\mathrm{g\,mol^{-1}}$.

$$
C_{\text{diluée}}=\frac{c_m}{5M(\mathrm{HCl})}
$$

$$
C_{\text{diluée}}=\frac{370{,}88}{5\times36{,}5}\,\mathrm{mol\,L^{-1}}
$$

$$
\boxed{C_{\text{diluée}}\simeq2{,}03\,\mathrm{mol\,L^{-1}}}
$$

### Q1.4

#### Solution

Le groupe caractéristique de l’acide éthanoïque est encadré dans la formule semi-développée.

$$
\mathrm{CH_3}-\boxed{\mathrm{C}(=\mathrm{O})-\mathrm{OH}}
$$

Le groupe **carboxyle** correspond à la fonction **acide carboxylique**.

### Q1.5

#### Solution

D’après l’énoncé, une même quantité de matière de l’un ou l’autre acide dissout la même masse de carbonate de calcium. Pour deux volumes identiques, le rapport des quantités de matière se réduit au rapport des concentrations. Avec $25\,\mathrm{g}$ comme masse de référence pour l’acide chlorhydrique dilué,

$$
m_{\mathrm{vinaigre}}=25\,\mathrm{g}\times\frac{C_{\mathrm{vinaigre}}}{C_{\text{diluée}}}
$$

$$
m_{\mathrm{vinaigre}}\simeq 10{,}8\,\mathrm{g}
$$

**Avec la référence de l’énoncé, 120 mL de vinaigre dissolvent environ 11 g de carbonate de calcium.**

Cette référence de 25 g est incompatible avec la transformation complète du carbonate pur en dioxyde de carbone. Chaque mole de carbonate consomme alors deux moles de protons.

$$
\mathrm{CaCO_3(s)}+2\,\mathrm{H^+(aq)}\longrightarrow\mathrm{Ca^{2+}(aq)}+\mathrm{CO_2(g)}+\mathrm{H_2O(l)}
$$

Chacun des deux acides cède un proton par molécule. Pour un volume $V=0{,}120\,\mathrm L$ de solution de concentration molaire $C$ en acide, on a donc

$$
m(\mathrm{CaCO_3})=\frac{CV}{2}\,M(\mathrm{CaCO_3})
$$

Avec $M(\mathrm{CaCO_3})\simeq100\,\mathrm{g\,mol^{-1}}$ (valeur non fournie), on trouve environ $12{,}2\,\mathrm g$ de carbonate pur pour l’acide chlorhydrique dilué et **5,25 g pour le vinaigre**.

## Exercice 4 – B · 2. Combiner des produits ménagers

### Q2.1

#### Solution

L’ion oxonium donne un proton à l’ion hydroxyde. Les ions sodium et chlorure sont spectateurs.

$$
\boxed{\mathrm{H_3O^+(aq)}+\mathrm{HO^-(aq)}\longrightarrow 2\,\mathrm{H_2O(l)}}
$$

### Q2.2

#### Solution

La température du mélange passe de $26{,}7\,^\circ\mathrm C$ à $57{,}3\,^\circ\mathrm C$. La réaction libère de l’énergie thermique au mélange. **La transformation est exothermique.**

### Q2.3

#### Solution

La hausse de température vaut $30{,}6\,\mathrm K$. En assimilant l’énergie dégagée à l’énergie reçue par le mélange de capacité thermique $C_{\mathrm{th}}$,

$$
E_{\text{dégagée}}\simeq C_{\mathrm{th}}\Delta T
$$

$$
E_{\text{dégagée}}\simeq 80\times30{,}6\,\mathrm{J}
$$

$$
\boxed{E_{\text{dégagée}}\simeq2{,}4\,\mathrm{kJ}}
$$

L’énergie dégagée est **de l’ordre du kilojoule**.

## Bilan

La portée des résultats dépend de l’échelle des écarts. Les deux estimations du seuil de pH concordent à environ deux minutes près. Le canal 3 dépasse le seuil de bande passante d’environ $1{,}9\,\mathrm{kHz}$, tandis que la marge énergétique du VTT est inférieure à 1 % dans le modèle.
