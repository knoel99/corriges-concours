# BTS Environnement nucléaire — sous e41 bts environnement nucleaire juin 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b88e1ae6eef77372540971c2ac2895b6bbbf2e4b#diff-45df10679fd371e13acb0c2a3bccf849cf562c4adf9ddbbe253d5fa5eab5ebd6) |

## Présentation du sujet

L’épreuve U4.1 « Pré-étude et modélisation » dure **4 h** et compte pour un **coefficient 3**. Elle suit une intervention sur le circuit de refroidissement du réacteur à l’arrêt (RRA), depuis la prévision des doses jusqu’à la vérification des performances après intervention. Le document ENE4MOD de 2020 est un corrigé de douze pages. Les 34 solutions ci-dessous portent chacune le repère correspondant dans ce document.

| Partie | Questions | Travail à mener | Temps indicatif (proposition) |
|---|---|---|---:|
| A · Robinet 1 RRA 013 VP | Q1 à Q17 | Calculer les doses, exploiter les échos ultrasonores et vérifier la commande du robinet | 1 h 45 |
| B · Échangeurs RRA / RRI | Q18 à Q29 | Estimer l’autonomie en air et interpréter un incident de contamination | 1 h 20 |
| C · Requalification fonctionnelle | Q30 à Q34 | Évaluer la puissance de refroidissement et retrouver une course | 35 min |
| Relecture | | Contrôler les unités, les arrondis et les hypothèses | 20 min |

Les calculs de profondeur, de nombre de tours et d’autonomie se traitent rapidement. La difficulté est surtout de choisir la bonne grandeur de comparaison. Une dose à la peau et une dose efficace s’expriment toutes deux en sieverts mais répondent à des questions différentes.

## A — Intervention sur robinet 1 RRA 013 VP

Le tableau dosimétrique précise les postes de travail. L’expertise et la requalification portent ensuite sur la pièce et sur la commande du robinet.

## A.1 — Étude dosimétrique prévisionnelle

**Rappel de cours.** Une étude dosimétrique prévisionnelle (EDP) décompose l’intervention en phases. Une colonne de doses suit une personne pendant tout le chantier. La somme des doses de l’équipe donne la dose collective, exprimée ici en homme-microsieverts (H·µSv).

### Q1

> [!INDICATION]
> Pour chaque phase, repérer d’abord qui occupe PT1, PT2 ou PT3. Le débit à un même poste peut changer d’une phase à l’autre.

> [!INDICATION]
> Calculer la dose pour une personne pendant une phase, puis sommer verticalement. Conserver les décimales jusqu’au total.

#### Solution

**A.1.1 — EDP corps entier**

Pour une personne exposée au débit $\dot H$ pendant $t$ heures, la dose s’écrit

$$E=\dot H\,t\,W_T\,C_{\mathrm{expo}}$$

Le modèle corps entier prend $W_T=1$. Le coefficient d’exposition vaut 0,7 à chaque phase. Pendant la phase 10, les trois personnes sont à PT1. Chacune reçoit

$$E_{10}=140\times0{,}75\times0{,}7\ \mathrm{\mu Sv}$$

$$E_{10}=73{,}5\ \mathrm{\mu Sv}$$

À l’ouverture du circuit, A passe à PT3 et le débit de PT1 augmente. Sur cette même heure, A reçoit $12\times0{,}7$ µSv, tandis que B et C reçoivent chacun $480\times0{,}7$ µSv.

Les débits qui suivent les noms des postes sont en µSv/h. Les doses des trois dernières colonnes sont en µSv.

| Phase et opération | Durée (h) | Poste de A | Poste de B et C | A | B | C |
|---|---:|---|---|---:|---:|---:|
| 10 · Démontage haut | 0,75 | PT1 à 140 | PT1 à 140 | 73,5 | 73,5 | 73,5 |
| 20 · Démontage bas et ouverture | 1 | PT3 à 12 | PT1 à 480 | 8,4 | 336 | 336 |
| 30 · Décontamination | 0,5 | PT3 à 12 | PT2 à 480 | 4,2 | 168 | 168 |
| 40 · Expertise de l’obturateur | 1 | PT3 à 12 | PT2 à 240 | 8,4 | 168 | 168 |
| 50 · Remontage bas et fermeture | 1 | PT3 à 12 | PT1 à 240 | 8,4 | 168 | 168 |
| 60 · Remontage haut | 1,25 | PT3 à 12 | PT1 à 70 | 10,5 | 61,25 | 61,25 |
| 70 · Requalification intrinsèque | 0,75 | PT3 à 12 | PT1 à 70 | 6,3 | 36,75 | 36,75 |
| **Total** | | | | **119,7** | **1 011,5** | **1 011,5** |

Les doses individuelles arrondies au microsievert sont donc **120 µSv pour A et 1 012 µSv pour chacun des deux autres intervenants**.

> [!PIEGE]
> Le débit de PT1 s’applique intégralement à chaque personne présente, quel que soit l’effectif.

### Q2

> [!INDICATION]
> Comparer la colonne de A à celles de B et C, en particulier à l’ouverture du circuit.

> [!INDICATION]
> À durées et effectifs constants par poste, quelle dose recevrait chacun si le partage était parfaitement égal ?

#### Solution

**A.1.2 — Dose collective et répartition**

La dose de B, comme celle de C, vaut environ 8,45 fois celle de A. La phase 20 explique à elle seule un écart de 327,6 µSv entre A et B. En additionnant les trois colonnes, on obtient

$$S=E_A+E_B+E_C$$

$$S=(119{,}7+2\times1\,011{,}5)\ \mathrm{H\cdot\mu Sv}$$

$$\boxed{S=2\,142{,}7\ \mathrm{H\cdot\mu Sv}}$$

Pour trois personnes, la cible de répartition est

$$\overline E=\frac{S}{3}$$

$$\boxed{\overline E\simeq714\ \mathrm{\mu Sv}}$$

Cette valeur donne un objectif pour construire la rotation. **Alterner les passages au poste PT3** réduit les cumuls de B et C.

> [!METHODE]
> Le tableau initial arrondi donne 120, 1 012 et 1 012. Leur somme vaut 2 144. Avec les décimales conservées, la dose collective arrondie est de 2 143 H·µSv. L’arrondi intervient après la somme.

### Q3

> [!INDICATION]
> Redistribuer les trois doses de chaque ligne entre A, B et C sans modifier leurs valeurs.

> [!INDICATION]
> Donner la dose la plus faible d’une phase à l’un des intervenants dont le cumul est élevé. Vérifier ensuite l’effectif à chaque poste.

#### Solution

**A.1.3 — Exemple d’EDP optimisée**

La phase 10 est commune. A occupe PT3 en phase 20. En phase 30, B prend sa place à PT3 et reçoit 4,2 µSv. A rejoint C à PT2 où chacun reçoit 168 µSv.

Voici une rotation possible pour l’ensemble de l’intervention. Les doses sont en µSv.

| Phase | PT1 | PT2 | PT3 | A | B | C |
|---|---|---|---|---:|---:|---:|
| 10 | A, B, C | — | — | 73,5 | 73,5 | 73,5 |
| 20 | B, C | — | A | 8,4 | 336 | 336 |
| 30 | — | A, C | B | 168 | 4,2 | 168 |
| 40 | — | A, B | C | 168 | 168 | 8,4 |
| 50 | A, C | — | B | 168 | 8,4 | 168 |
| 60 | A, B | — | C | 61,25 | 61,25 | 10,5 |
| 70 | A, B | — | C | 36,75 | 36,75 | 6,3 |
| **Total** | | | | **683,9** | **688,1** | **770,7** |

On contrôle la répartition par l’écart entre le maximum et le minimum.

$$\Delta E_{\mathrm{initiale}}=(1\,011{,}5-119{,}7)\ \mathrm{\mu Sv}$$

$$\Delta E_{\mathrm{initiale}}=891{,}8\ \mathrm{\mu Sv}$$

$$\Delta E_{\text{optimisée}}=(770{,}7-683{,}9)\ \mathrm{\mu Sv}$$

$$\boxed{\Delta E_{\text{optimisée}}=86{,}8\ \mathrm{\mu Sv}}$$

**La dose collective reste de 2 142,7 H·µSv.**

> [!METHODE]
> Contrôler horizontalement la somme de chaque phase avant de comparer les totaux verticaux. Une permutation conserve la somme même quand elle modifie fortement le maximum individuel.

### Q4

> [!INDICATION]
> Comparer les maxima des deux répartitions, puis examiner le cumul de la personne la plus exposée si l’opération se répète.

#### Solution

**A.1.4 — Bilan prévisionnel de la robinetterie**

Après arrondi des totaux individuels, on obtient le bilan suivant.

| Intervenant | EDP initiale (µSv) | EDP optimisée (µSv) |
|---|---:|---:|
| A | 120 | 684 |
| B | 1 012 | 688 |
| C | 1 012 | 771 |

Le bénéfice de la rotation pour la personne la plus exposée se mesure en comparant les deux maxima avant arrondi.

$$g=\frac{E_{\max,\mathrm{initiale}}-E_{\max,\text{optimisée}}}{E_{\max,\mathrm{initiale}}}$$

$$g=\frac{1\,011{,}5-770{,}7}{1\,011{,}5}$$

$$\boxed{g\simeq24\,\%}$$

La dose collective reste de 2 143 H·µSv, et l’écart entre intervenants tombe à 86,8 µSv : la disparité devient minime.

Avec les mêmes rôles à chaque intervention, C recevrait en douze interventions une dose de $12\times770{,}7$ µSv, soit **9,25 mSv** pour ce seul travail. Le dossier envisage **au plus une telle intervention par mois**, avec des travaux très peu exposants le reste du temps. Cette fréquence est une hypothèse de planification propre au cas étudié.

## A.2 — Expertise de l’obturateur

**Rappel de cours.** En échographie ultrasonore, le même traducteur peut émettre une impulsion et recevoir l’onde réfléchie. Le temps mesuré donne la longueur du trajet acoustique. Le passage à une profondeur demande de tenir compte de l’aller et du retour.

### Q5

> [!INDICATION]
> Faire un croquis du trajet entre la face d’entrée, le fond de la pièce et le retour à la sonde.

#### Solution

**A.2.1 — Épaisseur**

L’écho de fond revient après avoir parcouru deux fois l’épaisseur. On suppose une incidence normale et une célérité uniforme dans la pièce.

$$v\,t=2e$$

$$e=\frac{v\,t}{2}$$

Le temps de 4,80 µs vaut $4{,}80\times10^{-6}$ s. Avec une célérité de 5 900 m/s,

$$e=\frac{5\,900\times4{,}80\times10^{-6}}{2}\ \mathrm{m}$$

$$\boxed{e=14{,}16\ \mathrm{mm}}$$

> [!PIEGE]
> Le produit de la célérité par le temps donne ici 28,32 mm. C’est la distance totale parcourue par l’onde.

### Q6

> [!INDICATION]
> Former une longueur d’onde à partir de la fréquence de la sonde et de la célérité dans la pièce.

> [!INDICATION]
> Pour le calcul du champ proche, exprimer le diamètre et la longueur d’onde dans la même unité.

#### Solution

**A.2.2 — Champ proche de la sonde**

La fréquence de 4,00 MHz correspond à quatre oscillations par microseconde. À 5,90 mm/µs, l’onde parcourt en une période la longueur

$$\lambda=\frac{v}{f}$$

$$\lambda=1{,}475\ \mathrm{mm}$$

Pour un traducteur circulaire de diamètre 10 mm, la formule approchée de longueur du champ proche donne

$$N\simeq\frac{D^2}{4\lambda}$$

$$N\simeq\frac{10^2}{4\times1{,}475}\ \mathrm{mm}$$

$$\boxed{N\simeq16{,}9\ \mathrm{mm}}$$

Le fond se situe à 14,16 mm de la face d’entrée. **Le critère $N>e$ demandé est satisfait.**

### Q7

> [!INDICATION]
> Utiliser le résultat littéral de Q5 pour un écho quelconque. Chercher la distance qui correspond à une grande division temporelle.

#### Solution

**A.2.3 — Graduation en profondeur**

On remplace l’épaisseur de la pièce par la profondeur $x$ du réflecteur. Comme 1 m/s vaut 0,001 mm/µs, la célérité vaut 5,90 mm/µs. La loi de conversion est linéaire et passe par l’origine.

$$x=\frac{v}{2}t$$

Pour $t$ exprimé en microsecondes et $x$ en millimètres,

$$\boxed{x=2{,}95\,t}$$

On place le zéro de profondeur sous le zéro des temps. Les grandes divisions de la double échelle de la page 6 se correspondent ainsi.

| Temps (µs) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profondeur (mm) | 0 | 2,95 | 5,90 | 8,85 | 11,80 | 14,75 | 17,70 |

Une petite division de 0,2 µs correspond à **0,59 mm**. Le repère de temps négatif situé à gauche du zéro ne définit aucune profondeur dans la pièce.

### Q8

> [!INDICATION]
> Placer l’écho de 1,60 µs sur la double échelle et utiliser une proportion pour contrôler la lecture.

#### Solution

**A.2.4 — Position du réflecteur**

La profondeur se lit entre 2,95 et 5,90 mm. Le calcul à partir du temps d’écho donne

$$x=2{,}95\times1{,}60\ \mathrm{mm}$$

$$\boxed{x=4{,}72\ \mathrm{mm}}$$

Le temps de 1,60 µs représente exactement le tiers du temps de fond de 4,80 µs. On retrouve bien le tiers de l’épaisseur depuis la face de sondage.

### Q9

> [!INDICATION]
> Distinguer un écho dû à la forme de la pièce d’un écho de défaut. Examiner ce qui change si l’on inverse la direction de sondage.

#### Solution

**A.2.5 — Visibilité du défaut**

Dans la configuration initiale, **l’écho de l’axe masque celui du défaut**. Le changement de trajet acoustique permet de le distinguer **en plaçant la sonde sur la face inférieure**.

> [!PIEGE]
> Deux contributions peuvent se confondre sur un enregistrement. L’absence de pic distinct dans une direction ne suffit donc pas à écarter un défaut.

## A.3 — Requalification intrinsèque

On étudie successivement la commande par volant et la commande par piston.

**Rappel de cours.** Un déplacement en translation s’associe à une force, une rotation à un couple. Pour des actions constantes et motrices, les travaux correspondants sont $F\,\Delta x$ et $C\,\Delta\theta$, avec l’angle en radians. Le travail d’une force variable se lit comme une aire sous la courbe de l’effort en fonction du déplacement.

### Q10

> [!INDICATION]
> Partir de la loi d’un ressort linéaire. Faire le premier calcul en daN et en mm pour utiliser directement les valeurs fournies.

#### Solution

**A.3.1.1 — Effort maximal du ressort**

Pour un ressort sans précharge, l’effort est proportionnel à la compression. Il est maximal en fin de course.

$$F_{\max}=k\,h_{\max}$$

$$F_{\max}=33{,}1\times84{,}0\ \mathrm{daN}$$

$$F_{\max}=2\,780{,}4\ \mathrm{daN}$$

La raideur vaut 331 000 N/m et la course 0,0840 m. En unités internationales, on trouve

$$\boxed{F_{\max}=27\,804\ \mathrm{N}}$$

> [!METHODE]
> Pour passer des daN/mm aux N/m, multiplier par 10 pour convertir les décanewtons, puis par 1 000 pour passer de l’effort par millimètre à l’effort par mètre.

### Q11

> [!INDICATION]
> Comparer le travail fourni au volant et le travail reçu en translation pour un tour de vis.

> [!INDICATION]
> Exprimer le rendement comme le rapport du travail utile au travail moteur et isoler le couple à fournir.

#### Solution

**A.3.1.2 — Couple de manœuvre**

Au voisinage de la fin de course, le couple à fournir est maximal. Pour une rotation élémentaire $\mathrm d\theta$, le déplacement axial est proportionnel au pas $p$.

$$\mathrm dx=\frac{p}{2\pi}\,\mathrm d\theta$$

Le rendement de la transmission relie les deux travaux élémentaires.

$$\eta=\frac{F_{\max}\,\mathrm dx}{C\,\mathrm d\theta}$$

En remplaçant le déplacement puis en isolant le couple,

$$C=\frac{F_{\max}p}{2\pi\eta}$$

$$C=\frac{27\,804\times0{,}0040}{2\pi\times0{,}90}\ \mathrm{N\cdot m}$$

$$\boxed{C\simeq19{,}7\ \mathrm{N\cdot m}}$$

> [!PIEGE]
> Une transmission idéale demanderait environ 17,7 N·m. Les pertes augmentent le couple à fournir. Multiplier par le rendement au lieu de diviser donnerait un couple trop faible.

### Q12

> [!INDICATION]
> Représenter deux actions tangentielles opposées sur le bord du volant. Écrire le moment de chaque action autour de l’axe, puis les additionner.

#### Solution

**A.3.1.3 — Effort au volant**

Le volant a un diamètre de 350 mm et un rayon de 0,175 m. Pour retrouver l’effort indiqué, on suppose que chaque main exerce une force de norme $F_M$ à une extrémité du même diamètre. Les forces sont opposées et produisent des moments de même sens.

$$C=2F_M\frac{D_V}{2}$$

$$F_M=\frac{C}{D_V}$$

$$F_M\simeq\frac{19{,}7}{0{,}350}\ \mathrm{N}$$

$$\boxed{F_M\simeq56\ \mathrm{N}}$$

Le volant permet donc un effort faible de **5,6 daN par main**.

> [!METHODE]
> Le bras de levier de chaque force est le rayon. Pour une seule force tangentielle au bord, il faudrait environ 112 N pour obtenir le même moment. Préciser le nombre de forces explique le facteur deux.

### Q13

> [!INDICATION]
> Relier l’avance par tour à la course complète. Les deux longueurs peuvent rester en millimètres.

#### Solution

**A.3.2 — Nombre de tours**

La vis avance de 4,0 mm par tour. Après $n$ tours, elle a parcouru $np$. Toute la course de 84,0 mm exige donc

$$n=\frac{h_{\max}}{p}$$

$$n=\frac{84{,}0}{4{,}0}$$

$$\boxed{n=21\ \text{tours}}$$

Le rendement de la Q11 modifie le couple nécessaire. Le nombre de tours dépend de la géométrie de la vis.

### Q14

> [!INDICATION]
> Faire le bilan des forces sur le piston à l’instant où le ressort est le plus comprimé.

> [!INDICATION]
> Calculer la surface utile à partir du diamètre en mètres. Garder sa valeur en mémoire pour la division, puis convertir les pascals en bars.

#### Solution

**A.3.3 — Pression nécessaire**

En négligeant les frottements et en prenant la pleine section du piston, la différence de pression $p$ produit une force de valeur $pS_P$. Le diamètre du piston est de 280 mm.

$$S_P=\frac{\pi D_P^2}{4}$$

$$S_P=\frac{\pi\times0{,}280^2}{4}\ \mathrm{m^2}$$

$$S_P\simeq0{,}061575\ \mathrm{m^2}$$

À la compression maximale, la force du piston doit au moins équilibrer celle du ressort. La pression requise atteint alors

$$p_{\max}=\frac{F_{\max}}{S_P}$$

$$p_{\max}\simeq451\,545\ \mathrm{Pa}$$

$$\boxed{p_{\max}\simeq4{,}52\ \mathrm{bar}}$$

Les **6 bar du réseau suffisent dans le modèle étudié**. La différence est d’environ 1,48 bar.

> [!PIEGE]
> Conserver la surface calculée. L’arrondi à 0,062 m² du tableau modifie le résultat de la division.

### Q15

> [!INDICATION]
> Tracer l’effort résistant en fonction de la compression du ressort et identifier la forme de l’aire sous le tracé.

#### Solution

**A.3.4.1 — Travail de compression**

La force passe linéairement de zéro à 27 804 N. Sa valeur moyenne sur la course est la moitié de la valeur finale. Le travail fourni au ressort vaut donc

$$W=\frac{F_{\max}h_{\max}}{2}$$

En utilisant la loi du ressort,

$$W=\frac{1}{2}k h_{\max}^2$$

$$W=\frac{331\,000\times0{,}0840^2}{2}\ \mathrm{J}$$

$$\boxed{W\simeq1\,168\ \mathrm{J}}$$

Il s’agit de l’énergie élastique emmagasinée en fin de compression. Employer la force maximale sur tout le trajet doublerait cette énergie.

### Q16

> [!INDICATION]
> Convertir les litres par minute en mètres cubes par seconde. Chercher le produit dont l’unité est le joule par seconde.

#### Solution

**A.3.4.2 — Puissance**

Pendant le déplacement du piston, le travail élémentaire de la pression s’écrit $p\,\mathrm dV$. En divisant par la durée, on obtient la puissance mécanique transmise au piston dans le modèle idéal.

$$P=p\,Q_V$$

Le débit fourni est de 105 L/min.

$$Q_V=\frac{105\times10^{-3}}{60}\ \mathrm{m^3/s}$$

$$Q_V=1{,}75\times10^{-3}\ \mathrm{m^3/s}$$

Au point où la pression atteint sa valeur maximale,

$$P_{\max}=451\,545\times1{,}75\times10^{-3}\ \mathrm{W}$$

$$\boxed{P_{\max}\simeq790\ \mathrm{W}}$$

> [!METHODE]
> Un pascal vaut un newton par mètre carré. Multiplié par des mètres cubes par seconde, il donne des newtons-mètres par seconde, donc des watts.

### Q17

> [!INDICATION]
> Pour exploiter les deux résultats précédents, exprimer l’énergie transférée pendant une durée donnée à puissance constante.

> [!INDICATION]
> Vérifier ensuite quelle grandeur doit rester constante pour utiliser cette durée. Comparer au calcul fondé sur le volume balayé par le piston.

#### Solution

**A.3.4.3 — Durée de manœuvre**

Le temps indiqué dans le dossier correspond à une estimation énergétique. Si le ressort reçoit pendant toute la compression la puissance calculée à la Q16,

$$t=\frac{W}{P_{\max}}$$

$$t\simeq\frac{1\,168}{790}\ \mathrm{s}$$

$$\boxed{t\simeq1{,}5\ \mathrm{s}}$$

**Contrôle du modèle.** Si les 105 L/min désignent un débit volumique constant au piston, le volume de la chambre augmente de

$$\Delta V=S_P h_{\max}$$

$$\Delta V\simeq5{,}17\ \mathrm{L}$$

À 1,75 L/s, le temps de balayage devient

$$t_{Q_V}=\frac{\Delta V}{Q_V}$$

$$\boxed{t_{Q_V}\simeq2{,}96\ \mathrm{s}}$$

À débit constant, la vitesse du piston est constante. La force du ressort, donc la puissance mécanique utile, croît linéairement de zéro à son maximum. La puissance moyenne vaut alors environ 395 W. Le facteur deux entre les durées vient de là.

> [!PIEGE]
> Dans un bilan d’énergie, la durée s’obtient en divisant le travail par la puissance moyenne sur la course.

## B — Interventions sur les échangeurs RRA / RRI

Après le bilan de la réserve d’air, on distingue l’exposition interne, l’exposition locale de la peau et le débit de dose à distance.

## B.1 — Décontamination chimique en TEV

**Rappel de cours.** Un normolitre (NL) mesure une quantité de gaz par le volume qu’elle occuperait dans des conditions de référence. À température constante, la loi de Boyle-Mariotte conserve le produit pression-volume pour une même quantité de gaz.

### Q18

> [!INDICATION]
> Pour chaque contribution à la réserve, calculer le volume ramené à la pression de référence.

> [!INDICATION]
> Vérifier si les deux pressions correspondent à deux réserves ou à deux relevés successifs sur un même réservoir.

#### Solution

**B.1.1 — Réserve d’air**

Le volume annoncé s’explique en comptant deux contributions de 6,0 L, l’une à 300 bar, l’autre à 220 bar. Dans le bilan simplifié de l’exercice, on prend des pressions utiles et une pression de référence de 1 bar.

$$V'_i=V\frac{p_i}{p_0}$$

La première contribution vaut $6{,}0\times300$ NL, soit 1 800 NL. La seconde vaut $6{,}0\times220$ NL, soit 1 320 NL. On les additionne à la même pression de référence.

$$V'=V\frac{p_1+p_2}{p_0}$$

$$\boxed{V'=3\,120\ \mathrm{NL}}$$

> [!PIEGE]
> Pour un seul réservoir passant de 300 à 220 bar, il faudrait soustraire les deux contributions. Le bilan de la page 8 les cumule.

### Q19

> [!INDICATION]
> Diviser la quantité d’air disponible par la consommation d’une tenue. Convertir uniquement la partie décimale de la durée en secondes.

#### Solution

**B.1.2 — Autonomie d’une tenue étanche ventilée**

La tenue étanche ventilée (TEV) consomme 950 NL par minute. À débit constant, le volume consommé pendant la durée $t$ est $Q_{\mathrm{TEV}}t$. En utilisant la totalité théorique de la réserve,

$$t=\frac{V'}{Q_{\mathrm{TEV}}}$$

$$t=\frac{3\,120}{950}\ \mathrm{min}$$

$$t\simeq3{,}2842\ \mathrm{min}$$

La fraction de minute correspond à $0{,}2842\times60$ secondes.

$$\boxed{t\simeq3\ \mathrm{min}\ 17\ \mathrm{s}}$$

> [!METHODE]
> Conserver le quotient en mémoire avant de le convertir. L’arrondi à 3,3 min introduirait déjà une seconde d’écart.

### Q20

> [!INDICATION]
> Dresser la liste de tous les consommateurs alimentés simultanément par la même réserve.

#### Solution

**B.1.3 — Deux tenues et un heaume ventilé**

Les deux tenues consomment chacune 950 NL/min. Le heaume ventilé (HV) ajoute 300 NL/min.

$$Q_{\mathrm{tot}}=2Q_{\mathrm{TEV}}+Q_{\mathrm{HV}}$$

$$Q_{\mathrm{tot}}=2\,200\ \mathrm{NL/min}$$

On utilise la même réserve qu’à la question précédente, en convertissant directement le résultat en secondes.

$$t=\frac{3\,120}{2\,200}\times60\ \mathrm{s}$$

$$t\simeq85{,}1\ \mathrm{s}$$

L’autonomie théorique vaut **1 min 25 s**. Le débit total est supérieur au double du débit d’une tenue. La durée est donc inférieure à la moitié de celle de la Q19, ce qui confirme l’ordre de grandeur.

## B.2 — Incidence dosimétrique

**Rappel de cours.** L’activité en becquerels mesure le nombre moyen de désintégrations par seconde. Une activité volumique rapporte cette activité à un volume d’air. Pour estimer une dose, il faut aussi connaître la durée d’exposition et disposer d’une relation adaptée au mode d’exposition.

### Q21

> [!INDICATION]
> Écrire le produit de l’activité volumique par le temps dans la situation de référence et dans celle de l’incident.

> [!INDICATION]
> La référence est donnée en heures et la durée de l’incident en minutes. Former un rapport sans dimension.

#### Solution

**B.2.1 — Exposition interne**

La LDCA est la limite dérivée de concentration dans l’air. La référence du dossier est une exposition à 1 LDCA pendant 2 000 h pour une dose interne de 20 mSv. Dans les mêmes conditions respiratoires, la dose varie proportionnellement au produit de l’activité volumique par la durée.

$$E_{\mathrm{int}}=E_{\text{réf}}\frac{A_V}{A_{V,\text{réf}}}\frac{t}{t_{\text{réf}}}$$

À 10 LDCA pendant une minute, le facteur lié à l’activité vaut 10 et celui lié au temps vaut $1/(60\times2\,000)$. On convertit les 20 mSv en 20 000 µSv.

$$E_{\mathrm{int}}=20\,000\times\frac{10}{60\times2\,000}\ \mathrm{\mu Sv}$$

$$\boxed{E_{\mathrm{int}}\simeq1{,}7\ \mathrm{\mu Sv}}$$

**Le raisonnement proposé est cohérent.** À 1 LDCA, le repère donne 10 µSv par heure. À 10 LDCA, un soixantième d’heure apporte donc un soixantième de 100 µSv.

### Q22

> [!INDICATION]
> Se demander ce qui fixe l’énergie d’un photon émis lors d’une désexcitation nucléaire. Examiner les positions des pics du spectre.

#### Solution

**B.2.2 — Identification par spectrométrie gamma**

Les niveaux d’énergie d’un noyau sont quantifiés. Lors d’une transition d’un niveau initial vers un niveau plus bas, l’énergie du photon émis correspond, à l’approximation usuelle, à

$$E_\gamma=E_{\mathrm{initial}}-E_{\mathrm{final}}$$

Le spectre gamma comporte donc des **raies caractéristiques**. On compare les énergies de plusieurs raies à celles des radionucléides connus. Les deux valeurs du dossier, 1 173 et 1 333 keV, caractérisent la désintégration du **cobalt 60**.

> [!METHODE]
> L’énergie repère chaque raie. L’aire du pic dépend aussi de l’activité, du temps de comptage et de l’efficacité de mesure.

### Q23

> [!INDICATION]
> Lire l’unité du coefficient au contact pour déterminer l’unité d’activité à employer.

> [!INDICATION]
> Calculer d’abord le débit de dose à la peau. La durée intervient ensuite pour obtenir la dose cumulée.

#### Solution

**B.2.3 — Dose équivalente à la peau**

Le coefficient de référence vaut 0,22 µSv par heure et par becquerel. On convertit les 3,4 MBq en $3{,}4\times10^6$ Bq.

$$\dot H_{\mathrm{peau}}=k_{\mathrm{peau}}A$$

$$\dot H_{\mathrm{peau}}=0{,}22\times3{,}4\times10^6\ \mathrm{\mu Sv/h}$$

$$\dot H_{\mathrm{peau}}=748\ \mathrm{mSv/h}$$

Pour une contamination qui reste deux heures au contact de la peau à activité constante,

$$H_{\mathrm{peau}}=\dot H_{\mathrm{peau}}\,t$$

$$H_{\mathrm{peau}}=748\times2\ \mathrm{mSv}$$

$$\boxed{H_{\mathrm{peau}}=1\,496\ \mathrm{mSv}}$$

> [!PIEGE]
> Le coefficient décrit une contamination au contact. Les débits calculés ensuite à 10 cm et à 1 m correspondent à d’autres géométries. Ils ne permettent pas de remplacer ce coefficient.

### Q24

> [!INDICATION]
> Identifier la grandeur calculée à la Q23 et choisir la référence annuelle qui porte sur le même tissu.

#### Solution

**B.2.4 — Qualification de l’incident**

Il s’agit d’une dose équivalente à la peau. On la compare au repère annuel cutané de 500 mSv utilisé pour le cas étudié. Le rapport vaut

$$r=\frac{H_{\mathrm{peau}}}{H_{\mathrm{limite,peau}}}$$

$$r=\frac{1\,496}{500}$$

$$\boxed{r\simeq2{,}99}$$

En une seule exposition, la peau reçoit **près de trois fois la limite annuelle considérée**. Le corrigé de 2020 en déduit un **événement significatif de radioprotection (ESR)** à déclarer à l’Autorité de sûreté nucléaire (ASN), avec évaluation sur l’échelle INES. Le rapport seul ne fixe aucun niveau INES.

## B.3 — Analyse de l’incident par le PCRP

**Rappel de cours.** La dose absorbée $D$ exprime une énergie déposée par unité de masse, en grays. La dose équivalente $H$ tient compte de la nature du rayonnement, en sieverts. Pour plusieurs rayonnements, on pondère chaque contribution avant de les additionner. Un point au-dessus du symbole indique un débit par unité de temps.

### Q25

> [!INDICATION]
> Comparer les distances de contrôle à la portée des électrons les plus énergétiques. Vérifier dans quelle unité l’énergie entre dans la formule empirique.

> [!INDICATION]
> La relation donne d’abord une masse par unité de surface. Chercher comment la masse volumique de l’air permet de revenir à une longueur.

#### Solution

**B.3.1 — Portée maximale des particules bêta dans l’air**

On note $u$ la valeur numérique de l’énergie maximale en MeV. L’énergie de 318 keV donne $u=0{,}318$. La relation empirique de portée compatible avec la page 10 utilise le logarithme népérien.

$$n=1{,}265-0{,}0954\ln u$$

$$n\simeq1{,}3743$$

Le parcours massique maximal, exprimé en g/cm², est alors

$$R_m=0{,}412\,u^n$$

$$R_m\simeq0{,}0853\ \mathrm{g/cm^2}$$

Pour obtenir la portée dans l’air, on divise par la masse volumique $\rho=1{,}29\times10^{-3}\ \mathrm{g/cm^3}$.

$$R=\frac{R_m}{\rho}$$

$$\boxed{R\simeq66\ \mathrm{cm}}$$

**Une contribution bêta est possible à 10 cm. Elle est exclue à 1 m dans ce modèle.**

> [!PIEGE]
> La portée maximale concerne les électrons les plus énergétiques du spectre. L’activité indique le nombre moyen de désintégrations par seconde.

### Q26

> [!INDICATION]
> Repérer le débit de dose absorbée à 10 cm et appliquer le facteur de pondération radiologique des électrons.

#### Solution

**B.3.2 — Contribution bêta à 10 cm**

À 10 cm, le document donne **3,1 mGy/h** pour 3,4 MBq et une intensité bêta de 100 %. On en déduit le coefficient par unité d’activité pour cette géométrie.

$$k_{\beta,10}=\frac{\dot D_\beta(10\ \mathrm{cm})}{A}$$

$$k_{\beta,10}\simeq0{,}91\ \mathrm{mGy\,h^{-1}\,MBq^{-1}}$$

La page 10 ne donne pas le formulaire qui permettrait de calculer ce coefficient indépendamment. Le passage au débit de dose équivalente utilise $w_{R,\beta}=1$.

$$\dot H_\beta=w_{R,\beta}\dot D_\beta$$

$$\boxed{\dot H_\beta(10\ \mathrm{cm})=3{,}1\ \mathrm{mSv/h}}$$

La pondération égale à un conserve ici la valeur numérique. L’unité change pour indiquer la grandeur considérée.

### Q27

> [!INDICATION]
> Traiter séparément les deux raies à 1 m. Une intensité de 100 % se traduit par une fraction égale à l’unité pour chaque raie.

> [!INDICATION]
> Pour passer à 10 cm, comparer les aires des sphères de même centre qui passent par les deux points de mesure.

#### Solution

**B.3.3 — Contribution gamma à 1 m et à 10 cm**

Le débit de dose dû à une raie est proportionnel à l’activité, à l’énergie du photon et à la probabilité d’émission. Les deux valeurs de la page 10 se retrouvent avec la relation approchée suivante à 1 m. Son coefficient 0,13 n’est pas donné par le dossier : il reproduit ses deux valeurs. On y exprime $A$ en MBq, $E_i$ en MeV et $I_i$ en fraction.

$$\dot D_{\gamma i}(1\ \mathrm{m})\simeq0{,}13\,A\,E_i\,I_i$$

Le coefficient 0,13 donne un débit en µGy/h dans ces unités. Pour la première raie, le calcul fournit $0{,}13\times3{,}4\times1{,}173$ µGy/h. On procède de même pour la seconde.

| Énergie (MeV) | Intensité | Débit à 1 m (µGy/h) |
|---:|---:|---:|
| 1,173 | 100 % | 0,52 |
| 1,333 | 100 % | 0,59 |

Les deux photons peuvent appartenir à une même cascade de désexcitation. On additionne leurs contributions. Pour les photons, $w_{R,\gamma}=1$.

$$\dot H_\gamma(1\ \mathrm{m})\simeq(0{,}52+0{,}59)\ \mathrm{\mu Sv/h}$$

$$\boxed{\dot H_\gamma(1\ \mathrm{m})\simeq1{,}1\ \mathrm{\mu Sv/h}}$$

Pour une source ponctuelle isotrope, les photons se répartissent sur une surface sphérique proportionnelle à $d^2$. Si l’atténuation est négligeable,

$$\dot H_\gamma(d_2)=\dot H_\gamma(d_1)\left(\frac{d_1}{d_2}\right)^2$$

La distance est divisée par dix, donc le débit est multiplié par cent. On garde les deux décimales de la somme à 1 m pour la conversion.

$$\dot H_\gamma(10\ \mathrm{cm})\simeq1{,}11\times100\ \mathrm{\mu Sv/h}$$

$$\boxed{\dot H_\gamma(10\ \mathrm{cm})\simeq111\ \mathrm{\mu Sv/h}}$$

### Q28

> [!INDICATION]
> Préparer une ligne par distance. Pour chaque ligne, identifier les contributions qui atteignent effectivement le point considéré et choisir une seule unité.

#### Solution

**B.3.4 — Débits de dose équivalente cumulés**

À 10 cm, les deux rayonnements interviennent. Les 111 µSv/h des photons représentent 0,111 mSv/h.

$$\dot H_{\beta+\gamma}=\dot H_\beta+\dot H_\gamma$$

$$\dot H_{\beta+\gamma}(10\ \mathrm{cm})\simeq(3{,}1+0{,}111)\ \mathrm{mSv/h}$$

$$\boxed{\dot H_{\beta+\gamma}(10\ \mathrm{cm})\simeq3{,}2\ \mathrm{mSv/h}}$$

À 1 m, la distance dépasse la portée maximale de 66 cm. La contribution bêta est nulle dans le modèle. On conserve le seul débit gamma.

$$\boxed{\dot H_{\beta+\gamma}(1\ \mathrm{m})\simeq1{,}1\ \mathrm{\mu Sv/h}}$$

> [!PIEGE]
> Extrapoler le débit total par la loi en inverse du carré de la distance au-delà de la portée des électrons ferait apparaître à tort une contribution bêta à 1 m.

### Q29

> [!INDICATION]
> Comparer le supplément dû à la contamination au bruit de fond à chaque distance.

> [!INDICATION]
> Puis calculer la part des électrons dans le débit le plus proche. Interpréter séparément le repérage de la contamination et la dose cutanée.

#### Solution

**B.3.5 — Détection et origine de la dose cutanée**

L’ambiance vaut 50 µSv/h. Le rapport du signal supplémentaire au fond est $\dot H_{\mathrm{source}}/\dot H_{\mathrm{ambiance}}$.

| Distance | Supplément (µSv/h) | Rapport au fond | Interprétation du contrôle |
|---|---:|---:|---|
| 1 m | 1,1 | 0,022 | Hausse de 2,2 %, difficile à distinguer |
| 10 cm | environ 3 200 | 64 | Signal nettement supérieur au fond |

Le dossier conclut que **la contamination passe inaperçue à 1 m et se repère facilement à 10 cm** avec un contaminamètre ou un radiamètre adapté. Un seuil de détection chiffré demanderait les caractéristiques de l’appareil et la durée de comptage.

À 10 cm, les électrons représentent une fraction $3{,}1/(3{,}1+0{,}111)$ du débit, soit **environ 97 %**. La courte portée des électrons explique qu’une contamination très pénalisante pour la peau au contact puisse être peu visible à distance. **Les bêta dominent la dose cutanée.** Le pourcentage calculé concerne le point à 10 cm.

## C — Requalification fonctionnelle

Les températures du circuit chaud permettent d’évaluer la puissance évacuée par les échangeurs.

## C.1 — Performance des échangeurs RRA / RRI

**Rappel de cours.** En régime permanent, sans changement d’état et à capacité thermique massique constante, la chaleur cédée par chaque kilogramme de fluide vaut $c_p\Delta\theta$. Pour obtenir une puissance en watts, on la multiplie par le nombre de kilogrammes qui traversent l’échangeur chaque seconde.

### Q30

> [!INDICATION]
> Développer la paroi cylindrique d’un tube en un rectangle. Exprimer sa largeur à partir de la circonférence au diamètre moyen.

> [!INDICATION]
> Calculer la surface associée à une longueur de 2,372 m pour chacun des 479 tubes. Comparer au total du dossier pour identifier la longueur active comptabilisée.

#### Solution

**C.1.1 — Surface d’échange**

Le diamètre moyen de la paroi est

$$D_M=\frac{D_I+D_E}{2}$$

$$D_M=\frac{18+21}{2}\ \mathrm{mm}$$

$$D_M=19{,}5\ \mathrm{mm}$$

La largeur du rectangle est la circonférence $\pi D_M$. Pour une longueur $L$ par tube, la surface latérale du faisceau vaut

$$S_1=N\pi D_M L$$

$$S_1=479\times\pi\times0{,}0195\times2{,}372\ \mathrm{m^2}$$

$$S_1\simeq69{,}6\ \mathrm{m^2}$$

La valeur du dossier correspond à une longueur active totale de $2NL$. On compte donc l’équivalent de deux longueurs de 2,372 m par tube.

$$S=2N\pi D_M L$$

$$\boxed{S\simeq139{,}2\ \mathrm{m^2}}$$

> [!PIEGE]
> Les faces interne et externe d’une paroi sont traversées par le même flux de chaleur. Les additionner compterait l’échange deux fois. Ici, le facteur deux porte sur la longueur active équivalente. Le document fourni ne montre pas l’agencement des tubes.

### Q31

> [!INDICATION]
> Pour obtenir un débit massique en kg/s, écrire les unités du débit volumique et de la masse volumique avant de les combiner.

> [!INDICATION]
> Le fluide chaud se refroidit. Orienter l’écart de température pour compter positivement la puissance cédée.

#### Solution

**C.1.2 — Puissance cédée pour une sortie à 142 °C**

On divise le débit horaire par 3 600.

$$Q_V=\frac{910}{3\,600}\ \mathrm{m^3/s}$$

$$Q_V\simeq0{,}25278\ \mathrm{m^3/s}$$

Avec une masse volumique de 917 kg/m³, le débit massique est

$$Q_M=\rho Q_V$$

$$Q_M\simeq231{,}8\ \mathrm{kg/s}$$

La capacité thermique massique vaut 4,31 kJ par kilogramme et par kelvin, soit 4 310 J par kilogramme et par kelvin. Entre 150 °C et 142 °C, la température diminue de 8 K. Le bilan donne

$$\Phi=Q_M c_p(\theta_{CE}-\theta_{CS})$$

$$\Phi=917\times\frac{910}{3\,600}\times4\,310\times8\ \mathrm{W}$$

$$\Phi\simeq7\,992\,368\ \mathrm{W}$$

$$\boxed{\Phi\simeq8{,}0\ \mathrm{MW}}$$

> [!METHODE]
> Garder le quotient exact pour les calculs. Pour vérifier l’ordre de grandeur, remarquer que le produit du débit massique par la capacité thermique massique vaut près de 1 MW par kelvin.

### Q32

> [!INDICATION]
> Identifier le seul facteur du bilan thermique qui change lorsque la sortie passe de 142 °C à 140 °C.

#### Solution

**C.1.3 — Puissance de référence pour une sortie à 140 °C**

À débit et propriétés de l’eau inchangés, la puissance cédée est proportionnelle à la chute de température. L’entrée reste à 150 °C. La sortie de référence à 140 °C donne une chute de 10 K.

$$\Phi'=Q_M c_p(\theta_{CE}-\theta'_{CS})$$

$$\Phi'=917\times\frac{910}{3\,600}\times4\,310\times10\ \mathrm{W}$$

$$\Phi'\simeq9\,990\,460\ \mathrm{W}$$

$$\boxed{\Phi'\simeq10{,}0\ \mathrm{MW}}$$

Le rapport des puissances est bien $10/8$. La sortie la plus froide correspond au transfert thermique le plus élevé.

### Q33

> [!INDICATION]
> Choisir comme dénominateur la performance attendue de l’échangeur propre. Simplifier le rapport avant de remplacer les puissances par leurs valeurs.

#### Solution

**C.1.4 — Perte de performance**

La perte absolue de puissance est proche de 2 MW. Pour l’exprimer en fraction de la puissance de référence, on écrit

$$\delta=\frac{\Phi'-\Phi}{\Phi'}$$

Les deux puissances ont le même facteur $Q_M c_p$, qui se simplifie.

$$\delta=\frac{10-8}{10}$$

$$\boxed{\delta=20\,\%}$$

À débit égal, la température de sortie dépasse de 2 °C la valeur attendue. **Le nettoyage doit rétablir les performances des échangeurs** pour assurer le refroidissement, fonction fondamentale de sûreté.

> [!PIEGE]
> La hausse nécessaire pour passer de 8 à 10 MW représente 25 % de 8 MW. La question mesure la perte depuis 10 MW. Les deux pourcentages ont des dénominateurs différents.

## C.2 — Réglage du robinet RRA 013 VP

Le débit relatif et la course relative sont deux grandeurs sans dimension. Leur correspondance dépend de la caractéristique de la vanne.

### Q34

> [!INDICATION]
> Rapporter le débit demandé au débit de contour. Sur une caractéristique donnant le débit en fonction de la course, partir de l’axe des débits.

> [!INDICATION]
> Après lecture de la course relative, revenir à une longueur en utilisant la course maximale déterminée dans la partie A.

#### Solution

**C.2 — Course pour le débit demandé**

Pour un débit demandé de 300 m³/h et un débit de contour de 910 m³/h, la fraction recherchée est

$$r_Q=\frac{Q_V}{Q_{V,\mathrm{contour}}}$$

$$r_Q=\frac{300}{910}$$

$$r_Q\simeq33\,\%$$

Sur la caractéristique, il faudrait rejoindre la courbe à cette ordonnée puis projeter le point sur l’axe des courses. La page 12 fournit directement la correspondance **33 % de débit pour 10 % de course**. Elle permet d’utiliser ce point sans supposer que la caractéristique est linéaire.

$$h=r_h h_{\max}$$

$$h=0{,}10\times84{,}0\ \mathrm{mm}$$

$$\boxed{h=8{,}4\ \mathrm{mm}}$$

## Bilan

- **Dosimétrie prévisionnelle.** Sommer par personne, puis pour l’équipe. La rotation abaisse la plus grande dose individuelle à 771 µSv et conserve les 2 143 H·µSv collectifs.
- **Contrôle et mécanique.** Dessiner le trajet de l’onde, les forces sur le volant ou l’effort en fonction de la course permet de justifier chacun des facteurs deux rencontrés en partie A.
- **Incident de contamination.** Situer la mesure par rapport à la portée des électrons et au bruit de fond. Un faible supplément à 1 m reste compatible avec une dose cutanée élevée au contact.
- **Requalification.** Vérifier la puissance sur le côté chaud, choisir la référence du pourcentage de perte et utiliser la caractéristique du robinet. Le nettoyage vise à retrouver les 10 MW attendus. La course correspondant au débit demandé vaut 8,4 mm.
