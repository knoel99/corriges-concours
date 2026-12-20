# BTS CRSA — e4 bts crsa juin sujet 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ea6b62d8b03c2befe23d3bc68e3d7f6d7eaf76f6#diff-c1e76a1f837cb71a8fc0013afb84fd1ec7b525d2ba6cd534379d82438b86b75b) |

## Présentation du sujet

L’épreuve E4, « Conception préliminaire d’un système automatique », dure **4 h 30** et a pour coefficient **3**. Une conditionneuse reçoit deux formats de savons. Elle doit suivre la cadence de fabrication, remplir les boîtes et permettre un contrôle par échantillonnage. Deux contraintes structurent l’étude : le temps entre deux arrivées et la place disponible pour le transfert.

Les neuf pages disponibles portent le titre *Éléments de correction* et la référence 2106-CSE4CSA-C. La numérotation Q1 à Q19 et les schémas sont visibles sur le PDF. Les Q7 à Q10 renvoient ensemble au document réponses 3. Pour se repérer, on suit l’ordre des figures 1 à 3, puis du tableau de synthèse.

| Questions | Travail à mener | Temps indicatif (proposition) |
|---|---|---:|
| Q1 à Q6 | Passer de la cadence au temps disponible, puis organiser les opérations de contrôle. | 75 min |
| Q7 à Q10 | Comparer trois implantations à partir des points que doit atteindre le préhenseur. | 55 min |
| Q11 à Q14 | Étudier les protections, établir les coûts et choisir le robot et la préhension. | 60 min |
| Q15 à Q19 | Dimensionner le convoyeur de caisses et compléter les liaisons de commande. | 50 min |

Cette répartition est une proposition du rédacteur : les éléments de correction ne fixent aucun temps par question. Il reste 15 min pour lire le dossier et 15 min pour relire les réponses. Les conversions des Q1 à Q3, le chiffrage de Q12 et le pas maximal de Q16 sont abordables indépendamment des tracés. Les deux difficultés principales sont la lecture des temps libres en Q6 et le choix de la dimension de caisse à utiliser en Q16 et Q17.

## Cadence et regroupement des savons

**Rappel de cours.** La cadence compte des produits par unité de temps. La période mesure la durée par produit. Sur un convoyeur à vitesse constante, le pas est la distance parcourue pendant une période. On le mesure entre deux points homologues, par exemple les faces avant de deux savons consécutifs.

### Q1

> [!INDICATION]
> Partir d’une heure de production. Exprimer sa durée dans l’unité demandée avant de la répartir entre les savons.

#### Solution

On cherche une durée en secondes par savon. Si $C$ savons arrivent régulièrement en une heure, la période entre arrivées est

$$
t=\frac{3\,600}{C}
$$

La ligne fournit 850 savons pendant ces 3 600 s. Avec cette cadence,

$$
t=\frac{3\,600}{850}\ \mathrm{s}
$$

$$
\boxed{t\approx 4{,}235\ \mathrm{s}}
$$

À raison d’un savon toutes les 4 s, la ligne en livrerait 900 par heure. Pour en livrer 850, la période doit donc être légèrement supérieure à 4 s.

### Q2

> [!INDICATION]
> Dessiner deux savons successifs et marquer les 270 mm de vide entre eux. Quelle distance sépare leurs deux faces avant ?

> [!INDICATION]
> Écrire la distance franchie pendant la période de Q1. Faire le calcul dans une première unité, puis convertir le résultat en mètres par minute.

#### Solution

Le premier savon doit avancer assez pour libérer sa propre longueur $L$ et ménager l’intervalle libre $e$. Si les longueurs sont exprimées en millimètres, le pas minimal s’écrit

$$
P_{\min}=L+e
$$

À la cadence imposée, la vitesse minimale en mm/s est donc

$$
v_{\min}=\frac{L+e}{t}
$$

Pour A, on additionne 63,5 mm et 270 mm. Pour B, on additionne 68 mm et 270 mm. En conservant la valeur exacte de la période dans le calcul, on obtient

$$
v_A=\frac{333{,}5\times850}{3\,600}\ \mathrm{mm/s}
$$

$$
v_B=\frac{338\times850}{3\,600}\ \mathrm{mm/s}
$$

En une minute, le convoyeur avance 60 fois plus loin qu’en une seconde. Il faut ensuite diviser le nombre de millimètres par 1 000 pour obtenir des mètres.

| Format | Pas minimal (mm) | Vitesse (mm/s) | Vitesse (m/min) | Au centième |
|---|---:|---:|---:|---:|
| A | 333,5 | 78,74 | 4,72458… | **4,72 m/min** |
| B | 338 | 79,81 | 4,78833… | **4,79 m/min** |

**Le format B demande la vitesse la plus élevée.** Le réglage à 5 m/min donné pour la suite dépasse les deux seuils.

> [!PIEGE]
> Pour B, couper les décimales après le 8 donne 4,78 m/min, valeur imprimée dans les éléments de correction. La troisième décimale impose d’arrondir à 4,79 m/min. Lorsqu’on choisit un réglage, le comparer au seuil avant arrondi.

### Q3

> [!INDICATION]
> Au réglage commun, repartir de la période d’arrivée. Le convoyeur parcourt-il encore exactement la distance minimale de Q2 ?

> [!INDICATION]
> Prendre comme origine l’instant où une rangée vient d’être achevée. Compter les nouvelles arrivées nécessaires pour en achever une autre.

#### Solution

À 5 m/min, le convoyeur avance de 5 000 mm en 60 s. Pour une vitesse $v$ en m/min, le pas réel en mm est

$$
P=\frac{1\,000\,v\,t}{60}
$$

$$
P\approx352{,}94\ \mathrm{mm}
$$

On utilise **353 mm** comme dans le document réponses 1. Ce pas laisse environ 289,5 mm entre deux savons A et 285 mm entre deux savons B, ce qui confirme la compatibilité avec les 270 mm demandés.

Il faut $n$ arrivées pour reconstituer une rangée de $n$ savons. La distance à parcourir et la durée correspondante s’écrivent, avec $D$ en mm et $t_r$ en secondes,

$$
D=nP
$$

$$
t_r=60\,\frac{D/1\,000}{v}
$$

| Document réponses 1 | Savons A | Savons B |
|---|---:|---:|
| Vitesse (m/min) | 5 | 5 |
| Pas adopté (mm) | 353 | 353 |
| Nombre de pas | 7 | 5 |
| Calcul de la distance (mm) | $7\times353$ | $5\times353$ |
| Distance (mm) | 2 471 | 1 765 |
| Durée en minutes | $2{,}471/5$ | $1{,}765/5$ |
| Résultat en minutes | 0,4942 | 0,353 |
| Résultat en secondes | **29,652** | **21,18** |

**Le format B est le plus contraignant pour le conditionnement.** Avec cinq savons par rangée, le système doit se rendre disponible plus souvent qu’avec sept. La durée entre rangées descend à 21,18 s.

> [!METHODE]
> Contrôler le résultat en multipliant directement la période d’arrivée par le nombre de savons. Le petit écart avec le tableau vient de l’arrondi du pas à 353 mm. Compter les intervalles entre le premier et le dernier savon d’une même rangée donnerait seulement $n-1$ périodes.

## Remplissage et contrôle des échantillons

**Rappel de cours.** Un diagramme d’activité décrit l’ordre logique des opérations. Un losange traduit un choix, une divergence en parallèle lance plusieurs activités et une synchronisation permet de reprendre quand les conditions nécessaires sont réunies. Le chronogramme complète cette description en plaçant les opérations sur un axe de temps commun.

### Q4

> [!INDICATION]
> Suivre séparément la boîte de production et la boîte à échantillons. Repérer l’endroit où le résultat du contrôle intervient dans le cycle de remplissage.

> [!INDICATION]
> Pour achever la branche de remplissage, distinguer ce qui se répète à chaque rangée, à chaque changement de couche et à chaque changement de boîte.

#### Solution

**Départ en parallèle.** La première branche amène une boîte de production vide et évacue la boîte pleine précédente. La seconde prépare puis contrôle les échantillons, selon l’ordre du document réponses 2.

1. Dépiler une boîte à échantillons.
2. Ouvrir cette boîte et stocker son couvercle.
3. Transférer les échantillons vers le poste de contrôle.
4. Les contrôler et les peser.
5. Les transférer vers la boîte à échantillons et refermer celle-ci.
6. Exploiter le résultat du contrôle. Si les savons sont non conformes, informer l’opérateur et rejoindre la fin du diagramme. Si les savons sont conformes, rejoindre la branche de la boîte de production.

**Remplissage.** Une fois la boîte vide en place et la conformité acquise, ouvrir la boîte de production et stocker son couvercle. Le tableau suivant donne les enchaînements à reporter dans les cases et les losanges.

| Repère de lecture | Action ou décision | Étape suivante |
|---|---|---|
| A | Transférer une rangée de savons. | Passer en B. |
| B | La couche est-elle complète ? | Si oui, passer en C. Sinon, revenir en A. |
| C | La boîte est-elle complète ? | Si oui, passer en E. Sinon, passer en D. |
| D | Déposer un intercalaire. | Revenir en A pour la couche suivante. |
| E | Fermer la boîte. | Terminer le cycle. |

**La boucle de remplissage reprend toujours au transfert d’une rangée.** L’intercalaire intervient uniquement si une couche est achevée et si une autre doit être constituée.

> [!METHODE]
> Vérifier le tracé en suivant trois cas. Au milieu d’une couche, le robot reprend une rangée. À la fin d’une couche intermédiaire, il dépose un intercalaire. À la fin de la dernière couche, il récupère le couvercle. Chaque retour doit conduire à l’action correcte sans rouvrir la boîte.

### Q5

> [!INDICATION]
> Relever les durées élémentaires de chaque synoptique dans l’ordre. Situer la prise d’image dans le premier et la compter une seule fois.

#### Solution

La durée d’une séquence d’opérations successives est la somme de leurs durées. On peut grouper les opérations consécutives de même durée. Dans le synoptique 1, la prise d’image est la sixième opération, après une seconde et quatre demi-secondes.

$$
T_1=(1+4\times0{,}5+\underbrace{1}_{\text{image}}+1+5\times0{,}5+1)\,\mathrm{s}
$$

$$
\boxed{T_1=8{,}5\ \mathrm{s}}
$$

Le synoptique 2 commence par trois demi-secondes et se termine par une opération de deux secondes.

$$
T_2=(3\times0{,}5+1+2\times0{,}5+2)\,\mathrm{s}
$$

$$
\boxed{T_2=5{,}5\ \mathrm{s}}
$$

Dans le synoptique 3, la première opération dure une seconde au lieu d’une demi-seconde. Le reste est identique au synoptique 2.

$$
T_3=(1+2\times0{,}5+1+2\times0{,}5+2)\,\mathrm{s}
$$

$$
\boxed{T_3=6\ \mathrm{s}}
$$

Les trois séquences réclament au total **20 s** de disponibilité du système de transfert.

### Q6

> [!INDICATION]
> Aligner les lignes du chronogramme. Pendant la constitution d’une rangée, repérer ce que fait encore le système de transfert pour la rangée précédente.

> [!INDICATION]
> Relever, dans chaque colonne, la durée continue qui reste entre le retour à l’origine et le transfert suivant. Tester chaque affectation dans l’ordre des synoptiques.

#### Solution

À première vue, les 20 s de Q5 tiennent dans les 21,18 s de formation d’une rangée B. Or le système de transfert est encore occupé au début de chaque période. Il dépose la rangée précédente puis revient en position d’origine.

Sur le document réponses 1, on part du bord droit de la plage de retour et on s’arrête au début du prochain transfert. Les durées libres lues pour les rangées 3, 4 et 5 sont respectivement de 10 s, 7 s et 6,5 s. **Aucune ne permet d’exécuter les trois synoptiques à la suite.**

Pour chaque rangée, on calcule la marge en retranchant la durée de l’opération prévue au temps libre.

$$
m=T_{\mathrm{libre}}-T_{\mathrm{synoptique}}
$$

| Rangée en formation | Rangée déposée en début de période | Temps libre | Travail à placer | Marge |
|---|---:|---:|---|---:|
| 3 | 2 | 10 s | Synoptique 1 de 8,5 s | **1,5 s** |
| 4 | 3 | 7 s | Synoptique 2 de 5,5 s | **1,5 s** |
| 5 | 4 | 6,5 s | Synoptique 3 de 6 s | **0,5 s** |

Le premier synoptique est le plus long. Seule la formation de la rangée 3 lui laisse assez de temps. **On exécute donc le premier pendant la rangée 3, le deuxième pendant la rangée 4 et le troisième pendant la rangée 5.** La marge la plus faible est de 0,5 s.

> [!PIEGE]
> Les trois créneaux laissent au total 23,5 s. Cette somme suffit pour 20 s de travail, mais elle ne prouve pas à elle seule la faisabilité. Une séquence de 8,5 s ne tient dans aucun des deux derniers créneaux.

## Implantation du système de transfert

Les trois figures du document réponses 3 représentent le poste vu de dessus. Le rectangle d’implantation mesure 1 000 mm de large sur 2 800 mm de long. Le convoyeur de savons est à droite. La position de remplissage et l’évacuation des boîtes apparaissent à gauche sur les deux premières figures.

**Rappel de cours.** La course d’un axe se mesure entre ses deux positions extrêmes. Pour un bras qui pivote autour d’une base, la portée se mesure depuis cette base. Les points à relever sont les positions où l’outil doit saisir ou déposer les produits.

### Q7

> [!INDICATION]
> Sur la figure 1, marquer le centre de la rangée à saisir, les positions de dépose dans la boîte et les prises d’accessoires. Projeter ces points sur les deux directions du plan.

> [!INDICATION]
> Tracer deux droites parallèles à chaque axe, passant par les positions extrêmes. Utiliser les cotes de la figure pour déterminer les côtés du rectangle obtenu.

#### Solution

Les deux premiers axes du robot cartésien règlent la position horizontale du préhenseur. On choisit $x$ transversal aux convoyeurs et $y$ suivant leur longueur. Les courses utiles dans le plan se déterminent par différence de coordonnées.

$$
C_x=x_{\max}-x_{\min}
$$

$$
C_y=y_{\max}-y_{\min}
$$

Sur le plan, on retrouve les positions en suivant les deux directions.

| Direction | Construction sur la figure 1 | Cote lue |
|---|---|---:|
| Transversale | Relier la position utile sur le convoyeur de boîtes à la prise sur le convoyeur de savons. | **725 mm** |
| Longitudinale | Encadrer les points utiles les plus éloignés dans le sens des convoyeurs, en incluant le poste des boîtes à échantillons. | **675 mm** |

Le rectangle de travail couvre les prises d’intercalaires et de couvercles entre les convoyeurs ainsi que les points de contrôle. Le troisième axe sert au levage et à la dépose. **Le tracé demandé en vue de dessus est un rectangle de 725 mm sur 675 mm.**

> [!METHODE]
> Pour relever une course sur un dessin, repérer les positions du même point de l’outil à chaque étape. Une course mesurée jusqu’au bord extérieur d’un magasin peut surestimer le déplacement si la prise se fait au centre de la pile.

### Q8

> [!INDICATION]
> Sur la figure 2, repérer la zone de fixation de la base. Quels points de prise ou de dépose sont les plus éloignés de ce centre ?

> [!INDICATION]
> Examiner le symbole qui précède la cote oblique. Déterminer l’ouverture du compas nécessaire pour reproduire le cercle à l’échelle du plan.

#### Solution

On place le centre $O$ sur la fixation du robot polyarticulé, entre le stockage des intercalaires et celui des couvercles. Pour chacun des points utiles $M_i$, on considère la distance $OM_i$. Le cercle de travail doit s’étendre au moins jusqu’au plus éloigné.

La cote oblique de la figure 2 traverse le cercle en passant par son centre. Le symbole de diamètre donne **1 125 mm** pour le cercle de travail. La portée radiale représentée vaut donc

$$
R=\frac{D_{\mathrm{cercle}}}{2}
$$

$$
\boxed{R=562{,}5\ \mathrm{mm}}
$$

Avec ce rayon à l’échelle du plan, tracer le cercle centré en $O$. Vérifier la prise sur le convoyeur de savons, les déposes dans la boîte, le stockage des accessoires, le dépilage des boîtes à échantillons et la pesée. **Les positions utiles sont desservies par le bras.**

> [!PIEGE]
> Une partie du disque de portée dépasse le cadre de 1 000 mm de large. Le disque représente les positions accessibles au bras. L’installation n’oblige pas à employer toute cette surface. Pour le critère étudié, on vérifie où sont implantés les postes et si le bras les atteint.

### Q9

> [!INDICATION]
> Sur la figure 3, affecter l’un des axes du portique au levage. Combien de directions de déplacement reste-t-il dans la vue de dessus ?

> [!INDICATION]
> Garder le convoyeur de savons à sa place. Reporter les autres postes en suivant la seule direction de transfert horizontale disponible et contrôler la limite de gauche.

#### Solution

Le portique à deux axes combine un mouvement de levage et une translation horizontale. Le point de prise se déplace donc sur une droite dans la vue de dessus. Les postes qui étaient décalés dans le sens des convoyeurs doivent désormais être côte à côte.

La disposition de la figure 3 se lit de droite à gauche. On part de la rangée de savons, on aligne les emplacements d’échantillonnage et de stockage, puis on place la boîte à remplir à l’autre extrémité de la course. Le convoyeur de boîtes doit encore se prolonger vers la zone d’évacuation.

Le tracé montre que les emplacements nécessaires repoussent ce convoyeur au-delà du bord gauche de la largeur disponible. **Le portique à deux axes ne tient pas dans l’implantation proposée.**

### Q10

> [!INDICATION]
> Pour chaque architecture, contrôler à la fois la place qu’occupent les postes et la possibilité d’atteindre chacune des prises et déposes.

#### Solution

Le tableau de synthèse du document réponses 3 réunit les trois vérifications.

| Système | Adapté à l’implantation ? | Motif |
|---|:---:|---|
| Portique 2 axes | **Non** | Le convoyeur de boîtes sort du cadre lorsque les postes sont alignés. |
| Robot cartésien 3 axes | **Oui** | Les deux mouvements horizontaux permettent de répartir les postes dans la largeur et la longueur disponibles. |
| Robot polyarticulé | **Oui** | La fixation tient entre les magasins et le cercle de travail couvre les positions nécessaires. |

**Les solutions cartésienne et polyarticulée restent en concurrence.** Le choix entre elles fait intervenir les conditions d’accès au poste et le coût de l’installation complète.

## Protection du poste, choix du robot et préhension

**Rappel de cours.** Pour comparer des offres, il faut chiffrer le même service rendu. Le coût d’une cellule comprend le matériel et les équipements complémentaires nécessaires dans chaque configuration. La compatibilité avec l’activité de l’opérateur reste un critère de choix à part entière.

### Q11

> [!INDICATION]
> Sur le plan, distinguer les côtés du poste sans passage, les accès utilisés pour le réapprovisionnement et les traversées du convoyeur de caisses.

> [!INDICATION]
> Associer chaque symbole de la légende à un usage. Compter les passages aux deux extrémités du poste.

#### Solution

On veut réserver l’espace de travail du robot tout en laissant circuler les caisses et en permettant le chargement des intercalaires et des boîtes à échantillons. Le plan de la page 6 se complète de la façon suivante.

| Emplacement sur le plan | Élément à représenter | Fonction dans le projet |
|---|---|---|
| Côtés gauche et droit, le long de la zone de travail | Enceinte grillagée sur la partie cotée 1 300 mm | Séparer la zone de travail des zones accessibles par les côtés. |
| Ouvertures centrales entre les deux convoyeurs, en haut et en bas du plan | Une barrière immatérielle en travers de chaque ouverture | Conserver un accès surveillé pour l’approvisionnement en consommables. |
| Traversées du convoyeur de caisses, à gauche du plan | Un tunnel à l’entrée et un à la sortie | Permettre le passage des caisses en faisant obstacle à l’accès direct à la zone robotisée. |

Le tracé comporte donc **une enceinte partiellement ouverte, deux barrières immatérielles et deux tunnels**. La cote de 1 300 mm est lue dans le plan horizontal. Elle ne donne pas la hauteur du grillage.

### Q12

> [!INDICATION]
> Reprendre le nombre de barrières de Q11. Pour chaque ligne du document réponses 5, identifier si le prix s’applique à l’unité, au mètre carré ou à l’ensemble du matériel.

> [!INDICATION]
> Comparer les trois colonnes une fois les frais de protection ajoutés. Pour vérifier la surface facturée, utiliser le coût d’enceinte et le prix au mètre carré.

#### Solution

Soit $S$ la surface de grillage en m² et $n_b$ le nombre de barrières. Le document indique un tarif de 250 €/m² pour l’enceinte et un prix de 2 100 € par barrière. Les montants sont déjà TTC.

$$
C_{\text{enceinte}}=250S
$$

$$
C_{\text{barrières}}=2\,100n_b
$$

Pour les robots cartésien et polyarticulé classique, la ligne « Enceinte grillagée » donne 950 €. On peut en déduire la surface prise en compte.

$$
S=\frac{950}{250}\ \mathrm{m^2}
$$

$$
S=3{,}8\ \mathrm{m^2}
$$

Les deux barrières de Q11 coûtent ensemble 4 200 €. Le supplément total atteint donc **5 150 €** pour chacune de ces deux architectures. Pour le robot collaboratif, les deux lignes de protection sont chiffrées à zéro dans le scénario du document réponses 5.

$$
C_{\text{total}}=C_{\text{matériel}}+C_{\text{enceinte}}+C_{\text{barrières}}
$$

| Poste TTC | Cartésien | Polyarticulé classique | Polyarticulé collaboratif |
|---|---:|---:|---:|
| Matériel | 21 000 € | 20 000 € | 26 000 € |
| Enceinte grillagée | 950 € | 950 € | 0 € |
| Barrières immatérielles | 4 200 € | 4 200 € | 0 € |
| **Total** | **26 150 €** | **25 150 €** | **26 000 €** |

Le cartésien coûte 1 000 € de plus que le polyarticulé classique et 150 € de plus que le collaboratif. **On élimine le robot cartésien**, le plus cher des trois une fois les protections intégrées.

> [!PIEGE]
> Multiplier la largeur de la cellule par sa longueur donne une aire au sol. Le tarif du grillage s’applique à la surface des panneaux. Les 3,8 m² se déduisent ici de la ligne de coût, la hauteur des panneaux n’étant pas précisée.

### Q13

> [!INDICATION]
> Calculer l’écart de coût entre les deux solutions restantes. Examiner ensuite ce que fait l’opérateur à proximité des magasins de consommables.

#### Solution

Le robot polyarticulé classique est le moins coûteux. On évalue le supplément pour passer à la version collaborative en comparant les coûts complets en euros TTC.

$$
\Delta C=C_{\mathrm{collaboratif}}-C_{\mathrm{classique}}
$$

$$
\Delta C=26\,000-25\,150
$$

$$
\boxed{\Delta C=850\ \text{euros}}
$$

L’opérateur doit pouvoir travailler à proximité du robot, en particulier pour renouveler les consommables. Ce besoin justifie le supplément de 850 €. **La solution retenue est le robot polyarticulé collaboratif à 26 000 € TTC.**

Le chiffrage concerne la configuration de l’étude. L’analyse des risques de la cellule complète doit tenir compte du robot, de son outil, des produits manipulés et des mouvements prévus.

### Q14

> [!INDICATION]
> Examiner chaque objet à trois moments du transfert. Comment le saisir, comment le tenir sans le détériorer et comment le relâcher dans l’espace disponible ?

> [!INDICATION]
> Pour chaque principe, repérer la propriété physique nécessaire à la prise. Vérifier aussi la place qu’occuperait l’outil entre le produit et la paroi de la boîte.

#### Solution

**Rappel de cours.** Un préhenseur magnétique a besoin d’une surface sensible à l’attraction de l’aimant. Une ventouse utilise une différence de pression. Sa lèvre doit assurer l’étanchéité au contact de l’objet. Une pince a besoin de faces accessibles pour les mors et d’un effort de serrage compatible avec la fragilité du produit.

| Technique | Savon | Intercalaire | Couvercle |
|---|:---:|:---:|:---:|
| Magnétisme | Non | Non | Non |
| Aspiration | **Oui** | **Oui** | **Oui** |
| Pincement | Non | Non | Non |

- **Magnétisme.** Les trois objets sont dépourvus de face ferromagnétique exploitable pour la prise.
- **Aspiration.** La face supérieure des objets est suffisamment lisse pour les ventouses. En arrivant par le dessus, l’outil laisse les côtés libres pour la dépose en boîte.
- **Pincement.** Le savon risque de garder la marque des mors. L’intercalaire est mince et risque de se plier ou de se déchirer. Au moment de coiffer la boîte avec le couvercle, les mors latéraux peuvent gêner l’emboîtement.

**Le préhenseur retenu fonctionne par aspiration.** On peut répartir les ventouses en groupes commandés indépendamment pour saisir une rangée complète ou un accessoire. Cette solution limite l’encombrement latéral pour un coût modéré.

## Convoyage des caisses

**Rappel de cours.** Une zone d’accumulation peut recevoir et immobiliser une caisse. Le pas des rouleaux est l’entraxe de deux rouleaux successifs. Il détermine à la fois le nombre d’appuis d’une caisse et les longueurs de zone réalisables avec un nombre entier de pas.

### Q15

> [!INDICATION]
> Imaginer une caisse immobilisée au remplissage. Examiner ce qui doit arriver à la caisse qui la suit, puis à une troisième caisse plus loin en amont.

#### Solution

L’objectif est une accumulation sans pression, désignée par le sigle ZPA. Une caisse doit pouvoir s’arrêter avant une zone déjà occupée. À la libération de cette zone, la caisse en attente peut avancer sans que toute la file démarre en même temps.

| Technique | Compatible ? | Explication |
|---|:---:|---|
| Bande unique | Non | La bande est entraînée d’un seul tenant. L’arrêter pour une caisse arrête aussi le transport des autres. |
| Rouleaux motorisés par zones | Oui | La commande peut immobiliser les rouleaux d’une zone pendant que ceux d’une autre continuent à tourner. |

**Le convoyeur à rouleaux commandés par zones indépendantes convient à l’accumulation sans pression.**

> [!METHODE]
> Pour justifier un choix de convoyage, décrire deux mouvements que l’installation doit pouvoir effectuer au même instant. Ici, une caisse attend et une autre avance. C’est l’indépendance des entraînements qui le permet.

### Q16

> [!INDICATION]
> Relever la dimension de chaque caisse parallèle au déplacement. Appliquer la règle de soutien sur trois rouleaux, puis rechercher la contrainte commune aux deux caisses.

#### Solution

Une caisse se déplace dans le sens de sa longueur $L_c$. Il faut qu’elle conserve trois appuis, y compris lorsque son bord arrière vient de quitter un rouleau. Dans cette position, les trois rouleaux suivants sont à des distances voisines d’un, deux et trois pas de ce bord.

La condition sur le pas $p$ s’écrit donc

$$
3p\leq L_c
$$

$$
p_{\max}=\frac{L_c}{3}
$$

| Longueur dans le sens du mouvement | Calcul | Pas maximal |
|---|---:|---:|
| 390 mm | $390/3$ | **130 mm** |
| 500 mm | $500/3$ | **166,7 mm environ** |

Les deux formats passent sur le même équipement. Il faut respecter la limite la plus basse, soit **130 mm**. Les pas standard de 120 et de 90 mm passent tous les deux ce premier contrôle.

> [!PIEGE]
> Trois rouleaux successifs occupent deux intervalles entre leurs axes extrêmes. La caisse peut cependant se trouver entre deux positions d’alignement. Une longueur de deux pas ne garantit donc pas trois appuis tout au long du déplacement.

### Q17

> [!INDICATION]
> Une fois vérifié le soutien de la caisse, chercher celle qui occupe le plus de place à l’arrêt. Ajouter à sa longueur la distance d’arrêt, que l’on peut laisser sous forme littérale.

> [!INDICATION]
> Calculer le nombre entier de pas nécessaire pour une zone avant de passer aux quatre zones. Comparer aussi la longueur de chaque zone au quart de la place disponible.

#### Solution

**Place disponible.** Sur les 2 800 mm du plan, 600 mm sont réservés à l’évacuation des boîtes. Il reste **2 200 mm** pour le convoyeur étudié, soit au maximum 550 mm par zone si les quatre zones sont identiques.

**Nombre de rouleaux.** Une zone doit pouvoir recevoir la caisse de 500 mm et absorber sa distance d’arrêt $d_a$. Pour le document réponses 6, on note $N$ le nombre de rouleaux par zone. Les longueurs et le pas $p$ sont en millimètres.

$$
N=\left\lceil\frac{500+d_a}{p}\right\rceil
$$

Les signes de plafond indiquent que l’on prend le premier entier supérieur ou égal au quotient. Avec la convention du tableau, la longueur de zone et la longueur totale valent

$$
ZL=Np
$$

$$
ML=4ZL
$$

**Vérification des deux colonnes.** La valeur précise de $d_a$ n’est pas indiquée. Le tableau donne six rouleaux au pas de 90 mm, ce qui permet de retrouver une borne.

$$
500+d_a\leq 6\times90
$$

$$
d_a\leq40\ \mathrm{mm}
$$

Ainsi, la longueur à réserver par caisse est comprise entre 500 et 540 mm. On peut vérifier chaque arrondi sans attribuer une valeur particulière à $d_a$.

- **Au pas de 120 mm**, quatre pas totalisent 480 mm, trop peu même pour la caisse seule. Cinq pas offrent 600 mm. On dépasse les 550 mm disponibles par zone.
- **Au pas de 90 mm**, cinq pas ne donnent que 450 mm. Six pas offrent 540 mm, ce qui satisfait à la fois la contrainte d’arrêt du tableau et la limite d’implantation.

| Grandeur | Pas de 120 mm | Pas de 90 mm |
|---|---:|---:|
| Nombre de rouleaux par zone | 5 | 6 |
| Longueur de zone (mm) | 600 | 540 |
| Nombre total de rouleaux | 20 | 24 |
| Longueur du convoyeur (mm) | 2 400 | 2 160 |
| Place restante sur les 2 200 mm | Dépassement de 200 mm | Marge de 40 mm |
| Convoyeur adapté | **Non** | **Oui** |

**On retient le pas de 90 mm, avec quatre zones de six rouleaux.** La caisse courte de 390 mm a fixé le pas maximal en Q16. La caisse longue de 500 mm a fixé la place nécessaire en Q17.

> [!PIEGE]
> Deux grandeurs donnent ici le même nombre. Les 40 mm entre 540 et 500 mm bornent la distance d’arrêt dans une zone. Les 40 mm entre 2 200 et 2 160 mm mesurent la place restante pour le convoyeur entier.

## Commande et communications

**Rappel de cours.** L’automate programmable industriel (API) traite les informations des capteurs et pilote les actionneurs par leurs interfaces de commande. Une interface homme-machine (IHM) donne à l’opérateur accès aux informations et aux commandes du poste. Sur un schéma de communication, il faut identifier les deux équipements reliés avant de nommer leur liaison.

### Q18

> [!INDICATION]
> Trier les cartes selon leur capacité à communiquer avec le réseau de la ligne. Pour chaque référence compatible, comparer le nombre de zones gérées au nombre de zones du convoyeur.

#### Solution

Les deux cartes proposées qui disposent de la communication Ethernet sont la Conveyor Control et la MultiControl. Une carte peut commander plusieurs zones. En notant $z$ le nombre de zones par carte, on obtient pour les quatre zones

$$
n_{\mathrm{cartes}}=\left\lceil\frac{4}{z}\right\rceil
$$

| Référence | Zones par carte | Cartes nécessaires | Exemple de répartition |
|---|---:|---:|---|
| Conveyor Control | 2 | **2** | Zones 1 et 2 sur la première, 3 et 4 sur la seconde. |
| MultiControl | 4 | **1** | Zones 1 à 4 sur la même carte. |

**Les deux architectures conviennent.** Une seule MultiControl suffit si l’on souhaite regrouper la commande sur une carte. Avec deux Conveyor Control, chaque carte gère une paire de zones.

> [!METHODE]
> Le nombre de rouleaux donne une grandeur mécanique. Pour commander l’accumulation, compter les groupes de rouleaux qui doivent pouvoir démarrer et s’arrêter séparément.

### Q19

> [!INDICATION]
> Sur le document réponses 7, suivre d’abord toutes les lignes qui convergent vers le routeur. Repartir ensuite de l’automate pour identifier ses liaisons directes.

> [!INDICATION]
> Distinguer le convoyeur à zones de celui dont la vitesse est réglée par un variateur. Pour chacun, repérer l’équipement qui reçoit les ordres.

#### Solution

Le routeur est le point commun du réseau de la ligne. On inscrit **Ethernet** sur les liaisons entre le routeur et chacun des équipements suivants.

| Équipement relié au routeur | Fonction |
|---|---|
| PC | Poste informatique de la ligne |
| IHM de la boudineuse | Dialogue avec l’opérateur de la boudineuse |
| IHM de la conditionneuse | Dialogue avec l’opérateur de la conditionneuse |
| Commande du convoyeur de caisses | Gestion des quatre zones |
| Caméra des échantillons | Acquisition d’images |
| Poste de pesée des échantillons | Mesure de la masse |
| Automate programmable industriel | Commande de la ligne |

Le routeur est également relié à Internet sur le dessin. Pour compléter la partie basse du document, on suit les trois départs directs de l’API. Les possibilités indiquées pour le variateur et le robot correspondent à des choix de liaison.

```text
API
├── Connexion filaire ──── Capteurs
├── Modbus ou CANopen ──── Variateur ──── Convoyeur de savons
└── Modbus ou Ethernet ─── Robot polyarticulé
```

**Le convoyeur de caisses rejoint le routeur par Ethernet. Pour les savons, le variateur commande la vitesse du moteur du convoyeur.** La mention « Modbus ou CANopen » appartient à la liaison de l’automate au variateur. La liaison de l’automate au robot porte la mention « Modbus ou Ethernet ».

> [!PIEGE]
> La flèche qui relie le variateur au convoyeur de savons représente l’entraînement. Placer sur cette flèche le protocole d’échange avec l’API reviendrait à confondre la transmission d’un ordre avec celle de la puissance au moteur.

## Bilan

**Les résultats à relier.** À 850 savons par heure et 5 m/min, une rangée de cinq savons B se forme en 21,18 s. Le plus long des trois temps libres étudiés, celui de la rangée 3, n’est que de 10 s. Les trois synoptiques se répartissent donc sur trois rangées. Le poste retenu utilise un robot polyarticulé collaboratif à 26 000 € TTC et un préhenseur à ventouses. Le convoyeur à rouleaux au pas de 90 mm occupe 2 160 mm et sa commande doit gérer quatre zones.

**Trois méthodes à réutiliser.**

- Pour une étude de cadence, identifier l’événement qui se répète, puis isoler sur le chronogramme les intervalles où la ressource est disponible. En Q6, cette lecture fait apparaître une marge minimale de 0,5 s.
- Pour une comparaison d’architectures, éliminer les implantations impossibles, chiffrer les solutions complètes et justifier le choix final par l’usage. En Q13, le travail près de l’opérateur explique l’écart de 850 €.
- Pour dimensionner un équipement commun, chercher le format le plus contraignant pour chaque critère. Sur ce convoyeur, la plus petite caisse impose l’espacement maximal des rouleaux, la plus grande impose la longueur de zone et le nombre de zones fixe la capacité de la commande.
