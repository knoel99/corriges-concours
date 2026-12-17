# Bac technologique STI2D — Énergie et environnement, Mayotte 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1191a3338a962fc1756ef305fdcf5297c63a4a1b#diff-a7b39013e6c109c7b87816c71751ca5a4657ab3f91234ea05353eaf1f5646109) |

## Présentation du sujet

À Porette de Nérone, en Corse, les rangées de panneaux tournent avec le Soleil. Quand le Soleil est bas, une rangée peut pourtant faire de l’ombre à sa voisine. L’étude relie ce problème de géométrie à une question de production. Combien d’électricité la centrale livre-t-elle au réseau une fois prises en compte la consommation des moteurs et les pertes des différents appareils ?

L’épreuve de spécialité dure **4 h**. Avec les deux options, ce corrigé traite **48 questions**. Le candidat en traite **43**.

- **Partie commune, 2 h 30 et 12 points.** Les parties 1 à 3 portent sur le site, le bilan économique, l’ombre et l’implantation. Il faut ensuite choisir **une seule des parties 4 ou 5** selon son aisance en mécanique ou en mesure et transmission de données. La partie 6, obligatoire, suit l’électricité des modules jusqu’au réseau.
- **Énergie et environnement, 1 h 30 et 8 points.** Les quatre parties sont obligatoires. A évalue le gain annuel du suivi mécanique, B compare les points de fonctionnement électriques, C contrôle les tensions extrêmes et D établit le rendement de la centrale.

Les calculs directs des Q1.2 à Q1.4, Q3.1 à Q3.2 et Q6.2 à Q6.3 permettent d’avancer rapidement. Les difficultés principales sont la lecture des tracés du DR2 et le choix des valeurs de référence dans les bilans. Dans la partie spécifique, une répartition possible des 90 minutes est de consacrer 30 minutes à A, 30 à B, 20 à C et D, puis 10 à la vérification des unités et des documents réponses.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

L’étude compare plusieurs usages des 7,8 ha du site, puis examine les flux d’argent pendant la durée du contrat. **Rappel de cours.** Une puissance mesure un débit d’énergie. Une production en MWh sur un an est une énergie, que l’on peut comparer à une consommation sur cette même année.

### Q1.1

> [!INDICATION]
> Sur le DT1, relever un élément du climat, un critère de raccordement et un usage possible du terrain après installation.

#### Solution

Le choix s’explique par trois caractéristiques locales.

1. **Le climat méditerranéen de la Corse offre un bon ensoleillement.** À surface égale, les panneaux reçoivent davantage d’énergie solaire sur l’année.
2. **Un poste source se situe à moins de 5 km.** Une ligne de raccordement de longueur limitée suffit pour injecter la production dans le réseau.
3. **Les espaces libres restent ouverts au pâturage.** La centrale préserve ainsi une activité agricole entre les rangées et sous les modules.

Le site contribue aussi à l’objectif de 40 % d’électricité d’origine renouvelable à l’horizon 2030 mentionné dans la mise en situation.

> [!METHODE]
> Pour justifier le choix d’un site, associer chaque donnée locale à son effet. Le critère de distance, par exemple, devient un argument quand on précise ce qu’il change pour le raccordement.

### Q1.2

> [!INDICATION]
> Pour comparer de l’électricité à un combustible, chercher la grandeur physique qu’ils ont en commun.

> [!INDICATION]
> Écrire l’énergie produite en MWh et chercher combien de fois elle contient l’énergie équivalant à une tep.

#### Solution

La **tonne équivalent pétrole**, abrégée tep, est une unité d’énergie. Elle permet de rapprocher les bilans de filières dont les productions sont habituellement exprimées dans des unités différentes.

Puisque 1 tep correspond à 11,63 MWh, on divise la production annoncée dans la présentation par cette énergie de référence.

$$
\begin{aligned}
N_{\mathrm{tep}} &= \frac{E_{\mathrm{an}}}{E_{\mathrm{1\,tep}}} \\
N_{\mathrm{tep}} &= \frac{5\,700}{11{,}63} \\
N_{\mathrm{tep}} &\approx 490.
\end{aligned}
$$

**La production annuelle de la centrale équivaut à environ 490 tep.** Pour contrôler le sens de la conversion, on peut revenir aux MWh. Le produit de 490 par 11,63 donne 5 698,7 MWh, très proche de la production indiquée.

### Q1.3

> [!INDICATION]
> Repérer la génération de biocarburants demandée et l’unité de sa productivité. Quelle surface faut-il lui appliquer ?

#### Solution

La productivité de 2,58 tep par hectare et par an concerne la première génération. Pour la deuxième, l’énoncé donne un maximum de 7,5 tep par hectare et par an. Chaque hectare peut contribuer à hauteur de cette valeur et toute la surface de 7,8 ha est utilisée.

$$
\begin{aligned}
E_{\mathrm{bio}} &= S p \\
E_{\mathrm{bio}} &= 7{,}8 \times 7{,}5\ \mathrm{tep/an} \\
E_{\mathrm{bio}} &= \boxed{58{,}5\ \mathrm{tep/an}}.
\end{aligned}
$$

Ce résultat est un **maximum annuel**. Le rapport des énergies annuelles vaut environ $490/58{,}5$, soit 8,4. À surface de terrain égale, le bilan énergétique est donc très favorable au photovoltaïque dans cette comparaison.

> [!PIEGE]
> L’hectare figure déjà au dénominateur de la productivité. Convertir la surface en mètres carrés sans changer l’unité de productivité introduirait un facteur 10 000.

### Q1.4

> [!INDICATION]
> Ramener les deux données annuelles à une même unité. Diviser ensuite la production par la consommation d’une seule personne.

#### Solution

Une personne consomme en moyenne 2 300 kWh par an. Chaque MWh valant 1 000 kWh, la centrale produit 5 700 000 kWh sur l’année.

$$
\begin{aligned}
N &= \frac{E_{\mathrm{an}}}{e_{\mathrm{hab}}} \\
N &= \frac{5\,700\,000}{2\,300} \\
N &\approx 2\,478.
\end{aligned}
$$

La centrale produit l’équivalent de la consommation de **2 478 habitants**, soit environ 521 de plus que les 1 957 habitants d’Aléria. On peut vérifier la comparaison en calculant directement les besoins de la commune.

$$
\begin{aligned}
E_{\text{Aléria}} &= N_{\text{Aléria}}\,e_{\mathrm{hab}} \\
E_{\text{Aléria}} &= 1\,957\times2\,300\ \mathrm{kWh} \\
E_{\text{Aléria}} &= 4\,501\,100\ \mathrm{kWh}.
\end{aligned}
$$

**La centrale couvre l’équivalent de la consommation annuelle des habitants d’Aléria.** La nuit, la demande peut rester positive alors que la puissance photovoltaïque est nulle. La comparaison annuelle ne garantit donc aucune autonomie instantanée.

### Q1.5

> [!INDICATION]
> Dans le DR1, distinguer les sommes versées une seule fois de celles versées ou perçues chaque année.

> [!INDICATION]
> Revenir au paragraphe sur le contrat de rachat. Dans quelle unité le tarif est-il exprimé ? Quelle production moyenne est précisée à cet endroit ?

#### Solution

**Investissement initial.** La construction, la compensation et l’enfouissement sont payés une seule fois. En euros,

$$
\begin{aligned}
I_0 &= C_{\mathrm{construction}}+C_{\mathrm{compensation}}+C_{\mathrm{ligne}} \\
I_0 &= 11\,800\,000+110\,000+390\,000 \\
I_0 &= 12\,300\,000.
\end{aligned}
$$

**Dépenses d’exploitation.** La taxe et la maintenance sont annuelles. Les montants des vingt années s’obtiennent en multipliant chacune des deux lignes par 20.

$$
\begin{aligned}
D &= C_{\mathrm{taxe}}+C_{\mathrm{maintenance}} \\
D &= 106\,500+83\,500 \\
D &= 190\,000 \\
D_{20} &= 20D \\
D_{20} &= 3\,800\,000.
\end{aligned}
$$

**Recettes.** La moyenne du paragraphe économique est de 5 680 MWh par an. Au tarif de 0,15 € par kWh, la vente de la production donne, en euros,

$$
\begin{aligned}
R &= E_{\mathrm{vendue}}\,p_{\mathrm{kWh}} \\
R &= 5\,680\times1\,000\times0{,}15 \\
R &= 852\,000 \\
R_{20} &= 20R \\
R_{20} &= 17\,040\,000.
\end{aligned}
$$

On peut alors reporter les montants en euros sur le DR1.

| Poste | Investissement | Dépenses sur 1 an | Dépenses sur 20 ans | Recettes sur 1 an | Recettes sur 20 ans |
|---|---:|---:|---:|---:|---:|
| Construction | 11 800 000 | — | — | — | — |
| Compensation | 110 000 | — | — | — | — |
| Enfouissement | 390 000 | — | — | — | — |
| Taxe locale | — | 106 500 | 2 130 000 | — | — |
| Maintenance | — | 83 500 | 1 670 000 | — | — |
| Rachat EDF | — | — | — | 852 000 | 17 040 000 |
| **Total** | **12 300 000** | **190 000** | **3 800 000** | **852 000** | **17 040 000** |

**Avec les 5 700 MWh arrondis de la présentation**, la vente rapporte 855 000 € sur un an et 17 100 000 € sur vingt ans. Ce sont les recettes du DR1 déjà rempli dans le dossier. La différence annuelle de 20 000 kWh explique à elle seule les 3 000 € d’écart par an.

> [!METHODE]
> Vérifier la colonne des dépenses sur vingt ans de deux façons. La somme des lignes de taxe et de maintenance doit être égale à vingt fois le total annuel. La maintenance seule représente 20 fois 83 500 €, soit 1 670 000 €.

### Q1.6

> [!INDICATION]
> Quelle part des ventes reste-t-il chaque année après paiement de la taxe et de la maintenance ?

> [!INDICATION]
> Comparer la somme de ces excédents sur la durée de rachat au montant investi au départ.

#### Solution

Le gain cumulé à vingt ans se calcule en retirant la totalité des charges puis la mise de départ. Les dépenses, investissement compris, atteignent 16 100 000 €. Avec les 5 680 MWh du paragraphe économique, on trouve, en euros,

$$
\begin{aligned}
G_{20} &= 20(R-D)-I_0 \\
G_{20} &= 17\,040\,000-16\,100\,000 \\
G_{20} &= 940\,000.
\end{aligned}
$$

**Le gain sur vingt ans est donc de 940 000 €.** Pour savoir quand l’investissement est récupéré, on calcule combien d’années d’excédent d’exploitation il faut pour couvrir 12 300 000 €.

$$
\begin{aligned}
t &= \frac{I_0}{R-D} \\
t &= \frac{12\,300\,000}{852\,000-190\,000}\ \mathrm{ans} \\
t &\approx 18{,}6\ \mathrm{ans}.
\end{aligned}
$$

À production constante, **l’investissement est récupéré au cours de la dix-neuvième année**. Avec la convention du DR1 corrigé, les recettes atteignent 17 100 000 € et le gain s’élève à **1 000 000 €**. L’écart de 60 000 € sur vingt ans correspond aux 3 000 € annuels de la Q1.5. La conclusion reste la même dans ce modèle sans actualisation.

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

Un panneau qui fait face au Soleil reçoit bien le rayonnement direct, mais son ombre peut atteindre la rangée suivante. **Rappel de cours.** Sur une vue en coupe, le rayon qui rase le bord d’un obstacle sépare les points qui voient le Soleil de ceux qui sont masqués.

### Q2.1

> [!INDICATION]
> Repérer l’est sur le DR2. Partir du point horaire demandé et utiliser le bord supérieur du premier obstacle pour construire le rayon limite.

#### Solution

Le Soleil du matin est représenté à droite du dessin. Le premier obstacle rencontré est le panneau 1. Sur le DR2, on place la règle sur **le repère de 9 h et le point $A$** situé à l’extrémité haute de ce panneau.

On prolonge le trait au-delà de $A$, vers le bas et la gauche, jusqu’à la face du panneau 2. On appelle $B$ ce point d’intersection. Le rayon est orienté de l’est vers l’ouest.

### Q2.2

> [!INDICATION]
> Depuis chacune des deux extrémités du panneau 2, imaginer une ligne de visée vers le repère de 9 h. Laquelle rencontre le panneau 1 ?

> [!INDICATION]
> La largeur est constante dans la direction perpendiculaire au dessin. Quelle fraction de la longueur inclinée reste visible depuis le Soleil ?

#### Solution

On note $H$ l’extrémité haute du panneau 2 et $L$ son extrémité basse. Depuis $H$, la ligne de visée passe au-dessus du panneau 1. Depuis $L$, elle le traverse. La limite entre ces deux situations est le point $B$ de la Q2.1.

Sur le DR2, **on hachure la partie basse de $B$ à $L$**. En reportant la longueur du panneau sur une droite divisée en cinq portions égales, on obtient à la précision du tracé près le schéma suivant.

```text
H               B                       L
|       |       |#######|#######|#######|
 Partie éclairée     Partie à l’ombre
```

La surface éclairée est la longueur $HB$ multipliée par la largeur commune. Celle-ci se simplifie dans le rapport des surfaces.

$$
\begin{aligned}
\frac{S_{\text{éclairée}}}{S_{\mathrm{totale}}} &= \frac{HB}{HL} \\
\frac{HB}{HL} &\approx \frac{2}{5}
\end{aligned}
$$

Il reste donc **environ 40 % de surface éclairée**. Les 60 % environ qui sont à l’ombre réduisent la production.

> [!PIEGE]
> Mesurer du même côté du rayon que la surface demandée. La partie hachurée est la partie masquée. Une perte de surface éclairée ne fixe pas à elle seule la perte de puissance électrique.

### Q2.3

> [!INDICATION]
> Imaginer le déplacement de la limite de l’ombre lorsque le Soleil monte. Par quel point du panneau 2 passe-t-elle au dernier instant d’ombrage ?

#### Solution

Avec les panneaux inclinés à 45°, la zone ombragée se raccourcit à mesure que $B$ se rapproche du bas du panneau 2. Elle s’annule lorsque le rayon rasant $A$ atteint juste $L$.

On trace alors la droite passant par $L$ et $A$, puis on la prolonge au-delà du panneau 1 jusqu’à la trajectoire du Soleil. Elle atteint le repère **10 h**. À partir de cette heure, toute la face du panneau 2 reçoit le rayonnement direct.

### Q2.4

> [!INDICATION]
> Cette fois l’heure est fixée. Sur le DR3, essayer une même position en pointillés sur les deux rangées.

> [!INDICATION]
> Pour chaque position testée, reprendre le rayon de 9 h en déplaçant le point de contact avec le panneau 1. Chercher la position limite avant l’apparition d’une ombre.

#### Solution

À chaque inclinaison, le bord haut du panneau 1 change de place. On joint le repère de 9 h à ce nouveau bord haut et on examine où le rayon passe par rapport au bord bas du panneau 2.

Si le rayon coupe la face du panneau 2, une partie de cette face reste masquée. Sur le tracé limite, il rase les deux bords. La position en pointillés correspondante se lit **environ $-20^\circ$** sur la graduation du DR3. Le signe indique que le panneau descend vers la droite dans la convention du dessin.

> [!METHODE]
> En Q2.3 l’orientation est imposée et on lit l’heure sur la trajectoire solaire. En Q2.4 on impose l’heure et on lit l’orientation sur le rapporteur. Le même alignement des deux bords sert aux deux constructions.

### Q2.5

> [!INDICATION]
> Utiliser l’heure de disparition de l’ombre pour séparer les deux modes de commande. Quel objectif doit être prioritaire lorsque le Soleil est très bas ?

#### Solution

Tôt le matin, l’orientation qui ferait le mieux face au Soleil masquerait une partie de la deuxième rangée. La commande réduit alors l’inclinaison. C’est le **backtracking**, qui évite l’ombre portée. Lorsque les rangées ne se masquent plus, le **tracking** oriente les panneaux aussi perpendiculairement que possible au rayonnement.

| Période d’éclairement | Mode | Objectif |
|---|---|---|
| Avant 10 h | Backtracking | Éviter l’ombre de la rangée est |
| De 10 h à 18 h | Tracking | Suivre directement le Soleil |
| Après 18 h | Backtracking | Éviter l’ombre de la rangée ouest |

Pour la matinée demandée, **le changement de mode a lieu à 10 h**. Le tracé du DR3 s’arrête à 14 h. L’horaire de 18 h est donné par la correction officielle et complète le tableau pour la fin de journée.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

La question change d’échelle à chaque étape. On passe du panneau au bloc, du bloc à la bande, puis des quatre bandes à la centrale. **Rappel de cours.** Un quotient d’aires donne une capacité théorique. Pour loger des rectangles entiers, il faut aussi contrôler la longueur disponible à l’endroit le plus étroit.

### Q3.1

> [!INDICATION]
> Identifier ce que compte chacun des deux nombres donnés dans la description d’un bloc.

#### Solution

Une ligne regroupe treize panneaux. Les neuf lignes sont identiques, donc

$$
\begin{aligned}
n_{\mathrm{bloc}} &= n_{\mathrm{lignes}}\,n_{\mathrm{par\,ligne}} \\
n_{\mathrm{bloc}} &= 9\times13
\end{aligned}
$$

**Un bloc contient 117 panneaux.** Cet effectif servira pour le comptage sur le terrain et pour l’étude des associations électriques.

### Q3.2

> [!INDICATION]
> Calculer d’abord l’aire du rectangle occupé par un bloc. Utiliser ensuite les 78 000 m² comme si l’on pouvait les couvrir entièrement.

#### Solution

Les dimensions données incluent l’espace nécessaire à l’implantation du bloc au sol. Son aire vaut

$$
\begin{aligned}
S_{\mathrm{bloc}} &= L\ell \\
S_{\mathrm{bloc}} &= 50\times 15\ \mathrm{m^2} \\
S_{\mathrm{bloc}} &= 750\ \mathrm{m^2}.
\end{aligned}
$$

On raisonne d’abord sans voie de circulation et sans tenir compte du contour du terrain.

$$
\begin{aligned}
N_{\mathrm{th}} &= \frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}} \\
N_{\mathrm{th}} &= \frac{78\,000}{750} \\
N_{\mathrm{th}} &= 104.
\end{aligned}
$$

On obtient **104 blocs en théorie**. Les 101 blocs réellement installés occupent 75 750 m². La différence de 2 250 m² avec la surface du terrain ne forme pas nécessairement trois emplacements utilisables.

> [!PIEGE]
> L’emprise d’un bloc est l’aire de terrain réservée aux neuf rangées avec leurs espacements. La somme des surfaces des modules sert à un autre calcul, celui du rayonnement reçu.

### Q3.3

> [!INDICATION]
> Sur le DR4, observer le bloc 001. Quelle dimension du bloc occupe la largeur de la bande et quelle dimension se répète de droite à gauche ?

> [!INDICATION]
> Retirer les couloirs de circulation, puis tenir compte du recul régulier de la limite oblique. Repérer aussi le décrochement à droite de la dernière bande.

#### Solution

Le bloc 001 occupe toute la largeur de 50 m d’une bande. Un nouveau bloc prend donc **15 m de longueur**. Pour la première bande, les voies de circulation de 10 m à droite et à gauche laissent 510 m utiles.

Le côté gauche est rectiligne et oblique à partir de la deuxième bande. Pour une descente de 50 m sur le plan, il se décale de 55 m vers la droite. La longueur à utiliser est celle qui permet de loger le rectangle sur toute sa hauteur. Dans la quatrième bande, le décrochement à droite supprime en outre 180 m.

Si $L_i$ est la longueur utilisable en mètres de la bande $i$, le nombre de blocs est la partie entière du quotient suivant.

$$
n_i=\left\lfloor\frac{L_i}{15}\right\rfloor
$$

| Bande | Longueur utilisable (m) | Blocs entiers | Repères de droite à gauche |
|---|---:|---:|---|
| 1 | $530-2\times10$ soit 510 | 34 | 001 à 034 |
| 2 | $510-55$ soit 455 | 30 | 035 à 064 |
| 3 | $510-2\times55$ soit 400 | 26 | 065 à 090 |
| 4 | $510-3\times55-180$ soit 165 | 11 | 091 à 101 |

Le contrôle des longueurs confirme le choix. Dans la deuxième bande, trente blocs occupent 450 m et il reste 5 m. Dans la troisième, vingt-six blocs occupent 390 m et il reste 10 m. Aucun des deux restes ne suffit pour placer un bloc supplémentaire.

$$
34+30+26+11=101
$$

**Les quatre bandes accueillent bien 101 blocs** tout en laissant libres les zones de circulation.

### Q3.4

> [!INDICATION]
> Reprendre le nombre obtenu après implantation et le multiplier par l’effectif d’un seul bloc. Chercher la multiplicité indiquée à côté du bloc « Module solaire » du DT2.

#### Solution

$$
\begin{aligned}
N_{\mathrm{panneaux}} &= N_{\mathrm{blocs}}\,n_{\mathrm{bloc}} \\
N_{\mathrm{panneaux}} &= 101\times117 \\
N_{\mathrm{panneaux}} &= 11\,817.
\end{aligned}
$$

Le DT2 indique **11 817 modules**, en accord avec l’implantation proposée. Un second contrôle sera possible en multipliant cet effectif par la puissance nominale d’un module pour retrouver la puissance totale du champ photovoltaïque.

## Partie 4 — Comment assurer l’ancrage des portiques en cas de vent extrême ?

**Première option de la partie commune.** Le portique supporte treize panneaux, mais le calcul du moment porte sur le poteau intermédiaire seul. **Rappel de cours.** Une force se décompose en projections signées. Son moment par rapport à un point dépend de la distance perpendiculaire entre ce point et sa droite d’action.

### Q4.1

> [!INDICATION]
> Délimiter le portique étudié. Combien de panneaux portent une charge de même direction sur ce seul portique ?

#### Solution

Le vent exerce sur chacun des treize panneaux une action de 1 kN perpendiculaire à sa face. Les panneaux ayant la même inclinaison, les forces sont parallèles et de même sens. Leurs intensités peuvent donc s’additionner directement.

$$
\begin{aligned}
F_p &= n F_a \\
F_p &= 13\times 1\ \mathrm{kN} \\
F_p &= \boxed{13\ \mathrm{kN}}.
\end{aligned}
$$

La charge de **13 kN** est celle du portique complet, avant répartition entre les poteaux.

### Q4.2

> [!INDICATION]
> Relire l’hypothèse de charge extrême sur le poteau intermédiaire avant de projeter la force.

> [!INDICATION]
> Observer le sens des flèches par rapport aux axes. L’angle de 45° est donné par rapport à l’horizontale.

#### Solution

Le portique comporte trois poteaux. Dans le cas extrême imposé, celui du milieu reprend la moitié de la charge.

$$
\begin{aligned}
F_{am} &= \frac{F_p}{2} \\
F_{am} &= 6{,}5\ \mathrm{kN}.
\end{aligned}
$$

Le triangle des forces a pour hypoténuse l’intensité $F_{am}$. Le côté adjacent à l’angle de 45° donne la composante horizontale. La composante verticale, portée par le côté opposé, est dirigée vers le bas.

$$
\begin{aligned}
F_t &= F_{am}\cos 45^\circ \\
F_t &\approx +4{,}60\ \mathrm{kN} \\
F_v &= -F_{am}\sin 45^\circ \\
F_v &\approx -4{,}60\ \mathrm{kN}.
\end{aligned}
$$

**La résultante vaut 6,5 kN et ses deux projections valent respectivement +4,60 kN et −4,60 kN.** Les valeurs absolues sont égales, car le triangle rectangle est isocèle.

> [!METHODE]
> Pour contrôler une décomposition, appliquer le théorème de Pythagore aux deux composantes. Ici, la racine carrée de la somme de leurs carrés doit redonner 6,5 kN à l’arrondi près.

### Q4.3

> [!INDICATION]
> Isoler mentalement la composante qui agit dans l’axe du poteau. Imaginer ensuite la flèche aérodynamique quand le vent change de face.

#### Solution

Avec un **vent de face**, la composante verticale est dirigée vers le sol. Le poteau travaille en compression et la charge tend à l’enfoncer.

Avec un **vent arrière**, l’effort reste perpendiculaire au panneau, mais change de sens. Sa composante verticale tire le poteau vers le haut. Le poteau travaille en traction et l’ancrage doit s’opposer à l’arrachement.

### Q4.4

> [!INDICATION]
> Repérer la droite d’action de la force horizontale. Mesurer sa distance perpendiculaire à E, puis chercher dans quel sens elle ferait tourner le poteau.

#### Solution

Une poussée vers la droite exercée au sommet $O$ ferait tourner le poteau autour de $E$ dans le sens des aiguilles d’une montre. Comme le sens positif indiqué sur le dessin est le sens trigonométrique, le moment est négatif.

Le bras de levier est la hauteur hors sol de 1,5 m. La partie enterrée se trouve sous le point de calcul.

$$
\begin{aligned}
M_E &= -F_t\,EO \\
M_E &\approx -4{,}60\times1{,}5\ \mathrm{kN\cdot m} \\
M_E &\approx \boxed{-6{,}9\ \mathrm{kN\cdot m}}.
\end{aligned}
$$

**Le moment de renversement a une valeur absolue de 6,9 kN·m.** Il sollicite le poteau en flexion au niveau du sol. La composante verticale agit sur une droite passant par $E$ et son bras de levier par rapport à ce point est nul.

> [!PIEGE]
> Utiliser la force perpendiculaire au poteau avec la hauteur hors sol. Appliquer la totalité de la force oblique à ce même bras de levier surestimerait le moment.

### Q4.5

> [!INDICATION]
> Rapprocher les deux effets de la charge verticale et l’effet du moment. Quelles réactions le sol peut-il exercer sur la partie enterrée ?

#### Solution

Un ancrage sur **1,5 m de profondeur** permet au sol de réagir tout le long de la partie enterrée. Les efforts verticaux repris par le sol s’opposent à la pénétration du poteau ou à son arrachement lorsque le vent change de sens.

Les pressions latérales du sol s’exercent à différentes profondeurs. Elles peuvent ainsi créer un moment résistant qui s’oppose au renversement calculé en Q4.4. **L’ancrage profond répond aux trois sollicitations.** La résistance du sol et les dimensions détaillées du profil seraient nécessaires pour vérifier par le calcul que 1,5 m suffit.

## Partie 5 — Comment mesurer la vitesse du vent pour piloter le tracker ?

**Seconde option de la partie commune.** La station météorologique transforme une vitesse de vent en tension, puis en un nombre transmis au contrôleur. **Rappel de cours.** La sensibilité d’un capteur mesure la variation de sa sortie par unité de la grandeur mesurée. Le pas d’un convertisseur sépare deux codes successifs.

### Q5.1

> [!INDICATION]
> Distinguer la vitesse de mise à l’horizontale de la vitesse maximale supportée par la structure. Regarder l’unité de l’axe horizontal du DR5.

#### Solution

La structure est dimensionnée pour 180 km/h, mais le seuil qui déclenche la mise à l’horizontale est 90 km/h. Sur le DR5, l’abscisse est en m/s. Pour convertir une vitesse de km/h en m/s, on multiplie par 1 000 puis on divise par 3 600.

$$
\begin{aligned}
v &= \frac{90\times1\,000}{3\,600}\ \mathrm{m/s} \\
v &= 25\ \mathrm{m/s}.
\end{aligned}
$$

Depuis l’abscisse 25, on trace une verticale jusqu’à la droite de l’anémomètre et une horizontale jusqu’à l’axe des tensions. La lecture donne **5 V**. C’est cohérent avec la proportionnalité du DR5 puisque 25 m/s représente la moitié des 50 m/s correspondant à 10 V.

### Q5.2

> [!INDICATION]
> Déterminer la valeur décimale du mot binaire dont tous les bits sont à 1. Compter les intervalles entre le premier code et le dernier.

#### Solution

Avec 8 bits, on peut former 256 mots. Le mot 0000 0000 représente le code 0 et le mot 1111 1111 représente le code 255. L’énoncé impose 0 V au premier et 10 V au dernier. Le pas en tension, aussi appelé quantum, se calcule donc sur l’écart entre les deux codes.

$$
\begin{aligned}
q &= \frac{U_{\max}-U_{\min}}{2^8-1} \\
q &= \frac{10}{255}\ \mathrm{V} \\
q &\approx \boxed{39{,}2\ \mathrm{mV}}.
\end{aligned}
$$

**Une augmentation d’une unité du code représente environ 39 mV.**

> [!PIEGE]
> Avec les codes 0, 1, 2 et 3, on compte quatre niveaux, mais seulement trois intervalles. Le même comptage s’applique aux deux tensions extrêmes imposées ici.

### Q5.3

> [!INDICATION]
> Exprimer la tolérance de vitesse et le pas de conversion dans une même unité.

> [!INDICATION]
> Utiliser la pente de la droite du DR5 pour convertir un écart de vitesse en écart de tension. Conserver la valeur exacte de la vitesse jusqu’au calcul final.

#### Solution

La droite relie le point d’origine au point donnant 10 V pour 50 m/s. La sensibilité est donc

$$
\begin{aligned}
s &= \frac{\Delta U_a}{\Delta v} \\
s &= 0{,}20\ \mathrm{V/(m/s)}.
\end{aligned}
$$

L’écart admissible d’un seul côté du seuil est de 3 km/h. En m/s, il vaut $3/3{,}6$, soit environ 0,833. Il correspond à la variation de tension suivante.

$$
\begin{aligned}
\Delta U_{\mathrm{tol}} &= s\,\Delta v_{\mathrm{tol}} \\
\Delta U_{\mathrm{tol}} &= 0{,}20\times\frac{3}{3{,}6}\ \mathrm{V} \\
\Delta U_{\mathrm{tol}} &\approx 166{,}7\ \mathrm{mV}.
\end{aligned}
$$

Un pas de 39,2 mV est plus de quatre fois plus petit que cette variation. Pour le vérifier directement en km/h, on convertit le quantum en vitesse.

$$
\begin{aligned}
\Delta v_{\mathrm{pas}} &= \frac{q}{s} \\
\Delta v_{\mathrm{pas}} &\approx 0{,}196\ \mathrm{m/s}.
\end{aligned}
$$

Ce pas vaut environ 0,71 km/h. **Le convertisseur est suffisamment fin pour l’exigence de ±3 km/h.** Ce calcul porte sur la numérisation. La précision propre de l’anémomètre interviendrait aussi dans une vérification de l’ensemble de la chaîne de mesure.

### Q5.4

> [!INDICATION]
> Dans le masque IPv4, compter les bits laissés à la partie hôte. Parmi les combinaisons possibles, réserver celles qui désignent le réseau et sa diffusion.

#### Solution

**Rappel de cours.** Une adresse IPv4 comporte quatre octets de huit bits. Un octet de masque égal à 255 contient huit bits à 1 et un octet égal à 0 contient huit bits à 0.

Le masque 255.255.255.0 fixe donc 24 bits de réseau et laisse 8 bits pour numéroter les hôtes. Le dernier octet peut prendre 256 valeurs. La valeur 0 désigne le réseau et la valeur 255 la diffusion.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^8-2 \\
N_{\text{hôtes}} &= \boxed{254}.
\end{aligned}
$$

Ce réseau offre **254 adresses d’hôtes**, avec un dernier octet compris entre 1 et 254.

### Q5.5

> [!INDICATION]
> Appliquer le même masque à chaque adresse IP avec un ET logique. Comparer les résultats de cette opération.

#### Solution

Un bit d’adresse est conservé lorsqu’on fait un ET avec 1. Il devient nul lorsqu’on fait un ET avec 0. Le masque conserve donc les trois premiers octets et met le quatrième à zéro, quelle que soit sa valeur initiale.

| Équipement | Adresse IPv4 | Adresse réseau |
|---|---|---|
| Station météo 1 | 192.168.200.201 | 192.168.200.0 |
| Contrôleur principal | 192.168.200.100 | 192.168.200.0 |

Les deux appareils ont des numéros d’hôte distincts dans **le même sous-réseau 192.168.200.0/24**. Ils peuvent échanger directement sur le réseau Ethernet local, sans routage vers le réseau étendu.

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

La partie 6 est obligatoire quel que soit le choix précédent. On suit d’abord le type de courant le long de la chaîne, puis on calcule la charge d’un onduleur en remontant au module élémentaire. **Rappel de cours.** En courant continu, la puissance électrique reçue par un dipôle est le produit de la tension à ses bornes par l’intensité qui le traverse.

### Q6.1

> [!INDICATION]
> Dans le DT2, suivre les liens issus de la centrale vers les trois types d’appareils du DR6. Lire les nombres placés aux extrémités de ces liens.

> [!INDICATION]
> Identifier à quel endroit le courant change de nature et à quel endroit la tension est élevée pour le réseau.

#### Solution

Le diagramme de définition des blocs indique combien d’exemplaires de chaque appareil équipent la centrale. La sortie électrique d’un groupe alimente l’entrée du groupe suivant. On reporte ces indications sur le DR6, où DC signifie courant continu et AC courant alternatif.

| Constituants | Nombre | Entrée | Sortie |
|---|---:|---|---|
| Modules photovoltaïques | 11 817 | Rayonnement solaire | DC |
| Onduleurs | 6 | DC | AC |
| Transformateurs | 3 | AC | AC |

**Le passage du continu à l’alternatif a lieu dans les six onduleurs.** La sortie triphasée des onduleurs alimente les trois transformateurs. Le DT2 indique 315 V côté basse tension et 15 kV côté haute tension. Les deux côtés d’un transformateur sont en alternatif.

### Q6.2

> [!INDICATION]
> Sur les deux vues du DT3, repérer les dimensions de la face qui reçoit le rayonnement. Convertir chacune des deux longueurs en mètres avant la multiplication.

#### Solution

La vue de face donne une longueur de **1 559 mm** et une largeur de **1 046 mm**. La cote de **46 mm** sur la vue de côté mesure l’épaisseur. La face exposée est rectangulaire, son aire est donc

$$
\begin{aligned}
S &= L\ell \\
S &= 1{,}559\times1{,}046\ \mathrm{m^2} \\
S &= 1{,}630714\ \mathrm{m^2}.
\end{aligned}
$$

**La surface vaut environ 1,63 m².** On peut garder le résultat complet en mémoire pour le calcul de puissance.

> [!METHODE]
> Une longueur en millimètres se divise par 1 000 pour obtenir des mètres. Une aire en millimètres carrés se divise par un million pour obtenir des mètres carrés.

### Q6.3

> [!INDICATION]
> La donnée en W/m² exprime la puissance incidente sur un mètre carré. Comment passer à la face entière ?

> [!INDICATION]
> Pour le rendement, identifier la puissance électrique utile et la puissance solaire reçue.

#### Solution

Chaque mètre carré reçoit une puissance de 1 000 W. Pour la surface $S$ calculée en Q6.2, on multiplie cette densité de puissance $G$ par l’aire. Le DT3 fournit la puissance électrique nominale de 320 W à 25 °C. Le rapport de cette puissance à la puissance incidente donne la part convertie en électricité.

$$
\begin{aligned}
P_{\mathrm{RP}} &= GS \\
P_{\mathrm{RP}} &= 1\,000\times1{,}630714\ \mathrm{W} \\
P_{\mathrm{RP}} &\approx 1\,631\ \mathrm{W} \\
\eta_{\mathrm{PV}} &= \frac{P_{\mathrm{nom}}}{P_{\mathrm{RP}}} \\
\eta_{\mathrm{PV}} &= \frac{320}{1\,630{,}714} \\
\eta_{\mathrm{PV}} &\approx 19{,}6\,\%.
\end{aligned}
$$

**Le module reçoit environ 1 631 W et délivre 320 W, soit un rendement de 19,6 %.** La valeur du rendement correspond à celle annoncée dans la fiche du module.

### Q6.4

> [!INDICATION]
> Suivre les fils à partir des bornes positives et négatives. Dans quelle figure le courant a-t-il plusieurs chemins possibles ?

#### Solution

Dans la **figure 1**, la borne négative du premier module rejoint la borne positive du second. Il n’existe qu’un chemin pour le courant. Les modules sont **en série** et les tensions s’ajoutent.

Dans la **figure 2**, les deux bornes positives sont reliées au même nœud, ainsi que les deux bornes négatives à un autre nœud. Les modules sont **en dérivation**, ou en parallèle. La tension est commune et les courants des branches s’ajoutent.

### Q6.5

> [!INDICATION]
> Remplacer d’abord les treize modules d’une chaîne par un générateur équivalent. Associer ensuite les neuf chaînes de la figure 3.

#### Solution

Au point de fonctionnement donné, chaque module fournit 5,86 A sous 54,7 V. Les treize modules en série voient passer les mêmes 5,86 A. La tension d’une chaîne est treize fois la tension d’un module.

On place ensuite neuf chaînes identiques en parallèle. La tension d’une chaîne se retrouve en sortie du bloc et les neuf courants se rejoignent.

$$
\begin{aligned}
U_{\mathrm{bloc}} &= 13\,U_{\mathrm{module}} \\
U_{\mathrm{bloc}} &= 13\times54{,}7\ \mathrm{V} \\
U_{\mathrm{bloc}} &= \boxed{711{,}1\ \mathrm{V}} \\
I_{\mathrm{bloc}} &= 9\,I_{\mathrm{module}} \\
I_{\mathrm{bloc}} &= 9\times5{,}86\ \mathrm{A} \\
I_{\mathrm{bloc}} &= \boxed{52{,}74\ \mathrm{A}}.
\end{aligned}
$$

> [!PIEGE]
> Le DT3 fournit aussi les valeurs en circuit ouvert et en court-circuit. Elles correspondent à deux situations différentes. Pour la puissance en fonctionnement normal, associer la tension et le courant du même point de fonctionnement.

### Q6.6

> [!INDICATION]
> Effectuer la division euclidienne du nombre de blocs par le nombre d’onduleurs. Comment répartir le reste en limitant l’écart de charge ?

#### Solution

Les 101 blocs doivent tous être raccordés. On commence par répartir le même nombre de blocs sur les six entrées.

$$
101=6\times16+5.
$$

Six groupes de seize utilisent 96 blocs. Il en reste cinq. En ajoutant un bloc à chacun des cinq premiers groupes, l’écart maximal entre groupes se limite à un seul bloc.

| Onduleur du DR7 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| **Nombre de blocs** | **17** | **17** | **17** | **17** | **17** | **16** |

Le total est bien de 101. Une répartition parfaitement égale est impossible puisque 101 n’est pas divisible par 6.

### Q6.7

> [!INDICATION]
> Retenir l’entrée qui reçoit le plus grand nombre de blocs. Observer sur le DR7 si ces blocs partagent les mêmes conducteurs de sortie.

> [!INDICATION]
> Calculer d’abord le courant total, puis la puissance continue à partir de la tension commune.

#### Solution

Un appareil choisi pour équiper indifféremment les six départs doit supporter la charge des cinq premiers. Les dix-sept blocs sont reliés en parallèle. Chacun débite 52,74 A, tandis que la tension reste celle d’un bloc.

$$
\begin{aligned}
I_{\max} &= 17\,I_{\mathrm{bloc}} \\
I_{\max} &= 17\times52{,}74\ \mathrm{A} \\
I_{\max} &= 896{,}58\ \mathrm{A} \\
P_{\text{entrée}} &= U_{\mathrm{bloc}}\,I_{\max} \\
P_{\text{entrée}} &= 711{,}1\times896{,}58\ \mathrm{W} \\
P_{\text{entrée}} &\approx 637{,}56\ \mathrm{kW}.
\end{aligned}
$$

**L’entrée doit accepter environ 897 A sous 711,1 V.** La puissance reçue atteint près de 638 kW. On choisit une puissance nominale admissible côté continu supérieure à cette valeur pour garder une marge.

> [!METHODE]
> Un contrôle d’ordre de grandeur consiste à compter les modules raccordés à une entrée. Dix-sept blocs de 117 modules représentent 1 989 modules. À 320 W par module, on trouve 636,48 kW. Le léger écart vient de l’emploi des valeurs arrondies de tension et de courant, dont le produit vaut un peu plus de 320 W.

## Partie A — Le système de suivi du soleil permet-il d’optimiser la production de la centrale ?

On étudie maintenant le bénéfice énergétique du mouvement des panneaux sur une année entière. **Rappel de cours.** Un gain absolu est une différence d’énergies. Un gain relatif rapporte cette différence à l’énergie du système de référence. Pour obtenir le gain net, il faut déduire l’énergie consommée pour déplacer les panneaux.

### QA.1

> [!INDICATION]
> Séparer la lecture des deux graphiques du DTS1. Repérer sur chacun les intervalles où la courbe du suivi sur un axe passe au-dessus de celle de la structure fixe.

#### Solution

Le graphique 2 compare les énergies mois par mois. En février, le suivi donne encore 73 kWh contre 78 kWh pour la structure fixe. En mars, la comparaison s’inverse, avec 118 kWh contre 110 kWh. L’avantage persiste en octobre et disparaît en novembre. La période favorable va donc **de mars à octobre inclus**.

Sur la journée ensoleillée de juin du graphique 1, le suivi est plus productif **entre 5 h et 20 h environ**. Les courbes sont presque confondues vers midi. L’écart est surtout marqué en matinée et en fin d’après-midi, lorsque les rayons arrivent obliquement sur la structure fixe.

### QA.2

> [!INDICATION]
> Compléter les trois cases mensuelles manquantes du DRS1 à l’aide du graphique 2. Faire une somme par structure, y compris pour les mois d’hiver.

> [!INDICATION]
> Après la soustraction, choisir comme dénominateur l’énergie que l’on aurait obtenue sans motorisation.

#### Solution

Le DRS1 ne porte que sur une partie de la centrale. La courbe fixe fournit les valeurs de mai et de juin. La courbe mobile fournit celle de juillet. On obtient le tableau suivant en kWh, les trois lectures à compléter étant en gras.

| Mois | Structure fixe | Suivi sur un axe |
|---|---:|---:|
| Janvier | 72 | 62 |
| Février | 78 | 73 |
| Mars | 110 | 118 |
| Avril | 128 | 146 |
| Mai | **138** | 168 |
| Juin | **142** | 190 |
| Juillet | 147 | **208** |
| Août | 142 | 184 |
| Septembre | 123 | 145 |
| Octobre | 102 | 108 |
| Novembre | 79 | 66 |
| Décembre | 69 | 58 |
| **Année** | **1 330** | **1 526** |

Le bilan annuel inclut les douze mois car il tient compte aussi des quatre mois où le suivi produit moins. La production de la structure fixe sert de référence.

$$
\begin{aligned}
G_{\mathrm{ap}} &= E_{\mathrm{suivi}}-E_{\mathrm{fixe}} \\
G_{\mathrm{ap}} &= (1\,526-1\,330)\ \mathrm{kWh} \\
G_{\mathrm{ap}} &= 196\ \mathrm{kWh} \\
g &= \frac{G_{\mathrm{ap}}}{E_{\mathrm{fixe}}} \\
g &= \frac{196}{1\,330} \\
g &\approx 14{,}74\,\%.
\end{aligned}
$$

**Les panneaux mobiles produisent 196 kWh de plus par an sur la portion étudiée**, soit un avantage d’environ 14,7 %. Ce résultat est cohérent avec les 15 % annoncés en début d’étude.

> [!METHODE]
> Un contrôle indépendant consiste à faire le bilan des écarts mensuels. De mars à octobre, les gains totalisent 235 kWh. Les quatre autres mois font perdre 39 kWh. La différence redonne le gain annuel.

### QA.3

> [!INDICATION]
> Pour passer de la portion étudiée à la centrale entière, déterminer laquelle des deux grandeurs précédentes est transposable à une installation de taille différente.

#### Solution

On suppose que le gain relatif mesuré sur une partie de la centrale s’applique à l’ensemble. Les 4 970 MWh correspondent à la production annuelle qui serait obtenue avec des panneaux fixes. On leur applique le gain relatif de la QA.2, calculé en divisant les 196 kWh gagnés par les 1 330 kWh de la structure fixe.

$$
\begin{aligned}
E_g &= E_{\mathrm{fixe,centrale}}\,g \\
E_g &= 4\,970\times\frac{196}{1\,330}\ \mathrm{MWh} \\
E_g &\approx \boxed{732{,}42\ \mathrm{MWh}}.
\end{aligned}
$$

**Le gain brut de l’installation est voisin de 732 MWh sur un an.** Il faut encore tenir compte de la consommation des moteurs pour connaître le gain utile.

> [!PIEGE]
> Les 196 kWh concernent seulement la portion étudiée. Utiliser le rapport des énergies évite de confondre les deux échelles et de répercuter un arrondi du pourcentage sur toute la centrale.

### QA.4

> [!INDICATION]
> Quelle durée quotidienne de fonctionnement correspond à l’aller-retour complet ? Exprimer cette durée dans l’unité de temps utilisée pour les Wh.

> [!INDICATION]
> Calculer l’énergie d’un seul moteur sur un jour avant de passer à toutes les machines et à l’année.

#### Solution

À puissance constante, l’énergie est le produit de la puissance par la durée. Pour obtenir des Wh à partir de watts, on exprime le temps en heures. Deux minutes représentent $2/60$ d’heure. Cette durée comprend déjà le retour à la position initiale.

Un seul moteur consomme donc chaque jour

$$
\begin{aligned}
E_{\mathrm{1\,moteur,jour}} &= P_{\mathrm{unitaire}}\,t_{\mathrm{jour}} \\
E_{\mathrm{1\,moteur,jour}} &= 4\,680\times\frac{2}{60}\ \mathrm{Wh} \\
E_{\mathrm{1\,moteur,jour}} &= 156\ \mathrm{Wh}.
\end{aligned}
$$

Pour les 101 motoréducteurs et pour 365 jours, il vient

$$
\begin{aligned}
E_{\mathrm{acm}} &= N\,P_{\mathrm{unitaire}}\,t_{\mathrm{jour}}\,n_{\mathrm{jours}} \\
E_{\mathrm{acm}} &= 101\times4\,680\times\frac{2}{60}\times365\ \mathrm{Wh} \\
E_{\mathrm{acm}} &= 5\,750\,940\ \mathrm{Wh} \\
E_{\mathrm{acm}} &\approx \boxed{5{,}75\ \mathrm{MWh}}.
\end{aligned}
$$

Les **5,75 MWh consommés sur l’année** correspondent à 5 750,94 kWh. Cette conversion permet de les comparer directement au gain exprimé en MWh.

### QA.5

> [!INDICATION]
> Distinguer l’énergie produite en plus grâce au mouvement, l’énergie dépensée pour ce mouvement et la production totale après déduction des auxiliaires.

#### Solution

La situation de référence est la centrale fixe. Le déplacement améliore la production de 732,42 MWh environ, mais prélève 5,75 MWh pour l’entraînement. Le bilan sur la même année donne

$$
\begin{aligned}
G_{\mathrm{net}} &= E_g-E_{\mathrm{acm}} \\
G_{\mathrm{net}} &\approx 726{,}67\ \mathrm{MWh} \\
E_{\mathrm{net}} &= E_{\mathrm{fixe,centrale}}+G_{\mathrm{net}} \\
E_{\mathrm{net}} &\approx 5\,696{,}67\ \mathrm{MWh}.
\end{aligned}
$$

Pour exprimer le bénéfice net en pourcentage, on conserve la référence de 4 970 MWh.

$$
\begin{aligned}
g_{\mathrm{net}} &= \frac{G_{\mathrm{net}}}{E_{\mathrm{fixe,centrale}}} \\
g_{\mathrm{net}} &\approx \frac{726{,}67}{4\,970} \\
g_{\mathrm{net}} &\approx 14{,}6\,\%.
\end{aligned}
$$

**Le suivi est avantageux.** Les moteurs absorbent moins de 1 % du supplément brut et l’installation gagne environ **727 MWh nets par an**. Les 5 697 MWh obtenus, à l’unité près, concordent avec les 5 700 MWh annoncés dans la présentation.

## Partie B — Comment optimiser la puissance fournie par les panneaux photovoltaïques ?

Les panneaux ont maintenant une orientation donnée. Le réglage étudié porte sur la tension à leurs bornes. **Rappel de cours.** Pour chaque éclairement, le courant dépend de la tension. Le produit $P=UI$ passe par un maximum. La commande MPPT recherche le point de puissance maximale lorsque l’éclairement évolue.

### QB.1

> [!INDICATION]
> Sur le DTS2, repérer les courbes de puissance en distinguant les deux axes verticaux. Quelle abscisse doit rester commune aux cinq lectures ?

#### Solution

Avec l’onduleur classique, la tension est imposée à **48 V**. Sur le DTS2, on trace la verticale correspondante et on repère ses intersections avec les cinq courbes de puissance. Pour chaque intersection, on rejoint horizontalement l’axe gradué en watts, à droite.

Par exemple, sur la courbe à 800 W/m², l’intersection est un peu au-dessous de la graduation 250 W. La lecture du graphique annoté est d’environ 235 W. La première ligne du DRS2 est donc

| Éclairement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| **Puissance à 48 V (W)** | **58** | **110** | **170** | **235** | **300** |

> [!PIEGE]
> La graduation de gauche est en ampères. Si l’on lit un courant sur une courbe d’intensité, il faut ensuite le multiplier par la tension. Les courbes de puissance donnent directement les watts.

### QB.2

> [!INDICATION]
> Quelle caractéristique géométrique d’une courbe de puissance donne la meilleure valeur possible pour un éclairement fixé ?

#### Solution

Le contrôleur MPPT peut ajuster la tension. Sur chaque courbe de puissance, on repère le point le plus haut et on lit son ordonnée sur l’axe des watts. À 800 W/m², le sommet fournit environ 260 W, soit 25 W de plus qu’à 48 V.

| Éclairement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| **Puissance maximale (W)** | **65** | **116** | **188** | **260** | **330** |

La puissance maximale doit être au moins égale à la puissance disponible à la tension fixe. Les cinq couples de valeurs vérifient cette condition.

> [!METHODE]
> La partie B demande des lectures sur le DTS2. Pour 1 000 W/m², son sommet se lit vers 330 W. Les 320 W de la Q6.3 sont la puissance nominale indiquée par le DT3 pour le calcul du rendement.

### QB.3

> [!INDICATION]
> Chaque colonne du DRS2 représente un palier de puissance constante. Quelle opération transforme la hauteur d’un palier en énergie fournie pendant ce palier ?

#### Solution

**Rappel de cours.** Sur un graphique de puissance en fonction du temps, l’aire d’un palier rectangulaire représente l’énergie fournie. Ici, toutes les largeurs valent deux heures. Avec la tension constante, on reprend la ligne de la QB.1.

$$
\begin{aligned}
E_{\mathrm{C}} &= P_{\mathrm{C}}\,\Delta t \\
E_{\mathrm{C}}(200) &= 58\times2\ \mathrm{Wh} \\
E_{\mathrm{C}}(200) &= 116\ \mathrm{Wh}.
\end{aligned}
$$

On effectue le même produit pour les quatre autres colonnes.

| Éclairement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| **Énergie à 48 V (Wh)** | **116** | **220** | **340** | **470** | **600** |

### QB.4

> [!INDICATION]
> Conserver les mêmes durées pour comparer les deux onduleurs. Choisir la ligne de puissances correspondant à la commande étudiée.

#### Solution

La tension varie d’un palier à l’autre de manière à maximiser la puissance. On utilise donc les sommets lus en QB.2, avec une durée de deux heures à chaque fois. Pour le palier à 800 W/m², par exemple,

$$
\begin{aligned}
E_{\mathrm{MPPT}} &= P_{\max}\,\Delta t \\
E_{\mathrm{MPPT}}(800) &= 260\times2\ \mathrm{Wh} \\
E_{\mathrm{MPPT}}(800) &= 520\ \mathrm{Wh}.
\end{aligned}
$$

La dernière ligne du DRS2 donne ainsi

| Éclairement (W/m²) | 200 | 400 | 600 | 800 | 1 000 |
|---|---:|---:|---:|---:|---:|
| **Énergie avec MPPT (Wh)** | **130** | **232** | **376** | **520** | **660** |

### QB.5

> [!INDICATION]
> Les cinq paliers se succèdent au cours de la même journée. Reprendre les deux lignes déjà exprimées en Wh et les traiter séparément.

#### Solution

On totalise les énergies de chacun des cinq intervalles. Les durées sont déjà incluses dans les valeurs de chaque ligne du DRS2.

$$
\begin{aligned}
E_{\mathrm{TC}} &= (116+220+340+470+600)\ \mathrm{Wh} \\
E_{\mathrm{TC}} &= \boxed{1\,746\ \mathrm{Wh}} \\
E_{\mathrm{TMPPT}} &= (130+232+376+520+660)\ \mathrm{Wh} \\
E_{\mathrm{TMPPT}} &= \boxed{1\,918\ \mathrm{Wh}}.
\end{aligned}
$$

**Sur dix heures, un panneau produit 1,746 kWh à tension fixe et 1,918 kWh avec le MPPT.** Le calcul porte sur un panneau et sur le profil d’éclairement donné.

### QB.6

> [!INDICATION]
> Calculer le supplément d’énergie obtenu puis le rapporter au mode de fonctionnement que l’on cherche à améliorer.

#### Solution

Pour gagner de l’énergie à éclairement donné, le contrôleur déplace le point de fonctionnement du panneau. Le supplément total vaut 172 Wh. On le rapporte aux 1 746 Wh qui auraient été fournis sans cette recherche du maximum.

$$
\begin{aligned}
g_{\mathrm{MPPT}} &= \frac{E_{\mathrm{TMPPT}}-E_{\mathrm{TC}}}{E_{\mathrm{TC}}} \\
g_{\mathrm{MPPT}} &= \frac{1\,918-1\,746}{1\,746} \\
g_{\mathrm{MPPT}} &\approx \boxed{9{,}85\,\%}.
\end{aligned}
$$

**Sur la journée simulée, la commande MPPT augmente l’énergie fournie d’environ 10 %.** Les gains élémentaires dépendent de l’éclairement. Par exemple, à 1 000 W/m², l’écart de 30 W maintenu pendant deux heures représente à lui seul 60 Wh.

> [!PIEGE]
> Le gain du suivi mécanique en partie A est annuel et se mesure par rapport à une structure fixe. Le gain du MPPT se mesure ici sur dix heures par rapport à une tension de 48 V. Les deux pourcentages ne s’additionnent pas.

## Partie C — Quelle est l’influence de la température sur le fonctionnement de l’onduleur ?

La tension du champ photovoltaïque varie avec la température. **Rappel de cours.** Pour une caractéristique monotone sur un intervalle, les valeurs extrêmes sont atteintes aux bornes de cet intervalle. Il suffit alors de contrôler ces deux valeurs pour établir la compatibilité sur tout l’intervalle.

### QC.1

> [!INDICATION]
> Dans le bloc « Onduleur » du DTS3, distinguer le côté raccordé aux modules de celui qui alimente les transformateurs.

#### Solution

Les modules fournissent du courant continu. Il faut donc relever la ligne relative à l’entrée DC. La ligne qui mentionne une tension triphasée décrit la sortie de l’onduleur.

**La plage de tension continue admissible en entrée va de 500 V à 820 V.** Par exemple, les 711,1 V calculés en Q6.5 se situent dans cette plage au point de fonctionnement nominal.

### QC.2

> [!INDICATION]
> Reporter les deux températures limites du site sur l’axe horizontal du DTS4. Pour chaque abscisse, monter jusqu’à la droite puis lire la tension en ordonnée.

#### Solution

La droite du DTS4 descend de gauche à droite. La température la plus basse donne donc la tension la plus élevée. La lecture graphique conduit aux valeurs suivantes.

| Température | Tension à l’entrée de l’onduleur |
|---|---:|
| −20 °C | **environ 820 V** |
| +70 °C | **environ 600 V** |

**La tension diminue d’environ 220 V** entre les deux températures extrêmes du site.

### QC.3

> [!INDICATION]
> Comparer le maximum de la tension fournie au seuil haut de l’onduleur et le minimum au seuil bas. La courbe pourrait-elle sortir de l’intervalle entre ces deux points ?

#### Solution

À chaud, la tension de 600 V reste supérieure de 100 V à la limite basse de 500 V. À froid, la tension lue de 820 V atteint la limite haute admissible. La caractéristique étant décroissante, toutes les valeurs intermédiaires sont comprises entre 600 et 820 V.

**L’installation peut donc fonctionner sur toute la plage de −20 °C à 70 °C d’après le DTS4.** À la précision de lecture du graphique, la marge est nulle à −20 °C.

> [!METHODE]
> Une valeur égale à une borne admise respecte la condition. Préciser la marge à cette borne permet de distinguer la compatibilité sur le graphique d’une garantie en présence d’incertitudes.

## Partie D — Quelle est l’influence des différents rendements des constituants sur le rendement global de la centrale ?

Le dernier bilan va du rayonnement incident à la puissance électrique livrée au réseau. **Rappel de cours.** Une perte indiquée en kW se retranche de la puissance d’entrée. Un rendement est un rapport de puissances, sans unité. Pour passer d’un étage au suivant, on multiplie la puissance reçue par cet étage par son rendement.

### QD.1

> [!INDICATION]
> Sur le DRS3, suivre les flèches dans le sens du transfert d’énergie. Identifier la puissance disponible immédiatement avant les liaisons.

> [!INDICATION]
> Vérifier si la perte Joule annoncée concerne une zone ou l’ensemble des câbles. Pour chaque conversion, utiliser comme entrée la sortie de l’étage précédent.

#### Solution

La puissance de 19 270 kW arrive sous forme de rayonnement sur les modules. Les panneaux en convertissent 3 781,44 kW en électricité. C’est cette deuxième puissance qui entre dans les câbles.

**Liaisons.** Les 38 kW de pertes Joule concernent l’ensemble des neuf zones. On les déduit une seule fois.

$$
\begin{aligned}
P_L &= P_{\mathrm{PV}}-P_J \\
P_L &= (3\,781{,}44-38)\ \mathrm{kW} \\
P_L &= 3\,743{,}44\ \mathrm{kW}.
\end{aligned}
$$

**Onduleurs.** Ils restituent en alternatif 98 % de la puissance électrique qu’ils reçoivent.

$$
\begin{aligned}
P_{\mathrm{OND}} &= \eta_{\mathrm{OND}}\,P_L \\
P_{\mathrm{OND}} &= 0{,}98\times3\,743{,}44\ \mathrm{kW} \\
P_{\mathrm{OND}} &= 3\,668{,}5712\ \mathrm{kW}.
\end{aligned}
$$

**Postes de transformation.** Leur rendement de 96 % s’applique à la sortie des onduleurs.

$$
\begin{aligned}
P_S &= \eta_{\mathrm{PT}}\,P_{\mathrm{OND}} \\
P_S &= 0{,}96\times3\,668{,}5712\ \mathrm{kW} \\
P_S &\approx 3\,521{,}83\ \mathrm{kW}.
\end{aligned}
$$

Les trois cases du DRS3 se remplissent dans l’ordre du transfert.

| Grandeur | Emplacement | Puissance (kW) |
|---|---|---:|
| $P_L$ | Après les câbles | **3 743,44** |
| $P_{\mathrm{OND}}$ | Après les onduleurs | **3 668,57** |
| $P_S$ | Après les transformateurs | **3 521,83** |

> [!METHODE]
> Contrôler le bilan en remontant les pertes. Les onduleurs perdent environ 74,87 kW et les transformateurs environ 146,74 kW. Avec les 38 kW des câbles, on retrouve 259,61 kW, soit l’écart entre la puissance des panneaux et celle livrée au réseau.

### QD.2

> [!INDICATION]
> Pour le rendement de toute la centrale, repérer le premier et le dernier flux du diagramme. Pour comparer les constituants, recommencer le calcul sur les seules bornes de chaque groupe.

#### Solution

L’entrée de la centrale est le rayonnement solaire. Sa sortie utile est la puissance électrique qui quitte les postes de transformation. On exprime les deux puissances dans la même unité.

$$
\begin{aligned}
\eta_G &= \frac{P_S}{P_E} \\
\eta_G &\approx \frac{3\,521{,}83}{19\,270} \\
\eta_G &\approx \boxed{18{,}3\,\%}.
\end{aligned}
$$

Dans ce rapport, on obtient d’abord un nombre voisin de 0,183. L’écriture en pourcentage donne bien **18,3 %**. Pour identifier le groupe le moins efficace, on rapporte ensuite chaque puissance de sortie à la puissance reçue par ce même groupe.

| Groupe | Calcul du rendement | Valeur approchée |
|---|---|---:|
| Panneaux | $3\,781{,}44/19\,270$ | **19,6 %** |
| Liaisons | $3\,743{,}44/3\,781{,}44$ | 99,0 % |
| Onduleurs | $3\,668{,}57/3\,743{,}44$ | 98 % |
| Transformateurs | $3\,521{,}83/3\,668{,}57$ | 96 % |

**Les panneaux ont le rendement le plus faible.** Ils ne convertissent en électricité qu’environ un cinquième du rayonnement reçu. La puissance disponible diminue encore légèrement lors des transferts et conversions électriques.

> [!METHODE]
> Les rendements des groupes en série se multiplient. Dans le produit des quatre rapports du tableau, chaque puissance intermédiaire apparaît une fois au numérateur et une fois au dénominateur. Il reste exactement le rapport de la sortie finale à l’entrée solaire.

## Bilan

**Trois contrôles permettent de relire une copie sur cette centrale.**

- **Vérifier le périmètre du calcul.** Un bloc compte 117 panneaux, un onduleur reçoit jusqu’à 17 blocs et la centrale en comporte 101. Le produit de 11 817 modules par 320 W redonne bien les 3 781,44 kW du DRS3.
- **Vérifier la grandeur demandée.** Sur le DR2, la fraction éclairée se mesure le long du panneau. Sur le DTS2, une puissance se lit en watts à droite. L’énergie en Wh s’obtient ensuite en tenant compte de la durée de chaque palier.
- **Nommer la référence d’un pourcentage.** Le suivi mécanique apporte 14,6 % de gain net annuel par rapport à la centrale fixe. Le MPPT apporte 9,85 % sur la journée étudiée par rapport au fonctionnement à 48 V. Le rendement global de 18,3 % compare la puissance électrique livrée à la puissance solaire reçue.

Pour reprendre les points les plus délicats, on peut refaire les deux constructions du rayon limite en échangeant l’inconnue et la donnée, puis reconstituer la chaîne de puissance à partir des seules pertes et des rendements. Ces deux démarches se transposent à d’autres installations solaires.
