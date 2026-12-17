# Bac technologique STI2D — Bac STI2D ITEC 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/11f62323d28dc01929faaa479c89a43cbf3ce8c2#diff-718b088e282fef6231462292ab93be9edb2bc7f645104269783362b0a5c983b9) |

## Présentation du sujet

Le CIME de Troyes associe une structure artificielle d’escalade de 18 m à une aire multisports adaptée au handisport. L’épreuve de quatre heures se compose de deux parties indépendantes, à traiter sur des copies séparées. La calculatrice est autorisée dans les conditions précisées en première page et les documents réponses sont à rendre.

- **Partie commune (12 points, 2 h 30 indicatives).** Les cinq études portent sur le transport d’une délégation, l’éco-conception d’un poteau, le traitement de l’air, le plancher lumineux et les communications entre équipements. Les premières questions sur le transport, les volumes et les adresses IPv4 rapportent des résultats exploitables dans la suite.
- **Partie spécifique ITEC (8 points, 1 h 30 indicative).** Le choix du matériau du mousqueton commence par une étude en traction, puis le modèle par éléments finis précise la contrainte locale. L’étude de la caméra associe lecture d’un schéma cinématique, trigonométrie et rapport de réduction. Repérer d’abord les cotes du plan et les axes des deux pivots.

Les sous-questions demandent souvent d’extraire une donnée d’un document technique, de calculer une grandeur avec son unité, puis de la comparer à un seuil. Conserver les valeurs intermédiaires dans la calculatrice évite de propager les arrondis. Revenir en fin de partie sur les documents réponses pour y reporter les résultats.

## Partie commune

## Partie 1 — Comment le projet du complexe sportif « CIME » s’inscrit-il dans une démarche de développement durable ?

Les trois piliers portent sur les effets environnementaux, sociaux et économiques. Pour chiffrer le transport, les consommations **par véhicule**, **par passager** et **pour la délégation** correspondent à trois périmètres de calcul.

**Rappel de cours.** L’énergie finale est celle livrée à l’usager. L’énergie primaire est celle mobilisée en amont, avant les transformations. Pour un rendement $\eta$ inférieur à 1, l’énergie primaire nécessaire est $E_{\mathrm p}=E_{\mathrm f}/\eta$.

### Q1.1

> [!INDICATION]
> Dans la mise en situation et le DT1, repérer un effet sur les ressources ou les émissions, un effet sur l’accès au sport et un effet sur l’activité du territoire.

#### Solution

- **Environnement.** Privilégier des matériaux approvisionnés en circuits courts réduit les distances de livraison et les émissions associées au transport pendant la construction.
- **Société.** Les terrains et les aménagements accessibles permettent de développer le handisport et de faire pratiquer plusieurs sports à des personnes en situation de handicap.
- **Économie.** L’accueil de stages et de compétitions donne du travail aux activités locales d’hébergement, de restauration et de tourisme.

### Q1.2

> [!INDICATION]
> Ramener les deux consommations moyennes à 1 km, puis les appliquer à la longueur du trajet. Conserver l’unité correspondant à l’énergie de chaque véhicule.

#### Solution

Pour un véhicule parcourant une distance $d$, on multiplie sa consommation aux 100 km par $d/(100\ \mathrm{km})$. Ici, le trajet représente 1,86 fois la distance de référence.

| Véhicule | Consommation pour 1 km | Consommation pour 186 km |
|---|---:|---:|
| Car | 0,305 L | $0{,}305\times186$, soit **56,73 L** |
| Van électrique | 0,208 kWh | $0{,}208\times186$, soit **38,688 kWh** |

### Q1.3

> [!INDICATION]
> Diviser l’effectif par la capacité individuelle. Retenir le plus petit entier qui laisse suffisamment de places, puis appliquer le prix unitaire à la consommation totale du parc.

#### Solution

Un car offre 61 places. Deux cars offrent 122 places, ce qui permet d’emmener toute la délégation. Les vans offrent sept places chacun, et 91 est un multiple de sept. Il faut donc **2 cars** ou **13 vans**.

Pour chaque solution, on multiplie le nombre de véhicules par la consommation d’un véhicule sur 186 km, puis par le coût du litre ou du kilowattheure.

| Mode | Consommation de la flotte sur le trajet | Application du prix unitaire | Coût énergétique |
|---|---:|---:|---:|
| Cars | 113,46 L | $113{,}46\times1{,}90$ | **215,57 €** |
| Vans | 502,944 kWh | $502{,}944\times0{,}2062$ | **103,71 €** |

> [!METHODE]
> Pour dimensionner un parc, arrondir le nombre de véhicules vers le haut. Pour un prix, arrondir au centime à la fin du calcul.

### Q1.4

> [!INDICATION]
> Convertir le gazole consommé par kilomètre en énergie finale avec son équivalent en kWh par litre. Pour remonter en amont du raffinage, identifier le membre du rapport où se trouve l’énergie primaire.

> [!INDICATION]
> Pour le résultat par passager, comparer un véhicule rempli à la moyenne sur les véhicules effectivement mobilisés.

#### Solution

Le car utilise $c=0{,}305\ \mathrm{L\,km^{-1}}$ et un litre correspond à $e_{\mathrm{gazole}}=9{,}82\ \mathrm{kWh\,L^{-1}}$. Le produit donne 2,9951 kWh d’énergie finale par kilomètre. Le rendement du raffinage vaut 0,94, donc la consommation primaire par kilomètre est

$$
e_{\mathrm{p,car}}=\frac{c\,e_{\mathrm{gazole}}}{\eta}
$$

$$
\boxed{e_{\mathrm{p,car}}\approx3{,}186\ \mathrm{kWh_{ep}\,km^{-1}}}
$$

Le tableau de l’énoncé fournit déjà la consommation primaire du van, soit 0,71 kWhₑₚ/km. À pleine capacité, on divise la consommation kilométrique par le nombre de places. Pour le transport étudié, on divise la consommation kilométrique de l’ensemble des véhicules par les 91 personnes.

| Mode | À pleine capacité (kWhₑₚ/km/passager) | Pour la délégation (kWhₑₚ/km/passager) |
|---|---:|---:|
| Cars | $3{,}186/61\approx 0{,}0522$ | $2\times3{,}186/91\approx 0{,}0700$ |
| Vans | $0{,}71/7\approx 0{,}1014$ | $13\times0{,}71/91\approx 0{,}1014$ |

> [!PIEGE]
> Le quotient par 61 suppose toutes les places du car occupées. La flotte de deux cars offre 122 places pour 91 personnes, ce qui augmente la consommation moyenne par personne.

### Q1.5

> [!INDICATION]
> Partir du résultat par kilomètre d’un véhicule. Combien de kilomètres l’ensemble des véhicules de chaque mode parcourt-il sur cet aller ?

#### Solution

On multiplie la consommation kilométrique par la distance $d$ parcourue par chaque véhicule et par le nombre $n$ de véhicules.

$$
E_{\mathrm p}=n\,d\,e_{\mathrm p}
$$

Les cars cumulent 372 véhicules-kilomètres, les vans 2 418. En conservant la consommation primaire par kilomètre du car sans l’arrondir, on obtient les valeurs suivantes.

| Mode | Application (kWhₑₚ) | Énergie primaire totale |
|---|---:|---:|
| Cars | $2\times186\times0{,}305\times9{,}82/0{,}94$ | **1 185,29 kWhₑₚ** |
| Vans | $13\times186\times0{,}71$ | **1 716,78 kWhₑₚ** |

### Q1.6

> [!INDICATION]
> Placer les trois critères dans un tableau. Pour les émissions, appliquer le facteur par kilomètre à l’ensemble des véhicules sur le trajet. Vérifier le périmètre d’émissions donné par l’énoncé.

#### Solution

Pour les cars, le facteur de 1 409 g éq. CO₂/km s’applique aux 372 véhicules-kilomètres, soit 524 148 g éq. CO₂. Le facteur donné pour les vans est nul en phase d’utilisation.

| Critère pour le trajet de la délégation | Cars | Vans électriques |
|---|---:|---:|
| Coût énergétique | 215,57 € | **103,71 €** |
| Consommation d’énergie primaire | **1 185,29 kWhₑₚ** | 1 716,78 kWhₑₚ |
| Émissions de GES en phase d’utilisation | 524,15 kg éq. CO₂ | **0 kg éq. CO₂** |

**Le van électrique est le choix économique sur le poste énergie et le plus favorable pour les émissions en utilisation.** Les cars économisent environ 531 kWhₑₚ. Pour étendre la comparaison à tout le cycle de vie, il faudrait chiffrer aussi la production de l’énergie, la fabrication des véhicules et celle des batteries.

Le taux de remplissage, le recours au train, la réduction des trajets à vide et le rapprochement des lieux d’entraînement et de compétition peuvent réduire les impacts.

## Partie 2 — Comment choisir, dans une démarche d’éco-conception, les matériaux afin de réduire l’impact environnemental de la construction du bâtiment « CIME » ?

**Rappel de cours.** Une barre comprimée dans son axe transmet un effort normal. Avec $F$ en N et $S$ en mm², $\sigma=F/S$ donne une contrainte en MPa. Un coefficient de sécurité divise la contrainte limite pour obtenir la contrainte admissible. Ici, le modèle est celui de la compression simple.

### Q2.1

> [!INDICATION]
> Comparer les longueurs maximales du DT2 à la longueur du poteau. Relier cette comparaison au procédé de fabrication décrit par le sujet.

#### Solution

Le pin massif est limité à 7 m dans le DT2. En collant des lamelles assemblées dans le sens du fil, on peut constituer un élément qui atteint 45 m selon le tableau. **Le lamellé-collé permet d’obtenir le poteau de 12 m en une pièce.**

### Q2.2

> [!INDICATION]
> Commencer par convertir les sections du DR1. Un millimètre carré correspond à un millionième de mètre carré. Calculer ensuite le volume, puis utiliser la masse volumique.

#### Solution

Le poteau est prismatique, donc son volume est le produit de son aire de section par sa longueur $L$.

$$
V=SL
$$

On multiplie le volume en mètres cubes par la masse volumique en kilogrammes par mètre cube.

$$
m=\rho V
$$

| Matériau | Section lue (mm²) | Section convertie (m²) | Volume pour 12 m (m³) | Masse (kg) |
|---|---:|---:|---:|---:|
| Bois lamellé-collé | 120 000 | 0,120 | **1,44** | **619,2** |
| Acier de construction | 8 000 | 0,008 | **0,096** | **753,6** |
| Béton armé ultra haute performance | 160 000 | 0,160 | **1,92** | **4 800** |

> [!PIEGE]
> La conversion de mm² en m² utilise le carré du facteur de conversion des longueurs. Pour un volume en m³, la section à insérer est celle de la troisième colonne.

### Q2.3

> [!INDICATION]
> Lire la charge appliquée en tête sur la figure 3. Quelle section supporte la charge et le poids de toute la longueur du poteau ?

> [!INDICATION]
> Calculer le poids en newtons avant de l’ajouter à la charge. Pour la contrainte, reprendre les sections en millimètres carrés.

#### Solution

La figure 3 indique $F=19\,600\ \mathrm N$. Au pied du poteau, l’effort normal de compression a pour valeur absolue la charge en tête augmentée du poids propre. On prend $g=9{,}81\ \mathrm{N\,kg^{-1}}$.

$$
\sigma=\frac{F+mg}{S}
$$

| Matériau | Poids propre (N) | Effort de compression au pied (N) | Section (mm²) | Contrainte (MPa) |
|---|---:|---:|---:|---:|
| Bois lamellé-collé | 6 074,35 | 25 674,35 | 120 000 | **0,214** |
| Acier de construction | 7 392,82 | 26 992,82 | 8 000 | **3,37** |
| Béton armé ultra haute performance | 47 088 | 66 688 | 160 000 | **0,417** |

Le béton supporte l’effort total le plus grand à cause de son poids. La contrainte calculée la plus élevée est celle de l’acier, dont la section est la plus petite.

### Q2.4

> [!INDICATION]
> Diviser la limite élastique par le coefficient de sécurité. La contrainte au pied est-elle inférieure à cette valeur pour chacun des poteaux ? Quels autres critères interviennent dans la construction ?

#### Solution

On admet une contrainte égale au plus à la moitié de la limite élastique, puisque $C_s=2$.

$$
\sigma_{\mathrm{adm}}=\frac{R_e}{C_s}
$$

| Matériau | Limite élastique (MPa) | Contrainte admissible (MPa) | Contrainte calculée (MPa) |
|---|---:|---:|---:|
| Bois lamellé-collé | 32 | **16** | 0,214 |
| Acier de construction | 295 | **147,5** | 3,37 |
| Béton armé ultra haute performance | 60 | **30** | 0,417 |

**Les trois sections proposées satisfont le critère en compression simple.** Comme elles sont toutes admissibles, on peut les départager par la masse, l’impact carbone, le coût ou la facilité de mise en œuvre. La géométrie et la tenue au flambement feraient aussi partie d’une étude structurelle plus complète.

### Q2.5

> [!INDICATION]
> Déterminer le sens favorable pour chaque colonne du DR2. Utiliser la contrainte admissible pour classer la résistance des matériaux, puis additionner les trois notes par matériau.

#### Solution

Une masse plus faible facilite la manutention. Une contrainte admissible plus élevée caractérise un matériau plus résistant dans ce classement. Un bilan carbone plus faible est favorable. Les trois critères ont le même poids puisque le DR2 demande d’additionner les points.

| Matériau | Masse | Performances mécaniques | Bilan carbone | Total |
|---|---:|---:|---:|---:|
| Bois lamellé-collé | 3 | 1 | 3 | **7** |
| Acier de construction | 2 | 3 | 1 | **6** |
| Béton armé ultra haute performance | 1 | 2 | 2 | **5** |

> [!METHODE]
> Dans un choix multicritère, vérifier d’abord que chaque solution satisfait les exigences impératives. Ensuite, la grille fixe la façon de départager les solutions admissibles.

### Q2.6

> [!INDICATION]
> Expliquer le total de la solution la mieux classée. Pour comparer les émissions par poteau, convertir les masses en tonnes et exploiter le bilan carbone du DR1.

#### Solution

Le lamellé-collé respecte la limite de compression adoptée, puisque 0,214 MPa est inférieur à 16 MPa. Il présente la masse la plus faible, 619,2 kg. En notant $b$ le bilan carbone par tonne du matériau, le bilan d’un poteau est $B=m_{\mathrm t}b$, avec $m_{\mathrm t}$ en tonnes.

| Poteau | Calcul du bilan (kg éq. CO₂) | Résultat (kg éq. CO₂) |
|---|---:|---:|
| Bois lamellé-collé | $0{,}6192\times(-47{,}2)$ | **−29,2** |
| Acier de construction | $0{,}7536\times2\,211$ | +1 666 |
| Béton armé ultra haute performance | $4{,}8\times159$ | +763 |

Les valeurs du DR1 donnent donc au bois le meilleur bilan pour un poteau, comme dans le classement par tonne. **Le bois lamellé-collé offre le meilleur compromis, avec 7 points sur 9.**

## Partie 3 — Comment assurer efficacement le renouvellement d’air dans le bâtiment « CIME » ?

**Rappel de cours.** Le débit volumique est un volume par unité de temps. Dans une section $S$, il vaut $q_v=Sv$ si $v$ désigne la vitesse moyenne. Pour des caissons en parallèle, les débits des branches s’additionnent. On évalue la vitesse et la perte de charge filtre par filtre.

### Q3.1

> [!INDICATION]
> Du DT3, extraire le débit par sportif et par spectateur. Pour le basket et le handball, compter les titulaires et les remplaçants des deux équipes. Pour le tennis, utiliser la situation la plus chargée.

#### Solution

Dans chaque configuration, le débit à assurer est la somme des contributions des sportifs et du public.

$$
q_{\mathrm{total}}=25n_{\mathrm{sportifs}}+18n_{\mathrm{spectateurs}}
$$

Les effectifs sportifs sont quatre pour le tennis, $2(5+12)=34$ pour le basket, $2(7+7)=28$ pour le handball et quatre pour l’escalade. Le public passe de 500 à 3 000 personnes en compétition d’escalade.

| Sport (DR3) | Sportifs | Débit pour les sportifs (m³/h) | Spectateurs | Débit pour les spectateurs (m³/h) | Débit total (m³/h) |
|---|---:|---:|---:|---:|---:|
| Tennis | 4 | 100 | 500 | 9 000 | 9 100 |
| Basket | 34 | 850 | 500 | 9 000 | 9 850 |
| Handball | 28 | 700 | 500 | 9 000 | 9 700 |
| Escalade | 4 | 100 | 3 000 | 54 000 | **54 100** |

**On dimensionne le renouvellement pour 54 100 m³/h**, le maximum des quatre configurations.

### Q3.2

> [!INDICATION]
> Identifier le plus grand débit unitaire du DT4. Vérifier si deux caissons quelconques pourraient fournir le débit de dimensionnement.

#### Solution

Deux caissons de débit maximal fourniraient 40 000 m³/h. Le débit total demandé pour le dimensionnement est 60 000 m³/h. Trois caissons qui débitent chacun 20 000 m³/h atteignent cette valeur en parallèle. **On installe trois caissons SIE20.**

### Q3.3

> [!INDICATION]
> Prendre le débit qui traverse un seul caisson. Convertir le débit en mètres cubes par seconde et les dimensions internes en mètres avant de calculer la vitesse.

#### Solution

La section utile du caisson et son débit sont donnés respectivement par les quantités suivantes.

$$
S=2{,}550\times0{,}935\ \mathrm{m^2}
$$

$$
q_v=\frac{20\,000}{3\,600}\ \mathrm{m^3\,s^{-1}}
$$

La vitesse s’en déduit par $v=q_v/S$. Le débit vaut environ 5,56 m³/s et la section 2,384 m².

$$
\boxed{v\approx2{,}33\ \mathrm{m\,s^{-1}}}
$$

La limite du DT5 pour la salle de sport est de 4 m/s. Le seuil est respecté et la vitesse dans les caissons est compatible avec le critère de confort acoustique.

### Q3.4

> [!INDICATION]
> Croiser quatre conditions dans le DT6. Vérifier la classe de filtration pour les particules sous 10 µm, le débit admissible, les dimensions de passage et la perte de charge initiale.

#### Solution

Le **filtre A7** présente les caractéristiques suivantes.

- Pour la magnésie, la classe PM2,5 du DT6 permet de retenir les particules de diamètre $2{,}5\ \mathrm{\mu m}<d<10\ \mathrm{\mu m}$. Le DT6 ne garantit pas la capture de celles de diamètre inférieur ou égal à 2,5 µm.
- Sa largeur et sa hauteur, 2 550 mm et 935 mm, correspondent à la section utile du caisson.
- Son débit nominal de 22 500 m³/h couvre les 20 000 m³/h qui traversent le caisson.
- Sa perte de charge initiale de 85 Pa est inférieure au plafond de 100 Pa.

Le filtre A5 correspond à la classe PM10 dans cette lecture. Le B7 est de largeur 1 250 mm et son débit est limité à 11 000 m³/h. Les modèles de classe PM1 ont une perte de charge initiale de 120 Pa.

### Q3.5

> [!INDICATION]
> Confronter le débit total à la situation la plus chargée, puis vérifier deux grandeurs sur une branche de filtration, la vitesse et la perte de charge.

#### Solution

**Trois SIE20 en parallèle, chacun équipé d’un filtre A7, satisfont les critères de l’étude pour le renouvellement d’air et la filtration de la fraction de magnésie visée en Q3.4.** Le débit de dimensionnement de 60 000 m³/h laisse une marge nominale de 5 900 m³/h sur le besoin maximal de 54 100 m³/h. Dans chaque branche, la vitesse de 2,33 m/s reste sous la limite de 4 m/s fixée pour réduire les nuisances sonores. Le filtre de classe PM2,5 présente une perte de charge initiale de 85 Pa, sous la limite de 100 Pa.

## Partie 4 — Comment matérialiser sur l’aire multisports du bâtiment « CIME » un marquage au sol adapté au handisport ?

**Rappel de cours.** La puissance d’un ruban de puissance linéique $p_\ell$ et de longueur allumée $L$ vaut $P=p_\ell L$. Dans un circuit logique, une résistance de rappel relie l’entrée à un potentiel défini quand le contact est ouvert. Un programme d’interruption répond à un événement externe puis rend la main au programme principal.

### Q4.1

> [!INDICATION]
> Se placer du point de vue d’un sportif qui cherche les limites de son terrain dans une salle utilisée pour plusieurs disciplines.

#### Solution

**Le plancher affiche le seul tracé du sport pratiqué** et ce tracé peut être modifié à la demande. Les sportifs repèrent plus facilement les limites et les lignes utiles au jeu. La même aire conserve la possibilité d’accueillir plusieurs disciplines, dont celles du handisport.

### Q4.2

> [!INDICATION]
> Les 320 DEL et les 8 W du DT7 sont des valeurs par mètre. Appliquer ces deux données à la longueur allumée de chaque discipline.

> [!INDICATION]
> Pour le nombre de rouleaux et le nombre de blocs, partir de la longueur et de la puissance disponibles par élément. Quel arrondi garantit de couvrir le besoin ?

#### Solution

On multiplie la longueur allumée par 320 pour obtenir le nombre de DEL, et par 8 pour obtenir la puissance en watts. Le DT7 indique des rubans de 5 m découpables tous les 5 cm. La longueur théorique des rubans est donc à couvrir avec un nombre entier de rouleaux. L’alimentation à 24 V est également dimensionnée au nombre entier de blocs de 400 W.

Pour le foot fauteuil, $156/5=31{,}2$ implique 32 rouleaux. La puissance des 156 m allumés est de 1 248 W, ce qui demande quatre blocs.

| Sport (DR4) | Longueur (m) | DEL installées | Rouleaux de 5 m | Puissance (W) | Blocs 24 V / 400 W |
|---|---:|---:|---:|---:|---:|
| Foot fauteuil | 156 | **49 920** | **32** | **1 248** | **4** |
| Basket fauteuil | 258 | **82 560** | **52** | **2 064** | **6** |
| Hand fauteuil | 217 | **69 440** | **44** | **1 736** | **5** |
| Tennis fauteuil | 147 | **47 040** | **30** | **1 176** | **3** |

> [!METHODE]
> Le nombre de rouleaux sert à l’approvisionnement. Les DEL et la puissance se calculent sur la longueur posée. Le DT8 limite la puissance utilisable par bloc à $24\times16{,}5=396\ \mathrm W$. Si on répartit la charge uniformément, c’est pour le tennis que la puissance par bloc est la plus élevée. Chacun des trois blocs alimente 49 m, soit 392 W. Sous 24 V, cela demande environ 16,33 A, ce qui respecte aussi les 16,5 A du DT8.

### Q4.3

> [!INDICATION]
> Sur le DT10, suivre la sortie Stop vers le 5 V à travers la résistance et vers la masse à travers le contact. Examiner successivement le contact ouvert puis fermé.

#### Solution

Au repos, le contact normalement ouvert sépare la sortie de la masse. La résistance de 10 kΩ relie la sortie au 5 V. L’entrée de mesure est supposée de haute impédance et la tension à ses bornes vaut 5 V. En appuyant sur Stop, le contact ferme le chemin direct vers la masse. La sortie est alors à 0 V. La résistance limite le courant fourni par la source.

| État | $V_{\mathrm{Stop}}$ | $\mathrm{NL}_{\mathrm{Stop}}$ |
|---|---:|---:|
| Relâché | **5 V** | **1** |
| Appuyé | **0 V** | **0** |

> [!PIEGE]
> Le bouton est actif à l’état bas. L’appui est donc associé au niveau logique 0.

### Q4.4

> [!INDICATION]
> Repérer dans le DT11 la variable qui autorise une sélection. Suivre les conditions imbriquées dans l’ordre, puis reporter les actions sur les branches où les tests réussissent.

> [!INDICATION]
> Dans le programme d’interruption, retrouver les deux actions qui suivent l’extinction des voyants du pupitre.

#### Solution

**Programme principal.** Après l’extinction initiale des rubans, l’affectation `X ← 0` et l’autorisation des interruptions, la boucle infinie mène au losange **`X = 0 ?`**. Sa branche « oui » mène au premier test et sa branche « non » recommence la boucle infinie.

| Losange à compléter dans l’ordre | Branche « oui », après l’allumage du voyant indiqué | Rectangle suivant |
|---|---|---|
| BP Foot appuyé ? | Allumer les rubans de l’aire de foot fauteuil | `X ← 1` |
| BP Basket appuyé ? | Allumer les rubans de l’aire de basket fauteuil | `X ← 1` |
| BP Hand appuyé ? | Allumer les rubans de l’aire de hand fauteuil | `X ← 1` |
| BP Tennis appuyé ? | Allumer les rubans de l’aire de tennis fauteuil | `X ← 1` |

Une branche « non » passe au test du sport suivant. La branche « non » du dernier test et les quatre branches d’allumage rejoignent le test `X = 0 ?`. Dès qu’un tracé est allumé, `X` vaut 1 et une nouvelle sélection attend l’appui sur Stop.

**Programme d’interruption.** Après « Éteindre toutes les DELs », compléter le parallélogramme avec **« Éteindre les rubans DEL de toutes les aires de jeux handisport »** et le rectangle avec **`X ← 0`**. L’ovale « Retour » rend la main au programme principal, qui peut reprendre la recherche d’une sélection.

> [!METHODE]
> Le parallélogramme représente ici une action de sortie, le rectangle une affectation et le losange une condition. La chaîne de tests imbriqués donne la priorité au premier bouton appuyé dans l’ordre écrit.

### Q4.5

> [!INDICATION]
> Repartir de la puissance totale qui fixe le nombre de blocs. Proposer ensuite une interface qui affiche les choix et l’état du plancher.

#### Solution

Des **rubans moins puissants par mètre pour une visibilité suffisante** réduiraient la puissance installée. Pour passer de quatre à trois blocs sur le terrain de foot fauteuil, il faudrait une puissance linéique d’environ 7,6 W/m ou moins en tenant compte des 16,5 A au secondaire de chaque bloc.

Un **écran tactile** pourrait présenter une touche par sport, afficher le tracé sélectionné et proposer l’arrêt du marquage.

## Partie 5 — Comment le réseau informatique contribue-t-il au fonctionnement des différents systèmes pluritechnologiques du bâtiment « CIME » ?

**Rappel de cours.** Le masque fixe la partie réseau de l’adresse IPv4. Avec /24, les trois premiers octets sont communs aux hôtes du réseau et le dernier octet identifie l’hôte. Une adresse MAC identifie une interface au niveau Ethernet. Dans la trame du DT13, les adresses IP se lisent dans l’en-tête IPv4 qui suit l’en-tête Ethernet.

### Q5.1

> [!INDICATION]
> Garder le préfixe imposé et choisir six valeurs distinctes pour le dernier octet. Avec un masque /24, quelles sont les deux valeurs réservées de cet octet ?

#### Solution

Sous le masque 255.255.255.0, tous les équipements ont le préfixe `172.16.3`. Les adresses `172.16.3.0` et `172.16.3.255` représentent respectivement le réseau et sa diffusion. On peut faire l’attribution suivante.

| Équipement | Adresse IPv4 |
|---|---|
| Automate dédié au traitement de l’air | `172.16.3.1` |
| Automate dédié au chauffage | `172.16.3.2` |
| Automate dédié au plancher lumineux | `172.16.3.3` |
| Automate dédié à l’éclairage | `172.16.3.4` |
| Automate dédié au contrôle d’accès au site | `172.16.3.5` |
| Console de supervision des automates | `172.16.3.6` |

### Q5.2

> [!INDICATION]
> Compter les bits de la partie hôte, puis retirer les deux adresses réservées et les adresses consommées par les équipements à configurer.

#### Solution

Un préfixe /24 laisse huit bits sur les 32 d’IPv4. Le dernier octet prend donc 256 valeurs. Après réservation des deux adresses particulières, il reste 254 adresses pour des hôtes. Avec les six équipements du DT12 sur ce sous-réseau, le nombre encore disponible est de **248**.

$$
N_{\mathrm{restantes}}=2^8-2-6
$$

### Q5.3

> [!INDICATION]
> Lire une adresse d’un équipement de sécurité sur le DT12. Utiliser le masque pour construire les adresses de réseau et de diffusion à partir de cette adresse.

#### Solution

La caméra d’accueil porte l’adresse `172.16.2.1/24`. L’adresse du réseau prend le dernier octet `00000000` en binaire et l’adresse de diffusion prend `11111111`. **Le sous-réseau est `172.16.2.0` et sa diffusion est `172.16.2.255`.**

### Q5.4

> [!INDICATION]
> Utiliser le synoptique du DT13 pour repérer les champs source, puis lire la capture aux décalages correspondants. Le type ICMP permet de vérifier le sens de la trame.

> [!INDICATION]
> Convertir chaque paire hexadécimale séparément en décimal, avec les poids 16 et 1.

#### Solution

Le type ICMP `08` est celui de la requête. L’ordinateur du technicien est donc la source de la trame. Après les six premiers octets réservés à la MAC de destination, les octets `06` à `0B` donnent sa **MAC `54:BF:64:87:72:97`**. Le champ IPv4 source se trouve aux octets `1A` à `1D` de la trame. Il contient **`AC 10 01 0A`**.

| Octet hexadécimal | Conversion | Octet décimal |
|---|---:|---:|
| `AC` | $10\times16+12$ | 172 |
| `10` | $1\times16+0$ | 16 |
| `01` | $0\times16+1$ | 1 |
| `0A` | $0\times16+10$ | 10 |

L’adresse **IPv4 source est `172.16.1.10`**.

### Q5.5

> [!INDICATION]
> Affecter chaque ligne et chaque colonne du DR6 à l’un des trois sous-réseaux. Appliquer ensuite l’hypothèse du rapport d’expertise au passage d’un réseau à l’autre.

#### Solution

L’imprimante et l’ordinateur d’accueil appartiennent à `172.16.1.0/24`. Le serveur de stockage vidéo et la console vidéo appartiennent à `172.16.2.0/24`. L’automate d’éclairage et la console des automates appartiennent à `172.16.3.0/24`.

Le rapport d’expertise écarte le routage entre les trois sous-réseaux. Sur le segment commun, deux hôtes peuvent donc communiquer directement lorsque leurs préfixes /24 coïncident.

| DR6 | Ordinateur d’accueil | Console de supervision vidéo | Console de supervision des automates |
|---|:---:|:---:|:---:|
| Imprimante | **OUI** | NON | NON |
| Serveur de stockage vidéo | NON | **OUI** | NON |
| Automate d’éclairage | NON | NON | **OUI** |

> [!METHODE]
> Le commutateur relie des interfaces Ethernet dans un segment. Pour joindre un autre réseau IP, il faut un équipement qui assure le routage. Ici, la matrice s’établit à partir des préfixes des hôtes et des conditions du rapport d’expertise.

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment peut-on assurer la sécurité d’un grimpeur ?

**Rappel de cours.** Une pièce sollicitée en traction simple subit des actions qui tendent à l’allonger. La contrainte normale moyenne vaut $N/S$ dans le modèle de la poutre. Un calcul par éléments finis peut faire apparaître des concentrations de contraintes près des changements de forme ou des zones chargées.

### QA.1

> [!INDICATION]
> Identifier le pictogramme au doigt ouvert dans le DTS1. Dans le DTS2, regarder l’orientation et le sens des deux forces appliquées à la poutre.

#### Solution

Le pictogramme au doigt ouvert indique **7 kN sur le grand axe**, soit **7 000 N**. Les actions du DTS2 sont alignées sur l’axe de la poutre et dirigées vers l’extérieur de celle-ci. Elles tendent à l’allonger. Sur le DRS1, entourer **Traction**.

### QA.2

> [!INDICATION]
> Dans la coupe A–A, partager la zone hachurée en trois rectangles. Déterminer les dimensions de l’âme à partir de la largeur totale et des deux retraits.

#### Solution

Les deux ailes ont pour sections des rectangles de 5 mm par 10 mm et de 3 mm par 9 mm. La largeur de l’âme est la largeur totale de 12 mm moins les largeurs des deux ailes. La hauteur de l’âme s’obtient à partir de la hauteur de 9 mm en retirant 1,5 mm en haut et 1,5 mm en bas, symétriquement autour de l’axe horizontal.

| Rectangle | Largeur (mm) | Hauteur (mm) | Aire (mm²) |
|---|---:|---:|---:|
| Aile gauche | 5 | 10 | 50 |
| Âme | 4 | 6 | 24 |
| Aile droite | 3 | 9 | 27 |

$$
\boxed{S=101\ \mathrm{mm^2}}
$$

### QA.3

> [!INDICATION]
> Prendre l’effort normal en N et l’aire de la coupe en mm². Utiliser la formule de l’énoncé et identifier l’unité obtenue.

#### Solution

La contrainte est l’effort rapporté à l’aire qui transmet cet effort. Avec 7 000 N et 101 mm², le quotient vaut environ 69,3 N/mm². Un newton par millimètre carré vaut un mégapascal.

$$
\boxed{\sigma\approx69{,}3\ \mathrm{MPa}}
$$

### QA.4

> [!INDICATION]
> Appliquer le coefficient de sécurité à la contrainte calculée, puis placer sur le DTS4 deux seuils, l’un en résistance en traction, l’autre en prix.

#### Solution

La contrainte de dimensionnement du modèle poutre est le produit de la contrainte de Q A.3 par $C_s$.

$$
\sigma_{\max}=C_s\frac{N}{S}
$$

Avec un coefficient de sécurité de 2, on retient **138,6 MPa**. Le diagramme du DTS4 se lit avec le prix en abscisse et la résistance à la traction en ordonnée. La zone recherchée est à gauche de 4 €/kg et au-dessus de ce seuil mécanique. Des nuances du domaine des **métaux et alliages** s’y trouvent. C’est la famille à entourer sur le DRS2.

> [!PIEGE]
> Les deux axes du diagramme sont logarithmiques. Placer les seuils entre les bonnes graduations, puis lire les deux critères dans leur zone d’intersection.

### QA.5

> [!INDICATION]
> Sur le DTS5, relever la valeur maximale signalée sur la carte de contraintes. Dans le DTS6, repérer les familles dont la limite supérieure de résistance atteint ce niveau.

#### Solution

Le maximum de la simulation du DTS5 vaut **568 MPa**, près d’un raccordement du corps. Les alliages d’aluminium de fonderie atteignent au plus 386 MPa, ceux de forgeage et de laminage sans traitement thermique au plus 360 MPa. **La famille de forgeage et de laminage avec traitement thermique** atteint 620 MPa. Une nuance de cette famille doit avoir une résistance en traction d’au moins 568 MPa pour satisfaire le critère du sujet.

> [!METHODE]
> Le calcul de poutre donne une contrainte moyenne dans la section et sert à présélectionner une famille. La carte de contraintes de la conception détaillée permet de choisir la nuance avec la valeur maximale locale.

### QA.6

> [!INDICATION]
> Comparer chacune des quatre valeurs du DRS3 au maximum du DTS5.

#### Solution

Les résistances données sont de 470 MPa pour le 2024-T6, 69 MPa pour le 1060 et 110 MPa pour le 3003. Elles sont inférieures à 568 MPa. **Le 7075-T6 est le seul à convenir sur ce critère.** Sa résistance de 570 MPa dépasse de 2 MPa la contrainte maximale du modèle. C’est la case à entourer au DRS3.

### QA.7

> [!INDICATION]
> Observer le changement de géométrie entre chaque dessin du DRS4. Associer à chaque état le procédé qui vient de le produire.

#### Solution

| État de gauche à droite sur le DRS4 | Opération | Rôle |
|---|---|---|
| Barre longue de section constante | **Laminage** | Obtenir la barre de départ |
| Tronçons courts | **Sciage** | Débiter la barre à la longueur voulue |
| Ébauche courbe | **Cintrage** | Donner à chaque tronçon la forme générale du corps |
| Corps au profil final | **Forgeage** | Donner la géométrie finale par déformation dans l’outillage |

## Partie B — Comment est assurée la sécurité du site du « CIME » ?

**Rappel de cours.** Un pivot ne permet qu’une rotation relative autour de son axe. Dans un engrenage extérieur, la vitesse de sortie en valeur absolue est la vitesse d’entrée multipliée par le rapport du nombre de dents de la roue menante à celui de la roue menée. Des étages en série multiplient leurs rapports.

### QB.1

> [!INDICATION]
> Depuis la prise repérée sur le DTS8, suivre le chemin de l’énergie. À quel endroit change-t-elle de nature ?

#### Solution

| Fonction du DRS5 | Élément à inscrire | Énergie à l’entrée |
|---|---|---|
| Alimenter | **Prise USB** | Électrique |
| Distribuer | **Carte de commande** | Électrique |
| Convertir | **Moteur électrique** | Électrique |
| Transmettre | **Réducteur à engrenages** | Mécanique de rotation |

Le moteur transforme l’énergie électrique en énergie de rotation. Le réducteur transmet la rotation à la sortie et en abaisse la vitesse.

### QB.2

> [!INDICATION]
> Considérer le socle comme fixe. Repérer sur le DTS8 l’axe de rotation commun au plateau et à la coque, puis retrouver cet axe sous la coque dans le DRS6.

#### Solution

**La coque 6 est en rotation autour de $Y$ par rapport au socle 1. La liaison est un pivot d’axe $Y$.** Sur le DRS6, compléter dans le blanc entre la coque et le bâti, à hauteur du support supérieur du réducteur. Prolonger l’arbre vertical de la roue 5 jusqu’à la coque 6 et tracer le symbole du pivot entre cet arbre et le bâti 1. L’axe est dans le plan du dessin, comme pour le pivot entre l’arbre du pignon 2 et le bâti.

### QB.3

> [!INDICATION]
> Le DTS7 compare les guidages selon quatre critères. Lesquels privilégier pour orienter la caméra ?

#### Solution

Le sujet ne précise ni la vitesse de rotation ni la priorité des critères du DTS7. Si l’on suppose une vitesse modérée et que l’on cherche à limiter le coût, on peut choisir **des bagues de frottement**. Elles offrent une précision et une vitesse admissible supérieures à celles du contact direct. Le tableau du DTS7 leur attribue une bonne aptitude à transmettre les efforts, pour un coût plus favorable que celui des éléments roulants. Si la précision et la vitesse priment sur le coût, les éléments roulants sont les mieux classés.

### QB.4

> [!INDICATION]
> Immobiliser mentalement la coque et faire varier l’orientation du capteur. L’axe détecté appartient-il au plan du DRS6 ?

#### Solution

**La caméra 7 tourne autour de $Z$ par rapport à la coque 6, selon une liaison pivot d’axe $Z$.** Sur le DRS6, l’axe $Z$ est perpendiculaire au plan $XY$ du dessin. Placer le symbole de pivot en vue de bout dans le blanc au centre de la coque, au point de concours de $X$ et $Y$, et relier ses deux branches à 6 et à 7 respectivement.

### QB.5

> [!INDICATION]
> Compter les rotations indépendantes entre le socle et le capteur. Examiner la position relative des deux axes et la mobilité en translation.

#### Solution

Le pivot entre 1 et 6 autorise la rotation autour de $Y$. Le pivot entre 6 et 7 autorise la rotation autour de l’axe $Z$ de la coque. Les deux axes sont perpendiculaires et concourants. Le point de concours reste fixe par rapport au socle. **La liaison équivalente est une rotule à doigt**, qui permet deux rotations sans translation.

### QB.6

> [!INDICATION]
> Dessiner le triangle formé par la caméra, sa projection verticale et le bord de l’esplanade situé dans la largeur. Placer l’angle à la caméra et choisir la relation trigonométrique adaptée aux côtés connus.

#### Solution

Dans le plan $XY$, l’angle est mesuré depuis la verticale de visée. Son côté adjacent mesure 22 m et son côté opposé 35 m dans la largeur (DTS9). Si on note $H$ la hauteur et $\ell$ la largeur, l’angle requis est

$$
\theta_Z=\arctan\left(\frac{\ell}{H}\right)
$$

$$
\boxed{\theta_Z\approx57{,}85^\circ}
$$

### QB.7

> [!INDICATION]
> Construire un second triangle dans le plan de la longueur. Reprendre la hauteur de pose et remplacer la distance au sol par la cote de ce côté de l’esplanade.

#### Solution

La rotation autour de $Y$ fait tourner la direction initiale de visée dans le plan $XZ$. Son angle avec la verticale est calculé avec le côté adjacent $H=22\ \mathrm m$ et le côté opposé $L=100\ \mathrm m$.

$$
\theta_Y=\arctan\left(\frac{L}{H}\right)
$$

$$
\boxed{\theta_Y\approx77{,}59^\circ}
$$

> [!PIEGE]
> L’angle est mesuré à partir de la verticale. La distance au sol est le côté opposé et la hauteur est le côté adjacent.

### QB.8

> [!INDICATION]
> Relever les dentures du DRS6 et suivre le mouvement de 2 à 5. Identifier les deux solides qui tournent à la même vitesse parce qu’ils partagent le même arbre.

> [!INDICATION]
> Convertir les tours en degrés après avoir appliqué le rapport de transmission aux 1,3 tour de l’entrée.

#### Solution

Le pignon 2 entraîne la roue 3. La roue 3 et le pignon 4 sont solidaires, et le pignon 4 entraîne la roue 5. À chacun des deux engrènements extérieurs, le sens de rotation s’inverse. La sortie tourne donc dans le même sens que l’entrée.

$$
r=\frac{n_5}{n_2}
$$

$$
r=\frac{Z_2}{Z_3}\frac{Z_4}{Z_5}
$$

Les deux étages associent un pignon de 12 dents à une roue de 28 dents. Le rapport d’ensemble est ainsi **$9/49\approx0{,}1837$**. La roue 5 est solidaire de la coque. L’angle de sortie est $360^\circ r n_2$ pour $n_2$ tours d’entrée. On obtient **85,96°** autour de $Y$ pour 1,3 tour du pignon 2.

### QB.9

> [!INDICATION]
> Pour chaque axe, confronter l’angle nécessaire à la course constructeur. Exploiter aussi la course effectivement obtenue avec les 1,3 tour d’entrée.

> [!INDICATION]
> Pour viser un point quelconque, considérer d’abord sa projection dans le plan $XZ$. La distance oblique dans ce plan change-t-elle l’inclinaison nécessaire pour couvrir la largeur ?

#### Solution

| Axe | Angle nécessaire | Course constructeur (DTS8) | Comparaison |
|---|---:|---:|---|
| $Z$ (largeur) | 57,85° | +60° | La largeur est atteignable. |
| $Y$ (longueur) | 77,59° | ±90° | La longueur est atteignable avec la course calculée de 85,96°. |

L’angle obtenu autour de $Y$ reste dans la plage constructeur. Pour obtenir exactement 90° avec le rapport $9/49$, le pignon devrait tourner de 1,36 tour environ. La course maximale de 1,3 tour suffit au balayage demandé, mais ne permet pas de valider la totalité du débattement annoncé de $\pm90^\circ$.

Pour vérifier que le balayage couvre toute la zone, on note $d_L$ et $d_\ell$ les distances au sol d’un point, comptées depuis l’aplomb de la caméra respectivement dans la longueur et la largeur. La rotation de la coque est définie par la projection de la visée dans le plan $XZ$.

$$
\tan\theta_Y=\frac{d_L}{H}
$$

L’inclinaison du capteur autour de l’axe $Z$ porté par la coque utilise la longueur de cette projection comme côté adjacent.

$$
\tan\theta_Z=\frac{d_\ell}{\sqrt{H^2+d_L^2}}
$$

Le premier angle est maximal à $d_L=100\ \mathrm m$. Le second est maximal à $d_L=0$ et $d_\ell=35\ \mathrm m$. Les angles de Q B.6 et Q B.7 bornent donc les deux mouvements pour n’importe quel point de la surface. **L’esplanade peut être surveillée par balayage dans le modèle géométrique étudié.**

## Bilan

- **Comparer sur un même périmètre.** Pour le transport, passer du véhicule au groupe en tenant compte du remplissage, puis distinguer énergie primaire, coût et GES pendant l’utilisation.
- **Vérifier d’abord les exigences.** La contrainte admissible détermine la faisabilité du poteau. Les critères de masse et de bilan carbone départagent les solutions admissibles. Pour le traitement d’air, procéder de même avec le débit, la vitesse et la perte de charge.
- **Repérer les quantités qui s’additionnent.** Les débits des caissons en parallèle et les puissances des rubans allumés s’ajoutent. Un nombre de matériels se dimensionne en arrondissant vers le haut.
- **Lire les repères du document.** La position des octets dans une trame indique quelles adresses convertir. La place et la direction des axes sur un schéma indiquent quels pivots représentent le mouvement.
- **Passer du modèle simple au modèle détaillé.** Le calcul de traction moyenne oriente le choix de famille du mousqueton. Le maximum simulé sélectionne la nuance. Pour la caméra, les triangles donnent les angles à atteindre et le rapport de transmission permet de vérifier l’amplitude réellement disponible.
