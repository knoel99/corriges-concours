# Bac technologique STI2D — 2023-ITEC - Mi Electric Scooter 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6c49c7f2920193caa4a57ca3b4d9954a1ccc1471#diff-9b42950960598aa55a09ca1eac4368320a1e609bf18b47b492c2267e0d97c944) |

## Présentation du sujet

Cet oral de contrôle de la session 2023 porte sur l’usage quotidien du Mi Electric Scooter 3. Le candidat dispose d’une heure de préparation, puis de vingt minutes d’interrogation, dont dix pour exposer ses conclusions. La calculatrice est autorisée.

Dans la partie commune, les lectures des documents servent à distinguer portée annoncée et autonomie effective. Les calculs de puissance, de capacité et d’énergie permettent ensuite de choisir une batterie et de comparer deux modes de déplacement. La partie ITEC étudie le chargement et la flexion de la planche, avant de comparer les matériaux admissibles.

Les relevés de Q1 et le calcul du poids de Q6 sont rapides. Prévoir davantage de temps pour réunir les critères de Q4 et remettre l’inégalité de Q7 dans le sens du critère physique. Pour l’exposé, préparer une conclusion par comparaison et s’appuyer sur Q9 pour relier usage, dimensionnement et écoconception.

## Partie relative aux enseignements communs

**Rappel de cours.** En courant continu, la puissance électrique est le produit de la tension par l’intensité. À courant constant, la capacité disponible est le produit du courant par le temps de décharge. À puissance constante, l’énergie est le produit de la puissance par la durée. On vérifie séparément les unités du courant, du temps et de l’énergie à chaque calcul.

### Q1

> [!INDICATION]
> Dans le DTR1, repérer le motif « Travail » et choisir la colonne des distances. Dans le DTR4, trouver la ligne qui indique la portée du produit.

#### Solution

La colonne « Distance de déplacement moyenne par personne par jour (km) » du DTR1 indique **22 km** pour le motif « Travail ». La fiche DTR4 annonce une portée de **30 km**. L’écart s’obtient en retranchant la distance moyenne à la portée annoncée.

$$
\Delta d=d_{\mathrm{th}}-d_{\mathrm{travail}}
$$

$$
\boxed{\Delta d=8\ \mathrm{km}}
$$

La distance moyenne est donc couverte selon la portée théorique.

> [!PIEGE]
> La colonne choisie donne une distance déjà exprimée par jour. Le nombre moyen de déplacements et le temps de trajet figurent dans d’autres colonnes et correspondent à des grandeurs différentes.

### Q2

> [!INDICATION]
> Chercher la puissance de fonctionnement nominale et la tension nominale de la batterie dans le DTR4. Utiliser le rendement de 100 % fixé pour l’étude.

> [!INDICATION]
> Isoler l’intensité dans $P=UI$. Pour utiliser la relation entre capacité et intensité, convertir les milliampères-heures en ampères-heures et déterminer l’unité de temps qui en résulte.

#### Solution

Avec le rendement supposé unitaire, la batterie doit fournir la puissance nominale du moteur, soit 300 W. La batterie fournit cette puissance sous sa tension nominale de 36 V.

$$
I_{\mathrm{nom}}=\frac{P_{\mathrm{nom}}}{U_{\mathrm{nom}}}
$$

$$
\boxed{I_{\mathrm{nom}}\simeq 8{,}33\ \mathrm{A}}
$$

La capacité de 7 650 mA·h correspond à 7,65 A·h. En divisant par le courant, les ampères se simplifient et il reste des heures.

$$
t_{\mathrm{dech}}=\frac{Q}{I_{\mathrm{nom}}}
$$

$$
t_{\mathrm{dech}}=\frac{7{,}65}{300/36}\ \mathrm{h}
$$

$$
t_{\mathrm{dech}}=0{,}918\ \mathrm{h}
$$

On multiplie la durée en heures par 60 pour l’exprimer en minutes.

$$
\boxed{t_{\mathrm{dech}}\simeq 55\ \mathrm{min}}
$$

> [!METHODE]
> Pour un résultat directement en secondes, convertir la capacité en coulombs. Un ampère-heure vaut 3 600 C. La capacité vaut donc 27 540 C, ce qui donne environ $3{,}30\times 10^3\ \mathrm{s}$ au courant nominal.

> [!PIEGE]
> Les 600 W de la fiche correspondent à la puissance maximale. Les 42 V correspondent à la tension maximale de charge. La question fixe le régime nominal de décharge.

### Q3

> [!INDICATION]
> Reprendre la durée issue de l’essai, donnée juste avant la question. L’exprimer dans une unité compatible avec la vitesse, puis comparer la distance obtenue avec la référence quotidienne de Q1.

#### Solution

Les 50 min mesurées représentent $50/60$ h. En supposant la vitesse constante à 25 km/h comme demandé, on calcule la distance $d_{\mathrm{eff}}$.

$$
d_{\mathrm{eff}}=v\,t_{\mathrm{eff}}
$$

$$
d_{\mathrm{eff}}=25\times\frac{50}{60}\ \mathrm{km}
$$

$$
\boxed{d_{\mathrm{eff}}\simeq 20{,}8\ \mathrm{km}}
$$

Il manque environ 1,2 km pour atteindre les 22 km de Q1. **Une seule charge est insuffisante pour couvrir la distance journalière de référence dans les conditions retenues.** Une autre manière de le vérifier est de calculer le temps nécessaire pour parcourir 22 km à 25 km/h. On obtient 52,8 min, ce qui dépasse les 50 min disponibles.

### Q4

> [!INDICATION]
> Relever la capacité minimale dans l’énoncé et les seuils de masse, de durée de vie et de tension dans le DTR5.

> [!INDICATION]
> Convertir la limite de masse de la trottinette en une limite de masse pour la batterie. Pour chaque modèle du DTR2, rechercher un éventuel critère éliminatoire.

#### Solution

Le DTR5 vise une autonomie d’environ une heure. Pour le choix sur l’autonomie kilométrique, l’énoncé traduit le besoin par une capacité minimale de 12 A·h. Le DTR5 spécifie aussi une alimentation sous 36 V en courant continu et au moins 500 cycles de charge avec une puissance maintenue au-dessus de 70 %. La masse du produit en ordre de marche doit rester inférieure à 15 kg.

Avec la masse $m_0$ de la trottinette sans batterie, la masse totale s’écrit

$$
m_{\mathrm{tot}}=m_0+m_{\mathrm{bat}}
$$

La marge de masse s’obtient en soustrayant les 11,6 kg de la trottinette sans batterie des 15 kg du seuil.

$$
m_{\mathrm{bat}}<3{,}4\ \mathrm{kg}
$$

| Modèle | Capacité (A·h) | Tension (V) | Masse totale (kg) | Durée (cycles) | Résultat |
| --- | ---: | ---: | ---: | ---: | --- |
| AML9162 | 7,8 | 36 | 13,15 | 800 | Capacité insuffisante |
| AML9182 | 12,8 | 36 | 14,1 | 600 | Maintien de la puissance à vérifier |
| AMP9038 | 12 | 12 | 14,84 | 1 000 | Tension incompatible |
| AMP9192 | 12 | 36 | 16,6 | 1 000 | Masse excessive |
| AMP9202 | 12 | 36 | 13,6 | 400 | Durée de vie insuffisante |

**L’AML9182 est le seul modèle à retenir d’après le tableau.** Ses 2,5 kg portent la masse totale à 14,1 kg. Les 600 cycles annoncés dépassent les 500 cycles exigés. Le DTR2 ne précise toutefois pas si la puissance reste au-dessus de 70 % pendant ces 500 cycles. Ce point reste à vérifier pour valider la durée de vie.

> [!METHODE]
> Pour comparer des solutions techniques, appliquer d’abord les exigences éliminatoires. Un modèle peut atteindre la capacité recherchée et présenter une durée de vie élevée tout en étant écarté sur un autre critère.

### Q5

> [!INDICATION]
> Lire l’encadré du DTR3 attaché à l’année 2020. Repérer dans le DTR4 la puissance de l’adaptateur de charge et relever la durée de charge.

> [!INDICATION]
> Calculer l’énergie en kWh afin de la multiplier par le facteur d’émission. Comparer les deux masses de CO₂ pour la même distance de 30 km.

#### Solution

En 2020, le facteur d’émission moyen de l’électricité produite en France indiqué par le DTR3 vaut **32,66 g de CO₂ par kWh**. Pour estimer l’énergie de recharge, on modélise les 71 W indiqués pour le chargeur comme une puissance consommée constante pendant 5,5 h. On convertit d’abord cette puissance en kW.

$$
P_{\mathrm{charge}}=0{,}071\ \mathrm{kW}
$$

$$
E_{\mathrm{charge}}=P_{\mathrm{charge}}\,t_{\mathrm{charge}}
$$

$$
E_{\mathrm{charge}}=0{,}3905\ \mathrm{kWh}
$$

Le facteur $a_{2020}$ donne la masse de CO₂ par unité d’énergie, d’où

$$
m_{\mathrm{CO_2}}=a_{2020}\,E_{\mathrm{charge}}
$$

$$
\boxed{m_{\mathrm{CO_2}}\simeq 13\ \mathrm{g\,CO_2}}
$$

Pour les mêmes 30 km, l’énoncé retient 2 910 g de CO₂ pour la voiture thermique. En formant le rapport avec la valeur calculée avant arrondi, on obtient

$$
\frac{m_{\mathrm{voiture}}}{m_{\mathrm{CO_2}}}\simeq 2{,}3\times 10^2
$$

**Pour ce scénario d’usage, les émissions associées à la recharge de la trottinette sont très inférieures aux émissions de la voiture thermique.**

> [!METHODE]
> Préciser l’origine des émissions comparées. Le chiffre de la trottinette est lié à la production de l’électricité de recharge. Le chiffre de la voiture est lié à la combustion du carburant pendant le trajet.

## Partie relative à l'enseignement spécifique

**Rappel de cours.** Le poids est la force de pesanteur exercée sur un corps. Sa norme est proportionnelle à la masse. En flexion, la flèche mesure le déplacement transversal de la poutre. Pour un chargement et une portée fixés, augmenter le module d’Young $E$ ou le moment quadratique $I$ réduit la flèche dans le modèle du sujet. Le module d’Young mesure la rigidité du matériau et la contrainte à la rupture caractérise sa résistance avant rupture.

### Q6

> [!INDICATION]
> Dans le DTR5, repérer l’exigence « Supporter l’usager ». Convertir la masse en force à l’aide de l’intensité de la pesanteur.

#### Solution

Le DTR5 indique une masse maximale de **100 kg** pour l’utilisateur. Cette valeur est aussi donnée comme charge maximale par la fiche DTR4. Le poids s’exerce au centre de gravité de la personne, verticalement vers le bas.

$$
P_{\mathrm{utilisateur}}=m_{\mathrm{max}}\,g
$$

$$
P_{\mathrm{utilisateur}}=100\times 9{,}81\ \mathrm{N}
$$

$$
\boxed{P_{\mathrm{utilisateur}}=981\ \mathrm{N}}
$$

### Q7

> [!INDICATION]
> Repérer les appuis A et B et la position de la charge dans le DTR6. Distinguer la flèche calculée pour la poutre de la limite admissible fixée par l’énoncé.

> [!INDICATION]
> Vérifier le sens de l’inégalité en pensant à l’effet d’un matériau plus rigide. Calculer le module d’Young à la limite de flèche, puis convertir les pascals en gigapascals.

#### Solution

Le DTR6 modélise la planche par une poutre appuyée en A et en B, avec une charge verticale en son milieu. Pour cette question, on utilise la charge de modèle $P_{\mathrm{totale}}$ de 1 128 N imposée par l’énoncé. La flèche maximale calculée est

$$
f_{\mathrm{calc}}=\frac{P_{\mathrm{totale}}\,L^3}{48 E I}
$$

La planche est admissible si cette valeur reste sous la flèche limite, égale à $10^{-3}\ \mathrm{m}$. L’inégalité imprimée est inversée par rapport au critère annoncé.

$$
f_{\mathrm{calc}}<f_{\mathrm{lim}}
$$

À la limite d’admissibilité, on pose l’égalité et on isole $E$. Toutes les grandeurs du quotient sont positives.

$$
E_{\min}=\frac{P_{\mathrm{totale}}\,L^3}{48 I f_{\mathrm{lim}}}
$$

En utilisant les données en unités SI, on obtient

$$
E_{\min}=\frac{1\,128\times(1{,}08)^3}{48\times(2\times 10^{-6})\times 10^{-3}}\ \mathrm{Pa}
$$

$$
E_{\min}\simeq 1{,}48\times 10^{10}\ \mathrm{Pa}
$$

Il y a $10^9$ Pa dans un gigapascal.

$$
\boxed{E_{\min}\simeq 14{,}8\ \mathrm{GPa}}
$$

Pour respecter une flèche strictement inférieure à la limite, il faut un module $E$ strictement supérieur à la valeur au seuil.

> [!METHODE]
> Contrôler le sens d’une inégalité de dimensionnement à l’aide de la physique. Ici, la flèche est inversement proportionnelle à $E$. Imposer une flèche maximale revient donc à imposer une borne inférieure à $E$.

### Q8

> [!INDICATION]
> Utiliser les seuils donnés par l’étude complète au début de la page de Q8. Filtrer d’abord les matériaux sur les deux critères mécaniques.

> [!INDICATION]
> Comparer ensuite la colonne d’empreinte carbone des seules lignes conservées. Vérifier à quelle quantité de matière se rapporte cette empreinte.

#### Solution

L’énoncé fixe pour le choix du matériau un module minimal de 18 GPa et une contrainte à la rupture minimale de 110 MPa. Il faut satisfaire les deux seuils. Le chêne est écarté avec un module de 12 GPa et une contrainte à la rupture de 97 MPa.

| Matériau mécaniquement compatible | Module d’Young (GPa) | Contrainte à la rupture (MPa) | Empreinte (kg éq. CO₂ par tonne produite) |
| --- | ---: | ---: | ---: |
| Composite à fibres de carbone haute résistance | 640 | 5 407 | 41 000 |
| Acier inoxydable | 203 | 360 | 2 211 |
| Aluminium | 70 | 240 | 7 803 |
| Bambou | 20 | 400 | 1 850 |

**Le bambou est le matériau retenu.** Son module de 20 GPa et sa contrainte à la rupture de 400 MPa satisfont les deux seuils. Sa production correspond à 1 850 kg éq. CO₂ par tonne, la plus faible valeur parmi les quatre matériaux admissibles.

> [!PIEGE]
> Le chêne a la même empreinte par tonne que le bambou dans le tableau. La comparaison environnementale intervient après le filtrage mécanique.

### Q9

> [!INDICATION]
> Préparer la conclusion en reliant la distance quotidienne à l’autonomie mesurée, puis le choix de batterie et de matériau aux contraintes d’usage et de conception.

> [!INDICATION]
> Dans le bilan environnemental, reprendre les hypothèses de la comparaison sur 30 km et préciser ce qu’ajoutent les choix de fabrication et de fin de vie.

#### Solution

La trottinette est pertinente pour les trajets urbains quotidiens dont la distance totale est compatible avec l’autonomie réelle. Les 50 min effectives à 25 km/h donnent environ 20,8 km avec une charge. Pour la distance moyenne de 22 km, il faut organiser une recharge intermédiaire ou augmenter l’autonomie. Le relief, les conditions de conduite et le vieillissement de la batterie influencent l’autonomie disponible. Le produit est limité à 25 km/h et dimensionné, dans le dossier, pour un usager jusqu’à 100 kg.

Sur 30 km, environ 13 g de CO₂ sont associés à la production de l’électricité de recharge dans le scénario étudié. La voiture thermique émet 2 910 g sur la même distance. Les choix de conception élargissent le bilan à la fabrication, à la durée d’utilisation et à la fin de vie. La batterie AML9182 répond au besoin de capacité sous les contraintes de tension et de masse. Le maintien de sa puissance au-dessus de 70 % pendant 500 cycles reste à confirmer. Le choix du bambou réduit l’empreinte par tonne de matière produite parmi les options qui satisfont les critères mécaniques.

## Bilan

- Pour discuter une autonomie, exprimer la vitesse et le temps dans des unités compatibles puis comparer la distance calculée au besoin quotidien dans le scénario donné.
- Pour vérifier une batterie, distinguer intensité, capacité et énergie. Un tableau permet de vérifier la satisfaction simultanée des contraintes à partir du cahier des charges.
- Pour dimensionner en flexion, écrire d’abord le critère sur la flèche calculée, déterminer la rigidité au seuil, puis appliquer les données de sélection du matériau. La même démarche permet d’ajouter un critère environnemental aux critères techniques.
- À l’oral, associer chaque conclusion au document ou au calcul qui l’établit. La portée annoncée, le résultat d’un essai et une empreinte par tonne répondent à des questions différentes.
