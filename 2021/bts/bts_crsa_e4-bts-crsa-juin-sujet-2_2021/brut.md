# BTS CRSA — e4 bts crsa juin sujet 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ea6b62d8b03c2befe23d3bc68e3d7f6d7eaf76f6#diff-a2020a0f23df0f3f4e131cfd011e7d88eb3ccac84351912758329d64a8c9277c) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système automatique dure 4 h 30 et a pour coefficient 3. Une ligne livre 850 savons par heure. La conditionneuse doit former des rangées, remplir des boîtes par couches et effectuer des contrôles sur échantillons. L’étude porte ensuite sur le transfert robotisé, le convoyage des caisses et les communications avec l’automate.

Les neuf pages fournies sont les *Éléments de correction* de référence 2106-CSE4CSA-C. Les 19 questions suivent les repères du PDF. Pour le document réponses 3, commun aux Q7 à Q10, on traite successivement les trois figures puis le tableau de choix.

## Cadence et regroupement des savons

### Q1

#### Solution

Pour une cadence horaire $C$, le temps entre deux arrivées successives vaut, en secondes,

$$
t=\frac{3\,600}{C}
$$

Avec 850 savons par heure, on obtient

$$
t=\frac{3\,600}{850}\ \mathrm{s}
$$

$$
\boxed{t\approx 4{,}235\ \mathrm{s}}
$$

### Q2

#### Solution

Pour ménager 270 mm libres entre deux savons de longueur $L$, le convoyeur doit avancer de la longueur d’un savon augmentée de l’intervalle libre pendant la durée $t$. La vitesse minimale en mm/s est donc

$$
v_{\min}=\frac{270+L}{t}
$$

On conserve la valeur non arrondie de $t$ et on multiplie les vitesses en mm/s par $60/1\,000$ pour les exprimer en m/min.

| Savon | Longueur (mm) | Avance par arrivée (mm) | Vitesse (mm/s) | Vitesse (m/min) |
|---|---:|---:|---:|---:|
| A | 63,5 | 333,5 | 78,74 | **4,72** |
| B | 68 | 338 | 79,81 | **4,79** |

Pour B, le calcul en m/min donne $\frac{338\times850}{60\,000}$, soit environ 4,7883 m/min. Les éléments de correction officiels écrivent 4,78 m/min, valeur tronquée à deux décimales ; l’arrondi au centième est 4,79. **Le réglage commun de 5 m/min convient aux deux formats.**

### Q3

#### Solution

À la vitesse $v$ exprimée en m/min, le pas $P$ entre deux savons, en millimètres, est donné par

$$
P=\frac{1\,000\,v\,t}{60}
$$

On retrouve 352,94 mm environ, soit les **353 mm** du document réponses 1. Entre deux rangées complètes de $n$ savons, le convoyeur avance de $n$ pas. La distance $D$ en mm et le temps de regroupement $t_r$ en secondes vérifient

$$
D=nP
$$

$$
t_r=\frac{60D}{1\,000\,v}
$$

| Document réponses 1 | Savons A | Savons B |
|---|---:|---:|
| Vitesse (m/min) | 5 | 5 |
| Pas (mm) | 353 | 353 |
| Nombre de pas par rangée | 7 | 5 |
| Calcul de la distance (mm) | $7\times353$ | $5\times353$ |
| Distance obtenue (mm) | 2 471 | 1 765 |
| Calcul du temps (min) | $2{,}471/5$ | $1{,}765/5$ |
| Temps de regroupement (min) | 0,4942 | 0,353 |
| Temps de regroupement (s) | **29,652** | **21,18** |

**Le savon B impose le cycle le plus court.** Une nouvelle rangée est prête toutes les 21,18 s.

## Remplissage et contrôle des échantillons

### Q4

#### Solution

Le diagramme d’activité du document réponses 2 comporte **deux branches lancées en parallèle**.

- **Boîte de production.** Amener une boîte vide au poste et évacuer la boîte pleine du cycle précédent.
- **Échantillons.** Dépiler une boîte à échantillons, l’ouvrir et stocker son couvercle. Transférer les échantillons au poste de contrôle, les contrôler et les peser. Les remettre dans leur boîte, puis la refermer.

Si les savons sont non conformes, **informer l’opérateur** et rejoindre la fin du diagramme. S’ils sont conformes et que la boîte de production est en place, ouvrir celle-ci, stocker son couvercle, puis transférer une rangée de savons.

| Décision après le transfert | Oui | Non |
|---|---|---|
| Couche de savons complète ? | Examiner si la boîte est complète. | Transférer la rangée suivante dans la même couche. |
| Boîte complète ? | Fermer la boîte et terminer le cycle. | Déposer un intercalaire, puis transférer la première rangée de la couche suivante. |

**Un intercalaire sépare deux couches successives.** La dernière couche est suivie de la fermeture de la boîte.

### Q5

#### Solution

On additionne les durées des opérations successives de chaque synoptique. Dans le premier, la sixième opération correspond à la prise d’image. Sa durée de 1 s est comprise dans le calcul.

| Synoptique | Somme des durées en secondes | Durée |
|---|---|---:|
| 1 | $4\times1+9\times0{,}5$ | $T_1=8{,}5\ \mathrm{s}$ |
| 2 | $5\times0{,}5+1+2$ | $T_2=5{,}5\ \mathrm{s}$ |
| 3 | $4\times0{,}5+2\times1+2$ | $T_3=6\ \mathrm{s}$ |

La durée totale des trois synoptiques est

$$
\boxed{T_1+T_2+T_3=20\ \mathrm{s}}
$$

### Q6

#### Solution

Sur le chronogramme du document réponses 1, le temps libre va de la fin du retour à l’origine du système de transfert au début du transfert suivant. On affecte les synoptiques dans leur ordre d’exécution.

| Rangée en constitution | Temps libre maximal | Synoptique | Durée occupée | Marge |
|---|---:|---:|---:|---:|
| 3 | 10 s | 1 | 8,5 s | 1,5 s |
| 4 | 7 s | 2 | 5,5 s | 1,5 s |
| 5 | 6,5 s | 3 | 6 s | 0,5 s |

La constitution de la troisième rangée ne laisse que 10 s pour 20 s de travail. **On répartit donc les trois synoptiques sur les rangées 3, 4 et 5**, avec une marge minimale de 0,5 s sur la cinquième.

## Implantation du système de transfert

### Q7

#### Solution

Sur la figure 1 du document réponses 3, le convoyeur de boîtes est à gauche et celui des savons à droite. Entre les deux se trouvent les stocks d’intercalaires et de couvercles et les postes réservés aux échantillons.

Pour le robot cartésien, on trace en vue de dessus le rectangle qui encadre les positions extrêmes de prise et de dépose. Ses côtés sont parallèles aux axes du robot. On choisit $x$ transversal aux convoyeurs et $y$ parallèle à ceux-ci. Les cotes du tracé donnent

$$
\boxed{x_{\max}-x_{\min}=725\ \mathrm{mm}}
$$

$$
\boxed{y_{\max}-y_{\min}=675\ \mathrm{mm}}
$$

**La course transversale relie la boîte en remplissage à la rangée de savons.** La course longitudinale permet de desservir les postes décalés. Le troisième axe assure la montée et la descente du préhenseur.

### Q8

#### Solution

Sur la figure 2, la base du robot polyarticulé est entre les convoyeurs, dans l’espace séparant le stock d’intercalaires du stock de couvercles. Le cercle à tracer est centré sur cette base et doit atteindre le point de travail le plus éloigné. Le diamètre coté est de 1 125 mm. La portée en plan vaut

$$
R=\frac{D_{\mathrm{cercle}}}{2}
$$

$$
\boxed{R=562{,}5\ \mathrm{mm}}
$$

Le disque dépasse la bande de 1 000 mm. Les points de prise et de dépose des deux convoyeurs, des magasins et des postes d’échantillonnage se trouvent tous dans la partie du disque située à l’intérieur de cette bande.

### Q9

#### Solution

Le portique à deux axes assure la translation transversale et le levage. Sur la figure 3, les prises et déposes doivent donc être alignées sur une même transversale. En partant du convoyeur de savons, à droite, on place sur cette ligne les postes d’échantillonnage, les magasins et enfin la boîte à remplir. L’évacuation reste dans le prolongement du convoyeur de boîtes.

**Le convoyeur de boîtes et sa zone d’évacuation débordent à gauche de la bande de 1 000 mm.** L’implantation du portique est incompatible avec la place disponible.

### Q10

#### Solution

Le tableau du document réponses 3 résume la compatibilité avec l’emplacement de 1 000 mm sur 2 800 mm.

| Solution | Adaptée | Justification |
|---|:---:|---|
| Portique 2 axes | **Non** | L’alignement des postes impose une largeur excessive. |
| Robot cartésien 3 axes | **Oui** | Les deux translations en plan desservent les postes décalés. |
| Robot polyarticulé | **Oui** | La base et les postes tiennent dans la zone. Tous les points utiles sont à portée. |

**On conserve le cartésien et le polyarticulé.** L’étude économique distingue ensuite deux versions du polyarticulé, classique et collaborative.

## Protection du poste, choix du robot et préhension

### Q11

#### Solution

Sur le plan de la figure 1, délimiter la zone de travail par une **enceinte grillagée** le long des deux côtés du poste, sur la longueur cotée de 1 300 mm. Conserver aux deux extrémités des ouvertures pour l’approvisionnement en intercalaires et en boîtes à échantillons.

Placer **deux barrières immatérielles**, une devant chaque ouverture d’approvisionnement, et **deux tunnels** sur le convoyeur de caisses, l’un à l’entrée et l’autre à la sortie de l’enceinte. Les tunnels laissent passer les caisses tout en empêchant l’accès direct à la zone de travail par ces passages.

### Q12

#### Solution

Le coût TTC d’une solution comprend le matériel, l’enceinte et les barrières. Avec une surface grillagée $S$ en m² et $n_b$ barrières, le coût en euros s’écrit

$$
C_{\text{total}}=C_{\text{matériel}}+250S+2\,100n_b
$$

Les 950 € d’enceinte inscrits au document réponses 5 correspondent à 3,8 m² de grillage au tarif de 250 €/m². Les deux barrières à 2 100 € l’unité coûtent ensemble 4 200 €. Pour les deux robots classiques, le supplément en euros est donc

$$
C_{\text{protection}}=950+2\times2\,100
$$

$$
C_{\text{protection}}=5\,150\ \text{euros}
$$

Le chiffrage du modèle collaboratif ne comporte aucun supplément pour ces deux postes.

| Coût TTC | Cartésien | Polyarticulé classique | Polyarticulé collaboratif |
|---|---:|---:|---:|
| Matériel | 21 000 € | 20 000 € | 26 000 € |
| Enceinte | 950 € | 950 € | 0 € |
| Barrières | 4 200 € | 4 200 € | 0 € |
| **Total** | **26 150 €** | **25 150 €** | **26 000 €** |

**Le robot cartésien est éliminé.** C’est la solution la plus coûteuse, avec 1 000 € de plus que le polyarticulé classique.

### Q13

#### Solution

Le polyarticulé classique est le moins coûteux. Le surcoût du modèle collaboratif est de 26 000 € moins 25 150 €, soit **850 € TTC**.

**On retient le robot polyarticulé collaboratif à 26 000 € TTC** pour permettre le travail à proximité de l’opérateur, notamment lors de l’approvisionnement. L’analyse des risques doit porter sur la cellule complète, préhenseur et produits compris.

### Q14

#### Solution

| Technique | Savon | Intercalaire | Couvercle | Justification |
|---|:---:|:---:|:---:|---|
| Magnétisme | Non | Non | Non | Aucun des trois objets ne présente de surface ferromagnétique permettant la prise. |
| Aspiration | Oui | Oui | Oui | Les faces supérieures sont suffisamment lisses pour les ventouses. La prise par le dessus libère les côtés. |
| Pincement | Non | Non | Non | Les mors risquent de marquer le savon et d’endommager l’intercalaire mince. Ils gênent aussi la dépose au voisinage des parois et la mise en place du couvercle. |

**On retient l’aspiration par ventouses.** Plusieurs groupes indépendants permettent d’adapter la prise à la rangée de savons, à l’intercalaire ou au couvercle, avec un faible encombrement latéral et un coût modéré.

## Convoyage des caisses

### Q15

#### Solution

L’accumulation sans pression (ZPA) impose de pouvoir immobiliser une caisse en amont d’une zone occupée sans pousser la caisse qui la précède.

| Technique | Compatible ZPA | Justification |
|---|:---:|---|
| Convoyeur à bande unique | Non | Une commande commune impose le même mouvement à toute la bande. |
| Convoyeur à rouleaux motorisés par zones | Oui | Chaque zone peut s’arrêter ou redémarrer indépendamment des autres. |

**On retient le convoyeur à rouleaux à entraînements indépendants.**

### Q16

#### Solution

Les caisses avancent dans le sens de leur longueur $L_c$. Pour conserver au moins trois rouleaux en appui, le pas maximal entre axes est

$$
p_{\max}=\frac{L_c}{3}
$$

| Longueur de caisse | Calcul du pas maximal | Limite |
|---|---:|---:|
| 390 mm | $390/3$ | 130 mm |
| 500 mm | $500/3$ | 166,7 mm environ |

**Le pas commun doit être inférieur ou égal à 130 mm.** Les deux pas standard de 120 et 90 mm satisfont ce critère.

### Q17

#### Solution

Sur les 2 800 mm du plan, on réserve 600 mm à l’évacuation. Il reste **2 200 mm** pour les quatre zones. Une zone doit contenir la plus grande caisse et ménager sa distance d’arrêt $d_a$. Pour un pas $p$ en mm, le nombre de rouleaux par zone $N$, la longueur de zone $ZL$ et la longueur totale $ML$ sont donnés par

$$
N=\left\lceil\frac{500+d_a}{p}\right\rceil
$$

$$
ZL=Np
$$

$$
ML=4ZL
$$

Le document réponses 6 indique six rouleaux au pas de 90 mm. La valeur exacte de la distance d’arrêt n’est pas précisée. Six pas offrent 540 mm pour la caisse de 500 mm et son arrêt, d’où

$$
d_a\leq40\ \mathrm{mm}
$$

Il faut donc réserver de 500 à 540 mm par caisse. Au pas de 120 mm, quatre pas offrent seulement 480 mm et cinq suffisent. Au pas de 90 mm, cinq pas n’offrent que 450 mm et six suffisent.

| Document réponses 6 | Pas de 120 mm | Pas de 90 mm |
|---|---:|---:|
| Rouleaux par zone | 5 | 6 |
| Longueur d’une zone (mm) | 600 | 540 |
| Longueur des quatre zones (mm) | 2 400 | 2 160 |
| Marge sur la longueur disponible (mm) | −200 | +40 |
| Implantation possible | **Non** | **Oui** |

**Le pas de 90 mm convient.** Les quatre zones occupent 2 160 mm et comportent 24 rouleaux au total.

## Commande et communications

### Q18

#### Solution

Les cartes doivent communiquer par Ethernet et commander quatre zones indépendantes. Deux configurations répondent à ces critères parmi les matériels proposés.

| Carte | Zones par carte | Nombre de cartes |
|---|---:|---:|
| Conveyor Control | 2 | **2** |
| MultiControl | 4 | **1** |

**Deux cartes Conveyor Control ou une seule carte MultiControl** assurent la commande du convoyeur.

### Q19

#### Solution

Le routeur du document réponses 7 relie les équipements du réseau de la ligne, dont les deux interfaces homme-machine (IHM). L’automate programmable industriel (API) possède également des liaisons directes avec les équipements de terrain.

| Extrémités de la liaison | Indication à porter sur le schéma |
|---|---|
| Routeur et PC | Ethernet |
| Routeur et chacune des deux IHM, boudineuse et conditionneuse | Ethernet |
| Routeur et commande du convoyeur de caisses | Ethernet |
| Routeur et caméra de contrôle des échantillons | Ethernet |
| Routeur et poste de pesée des échantillons | Ethernet |
| Routeur et API | Ethernet |
| API et capteurs | Connexion filaire directe |
| API et variateur du convoyeur de savons | **Modbus ou CANopen** |
| API et robot polyarticulé | **Modbus ou Ethernet** |

Le routeur assure également la liaison avec Internet représentée sur le schéma. **Le convoyeur de caisses communique par sa commande de zones. Pour les savons, l’API pilote le variateur qui commande le moteur du convoyeur.**

## Bilan

Au réglage de **5 m/min**, le format B impose une rangée toutes les **21,18 s**. Les trois synoptiques s’insèrent dans les temps libres des rangées 3 à 5. Le poste retenu associe un **robot polyarticulé collaboratif** et une **préhension par ventouses**.

Le convoyeur de caisses à accumulation sans pression comporte **quatre zones de 540 mm** au pas de **90 mm**. Sa longueur de **2 160 mm** respecte les 2 200 mm disponibles. Sa commande Ethernet peut être confiée à une carte MultiControl ou à deux cartes Conveyor Control.
