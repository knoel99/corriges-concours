# Bac général Terminale — Physique-chimie (spécialité) — jour 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/86f94ca73eebed0a73f0a3b5914932218ba2067c#diff-123c01c47d184782660b3dcbf11f3c67d48f78eb48852a258b96a6a0cb5aac0a) |

## Présentation du sujet

Cette épreuve de 3 h 30 combine la lecture de données expérimentales et l’application de modèles du programme. La calculatrice est autorisée dans les conditions précisées sur le sujet. L’exercice I vaut 10 points et doit être traité par tous les candidats. Deux exercices parmi A, B et C complètent la copie, à raison de 5 points chacun. Le corrigé traite les trois options et utilise le PDF du sujet pour les lectures graphiques.

- **Exercice I — Le colorant E127.** Le dosage associe acide-base, spectre d’absorption et étalonnage. La synthèse sollicite la stœchiométrie et le rendement. La dernière partie exploite un suivi cinétique.
- **Exercice A — La physique du jonglage.** La conservation de l’énergie donne la hauteur du lancer. La deuxième loi de Newton donne les lois horaires et le temps de vol.
- **Exercice B — Refroidissement d’un fer à cheval.** Le premier principe conduit à un modèle de refroidissement exponentiel, dont on confronte la prédiction à la durée réelle.
- **Exercice C — Défibrillateur cardiaque.** Le circuit RC sert à étudier la charge et la décharge. L’annexe permet de comparer mesure et modèle.

Les identifications de fonctions, les premiers bilans d’énergie et le choix de la position de l’interrupteur demandent peu de calculs. Réserver du temps aux questions I-Q4, B-Q7 et C-Q7 pour écrire les étapes et, lorsque l’annexe est utilisée, laisser visibles les traits de construction.

## Exercice I — Le colorant E127

Le même colorant sert de fil conducteur à trois problèmes. L’espèce qui absorbe en solution, le solide isolé par synthèse et le sel dont on calcule le titre massique contiennent chacun une entité d’érythrosine par formule.

## 1. Dosage du colorant E127 dans un révélateur de plaque dentaire

**Rappels de cours.** Une forme acide prédomine au-dessous du $\mathrm{p}K_\mathrm{A}$ de son couple, et sa base conjuguée au-dessus. À longueur d’onde fixée, la loi de Beer-Lambert prévoit, dans son domaine de validité, une absorbance proportionnelle à la concentration de l’espèce absorbante.

### Q1

> [!INDICATION]
> Examiner l’environnement de chaque oxygène entouré. Pour un carbonyle, regarder aussi les deux liaisons simples portées par son carbone.

#### Solution

- Groupe A — **phénol**. Le groupe hydroxyle $-\mathrm{OH}$ est directement lié à un carbone du cycle aromatique.
- Groupe B — **cétone**. Le carbone du groupe carbonyle est lié à deux atomes de carbone.
- Groupe C — **acide carboxylique**, caractérisé par le groupe $-\mathrm{COOH}$.

> [!METHODE]
> Pour distinguer une cétone et un acide carboxylique, examiner le voisinage complet du carbone du $\mathrm{C{=}O}$. La liaison à un oxygène de groupe hydroxyle fait partie du motif carboxyle.

### Q2

> [!INDICATION]
> Placer les deux valeurs de pKₐ et le pH du révélateur sur un axe. Pour chaque couple, identifier de quel côté se situe le pH de la solution.

#### Solution

Le pH du révélateur, $7{,}0$, est supérieur aux deux $\mathrm{p}K_\mathrm{A}$, $2{,}4$ et $3{,}8$. Chacun des deux couples favorise donc sa forme basique. **L’ion $\mathrm{Ery}^{2-}$ prédomine.**

Pour quantifier la prédominance, la relation du second couple donne

$$\frac{[\mathrm{Ery}^{2-}]}{[\mathrm{HEry}^{-}]}=10^{\mathrm{pH}-\mathrm{p}K_{\mathrm{A}2}}$$

Ce rapport est d’environ $1{,}6\times10^3$. La première forme acide $\mathrm{H_2Ery}$ est encore moins abondante à ce pH.

### Q3

> [!INDICATION]
> Repérer la longueur d’onde au sommet du spectre et déterminer le domaine de couleur correspondant.

> [!INDICATION]
> Utiliser le cercle chromatique pour passer de la teinte principalement absorbée à celle que l’on observe.

#### Solution

Le spectre présente un maximum d’absorption vers $530\ \mathrm{nm}$, dans le vert. La lumière transmise prend la teinte complémentaire du vert sur le cercle chromatique. **Le révélateur apparaît rouge.**

> [!METHODE]
> Le sommet du spectre indique aussi une longueur d’onde pertinente pour un dosage. Dans la zone de proportionnalité de Beer-Lambert, travailler près du maximum d’absorption donne une plus grande variation d’absorbance pour une même variation de concentration.

### Q4

> [!INDICATION]
> Lire la concentration dans la fiole grâce à la droite d’étalonnage, puis remonter à celle du prélèvement. Quelle grandeur se conserve lors de la dilution ?

> [!INDICATION]
> Choisir un même volume de révélateur pour exprimer la masse de colorant et la masse de la solution à partir de leurs données respectives.

#### Solution

Les points de la figure 1 sont sensiblement alignés sur une droite passant par l’origine. À l’absorbance $A=0{,}484$, la droite d’étalonnage donne pour la solution diluée S

$$c_S \simeq 5{,}5\times10^{-6}\ \mathrm{mol\,L^{-1}}$$

La quantité de colorant apporté se conserve lors de la dilution. Pour le volume prélevé $V_p=0{,}5\ \mathrm{mL}$ et le volume final $V_S=2{,}0\ \mathrm{L}$, la concentration $c_{\text{rév}}$ du révélateur vaut

$$c_{\text{rév}}=\frac{V_S}{V_p}\,c_S$$

$$\boxed{c_{\text{rév}}\simeq 2{,}2\times10^{-2}\ \mathrm{mol\,L^{-1}}}$$

Dans un même volume de révélateur, la masse de colorant est proportionnelle à $c_{\text{rév}}M(\mathrm{Na_2Ery})$ et la masse de solution à $\rho$. Le titre massique $w$ vaut donc

$$w=\frac{c_{\text{rév}}M(\mathrm{Na_2Ery})}{\rho}$$

Avec $\rho=1{,}0\times10^{3}\ \mathrm{g\,L^{-1}}$ et $M(\mathrm{Na_2Ery})=880\ \mathrm{g\,mol^{-1}}$, on obtient

$$\boxed{w\simeq 1{,}9\ \%}$$

Cette valeur est proche des **$2\ \%$ annoncés** par le fabricant.

> [!METHODE]
> Pour construire la lecture, partir de l’ordonnée $A=0{,}484$, rejoindre la droite d’étalonnage horizontalement et lire $c_S$ à la verticale. Le volume final est 4 000 fois plus grand que le prélèvement, donc la concentration initiale est 4 000 fois celle de S.

> [!PIEGE]
> Le titre exprime une masse de colorant rapportée à une masse de solution. Ici, pour un litre, on divise environ $19\ \mathrm{g}$ de sel par $1{,}0\times10^3\ \mathrm{g}$ de solution, puis on exprime le rapport en pourcentage.

## 2. Synthèse de l’érythrosine à partir de la fluorescéine

La stœchiométrie fixe la quantité maximale de produit à partir des réactifs. Le rendement relie cette quantité maximale à la quantité isolée lors du protocole.

### Q5

> [!INDICATION]
> Pour chaque étape, repérer les opérations effectuées. Que changent-elles pour le produit ou que permettent-elles de savoir sur lui ?

#### Solution

- Étape 1 — **réaliser la transformation chimique** qui forme l’érythrosine.
- Étape 2 — **isoler** le solide rouge par filtration sur Büchner, puis le **purifier** par lavage pour éliminer les impuretés solubles.
- Étape 3 — **caractériser** le solide obtenu par sa température de fusion, que l’on peut comparer à une valeur de référence.

### Q6

> [!INDICATION]
> Chercher dans le protocole une action qui modifie un facteur cinétique du milieu réactionnel.

#### Solution

**Le chauffage du mélange réactionnel à $60\ ^\circ\mathrm{C}$ accélère la formation de l’érythrosine.** La température est un facteur cinétique.

### Q7

> [!INDICATION]
> Convertir les deux masses en quantités de matière. Relever le nombre de moles de chacun des réactifs consommées pour une mole de produit formée.

> [!INDICATION]
> Comparer les avancements qui épuiseraient chacun des réactifs en divisant leurs quantités initiales par les coefficients stœchiométriques.

#### Solution

L’équation de synthèse donne

$$\mathrm{H_2Flu}+4\,\mathrm{I_2}\longrightarrow\mathrm{H_2Ery}+4\,\mathrm{HI}$$

La quantité initiale de fluorescéine vaut

$$n_0(\mathrm{H_2Flu})=\frac{m(\mathrm{H_2Flu})}{M(\mathrm{H_2Flu})}$$

$$n_0(\mathrm{H_2Flu})\simeq 1{,}5\times10^{-2}\ \mathrm{mol}$$

Pour le diiode, la quantité initiale divisée par le coefficient stœchiométrique vaut

$$\frac{n_0(\mathrm{I_2})}{4}=\frac{m(\mathrm{I_2})}{4M(\mathrm{I_2})}$$

$$\frac{n_0(\mathrm{I_2})}{4}\simeq 9{,}4\times10^{-3}\ \mathrm{mol}$$

Cette seconde valeur est la plus petite. **Le diiode est le réactif limitant**, et l’avancement maximal vaut $x_{\max}=n_0(\mathrm{I_2})/4$.

> [!METHODE]
> Un avancement $x$ consomme $x$ moles de fluorescéine et $4x$ moles de diiode. Les deux quantités restantes doivent être positives ou nulles. Le plus petit des deux avancements d’épuisement fixe donc la limite.

### Q8

> [!INDICATION]
> Calculer la quantité de produit que donnerait l’avancement maximal, puis appliquer la définition du rendement.

#### Solution

Le coefficient stœchiométrique de $\mathrm{H_2Ery}$ vaut 1, donc la quantité théorique maximale de produit est $x_{\max}$. Avec le rendement $r=0{,}59$, la masse expérimentale s’écrit

$$m_{\mathrm{exp}}=r\,x_{\max}M(\mathrm{H_2Ery})$$

$$\boxed{m_{\mathrm{exp}}\simeq 4{,}6\ \mathrm{g}}$$

La masse maximale théorique, calculée avec l’avancement maximal, est d’environ $7{,}8\ \mathrm{g}$.

### Q9

> [!INDICATION]
> Déterminer la quantité de colorant que contient un flacon. Faire ensuite l’inventaire des entités d’érythrosine disponibles après la synthèse.

> [!INDICATION]
> S’appuyer sur la prédominance acide-base à pH 7 pour relier le solide de synthèse à la forme en solution.

#### Solution

À pH 7, $\mathrm{H_2Ery}$ se déprotone et donne majoritairement $\mathrm{Ery}^{2-}$. Une mole de forme acide fournit une mole d’entités d’érythrosine, tout comme une mole de $\mathrm{Na_2Ery}$ dissoute. La quantité disponible vaut

$$n_{\mathrm{disponible}}=\frac{m_{\mathrm{exp}}}{M(\mathrm{H_2Ery})}$$

$$n_{\mathrm{disponible}}\simeq 5{,}5\times10^{-3}\ \mathrm{mol}$$

La quantité requise par flacon de volume $V_{\mathrm{flacon}}$ vaut

$$n_{\mathrm{flacon}}=c_{\text{rév}}V_{\mathrm{flacon}}$$

$$n_{\mathrm{flacon}}=2{,}2\times10^{-4}\ \mathrm{mol}$$

Le quotient $n_{\mathrm{disponible}}/n_{\mathrm{flacon}}$ vaut environ 25. La synthèse permet de remplir **25 flacons de $10\ \mathrm{mL}$**.

> [!METHODE]
> La masse disponible concerne la forme acide isolée, de masse molaire $836\ \mathrm{g\,mol^{-1}}$. La grandeur commune entre le solide, le sel et le flacon est la quantité d’entités d’érythrosine. Garder les chiffres intermédiaires dans le quotient permet de vérifier qu’il y a assez de matière pour 25 flacons entiers.

## 3. Suivi cinétique de la décoloration d’une solution de colorant E127 par l’eau de Javel

Le suivi spectrophotométrique renseigne sur la concentration au cours du temps. La pente locale de la courbe renseigne sur la vitesse, et une lecture d’abscisse donne le temps de demi-réaction.

### Q10

> [!INDICATION]
> Imaginer deux tangentes à la série de points A, une au début de l’expérience et une plus tard. Relier la valeur de leur pente à la vitesse de disparition.

> [!INDICATION]
> Chercher une grandeur du milieu réactionnel dont le changement peut expliquer l’évolution observée.

#### Solution

La vitesse volumique de disparition de la forme $\mathrm{Ery}^{2-}$ s’écrit

$$v_{\mathrm{disp}}=-\frac{\mathrm{d}[\mathrm{Ery}^{2-}]}{\mathrm{d}t}$$

Sur la figure 2, les points de l’expérience A suivent une courbe décroissante dont la pente se rapproche de zéro. **La vitesse de disparition diminue au cours du temps.** La baisse de la concentration de l’érythrosine est un facteur cinétique qui explique ce ralentissement.

Juste après le mélange, le tracé A est fortement incliné. Vers la fin, il devient presque horizontal. Le signe négatif devant la dérivée traduit la disparition du réactif et permet d’exprimer une vitesse positive.

### Q11

> [!INDICATION]
> Repérer la concentration initiale et celle atteinte après une disparition complète. En déduire le niveau de concentration à reporter sur la figure.

> [!INDICATION]
> Tracer une horizontale jusqu’à la série A et lire le temps en projetant le point obtenu.

#### Solution

La figure 2 donne une concentration initiale $c_0\simeq 8{,}5\ \mu\mathrm{mol\,L^{-1}}$. Comme la forme colorée est consommée, le temps de demi-réaction correspond à

$$c(t_{1/2})=\frac{c_0}{2}$$

On trace l’horizontale de niveau $4{,}25\ \mu\mathrm{mol\,L^{-1}}$ jusqu’à la courbe A et on projette l’intersection sur l’axe des temps.

$$\boxed{t_{1/2,\mathrm{A}}\simeq 150\ \mathrm{s}}$$

Il faut environ deux minutes et demie pour consommer la moitié du colorant dans A. La même lecture donne environ $60\ \mathrm{s}$ dans B, où la décoloration est plus rapide.

> [!METHODE]
> Le temps de demi-réaction correspond à l’avancement moyen entre l’état initial et l’état final. À volume constant, la concentration du réactif décroît avec l’avancement. Comme la concentration finale du colorant est ici voisine de zéro, le niveau à reporter se situe à la moitié de la concentration initiale.

La dilution au mélange confirme le niveau initial. Les $10{,}0\ \mathrm{mL}$ de solution de colorant sont répartis dans environ $20\ \mathrm{mL}$, ce qui divise par deux la concentration de la solution ajoutée.

### Q12

> [!INDICATION]
> Comparer les deux séries de points à concentration initiale de colorant et à température identiques. Quelle grandeur le protocole a-t-il changée ?

#### Solution

À température et concentration initiale de colorant identiques, le mélange B contient deux fois plus d’ions hypochlorite par unité de volume que A. Sur la figure 2, la concentration de colorant diminue plus rapidement dans B. **Dans les conditions de l’expérience, on accélère la décoloration en retenant la solution B, plus concentrée en ions hypochlorite.**

Pour quantifier la différence, les deux mélanges ont le même volume total et proviennent de la même eau de Javel commerciale. Les $5\ \mathrm{mL}$ ajoutés dans A donnent environ $0{,}18\ \mathrm{mol\,L^{-1}}$ d’ions hypochlorite au départ. Dans B, les $10\ \mathrm{mL}$ en donnent environ $0{,}37\ \mathrm{mol\,L^{-1}}$.

## Exercice A — La physique du jonglage

En chute libre, le champ de pesanteur impose une accélération verticale constante. La projection suivant chaque axe donne les variations de la vitesse. La conservation de l’énergie mécanique relie ensuite l’état au lancer et l’état au sommet.

### Q1

> [!INDICATION]
> Lire le sens de variation de la hauteur et le signe de la vitesse sur chacune des deux portions de la phase ①.

#### Solution

Durant la phase ①, **la balle monte en ralentissant, puis redescend en accélérant** selon $Oy$. L’ordonnée croît jusqu’à son maximum, puis décroît vers zéro. La composante $v_y$ décroît pendant tout le vol. Elle est positive à la montée, nulle au sommet et négative à la descente.

Au sommet, $v_y$ est momentanément nulle. Pendant la descente, le fait que $v_y$ devienne de plus en plus négative signifie que la valeur absolue de la vitesse verticale augmente.

### Q2

> [!INDICATION]
> Suivre la balle après sa réception puis au passage par le point le plus bas. Quel changement de mouvement la main permet-elle ?

#### Solution

En phase ②, la courbe $y(t)$ passe sous zéro, atteint un minimum puis revient à zéro. **La main reçoit la balle, freine sa descente, inverse son mouvement puis la relance vers le haut.**

La tangente à la courbe des positions est horizontale au point le plus bas. La pente change alors de signe, ce qui indique que la main fait repartir la balle vers le haut.

### Q3

> [!INDICATION]
> Dresser le bilan des forces pendant le vol. Projeter ensuite la deuxième loi de Newton sur l’axe horizontal.

#### Solution

Dans le référentiel terrestre supposé galiléen, la balle en chute libre est soumise à son seul poids. La deuxième loi de Newton s’écrit

$$m\vec{a}=m\vec{g}$$

Le poids est vertical. La projection sur $Ox$ donne $a_x=0$, donc la composante horizontale de la vitesse conserve sa valeur au lancer.

$$\boxed{v_x(t)=v_{0x}}$$

Une accélération verticale est compatible avec une vitesse oblique. Durant le vol, l’action du poids modifie seulement la composante verticale de la vitesse.

### Q4

> [!INDICATION]
> Évaluer séparément les énergies potentielle et cinétique au lancer. Exprimer le carré de la norme de la vitesse à partir de ses projections.

#### Solution

Au lancer, $y(0)=0$ et l’énergie potentielle de pesanteur est nulle avec la référence choisie. L’énergie mécanique initiale se réduit donc à l’énergie cinétique.

$$\boxed{E_{\mathrm{m}0}=\frac12 m\bigl(v_{0x}^2+v_{0y}^2\bigr)}$$

Dans un repère orthonormé, $v_0^2=v_{0x}^2+v_{0y}^2$. La référence choisie pour l’énergie potentielle donne $E_{\mathrm{p}}=mgy$ à toute altitude $y$.

### Q5

> [!INDICATION]
> Identifier le bilan d’énergie à utiliser quand seul le poids agit.

> [!INDICATION]
> Exprimer l’énergie cinétique au sommet à partir des composantes de la vitesse à cet instant. Comparer les énergies au départ et au sommet.

#### Solution

Pendant la phase ①, seul le poids travaille et l’énergie mécanique se conserve. Au sommet, $v_y=0$ et la composante horizontale est toujours $v_{0x}$. L’énergie mécanique au sommet vaut

$$E_{\mathrm{m}}(H)=\frac12 mv_{0x}^2+mgH$$

En l’égalant à celle trouvée en Q4, il vient

$$mgH=\frac12 mv_{0y}^2$$

$$\boxed{H=\frac{v_{0y}^2}{2g}}$$

> [!PIEGE]
> Au sommet, la balle conserve sa vitesse horizontale. C’est le terme cinétique associé à $v_y$ qui disparaît de l’expression de l’énergie mécanique. Le terme horizontal est commun aux deux états comparés.

### Q6

> [!INDICATION]
> Lire la vitesse verticale à l’instant du départ sur la figure 2b, puis la hauteur du premier sommet sur la figure 2a.

#### Solution

Sur la figure 2b, l’ordonnée à l’origine donne $v_{0y}\simeq 4{,}0\ \mathrm{m\,s^{-1}}$. Avec $g=9{,}81\ \mathrm{m\,s^{-2}}$, la formule de Q5 donne

$$\boxed{H\simeq 0{,}82\ \mathrm{m}}$$

Le sommet de la première arche de la figure 2a est à environ **$0{,}80\ \mathrm{m}$**. Les deux valeurs sont proches à la précision des lectures graphiques.

### Q7

> [!INDICATION]
> Projeter l’accélération sur l’axe orienté vers le haut, puis chercher la primitive qui vérifie la condition initiale.

#### Solution

La projection verticale de la deuxième loi de Newton donne $a_y=-g$. La composante $v_y$ a donc pour dérivée la constante $-g$. Avec $v_y(0)=v_{0y}$, on obtient

$$\boxed{v_y(t)=v_{0y}-gt}$$

### Q8

> [!INDICATION]
> Déterminer quel coefficient de la loi de vitesse donne accès à g. Choisir deux points suffisamment éloignés sur la partie rectiligne de la courbe.

#### Solution

D’après Q7, la pente de la droite $v_y(t)$ durant la phase ① vaut $-g$. Sur la figure 2b, la vitesse verticale au départ est d’environ $4{,}0\ \mathrm{m\,s^{-1}}$. Elle s’annule vers $0{,}40\ \mathrm{s}$.

Pour ces deux points de coordonnées $(t_a,v_a)$ et $(t_b,v_b)$, on calcule

$$g=-\frac{v_b-v_a}{t_b-t_a}$$

$$\boxed{g\simeq 10\ \mathrm{m\,s^{-2}}}$$

Cette estimation graphique est proche de $9{,}81\ \mathrm{m\,s^{-2}}$.

> [!METHODE]
> L’ordonnée à l’origine de la droite renseigne sur le lancer. Pour mesurer l’accélération, relever un écart de vitesses et le diviser par la durée correspondante. Un grand écart entre les abscisses diminue l’effet d’une erreur de lecture sur la pente.

### Q9

> [!INDICATION]
> Prendre une primitive de la vitesse verticale et utiliser l’ordonnée de la balle au départ.

#### Solution

La dérivée de $y(t)$ est $v_y(t)$. En prenant la primitive de l’expression de Q7 telle que $y(0)=0$, on obtient

$$\boxed{y(t)=v_{0y}t-\frac12 gt^2}$$

La dérivée du terme quadratique redonne la contribution de la pesanteur à la vitesse. La constante d’intégration est fixée par la position initiale à l’origine du repère.

### Q10

> [!INDICATION]
> Traduire la condition de réception en une équation sur la hauteur. Repérer quelle racine correspond au retour de la balle.

> [!INDICATION]
> Réutiliser la relation donnant H pour éliminer la vitesse initiale dans la formule de durée.

#### Solution

La réception se fait à $y=0$. L’équation à résoudre s’écrit

$$t\left(v_{0y}-\frac{gt}{2}\right)=0$$

La racine nulle correspond au lancer. Le retour à la hauteur du lancer a lieu à la date positive

$$\boxed{t_{\mathrm{air}}=\frac{2v_{0y}}{g}}$$

En élevant cette expression au carré et en remplaçant $v_{0y}^2$ par $2gH$ d’après Q5, on trouve

$$t_{\mathrm{air}}^2=\frac{8H}{g}$$

$$\boxed{t_{\mathrm{air}}=\sqrt{\frac{8H}{g}}}$$

La formule obtenue utilise la même hauteur au lancer et à la réception. Si la hauteur à la réception est différente, l’équation doit être résolue pour cette nouvelle ordonnée.

### Q11

> [!INDICATION]
> Partir de la hauteur lue sur la figure des positions. Pour contrôler la durée, repérer la seconde intersection de la première arche avec l’axe des temps.

#### Solution

Avec la hauteur $H\simeq 0{,}80\ \mathrm{m}$ lue sur la figure 2a et la valeur de $g$ donnée dans l’énoncé, la formule de Q10 donne

$$\boxed{t_{\mathrm{air}}\simeq 0{,}81\ \mathrm{s}}$$

Le retour à $y=0$ à la fin de la première arche se lit vers $0{,}78\ \mathrm{s}$ sur la figure 2a. Le temps calculé est cohérent avec cette lecture.

La durée se lit à la seconde intersection de l’arche de vol avec l’axe horizontal. Le point le plus bas de la courbe appartient à la phase suivante, où la balle est déjà dans la main.

## Exercice B — Refroidissement d’un fer à cheval

Le bilan d’énergie détermine l’évolution de la température du fer. La loi de Newton de la thermique exprime la puissance échangée à partir de l’écart de température avec l’extérieur.

## 1. Chauffage du fer

**Rappel de cours.** Une masse $m$ de solide de capacité thermique massique $c$ a une capacité thermique $mc$. Dans ce modèle, sa variation d’énergie interne est le produit de cette capacité par la variation de température.

### Q1

> [!INDICATION]
> Relier la masse au volume et à la masse volumique. Vérifier l’unité du résultat avant de le réutiliser.

#### Solution

$$m_{\mathrm{Fer}}=\rho_{\mathrm{Fer}}V_{\mathrm{Fer}}$$

Avec $V_{\mathrm{Fer}}=104\ \mathrm{cm^3}$ et $\rho_{\mathrm{Fer}}=7{,}87\ \mathrm{g\,cm^{-3}}$, on obtient environ $818\ \mathrm{g}$.

$$\boxed{m_{\mathrm{Fer}}\simeq 0{,}818\ \mathrm{kg}}$$

Les unités des données donnent d’abord une masse en grammes. Le passage aux kilogrammes permet d’utiliser directement $c_{\mathrm{Fer}}$ en $\mathrm{J\,kg^{-1}\,K^{-1}}$ dans les bilans suivants.

### Q2

> [!INDICATION]
> Calculer l’écart des deux températures. Relier cet écart à la variation d’énergie du solide.

#### Solution

Pour le fer solide, de capacité thermique massique supposée constante,

$$\Delta U=m_{\mathrm{Fer}}c_{\mathrm{Fer}}(\theta_0-\theta_{\mathrm{Ext}})$$

L’écart entre $900\ ^\circ\mathrm{C}$ et $15\ ^\circ\mathrm{C}$ vaut $885\ \mathrm{K}$.

$$\boxed{\Delta U\simeq 3{,}2\times10^5\ \mathrm{J}}$$

> [!METHODE]
> Un écart de température a la même valeur numérique en degrés Celsius et en kelvins. Avec une masse en kilogrammes, la formule donne une énergie en joules. Le signe positif est cohérent avec l’élévation de température.

### Q3

> [!INDICATION]
> Imaginer le mouvement des atomes dans le solide quand sa température augmente.

#### Solution

**Les atomes du fer vibrent davantage autour de leur position d’équilibre.** Leur énergie cinétique microscopique moyenne augmente et l’énergie interne du fer croît lors du chauffage.

## 2. Refroidissement du fer — 2.1. Refroidissement à l’air libre

Le flux thermique de l’énoncé est compté positivement lorsqu’il entre dans le fer. Un fer plus chaud que l’air présente ainsi un flux reçu négatif.

### Q4

> [!INDICATION]
> Recenser les formes d’énergie échangées en considérant le fer comme système. Repérer l’hypothèse sur le martelage qu’exige le modèle donné.

> [!INDICATION]
> Sur un intervalle court, exprimer le transfert thermique à l’aide du flux et faire apparaître le taux de variation de la température dans le bilan.

#### Solution

En négligeant la variation d’énergie mécanique macroscopique du fer entre les deux instants, le premier principe s’écrit avec le travail $W$ et le transfert thermique $Q$ reçus

$$\Delta U=W+Q$$

L’équation proposée suppose négligeable l’apport d’énergie du martelage dans ce bilan. Sur le court intervalle $\Delta t$, le flux thermique est évalué à l’instant $t$.

$$Q\simeq h_{\mathrm{air}}S\bigl(\theta_{\mathrm{Ext}}-\theta(t)\bigr)\Delta t$$

La variation d’énergie interne vaut

$$\Delta U=m_{\mathrm{Fer}}c_{\mathrm{Fer}}\bigl(\theta(t+\Delta t)-\theta(t)\bigr)$$

En divisant le bilan par $\Delta t$ puis en passant à la limite, on trouve

$$m_{\mathrm{Fer}}c_{\mathrm{Fer}}\frac{\mathrm{d}\theta}{\mathrm{d}t}=h_{\mathrm{air}}S(\theta_{\mathrm{Ext}}-\theta)$$

On obtient la forme demandée

$$\boxed{\frac{\mathrm{d}\theta}{\mathrm{d}t}+\frac{\theta}{\tau}=\frac{\theta_{\mathrm{Ext}}}{\tau}}$$

$$\boxed{\tau=\frac{m_{\mathrm{Fer}}c_{\mathrm{Fer}}}{h_{\mathrm{air}}S}}$$

La surface vaut $2{,}93\times10^{-2}\ \mathrm{m^2}$, ce qui donne $\tau\simeq 880\ \mathrm{s}$.

> [!METHODE]
> Vérifier le signe du membre de droite du bilan. Tant que $\theta$ est supérieure à $\theta_{\mathrm{Ext}}$, il est négatif et la température décroît. Le rapport de $m_{\mathrm{Fer}}c_{\mathrm{Fer}}$, en $\mathrm{J\,K^{-1}}$, à $h_{\mathrm{air}}S$, en $\mathrm{W\,K^{-1}}$, a bien l’unité d’un temps.

### Q5

> [!INDICATION]
> Dériver l’exponentielle en gardant le facteur issu de la dérivation de son exposant. Remplacer ensuite les deux termes de gauche de l’équation.

#### Solution

Pour la fonction proposée, la dérivée vaut

$$\frac{\mathrm{d}\theta}{\mathrm{d}t}=-\frac{\theta_0-\theta_{\mathrm{Ext}}}{\tau}\,\mathrm{e}^{-t/\tau}$$

Le terme exponentiel de $\theta(t)/\tau$ compense exactement celui de la dérivée.

$$\frac{\mathrm{d}\theta}{\mathrm{d}t}+\frac{\theta(t)}{\tau}=\frac{\theta_{\mathrm{Ext}}}{\tau}$$

De plus, **la condition initiale $\theta(0)=\theta_0$ est vérifiée**.

On peut aussi travailler avec l’écart de température $\theta(t)-\theta_{\mathrm{Ext}}$. Cet écart décroît exponentiellement et tend vers zéro, ce qui permet de retrouver la limite de la température du fer.

### Q6

> [!INDICATION]
> Additionner les deux durées qui précèdent le premier contact avec le sabot. Utiliser les paramètres du modèle de refroidissement à l’air.

#### Solution

Il s’écoule environ $120\ \mathrm{s}$ entre la sortie de la forge et la première pose sur le sabot. On applique la solution du modèle dans l’air

$$\theta(t)=\theta_{\mathrm{Ext}}+(\theta_0-\theta_{\mathrm{Ext}})\,\mathrm{e}^{-t/\tau}$$

$$\boxed{\theta(120\ \mathrm{s})\simeq 7{,}9\times10^{2}\ ^\circ\mathrm{C}}$$

Le fer reste très chaud, ce qui explique qu’il marque la corne du sabot.

Dans le modèle, $120\ \mathrm{s}$ ne représente qu’environ $0{,}14\tau$. L’écart à la température ambiante a donc encore presque neuf dixièmes de sa valeur de départ lors de cette pose.

## 2.2. Refroidissement dans l’eau avant la pose

Le modèle conserve la forme exponentielle. Le coefficient d’échange et la température de départ prennent les valeurs propres à l’immersion.

### Q7

> [!INDICATION]
> Reprendre le modèle avec les conditions initiales à l’instant de l’immersion. Calculer la constante de temps avec le coefficient de transfert adapté.

> [!INDICATION]
> Isoler l’exponentielle grâce aux écarts à la température de l’eau. Appliquer ensuite le logarithme.

#### Solution

On prend l’instant de l’immersion comme origine des temps. Le fer est alors à $\theta_i=600\ ^\circ\mathrm{C}$ et l’eau reste à $\theta_{\mathrm{eau}}=15\ ^\circ\mathrm{C}$. Avec le coefficient de transfert dans l’eau,

$$\tau_{\mathrm{eau}}=\frac{m_{\mathrm{Fer}}c_{\mathrm{Fer}}}{h_{\mathrm{eau}}S}$$

$$\tau_{\mathrm{eau}}\simeq 34\ \mathrm{s}$$

La condition à atteindre est

$$\theta_{\mathrm{finale}}-\theta_{\mathrm{eau}}=(\theta_i-\theta_{\mathrm{eau}})\,\mathrm{e}^{-t/\tau_{\mathrm{eau}}}$$

Le logarithme donne la durée recherchée.

$$t=\tau_{\mathrm{eau}}\ln\!\left(\frac{\theta_i-\theta_{\mathrm{eau}}}{\theta_{\mathrm{finale}}-\theta_{\mathrm{eau}}}\right)$$

Pour $\theta_{\mathrm{finale}}=40\ ^\circ\mathrm{C}$, on obtient

$$\boxed{t\simeq 1{,}1\times10^{2}\ \mathrm{s}}$$

> [!METHODE]
> Le rapport dans le logarithme compare l’écart initial à l’eau, $585\ \mathrm{K}$, et l’écart final, $25\ \mathrm{K}$. Il est sans unité et supérieur à 1, ce qui donne une durée positive. La forte hausse du coefficient d’échange par rapport à l’air réduit la constante de temps.

### Q8

> [!INDICATION]
> Comparer les deux temps pour un même refroidissement. Identifier une hypothèse du modèle qui pourrait expliquer le sens de l’écart.

#### Solution

**Le modèle prévoit une durée d’environ $110\ \mathrm{s}$, soit plus de cinq fois la durée observée de $20\ \mathrm{s}$.** L’hypothèse d’un coefficient de transfert thermique constant peut expliquer une partie de l’écart. Les conditions d’échange à la surface du fer peuvent évoluer pendant l’immersion.

En évaluant l’expression de Q7 après $20\ \mathrm{s}$, on trouve encore une température d’environ $340\ ^\circ\mathrm{C}$ dans le modèle, pour une cible de $40\ ^\circ\mathrm{C}$. Un échange thermique plus intense que celui décrit par le coefficient retenu réduirait la durée calculée.

## Exercice C — Défibrillateur cardiaque

**Rappel de cours.** Dans un circuit RC, le produit de la résistance de la maille et de la capacité fixe la constante de temps. En charge, la tension du condensateur tend vers celle du générateur. En décharge à travers la résistance seule, elle tend vers zéro.

### Q1

> [!INDICATION]
> Suivre les connexions de l’interrupteur. Chercher la position dans laquelle le générateur peut fournir un courant au condensateur.

#### Solution

**L’interrupteur doit être en position 1.** Cette position ferme la maille de charge contenant le générateur, la résistance $r$ et le condensateur.

### Q2

> [!INDICATION]
> Écrire la loi des mailles avec les flèches de tension de la figure. Exprimer ensuite le courant à partir de la charge du condensateur.

#### Solution

Dans la maille de charge, la loi des mailles donne

$$E=u_r+u_C$$

Le conducteur ohmique vérifie $u_r=ri$. Avec les conventions de la figure, $i=\mathrm{d}q/\mathrm{d}t$ et la charge de l’armature positive vaut $q=Cu_C$. On obtient

$$\boxed{rC\,\frac{\mathrm{d}u_C}{\mathrm{d}t}+u_C(t)=E}$$

### Q3

> [!INDICATION]
> Dériver la fonction proposée et la remplacer dans l’équation. Pour quelle valeur de la constante les deux termes exponentiels se compensent-ils ?

#### Solution

La fonction proposée $u_C(t)=E(1-\mathrm{e}^{-t/\tau_{\mathrm{charge}}})$ vérifie $u_C(0)=0$. Sa dérivée est

$$\frac{\mathrm{d}u_C}{\mathrm{d}t}=\frac{E}{\tau_{\mathrm{charge}}}\,\mathrm{e}^{-t/\tau_{\mathrm{charge}}}$$

Dans le membre gauche de l’équation de Q2, les termes en exponentielle s’annulent lorsque

$$\boxed{\tau_{\mathrm{charge}}=rC}$$

Il reste alors $E$, comme attendu. Le produit d’une résistance en ohms et d’une capacité en farads s’exprime en **secondes**.

Le même résultat se vérifie par les unités. L’ohm vaut un volt par ampère et le farad un coulomb par volt. Leur produit vaut un coulomb par ampère, soit une seconde.

### Q4

> [!INDICATION]
> Calculer la tension à l’instant initial et sa limite aux temps longs. Examiner aussi comment varie la pente.

#### Solution

La courbe est croissante et s’aplatit progressivement. Elle part de **$u_C(0)=0$** et admet pour asymptote horizontale **$u_C=E$**.

```text
u_C
 ^
E| - - - - - - - - - - - - - - - -
 |                . . . . . . . .
 |          . . .
 |       .
 |     .
 |   .
 | .
0+--------------------------------> t
```

Pour placer un point intermédiaire sur le tracé, utiliser la valeur $\mathrm{e}^{-1}$ de l’exponentielle à $t=\tau_{\mathrm{charge}}$. La tension a alors atteint environ $63\ \%$ de $E$.

### Q5

> [!INDICATION]
> Exprimer la fraction de la tension finale atteinte à la date demandée. Remplacer cette date avant de faire l’application numérique.

#### Solution

En évaluant la solution à $t_1=5\tau_{\mathrm{charge}}$, on obtient

$$\frac{u_C(t_1)}{E}=1-\mathrm{e}^{-5}$$

$$\boxed{\frac{u_C(t_1)}{E}\simeq 99{,}3\ \%}$$

Le condensateur a atteint environ $99\ \%$ de sa tension finale.

> [!METHODE]
> La différence relative entre la tension finale et la tension à un instant donné décroît comme l’exponentielle. À cinq constantes de temps, elle est tombée à environ $0{,}7\ \%$. Cette convention fournit un critère pratique de fin de charge.

### Q6

> [!INDICATION]
> Repérer le passage entre le palier et la portion descendante. Reporter cette transition sur l’axe des temps.

#### Solution

Sur l’annexe, le basculement correspond à la fin du palier proche de $6\ \mathrm{V}$, au départ de la décroissance. La projection sur l’axe des temps donne

$$\boxed{t_2\simeq 0{,}025\ \mathrm{s}}$$

Le dernier point du palier et le premier point en baisse encadrent la commutation, entre environ $0{,}024\ \mathrm{s}$ et $0{,}026\ \mathrm{s}$. On peut tracer une verticale dans cette zone et inscrire $t_2$ sous l’axe.

### Q7

> [!INDICATION]
> À partir de la tension au basculement, trouver le niveau atteint après une constante de temps d’une décharge exponentielle.

> [!INDICATION]
> Lire l’abscisse du passage à ce niveau et mesurer la durée écoulée depuis le basculement. Comparer au produit de la résistance et de la capacité du montage.

#### Solution

Au basculement, la tension $U_2$ est d’environ $6\ \mathrm{V}$. Une constante de temps plus tard, elle vaut $U_2/\mathrm{e}$, soit environ $2{,}2\ \mathrm{V}$. Sur l’annexe, on trace l’horizontale de cette ordonnée et on projette son intersection avec la partie décroissante sur l’axe des temps. On lit $t_*\simeq 0{,}040\ \mathrm{s}$.

$$\tau_{\mathrm{graph}}=t_*-t_2$$

$$\boxed{\tau_{\mathrm{graph}}\simeq 0{,}015\ \mathrm{s}}$$

La valeur théorique $\tau_{\text{décharge}}=RC$ donne $0{,}015\ \mathrm{s}$ pour $R=10\ \mathrm{k}\Omega$ et $C=1{,}5\ \mu\mathrm{F}$. Les valeurs sont en accord à la précision de la lecture graphique.

Le niveau $U_2/\mathrm{e}$ vient de l’expression de la décharge, écrite avec l’origine de temps au basculement.

$$u_C(t)=U_2\,\mathrm{e}^{-(t-t_2)/(RC)}$$

> [!METHODE]
> Faire apparaître sur l’annexe la verticale en $t_2$, l’horizontale à $U_2/\mathrm{e}$, puis une seconde verticale depuis l’intersection avec la courbe. Une double flèche entre les deux verticales matérialise la durée cherchée. On peut aussi tracer la tangente à la courbe au début de la décharge, dont l’intersection avec l’axe des temps se trouve à une constante de temps après $t_2$.

### Q8

> [!INDICATION]
> Choisir un seuil relatif qui rende la tension résiduelle très faible. S’appuyer sur la même convention de durée que lors de la charge.

> [!INDICATION]
> Calculer la durée correspondante pour les deux valeurs extrêmes de résistance du cadre d’étude.

#### Solution

Après cinq constantes de temps de décharge, il reste une fraction $\mathrm{e}^{-5}$ de la tension initiale, soit environ $0{,}7\ \%$. La durée de décharge quasi totale dans le modèle est donc

$$t_{\text{décharge}}\simeq 5RC$$

Pour $C=170\ \mu\mathrm{F}$, les résistances extrêmes $50\ \Omega$ et $150\ \Omega$ donnent des durées d’environ **$0{,}043\ \mathrm{s}$ à $0{,}13\ \mathrm{s}$**. Elles sont inférieures à la borne de $4\ \mathrm{s}$ annoncée dans la notice.

L’intervalle de résistances produit un intervalle de durées, car le temps est proportionnel à $R$ pour une capacité fixée. La tension annoncée fixe le niveau initial. Elle s’élimine lorsqu’on exprime le seuil de fin de décharge en fraction de ce niveau.

## Bilan

- **Dosage et synthèse.** Lire d’abord la concentration de la solution analysée. Pour revenir au produit commercial, écrire la conservation de la quantité de soluté lors de la dilution. Pour une synthèse, comparer les quantités initiales divisées par leurs coefficients stœchiométriques, puis appliquer le rendement à la quantité maximale de produit.
- **Cinétique.** Sur un graphe de concentration en fonction du temps, une tangente donne une vitesse et une horizontale au bon niveau donne un temps de demi-réaction. Se servir de l’état final pour déterminer ce niveau.
- **Mouvement en chute libre.** Fixer l’origine des temps et l’axe vertical. Au sommet, seule la vitesse verticale s’annule. Pour trouver la durée du vol, imposer à la position calculée la hauteur de réception.
- **Refroidissement.** Définir le système et le signe des échanges avant d’appliquer le premier principe. Dans le modèle de Newton, l’écart à la température extérieure décroît avec le temps. Une nouvelle phase d’échange demande de réévaluer sa constante de temps et sa condition initiale.
- **Circuit RC.** Identifier la résistance de la maille fermée, puis repérer l’instant où le régime étudié commence. Une constante de temps est une durée mesurée à partir de cet instant. La lecture à une fraction de la tension initiale en décharge se transpose à d’autres expériences de décroissance exponentielle.
