# Bac technologique STI2D — Polynésie, ITEC, 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f7139f067b26de304f61e0b6d8199c5c50722b87#diff-1d5af9c6952b38c595864bf58d6501cff537e4d3b7a48c4b3e8ed8183a441936) |

## Présentation du sujet

À Mons-en-Barœul, l’école maternelle Charles de Gaulle doit réduire ses dépenses d’énergie et rendre son réfectoire accessible en fauteuil. L’épreuve dure **4 h**. La calculatrice est autorisée en mode examen ou sans mémoire. Les deux parties sont obligatoires et indépendantes.

Pour s’entraîner, on peut répartir le temps ainsi.

- **Isolation (1 h 20, Q1.1 à Q1.9).** Lire les exigences, compléter les DR1 et DR2 et confronter deux modèles thermiques.
- **Éclairage (1 h 10, Q1.10 à Q1.17).** Dimensionner l’installation, exploiter les courbes isolux et établir le coût d’usage.
- **Accessibilité (40 min, QA.1 à QA.6).** Choisir l’élévateur et exploiter un chronogramme de vitesse.
- **Transmission (50 min, QB.1 à QB.11).** Relier rotation, translation, puissance et couple.

La partie commune vaut 12 points pour 2 h 30 et la partie spécifique ITEC 8 points pour 1 h 30. Les calculs de Q1.4, QB.4 et QB.5 sont directs. Réserver plus de temps à Q1.7 et Q1.13 pour comparer les simulations.

Garder les valeurs non arrondies pour la suite des calculs et rendre les deux documents réponses avec la copie.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

Dans chaque étude, un calcul simplifié puis une simulation permettent de confronter les choix de rénovation aux exigences du DT1.

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

**Rappel de cours.** La conduction transfère de la chaleur à travers les matériaux. Pour une paroi plane de surface $A$ en régime permanent, la puissance thermique perdue lorsque l’intérieur est plus chaud que l’extérieur s’écrit

$$\dot Q=\frac{A\,(T_{\mathrm{int}}-T_{\mathrm{ext}})}{R_{\mathrm{therm}}}.$$

À surface et écart de température identiques, une résistance thermique surfacique plus grande réduit les pertes. Le coefficient de transmission d’une paroi est l’inverse de sa résistance.

### Q1.1

> [!INDICATION]
> Relever dans le DT1 ce qui changera pour le bâtiment, pour les élèves et pour le budget de la commune.

#### Solution

- **Environnement.** L’isolation des parois limite les déperditions et réduit les besoins en énergie pour le chauffage.
- **Société.** L’aménagement du cheminement vers le réfectoire permet aux élèves à mobilité réduite d’y accéder.
- **Économie.** La baisse des consommations doit alléger les dépenses d’énergie de la commune.

**Les trois dimensions sont donc présentes.** Le DT1 fixe notamment un objectif de réduction de 30 à 50 % de la facture de l’école.

> [!METHODE]
> Une même action peut avoir plusieurs effets. Exprimer la baisse du chauffage en kWh pour les économies d’énergie et en euros pour le budget de l’école.

### Q1.2

> [!INDICATION]
> Suivre le DT2 depuis la case correspondant à la nature du chantier. À chaque embranchement, chercher la donnée pertinente dans le DT1.

#### Solution

L’école existe déjà. La branche « Existant » du DT2 impose trois tests. D’après le DT1, la construction est postérieure à 1948, la surface de 1 500 m² dépasse 1 000 m² et le coût des travaux thermiques dépasse 25 % de la valeur du bâti.

Cette branche aboutit à la **RT globale de l’existant, arrêté du 13 juin 2008**. Elle conduit à étudier la performance d’ensemble du bâtiment.

> [!PIEGE]
> L’intitulé du DT5 mentionne la RT 2012. Pour identifier le régime applicable à l’opération, c’est le cheminement du DT2 qui fait foi dans l’exercice.

### Q1.3

> [!INDICATION]
> Distinguer dans le DT3 les besoins du bâtiment, ses consommations et le confort en été. Repérer aussi ce qui est demandé à chaque équipement.

> [!INDICATION]
> Dans le DT4, comparer chaque projet successivement à l’état initial et à sa propre référence. Une économie importante suffit-elle pour satisfaire les deux comparaisons ?

#### Solution

Le DT3 présente trois exigences principales, complétées par des garde-fous.

- **Conception du bâti.** Le besoin bioclimatique $B_{\mathrm{bio}}$ traduit les besoins de chauffage, de refroidissement et d’éclairage associés à la conception du bâtiment. Il doit rester sous sa référence d’après le DT2. Le DT4 contrôle l’isolation par le coefficient $U_{\text{bât}}$, à comparer à son maximum.
- **Énergie primaire.** La consommation $C_{\mathrm{ep}}$ cumule chauffage, refroidissement, eau chaude sanitaire, ventilation, éclairage et auxiliaires. La baisse par rapport à l’état initial doit atteindre au moins 30 % et la consommation du projet doit être inférieure à celle de référence.
- **Confort d’été.** La température opérative maximale $T_{\mathrm{ic}}$ en période d’occupation un jour chaud doit rester inférieure à la référence.
- **Garde-fous.** Les composants tels que l’isolation, la ventilation et le chauffage doivent satisfaire des performances minimales.

Une baisse minimale de 30 % fixe le plafond suivant pour la consommation du projet.

$$C_{\mathrm{seuil}}=(1-0{,}30)\,C_{\mathrm{ep,initiale}}$$

$$C_{\mathrm{seuil}}=0{,}70\times253{,}687\,\mathrm{kWh_{ep}/m^2}$$

$$C_{\mathrm{seuil}}\approx177{,}58\,\mathrm{kWh_{ep}/m^2}.$$

```text
Contrôle du DT4                          Scénario 1  Scénario 2
U du bâti en W/(m²·K), maximum 0,934          0,576       0,576
Baisse de la consommation totale            32,58 %     60,81 %
Projet en kWh d’énergie primaire par m²      171,04       99,43
Référence dans la même unité                 144,26      133,47
Confort d’été                              Conforme    Conforme
Garde-fous                                Conformes   Conformes
```

Les deux scénarios passent sous le plafond de 177,58. Le premier dépasse les 144,26 de sa référence. Le second respecte sa limite de 133,47. **On retient donc le scénario 2**, qui valide tous les contrôles. Aux travaux sur les murs, la toiture et les menuiseries, il ajoute une ventilation mécanique contrôlée double flux et le remplacement de l’éclairage.

> [!METHODE]
> Pour retrouver une baisse en pourcentage, diviser l’économie par la consommation initiale, puis multiplier par 100.

### Q1.4

> [!INDICATION]
> À épaisseur égale, quel matériau freine le mieux le transfert thermique ? Vérifier le sens du quotient à l’aide des unités de la conductivité et de la résistance.

#### Solution

La conductivité $\lambda$ mesure l’aptitude d’un matériau à transmettre la chaleur. La résistance d’une couche augmente avec son épaisseur $e$ et diminue quand sa conductivité augmente.

$$R=\frac{e}{\lambda}$$

Les épaisseurs sont déjà en mètres. Diviser des mètres par des W/(m·K) donne bien des m²·K/W. Par exemple, pour la mousse rigide, on divise 0,14 par 0,022.

```text
Composant du DR1          e (m)  λ (W/(m·K))  R (m²·K/W)
Surface intérieure            —            —        0,13
Béton plein armé           0,20          2,3        0,09
Polystyrène expansé        0,05         0,05        1,00
Panneau en mousse rigide   0,14        0,022        6,36
Lame d’air                 0,02            —      exclue
Vêture en brique           0,10            —      exclue
Surface extérieure            —            —        0,04
```

La note du DR1 exclut la lame d’air et la vêture en brique du fait de la circulation d’air.

> [!PIEGE]
> Les résistances superficielles $R_i$ et $R_e$ sont déjà fournies. Il n’y a ni épaisseur ni conductivité à chercher pour ces deux échanges avec l’air.

### Q1.5

> [!INDICATION]
> Parcourir la paroi depuis l’air de la classe jusqu’à l’air extérieur. Quelles résistances le flux thermique rencontre-t-il successivement ?

> [!INDICATION]
> Croiser dans le DT5 la ligne du bon type de paroi et la colonne du bon type de travaux.

#### Solution

Les résistances sont en série, car la chaleur traverse successivement chaque couche de même surface. La résistance totale du mur inclut les deux résistances superficielles.

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\mathrm{panneau}}+R_e$$

$$R_{\mathrm{therm}}=\left(0{,}13+\frac{0{,}20}{2{,}3}+\frac{0{,}05}{0{,}05}+\frac{0{,}14}{0{,}022}+0{,}04\right)\,\mathrm{m^2\cdot K/W}$$

$$\boxed{R_{\mathrm{therm}}\approx7{,}62\,\mathrm{m^2\cdot K/W}}$$

Reporter ce résultat au bas du DR1. **Le mur dépasse le minimum de 2,3 m²·K/W** donné au DT5 pour la rénovation.

> [!METHODE]
> Sans le panneau, on trouve environ 1,26 m²·K/W. La différence avec le total rénové doit correspondre aux 6,36 m²·K/W du panneau.

### Q1.6

> [!INDICATION]
> Repérer le capteur de température, la consigne et le générateur du signal qui varie au cours de la journée. Suivre le fil qui transporte la mesure jusqu’au comparateur.

> [!INDICATION]
> Un réglage défini dans un composant et une grandeur qui circule entre deux composants se classent différemment dans le DR2.

#### Solution

- **B, en haut à gauche.** Le régulateur compare la mesure à la consigne et commande le chauffage.
- **C, en haut à droite.** Le bloc représente la capacité thermique de l’air de la classe et la mesure de sa température.
- **A, en bas à droite.** La température extérieure variable intervient dans les déperditions à travers la paroi.

Le bloc C renvoie la température mesurée au régulateur B.

```text
Paramètre du DR2                         Type de variable
Conductivité thermique de la paroi       Interne
Épaisseur de la paroi                    Interne
Variations de la température extérieure  Externe
Variations de la température intérieure  Externe
```

**La distinction interne/externe se fait ici à l’échelle du composant.** La conductivité et l’épaisseur se règlent dans le bloc de paroi. La température extérieure est une entrée du modèle. La température intérieure, calculée à partir du bilan thermique, est une sortie mesurée et communiquée au régulateur.

> [!PIEGE]
> Le mot « intérieure » situe l’air dans la classe. Il ne dit rien sur la manière dont le signal de température est échangé entre les blocs.

### Q1.7

> [!INDICATION]
> Sur chacune des deux courbes du DT6, comparer d’abord les phases de refroidissement, puis compter les créneaux du signal de commande sur la même durée.

> [!INDICATION]
> Pour le second rapport, sélectionner dans le DT4 la colonne correspondant à l’usage étudié. Vérifier que les deux rapports sont construits dans le même sens.

#### Solution

**Lecture du DT6.** Entre deux remises en chauffe, la température de la salle passe d’environ 20 à 18 °C. Après rénovation, la courbe descend moins vite. Le premier redémarrage survient vers 20 000 s, alors qu’il intervenait vers 1 500 s avant les travaux. Les deux simulations couvrent 12 h avec la même évolution de température extérieure.

**Durées de marche.** Pour $n$ impulsions de durée moyenne $\tau$, la durée cumulée vaut $t=n\tau$. Le DT6 indique 305 s par impulsion.

```text
État   Impulsions  Durée moyenne  Durée cumulée
Avant          23          305 s        7 015 s
Après           5          305 s        1 525 s
```

$$R_t=\frac{t_{\mathrm{avant}}}{t_{\text{après}}}$$

$$R_t=\frac{7\,015}{1\,525}$$

$$\boxed{R_t=4{,}6}$$

À puissance constante, l’énergie délivrée est proportionnelle à la durée de chauffe. La fraction de temps restante est l’inverse de $R_t$. On en déduit la part économisée.

$$g_t=1-\frac{1}{R_t}$$

$$g_t\approx78{,}3\,\%$$

**Consommation de chauffage.** Pour le scénario 2, la colonne « Chauffage » du DT4 donne 188,176 puis 53,841 kWh d’énergie primaire par m². Les surfaces sont identiques avant et après travaux.

$$R_c=\frac{E_{\mathrm{chauffage,avant}}}{E_{\text{chauffage,après}}}$$

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\approx3{,}50}$$

La même conversion donne ici une économie de **71,4 %** sur le poste chauffage.

**Origine de l’écart.** La simulation de la classe limite les déperditions aux murs extérieurs et fait varier la température extérieure entre 6,5 et 14,5 °C sur une demi-journée. Elle néglige notamment le plancher, la toiture et les fenêtres. Les pertes résiduelles par ces voies réduisent le gain relatif. L’étude du bâtiment tient aussi compte de la ventilation, de l’occupation et du climat local.

> [!PIEGE]
> Dans le DT4, la colonne « Total » sert en Q1.3 et la colonne « Chauffage » en Q1.7.

### Q1.8

> [!INDICATION]
> Chercher d’abord le critère du DT1 qui peut éliminer un panneau à lui seul. Pour les autres critères, vérifier ce que représente une unité fonctionnelle du DT7.

> [!INDICATION]
> À épaisseur égale, écrire le quotient de deux résistances en fonction des deux conductivités et simplifier.

#### Solution

Le DT1 autorise une surcharge de 10 kg/m² au maximum. Le DT7 compare les impacts pour la même unité fonctionnelle, soit 1 m² de paroi verticale pendant 50 ans avec les performances prescrites.

```text
Panneau                         Laine de roche  Mousse rigide
Parements                                Acier      Aluminium
Masse en kg/m²                            19,5           4,48
Climat en kg éq. CO₂ par m²               47,7           6,99
Conductivité en W/(m·K)                  0,043          0,022
```

**Seule la mousse rigide à parements en aluminium respecte la surcharge maximale.** Avec 4,48 kg/m², elle laisse une marge de 5,52 kg/m². Le panneau à âme en laine de roche pèse 9,5 kg/m² de trop.

Le quotient des impacts sur le changement climatique vaut

$$k_{\mathrm{climat}}=\frac{I_{\mathrm{laine}}}{I_{\mathrm{mousse}}}$$

$$k_{\mathrm{climat}}=\frac{47{,}7}{6{,}99}$$

$$\boxed{k_{\mathrm{climat}}\approx6{,}82}$$

L’impact climatique de la mousse est 6,8 fois plus faible. À épaisseur égale, on obtient aussi

$$\frac{R_{\mathrm{mousse}}}{R_{\mathrm{laine}}}=\frac{e/\lambda_{\mathrm{mousse}}}{e/\lambda_{\mathrm{laine}}}$$

$$\frac{R_{\mathrm{mousse}}}{R_{\mathrm{laine}}}=\frac{0{,}043}{0{,}022}$$

$$\boxed{\frac{R_{\mathrm{mousse}}}{R_{\mathrm{laine}}}\approx1{,}95}$$

La résistance est pratiquement doublée. **Les critères climatique et thermique confirment le choix.**

> [!METHODE]
> Limiter la conclusion d’une analyse de cycle de vie aux indicateurs effectivement comparés. Le DT7 indique par exemple davantage de déchets dangereux pour la mousse.

### Q1.9

> [!INDICATION]
> Relier chaque choix constructif à une exigence et à un résultat chiffré. Vérifier ce qu’il faudrait connaître pour passer d’un gain énergétique à un gain financier.

#### Solution

Les 14 cm de mousse rigide ajoutés du côté extérieur portent la résistance du mur de 1,26 à 7,62 m²·K/W environ. À écart de température et surface identiques, le rapport des puissances perdues par ce mur vaut

$$\frac{\dot Q_{\text{après}}}{\dot Q_{\mathrm{avant}}}=\frac{R_{\mathrm{avant}}}{R_{\text{après}}}$$

$$\frac{\dot Q_{\text{après}}}{\dot Q_{\mathrm{avant}}}\approx0{,}165.$$

La perte de chaleur à travers ce mur baisse de 83,5 % environ, d’où le refroidissement plus lent de la classe. Le panneau respecte la limite de masse et présente le plus faible impact climatique des deux solutions.

**L’ITE proposée est cohérente avec le cahier des charges et la démarche de développement durable.** Dans la simulation, la température de la classe reste dans la même plage de 18 à 20 °C après les travaux, avec moins de remises en chauffe. Les économies de chauffage contribuent à l’objectif de baisse de 30 à 50 % de la facture. La réduction de 60,81 % calculée par le DT4 concerne l’énergie primaire de l’ensemble du scénario 2. Pour chiffrer la rentabilité de l’ITE seule, il faudrait isoler son effet sur le bâtiment complet, puis disposer des tarifs et du coût des travaux.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie LED est-il nécessaire ?

**Rappel de cours.** Le flux lumineux $\Phi$, en lumens, quantifie la lumière émise. L’éclairement $E$, en lux, décrit la lumière reçue par unité de surface. Un lux correspond à un lumen par mètre carré. L’efficacité lumineuse, en lumens par watt, rapporte le flux émis à la puissance électrique absorbée.

### Q1.10

> [!INDICATION]
> Sur le DT8, identifier ce que représentent le coût à l’année zéro, la pente de chaque courbe et les hausses entourées. Comparer les courbes à une date commune.

#### Solution

Le coût global cumule l’achat, l’électricité consommée et les remplacements. La LED est plus chère à l’achat. Sa courbe progresse ensuite plus lentement et ne présente aucun rachat pendant les dix années représentées.

- **Halogène.** Un rachat environ tous les deux ans porte le coût cumulé à près de 78 € à dix ans.
- **Fluocompacte.** Le premier rachat intervient vers six ans. À dix ans, le coût atteint environ 25 €.
- **LED.** Sans remplacement sur la période, elle revient à environ 20 € à dix ans.

**La LED présente la plus longue durée d’usage sans remplacement et le coût le plus faible à dix ans.**

> [!PIEGE]
> Le DT8 compare des lampes types, dont une LED de 6 W. La puissance à utiliser pour la salle de jeux est celle du luminaire du DT9.

### Q1.11

> [!INDICATION]
> Distinguer la rubrique « Angle d’ouverture du faisceau de lumière » des autres caractéristiques optiques du DT9. Repérer aussi le flux initial dans les performances.

> [!INDICATION]
> Vérifier le mode angulaire de la calculatrice et identifier l’angle qui intervient dans le cosinus de la formule fournie.

#### Solution

Sur la fiche Philips CoreLine Downlight DN140B, le flux lumineux initial vaut **2 200 lm**. L’angle d’ouverture demandé est de **120°**. La ligne « Faisceau du luminaire » indique séparément 90°. La distance du plafond au plan d’activité est de 2,8 m.

Dans le modèle proposé par le sujet, l’éclairement est donné par

$$E=\frac{\Phi\cos(\alpha/2)}{d^2}.$$

Le demi-angle vaut 60°, son cosinus vaut 0,5 et la distance au carré vaut 7,84 m². Ainsi,

$$E=\frac{2\,200\times0{,}5}{2{,}8^2}\,\mathrm{lx}$$

$$\boxed{E\approx140{,}3\,\mathrm{lx}}.$$

> [!METHODE]
> Conserver la valeur non arrondie en mémoire. Dans ce modèle, doubler la distance diviserait l’éclairement par quatre, ce qui permet de contrôler la place du carré.

### Q1.12

> [!INDICATION]
> Partir de la définition de l’éclairement moyen et isoler l’aire. Quelle unité doit rester après la division ?

#### Solution

Le flux est supposé réparti uniformément sur une surface équivalente $S$. La relation donnée s’écrit

$$E=\frac{\Phi}{S}.$$

On multiplie par $S$, puis on divise par $E$.

$$S=\frac{\Phi}{E}$$

En remplaçant l’éclairement par son expression de Q1.11, le flux se simplifie. On évite ainsi l’arrondi intermédiaire.

$$S=\frac{d^2}{\cos(\alpha/2)}$$

$$S=\frac{2{,}8^2}{0{,}5}\,\mathrm{m^2}$$

$$\boxed{S=15{,}68\,\mathrm{m^2}}$$

Cette valeur d’environ **15,7 m²** est une surface équivalente au niveau d’éclairement calculé. La répartition réelle de l’éclairement s’étudie sur les cartes du DT10.

### Q1.13

> [!INDICATION]
> Le facteur d’insuffisance compare deux éclairements. Écrire le quotient dans le sens précisé par l’énoncé et anticiper s’il doit être supérieur ou inférieur à l’unité.

> [!INDICATION]
> Sur les cartes du DT10, suivre les courbes d’égale valeur entre les points lumineux, là où se déroulent les activités. Départager ensuite les implantations acceptables par le nombre d’appareils.

#### Solution

Le DT1 demande 300 lx sur les plans d’activité. Un luminaire isolé ne procure que 140,3 lx environ dans le modèle. Il est insuffisant seul, mais les contributions de plusieurs luminaires peuvent s’additionner.

$$f=\frac{E_{\text{exigé}}}{E_{\mathrm{luminaire}}}$$

$$f\approx\frac{300}{140{,}3}$$

$$\boxed{f\approx2{,}14}$$

Ce rapport est sans unité. Une courbe isolux relie les points qui reçoivent le même éclairement. Il faut regarder si le niveau requis se maintient entre les appareils dans la zone de jeux.

- **Implantation 1 (19 luminaires).** Des zones restent entre 180 et 240 lx.
- **Implantation 2 (29 luminaires).** Des zones à 240 lx subsistent entre les luminaires.
- **Implantation 3 (41 luminaires).** L’éclairement atteint environ 350 lx dans la zone centrale.
- **Implantation 4 (54 luminaires).** Le centre atteint environ 450 lx, bien au-delà du besoin.

**On retient l’implantation 3.** Elle fournit environ 350 lx de façon relativement uniforme au centre et emploie 13 appareils de moins que l’implantation 4. Quelques courbes à 280 lx apparaissent en périphérie. La conclusion porte donc sur la zone principale d’activité.

> [!PIEGE]
> Dans l’implantation 2, lire 300 lx sous plusieurs appareils ne suffit pas. Il reste à contrôler l’éclairement entre ces appareils.

### Q1.14

> [!INDICATION]
> Combien de surfaces équivalentes faut-il pour couvrir la salle une première fois ? Corriger ensuite l’effectif pour atteindre l’éclairement visé, avec le facteur imposé pour la suite.

#### Solution

Le quotient des surfaces donne l’effectif pour une seule couverture de la salle. Le facteur de 2,15 imposé en Q1.14 corrige l’insuffisance d’éclairement.

$$N_{\mathrm{th}}=\frac{S_{\mathrm{salle}}}{S}\,f_{\text{imposé}}$$

$$N_{\mathrm{th}}=\frac{215}{15{,}68}\times2{,}15$$

$$N_{\mathrm{th}}\approx29{,}48$$

On arrondit à l’entier supérieur. **Il faut au moins 30 luminaires en théorie.**

> [!METHODE]
> Le calcul suppose une répartition uniforme. Le DT10 permet de choisir entre quatre implantations, sans prouver que tout effectif inférieur à 41 échouerait.

### Q1.15

> [!INDICATION]
> Identifier la technologie qui sert de référence au calcul du gain relatif. Que produit un luminaire plus efficace si on lui fournit la même puissance ?

#### Solution

L’efficacité lumineuse est le flux émis par watt absorbé.

$$\eta_{\mathrm{lum}}=\frac{\Phi}{P}$$

Le DT9 indique **107 lm/W** pour la LED. Le quotient de 2 200 lm par 20,5 W donne environ 107,3 lm/W, ce qui confirme la valeur de la fiche. Les anciens tubes fournissent 80 lm/W. Le gain par rapport aux tubes est

$$g=\frac{\eta_{\mathrm{LED}}-\eta_{\mathrm{tube}}}{\eta_{\mathrm{tube}}}$$

$$g=\frac{107-80}{80}$$

$$\boxed{g=33{,}75\,\%}.$$

À même puissance, les LED fournissent donc 33,75 % de flux supplémentaire. Pour maintenir le même flux, on exprime la puissance requise.

$$P=\frac{\Phi}{\eta_{\mathrm{lum}}}$$

$$\frac{P_{\mathrm{LED}}}{P_{\mathrm{tube}}}=\frac{\eta_{\mathrm{tube}}}{\eta_{\mathrm{LED}}}$$

À durée égale, la baisse relative de consommation dans cette comparaison vaut

$$g_E=1-\frac{80}{107}$$

$$\boxed{g_E\approx25{,}2\,\%}.$$

> [!PIEGE]
> Un gain de 33,75 % en lm/W et une baisse de 25,2 % en kWh à flux fixé sont compatibles. L’efficacité intervient au dénominateur de la puissance requise.

### Q1.16

> [!INDICATION]
> Établir d’abord un bilan annuel sans commande automatique pour l’effectif précisé dans la question. Vérifier l’unité de puissance choisie avant de multiplier par des heures.

> [!INDICATION]
> Quelle part de l’énergie sert à calculer la facture restante et quelle part sert à calculer l’économie ?

#### Solution

**Puissance et durée.** La question porte sur 30 luminaires. Le DT9 donne la puissance initiale absorbée d’un seul appareil, soit 20,5 W. Avec $N$ appareils de puissance $P_u$, on a

$$P=N\,P_u$$

$$P=30\times20{,}5\,\mathrm{W}$$

La puissance totale est de 615 W, soit 0,615 kW. La durée de référence est le produit du nombre de semaines d’ouverture, des jours par semaine et des heures par jour.

$$t=36\times5\times10\,\mathrm{h}$$

$$t=1\,800\,\mathrm{h}$$

**Bilan annuel.** La relation entre énergie et puissance constante donne

$$E_0=P\,t$$

$$E_0=0{,}615\times1\,800\,\mathrm{kWh}$$

$$E_0=1\,107\,\mathrm{kWh}.$$

La gestion est supposée économiser une fraction $s$ de 60 %. Elle laisse donc 40 % de la consommation initiale.

$$E_{\text{gérée}}=(1-s)E_0$$

$$E_{\text{gérée}}=0{,}40\times1\,107\,\mathrm{kWh}$$

$$\boxed{E_{\text{gérée}}=442{,}8\,\mathrm{kWh}\ \text{par an}}$$

**Économie annuelle.** Au tarif $c$ de 0,20 €/kWh, on multiplie les 664,2 kWh évités par le prix unitaire.

$$\Delta F=c\,(E_0-E_{\text{gérée}})$$

$$\Delta F=0{,}20\times(1\,107-442{,}8)\,\text{euros}$$

$$\boxed{\Delta F=132{,}84\,\text{euros par an}}$$

> [!METHODE]
> Contrôler le résultat en comparant directement les factures des 30 LED. Le coût annuel passe de 221,40 € sans gestion à 88,56 € avec gestion. Leur différence redonne l’économie.

### Q1.17

> [!INDICATION]
> Revenir aux deux demandes de la branche « Éclairage » du DT1. Associer à chacune un résultat ou une fonction technique du système retenu.

#### Solution

**L’implantation 3 avec gestion intelligente répond au besoin.** Ses 41 luminaires fournissent environ 350 lx au centre pour 300 lx demandés. La durée de vie et l’efficacité des LED limitent les remplacements et le coût d’usage.

La commande de gradation DALI du DT9 permet d’ajuster le flux lumineux des LED à l’apport des trois puits de jour. Pendant les heures d’ouverture, l’éclairage compense les variations de lumière naturelle. Une détection de présence permet d’éviter d’éclairer la pièce vide.

La baisse de 60 % due à la gestion reste une estimation. Les 132,84 € par an concernent les 30 appareils de Q1.16. La facture de l’implantation retenue dépendra de l’utilisation de ses 41 appareils.

## Partie spécifique — Innovation technologique et écoconception

Le FlexStep sert d’escalier ou de plateforme élévatrice. On vérifie sa course et sa vitesse, puis on étudie une modification de la transmission.

## Partie A — Comment mettre en conformité un bâtiment pour accueillir les personnes à mobilité réduite ?

**Rappel de cours.** Une translation rectiligne décrit la géométrie du déplacement. Les qualificatifs « accéléré », « uniforme » et « décéléré » décrivent l’évolution de la vitesse. Sur un graphique vitesse-temps, la pente renseigne sur l’accélération et l’aire sous la courbe donne le déplacement lorsque la vitesse est positive.

### QA.1

> [!INDICATION]
> Lire la ligne du DTS1 correspondant au handicap de l’élève. Repérer l’étape du trajet qui l’empêche d’aller au réfectoire, puis la fiche qui concerne cette liaison.

#### Solution

Le taux global de 67 % du DTS1 masque une difficulté précise. À la ligne « Moteur », la case « Accéder aux étages » porte le niveau 1, « non accessible ». La fiche 35 le confirme pour le trajet du couloir à la salle à manger.

**Il faut un ascenseur ou un élévateur pour personne à mobilité réduite.** L’appareil doit respecter les prescriptions d’accessibilité indiquées dans la fiche 35 du DTS1. Les marches du FlexStep s’alignent pour former un plateau qui accueille le fauteuil, puis reprennent leur position d’escalier.

### QA.2

> [!INDICATION]
> Comment obtenir une hauteur positive à partir des deux cotes de la figure 1, quel que soit le sens du trajet ?

> [!INDICATION]
> Comparer le résultat au tableau des hauteurs à franchir du DTS4, après avoir harmonisé les unités.

#### Solution

Le couloir est coté à 44,36 m, la salle à manger à 43,89 m. Le dénivelé vaut

$$H=\lvert z_{\mathrm{couloir}}-z_{\mathrm{salle}}\rvert$$

$$H=\lvert44{,}36-43{,}89\rvert\,\mathrm{m}$$

$$\boxed{H=0{,}47\,\mathrm{m}}.$$

Les 47 cm, soit 470 mm, sont dans la plage de 360 à 550 mm du DTS4. **Le modèle à trois marches est adapté.**

> [!PIEGE]
> Le DTS3 illustre le principe avec quatre marches. Ce modèle, prévu à partir de 555 mm selon le DTS4, franchirait un dénivelé trop important.

### QA.3

> [!INDICATION]
> Dans le DTS2, séparer ce qui se contrôle pendant le trajet de ce qui se mesure à l’arrivée. Préciser le sens physique du signe ±.

#### Solution

L’extrait de la norme NF EN 81-70 du DTS2 fixe une **vitesse maximale** et une **précision d’arrêt**. Pour une course réalisée $X_T$ et une hauteur cible $H$, les deux critères s’écrivent

$$v_{\max}\leq15\,\mathrm{cm/s}$$

$$\lvert X_T-H\rvert\leq10\,\mathrm{mm}.$$

La tolérance de ±10 mm s’applique aussi bien à un arrêt au-dessus qu’au-dessous du palier.

### QA.4

> [!INDICATION]
> Observer l’orientation du plateau entre ses deux positions dans le DTS3. Dans le DTS5, repérer les changements de pente de la courbe de vitesse.

#### Solution

En montée, le plateau reste horizontal et chaque point suit une verticale. Son mouvement est une **translation rectiligne verticale** par rapport au bâtiment.

On approche la courbe expérimentale du DTS5 par trois segments.

- **Phase 1, de 0 à 1,5 s.** La vitesse croît presque linéairement. Le mouvement est uniformément accéléré.
- **Phase 2, de 1,5 à 9 s.** La vitesse reste pratiquement constante. Le mouvement est uniforme.
- **Phase 3, de 9 à 10,5 s.** La vitesse décroît presque linéairement jusqu’à zéro. Le mouvement est uniformément décéléré.

La pente passe du positif à zéro puis devient négative. Dans la dernière phase, la vitesse reste positive jusqu’à l’arrêt. Le plateau monte encore pendant le freinage.

> [!METHODE]
> Un segment horizontal au-dessus de l’axe du temps représente un déplacement à vitesse constante. À l’arrêt, la vitesse est nulle.

### QA.5

> [!INDICATION]
> Décomposer l’aire sous la courbe du DTS5 en figures simples. Déduire les durées des instants de changement de phase.

> [!INDICATION]
> Vérifier la hauteur du palier à partir de l’accélération et de la durée du démarrage. Conserver les valeurs non arrondies jusqu’à la somme des courses.

#### Solution

**Vitesse maximale.** Le palier est à environ 5,25 cm/s. La plateforme part du repos avec une accélération constante. On vérifie ainsi la lecture du graphique.

$$v_{\max}=a\,\Delta t_1$$

$$v_{\max}=3{,}5\times1{,}5\,\mathrm{cm/s}$$

$$\boxed{v_{\max}=5{,}25\,\mathrm{cm/s}}.$$

**Phase 1.** Pour le premier triangle, on multiplie la base par la hauteur et on divise par deux. On retrouve la formule de l’énoncé.

$$X_1=\frac{1}{2}v_{\max}\,\Delta t_1$$

$$X_1=\frac{1}{2}a\,(\Delta t_1)^2$$

$$X_1=\frac{1}{2}\times3{,}5\times1{,}5^2\,\mathrm{cm}$$

$$\boxed{X_1=3{,}9375\,\mathrm{cm}}$$

**Phase 2.** Le palier commence à 1,5 s et finit à 9 s. Son aire est celle d’un rectangle de largeur 7,5 s.

$$X_2=v_{\max}(t_2-t_1)$$

$$X_2=5{,}25\times(9-1{,}5)\,\mathrm{cm}$$

$$\boxed{X_2=39{,}375\,\mathrm{cm}}$$

**Course totale.** Les trois déplacements s’ajoutent, car le mouvement se poursuit dans le même sens. Avec la valeur de 3,93 cm donnée pour la phase 3 dans les éléments de réponse,

$$X_T=X_1+X_2+X_3$$

$$X_T=(3{,}9375+39{,}375+3{,}93)\,\mathrm{cm}$$

$$\boxed{X_T\approx47{,}24\,\mathrm{cm}}.$$

Avec les 3,94 cm du sujet candidat, la course vaut environ **47,25 cm**. Le profil symétrique donne le même arrondi. L’aire du dernier triangle de base 1,5 s et de hauteur 5,25 cm/s correspond à un déplacement de 3,9375 cm.

> [!PIEGE]
> Au début du freinage, la vitesse est celle du palier. L’aire du dernier triangle est positive malgré l’accélération négative.

### QA.6

> [!INDICATION]
> Mettre la course et la hauteur dans la même unité que la tolérance. Comparer ensuite la valeur absolue de l’écart à la précision autorisée.

#### Solution

**Vitesse.** La valeur de 5,25 cm/s est inférieure à la limite de 15 cm/s. L’exigence de vitesse est satisfaite.

**Position d’arrêt.** La hauteur cible vaut 470 mm. Avec une tolérance de 10 mm de part et d’autre, l’intervalle admissible va de 460 à 480 mm, soit de 46 à 48 cm.

$$\varepsilon=X_T-H$$

$$\varepsilon=(472{,}425-470)\,\mathrm{mm}$$

$$\boxed{\varepsilon\approx+2{,}4\,\mathrm{mm}}$$

Avec le sujet candidat ou le profil symétrique, l’écart est d’environ +2,5 mm. Dans chaque cas, sa valeur absolue est inférieure à 10 mm. **Les deux critères du DTS2 sont respectés.**

## Partie B — Est-il possible d’améliorer les performances déjà attendues ?

On étudie un seul des quatre vérins synchronisés. Le moteur (1) entraîne le réducteur (2), puis la vis (3). La translation de l’écrou (4) se transmet à la tige (5) et à la plateforme (6).

**Rappel de cours.** Pour un rapport de vitesse $r$ défini par la sortie divisée par l’entrée et un rendement $\eta$, les relations utiles sont

$$N_{\mathrm{sortie}}=r\,N_{\text{entrée}}$$

$$P_{\mathrm{sortie}}=\eta\,P_{\text{entrée}}.$$

Le premier rapport décrit la cinématique. Le second traduit la perte de puissance au cours de la transmission.

### QB.1

> [!INDICATION]
> Quelle vitesse doit correspondre à 100 % dans la comparaison demandée ?

#### Solution

La base de comparaison est la limite de 15 cm/s du DTS2. Le constructeur annonce 5,25 cm/s dans le DTS4.

$$k=\frac{v_{\mathrm{constructeur}}}{v_{\mathrm{limite}}}$$

$$k=\frac{5{,}25}{15}$$

$$\boxed{k=35\,\%}$$

La vitesse se situe donc **65 % en dessous de la limite**.

### QB.2

> [!INDICATION]
> Qu’est-ce qui fixe le déplacement par tour de vis ? Et le nombre de tours par seconde ?

#### Solution

Pour un pas $p$ en millimètres par tour et une fréquence moteur en tours par minute, la vitesse de la plateforme en millimètres par seconde s’écrit

$$V_6=\frac{p\,R_2\,N_{\mathrm{mot}}}{60}.$$

Chaque facteur du numérateur correspond à un choix technique.

- **Moteur (1)** — Augmenter sa vitesse de rotation par une commande adaptée à ses caractéristiques.
- **Réducteur (2)** — Choisir un rapport sortie/entrée plus grand pour accélérer la vis à vitesse moteur inchangée.
- **Système vis-écrou (3 et 4)** — Augmenter le pas pour obtenir plus de déplacement à chaque tour.

### QB.3

> [!INDICATION]
> Si la puissance d’un arbre en rotation dépend de sa vitesse et de son couple, comment un engrenage peut-il adapter le moteur à l’effort demandé ?

#### Solution

La puissance mécanique d’un arbre en rotation vaut

$$P=C\omega.$$

À puissance transmise donnée, une vitesse angulaire plus faible permet un couple plus grand. Le réducteur d’origine **réduit la vitesse de rotation et augmente le couple sur la vis** malgré les pertes dans les engrenages.

### QB.4

> [!INDICATION]
> Identifier les arbres d’entrée et de sortie du réducteur. Dans quel sens varie la fréquence de rotation ?

#### Solution

Le moteur tourne à 3 000 tr/min. La vis est en sortie du réducteur de rapport 0,35. Elle effectue donc 0,35 tour pour un tour moteur.

$$N_3=R_2\,N_{\mathrm{mot}}$$

$$N_3=0{,}35\times3\,000\,\mathrm{tr/min}$$

$$\boxed{N_3=1\,050\,\mathrm{tr/min}}$$

### QB.5

> [!INDICATION]
> Écrire l’unité du produit du pas par la fréquence de rotation avant de convertir le résultat en centimètres par seconde.

#### Solution

À chaque tour de vis, l’écrou avance de 3 mm. La tige et la plateforme se déplacent à la même vitesse que l’écrou. L’avance par minute est donc

$$V_6=p\,N_3$$

$$V_6=3\times1\,050\,\mathrm{mm/min}$$

$$V_6=3\,150\,\mathrm{mm/min}.$$

On divise par 60 pour obtenir des millimètres par seconde, puis par 10 pour obtenir des centimètres par seconde.

$$V_6=\frac{3\,150}{60}\,\mathrm{mm/s}$$

$$V_6=52{,}5\,\mathrm{mm/s}$$

$$\boxed{V_6=5{,}25\,\mathrm{cm/s}}$$

> [!PIEGE]
> Les quatre vérins déplacent simultanément le même plateau. Leurs vitesses ne s’ajoutent pas.

### QB.6

> [!INDICATION]
> Chercher une donnée constructeur et une mesure expérimentale qui permettent de contrôler le résultat du calcul.

#### Solution

La vitesse calculée de 5,25 cm/s coïncide avec celle du DTS4 et celle du palier du DTS5. **La cinématique de l’actionneur est validée.** Le couple reste à vérifier.

### QB.7

> [!INDICATION]
> Partir de la vitesse linéaire imposée. Remonter jusqu’à la fréquence de la vis, puis la comparer à celle du moteur dans la même unité.

#### Solution

Les 15 cm/s visés correspondent à 150 mm/s. En divisant par l’avance de 3 mm par tour, on obtient la fréquence requise en tours par seconde.

$$n'_3=\frac{v_{\mathrm{limite}}}{p}$$

$$n'_3=\frac{150}{3}\,\mathrm{tr/s}$$

Pour comparer les 50 tr/s aux 3 000 tr/min du moteur, on convertit en tours par minute.

$$N'_3=60\times50\,\mathrm{tr/min}$$

Le rapport recherché vaut

$$r_1=\frac{N'_3}{N_{\mathrm{mot}}}$$

$$r_1=\frac{3\,000}{3\,000}$$

$$\boxed{r_1=1}.$$

La vis tournerait aussi vite que le moteur.

> [!PIEGE]
> Une transmission qui conserve la vitesse peut dissiper de la puissance.

### QB.8

> [!INDICATION]
> Garder la distance parcourue pendant le palier de QA.5 et calculer le temps nécessaire pour parcourir cette même distance à la vitesse visée.

#### Solution

À vitesse constante, la durée est la distance divisée par la vitesse. Sur les 39,375 cm de la phase 2, il faudrait désormais

$$\Delta t'_2=\frac{X_2}{v_{\mathrm{limite}}}$$

$$\Delta t'_2=\frac{39{,}375}{15}\,\mathrm{s}$$

$$\Delta t'_2=2{,}625\,\mathrm{s}.$$

On retranche cette durée aux 7,5 s du palier initial.

$$G_t=\Delta t_2-\Delta t'_2$$

$$G_t=(7{,}5-2{,}625)\,\mathrm{s}$$

$$\boxed{G_t=4{,}875\,\mathrm{s}}$$

Le gain théorique d’environ **4,9 s** porte sur la seule phase 2. Les nouvelles durées d’accélération et de freinage restent inconnues.

### QB.9

> [!INDICATION]
> Comment passer des tours aux radians, puis d’une durée en minutes à une durée en secondes ?

> [!INDICATION]
> Une fois la vitesse angulaire exprimée en unités SI, utiliser la puissance mécanique d’un moteur de vérin pour isoler son couple.

#### Solution

Un tour représente $2\pi$ radians. Une minute dure 60 secondes.

$$\omega_{\mathrm{mot}}=\frac{2\pi N_{\mathrm{mot}}}{60}$$

$$\omega_{\mathrm{mot}}=\frac{2\pi\times3\,000}{60}\,\mathrm{rad/s}$$

$$\boxed{\omega_{\mathrm{mot}}\approx314\,\mathrm{rad/s}}$$

Le rendement moteur est supposé unitaire. On dispose donc de 200 W sur l’arbre moteur d’un vérin. On garde $100\pi$ rad/s pour le calcul du couple.

$$C_{\mathrm{mot}}=\frac{P_{\mathrm{mot}}}{\omega_{\mathrm{mot}}}$$

$$C_{\mathrm{mot}}=\frac{200}{100\pi}\,\mathrm{N\cdot m}$$

$$\boxed{C_{\mathrm{mot}}\approx0{,}637\,\mathrm{N\cdot m}}$$

### QB.10

> [!INDICATION]
> Appliquer le rendement à la puissance entre l’arbre moteur et la vis. Remplacer ensuite chaque puissance par le produit du couple et de la vitesse angulaire.

> [!INDICATION]
> Pour la transmission modifiée de QB.7, exprimer la vitesse angulaire de la vis à partir du rapport sortie/entrée. À quel endroit ce rapport apparaît-il quand on isole le couple ?

#### Solution

Le rendement de la transmission est de 95 %. À la sortie, la vis reçoit donc 190 W sur les 200 W disponibles à l’entrée. Le bilan de puissance s’écrit

$$P_{\mathrm{vis}}=\eta P_{\mathrm{mot}}$$

$$C_{\mathrm{vis}}\,\omega_3=\eta\,C_{\mathrm{mot}}\,\omega_{\mathrm{mot}}.$$

Le rapport des vitesses angulaires est aussi celui des fréquences de rotation.

$$\omega_3=r_1\,\omega_{\mathrm{mot}}$$

On remplace $\omega_3$ et on simplifie par $\omega_{\mathrm{mot}}$.

$$C_{\mathrm{vis}}=\frac{\eta}{r_1}\,C_{\mathrm{mot}}$$

Avec le rapport unitaire de QB.7, le couple vaut

$$C_{\mathrm{vis}}=\frac{0{,}95}{1}\times\frac{200}{100\pi}\,\mathrm{N\cdot m}$$

$$\boxed{C_{\mathrm{vis}}\approx0{,}605\,\mathrm{N\cdot m}}.$$

> [!METHODE]
> Vérifier le résultat en divisant directement la puissance de sortie, 190 W, par la vitesse angulaire de la vis. On retrouve le même couple.

### QB.11

> [!INDICATION]
> Comparer au seuil d’entraînement le couple obtenu avec chaque rapport. Que change la modification ?

#### Solution

L’étude impose un couple **strictement supérieur à 1 N·m** sur la vis. Avec le même moteur et le même rendement, le couple d’origine vaut

$$C_{\mathrm{vis,origine}}=\frac{\eta}{R_2}\,C_{\mathrm{mot}}$$

$$C_{\mathrm{vis,origine}}=\frac{0{,}95}{0{,}35}\times\frac{200}{100\pi}\,\mathrm{N\cdot m}$$

$$C_{\mathrm{vis,origine}}\approx1{,}73\,\mathrm{N\cdot m}.$$

```text
Rapport  Vitesse calculée  Couple disponible  Seuil franchi
0,35            5,25 cm/s           1,73 N·m            Oui
1                 15 cm/s          0,605 N·m            Non
```

À puissance transmise constante, augmenter la vitesse de la vis diminue son couple. **La seule modification du rapport ne permet pas d’entraîner la plateforme à 15 cm/s.** Le gain de 4,9 s envisagé pour le palier reste théorique.

## Bilan

- **Thermique.** Distinguer les pertes d’un mur, la durée de chauffe d’une classe et la consommation du bâtiment. Pour refaire Q1.7, repérer le poste concerné et la période étudiée.
- **Éclairage.** Relier lumens, lux et watts. Refaire Q1.15 en fixant d’abord la puissance puis le flux. Vérifier l’effectif retenu pour chaque calcul.
- **Mécanique.** Retrouver la course de QA.5 par les aires sous le chronogramme. En QB.5 et QB.10, contrôler les unités puis vérifier séparément la vitesse et le couple. La vitesse calculée seule ne suffit pas à valider la montée en charge.
