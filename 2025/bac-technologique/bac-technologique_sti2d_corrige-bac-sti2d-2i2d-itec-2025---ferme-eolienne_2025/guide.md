# Bac technologique STI2D — Corrigé — bac STI2D 2I2D ITEC 2025 - Ferme éolienne 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6ef61cc312413396972b0b3b177d7c7c0a3fec11#diff-5fda8aca803c7c86817df0a7752b9001fe24ddc2b91dcb6f56126200cddb252b) |

## Présentation du sujet

L’épreuve de 2I2D du 18 juin 2025 étudie une ferme éolienne en Auvergne-Rhône-Alpes. Elle passe du choix du site à l’étude d’une seule pale quand le vent se renforce.

Les **45 questions** se répartissent en deux parties indépendantes, à composer sur des copies séparées. Sur les **4 heures** disponibles, on peut suivre le découpage proposé par le sujet.

| Étude | Durée indicative | Travail à mener |
|---|---|---|
| Partie commune, 12 points | 2 h 30 | Choisir l’implantation (1), estimer la production (2), vérifier la rentabilité (3), étudier les conversions d’énergie (4), la résistance du mât (5) et la télésurveillance (6). |
| Innovation technologique et éco-conception, 8 points | 1 h 30 | Relier rotation et vitesse en bout de pale (A), vérifier le dispositif de calage (B), puis comparer deux positions de la pale pour dimensionner sa liaison au moyeu (C). |

Les calculs sont courts. La difficulté vient surtout des changements d’échelle et d’hypothèse. En Q2.1 et Q4.6, on calcule une énergie annuelle de deux manières différentes. En partie B, la pale et le corps du vérin ne tournent pas autour du même point. En partie C, le sens de l’axe lié à la pale change entre les deux vues.

Les questions de lecture directe, notamment Q1.2, Q4.5 et QB.1, peuvent être traitées dès que le document technique est repéré. Prévoir du temps pour les tracés sur le DR4, le DRS4 et le DRS6, puis vérifier que tous les documents réponses sont rendus.

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

On vérifie d’abord une contrainte de distance. Seuls les projets qui la respectent peuvent ensuite être départagés par leur impact sur le milieu.

**Rappel de cours.** Sur un plan à échelle constante, la longueur dessinée est proportionnelle à la distance réelle. Tous les points à distance donnée d’un centre forment un cercle. Un point situé exactement sur ce cercle satisfait la condition de distance minimale.

### Q1.1

> [!INDICATION]
> Repérer sur la légende le segment de référence et le symbole qui représente une habitation.

> [!INDICATION]
> Déterminer combien de fois le segment de référence tient dans la distance imposée. Reporter cette longueur dans toutes les directions autour de chaque machine.

#### Solution

Sur le DR1, 1 cm représente 200 m. Le rayon correspondant à la distance minimale de 500 m vaut

$$
\begin{aligned}
r_{\text{plan}} &= \frac{d_{\min}}{200\,\mathrm{m/cm}}\\
&= \frac{500}{200}\,\mathrm{cm}\\
&= 2{,}5\,\mathrm{cm}.
\end{aligned}
$$

On trace un cercle de ce rayon autour de chaque centre E1 à E6 du projet 1, puis E1 à E5 du projet 2. Aucun symbole d’habitation ne se trouve à l’intérieur des disques. **Les deux implantations respectent la distance minimale.**

> [!METHODE]
> Si le plan est redimensionné, reporter deux fois et demie la barre d’échelle. Sans compas, mesurer la distance à l’habitation la plus proche de chaque éolienne.

### Q1.2

> [!INDICATION]
> Dans le DT1, relever d’abord les appréciations identiques pour les deux implantations. Examiner ensuite ce qui change pour les oiseaux, l’occupation du sol et les riverains.

#### Solution

Les deux lignes du DR2 reprennent dans l’ordre les critères C1.1 à C1.7 et C2.1 à C2.7 du DT1. Un effet favorable vaut $+1$ et un effet défavorable vaut $-1$.

| Projet | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | −1 | +1 | −1 | −1 | +1 | −1 | −1 | **−3** |
| 2 | +1 | +1 | +1 | +1 | +1 | +1 | +1 | **+7** |

Les deux projets évitent les zones à enjeu écologique et restent compatibles avec les activités agricoles. Le premier est défavorisé par l’effet barrière pour les oiseaux, l’emprise au sol, la proximité des milieux humides, l’impact visuel et la proximité de la vallée de la Mâtre. Son score est donc $2-5$, tandis que les sept critères sont favorables au second projet.

> [!METHODE]
> Le total de sept notes égales à +1 ou −1 est toujours impair. Transformer un avis défavorable en avis favorable augmente le total de deux points.

### Q1.3

> [!INDICATION]
> Distinguer la condition obligatoire du critère qui permet de choisir. Appuyer la décision sur une différence de géométrie visible sur les plans.

#### Solution

**On retient le projet 2, à cinq éoliennes.** À conformité réglementaire égale, il obtient $+7$ contre $-3$. La largeur du parc passe de 1 600 à 1 100 m et une machine est décalée au nord. Cette disposition réduit l’effet barrière pour les oiseaux et l’impact visuel depuis le sud-est. Elle éloigne aussi les machines de la Mâtre.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

On cherche combien de foyers pourraient consommer, en une année, autant d’électricité que le parc en produit.

**Rappel de cours.** La puissance mesure l’énergie transférée par unité de temps. À puissance constante, $E=P\,\Delta t$. Des mégawatts multipliés par des heures donnent des mégawattheures. Le facteur de charge est le rapport entre l’énergie effectivement produite et celle qu’aurait fournie l’installation à pleine puissance pendant toute la période.

### Q2.1

> [!INDICATION]
> Imaginer d’abord les cinq éoliennes produisant à leur puissance nominale du premier au dernier jour de l’année.

> [!INDICATION]
> Isoler l’énergie produite dans la définition du facteur de charge. Choisir dans le DT2 la colonne correspondant à la filière étudiée.

#### Solution

Les cinq machines de 2,4 MW totalisent **12 MW**. Le DT2 donne un facteur de charge éolien $f_c$ de 22 % sur une année de 8 760 h.

$$
\begin{aligned}
E_{\text{nominale}} &= 5P_{\text{nom}}\,\Delta t\\
&= 5\times 2{,}4\times 365\times 24\,\mathrm{MWh}\\
&= 105\,120\,\mathrm{MWh}.
\end{aligned}
$$

$$
\begin{aligned}
E_{\text{produite}} &= f_c E_{\text{nominale}}\\
&= 0{,}22\times 105\,120\,\mathrm{MWh}\\
&= \boxed{23\,126{,}4\,\mathrm{MWh}}.
\end{aligned}
$$

> [!METHODE]
> La puissance moyenne vaut $12\times 0{,}22$ MW, soit 2,64 MW. Le même parc aurait produit autant en 1 927,2 heures à pleine puissance. Cette durée équivalente ne donne pas le nombre d’heures pendant lesquelles les pales ont tourné.

### Q2.2

> [!INDICATION]
> Exprimer la production du parc et la consommation annuelle d’un foyer dans la même unité. Chercher combien de consommations individuelles tiennent dans la production totale.

#### Solution

La consommation annuelle retenue par foyer, hors chauffage et production d’eau chaude sanitaire, est de 3 200 kWh, soit 3,2 MWh.

$$
\begin{aligned}
N_{\text{foyers}} &= \frac{E_{\text{produite}}}{E_{\text{foyer}}}\\
&= \frac{23\,126{,}4}{3{,}2}\\
&= \boxed{7\,227}.
\end{aligned}
$$

> [!PIEGE]
> Diviser directement une valeur en MWh par une valeur en kWh ferait perdre un facteur mille. La conversion se vérifie en remontant au total par multiplication.

### Q2.3

> [!INDICATION]
> Comparer le résultat au nombre de foyers des communes. Préciser les usages couverts et la période sur laquelle porte la comparaison.

#### Solution

Pour les usages retenus, les 7 000 foyers des communes voisines consomment chaque année $7\,000\times 3{,}2$ MWh, soit **22 400 MWh**. La production estimée dépasse cette consommation de **726,4 MWh**, l’équivalent de 227 foyers.

La ferme couvre donc l’équivalent de ces besoins sur l’année et augmente la part d’électricité renouvelable de la région. Elle peut ainsi réduire le recours aux énergies fossiles. La production variant avec le vent, ce bilan annuel ne garantit pas une alimentation autonome à chaque instant.

## Partie 3 — Ce projet est-il économiquement viable ?

L’étude financière fixe sa propre hypothèse de production. Il faut en déduire ce que les ventes rapportent, puis déterminer à quel moment elles ont payé l’installation et l’entretien.

**Rappel de cours.** Une grandeur qui augmente chaque année d’un même montant se représente par une droite. L’ordonnée à l’origine est la somme déjà engagée à la date zéro. La pente donne la variation annuelle.

### Q3.1

> [!INDICATION]
> Dans le DT3, repérer si chaque tarif porte sur un kilowatt installé, sur un mégawattheure vendu ou sur une part de l’investissement.

> [!INDICATION]
> Vérifier à quelle étape les euros sont convertis en milliers d’euros et quelles dépenses ne sont engagées qu’une fois.

#### Solution

Le DT3 fixe l’investissement à 1 500 € par kW installé, les frais annuels à 3 % de cet investissement et le prix de vente à 100 € par MWh. Pour le DR3, on retient les **25 000 MWh par an** imposés par l’étude financière et une puissance installée de 12 000 kW.

On note $c$ le coût par kW et $P$ la puissance installée en kW. Le prix de vente $t$ s’applique à l’énergie annuelle $E$ exprimée en MWh.

| Poste pour le parc | Expression en k€ | Calcul en k€ | Montant |
|---|---|---:|---:|
| Investissement initial $I$ | $cP/1\,000$ | $1\,500\times 12\,000/1\,000$ | **18 000 k€** |
| Exploitation et maintenance annuelles $M$ | $0{,}03 I$ | $0{,}03\times 18\,000$ | **540 k€** |
| Recettes annuelles $R_a$ | $tE/1\,000$ | $100\times 25\,000/1\,000$ | **2 500 k€** |

La première année, investissement compris, les dépenses atteignent **18 540 k€**.

> [!PIEGE]
> L’investissement se calcule sur la puissance totale installée même si les éoliennes ne tournent pas toujours à pleine puissance. Le facteur de charge ne réduit donc pas le coût d’installation. La production annuelle annoncée dans cette partie concerne déjà tout le parc.

### Q3.2

> [!INDICATION]
> Se demander ce qui a déjà été payé et ce qui a déjà été vendu au tout début de l’exploitation.

> [!INDICATION]
> Écrire chaque somme cumulée en fonction du temps. Pour tracer une droite, choisir deux années assez éloignées l’une de l’autre.

#### Solution

Après $n$ années, les dépenses cumulées comprennent l’investissement et $n$ années de maintenance. Les recettes cumulées proviennent de $n$ années de vente. En k€, les deux droites du DR4 ont pour équations

$$
\begin{aligned}
D(n) &= I+Mn\\
&= 18\,000+540n\\
R(n) &= R_a n\\
&= 2\,500n.
\end{aligned}
$$

On place les points suivants et on les relie en respectant la légende.

| Année $n$ | 0 | 5 | 10 | 15 |
|---|---:|---:|---:|---:|
| **Recettes en trait plein** (k€) | 0 | 12 500 | 25 000 | 37 500 |
| **Dépenses en pointillés** (k€) | 18 000 | 20 700 | 23 400 | 26 100 |

Pour contrôler le tracé, vérifier que les dépenses augmentent de 2 700 k€ tous les cinq ans et les recettes de 12 500 k€ sur le même intervalle.

### Q3.3

> [!INDICATION]
> Chercher sur le graphique l’instant où les deux montants cumulés coïncident.

> [!INDICATION]
> Pour le retrouver par le calcul, déterminer la somme que chaque année de vente permet de consacrer au remboursement de l’investissement, après maintenance.

#### Solution

Au seuil de rentabilité, les recettes cumulées égalent les dépenses cumulées.

$$
\begin{aligned}
2\,500n_* &= 18\,000+540n_*\\
n_* &= \frac{18\,000}{2\,500-540}\\
&\approx \boxed{9{,}2\,\text{ans}}.
\end{aligned}
$$

Les recettes dépassent les dépenses **au cours de la dixième année**. Sur les 25 ans de fonctionnement prévus, le solde cumulé en k€ vaut

$$
\begin{aligned}
R(25)-D(25) &= (2\,500-540)\times 25-18\,000\\
&= 31\,000.
\end{aligned}
$$

**Le projet est rentable dans le modèle du DT3.**

Le gain annuel après maintenance est de 1 960 k€. Au bout de neuf ans, il manque encore 360 k€ pour rembourser l’investissement. Au bout de dix ans, l’excédent atteint 1 600 k€. Ces deux valeurs encadrent le seuil lu sur le DR4.

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

Le diagramme des blocs internes du DR5 sert à suivre ce qui circule entre les composants. Le DR6 fournit la puissance à l’entrée de cette chaîne.

**Rappel de cours.** Un même transfert peut être décrit par la forme de l’énergie et par sa place dans le processus de transformation. Le rendement d’un bloc est le quotient de la puissance utile en sortie par la puissance reçue en entrée. Il est sans unité.

### Q4.1

> [!INDICATION]
> Se placer sur chacun des trois traits que désigne une étiquette pleine. Quel support transporte l’énergie à cet endroit, un arbre en rotation ou des conducteurs ?

#### Solution

De l’entrée vers la sortie du DR5, on complète les trois étiquettes en traits pleins.

| Liaison | Forme d’énergie |
|---|---|
| Rotor → arbre principal | **Mécanique** de rotation |
| Multiplicateur → rotor de la génératrice | **Mécanique** de rotation |
| Stator de la génératrice → convertisseur | **Électrique** |

Le multiplicateur augmente la vitesse de rotation et diminue le couple transmis. La génératrice assure la conversion mécanique-électrique.

> [!METHODE]
> La puissance mécanique en rotation met en jeu un couple et une vitesse angulaire. Côté électrique, on mesure une tension et un courant.

### Q4.2

> [!INDICATION]
> Rechercher à quelle étape intervient la première transformation de la ressource naturelle. Examiner ensuite si le point B correspond déjà à un usage chez un consommateur.

#### Solution

En **A**, l’énergie cinétique du vent est une **énergie primaire**, disponible dans la nature. En **B**, l’électricité injectée sur le réseau est une **énergie secondaire**, issue de la conversion de l’énergie du vent.

L’électricité livrée à un consommateur serait une énergie finale. La lumière fournie par un luminaire serait une énergie utile.

### Q4.3

> [!INDICATION]
> Pour le premier tracé, partir de A et suivre les organes qui transmettent ou convertissent la puissance jusqu’à B.

> [!INDICATION]
> Pour le second, partir de l’unité de contrôle-commande et suivre ses liaisons. Distinguer une mesure de position d’une conduite d’huile.

#### Solution

Sur le DR5, on suit en **rouge** le trajet principal de la puissance de A à B.

1. Vent → pales et moyeu du rotor → arbre principal.
2. Arbre principal → train épicycloïdal → train classique du multiplicateur.
3. Multiplicateur → rotor puis stator de la génératrice asynchrone → convertisseur → transformateur → réseau électrique.

En **vert**, on relie les deux mesures de position angulaire, celle des pales et celle de la nacelle, à l’unité de contrôle-commande. On colorie aussi les quatre liaisons d’information entre cette unité et le groupe hydraulique, le système de lubrification, le convertisseur et le transformateur.

> [!PIEGE]
> Une liaison avec le groupe hydraulique peut transporter de l’huile sous pression ou transmettre un ordre. Seule la liaison d’information avec l’unité de contrôle-commande se colorie en vert. Les connexions hydrauliques et la liaison de lubrification du multiplicateur restent hors du trajet principal.

### Q4.4

> [!INDICATION]
> Repérer quelle grandeur est portée en abscisse et quelle grandeur est portée en ordonnée. Vérifier de quel côté du rotor la puissance est donnée.

#### Solution

Sur le DR6, on trace la verticale d’abscisse $5{,}5\,\mathrm{m\,s^{-1}}$ jusqu’à la courbe, puis l’horizontale jusqu’à l’axe des puissances. La puissance du vent à l’entrée d’une machine vaut environ

$$
\boxed{P_v \approx 1\,000\,\mathrm{kW}}.
$$

> [!METHODE]
> Pour contrôler le choix de la courbe, lire son titre. Le DR6 décrit ce que le vent apporte à la machine. Le DRS1, utilisé en partie A, décrit ce qu’elle fournit sous forme électrique.

### Q4.5

> [!INDICATION]
> Associer chaque case grisée du DR5 à une désignation du DT4. Convertir les pourcentages en coefficients utilisables dans un produit.

#### Solution

D’après le DT4, les cases grisées du DR5 reçoivent les rendements suivants.

| Bloc | Repère du DT4 | Rendement |
|---|---:|---:|
| Pales ($\eta_p$) | 17 | **0,80** |
| Multiplicateur ($\eta_m$) | 13 | **0,85** |
| Génératrice asynchrone ($\eta_g$) | 10 | **0,90** |
| Convertisseur ($\eta_c$) | 18 | **0,99** |
| Transformateur ($\eta_t$) | 21 | **0,95** |

Le rendement du multiplicateur tient déjà compte des pertes des deux trains d’engrenages. Il en va de même pour le rotor et le stator de la génératrice.

### Q4.6

> [!INDICATION]
> Écrire la puissance de sortie du premier bloc en fonction de sa puissance d’entrée et de son rendement. Reprendre cette sortie comme entrée du bloc suivant.

> [!INDICATION]
> Une fois la puissance électrique moyenne obtenue, la convertir en énergie sur une année pour une seule machine.

#### Solution

Les cinq rendements des blocs en série se multiplient.

$$
\begin{aligned}
\eta &= \eta_p\,\eta_m\,\eta_g\,\eta_c\,\eta_t\\
&= 0{,}80\times 0{,}85\times 0{,}90\times 0{,}99\times 0{,}95\\
&= 0{,}575586\\
&\approx \boxed{57{,}6\,\%}.
\end{aligned}
$$

Pour une puissance moyenne du vent de 1 MW, en retenant le rendement arrondi à 0,576, une éolienne produit en un an

$$
\begin{aligned}
E_1 &= \eta P_v\,\Delta t\\
&\approx 0{,}576\times 1\times 8\,760\,\mathrm{MWh}\\
&\approx \boxed{5\,046\,\mathrm{MWh}}.
\end{aligned}
$$

**Contrôle par étapes.** Pour 1 000 kW à l’entrée, les pales transmettent 800 kW. Il reste 680 kW après le multiplicateur, 612 kW après la génératrice, 605,88 kW après le convertisseur et 575,586 kW après le transformateur. La puissance décroît bien à chaque conversion.

> [!PIEGE]
> La puissance donnée ici est déjà une moyenne annuelle en entrée. Appliquer à nouveau le facteur de charge de la partie 2 reviendrait à mélanger deux modèles d’estimation.

### Q4.7

> [!INDICATION]
> Ramener les deux estimations au même nombre d’éoliennes et à la même durée. Rapporter leur écart à la prévision du bureau d’études.

#### Solution

En reprenant la production unitaire arrondie de Q4.6, on obtient pour les cinq machines

$$
\begin{aligned}
E_{\text{parc}} &= 5E_1\\
&\approx 5\times 5\,046\,\mathrm{MWh}\\
&\approx \boxed{25\,230\,\mathrm{MWh}}.
\end{aligned}
$$

L’écart relatif aux 25 000 MWh prévus est de $230/25\,000$, soit **0,92 %**. L’estimation du bureau d’études est donc cohérente avec le modèle de la chaîne de puissance.

En conservant toutes les décimales du rendement jusqu’à la fin, on obtient 5 042,13 MWh par éolienne et 25 210,67 MWh pour la ferme. L’écart à la prévision est alors de 0,84 %. Les deux conventions d’arrondi conduisent au même constat.

La partie 2 s’appuie sur un facteur de charge régional. Ici, le résultat dépend de l’hypothèse d’une puissance moyenne du vent de 1 MW par machine. Une mesure de la seule vitesse moyenne du vent ne suffirait pas, en pratique, à déterminer exactement la puissance moyenne, car la courbe du DR6 n’est pas une droite.

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

L’étude porte uniquement sur les actions horizontales du vent. Le DR7 permet de localiser la section critique avant de proposer un allègement.

**Rappel de cours.** Pour une force perpendiculaire au bras de levier, le moment est le produit de l’intensité de la force par ce bras de levier. La limite élastique est la contrainte au-delà de laquelle une déformation permanente peut apparaître.

### Q5.1

> [!INDICATION]
> Imaginer la déformée d’une tige fixée au sol quand une force horizontale agit à son sommet. Parmi les sollicitations proposées, laquelle décrit cette déformation ?

#### Solution

Les forces horizontales du vent sur le rotor et sur le mât créent un moment par rapport au pied encastré. Le mât se courbe sous l’action de ces efforts transversaux. La sollicitation étudiée est la **flexion**.

### Q5.2

> [!INDICATION]
> Observer la répartition des couleurs sur le mât dans le DR7. Pour repérer la zone la plus sollicitée, comparer les bras de levier des forces du vent selon la hauteur de la section.

#### Solution

Sur le DR7, on entoure la **zone 1, au pied du mât**. C’est dans cette zone que la simulation indique les contraintes les plus fortes. Le bras de levier des actions du vent par rapport à la section étudiée y est maximal.

> [!PIEGE]
> Le sommet peut être le point qui se déplace le plus alors que la contrainte maximale se trouve ailleurs. La question porte sur la contrainte, exprimée en pascals.

### Q5.3

> [!INDICATION]
> Identifier la limite du matériau et la valeur issue de la simulation. Faire le rapport dans l’ordre indiqué par l’énoncé en tenant compte des exposants.

#### Solution

La limite élastique et la contrainte maximale sont exprimées en pascals. Leur rapport est sans unité.

$$
\begin{aligned}
s &= \frac{R_e}{\sigma_{\max}}\\
&= \frac{6{,}204\times10^8}{7{,}056\times10^7}\\
&\approx \boxed{8{,}8}.
\end{aligned}
$$

En mégapascals, le même quotient s’écrit $620{,}4/70{,}56$. Cette seconde écriture permet de vérifier le calcul sur les puissances de dix.

### Q5.4

> [!INDICATION]
> Le coefficient prescrit est-il une valeur minimale ou maximale ? Formuler la conclusion en rappelant le seul chargement étudié.

#### Solution

Le coefficient obtenu, 8,8, dépasse le minimum de 3. **Le mât est correctement dimensionné pour la flexion due au vent dans le cas étudié.**

On peut aussi calculer la contrainte admissible pour un coefficient de 3. Elle vaut $R_e/3$, soit 206,8 MPa. La contrainte simulée de 70,56 MPa reste en dessous.

### Q5.5

> [!INDICATION]
> Quelles dimensions d’un tube creux déterminent la quantité de matière d’une section ? S’aider du résultat de Q5.2 pour décider où alléger.

#### Solution

Deux modifications permettraient de réduire la quantité d’acier.

- **Diminuer l’épaisseur de paroi** dans les zones les moins contraintes.
- **Réduire progressivement le diamètre vers le sommet** en conservant une base plus large dans la zone la plus sollicitée.

Chaque modification change la résistance en flexion. Une nouvelle simulation doit confirmer que le coefficient de sécurité reste au moins égal à 3.

> [!METHODE]
> Une réduction d’épaisseur tend à augmenter la contrainte. On ne peut pas déduire l’épaisseur minimale du seul rapport des coefficients de sécurité.

### Q5.6

> [!INDICATION]
> Repérer la solution de départ dans l’expression « par rapport à ». Faire d’abord la différence de volume en mètres cubes.

> [!INDICATION]
> Les deux formes sont réalisées dans le même acier. Chercher l’effet du gain de matière sur les ressources et sur les achats.

#### Solution

Le volume d’acier économisé par mât est de $34{,}7-27{,}78$ m³, soit **6,92 m³**. Le cylindre creux sert de référence pour calculer la réduction relative.

$$
\begin{aligned}
g_V &= \frac{V_{\text{cyl}}-V_{\text{con}}}{V_{\text{cyl}}}\\
&= \frac{6{,}92}{34{,}7}\\
&\approx 0{,}1994\\
&\approx \boxed{19{,}94\,\%}.
\end{aligned}
$$

La forme conique économise **environ 20 % d’acier**. Le gain concerne le **pilier environnemental** par la réduction des matières premières à extraire et le **pilier économique** par la baisse du coût d’achat de l’acier, à prix unitaire égal.

L’acier étant le même, le pourcentage de masse économisée est identique à celui du volume. Pour cinq mâts, l’économie atteint 34,6 m³. Les coûts de fabrication et d’installation peuvent évoluer autrement.

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

On distingue la capacité d’adressage du réseau et la capacité de codage d’une mesure. Un octet intervient dans les deux questions, avec un rôle différent.

**Rappel de cours.** Une adresse IPv4 comporte quatre octets. Les bits à 1 du masque repèrent la partie réseau. Un groupe de $b$ bits admet $2^b$ combinaisons, dont la première représente zéro pour un entier non signé.

### Q6.1

> [!INDICATION]
> Comparer les trois premiers octets des adresses du serveur et du routeur côté LAN. Identifier, à l’aide du masque, la partie que l’on peut faire varier.

#### Solution

Avec le masque **255.255.255.0**, les trois premiers octets du réseau local du DR8 sont 210.119.73. Le routeur côté LAN occupe l’adresse 210.119.73.1 et le serveur l’adresse 210.119.73.5. Une attribution possible est la suivante.

| Éolienne | Adresse IPv4 proposée |
|---|---|
| E1 | 210.119.73.11 |
| E2 | 210.119.73.12 |
| E3 | 210.119.73.13 |
| E4 | 210.119.73.14 |
| E5 | 210.119.73.15 |

### Q6.2

> [!INDICATION]
> Dénombrer les combinaisons de la partie hôte, puis retirer les deux valeurs réservées.

> [!INDICATION]
> Recenser seulement les interfaces déjà adressées sur le réseau local du DR8.

#### Solution

Les huit bits du dernier octet offrent 256 combinaisons. On réserve 210.119.73.0 pour le réseau et 210.119.73.255 pour la diffusion. Cinq éoliennes, le serveur et l’interface locale du routeur utilisent sept adresses.

$$
\begin{aligned}
N_{\text{libres}} &= 2^8-2-(5+1+1)\\
&= \boxed{247}.
\end{aligned}
$$

Il reste **247 adresses disponibles sur ce site**.

> [!PIEGE]
> L’adresse côté WAN du routeur appartient à un autre réseau. Le schéma ne mentionne pas d’adresse de gestion du commutateur. Il n’y a donc aucune adresse supplémentaire à retrancher pour ces deux éléments.

### Q6.3

> [!INDICATION]
> Écrire les puissances de deux sous les huit chiffres, en plaçant le poids unité tout à droite.

> [!INDICATION]
> Après conversion en décimal, inverser la règle utilisée pour passer d’une mesure réelle à l’octet transmis.

#### Solution

Les bits à 1 ont pour poids 64, 32, 8 et 1.

$$
\begin{aligned}
(01101001)_2 &= 2^6+2^5+2^3+2^0\\
&= (105)_{10}.
\end{aligned}
$$

La valeur codée vaut dix fois la fréquence réelle exprimée en tours par minute.

$$
\begin{aligned}
N_{\text{réel}} &= \frac{105}{10}\,\mathrm{tr\,min^{-1}}\\
&= \boxed{10{,}5\,\mathrm{tr\,min^{-1}}}.
\end{aligned}
$$

La décomposition peut se vérifier colonne par colonne.

| Poids | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bit reçu | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |
| Contribution | 0 | 64 | 32 | 0 | 8 | 0 | 0 | 1 |

### Q6.4

> [!INDICATION]
> Examiner séparément le nombre de machines à suivre et la plage de vitesses à représenter.

> [!INDICATION]
> Déterminer la vitesse correspondant au plus grand code possible et l’écart de vitesse entre deux codes consécutifs.

#### Solution

Les 20 sites de cinq machines regroupent **100 éoliennes**. Chaque réseau local dispose de suffisamment d’adresses pour ses cinq machines et son serveur. Les routeurs permettent au centre de surveillance de communiquer avec les différents sites.

Un octet non signé code les entiers de 0 à 255. Au pas de 0,1 tour par minute, il représente des vitesses jusqu’à 25,5 tours par minute. La vitesse maximale de 13,2 tours par minute donne le code $10\times 13{,}2$, soit **132**, inférieur à 255. **La surveillance des vingt parcs est possible et le codage couvre la plage demandée avec la résolution requise.**

> [!METHODE]
> Les codes 131 et 132 représentent 13,1 et 13,2 tours par minute. Ce pas est la résolution du codage. La précision du capteur lui-même demanderait une autre vérification.

## Partie A — La vitesse de rotation du rotor est-elle conforme aux données du bureau d’études ?

La vitesse du vent, la fréquence de rotation du rotor et la vitesse de l’extrémité d’une pale décrivent trois grandeurs différentes. On les relie avant de vérifier les deux critères du bureau d’études.

**Rappel de cours.** Dans un solide en rotation autour d’un axe fixe, tous les points ont la même vitesse angulaire. Plus un point est éloigné de l’axe, plus la distance qu’il parcourt pendant un tour est grande.

### QA.1

> [!INDICATION]
> Séparer ce que subit la structure de ce que perçoit un riverain. Imaginer comment évoluent ces deux effets quand la vitesse augmente.

#### Solution

- **Résistance mécanique.** L’effort centrifuge croît avec le carré de la vitesse angulaire. Une rotation excessive sollicite fortement la pale et sa fixation, avec un risque de fissuration ou de rupture.
- **Acoustique.** La vitesse élevée du bout de pale augmente le bruit aérodynamique et les nuisances sonores pour les riverains.

### QA.2

> [!INDICATION]
> Sur le DTS1, distinguer les trois vitesses de vent. Reporter celle qui est demandée sur la courbe du DRS1 et comparer son ordonnée aux suivantes.

> [!INDICATION]
> Pour la conversion de la fréquence de rotation, écrire d’abord le nombre de tours par seconde puis l’angle parcouru en un tour.

#### Solution

Le DTS1 donne un vent nominal de $11\,\mathrm{m\,s^{-1}}$. Sur le DRS1, la verticale passant par 11 atteint le début du palier à **2 400 kW**, soit **2,4 MW**. Il s’agit bien de la puissance électrique maximale.

À ce point, le rotor tourne à 13,2 tours par minute. Un tour correspond à $2\pi$ radians et une minute à 60 secondes.

$$
\begin{aligned}
\omega_{\max} &= \frac{2\pi N_{\max}}{60}\\
&= \frac{2\pi\times 13{,}2}{60}\,\mathrm{rad\,s^{-1}}\\
&\approx \boxed{1{,}38\,\mathrm{rad\,s^{-1}}}.
\end{aligned}
$$

> [!PIEGE]
> La valeur portée sur l’axe horizontal du DRS1 est une vitesse du vent en mètres par seconde. La donnée à convertir en radians par seconde est une fréquence de rotation en tours par minute.

### QA.3

> [!INDICATION]
> Fixer mentalement la nacelle et suivre le point M au cours d’un tour. Quelle longueur reste constante ? Que mesure le diamètre indiqué dans le DTS1 ?

#### Solution

Le rotor est en **rotation autour d’un axe fixe par rapport à la nacelle**, passant par O et perpendiculaire au plan du DRS2. La trajectoire du point M en bout de pale est un **cercle de centre O**. Son rayon vaut la moitié du diamètre du rotor donné dans le DTS1.

$$
\begin{aligned}
OM &= \frac{D_{\text{rotor}}}{2}\\
&= \frac{116{,}8}{2}\,\mathrm{m}\\
&= \boxed{58{,}4\,\mathrm{m}}.
\end{aligned}
$$

> [!METHODE]
> Pour le mouvement, nommer le solide et son référentiel. Pour sa trajectoire, préciser le point suivi et la géométrie de la courbe.

### QA.4

> [!INDICATION]
> Lors d’une rotation d’angle exprimé en radians, quelle longueur d’arc parcourt l’extrémité de la pale ? En déduire la relation entre les deux vitesses.

> [!INDICATION]
> Orienter la tangente à la trajectoire de M grâce au sens de rotation du DRS2. Utiliser l’échelle indiquée dans le cadre des vitesses.

#### Solution

Avec la vitesse angulaire arrondie de QA.2, la vitesse tangentielle maximale en M vaut

$$
\begin{aligned}
V_t &= OM\,\omega_{\max}\\
&\approx 58{,}4\times 1{,}38\,\mathrm{m\,s^{-1}}\\
&\approx \boxed{80{,}6\,\mathrm{m\,s^{-1}}}.
\end{aligned}
$$

Sur le DRS2, M est au sommet du cercle et le rotor tourne dans le sens horaire. On trace en M une flèche **horizontale vers la droite**, perpendiculaire à $OM$, de longueur $80{,}6/20$ cm, soit **4,03 cm**.

$$
\begin{aligned}
V_t &\approx 80{,}6\times 3{,}6\,\mathrm{km\,h^{-1}}\\
&\approx \boxed{290\,\mathrm{km\,h^{-1}}}.
\end{aligned}
$$

On peut aussi diviser la distance parcourue en un tour par la durée d’un tour.

$$
\begin{aligned}
V_t &= \frac{2\pi\,OM\,N_{\max}}{60}\\
&= \frac{2\pi\times58{,}4\times13{,}2}{60}\,\mathrm{m\,s^{-1}}\\
&\approx 80{,}73\,\mathrm{m\,s^{-1}}.
\end{aligned}
$$

Le léger écart vient de l’arrondi de la vitesse angulaire. La flèche mesure dans les deux cas environ 4 cm.

### QA.5

> [!INDICATION]
> Vérifier quelle vitesse de vent le calcul du TSR doit utiliser. Les deux vitesses données dans les documents ont-elles la même unité ?

#### Solution

Le DTS1 fixe la vitesse de coupure à $20\,\mathrm{m\,s^{-1}}$, soit $72\,\mathrm{km\,h^{-1}}$. Pour la vitesse en bout de pale imposée de 290 km/h, le rapport des vitesses, ou TSR, vaut

$$
\begin{aligned}
\lambda &= \frac{V_t}{V_{\text{vent}}}\\
&= \frac{290}{20\times 3{,}6}\\
&\approx \boxed{4{,}03}.
\end{aligned}
$$

> [!PIEGE]
> Une vitesse de 290 km/h vaut environ 80,56 m/s. On peut aussi diviser cette dernière valeur par 20 m/s et retrouver le même rapport. Le TSR est sans dimension.

### QA.6

> [!INDICATION]
> Relever les deux exigences placées avant la partie A. Pour chacune, préciser le sens de l’inégalité à vérifier.

#### Solution

La vitesse en bout de pale, proche de 290 km/h, reste inférieure au plafond de 300 km/h. Le rapport des vitesses dépasse 3, ce qui classe l’éolienne parmi les machines **rapides**. **Les deux exigences du bureau d’études sont satisfaites.**

## Partie B — Les composants hydrauliques du dispositif de calage sont-ils correctement dimensionnés ?

**Comment garantir une plage de réglage de 90° ?**

Le calage est la rotation de chaque pale autour de son axe longitudinal. Le moyeu sert ici de repère fixe pour étudier cette rotation.

**Rappel de cours.** Un pivot permet une rotation autour d’un axe. Un pivot glissant autorise aussi une translation le long de cet axe. Sur une vue plane, un point solidaire d’une pièce qui pivote reste à distance constante du centre de son pivot.

### QB.1

> [!INDICATION]
> Repérer les deux vitesses extrêmes de fonctionnement dans le DTS1. À chacune, déterminer si l’on cherche à entraîner le rotor ou à le mettre à l’arrêt.

#### Solution

| Situation du DTS1 | Vitesse du vent | Calage de la pale |
|---|---:|---|
| Démarrage | $3\,\mathrm{m\,s^{-1}}$ | **0°** pour favoriser la mise en rotation |
| Coupure | $20\,\mathrm{m\,s^{-1}}$ | **90° au minimum** pour la mise en drapeau et l’arrêt du rotor |

### QB.2

> [!INDICATION]
> Faire le tour du graphe du DRS3 en partant du moyeu et en passant par les deux pièces du vérin. Pour chaque paire, retrouver le point commun sur le DTS2.

> [!INDICATION]
> Distinguer l’axe longitudinal du vérin des axes perpendiculaires à la vue du DRS4. Quel symbole permet à une pièce de coulisser tout en tournant ?

#### Solution

Le schéma cinématique DTS2 donne les quatre arêtes du graphe des liaisons du DRS3.

| Solides reliés | Liaison | Point | Direction d’axe |
|---|---|:---:|:---:|
| Moyeu 16 et corps de vérin 19a | Pivot | A | $\vec z_0$ |
| Corps 19a et tige 19b | Pivot glissant | B | $\vec x_1$ |
| Tige 19b et pale 17 | Pivot | D | $\vec z_0$ |
| Pale 17 et moyeu 16 | Pivot | C | $\vec z_0$ |

Les **trois pivots** ont des axes parallèles. Le **pivot glissant** autorise la translation de la tige suivant l’axe du vérin ainsi que sa rotation autour de cet axe.

> [!METHODE]
> Pour contrôler le graphe, parcourir la boucle 16 → 19a → 19b → 17 → 16. La position angulaire du corps varie au cours du calage, donc la direction $\vec x_1$ du vérin varie aussi par rapport au moyeu.

### QB.3

> [!INDICATION]
> Repérer sur le dessin les deux centres solidaires du moyeu et le point entraîné par la pale. Commencer par la pièce dont la rotation est imposée.

> [!INDICATION]
> Après avoir placé le point d’attache sur la pale, retrouver la droite qui porte la tige. Choisir, pour le report de longueur, deux points qui appartiennent au même corps rigide.

#### Solution

A et C sont fixes dans le repère du moyeu. Sur le DRS4, on construit la position à 90° en deux temps.

1. On fait tourner $[CD]$ d’un quart de tour autour de C dans le sens antihoraire indiqué. **D′** est l’intersection de la demi-droite de calage à 90° et du cercle de centre C et de rayon $CD$. Il se situe au-dessus et à gauche de C.
2. On trace la droite $(AD')$, nouvel axe du vérin. Le point B repère le guidage sur le corps de vérin, qui pivote autour de A. On trace un arc de cercle de centre A et de rayon $AB$. Son intersection avec le segment $[AD']$ donne **B′, entre A et D′**.

La construction conserve $CD'=CD$ et $AB'=AB$. La longueur de tige apparente diminue de $BD$ à $B'D'$.

**Vérification du tracé.** À l’arrivée, B′ est légèrement au-dessus et à gauche de B sur la vue du DRS4. La droite passant par A et D′ coupe le cercle de centre A en deux points. Seul celui placé du côté de D′ convient.

> [!PIEGE]
> Conserver la distance $BD$ bloquerait la translation de la tige et donnerait une course nulle. C’est la distance entre le pivot du corps et le guidage, $AB$, qui reste fixe.

### QB.4

> [!INDICATION]
> Mesurer la longueur apparente de la tige sur chacun des deux axes successifs du vérin.

> [!INDICATION]
> Convertir la différence à l’aide de la barre graduée du DRS4. Vérifier l’unité finale.

#### Solution

Sur le DRS4, la tige apparente mesure environ 7,2 cm en position sortie ($BD$) et 2,6 cm en position rentrée ($B'D'$). La différence vaut 4,6 cm sur le plan. Un centimètre sur le plan représentant 20 cm réels, la course nécessaire est

$$
\begin{aligned}
c_{\min} &= 20\,(BD-B'D')_{\text{plan}}\\
&\approx 20\times(7{,}2-2{,}6)\,\mathrm{cm}\\
&\approx 92\,\mathrm{cm}\\
&\approx \boxed{920\,\mathrm{mm}}.
\end{aligned}
$$

On peut vérifier la construction par les distances entre les deux pivots d’extrémité. Comme $AD=AB+BD$ et $AD'=AB'+B'D'$, la longueur fixe du corps s’élimine dans la différence.

$$
AD-AD'=BD-B'D'.
$$

> [!PIEGE]
> Le segment $DD'$ mesure la corde de l’arc parcouru par le point d’attache. Cette distance combine le pivotement du vérin et le déplacement de la tige. Elle ne donne donc pas la course.

### QB.5

> [!INDICATION]
> Chercher dans la légende du DTS3 le champ exprimant une longueur de déplacement. Comparer sa valeur à la course minimale fournie dans la question.

#### Solution

Le champ 06 du DTS3 donne la course du vérin **CD H2 MT4/100/70/950**. Il dispose de **950 mm**, soit 30 mm de plus que les 920 mm nécessaires. **La plage de réglage de 90° est accessible.**

## Partie B (suite) — L’effort du vérin est-il suffisant pour régler la position de la pale ?

Une fois la course vérifiée, on suit le trajet de l’huile pour identifier la face du piston qui reçoit la pression d’alimentation.

**Rappel de cours.** Dans un vérin double effet, le distributeur met une chambre en communication avec la pompe et l’autre avec le réservoir pendant le mouvement. Dans le modèle idéal avec une pression de retour négligeable, la force disponible est proportionnelle à la pression d’alimentation et à la surface utile.

### QB.6

> [!INDICATION]
> Sur chaque dessin, repérer la case du distributeur qui est alignée avec les quatre conduites. Suivre d’abord le trajet depuis la pompe, puis le trajet de retour.

> [!INDICATION]
> La chambre qui reçoit l’huile augmente de volume. En déduire la direction du mouvement du piston, puis celle de la tige.

#### Solution

La conduite 1 amène l’huile de la pompe au distributeur et la conduite 4 assure le retour du distributeur au réservoir. Le distributeur inverse les rôles des conduites 2 et 3. Les flèches à reporter sur le DRS5 sont les suivantes.

| Conduite | Position 1 | Position 2 |
|---|---|---|
| 1 | ↑ De la pompe au distributeur | ↑ De la pompe au distributeur |
| 2 | ↑ Vers la chambre côté fond | ↓ De la chambre côté fond au distributeur |
| 3 | ↓ De la chambre côté tige au distributeur | ↑ Vers la chambre côté tige |
| 4 | → Vers le réservoir | → Vers le réservoir |
| Case à cocher | **La tige sort** | **La tige rentre** |

En position 1, l’huile arrive côté fond par les conduites 1 puis 2 et revient par 3 puis 4. En position 2, elle arrive côté tige par 1 puis 3 et revient par 2 puis 4.

Sur le DTS4, dans la position centrale de maintien, les deux orifices du vérin sont fermés. La tige reste alors immobile.

### QB.7

> [!INDICATION]
> Décoder les deux champs placés après le type de fixation MT4. Sur le DTS4, observer les deux surfaces en noir.

> [!INDICATION]
> Pour la face annulaire, calculer séparément l’aire du piston et celle de la section de la tige avant de soustraire.

#### Solution

Les champs 04 et 05 de la référence donnent un **diamètre de piston de 100 mm** et un **diamètre de tige de 70 mm**. On les note respectivement $D$ et $d$.

En sortie de tige, la pression s’exerce sur le disque entier.

$$
\begin{aligned}
S_1 &= \frac{\pi D^2}{4}\\
&= \frac{\pi\times100^2}{4}\,\mathrm{mm^2}\\
&\approx \boxed{7\,854\,\mathrm{mm^2}}.
\end{aligned}
$$

En rentrée, la tige occupe une partie de la face du piston. La surface utile est une couronne.

$$
\begin{aligned}
S_2 &= \frac{\pi(D^2-d^2)}{4}\\
&= \frac{\pi(100^2-70^2)}{4}\,\mathrm{mm^2}\\
&= 1\,275\pi\,\mathrm{mm^2}\\
&\approx \boxed{4\,005{,}5\,\mathrm{mm^2}}.
\end{aligned}
$$

**Contrôle par un rapport.** La tige a un diamètre égal à 70 % de celui du piston. Sa section occupe donc 49 % de la section totale. Il reste 51 % de la surface pour la rentrée, ce qui explique que $S_2$ soit à peine supérieure à la moitié de $S_1$.

> [!PIEGE]
> Soustraire les diamètres avant de les élever au carré donnerait l’aire d’un autre disque.

### QB.8

> [!INDICATION]
> Choisir une unité de pression qui permette de garder les surfaces en millimètres carrés. Identifier la chambre alimentée en rentrée.

> [!INDICATION]
> Pour contrôler un effort minimal à pression fixée, quelle face du piston constitue le cas le plus défavorable ?

#### Solution

La pression de 250 bar correspond à 25 MPa, soit $25\,\mathrm{N\,mm^{-2}}$. En négligeant les frottements et la pression de retour, l’effort disponible en rentrée vaut

$$
\begin{aligned}
F_2 &= pS_2\\
&= 25\times1\,275\pi\,\mathrm{N}\\
&\approx 100\,138\,\mathrm{N}\\
&\approx \boxed{100{,}1\,\mathrm{kN}}.
\end{aligned}
$$

À pression identique, $S_1>S_2$ entraîne $F_1>F_2$. La rentrée est donc le cas le moins favorable pour l’effort disponible. **L’effort de rentrée dépasse déjà le minimum de 80 kN retenu dans le corrigé fourni.** Cela suffit pour vérifier la capacité à fournir cet effort dans les deux sens.

Pour contrôler le plafond de 110 kN fixé dans l’énoncé, le raisonnement s’inverse. Il faut alors examiner la face qui donne le plus grand effort.

### QB.9

> [!INDICATION]
> Dresser trois lignes de vérification pour la course, l’effort disponible et le plafond constructeur. Le sens du mouvement le plus défavorable est-il le même pour un minimum et pour un maximum ?

#### Solution

**Le vérin convient pour la course et l’effort de rentrée étudiés.** Sa course de 950 mm dépasse les 920 mm requis. En rentrée, l’effort de 100,1 kN dépasse les 80 kN de référence tout en restant sous la limite de 110 kN.

Le plafond de 110 kN fixé par l’énoncé concerne aussi la sortie de tige. À la pleine pression de 250 bar, la poussée théorique vaut

$$
\begin{aligned}
F_1 &= pS_1\\
&= 25\times2\,500\pi\,\mathrm{N}\\
&\approx 196\,\mathrm{kN}.
\end{aligned}
$$

La poussée théorique dépasse donc 110 kN. **Le choix du vérin pour les deux sens exige que l’effort en sortie soit limité à 110 kN.**

Une capacité théorique à pleine pression peut être supérieure à l’effort réellement exercé sur une charge. Le dossier ne permet pas de savoir si un dispositif limite la poussée.

## Partie C — La liaison moyeu/pale résiste-t-elle à l’effort axial ?

On isole la pale dans les deux configurations du DRS6. L’étude est limitée aux efforts suivant son axe longitudinal. Le modèle du sujet tient compte de la rotation par une force centrifuge.

**Rappel de cours.** Une force se représente par son point d’application, sa direction, son sens et sa norme. Sur une droite orientée, deux vecteurs de même direction peuvent avoir des signes opposés. La norme d’une force reste positive ou nulle.

### QC.1

> [!INDICATION]
> Convertir la masse d’une pale en kilogrammes. Le changement de position de la pale modifie-t-il la direction de la pesanteur ?

> [!INDICATION]
> Repérer sur le DRS6 le centre de gravité et l’échelle propre aux forces.

#### Solution

D’après le DTS1, une pale a une masse de 8,3 tonnes, soit 8 300 kg. Son poids vaut

$$
\begin{aligned}
P &= mg\\
&= 8\,300\times 9{,}81\,\mathrm{N}\\
&= \boxed{81\,423\,\mathrm{N}}.
\end{aligned}
$$

Sur les deux vues du DRS6, on trace **en vert, depuis G, une flèche verticale vers le bas**. À l’échelle de 40 000 N par centimètre, sa longueur est de $81\,423/40\,000$ cm, soit **2,04 cm**.

### QC.2

> [!INDICATION]
> Dans la formule donnée, identifier le point où l’on modélise la masse de la pale. Retrouver le rayon de la trajectoire de ce point.

> [!INDICATION]
> Pour chacune des vues, prolonger le rayon depuis le centre du rotor en passant par G. Tenir compte du carré de la vitesse angulaire.

#### Solution

Le centre de gravité G décrit un cercle de rayon $OG$ égal à 15,4 m. Avec la vitesse angulaire de QA.2 arrondie à $1{,}38\,\mathrm{rad\,s^{-1}}$, on obtient

$$
\begin{aligned}
F_{\text{cent}} &= m\,OG\,\omega_{\max}^2\\
&\approx 8\,300\times15{,}4\times1{,}38^2\,\mathrm{N}\\
&\approx \boxed{243\,420\,\mathrm{N}}.
\end{aligned}
$$

Sur le DRS6, la flèche rouge part de G et s’éloigne du centre O suivant l’axe de la pale. Elle pointe **vers le bas en position basse et vers le haut en position haute**. Sa longueur est de $243\,420/40\,000$ cm, soit **6,09 cm**.

> [!PIEGE]
> Le rayon de 58,4 m concernait M, en bout de pale. L’utiliser ici à la place du rayon de G surestimerait l’effort d’un facteur proche de quatre. De même, une fréquence exprimée en tours par minute doit être convertie avant d’être élevée au carré.

### QC.3

> [!INDICATION]
> Sur les deux vues, comparer les sens des flèches verte et rouge. Dans quelle configuration leur résultante a-t-elle la plus grande norme ?

> [!INDICATION]
> Utiliser l’équation d’équilibre pour retrouver le sens de la troisième action. Identifier la différence de rôle entre les points E et G.

#### Solution

Dans le modèle de l’énoncé, l’effort du moyeu sur la pale équilibre le poids et la force centrifuge.

$$
\vec E_{\text{moyeu/pale}} = -\left(\vec P+\vec F_{\text{cent}}\right).
$$

En position haute, les deux forces sont opposées. En position basse, elles ont même sens et s’ajoutent.

$$
\begin{aligned}
E_{\text{haut}} &= F_{\text{cent}}-P\\
&\approx 161\,997\,\mathrm{N}\\
E_{\text{bas}} &= F_{\text{cent}}+P\\
&\approx 243\,420\,\mathrm{N}+81\,423\,\mathrm{N}\\
&\approx \boxed{324\,843\,\mathrm{N}}.
\end{aligned}
$$

**La position basse est la plus sollicitée.** L’axe $\vec x$ pointe alors vers le bas. L’action du moyeu sur la pale s’écrit

$$
\boxed{\vec E_{\text{moyeu/pale}}\approx -324\,843\,\mathrm{N}\,\vec x}.
$$

On trace sur la vue de gauche du DRS6 une flèche **bleue, appliquée en E, verticale vers le haut**, de longueur $324\,843/40\,000$ cm, soit **8,12 cm**.

**Vérification graphique.** En position basse, les deux vecteurs reportés bout à bout mesurent environ 8,1 cm vers le bas. La flèche bleue doit fermer ce tracé des forces. Sur la pale, on la replace au point de liaison E.

> [!PIEGE]
> Dans la position basse, la composante de la réaction suivant $\vec x$ est négative. Pour dimensionner la liaison, on retient sa norme, donc une grandeur positive.

### QC.4

> [!INDICATION]
> Choisir la plus grande des deux normes calculées et la convertir dans la même unité que la limite. Former le quotient de la capacité par la sollicitation.

#### Solution

L’effort axial maximal, environ 324,8 kN, reste inférieur à la limite de 1 000 kN. Le coefficient de sécurité vaut

$$
\begin{aligned}
s &= \frac{E_{\text{limite}}}{E_{\max}}\\
&\approx \frac{1\,000}{324{,}843}\\
&\approx \boxed{3{,}08}.
\end{aligned}
$$

**La liaison résiste à l’effort axial étudié**, avec un coefficient de sécurité voisin de 3.

Si l’on conserve dès QA.2 la valeur non arrondie de la vitesse angulaire, l’effort maximal atteint environ 325,66 kN et le coefficient vaut 3,07. Le diagnostic est inchangé. Le seuil de 3 prescrit pour le mât en Q5.4 n’intervient pas dans cette vérification de la liaison.

## Bilan

**Choisir le bon modèle.** Les 12 MW de la partie 2 sont la puissance nominale électrique de la ferme. Le mégawatt de la partie 4 est une puissance moyenne du vent pour une machine. L’étude financière fixe directement l’énergie vendue. Avant tout calcul, préciser la période, le nombre de machines et le point de la chaîne auquel se rapporte la donnée.

**Vérifier un tracé.** Sur le DRS2 et le DRS6, la longueur d’une flèche représente une vitesse ou une force. Sur le DRS4, on soustrait deux longueurs suivant des axes différents. Pour chaque dessin, vérifier le point de départ, le sens et l’échelle.

**Justifier une décision.** Un effort minimal se vérifie avec la plus petite surface utile, un plafond avec la plus grande. Pour la liaison moyeu/pale, la configuration critique est celle où les forces s’ajoutent.

**Pour s’entraîner.** Refaire Q3.3 par lecture graphique puis par le calcul, retrouver la course de QB.4 en mesurant les distances entre pivots et redessiner les deux positions de QC.3 avec un même axe vertical fixe. Ces vérifications permettent de repérer une erreur de pente, de longueur ou de signe.
