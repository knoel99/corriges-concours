# École normale — Physique 1850 · Corrigé guidé

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

> Corrigé rédigé par IA. Proposition de solution non officielle.

## Présentation du sujet

La composition comporte deux demandes sur deux pages. La première exige des expériences permettant de distinguer séparation et production des couleurs. La seconde porte sur une mesure locale, alors qu'un électroscope relié au conducteur entier renseignerait sur son état électrique global. Dans chaque cas, préciser ce qu'on maintient fixe donne à l'observation sa valeur de preuve.

## Décomposition et recomposition de la lumière

> [!INDICATION]
> Après le premier prisme, comparer deux interprétations. La couleur dépend-elle seulement de l'appareil traversé ou garde-t-elle une propriété particulière quand on change d'appareil ?

> [!INDICATION]
> Réserver au second prisme une composante étroite du spectre. Dans une autre expérience, réunir au même endroit les composantes d'abord séparées.

#### Solution

La lumière solaire traverse une fente étroite, puis un prisme de verre. Avec une lentille qui forme l'image de la fente sur un écran, on distingue des images rouges, orangées, jaunes, vertes, bleues et violettes qui se raccordent. Chaque image tombe à un endroit différent parce que les rayons qui la forment ont subi une déviation différente. Pour le verre ordinaire, le violet est plus dévié que le rouge. Une fente large ferait chevaucher les images et brouillerait la séparation.

À ce stade, le prisme pourrait encore sembler produire des couleurs. Plaçons dans le spectre un écran percé d'une ouverture étroite. Le faisceau sélectionné, rouge par exemple, est envoyé seul dans un second prisme. Il reste rouge malgré la nouvelle réfraction. Le violet isolé reste violet et, sous la même incidence, subit une plus forte déviation. C'est l'association stable entre couleur et réfrangibilité qui permet d'interpréter le spectre comme **une séparation des composantes de la lumière blanche**.

Dans une autre disposition, une lentille fait converger les différents faisceaux sur une même zone. Le retour du blanc y montre que le mélange restitue la lumière incidente. Pour éprouver cette interprétation, on masque la portion rouge avant la lentille. La tache devient bleu-vert, puis redevient blanche quand le masque disparaît. On peut encore compenser la déviation angulaire avec deux prismes identiques placés en orientations inverses, puis assurer le recouvrement des faisceaux. Un disque à secteurs colorés tournant assez vite présente une teinte presque grise si les secteurs sont bien choisis. Cette fois l'œil reçoit les couleurs successivement et l'effet dépend de la lumière réfléchie par les pigments.

> [!METHODE]
> Le faisceau sélectionné répond à la question de l'origine des couleurs. Le masque dans l'expérience de réunion répond à celle de la composition du blanc.

> [!PIEGE]
> Deux faisceaux de couleurs différentes qui ressortent parallèles peuvent éclairer deux zones distinctes. Pour conclure à une recomposition visuelle, préciser où ils se superposent.

## Distribution de l'électricité à la surface d'un conducteur

> [!INDICATION]
> Comment recueillir une information relative à un point tout en utilisant, à chaque essai, le même appareil de mesure ?

> [!INDICATION]
> Avec une balance de torsion, faire varier une seule des deux charges et comparer les torsions à distance constante.

#### Solution

On isole le conducteur et on le place toujours dans le même environnement. Un disque conducteur très petit, le plan d'épreuve, est fixé à un manche isolant. On applique le disque déchargé à plat sur une première région, on le retire, puis on présente son prélèvement à un électroscope. On recommence ailleurs avec le disque déchargé et le conducteur remis dans le même état. À aire égale, un plus grand prélèvement signale une plus grande densité de charge en valeur absolue. Cette conclusion est comparative. Un disque de taille finie modifie la surface et moyenne la densité sur sa face.

Une boule isolée fournit un témoin de symétrie. Des prélèvements faits à la même distance du centre se ressemblent si les corps voisins sont éloignés. Sur un corps allongé ils peuvent être beaucoup plus importants aux extrémités. Le signe se recherche avec une charge de comparaison connue. Par exemple, lors d'une approche graduelle du prélèvement vers un électroscope faiblement chargé, l'augmentation initiale de l'écart des feuilles indique un prélèvement de même signe, sa diminution initiale un signe opposé.

Pour obtenir un rapport numérique, on transfère chaque fois le prélèvement de manière identique à la boule mobile d'une balance de torsion initialement remise à zéro. La boule de comparaison conserve sa charge $q_0$. On ramène la boule mobile à la même position en tournant la tête du fil. À distance $d$ fixée, la force est proportionnelle à $|q_0q|/d^2$. Le bras de levier et la raideur du fil sont constants. Le rapport des angles de torsion est donc celui des charges en valeur absolue, et celui des densités pour deux prélèvements comparables de même aire.

Enfin, pour une enveloppe métallique fermée à l'équilibre contenant une cavité vide de charge, un échantillonnage sur la paroi intérieure effectué sans changer l'état électrique de l'enveloppe ne détecte pas de charge. L'excès est sur la face extérieure. Un objet chargé introduit dans la cavité modifierait cette conclusion. Juste à l'extérieur d'une surface conductrice, le champ est normal. Dans l'air assimilé au vide, sa composante orientée vers l'extérieur vaut $\sigma/\varepsilon_0$. On peut donc aussi remonter du champ local à la densité de surface.

> [!METHODE]
> Aux essais successifs, garder identiques l'aire du prélèvement, le dispositif de transfert et la distance de mesure. La torsion dépend alors de la variable qu'on cherche effectivement.

> [!PIEGE]
> L'écartement des feuilles d'un électroscope ordinaire croît avec la charge dans des conditions données. Il ne fournit pas, sans étalonnage, une échelle linéaire de densité.

## Bilan

En optique, sélectionner, réunir et retrancher une composante sont trois expériences dont les résultats se contrôlent mutuellement. En électrostatique, on compare d'abord deux petites aires dans des conditions reproductibles, puis on choisit entre un classement, un signe et un rapport numérique selon le détecteur disponible.
