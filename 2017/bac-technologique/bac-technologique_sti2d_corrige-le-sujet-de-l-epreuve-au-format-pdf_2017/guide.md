# Bac technologique STI2D — Corrigé — Le sujet de l'épreuve au format Pdf 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2017/bac-technologique/bac-technologique_sti2d_corrige-le-sujet-de-l-epreuve-au-format-pdf_2017/guide.md) |

## Présentation du sujet

L'épreuve d'enseignements technologiques transversaux porte sur l'aquarium Mare Nostrum, à Montpellier. Elle dure quatre heures, est de coefficient 8 et autorise la calculatrice. L'énoncé prévoit une heure pour la partie 1 et trois heures pour la partie 2. Les deux parties sont indépendantes. Les documents réponses DR1 à DR4 sont à rendre avec la copie.

- Dans la partie 1, on étudie le mouvement d'un bateau de simulation, on détermine graphiquement l'effort de son vérin et on choisit un modèle dans un catalogue.
- Dans la partie 2, on compare des émissions de transport, puis on étudie la qualité de l'eau, l'éclairage et la supervision du bassin des mérous et des murènes.

Q2.1 à Q2.3 et Q2.6 se traitent rapidement avec les données chiffrées. Garder du temps pour reporter les constructions sur les documents réponses, en particulier le triangle des forces du DR2 et les tests horaires du DR4.

## Partie 1 — Étude du simulateur de tempête

Le vérin transforme la pression du fluide en effort mécanique. Pour dimensionner cet actionneur, on commence par repérer les mouvements que permettent les liaisons, puis on isole la structure du bateau pour déterminer l'effort à transmettre.

### Q1.1

> [!INDICATION]
> Dans le graphe, associer un sommet à chaque solide. Pour chaque contact représenté sur le schéma du DR1, relever le centre de la liaison et l'axe du mouvement autorisé.

> [!INDICATION]
> Comparer le mouvement relatif de la tige et du bateau avec celui de la tige et du corps du vérin. Pour chaque liaison, examiner les translations et les rotations séparément.

#### Solution

On repère le bâti $\{0\}$, la structure du bateau $\{1\}$, le corps du vérin $\{2\}$ et sa tige $\{3\}$. Le graphe forme une boucle. Les arêtes à renseigner sont les suivantes.

| Solides liés | Repère | Liaison |
|---|---|---|
| 0 et 1 | C | Pivot d'axe $(C,z)$ |
| 1 et 3 | A | Pivot d'axe $(A,z)$ |
| 3 et 2 | V | Pivot glissant d'axe $y$ |
| 2 et 0 | B | Pivot d'axe $(B,z)$ |

Les pivots en A, B et C permettent une rotation autour d'un axe de direction $z$. Au point V, la tige peut coulisser suivant l'axe du vérin et tourner autour du même axe dans le modèle du DR1. On inscrit 1 pour une mobilité autorisée et 0 dans les autres cases.

| Direction | Translation en A | Rotation en A | Translation en V | Rotation en V |
|---|---:|---:|---:|---:|
| $x$ | 0 | 0 | 0 | 0 |
| $y$ | 0 | 0 | 1 | 1 |
| $z$ | 0 | 1 | 0 | 0 |

> [!METHODE]
> Un pivot autorise une rotation. Un pivot glissant autorise une rotation et une translation suivant un même axe. Le tableau des mobilités se remplit dans le repère du schéma cinématique.

### Q1.2

> [!INDICATION]
> Identifier la liaison entre la pièce qui porte A et le bâti. Comparer ensuite la direction de son axe avec les directions longitudinale et transversale du navire.

#### Solution

A est un point de la structure $\{1\}$, qui pivote autour de l'axe fixe $(C,z)$ par rapport au bâti $\{0\}$. Sur la vue de profil, A demeure à la même distance de C. Sa trajectoire est **un arc de cercle de centre C et de rayon CA**. L'amplitude du mouvement dépend du débattement du mécanisme.

La rotation incline alternativement l'avant du bateau vers le haut et vers le bas. L'axe est transversal au navire. Le mouvement simulé est donc **le tangage**.

> [!METHODE]
> Pour nommer le mouvement du bateau, repérer l'orientation de l'axe par rapport à la coque. Les lettres des axes peuvent changer entre deux documents.

### Q1.3

> [!INDICATION]
> Isoler la structure du bateau. Pour chaque force, relever son point d'application et les renseignements disponibles sur sa droite d'action.

> [!INDICATION]
> Chercher l'intersection des deux supports connus. Utiliser ensuite l'échelle du DR2 pour tracer un triangle de forces fermé.

#### Solution

Les trois actions extérieures sur le bateau sont le poids appliqué en G, la poussée de la tige en A et la réaction du bâti en C. La masse du bateau chargé vaut $5\,000$ kg. L'intensité du poids est calculée avec la valeur de $g$ prescrite.

$$P=mg$$

$$P=5\,000\times 10\,\mathrm{N}$$

$$P=50\,000\,\mathrm{N}$$

Le vérin pousse suivant l'axe $(AB)$, dans le sens de B vers A. À l'équilibre, les trois droites d'action sont concourantes dans ce cas de forces coplanaires et non parallèles. Placer I à l'intersection de la verticale par G et de la droite $(AB)$. La droite d'action de la réaction du bâti est donc $(CI)$. Le principe fondamental de la statique impose aussi la fermeture du triangle des forces.

$$\vec P+\vec F_{3\to1}+\vec F_{0\to1}=\vec 0$$

À l'échelle d'un millimètre pour $500$ N, tracer le poids vertical vers le bas sur 100 mm. À partir de son extrémité, tracer une parallèle à $(AB)$. Par l'origine du poids, tracer une parallèle à $(CI)$. Leur intersection termine le triangle. Les côtés de 54 mm et 56 mm donnent les intensités du tableau.

| Action | Point | Direction | Sens | Intensité |
|---|---|---|---|---:|
| Poids | G | Verticale | Vers le bas | $50\,000\,\mathrm{N}$ |
| Tige sur le bateau | A | $(AB)$ | De B vers A | **$27\,000\,\mathrm{N}$** |
| Bâti sur le bateau | C | $(CI)$ | De I vers C | **$28\,000\,\mathrm{N}$** |

Sur le schéma du DR2, reporter les flèches à partir de G, de A et de C. Leurs directions et leurs longueurs sont celles données par le triangle.

> [!METHODE]
> Le tracé sur le mécanisme sert à déterminer les supports. Le triangle des forces sert à déterminer les sens et les intensités.

### Q1.4

> [!INDICATION]
> Repérer l'instant demandé dans le DT2 et relever l'ordonnée de la courbe. Comparer deux forces correspondant à la même position du bateau.

#### Solution

À $3\,\mathrm{s}$, la structure est horizontale et la simulation donne **$27\,612\,\mathrm{N}$**. Dans cette même position, la construction graphique de Q1.3 donne $27\,000\,\mathrm{N}$.

$$\Delta F=\lvert F_{\mathrm{sim}}-F_{\mathrm{graph}}\rvert$$

$$\Delta F=612\,\mathrm{N}$$

Rapporté à la valeur simulée, cet écart est d'environ $2{,}2\,\%$. Les valeurs sont proches. À l'échelle du DR2, l'écart représente un peu plus de 1 mm de longueur de vecteur. La précision des tracés et des mesures contribue donc à expliquer cet écart. Les hypothèses de la simulation peuvent aussi intervenir.

> [!PIEGE]
> À $3\,\mathrm{s}$, la courbe fournit la force en position horizontale. Pour dimensionner le vérin à la question suivante, chercher le maximum sur l'ensemble du mouvement.

### Q1.5

> [!INDICATION]
> Relever le point de la courbe où l'ordonnée de l'effort est la plus grande, puis identifier la position correspondante du bateau.

> [!INDICATION]
> Convertir la pression en pascals et retrouver l'aire du piston à partir de l'effort de poussée. Dans le catalogue, appliquer ensemble les conditions d'alésage et de course.

#### Solution

À $6\,\mathrm{s}$, la force de poussée maximale vaut **$27\,642\,\mathrm{N}$**. Elle est atteinte en **position haute**, vérin sorti. Pour le dimensionnement demandé, la pression agit sur la section circulaire pleine du piston. On convertit d'abord les $30$ bars.

$$p=30\times10^5\,\mathrm{Pa}$$

La relation de poussée donne l'aire minimale à soumettre à cette pression.

$$F_{\max}=pS_{\min}$$

$$S_{\min}=\frac{F_{\max}}{p}$$

$$S_{\min}=\frac{27\,642}{30\times10^5}\,\mathrm{m^2}$$

$$S_{\min}\approx 9{,}214\times10^{-3}\,\mathrm{m^2}$$

L'aire d'un disque de diamètre $D$ s'écrit $\pi D^2/4$. En isolant le diamètre, on obtient

$$D_{\min}=\sqrt{\frac{4S_{\min}}{\pi}}$$

$$D_{\min}\approx108\,\mathrm{mm}$$

Pour la course de **1 000 mm**, le modèle d'alésage 100 mm est insuffisant. L'extrait du catalogue conduit à l'alésage de **120 mm**. La référence du vérin retenu est **DE70120100**.

> [!METHODE]
> Une pression exprimée en pascals est une force par mètre carré. Le calcul fournit donc l'aire en mètres carrés et le diamètre en mètres. Effectuer la conversion en millimètres avant de lire le catalogue.

### Q1.6

> [!INDICATION]
> Distinguer ce que le mécanisme reproduit du résultat recherché pour le visiteur. Revenir aux mouvements cités par le DT1, puis relire le cas d'utilisation.

#### Solution

Le mécanisme reproduit seulement le **tangage**. En mer, un navire peut connaître trois translations, le pilonnement, l'embardée et le cavalement, ainsi que trois rotations, le lacet, le tangage et le roulis. La reproduction du mouvement réel complet est donc partielle.

La fonction recherchée est de faire **ressentir les sensations d'une tempête sur un bateau**. Le tangage est perceptible et se combine avec la vidéo de mer agitée, le vent, les paquets d'eau sur les hublots, les éclairs et le tonnerre. L'attraction remplit **en partie** cette fonction : la mise en scène renforce l'effet, mais le mouvement se réduit au seul tangage.

## Partie 2 — Étude du bassin des mérous et murènes (Méditerranée)

### L'aquarium « Mare Nostrum » de Montpellier

Les deux scénarios de transport sont évalués sur la même durée d'un an. Pour chacun, le facteur d'émission s'applique à une distance totale parcourue par les véhicules.

### Q2.1

> [!INDICATION]
> Relever dans la mise en situation un argument lié à l'offre du quartier et des arguments liés à son accessibilité.

#### Solution

Trois arguments justifient l'implantation à Odysseum.

- Le projet développe **l'offre ludique et pédagogique** du quartier.
- Le site est proche du **nœud routier A9–RD66**.
- Le quartier est desservi par **les lignes 1 et 3 du tramway**.

La proximité de la future gare pour les trains à grande vitesse constitue un autre argument dans le contexte de l'énoncé.

### Q2.2

> [!INDICATION]
> Appliquer le pourcentage de renouvellement au volume total. Diviser ensuite le volume à livrer par la capacité d'une citerne.

> [!INDICATION]
> Pour calculer les kilomètres de la semaine, compter aussi les retours. Vérifier l'unité du facteur d'émission avant d'annualiser.

#### Solution

Le DT4 donne le volume total de $2\,300\,\mathrm{m^3}$. La part renouvelée chaque semaine vaut $5\,\%$.

$$V_{\mathrm{hebdo}}=0{,}05\,V_{\mathrm{total}}$$

$$V_{\mathrm{hebdo}}=115\,\mathrm{m^3}$$

La capacité affichée de la citerne est de $38{,}33\,\mathrm{m^3}$. Pour estimer le nombre de livraisons, on commence par calculer le quotient des volumes.

$$\frac{V_{\mathrm{hebdo}}}{V_{\mathrm{citerne}}}=\frac{115}{38{,}33}$$

Ce quotient est très proche de 3. La capacité affichée est traitée comme une valeur arrondie, et l'on retient **trois livraisons par semaine**.

Pour chaque livraison, le camion parcourt 10 km à l'aller et 10 km au retour.

$$d_{\mathrm{hebdo}}=3\times 2\times 10\,\mathrm{km}$$

$$d_{\mathrm{hebdo}}=60\,\mathrm{km}$$

Le camion émet $1\,218\,\mathrm{g}$ de $\mathrm{CO_2}$ par kilomètre, soit $1{,}218\,\mathrm{kg}$ par kilomètre. On obtient la masse hebdomadaire en multipliant la distance par ce facteur.

$$m_{\mathrm{hebdo}}=d_{\mathrm{hebdo}}\,f_{\mathrm{camion}}$$

$$m_{\mathrm{hebdo}}=73{,}08\,\mathrm{kg}$$

$$m_{\mathrm{an}}=52\,m_{\mathrm{hebdo}}$$

$$m_{\mathrm{an}}\approx 3\,800\,\mathrm{kg}$$

L'approvisionnement occasionne donc **environ 3,80 tonnes de $\mathrm{CO_2}$ par an** dans ce scénario.

> [!METHODE]
> Trois chargements totalisent $114{,}99\,\mathrm{m^3}$ avec la capacité affichée. L'écart de $0{,}01\,\mathrm{m^3}$ avec $115\,\mathrm{m^3}$ est compatible avec la précision des données. Si les volumes étaient exacts, il faudrait arrondir le nombre de rotations à l'entier supérieur et compter quatre allers-retours, soit environ $5\,067\,\mathrm{kg}$ de $\mathrm{CO_2}$ par an.

### Q2.3

> [!INDICATION]
> Traduire la fréquentation annuelle en nombre de voitures en comptant le conducteur parmi les occupants. Reprendre ensuite le calcul distance × facteur d'émission.

#### Solution

Dans le scénario de Palavas-les-Flots, une voiture transporte quatre visiteurs, conducteur compris. La fréquentation retenue est de $400\,000$ personnes par an.

$$n_{\mathrm{voitures}}=\frac{n_{\mathrm{visiteurs}}}{4}$$

$$n_{\mathrm{voitures}}=100\,000$$

L'aller-retour entre Odysseum et Palavas-les-Flots mesure 20 km par voiture.

$$d_{\mathrm{an}}=100\,000\times 20\,\mathrm{km}$$

$$d_{\mathrm{an}}=2\,000\,000\,\mathrm{km}$$

Une voiture émet $120\,\mathrm{g}$ de $\mathrm{CO_2}$ par kilomètre, soit $0{,}120\,\mathrm{kg}$ par kilomètre.

$$m_{\mathrm{an}}=d_{\mathrm{an}}\,f_{\mathrm{voiture}}$$

$$m_{\mathrm{an}}=240\,000\,\mathrm{kg}$$

Les allers-retours des visiteurs produiraient **240 tonnes de $\mathrm{CO_2}$ par an** selon ce modèle, contre environ **3,80 tonnes** pour les livraisons d'eau vers Odysseum. Ce poste de comparaison favorise donc le choix d'Odysseum.

> [!METHODE]
> Préciser le périmètre de la conclusion. Ici, la comparaison concerne deux postes de transport définis par l'énoncé. La fréquentation, les modes d'accès et les distances effectivement parcourues seraient aussi à considérer dans un bilan complet.

### Gestion du bassin A3

Le circuit LSS1 maintient la qualité de l'eau avec plusieurs traitements qui visent des paramètres différents. Le bassin A3 utilise aussi une pompe de brassage, qui met l'eau du bassin en mouvement.

### Q2.4

> [!INDICATION]
> Relever les matériels repérés 1 à 5 sur le DT8. Associer chacun au paramètre ou au polluant qu'il traite à l'aide de DT5 et DT7.

#### Solution

| Repère du DR3 | Matériel | Fonction dans le LSS1 |
|---|---|---|
| 1 | Filtre biologique | Éliminer les nitrates. |
| 2 | Écumeur et ozoneur | Éliminer une partie des matières organiques par écumage, les oxyder par ozonation et participer à l'oxygénation. |
| 3 | Filtre à sable | Retenir les particules en suspension. |
| 4 | Stérilisateur à rayonnement UV | Inactiver des virus, bactéries et parasites. |
| 5 | Échangeur de chaleur à plaques | Maintenir l'eau du bassin autour de $18\,^{\circ}\mathrm C$. |

Le filtre à sable agit sur les solides en suspension. Les opérations du repère 2 visent les matières organiques, et le repère 4 limite les agents pathogènes. L'échangeur permet de transférer de la chaleur entre les circuits thermiques et l'eau du bassin.

### Q2.5

> [!INDICATION]
> Partir des repères E et S du bassin A3 et suivre les traits jusqu'aux appareils du local technique. Repérer à part les conduites évacuées du circuit.

> [!INDICATION]
> Chercher les apports dont le nom figure dans la légende du DT8. Regrouper les trois catégories d'eau et les apports extérieurs dans les deux rubriques du DR3.

#### Solution

| Tracé du DR3 | Circuit hydraulique |
|---|---|
| Trait à tirets courts | Eau de sortie des bassins à traiter. Pour A3, cette eau quitte le bassin par la surverse S. |
| Flèche évidée | Eau de mer usée, évacuée de la boucle de traitement. |
| Trait continu | Eau propre à l'entrée des bassins. Elle arrive dans A3 par le refoulement E. |

Le DR3 recense cinq éléments extérieurs à faire entrer dans le circuit selon les besoins du traitement.

- **Air d'aération**.
- **Eau de mer neuve**.
- **Eau douce**.
- **Ozone**.
- **Air de décolmatage**.

> [!METHODE]
> Pour reconnaître une conduite, suivre ses extrémités. Une conduite qui ramène l'eau aux buses de refoulement appartient au retour traité. Le rejet usé quitte la boucle de recyclage.

### Q2.6

> [!INDICATION]
> Repérer le volume à traiter et le débit de filtration dans le DT6. Utiliser le débit d'un seul côté de la boucle et convertir le résultat en minutes.

#### Solution

Le volume d'eau à traiter est de $21\,\mathrm{m^3}$. Le débit de filtration est de $13\,\mathrm{m^3\,h^{-1}}$ aussi bien au refoulement E qu'à la surverse S. Le temps nécessaire pour faire circuler un volume égal à celui à traiter s'obtient à débit constant.

$$t=\frac{V}{Q}$$

$$t=\frac{21}{13}\,\mathrm h$$

$$t=\frac{1\,260}{13}\,\mathrm{min}$$

$$t\approx 96{,}92\,\mathrm{min}$$

Le critère est vérifié, puisque **le temps calculé est inférieur à 97 minutes**. La marge est faible, d'environ cinq secondes.

> [!PIEGE]
> E et S sont l'entrée et la sortie de la même circulation. Le débit à employer est $13\,\mathrm{m^3\,h^{-1}}$. Comparer au seuil avant d'arrondir à la minute.

### Q2.7

> [!INDICATION]
> Examiner le devenir des particules retenues dans le filtre. Mettre cette contrainte d'entretien en relation avec la faible végétation du bassin et avec le devenir de l'eau de lavage.

#### Solution

Les particules s'accumulent dans le filtre à sable et risquent de le **colmater**. Le filtre doit être nettoyé, ce qui génère de l'eau de mer usée. La circulation de l'eau par les pompes consomme aussi de l'énergie.

Dans un aquarium bien végétalisé, les végétaux assimilent une partie des nitrates issus de la transformation des déchets azotés. Le bassin A3 contient peu de végétation afin de faciliter l'observation des poissons. La régulation naturelle est donc limitée. Le maintien de la qualité de l'eau demande des traitements et des renouvellements qui augmentent les besoins de pompage et peuvent entraîner des transports d'eau de mer supplémentaires.

Il faut **traiter l'eau de mer usée avant son rejet vers le réseau d'eaux usées de Montpellier**.

> [!METHODE]
> Relier chaque inconvénient à sa cause. Le dépôt de particules explique le colmatage. La faible assimilation par les plantes explique une partie du besoin de traitement.

### Q2.8

> [!INDICATION]
> Suivre les conséquences du mouvement de l'eau à sa surface et près du fond. Rechercher dans le DT8 l'appareil qui produit cette circulation dans le bassin A3.

#### Solution

Le brassage renouvelle l'eau au contact de l'air, favorise la dissolution de l'oxygène et l'évacuation du dioxyde de carbone dissous lorsque l'eau en est chargée. L'agitation limite le film de surface. La mise en mouvement de l'eau du bassin réduit aussi les zones stagnantes où des polluants pourraient s'accumuler. Elle entraîne des sédiments vers les zones de collecte.

Le matériel à employer pour remplir cette fonction dans le bassin A3 est **une pompe de brassage**.

### Q2.9

> [!INDICATION]
> Choisir d'abord la famille de courbes compatible avec l'alimentation. Placer ensuite le débit et la hauteur demandés sur les deux axes du DT9.

> [!INDICATION]
> À la valeur du débit demandé, chercher les modèles qui disposent d'une hauteur au moins égale à celle demandée.

#### Solution

L'alimentation est triphasée. On utilise donc le tracé des pompes **AV triphasées**. Sur le graphique, on reporte le débit demandé, **$30\,\mathrm{m^3\,h^{-1}}$**, en abscisse et la HMT de **$2{,}5\,\mathrm m$** en ordonnée. À ce débit, la courbe de l'AV 250 passe au-dessus de la hauteur demandée. Les autres modèles triphasés représentés ont un domaine de débit inférieur. On retient donc **l'AV 250 triphasée, 400 V, référence 58 50 210**.

La valeur à employer pour le choix reste le débit de $30\,\mathrm{m^3\,h^{-1}}$ fixé par l'énoncé.

> [!METHODE]
> Pour sélectionner une pompe, associer le débit à la hauteur exigée. Une valeur de débit maximal annoncée pour la série seule ne suffit pas. Dans une étude plus poussée, le point de fonctionnement réel se trouve à l'intersection de la courbe de la pompe avec celle du réseau hydraulique.

### Éclairage du bassin des mérous et murènes

Le choix des sources lumineuses répond à deux objectifs liés. Les visiteurs doivent voir les poissons, et les animaux doivent bénéficier d'une lumière et d'un rythme adaptés.

### Q2.10

> [!INDICATION]
> Lire l'exigence d'éclairage du DT5. Dans le DT10, distinguer la quantité de lumière, sa couleur apparente et la dépense électrique associée.

#### Solution

L'éclairage doit **mettre en valeur les mérous et les murènes pour les visiteurs**, tout en procurant des conditions lumineuses proches du milieu naturel qui contribuent à l'équilibre biologique du bassin.

| Paramètre | Signification pour le choix |
|---|---|
| Flux lumineux, en lumens | Quantifier la lumière émise et adapter le niveau lumineux aux besoins du bassin. |
| Température de couleur, en kelvins | Choisir l'apparence de la lumière et la faire évoluer selon le moment du jour. |
| Rendement lumineux, en lumens par watt | Évaluer la quantité de lumière émise par watt électrique absorbé. |

Avec $\Phi_v$ le flux et $P_{\mathrm{abs}}$ la puissance absorbée, le rendement lumineux, aussi appelé efficacité lumineuse, est donné par

$$\eta_v=\frac{\Phi_v}{P_{\mathrm{abs}}}$$

À flux égal, un rendement lumineux plus élevé permet de réduire la puissance électrique absorbée.

### Q2.11

> [!INDICATION]
> Lire les deux extrêmes sur la carte du DT11. Vérifier à quelle hauteur cette carte se rapporte, puis utiliser le DT10 pour expliquer l'effet de l'eau sur la lumière.

#### Solution

La carte de la **surface de l'eau** du DT11 indique un maximum de **5 760** et un minimum de **162**, tous deux donnés en **lm** par le dossier. L'unité de l'éclairement au sens photométrique est le lux, c'est-à-dire le lumen par mètre carré. On conserve ici l'unité portée par le document pour le relevé.

Les deux extrêmes concernent des zones différentes de la même surface. Ces relevés sont faits à la surface, à $2{,}25\,\mathrm m$ au-dessus du fond. Au cours de sa propagation, une partie de la lumière est absorbée ou diffusée par l'eau. Le fond reçoit donc moins de lumière que la surface.

Les zones éclairées améliorent l'observation des poissons. Les zones d'ombre contribuent à reproduire la diversité des conditions du milieu naturel et offrent des possibilités de retrait aux poissons.

> [!PIEGE]
> Éviter d'utiliser le minimum de la carte de surface comme mesure au fond du bassin. Une valeur au fond demanderait une mesure ou un modèle d'atténuation adapté.

### Q2.12

> [!INDICATION]
> Utiliser le DT10 pour associer les deux températures de couleur à des moments de la journée. Relever dans le DT11 les caractéristiques des luminaires correspondants.

> [!INDICATION]
> Dans l'algorigramme, chaque action est précédée d'un test sur l'heure courante. Si l'heure seuil n'est pas atteinte, le test doit être répété.

#### Solution

Le cycle reproduit une alternance régulière de jour et de nuit. Il évoque une lumière chaude au lever et au coucher du soleil et ajoute une lumière plus froide pendant la journée. Cette évolution respecte le rythme biologique des poissons et accompagne les heures de visite.

| Projecteurs | Type | Puissance par lampe | Flux par lampe | Température de couleur | Rôle |
|---|---|---:|---:|---:|---|
| L-1, L-5, L-6 | HQI 50 | 50 W | 930 lm | 3 000 K | Lumière chaude du lever et du coucher |
| L-2, L-3, L-4 | HQI 150 | 150 W | 12 500 lm | 6 000 K | Apport de lumière froide en journée |

À l'issue du cycle précédent, les deux groupes sont éteints. Pour le nouveau cycle, le DR4 enchaîne les tests et les actions ci-dessous. Si la condition est fausse, le cycle attend en testant de nouveau l'heure. Si elle est vraie, il exécute l'action et passe à la ligne suivante.

| Condition sur l'heure courante | Action |
|---|---|
| Au moins 8 h | Allumer les HQI 50 W. |
| Au moins 9 h | Allumer les HQI 150 W. |
| Au moins 19 h | Éteindre les HQI 150 W. |
| Au moins 20 h | Éteindre les HQI 50 W. |

Le cycle journalier se termine à l'issue de la dernière action. Entre 9 h et 19 h, **les deux groupes fonctionnent**. De 8 h à 9 h et de 19 h à 20 h, seules les lampes chaudes restent allumées.

### Q2.13

> [!INDICATION]
> Relire le cas d'utilisation du DT5. Pour étayer chaque partie de la réponse, relever ce que le décor, l'éclairage et le traitement de l'eau apportent, puis relever une différence avec le milieu naturel.

#### Solution

Le bassin répond au cas d'utilisation, qui est **d'observer les mérous et les murènes de Méditerranée**. La circulation, la filtration et l'oxygénation maintiennent une eau propice à la vie des poissons et assez claire pour leur observation. Le décor comporte des rochers et des tuyaux aménagés pour les murènes. Le cycle d'éclairage et les zones de lumière et d'ombre contribuent à restituer les conditions de leur habitat.

La reproduction du milieu naturel reste **partielle**. La faible quantité d'algues et de plantes, liée notamment à la recherche de visibilité, limite le rôle de la végétation dans l'écosystème du bassin. L'installation s'appuie donc sur le traitement technique de l'eau pour maintenir les conditions de vie et d'observation.

### Analyse de la gestion de l'entretien et de la maintenance de l'aquarium

La supervision s'appuie sur un réseau local et une liaison vers Internet. Lire le DT13 en situant chaque appareil ou interface par rapport à cette frontière.

### Q2.14

> [!INDICATION]
> Repérer l'exigence liée au réseau dans le DT5. Dans le DT13, suivre les deux côtés du routeur vers le réseau local et vers le superviseur à distance.

#### Solution

Le réseau permet de **surveiller et contrôler à distance les paramètres du bassin A3**, comme la température ou le pH, et de transmettre les alarmes, par exemple lors d'un défaut de la pompe de brassage.

| Interface du routeur modem | Adresse de l'étude | Rôle |
|---|---|---|
| WAN | **89.250.10.17** | Adresse publique utilisée du côté Internet pour communiquer avec le superviseur distant. |
| LAN | **192.168.1.1** | Adresse privée utilisée du côté local pour communiquer avec les équipements de l'aquarium. |

### Q2.15

> [!INDICATION]
> Suivre le chemin des données d'un poste local vers Internet et repérer le dispositif commun aux deux réseaux.

#### Solution

Le routeur modem ADSL est **la passerelle entre le LAN de l'aquarium et le WAN**. Côté local, son interface possède l'adresse privée donnée en Q2.14. Lorsqu'une machine du LAN doit envoyer des données à un destinataire situé hors de son sous-réseau, elle les confie à cette passerelle. Le routeur les achemine vers le réseau extérieur par sa connexion ADSL. Cela permet notamment de relier la supervision locale et la télémaintenance à distance.

### Q2.16

> [!INDICATION]
> Transformer le préfixe CIDR donné sur le DT13 en masque décimal. Appliquer le masque à une adresse locale, puis vérifier que le résultat se généralise.

> [!INDICATION]
> Pour l'inventaire, relever les effectifs annoncés par groupes et compter l'interface locale de la passerelle.

#### Solution

Le suffixe **/24** signifie que les 24 premiers bits de l'adresse repèrent le réseau. Le masque correspondant est **255.255.255.0**. Le ET logique conserve les trois premiers octets. Le dernier devient 0, car les bits correspondants du masque sont tous nuls.

$$192.168.1.x\;\mathbin{\mathrm{ET}}\;255.255.255.0=192.168.1.0$$

L'adresse du réseau est donc **192.168.1.0/24**. Les équipements représentés sur le LAN ont tous ce même préfixe sous ce masque et des adresses d'hôtes distinctes. Dans la structure du DT13, leurs connexions au réseau local leur permettent de communiquer directement entre eux.

Le décompte du LAN comprend deux groupes de dix PC, le groupe de six appareils, une imprimante, un groupe de trois appareils et l'interface locale de la passerelle.

$$N=10+6+10+1+3+1$$

$$N=31$$

On dénombre **31 équipements ou interfaces adressés** sur ce LAN.

> [!PIEGE]
> Un masque commun permet de calculer les préfixes. Pour conclure que deux équipements appartiennent au même sous-réseau, il faut aussi vérifier que leurs préfixes coïncident.

### Q2.17

> [!INDICATION]
> Chercher une technologie qui donne accès au LAN aux tablettes en déplacement. Pour dénombrer les adresses restantes, utiliser le nombre de bits d'hôte et tenir compte des adresses réservées.

> [!INDICATION]
> Proposer aussi un service qui bénéficie directement au public. Préciser ce que ce service apporterait pendant la visite.

#### Solution

On raccorde **un équipement Wi-Fi en mode point d'accès** au LAN, avec plusieurs points d'accès si la couverture du bâtiment l'exige. Les soigneurs peuvent consulter sur tablette les informations et alarmes du bassin, naviguer sur Internet et utiliser la messagerie via la passerelle ADSL.

Le préfixe /24 laisse huit bits d'hôte. Parmi les $2^8$ adresses possibles, **192.168.1.0** désigne le réseau et **192.168.1.255** désigne la diffusion. L'adressage laisse donc 254 places pour les équipements du LAN.

$$N_{\mathrm{hôtes}}=2^8-2$$

$$N_{\mathrm{hôtes}}=254$$

$$N_{\mathrm{disponibles}}=254-31$$

$$N_{\mathrm{disponibles}}=223$$

**223 tablettes** peuvent donc recevoir une adresse d'hôte dans le décompte de l'énoncé, si les adresses restantes leur sont toutes attribuées. Ce nombre donne la capacité théorique de l'espace d'adressage. La couverture, le nombre de connexions pris en charge et les éventuelles adresses affectées aux nouveaux équipements modifient la capacité disponible en pratique.

Un autre usage possible est un **parcours de visite interactif** accessible par un Wi-Fi invité. Le visiteur pourrait consulter devant chaque bassin des fiches sur les espèces, des contenus en plusieurs langues et des quiz sur leur habitat. L'information serait disponible au moment où il observe les poissons, ce qui enrichirait la découverte et la sensibilisation à la biodiversité.

## Bilan

- En mécanique, suivre la chaîne **liaisons → mouvement → actions extérieures → dimensionnement**. Pour trois forces planes non parallèles à l'équilibre, exploiter la concurrence des supports avant de fermer le triangle des forces.
- Dans un calcul de transport ou de débit, préparer les unités et conserver la précision jusqu'à la comparaison finale. Une distance aller-retour compte deux trajets élémentaires. Les débits d'entrée et de sortie d'une même boucle décrivent le même écoulement.
- Pour lire un dossier technique, associer chaque exigence à la grandeur et au document utiles. Un point de fonctionnement de pompe associe débit et HMT. Un cycle d'éclairage se vérifie en retrouvant l'état des lampes entre deux heures de commutation.
- En réseau, identifier le **préfixe du LAN**, les adresses d'hôte et la passerelle. Le calcul des places disponibles et la couverture Wi-Fi répondent à deux questions différentes.
