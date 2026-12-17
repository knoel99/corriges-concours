# Bac technologique STL — Mathématiques — Antilles, Guyane 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7a45e4974d5faa2a20ba62081cac2ab618c1466c#diff-14b8c06ed800d21bcf84916651eec7cb67385226cca82b825f5eb27b0cc3b8da) |

## Présentation du sujet

L’épreuve de spécialité physique-chimie et mathématiques du 16 juin 2026 dure trois heures. Elle comprend quatre exercices indépendants, pour un total de 20 points. La partie mathématique représente 6 points et se trouve dans les exercices 1 et 3. Le calcul exponentiel de l’exercice 1 se prolonge par une lecture de l’annexe, à rendre avec la copie.

- **Exercice 1, 6 points.** La contamination des bécasses par le césium conduit à comparer deux critères d’ingestion, puis à dater le franchissement d’un seuil par lecture graphique et par calcul.
- **Exercice 2, 5 points.** Une expérience de calorimétrie estime une enthalpie de combustion. Un calcul de rendement permet ensuite d’évaluer la réserve de graisse nécessaire au vol.
- **Exercice 3, 4 points.** Quatre questions courtes et indépendantes portent sur une lecture d’image, une dérivée, une équation différentielle et une valeur moyenne.
- **Exercice 4, 5 points.** Trois parties indépendantes traitent du rendement photovoltaïque, de l’oxydoréduction dans la batterie puis de la charge et de la propagation d’un signal.

Les définitions, les lectures directes et les calculs de l’exercice 3 constituent des points d’entrée rapides. Les comparaisons de seuils et les bilans d’énergie demandent davantage d’attention aux unités et aux signes. Sur les trois heures, gardez quelques minutes pour vérifier les arrondis et les deux constructions sur le document réponse. Après une première tentative, ouvrez une indication et reprenez le calcul avant de lire la solution.

## Exercice 1 — Risque de contamination radioactive des bécasses

On passe de la composition du noyau à la décroissance de l’activité d’un échantillon. **Rappel de cours.** Dans la notation d’un noyau, le numéro atomique donne le nombre de protons et le nombre de masse donne le nombre total de nucléons. En analyse, le signe de la dérivée permet de déterminer le sens de variation sur un intervalle.

### Q1

> [!INDICATION]
> Comparez les deux nombres inscrits à gauche du symbole du césium. Repérez celui qui identifie l’élément chimique.

#### Solution

Le numéro atomique est le même pour les deux atomes, $Z=55$. Il indique qu’ils ont chacun 55 protons. Leurs nombres de masse, 134 et 137, diffèrent. Avec le même nombre de protons, cette différence provient du nombre de neutrons. **Les deux atomes sont donc des isotopes du césium.**

### Q2

> [!INDICATION]
> Décomposez le nombre total de nucléons en nombre de protons et nombre de neutrons.

#### Solution

Le noyau du césium 137 a pour numéro atomique 55, donc il contient 55 protons. On retranche ces protons des 137 nucléons pour calculer le nombre $N$ de neutrons.

$$N = A-Z$$

$$N = 137-55$$

**Le noyau contient 55 protons et 82 neutrons.**

### Q3

> [!INDICATION]
> Écrivez l’activité ingérée par an comme le produit de l’activité par kilogramme et de la masse consommée par an.

> [!INDICATION]
> Imposez que ce produit atteigne la LAI. Vérifiez l’unité du quotient une fois la masse isolée.

#### Solution

Soit $m_{\mathrm{ann}}$ la masse de viande consommée par an et $a_m$ son activité massique. La LAI est atteinte lorsque

$$a_m m_{\mathrm{ann}} = \mathrm{LAI}$$

On isole la masse. La division d’une quantité en becquerels par an par une quantité en becquerels par kilogramme donne des kilogrammes par an.

$$m_{\mathrm{ann}} = \frac{\mathrm{LAI}}{a_m}$$

$$m_{\mathrm{ann}} = \frac{300\,000}{5\,000}\,\mathrm{kg}\cdot\mathrm{an}^{-1}$$

**Il aurait fallu consommer environ 60 kg de cette viande en un an.**

### Q4

> [!INDICATION]
> Comparez la masse annuelle de la question 3 à la consommation moyenne annuelle de gibier. Reliez cet écart au seuil d’activité ingérée.

#### Solution

La masse annuelle qui conduirait à la LAI vaut 60 fois la consommation moyenne de gibier. Une personne qui consommerait 1 kg de cette viande contaminée sur l’année ingérerait environ $5\,000\,\mathrm{Bq}$. **Cette activité annuelle est très inférieure à la LAI de $300\,000\,\mathrm{Bq}$ sur un an.**

### Q5

> [!INDICATION]
> Identifiez la donnée qui a la même unité que la limite citée pour les aliments.

#### Solution

La limite de l’énoncé s’applique à l’activité par kilogramme d’aliment. Pour la viande contaminée en 1986, les $5\,000\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$ représentent quatre fois les $1\,250\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$ autorisés. **Au regard de ce seuil, la viande serait impropre à la consommation.**

> [!METHODE]
> Avant toute comparaison à une limite, relevez ce que mesure l’unité. Une limite annuelle s’applique à une activité totale sur l’année. Une limite massique s’applique à un kilogramme d’aliment.

### Q6

> [!INDICATION]
> Comparez les nombres de masse et les nombres de charge du noyau de départ et du noyau formé.

> [!INDICATION]
> Faites deux bilans de conservation. Identifiez ensuite la particule chargée à partir des deux nombres obtenus.

#### Solution

Le noyau de baryum a le même nombre de masse que le noyau de césium. Le nombre de nucléons de la particule émise est donc nul.

$$A_{\mathrm p} = 134-134$$

Le nombre de charge du baryum est supérieur d’une unité à celui du césium. Pour conserver la charge électrique totale, la particule émise doit porter une charge élémentaire négative.

$$Z_{\mathrm p} = 55-56$$

**La particule chargée est l’électron $\vphantom{\mathrm{e}}^{0}_{-1}\mathrm{e}$. Il s’agit d’une désintégration $\beta^-$.**

### Q7

> [!INDICATION]
> Exprimez ce que signifie « demi » pour le nombre de noyaux radioactifs initialement présents.

#### Solution

**Le temps de demi-vie est la durée au terme de laquelle il reste la moitié des noyaux de césium 134 initialement présents.** L’activité est proportionnelle au nombre de noyaux radioactifs restants. Sur l’annexe, le niveau correspondant est donc la moitié de l’activité massique initiale.

### Q8

> [!INDICATION]
> Relevez le premier point du document réponse et calculez l’activité massique correspondant à une demi-vie.

> [!INDICATION]
> Encadrez ce niveau par les deux mesures voisines. Utilisez les projections sur les axes pour lire le temps.

#### Solution

À l’origine, le point de mesure se trouve à $5\,000\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$. La demi-vie correspond donc à $2\,500\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$. Sur le document réponse, marquez ce niveau sur l’axe des ordonnées. Tracez l’horizontale jusqu’au segment qui relie les points à 2 et 3 ans. Tracez ensuite la verticale issue de cette intersection jusqu’à l’axe des abscisses.

L’axe du temps porte cinq petits intervalles de 0 à 2 ans. Chaque petit intervalle vaut donc 0,4 an. Le tracé situe la demi-vie un peu après 2 ans.

$$\boxed{t_{1/2} \approx 2{,}2\ \text{ans}}$$

### Q9

> [!INDICATION]
> a) Appliquez la règle de dérivation de l’exponentielle d’une fonction affine, en conservant le facteur constant qui multiplie l’exponentielle.

> [!INDICATION]
> b) Étudiez le signe de chacun des facteurs de la dérivée. Utilisez ensuite le lien entre signe de la dérivée et variations.

#### Solution

**a)** Posons $u(t)=-0{,}315t$. Sa dérivée vaut $-0{,}315$. La dérivée de $\mathrm{e}^{u(t)}$ s’obtient en multipliant l’exponentielle par $u'(t)$.

$$A'(t) = 5u'(t)\mathrm{e}^{u(t)}$$

$$A'(t) = 5(-0{,}315)\mathrm{e}^{-0{,}315t}$$

$$\boxed{A'(t) = -1{,}575\,\mathrm{e}^{-0{,}315t}}$$

**b)** Pour tout temps $t$ de l’intervalle étudié, $\mathrm{e}^{-0{,}315t}$ est strictement positive. Le coefficient $-1{,}575$ est strictement négatif, donc la dérivée est strictement négative. **La fonction $A$ est strictement décroissante sur $[0;+\infty[$.**

### Q10

> [!INDICATION]
> Isolez l’exponentielle avant d’appliquer une fonction réciproque.

> [!INDICATION]
> Après le logarithme, faites apparaître une équation du premier degré en $t$. Contrôlez le signe de la solution avant d’arrondir.

#### Solution

La division par $5$ conduit à

$$\mathrm{e}^{-0{,}315t} = \frac{1{,}25}{5}$$

$$\mathrm{e}^{-0{,}315t} = \frac{1}{4}$$

Les deux membres étant strictement positifs, on peut prendre leur logarithme. Le logarithme népérien est la fonction réciproque de l’exponentielle.

$$-0{,}315t = \ln\!\left(\frac{1}{4}\right)$$

$$-0{,}315t = -\ln(4)$$

$$t = \frac{\ln(4)}{0{,}315}$$

La valeur obtenue est positive et appartient donc à l’intervalle demandé. Les transformations étant réversibles, c’est l’unique solution. Elle est voisine de $4{,}4009$, d’où, au dixième,

$$\boxed{t \approx 4{,}4}$$

> [!METHODE]
> Pour résoudre une équation exponentielle, commencez par mettre l’exponentielle seule dans un membre. Vérifiez que l’autre membre est strictement positif avant d’appliquer le logarithme.

### Q11

> [!INDICATION]
> Convertissez la limite en milliers de becquerels par kilogramme, puis interprétez la solution précédente dans l’unité de temps du modèle.

#### Solution

Dans le modèle, une unité de $A(t)$ correspond à $1\,000\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$. Le seuil de $1\,250\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$ correspond donc à la valeur $1{,}25$ de la question 10. **L’échantillon atteint la limite après environ 4,4 ans.** À partir de l’instant exact de franchissement, la décroissance de $A$ garantit que l’activité reste au plus égale au seuil.

### Q12

> [!INDICATION]
> Repérez le seuil sur l’échelle en becquerels par kilogramme du document réponse. Reprenez la construction de la question 8.

> [!INDICATION]
> Lisez un ordre de grandeur à partir des deux points qui encadrent le niveau choisi, puis comparez-le à la valeur calculée.

#### Solution

Sur le document réponse, $1\,250\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$ se place à mi-hauteur entre les graduations $1\,000$ et $1\,500$. Tracez l’horizontale à cette hauteur. Elle rencontre le segment joignant les mesures à 4 et 5 ans. Abaissez de ce point une verticale jusqu’à l’axe des temps.

La lecture donne **environ 4,5 ans**. L’axe des temps est gradué par pas de 0,4 an et le tracé s’appuie sur des points expérimentaux. À cette précision, la lecture est compatible avec les 4,4 ans du modèle.

> [!PIEGE]
> La fonction du calcul donne l’activité en milliers de becquerels par kilogramme. L’annexe la donne en becquerels par kilogramme. L’ordonnée à utiliser dépend de cette échelle.

### Q13

> [!INDICATION]
> Placez la durée de vie moyenne par rapport à la date d’atteinte du seuil. Utilisez le sens de variation de l’activité pour conclure.

#### Solution

Quatre ans se situent avant les quelque 4,4 ans nécessaires pour atteindre la limite. Puisque $A$ est strictement décroissante, l’activité massique dépasse encore le seuil à cette date. Une vérification directe donne

$$A(4) = 5\,\mathrm{e}^{-1{,}26}$$

$$A(4) \approx 1{,}42$$

Cela représente environ $1\,420\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$, une valeur supérieure à la limite de $1\,250\,\mathrm{Bq}\cdot\mathrm{kg}^{-1}$. **Selon le modèle et la norme citée, la viande est encore impropre à la consommation après quatre ans.**

## Exercice 2 — Étude des balises placées sur les bécasses pour le suivi des migrations

L’expérience de calorimétrie repose sur les gains d’enthalpie de l’eau et de la boîte. La fin de l’exercice applique un rendement à l’énergie disponible dans les graisses. **Rappel de cours.** Lorsqu’un solide ou un liquide se réchauffe sans changement d’état, son gain d’enthalpie est proportionnel à sa masse et à son écart de température si sa capacité thermique massique est constante.

### Q1

> [!INDICATION]
> Dans la formule topologique, observez le carbone lié aux deux oxygènes. Identifiez le motif formé par ces liaisons.

#### Solution

Le carbone terminal du dessin est lié par une double liaison à un oxygène et par une liaison simple à un groupe $\mathrm{-OH}$. L’ensemble forme **le groupe carboxyle $\mathrm{-COOH}$**, caractéristique de la famille des acides carboxyliques.

### Q2

> [!INDICATION]
> Situez la température donnée par rapport à la température du passage du solide au liquide.

#### Solution

À la pression atmosphérique, la fusion a lieu à $63\,^\circ\mathrm{C}$. La température de $17\,^\circ\mathrm{C}$ est en dessous de cette température. **L’acide palmitique est donc à l’état solide.**

### Q3

> [!INDICATION]
> Reliez la masse consommée à la diminution de masse de la bougie entre les deux pesées.

#### Solution

La bougie contient initialement $m_i$ d’acide palmitique et il en reste $m_f$ après l’expérience. La masse consommée est la différence.

$$m_{\mathrm{ap}} = m_i-m_f$$

$$m_{\mathrm{ap}} = (43{,}2-41{,}2)\,\mathrm{g}$$

$$\boxed{m_{\mathrm{ap}} = 2{,}0\,\mathrm{g}}$$

### Q4

> [!INDICATION]
> Partez de la signification de la capacité thermique massique, l’énergie par kilogramme nécessaire pour élever la température d’un kelvin.

#### Solution

À pression constante, pour un corps en phase condensée, sans changement d’état et avec $c$ supposée constante, on a

$$\boxed{\Delta H = mc\,\Delta\theta}$$

La variation de température $\Delta\theta$ s’obtient en retranchant la température initiale de la température finale. Dans le SI, on prend la masse en kilogrammes, la capacité thermique massique en joules par kilogramme et par kelvin, et l’écart de température en kelvins. Le produit est en joules.

### Q5

> [!INDICATION]
> Calculez l’écart de température et choisissez une unité de masse compatible avec celle de la capacité thermique massique de l’eau.

#### Solution

La masse d’eau vaut $0{,}250\,\mathrm{kg}$. L’écart de température vaut $59-17$ degrés Celsius, soit $42\,\mathrm{K}$. Un écart a la même valeur numérique en degrés Celsius et en kelvins.

$$\Delta H_{\mathrm{eau}} = m_{\mathrm{eau}}c_{\mathrm{eau}}(\theta_f-\theta_i)$$

$$\Delta H_{\mathrm{eau}} = 0{,}250\times4\,180\times42\,\mathrm{J}$$

$$\Delta H_{\mathrm{eau}} = 43\,890\,\mathrm{J}$$

$$\boxed{\Delta H_{\mathrm{eau}} \approx 4{,}39\times10^4\,\mathrm{J}}$$

> [!PIEGE]
> Avec une capacité thermique massique en joules par kilogramme et par kelvin, la masse de la boîte ou de l’eau se convertit en kilogrammes avant le produit.

### Q6

> [!INDICATION]
> Dans le bilan fourni, isolez le terme associé à la réaction de combustion. Utilisez les enthalpies gagnées par les deux corps chauffés.

#### Solution

Le modèle isolé suppose que l’énergie libérée par la combustion est intégralement reçue par l’eau et la boîte. Les trois variations d’enthalpie s’additionnent.

$$\Delta H_{\mathrm c}+\Delta H_{\mathrm{alu}}+\Delta H_{\mathrm{eau}} = 0$$

$$\Delta H_{\mathrm c} = -(\Delta H_{\mathrm{alu}}+\Delta H_{\mathrm{eau}})$$

$$\Delta H_{\mathrm c} \approx -(490+43\,890)\,\mathrm{J}$$

$$\boxed{\Delta H_{\mathrm c} \approx -4{,}44\times10^4\,\mathrm{J}}$$

### Q7

> [!INDICATION]
> Placez-vous du point de vue de la réaction chimique et regardez dans quel sens l’énergie est transférée.

#### Solution

La température de l’eau et de la boîte augmente parce qu’elles reçoivent l’énergie cédée par la combustion. **La réaction est exothermique. À pression constante, l’enthalpie du système chimique diminue, donc $\Delta H_{\mathrm c}<0$.**

### Q8

> [!INDICATION]
> Le résultat précédent concerne toute la masse de bougie consommée. Ramenez cette variation d’enthalpie à un gramme d’acide palmitique.

#### Solution

On divise l’enthalpie de combustion par la masse d’acide palmitique qui a brûlé. Pour obtenir des joules par gramme, on utilise la masse en grammes.

$$\Delta H_{\mathrm{c,m}} = \frac{\Delta H_{\mathrm c}}{m_{\mathrm{ap}}}$$

$$\Delta H_{\mathrm{c,m}} \approx \frac{-4{,}44\times10^4}{2{,}0}\,\mathrm{J}\cdot\mathrm{g}^{-1}$$

La valeur intermédiaire est d’environ $-2{,}22\times10^4\,\mathrm{J}\cdot\mathrm{g}^{-1}$. Avec la précision de la masse consommée, on retient

$$\boxed{\Delta H_{\mathrm{c,m}} \approx -2{,}2\times10^4\,\mathrm{J}\cdot\mathrm{g}^{-1}}$$

### Q9

> [!INDICATION]
> Comparez les quantités d’énergie libérées par gramme en valeur absolue. Demandez-vous où la chaleur peut aller dans le montage réel.

#### Solution

L’expérience conduit à environ $2{,}2\times10^4\,\mathrm{J}\cdot\mathrm{g}^{-1}$ d’énergie libérée. La valeur théorique est d’environ $3{,}9\times10^4\,\mathrm{J}\cdot\mathrm{g}^{-1}$. **Une partie de l’énergie a pu être transférée à l’air ambiant ou absorbée par le support.** Le calcul comptabilise uniquement l’énergie reçue par l’eau et la boîte. Il donne ainsi une enthalpie de combustion de plus faible valeur absolue.

### Q10

> [!INDICATION]
> Convertissez le pourcentage utile en un coefficient multiplicateur. Appliquez-le à l’énergie fournie par un kilogramme de graisse.

#### Solution

La fraction d’énergie utile au vol vaut $0{,}075$. L’énoncé donne l’énergie $E$ en joules pour $1\,\mathrm{kg}$ de graisse. Pour exprimer l’énergie utile par kilogramme, on la divise par cette masse.

$$E_{\mathrm{vol}} = \frac{7{,}5}{100}\,\frac{E}{1\,\mathrm{kg}}$$

$$E_{\mathrm{vol}} = 0{,}075\times40\times10^6\,\mathrm{J}\cdot\mathrm{kg}^{-1}$$

$$\boxed{E_{\mathrm{vol}} \approx 3{,}0\times10^6\,\mathrm{J}\cdot\mathrm{kg}^{-1}}$$

### Q11

> [!INDICATION]
> Introduisez la masse de graisse inconnue dans l’expression de l’énergie utile totale. Égalez cette énergie au besoin mécanique donné pour tout le trajet.

#### Solution

La masse cherchée est celle qui, multipliée par l’énergie utile par kilogramme, fournit l’énergie mécanique requise pour les 3 000 km.

$$m_{\mathrm{graisse}} E_{\mathrm{vol}} = E_{\text{méca}}$$

$$m_{\mathrm{graisse}} = \frac{E_{\text{méca}}}{E_{\mathrm{vol}}}$$

$$m_{\mathrm{graisse}} = \frac{6{,}0\times10^5}{3{,}0\times10^6}\,\mathrm{kg}$$

$$\boxed{m_{\mathrm{graisse}} \approx 0{,}20\,\mathrm{kg}}$$

### Q12

> [!INDICATION]
> Exprimez les deux masses dans la même unité, puis calculez la part de la masse de l’oiseau représentée par cette réserve.

#### Solution

Les $0{,}20\,\mathrm{kg}$ de graisse correspondent à 200 g. On rapporte cette masse à celle de la bécasse.

$$\frac{m_{\mathrm{graisse}}}{m_{\text{bécasse}}} \approx \frac{200}{300}$$

**La réserve calculée représente environ les deux tiers de la masse de l’oiseau.** Cette proportion traduit un besoin énergétique important dans le modèle du sujet.

## Exercice 3 — Mathématiques

Les quatre questions sont indépendantes. **Rappel de cours.** Sur la courbe d’une fonction, les coordonnées du point situé à l’abscisse donnée sont cette abscisse et son image. Pour calculer une valeur moyenne sur un intervalle, on rapporte l’intégrale à la longueur de cet intervalle.

### Q1

> [!INDICATION]
> Partez de l’abscisse demandée, rejoignez la courbe verticalement et lisez l’ordonnée du point d’intersection.

#### Solution

Sur l’axe horizontal, on repère $x=2$. La verticale correspondante rencontre la courbe $C$ à son extrémité gauche. On projette ce point horizontalement sur l’axe des ordonnées, où on lit 5.

$$\boxed{f(2) = 5}$$

### Q2

> [!INDICATION]
> Dérivez séparément les trois termes de $g$. Vérifiez le domaine d’utilisation de la dérivée du logarithme népérien.

#### Solution

Sur $]0;+\infty[$, le logarithme népérien est dérivable et sa dérivée est $1/x$. Le terme $x^2$ a pour dérivée $2x$. Le terme $2x$ a pour dérivée la constante $2$. La dérivée d’une somme est la somme des dérivées. On obtient donc

$$\boxed{g'(x) = 2x+2+\frac{1}{x}}$$

### Q3

> [!INDICATION]
> Reconnaissez la forme $y'=ay$ et rappelez-vous quelle famille de fonctions est stable par dérivation à un facteur constant près.

#### Solution

On reconnaît une équation de la forme $y'=ay$ avec $a=-2$. Pour retrouver la famille de solutions, on dérive le produit d’une solution $y(x)$ par $\mathrm{e}^{2x}$. La règle du produit donne

$$\bigl(y(x)\mathrm{e}^{2x}\bigr)' = \bigl(y'(x)+2y(x)\bigr)\mathrm{e}^{2x}$$

Cette dérivée est nulle pour toute solution, donc le produit est constant. Réciproquement, une fonction $x\mapsto C\mathrm{e}^{-2x}$ a pour dérivée $x\mapsto -2C\mathrm{e}^{-2x}$, ce qui vérifie l’équation. L’ensemble des solutions est donné par

$$\boxed{y(x) = C\,\mathrm{e}^{-2x}}$$

La constante $C$ peut prendre toute valeur réelle.

### Q4

> [!INDICATION]
> Cherchez la constante dont l’intégrale sur le même intervalle aurait la valeur donnée.

#### Solution

L’intégrale d’une constante $\overline h$ sur $[2;5]$ est le produit de cette constante par la longueur $5-2$. Ainsi, la constante qui a la même intégrale que $h$ vaut

$$\overline h = \frac{1}{5-2}\int_2^5 h(x)\,\mathrm{d}x$$

L’intégrale vaut $6$ et l’intervalle a pour longueur $3$.

$$\overline h = \frac{6}{3}$$

$$\boxed{\overline h = 2}$$

## Exercice 4 — Étude énergétique de la migration des bécasses

Les trois parties correspondent à la production électrique de la cellule, aux transformations mises en jeu dans la batterie, puis aux conditions d’utilisation de la balise.

## Partie A — Étude d’une cellule photovoltaïque

**Rappel de cours.** Un rendement énergétique est le rapport de la puissance utile à la puissance reçue lorsque les deux puissances sont exprimées dans la même unité.

### Q1

> [!INDICATION]
> Repérez le point le plus haut de la caractéristique et vérifiez l’unité de l’axe qui porte la puissance.

#### Solution

Le maximum de puissance correspond au sommet de la courbe du document 1. Une horizontale menée de ce sommet jusqu’à l’axe vertical donne une lecture entre 4 et 5 mW, un peu au-dessus de 4,5 mW.

$$\boxed{P_{\mathrm{max}} \approx 4{,}6\,\mathrm{mW}}$$

### Q2

> [!INDICATION]
> L’unité de l’éclairement énergétique donne la puissance par mètre carré. Utilisez la surface pour remonter à la puissance reçue.

#### Solution

Les cellules reçoivent un éclairement énergétique $I_R$ sur la surface $S$. Le produit s’exprime en watts puisque l’éclairement est donné en watts par mètre carré et la surface en mètres carrés.

$$P_{\mathrm{lum}} = I_R S$$

$$P_{\mathrm{lum}} = 200\times3{,}5\times10^{-4}\,\mathrm{W}$$

$$\boxed{P_{\mathrm{lum}} = 7{,}0\times10^{-2}\,\mathrm{W}}$$

Cette puissance est aussi de 70 mW, unité adaptée à la comparaison avec la caractéristique.

### Q3

> [!INDICATION]
> Identifiez la puissance utile et la puissance reçue. Mettez-les dans la même unité avant d’en faire le rapport.

#### Solution

Au maximum de la courbe, la puissance utile est la puissance électrique $P_{\mathrm{max}}$. La puissance reçue est la puissance lumineuse $P_{\mathrm{lum}}$. En utilisant les milliwatts pour les deux puissances, le rendement s’écrit

$$\eta = \frac{P_{\mathrm{max}}}{P_{\mathrm{lum}}}$$

$$\eta \approx \frac{4{,}6}{70}$$

Le quotient est sans unité et vaut environ $0{,}066$. En pourcentage, il donne

$$\boxed{\eta \approx 6{,}6\,\%}$$

### Q4

> [!INDICATION]
> Repérez le plus petit rendement qui apparaît dans le tableau. Comparez-lui votre résultat pour évaluer les quatre plages.

#### Solution

La valeur minimale dans le tableau est $13\,\%$, pour les cellules à couche mince. Le rendement d’environ $6{,}6\,\%$ est inférieur à cette borne. **Les cellules de la balise convertissent la lumière en électricité avec un rendement inférieur aux quatre plages de référence dans les conditions de l’étude.**

## Partie B — Étude de la charge de la batterie présente dans la balise

Le sens d’une demi-équation renseigne sur le transfert d’électrons. L’addition des demi-équations donne le bilan de la transformation.

### Q5

> [!INDICATION]
> Formulez les deux définitions à l’aide du transfert d’électrons, du point de vue de l’espèce qui réagit.

#### Solution

**Une espèce subit une oxydation lorsqu’elle cède un ou plusieurs électrons. Elle subit une réduction lorsqu’elle capte un ou plusieurs électrons.**

### Q6

> [!INDICATION]
> Regardez de quel côté de la flèche figure l’électron dans la demi-équation fournie pour l’électrode positive.

#### Solution

L’électron se trouve parmi les réactifs dans la demi-équation attribuée à l’électrode positive.

$$\mathrm{Li}^{+}+\mathrm{e}^{-}\longrightarrow\mathrm{Li}$$

L’ion lithium capte donc un électron. **La réaction écrite est une réduction.**

Lors de la charge, la borne négative du chargeur fournit les électrons nécessaires à la réduction. À l’électrode positive, $\mathrm{LiCoO_2}$ cède un électron et s’oxyde. L’énoncé a donc interverti les polarités des deux électrodes.

### Q7

> [!INDICATION]
> Additionnez les deux demi-équations dans le sens donné. Repérez les espèces qui figurent des deux côtés en quantités identiques.

#### Solution

L’électrode décrite par la seconde demi-équation produit un ion lithium et un électron. La première les consomme dans les mêmes proportions. On les simplifie dans la somme, ce qui donne

$$\boxed{\mathrm{LiCoO_2}\longrightarrow\mathrm{Li}+\mathrm{CoO_2}}$$

L’équation conserve les atomes de lithium, de cobalt et d’oxygène. Les espèces restantes sont électriquement neutres.

## Partie C — Étude des éléments caractéristiques de la balise

La capacité de la batterie s’exprime en quantité d’électricité. Pour le signal, la durée donnée correspond au trajet de la balise vers le centre de réception.

### Q8

> [!INDICATION]
> Reliez l’intensité à la quantité de charge qui traverse le circuit par unité de temps.

#### Solution

L’intensité d’un courant constant correspond à une quantité d’électricité transférée par unité de temps, donc

$$\boxed{Q = I\,\Delta t}$$

Dans le système international, $Q$ est en coulombs, $I$ en ampères et $\Delta t$ en secondes. Avec une capacité exprimée en milliampères-heures, on peut directement employer les milliampères pour l’intensité et les heures pour la durée.

### Q9

> [!INDICATION]
> Isolez la durée. En utilisant les unités de l’énoncé, convertissez ensuite la partie fractionnaire de l’heure en minutes.

#### Solution

En supposant le courant optimal de $1{,}5\,\mathrm{mA}$ constant pendant toute la charge, la durée requise est donnée par

$$\Delta t = \frac{Q}{I}$$

$$\Delta t = \frac{25}{1{,}5}\,\mathrm{h}$$

$$\Delta t = \frac{50}{3}\,\mathrm{h}$$

Le quotient représente 16 heures et deux tiers d’heure. Une heure dure 60 minutes, donc la partie fractionnaire correspond à $60\times\frac{2}{3}$ minutes. **La charge complète dure 16 h 40 min.**

### Q10

> [!INDICATION]
> Comparez la durée minimale calculée aux durées d’ensoleillement des deux saisons. Repérez l’hypothèse sur le courant qui rend la comparaison valable.

#### Solution

En hiver, même au courant optimal, les 6 h d’ensoleillement sont inférieures aux 16 h 40 min nécessaires. **Une batterie déchargée ne peut donc pas être chargée complètement en une journée d’hiver.**

En été, les 18 h d’ensoleillement dépassent la durée calculée. **La charge complète quotidienne est possible si le courant optimal est maintenu au moins 16 h 40 min.**

### Q11

> [!INDICATION]
> Convertissez le délai de réception en secondes. Utilisez la distance parcourue par l’onde en une seconde pour remonter à la distance parcourue pendant ce délai.

#### Solution

Le signal parcourt la distance entre l’émetteur et le centre à la vitesse $c$. Les $23\,\mu\mathrm{s}$ sont le temps d’un aller de la balise au centre.

$$\Delta t = 23\times10^{-6}\,\mathrm{s}$$

$$d = c\,\Delta t$$

$$d = 3\times10^8\times23\times10^{-6}\,\mathrm{m}$$

$$d = 6{,}9\times10^3\,\mathrm{m}$$

$$\boxed{d \approx 6{,}9\,\mathrm{km}}$$

### Q12

> [!INDICATION]
> Comparez la distance au centre de réception à la distance donnée jusqu’à Tanger. Rédigez la conclusion à l’échelle du trajet migratoire.

#### Solution

À l’instant de la réception, la balise est à environ 7 km de Tallinn. Tanger est éloignée d’environ 3 400 km de ce centre. La mesure situe donc l’oiseau à proximité de Tallinn, à une distance très petite devant celle du voyage vers le Maroc. **La bécasse n’a pas encore atteint le Maroc.**

## Bilan

- Pour dater un franchissement de seuil, repérez l’unité utilisée dans le modèle et sur le graphe. Après résolution, le signe de la dérivée permet de dire de quel côté du seuil se trouve la fonction avant ou après la date.
- Pour lire une image, une demi-vie ou une puissance maximale, choisissez d’abord l’axe de la donnée de départ. Les projections fournissent ensuite la grandeur cherchée avec la précision des graduations.
- En calorimétrie, définissez le corps auquel se rapporte chaque variation d’enthalpie. Dans un calcul de rendement, identifiez la grandeur utile et la grandeur reçue avant de convertir les unités et de former le rapport.
- Les calculs de dérivée et de valeur moyenne, ainsi que la reconnaissance de l’équation $y'=ay$, se révisent sur des exemples courts où l’on peut vérifier séparément le domaine, la formule et le résultat.
