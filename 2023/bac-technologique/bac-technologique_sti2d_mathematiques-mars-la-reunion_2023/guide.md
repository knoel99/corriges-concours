# Bac technologique STI2D — Mathématiques (mars) — La Réunion 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/59de1594fac3b160b8423d8d5707992dd4c7fdba#diff-ec544727d60d190bc206ca554282a0e5f42ecacb668ab95adf05d9f708df0b6a) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques dure trois heures. La physique-chimie représente 14 points et les mathématiques 6 points. La calculatrice en mode examen ou sans mémoire est autorisée. Les exercices 1 et 2 associent des lectures de documents à des calculs. L’exercice 3 rassemble quatre questions indépendantes sur le logarithme, les nombres complexes, l’exponentielle et les variations d’une fonction. L’exercice 4 aborde la remontée d’un chargement et des notions de chimie dans le contexte d’une mine de sel.

Pour avancer dans le temps imparti, les questions indépendantes de l’exercice 3 et les conversions directes des exercices 2 et 4 constituent de bons points de départ. Dans les questions avec graphique, relever les unités et les échelles dès la lecture. Garder du temps pour formuler les conclusions sur le cahier des charges et vérifier les signes des travaux et des flux.

## Exercice 1 (4 points) — Bouteille isotherme avec indicateur de température interne

Le premier essai concerne une boisson froide observée pendant 37 h. Le second utilise une équation différentielle pour prévoir le refroidissement d’une boisson chaude.

### Q1

> [!INDICATION]
> Lire l’ordonnée du graphique n°1 à l’instant où commence l’essai, puis comparer la température lue à celle de l’air extérieur.

#### Solution

Le premier point de la courbe, à 0 h, a pour ordonnée 4 °C. L’air extérieur est à 20 °C. La chaleur se transfère du milieu le plus chaud vers le milieu le plus froid. **La boisson est initialement à 4 °C et reçoit de l’énergie thermique de l’extérieur.** Le fait que sa température augmente sur le graphique confirme ce sens.

### Q2

> [!INDICATION]
> Le premier critère porte sur l’écart entre deux températures. Le second porte sur une variation par unité de temps.

> [!INDICATION]
> Pour vérifier le critère exprimé en degrés par heure, examiner la partie où la courbe monte le plus vite et mesurer sa pente.

#### Solution

Sur le graphique n°1, les températures sont d’environ 4 °C à 0 h et 9 °C à 8 h. La variation en huit heures est

$$
\Delta_8\theta=\theta(8)-\theta(0)
$$

$$
\Delta_8\theta\approx(9-4)\,{}^\circ\mathrm{C}
$$

Une hausse de 5 °C respecte le critère n°1, dont la borne haute, tolérance comprise, est de 5,5 °C.

Au début de la courbe, les points sont espacés d’environ 1 °C pour 1,5 h. La pente de cette portion est

$$
\frac{\Delta\theta}{\Delta t}\approx\frac{1}{1{,}5}\,\frac{{}^\circ\mathrm{C}}{\mathrm{h}}
$$

Cela donne environ 0,67 °C par heure. Les portions qui suivent ont des pentes plus faibles. Sur le graphique, la variation par heure reste donc inférieure à 1 °C par heure. **L’essai sur la boisson froide valide les deux critères et autorise la mise en production au regard de cet essai.**

> [!METHODE]
> Pour estimer le taux de variation sur une portion rectiligne, relever les deux coordonnées de chacun de ses bouts. Diviser la différence des ordonnées par celle des abscisses, puis vérifier l’unité obtenue.

### Q3

> [!INDICATION]
> Dans la formule de $\Phi$, isoler le facteur qui dépend de la température de la boisson. Quel est son signe et comment évolue-t-il ?

#### Solution

Le facteur $S/R$ est positif et constant. La boisson se réchauffe tandis que l’air extérieur est maintenu à 20 °C. L’écart $\theta_{\mathrm{ext}}-\theta$ est positif et de plus en plus petit. **Le flux est donc positif et décroissant**, comme sur le graphique n°2. La formule donne un flux nul à l’équilibre thermique.

### Q4

> [!INDICATION]
> Exprimer la résistance en fonction du flux. Choisir ensuite une abscisse où les deux ordonnées se lisent facilement.

#### Solution

La formule du sujet donne

$$
\Phi R=S(\theta_{\mathrm{ext}}-\theta)
$$

Le flux étant non nul à l’instant choisi, on peut diviser par $\Phi$.

$$
R=\frac{S(\theta_{\mathrm{ext}}-\theta)}{\Phi}
$$

On lit à 0 h une température d’environ 4 °C sur le graphique n°1 et un flux d’environ 0,41 W sur le graphique n°2. On utilise 16 K pour l’écart de température, dont la valeur numérique est la même en degrés Celsius et en kelvins.

$$
R\approx\frac{4{,}32\times10^{-2}\times16}{0{,}41}\ \mathrm{m^2\cdot K\cdot W^{-1}}
$$

$$
\boxed{R\approx1{,}7\ \mathrm{m^2\cdot K\cdot W^{-1}}}
$$

> [!PIEGE]
> Relever la température et le flux à la même abscisse. Une lecture arrondie du flux donne une résistance approchée.

### Q5

> [!INDICATION]
> Comparer l’ordre de grandeur de la résistance mesurée à chaque ligne du tableau. Tenir compte des valeurs données sous forme de borne.

#### Solution

Les résistances du liège, du polystyrène, de l’air et du polyuréthane sont comprises entre 0,175 et $0{,}318\ \mathrm{m^2\cdot K\cdot W^{-1}}$. La résistance mesurée avoisine $1{,}7\ \mathrm{m^2\cdot K\cdot W^{-1}}$. Elle est dans la plage indiquée pour le vide, au-delà de $1{,}40\ \mathrm{m^2\cdot K\cdot W^{-1}}$. **Les deux parois délimitent un espace sous vide d’après le tableau.**

### Q6

> [!INDICATION]
> Commencer par chercher une solution constante. Sa dérivée doit être nulle.

> [!INDICATION]
> Écrire l’équation vérifiée par l’écart entre une solution quelconque et cette constante.

#### Solution

Si $y$ est constamment égale à $k$, l’équation impose

$$
0=-0{,}044k+0{,}88
$$

On trouve $k=20$. Posons $u(t)=y(t)-20$. La dérivée de $u$ est celle de $y$. Après substitution de $y(t)=u(t)+20$, le terme constant s’annule et il reste

$$
u'(t)=-0{,}044u(t)
$$

D’après la résolution de l’équation homogène, $u(t)=C\mathrm e^{-0{,}044t}$ avec $C$ réel. En revenant à $y$, on obtient toutes les solutions sur $\mathbb R$.

$$
\boxed{y(t)=20+C\mathrm e^{-0{,}044t}}
$$

> [!METHODE]
> Pour une équation $y'=ay+b$ à coefficients constants et avec $a\ne0$, la valeur d’équilibre est $-b/a$. L’écart à cet équilibre évolue comme une solution de $u'=au$.

### Q7

> [!INDICATION]
> Remplacer $t$ par l’instant initial dans la solution générale et utiliser la température donnée pour déterminer la constante.

#### Solution

Au début du refroidissement, $t=0$ et $f(0)=60$. Comme $\mathrm e^0$ vaut 1, la solution générale donne

$$
20+C=60
$$

Il vient $C=40$. **Pour un temps écoulé positif ou nul**, la température est donnée par

$$
\boxed{f(t)=40\mathrm e^{-0{,}044t}+20}
$$

### Q8

> [!INDICATION]
> Calculer l’image de 8, puis mesurer l’écart avec la température initiale. Appliquer la tolérance du cahier des charges.

#### Solution

Au bout de 8 h, la température vaut

$$
f(8)=40\mathrm e^{-0{,}044\times8}+20
$$

$$
\boxed{f(8)\approx48{,}1\,{}^\circ\mathrm{C}}
$$

La perte de température en huit heures est la différence $f(0)-f(8)$, soit environ 11,9 °C. Cette perte dépasse la borne de 5,5 °C. **Le critère n°1 échoue dans le cas de la boisson chaude.** La validation par le graphique n°1 concernait la boisson froide.

## Exercice 2 (6 points) — Poêle à granulés autonome

On exploite les mesures électriques de trois phases pour dresser le bilan d’un cycle. Le spectre et la photographie de l’oscilloscope décrivent ensuite la tension fournie par l’onduleur.

### Q1

> [!INDICATION]
> Repérer dans la fiche du poêle à quelle alimentation renvoie l’indication de consommation en watts.

#### Solution

Les valeurs 50 W et 340 W sont données avec les caractéristiques de l’alimentation en tension et en fréquence. Elles décrivent **la puissance électrique absorbée par le poêle**. La puissance thermique de chauffage est donnée sur une autre ligne, à 9,5 kW.

### Q2

> [!INDICATION]
> Pour mesurer un courant, l’appareil doit être traversé par ce courant. Pour mesurer une tension, il faut repérer les deux bornes entre lesquelles on la mesure.

#### Solution

L’ampèremètre est **en série** sur la branche d’alimentation. Le voltmètre est **en dérivation** entre les deux bornes du poêle. Le générateur est indiqué en alternatif, à 50 Hz. Les deux appareils sont donc réglés en **AC**.

```text
       ┌──(A)──●────[Poêle]────●──┐
       │       │               │  │
       │       └──────(V)──────┘  │
       └──────[Générateur]────────┘
```

### Q3

> [!INDICATION]
> Traduire les abréviations DC et AC. Repérer le côté batterie et le côté poêle.

#### Solution

**DC** signifie *direct current* et indique ici une tension continue. La batterie délivre une tension nominale de 12 V. **AC** signifie *alternating current* et indique une tension alternative. L’onduleur délivre au poêle une tension dont la valeur efficace nominale est 230 V.

### Q4

> [!INDICATION]
> La précision comporte un terme proportionnel à la puissance mesurée et un terme lié au dernier chiffre affiché. Mettre ces deux termes dans la même unité.

#### Solution

Pour la valeur 335 W, on lit le dernier chiffre au watt. Avec ce pas de 1 W, le terme de 10 digits vaut 10 W. La demi-largeur $\Delta$ comprend ce terme et 0,5 % de la valeur mesurée.

$$
\Delta=(0{,}005\times335+10)\ \mathrm{W}
$$

$$
\Delta=11{,}675\ \mathrm{W}
$$

Le sujet demande l’incertitude-type, obtenue par division par $\sqrt{3}$.

$$
u(P)=\frac{\Delta}{\sqrt{3}}
$$

$$
u(P)\approx6{,}74\ \mathrm{W}
$$

On arrondit l’incertitude à 7 W et on conserve la mesure au watt. **La puissance mesurée s’écrit $(335\pm7)\ \mathrm{W}$.**

> [!PIEGE]
> Un digit représente un pas du dernier chiffre affiché. Sa valeur en watts dépend de la résolution de l’indication.

### Q5

> [!INDICATION]
> Utiliser les valeurs de tension et d’intensité de la première phase. Penser à l’unité du produit en régime alternatif.

#### Solution

Le produit des valeurs efficaces définit la puissance apparente $S$.

$$
S=UI
$$

$$
S=(234\times1{,}44)\ \mathrm{V\cdot A}
$$

On obtient **336,96 VA**, soit environ 337 VA compte tenu des chiffres significatifs des mesures. On conserve la valeur intermédiaire pour calculer l’écart en Q6.

### Q6

> [!INDICATION]
> Diviser l’écart absolu entre les valeurs numériques de $UI$ et de $P$ par l’incertitude-type trouvée à la Q4.

#### Solution

La puissance apparente exprimée en VA vaut numériquement 336,96 et la puissance active exprimée en W vaut 335. L’écart numérique est de 1,96. Rapporté à l’incertitude-type sur la puissance active, il vaut

$$
\frac{\lvert UI-P\rvert}{u(P)}\approx\frac{1{,}96}{6{,}74}
$$

On trouve **environ 0,29 incertitude-type**. Les deux mesures sont compatibles à cette précision. Le facteur de puissance $P/(UI)$ est proche de 1 pendant l’allumage. La résistance électrique, alors en fonctionnement, explique que la puissance active soit presque égale à la puissance apparente.

### Q7

> [!INDICATION]
> Repérer quels organes consomment de l’électricité pendant les phases 2 et 3. Examiner ce que le facteur de puissance mesure.

#### Solution

En phase 2, la vis est motorisée et des ventilateurs fonctionnent. En phase 3, la ventilation se poursuit. Les moteurs peuvent entraîner un déphasage entre le courant et la tension. On constate une différence nette entre puissance apparente et puissance active mesurée.

| Phase | Puissance apparente $UI$ | Puissance active $P$ | Facteur de puissance $P/(UI)$ |
| :-- | --: | --: | --: |
| 2 | 479,7 VA | 48,1 W | environ 0,10 |
| 3 | 362,7 VA | 58,0 W | environ 0,16 |

**Le facteur de puissance est bien inférieur à 1 dans les deux phases**, ce qui est cohérent avec le fonctionnement de charges motorisées.

> [!METHODE]
> En régime sinusoïdal, le facteur de puissance est $\cos\varphi$, où $\varphi$ est le déphasage. En régime déformé, le rapport $P/(UI)$ reste le facteur de puissance et la forme des signaux peut aussi le faire diminuer.

### Q8

> [!INDICATION]
> Calculer une énergie pour chaque phase. Choisir l’unité de temps qui donne des joules quand la puissance est en watts.

#### Solution

La relation $E=P\Delta t$ utilise la puissance active consommée. Avec $P$ en watts, on convertit les durées en secondes.

| Phase | Durée en s | Puissance en W | Énergie en J |
| :-- | --: | --: | --: |
| 1 | 240 | 335 | 80 400 |
| 2 | 28 800 | 48,1 | 1 385 280 |
| 3 | 1 200 | 58,0 | 69 600 |

$$
E_{\mathrm{cycle}}=(80\,400+1\,385\,280+69\,600)\ \mathrm{J}
$$

$$
\boxed{E_{\mathrm{cycle}}\approx1{,}54\times10^6\ \mathrm{J}}
$$

### Q9

> [!INDICATION]
> La puissance moyenne est celle qui fournirait la même énergie totale en une durée égale à celle du cycle.

#### Solution

$$
\Delta t_{\mathrm{cycle}}=(4+480+20)\times60\ \mathrm{s}
$$

$$
P_{\mathrm{moy}}=\frac{E_{\mathrm{cycle}}}{\Delta t_{\mathrm{cycle}}}
$$

$$
P_{\mathrm{moy}}\approx\frac{1\,535\,280}{30\,240}\ \mathrm{W}
$$

$$
\boxed{P_{\mathrm{moy}}\approx50{,}8\ \mathrm{W}}
$$

Cette valeur est comprise entre 50 W et 340 W, les deux valeurs extrêmes annoncées par le constructeur. La phase 2 dure 480 min sur les 504 min du cycle et consomme environ 48 W. Sa durée explique que la moyenne soit proche de la borne basse.

### Q10

> [!INDICATION]
> Mesurer en carreaux la distance horizontale entre deux points homologues de la trace, par exemple entre deux débuts de palier haut.

#### Solution

Le passage du début d’un palier haut au début du suivant couvre environ 9 à 10 divisions sur la photographie. Un carreau représente 2 ms. Pour une lecture d’environ 9,5 divisions, on obtient

$$
T\approx9{,}5\times2\ \mathrm{ms}
$$

$$
T\approx19\ \mathrm{ms}
$$

On convertit la période en secondes pour appliquer la relation $f=1/T$.

$$
\boxed{f\approx53\ \mathrm{Hz}}
$$

L’incertitude de lecture sur la photographie conduit à retenir une fréquence de l’ordre de 50 Hz.

> [!PIEGE]
> La distance entre le palier haut et le palier bas correspond à une partie du motif. Une période couvre la répétition complète.

### Q11

> [!INDICATION]
> Relier le rang de l’harmonique à la fréquence du fondamental.

#### Solution

Pour un harmonique de rang $n$, on a $f_n=n f_1$. Le sujet fixe ici le fondamental à 50 Hz.

$$
f_3=3\times50\ \mathrm{Hz}
$$

$$
\boxed{f_3=150\ \mathrm{Hz}}
$$

### Q12

> [!INDICATION]
> Relever l’amplitude du rang 1 et celle des raies de rang supérieur. Garder le rang 1 pour le dénominateur.

> [!INDICATION]
> Additionner les carrés des amplitudes des harmoniques avant de prendre la racine carrée.

#### Solution

Le graphe des amplitudes donne les lectures suivantes.

| Rang | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Amplitude en V | 298 | 0 | 37 | 0 | 28 | 0 | 45 | 0 | 31 |

Le fondamental vaut 298 V. Les seules raies représentées de rang supérieur et d’amplitude non nulle sont les raies 3, 5, 7 et 9. Le THD est le rapport

$$
\mathrm{THD}=\frac{\sqrt{37^2+28^2+45^2+31^2}}{298}
$$

Ce rapport sans unité vaut environ 0,241.

$$
\boxed{\mathrm{THD}\approx24{,}1\,\%}
$$

L’arrondi des amplitudes à l’unité près permet de retrouver le pourcentage affiché sur l’analyseur.

### Q13

> [!INDICATION]
> Décrire le spectre d’un signal constitué d’une seule sinusoïde et en déduire la valeur du numérateur du THD.

#### Solution

Une sinusoïde ne possède que la raie du fondamental. Tous les termes sous la racine du numérateur sont donc nuls. L’amplitude du fondamental est non nulle, d’où **un THD de 0 %**.

## Exercice 3 (4 points) — Mathématiques

Les quatre questions se traitent indépendamment. La Q3 relie le test d’une boucle Python à une inéquation. La Q4 relie le signe d’une dérivée à l’instant où une grandeur atteint son maximum.

### Q1

> [!INDICATION]
> Vérifier quand le logarithme de $3x$ existe, puis utiliser la formule du logarithme d’un produit.

#### Solution

Le logarithme népérien est défini sur les réels strictement positifs. Il faut $3x>0$, donc $x>0$. Pour deux nombres strictement positifs $a$ et $b$, la formule du produit donne $\ln(ab)=\ln a+\ln b$. Ici,

$$
\ln(3x)=\ln 3+\ln x
$$

Comme $9=3^2$, on a aussi $\ln 9=2\ln 3$. L’expression devient

$$
A(x)=-2\ln 3+2(\ln 3+\ln x)
$$

$$
\boxed{A(x)=2\ln x}
$$

### Q2

> [!INDICATION]
> Dans la forme trigonométrique, quel produit donne la partie imaginaire ? Utiliser la distance $OM$ pour connaître le module.

> [!INDICATION]
> Se servir des signes des deux coordonnées pour repérer le bon quadrant avant de lire l’angle sur le demi-cercle.

#### Solution

**1. Sinus de l’argument.** La distance $OM$ est égale à 6. C’est le module de $z_M$. Pour un complexe de module $r$ et d’argument $\theta$, la partie imaginaire vaut $r\sin\theta$. Dans ce cas,

$$
6\sin\theta=3
$$

$$
\boxed{\sin\theta=\frac12}
$$

**2. Argument.** Le point $M$ est à gauche de l’axe des ordonnées et au-dessus de l’axe des abscisses. Son argument appartient donc à $]\pi/2\,;\,\pi[$. Sur le demi-cercle trigonométrique, la droite d’ordonnée $\frac12$ coupe le demi-cercle en deux points. Le point de gauche correspond à l’angle supplémentaire de $\pi/6$.

$$
\boxed{\theta=\frac{5\pi}{6}}
$$

**3. Forme exponentielle.** La forme exponentielle d’un nombre complexe non nul s’écrit $r\mathrm e^{\mathrm i\theta}$. En prenant le module et l’argument déterminés ici, on trouve

$$
\boxed{z_M=6\mathrm e^{\mathrm i5\pi/6}}
$$

> [!PIEGE]
> Une même ordonnée sur le demi-cercle peut correspondre à deux angles. Le signe de la partie réelle indique le point à retenir.

### Q3

> [!INDICATION]
> Écrire la condition sous laquelle la recherche doit continuer. Faire attention à ce que la boucle doit faire lorsque l’image vaut exactement 98.

> [!INDICATION]
> Pour la résolution algébrique, isoler l’exponentielle puis prendre le logarithme des deux membres.

#### Solution

**1. Boucle Python.** La variable `n` commence à 0 et `y` contient $f(0)$, qui vaut −1. Chaque tour ajoute 1 à `n`, puis calcule la nouvelle valeur de $f(n)$. La ligne 4 doit être **`while y <= 98:`**.

```python
from math import exp
def seuil():
    n = 0; y = -1
    while y <= 98:
        n = n + 1
        y = exp(0.01 * n) - 2
    return n
```

À la sortie, `y` dépasse 98. Les valeurs précédentes de l’entier ont toutes été testées dans l’ordre et leurs images ne dépassent pas 98. L’entier renvoyé est donc le plus petit qui satisfait la condition.

**2. Résolution dans $\mathbb R$.** Ajouter 2 des deux côtés conduit à

$$
\mathrm e^{0{,}01x}>100
$$

Comme la fonction $\ln$ est strictement croissante sur $]0\,;\,+\infty[$, l’inégalité est équivalente à

$$
0{,}01x>\ln(100)
$$

On divise par le nombre positif $0{,}01$. L’ensemble des solutions est

$$
\boxed{\mathcal S=]100\ln(100)\,;\,+\infty[}
$$

La borne vaut environ 460,517. **Le plus petit entier naturel solution est 461**, ce qui donne aussi la valeur renvoyée par la fonction.

### Q4

> [!INDICATION]
> Dans l’expression factorisée de la dérivée, identifier le signe de l’exponentielle et celui de $t$ sur le domaine étudié.

> [!INDICATION]
> Résoudre l’équation obtenue en annulant le facteur affine. Observer le sens de changement de signe au voisinage de cette racine.

#### Solution

**1. Variations.** À l’origine, le facteur $t$ annule la dérivée. Pour $t>0$, le facteur $t$ et l’exponentielle $\mathrm e^{-0{,}75t}$ sont tous deux strictement positifs. Le facteur affine $15{,}76-5{,}91t$ est décroissant et s’annule quand $t$ atteint

$$
t_*=\frac{15{,}76}{5{,}91}
$$

$$
t_*=\frac83
$$

La dérivée est positive avant ce point sur $]0\,;\,\frac83[$, puis négative. La concentration initiale vaut 0. Pour compléter le tableau, on calcule la concentration à l’instant où la dérivée change de signe. Comme $-0{,}75\times\frac83=-2$, on obtient

$$
\begin{aligned}
f\left(\frac83\right)&=7{,}88\left(\frac83\right)^2\mathrm e^{-2}\\
&\approx7{,}58\ \mu\mathrm{g}\cdot\mathrm{mL}^{-1}
\end{aligned}
$$

| $t$ | $0$ | $]0\,;\,\frac83[$ | $\frac83$ | $]\frac83\,;\,+\infty[$ |
| :-- | :--: | :--: | :--: | :--: |
| Signe de $f'(t)$ | $0$ | $+$ | $0$ | $-$ |
| Variations de $f$ | $0$ | $\nearrow$ | $f(\frac83)$ | $\searrow$ |

**2. Moment de l’examen.** La fonction croît jusqu’à $t_*$ et décroît ensuite. Son maximum est donc atteint au bout de $\frac83$ h. Cette durée correspond à deux heures et deux tiers d’heure. Deux tiers de 60 min donnent 40 min. **L’examen se situe 2 h 40 après l’injection**, dans l’intervalle annoncé.

> [!METHODE]
> Pour établir un maximum, étudier le signe de la dérivée de part et d’autre du point où elle s’annule. Le signe positif suivi du signe négatif donne la croissance suivie de la décroissance.

## Exercice 4 (6 points) — Mine de sel

Le trajet de remontée est supposé vertical. Le sens du déplacement et celui du poids déterminent le signe du travail du poids. Pour estimer la puissance moyenne, on a aussi besoin de la masse du chargement, de la hauteur de remontée et de la durée du trajet.

**Réponses partielles.** Les Q6, Q7 et Q9 à Q11 présentent les méthodes sans donner les résultats propres au tir de mine. L’exemple des Q7 et Q9 à Q11 porte sur la précipitation du carbonate de calcium.

### Q1

> [!INDICATION]
> Relier la solubilité du sel dans l’eau au rôle mécanique des piliers.

#### Solution

Le sel est soluble dans l’eau. Une infiltration peut donc dissoudre progressivement une partie des piliers. Leur section diminue et ils peuvent devenir incapables de soutenir le toit. **L’arrivée d’eau présente ainsi un risque d’effondrement.**

### Q2

> [!INDICATION]
> Mettre le volume dans l’unité utilisée au dénominateur de la masse volumique, puis appliquer la définition de cette grandeur.

#### Solution

Un mètre cube contient mille litres. Un skip plein contient donc $1\,850\ \mathrm{L}$ de sel. La masse volumique est la masse par unité de volume.

$$
m=\rho_{\mathrm{sel}}V
$$

$$
m=(2{,}16\times1\,850)\ \mathrm{kg}
$$

Le produit vaut 3 996 kg. On retient **$4{,}00\times10^3\ \mathrm{kg}$** à trois chiffres significatifs et on garde 3 996 kg comme valeur intermédiaire dans le calcul du travail.

### Q3

> [!INDICATION]
> Repérer les actions extérieures sur le système défini dans l’énoncé. Préciser le sens et le point d’application de chacune.

#### Solution

Le poids s’exerce au centre de gravité du système et est dirigé verticalement vers le bas. La traction exercée par le câble agit au point d’attache et est dirigée verticalement vers le haut.

```text
          ↑  Traction du câble
          ●  Skip et chargement
          ↓  Poids
```

**Le poids et la traction du câble** sont les deux forces retenues sous les hypothèses du sujet.

### Q4

> [!INDICATION]
> Comparer le sens du déplacement au sens du poids avant de faire le calcul.

#### Solution

La recette jour est à 160 m au-dessus de la recette fond. Le déplacement est vertical et vers le haut. Le poids est de norme $mg$ et dirigé vers le bas. Il fait un angle de 180° avec le déplacement, ce qui donne un travail négatif.

$$
W(\vec P)=-mgh
$$

$$
W(\vec P)=-(3\,996\times9{,}81\times160)\ \mathrm{J}
$$

$$
\boxed{W(\vec P)\approx-6{,}27\ \mathrm{MJ}}
$$

La valeur absolue de ce travail est l’énergie potentielle de pesanteur gagnée pendant la montée.

### Q5

> [!INDICATION]
> Pour estimer la durée, utiliser la distance verticale à parcourir et la vitesse maximale indiquée pour le sel.

> [!INDICATION]
> Calculer le travail par unité de temps, puis identifier quelle puissance la machine doit compenser à vitesse constante.

#### Solution

Le mouvement réel comporte un démarrage et un arrêt. On estime sa durée en assimilant la remontée à un mouvement uniforme à 7,0 m par seconde.

$$
\Delta t\approx\frac{160}{7{,}0}\ \mathrm{s}
$$

Cela donne environ 23 s, ce qui constitue une estimation basse de la durée. En gardant la valeur issue du quotient, la puissance moyenne du poids dans ce modèle vaut

$$
\overline{\mathcal P}_{\vec P}=\frac{W(\vec P)}{\Delta t}
$$

$$
\overline{\mathcal P}_{\vec P}\approx-274\ \mathrm{kW}
$$

À vitesse constante, le travail de la traction compense celui du poids. **La machine doit fournir environ 270 kW de puissance mécanique pour vaincre le poids à la vitesse maximale**, sous les hypothèses de l’exercice. Si la durée réelle est plus longue, la valeur absolue de la puissance moyenne du poids sur l’ensemble du trajet diminue.

### Q6

> [!INDICATION]
> Examiner l’unité de l’énergie massique pour déterminer l’opération à effectuer avec une masse.

#### Solution

L’énergie massique $e_m$ exprime une énergie par unité de masse. Pour un bilan où cette grandeur est uniforme dans le système, l’énergie totale s’écrit

$$
E=m e_m
$$

Le produit d’une masse en kilogrammes et d’une énergie massique en mégajoules par kilogramme a pour unité le mégajoule. On emploie la masse totale du système dont on dresse le bilan.

### Q7

> [!INDICATION]
> Faire l’inventaire des éléments à conserver. Compter les atomes apportés par chaque formule avant de choisir les coefficients.

#### Solution

Dans une équation chimique, chaque coefficient multiplie l’ensemble des indices de la formule qui le suit. Pour illustrer cette règle, on peut ajuster l’équation de précipitation du carbonate de calcium.

$$
\mathrm{CaCl_2(aq)}+\mathrm{Na_2CO_3(aq)}\longrightarrow\mathrm{CaCO_3(s)}+2\,\mathrm{NaCl(aq)}
$$

Les réactifs apportent un atome de calcium, un de carbone, trois d’oxygène, deux de chlore et deux de sodium par groupe de coefficients. Le carbonate de calcium conserve les trois premiers éléments et le coefficient 2 du chlorure de sodium rend compte des deux derniers.

### Q8

> [!INDICATION]
> Examiner comment évoluent la quantité de gaz et sa température lorsque le volume disponible varie peu.

#### Solution

La réaction libère de la chaleur et produit des gaz. Dans un espace confiné, les gaz formés occupent le volume disponible et leur température augmente sous l’effet du dégagement d’énergie. **L’augmentation de la quantité de gaz et de la température fait croître la pression** exercée sur les parois.

### Q9

> [!INDICATION]
> Passer par les quantités de matière. Les coefficients de l’équation expriment un rapport en moles.

#### Solution

Dans l’exemple de précipitation de la Q7, une mole de chlorure de calcium réagit avec une mole de carbonate de sodium. Avec une masse molaire arrondie à $111\ \mathrm{g\cdot mol^{-1}}$, 11,1 g de chlorure de calcium représentent

$$
n_{\mathrm{CaCl_2}}=\frac{11{,}1}{111}\ \mathrm{mol}
$$

Cette quantité vaut 0,100 mol. La même quantité de carbonate de sodium, de masse molaire arrondie à $106\ \mathrm{g\cdot mol^{-1}}$, correspond à

$$
m_{\mathrm{Na_2CO_3}}=(0{,}100\times106)\ \mathrm{g}
$$

On obtient **10,6 g de carbonate de sodium pour 11,1 g de chlorure de calcium** dans cet exemple théorique.

### Q10

> [!INDICATION]
> Pour chaque espèce, rapporter sa masse à la somme des masses des constituants.

#### Solution

Dans un mélange de masse totale $m_{\mathrm{total}}$, le pourcentage en masse de l’espèce $i$ s’écrit

$$
p_i=100\,\frac{m_i}{m_{\mathrm{total}}}
$$

Avec les masses de l’exemple précédent, le total est de 21,7 g. Le pourcentage de chlorure de calcium se calcule par $100\times11{,}1/21{,}7$, soit environ 51,2 %. Celui du carbonate de sodium correspond à $100\times10{,}6/21{,}7$, soit environ 48,8 %. Les deux parts reconstituent 100 %.

### Q11

> [!INDICATION]
> Pour repérer un excès, comparer la composition du mélange proposé à la composition stœchiométrique de la transformation considérée.

#### Solution

À masses égales des deux sels dans l’exemple, le carbonate de sodium représente 50 % de la masse totale. Cette fraction est supérieure à la fraction stœchiométrique, d’environ 48,8 %. **Le carbonate de sodium est en excès dans cet exemple.** On peut aussi comparer les quantités de matière. Comme les deux coefficients valent 1, le sel le plus abondant en moles est celui qui est en excès.

## Bilan

- Pour vérifier un cahier des charges thermique, associer à chaque critère la grandeur à comparer. Une différence d’ordonnées donne une variation de température. Une pente donne une variation par heure.
- Pour exploiter des mesures électriques, distinguer la puissance active de la puissance apparente. Convertir les temps en secondes avant de calculer des joules et pondérer les phases par leur durée dans un bilan de cycle.
- Pour les fonctions, isoler l’exponentielle avant de prendre le logarithme. Dans une recherche de seuil, traduire la condition d’arrêt en tenant compte des égalités. Pour un maximum, justifier le changement de signe de la dérivée.
- Pour un travail mécanique, établir le signe à partir de l’orientation de la force et du déplacement. Préciser l’hypothèse de vitesse lorsqu’elle sert à estimer une durée.
