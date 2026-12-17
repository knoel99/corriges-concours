# Bac technologique STL — Mathématiques — Antilles, Guyane 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7a45e4974d5faa2a20ba62081cac2ab618c1466c#diff-a614edc445e6fa00427f89f59bed311ecc419794e761f3f116653eab902ca72a) |

## Présentation du sujet

L’épreuve de spécialité physique-chimie et mathématiques du 16 juin 2026 dure trois heures. Elle comprend quatre exercices indépendants et la calculatrice est autorisée dans les conditions précisées sur le sujet. Les mathématiques comptent pour 6 points sur 20. Elles interviennent dans l’étude de la décroissance du césium 134 et dans l’exercice 3. Les autres questions portent sur la radioactivité, l’énergie fournie par les graisses et le fonctionnement d’une balise. Le document réponse de la page 12 est à rendre pour les lectures graphiques.

## Exercice 1 — Risque de contamination radioactive des bécasses

### Q1

#### Solution

Les deux noyaux ont le même numéro atomique $Z=55$ et des nombres de masse différents, 134 et 137. Ils ont donc le même nombre de protons et des nombres de neutrons différents. **Ce sont deux isotopes du césium.**

### Q2

#### Solution

Le noyau contient $Z$ protons et $A-Z$ neutrons. La différence $137-55$ vaut 82. **Le noyau de césium 137 contient 55 protons et 82 neutrons.**

### Q3

#### Solution

En notant $a_m$ l’activité massique de la viande, le quotient de la LAI par $a_m$ donne la masse à consommer par an.

$$m_{\mathrm{ann}} = \frac{\mathrm{LAI}}{a_m}$$

$$m_{\mathrm{ann}} = \frac{300\,000}{5\,000}\,\mathrm{kg}\cdot\mathrm{an}^{-1}$$

**Il aurait fallu consommer environ 60 kg de cette viande en un an.**

### Q4

#### Solution

La masse calculée représente 60 fois la consommation moyenne annuelle de gibier. Même en supposant que le kilogramme consommé présente l’activité massique indiquée, il correspond à $5\,000\,\mathrm{Bq}$ ingérés sur l’année. **Cette consommation moyenne reste très en dessous de la LAI de 1986.**

### Q5

#### Solution

L’activité massique de la viande, $5\,000\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$, vaut quatre fois le seuil de $1\,250\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$. **La viande serait impropre à la consommation au regard de la norme citée dans le sujet.**

### Q6

#### Solution

La conservation du nombre de nucléons et de la charge électrique donne le nombre de masse $A_{\mathrm p}$ et le nombre de charge $Z_{\mathrm p}$ de la particule émise.

$$A_{\mathrm p} = 134-134$$

$$Z_{\mathrm p} = 55-56$$

Ces nombres valent respectivement $0$ et $-1$. **La particule émise est un électron $\vphantom{\mathrm{e}}^{0}_{-1}\mathrm{e}$, caractéristique d’une désintégration $\beta^-$.**

### Q7

#### Solution

**Le temps de demi-vie du césium 134 est la durée au bout de laquelle la moitié des noyaux de césium 134 initialement présents se sont désintégrés.** L’activité massique de l’échantillon a alors diminué de moitié.

### Q8

#### Solution

L’activité massique initiale lue sur l’annexe vaut $5\,000\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$. Sur le document réponse, tracer l’horizontale au niveau $2\,500\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$ jusqu’au segment joignant les points à 2 et 3 ans. À partir de l’intersection, tracer la verticale jusqu’à l’axe du temps.

$$\boxed{t_{1/2} \approx 2{,}2\ \text{ans}}$$

### Q9

#### Solution

**a)** La dérivée de $t\mapsto\mathrm{e}^{kt}$ est $t\mapsto k\mathrm{e}^{kt}$. On obtient ainsi

$$A'(t) = 5(-0{,}315)\mathrm{e}^{-0{,}315t}$$

$$\boxed{A'(t) = -1{,}575\,\mathrm{e}^{-0{,}315t}}$$

**b)** L’exponentielle est strictement positive et son coefficient dans $A'(t)$ est négatif. Ainsi, $A'(t)<0$ sur $[0;+\infty[$ et **$A$ est strictement décroissante sur cet intervalle.**

### Q10

#### Solution

On divise l’équation par $5$.

$$\mathrm{e}^{-0{,}315t} = \frac14$$

En prenant le logarithme népérien, on obtient

$$-0{,}315t = \ln\!\left(\frac14\right)$$

Comme $\ln(1/4)=-\ln(4)$, l’unique solution est

$$t = \frac{\ln(4)}{0{,}315}$$

$$\boxed{t \approx 4{,}4}$$

### Q11

#### Solution

Le seuil de $1\,250\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$ vaut $1{,}25$ en milliers de becquerels par kilogramme. La solution de la question 10 donne donc **environ 4,4 ans pour atteindre la limite**. L’activité massique décroît ensuite sous ce seuil.

### Q12

#### Solution

Sur le document réponse, tracer l’horizontale au niveau $1\,250\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$, à mi-hauteur entre $1\,000$ et $1\,500$. Elle coupe le segment joignant les points à 4 et 5 ans. La verticale menée depuis cette intersection vers l’axe du temps conduit à **environ 4,5 ans**, ce qui est compatible avec les 4,4 ans calculés compte tenu de la précision de lecture.

### Q13

#### Solution

Quatre ans sont inférieurs au délai nécessaire pour atteindre la limite. Comme $A$ décroît, l’activité massique à quatre ans reste supérieure au seuil. **Selon le modèle et la norme citée dans le sujet, la viande est encore impropre à la consommation au bout de quatre ans.**

## Exercice 2 — Étude des balises placées sur les bécasses pour le suivi des migrations

### Q1

#### Solution

La formule topologique présente le motif $\mathrm{-C(=O)-OH}$. **C’est le groupe carboxyle $\mathrm{-COOH}$.**

### Q2

#### Solution

À la pression atmosphérique, la température de $17\,^\circ\mathrm{C}$ est inférieure à la température de fusion de $63\,^\circ\mathrm{C}$. **L’acide palmitique est solide.**

### Q3

#### Solution

La masse consommée est la différence entre les deux pesées.

$$m_{\mathrm{ap}} = m_i-m_f$$

$$m_{\mathrm{ap}} = (43{,}2-41{,}2)\,\mathrm{g}$$

$$\boxed{m_{\mathrm{ap}} = 2{,}0\,\mathrm{g}}$$

### Q4

#### Solution

À pression constante, pour une phase condensée sans changement d’état et de capacité thermique massique $c$ supposée constante, la variation d’enthalpie s’écrit

$$\boxed{\Delta H = mc\,\Delta\theta}$$

### Q5

#### Solution

La masse d’eau est de $0{,}250\,\mathrm{kg}$ et l’écart de température vaut $42\,\mathrm{K}$.

$$\Delta H_{\mathrm{eau}} = m_{\mathrm{eau}}c_{\mathrm{eau}}(\theta_f-\theta_i)$$

$$\Delta H_{\mathrm{eau}} = 0{,}250\times4\,180\times42\,\mathrm{J}$$

$$\boxed{\Delta H_{\mathrm{eau}} \approx 4{,}39\times10^4\,\mathrm{J}}$$

### Q6

#### Solution

Le bilan énergétique du système isolé donne

$$\Delta H_{\mathrm c} = -(\Delta H_{\mathrm{alu}}+\Delta H_{\mathrm{eau}})$$

$$\Delta H_{\mathrm c} \approx -(490+4{,}39\times10^4)\,\mathrm{J}$$

$$\boxed{\Delta H_{\mathrm c} \approx -4{,}44\times10^4\,\mathrm{J}}$$

### Q7

#### Solution

La combustion libère de l’énergie vers l’eau et la boîte. **Elle est exothermique, d’où $\Delta H_{\mathrm c}<0$.**

### Q8

#### Solution

On rapporte la variation d’enthalpie à la masse d’acide palmitique consommée.

$$\Delta H_{\mathrm{c,m}} = \frac{\Delta H_{\mathrm c}}{m_{\mathrm{ap}}}$$

$$\Delta H_{\mathrm{c,m}} \approx \frac{-4{,}44\times10^4}{2{,}0}\,\mathrm{J}\cdot\mathrm{g}^{-1}$$

Le quotient vaut environ $-2{,}22\times10^4\,\mathrm{J}\cdot\mathrm{g}^{-1}$, soit à deux chiffres significatifs

$$\boxed{\Delta H_{\mathrm{c,m}} \approx -2{,}2\times10^4\,\mathrm{J}\cdot\mathrm{g}^{-1}}$$

### Q9

#### Solution

**Une partie de la chaleur a pu être cédée à l’air ambiant ou au support.** Un bilan limité à l’énergie reçue par l’eau et la boîte sous-estime alors la valeur absolue de l’enthalpie massique de combustion.

### Q10

#### Solution

L’énergie utile au vol représente $7{,}5\,\%$ de l’énergie $E$ fournie par un kilogramme de graisse. On la rapporte à cette masse.

$$E_{\mathrm{vol}} = \frac{7{,}5}{100}\,\frac{E}{1\,\mathrm{kg}}$$

$$E_{\mathrm{vol}} = 0{,}075\times40\times10^6\,\mathrm{J}\cdot\mathrm{kg}^{-1}$$

$$\boxed{E_{\mathrm{vol}} \approx 3{,}0\times10^6\,\mathrm{J}\cdot\mathrm{kg}^{-1}}$$

### Q11

#### Solution

On divise l’énergie mécanique nécessaire à l’ensemble du vol par l’énergie utile fournie par kilogramme.

$$m_{\mathrm{graisse}} = \frac{E_{\text{méca}}}{E_{\mathrm{vol}}}$$

$$m_{\mathrm{graisse}} = \frac{6{,}0\times10^5}{3{,}0\times10^6}\,\mathrm{kg}$$

$$\boxed{m_{\mathrm{graisse}} \approx 0{,}20\,\mathrm{kg}}$$

### Q12

#### Solution

La masse de graisse calculée est de 200 g. Comparée aux 300 g d’une bécasse, elle représente une proportion de $200/300$, soit **environ les deux tiers de sa masse**. Il s’agit donc d’une réserve très importante à l’échelle de l’oiseau.

## Exercice 3 — Mathématiques

### Q1

#### Solution

Sur la courbe $C$, le point d’abscisse 2 a pour ordonnée 5.

$$\boxed{f(2) = 5}$$

### Q2

#### Solution

Sur $]0;+\infty[$, le terme quadratique a pour dérivée $2x$ et le terme linéaire a pour dérivée $2$. Le logarithme a pour dérivée $1/x$. On additionne ces dérivées.

$$\boxed{g'(x) = 2x+2+\frac1x}$$

### Q3

#### Solution

Les solutions de $y'=ay$ sont les fonctions $x\mapsto C\mathrm{e}^{ax}$, où $C$ est un réel quelconque. Ici, le coefficient $a$ vaut $-2$. Les solutions sont donc les fonctions définies par

$$\boxed{y(x) = C\,\mathrm{e}^{-2x}}$$

### Q4

#### Solution

La valeur moyenne $\overline h$ est l’intégrale divisée par la longueur de l’intervalle.

$$\overline h = \frac{1}{5-2}\int_2^5 h(x)\,\mathrm{d}x$$

$$\overline h = \frac{6}{3}$$

$$\boxed{\overline h = 2}$$

## Exercice 4 — Étude énergétique de la migration des bécasses

Les trois parties sont indépendantes.

## Partie A — Étude d’une cellule photovoltaïque

### Q1

#### Solution

On projette le sommet de la caractéristique puissance-tension sur l’axe vertical gradué en milliwatts.

$$\boxed{P_{\mathrm{max}} \approx 4{,}6\,\mathrm{mW}}$$

### Q2

#### Solution

L’éclairement énergétique est la puissance reçue par unité de surface. La puissance lumineuse vaut donc

$$P_{\mathrm{lum}} = I_R S$$

$$P_{\mathrm{lum}} = 200\times3{,}5\times10^{-4}\,\mathrm{W}$$

$$\boxed{P_{\mathrm{lum}} = 7{,}0\times10^{-2}\,\mathrm{W}}$$

### Q3

#### Solution

Le rendement maximal est le rapport de la puissance électrique maximale à la puissance lumineuse reçue. On exprime les deux puissances en milliwatts.

$$\eta = \frac{P_{\mathrm{max}}}{P_{\mathrm{lum}}}$$

$$\eta \approx \frac{4{,}6}{70}$$

$$\boxed{\eta \approx 6{,}6\,\%}$$

### Q4

#### Solution

Le rendement trouvé est inférieur à $13\,\%$, la borne la plus basse des plages du tableau. **Dans les conditions de l’étude, les cellules utilisées ont un rendement inférieur aux valeurs courantes indiquées pour chacun des quatre types.**

## Partie B — Étude de la charge de la batterie présente dans la balise

### Q5

#### Solution

**Une oxydation est une perte d’électrons. Une réduction est un gain d’électrons.**

### Q6

#### Solution

Dans la demi-équation donnée pour l’électrode positive, l’ion $\mathrm{Li^+}$ capte un électron pour former $\mathrm{Li}$. **La réaction écrite est une réduction.**

L’énoncé inverse les polarités des électrodes. Lors de la charge, la réduction a lieu à l’électrode négative et l’oxydation à l’électrode positive.

### Q7

#### Solution

En additionnant les deux demi-équations, on simplifie l’ion $\mathrm{Li^+}$ et l’électron qui figurent de part et d’autre. L’équation-bilan est

$$\boxed{\mathrm{LiCoO_2}\longrightarrow\mathrm{Li}+\mathrm{CoO_2}}$$

## Partie C — Étude des éléments caractéristiques de la balise

### Q8

#### Solution

Pour un courant d’intensité constante,

$$\boxed{Q = I\,\Delta t}$$

Dans le système international, $Q$ s’exprime en coulombs, $I$ en ampères et $\Delta t$ en secondes. On peut aussi employer le milliampère-heure, le milliampère et l’heure, respectivement.

### Q9

#### Solution

Avec la capacité exprimée en milliampères-heures et le courant en milliampères, on obtient

$$\Delta t = \frac{Q}{I}$$

$$\Delta t = \frac{25}{1{,}5}\,\mathrm{h}$$

Le quotient vaut $16+\frac23$ heures. Deux tiers d’heure correspondent à 40 minutes. **La charge dure 16 h 40 min.**

### Q10

#### Solution

Les 6 h d’ensoleillement en hiver sont insuffisantes pour charger complètement une batterie déchargée. En été, les 18 h d’ensoleillement peuvent suffire si le courant optimal est maintenu pendant au moins 16 h 40 min. **Une charge complète quotidienne est donc possible en été dans ces conditions, et impossible en hiver.**

### Q11

#### Solution

La durée de propagation du signal de la balise au centre vaut $23\times10^{-6}\,\mathrm{s}$.

$$d = c\,\Delta t$$

$$d = 3\times10^8\times23\times10^{-6}\,\mathrm{m}$$

$$\boxed{d \approx 6{,}9\,\mathrm{km}}$$

### Q12

#### Solution

La bécasse se trouve à environ 7 km du centre situé à Tallinn, alors que Tanger en est distant d’environ $3\,400\,\mathrm{km}$. **La bécasse n’a pas encore atteint le Maroc.**

## Bilan

- L’étude du césium associe lecture graphique et résolution exponentielle pour dater le franchissement d’un seuil.
- La calorimétrie et l’étude de la balise mobilisent des bilans de transfert, avec des comparaisons d’énergies ou de puissances dans des unités communes.
- Les quatre questions indépendantes de mathématiques couvrent la lecture d’image, la dérivation, les équations différentielles du type $y'=ay$ et la valeur moyenne.
