# Bac technologique STI2D — 2I2D ITEC — Centrale photovoltaïque, Mayotte 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/82b7e217e5fdebe54ef881d6e41ed3d034569559#diff-7dc6cc1e2dc8a82d34cec85a6a106b4f078e4737e90441de227ee4b0356ac28b) |

## Présentation du sujet

À Porette de Nérone, en Corse, une même commande oriente neuf lignes de panneaux. Comment capter le plus de lumière possible tout en protégeant l’installation du vent ? L’épreuve de **4 h** suit ce problème depuis le choix du terrain jusqu’au choix du métal des poteaux. La calculatrice est autorisée dans les conditions indiquées en première page du sujet.

- **Partie commune, 2 h 30 pour 12 points.** Les parties 1 à 3 portent sur le bilan énergétique et financier, les ombres et l’implantation. Choisir ensuite **soit la partie 4** sur les efforts et les moments, **soit la partie 5** sur la mesure du vent et l’adressage. La partie 6, obligatoire, traite du raccordement électrique.
- **Enseignement spécifique ITEC, 1 h 30 pour 8 points.** Les parties A, B et C sont toutes à traiter. On dimensionne la motorisation, on vérifie les poteaux par simulation, puis on justifie le choix d’un acier protégé contre la corrosion.

Ce guide couvre les **53 questions**, y compris les deux options. En épreuve, il en reste 48 après le choix. Commencer par repérer les documents réponses à rendre. Les conversions de Q1.2 à Q1.4 et les dénombrements de Q3.1 et Q3.2 permettent d’avancer vite. Garder du temps pour les tracés de DR2 et DR3 et le placement des forces sur DRS1.

La principale difficulté de calcul est de savoir si une valeur s’applique à un panneau, à une ligne ou à tout un bloc. Dans la partie spécifique, on peut réserver environ 55 minutes à A, 20 minutes à B et 15 minutes à C, relecture comprise.

## Partie 1 — Pourquoi implanter la centrale à Porette de Nérone ?

**Rappel de cours.** Une puissance exprime un débit d’énergie. Une production annuelle se mesure, par exemple, en MWh sur un an. Pour comparer deux filières, il faut choisir la même durée, la même surface et une unité commune. Pour calculer une recette, l’unité d’énergie doit correspondre à celle du tarif de rachat.

### Q1.1

> [!INDICATION]
> Chercher un argument sur la ressource solaire, un sur le raccordement et un sur l’usage du terrain.

#### Solution

Trois caractéristiques du site justifient son choix d’après la mise en situation et le DT1.

- Le **fort ensoleillement** du climat méditerranéen favorise la production photovoltaïque.
- La **proximité d’un poste source**, à moins de 5 km, facilite le raccordement au réseau qui dessert Aléria.
- Le **maintien du pâturage** entre et sous les panneaux préserve un usage agricole des terres.

La carte d’ensoleillement classe la Corse dans la tranche de 1 200 à 1 400 kWh par kW-crête et par an. Le développement du solaire contribue à l’objectif de 40 % d’électricité renouvelable en 2030 cité dans le sujet. Les trois caractéristiques ci-dessus expliquent plus précisément le choix de cette parcelle.

### Q1.2

> [!INDICATION]
> Combien de fois la production annuelle contient-elle l’énergie correspondant à une tep ?

#### Solution

La **tonne équivalent pétrole** (tep) permet de comparer les énergies fournies par des sources différentes. Une tep représente 11,63 MWh. Pour la production annuelle annoncée dans la présentation,

$$
\begin{aligned}
E_{\mathrm{PV}} &= \frac{E_{\mathrm{MWh}}}{11{,}63}\\
&= \frac{5\,700}{11{,}63}\\
&\approx \boxed{490\ \mathrm{tep/an}}.
\end{aligned}
$$

> [!METHODE]
> Pour choisir le sens de la conversion, écrire le facteur sous la forme $1\ \mathrm{tep}/(11{,}63\ \mathrm{MWh})$. Dans le produit, les MWh se simplifient.

### Q1.3

> [!INDICATION]
> Repérer la génération de biocarburants demandée et la surface à laquelle appliquer la productivité.

#### Solution

En affectant les 7,8 ha aux biocarburants de deuxième génération, on obtient au maximum, pour une productivité annuelle $p$ de 7,5 tep par hectare,

$$
\begin{aligned}
E_{\mathrm{bio,max}} &= S\,p\\
&= 7{,}8\times 7{,}5\\
&= \boxed{58{,}5\ \mathrm{tep/an}}.
\end{aligned}
$$

Les 2,58 tep par hectare et par an concernent l’éthanol de première génération. Sur la même parcelle, le rapport des deux productions étudiées vaut environ $490/58{,}5$, soit **8,4** en faveur du photovoltaïque. Ce rapport compare les contenus énergétiques annuels.

### Q1.4

> [!INDICATION]
> Ramener production et consommation dans la même unité. Préciser la durée sur laquelle la comparaison est valable.

#### Solution

Une production de 5 700 MWh représente 5 700 000 kWh sur un an. Avec une consommation moyenne de 2 300 kWh par personne et par an,

$$
\begin{aligned}
N &= \frac{E_{\mathrm{annuelle}}}{e_{\mathrm{habitant}}}\\
&= \frac{5\,700\,000}{2\,300}\\
&\approx \boxed{2\,478\ \text{habitants}}.
\end{aligned}
$$

**La production couvre en bilan annuel les besoins moyens des 1 957 habitants d’Aléria.** Le surplus équivaut à la consommation annuelle d’environ 521 personnes.

On peut contrôler le sens de la conclusion en calculant directement la consommation des habitants.

$$
\begin{aligned}
E_{\text{Aléria}} &= N_{\text{Aléria}}\,e_{\mathrm{habitant}}\\
&= 1\,957\times 2\,300\\
&= 4\,501\,100\ \mathrm{kWh/an}.
\end{aligned}
$$

> [!PIEGE]
> L’énergie produite dans l’année peut dépasser la consommation annuelle alors que la centrale ne produit rien la nuit. Le réseau permet d’échanger de l’énergie à des heures différentes.

### Q1.5

> [!INDICATION]
> Séparer les montants réglés une seule fois des flux qui se répètent chaque année.

> [!INDICATION]
> Relire le paragraphe sur le contrat EDF. Quelle production moyenne y est donnée et à quelle unité d’énergie le tarif s’applique-t-il ?

#### Solution

Le DR1 distingue les trois dépenses initiales des deux charges annuelles. L’investissement initial $I_0$ vaut, en euros,

$$
\begin{aligned}
I_0 &= I_{\mathrm{construction}}+I_{\mathrm{compensation}}+I_{\mathrm{ligne}}\\
&= 11\,800\,000+110\,000+390\,000\\
&= \boxed{12\,300\,000\ \text{euros}}.
\end{aligned}
$$

Pour le rachat par EDF, la moyenne précisée dans l’énoncé financier est de 5 680 MWh par an. Avec un tarif $p$ de 0,15 € par kWh,

$$
\begin{aligned}
R_{\mathrm{an}} &= E_{\mathrm{an}}\,p\\
&= 5\,680\,000\times 0{,}15\\
&= 852\,000\ \text{euros}.
\end{aligned}
$$

Chaque montant annuel est multiplié par 20. Le **DR1** complété en euros donne les valeurs suivantes.

```text
Investissement initial  Montant (€)
----------------------  -----------
Construction             11 800 000
Compensation                110 000
Enfouissement (5 km)        390 000
Total investi            12 300 000

Exploitation (€)         Par an  Sur 20 ans
----------------------  -------  ----------
Taxe locale             106 500   2 130 000
Maintenance              83 500   1 670 000
Total des dépenses      190 000   3 800 000
Recettes du rachat EDF  852 000  17 040 000
```

Avec la production arrondie de **5 700 MWh** retenue dans le DR1 corrigé, les recettes s’élèvent à **855 000 € par an**, soit **17 100 000 € en vingt ans**. Les dépenses sont inchangées.

**Vérification des dépenses.** Les deux charges récurrentes peuvent être additionnées avant de passer à vingt ans.

$$
\begin{aligned}
D_{\mathrm{an}} &= T_{\mathrm{locale}}+M_{\mathrm{an}}\\
&= 106\,500+83\,500\\
&= 190\,000\ \text{euros}.
\end{aligned}
$$

On retrouve 3 800 000 € pour vingt ans. La seule maintenance représente vingt versements de 83 500 €, soit 1 670 000 €.

> [!PIEGE]
> L’écart entre les deux productions annuelles est de 20 MWh. Au tarif du sujet, ces 20 000 kWh représentent 3 000 € par an. Garder la même hypothèse jusqu’au calcul du gain.

### Q1.6

> [!INDICATION]
> À la fin de la vingtième année, quels coûts les recettes ont-elles dû couvrir pour que le projet dégage un gain ?

#### Solution

Le coût cumulé sur vingt ans comprend l’investissement et les frais d’exploitation.

$$
\begin{aligned}
D_{\mathrm{total}} &= I_0+20D_{\mathrm{an}}\\
&= 12\,300\,000+3\,800\,000\\
&= 16\,100\,000\ \text{euros}.
\end{aligned}
$$

$$
\begin{aligned}
G_{20} &= 20R_{\mathrm{an}}-D_{\mathrm{total}}\\
&= 17\,040\,000-16\,100\,000\\
&= \boxed{940\,000\ \text{euros}}.
\end{aligned}
$$

Avec 5 700 MWh par an, le même calcul donne **1 000 000 € de gain**. **La centrale est rentable dans les deux hypothèses**, pour les seuls postes du DR1 et sans actualisation.

Le contrat assure le rachat pendant au moins vingt ans. Avec la moyenne de 5 680 MWh, l’excédent annuel après taxe et maintenance est de 662 000 €. Le temps de retour simple vaut alors

$$
\begin{aligned}
t_{\mathrm{retour}} &= \frac{I_0}{R_{\mathrm{an}}-D_{\mathrm{an}}}\\
&= \frac{12\,300\,000}{662\,000}\\
&\approx 18{,}6\ \mathrm{ans}.
\end{aligned}
$$

L’investissement est donc récupéré au cours de la **dix-neuvième année**, avant la fin de la période garantie.

## Partie 2 — Comment optimiser la position des panneaux photovoltaïques ?

**Rappel de cours.** Le suivi solaire (*tracking*) vise à placer la face du panneau perpendiculairement aux rayons incidents, dans les limites de rotation du mécanisme. Quand le Soleil est bas, une rangée peut masquer la suivante. Le *backtracking* réduit alors l’inclinaison pour éviter l’ombre portée. On cherche la position limite qui dégage toute la rangée voisine.

### Q2.1

> [!INDICATION]
> Repérer l’est sur le dessin. Quel bord du premier panneau délimite la partie qui reçoit encore un rayon direct ?

#### Solution

Sur le **DR2**, le Soleil à 9 h est à droite, côté est. Tracer la demi-droite issue du repère **9 h**, passant par le bord supérieur **A du panneau 1**, puis la prolonger vers la gauche et vers le bas. On note $I$ son intersection avec le panneau 2.

Les repères horaires sont des points du dessin. La règle doit passer exactement par le repère choisi et par A. Le point $I$ se situe sur la face inclinée du panneau 2, un peu au-dessus de son milieu.

### Q2.2

> [!INDICATION]
> À partir des deux extrémités du panneau 2, regarder vers le repère de 9 h. Pour laquelle le panneau 1 fait-il écran ?

> [!INDICATION]
> Mesurer sur le dessin deux longueurs de même direction. Le facteur d’échelle s’élimine dans leur quotient.

#### Solution

Notons $H$ le bord haut du panneau 2 et $B$ son bord bas. Hachurer **la partie comprise entre $I$ et $B$**, du côté du panneau 1. La partie $HI$ reste éclairée. La largeur de la rangée étant constante, la fraction éclairée se mesure le long du panneau incliné sur le DR2.

$$
\begin{aligned}
\frac{S_{\text{éclairée}}}{S_{\mathrm{totale}}} &= \frac{HI}{HB}\\
&\approx \boxed{40\,\%}.
\end{aligned}
$$

**Environ 60 % de la surface est à l’ombre** à 9 h. Cette occultation réduit la production du panneau 2.

Voici la coupe du panneau 2 ramenée à l’horizontale pour comparer les longueurs, du bord haut à gauche au bord bas à droite.

```text
H               I                       B
+---------------+-----------------------+
    Éclairé         Ombre du panneau 1
```

En divisant mentalement la longueur inclinée en dix parts, l’intersection se trouve à peu près à la quatrième en partant du haut.

> [!PIEGE]
> Le pourcentage demandé porte sur la surface qui reçoit le soleil direct. Le lien entre zone ombrée et perte de puissance dépend aussi du câblage des cellules. On ne peut pas déduire de ce seul dessin le pourcentage de puissance perdue.

### Q2.3

> [!INDICATION]
> Faire glisser mentalement la limite de l’ombre jusqu’à ce que tout le panneau 2 soit éclairé. Par quels deux points doit passer le rayon limite ?

#### Solution

Pour une inclinaison de 45°, le dernier point à sortir de l’ombre est le bord inférieur $B$ du panneau 2. La droite passant par $B$ et A, prolongée vers l’est, rencontre la trajectoire solaire au repère **10 h**. C’est l’heure de disparition de l’ombre.

Le dessin fournit un contrôle. Si l’on joint A au repère de 11 h, le prolongement du rayon vers l’ouest passe sous le bord inférieur du panneau 2. Le premier panneau ne masque alors plus le second.

### Q2.4

> [!INDICATION]
> Quand l’inclinaison change, le point le plus haut de la première rangée se déplace lui aussi.

> [!INDICATION]
> Tester les positions en pointillés par paires et chercher la plus inclinée qui laisse passer le rayon jusqu’au bord inférieur de la seconde rangée.

#### Solution

Sur le **DR3**, choisir la même orientation pour les deux panneaux. Depuis le point 9 h, faire passer le rayon par le bord haut du panneau 1 dans chaque position envisagée. À la limite de l’ombrage, ce rayon effleure le bord bas du panneau 2. La position en pointillés correspondante donne

$$\boxed{\alpha\approx -20^\circ}$$

À 9 h, redresser les panneaux vers l’horizontale abaisse le bord haut du premier et relève le bord bas du second. Les deux déplacements contribuent à réduire l’ombre.

> [!METHODE]
> Reporter le signe de l’angle avec la convention du DR3. Une même inclinaison en valeur absolue peut correspondre à deux orientations opposées du mécanisme.

### Q2.5

> [!INDICATION]
> Utiliser l’heure limite de Q2.3 pour distinguer les deux modes du matin. Repérer l’heure du Soleil le plus haut sur l’arc.

#### Solution

Le matin, pendant la production, le système fonctionne en **backtracking avant 10 h**, puis en **tracking à partir de 10 h**. Sur une journée symétrique autour de 14 h, le suivi solaire s’étend de **10 h à 18 h**. Le backtracking reprend après 18 h tant que les panneaux reçoivent le soleil.

Le dernier repère de l’arc du DR3 correspond à 14 h. La transition du matin précède ce repère de quatre heures. Le soir, la même situation se retrouve quatre heures après le sommet. Les limites de lever et de coucher du Soleil ne sont pas données.

## Partie 3 — Comment répartir les panneaux photovoltaïques sur le terrain ?

Un bloc regroupe plusieurs lignes de panneaux et occupe un rectangle au sol. **Rappel de cours.** Diviser deux aires fournit un nombre théorique d’emplacements. Pour obtenir une implantation réalisable, il faut ensuite vérifier que chaque rectangle entre en entier dans les limites de la parcelle.

### Q3.1

> [!INDICATION]
> Partir d’une ligne et compter combien de fois elle est répétée dans un bloc.

#### Solution

Chaque bloc comporte neuf lignes de treize panneaux.

$$
\begin{aligned}
n_{\mathrm{bloc}} &= n_{\mathrm{lignes}}\,n_{\text{par ligne}}\\
&= 9\times 13\\
&= \boxed{117\ \text{panneaux}}.
\end{aligned}
$$

### Q3.2

> [!INDICATION]
> Prendre l’encombrement du bloc au sol, espaces entre lignes compris. Quelle surface totale est disponible avant de tenir compte des contours ?

#### Solution

L’emprise au sol d’un bloc est celle d’un rectangle de 50 m sur 15 m.

$$
\begin{aligned}
S_{\mathrm{bloc}} &= L\,\ell\\
&= 50\times 15\\
&= \boxed{750\ \mathrm{m^2}}.
\end{aligned}
$$

Sur les 78 000 m² annoncés, le nombre théorique est

$$
\begin{aligned}
N_{\mathrm{th}} &= \frac{S_{\mathrm{terrain}}}{S_{\mathrm{bloc}}}\\
&= \frac{78\,000}{750}\\
&= \boxed{104\ \text{blocs}}.
\end{aligned}
$$

> [!PIEGE]
> La surface des cellules sert à évaluer la puissance reçue. L’emprise au sol comprend aussi les espacements qui rendent possibles la rotation des panneaux et la limitation des ombres.

### Q3.3

> [!INDICATION]
> À partir du bloc 001, déterminer quelle dimension du rectangle se répète le long de la bande.

> [!INDICATION]
> Mesurer la longueur au bord le plus court de chaque bande. Tenir compte de la pente du contour à gauche et du retrait de la dernière bande à droite.

#### Solution

On réserve 10 m de circulation sur chaque bord. La longueur utile de la première bande est donc de 510 m sur les 530 m du terrain. On place les blocs côte à côte, à raison de 15 m par bloc, dans des bandes de 50 m de profondeur, de droite à gauche à partir du bloc 001. Le côté oblique fait perdre 55 m par bande. Le décrochement à droite retire encore 180 m à la dernière.

```text
Bande        Longueur utile (m)  Blocs  Repères
-----  ------------------------  -----  ---------
    1        530 − 2 × 10 = 510     34  001 à 034
    2            510 − 55 = 455     30  035 à 064
    3        510 − 2 × 55 = 400     26  065 à 090
    4  510 − 3 × 55 − 180 = 165     11  091 à 101
```

On divise chaque longueur disponible par 15 m et on garde la partie entière. On obtient **34 + 30 + 26 + 11, soit 101 blocs**.

**Contrôle sur la bande 2.** Trente blocs occupent 450 m et laissent 5 m libres. Avec un bloc supplémentaire, il faudrait 465 m. Sur la bande 3, vingt-six blocs occupent 390 m et laissent 10 m libres.

> [!METHODE]
> Pour obtenir le nombre de blocs, prendre la partie entière du quotient dans chaque bande avant de faire la somme. Deux espaces libres situés sur des bandes différentes ne forment pas un emplacement pour un bloc.

### Q3.4

> [!INDICATION]
> Repartir de l’implantation retenue puis lire, sur le DT2, le nombre inscrit à l’extrémité de la liaison avec le module solaire.

#### Solution

Le nombre de modules de la centrale est

$$
\begin{aligned}
N_{\mathrm{PV}} &= N_{\mathrm{blocs}}\,n_{\mathrm{bloc}}\\
&= 101\times 117\\
&= \boxed{11\,817\ \text{panneaux}}.
\end{aligned}
$$

**Le total coïncide avec la multiplicité du bloc « Module solaire » du DT2.**

Un second contrôle utilise la puissance nominale de 320 W par module. La centrale totalise ainsi 3 781 440 W, soit 3 781,44 kW, valeur inscrite au centre du DT2.

## Partie 4 — Comment assurer l’ancrage des portiques en cas de vent extrême ?

**Option au choix avec la partie 5.** On passe de l’action sur un panneau à celle que le sol doit équilibrer au pied du poteau central.

**Rappel de cours.** Une projection est une grandeur algébrique. Le moment d’une force par rapport à un point dépend de la distance perpendiculaire entre ce point et la droite d’action. Son signe indique le sens de rotation que la force tend à produire.

### Q4.1

> [!INDICATION]
> Délimiter ce que supporte un seul portique avant de répartir l’effort sur ses poteaux.

#### Solution

Les treize actions du vent sur les panneaux du portique ont même direction et même sens. Avec $F_a$ égal à 1 kN par panneau,

$$
\begin{aligned}
F_p &= n\,F_a\\
&= 13\times 1\\
&= \boxed{13\ \mathrm{kN}}.
\end{aligned}
$$

Un bloc contient neuf portiques. La grandeur demandée concerne une seule de ces neuf lignes. On utilise ici la charge de calcul donnée dans la partie commune.

### Q4.2

> [!INDICATION]
> Repérer la part de la charge reprise par le poteau central. Lire sur le schéma le sens positif de chaque axe.

> [!INDICATION]
> Dessiner le triangle rectangle qui a la force oblique pour hypoténuse. Attribuer un signe à chaque projection après en avoir calculé la longueur.

#### Solution

Le poteau intermédiaire reprend la moitié de l’action totale.

$$
\begin{aligned}
F_{am} &= \frac{F_p}{2}\\
&= \boxed{6{,}5\ \mathrm{kN}}.
\end{aligned}
$$

L’action est dirigée à 45° sous l’horizontale, vers la droite. Avec $x$ positif vers la droite et $y$ positif vers le haut,

$$
\begin{aligned}
F_t &= F_{am}\cos 45^\circ\\
&\approx \boxed{+4{,}60\ \mathrm{kN}}\\
F_v &= -F_{am}\sin 45^\circ\\
&\approx \boxed{-4{,}60\ \mathrm{kN}}.
\end{aligned}
$$

L’intensité de chaque composante est de **4,60 kN**.

Les deux côtés de l’angle droit du triangle des forces ont la même longueur. Pour retrouver l’effort oblique, on les compose par le théorème de Pythagore.

$$
\begin{aligned}
F_{am} &= \sqrt{F_t^2+F_v^2}\\
&\approx 6{,}5\ \mathrm{kN}.
\end{aligned}
$$

> [!PIEGE]
> La présence de trois poteaux n’implique pas une répartition par tiers. L’énoncé fixe la part de celui du milieu.

### Q4.3

> [!INDICATION]
> Inverser le sens de la force normale au panneau et observer seulement sa projection sur l’axe vertical.

#### Solution

Avec le vent de face, la composante verticale est descendante. Le poteau travaille en **compression** et tend à s’enfoncer. Quand le vent vient de l’arrière, l’action normale au panneau s’inverse. La composante verticale sollicite le poteau en **traction** et tend à l’arracher du sol.

On distingue ainsi deux sollicitations à prendre en compte pour la fondation. Le sol doit à la fois soutenir le poteau lorsqu’il appuie et le retenir lorsqu’il est soulevé.

### Q4.4

> [!INDICATION]
> Tracer la droite d’action de la force horizontale et chercher la distance la plus courte qui la sépare de E. Vérifier le sens de rotation autour de E.

#### Solution

La ligne d’action de $F_t$ passe par O, à la hauteur $h$ de 1,5 m au-dessus de E. La force vers la droite tend à faire tourner le poteau dans le sens horaire, opposé au sens positif choisi.

$$
\begin{aligned}
M_E &= -hF_t\\
&\approx -1{,}5\times 4{,}60\\
&\approx \boxed{-6{,}9\ \mathrm{kN\cdot m}}.
\end{aligned}
$$

Ce moment **fléchit le poteau et tend à le renverser** autour de son pied.

La droite d’action de la composante verticale passe par E. Son bras de levier par rapport à E est donc nul. En revanche, l’effort horizontal possède pour bras de levier toute la hauteur hors sol.

> [!PIEGE]
> Les deux longueurs de 1,5 m indiquées sur le dessin ont des rôles différents. Seule la distance de E à O intervient dans ce calcul du moment.

### Q4.5

> [!INDICATION]
> Reprendre chaque effet identifié en Q4.3 et Q4.4. Quelle action du sol peut s’y opposer ?

#### Solution

L’**ancrage de 1,5 m dans le sol** mobilise les réactions du terrain le long de la partie enterrée. Il s’oppose à l’enfoncement, à l’arrachement et, grâce aux réactions latérales, au basculement sous l’effet du moment de renversement.

Plus les réactions latérales sont écartées en profondeur, plus elles peuvent créer un moment résistant pour une même intensité. Cela justifie le principe de l’ancrage profond. Un calcul de profondeur minimale demanderait aussi les caractéristiques du sol.

## Partie 5 — Comment mesurer la vitesse du vent pour piloter le tracker ?

**Option au choix avec la partie 4.** L’anémomètre transforme la vitesse du vent en tension. Un convertisseur transforme cette tension en un nombre entier que la station transmet au contrôleur.

**Rappel de cours.** La pente d’une caractéristique linéaire donne la sensibilité du capteur. Le pas du convertisseur indique la plus petite variation de tension entre deux codes successifs. La combinaison des deux donne la résolution en vitesse.

### Q5.1

> [!INDICATION]
> Vérifier l’unité de l’abscisse avant de reporter la vitesse de mise en sécurité sur la courbe.

#### Solution

La vitesse du vent doit être exprimée dans l’unité de l’axe horizontal du DR5.

$$
\begin{aligned}
v &= \frac{v_{\mathrm{km/h}}}{3{,}6}\\
&= \frac{90}{3{,}6}\\
&= 25\ \mathrm{m/s}.
\end{aligned}
$$

La verticale à cette abscisse coupe la droite à mi-hauteur de la plage de 0 à 10 V. La tension au seuil de mise en sécurité est **5 V**.

On peut retrouver la lecture par proportionnalité. La droite passe par l’origine et atteint 10 V pour 50 m/s. Sa pente est de 0,20 V par m/s. La tension vaut donc 0,20 fois la valeur de la vitesse en m/s.

### Q5.2

> [!INDICATION]
> Compter les intervalles qui séparent le code tout à zéro du code tout à un, en respectant les tensions associées aux deux extrémités.

#### Solution

Le mot de 8 bits code les entiers de 0 à 255. Les deux codes extrêmes correspondent à 0 et 10 V. Le pas de tension vaut

$$
\begin{aligned}
q_U &= \frac{U_{\max}-U_{\min}}{2^8-1}\\
&= \frac{10}{255}\ \mathrm{V}\\
&\approx \boxed{39{,}2\ \mathrm{mV}}.
\end{aligned}
$$

> [!PIEGE]
> Les 256 codes comprennent les deux extrémités. Pour voir pourquoi on retire une unité, essayer avec deux bits. Les codes 00, 01, 10 et 11 ne sont séparés que par trois intervalles.

### Q5.3

> [!INDICATION]
> Exprimer le pas du convertisseur et la tolérance dans une seule unité, en vitesse ou en tension.

#### Solution

La pleine échelle de 10 V correspond à 50 m/s. Un incrément de code représente donc la variation de vitesse

$$
\begin{aligned}
q_v &= \frac{v_{\max}-v_{\min}}{255}\\
&= \frac{50\times 3{,}6}{255}\ \mathrm{km/h}\\
&\approx \boxed{0{,}71\ \mathrm{km/h}}.
\end{aligned}
$$

Même un pas entier est inférieur à 3 km/h. **La résolution du convertisseur est suffisante pour la tolérance de ±3 km/h.**

On peut aussi convertir la variation admissible de vitesse en tension avec la sensibilité $s$ de l’anémomètre.

$$
\begin{aligned}
\Delta U &= s\,\Delta v\\
&= 0{,}20\times \frac{3}{3{,}6}\ \mathrm{V}\\
&\approx 167\ \mathrm{mV}.
\end{aligned}
$$

Cette variation représente plus de quatre pas du convertisseur. Avec un arrondi au code le plus proche, l’erreur de quantification serait d’environ 0,35 km/h au maximum. Le calcul porte sur la numérisation seule. La précision globale dépend aussi du capteur.

### Q5.4

> [!INDICATION]
> Compter les bits à zéro dans le masque puis repérer les deux adresses réservées de ce sous-réseau.

#### Solution

Le masque **255.255.255.0** fixe les 24 premiers bits de l’adresse IPv4. Il reste huit bits pour identifier les hôtes. On réserve l’adresse du réseau et celle de diffusion.

$$
\begin{aligned}
N_{\text{hôtes}} &= 2^{32-24}-2\\
&= \boxed{254\ \text{hôtes}}.
\end{aligned}
$$

Dans ce réseau, le dernier octet vaut 0 pour l’adresse du réseau et 255 pour la diffusion. Les valeurs de 1 à 254 incluses sont disponibles pour les équipements.

### Q5.5

> [!INDICATION]
> Appliquer le masque à chacune des adresses puis comparer les résultats. Quel est l’effet de l’opération ET avec un octet égal à 255 ?

#### Solution

On applique l’opération ET logique bit à bit entre chaque adresse et le masque 255.255.255.0.

```text
Équipement            Adresse IPv4     Adresse réseau
--------------------  ---------------  --------------
Station météo 1       192.168.200.201  192.168.200.0
Contrôleur principal  192.168.200.100  192.168.200.0
```

Les deux adresses d’hôte sont distinctes et appartiennent au **même sous-réseau 192.168.200.0/24**. Les appareils peuvent donc **communiquer directement sur le réseau local**, sans passer par un routeur.

**Rappel de cours.** Un bit combiné par ET avec 1 conserve sa valeur. Combiné avec 0, il donne 0. Les trois premiers octets du masque ne contiennent que des 1 en binaire et le dernier que des 0. Cela explique pourquoi les valeurs 201 et 100 disparaissent du calcul de l’adresse réseau.

## Partie 6 — Comment assembler la chaîne de production d’énergie électrique ?

**Rappel de cours.** Le rendement d’un convertisseur est le quotient de la puissance utile par la puissance reçue. En courant continu, la puissance électrique s’obtient par le produit de la tension et de l’intensité. Pour un groupement de modules, commencer par chercher quelles grandeurs sont communes aux composants.

### Q6.1

> [!INDICATION]
> Suivre le circuit depuis la lumière jusqu’au réseau. Sur le DT2, distinguer le nombre d’appareils des valeurs de tension.

#### Solution

Le **DR6** reprend les nombres de composants du DT2. Les sigles DC et AC désignent respectivement le courant continu et le courant alternatif.

```text
Composant                Nombre  Entrée   Sortie
-----------------------  ------  -------  ------
Modules photovoltaïques  11 817  —        DC
Onduleurs                     6  DC       AC
Transformateurs               3  AC       AC
```

**L’onduleur convertit le continu en alternatif.** Le transformateur élève ensuite la tension alternative pour alimenter le réseau.

Le DT2 précise que la sortie des onduleurs est triphasée à 315 V et que les postes de transformation portent la tension à 15 kV. La sortie d’un élément et l’entrée du suivant doivent être de même nature électrique.

### Q6.2

> [!INDICATION]
> Repérer sur la vue de face les deux cotes utiles. Convertir chacune en mètres avant de multiplier.

#### Solution

Le DT3 donne **1 559 mm de longueur, 1 046 mm de largeur et 46 mm d’épaisseur**. La surface de la face exposée est

$$
\begin{aligned}
S &= L\,\ell\\
&= 1{,}559\times 1{,}046\ \mathrm{m^2}\\
&\approx \boxed{1{,}63\ \mathrm{m^2}}.
\end{aligned}
$$

Le produit des longueurs en mètres vaut 1,630714 m². Conserver cette valeur dans la calculatrice pour le rendement. L’épaisseur se lit sur la vue de côté et n’intervient pas dans l’aire exposée.

### Q6.3

> [!INDICATION]
> Quelle grandeur exprimée en W/m² faut-il multiplier par une aire ? Identifier ensuite ce qui est reçu et ce qui est livré par le module.

#### Solution

Pour un éclairement énergétique $G$ de 1 000 W/m² et une température de cellule de 25 °C, la puissance solaire reçue vaut

$$
\begin{aligned}
P_{\mathrm{RP}} &= G\,S\\
&= 1\,000\times 1{,}559\times 1{,}046\ \mathrm{W}\\
&\approx \boxed{1\,631\ \mathrm{W}}.
\end{aligned}
$$

La puissance électrique nominale du module est de 320 W. Son rendement est donc

$$
\begin{aligned}
\eta_{\mathrm{PV}} &= \frac{P_{\text{élec}}}{P_{\mathrm{RP}}}\\
&\approx \frac{320}{1\,631}\\
&\approx \boxed{19{,}6\,\%}.
\end{aligned}
$$

Le résultat coïncide avec le rendement indiqué sur le DT3. Pour 100 W de rayonnement incident sur ce module dans les conditions données, environ 19,6 W sont convertis en puissance électrique.

> [!PIEGE]
> Utiliser la face d’un seul module pour une puissance électrique de 320 W. L’emprise d’un bloc de Q3.2 et la surface de la parcelle se rapportent à d’autres ensembles.

### Q6.4

> [!INDICATION]
> Suivre chaque conducteur entre les bornes des deux modules. Combien de chemins le courant peut-il emprunter ?

#### Solution

- **Figure 1 — Association en série.** La borne négative du premier module est reliée à la borne positive du second. Un même courant les traverse.
- **Figure 2 — Association en parallèle ou en dérivation.** Les bornes de même signe sont reliées entre elles. Les deux modules sont soumis à la même tension.

Pour deux modules identiques au même point de fonctionnement, la première figure double la tension d’un module et la seconde double son courant disponible. Ce raisonnement se généralise à un nombre quelconque de modules identiques.

### Q6.5

> [!INDICATION]
> Commencer par une seule chaîne de la figure 3. Passer ensuite de la chaîne au bloc de jonctions.

> [!INDICATION]
> Utiliser les caractéristiques au point de puissance maximale du DT3. À quel endroit les courants des chaînes se rejoignent-ils ?

#### Solution

Les tensions des treize modules en série s’additionnent. Les neuf chaînes en parallèle conservent cette tension et leurs courants s’additionnent.

$$
\begin{aligned}
U_{\mathrm{bloc}} &= 13\,U_{\mathrm{module}}\\
&= 13\times 54{,}7\ \mathrm{V}\\
&= \boxed{711{,}1\ \mathrm{V}}\\
I_{\mathrm{bloc}} &= 9\,I_{\mathrm{module}}\\
&= 9\times 5{,}86\ \mathrm{A}\\
&= \boxed{52{,}74\ \mathrm{A}}.
\end{aligned}
$$

Le passage par une chaîne intermédiaire permet de vérifier chaque multiplication.

```text
Ensemble                  Tension  Courant
------------------------  -------  -------
Un module                  54,7 V   5,86 A
Une chaîne de 13 modules  711,1 V   5,86 A
9 chaînes en parallèle    711,1 V  52,74 A
```

Les 711,1 V obtenus appartiennent à la plage d’entrée de 500 à 820 V donnée pour l’onduleur dans le DT2.

### Q6.6

> [!INDICATION]
> Faire la division euclidienne du nombre de blocs par le nombre d’onduleurs. Comment répartir le reste sans charger deux fois le même appareil ?

#### Solution

On répartit les blocs par division entière entre six onduleurs.

$$101=6\times16+5$$

Chaque onduleur reçoit seize blocs, puis chacun des cinq premiers reçoit un bloc supplémentaire. De haut en bas, le **DR7** porte donc **17, 17, 17, 17, 17 et 16 blocs**. L’écart entre les charges est limité à un bloc.

Cette répartition est optimale. Si tous les onduleurs recevaient au plus seize blocs, seuls 96 blocs seraient raccordés. Il faut donc atteindre au moins dix-sept blocs sur un appareil, et la répartition proposée ne dépasse jamais cette valeur.

### Q6.7

> [!INDICATION]
> Se placer sur l’onduleur le plus chargé du DR7. Déterminer ce qui s’additionne au raccordement des blocs.

> [!INDICATION]
> À l’entrée de l’onduleur, quel produit fournit la puissance en watts ?

#### Solution

Sur chacun des cinq onduleurs les plus chargés, les dix-sept blocs sont raccordés en parallèle. La tension reste de 711,1 V.

$$
\begin{aligned}
I_{\text{entrée}} &= n_{\max}\,I_{\mathrm{bloc}}\\
&= 17\times 52{,}74\ \mathrm{A}\\
&= \boxed{896{,}58\ \mathrm{A}}.
\end{aligned}
$$

$$
\begin{aligned}
P_{\text{entrée}} &= U_{\mathrm{bloc}}\,I_{\text{entrée}}\\
&= 711{,}1\times 896{,}58\ \mathrm{W}\\
&\approx \boxed{638\ \mathrm{kW}}.
\end{aligned}
$$

Les cinq onduleurs reliés à dix-sept blocs doivent accepter **environ 897 A et au moins 638 kW en entrée**, en arrondissant la puissance au kilowatt supérieur. Si les six onduleurs sont identiques, cette charge maximale dimensionne le modèle commun.

**Vérification par les modules.** Un onduleur chargé au maximum reçoit la production de 1 989 modules. Avec la valeur nominale de 320 W par module, cela représente 636,48 kW. La légère différence provient de l’arrondi des données du DT3. Le produit de 54,7 V par 5,86 A vaut 320,542 W.

> [!METHODE]
> Pour dimensionner un composant commun à plusieurs branches, retenir la charge maximale réellement possible. La moyenne sur six onduleurs sous-estimerait la sollicitation de cinq d’entre eux. Le calcul fournit ici la puissance à accepter à l’entrée. Le rendement de l’onduleur serait nécessaire pour calculer sa puissance de sortie exacte.

## Partie A — La chaîne de puissance permet-elle de manœuvrer l’ensemble des panneaux par grand vent ?

En enseignement spécifique ITEC, un motoréducteur entraîne les neuf lignes d’un bloc. On détermine d’abord l’action du vent sur un panneau, puis le couple à fournir à une ligne entière.

## Sous-partie A1 — Quels efforts exerce un vent de 90 km/h sur les panneaux photovoltaïques ?

**Rappel de cours.** La traînée et la portance sont les deux composantes perpendiculaires de l’action aérodynamique. Les courbes donnent leurs intensités. Pour compléter un torseur, on tient aussi compte du sens de chaque force et du point où le moment est calculé.

### QA.1.1

> [!INDICATION]
> Sur le premier graphique, trouver la courbe qui tient compte des deux composantes de la force. Chercher son minimum sur la plage de fonctionnement.

#### Solution

Sur le DTS1, la courbe de l’effort aérodynamique est minimale au voisinage de **0°**, pour un panneau horizontal. L’effort y est d’environ 360 N, contre plus de 1 000 N à 45°. **La position horizontale réduit au minimum la prise au vent** et soulage les supports et la transmission.

À l’horizontale, le panneau présente peu de surface au vent horizontal. La traînée est alors très faible, mais la courbe de la résultante reste au-dessus de zéro. Cette position privilégie la protection du matériel, même si elle écarte momentanément le panneau de l’orientation solaire optimale.

### QA.1.2

> [!INDICATION]
> Lire les trois ordonnées à la graduation 45° du DTS1, puis orienter les composantes à l’aide du repère du DRS1.

> [!INDICATION]
> Le support de la résultante passe par le centre de poussée. Quel est alors son bras de levier au point de réduction demandé ?

#### Solution

À 45°, le DTS1 donne environ **750 N de traînée**, **750 N de portance** et **1 050 N de résultante aérodynamique**. Sur le DRS1, la traînée est dirigée vers la droite et la portance vers le bas. Au centre de poussée P, la résultante a un moment nul.

$$
\mathcal{T}_{\mathrm{vent}\to\mathrm{panneau}}(P)=
\begin{pmatrix}
750 & 0\\
-750 & 0\\
0 & 0
\end{pmatrix}_{(x,y,z)}
$$

La première colonne donne les composantes de la force en N et la seconde celles du moment en N·m.

Les lectures de force sont arrondies. On peut vérifier leur cohérence en calculant la norme de la résultante à partir des deux projections.

$$
\begin{aligned}
F_a &= \sqrt{F_{\mathrm{tr}}^2+F_{\mathrm{po}}^2}\\
&\approx \sqrt{750^2+750^2}\ \mathrm{N}\\
&\approx 1\,061\ \mathrm{N}.
\end{aligned}
$$

L’écart avec les 1 050 N lus est d’environ 1 %, compatible avec la lecture des courbes.

> [!PIEGE]
> Le moment de la force est nul en P. Au pivot O, qui est décalé par rapport à P, cette même force tend à faire tourner le panneau.

### QA.1.3

> [!INDICATION]
> Séparer le placement du point sur la plaque de la représentation à l’échelle des efforts.

> [!INDICATION]
> Construire le parallélogramme des composantes à partir du centre de poussée. Quelle diagonale part de ce point ?

#### Solution

Placer **P au quart de AB en partant de A**, entre A et le pivot O. La distance réelle vaut

$$
\begin{aligned}
AP &= \frac{AB}{4}\\
&= \frac{1\,559}{4}\ \mathrm{mm}\\
&= \boxed{389{,}75\ \mathrm{mm}}.
\end{aligned}
$$

Les trois vecteurs partent de P. À l’échelle de 200 N par centimètre, la longueur en centimètres est $\ell=F/200$ pour $F$ exprimée en newtons.

- **Traînée** $\vec F_{\mathrm{tr}}$ de 3,75 cm à l’horizontale vers la droite.
- **Portance** $\vec F_{\mathrm{po}}$ de 3,75 cm à la verticale vers le bas.
- **Résultante** $\vec F_a$ d’environ 5,3 cm, perpendiculaire à AB, vers la droite et le bas.

La lecture directe de 1 050 N donne 5,25 cm pour la résultante. La diagonale tracée à partir des composantes arrondies mesure 5,30 cm.

Il faut reporter le quart de la longueur **dessinée** de AB sur la feuille. Les 389,75 mm sont une cote réelle. Les deux côtés du parallélogramme des forces sont perpendiculaires et égaux. La diagonale fait donc un angle de 45° avec l’horizontale.

### QA.1.4

> [!INDICATION]
> Changer de graphique sur le DTS1. Vérifier l’unité portée en ordonnée et repérer la graduation demandée.

#### Solution

Sur le second graphique du DTS1, à l’abscisse 45°, la courbe passe légèrement au-dessus de 400 N·m. Le couple résistant à vaincre pour **un panneau** vaut

$$\boxed{C_r\approx 410\ \mathrm{N\cdot m}}$$

Les deux graphiques utilisent les mêmes angles. Le premier donne les forces, le second leur effet de rotation autour du pivot. Les graduations d’angle sont à lire individuellement, car les écarts successifs en degrés varient.

### QA.1.5

> [!INDICATION]
> Déterminer le nombre de panneaux solidaires d’un même axe. À quel ensemble s’applique le couple lu à la question A.1.4 ?

#### Solution

Les treize panneaux d’une ligne ont la même inclinaison. Leurs couples résistants s’ajoutent autour de l’axe commun.

$$
\begin{aligned}
C_u &= n\,C_r\\
&\approx 13\times 410\ \mathrm{N\cdot m}\\
&\approx \boxed{5\,330\ \mathrm{N\cdot m}}.
\end{aligned}
$$

Le couple utile doit équilibrer ce couple résistant en régime uniforme. Pour la suite, l’énoncé impose de retenir 5 330 N·m par ligne. Le nombre de lignes entraînées interviendra lors du bilan de puissance du motoréducteur.

## Sous-partie A2 — Quelle est la puissance nécessaire pour déplacer les panneaux photovoltaïques par grand vent ?

On détermine d’abord la vitesse minimale compatible avec le délai imposé. On calculera ensuite la vitesse réellement obtenue avec le matériel choisi.

**Rappel de cours.** En rotation, la puissance mécanique est le produit du couple par la vitesse angulaire exprimée en radians par seconde. Un réducteur modifie la vitesse et le couple. Son rendement renseigne sur les pertes de puissance.

### QA.2.1

> [!INDICATION]
> Exprimer 45° en fraction de tour et 30 s en fraction de minute.

> [!INDICATION]
> Un tour correspond à $2\pi$ radians. Combien de secondes dure une minute ?

#### Solution

La rotation imposée correspond à un huitième de tour en 30 s, soit une demi-minute. Pour une rotation uniforme, la vitesse minimale en tours par minute est

$$
\begin{aligned}
N_u &= \frac{\Delta\theta/360^\circ}{t_{\mathrm{min}}}\\
&= \frac{45/360}{30/60}\\
&= \boxed{0{,}25\ \mathrm{tr/min}}.
\end{aligned}
$$

La vitesse angulaire correspondante vaut

$$
\begin{aligned}
\omega_u &= \frac{2\pi N_u}{60}\\
&= \frac{2\pi\times 0{,}25}{60}\ \mathrm{rad/s}\\
&\approx \boxed{0{,}0262\ \mathrm{rad/s}}.
\end{aligned}
$$

On peut aussi faire directement le calcul en radians. L’angle parcouru est de $\pi/4$ rad en 30 s, soit $\pi/120$ rad/s. La durée imposée est une borne supérieure. La vitesse obtenue en utilisant exactement cette durée est donc une borne inférieure.

### QA.2.2

> [!INDICATION]
> Associer le couple de la ligne à sa vitesse angulaire. Choisir l’unité de vitesse qui donne directement des watts.

#### Solution

Pour une ligne, à la vitesse minimale et avec le couple imposé de 5 330 N·m,

$$
\begin{aligned}
P_u &= C_u\,\omega_u\\
&\approx 5\,330\times 0{,}0262\ \mathrm{W}\\
&\approx \boxed{140\ \mathrm{W}}.
\end{aligned}
$$

Avec la vitesse arrondie à quatre décimales, on trouve 139,6 W. La valeur retenue pour la suite est de 140 W en sortie du système roue et vis sans fin. Elle concerne une seule ligne.

### QA.2.3

> [!INDICATION]
> Retrouver la denture d’une roue complète à partir de l’angle couvert par le secteur.

> [!INDICATION]
> Dans le DTS2, suivre la colonne correspondant à la vis choisie pour lire le rapport, le rendement et la réversibilité.

#### Solution

Le secteur comporte 125 dents sur 90°. La roue complète équivalente porte donc $4\times125$ dents, soit 500 dents. La vis possède deux filets. D’après la colonne correspondante du DTS2,

$$
\begin{aligned}
R &= \frac{N_{\mathrm{sortie}}}{N_{\text{entrée}}}\\
&= \frac{n_{\mathrm{filets}}}{Z_{\mathrm{roue}}}\\
&= \frac{2}{500}\\
&= \boxed{\frac{1}{250}}.
\end{aligned}
$$

Le **rendement vaut 0,64**, soit 64 %. Le mécanisme est **irréversible**. La vis entraîne la roue, mais la roue ne peut pas entraîner la vis.

En un tour de vis, la roue avance de deux dents sur les cinq cents que compterait un tour complet. Le mouvement est limité à un secteur, mais le pas des dents reste inchangé.

> [!PIEGE]
> Le rapport de vitesse et le rendement ont des fonctions différentes. Multiplier une vitesse par le rendement n’indique pas la vitesse de sortie.

### QA.2.4

> [!INDICATION]
> Supposer le moteur à l’arrêt et le vent appliqué sur les panneaux. Suivre le trajet possible du mouvement en remontant de la roue vers la vis.

#### Solution

Avec une transmission réversible, le vent pourrait faire pivoter les panneaux, entraîner la vis et agir sur l’arbre commun. **Le maintien de la position commandée ne serait plus garanti à moteur arrêté.** Une erreur d’orientation diminuerait la production et imposerait des corrections consommatrices d’énergie. Une inclinaison accrue augmenterait aussi l’effort aérodynamique et le couple à vaincre.

Deux fonctions sont en jeu. En production, le système doit conserver l’angle choisi pour capter la lumière. En position de sécurité, il doit maintenir la ligne à l’horizontale. L’irréversibilité indiquée par le DTS2 répond à ces deux besoins sans correction motrice permanente.

### QA.2.5

> [!INDICATION]
> Repérer la puissance utile en aval du réducteur. La puissance à fournir en amont doit-elle être plus grande ou plus petite ?

#### Solution

La puissance $P_m$ à fournir à l’entrée du réducteur d’une ligne se déduit du rendement.

$$
\begin{aligned}
\eta &= \frac{P_u}{P_m}\\
P_m &= \frac{P_u}{\eta}\\
&= \frac{140}{0{,}64}\ \mathrm{W}\\
&\approx \boxed{218{,}8\ \mathrm{W}}.
\end{aligned}
$$

Sur les 218,75 W fournis, 140 W restent disponibles pour les panneaux. La différence, 78,75 W par ligne, représente les pertes dans la transmission modélisée. On retrouve ainsi une puissance utile plus petite que la puissance reçue.

### QA.2.6

> [!INDICATION]
> Diviser la puissance disponible par le besoin d’une ligne, en utilisant la même unité. Vérifier quel arrondi respecte la limite.

#### Solution

Le motoréducteur fournit une puissance nominale de 3 kW, soit 3 000 W. À la vitesse minimale imposée, le nombre de lignes complètes qu’il peut entraîner vaut

$$
\begin{aligned}
n_{\max} &= \left\lfloor\frac{P_N}{P_m}\right\rfloor\\
&= \left\lfloor\frac{3\,000}{218{,}75}\right\rfloor\\
&= \boxed{13\ \text{lignes}}.
\end{aligned}
$$

Le quotient vaut environ 13,7. Treize lignes demandent 2 843,75 W, tandis que quatorze demanderaient 3 062,50 W. La deuxième valeur dépasse la puissance disponible.

> [!METHODE]
> Pour une capacité maximale, on garde la partie entière du quotient. Pour déterminer un nombre minimal d’appareils à installer afin de satisfaire un besoin, on arrondit à l’entier supérieur.

### QA.2.7

> [!INDICATION]
> Partir de la vitesse nominale du motoréducteur et appliquer le rapport défini par le DTS2.

> [!INDICATION]
> Calculer la durée d’un tour fictif à cette vitesse. Quelle fraction de cette durée correspond au retour à l’horizontale ?

#### Solution

L’arbre de sortie du motoréducteur entraîne la vis à 65 tr/min. La vitesse de la structure mobile est

$$
\begin{aligned}
N_s &= R\,N_N\\
&= \frac{65}{250}\ \mathrm{tr/min}\\
&= \boxed{0{,}26\ \mathrm{tr/min}}.
\end{aligned}
$$

Le retour de 45° à l’horizontale correspond à un huitième de tour. À vitesse constante, la durée en secondes vaut

$$
\begin{aligned}
t &= \frac{60}{N_s}\frac{45}{360}\\
&= \frac{60}{8\times 0{,}26}\ \mathrm{s}\\
&\approx \boxed{28{,}85\ \mathrm{s}}.
\end{aligned}
$$

On peut contrôler le résultat en degrés par seconde. À 0,26 tr/min, la ligne parcourt 93,6° par minute, soit 1,56° par seconde. Diviser les 45° du trajet par cette vitesse conduit à la même durée.

### QA.2.8

> [!INDICATION]
> Vérifier séparément la puissance disponible pour les neuf lignes et le respect du temps de manœuvre.

#### Solution

À la vitesse minimale demandée, les neuf lignes nécessitent à l’entrée des réducteurs

$$
\begin{aligned}
P_9 &= 9\,P_m\\
&= 9\times 218{,}75\ \mathrm{W}\\
&\approx 1{,}97\ \mathrm{kW}.
\end{aligned}
$$

**Vérification à la vitesse réellement obtenue.** La sortie tourne un peu plus vite que le minimum imposé. En conservant le couple résistant maximal de la plage de manœuvre, on peut recalculer la puissance nécessaire à cette vitesse.

$$
\begin{aligned}
P_{9,\text{réel}} &= \frac{9C_u}{\eta}\,\frac{2\pi N_s}{60}\\
&= \frac{9\times 5\,330}{0{,}64}\,\frac{2\pi\times 0{,}26}{60}\ \mathrm{W}\\
&\approx 2{,}04\ \mathrm{kW}.
\end{aligned}
$$

Il reste donc environ 0,96 kW de marge au régime nominal, dans le modèle de transmission du sujet.

**La motorisation peut manœuvrer les neuf lignes par un vent de 90 km/h.** Au régime nominal, les 2,04 kW nécessaires restent inférieurs aux 3 kW disponibles et le retour prend 28,85 s, sous la limite de 30 s.

## Partie B — La structure porteuse peut-elle résister aux conditions météorologiques extrêmes ?

Le modèle porte sur un poteau central en tube rectangulaire d’acier galvanisé, de section extérieure 80 mm sur 140 mm, d’épaisseur 4 mm et de hauteur libre 1 500 mm.

**Rappel de cours.** La résistance s’évalue en comparant la contrainte à la limite d’élasticité avec le coefficient de sécurité demandé. La rigidité s’évalue à partir d’un déplacement. Un poteau peut rester dans le domaine élastique tout en se déformant trop pour assurer un bon pointage des panneaux.

### QB.1

> [!INDICATION]
> Repérer la valeur de force précisée pour ce modèle et la part de la charge totale qui arrive au poteau étudié.

#### Solution

On retient ici la résultante de **1 057 N par panneau** imposée pour la simulation. Le poteau central reprend la moitié de la charge des treize panneaux.

$$
\begin{aligned}
F_{\mathrm{centre}} &= \frac{13F_a}{2}\\
&= \frac{13\times 1\,057}{2}\ \mathrm{N}\\
&= 6\,870{,}5\ \mathrm{N}.
\end{aligned}
$$

L’arrondi au newton justifie le chargement de **6 871 N incliné à 45°**.

La ligne entière reçoit 13 741 N. La répartition sur les appuis modifie l’intensité transmise au poteau étudié, tout en conservant la direction de l’action. La valeur de 1 057 N est plus précise que la lecture arrondie du premier graphique du DTS1.

### QB.2

> [!INDICATION]
> Identifier la partie de la structure absente du modèle de poteau et les mouvements qu’elle empêche.

#### Solution

Le poteau est ancré dans le sol. Le modèle assimile cet ancrage à un **encastrement au pied du poteau**. La section de base ne peut ni se déplacer ni tourner, d’où la condition imposée « Fixe ».

La simulation ne conserve que les 1,5 m situés au-dessus du sol. Le blocage de la base représente l’effet de la partie enterrée et du terrain. Les points situés plus haut peuvent se déplacer par déformation du tube.

### QB.3

> [!INDICATION]
> Sur la carte des contraintes, distinguer le maximum simulé de la valeur repérée par la flèche de limite d’élasticité.

> [!INDICATION]
> Exprimer les deux contraintes dans la même unité, puis chercher par quel facteur on pourrait multiplier la contrainte maximale pour atteindre la limite d’élasticité.

#### Solution

La légende de la carte de von Mises du DTS5 est en N/m². Le maximum lu correspond à

$$
\begin{aligned}
\sigma_{\max} &= 8{,}459\times 10^7\ \mathrm{Pa}\\
&= \boxed{84{,}59\ \mathrm{MPa}}.
\end{aligned}
$$

Pour une limite d’élasticité $R_e$ de 204 MPa, le coefficient de sécurité vaut

$$
\begin{aligned}
C_{s,\mathrm{sim}} &= \frac{R_e}{\sigma_{\max}}\\
&= \frac{204}{84{,}59}\\
&\approx \boxed{2{,}41}.
\end{aligned}
$$

**Le coefficient obtenu dépasse le minimum de 2 exigé par le constructeur.** Le critère de résistance est satisfait.

La conversion s’effectue en divisant la valeur en pascals par un million. Le coefficient est sans unité. On peut vérifier la conclusion en calculant la contrainte admissible associée au coefficient exigé.

$$
\begin{aligned}
\sigma_{\mathrm{adm}} &= \frac{R_e}{C_s}\\
&= \frac{204}{2}\ \mathrm{MPa}\\
&= 102\ \mathrm{MPa}.
\end{aligned}
$$

Les 84,59 MPa simulés restent au-dessous de cette valeur. Les deux comparaisons donnent le même verdict.

### QB.4

> [!INDICATION]
> Lire l’unité et l’exposant de la valeur maximale sur la carte de droite. Calculer l’écart entre la limite autorisée et le maximum simulé.

#### Solution

Sur la carte des déplacements du DTS5, la flèche maximale se situe en tête du poteau.

$$\boxed{f_{\max}=4{,}317\ \mathrm{mm}}$$

La marge par rapport à la limite est

$$
\begin{aligned}
\Delta f &= f_{\mathrm{adm}}-f_{\max}\\
&= (5-4{,}317)\ \mathrm{mm}\\
&= 0{,}683\ \mathrm{mm}.
\end{aligned}
$$

**La flèche est inférieure à 5 mm. La rigidité est conforme et aucune modification n’est requise.**

Si l’on voulait disposer d’une marge supplémentaire, on pourrait augmenter la hauteur de section dans le plan de flexion, épaissir le tube ou raccourcir sa partie libre si l’implantation le permet.

> [!PIEGE]
> Une limite d’élasticité plus élevée augmente la marge avant déformation permanente. Pour diminuer une flèche élastique à chargement identique, il faut agir sur la géométrie, la longueur libre ou le module d’Young du matériau. Une nuance d’acier plus résistante peut avoir le même module d’Young.

### QB.5

> [!INDICATION]
> Réunir les deux critères du cahier des charges. Dans quel sens chacun doit-il être comparé à sa limite ?

#### Solution

**Pour le chargement simulé, le poteau satisfait les deux conditions du cahier des charges.** Le coefficient de sécurité de 2,41 dépasse 2 et la flèche de 4,317 mm reste inférieure à 5 mm. La structure résiste donc au cas de vent étudié tout en limitant la variation d’orientation des panneaux.

Le résultat s’applique au chargement oblique de 6 871 N avec un pied supposé fixe. L’étude valide la tenue du poteau dans ce cas. Elle ne donne ni la charge de rupture de l’ancrage dans le sol ni la vitesse maximale de vent admissible pour toute l’installation.

## Partie C — Comment minimiser l’impact environnemental de la structure porteuse et résister aux conditions météorologiques extrêmes ?

**Rappel de cours.** Sur un diagramme de choix des matériaux, un domaine regroupe des matériaux dont les propriétés peuvent varier. Les deux axes indiquent les critères comparés. Il faut distinguer les propriétés mécaniques de l’acier de celles que lui apporte un revêtement de surface.

### QC.1

> [!INDICATION]
> Suivre le trait de repérage du matériau de base indiqué dans l’énoncé. Vérifier les deux coordonnées du groupe visé.

#### Solution

Sur le **DRS2**, entourer le groupe d’ellipses bleu-vert désigné par la légende **« Acier non allié »**. Il se trouve en haut à gauche du diagramme, entre les graduations 0,1 et 1 €/kg, au-dessus de 100 MPa de limite élastique.

La zone de l’acier inoxydable est située plus à droite, à un prix plus élevé. Le revêtement de zinc protège la surface du poteau. L’acier qui constitue le tube reste un acier non allié.

### QC.2

> [!INDICATION]
> Relever les deux intitulés d’axes de chaque graphique. Distinguer les grandeurs chiffrées des appréciations qualitatives.

#### Solution

Les quatre critères se lisent sur les axes des deux diagrammes.

- Sur le **DRS2**, le **prix** en €/kg figure en abscisse et la **limite élastique** en MPa en ordonnée.
- Sur le **DTS3**, l’**empreinte de CO₂ du recyclage** en kg de CO₂ par kg de matériau figure en abscisse et la **tenue en atmosphère marine** en ordonnée.

Le matériau doit combiner un prix et une empreinte carbone limités avec une résistance mécanique et une durabilité suffisantes.

Pour le prix et l’empreinte carbone, une valeur plus faible est favorable. Pour la limite élastique et la tenue en atmosphère marine, on recherche des valeurs ou des appréciations suffisamment élevées. Le DTS3 classe l’acier non allié sans protection dans la zone « Usage limité » en milieu marin.

### QC.3

> [!INDICATION]
> Repérer, dans le DTS4, la première couche au contact de l’humidité. Rattacher son rôle à l’un des axes du DTS3.

#### Solution

La galvanisation améliore **la résistance à la corrosion en atmosphère marine**. La couche de zinc isole l’acier du milieu extérieur et se corrode préférentiellement. Elle prolonge la durée de service de la structure. Le DTS4 précise aussi que l’acier et le zinc sont séparables au recyclage.

En limitant la perte de métal par corrosion, la protection aide le tube à conserver son épaisseur dans le temps. Le DTS4 ne met en évidence aucune augmentation de la limite d’élasticité de l’acier. Le bénéfice mécanique à long terme tient à la préservation de la section du poteau.

## Bilan

**Quatre réflexes permettent de contrôler une copie sur cette centrale.**

- **Associer chaque chiffre à son périmètre.** La production annuelle sert au bilan énergétique. Le contrat s’appuie sur une moyenne plus précise. En mécanique, le couple de treize panneaux concerne une ligne, alors que le motoréducteur est commun à neuf lignes.
- **Construire la situation limite.** En Q2.3, le dernier rayon intercepté passe par deux bords. En Q3.3, la section la plus courte de chaque bande fixe le nombre de rectangles entiers. Pour dimensionner l’onduleur, c’est la branche la plus chargée qui décide.
- **Contrôler les unités.** Un éclairement énergétique multiplié par une aire donne des watts. Une force multipliée par son bras de levier donne des newtons-mètres. Pour en déduire une puissance de rotation, il faut une vitesse en radians par seconde.
- **Conclure sur chaque exigence séparément.** Les neuf lignes doivent pouvoir être entraînées et revenir à l’horizontale en 30 s au plus. Le coefficient de sécurité du poteau doit atteindre au moins 2 et sa flèche ne doit pas dépasser 5 mm. Ces quatre vérifications sont favorables dans les conditions étudiées.

Pour réviser, refaire sans les solutions la construction d’ombre de Q2.2, le passage série-parallèle de Q6.5 et le calcul de durée de la question A.2.7. Pour les questions B.3 et B.4, relire d’abord les unités des deux légendes du DTS5, puis retrouver de quel côté du seuil se trouve chaque résultat.
