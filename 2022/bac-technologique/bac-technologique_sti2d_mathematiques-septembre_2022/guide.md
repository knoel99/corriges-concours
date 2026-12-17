# Bac technologique STI2D — Mathématiques (septembre) 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/006f9a27dd1916a05132489df3ca781cd126511a#diff-ba4b7c5fe6788fabc7fd964a19f950cd0f6323f515ef83611b3f4cb48eb069cf) |

## Présentation du sujet

L’épreuve de spécialité de physique-chimie et mathématiques dure 3 heures. La calculatrice est autorisée avec le mode examen actif ou, pour un modèle de type collège, sans mémoire. L’épreuve compte pour 14 points en physique-chimie et 6 points en mathématiques.

- **Exercice 1 (4 points), Une horloge au jus d’orange.** La réaction de la pile est suivie d’une étude du pH par un modèle exponentiel.
- **Exercice 2 (6 points), Le talkie-walkie.** La fréquence sert à dimensionner l’antenne, identifier une note et contrôler la bande passante. Le logarithme décimal intervient dans l’étude de la sonnerie.
- **Exercice 3 (4 points), Mathématiques.** Choisir quatre questions indépendantes parmi six et indiquer leurs numéros au début de l’exercice. Les thèmes sont le logarithme népérien, l’exponentielle, les équations différentielles, les complexes et la trigonométrie.
- **Exercice 4 (6 points), au choix.** L’option A porte sur le bilan énergétique d’un VTT électrique. L’option B traite la dilution, le détartrage et l’échauffement lors d’une réaction acido-basique.

Un découpage possible réserve 30 minutes à chacun des exercices 1 et 3, 50 minutes à chacun des exercices 2 et 4, puis 20 minutes pour parcourir le sujet et relire la copie. Les calculs de valeurs initiales, de vitesse et de dilution sont des points d’entrée rapides. Les comparaisons de seuils demandent davantage d’attention aux unités et aux arrondis.

Toutes les options sont corrigées. Pour s’entraîner, chercher chaque réponse, ouvrir une indication en cas de blocage, puis reprendre le calcul avant de lire la solution.

## Exercice 1 · Partie A — Étude de la pile

Une demi-équation électronique indique le rôle de l’électrode. Une oxydation libère des électrons à l’anode. Une réduction capte des électrons à la cathode. Le déplacement des électrons dans les fils est de sens opposé au courant conventionnel.

### Q1

> [!INDICATION]
> Dans quelle demi-équation les électrons sont-ils produits ? Utiliser cette information pour placer l’anode et orienter la flèche dans les fils.

#### Solution

Le magnésium cède des électrons à l’anode, siège de l’oxydation. Les ions hydrogène les captent à la cathode de cuivre.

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

Les deux électrodes plongent dans le même électrolyte. **Les électrons quittent l’anode de magnésium (−), traversent l’horloge et rejoignent la cathode de cuivre (+) par le circuit extérieur.**

### Q2

> [!INDICATION]
> Vérifier que les deux demi-équations font intervenir le même nombre d’électrons, puis les additionner membre à membre.

#### Solution

Deux électrons sont libérés par le magnésium et deux sont captés par les ions hydrogène. Ils se simplifient en additionnant les demi-équations.

$$
\boxed{\mathrm{Mg(s)}+2\,\mathrm{H^+(aq)}\longrightarrow \mathrm{Mg^{2+}(aq)}+\mathrm{H_2(g)}}
$$

L’équation conserve un atome de magnésium, deux atomes d’hydrogène et une charge totale de $+2$ de chaque côté.

### Q3

> [!INDICATION]
> Repérer de quel côté de l’équation figurent les ions hydrogène. Rappeler ensuite l’effet d’une baisse de leur concentration sur le pH.

#### Solution

Les ions $\mathrm{H^+}$ sont consommés par la réaction. Leur concentration diminue et le jus d’orange devient moins acide. Avec la concentration de référence $c^\circ=1\,\mathrm{mol\,L^{-1}}$, on écrit

$$
\mathrm{pH}=-\log\left(\frac{[\mathrm{H^+}]}{c^\circ}\right)
$$

Le logarithme est croissant et le signe moins inverse le sens de variation. **Le pH augmente au cours de l’expérience**, ce qui est cohérent avec les mesures.

### Q4

> [!INDICATION]
> Écrire la relation entre la quantité d’électricité, l’intensité et la durée pour un courant constant. Vérifier les unités avant de faire la division.

> [!INDICATION]
> Diviser ensuite la durée trouvée par l’autonomie d’une pile au jus d’orange. Pour couvrir toute la durée, rechercher le plus petit nombre entier de piles qui suffit.

#### Solution

À courant constant, la charge transférée vaut $I\Delta t$. Les unités $\mathrm{mA\,h}$ et $\mathrm{mA}$ donnent une durée en heures.

$$
t_{\mathrm{LR6}}=\frac{Q}{I}
$$

$$
t_{\mathrm{LR6}}=\frac{2\,800\,\mathrm{mA\,h}}{0{,}3\,\mathrm{mA}}
$$

$$
\boxed{t_{\mathrm{LR6}}\simeq9{,}3\times10^3\,\mathrm{h}}
$$

On rapporte la durée avant arrondi à l’autonomie d’une pile au jus d’orange.

$$
N\simeq\frac{9\,333{,}3}{21}
$$

Le quotient vaut environ $444{,}4$. **Avec les durées nominales, il faut 445 piles utilisées successivement** pour couvrir l’autonomie de la LR6.

## Exercice 1 · Partie B — Étude mathématique

Le temps $t$ se compte en minutes depuis le démarrage. Le logarithme népérien inverse l’exponentielle. Lorsque l’argument de l’exponentielle tend vers $-\infty$, sa valeur tend vers zéro.

### Q1

> [!INDICATION]
> Remplacer $t$ par zéro et rappeler la valeur de l’exponentielle en zéro.

#### Solution

L’instant de mise en fonctionnement correspond à $t=0$. Le terme exponentiel vaut alors 1.

$$
f(0)=6{,}571-2{,}671
$$

$$
\boxed{f(0)=3{,}9}
$$

**La valeur modélisée du pH initial est 3,9.** Elle coïncide avec le pH relevé au début de l’expérience.

### Q2.a

> [!INDICATION]
> Partir de la valeur de pH sur l’axe vertical. Comment lire le temps correspondant à l’intersection avec la courbe ?

#### Solution

L’horizontale d’ordonnée 5 coupe $\mathcal C_f$ une seule fois. On projette l’intersection sur l’axe des abscisses et on lit environ $140\,\mathrm{min}$.

Deux heures représentent $120\,\mathrm{min}$. Les $20\,\mathrm{min}$ restantes donnent **un temps d’environ 2 h 20 min**.

### Q2.b

> [!INDICATION]
> Isoler l’exponentielle dans l’équation, en gardant le quotient exact.

> [!INDICATION]
> Prendre ensuite le logarithme népérien des deux membres. Convertir la solution seulement après avoir évalué l’expression.

#### Solution

En soustrayant le pH recherché à $6{,}571$ et en isolant le terme exponentiel, on obtient

$$
\mathrm{e}^{-t/261}=\frac{1{,}571}{2{,}671}
$$

Le quotient est positif. Le logarithme népérien transforme l’égalité en

$$
-\frac{t}{261}=\ln\left(\frac{1{,}571}{2{,}671}\right)
$$

$$
t=261\ln\left(\frac{2{,}671}{1{,}571}\right)
$$

Les transformations sont réversibles et la valeur obtenue est positive. Le calcul donne

$$
t\simeq138{,}52\,\mathrm{min}
$$

**Le résultat arrondi est 139 min, soit 2 h 19 min.** L’écart avec les quelque $140\,\mathrm{min}$ lus sur le graphique s’explique par la précision de la lecture.

### Q3

> [!INDICATION]
> Étudier d’abord la limite de l’exposant $-t/261$. Pour la comparaison avec l’expérience, distinguer le temps final mesuré et un temps qui tend vers l’infini.

#### Solution

L’exposant tend vers $-\infty$ quand $t$ croît indéfiniment. On a donc

$$
\lim_{t\to+\infty}\mathrm{e}^{-t/261}=0
$$

$$
\boxed{\lim_{t\to+\infty} f(t)=6{,}571}
$$

À la durée nominale de l’expérience, $21\,\mathrm h$ soit $1\,260\,\mathrm{min}$, le modèle donne

$$
f(1\,260)\simeq6{,}5496
$$

Cette valeur s’arrondit à $6{,}5$ au dixième. **Le modèle est compatible avec le pH final mesuré.**

## Exercice 2 · 1. Antenne de la radio

Pour une onde électromagnétique, la célérité est le produit de la longueur d’onde par la fréquence. On utilisera des hertz pour la fréquence et des mètres par seconde pour la célérité.

### Q1.1

> [!INDICATION]
> Convertir en hertz la fréquence du canal demandé et exprimer sa longueur d’onde. Relire la définition d’une antenne demi-onde.

#### Solution

Le canal 3 est à $446{,}03125\,\mathrm{MHz}$, soit $446{,}03125\times10^6\,\mathrm{Hz}$. La longueur d’onde vaut

$$
\lambda_3=\frac{c}{f_3}
$$

Une antenne demi-onde a pour longueur totale

$$
\ell=\frac{c}{2f_3}
$$

$$
\ell=\frac{3{,}00\times10^8}{2\times446{,}03125\times10^6}\,\mathrm{m}
$$

$$
\boxed{\ell\simeq0{,}336\,\mathrm{m}}
$$

### Q1.2

> [!INDICATION]
> Comparer la longueur calculée à l’ordre de grandeur de la partie visible de l’antenne. La main et le boîtier donnent des repères sur la photo.

#### Solution

Le brin visible paraît bien plus court que les $34\,\mathrm{cm}$ calculés, à en juger par la main qui tient l’appareil. **L’appareil paraît donc équipé d’une antenne plus courte qu’un dipôle demi-onde.**

## Exercice 2 · 2. Transmission d’un son musical

Le tracé temporel montre la répétition du signal. Le spectre montre ses fréquences et les amplitudes associées. Pour un signal périodique, la fréquence fondamentale est l’inverse de la période.

### Q2.1

> [!INDICATION]
> Observer la forme d’un motif complet et la comparer à celle d’une sinusoïde.

#### Solution

Un son pur correspond à un signal sinusoïdal. Ici, la courbe présente un motif périodique qui contient plusieurs maxima et minima de hauteurs différentes. **Le signal est non sinusoïdal, donc le son est complexe.**

### Q2.2

> [!INDICATION]
> Repérer deux grands maxima séparés par plusieurs répétitions du motif. Utiliser leur écart pour estimer la durée d’une seule période.

> [!INDICATION]
> Convertir la période en secondes, prendre son inverse, puis comparer la fréquence obtenue aux valeurs du tableau.

#### Solution

Le premier grand maximum est vers $0{,}2\,\mathrm{ms}$ et le neuvième vers $7{,}7\,\mathrm{ms}$. Il y a huit intervalles entre ces neuf maxima.

$$
T\simeq \frac{7{,}7-0{,}2}{8}\,\mathrm{ms}
$$

$$
T\simeq0{,}94\,\mathrm{ms}
$$

En utilisant $T$ en secondes, soit environ $9{,}4\times10^{-4}\,\mathrm s$, on obtient

$$
f_0=\frac{1}{T}
$$

$$
f_0\simeq1{,}06\times10^3\,\mathrm{Hz}
$$

La valeur du tableau la plus proche est $1\,046\,\mathrm{Hz}$. **L’instrument joue un do5.**

> [!METHODE]
> Une durée mesurée sur plusieurs périodes réduit l’effet de l’incertitude de lecture. Choisir des points qui occupent la même place dans le motif.

### Q2.3

> [!INDICATION]
> Compter les raies, puis repérer la plus petite fréquence positive visible. Les deux informations répondent à des questions différentes.

#### Solution

Un son pur se traduirait par une seule raie de fréquence positive. Ici, plusieurs raies sont visibles, ce qui montre que **le son est complexe**.

La première raie est proche de $1{,}06\,\mathrm{kHz}$. C’est le fondamental. Les autres raies sont situées près de ses multiples entiers et représentent des harmoniques. La fréquence du fondamental concorde avec la lecture temporelle et confirme **le do5**.

> [!PIEGE]
> La hauteur d’une raie sur le spectre donne son amplitude. Pour identifier la note, utiliser la fréquence du fondamental sur l’axe horizontal.

### Q2.4

> [!INDICATION]
> Chercher la raie située le plus loin vers la droite. Vérifier l’unité de l’axe des fréquences.

#### Solution

La fréquence maximale est l’abscisse de la dernière raie visible. Elle se trouve un peu au-dessus de $5\,\mathrm{kHz}$.

$$
\boxed{f_m\simeq5{,}3\,\mathrm{kHz}}
$$

### Q2.5

> [!INDICATION]
> Calculer l’écart de fréquence entre deux porteuses voisines, puis comparer cet écart au seuil donné dans le sujet.

#### Solution

On utilise les porteuses des canaux 3 et 4, dont l’écart donne la bande passante $B$.

$$
B=f_4-f_3
$$

$$
B=(446{,}04375-446{,}03125)\,\mathrm{MHz}
$$

La différence vaut $0{,}01250\,\mathrm{MHz}$.

$$
B=12{,}5\,\mathrm{kHz}
$$

Dans le modèle du sujet, la fréquence maximale de la mélodie est estimée à partir de la note la plus aiguë. Le seuil à respecter vaut

$$
2f_m\simeq10{,}6\,\mathrm{kHz}
$$

La bande passante disponible est supérieure à ce seuil. **Elle est suffisante pour transmettre sans déformation toute mélodie de cet instrument dans les conditions du sujet.**

## Exercice 2 · 3. Sonnerie du talkie-walkie

Le niveau sonore en décibels utilise un logarithme décimal. L’intensité est une puissance rapportée à une surface. Dans le modèle du sujet, cette surface est celle d’une sphère de rayon égal à la distance à la source.

### Q3.1

> [!INDICATION]
> Passer du niveau sonore à l’intensité au point de mesure. En déduire la puissance en exprimant le rayon en mètres.

#### Solution

À $50\,\mathrm{cm}$, le niveau mesuré est $87\,\mathrm{dB}$. On en déduit l’intensité à cette distance.

$$
I_1=I_0\,10^{L_1/10}
$$

$$
I_1\simeq5{,}01\times10^{-4}\,\mathrm{W\,m^{-2}}
$$

La puissance est le produit de cette intensité par la surface de la sphère de rayon $R_1=0{,}50\,\mathrm m$.

$$
P=4\pi R_1^2I_1
$$

$$
P\simeq 4\pi(0{,}50)^2\times5{,}01\times10^{-4}\,\mathrm W
$$

$$
\boxed{P\simeq1{,}6\times10^{-3}\,\mathrm W}
$$

### Q3.2

> [!INDICATION]
> Le rapport des intensités se déduit du rapport des distances à puissance fixe.

> [!INDICATION]
> Soustraire les deux expressions du niveau sonore pour faire apparaître le logarithme du rapport des intensités.

#### Solution

La distance est multipliée par dix. En divisant les deux expressions de l’intensité, la puissance de la sonnerie se simplifie.

$$
\frac{I_2}{I_1}=\left(\frac{R_1}{R_2}\right)^2
$$

$$
\frac{I_2}{I_1}=10^{-2}
$$

La différence des niveaux se déduit de la propriété du logarithme d’un quotient.

$$
L_2-L_1=10\log\left(\frac{I_2}{I_1}\right)
$$

$$
L_2-L_1=-20\,\mathrm{dB}
$$

On ajoute cette variation au niveau initial de $87\,\mathrm{dB}$.

$$
\boxed{L_2=67\,\mathrm{dB}}
$$

## Exercice 3 — Mathématiques

Pour le QCM de la question 1, il suffit d’indiquer les réponses sur la copie. Les calculs ci-dessous permettent de retrouver les propriétés utilisées.

### Q1.1

> [!INDICATION]
> Factoriser 35 en deux entiers, puis rappeler la propriété du logarithme d’un produit.

#### Solution

Le logarithme d’un produit de deux réels strictement positifs est la somme de leurs logarithmes. Le nombre 35 se factorise en $5\times7$.

$$
\boxed{\ln(35)=\ln(5)+\ln(7)}
$$

**Réponse b.**

### Q1.2

> [!INDICATION]
> Décomposer 20 comme une somme et utiliser la propriété de l’exponentielle d’une somme.

#### Solution

L’exponentielle d’une somme est le produit des exponentielles. Les exposants 5 et 15 ont pour somme 20.

$$
\boxed{\mathrm{e}^{20}=\mathrm{e}^5\times\mathrm{e}^{15}}
$$

**Réponse d.**

### Q2.1

> [!INDICATION]
> Quelle distance a déjà été parcourue au départ ? Reporter cette valeur dans le modèle.

#### Solution

Au départ, le coureur a parcouru $0\,\mathrm m$ et l’argument du logarithme vaut 1.

$$
f(0)=28\ln(1)+70
$$

Comme $\ln(1)=0$, **la fréquence cardiaque de départ est de 70 battements par minute**.

### Q2.2

> [!INDICATION]
> Isoler le logarithme, puis appliquer la fonction réciproque de $\ln$. Penser au décalage entre $x+1$ et $x$.

#### Solution

L’équation $f(x)=185$ s’écrit

$$
\ln(x+1)=\frac{185-70}{28}
$$

En exponentiant chaque membre,

$$
x+1=\mathrm{e}^{115/28}
$$

$$
x=\mathrm{e}^{115/28}-1
$$

L’expression donne $x\simeq59{,}77$. La solution est bien comprise entre 0 et $100\,\mathrm m$. **La fréquence atteint 185 battements par minute après environ 60 m.**

### Q3.1

> [!INDICATION]
> Commencer par chercher une température constante compatible avec l’équation différentielle.

> [!INDICATION]
> Poser une nouvelle fonction égale à l’écart à cette température. Chercher l’équation différentielle satisfaite par cet écart.

#### Solution

Si $y$ est constante, sa dérivée est nulle. La valeur d’équilibre $y_*$ vérifie

$$
0=-0{,}2y_*+44
$$

$$
y_*=220
$$

On pose $u=y-220$. La dérivée de $u$ est celle de $y$. En remplaçant $y$ par $u+220$ dans l’équation, le terme constant se simplifie.

$$
u'=-0{,}2u
$$

Les solutions de $u'=au$ sont les fonctions $t\mapsto C\mathrm{e}^{at}$ pour $C$ réel. Ici, on reconstitue $y$ en ajoutant la valeur d’équilibre à $u$. Tous les réels $C$ conviennent.

$$
\boxed{y(t)=220+C\mathrm{e}^{-0{,}2t}}
$$

> [!METHODE]
> Pour résoudre $y'=ay+b$ avec $a\ne 0$, soustraire la solution constante ramène à l’équation homogène.

### Q3.2

> [!INDICATION]
> Évaluer la famille de solutions en $t=0$ et traduire la température de départ par une équation portant sur la constante.

#### Solution

Le terme $\mathrm{e}^{-0{,}2t}$ vaut 1 pour $t=0$. La température initiale impose donc

$$
220+C=25
$$

$$
C=-195
$$

Pour tout $t\ge 0$, la température modélisée, en degrés Celsius, est

$$
\boxed{f(t)=220-195\mathrm{e}^{-0{,}2t}}
$$

On retrouve $25\,^\circ\mathrm C$ au départ et la température tend vers $220\,^\circ\mathrm C$.

### Q4.1

> [!INDICATION]
> Calculer la distance à l’origine du point de coordonnées $(\sqrt{3},-1)$. Diviser ensuite chaque coordonnée par cette distance.

#### Solution

Les parties réelle et imaginaire donnent le module.

$$
|z|=\sqrt{(\sqrt{3})^2+(-1)^2}
$$

$$
|z|=2
$$

Les coordonnées divisées par ce module donnent le cosinus et le sinus d’un argument $\theta$.

$$
\cos\theta=\frac{\sqrt{3}}{2}
$$

$$
\sin\theta=-\frac12
$$

Le point est dans le quatrième quadrant, ce qui permet de choisir $-\pi/6$. D’où

$$
\boxed{z=2\mathrm{e}^{-\mathrm{i}\pi/6}}
$$

### Q4.2

> [!INDICATION]
> Écrire le signe négatif de $z'$ comme un facteur exponentiel de module 1.

> [!INDICATION]
> Pour un quotient, diviser les modules et soustraire les arguments dans l’ordre numérateur moins dénominateur.

#### Solution

On sait que $-1=\mathrm{e}^{\mathrm{i}\pi}$. En multipliant les exponentielles, on obtient une écriture de $z'$ à module positif.

$$
z'=\sqrt{2}\,\mathrm{e}^{\mathrm{i}(\pi+\pi/4)}
$$

L’argument $5\pi/4$ est équivalent à $-3\pi/4$ modulo $2\pi$. Avec ce dernier argument, le quotient a pour module $2/\sqrt{2}$ et pour argument

$$
-\frac{\pi}{6}-\left(-\frac{3\pi}{4}\right)=\frac{7\pi}{12}
$$

$$
\boxed{\frac{z}{z'}=\sqrt{2}\,\mathrm{e}^{7\mathrm{i}\pi/12}}
$$

> [!PIEGE]
> Un signe moins devant une écriture exponentielle correspond à un demi-tour sur le cercle trigonométrique. Le module de la forme exponentielle est positif ici.

### Q5

> [!INDICATION]
> Traduire la demi-vie par une égalité entre le nombre de noyaux restants et le nombre initial. Simplifier ensuite avant de prendre le logarithme.

#### Solution

À la demi-vie $t_{1/2}$, il reste la moitié des noyaux.

$$
N(t_{1/2})=\frac{N(0)}{2}
$$

On substitue le modèle et on divise par $N(0)>0$.

$$
\mathrm{e}^{-0{,}086t_{1/2}}=\frac12
$$

$$
-0{,}086t_{1/2}=\ln\left(\frac12\right)
$$

Comme $\ln(1/2)=-\ln 2$, on obtient

$$
t_{1/2}=\frac{\ln 2}{0{,}086}
$$

Le calcul donne environ $8{,}06\,\mathrm{jours}$. **La demi-vie est de 8 jours à l’unité près.**

### Q6.1

> [!INDICATION]
> Calculer successivement les dérivées première et seconde, puis substituer dans le membre de gauche de l’équation.

#### Solution

La dérivée du sinus est le cosinus et celle du cosinus est l’opposé du sinus. En les appliquant successivement,

$$
f'(x)=\cos x-\sin x
$$

$$
f''(x)=-\sin x-\cos x
$$

La dérivée seconde est l’opposée de $f$. Pour tout réel $x$,

$$
\boxed{f''(x)+f(x)=0}
$$

**La fonction donnée est solution sur $\mathbb R$.**

### Q6.2

> [!INDICATION]
> Partir du membre de droite et développer le cosinus de la différence. Utiliser les valeurs exactes du sinus et du cosinus de $\pi/4$.

#### Solution

La formule de la différence donnée dans le sujet s’applique à $x$ et $\pi/4$.

$$
\sqrt{2}\cos\left(x-\frac{\pi}{4}\right)=\sqrt{2}\left(\cos x\cos\frac{\pi}{4}+\sin x\sin\frac{\pi}{4}\right)
$$

Comme le sinus et le cosinus de cet angle valent chacun $1/\sqrt 2$, les deux coefficients de $\cos x$ et de $\sin x$ se simplifient en 1. On retrouve leur somme.

$$
\boxed{f(x)=\sqrt{2}\cos\left(x-\frac{\pi}{4}\right)}
$$

## Exercice 4 – A — Quelques caractéristiques d’un VTT à assistance électrique

Le bilan compare l’énergie disponible sur une durée choisie et celle qu’exige l’ascension. Une puissance constante fournit une énergie égale à son produit par la durée. En unités SI, un watt représente un joule par seconde.

### Q1

> [!INDICATION]
> Utiliser la distance totale et convertir la durée en secondes avant de calculer la vitesse moyenne.

#### Solution

La durée de $30\,\mathrm{min}$ correspond à $1\,800\,\mathrm{s}$. Le quotient de la distance parcourue par cette durée donne la vitesse moyenne.

$$
v=\frac d{\Delta t}
$$

$$
v=\frac{7{,}54\times10^3\,\mathrm{m}}{1\,800\,\mathrm{s}}
$$

$$
\boxed{v\simeq4{,}19\,\mathrm{m\,s^{-1}}}
$$

On conserve la valeur avant arrondi pour le bilan énergétique, où la vitesse intervient au cube.

### Q2.1

> [!INDICATION]
> Projeter le déplacement sur un axe vertical orienté vers le haut et tenir compte de l’orientation du poids.

#### Solution

Le poids est vertical, dirigé vers le bas et de norme $mg$. Dans son produit scalaire avec le déplacement, seule compte la composante verticale de celui-ci, égale à $\Delta z$.

$$
\boxed{W_{\vec P}=-mg\Delta z}
$$

> [!METHODE]
> Entre deux altitudes données, le travail du poids est fixé par la dénivellation. La longueur du trajet intervient dans le calcul de la vitesse.

### Q2.2

> [!INDICATION]
> Remplacer les grandeurs par les données et relier le signe du travail au sens de la montée.

#### Solution

$$
W_{\vec P}=-85\times 9{,}8\times 5{,}8\times10^2\,\mathrm{J}
$$

$$
\boxed{W_{\vec P}\simeq-4{,}8\times10^5\,\mathrm{J}}
$$

Le poids est orienté vers les altitudes décroissantes et la composante verticale du déplacement vers les altitudes croissantes. **Le travail est négatif et donc résistant.** Le gain d’énergie potentielle du système vaut l’opposé de ce travail.

### Q3.1

> [!INDICATION]
> Relever dans le tableau le pourcentage d’assistance du mode standard et l’appliquer à la puissance musculaire indiquée dans la question. Additionner les deux puissances et en déduire l’énergie apportée.

#### Solution

En mode standard, le moteur ajoute $1{,}60$ fois la puissance musculaire.

$$
P_{\text{apportée}}=(1+1{,}60)P_{\mathrm{musculaire}}
$$

$$
P_{\text{apportée}}=2{,}60\times111\,\mathrm W
$$

$$
\boxed{P_{\text{apportée}}=288{,}6\,\mathrm W}
$$

À cette puissance supposée constante, l’énergie apportée pendant $\Delta t$ vaut

$$
\boxed{E_{\text{apportée}}=P_{\text{apportée}}\Delta t}
$$

### Q3.2

> [!INDICATION]
> Utiliser la puissance des frottements donnée dans le sujet, à la vitesse moyenne supposée constante pendant la montée.

#### Solution

On modélise la montée à la vitesse moyenne $v$. La puissance dissipée est alors constante.

$$
P_{\mathrm{air}}=kv^3
$$

L’énergie dissipée, comptée positivement, vaut

$$
\boxed{E_{\mathrm{air}}=kv^3\Delta t}
$$

### Q3.3

> [!INDICATION]
> Dans un modèle à vitesse constante, repérer la forme d’énergie mécanique qui augmente et la dissipation qui s’ajoute au besoin.

> [!INDICATION]
> Calculer séparément l’énergie disponible et l’énergie nécessaire sur 30 minutes. Conserver des chiffres jusqu’à la comparaison.

#### Solution

L’énergie cinétique est constante dans le modèle. Le cycliste et l’assistance doivent fournir le gain d’énergie potentielle de pesanteur et compenser l’énergie dissipée par l’air.

$$
E_{\text{nécessaire}}=mg\Delta z+kv^3\Delta t
$$

Pour une montée de $1\,800\,\mathrm s$, la dénivellation demande $483\,140\,\mathrm J$ avec les valeurs nominales. Les frottements de l’air dissipent environ $33\,076\,\mathrm J$, calculés avec $v=d/\Delta t$ avant arrondi. On obtient

$$
E_{\text{nécessaire}}\simeq516\,216\,\mathrm J
$$

La puissance apportée pendant la même durée fournit

$$
E_{\text{apportée}}=288{,}6\times1\,800\,\mathrm J
$$

$$
E_{\text{apportée}}=519\,480\,\mathrm J
$$

Il reste environ $3{,}3\,\mathrm{kJ}$ de marge avec les valeurs nominales. **L’objectif de 30 min est donc réalisable dans ce modèle.**

> [!PIEGE]
> Une comparaison de valeurs très proches peut être masquée par un arrondi intermédiaire. Garder les chiffres de calcul jusqu’à la conclusion et interpréter l’écart à la précision des données.

### Q4

> [!INDICATION]
> Relire quelles forces ont été retenues dans le bilan. Chercher une cause de dissipation supplémentaire sur un chemin réel.

#### Solution

**La résistance au roulement a pu être significative sur le chemin de montée.** Une partie de la puissance totale est alors consacrée à compenser cette résistance. La même puissance musculaire moyenne peut conduire à une vitesse plus faible.

La marge du bilan idéal est inférieure à 1 % de l’énergie nécessaire. Des pertes supplémentaires suffisent donc à mettre en défaut la prévision de 30 minutes.

## Exercice 4 – B · 1. Solution commerciale d’acide chlorhydrique

Une dilution conserve la quantité de soluté contenue dans le volume prélevé. Pour passer de la concentration massique à la concentration molaire, on divise par la masse molaire.

### Q1.1

> [!INDICATION]
> Identifier les dangers représentés par les pictogrammes, puis associer à chaque type d’exposition une protection adaptée.

#### Solution

Le symbole des éprouvettes qui attaquent une main et un métal signale un danger de corrosion. Le point d’exclamation signale notamment un risque d’irritation. **Porter une blouse, des lunettes de protection et des gants compatibles avec les produits corrosifs. Manipuler sous hotte** pour limiter l’exposition aux vapeurs.

### Q1.2

> [!INDICATION]
> Égaler la quantité de soluté prélevée dans la solution mère à celle contenue dans la fiole après dilution.

> [!INDICATION]
> Choisir la verrerie jaugée en fonction des deux volumes. Penser à l’ordre d’introduction de l’eau et de l’acide.

#### Solution

La quantité de soluté $n=CV$ se conserve au cours de la dilution.

$$
C_{\text{mère}}V_{\text{prélevé}}=C_{\text{diluée}}V_{\mathrm{final}}
$$

La concentration est divisée par cinq, donc

$$
V_{\text{prélevé}}=\frac{V_{\mathrm{final}}}{5}
$$

$$
\boxed{V_{\text{prélevé}}=20{,}0\,\mathrm{mL}}
$$

1. En laboratoire sous hotte, avec les protections de la question précédente, préparer une **fiole jaugée de 100,0 mL** contenant déjà de l’eau distillée.
2. Prélever **20,0 mL** de solution mère avec la pipette jaugée correspondante et une propipette. Introduire lentement le prélèvement dans l’eau de la fiole en agitant doucement pour limiter l’échauffement local.
3. Après retour à température ambiante, compléter avec de l’eau distillée. Ajuster le bas du ménisque au trait de jauge, à hauteur des yeux, puis boucher et homogénéiser.

### Q1.3

> [!INDICATION]
> Relever la concentration massique à la ligne voulue du tableau. Convertir les grammes de soluté par litre en moles de soluté par litre, puis appliquer le facteur de dilution.

#### Solution

Pour 32 % en masse, on lit $c_m=370{,}88\,\mathrm{g\,L^{-1}}$. On additionne les masses molaires de l’hydrogène et du chlore.

$$
M(\mathrm{HCl})=(1{,}0+35{,}5)\,\mathrm{g\,mol^{-1}}
$$

$$
M(\mathrm{HCl})=36{,}5\,\mathrm{g\,mol^{-1}}
$$

La concentration molaire de la solution mère est $c_m/M(\mathrm{HCl})$. Celle de la solution fille vaut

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

> [!INDICATION]
> Chercher le carbone qui porte à la fois une double liaison avec un oxygène et une liaison simple avec un groupe OH.

#### Solution

La formule semi-développée du document s’écrit avec le groupe caractéristique encadré.

$$
\mathrm{CH_3}-\boxed{\mathrm{C}(=\mathrm O)-\mathrm{OH}}
$$

L’ensemble $\mathrm{-COOH}$ forme le **groupe carboxyle**. Il caractérise la fonction **acide carboxylique**.

### Q1.5

> [!INDICATION]
> Comparer les quantités de matière d’acide disponibles dans deux verres de volume identique.

> [!INDICATION]
> Utiliser la donnée du sujet sur la quantité d’acide nécessaire pour une mole de carbonate, puis la masse de tartre dissoute par l’acide chlorhydrique dilué.

#### Solution

Les deux verres contiennent $V=0{,}120\,\mathrm L$. La quantité de matière d’acide dans le vinaigre vaut

$$
n_{\mathrm{vinaigre}}=C_{\mathrm{vinaigre}}V
$$

$$
n_{\mathrm{vinaigre}}=0{,}105\,\mathrm{mol}
$$

Dans le même volume d’acide chlorhydrique dilué, on trouve environ $0{,}244\,\mathrm{mol}$. L’énoncé impose une même quantité de matière d’acide par mole de carbonate dissoute. La masse de carbonate est donc proportionnelle à la quantité d’acide, selon la référence donnée.

$$
m_{\mathrm{vinaigre}}=25\,\mathrm{g}\times\frac{n_{\mathrm{vinaigre}}}{n_{\mathrm{HCl}}}
$$

Comme les volumes sont égaux, le rapport des quantités de matière est le rapport des concentrations.

$$
m_{\mathrm{vinaigre}}\simeq25\,\mathrm{g}\times\frac{0{,}875}{2{,}03}
$$

$$
m_{\mathrm{vinaigre}}\simeq10{,}8\,\mathrm{g}
$$

**En prenant les 25 g du sujet comme référence, 120 mL de vinaigre dissolvent environ 11 g de carbonate de calcium.**

**Vérification de la référence.** Si le carbonate de calcium pur réagit entièrement pour former du dioxyde de carbone, le bilan s’écrit

$$
\mathrm{CaCO_3(s)}+2\,\mathrm{H^+(aq)}\longrightarrow\mathrm{Ca^{2+}(aq)}+\mathrm{CO_2(g)}+\mathrm{H_2O(l)}
$$

Chaque molécule de l’un ou l’autre acide peut céder un proton. Il faut donc deux moles d’acide par mole de carbonate. Avec $M(\mathrm{CaCO_3})\simeq100\,\mathrm{g\,mol^{-1}}$ (valeur non fournie), les $0{,}244\,\mathrm{mol}$ d’acide chlorhydrique permettent de dissoudre environ $12{,}2\,\mathrm g$ de carbonate pur, ce qui est incompatible avec les 25 g du sujet. Pour le vinaigre, ce même bilan donne

$$
m(\mathrm{CaCO_3})\simeq\frac{0{,}105\,\mathrm{mol}}{2}\times100\,\mathrm{g\,mol^{-1}}
$$

On obtient ainsi **5,25 g de carbonate pur** si tout le carbonate dissous est transformé en dioxyde de carbone.

## Exercice 4 – B · 2. Combiner des produits ménagers

Une réaction acido-basique transfère un proton d’un acide à une base. L’élévation de température mesurée dans l’expérience permet d’estimer l’énergie reçue par le mélange.

### Q2.1

> [!INDICATION]
> Dans les couples fournis, repérer l’espèce qui cède un proton et celle qui le capte. Écrire les deux formes obtenues après le transfert.

#### Solution

L’ion oxonium $\mathrm{H_3O^+}$ cède un proton et forme une molécule d’eau. L’ion hydroxyde $\mathrm{HO^-}$ capte ce proton et donne aussi une molécule d’eau. Les ions $\mathrm{Na^+}$ et $\mathrm{Cl^-}$ restent spectateurs.

$$
\boxed{\mathrm{H_3O^+(aq)}+\mathrm{HO^-(aq)}\longrightarrow 2\,\mathrm{H_2O(l)}}
$$

Les atomes d’hydrogène et d’oxygène sont conservés, et les charges se compensent avant comme après la réaction.

### Q2.2

> [!INDICATION]
> Comparer les températures initiale et finale pour déterminer le sens du transfert thermique entre la réaction et le mélange.

#### Solution

Le mélange reçoit de l’énergie thermique et passe de $26{,}7\,^\circ\mathrm C$ à $57{,}3\,^\circ\mathrm C$. **La réaction est exothermique.** Cet échauffement justifie de garder les produits séparés lors de leur usage domestique.

### Q2.3

> [!INDICATION]
> Calculer la différence de température, puis la multiplier par la capacité thermique donnée pour l’ensemble du mélange.

#### Solution

La variation de température exprimée en kelvins a la même valeur numérique qu’en degrés Celsius.

$$
\Delta T=T_{\mathrm{finale}}-T_{\mathrm{initiale}}
$$

$$
\Delta T=30{,}6\,\mathrm K
$$

En négligeant les échanges thermiques avec le récipient et l’air, le gain d’énergie du mélange estime l’énergie dégagée.

$$
E_{\text{dégagée}}\simeq C_{\mathrm{th}}\Delta T
$$

$$
E_{\text{dégagée}}\simeq80\times30{,}6\,\mathrm J
$$

$$
\boxed{E_{\text{dégagée}}\simeq2{,}4\,\mathrm{kJ}}
$$

L’énergie dégagée est **de l’ordre de $10^3\,\mathrm J$**.

> [!METHODE]
> La capacité thermique de tout le mélange s’exprime en $\mathrm{J\,K^{-1}}$. Le produit par un écart en kelvins donne déjà une énergie.

## Bilan

- **Modèles exponentiels.** Repérer la valeur initiale, le niveau visé et la limite. La valeur initiale s’obtient par substitution, un seuil par inversion avec $\ln$, et la limite en étudiant vers quoi tend l’exposant.
- **Signaux.** S’entraîner à passer de la période à la fréquence en surveillant les millisecondes et les kilohertz. Dans le spectre, lire le fondamental pour identifier la note et la dernière raie pour dimensionner la bande passante.
- **Équations et complexes.** Revoir les solutions de $y'=ay$, la condition initiale et le passage du module et de l’argument à la forme exponentielle. Avant de faire un quotient, vérifier que le cosinus et le sinus de l’argument choisi sont respectivement les parties réelle et imaginaire du nombre divisées par son module.
- **Bilans d’énergie.** Définir le système et la durée, puis distinguer énergie gagnée et énergie dissipée. Les questions sur le VTT et l’échauffement utilisent des données différentes pour convertir des mesures en joules.
- **Solutions aqueuses.** Refaire les conversions entre concentration massique et molaire et justifier la verrerie par la conservation de la quantité de soluté. Pour une réaction acido-basique, vérifier séparément les atomes et les charges.
