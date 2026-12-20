# BTS CRSA — e4 bts crsa juin sujet 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dd4be4bc1d4491475008854053201c98a2908d0e#diff-5dff823cab2dfd277f40cbf7a1267521a7ea5886a0d2ce544103a0dd93bfe0f8) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système automatique dure 4 h 30, avec calculatrice autorisée. Les 23 questions portent sur une assembleuse de trappes de visite pour combles. Les documents réponse se trouvent aux pages 19 à 25. Les réponses à inscrire dans les schémas sont données ici sous forme de séquences, de plages horaires et de repères à reporter.

- La partie 1 (Q1–Q2) compare des procédés pour concilier l’assemblage, l’étanchéité et l’aspect de la trappe.
- La partie 2 (Q3–Q11) suit trois processus successifs. Elle mobilise les antériorités, les chronogrammes, le TRS et le calcul d’une marge annuelle.
- La partie 3 (Q12) associe le calcul de masse à la lecture de deux abaques de manutention.
- La partie 4 (Q13–Q23) enchaîne l’implantation des agrafeuses, le pressage, l’analyse des risques, la préhension et l’enveloppe de travail du robot.

Les calculs directs de cadence, de masse, d’entraxe et de coût se traitent avec les seules données chiffrées. Réserver du temps aux documents réponse 3, 5, 6 et 7 pour suivre une pièce de bout en bout, repérer les surfaces d’appui, tracer le point de dépose et justifier le choix des protections. Chercher chaque réponse avant d’ouvrir l’indication, puis expliquer le résultat en une phrase avant de passer à la suite.

## Partie 1 — Procédés d’assemblages

Le couvre-joint forme le bord visible de la trappe installée. Dans le tableau multicritère, chaque colonne décrit une propriété à vérifier séparément. La continuité d’un joint dépend de toute la ligne de contact. L’ancrage d’une fixation mécanique s’examine localement autour de la tige ou de la tête.

**Rappel de cours.** Un procédé peut réduire un risque et en introduire un autre. Lors d’une comparaison, relier chaque phénomène à l’outil, au consommable ou au mouvement qui peut le produire.

### Q1

> [!INDICATION]
> Lire les intitulés littéralement. Pour chaque procédé, décider si le dispositif reste apparent et s’il ferme toute la jonction. Identifier ensuite les phénomènes dangereux liés à l’outil ou au produit.

#### Solution

Dans le document réponse 1, « Oui » indique la présence de la propriété ou du phénomène nommé dans la colonne. La comparaison porte sur des dispositifs usuels, avec fixation mécanique apparente et dépôt de colle entre les pièces.

| Procédé | Dispositif d’assemblage visible | Étanchéité à l’air | Projection | Perforation ou piqûre | Risque chimique |
|---|---|---|---|---|---|
| Agrafage | Oui | Non | Oui | Oui | Non |
| Clouage | Oui | Non | Oui | Oui | Non |
| Collage par cordon continu | Non | Oui | Non | Non | Oui |
| Vissage | Oui | Non | Non | Oui | Non |

Les agrafes, les clous et les vis réalisent des fixations ponctuelles. L’agrafage et le clouage peuvent projeter un élément pointu. Au vissage, la pointe de la vis ou l’embout peut blesser. Le cordon continu masque la colle dans le joint et obture le passage d’air. Son application expose au produit de collage.

> [!METHODE]
> Une colonne « dispositif visible » se lit comme une question de présence. Ce critère se compare ensuite à l’exigence esthétique du cahier des charges.

### Q2

> [!INDICATION]
> Repérer la face visible après la pose. Quel procédé peut assurer une liaison sur tout le pourtour en laissant cette face intacte malgré la faible épaisseur du couvre-joint ?

#### Solution

**Coller la rehausse sur le couvre-joint par un cordon continu.** Le cordon se trouve entre les deux pièces et assure l’étanchéité de leur jonction. Le couvre-joint de 5 mm conserve une face apparente sans tête de fixation. Le maintien en pression réalise le contact sur les quatre côtés pendant le collage.

## Partie 2 — Processus de fabrication

Repérer trois grandeurs temporelles aide à lire les documents. La durée d’une tâche correspond à la largeur de sa barre. Le temps de traversée suit une pièce depuis l’entrée jusqu’à sa sortie. La période de production est le temps qui sépare deux occurrences d’une même opération en régime établi.

**Rappel de cours.** Dans une séquence, les durées s’additionnent. Dans une bifurcation suivie d’une jonction, l’opération suivante attend la branche la plus longue. Le TRS est la fraction de la production théorique effectivement réalisée sur la durée de référence. La conversion des heures en secondes doit être faite avant de diviser par un cycle exprimé en secondes.

### Q3

> [!INDICATION]
> Suivre successivement la rehausse, le cadre, puis la trappe finie. À quel moment chacun de ces ensembles existe-t-il ?

> [!INDICATION]
> Repérer les deux éléments qui doivent être prêts avant le collage en Z2. Utiliser les trois actions déjà imprimées pour caler la fin de la chaîne.

#### Solution

Sur le document réponse 1, de haut en bas dans la colonne gauche, puis dans la colonne droite, inscrire la séquence suivante.

1. **T1** — Positionner les éléments de rehausse.
2. **T2** — Assembler les éléments de rehausse par agrafage.
3. **T6** — Positionner le couvre-joint à assembler à la rehausse.
4. **T4** — Transférer la rehausse de Z1 vers Z2.
5. **T9** — Assembler la rehausse et le couvre-joint.
6. **T7** — Transférer le cadre de Z2 vers Z3.
7. **T8** — Déposer le fond dans le cadre.
8. **T5** — Assembler l’isolant sur le fond.
9. **T3** — Palettiser la trappe de visite.

Le couvre-joint est prêt à recevoir la rehausse à son arrivée en Z2.

L’antériorité indispensable est la réunion de la rehausse et du couvre-joint avant T9. Si le transfert T4 s’achève en position d’attente laissant l’accès au poste, il est aussi possible de placer T6 après T4. La séquence retenue est celle où la rehausse est présentée directement au couvre-joint déjà en place.

> [!METHODE]
> Dans une suite de tâches, nommer l’objet transféré et son état à chaque étape. La rehausse qui entre en Z2 est déjà agrafée. Le cadre qui en sort comporte le couvre-joint.

### Q4

> [!INDICATION]
> Chercher quelles tâches peuvent se recouvrir dans le processus 1. Déduire de cette lecture quelles durées interviennent entre le lancement et la fin du cycle.

#### Solution

Avec $t_i$ la durée de la tâche Ti, les neuf tâches successives donnent

$$
T_{\mathrm{cy1}}=\sum_{i=1}^{9}t_i
$$

$$
T_{\mathrm{cy1}}=(30+40+40+8+20+10+10+10+50)\,\mathrm{s}
$$

$$
\boxed{T_{\mathrm{cy1}}=218\,\mathrm{s}}
$$

### Q5

> [!INDICATION]
> Convertir la durée annuelle dans l’unité du cycle. Calculer combien de cycles théoriques elle contient, puis appliquer la définition du TRS et dénombrer les trappes complètes.

#### Solution

Le temps de production annuel planifié est

$$
T_a=47\times 35\times 3\,600\,\mathrm{s}
$$

$$
T_a=5\,922\,000\,\mathrm{s}
$$

On compte des trappes entières avec le taux de rendement synthétique $\mathrm{TRS}$.

$$
N_1=\left\lfloor\frac{\mathrm{TRS}\,T_a}{T_{\mathrm{cy1}}}\right\rfloor
$$

$$
N_1=\left\lfloor\frac{0{,}82\times5\,922\,000}{218}\right\rfloor
$$

$$
\boxed{N_1=22\,275}
$$

**Il manque 1 000 trappes par an pour atteindre l’objectif de 23 275.**

> [!PIEGE]
> Appliquer le TRS à la production sur la durée annuelle. Déduire un taux d’occupation des opérateurs demanderait de calculer leurs tâches manuelles séparément.

### Q6

> [!INDICATION]
> Sur le document ressource 1, repérer deux débuts consécutifs de T1. Lire la période dans cet intervalle en incluant les lignes de transfert.

> [!INDICATION]
> Repérer les deux branches qui démarrent ensemble. Dans l’expression littérale, faire apparaître le temps écoulé quand ces deux branches sont terminées, puis les tâches qui suivent.

#### Solution

Sur le chronogramme du document ressource 1, la séquence T1, T2 en Z1 se déroule en même temps que T8, T5, T3 en Z3. Ces deux séquences durent chacune 70 s. On lit ensuite successivement T6, T4, T9 et T7 avant le début de la T1 suivante.

$$
T_{\mathrm{cy2}}=\max(t_1+t_2,\,t_8+t_5+t_3)+t_6+t_4+t_9+t_7
$$

$$
T_{\mathrm{cy2}}=(70+10+8+50+10)\,\mathrm{s}
$$

$$
\boxed{T_{\mathrm{cy2}}=148\,\mathrm{s}}
$$

La seconde branche commence par la dépose du fond d’une trappe déjà transférée au poste aval. La zone Z1 reste inactive de 70 à 148 s. Sur le chronogramme, le décalage d’un début de T1 au suivant comprend aussi l’évacuation du cadre par T7, car le nouveau départ est placé à la fin de ce transfert.

> [!METHODE]
> Pour retrouver un cycle, choisir une tâche témoin puis vérifier l’intervalle obtenu sur une seconde ligne du chronogramme. Les temps morts sur une ligne peuvent être occupés par des tâches sur une autre.

### Q7

> [!INDICATION]
> Reprendre l’expression de la production annuelle et identifier le seul paramètre de calcul qui change entre les deux processus.

#### Solution

$$
N_2=\left\lfloor\frac{\mathrm{TRS}\,T_a}{T_{\mathrm{cy2}}}\right\rfloor
$$

$$
N_2=\left\lfloor\frac{0{,}82\times5\,922\,000}{148}\right\rfloor
$$

$$
\boxed{N_2=32\,811}
$$

**La production annuelle dépasse l’objectif de 9 536 trappes.**

### Q8

> [!INDICATION]
> Surligner exclusivement les tâches manuelles au document ressource 1. Repérer celles qui se chevauchent au début de la période.

> [!INDICATION]
> Fixer d’abord les tâches imposées à chacun des deux opérateurs. Pour celles qui restent, vérifier sur le chronogramme qu’une affectation à l’un ou à l’autre ne crée aucun chevauchement.

#### Solution

De 0 à 30 s, **T1 se déroule en même temps que T8 (0 à 10 s), puis T5 (10 à 30 s)**. Ces tâches sont manuelles et se font sur deux postes. Deux opérateurs sont donc nécessaires au minimum. Comme l’opérateur 1 réalise T1, l’opérateur 2 doit réaliser T8 et T5. Les deux opérateurs sont disponibles pour T3 de 30 à 70 s et pour T6 de 70 à 80 s. Chacune de ces deux affectations est libre.

| Solution | Opérateur 1 | Opérateur 2 |
|---|---|---|
| 1 | T1 | T8, T5, T3, T6 |
| 2 | T1, T3 | T8, T5, T6 |
| 3 | T1, T6 | T8, T5, T3 |
| 4 | T1, T3, T6 | T8, T5 |

La solution 3 fixe l’opérateur 1 en Z1 et Z2 et l’opérateur 2 en Z3, comme le prévoit le processus suivant.

> [!METHODE]
> Un recouvrement de tâches manuelles impose une borne inférieure sur les effectifs. Un tableau d’affectation qui respecte chaque créneau prouve que cet effectif suffit.

### Q9

> [!INDICATION]
> Placer les deux pointes de la flèche au même stade de fabrication pour deux trappes successives. Déterminer d’abord la durée représentée par une petite case.

#### Solution

Sur la ligne T1 du Gantt du document réponse 3, tracer une flèche du début de A au début de A + 1. La flèche couvre 15 petites cases de 5 s. La zone Z1 est libérée après T1, T2 et T41.

$$
T_{\mathrm{cy3}}=t_1+t_2+t_{41}
$$

$$
\boxed{T_{\mathrm{cy3}}=75\,\mathrm{s}}
$$

Les deux débuts de T1 sont à 0 s et 75 s. Le premier déplacement, T41, suffit à libérer Z1 pour le cycle suivant. Une fois en zone tampon, la rehausse peut attendre la disponibilité de Z2 pendant que Z1 traite A + 1.

### Q10

> [!INDICATION]
> Étiqueter les barres avec le numéro de la trappe. Après T2 de A, suivre cette pièce jusqu’au tampon et repérer le premier transfert utilisable par cette même pièce vers Z2.

> [!INDICATION]
> Vérifier les deux antériorités de T42. Une fois A arrivée en Z3, utiliser aussi le tableau des durées pour terminer la lecture si la dernière barre atteint le bord de la grille.

#### Solution

Sur le Gantt, suivre la rehausse A jusqu’en ZT, puis le cadre et la trappe jusqu’à la palettisation. Pour entrer en Z2 par T42, A attend que son couvre-joint soit positionné par T6. Les créneaux à noircir sont les suivants, avec l’origine au début de T1 de A.

| Tâche pour A | Début (s) | Fin (s) |
|---|---:|---:|
| T1, déjà noircie | 0 | 30 |
| T2, déjà noircie | 30 | 70 |
| T41 | 70 | 75 |
| T6 | 105 | 115 |
| T42 | 115 | 120 |
| T9 | 120 | 170 |
| T7 | 170 | 180 |
| T8 | 180 | 190 |
| T5 | 190 | 210 |
| T3 | 210 | 250 |

La grille s’arrête à 240 s. Noircir le créneau visible de T3 de 210 à 240 s et prolonger sa lecture de 10 s puisque T3 dure 40 s. **En suivant le planning fourni, la trappe A est palettisée 250 s après le lancement de sa fabrication.** Dans un démarrage à vide replanifié, avec T6 réalisée pendant T2 et les zones aval disponibles, T42 pourrait démarrer dès 75 s et T3 finir à 210 s.

La rehausse A reste au tampon de 75 à 115 s. Le T42 déjà grisé à 40 s ne peut lui appartenir, puisque T2 n’est alors pas terminée. Le T3 qui commence à 135 s concerne une trappe précédente. Le diagramme du document ressource 2 subordonne aussi T7 à la fin de ce T3 (175 s) : le tracé, qui place T7 de A à 170 s, ne respecte donc pas cette précédence, et la lecture stricte donnerait 255 s. Garder les créneaux du document réponse donne un délai de traversée qui inclut l’attente en ZT.

> [!PIEGE]
> Le Gantt en régime établi fait apparaître des opérations aval dès les premières secondes. Vérifier à quelle trappe chacune appartient avant de la surligner.

### Q11

> [!INDICATION]
> Multiplier chaque volume de trappes par la marge d’une vente. Quel calcul permet de vérifier le gain en utilisant seulement la variation du volume vendu ?

#### Solution

À volumes vendus égaux aux volumes indiqués dans l’énoncé, la marge annuelle $M_i$ est le produit du nombre $N_i$ de trappes par la marge unitaire $m_u$ de 7,69 € HT.

$$
M_i=N_i\,m_u
$$

$$
\boxed{M_2=252\,316{,}59\,\text{€ HT}}
$$

$$
\boxed{M_3=497\,904{,}43\,\text{€ HT}}
$$

$$
\Delta M=M_3-M_2
$$

$$
\boxed{\Delta M=245\,587{,}84\,\text{€ HT par an}}
$$

On peut vérifier le gain en calculant la marge sur les 31 936 ventes supplémentaires. La capacité annuelle et les ventes annuelles doivent coïncider pour que ce gain soit effectivement réalisé.

## Partie 3 — Ergonomie du poste d’assemblage des rehausses

**Rappel de cours.** La masse volumique est le rapport entre la masse et le volume. Le volume d’une planche s’obtient en multipliant ses trois dimensions dans une même unité. Les abaques du sujet distinguent ensuite la charge soulevée d’un seul geste et la charge cumulée sur une journée.

### Q12

> [!INDICATION]
> Calculer le volume de chaque type de planche. Compter ensuite combien d’exemplaires de chaque type passent par les mains de l’opérateur.

> [!INDICATION]
> Sur la figure supérieure, chercher la zone correspondant à la hauteur de tête et à un bras tendu. Sur la figure inférieure, placer un point avec le tonnage total en abscisse et la masse par prise en ordonnée.

#### Solution

Pour une planche d’aggloméré de longueur $L$, de hauteur $h$ et d’épaisseur $e$, la masse vaut

$$
m=\rho_{\mathrm{agglo}}Lhe
$$

Avec $h=0{,}500\,\mathrm{m}$, $e=0{,}015\,\mathrm{m}$ et $\rho_{\mathrm{agglo}}=600\,\mathrm{kg\,m^{-3}}$, les résultats sont

$$
m_{550}=600\times0{,}550\times0{,}500\times0{,}015\,\mathrm{kg}
$$

$$
\boxed{m_{550}=2{,}475\,\mathrm{kg}}
$$

$$
m_{420}=600\times0{,}420\times0{,}500\times0{,}015\,\mathrm{kg}
$$

$$
\boxed{m_{420}=1{,}890\,\mathrm{kg}}
$$

Chaque trappe nécessite deux éléments de chaque longueur. La masse totale soulevée en une journée est

$$
M_{\mathrm{jour}}=275(2m_{550}+2m_{420})
$$

$$
\boxed{M_{\mathrm{jour}}=2\,400{,}75\,\mathrm{kg}}
$$

À hauteur de tête et à bout de bras, le document ressource 3 donne 5 kg pour les hommes et 3 kg pour les femmes. Les deux planches sont sous ces limites. Sur l’abaque de tonnage journalier, le point à 2,40 t/j et 2,475 kg par prise appartient à la zone acceptable pour les femmes et pour les hommes. Le point correspondant à la planche courte est également dans les zones acceptables. **Les deux critères du document ressource 3 sont satisfaits.**

Une rehausse nécessite quatre prises et la journée comporte donc 1 100 prises. La masse cumulée sert à placer le point sur l’abaque inférieur. La masse de 2,475 kg, la plus élevée pour une seule prise, donne le point à examiner en priorité à ce tonnage.

> [!PIEGE]
> Pour l’abaque inférieur, le point de lecture associe la masse de la planche prise à la charge cumulée sur l’ensemble de la journée. Les valeurs sur les deux axes n’ont pas la même unité.

## Partie 4 — Procédés d’assemblages et palettisation

Cette partie passe d’une géométrie d’assemblage à deux vérifications différentes de la palettisation. D’abord le préhenseur doit entrer dans l’espace entre les trappes. Ensuite le robot doit amener le centre de l’outil jusqu’à la pose demandée.

**Rappels de cours.** La pression est une force rapportée à une surface. Un effort appliqué par un actionneur peut donc rester important même avec une faible pression moyenne sur une grande surface. L’énergie d’un corps en translation dépend du carré de sa vitesse. Pour un solide préhensible par pince, l’équilibre exige que la prise résiste à la fois au poids, aux effets de l’accélération et au moment lié à l’excentration de la charge. La position accessible d’un outil se vérifie dans le repère du robot et dépend de l’ensemble des coordonnées.

### Q13

> [!INDICATION]
> Placer d’abord les deux agrafes extrêmes. Compter les espaces à partager entre les deux centres, puis ajouter les entraxes successifs à partir du premier centre.

#### Solution

Pour une hauteur $H$ et $n$ agrafes, la distance entre les centres des deux agrafes extrêmes vaut $H-2DA$. Il y a $n-1$ intervalles entre ces centres.

$$
EA=\frac{H-2DA}{n-1}
$$

| Hauteur de rehausse (mm) | $DA$ (mm) | $EA$ (mm) | Nombre d’agrafes |
|---:|---:|---:|---:|
| 200 | 20 | 160 | 2 |
| 300 | 20 | 130 | 3 |
| 400 | 20 | 180 | 3 |
| 500 | 20 | $460/3\approx153{,}33$ | 4 |

La position du centre de l’agrafe de rang $k$, mesurée depuis le bas, est

$$
z_k=DA+(k-1)EA
$$

| Hauteur de rehausse (mm) | 1re agrafe (mm) | 2e agrafe (mm) | 3e agrafe (mm) | 4e agrafe (mm) |
|---:|---:|---:|---:|---:|
| 200 | 20 | 180 | — | — |
| 300 | 20 | 150 | 280 | — |
| 400 | 20 | 200 | 380 | — |
| 500 | 20 | 173,33 | 326,67 | 480 |

### Q14

> [!INDICATION]
> Réunir dans une seule liste les positions depuis le bas pour tous les formats. Une position commune peut être desservie par la même agrafeuse.

> [!INDICATION]
> Trier les positions distinctes avant de calculer les écarts. Comparer le plus petit écart à l’encombrement d’un outil fixé au même angle.

#### Solution

Les hauteurs d’agrafage différentes à couvrir sont 20, 150, 173,33, 180, 200, 280, 326,67, 380 et 480 mm, en arrondissant les valeurs fractionnaires. La position 20 mm est commune aux quatre formats. Il faut donc **neuf agrafeuses fixes par angle**.

Parmi les écarts successifs des positions triées, le plus petit sépare la deuxième agrafe du format 500 mm de la deuxième du format 200 mm.

$$
d_{\min}=\left(180-\left(20+\frac{460}{3}\right)\right)\,\mathrm{mm}
$$

$$
\boxed{d_{\min}\approx6{,}67\,\mathrm{mm}}
$$

La plus petite des trois dimensions de l’agrafeuse vaut 70 mm. Les corps des agrafeuses fixes, alignées sur le même angle, se gêneraient à un tel écart. **La solution 1 est écartée.**

> [!METHODE]
> Pour contrôler un outillage multiformat implanté à demeure, superposer les positions de toutes les variantes. Un petit écart entre deux formats peut empêcher le montage même si les entraxes de chaque format sont grands.

### Q15

> [!INDICATION]
> Pour chaque solution, multiplier les quantités nécessaires aux quatre angles par les prix unitaires du document ressource 4. Additionner en incluant l’équipement de positionnement.

#### Solution

En notant $p_a$, $p_d$, $p_r$ et $p_x$ les prix unitaires de l’agrafeuse, du distributeur, du réglage manuel et de l’axe numérique, les coûts sont

$$
C_2=16p_a+4p_d+4p_r
$$

$$
C_2=(16\times570+4\times85+4\times350)\,\text{€ HT}
$$

$$
\boxed{C_2=10\,860\,\text{€ HT}}
$$

$$
C_3=4p_a+p_d+p_x
$$

$$
C_3=(4\times570+85+2\,530)\,\text{€ HT}
$$

$$
\boxed{C_3=4\,895\,\text{€ HT}}
$$

**Retenir la solution 3, qui économise 5 965 € HT sur les composants et positionne simultanément les quatre agrafeuses.**

### Q16

> [!INDICATION]
> Regarder le cadre en vue de dessus. Quels rectangles du bois de la rehausse touchent réellement le couvre-joint ? En déduire la surface à utiliser avec la pression.

> [!INDICATION]
> Convertir la pression de collage en newtons par mètre carré, puis calculer l’effort. Comparer séparément l’effort et la pression aux seuils donnés.

#### Solution

La surface de collage est la somme des quatre surfaces d’appui au bas des planches, chacune de largeur égale à l’épaisseur $e$ de l’aggloméré.

$$
S=2e(L_{\mathrm{long}}+L_{\mathrm{court}})
$$

$$
S=2\times15\times(550+420)\,\mathrm{mm^2}
$$

$$
\boxed{S=0{,}0291\,\mathrm{m^2}}
$$

La pression nominale $p$ de $1\,000\,\mathrm{daN\,m^{-2}}$ vaut $10\,000\,\mathrm{N\,m^{-2}}$. L’effort de pressage est

$$
F=pS
$$

$$
\boxed{F_{\mathrm{nom}}=291\,\mathrm{N}}
$$

La tolérance de 5 % donne un effort compris entre 276,45 N et 305,55 N. La pression moyenne nominale sur le joint vaut $1\,\mathrm{N\,cm^{-2}}$. Même au bas de la tolérance, l’effort dépasse 75 N. **Le pressage en Z2 présente un risque d’écrasement.**

La géométrie des angles donne un contour extérieur de 550 mm par 450 mm et un contour intérieur de 520 mm par 420 mm. Le couvre-joint déborde à l’extérieur et son ouverture de 500 mm par 400 mm tient à l’intérieur de ce contour. On retrouve donc la même surface en soustrayant les aires des deux rectangles de la rehausse. La pression calculée est celle du joint et la pression locale sur une main coincée dépendrait de la surface de contact avec la main.

> [!METHODE]
> Délimiter la zone de contact avant d’appliquer la relation entre effort et pression. Les parties du couvre-joint situées de part et d’autre de l’appui de la rehausse sont libres.

### Q17

> [!INDICATION]
> Prendre la masse indiquée pour tout l’équipage mobile. Appliquer la formule de l’énergie cinétique avec la vitesse horizontale en unités SI.

#### Solution

L’énergie cinétique en translation horizontale vaut

$$
E_c=\frac12 mv^2
$$

$$
E_c=\frac12\times36\times0{,}5^2\,\mathrm{J}
$$

$$
\boxed{E_c=4{,}5\,\mathrm{J}}
$$

Cette énergie dépasse le seuil de 4 J donné par l’énoncé. **Le déplacement horizontal présente un risque de choc, notamment à l’approche de Z2.**

> [!PIEGE]
> Employer les données de masse et de vitesse relatives au déplacement étudié. La masse des planches calculée pour la manutention ne représente pas la masse entraînée par le mécanisme de transfert.

### Q18

> [!INDICATION]
> Reprendre la trajectoire en U phase par phase. Chercher où une main peut être coincée lors des prises et des descentes, et où un organe en déplacement peut heurter un opérateur.

#### Solution

Cocher les cases suivantes, en comptant le choc horizontal dans la ligne « Transfert », y compris à l’arrivée en Z2.

| Zone ou phase | Écrasement | Choc | Projection | Coupure | Happement |
|---|:---:|:---:|:---:|:---:|:---:|
| ZT | × | | | | |
| Transfert de ZT vers Z2 | | × | | | |
| Z2 | × | | | | |

En ZT, une main peut être prise entre le préhenseur descendant et la rehausse au moment de la prise. En transfert, l’énergie de translation dépasse le seuil de choc. En Z2, la descente et le pressage créent un point d’écrasement. La présence d’un point de coincement pendant la translation ou d’un élément susceptible de happer dépend de l’implantation et du détail du préhenseur.

### Q19

> [!INDICATION]
> Lire la cote de jeu sur la vue de palettisation à la page 5. Pour chaque outil, repérer la partie qui pourrait occuper ce jeu quand la trappe voisine est déjà en place.

> [!INDICATION]
> Comparer aussi le nombre de planches prises, la position des mors par rapport à l’isolant et la direction de la force de serrage.

#### Solution

La page 5 impose un jeu de $20^{+1}_{0}\,\mathrm{mm}$ entre deux rehausses voisines. On compare ce jeu à l’encombrement latéral du préhenseur lorsqu’il se trouve entre deux trappes.

| Solution du document ressource 5 | Avantages | Inconvénients pour la palettisation |
|---|---|---|
| **S1 — Ventouse(s)** | Une seule face extérieure suffit pour la prise. | Encombrement de 125 mm du côté saisi, incompatible avec le passage entre trappes. La tenue dépend de l’état de surface et du maintien du vide. |
| **S2 — Pincement par pince** | Prise par le haut d’une paroi. L’encombrement extérieur de 14 mm tient dans le jeu. | Une seule planche porte la trappe sur le schéma. La prise est excentrée et sollicite les angles. |
| **S3 — Pince par l’extérieur** | Prise centrée sur deux parois. Les 18 mm par côté tiennent dans le jeu nominal. | Marge nominale de 2 mm du côté d’une trappe voisine. Vérifier le passage des mors ouverts et l’effort appliqué au cadre. |
| **S4 — Pince par l’intérieur** | Prise par le haut, entièrement entre les parois de rehausse. Le jeu extérieur reste disponible. | La pression des mors tend à écarter les parois. Le dégagement au-dessus de l’isolant est à contrôler. |
| **S5 — Pincement par vérins à l’extérieur** | Deux parois pincées localement, avec une prise répartie. | Les vérins dépassent de 90 mm sur les côtés et ne passent pas dans le jeu entre trappes. |
| **S6 — Pincement par vérins à l’intérieur** | Deux parois pincées localement. Le débord extérieur de 14 mm laisse 6 mm de marge nominale. | L’outil doit entrer au-dessus de l’isolant. Les mors et leur course doivent être adaptés au cadre. |

Les valeurs de 2 mm et 6 mm sont les écarts entre le jeu minimal et le débord de l’outil représenté. Elles servent à éliminer des implantations trop larges. Une simulation ou un essai doit encore vérifier la trajectoire d’approche, le mouvement des mors et le retrait de l’outil entre les trappes.

### Q20

> [!INDICATION]
> Associer chaque face extérieure à la face intérieure opposée de la même planche. Suivre ensuite la direction de chacune des forces exercées par les mors.

> [!INDICATION]
> Pour évaluer le risque aux angles, repérer sur la page 9 l’orientation des pattes des agrafes. Demander où se referme l’effort de serrage dans chacune des configurations.

#### Solution

Sur la vue de dessus du document réponse 5, les grandes planches portent les faces 1/5 et 3/7. Les petites planches portent les faces 2/6 et 4/8. Les pattes des agrafes traversent les grandes planches vers les extrémités des petites. Les contacts s’analysent ainsi.

| Solution | Surfaces de prise et effet du serrage |
|---|---|
| **S1** | **Aucune.** La ventouse agit sur une seule face, sans réaction opposée. Sur 1 ou 3, elle tire la grande planche dans l’axe des pattes (arrachement). Sur 2 ou 4, elle tire la petite planche transversalement (cisaillement). La prise sur une seule planche laisse aussi les angles transmettre le poids du reste de la trappe. |
| **S2** | Les deux faces d’une même planche. **Convient : 1 et 5 ou 3 et 7**, le serrage se faisant dans l’axe des pattes. Sur 2 et 6 ou 4 et 8, le serrage cisaille les agrafes, comme en S3. Le pincement est local, mais les angles restent sollicités par la prise excentrée. |
| **S3** | Prendre les faces **1 et 3** pour resserrer les grandes planches contre les chants des petites. Un serrage sur 2 et 4 solliciterait les agrafes en cisaillement. |
| **S4** | **Aucune.** Les faces 5 et 7 donnent un effort d’écartement qui favorise l’arrachement. Les faces 6 et 8 écartent les petites planches et sollicitent les pattes en cisaillement. |
| **S5** | Pincer simultanément les couples **1/5 et 3/7**. Un outil orienté et réglé pour les petites planches pince les couples **2/6 et 4/8**, qui cisaillent les agrafes. Le serrage se referme dans l’épaisseur de chaque planche. L’encombrement écarte S5. |
| **S6** | Les mêmes couples de faces qu’en S5. Les appuis extérieurs reprennent la poussée des vérins placés à l’intérieur, ce qui évite d’écarter les planches au serrage. |

**Retenir S6**, par exemple en pinçant simultanément les couples 1/5 et 3/7. Cette prise répartit la charge sur deux côtés et respecte le jeu de palettisation. S2 serre les mêmes faces, mais sur une seule planche avec une prise excentrée : elle est écartée. **S3 sur 1 et 3 est une autre possibilité** si le dégagement des mors et l’effort de serrage sont vérifiés. Pour ces deux solutions, la résistance des assemblages aux efforts de levage reste à vérifier.

Lorsque des mors appuient sur les deux faces de la même planche, leur effort normal est repris localement par l’épaisseur du bois. Une pince qui pousse deux parois de l’intérieur sollicite les assemblages par l’intermédiaire des parois. En levage, la tenue dépend encore du frottement des mors et de la manière dont les autres planches, le couvre-joint, le fond et l’isolant transmettent leurs charges. Les schémas permettent de comparer les solutions sur le serrage. Ils ne fournissent pas les efforts admissibles des joints ni les accélérations de manipulation.

> [!METHODE]
> Pour analyser une pince, suivre les deux forces horizontales des mors, puis les forces verticales qui soutiennent la charge. Les composants traversés par ces deux chemins d’effort peuvent différer.

### Q21

> [!INDICATION]
> Compter les couches au-dessus de la palette. Chercher quelles épaisseurs participent à la hauteur extérieure d’une trappe assemblée.

#### Solution

Chaque couche ajoute la hauteur de la rehausse $h_r$ et l’épaisseur du couvre-joint $e_c$. Le fond et l’isolant occupent l’intérieur de la rehausse. Avec la palette d’épaisseur $h_p$ posée au sol et $n$ couches, on obtient

$$
H=h_p+n(h_r+e_c)
$$

$$
H=\bigl(130+5(500+5)\bigr)\,\mathrm{mm}
$$

$$
\boxed{H=2\,655\,\mathrm{mm}}
$$

**Le chargement est sous la limite de transport de 3 000 mm.**

Vérifier l’intégration verticale des pièces qui entrent dans la rehausse. Pour le grand format, le fond et l’isolant occupent 12 mm et 450 mm en hauteur, soit 462 mm au total. Le couvre-joint ajoute son épaisseur en dessous de la rehausse et la palette ajoute son épaisseur une seule fois.

### Q22

> [!INDICATION]
> Repérer le sens positif de X et de Z sur le dessin. Convertir l’abscisse et l’altitude à l’échelle pour placer le point dans le plan.

> [!INDICATION]
> À l’abscisse de ce point, chercher la limite supérieure de l’enveloppe. Sur quel élément de l’implantation peut-on agir pour changer la position relative de la palette et du robot ?

#### Solution

Dans le plan du document réponse 6, $y=0$. À l’échelle 1/40, placer **A1 à 40 mm à droite de l’origine** (l’axe $X$ positif pointe à gauche) et **75 mm au-dessus du sol**. A1 est au-dessus de l’enveloppe sur la verticale d’abscisse $-1\,600\,\mathrm{mm}$. L’altitude maximale de l’enveloppe, $3\,021\,\mathrm{mm}$, est atteinte à une autre abscisse. **Le point de dépose demandé est hors de portée dans l’implantation donnée.**

On peut monter le robot sur un socle ou abaisser la palette pendant le chargement avec une table de hauteur réglable. Il faut vérifier que les points de prise et de dépose des couches hautes et basses et leurs trajectoires restent accessibles avec l’implantation modifiée.

Sur le document réponse 6, tracer une parallèle à X à la hauteur de pose et une parallèle à Z à l’abscisse demandée. Leur intersection est A1. Surélever le robot déplace son enveloppe vers le haut. Abaisser la palette réduit les altitudes requises. Chacune de ces modifications impose de recalculer les coordonnées de pose pour les quatre trappes de chaque couche.

> [!PIEGE]
> La hauteur atteignable se lit à l’abscisse de la pose. Le maximum donné pour l’ensemble de l’enveloppe correspond à une configuration particulière du robot.

### Q23

> [!INDICATION]
> Pour chacune des zones, associer les risques au geste demandé à l’opérateur. Distinguer le besoin de faire écran à un objet projeté et celui de prévenir un accès aux parties mobiles.

> [!INDICATION]
> Pour les accès fréquents, vérifier comment l’opérateur atteint son poste en sécurité. Pour la zone robotisée, préciser à quelle condition la porte peut être ouverte.

#### Solution

| Zone | Parois fixes | Accès des opérateurs |
|---|---|---|
| **Z1 — Agrafage** | **Parois pleines** pour contenir les projections. | **Porte pleine surveillée**. L’agrafage est autorisé porte fermée. L’ouverture donne accès au poste à l’arrêt sûr. |
| **Z2 — Dépose du couvre-joint et pressage** | **Parois grillagées**, avec mailles et recul évitant d’atteindre le transfert ou le pressage. | **Accès avec barrière immatérielle**. Le franchissement commande l’arrêt sûr avant que l’opérateur puisse atteindre les parties mobiles. |
| **Z3 — Robot et palettes** | **Parois grillagées** à distance de l’enveloppe dangereuse, avec protection des passages de convoyeurs. | **Porte grillagée avec interverrouillage**, condamnée tant que le robot présente un mouvement dangereux. L’accès pour l’échange de palettes se fait après l’arrêt sûr. |

Le réarmement est volontaire depuis l’extérieur après vérification que la zone est libre. La remise en place d’une protection ou la libération d’un faisceau laisse la machine à l’arrêt jusqu’à une commande de redémarrage.

En Z1, le déclenchement intempestif d’une agrafeuse aurait un effet qui se propage au-delà du point de tir. L’écran plein est donc nécessaire. En Z2, l’accès fréquent au couvre-joint rend la détection de franchissement adaptée si la distance à l’organe dangereux tient compte du temps d’arrêt. En Z3, adapter la largeur de l’accès à l’échange de palettes et garantir la protection des personnes quand les convoyeurs entrent dans l’enceinte.

> [!METHODE]
> À chaque ouverture, vérifier successivement la nature du danger, la façon d’arrêter la machine, la possibilité d’atteindre l’organe avant son arrêt et la condition de redémarrage.

## Bilan

**Méthodes à retenir**

- Lire un Gantt à deux échelles. La répétition d’une tâche donne la cadence. Le suivi d’une pièce jusqu’à sa sortie donne son délai de traversée, attentes comprises. Le TRS convertit ensuite la capacité théorique annuelle en volume produit.
- Pour un assemblage à plusieurs formats, calculer les entraxes sur une seule pièce, puis regrouper les positions absolues avant de juger si les outils peuvent être montés ensemble.
- Partir des zones réelles de contact pour convertir pression en effort. Associer chaque phase dangereuse à une protection qui agit sur le risque rencontré.
- Vérifier l’encombrement des mors et la direction du serrage, puis placer les poses dans le repère du robot pour contrôler la portée.

**Pré-requis à revoir.** Diagrammes d’activité avec bifurcation et jonction, conversion d’unités, masse volumique, pression, énergie cinétique, lecture d’un plan à l’échelle.

**Questions transposables.** Q6–Q10 pour dimensionner une ligne comportant un tampon, Q13–Q16 pour étudier un outillage commun à plusieurs formats, Q19–Q22 pour vérifier la faisabilité d’une palettisation serrée.
