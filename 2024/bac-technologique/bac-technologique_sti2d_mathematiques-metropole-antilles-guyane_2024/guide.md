# Bac technologique STI2D — Mathématiques — Métropole — Antilles-Guyane 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1ca9eb0a213d304123c5660c9344fab2971f499c#diff-948c11ccb0be1058ef52bc9dd50775bf83b8aa090d5139faba4e6b5452038513) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques du 19 juin 2024 dure trois heures. La calculatrice en mode examen et la calculatrice « type collège » sans mémoire sont autorisées. L’épreuve vaut 20 points, dont 6 en mathématiques.

- L’exercice 1 combine la lecture d’un signal périodique et d’un spectre avec des calculs logarithmiques.
- L’exercice 2 étudie les rayonnements et la décroissance radioactive du cobalt 60.
- L’exercice 3 traite une équation différentielle sur la vitesse d’un parachutiste, puis une intégrale donnant sa distance parcourue.
- L’exercice 4 relie mécanique, consommation d’essence et émission de dioxyde de carbone, avec plusieurs conversions successives.

On peut consacrer 35 minutes à chacun des trois premiers exercices et 65 minutes au dernier, puis garder dix minutes de relecture. La dérivée de l’exercice 1, la condition initiale de l’exercice 3 et la stœchiométrie de l’exercice 4 donnent des points d’entrée rapides. Les quatre questions de l’exercice 3 sont indépendantes.

## Exercice 1 — Concert musical (4 points)

La fréquence en hertz s’obtient par $f=1/T$ avec $T$ en secondes. Le spectre montre les fréquences présentes et leur amplitude. Les modèles de la seconde partie utilisent $\ln$ sur des distances exprimées en mètres.

### Sonorisation du concert

### Q1

> [!INDICATION]
> Repérer deux maxima de même allure assez éloignés l’un de l’autre. Compter les périodes qui les séparent et diviser la durée lue par ce nombre.

> [!INDICATION]
> Convertir la période en secondes avant d’en prendre l’inverse. Comparer ensuite la fréquence au tableau des notes.

#### Solution

Sur la figure 1, six périodes séparent les maxima lus vers $0{,}3\,\mathrm{ms}$ et $8{,}9\,\mathrm{ms}$.

$$T\approx\frac{8{,}9-0{,}3}{6}\,\mathrm{ms}$$

La période est donc d’environ $1{,}43\times10^{-3}\,\mathrm s$.

$$f=\frac{1}{T}$$

$$f\approx 698\,\mathrm{Hz}$$

La valeur de référence du tableau la plus proche est $698\,\mathrm{Hz}$, celle du **Fa4**.

> [!METHODE]
> Mesurer plusieurs périodes sur un graphique réduit l’influence de l’incertitude sur chaque abscisse.

### Q2

> [!INDICATION]
> Compter les raies visibles du spectre et se rappeler combien de fréquences composent un son pur.

#### Solution

Un son pur correspond à un signal sinusoïdal et possède une seule composante fréquentielle. Sur la figure 2, quatre raies sont visibles vers 110, 220, 330 et 440 Hz. Le signal superpose donc plusieurs composantes. **Le son est complexe.**

### Q3

> [!INDICATION]
> Chercher la fréquence fondamentale parmi les raies. Les harmoniques ont des fréquences multiples de celle-ci.

#### Solution

La première raie du spectre se situe à $110\,\mathrm{Hz}$. Les raies de 220, 330 et 440 Hz sont respectivement aux fréquences double, triple et quadruple de la première. La fondamentale a donc une fréquence de $110\,\mathrm{Hz}$, ce qui correspond à la note **La1**.

> [!PIEGE]
> Le plus grand pic est ici à 220 Hz. Son amplitude indique le poids de cette composante dans le signal. La hauteur de la note s’identifie à partir de la fréquence fondamentale.

### Q4

> [!INDICATION]
> Isoler le logarithme décimal dans la relation entre niveau sonore et intensité. Appliquer ensuite la fonction réciproque du logarithme décimal.

#### Solution

$$L=10\log\!\left(\frac{I}{I_0}\right)$$

Après division par 10 et passage à la puissance de 10, il vient

$$I=I_0\,10^{L/10}$$

Pour 100 dB, le rapport $I/I_0$ vaut $10^{10}$.

$$I=10^{-12}\times10^{10}\,\mathrm W\cdot\mathrm m^{-2}$$

$$I=1{,}0\times10^{-2}\,\mathrm W\cdot\mathrm m^{-2}$$

L’intensité mesurée est inférieure à la limite de $3{,}1\times10^{-2}\,\mathrm W\cdot\mathrm m^{-2}$. **La norme indiquée était respectée.**

> [!PIEGE]
> Pour le niveau en décibels, $\log$ désigne le logarithme décimal et s’inverse par une puissance de 10. Dans les modèles de distance qui suivent, $\ln$ s’inverse par l’exponentielle de base $\mathrm e$.

### Étude expérimentale

### Q5

> [!INDICATION]
> Dériver séparément le terme constant et le terme en logarithme.

#### Solution

La dérivée de 125 est nulle. Sur $[1;+\infty[$, on multiplie la dérivée de $\ln$ par $-10$.

$$\boxed{f'(x)=-\frac{10}{x}}$$

Le signe négatif de $f'$ traduit la diminution du niveau sonore avec la distance dans ce modèle.

### Q6

> [!INDICATION]
> Dans les modèles modifiés, regrouper les termes en $\ln(x)$ d’un côté et les constantes de l’autre.

> [!INDICATION]
> Une fois $\ln(x)$ isolé, utiliser la fonction réciproque de $\ln$ et contrôler que la solution appartient au domaine.

#### Solution

Les niveaux sont égaux lorsque

$$148-10\ln(x)=136-7{,}5\ln(x)$$

En ajoutant $10\ln(x)-136$ aux deux membres, on ramène l’équation à

$$2{,}5\ln(x)=12$$

$$\ln(x)=4{,}8$$

Pour tout $x>0$, on a $\mathrm e^{\ln(x)}=x$. L’unique solution est

$$x=\mathrm e^{4{,}8}$$

Cette valeur dépasse $1$ et appartient au domaine d’étude.

$$\boxed{d_m\approx 121{,}5\,\mathrm m}$$

### Q7

> [!INDICATION]
> Réutiliser la valeur exacte du logarithme établie en Q6 dans les deux expressions modifiées.

#### Solution

On utilise $\ln(d_m)=4{,}8$ avec $d_m$ exprimée en mètres. Pour le La1, on obtient

$$f_m(d_m)=148-10\times 4{,}8$$

$$\boxed{f_m(d_m)=100\,\mathrm{dB}}$$

Pour le Fa4, on obtient

$$g_m(d_m)=136-7{,}5\times 4{,}8$$

$$\boxed{g_m(d_m)=100\,\mathrm{dB}}$$

## Exercice 2 — Utilisation du Cobalt 60 en médecine (4 points)

La relation de Planck relie l’énergie d’un photon à sa fréquence. La demi-vie mesure le temps nécessaire pour diviser par deux l’activité d’une source.

### Q1

> [!INDICATION]
> Associer chaque symbole de rayonnement à la particule correspondante. Pour le cobalt 60, repérer le signe indiqué pour la désintégration bêta.

#### Solution

- Le rayonnement $\alpha$ est constitué de noyaux d’hélium 4.
- Le rayonnement $\beta^-$ est constitué d’électrons.
- Le rayonnement $\beta^+$ est constitué de positons, les antiparticules des électrons.
- Le rayonnement $\gamma$ est constitué de photons émis notamment lors de la désexcitation d’un noyau.

Le passage du cobalt 60 au nickel 60 conserve le nombre de nucléons. Comme le numéro atomique passe de 27 à 28, la conservation de la charge exige une particule bêta de charge négative. **La particule émise lors de cette désintégration $\beta^-$ est un électron.**

### Q2

> [!INDICATION]
> Quelle relation donne l’énergie d’un photon en fonction de la fréquence et de la constante de Planck ?

> [!INDICATION]
> Utiliser ensuite la relation entre fréquence, longueur d’onde et célérité dans le vide.

#### Solution

La relation de Planck relie l’énergie $E_\gamma$ du photon à sa fréquence $\nu$.

$$E_\gamma=h\nu$$

On divise par $h$, en joules-secondes, pour obtenir la fréquence en hertz.

$$\nu=\frac{2{,}13\times10^{-13}}{6{,}63\times10^{-34}}\,\mathrm{Hz}$$

$$\boxed{\nu\approx 3{,}21\times10^{20}\,\mathrm{Hz}}$$

La longueur d’onde est la distance parcourue à la célérité $c$ pendant une période. On conserve la valeur de $\nu$ avant arrondi.

$$\lambda=\frac{c}{\nu}$$

$$\boxed{\lambda\approx 9{,}34\times10^{-13}\,\mathrm m}$$

### Q3

> [!INDICATION]
> Relire la graduation de l’axe vertical. L’activité initiale correspond à l’ordonnée pour la toute première valeur du temps.

#### Solution

L’activité d’une source est le nombre moyen de désintégrations par unité de temps. Un becquerel correspond à une désintégration par seconde en moyenne. À $t=0$, le premier point est une petite graduation au-dessus de $40\,000\,\mathrm{kBq}$.

$$\boxed{A_0\approx 41\,000\,\mathrm{kBq}}$$

Avec $1\,\mathrm{kBq}$ pour $1\,000\,\mathrm{Bq}$, cela donne une activité d’environ $4{,}1\times10^7\,\mathrm{Bq}$.

### Q4

> [!INDICATION]
> Placer sur l’axe des activités la moitié de l’activité initiale. Se déplacer horizontalement jusqu’à la courbe, puis verticalement jusqu’à l’axe des temps.

#### Solution

Au bout d’une demi-vie, l’activité atteint la valeur suivante.

$$\frac{A_0}{2}\approx 20\,500\,\mathrm{kBq}$$

L’horizontale à cette hauteur coupe la courbe entre 5 et 6 ans. On projette le point d’intersection sur l’axe des temps.

$$\boxed{t_{1/2}\approx 5{,}3\,\text{ans}}$$

### Q5

> [!INDICATION]
> Appliquer le critère des dix demi-vies. Pour la présence naturelle du noyau radioactif, comparer la durée obtenue à une durée géologique.

#### Solution

L’activité est divisée par deux à chaque demi-vie. Au bout de dix demi-vies, la fraction restante vaut

$$\frac{A(10t_{1/2})}{A_0}=\left(\frac12\right)^{10}$$

Il reste ainsi environ $0{,}1\,\%$ de l’activité initiale. C’est le seuil retenu dans l’énoncé pour considérer l’activité comme négligeable.

$$t_{\text{négligeable}}=10\,t_{1/2}$$

$$\boxed{t_{\text{négligeable}}\approx 53\,\text{ans}}$$

Cette durée est minime devant l’âge de la Terre. **Les noyaux de cobalt 60 primordiaux ont disparu depuis longtemps.** Sans production récente, la présence de cobalt 60 dans la nature est donc négligeable. Le cobalt 60 des sources médicales est obtenu par production artificielle.

## Exercice 3 — Mathématiques (4 points)

La condition initiale sélectionne une fonction parmi les solutions de l’équation différentielle. Pour calculer l’intégrale de la vitesse, on évalue une primitive aux deux bornes et on fait la différence.

### Q1

> [!INDICATION]
> Calculer la dérivée d’une fonction constante et remplacer $y$ par $g$ dans le membre de droite.

#### Solution

Puisque $g(t)$ vaut 2 pour tout $t$, sa dérivée est nulle.

$$g'(t)=0$$

Dans le second membre de (E), on obtient

$$-5g(t)+10=-5\times 2+10$$

Le calcul donne zéro, comme la dérivée de $g$. **La fonction $g$ vérifie donc (E) sur $[0;+\infty[$.**

### Q2

> [!INDICATION]
> Chercher à éliminer le terme constant de l’équation. Utiliser la valeur de la solution constante.

> [!INDICATION]
> Écrire l’équation vérifiée par l’écart entre une solution quelconque et la solution constante. Reconnaître une équation de la forme $z'=az$.

#### Solution

On pose $z=y-2$. La dérivée de $y$ est $z'$ et l’on a

$$-5y+10=-5z$$

Ainsi, $y$ satisfait (E) exactement quand $z$ satisfait

$$z'=-5z$$

Les solutions de $z'=az$ sont de la forme $t\mapsto k\mathrm e^{at}$, pour $k$ réel. Avec $a=-5$, on ajoute 2 à chaque solution $z$ pour obtenir toutes les solutions de (E).

$$\boxed{f(t)=k\mathrm e^{-5t}+2}$$

> [!METHODE]
> Pour $y'=ay+b$ avec $a$ non nul, commencer par trouver une constante $c$ telle que $ac+b=0$. L’écart $z=y-c$ vérifie une équation homogène.

### Q3

> [!INDICATION]
> Substituer l’instant d’ouverture à $t$ dans l’expression générale de la vitesse. Utiliser la valeur de l’exponentielle en zéro.

#### Solution

À l’ouverture, la vitesse vaut $50\,\mathrm m\cdot\mathrm s^{-1}$. Dans la forme générale, sa valeur en unités SI est

$$v(0)=k\mathrm e^0+2$$

Comme $\mathrm e^0=1$, la condition se traduit par

$$k+2=50$$

On trouve $k=48$. La vitesse en mètres par seconde, pour $t$ exprimé en secondes, est donc donnée sur $[0;+\infty[$ par

$$\boxed{v(t)=48\mathrm e^{-5t}+2}$$

### Q4

> [!INDICATION]
> Tenir compte du coefficient $-5$ de $t$ en cherchant une primitive de l’exponentielle.

> [!INDICATION]
> Évaluer la primitive aux deux bornes. Soustraire la valeur à la borne inférieure.

#### Solution

En dérivant $\mathrm e^{-5t}$, on fait apparaître un facteur $-5$. La primitive du terme exponentiel porte donc le coefficient $-48/5$. On y ajoute la primitive du terme constant.

$$F(t)=-\frac{48}{5}\mathrm e^{-5t}+2t$$

L’intégrale sur les dix premières secondes s’évalue avec $F(10)-F(0)$.

$$D=\left[-\frac{48}{5}\mathrm e^{-5t}+2t\right]_{0}^{10}$$

$$D=20+\frac{48}{5}\bigl(1-\mathrm e^{-50}\bigr)$$

Le terme $\mathrm e^{-50}$ est suffisamment petit pour arrondir au dixième de mètre. **Le parachutiste parcourt environ $29{,}6\,\mathrm m$.**

> [!PIEGE]
> La valeur de la primitive en zéro vaut $-48/5$. Sa soustraction ajoute une distance positive à celle de 20 m correspondant au terme constant.

## Exercice 4 — Limitation de vitesse et climat (8 points)

Une diminution relative rapporte l’écart à la valeur initiale. Dans l’équation de combustion, le rapport des coefficients donne les proportions dans lesquelles les réactifs sont consommés et les produits formés.

### Vitesse et énergies

### Q1

> [!INDICATION]
> Convertir la vitesse en mètres par seconde avant de calculer l’énergie cinétique. Utiliser ensuite l’équivalence entre joules et wattheures.

#### Solution

Le calcul de l’énergie cinétique en joules utilise la masse en kilogrammes et la vitesse en mètres par seconde.

$$v=\frac{110}{3{,}6}\,\mathrm m\cdot\mathrm s^{-1}$$

Avec la masse de $1\,260\,\mathrm{kg}$, on applique

$$E_c=\frac12 mv^2$$

$$E_c\approx 5{,}88\times10^5\,\mathrm J$$

Un wattheure vaut $3{,}6\times 10^3\,\mathrm J$. On divise l’énergie exprimée en joules par ce facteur.

$$E_c\approx\frac{5{,}88\times10^5}{3{,}6\times10^3}\,\mathrm{Wh}$$

$$\boxed{E_c\approx 163\,\mathrm{Wh}}$$

### Q2

> [!INDICATION]
> Comparer les énergies cinétiques aux deux vitesses et relier cette différence à l’énergie dissipée lors d’un choc.

#### Solution

L’énergie cinétique initiale est de 228 Wh. En la comparant aux 163 Wh de Q1, on obtient

$$r_c\approx\frac{228-163}{228}$$

$$r_c\approx 29\,\%$$

Lors d’un choc qui arrête le véhicule, une partie de l’énergie cinétique est absorbée par les déformations. **À conditions comparables, rouler à 110 km/h peut limiter les dégâts.**

### Q3

> [!INDICATION]
> Repérer le sens du déplacement et celui de la force. Quel signe en résulte pour le travail ?

> [!INDICATION]
> Exprimer la norme de la force avec la vitesse en mètres par seconde. Exprimer la longueur du trajet en mètres pour obtenir le travail en joules.

#### Solution

La force est constante puisque la vitesse l’est. Elle forme un angle de $180^\circ$ avec le déplacement de longueur $\ell$. Le produit scalaire entre ces deux vecteurs donne

$$W=-kv^2\ell$$

Le trajet mesure $10^5\,\mathrm m$. On utilise la vitesse convertie en Q1.

$$W=-0{,}404\left(\frac{110}{3{,}6}\right)^2\times 10^5\,\mathrm J$$

Le calcul donne environ $-3{,}77\times10^7\,\mathrm J$. Comme un mégajoule vaut $10^6\,\mathrm J$, on a

$$\boxed{W\approx -38\,\mathrm{MJ}}$$

### Q4

> [!INDICATION]
> Prendre l’opposé du travail des frottements pour obtenir l’énergie qu’il faut fournir. Identifier la valeur initiale de cette énergie.

#### Solution

L’énergie que le moteur doit fournir pour compenser le frottement est l’opposé de son travail. Elle passe d’environ 53 MJ à 38 MJ.

$$r_E\approx\frac{53-38}{53}$$

$$\boxed{r_E\approx 28\,\%}$$

Sur une distance fixée, cette énergie est proportionnelle à $v^2$. On peut donc calculer la diminution directement avec les vitesses.

$$r_E=1-\left(\frac{110}{130}\right)^2$$

On retrouve environ 28 % pour une diminution de vitesse d’environ 15 %.

### Vitesse et émission de CO2

### Q5

> [!INDICATION]
> Sur le document 1, suivre la courbe du cinquième rapport. Pour chaque vitesse, tracer mentalement une verticale jusqu’à la courbe puis une horizontale jusqu’à l’axe des consommations.

#### Solution

Les ordonnées de la courbe du cinquième rapport donnent directement le volume consommé pour un trajet de 100 km.

- À 110 km/h, on lit environ 6,0 L.
- À 130 km/h, on lit environ 7,2 L.

$$\Delta V\approx (7{,}2-6{,}0)\,\mathrm L$$

**Le modèle donne une économie d’environ 1,2 L pour 100 km.**

### Q6

> [!INDICATION]
> Comparer les deux pourcentages. Quelles autres contributions à la consommation existent sur un trajet à vitesse constante ?

#### Solution

La consommation diminue d’environ 17 % et l’énergie consacrée à compenser la résistance de l’air baisse d’environ 28 %. **L’écart est d’environ 11 points de pourcentage.**

Le carburant fournit aussi l’énergie nécessaire pour compenser la résistance au roulement. Si cette énergie varie peu sur un même trajet, la baisse relative de l’énergie totale est plus faible que celle de l’énergie consacrée à la résistance de l’air. Une variation du rendement du moteur avec la vitesse peut aussi contribuer à l’écart entre les taux.

### Combustion de carburant et émission de CO2

### Q7

> [!INDICATION]
> Passer du volume à la masse avec la masse volumique. Passer ensuite de la masse à la quantité de matière avec la masse molaire.

#### Solution

La masse volumique $\rho$ est en grammes par litre et le volume $V$ est en litres.

$$m=\rho V$$

$$m=750\times 1{,}2\,\mathrm g$$

Le produit donne $900\,\mathrm g$. Puisque l’énoncé assimile le carburant à de l’octane, on divise la masse par la masse molaire de l’octane.

$$n_{\mathrm{C_8H_{18}}}=\frac{900}{114}\,\mathrm{mol}$$

$$\boxed{n_{\mathrm{C_8H_{18}}}\approx 7{,}9\,\mathrm{mol}}$$

### Q8

> [!INDICATION]
> Relever dans l’équation les coefficients stœchiométriques de l’octane et du dioxyde de carbone. En déduire le nombre de moles produites pour une mole consommée.

#### Solution

Le coefficient devant l’octane vaut 1 et celui devant le dioxyde de carbone vaut 8. Chaque mole d’octane consommée produit donc huit moles de dioxyde de carbone.

$$\boxed{n_{\mathrm{CO_2}}=8\,n_{\mathrm{C_8H_{18}}}}$$

Ce rapport traduit aussi la conservation du carbone. Une molécule d’octane contient huit atomes de carbone et une molécule de dioxyde de carbone en contient un.

### Q9

> [!INDICATION]
> Appliquer le rapport des coefficients de Q8 à la quantité de matière d’octane. Garder autant de chiffres que possible jusqu’au résultat final.

#### Solution

Avec $900/114$ moles d’octane, on obtient

$$n_{\mathrm{CO_2}}=8\times\frac{900}{114}\,\mathrm{mol}$$

$$\boxed{n_{\mathrm{CO_2}}\approx 63{,}2\,\mathrm{mol}}$$

### Q10

> [!INDICATION]
> Convertir la quantité de matière de dioxyde de carbone en masse. Identifier la distance pour laquelle le volume de carburant économisé a été estimé.

#### Solution

Pour 100 km, on multiplie la quantité de matière évitée en Q9 par la masse molaire.

$$m_{\mathrm{CO_2}}=n_{\mathrm{CO_2}}M(\mathrm{CO_2})$$

$$m_{\mathrm{CO_2}}\approx 63{,}2\times 44\,\mathrm g$$

Le produit vaut environ $2{,}78\times10^3\,\mathrm g$. Après conversion, **la masse évitée est d’environ 2,8 kg de dioxyde de carbone pour 100 km.**

### Q11

> [!INDICATION]
> Convertir le kilométrage annuel en nombre de trajets de 100 km.

> [!INDICATION]
> Appliquer à chacun de ces trajets le gain calculé en Q10. Convertir le total en tonnes.

#### Solution

On divise $83\times10^9$ par 100 pour obtenir le nombre de parcours de 100 km.

$$N_{100}=8{,}3\times10^8$$

Le modèle suppose les véhicules identiques et toujours à la vitesse limite. On applique l’économie de Q10 à chaque parcours.

$$M_{\text{an}}\approx 8{,}3\times10^8\times 2{,}8\,\mathrm{kg}$$

Le produit vaut environ $2{,}3\times10^9\,\mathrm{kg}$. On divise par 1 000 pour passer aux tonnes.

$$\boxed{M_{\text{an}}\approx 2{,}3\times10^6\,\mathrm t}$$

### Q12

> [!INDICATION]
> Calculer le nombre d’habitants qui produirait annuellement la masse de Q11 avec l’empreinte moyenne donnée. Chercher la tranche correspondante dans le document 2.

#### Solution

On rapporte l’économie annuelle aux 8 tonnes d’équivalent $\mathrm{CO_2}$ par habitant et par an.

$$N\approx\frac{2{,}3\times10^6}{8}$$

$$N\approx 2{,}9\times10^5\,\text{habitants}$$

Avec environ 290 000 habitants, on dépasse le seuil de 200 000 habitants fixé par le document 2. **L’économie estimée correspond à l’empreinte annuelle d’une métropole.**

## Bilan

- Pour une lecture graphique, noter les unités sur les axes. La période se mesure sur plusieurs motifs (exercice 1, Q1) et la demi-vie se lit à partir de la moitié de l’activité initiale (exercice 2, Q3–Q4).
- Revoir les fonctions réciproques du logarithme décimal et du logarithme népérien. L’exercice 1 utilise la puissance de 10 pour retrouver une intensité (Q4) et l’exponentielle pour retrouver une distance (Q6).
- S’entraîner à isoler une solution constante d’une équation différentielle, à utiliser la condition initiale et à contrôler le calcul d’une intégrale en retrouvant la fonction par dérivation (exercice 3, Q2–Q4).
- Pour extrapoler un gain par trajet (exercice 4, Q7–Q12), suivre les unités depuis les litres de carburant jusqu’aux tonnes de dioxyde de carbone. Conserver les valeurs intermédiaires avant arrondi et rapporter le gain à la bonne distance.
