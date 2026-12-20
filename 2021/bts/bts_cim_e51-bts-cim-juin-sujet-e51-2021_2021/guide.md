# BTS CIM — e51 bts cim juin — sujet e51 2021 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b8dfe372154b449e2d9bfbce1e8dfbadf162b788#diff-12ab92f409172752621778841763831d8368e65c2fa0a02eff40aab192961461) |

## Présentation du sujet

La Primacy imprime des cartes en plastique et les retourne pour une impression recto verso. L’épreuve E51 de conception détaillée et de pré-industrialisation dure quatre heures. Le dossier technique (DT) expose le produit et les données de fabrication. Les documents réponses (DR) contiennent les supports à compléter.

| Activités | Travail à rendre | Notions à mobiliser |
|---|---|---|
| 1 et 2, Q1 à Q6 | Concevoir le frein en coupe et en perspective, puis comparer trois arrêts axiaux d’une autre roue | Liaison pivot, montage par déformation ou baïonnette, coûts fixes et variables |
| 3, Q7 | Sélectionner une famille de polymères et préciser les conditions sur la nuance | Limite élastique, module d’Young, absorption d’eau, sélection multicritère |
| 4, Q8 à Q10 | Tracer la chaîne du jeu axial du Flip et vérifier ses bornes | Chaîne de cotes orientées, tolérances au pire des cas |
| 5, Q11 à Q15 | Revoir les formes du palier, les colorier et dessiner les parties actives du moule | Retrait, épaisseur, plan de joint, démoulage et alimentation |
| 6 et 7, Q16 à Q19 | Évaluer la moulée, la presse et le prix par palier | Surface projetée, force de fermeture, masse matière et coût unitaire |

Les activités 1 et 2 concernent deux roues différentes. Gardez leurs pièces et leurs fonctions distinctes dans les annotations. Réservez du temps au DR4 et au DR5, où il faut reporter les appuis et les directions sur plusieurs vues. Les tableaux des Q2, Q16 et Q18 donnent des résultats intermédiaires qui servent directement aux conclusions. Toutes les valeurs relevées sur les figures proviennent du PDF du sujet. Les croquis de solution donnent les traits et repères à reporter sur les documents réponses.

## Activité 1 — Concevoir le dispositif de freinage du ruban

**Rappel de cours.** Une liaison pivot laisse une rotation et bloque les translations. Une portée cylindrique assure le centrage de la roue sur l’axe. Les butées axiales reprennent la charge du ressort. Pour produire un couple résistant, il faut mettre au moins une surface liée au bâti en frottement avec une surface liée à la roue.

### Q1

> [!INDICATION]
> Repérez sur le DT3 le côté depuis lequel on peut atteindre la tête de l’axe. Suivez ensuite le chemin de l’effort du ressort jusqu’au châssis.

> [!INDICATION]
> Imaginez une fixation qui se verrouille à l’arrière sous l’effet d’un mouvement commandé depuis l’avant. Vérifiez le démoulage de chacune des formes ajoutées.

#### Solution

**Axe épaulé en plastique, verrouillé par baïonnette et manœuvré du côté accessible.** Compléter la coupe B–B du DR1 par l’empilement ci-dessous. La roue pivote sur la portée cylindrique de l’axe. La feutrine arrière est immobilisée dans un logement du châssis. Un plateau presseur en plastique coulisse sur une portion à méplats de l’axe. Il porte la feutrine avant et la bloque en rotation par rapport à l’axe fixe. Les deux feutrines serrent les faces latérales de la roue sous l’action du ressort comprimé entre l’épaulement de tête et le plateau.

```text
Coupe B–B de principe, dans l’axe de la roue

Côté accessible                                        Zone inaccessible
[tête] [ressort] [plateau] |F1| [roue dentée] |F2| [châssis] [ergots]
   └──────────── axe épaulé ──── portée ─────────────┴─────────┘
```

Introduire l’axe à travers l’empilement. Les deux ergots franchissent les encoches débouchantes du châssis. Enfoncer la tête, tourner d’un quart de tour et relâcher. Le ressort plaque alors les ergots dans deux logements arrière arrêtant l’axe en translation et en rotation. Le démontage se fait à la main par la manœuvre inverse depuis la tête. L’encombrement des ergots permet leur passage dans l’alésage de la roue.

```text
Perspective de principe de l’axe seul

    Tête épaulée       Méplats   Portée cylindrique      Ergots opposés
         ↓                ↓               ↓                    ↓
       .----._______    _____ .-------------------.____    ┌──┐
      /     /|      \__/     /                     \   \___│  │
     |     | |      |  |     |                      |   |  └──┤
     |     | /______|__|_____\                     /___/ _____│
      \____\/                 '-------------------'      └──┘
```

La tête est mince et nervurée et les changements de section sont raccordés. Les ergots extérieurs sont formés au joint du moule de l’axe, dans un plan passant par l’axe et les ergots. Les encoches de passage et les logements d’appui du châssis débouchent dans la direction de moulage du bossage. Les formes sont ainsi réalisables avec des dépouilles et sans tiroir.

Le ressort pousse le plateau vers le châssis et l’axe dans le sens inverse. La réaction axiale se referme par les ergots en appui derrière le châssis. La fixation reprend aussi la réaction de frottement de la feutrine avant transmise au porte-feutrine puis aux méplats. La longueur de la portée cylindrique et la course du plateau sont choisies pour que le serrage s’exerce sur les feutrines. La roue doit conserver sa liberté de rotation sur la portée pendant toute cette course.

> [!METHODE]
> Sur la coupe, distinguez au crayon les surfaces de guidage, les faces sur lesquelles porte le ressort et les faces d’arrêt de l’axe. En perspective, faites apparaître les deux ergots en bout et la transition entre les méplats et la portée de guidage.

## Activité 2 — Estimer le coût de la fonction « Arrêt en translation de la roue de traction du film »

**Rappel de cours.** Pour un procédé au coût fixe $F$ et au coût variable unitaire $c$, la courbe du coût total est une droite. L’ordonnée à l’origine donne $F$ et la pente donne $c$. L’intersection de deux droites compare deux solutions. Pour choisir parmi trois solutions, il faut repérer la droite la plus basse au volume demandé.

### Q2

> [!INDICATION]
> Ramenez le prix d’un lot de 1 000 pièces (DT4, « x 1 000 ») à une seule roue. Exprimez les temps du DR1 dans l’unité utilisée par le taux de main-d’œuvre.

#### Solution

Avec $t_m$ en minutes, le coût de main-d’œuvre par roue vaut

$$c_{\mathrm{MO}}=\frac{25t_m}{60}.$$

| Poste du DR1 | S1 | S2 | S3 |
|---|---:|---:|---:|
| Vis par roue | 0,042 € | 0 € | 0 € |
| Rondelle par roue | 0,005 € | 0 € | 0 € |
| Rivet sapin par roue | 0 € | 0,024 € | 0 € |
| Surcoût fixe | 660 € | 0 € | 6 000 € |
| Coût horaire de la main-d’œuvre | 25 €/h | 25 €/h | 25 €/h |
| Temps de montage par roue | 0,33 min | 0,22 min | 0,11 min |
| Main-d’œuvre par roue | 0,1375 € | 0,09167 € | 0,04583 € |
| **Assemblage par roue** | **0,1845 €** | **0,11567 €** | **0,04583 €** |

Par exemple, la vis de S1 revient à $42/1\,000$ euro. Pour la main-d’œuvre de cette même solution, le calcul donne

$$c_{\mathrm{MO},1}=\frac{25\times0{,}33}{60}$$

$$c_{\mathrm{MO},1}=0{,}1375\ \text{euro}.$$

Le total unitaire de S1 est obtenu en ajoutant à ce poste le prix de la vis et celui de la rondelle. Le tableau comptabilise une seule fois l’achat de la visseuse et la modification du moule, chacun dans la colonne de la solution concernée. Le prix de base du moule du châssis est commun aux trois solutions.

### Q3

> [!INDICATION]
> Reprenez les deux lignes du tableau qui distinguent l’investissement et le prix d’un assemblage. Demandez-vous laquelle varie avec le nombre de roues.

#### Solution

Pour $n$ roues assemblées, le coût global en euros est la somme du surcoût fixe et du coût des $n$ assemblages. Les coefficients gardent les valeurs de Q2 avant arrondi.

$$\boxed{C_1(n)=660+0{,}1845n}$$

$$\boxed{C_2(n)=\frac{347}{3\,000}n}$$

$$\boxed{C_3(n)=6\,000+\frac{11}{240}n}$$

À l’origine, le terme proportionnel à $n$ s’annule. Pour S2 le coût fixe est nul. Pour S3, la pente correspond exactement au seul temps de clipsage. Les écarts de pente sont petits en euros par roue. En les multipliant par plusieurs dizaines de milliers de roues, les arrondis pris trop tôt déplacent les points d’intersection.

### Q4

> [!INDICATION]
> Deux points connus suffisent à tracer chaque droite. Repérez sur le DR2 une abscisse commune dont les trois ordonnées entrent dans le cadre.

#### Solution

Sur le DR2, placer pour chaque droite l’ordonnée à l’origine et le point correspondant à 50 000 assemblages.

| Nombre de roues | S1 | S2 | S3 |
|---:|---:|---:|---:|
| 0 | 660 € | 0 € | 6 000 € |
| 50 000 | 9 885 € | 5 783,33 € | 8 291,67 € |
| 100 000 | 19 110 € | 11 566,67 € | 10 583,33 € |
| 150 000 | 28 335 € | 17 350 € | 12 875 € |

Tracé dans la fenêtre du DR2. Les chiffres désignent les solutions et l’astérisque signale deux tracés dans la même maille.

```text
Coût global (k€)
  14 |.                   .        1          .       22          .
13,5 |.                   .       1           .     22            .
  13 |.                   .      1            .    2             33
12,5 |.                   .     1             .  22          3333 .
  12 |.                   .    1              .22        3333     .
11,5 |.                   .  11              22     33333         .
  11 |.                   . 1               2 . 3333              .
10,5 |.                   .1              223333                  .
  10 |.                   1            3**33  .                   .
 9,5 |.                  1.        333*2      .                   .
   9 |.                 1 .   33333  2        .                   .
 8,5 |.                1  3333     22         .                   .
   8 |.               *333.      22           .                   .
 7,5 |.          3333*    .     2             .                   .
   7 |.      3333   1     .   22              .                   .
 6,5 |.  3333      1      . 22                .                   .
   6 |333         1       22                  .                   .
 5,5 |.         11       2.                   .                   .
   5 |.        1       22 .                   .                   .
 4,5 |.       1      22   .                   .                   .
   4 |.      1     22     .                   .                   .
 3,5 |.     1     2       .                   .                   .
   3 |.    1    22        .                   .                   .
 2,5 |.   1   22          .                   .                   .
   2 |.  1   2            .                   .                   .
 1,5 |. 1  22             .                   .                   .
   1 |.1 22               .                   .                   .
 0,5 |122                 .                   .                   .
   0 |2                   .                   .                   .
     ++-------------------+-------------------+-------------------+
      0                  50 000             100 000            150 000
                                  Nombre de roues assemblées
```

Le cadre du DR2 est gradué en euros. Par exemple, le premier point de S1 à 50 000 roues se place à 9 885 €, juste sous la graduation 10 000. Prolongez S1, S2 et S3 jusqu’au bord du cadre et nommez-les. Le tracé en mailles représente les intersections à l’échelle de la grille. Q5 permettra de retrouver leurs abscisses plus précisément.

### Q5

> [!INDICATION]
> Écrivez une égalité de coûts pour chaque croisement demandé. Isolez le volume de production.

> [!INDICATION]
> À la cadence donnée au DT1, remplacez le nombre de montages dans chacune des trois expressions. Vérifiez aussi ce que donne un cumul de plusieurs séries.

#### Solution

Les seuils sont les abscisses des intersections des droites. Face à S1,

$$n_{3/1}=\frac{6\,000-660}{0{,}1845-\frac{11}{240}}$$

$$n_{3/1}\simeq 38\,509{,}62.$$

Face à S2,

$$n_{3/2}=\frac{6\,000}{\frac{347}{3\,000}-\frac{11}{240}}$$

$$n_{3/2}\simeq 85\,918{,}85.$$

**S3 devient moins chère que S1 à partir de 38 510 roues et moins chère que S2 à partir de 85 919 roues.** S2 coûte moins cher que S1 pour tout volume positif ou nul, car son coût fixe et son coût unitaire sont inférieurs. À 50 000 assemblages, S2 vaut 5 783,33 €, contre 8 291,67 € pour S3 et 9 885 € pour S1. **Retenir S2 pour la série annuelle.** Sur les séries renouvelées, S3 devient la moins chère dès 85 919 assemblages cumulés pour une même modification du moule. Sur les 500 000 imprimantes du programme à dix ans (DT10), S3 coûte 28 916,67 €, contre 57 833,33 € pour S2 et 92 910 € pour S1 : sur toute la série, S3 serait donc la moins chère. L’entreprise retient pourtant S2, car son délai de retour impose une solution sans modification de moule (Q6).

On peut lire le premier seuil comme le nombre de roues nécessaire pour récupérer le surcoût fixe de S3 par rapport à S1. Dans le calcul face à S2, le surcoût fixe est de 6 000 €. Dans les deux cas, S3 ayant la pente la plus faible, elle est la moins chère des deux solutions après le croisement. Le premier entier strictement supérieur à chaque abscisse désigne le premier montage qui procure un coût total inférieur.

> [!PIEGE]
> Au croisement de S3 et S1, comparez aussi la position de S2. Le choix économique global se lit sur la plus basse des trois droites.

### Q6

> [!INDICATION]
> Comparez l’investissement de S3 à l’économie qu’elle peut procurer face à la solution la moins chère sans investissement. Ramenez cet écart à la production d’une année.

#### Solution

Face à S2, les économies d’assemblage de S3 à la cadence annuelle de 50 000 roues valent

$$G_{\mathrm{an}}=50\,000\left(\frac{347}{3\,000}-\frac{11}{240}\right)$$

$$G_{\mathrm{an}}\simeq 3\,491{,}67\ \text{euros par an}.$$

En supposant la production régulière, le délai de retour sur la modification du moule est

$$T_{\mathrm{retour}}=\frac{6\,000}{G_{\mathrm{an}}}$$

$$T_{\mathrm{retour}}\simeq 1{,}72\ \text{an}.$$

**S2 est la moins chère la première année et son surcoût fixe est nul.** La modification du moule pour S3 dépasse le délai imposé d’un an.

Le même test s’effectue en divisant le seuil S3/S2 de Q5 par les 50 000 roues assemblées par an. Ce quotient a pour unité l’année. Si la production est organisée par lots, le volume à franchir reste le même et la date de franchissement dépend de la cadence réelle.

## Activité 3 — Définir l’association Produit – Matériau – Procédé pour la fonction « Clipsage des roues dentées »

**Rappel de cours.** Le module d’Young caractérise la raideur dans le domaine élastique. La limite élastique fixe la contrainte au-delà de laquelle une déformation permanente peut apparaître. La simulation fournit une contrainte de montage propre à chaque famille. Les deux critères mécaniques portent sur des grandeurs différentes, même lorsqu’elles sont toutes deux exprimées comme des contraintes.

### Q7

> [!INDICATION]
> Commencez par la raideur, puis confrontez la contrainte de montage de chaque famille à sa plage de limite élastique.

> [!INDICATION]
> Reportez les deux seuils du cahier des charges sur le second graphe. Lisez le dernier graphe sur les familles qui restent en lice.

#### Solution

Tracer la verticale de module d’Young à $2\ \mathrm{GPa}$ sur le premier graphe du DR3. Conserver à droite de cette limite les nuances dont la limite élastique $R_e$ atteint au moins la contrainte maximale de von Mises du DT4. Le seuil de $R_e$ dépend de chaque matériau.

| Famille | Contrainte maximale | Résultat du filtre mécanique |
|---|---:|---|
| POM | 60 MPa | Admissible pour les nuances de limite élastique d’au moins 60 MPa dans la plage 44–68 MPa |
| ABS | 48 MPa | Admissible pour les nuances de limite élastique d’au moins 48 MPa dans la plage 27–51 MPa et de module suffisant |
| PA | 64 MPa | Admissible, limite élastique de 138–140 MPa et module suffisant |
| PC | 59 MPa | Admissible, limite élastique de 64–76 MPa et module suffisant |
| PET | 74 MPa | Éliminé, sa limite élastique atteint au plus 55 MPa |
| PP | 21 MPa | Éliminé, son module d’Young est inférieur à 2 GPa |

Tracer ensuite la verticale à 6 €/kg et l’horizontale à $0{,}5\,\%$ d’absorption d’eau à 24 h. Le POM se trouve dans la zone admissible, le PC dépasse le prix et le PA dépasse le prix ainsi que le plafond d’absorption. Une frange de la bulle ABS satisfait les deux seuils. Les graphes par famille laissent à vérifier qu’une même nuance d’ABS passe aussi le premier filtre.

Sur le troisième graphe, le domaine POM se situe autour de 15 MJ/kg de mise en forme et de 4 kg de CO₂ par kilogramme de matière. Le domaine ABS est autour de 19 MJ/kg et légèrement plus haut en empreinte carbone. **Retenir un POM injectable de module au moins égal à 2 GPa et de limite élastique d’au moins 60 MPa, avec une marge pour le clipsage.**

Sur le premier graphe, passez de $2\ \mathrm{GPa}$ à $2\,000\ \mathrm{MPa}$ si vous utilisez les unités du texte du dossier. Le PP pourrait respecter sa limite élastique pour une nuance dont $R_e$ excède 21 MPa. Sa bulle se trouve cependant intégralement à gauche du seuil de module. Pour le POM, la comparaison avec les bornes 44 et 68 MPa explique pourquoi le choix porte sur les nuances situées dans la partie haute de la plage. Sur le second graphe, la zone recevable est en bas à gauche, seuils compris. Le POM s’y lit vers 5,2 €/kg et 0,2 %.

> [!METHODE]
> Appliquez les exigences éliminatoires avant de comparer les impacts environnementaux. La lecture d’une bulle permet de classer une famille. Le choix de la nuance nécessite de vérifier simultanément ses valeurs de module, de limite élastique, d’absorption et de prix.

## Activité 4 — Vérifier la validité du guidage en rotation du tambour du poste de retournement (Flip) avec le procédé retenu

**Rappel de cours.** Une chaîne de cotes relie deux surfaces fonctionnelles par des dimensions élémentaires auxquelles on affecte un signe. Dans un calcul au pire des cas, chaque dimension prend la borne qui fait varier le jeu dans le sens recherché. Les deux exemplaires d’un même palier partagent une cotation et peuvent avoir des dimensions réelles différentes.

### Q8

> [!INDICATION]
> Repérez les deux extrémités de la flèche du jeu sur le DR4. De l’une à l’autre, suivez les plans de contact en prenant une cote par pièce traversée.

> [!INDICATION]
> Cherchez sur le DT7 la distance entre la référence sur le châssis et la face d’appui du tambour, au pied du tourillon.

#### Solution

Sur la coupe A–A, orienter $J$ vers la droite, de la face de butée du palier gauche à la face gauche du tambour. Le tambour est représenté en butée à droite.

Depuis l’origine du jeu, rejoindre la référence du châssis à gauche par $J_{2a}$, orientée vers la gauche. Porter $J_0$ vers la droite jusqu’à la référence opposée.

Revenir vers la gauche par $J_{2b}$ jusqu’à la face droite du tambour. Fermer la chaîne par $J_1$ vers la gauche, jusqu’à l’extrémité du jeu.

```text
Côté gauche                                        Côté droit
Châssis    Palier 2a   Tambour                 Tambour      Châssis
   ●           ●          ●                       ●            ●
   |←─ J2a ────|                                  |←─ J2b ─────|
   |───────────────────── J0 ─────────────────────────────────→|
               |── J ────→|←────────── J1 ────────|
```

$$\boxed{J=J_0-J_1-J_{2a}-J_{2b}}$$

La cote fonctionnelle de chaque palier est la distance axiale de sa face de référence côté châssis à l’épaulement au pied du tourillon. Elle vaut 5,55 mm au DT7.

Une façon de contrôler le signe consiste à imaginer que le châssis s’élargit, les autres dimensions restant identiques. L’espace disponible augmente. Un tambour plus long ou un palier qui pénètre plus loin dans le châssis occupe davantage de cet espace. On peut aussi exprimer le jeu comme la largeur disponible entre les deux paliers diminuée de l’encombrement du tambour.

### Q9

> [!INDICATION]
> Choisissez dans le DT6 la ligne correspondant à la valeur nominale de chaque cote. Lisez uniquement la colonne « réduite ».

> [!INDICATION]
> Pour le jeu minimal, associez la petite valeur aux cotes qui ouvrent le jeu et la grande à celles qui l’occupent.

#### Solution

Le DT6 donne les écarts de la classe réduite suivants.

| Cote | Nominal | Écart symétrique | Minimum | Maximum |
|---|---:|---:|---:|---:|
| $J_0$ | 104,70 mm | ± 0,41 mm | 104,29 mm | 105,11 mm |
| $J_1$ | 93,20 mm | ± 0,41 mm | 92,79 mm | 93,61 mm |
| $J_{2a}$ ou $J_{2b}$ | 5,55 mm | ± 0,10 mm | 5,45 mm | 5,65 mm |

$$J_{\mathrm{nom}}=104{,}70-93{,}20-2(5{,}55)$$

$$J_{\mathrm{nom}}=0{,}40\ \mathrm{mm}.$$

$$J_{\min}=J_{0,\min}-J_{1,\max}-J_{2a,\max}-J_{2b,\max}$$

$$J_{\min}=104{,}29-93{,}61-2(5{,}65)$$

$$\boxed{J_{\min}=-0{,}62\ \mathrm{mm}}$$

$$J_{\max}=J_{0,\max}-J_{1,\min}-J_{2a,\min}-J_{2b,\min}$$

$$J_{\max}=105{,}11-92{,}79-2(5{,}45)$$

$$\boxed{J_{\max}=1{,}42\ \mathrm{mm}}$$

Les deux grandes cotes sont dans la tranche de plus de 90 mm à 115 mm. La cote de palier est dans la tranche de plus de 3 mm à 6 mm. Avec une chaîne linéaire et des écarts symétriques, le demi-intervalle de jeu au pire des cas s’obtient aussi en additionnant les demi-tolérances.

$$\Delta J=0{,}41+0{,}41+0{,}10+0{,}10$$

$$\Delta J=1{,}02\ \mathrm{mm}.$$

> [!PIEGE]
> La cote de 5,55 mm intervient deux fois dans la chaîne. Au pire des cas, les deux paliers peuvent doubler sa contribution à l’écart du jeu.

### Q10

> [!INDICATION]
> Comparez séparément chaque extrême calculé à la borne correspondante du cahier des charges. Traduisez chaque dépassement en effet sur le tambour.

#### Solution

La plage imposée est $[0{,}20\,;0{,}80]\ \mathrm{mm}$. Le jeu minimal calculé est négatif, ce qui correspond à une interférence axiale pouvant serrer le tambour. Le jeu maximal dépasse 0,80 mm, ce qui autorise un débattement trop grand. **La classe réduite ne garantit pas la conformité du guidage en rotation.**

Le nominal est dans l’intervalle acceptable, ce qui permet le montage de pièces de dimensions nominales. La largeur de l’intervalle au pire des cas atteint 2,04 mm pour 0,60 mm admis. Un recentrage du nominal seul serait donc insuffisant pour garantir l’exigence.

## Activité 5 — Industrialiser la production d’un palier de guidage du poste de retournement (Flip)

Cette activité va de la pièce au moule. Repérez d’abord les surfaces indispensables au montage dans le châssis. Cherchez ensuite où la matière peut être retirée, puis identifiez les directions dans lesquelles les outils se dégagent. **Rappel de cours.** Une masse épaisse refroidit plus lentement qu’une paroi mince. Une dépouille permet à l’empreinte de se dégager au début de l’ouverture ou de l’éjection.

### Q11

> [!INDICATION]
> Superposez mentalement la position du seuil sur le DT8 et les zones grisées du DT7. Imaginez la forme de la trace de dégrappage au moment du montage.

#### Solution

Le seuil choisi au DT8 débouche sur une zone de la collerette qui participe aux appuis de montage du DT7. Un vestige saillant à cet endroit peut empêcher l’appui du palier sur le châssis ou gêner sa rotation lors du verrouillage. **Ménager une zone en retrait au bord de la collerette et y faire déboucher le seuil.** La trace de séparation doit rester sous le plan des appuis préservés. Le dégagement s’ouvre vers le bord et se démoule axialement.

```text
                         Plan des appuis du palier
                   ───────────────────────────────────
Face conservée     ──────────┐                 ┌──────
                             └── • ────────────┘
                                 ↑
                Seuil et vestige sous le plan des appuis
```

En reportant le croquis sur votre copie, représentez le plan d’appui par un trait qui passe au-dessus de la trace. Laissez autour du dégagement une surface suffisante pour transmettre l’effort de maintien. Placez l’entrée du canal dans une zone ouverte qui autorise le démoulage prévu en Q15.

### Q12

> [!INDICATION]
> Comparez sur le DT8 la carte d’épaisseurs, la carte de temps d’éjection et la carte de qualité. Repérez les zones où leurs indications concordent.

> [!INDICATION]
> Indiquez où retirer de la matière, en marquant d’abord les faces que le châssis et le tambour doivent encore toucher.

#### Solution

**a)** Sur le DT8 les surépaisseurs se concentrent en particulier aux trois ergots de baïonnette. Ces zones refroidissent le plus lentement, jusqu’à environ 12,2 s pour atteindre la température d’éjection. Le retrait local peut provoquer **des retassures aux ergots et des déformations par retrait différentiel**. La prévision classe 5,29 % de la pièce en qualité moyenne, notamment au niveau des ergots.

**b)** Sur le DR4, creuser chacun des trois ergots du côté libre en laissant une peau continue aux surfaces d’appui et de verrouillage. Donner aux évidements une ouverture axiale et des dépouilles. Une nervure amincie et raccordée peut relier la peau au voile du palier là où la rigidité l’exige. Conserver le diamètre du tourillon, le centrage et les portées de la baïonnette. Le croquis en coupe d’un ergot est à reporter sur les trois positions.

```text
       Face fonctionnelle conservée
       ┌──────────────────────┐
       │     peau d’appui     │
       │  ┌──────┬─────────┐  │
       │  │      │ nervure │  │
          ↓       Évidement ouvert du côté libre
          Retrait du noyau suivant l’axe du palier
```

Le repère rouge de la carte d’épaisseur correspond aux surépaisseurs locales au-delà de 150 % de la référence nominale. La carte d’éjection place les maxima aux ergots. Celle de remplissage, avec un dernier front autour de 0,67 s, décrit le parcours de la matière et son arrivée aux extrémités. La concordance entre épaisseur et temps de refroidissement étaye le diagnostic de retrait différentiel.

> [!METHODE]
> Sur une zone épaisse, conservez les faces utiles sous forme de peau reliée au voile. Vérifiez en coupe le passage du noyau qui forme le creux. Un gousset mince peut raidir la peau sans recréer une section massive à son pied.

### Q13

> [!INDICATION]
> Placez votre main du côté où le palier est accessible une fois présenté dans le châssis. Où un effort tangentiel donne-t-il un moment suffisant sans obstruer le montage ?

#### Solution

**Ajouter deux ailettes diamétralement opposées sur la face accessible, côté languette du capteur.** Les disposer dans les secteurs libres, à distance de l’axe pour permettre un effort tangentiel confortable. Les garder en retrait des appuis, de la trajectoire des ergots et du circuit imprimé. Les dessiner comme deux voiles radiaux axiaux, dépouillés et raccordés au palier par des congés et de fins goussets afin de reprendre l’effort sans créer de masse épaisse.

```text
Vue axiale de principe, côté accessible

                   ailette
                     ║        ← effort de la main
          ┌──────────╫──────────┐
          │       axe ●         │   Laisser libre le secteur
          │                     │   de la languette du capteur
          └──────────╫──────────┘
                     ║        → effort de la main
                   ailette
```

Pour un effort tangentiel $F$ appliqué au rayon $r$, le moment d’entraînement a pour valeur $Fr$. On gagne donc du bras de levier en éloignant la prise du centre dans l’espace disponible. Sur votre croquis, montrez la direction axiale du démoulage des voiles et la reprise de l’effort tangentiel par les goussets. Leurs congés de pied limitent la concentration de contraintes.

### Q14

> [!INDICATION]
> Sur la vue de profil, prolongez mentalement le plan de joint et imaginez les deux demi-moules qui s’écartent. Depuis quel côté l’acier doit-il accéder à chaque face ?

#### Solution

**Convention de coloriage du DR5** — bleu pour la partie fixe PF à gauche de la coupe, rouge pour la partie mobile PM à droite, côté tourillon. Le déplacement d’ouverture est axial, perpendiculaire au plan de joint indiqué.

| Couleur | Surfaces à repérer sur les deux vues 3D |
|---|---|
| Bleu (PF) | Dos de la collerette et surfaces de sa tranche jusqu’au joint, fond et flancs des logements ouverts côté clip, faces de la languette accessibles depuis ce côté. Les faces arrière des ergots visibles à travers les échancrures sont aussi moulées depuis ce côté. |
| Rouge (PM) | Face de la collerette tournée vers le tourillon, surfaces du bossage et des ergots accessibles depuis l’avant, face d’extrémité et extérieur du tourillon. L’alésage axial et la face de retenue du crochet sont formés par des broches de PM, celle du crochet passant par la lumière rectangulaire. |

Reporter la même couleur sur une surface visible dans les deux vues. Au voisinage des échancrures, attribuer la face selon le côté d’accès de l’acier suivant l’axe d’ouverture.

Commencez par teinter les grandes surfaces du tourillon sur la vue de droite et la face arrière de la collerette sur la vue de gauche. Pour traiter les trois ergots, regardez chacun à travers l’échancrure correspondante. Une empreinte accessible par cette ouverture peut s’avancer au-delà de la trace du joint. Repérez aussi, sous le tourillon sur la vue de droite, la lumière au droit du crochet. Elle laisse passer la broche qui donne sa face de retenue au crochet.

### Q15

> [!INDICATION]
> À partir de l’axe de la buse sur le DR5, suivez le trajet du polymère jusqu’à une empreinte. Situez la pièce et l’alimentation juste après l’ouverture.

> [!INDICATION]
> Retrouvez ensuite les reliefs d’acier qui forment les évidements et les zones sur lesquelles les éjecteurs peuvent pousser.

#### Solution

En coupe A–A du DR5, reprendre **PF en bleu côté languette et PM en rouge côté tourillon**. Du côté fixe, une empreinte et ses reliefs axiaux forment l’arrière du palier. Du côté mobile, une broche axiale forme l’alésage de diamètre 4 mm et une broche rectangulaire traverse la lumière pour former le retour du crochet. Placer les éjecteurs dans PM, répartis autour de l’axe, en appui sur des plages du voile aptes à reprendre l’effort d’éjection, hors des surfaces fonctionnelles. La pièce reste du côté mobile à l’ouverture grâce au serrage sur la broche centrale.

Sur l’axe inférieur repéré au DR5, tracer la carotte conique dans PF, grande section vers le plan de joint, et l’arrache-carotte dans PM dans son prolongement. Tracer le canal au plan de joint jusqu’au **seuil capillaire au plan de joint** qui débouche dans le dégagement de Q11. Répéter la branche pour les quatre empreintes de la grappe.

```text
Coupe de principe, une branche représentée

                PF (bleu)          │          PM (rouge) → ouverture
      Empreinte côté languette     │     Empreinte côté tourillon
                                   │
              Crochet et palier ←─┼── broche de crochet via la lumière
              Alésage Ø4          ─┼── broche centrale
              Voile du palier     ←┼── éjecteurs dans PM
                          Seuil  ←─┤
                                   │ canal au plan de joint
          Buse → carotte conique ──┼── arrache-carotte dans PM
                                   │
                               Plan de joint
```

À l’ouverture, l’arrache-carotte maintient la carotte du côté mobile. L’action des éjecteurs dégage ensuite les pièces et le système d’alimentation.

Sur la vue axiale de droite, placez la broche centrale au centre du cercle repérant l’alésage. Placez la broche du crochet au droit de sa lumière, sur la ligne de coupe. Répartissez, par exemple, trois éjecteurs autour du tourillon sur le voile accessible à PM, en les décalant des ouvertures et des surfaces d’appui. Le symbole d’arrache-carotte est centré sur l’axe de buse reporté en dessous de l’empreinte. Après ouverture, les éjecteurs avancent vers le plan de joint et poussent la moulée hors des noyaux.

> [!METHODE]
> On peut tracer en bleu les pièces actives de PF, en rouge celles de PM et en vert le trajet d’alimentation, avec une légende. Le plan de joint garde son symbole. Les symboles de broche et d’éjecteur du DR5 identifient leur fonction même lorsque leurs axes sont parallèles.

## Activité 6 — Valider le choix du moyen de production

**Rappel de cours.** La pression de la matière tend à ouvrir les deux parties du moule. On évalue cette action en multipliant la pression par l’aire projetée perpendiculairement à l’ouverture. La force de verrouillage de la presse doit être au moins égale à l’effort ainsi estimé.

### Q16

> [!INDICATION]
> À l’étape volume, ajoutez l’alimentation aux quatre pièces. À l’étape aire, projetez la couronne de chaque pièce sur le plan de joint.

> [!INDICATION]
> Avant de multiplier la pression par la surface, exprimez ces deux grandeurs dans des unités qui donnent directement des newtons.

#### Solution

Pour quatre pièces identiques, de volume unitaire $V_p$, on calcule

$$V=4V_p.$$

$$S=4\frac{\pi}{4}\left(D_{\mathrm{ext}}^2-D_{\mathrm{int}}^2\right).$$

| Grandeur du DR6 | Calcul | Résultat |
|---|---|---:|
| Volume des quatre pièces $V$ | $4\times1{,}73\ \mathrm{cm^3}$ | 6,92 cm³ |
| Volume d’alimentation | $0{,}25V$ | 1,73 cm³ |
| **Volume de la moulée $V_{\mathrm{tm}}$** | $1{,}25V$ | **8,65 cm³** |
| Surface projetée des quatre pièces $S$ | $\pi(27^2-4^2)\ \mathrm{mm^2}$ | 2 239,96 mm² |
| Surface d’alimentation | $0{,}20S$ | 447,99 mm² |
| **Surface totale $S_t$** | $1{,}20S$ | **2 687,95 mm²** |

La force de fermeture minimale correspond à une pression estimée à $p=85\ \mathrm{MPa}$, soit $85\ \mathrm{N/mm^2}$ (DT10).

$$F_{\mathrm{fm}}=pS_t$$

$$F_{\mathrm{fm}}\simeq 85\times2\,687{,}95\ \mathrm{N}$$

$$\boxed{F_{\mathrm{fm}}\simeq 228{,}5\ \mathrm{kN}}$$

La couronne s’obtient en retranchant le disque intérieur du disque extérieur. Le facteur 4 des quatre pièces compense ici le dénominateur 4 de la formule d’aire en fonction des diamètres. Conservez ensuite une colonne pour le volume et une autre pour l’aire. Les deux estimations d’alimentation du DT10, 25 % et 20 %, s’appliquent à des grandeurs différentes. La conversion $1\ \mathrm{MPa}=1\ \mathrm{N/mm^2}$ permet d’appliquer directement la relation à la surface exprimée en millimètres carrés.

### Q17

> [!INDICATION]
> Placez les besoins chiffrés de la Q16 face aux capacités correspondantes du DT9. Comparez la pression de service dans la même unité que la pression de la presse.

#### Solution

| Critère | Besoin pour quatre pièces | Capacité de l’Arburg 220S |
|---|---:|---:|
| Force de fermeture | 228,5 kN | 250 kN |
| Volume de matière par moulée | 8,65 cm³ | 54 cm³ théoriques |
| Pression d’injection en service | 85 MPa, soit 850 bar | 1 250 bar |

**La presse satisfait les trois critères du dimensionnement demandé.** La force de fermeture disponible dépasse la force estimée d’environ 21,5 kN.

L’estimation de 228,5 kN est calculée à la pression utilisée pour la matière, soit 850 bar au DT10 et sur la fiche du DT11. La fiche de réglage affiche également un plafond paramétré à 1 300 bar. Ce plafond est distinct de la pression de service, mais il dépasse le maximum de 1 250 bar de la presse du DT9 : ce réglage ne se reprend pas tel quel sur cette presse. La fiche concerne d’ailleurs une machine A 025T2 à vis de 18 mm, et non la vis de 25 mm de l’Arburg 220S ; son cycle de 14 s et sa pression de 850 bar sont retenus comme réglage validé pour la pièce, non comme caractéristiques de la presse. Les trois vérifications portent sur les besoins de production du sujet.

## Activité 7 — Estimer les coûts de production

**Rappel de cours.** Un cycle produit une moulée de quatre pièces et le système d’alimentation. Le coût machine s’applique au cycle entier. Les frais de lancement, les frais du moule et le coût de la matière consommée se répartissent sur le nombre de paliers produits au périmètre correspondant.

### Q18

> [!INDICATION]
> Lisez le temps du cycle complet dans le DT11. Suivez les conversions du nombre d’imprimantes vers les pièces, puis des pièces vers les fermetures.

> [!INDICATION]
> Convertissez le prix de la matière en euros par kilogramme. Pensez à ce qui est injecté dans les canaux en plus des quatre pièces.

#### Solution

La série de 500 000 imprimantes exige deux paliers par imprimante et une moulée livre quatre paliers. Le cycle complet du DT11 dure 14 s. En comptant les pièces et l’alimentation dans la masse de grappe, celle-ci vaut $1{,}25$ fois la masse des quatre pièces.

| Donnée du DR6 | Calcul ou lecture | Valeur |
|---|---|---:|
| Investissement $I_o$ | DT10 | 14 300 € |
| Entretien $E$ | DT10 | 1 500 € |
| Nombre total de fermetures $N$ | $500\,000\times2/4$ | **250 000** |
| Frais de lancement $F_{\mathrm{la}}$ | DT10 | 150 € |
| Fermetures par lancement $N_l$ | DT10 | 10 000 |
| Temps de cycle ramené à un palier $t$ | $14/4$ | **3,50 s** |
| Taux horaire $T_H$ | DT10 | 30 €/h |
| Masse des quatre pièces seules | $4\times2{,}45\ \mathrm{g}$ | 0,00980 kg |
| Masse de grappe, alimentation comprise | $1{,}25\times0{,}00980\ \mathrm{kg}$ | **0,01225 kg** |
| Prix matière | $6\,000/1\,000$ | **6 €/kg** |
| Coût matière par palier $C_m$ | $0{,}01225\times6/4$ | **0,018375 €** |

Chaque lancement produit $4N_l$, soit 40 000 paliers. Le million de paliers nécessite donc 25 lancements. Le volume total de Q16 donne aussi une estimation de la masse injectée en multipliant par $1{,}420\ \mathrm{g/cm^3}$. On obtient 12,28 g par moulée, proche des 12,25 g calculés à partir de la masse unitaire. Les deux données d’entrée sont arrondies. Le tableau retient la masse unitaire du DT10.

### Q19

> [!INDICATION]
> Exprimez chacun des quatre postes de la formule en euros pour la même quantité fabriquée. Vérifiez à combien de pièces correspond une fermeture du moule.

#### Solution

L’investissement, l’entretien et les frais de lancement se répartissent sur quatre paliers par fermeture. Avec $t$ exprimé en secondes par palier et $T_H$ en euros par heure, on obtient

$$C=\frac{I_o+E}{4N}+\frac{F_{\mathrm{la}}}{4N_l}+\frac{tT_H}{3\,600}+C_m$$

$$C=\frac{14\,300+1\,500}{1\,000\,000}+\frac{150}{40\,000}+\frac{3{,}50\times30}{3\,600}+0{,}018375$$

$$\boxed{C\simeq 0{,}0671\ \text{euro par palier}}$$

L’application littérale de la formule imprimée du DT10 avec $N$ et $N_l$ en fermetures donnerait 0,1257 €. Elle impute à chaque palier les frais fixes et de lancement d’une moulée entière. **Le prix de revient estimé par palier est inférieur au plafond de 0,20 €.**

Pour contrôler le résultat sur l’ensemble de la série, on peut partir des dépenses totales et les répartir sur le million de paliers.

| Poste | Coût par palier | Vérification sur l’ensemble de la série |
|---|---:|---:|
| Outillage et entretien | 0,01580 € | 15 800 € |
| Lancements | 0,00375 € | 25 lancements à 150 €, soit 3 750 € |
| Temps machine | 0,02917 € | 250 000 cycles de 14 s à 30 €/h, soit environ 29 166,67 € |
| Matière | 0,01838 € | 250 000 grappes de 0,01225 kg à 6 €/kg, soit 18 375 € |

> [!PIEGE]
> En divisant l’outillage par le nombre de fermetures, on obtient un montant par moulée. Affectez un quart de cette somme à chaque palier avant d’ajouter les autres postes unitaires.

## Bilan

Le frein se conçoit en suivant le trajet de la charge depuis le ressort jusqu’aux butées. La comparaison S1–S3 repose sur deux grandeurs à conserver jusqu’au bout, le coût fixe et le coût d’un montage. Le choix du POM combine d’abord des seuils de résistance, de raideur, d’humidité et de prix, puis les deux critères environnementaux.

Pour le Flip, refaites la chaîne de cotes dans le sens de la flèche de jeu et vérifiez physiquement le signe de chaque cote. Un jeu nominal admissible peut coexister avec une interférence à l’un des extrêmes. Les croquis d’injection reprennent cette même logique de surfaces, en préservant les contacts fonctionnels, en évidant les volumes épais à partir de faces libres et en traçant l’accès des broches depuis chaque demi-moule.

Le calcul de fermeture utilise l’aire projetée avec l’alimentation. Le prix de revient utilise une unité de référence commune, le palier moulé, pour additionner les postes. Les conversions minute–heure à l’assemblage et seconde–heure à l’injection sont à contrôler dans les applications numériques.
