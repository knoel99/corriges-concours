# Bac technologique STI2D — 2I2D Architecture et construction — Ferme éolienne 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/29b3228eda8cf72f32eaed53b318c4446f2a9ae6#diff-8828258725c423f6b6e3100b8c9919ee74b86342ce43dff64c714cdb766ef5a5) |

## Présentation du sujet

L’épreuve de 2I2D du 18 juin 2025 étudie une ferme éolienne de **12 MW**. Les **41 questions** se répartissent entre deux parties indépendantes à traiter sur des copies séparées en **4 h**.

- **Partie commune, Q1.1 à Q6.4** (2 h 30, 12 points) — Implantation, production, rentabilité, chaîne de puissance, flexion et télésurveillance.
- **Architecture et construction, QA.1 à QC.6** (1 h 30, 8 points) — Poinçonnement, glissement et acoustique.

**Organisation.** Placer les documents techniques (DT et DTS) à côté des documents réponses (DR et DRS). Les questions de lecture directe comme Q1.2, Q4.5 et QA.1 restent accessibles en cas de blocage. Prévoir quelques minutes pour vérifier les unités et les tracés sur les documents réponses, tous à rendre.

**Difficulté principale.** Avant chaque calcul, préciser s’il porte sur une machine ou sur le parc, sur une année ou sur toute la durée de vie. Repérer les valeurs que l’énoncé impose pour la suite.

## Partie commune — Projet de ferme éolienne

## Partie 1 — Comment choisir le lieu d’implantation des éoliennes ?

Le DR1 permet de tester la distance aux habitations. Le DT1 compare ensuite les impacts sur le milieu naturel, les activités humaines et le paysage.

**Rappel de cours.** Sur un plan à l’échelle, les longueurs sont proportionnelles aux distances réelles.

### Q1.1
> [!INDICATION]
> Identifier les symboles du DR1. Combien de fois faut-il reporter la barre d’échelle pour matérialiser le recul demandé ?

#### Solution

Au format d’origine du DR1, la barre de 200 m mesure 1 cm. Pour représenter le recul de 500 m, on calcule le rayon à tracer.

$$
\begin{aligned}
r_{\text{plan}} &= \frac{d_{\min}}{d_{\text{barre}}}\,\ell_{\text{barre}} \\
&= \frac{500}{200}\times 1\,\mathrm{cm} \\
&= \boxed{2{,}5\,\mathrm{cm}}.
\end{aligned}
$$

Tracer les cercles centrés sur E1 à E6 du premier plan, puis sur E1 à E5 du second. Les disques peuvent se chevaucher. Seule la position des symboles noirs des habitations par rapport aux disques importe.

Aucun symbole d’habitation ne se trouve à moins de 500 m d’une machine. **Les deux implantations satisfont la contrainte de recul.**

> [!METHODE]
> Si le plan est réduit, prendre deux fois et demie la longueur de la barre visible. Sans compas, comparer ce rayon à la distance de chaque éolienne à l’habitation la plus proche.

### Q1.2
> [!INDICATION]
> Rapprocher les critères de même rang, par exemple C1.1 et C2.1. Distinguer la surface occupée de la compatibilité avec les pratiques agricoles.

#### Solution

Dans le DR2, un effet favorable vaut $+1$, un effet défavorable $-1$.

- **Effet barrière pour les oiseaux** — C1.1 vaut −1 et C2.1 vaut +1.
- **Évitement des zones à enjeu écologique** — C1.2 et C2.2 valent +1.
- **Emprise au sol comparée** — C1.3 vaut −1 et C2.3 vaut +1.
- **Éloignement des zones humides et des lisières** — C1.4 vaut −1 et C2.4 vaut +1.
- **Compatibilité avec les pratiques agricoles** — C1.5 et C2.5 valent +1.
- **Impact visuel depuis le sud-est** — C1.6 vaut −1 et C2.6 vaut +1.
- **Éloignement de la vallée de la Mâtre** — C1.7 vaut −1 et C2.7 vaut +1.

**Totaux** — −3 pour le projet 1 et +7 pour le projet 2.

Les deux projets évitent les zones à enjeu et empruntent les chemins existants. Les critères 2 et 5 sont donc favorables dans les deux cas. Le premier projet est pénalisé par sa machine supplémentaire, les deux positions proches de la zone humide et la longueur de l’alignement.

$$
\begin{aligned}
T_1 &= 2\times(+1)+5\times(-1) \\
&= \boxed{-3}, \\
T_2 &= 7\times(+1) \\
&= \boxed{+7}.
\end{aligned}
$$

### Q1.3
> [!INDICATION]
> Traiter d’abord la contrainte obligatoire, puis justifier le choix par le score et un effet concret sur l’environnement.

#### Solution

Le recul de 500 m est respecté dans les deux cas. Le bilan d’impact les départage avec $+7$ pour la deuxième implantation contre $-3$ pour la première.

**On retient le projet 2, à cinq éoliennes.** Quatre machines sont alignées, la cinquième est décalée vers le nord. La largeur passe de 1 600 à 1 100 m, ce qui réduit l’effet barrière pour les oiseaux migrateurs. Les deux positions les plus à l’est du projet 1 disparaissent et la nouvelle E5 est à plus de 600 m du ruisseau de la Mâtre. La surface occupée et l’impact visuel diminuent également.

## Partie 2 — L’augmentation de cette production « verte » permet-elle d’assurer l’équivalent des besoins en énergie électrique des communes environnantes ?

On passe de la puissance installée à l’énergie annuelle réellement attendue, puis à une consommation équivalente.

**Rappel de cours.** Une puissance en MW multipliée par une durée en heures donne une énergie en MWh. Le facteur de charge est le quotient de l’énergie effectivement produite par celle qui serait produite à puissance nominale pendant toute la période.

### Q2.1
> [!INDICATION]
> Calculer la puissance nominale du parc. Imaginer ensuite que toutes les machines fonctionnent à cette puissance pendant une année entière.

> [!INDICATION]
> Dans le DT2, choisir la colonne correspondant à la technologie étudiée et transformer son pourcentage en nombre décimal.

#### Solution

Pour cinq machines fonctionnant à pleine puissance pendant une année, on aurait

$$
\begin{aligned}
P_{\text{parc}} &= N P_{\text{nom}} \\
&= 5\times 2{,}4\ \mathrm{MW} \\
&= 12\ \mathrm{MW}, \\
t &= 365\times 24\ \mathrm{h} \\
&= 8\,760\ \mathrm{h}, \\
E_{\text{nom}} &= P_{\text{parc}}\,t \\
&= 105\,120\ \mathrm{MWh}.
\end{aligned}
$$

Le DT2 donne un facteur de charge de 22 % pour l’éolien en Auvergne-Rhône-Alpes. La production annuelle estimée vaut alors

$$
\begin{aligned}
E_{\text{an}} &= f_c E_{\text{nom}} \\
&= 0{,}22\times 105\,120\ \mathrm{MWh} \\
&= \boxed{23\,126{,}4\ \mathrm{MWh}}.
\end{aligned}
$$

> [!PIEGE]
> Le facteur de charge tient déjà compte de la variation de la production sur l’année. Il ne signifie pas que les pales ne tournent que 22 % du temps.

### Q2.2
> [!INDICATION]
> Mettre les deux énergies annuelles dans la même unité. Combien de fois la consommation d’un foyer tient-elle dans la production du parc ?

#### Solution

Un MWh vaut 1 000 kWh. Hors chauffage et eau chaude sanitaire, la consommation annuelle d’un foyer devient

$$
\begin{aligned}
E_{\text{foyer}} &= \frac{3\,200}{1\,000}\ \mathrm{MWh} \\
&= 3{,}2\ \mathrm{MWh}.
\end{aligned}
$$

Le quotient donne le nombre de foyers équivalents.

$$
\begin{aligned}
N_{\text{foyers}} &= \frac{E_{\text{an}}}{E_{\text{foyer}}} \\
&= \frac{23\,126{,}4}{3{,}2} \\
&= \boxed{7\,227\ \text{foyers}}.
\end{aligned}
$$

### Q2.3
> [!INDICATION]
> Comparer le nombre de foyers équivalents au nombre de foyers voisins. Préciser les usages et la durée couverts par cette comparaison. Quel effet sur les émissions peut avoir le remplacement d’une production fossile par cette électricité ?

#### Solution

On compare la consommation des 7 000 foyers à la production obtenue en Q2.1.

$$
\begin{aligned}
E_{\text{besoin}} &= 7\,000\times 3{,}2\ \mathrm{MWh} \\
&= 22\,400\ \mathrm{MWh}, \\
\Delta E &= E_{\text{an}}-E_{\text{besoin}} \\
&= 726{,}4\ \mathrm{MWh}.
\end{aligned}
$$

**La production annuelle couvre l’équivalent des besoins des 7 000 foyers** hors chauffage et eau chaude sanitaire. La marge correspond à 227 foyers. Le parc contribue ainsi à l’augmentation de la part d’électricité renouvelable. L’éolien produit de l’électricité sans combustion. Lorsqu’il se substitue à une production fossile, il permet de réduire les émissions de gaz à effet de serre.

> [!PIEGE]
> Une année excédentaire peut comporter des soirées sans vent. Pour conclure à l’autonomie, il faudrait comparer la production et la consommation au fil du temps.

## Partie 3 — Ce projet est-il économiquement viable ?

La partie 3 fixe la production vendue à **25 000 MWh par an**.

**Rappel de cours.** Pour un montant cumulé qui augmente chaque année d’une somme fixe, la représentation est une droite. L’ordonnée à l’origine donne le montant initial et la pente donne la variation annuelle.

### Q3.1
> [!INDICATION]
> Distinguer l’investissement des dépenses récurrentes. Observer les unités des deux tarifs du DT3 avant de convertir les euros en k€.

#### Solution

La puissance installée est de 12 MW, soit 12 000 kW. Le DT3 fixe le coût d’installation à 1 500 € par kW, la maintenance annuelle à 3 % de l’investissement et le prix de vente à 100 € par MWh.

- **Investissement $I$** — Puissance installée multipliée par le coût unitaire. Le calcul $12\,000\times 1\,500/1\,000$ donne **18 000 k€**.
- **Maintenance $M$** — Taux annuel multiplié par l’investissement. Le calcul $0{,}03\times 18\,000$ donne **540 k€**.
- **Recettes $R$** — Énergie annuelle multipliée par le tarif de vente. Le calcul $25\,000\times 100/1\,000$ donne **2 500 k€**.

Après la première année, les dépenses cumulées atteignent 18 540 k€ pour 2 500 k€ de recettes. Chaque année supplémentaire apporte 1 960 k€ après déduction des frais annuels.

> [!PIEGE]
> La part de 3 % s’applique au montant initial. Si celui-ci est déjà en k€, le calcul de la maintenance donne directement des k€.

### Q3.2
> [!INDICATION]
> Que valent les deux cumuls au moment de la mise en service, avant la première vente ?

> [!INDICATION]
> Pour chaque droite, placer le point initial et un point le plus éloigné possible dans le cadre du DR4. Vérifier la légende avant de relier les points.

#### Solution

L’installation est payée dès l’année 0. Après $n$ années, on a payé $n$ fois la maintenance et encaissé $n$ fois les ventes. Les dépenses cumulées $D$ et les recettes cumulées $C$ se calculent en k€.

$$
\begin{aligned}
D(n) &= I+nM \\
&= 18\,000+540n, \\
C(n) &= nR \\
&= 2\,500n.
\end{aligned}
$$

Sur le DR4, on porte les années en abscisse et les montants cumulés en ordonnée. On place les points du tableau, puis on trace les recettes en **trait plein** et les dépenses en **tirets**.

$$
\begin{array}{l|rrrr}
\text{Année} & 0 & 5 & 10 & 15 \\
\hline
\text{Recettes} & 0 & 12\,500 & 25\,000 & 37\,500 \\
\text{Dépenses} & 18\,000 & 20\,700 & 23\,400 & 26\,100
\end{array}
$$

Les recettes sont inférieures aux dépenses à l’année 5 et supérieures à l’année 10. L’intersection se situe entre ces deux dates.

### Q3.3
> [!INDICATION]
> Chercher l’instant où les recettes cumulées viennent juste de rembourser l’ensemble des dépenses.

> [!INDICATION]
> Déduire des ventes annuelles ce que coûte une année d’exploitation. Combien d’années de ce solde faut-il pour rembourser l’investissement ?

#### Solution

Sur le DR4, le croisement se lit un peu après 9 ans. On précise l’abscisse en résolvant l’égalité des deux fonctions affines, avec les montants en k€.

$$
\begin{aligned}
C(n) &= D(n) \\
nR &= I+nM \\
n(R-M) &= I \\
n &= \frac{I}{R-M} \\
&= \frac{18\,000}{2\,500-540} \\
&\approx \boxed{9{,}2\ \text{ans}}.
\end{aligned}
$$

Le solde est nul au seuil. Après 9 années complètes, il manque encore 360 k€. Après 10 années, le solde atteint déjà 1 600 k€. L’investissement est donc remboursé au cours de la **dixième année**, bien avant les 25 ans annoncés par le DT3.

$$
\begin{aligned}
C(25)-D(25) &= 25(R-M)-I \\
&= 25\times 1\,960-18\,000 \\
&= 31\,000.
\end{aligned}
$$

**Le projet est rentable sur sa durée de vie** avec les coûts et le tarif constants du sujet. Le solde final est de 31 000 k€.

> [!PIEGE]
> Diviser l’investissement par les seules recettes annuelles reviendrait à oublier la maintenance pendant toute la durée du remboursement.

## Partie 4 — Les éoliennes choisies conviennent-elles au regard des objectifs de la production visée ?

Le DR5 représente les transferts au sein d’une machine. Le DT4 identifie les organes et le DR6 donne la puissance du vent.

**Rappel de cours.** La forme d’une énergie décrit le phénomène physique qui la transporte. Sa qualification comme énergie primaire ou secondaire indique sa place dans la chaîne de transformation.

### Q4.1
> [!INDICATION]
> Observer ce qui circule dans chacune des trois liaisons visées par un trait plein. Peut-on y mesurer une vitesse de rotation et un couple, ou une tension et un courant ?

#### Solution

Sur les deux premières liaisons du DR5, un arbre transmet un couple en tournant. Sur la troisième, un câble relie la génératrice au convertisseur.

- **Rotor à pales → arbre principal** — Énergie mécanique.
- **Multiplicateur → génératrice** — Énergie mécanique.
- **Génératrice → convertisseur** — Énergie électrique.

Le multiplicateur modifie la vitesse de rotation. La génératrice assure la conversion de l’énergie mécanique en énergie électrique.

### Q4.2
> [!INDICATION]
> Au point A, chercher l’origine de la ressource. Au point B, se demander si l’énergie a déjà subi une transformation et si le consommateur final l’a reçue.

#### Solution

**En A, l’énergie est primaire.** L’énergie cinétique de l’air est disponible dans la nature avant transformation.

**En B, l’énergie est secondaire.** L’électricité injectée sur le réseau provient de la conversion de l’énergie du vent. Le consommateur n’a pas encore reçu cette électricité.

> [!METHODE]
> L’énergie du vent est à la fois mécanique par sa forme et primaire par son origine.

### Q4.3
> [!INDICATION]
> Suivre d’abord le trajet continu qui apporte de la puissance au réseau. Passer ensuite aux liaisons qui aboutissent à l’unité de contrôle-commande.

> [!INDICATION]
> À l’intérieur des grands blocs, repérer les deux trains d’engrenages et les deux parties de la génératrice. Distinguer les échanges de données des circuits hydrauliques.

#### Solution

**En rouge**, on relie A à B en suivant le chemin principal du DR5.

1. Vent → rotor à pales et moyeu → arbre principal.
2. Arbre principal → train épicycloïdal → train classique du multiplicateur.
3. Sortie du multiplicateur → rotor puis stator de la génératrice asynchrone → convertisseur → transformateur → réseau électrique.

**En vert**, on trace les deux liaisons de mesure des positions angulaires des pales et de la nacelle vers l’unité de contrôle-commande, ainsi que les liaisons entre cette unité et le groupe hydraulique, le système de lubrification, le convertisseur et le transformateur.

Les circuits hydrauliques et la liaison de lubrification du multiplicateur restent en noir.

> [!METHODE]
> Pour trancher entre deux tracés, nommer la grandeur transmise. Une position angulaire mesurée est une information. Un couple qui entraîne un arbre en rotation transfère de l’énergie.

### Q4.4
> [!INDICATION]
> Sur le DR6, la vitesse est portée en abscisse. Repérer sa valeur entre deux graduations puis effectuer une lecture graphique en deux étapes.

#### Solution

Partir de 5,5 m/s, monter verticalement jusqu’à la courbe puis rejoindre horizontalement l’axe de gauche. Le point de fonctionnement est donné par

$$
\begin{aligned}
v &= 5{,}5\ \mathrm{m\,s^{-1}}, \\
P_v &\approx \boxed{1\,000\ \mathrm{kW}}.
\end{aligned}
$$

Le vent fournit donc environ 1 MW par machine avant les pertes de conversion.

### Q4.5
> [!INDICATION]
> Associer les noms des cinq blocs grisés du DR5 aux désignations du DT4. Pour passer d’un pourcentage à une fraction de puissance conservée, diviser par cent.

#### Solution

Les rendements à reporter dans les cases grisées du DR5 proviennent du DT4.

- **Pales** (repère 17) — 0,80.
- **Multiplicateur de vitesse** (repère 13) — 0,85.
- **Génératrice asynchrone** (repère 10) — 0,90.
- **Convertisseur** (repère 18) — 0,99.
- **Transformateur** (repère 21) — 0,95.

Le multiplicateur restitue 85 kW pour 100 kW reçus. Le rendement indiqué couvre à lui seul les deux trains d’engrenages.

### Q4.6
> [!INDICATION]
> La sortie d’un bloc alimente le bloc suivant. Partir d’une puissance symbolique et écrire ce qui reste après deux blocs. Généraliser à toute la chaîne.

> [!INDICATION]
> Passer ensuite de la puissance électrique moyenne d’une machine à son énergie annuelle. Vérifier à quel côté de la chaîne se rapporte la valeur de 1 MW.

#### Solution

Un rendement est le rapport des puissances de sortie et d’entrée. Pour les puissances $P_1$ après les pales et $P_2$ après le multiplicateur, on a

$$
\begin{aligned}
P_1 &= \eta_p P_v, \\
P_2 &= \eta_m P_1 \\
&= \eta_m\eta_p P_v.
\end{aligned}
$$

Les cinq rendements se multiplient le long de la chaîne de puissance.

$$
\begin{aligned}
\eta &= \eta_p\,\eta_m\,\eta_g\,\eta_c\,\eta_t \\
&= 0{,}80\times 0{,}85\times 0{,}90\times 0{,}99\times 0{,}95 \\
&= 0{,}575586 \\
&\approx \boxed{57{,}6\,\%}.
\end{aligned}
$$

Pour 1 MW en entrée, on conserve toutes les décimales du rendement en calculant l’énergie annuelle.

$$
\begin{aligned}
E_1 &= \eta P_v t \\
&= 0{,}575586\times 1\times 8\,760\ \mathrm{MWh} \\
&\approx \boxed{5\,042\ \mathrm{MWh}}.
\end{aligned}
$$

Avec le rendement arrondi à 0,576 dès le départ, on obtient 5 045,76 MWh, soit **5 046 MWh**.

> [!PIEGE]
> La puissance d’entrée est ici une moyenne imposée pour l’année. Appliquer en plus le facteur de charge régional reviendrait à mélanger deux estimations distinctes.

### Q4.7
> [!INDICATION]
> Changer d’échelle avant la comparaison. La prévision concerne le parc entier. Pour quantifier l’écart, prendre la prévision comme référence.

#### Solution

Sans arrondi intermédiaire, la production annuelle des cinq machines vaut

$$
\begin{aligned}
E_{\text{parc}} &= 5\eta P_v t \\
&\approx \boxed{25\,211\ \mathrm{MWh}}.
\end{aligned}
$$

L’écart relatif à la prévision s’obtient en rapportant l’écart de production à la valeur annoncée.

$$
\begin{aligned}
\varepsilon &= \frac{E_{\text{parc}}-E_{\text{prévu}}}{E_{\text{prévu}}} \\
&\approx \frac{25\,211-25\,000}{25\,000} \\
&\approx 0{,}84\,\%.
\end{aligned}
$$

En reprenant 5 046 MWh par machine, on trouve **25 230 MWh**, soit un écart de 0,92 %. **L’estimation du bureau d’études de 25 000 MWh par an est cohérente avec ce modèle.**

L’estimation de Q2.1 utilise un facteur de charge régional appliqué à la puissance nominale. La puissance moyenne du vent et les rendements de la machine fournissent ici une estimation propre au site.

## Partie 5 — Le mât des éoliennes peut-il résister aux actions mécaniques qu’il subit tout en limitant son impact environnemental ?

On localise les contraintes du vent sur le mât avant d’envisager une économie d’acier.

**Rappel de cours.** Dans le modèle plan, le moment d’une force en un point a pour valeur absolue l’intensité de la force multipliée par son bras de levier. Au-delà de sa limite d’élasticité, l’acier risque de garder une déformation permanente.

### Q5.1
> [!INDICATION]
> Imaginer la déformée du mât sous une poussée horizontale appliquée près du sommet.

#### Solution

Les forces horizontales du vent sur le rotor et sur le mât tendent à courber le mât encastré dans sa fondation. La sollicitation principale est la **flexion**.

Sous l’effet de cette courbure, les fibres longitudinales d’un côté s’allongent et celles du côté opposé se raccourcissent.

### Q5.2
> [!INDICATION]
> Pour une même poussée sur le rotor, comparer les distances entre sa ligne d’action et différentes sections du mât. Repérer ensuite les zones sur le DR7.

#### Solution

En descendant vers la fondation, le bras de levier de la poussée sur le rotor augmente. Le vent agit aussi sur toute la partie du mât située au-dessus de la section étudiée.

Le moment de flexion est donc maximal au pied. La simulation du DR7 désigne la **zone 1**, à entourer sur le mât isolé.

> [!PIEGE]
> Le déplacement le plus grand peut se situer en tête, alors que la contrainte maximale se situe au pied.

### Q5.3
> [!INDICATION]
> Comparer la limite du matériau à la contrainte maximale simulée. Contrôler les exposants avant de faire le quotient.

#### Solution

On exprime les deux contraintes dans la même unité. Leur quotient mesure la marge par rapport à la limite d’élasticité.

$$
\begin{aligned}
s &= \frac{R_e}{\sigma_{\max}} \\
&= \frac{6{,}204\times 10^8}{7{,}056\times 10^7} \\
&= \frac{620{,}4}{70{,}56} \\
&\approx \boxed{8{,}8}.
\end{aligned}
$$

Le rapport reste le même en passant des Pa aux MPa. Le coefficient est sans dimension.

### Q5.4
> [!INDICATION]
> Le nombre indiqué comme suffisant par l’énoncé est-il un minimum ou un maximum ? Justifier la conclusion pour le chargement simulé.

#### Solution

Le coefficient obtenu, 8,8, dépasse le minimum de 3. **Le mât est correctement dimensionné pour la flexion sous le vent étudié.**

Vérifions aussi la contrainte limite associée au coefficient demandé.

$$
\begin{aligned}
\sigma_{\text{lim}} &= \frac{R_e}{s_{\min}} \\
&= \frac{620{,}4}{3}\ \mathrm{MPa} \\
&= 206{,}8\ \mathrm{MPa}.
\end{aligned}
$$

La contrainte simulée de 70,56 MPa reste inférieure à cette valeur.

### Q5.5
> [!INDICATION]
> Imaginer une coupe horizontale du tube creux. Quelles dimensions influent sur la quantité d’acier ? Utiliser la localisation obtenue en Q5.2.

#### Solution

Deux modifications peuvent réduire la quantité d’acier.

- **Réduire l’épaisseur de la paroi** dans les zones les moins sollicitées.
- **Réduire progressivement le diamètre vers le sommet** en conservant une base plus large, ce qui donne un mât conique.

Chaque géométrie modifiée nécessite une nouvelle vérification en flexion avec un coefficient de sécurité d’au moins 3.

La première solution permet de conserver le diamètre extérieur. La seconde rapproche une partie de l’acier de l’axe, ce qui réduit la résistance à la flexion à épaisseur identique.

### Q5.6
> [!INDICATION]
> Quel mât représente 100 % dans la comparaison ? Relier ensuite l’écart de volume aux ressources nécessaires et aux achats du constructeur.

#### Solution

Le volume économisé est rapporté au volume initial du mât cylindrique.

$$
\begin{aligned}
\Delta V &= V_{\text{cyl}}-V_{\text{con}} \\
&= (34{,}7-27{,}78)\ \mathrm{m^3} \\
&= 6{,}92\ \mathrm{m^3}, \\
g_V &= \frac{\Delta V}{V_{\text{cyl}}} \\
&= \frac{6{,}92}{34{,}7} \\
&\approx \boxed{19{,}94\,\%}.
\end{aligned}
$$

La forme conique économise **environ 20 % d’acier**. Le pilier **environnemental** est concerné par la réduction des ressources extraites et de l’acier à produire. Le pilier **économique** l’est par la diminution des achats de matière première.

À masse volumique identique, la masse varie comme le volume. L’économie sur le coût total dépend aussi de la fabrication.

> [!PIEGE]
> Le terme « par rapport à la solution cylindrique » fixe le dénominateur. Diviser par le volume conique donnerait le supplément nécessaire pour revenir au cylindre.

## Partie 6 — Comment surveiller à distance et de façon fiable le fonctionnement des éoliennes ?

On étudie le réseau d’un site puis le codage d’une mesure.

**Rappel de cours.** Une adresse IPv4 comprend quatre octets. Les bits à 1 du masque identifient la partie réseau. Dans un entier binaire non signé, le bit de droite a pour poids une unité et ce poids double à chaque déplacement vers la gauche.

### Q6.1
> [!INDICATION]
> Comparer les adresses du serveur et du routeur côté LAN. Quels octets le masque impose-t-il de conserver ?

#### Solution

Le masque 255.255.255.0 du DR8 comporte 24 bits à 1. On garde les trois premiers octets de l’adresse du serveur. Dans le réseau 210.119.73.0/24, le routeur côté LAN utilise 210.119.73.1 et le serveur 210.119.73.5. Voici **cinq adresses distinctes disponibles**.

- **E1** — 210.119.73.11
- **E2** — 210.119.73.12
- **E3** — 210.119.73.13
- **E4** — 210.119.73.14
- **E5** — 210.119.73.15

Toute autre série de cinq adresses libres et distinctes dans ce réseau convient aussi.

> [!PIEGE]
> L’interface WAN du routeur appartient à un autre réseau. Son adresse ne fournit pas le préfixe des éoliennes.

### Q6.2
> [!INDICATION]
> Compter les combinaisons du dernier octet, puis distinguer les adresses réservées au fonctionnement du sous-réseau et celles des équipements visibles.

#### Solution

Les huit bits du dernier octet donnent 256 combinaisons, de 0 à 255. Deux valeurs ont un usage particulier.

- **Adresses réservées** — Une pour le réseau (210.119.73.0) et une pour la diffusion (210.119.73.255).
- **Adresses des équipements** — Cinq pour les éoliennes E1 à E5, une pour le serveur et une pour le routeur côté LAN.

Le commutateur n’a pas d’adresse de gestion indiquée. L’interface WAN n’utilise pas d’adresse de ce sous-réseau.

$$
\begin{aligned}
N_{\text{libres}} &= 2^8-2-(5+1+1) \\
&= \boxed{247}.
\end{aligned}
$$

Le site dispose de **247 adresses supplémentaires**.

### Q6.3
> [!INDICATION]
> Aligner les huit chiffres binaires sur les huit puissances de deux en partant de la droite.

> [!INDICATION]
> Après le décodage, relire le facteur d’échelle entre la valeur stockée et la grandeur physique. Déterminer dans quel sens l’appliquer.

#### Solution

On associe à chaque bit son poids.

$$
\begin{array}{l|rrrrrrrr}
\text{Rang} & 7 & 6 & 5 & 4 & 3 & 2 & 1 & 0 \\
\hline
\text{Poids} & 128 & 64 & 32 & 16 & 8 & 4 & 2 & 1 \\
\text{Bit reçu} & 0 & 1 & 1 & 0 & 1 & 0 & 0 & 1
\end{array}
$$

Dans l’octet 01101001, les bits de rangs 6, 5, 3 et 0 sont à 1.

$$
\begin{aligned}
N &= 2^6+2^5+2^3+2^0 \\
&= 64+32+8+1 \\
&= \boxed{105}.
\end{aligned}
$$

L’octet code la fréquence en dixièmes de tour par minute.

$$
\begin{aligned}
f &= \frac{N}{10}\ \mathrm{tr\,min^{-1}} \\
&= \boxed{10{,}5\ \mathrm{tr\,min^{-1}}}.
\end{aligned}
$$

Le résultat est bien compris entre les fréquences de fonctionnement de 7,5 et 13,2 tr/min indiquées dans le DTS1.

### Q6.4
> [!INDICATION]
> Traiter séparément le nombre de machines à surveiller et le nombre de valeurs que peut prendre une mesure.

> [!INDICATION]
> Pour la mesure, calculer le code nécessaire à la vitesse maximale et la variation de vitesse correspondant à une unité du code.

#### Solution

**Surveillance des sites.** Les vingt parcs regroupent 100 machines. Chaque LAN a encore 247 adresses disponibles. Le serveur local rassemble les mesures et le routeur assure la liaison à distance. L’adressage convient si le poste central peut identifier et joindre chaque site.

**Codage de la vitesse.** L’octet non signé possède 256 valeurs et son plus grand code vaut 255. Pour une vitesse exprimée en tr/min, le codage impose

$$
\begin{aligned}
N_{\text{requis}} &= 10\times 13{,}2 \\
&= 132.
\end{aligned}
$$

Le code requis tient dans l’octet. La plage représentable va de 0 à 25,5 tr/min et l’écart entre deux codes successifs est de 0,1 tr/min. **La plage et la résolution demandées sont couvertes.**

> [!PIEGE]
> Le codage permet de distinguer deux vitesses distantes de 0,1 tr/min. L’exactitude de la mesure dépend également du capteur.

## Partie spécifique — Architecture et construction

## Partie A — La structure est-elle stable sous l’effet du poinçonnement ?

On étudie **une seule éolienne et sa fondation**. Son poids détermine la pression exercée sur le sol.

**Rappel de cours.** La masse d’un solide homogène est le produit de son volume et de sa masse volumique. Le poids est une force. Pour une charge uniforme, la pression est le quotient de la force par la surface chargée. Un pascal correspond à un newton par mètre carré.

### QA.1
> [!INDICATION]
> Quelle masse du DTS1 faut-il compter plusieurs fois ?

#### Solution

Le DTS1 donne les masses en tonnes. On convertit aussi en kg en prévision du calcul du poids.

- **Pales** — Trois pales de 8,3 t chacune, soit 24 900 kg au total.
- **Nacelle** — Une nacelle de 72 t, soit 72 000 kg.
- **Mât** — Un mât de 210 t, soit 210 000 kg.

Hors fondation, on obtient

$$
\begin{aligned}
m_{\text{éol}} &= 3m_{\text{pale}}+m_{\text{nacelle}}+m_{\text{mât}} \\
&= (3\times 8{,}3+72+210)\ \mathrm{t} \\
&= \boxed{306{,}9\ \mathrm{t}}.
\end{aligned}
$$

On retient donc **306 900 kg** pour l’ensemble des composants indiqués.

### QA.2
> [!INDICATION]
> Séparer les trois solides de la vue de côté du DTS2. Relever les hauteurs et les diamètres, puis passer aux rayons.

> [!INDICATION]
> Pour le tronc de cône, conserver le terme qui contient les deux rayons. Additionner les volumes avant d’utiliser la masse volumique.

#### Solution

On lit la coupe du DTS2 de haut en bas.

- **Cylindre supérieur** ($V_1$) — Diamètre de 4,50 m et hauteur de 1,20 m.
- **Tronc de cône** ($V_2$) — Diamètres des bases de 4,50 m et 18,50 m. Hauteur de 0,80 m.
- **Cylindre inférieur** ($V_3$) — Diamètre de 18,50 m et hauteur de 1,20 m.

Après division des diamètres par deux, le petit rayon $r$ vaut 2,25 m et le grand rayon $R$ vaut 9,25 m. On note $H$ la hauteur commune aux deux cylindres et $h$ celle du tronc de cône.

$$
\begin{aligned}
V_1 &= \pi r^2 H \\
&= \pi\times 2{,}25^2\times 1{,}20\ \mathrm{m^3} \\
&\approx \boxed{19{,}1\ \mathrm{m^3}}, \\
V_2 &= \frac{\pi h}{3}(R^2+r^2+Rr) \\
&= \frac{0{,}80\pi}{3}(9{,}25^2+2{,}25^2+9{,}25\times 2{,}25)\ \mathrm{m^3} \\
&\approx \boxed{93{,}4\ \mathrm{m^3}}, \\
V_3 &= \pi R^2 H \\
&= \pi\times 9{,}25^2\times 1{,}20\ \mathrm{m^3} \\
&\approx \boxed{322{,}6\ \mathrm{m^3}}.
\end{aligned}
$$

On multiplie le volume total non arrondi par la masse volumique de 2 700 kg/m³. Pour passer des kg aux tonnes, on divise par 1 000.

$$
\begin{aligned}
V_{\text{fond}} &= V_1+V_2+V_3 \\
&\approx \boxed{435{,}006\ \mathrm{m^3}}, \\
m_{\text{fond}} &= \rho V_{\text{fond}} \\
&\approx 2\,700\times 435{,}006\ \mathrm{kg} \\
&\approx \boxed{1\,174\,516\ \mathrm{kg}} \\
&\approx \boxed{1\,174{,}52\ \mathrm{t}}.
\end{aligned}
$$

En additionnant les trois volumes déjà arrondis au dixième, on trouve 435,1 m³, d’où **1 174 770 kg**, soit **1 174,77 t**.

> [!METHODE]
> Deux cylindres de même hauteur que le tronc de cône, l’un de rayon 2,25 m et l’autre de rayon 9,25 m, ont des volumes voisins de 12,7 et 215 m³. Le volume du tronc de cône doit être compris entre ces bornes.

### QA.3
> [!INDICATION]
> Définir le système qui pèse sur le sol. Additionner ses masses dans la même unité puis appliquer l’accélération de la pesanteur.

#### Solution

La masse totale de la structure est d’environ 1 481 416 kg. On applique l’accélération de la pesanteur de 9,81 m/s² puis on divise la force en newtons par 1 000 pour l’exprimer en kN.

$$
\begin{aligned}
P_V &= (m_{\text{fond}}+m_{\text{éol}})g \\
&\approx \frac{(1\,174\,516+306\,900)\times 9{,}81}{1\,000}\ \mathrm{kN} \\
&\approx \boxed{14\,533\ \mathrm{kN}}.
\end{aligned}
$$

La force est verticale et dirigée vers le bas. Avec la masse de fondation issue des volumes arrondis, on obtient **14 535 kN**.

> [!METHODE]
> Pour vérifier le calcul, multiplier directement la masse en tonnes par 9,81. Une tonne pèse ici 9,81 kN.

### QA.4
> [!INDICATION]
> Chercher une action météorologique et une autre liée à l’occupation occasionnelle de l’ouvrage.

#### Solution

- Une **charge climatique** s’ajoute quand de la neige ou de la glace s’accumule sur les éléments de l’éolienne.
- Une **charge d’exploitation** apparaît lorsque du personnel et du matériel de maintenance se trouvent dans le mât ou la nacelle.

Ces deux actions varient au cours du temps, à la différence du poids propre.

### QA.5
> [!INDICATION]
> Repérer sur le DTS2 la face en contact avec le sol.

> [!INDICATION]
> Relever la charge imposée pour la suite. La convertir en newtons avant de diviser par une aire en mètres carrés.

#### Solution

La seule face d’appui est le disque de diamètre 18,5 m sous le cylindre $V_3$. Les autres volumes chargent cette base sans augmenter l’aire de contact.

$$
\begin{aligned}
S &= \frac{\pi D^2}{4} \\
&= \frac{\pi\times 18{,}5^2}{4}\ \mathrm{m^2} \\
&\approx \boxed{268{,}8\ \mathrm{m^2}}.
\end{aligned}
$$

On prend la charge imposée de 15 000 kN, soit 15 000 000 N. Sous l’hypothèse d’une répartition uniforme,

$$
\begin{aligned}
\sigma &= \frac{P_V}{S} \\
&= \frac{15\,000\,000}{\pi\times 9{,}25^2}\ \mathrm{Pa} \\
&\approx 55\,803\ \mathrm{Pa} \\
&\approx \boxed{0{,}056\ \mathrm{MPa}}.
\end{aligned}
$$

Un MPa vaut un million de pascals. On garde 0,055803 MPa pour la suite.

> [!PIEGE]
> La charge forfaitaire imposée à partir de QA.5 remplace ici la valeur de QA.3. Elle doit aussi être utilisée pour l’effort vertical minimal de QB.2.

### QA.6
> [!INDICATION]
> Former un rapport sans dimension en plaçant la contrainte admissible au numérateur. Utiliser la valeur non arrondie de la pression pour vérifier la marge.

#### Solution

Avec la contrainte conservée avant arrondi et la contrainte admissible de 0,3 MPa,

$$
\begin{aligned}
s &= \frac{\sigma_{\text{adm}}}{\sigma} \\
&\approx \frac{0{,}3}{0{,}055803} \\
&\approx \boxed{5{,}38}.
\end{aligned}
$$

Ce coefficient est supérieur au minimum de 2. **La fondation vérifie le critère de poinçonnement pour la charge étudiée.**

On peut aussi calculer la pression limite pour le coefficient minimal.

$$
\begin{aligned}
\sigma_{\text{lim}} &= \frac{\sigma_{\text{adm}}}{s_{\min}} \\
&= \frac{0{,}3}{2}\ \mathrm{MPa} \\
&= 0{,}15\ \mathrm{MPa}.
\end{aligned}
$$

La pression exercée, voisine de 0,056 MPa, reste inférieure à 0,15 MPa. Si l’on calcule le coefficient avec cette pression arrondie, on trouve environ 5,36 et la conclusion est inchangée.

## Partie B — La structure est-elle stable sous l’effet du glissement ?

On compare la traînée aérodynamique à la résistance par frottement sous la fondation.

**Rappel de cours.** Dans le modèle du sujet, la résistance au glissement est proportionnelle à l’effort vertical. Le coefficient de proportionnalité est la tangente de l’angle de frottement.

### QB.1
> [!INDICATION]
> Lire le maximum dans le cercle du DTS3. Convertir la vitesse dans l’unité de l’axe horizontal du DTS4 avant de la reporter sur la courbe.

#### Solution

Dans le cercle du DTS3, le maximum local est **140 km/h**. Un kilomètre représente 1 000 m et une heure 3 600 s.

$$
\begin{aligned}
v_{\max} &= 140\times\frac{1\,000}{3\,600}\ \mathrm{m\,s^{-1}} \\
&\approx \boxed{38{,}9\ \mathrm{m\,s^{-1}}}.
\end{aligned}
$$

La verticale proche de $39\ \mathrm{m\,s^{-1}}$ coupe la courbe de traînée un peu avant le point d’abscisse 40. En reportant l’ordonnée sur l’axe des efforts, on retient **$H\approx 600\ \mathrm{kN}$**.

Deux graduations principales de l’axe des efforts sont séparées de 200 kN. La lecture reste approchée.

> [!PIEGE]
> La vitesse de coupure de la production ne limite pas la vitesse des rafales. Le vent continue d’exercer un effort sur une machine arrêtée.

### QB.2
> [!INDICATION]
> Prendre d’abord le coefficient égal à l’unité. Calculer le seuil dans la même unité que l’effort horizontal.

> [!INDICATION]
> Isoler ensuite le coefficient positif au dénominateur de l’inégalité. Respecter le sens d’arrondi demandé.

#### Solution

On règle la calculatrice en degrés et on garde l’effort vertical minimal de 15 000 kN.

Sans coefficient de sécurité, la résistance au glissement vaut

$$
\begin{aligned}
H_{\text{lim}} &= P_{V,\min}\tan\delta \\
&= 15\,000\tan(25^\circ)\ \mathrm{kN} \\
&\approx \boxed{6\,995\ \mathrm{kN}}.
\end{aligned}
$$

L’effort de 600 kN reste inférieur à cette limite. **Le non-glissement est vérifié.** Avec le coefficient de sécurité, l’inégalité imposée est

$$
H<\frac{H_{\text{lim}}}{\gamma}.
$$

Le rapport limite vaut

$$
\begin{aligned}
\gamma_{\text{lim}} &= \frac{H_{\text{lim}}}{H} \\
&\approx \frac{6\,995}{600} \\
&\approx 11{,}66.
\end{aligned}
$$

L’entier inférieur demandé est **$\gamma=11$**.

On peut le vérifier directement. En divisant 6 995 kN par 11, on obtient environ 636 kN, encore au-dessus des 600 kN appliqués. En divisant par 12, il ne resterait qu’environ 583 kN.

### QB.3
> [!INDICATION]
> Comment évoluent la pression et la résistance par frottement si l’on retire du béton sans changer la surface d’appui ?

#### Solution

Au poinçonnement, la limite de 0,15 MPa obtenue en QA.6 est environ 2,7 fois la contrainte calculée. Au glissement, le rapport de la résistance à l’effort appliqué est proche de 11,7. Ces deux contrôles laissent une marge.

**Une piste consiste à conserver le diamètre de la base et à étudier une réduction de l’épaisseur de béton.**

- **Charge verticale moindre** — À surface d’appui inchangée, la pression au contact diminue, ce qui favorise la tenue au poinçonnement.
- **Effort normal moindre** — La résistance par frottement diminue aussi, ce qui réduit la marge au glissement.

On économise du béton et les ressources nécessaires à sa fabrication. Il faut recalculer le poids de la variante et refaire les deux vérifications. L’étude ne traite pas le basculement.

> [!PIEGE]
> Le coefficient de sécurité ne permet pas de diviser directement l’épaisseur de béton par ce nombre. La masse de l’éolienne reste inchangée.

## Partie C — Le bruit généré par les éoliennes respecte-t-il la réglementation ?

Le DRS1 estime le bruit avant construction. Le DRS2 compare les mesures chez les riverains avant et après implantation.

**Rappel de cours.** Le niveau de puissance acoustique $L_W$ caractérise la source. Le niveau de pression acoustique $L_P$ décrit le bruit reçu en un point. L’émergence mesure l’augmentation du niveau ambiant par rapport au bruit de fond.

### QC.1
> [!INDICATION]
> Sur le DRS1, relier la source au point de réception. Identifier le côté opposé à l’angle droit et chercher dans le DTS1 la hauteur de la source.

#### Solution

Sur le DRS1, le sommet du mât, le pied du mât et le point de réception forment un triangle rectangle au pied du mât. Les côtés de l’angle droit mesurent 89 m et 500 m. Par le théorème de Pythagore,

$$
\begin{aligned}
D &= \sqrt{h_{\text{mât}}^2+d_{\text{sol}}^2} \\
&= \sqrt{89^2+500^2}\ \mathrm{m} \\
&\approx \boxed{507{,}9\ \mathrm{m}}.
\end{aligned}
$$

Inscrire **507,9 m** sur l’hypoténuse du DRS1. Cette distance dépasse bien les 500 m au sol.

> [!PIEGE]
> Le bruit est modélisé par une source au sommet du mât. La hauteur totale de 149,4 m en bout de pale ne correspond pas à cette source.

### QC.2
> [!INDICATION]
> Quelle partie de l’espace est disponible pour la propagation autour de la source ?

> [!INDICATION]
> Placer tout le quotient dans le logarithme décimal.

#### Solution

La source en hauteur rayonne sur une sphère complète, donc **$Q=1$**. À 4 m, la surface de cette sphère vaut environ 201 m². Le quotient est inférieur à 1 et son logarithme est négatif. Avec la distance en mètres, le niveau en dB(A) vaut

$$
\begin{aligned}
L_P(d) &= L_W+10\log_{10}\!\left(\frac{Q}{4\pi d^2}\right) \\
L_P(4) &= 102+10\log_{10}\!\left(\frac{1}{4\pi\times 4^2}\right) \\
&\approx 78{,}97.
\end{aligned}
$$

À 4 m, on obtient **79 dB(A)** à l’entier le plus proche.

> [!METHODE]
> De 1 à 4 m, la distance double deux fois. Le niveau doit perdre environ 12 dB(A) par rapport à la valeur de départ du DRS1.

### QC.3
> [!INDICATION]
> Partir des lignes déjà renseignées dans le DRS1 et repérer les doublements successifs. Vérifier la distance de la dernière ligne.

> [!INDICATION]
> Comparer la distance de QC.1 à celles du tableau. Pour le parc, chercher le cas qui surestime la contribution de chaque machine.

#### Solution

On part de 91 dB(A) à 1 m et on retranche 6 dB(A) à chaque doublement de distance. Le double de 256 m est 512 m. Pour les **516 m** du DRS1, on utilise la formule de propagation.

$$
\begin{aligned}
L_P(516) &= 102+10\log_{10}\!\left(\frac{1}{4\pi\times516^2}\right) \\
&\approx 36{,}75\ \mathrm{dB(A)}.
\end{aligned}
$$

$$
\begin{array}{r|r}
\text{Distance (m)} & \text{Niveau (dB(A))} \\
\hline
1 & 91 \\
2 & 85 \\
4 & 79 \\
8 & 73 \\
16 & 67 \\
32 & 61 \\
64 & 55 \\
128 & 49 \\
256 & 43 \\
516 & 37
\end{array}
$$

**Pour une machine**, on passe sous le seuil de 45 dB(A) entre 128 et 256 m. Chaque habitation se trouve à 500 m du pied au minimum. La distance minimale à la source est donc d’environ 507,9 m. À cette distance, la formule de QC.2 donne environ **36,9 dB(A)**.

**Pour le parc**, les intensités acoustiques s’ajoutent si les sources sont indépendantes. Placer les cinq machines à la distance minimale donne une majoration. Multiplier l’intensité par cinq ajoute $10\log_{10}(5)$ au niveau en décibels.

$$
\begin{aligned}
L_{\text{majorant}} &= L_P(D)+10\log_{10}(5) \\
&\approx 36{,}9+7{,}0 \\
&\approx 43{,}9\ \mathrm{dB(A)}.
\end{aligned}
$$

**Le bruit du parc seul reste inférieur à 45 dB(A) aux habitations** dans le modèle de propagation de l’énoncé.

> [!PIEGE]
> Additionner les intensités ne revient pas à multiplier le niveau en décibels par cinq.

### QC.4
> [!INDICATION]
> Repérer les mesures avec et sans les éoliennes, à la même vitesse de vent et pour la même période.

#### Solution

Le niveau ambiant inclut le parc en fonctionnement. Le résiduel correspond au bruit de fond. On calcule leur différence en dB(A).

$$
E=L_{\text{ambiant}}-L_{\text{résiduel}}.
$$

Par exemple, à 5 m/s de jour, la différence vaut

$$
\begin{aligned}
E_{\text{jour}} &= 46{,}8-44{,}5 \\
&= 2{,}3\ \mathrm{dB(A)}.
\end{aligned}
$$

On complète les bilans du DRS2 en dB(A).

- **3 m/s** — De jour, 44,3 − 43,4 donne **0,9**. De nuit, 43,2 − 42,4 donne **0,8**.
- **5 m/s** — De jour, 46,8 − 44,5 donne **2,3**. De nuit, 43,5 − 41,7 donne **1,8**.
- **7 m/s** — De jour, 49,1 − 47,9 donne **1,2**. De nuit, 46,8 − 45,7 donne **1,1**.
- **9 m/s** — De jour, 52,2 − 51,4 donne **0,8**. De nuit, 47,6 − 47,1 donne **0,5**.

Les cases à remplir sont celles de 5 et 7 m/s le jour, puis de 3 et 7 m/s la nuit.

### QC.5
> [!INDICATION]
> Comparer le maximum de chaque période à la limite qui lui est propre.

#### Solution

Les deux émergences maximales sont obtenues pour un vent de 5 m/s. Elles sont calculées à partir des niveaux ambiants et résiduels mesurés.

- **De jour, de 7 h à 22 h**, le maximum de 2,3 dB(A) est inférieur à la limite de 5 dB(A).
- **De nuit, de 22 h à 7 h**, le maximum de 1,8 dB(A) est inférieur à la limite de 3 dB(A).

**Les limites d’émergence du sujet sont respectées** à l’habitation étudiée pour les quatre vitesses de vent mesurées.

La marge est de 2,7 dB(A) le jour et de 1,2 dB(A) la nuit. La période nocturne est la plus proche de sa limite, même si son émergence maximale est plus faible.

> [!PIEGE]
> À 9 m/s de jour, le bruit ambiant atteint 52,2 dB(A), mais le bruit de fond est déjà de 51,4 dB(A). Le niveau ambiant le plus élevé ne donne donc pas l’émergence la plus élevée.

### QC.6
> [!INDICATION]
> Pour le projet non conforme, agir sur la source du bruit pendant les périodes critiques. Quelle en sera la contrepartie ?

#### Solution

Pour le projet non conforme, on peut **programmer un bridage acoustique** pendant les plages horaires et pour les vitesses de vent qui entraînent un dépassement. On réduit la vitesse de rotation des pales pour diminuer le bruit aérodynamique, avec un arrêt ponctuel si nécessaire. Cette mesure réduit la production. De nouveaux relevés permettent de vérifier l’émergence après réglage.

Pour fixer les conditions de bridage, il faut les mesures du projet non conforme. Le DRS2 décrit l’autre projet.

## Bilan

**Trois vérifications à retenir**

- **Identifier le périmètre du calcul.** La production de 23 126,4 MWh vient du facteur de charge régional. L’étude des rendements confirme l’hypothèse de 25 000 MWh du modèle financier. Les deux calculs portent sur le parc entier.
- **Relier la marge à la modification proposée.** Pour le mât, conserver de la matière là où la flexion est forte. Pour la fondation, vérifier à nouveau le glissement après un allègement, même si la pression sur le sol baisse.
- **Comparer des grandeurs de même nature.** La surveillance demande de vérifier à la fois la plage et le pas de codage. En acoustique, distinguer le bruit propre au parc de l’émergence mesurée à vent égal.

**Pour s’entraîner**, refaire Q3.3, QB.2 et QC.5 en écrivant d’abord la condition limite. On doit retrouver une rentabilité au cours de la dixième année, un coefficient entier de 11 contre le glissement et des émergences conformes de jour comme de nuit.
