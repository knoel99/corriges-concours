# Bac technologique STI2D — Mathématiques (mars) — Métropole, Antilles-Guyane 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a9e543a06bfe0e3928874008268cc7c5844dfe09#diff-e03d7ffd49c2ca40312fdfeb142ab4dbb1c43747816d71d9a0180e8af3c485a1) |

## Présentation du sujet

Cette épreuve de spécialité Physique-Chimie et Mathématiques du 20 mars 2023 dure trois heures. La calculatrice avec mode examen actif ou sans mémoire est autorisée. Les quatre exercices valent respectivement 4, 6, 4 et 6 points. Le viscosimètre associe un bilan de forces à une équation différentielle. Le stationnement sollicite la lecture de graphiques et les relations entre durée, vitesse et distance. Les quatre questions indépendantes de mathématiques portent sur l’exponentielle, la dérivation, les complexes et le logarithme. Le dernier exercice mobilise les bilans thermiques et la quantité de matière.

Les calculs de l’exercice 3 peuvent être traités dès le début. L’exercice 2 demande davantage d’attention aux axes et à la définition des durées. Pour travailler avec ce corrigé, cherchez d’abord la question, puis ouvrez une indication et reprenez le calcul avant de lire la solution.

## Exercice 1 — Le viscosimètre à chute de bille

Le mouvement est modélisé dans le référentiel terrestre supposé galiléen. Le choix de l’axe vertical fixe le signe des forces dans l’équation différentielle et permet ensuite de relier le régime limite à la viscosité.

### Q1

> [!INDICATION]
> Repérez le sens de chaque force. Distinguez la descente et l’instant du lâcher en regardant de quelle grandeur dépend le frottement.

> [!INDICATION]
> Ramenez la masse de la bille et le volume d’huile déplacé aux unités du Système international avant de calculer les deux forces.

#### Solution

Le poids est vertical vers le bas. La poussée d’Archimède est verticale vers le haut, et le frottement est opposé au mouvement de descente. Les deux flèches ascendantes se superposent sur le schéma suivant, représenté sans échelle.

```text
    ↑ f
    │
    ↑ P_A
    │
    ● bille
    │
    ↓ P             ↓ z
```

Le poids s’obtient en multipliant la masse de la bille par l’intensité de la pesanteur. La masse de $20{,}1\ \mathrm{g}$ vaut $0{,}0201\ \mathrm{kg}$.

$$
P=mg
$$

$$
P=0{,}0201\times9{,}8\ \mathrm{N}
$$

$$
\boxed{P\simeq0{,}20\ \mathrm{N}}
$$

La poussée d’Archimède a pour valeur le poids de l’huile déplacée. La bille étant immergée dans le modèle, le volume déplacé est celui de la bille.

$$
P_A=\rho_{\mathrm{huile}}Vg
$$

$$
P_A=(8{,}40\times10^2)(5{,}6\times10^{-6})\times9{,}8\ \mathrm{N}
$$

$$
\boxed{P_A\simeq0{,}046\ \mathrm{N}}
$$

Au lâcher, $v(0)=0$, donc la valeur de la force de frottement est nulle. Le poids dépasse alors la poussée d’Archimède. La résultante et l’accélération initiale sont dirigées vers le bas. **La bille se met à descendre.**

### Q2

> [!INDICATION]
> Isolez la bille et utilisez la forme vectorielle de la deuxième loi de Newton.

#### Solution

Pour un système de masse constante dans un référentiel galiléen, le produit de la masse par le vecteur accélération est égal à la somme vectorielle des forces extérieures. Pour la bille, ces forces sont le poids, la poussée de l’huile et le frottement exercé par l’huile.

$$
\boxed{m\vec a=\vec P+\vec P_A+\vec f}
$$

### Q3

> [!INDICATION]
> Projetez l’égalité vectorielle sur l’axe $(Oz)$. Lisez son orientation sur le schéma de l’éprouvette.

> [!INDICATION]
> Remplacez chaque projection par la valeur de la force munie du signe approprié, puis isolez la dérivée de la vitesse.

#### Solution

L’axe $(Oz)$ est positif vers le bas. La projection du poids vaut $mg$. Celle de la poussée vaut $-\rho_{\mathrm{huile}}Vg$ et celle du frottement pendant la chute vaut $-6\pi\eta Rv(t)$. La projection de l’accélération est la dérivée de celle de la vitesse.

$$
a_z=v'(t)
$$

En projetant la relation de la Q2, on a donc

$$
m v'(t)=mg-\rho_{\mathrm{huile}}Vg-6\pi\eta Rv(t)
$$

On divise par la masse pour obtenir l’équation demandée.

$$
\boxed{v'(t)=-\frac{6\pi\eta R}{m}v(t)+g-\frac{\rho_{\mathrm{huile}}Vg}{m}}
$$

> [!PIEGE]
> Le modèle donne des valeurs de forces positives. Le signe de chaque projection vient de l’orientation du vecteur par rapport à l’axe.

### Q4

> [!INDICATION]
> Cherchez une solution constante en posant que sa dérivée vaut zéro.

> [!INDICATION]
> Écrivez l’équation vérifiée par la différence entre la vitesse et cette solution constante. Utilisez ensuite la donnée à $t=0$.

#### Solution

Pour $(E)$, une solution constante $v_*$ a une dérivée nulle. On obtient

$$
6{,}8v_*=7{,}5
$$

$$
v_*=\frac{75}{68}
$$

On pose $w(t)=v(t)-v_*$. En remplaçant $v$ par $w+v_*$ dans $(E)$, les termes constants s’annulent. L’équation devient

$$
w'(t)=-6{,}8w(t)
$$

Les solutions d’une équation $w'=aw$ avec $a$ constant sont de la forme $C\mathrm{e}^{at}$. Ici,

$$
w(t)=C\mathrm{e}^{-6{,}8t}
$$

Au lâcher, $v(0)=0$. Par conséquent, $w(0)=-v_*$. Comme $\mathrm{e}^0=1$,

$$
C=-\frac{75}{68}
$$

En revenant à $v$, on obtient l’unique solution avec la condition initiale imposée.

$$
\boxed{v(t)=-\frac{75}{68}\mathrm{e}^{-6{,}8t}+\frac{75}{68}}
$$

> [!METHODE]
> Pour une équation $y'=ay+b$ avec $a$ constant non nul, soustraire une solution constante ramène à l’équation homogène. La donnée initiale fixe ensuite le coefficient de l’exponentielle.

### Q5

> [!INDICATION]
> Étudiez séparément le terme exponentiel et le terme constant lorsque le temps augmente indéfiniment.

#### Solution

Le coefficient de $t$ dans l’exposant est négatif, donc

$$
\lim_{t\to+\infty}\mathrm{e}^{-6{,}8t}=0
$$

Le terme constant reste. La vitesse est exprimée en mètres par seconde dans l’équation.

$$
\boxed{v_{\mathrm{lim}}=\frac{75}{68}\ \mathrm{m}\cdot\mathrm{s}^{-1}}
$$

Cette valeur exacte est d’environ $1{,}10\ \mathrm{m}\cdot\mathrm{s}^{-1}$, compatible avec la mesure donnée ensuite.

### Q6

> [!INDICATION]
> Utilisez la vitesse mesurée et la relation de l’énoncé. Vérifiez en particulier l’unité du rayon.

#### Solution

La masse d’huile déplacée vaut $\rho_{\mathrm{huile}}V$. Le numérateur de la relation est ainsi la différence entre le poids et la poussée d’Archimède. À vitesse constante, le frottement compense cette différence.

$$
\eta=\frac{(m-\rho_{\mathrm{huile}}V)g}{6\pi Rv_{\mathrm{lim}}}
$$

Pour l’application numérique, le rayon de $1{,}1\ \mathrm{cm}$ vaut $0{,}011\ \mathrm{m}$. La masse de la bille vaut $0{,}0201\ \mathrm{kg}$ et le volume est déjà donné en mètres cubes.

$$
\eta=\frac{\bigl(0{,}0201-(8{,}40\times10^2)(5{,}6\times10^{-6})\bigr)\times9{,}8}{6\pi\times0{,}011\times1{,}1}\ \mathrm{kg}\cdot\mathrm{m}^{-1}\cdot\mathrm{s}^{-1}
$$

$$
\boxed{\eta\simeq0{,}66\ \mathrm{kg}\cdot\mathrm{m}^{-1}\cdot\mathrm{s}^{-1}}
$$

Le calcul donne environ $0{,}662\ \mathrm{kg}\cdot\mathrm{m}^{-1}\cdot\mathrm{s}^{-1}$ avant l’arrondi à deux chiffres significatifs. **Le résultat est en accord avec la valeur du fabricant à la précision des données.**

## Exercice 2 — Aide au stationnement

La fréquence se déduit de la période des oscillations du signal. La distance à l’obstacle se déduit du retard de l’écho, tandis que la longueur de la place se lit à partir des positions successives de la voiture.

### Quelques caractéristiques des ultrasons

### Q1

> [!INDICATION]
> Rappelez comment une perturbation sonore se transmet dans l’air.

#### Solution

Une onde ultrasonore se propage par des compressions et des dilatations du milieu. Ce mécanisme nécessite un milieu matériel et classe les ultrasons parmi les ondes mécaniques. **Les affirmations exactes sont B et D.**

### Q2

> [!INDICATION]
> Repérez deux points dans le même état d’oscillation, par exemple deux creux successifs. Lisez l’écart sur l’axe horizontal et vérifiez son unité.

#### Solution

Sur le document 1 de la page 4, on relève deux minima successifs vers $25\ \mu\mathrm{s}$ et $50\ \mu\mathrm{s}$. Leur écart mesure la période du signal.

$$
T\simeq25\ \mu\mathrm{s}
$$

La fréquence est le nombre de périodes par seconde. On convertit donc la durée en secondes avant de prendre son inverse.

$$
f=\frac{1}{T}
$$

$$
f\simeq\frac{1}{25\times10^{-6}}\ \mathrm{Hz}
$$

$$
\boxed{f\simeq40\ \mathrm{kHz}}
$$

La limite supérieure de l’intervalle audible donné est de $20\ \mathrm{kHz}$. La fréquence calculée se situe au-dessus de cette limite, dans le domaine ultrasonore.

### Utilisation des ultrasons pour déterminer une distance

### Q3

> [!INDICATION]
> Comparez les instants d’apparition et les amplitudes des deux paquets d’ondes. Expliquez chaque observation par le trajet de l’écho.

#### Solution

**Le signal 2 est celui de l’onde réfléchie.**

- Son paquet d’ondes débute plus tard. L’onde émise a parcouru la distance jusqu’à l’obstacle, puis est revenue vers le récepteur.
- Son amplitude autour de sa ligne de base est plus faible. Les deux voies ont la même sensibilité verticale, de sorte que les amplitudes graphiques sont directement comparables. La diminution est cohérente avec l’atténuation sur le trajet et lors de la réflexion.

### Q4

> [!INDICATION]
> Comparez l’instant de fin du signal émis et celui du début du signal reçu. Comptez les divisions horizontalement pour estimer les durées.

> [!INDICATION]
> Pour le capteur combiné, la réception peut commencer une fois l’émission terminée. Traduisez cette condition en comparant la durée du premier paquet avec le retard du second.

#### Solution

Sur le document 3, le signal 1 occupe environ quatre divisions. L’échelle horizontale vaut $200\ \mu\mathrm{s}$ par division.

$$
\tau_{\mathrm{em}}\simeq4\times200\ \mu\mathrm{s}
$$

$$
\tau_{\mathrm{em}}\simeq800\ \mu\mathrm{s}
$$

Entre les débuts des deux paquets, on compte environ trois divisions.

$$
\tau_{\mathrm{retard}}\simeq3\times200\ \mu\mathrm{s}
$$

$$
\tau_{\mathrm{retard}}\simeq600\ \mu\mathrm{s}
$$

On voit ainsi que le signal 2 débute avant la fin du signal 1. Le capteur combiné est encore en émission au retour de l’écho. **L’impulsion est trop longue pour détecter correctement l’obstacle situé à $10\ \mathrm{cm}$.**

> [!METHODE]
> Le retard d’un écho se mesure entre deux instants correspondants des signaux émis et reçu. Pour savoir si un émetteur-récepteur peut capter le début de l’écho, il faut comparer ce retard à la durée totale de l’émission.

### Principe de fonctionnement d’un système de stationnement automatique

### Q5

> [!INDICATION]
> Lisez sur l’axe horizontal les deux positions délimitant la phase 2. Utilisez la vitesse de la voiture pour convertir leur écart en durée.

#### Solution

Le document 6 donne environ $5{,}0\ \mathrm{m}$ à l’entrée de la phase 2 et $10{,}5\ \mathrm{m}$ à sa sortie. Ces abscisses correspondent au passage du capteur aux points B et C. La durée de cette portion du mouvement se calcule avec la vitesse constante $v_0=1{,}3\ \mathrm{m}\cdot\mathrm{s}^{-1}$.

$$
\Delta t_2=\frac{x_C-x_B}{v_0}
$$

$$
\Delta t_2\simeq\frac{10{,}5-5{,}0}{1{,}3}\ \mathrm{s}
$$

$$
\boxed{\Delta t_2\simeq4{,}2\ \mathrm{s}}
$$

À cette vitesse, la distance parcourue pendant la phase 2 est la longueur de la place. Elle correspond aussi à l’écart lu sur le graphique.

$$
L=v_0\Delta t_2
$$

$$
\boxed{L\simeq5{,}5\ \mathrm{m}}
$$

Le document 4 demande au moins $5{,}1\ \mathrm{m}$. **La place est suffisamment longue.**

> [!PIEGE]
> Sur le document 6, l’ordonnée est le temps de parcours d’une impulsion ultrasonore. La durée de la phase de déplacement s’obtient en utilisant les distances en abscisse et la vitesse de la voiture.

### Q6

> [!INDICATION]
> Identifiez la surface qui réfléchit l’onde quand le capteur est devant un véhicule stationné, puis quand il est au niveau de la place vide.

> [!INDICATION]
> Divisez le trajet du son par deux pour obtenir la distance au réflecteur. Le document 5 permet de relier les deux distances mesurées à la profondeur recherchée.

#### Solution

Sur le document 5, un véhicule déjà garé se trouve à la distance latérale $d$ du capteur. Dans la partie stable de la phase 3 du document 6, le temps d’aller-retour correspondant vaut environ $4{,}0\ \mathrm{ms}$. On l’appelle $t_{\mathrm{obs}}$.

$$
2d=c_{\mathrm{son}}t_{\mathrm{obs}}
$$

$$
d\simeq\frac{340\times4{,}0\times10^{-3}}{2}\ \mathrm{m}
$$

$$
\boxed{d\simeq0{,}68\ \mathrm{m}}
$$

Cette valeur se situe dans l’intervalle demandé de $0{,}6$ à $0{,}7\ \mathrm{m}$. Devant la place libre, l’onde va jusqu’au trottoir, à la distance $d+h$. Sur le plateau de la phase 2, son temps d’aller-retour $t_{\mathrm{place}}$ vaut environ $19{,}5\ \mathrm{ms}$.

$$
d+h=\frac{c_{\mathrm{son}}t_{\mathrm{place}}}{2}
$$

On retire $d$, la partie du trajet située entre la voiture et l’alignement des véhicules stationnés.

$$
h=\frac{c_{\mathrm{son}}}{2}(t_{\mathrm{place}}-t_{\mathrm{obs}})
$$

$$
h\simeq\frac{340}{2}(19{,}5-4{,}0)\times10^{-3}\ \mathrm{m}
$$

$$
\boxed{h\simeq2{,}6\ \mathrm{m}}
$$

Une lecture en phase 1 autour de $3{,}5\ \mathrm{ms}$ donne une profondeur proche de $2{,}7\ \mathrm{m}$. Dans les deux cas, la profondeur est supérieure au minimum de $2{,}2\ \mathrm{m}$. **La longueur et la profondeur de la place permettent le stationnement.**

## Exercice 3 — Mathématiques

Chacune des quatre questions vaut un point et se résout indépendamment des autres. Pour la question à choix multiple, la lettre suffit sur la copie.

### Q1

> [!INDICATION]
> Appliquez les règles de la puissance d’une exponentielle, puis celles du produit et du quotient.

#### Solution

**Réponse D.** Les puissances du numérateur se simplifient en

$$
(\mathrm{e}^{-3x})^{2}=\mathrm{e}^{-6x}
$$

$$
(\mathrm{e}^{2x})^{-3}=\mathrm{e}^{-6x}
$$

Dans un produit d’exponentielles, on additionne les exposants. Le numérateur devient $\mathrm{e}^{-12x}$ et le dénominateur $\mathrm{e}^{11x}$. Le quotient se calcule par différence des exposants.

$$
\boxed{\frac{\mathrm{e}^{-12x}}{\mathrm{e}^{11x}}=\mathrm{e}^{-23x}}
$$

### Q2

> [!INDICATION]
> Identifiez les deux facteurs et dérivez-les avant d’appliquer la formule du produit.

#### Solution

Posons $u(x)=\mathrm{e}^{2x}$ et $v(x)=-3x+1$. La dérivée de l’exposant $2x$ apporte un facteur $2$.

$$
u'(x)=2\mathrm{e}^{2x}
$$

$$
v'(x)=-3
$$

La dérivée d’un produit s’écrit

$$
(uv)'=u'v+uv'
$$

On applique la formule, puis on met $\mathrm{e}^{2x}$ en facteur.

$$
f'(x)=2\mathrm{e}^{2x}(-3x+1)-3\mathrm{e}^{2x}
$$

$$
f'(x)=\mathrm{e}^{2x}\bigl(2(-3x+1)-3\bigr)
$$

$$
\boxed{f'(x)=\mathrm{e}^{2x}(-6x-1)}
$$

### Q3

> [!INDICATION]
> Calculez le module à partir des parties réelle et imaginaire. Rapportez ensuite chacune de ces parties au module.

> [!INDICATION]
> Identifiez l’angle dont le cosinus et le sinus sont les deux nombres obtenus, en vous aidant du cercle trigonométrique.

#### Solution

Pour $z=\sqrt{3}+\mathrm{i}$, la partie réelle est $\sqrt{3}$ et la partie imaginaire est $1$. Le module est la distance du point d’affixe $z$ à l’origine.

$$
|z|=\sqrt{(\sqrt{3})^2+1^2}
$$

$$
|z|=2
$$

Dans la forme $z=r(\cos\theta+\mathrm{i}\sin\theta)$, le rayon $r$ vaut $|z|$. En identifiant les parties réelle et imaginaire,

$$
\cos\theta=\frac{\sqrt{3}}{2}
$$

$$
\sin\theta=\frac{1}{2}
$$

Ces deux valeurs caractérisent l’angle $\pi/6$ modulo $2\pi$. Avec $\mathrm{e}^{\mathrm{i}\theta}=\cos\theta+\mathrm{i}\sin\theta$, on obtient

$$
\boxed{z=2\mathrm{e}^{\mathrm{i}\pi/6}}
$$

### Q4

> [!INDICATION]
> Isolez $\ln(x)$ comme une inconnue avant d’utiliser sa fonction réciproque.

> [!INDICATION]
> Conservez $\ln(10)$ sous forme exacte pour reconnaître ensuite une puissance de $10$.

#### Solution

L’inconnue $x$ est strictement positive. On ajoute $2{,}88$ aux deux membres de l’équation.

$$
\frac{2}{3\ln(10)}\ln(x)=6{,}88
$$

Comme $\ln(10)$ est non nul, on peut multiplier les deux membres par $\frac{3\ln(10)}{2}$.

$$
\ln(x)=6{,}88\times\frac{3\ln(10)}{2}
$$

$$
\ln(x)=10{,}32\ln(10)
$$

On applique l’exponentielle, réciproque du logarithme sur les réels strictement positifs.

$$
x=\mathrm{e}^{10{,}32\ln(10)}
$$

L’identité $a^b=\mathrm{e}^{b\ln(a)}$ pour $a>0$ donne la solution sous forme exacte.

$$
\boxed{x=10^{10{,}32}}
$$

## Exercice 4 — Les boissons en randonnée

La première partie suit l’énergie cédée par l’eau puis modélise la paroi qui la reçoit. La seconde utilise la masse de principe actif d’un comprimé et le bilan de transformation pour remonter à une teneur massique.

### Conservation d’une boisson chaude

### Q1

> [!INDICATION]
> Retrouvez la masse à partir du volume et de la masse volumique. Pour le signe de la variation, soustrayez la température de départ à celle atteinte après six heures.

#### Solution

La masse et la capacité thermique massique relient la variation de la température de l’eau liquide à sa variation d’énergie interne.

$$
m_{\mathrm{eau}}=\rho_{\mathrm{eau}}V
$$

$$
m_{\mathrm{eau}}=1{,}0\ \mathrm{kg}
$$

$$
\Delta U=m_{\mathrm{eau}}c_{\mathrm{eau}}(\theta_f-\theta_i)
$$

La capacité thermique massique est donnée en kilojoules par kilogramme et par degré Celsius. Avec un écart de température en degrés Celsius, le résultat est donc en kilojoules.

$$
\Delta U=1{,}0\times4{,}18\times(82-95)\ \mathrm{kJ}
$$

$$
\boxed{\Delta U\simeq-54\ \mathrm{kJ}}
$$

Le signe négatif traduit le refroidissement. **L’eau a perdu environ $54\ \mathrm{kJ}$.**

### Q2

> [!INDICATION]
> Raisonnez sur l’énergie cédée par l’eau pendant les six premières heures. Choisissez les unités pour obtenir une puissance en watts.

#### Solution

Le flux thermique mesure le transfert d’énergie par unité de temps. Un watt correspond à un joule par seconde. Le modèle assimile l’énergie cédée par l’eau à l’énergie transférée à travers la paroi. Dans le sens de l’eau vers l’extérieur, cette énergie vaut $-\Delta U$.

$$
\Phi_{\mathrm{moyen}}=\frac{-\Delta U}{\Delta t}
$$

On divise l’énergie convertie en joules par les six heures converties en secondes.

$$
\Phi_{\mathrm{moyen}}\simeq\frac{54\,340}{6\times3\,600}\ \mathrm{W}
$$

$$
\boxed{\Phi_{\mathrm{moyen}}\simeq2{,}5\ \mathrm{W}}
$$

### Q3

> [!INDICATION]
> À résistance thermique fixée, suivez l’évolution de l’écart de température pendant le refroidissement. Comparez alors la valeur initiale du flux à sa moyenne.

> [!INDICATION]
> Après le choix parmi les trois réponses, isolez la résistance thermique dans la relation fournie.

#### Solution

La température extérieure reste constante et l’eau refroidit. L’écart de température est donc maximal au départ. Le flux lui est proportionnel, donc sa valeur initiale dépasse la moyenne sur les six premières heures. **Seule la proposition a, $3{,}6\ \mathrm{W}$, dépasse $2{,}5\ \mathrm{W}$.**

Le rapport de l’écart de température au flux fournit la résistance thermique. Un écart de température a la même valeur numérique en kelvins et en degrés Celsius.

$$
R_{\mathrm{th}}=\frac{\theta_{\mathrm{int}}-\theta_{\mathrm{ext}}}{\Phi_i}
$$

$$
R_{\mathrm{th}}=\frac{95-25}{3{,}6}\ \mathrm{K}\cdot\mathrm{W}^{-1}
$$

$$
\boxed{R_{\mathrm{th}}\simeq19\ \mathrm{K}\cdot\mathrm{W}^{-1}}
$$

Vérifions la cohérence des données. À résistance constante, le flux varie dans le même rapport que l’écart de température. Après six heures, il vaudrait donc

$$
\Phi_f=\frac{82-25}{95-25}\,\Phi_i
$$

$$
\Phi_f\simeq2{,}9\ \mathrm{W}
$$

Or un flux décroissant ne peut pas finir au-dessus de sa moyenne, qui vaut ici $2{,}5\ \mathrm{W}$ d’après la Q2. La proposition a est le choix attendu, mais les données de l’énoncé ne sont pas toutes compatibles avec ce modèle.

### Q4

> [!INDICATION]
> Isolez la conductivité dans la relation de la paroi plane. Convertissez l’épaisseur en mètres et gardez la valeur de la résistance avant son arrondi.

#### Solution

On multiplie la relation de l’énoncé par $\lambda$, puis on divise par $R_{\mathrm{th}}$ pour obtenir

$$
\lambda=\frac{e}{R_{\mathrm{th}}S}
$$

L’épaisseur de $1{,}0\ \mathrm{cm}$ vaut $0{,}010\ \mathrm{m}$. On remplace $R_{\mathrm{th}}$ par l’expression calculée en Q3 pour conserver la précision intermédiaire.

$$
\lambda=\frac{0{,}010\times3{,}6}{0{,}098\times(95-25)}\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}
$$

$$
\boxed{\lambda\simeq0{,}0052\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}}
$$

La conductivité calculée est effective. Elle représente les deux parois et l’espace qui les sépare dans le modèle d’une paroi plane équivalente.

> [!METHODE]
> Dans un enchaînement de calculs, conserver l’expression de la grandeur intermédiaire évite de propager son arrondi au résultat final.

### Q5

> [!INDICATION]
> Parmi les modes de transfert thermique, repérez ceux qui mettent en jeu la matière présente entre les deux parois.

#### Solution

Le gaz très raréfié conduit peu la chaleur. Sa raréfaction limite aussi les mouvements du gaz responsables de la convection. **Le vide partiel améliore ainsi l’isolation de la boisson.** Un transfert par rayonnement demeure possible à travers cet espace.

### Approvisionnement en eau : les pastilles de purification

### Q6

> [!INDICATION]
> Repérez la masse du composé étudié dans un comprimé. Choisissez pour la masse la même unité que celle qui figure au numérateur de la masse molaire.

#### Solution

Pour préparer $1{,}0\ \mathrm{L}$, on prend un comprimé. Il contient $3{,}5\ \mathrm{mg}$ de NaDCC, soit $3{,}5\times10^{-3}\ \mathrm{g}$. La masse molaire exprime la masse d’une mole. On divise la masse de NaDCC par sa masse molaire pour obtenir la quantité de matière introduite.

$$
n_{\mathrm{NaDCC}}=\frac{m_{\mathrm{NaDCC}}}{M_{\mathrm{NaDCC}}}
$$

$$
n_{\mathrm{NaDCC}}=\frac{3{,}5\times10^{-3}}{219{,}95}\ \mathrm{mol}
$$

$$
\boxed{n_{\mathrm{NaDCC}}\simeq1{,}6\times10^{-5}\ \mathrm{mol}}
$$

### Q7

> [!INDICATION]
> Appliquez la proportion entre les quantités de matière de NaDCC et d’élément chlore donnée dans l’énoncé. Utilisez ensuite la masse molaire du chlore.

#### Solution

Une mole de NaDCC libère deux moles d’élément chlore selon la transformation décrite.

$$
n_{\mathrm{Cl}}=2n_{\mathrm{NaDCC}}
$$

On utilise la masse molaire de l’élément chlore, $M(\mathrm{Cl})=35{,}5\ \mathrm{g}\cdot\mathrm{mol}^{-1}$.

$$
m_{\mathrm{Cl}}=n_{\mathrm{Cl}}M(\mathrm{Cl})
$$

$$
m_{\mathrm{Cl}}=2\times\frac{3{,}5\times10^{-3}}{219{,}95}\times35{,}5\ \mathrm{g}
$$

La masse obtenue vaut environ $1{,}13\times10^{-3}\ \mathrm{g}$. En milligrammes, à deux chiffres significatifs,

$$
\boxed{m_{\mathrm{Cl}}\simeq1{,}1\ \mathrm{mg}}
$$

### Q8

> [!INDICATION]
> Divisez la masse de chlore par le volume traité. Parmi les deux teneurs mentionnées dans l’énoncé, repérez celle qui constitue une valeur maximale.

#### Solution

La teneur en chlore libre est une masse par unité de volume. Ici, le volume traité est de $1{,}0\ \mathrm{L}$.

$$
C_m=\frac{m_{\mathrm{Cl}}}{V}
$$

$$
C_m\simeq\frac{1{,}1}{1{,}0}\ \mathrm{mg}\cdot\mathrm{L}^{-1}
$$

$$
\boxed{C_m\simeq1{,}1\ \mathrm{mg}\cdot\mathrm{L}^{-1}}
$$

Le résultat se situe en deçà du maximum de $5\ \mathrm{mg}\cdot\mathrm{L}^{-1}$ fourni par l’énoncé. La teneur de $0{,}1\ \mathrm{mg}\cdot\mathrm{L}^{-1}$ correspond au repère cité pour le réseau d’eau du robinet. **Dans les conditions de l’exercice, l’eau traitée satisfait le critère de potabilité lié à la teneur en chlore libre.**

## Bilan

- Avant de projeter un bilan de forces ou d’évaluer un transfert, fixez une orientation. Le poids, la poussée et les frottements prennent ainsi leur signe dans l’équation du mouvement. De même, l’énergie perdue par l’eau fournit un flux positif lorsqu’on l’oriente vers l’extérieur.
- Pour un trajet aller-retour, divisez la distance totale parcourue par deux avant de l’interpréter comme une distance à l’obstacle. Pour mesurer une durée entre deux positions d’un véhicule, utilisez sa vitesse et l’écart entre les abscisses.
- En analyse, revoyez la dérivation d’un produit et le passage du logarithme à sa fonction réciproque, l’exponentielle. Pour les complexes, le passage à la forme exponentielle repose sur le module et l’identification simultanée du cosinus et du sinus.
- Dans un calcul en chaîne, gardez les valeurs intermédiaires avant arrondi et choisissez les unités de la grandeur recherchée. Le calcul d’une conductivité et celui d’une masse à partir d’une quantité de matière illustrent ce réflexe.
