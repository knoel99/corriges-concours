# DNB Professionnelle — Sciences 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d9b2505c3c48db3138a391a2216143e6b2aebeaa#diff-5a9073bdeec0b1d656dba82a8bb60905461d1757a25e6db833268d510702e37a) |

## Présentation du sujet

Cette épreuve d’une heure, référencée 21PROSCMEAG1, comporte deux disciplines de 30 minutes et 25 points chacune. Le sujet autorise l’usage d’une calculatrice avec le mode examen actif ou d’une calculatrice sans mémoire de type collège.

- **Physique-chimie, Aquariophilie.** Les huit questions partent des mesures électriques d’une pompe, puis demandent de proposer une mesure du pH et d’exploiter un tableau de recommandations.
- **Technologie, L’éolienne.** Les cinq questions portent sur la source d’énergie, la transmission du mouvement par engrenages et le programme de mise en sécurité.

Les deux disciplines se traitent sur la même copie. En technologie, la Q1 se rédige sur la copie, les Q2 à Q4 se reportent sur le document réponse n°1 et la Q5 se complète sur le document réponse n°2. Les deux documents sont à rendre.

Les relevés de tension, les lectures de tableaux et les cases à cocher sont rapides. Dans chaque demi-heure, garder du temps pour détailler le protocole de mesure du pH ou vérifier l’algorigramme, puis relire les unités et les justifications.

## Physique-chimie — Aquariophilie · Partie 1 — Choisir la pompe à air

**Rappel de cours.** La tension se mesure entre deux points du circuit et s’exprime en volts. L’intensité du courant dans une branche s’exprime en ampères. Pour la pompe, les deux mesures permettent de calculer une puissance électrique en watts.

### Q1

> [!INDICATION]
> Parmi les deux mesures de l’énoncé, retrouver le symbole ou l’unité qui correspond à une tension.

#### Solution

Dans les résultats de l’expérience, la lettre $U$ désigne la tension, dont l’unité est le volt. La tension aux bornes de la pompe est donc de **12 V**.

### Q2

> [!INDICATION]
> Reconnaître le voltmètre et l’ampèremètre à la lettre inscrite dans leur symbole, puis suivre les fils.

> [!INDICATION]
> Repérer les deux bornes entre lesquelles la tension doit être mesurée et le trajet du courant dont on veut mesurer l’intensité.

#### Solution

Le **montage 1** convient. Les deux fils du voltmètre rejoignent les deux bornes de la pompe. L’appareil est donc branché **en dérivation** et mesure la tension entre ces bornes.

L’ampèremètre est inséré **en série** dans la branche principale. Le courant dans la branche du voltmètre est négligeable, donc l’intensité mesurée est celle du courant dans la pompe.

> [!METHODE]
> Pour vérifier un branchement sur un schéma, suivre les connexions jusqu’aux bornes du dipôle. La même branche peut être dessinée de plusieurs façons.

### Q3

> [!INDICATION]
> Repartir de la formule donnée et relever les deux mesures à y remplacer, avec leurs unités.

#### Solution

La puissance électrique consommée par la pompe se calcule ainsi.

$$
P = U \times I
$$

La tension est déjà en volts et l’intensité déjà en ampères. On peut donc insérer directement les valeurs de l’expérience.

$$
P = 12\ \mathrm{V} \times 0{,}15\ \mathrm{A}
$$

$$
\boxed{P = 1{,}8\ \mathrm{W}}
$$

### Q4

> [!INDICATION]
> Sélectionner la colonne correspondant au volume de l’aquarium, puis comparer la puissance recommandée à celle trouvée à la Q3.

#### Solution

Le volume de 300 L dépasse 200 L. Dans la dernière colonne du tableau, la puissance recommandée pour ce volume est de **4 W**. La pompe étudiée consomme **1,8 W**. Sa puissance est inférieure à la recommandation, donc **elle est inadaptée à cet aquarium de 300 L**.

## Physique-chimie — Aquariophilie · Partie 2 — Le contrôle du pH de l’eau

Le pH est une grandeur sans unité. L’estimation expérimentale sert ensuite à caractériser l’eau et à vérifier les conditions recommandées pour les poissons.

### Q5

> [!INDICATION]
> Penser à un dispositif qui réagit au contact d’une solution et permet de lire le pH sur une échelle de couleurs.

#### Solution

Le **papier pH accompagné de son nuancier** permet d’estimer le pH. Selon le pH de l’eau, le papier prend une teinte que l’on compare à une échelle de référence. Un pH-mètre permet aussi de mesurer le pH.

### Q6

> [!INDICATION]
> Ordonner les étapes du prélèvement à la lecture. Préciser comment mettre l’eau au contact du papier et comment passer de la teinte à une valeur.

#### Solution

Préparer **un bécher propre, une pipette propre, une coupelle propre et sèche, une bandelette de papier pH et son nuancier**.

1. Prélever un peu d’eau de l’aquarium dans le bécher pour tester un échantillon.
2. Placer la bandelette sur la coupelle et, avec la pipette, déposer une goutte de l’échantillon sur la bandelette.
3. Respecter le délai de lecture indiqué pour la bandelette, puis comparer sa teinte au nuancier. Repérer la couleur de référence la plus proche.
4. **Lire le nombre associé à cette couleur** et l’indiquer comme valeur estimée du pH, sans unité.

> [!METHODE]
> La précision de l’estimation dépend de la graduation du nuancier. La valeur 7,8 donnée ensuite dans le sujet est celle à utiliser pour les Q7 et Q8.

### Q7

> [!INDICATION]
> Retrouver la valeur du pH d’une solution neutre, puis situer la valeur donnée par rapport à ce repère.

#### Solution

**Rappel de cours.** Une solution aqueuse est acide si son pH est inférieur à 7, neutre s’il vaut 7 et basique s’il est supérieur à 7.

Ici, le pH de **7,8** est supérieur à 7. **L’eau de l’aquarium est donc basique.**

### Q8

> [!INDICATION]
> Pour chaque espèce, placer le pH mesuré par rapport aux deux bornes de l’intervalle recommandé.

#### Solution

L’intervalle recommandé pour **Molly et Platys** va de 7 à 8 et contient le pH de 7,8. Cette valeur dépasse les maxima recommandés pour les trois autres espèces, soit 7,5 pour le Guppy, 6,5 pour le Néon bleu et 7 pour le Ramirezi.

## Technologie — L’éolienne

La nacelle abrite les éléments de transmission et l’alternateur. L’étude suit le mouvement depuis les pales jusqu’à la production d’électricité, puis examine une décision prise par le calculateur à partir de la vitesse du vent.

### Q1

> [!INDICATION]
> Remonter de l’électricité produite jusqu’à la source qui met les pales en mouvement. Chercher comment cette source se renouvelle à l’échelle humaine.

#### Solution

L’énergie du vent met les pales en mouvement. Le multiplicateur transmet cette rotation à l’alternateur en augmentant sa fréquence. L’alternateur transforme alors l’énergie mécanique en énergie électrique.

Le chauffage inégal de la surface terrestre par le Soleil entretient les mouvements de l’atmosphère. Le vent se renouvelle ainsi naturellement à l’échelle humaine. **Le caractère renouvelable de l’électricité éolienne vient donc de sa source d’énergie, le vent.**

### Q2

> [!INDICATION]
> Relever les conditions de vent qui permettent aux pales de tourner et celles qui provoquent leur arrêt. Examiner ensuite chaque affirmation du document réponse avec ces conditions en tête.

#### Solution

Sur le document réponse n°1, il faut cocher **les deux premières affirmations**.

- **Le vent est parfois insuffisant ou trop fort.** D’après le sujet, les pales ont besoin d’un vent d’au moins 10 km/h pour tourner. Au-delà de 90 km/h, l’arrêt de l’hélice met l’éolienne en sécurité. La production dépend donc d’un vent d’intensité suffisante et compatible avec le fonctionnement.
- **Les éoliennes ne peuvent pas être installées partout.** Un site d’implantation doit notamment offrir des vents assez fréquents et assez forts pour produire régulièrement.

Une éolienne peut fonctionner la nuit quand le vent le permet. Des éoliennes sont également implantées en mer.

### Q3

> [!INDICATION]
> Repérer le point où les dents des deux roues s’engrènent et imaginer le déplacement d’une dent sur chaque roue.

> [!INDICATION]
> Comparer le nombre de dents qu’il faut faire passer au point de contact pour obtenir un tour complet de chaque pignon.

#### Solution

Deux pignons à denture extérieure en contact direct tournent en **sens opposés**. Au point de contact, le mouvement d’une dent du pignon 1 entraîne la dent voisine du pignon 2 et impose la rotation inverse.

Pendant la même durée, autant de dents passent au contact sur chacune des deux roues. Comme le **pignon 2 a moins de dents**, il a besoin du passage d’un plus petit nombre de dents pour faire un tour. Il effectue donc davantage de tours dans la même durée.

Cocher **« Sens opposé »** et **« Plus vite »** sur le document réponse n°1.

### Q4

> [!INDICATION]
> Identifier l’axe lent et l’axe rapide sur la figure 2. Repérer dans la formule quelle fréquence se place au numérateur.

#### Solution

L’axe lent lié aux pales tourne à **30 tr/min**. C’est la fréquence d’entrée. L’axe rapide lié à l’alternateur tourne à **1 500 tr/min**. C’est la fréquence de sortie.

Le rapport de multiplication est calculé à partir des deux fréquences.

$$
r = \frac{f_{\text{sortie}}}{f_{\text{entrée}}}
$$

$$
r = \frac{1\,500\ \mathrm{tr/min}}{30\ \mathrm{tr/min}}
$$

$$
\boxed{r = 50}
$$

Les unités se simplifient. Le résultat signifie que l’axe rapide effectue 50 tours pendant que l’axe lent en effectue un.

> [!METHODE]
> Avec la convention sortie divisée par entrée, un multiplicateur donne un rapport supérieur à 1. Ce contrôle permet de repérer une inversion de la fraction.

### Q5

> [!INDICATION]
> Transformer la condition de mise en sécurité en une question à réponse « oui » ou « non ».

> [!INDICATION]
> Tester une vitesse égale au seuil puis une vitesse supérieure pour vérifier quelle action suit chaque branche.

#### Solution

L’anémomètre mesure la vitesse du vent. Après cette mesure, le calculateur compare la valeur mesurée au seuil. Dans le document réponse n°2, compléter le losange et les deux rectangles comme suit.

| Emplacement | Texte à inscrire |
| --- | --- |
| Losange après la mesure | **Vitesse du vent > 90 km/h ?** |
| Rectangle en dessous, sur la branche « oui » | **Mettre en sécurité l’éolienne** |
| Rectangle à droite, sur la branche « non » | **Autoriser le fonctionnement normal** |

Après l’action choisie, l’algorigramme aboutit à « Fin ». À **90 km/h**, le test « supérieur à » est faux, donc on emprunte la branche « non ». Si le vent souffle par exemple à 91 km/h, le test est vrai. Le programme met l’éolienne en sécurité en orientant les pales pour que le vent cesse de les entraîner.

## Bilan

- **Mesurer et calculer.** Repérer le branchement de chaque appareil, relever les unités et écrire la formule littérale avant d’appliquer les valeurs numériques.
- **Exploiter un tableau.** Sélectionner la ligne ou la colonne qui contient la donnée de départ et citer les valeurs du tableau qui justifient la décision.
- **Suivre une transmission.** Identifier le pignon menant et le pignon mené, examiner leur contact, puis contrôler le rapport en comparant la fréquence de sortie à celle d’entrée.
- **Vérifier une décision programmée.** Lire le test dans le losange et suivre les flèches vers les actions. Essayer la valeur exacte du seuil et une valeur de chaque côté permet de contrôler le traitement des cas limites.
