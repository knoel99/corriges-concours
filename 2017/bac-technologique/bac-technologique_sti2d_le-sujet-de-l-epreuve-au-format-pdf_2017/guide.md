# Bac technologique STI2D — Le sujet de l'épreuve au format Pdf 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/41b99f418c16951b07ab523ccb6367492bda51e0#diff-4b908ed96a1e28ec525c668290358220d94f2e4fc11e71e6d8482b2eae7170f5) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux du 11 septembre 2017 (17ET2DMLR3, coefficient 8) dure quatre heures, avec calculatrice autorisée. Elle étudie l’aquarium Mare Nostrum de Montpellier. Deux parties indépendantes mobilisent la mécanique, l’hydraulique, la gestion de l’eau, l’éclairage et les réseaux informatiques.

La répartition proposée est d’une heure pour la partie sur le simulateur et de trois heures pour celle sur le bassin A3. Dans la première, le tracé du DR2 et la sélection du vérin concentrent les calculs. Dans la seconde, plusieurs réponses se trouvent en associant une fonction à un élément du dossier technique. Garder du temps pour les calculs d’émissions, la lecture du catalogue de pompes et le comptage des adresses. Le sujet demande de rendre les quatre documents réponses.

## Partie 1 — Étude du simulateur de tempête

Le mouvement de l’attraction se lit sur le schéma cinématique. L’équilibre de la structure en position horizontale, puis la simulation du vérin sur tout son déplacement, donnent deux efforts qui répondent à des questions différentes.

### Q1.1

> [!INDICATION]
> Sur le DR1, repérez les deux solides reliés par chaque symbole et situez les axes dans le repère dessiné. Pour remplir le tableau, examinez successivement la possibilité de translater puis de tourner suivant chaque axe.

> [!INDICATION]
> En V, imaginez le corps et la tige du vérin cylindrique pris seuls. Examinez le mouvement le long de l’axe et le mouvement autour du même axe.

#### Solution

Les pivots en C, B et A ont leurs axes perpendiculaires au plan de la figure, donc parallèles à $\vec z$. L’axe de la tige du vérin est parallèle à $\vec y$ dans le repère du DR1.

| Solides en liaison | Liaison à inscrire au DR1 |
|---|---|
| Bâti {0} et structure bateau {1} | Pivot d’axe $(C,\vec z)$ |
| Bâti {0} et corps du vérin {2} | Pivot d’axe $(B,\vec z)$ |
| Corps {2} et tige {3} | Pivot glissant d’axe $(V,\vec y)$ |
| Structure bateau {1} et tige {3} | Pivot d’axe $(A,\vec z)$, donné sur le document |

| Axe | $T$ en A | $R$ en A | $T$ en V | $R$ en V |
|---|---:|---:|---:|---:|
| $x$ | 0 | 0 | 0 | 0 |
| $y$ | 0 | 0 | 1 | 1 |
| $z$ | 0 | 1 | 0 | 0 |

> [!METHODE]
> Un pivot autorise une rotation autour de son axe. Un pivot glissant autorise aussi la translation suivant cet axe. Le tableau décrit chaque liaison séparément. Une fois le mécanisme assemblé, les autres liaisons imposent leurs propres contraintes et la course du vérin est le mouvement utile en V.

### Q1.2

> [!INDICATION]
> Identifiez le point qui reste fixe lorsque le bateau pivote. Reliez le point A à ce point fixe. Pour nommer le mouvement du bateau, identifiez la direction physique de l’axe par rapport à la coque.

#### Solution

Le point C appartient à l’axe fixe de la liaison pivot entre {0} et {1}. Les points C et A appartiennent à la même structure rigide, donc la longueur CA reste constante. Comme A se déplace dans le plan de la figure, **il décrit un arc de cercle de centre C et de rayon CA**.

L’axe du pivot est orienté en travers du bateau. L’avant du bateau monte ou descend suivant son inclinaison, ce qui correspond **au tangage** dans le vocabulaire du DT1.

> [!PIEGE]
> Les deux repères du sujet répondent à des usages différents. Examinez la position réelle de l’axe par rapport à la coque avant d’appliquer les définitions de tangage, roulis et lacet. En particulier, le déplacement vertical de l’avant appartient ici à une rotation du bateau.

### Q1.3

> [!INDICATION]
> Isolez l’ensemble qui porte les visiteurs. Relevez le point d’application et le support de chaque force. Quelle force pouvez-vous chiffrer directement ?

> [!INDICATION]
> Faites d’abord concourir les trois supports. Sur un tracé séparé, dessinez le vecteur connu à l’échelle et cherchez les deux côtés qui ferment le triangle des forces.

#### Solution

La structure {1} reçoit le poids de l’ensemble appliqué en G, la poussée du vérin en A le long de $(AB)$ et la réaction du bâti en C. Le poids est vertical et dirigé vers le bas. Les cinq tonnes correspondent à 5 000 kg.

$$P=mg$$

$$P=5\,000\times 10\ \mathrm{N}$$

$$\boxed{P=50\ \mathrm{kN}}$$

Les actions s’équilibrent en force et en moment. On construit d’abord le point I à l’intersection de la verticale passant par G et de $(AB)$. Les deux premières forces ont un moment nul par rapport à I. Pour que le moment total en I soit nul, la réaction passe elle aussi par I, donc son support est $(CI)$.

La condition de résultante nulle s’écrit

$$\vec P+\vec F_{3\to 1}+\vec F_{0\to 1}=\vec 0$$

Le poids de 50 000 N se représente par un segment fléché vertical vers le bas, de longueur 100 mm à l’échelle du DR2. De sa pointe, on trace une parallèle à $(AB)$. De son origine, on trace une parallèle à $(CI)$. On oriente le deuxième vecteur de la pointe du poids vers l’intersection de ces parallèles, puis le troisième de cette intersection vers l’origine du poids.

La mesure du deuxième côté du triangle donne environ 54 mm, et le troisième mesure environ 56 mm. Cela donne les actions suivantes.

| Action | Point | Support | Sens | Intensité |
|---|---|---|---|---:|
| Poids de la structure avec les visiteurs | G | Verticale | Vers le bas | 50 kN |
| Tige du vérin sur la structure | A | $(AB)$ | De B vers A | **Environ 27 kN** |
| Bâti sur la structure | C | $(CI)$ | De I vers C, vers le haut et l’arrière | **Environ 28 kN** |

> [!METHODE]
> Le tracé sur le solide détermine les supports. Le triangle tracé à l’échelle donne séparément le sens et l’intensité des forces. Vérifiez la fermeture en suivant les flèches dans l’ordre, une pointe reliée à l’origine de la suivante.

### Q1.4

> [!INDICATION]
> Repérez 3 s sur l’axe du temps, rejoignez la courbe puis projetez sur l’axe des forces. Ramenez la lecture et votre résultat graphique à la même unité.

#### Solution

La position horizontale correspond à $t=3\ \mathrm{s}$. La courbe du DT2 donne à cet instant **environ 27 612 N**, soit 27,6 kN. L’écart avec les 27 kN de Q1.3 est de l’ordre de 0,6 kN, soit environ 2 %.

Le tracé de statique est approximatif, puisque 1 mm de mesure représente 500 N et que la direction des forces est obtenue elle aussi graphiquement. La simulation calcule l’effort au cours du mouvement. Les valeurs sont donc compatibles à la précision de cette comparaison.

> [!PIEGE]
> L’ordonnée du DT2 est graduée autour de 27 600 N. Sa plage réduite amplifie visuellement la variation d’effort tout au long de la course.

### Q1.5

> [!INDICATION]
> Cherchez le maximum sur la totalité de la courbe du DT2. Dans la relation pression-force, choisissez la surface sur laquelle agit le fluide en poussée.

> [!INDICATION]
> Convertissez la pression en pascals puis isolez le diamètre. Dans le DT3, vérifiez la colonne d’alésage et la course sur la même ligne.

#### Solution

L’ordonnée maximale de la courbe est **27 642 N à 6 s, en position haute**. Lors d’une poussée, le fluide exerce sa pression sur toute la section du piston. Avec $F=pS$, il faut au moins la surface $F_{\max}/p$.

$$p=30\times 10^5\ \mathrm{Pa}$$

$$S=\frac{\pi D^2}{4}$$

$$D_{\min}=\sqrt{\frac{4F_{\max}}{\pi p}}$$

$$D_{\min}=\sqrt{\frac{4\times 27\,642}{\pi\times 3{,}0\times 10^6}}\ \mathrm{m}$$

$$\boxed{D_{\min}\approx 108{,}3\ \mathrm{mm}}$$

Le diamètre B désigne l’alésage dans le catalogue. La poussée d’un alésage de 100 mm sous 30 bar vaut environ 23,6 kN, ce qui est inférieur au besoin. L’alésage de 120 mm donne environ 33,9 kN. Pour une course de 1 000 mm, la référence à retenir est **DE70120100**, double effet.

> [!METHODE]
> Une grandeur minimale obtenue par le calcul devient une borne de sélection. Vérifiez aussi les contraintes indépendantes, ici la course. Dans un vérin en traction, la tige occupe une partie de la surface pressurisée et le calcul emploie la surface annulaire.

### Q1.6

> [!INDICATION]
> Reprenez la liste des mouvements du navire dans le DT1. Puis relisez la fonction du diagramme de cas d’utilisation et relevez les effets de l’attraction qui aident à la remplir.

#### Solution

**La reproduction mécanique est partielle.** Le pivot impose une rotation autour d’un axe transversal. Le vérin commande donc le tangage, alors que le DT1 décrit aussi le roulis et le lacet, ainsi que le pilonnement, l’embardée et le cavalement.

**L’attraction fait ressentir les sensations d’une tempête sur un bateau.** Le mouvement mécanique, dont le débattement à l’avant atteint 1 m selon le DT1, s’ajoute aux images de la mer déchaînée projetées, au vent, à l’eau sur les hublots, au tonnerre et aux éclairs. Les visiteurs perçoivent plusieurs indices cohérents de la tempête.

## Partie 2 — Étude du bassin des mérous et murènes (Méditerranée)

Les premières questions comparent deux implantations. Le dossier technique permet ensuite de suivre la circulation de l’eau et les différentes commandes du bassin A3, puis de dimensionner l’ajout des tablettes au réseau.

**Implantation de l’aquarium**

### Q2.1

> [!INDICATION]
> Dans la mise en situation et le DT4, relevez un argument sur l’accès, un sur le quartier et un sur l’intérêt du projet pour l’agglomération.

#### Solution

- Desserte par l’A9, la RD66 et le tramway, avec une gare TGV prévue.
- Quartier ludico-commercial en essor, favorable à la fréquentation de l’aquarium.
- Offre locale de loisirs et de sensibilisation à la préservation de la biodiversité marine.

### Q2.2

> [!INDICATION]
> Transformez le pourcentage de renouvellement en fraction du volume d’eau salée total. Divisez le besoin hebdomadaire par la capacité d’une citerne.

> [!INDICATION]
> Une rotation comprend un aller et un retour. Calculez le kilométrage cumulé sur l’année, puis utilisez le facteur d’émission dans l’unité demandée.

#### Solution

Le DT4 donne environ 2 300 m³ d’eau de mer. Le taux hebdomadaire de renouvellement est de 5 %.

$$V_{\mathrm{sem}}=0{,}05\times V_{\mathrm{total}}$$

$$\boxed{V_{\mathrm{sem}}=115\ \mathrm{m^3}}$$

Une citerne emporte 38,33 m³. Le quotient est très voisin de 3. Trois citernes représentent 114,99 m³. **Trois rotations hebdomadaires** couvrent le besoin à la précision des volumes donnés.

Chaque rotation représente 20 km. Sur 52 semaines, la distance totale parcourue vaut

$$d_{\mathrm{an}}=3\times 52\times 20\ \mathrm{km}$$

$$d_{\mathrm{an}}=3\,120\ \mathrm{km}$$

Le facteur donné de 1 218 g par kilomètre vaut 1,218 kg par kilomètre. On multiplie la distance annuelle par ce facteur.

$$m_{\mathrm{camion}}=3\,120\times 1{,}218\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{camion}}\approx 3\,800\ \mathrm{kg}\ \text{de CO}_2\ \text{par an}}$$

> [!METHODE]
> Une capacité donne normalement lieu à un arrondi par excès du nombre de chargements. Ici, le volume total du DT4 est approximatif et l’écart entre trois citernes et le besoin calculé est de 0,01 m³, soit 10 L. Si 115,00 m³ et 38,33 m³ étaient des valeurs exactes à respecter, il faudrait quatre rotations et l’émission annuelle serait de 5 066,88 kg de CO₂.

### Q2.3

> [!INDICATION]
> Comptez le conducteur avec les passagers pour obtenir l’occupation de chaque voiture. Appliquez le facteur kilométrique au déplacement du véhicule sur la distance aller-retour.

#### Solution

Avec un conducteur et trois passagers, chaque voiture transporte quatre visiteurs. Le nombre d’allers-retours est donc

$$N_{\mathrm{voitures}}=\frac{400\,000}{4}$$

$$N_{\mathrm{voitures}}=100\,000$$

Chaque véhicule parcourt 20 km et émet 0,120 kg de CO₂ par kilomètre.

$$m_{\mathrm{voitures}}=100\,000\times 20\times 0{,}120\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{voitures}}=240\,000\ \mathrm{kg}\ \text{de CO}_2\ \text{par an}}$$

L’implantation de l’aquarium à Odysseum nécessite dans ce calcul environ 3,8 t de CO₂ par an pour l’eau. Les trajets modélisés pour les visiteurs vers Palavas représentent 240 t. **Le bilan des déplacements pris en compte favorise Odysseum**, avec ses accès routiers et ses transports en commun.

**Gestion du bassin A3**

### Q2.4

> [!INDICATION]
> Identifiez chaque repère numéroté sur le DT8. Dans le DT7, associez à chaque matériel la grandeur ou le type de pollution sur lequel il agit.

#### Solution

| Repère DT8 | Matériel de traitement | Fonction pour le LSS1 |
|---|---|---|
| 1 | Filtre biologique | Agir sur les résidus azotés. Le DT7 lui attribue l’élimination des nitrates. |
| 2 | Écumeur et ozoneur | L’ozone oxyde la matière organique. L’écumage extrait une partie des composés organiques par la mousse. |
| 3 | Filtre à sable | Retenir mécaniquement les particules en suspension et clarifier l’eau. |
| 4 | Stérilisateur UV | Désinfecter l’eau par rayonnement ultraviolet en inactivant les germes visés. |
| 5 | Échangeur thermique à plaques | Échanger de la chaleur pour maintenir l’eau du circuit autour de 18 °C. |

> [!METHODE]
> Nommez la grandeur traitée pour préciser la fonction. Le filtre à sable agit sur les matières en suspension, tandis que le filtre biologique agit sur les composés azotés. Le DT7 explique le rôle des bactéries et des plantes dans la transformation et l’absorption de ces composés.

### Q2.5

> [!INDICATION]
> Partez des repères E et S du bassin A3 sur le DT8. Suivez chacun jusqu’au local technique en observant le type de trait. Cherchez ensuite les flèches qui correspondent à un apport extérieur.

#### Solution

L’eau part du bassin par la boîte de surverse S. Elle rejoint le traitement par gravité, notamment le filtre biologique et l’écumeur. L’eau traitée revient au bassin par le refoulement E. Les sorties repérées « Eau Mer Usée » désignent les rejets issus du traitement.

| Trait du DR3 | Nature de l’eau dans ce circuit |
|---|---|
| Trait discontinu | Eau à traiter, en sortie des bassins par surverse. |
| Flèche évidée | Eau de mer usée, à évacuer. |
| Trait continu | Eau de mer traitée, refoulée à l’entrée des bassins. |

Les cinq apports extérieurs indiqués dans le DT8 sont

- **l’air d’aération**, pour les échanges gazeux dans l’eau
- **l’eau de mer neuve**, pour le renouvellement partiel
- **l’eau douce**, notamment pour compenser l’évaporation
- **l’ozone**, utilisé pour oxyder la matière organique
- **l’air de décolmatage**, pour décoller les impuretés lors du nettoyage du filtre

### Q2.6

> [!INDICATION]
> Choisissez dans le DT6 le volume d’eau à traiter et le débit correspondant à la filtration. Calculez le temps en heures, puis exprimez-le en minutes avant de comparer.

#### Solution

Un débit volumique constant vérifie $Q=V/t$. On retient le volume net de 21 m³, donné aussi comme volume à traiter. La surverse et le refoulement ont chacun un débit de 13 m³ par heure. Ces deux débits sont identiques : c’est le même flux de boucle, mesuré à la sortie S puis au retour E.

$$t=\frac{V}{Q}$$

$$t=\frac{21\times 60}{13}\ \mathrm{min}$$

$$\boxed{t\approx 96{,}92\ \mathrm{min}}$$

Le seuil de 97 minutes correspond à $1\,261/13$ minutes. La fraction calculée, $1\,260/13$, est donc **strictement inférieure à 97 minutes**.

> [!PIEGE]
> L’arrondi à la minute masque la comparaison demandée. Gardez la fraction ou deux décimales, puis énoncez la conclusion.

### Q2.7

> [!INDICATION]
> Comparez la circulation naturelle de la matière dans le DT7 à ce qui arrive aux particules piégées dans le sable. Pensez au devenir de l’eau de nettoyage.

#### Solution

**Le filtre à sable exige du pompage, de l’entretien et de l’eau de lavage.** Il accumule les particules et se colmate. Les lavages produisent de l’eau de mer usée chargée des matières retirées. En régulation biologique, des microorganismes transforment les déchets azotés et les plantes peuvent utiliser les nutriments produits. La filtration mécanique traite les matières en suspension et doit être complétée pour agir sur les composés dissous.

Les eaux de lavage doivent être **collectées et acheminées vers un traitement adapté avant rejet**. L’eau de mer neuve du LSS1 compense les pertes d’eau salée du circuit.

### Q2.8

> [!INDICATION]
> Cherchez dans le DT7 le rôle du mouvement à la surface dans les échanges avec l’air. Suivez aussi la boucle locale du bassin A3 sur les DT6 et DT8.

#### Solution

Le mouvement de l’eau renouvelle l’eau au contact de l’air. Il favorise **l’entrée d’oxygène et l’évacuation du dioxyde de carbone**. En réduisant la stagnation, il limite les accumulations locales de polluants et maintient des particules en mouvement jusqu’à leur évacuation vers le traitement.

La **pompe de brassage** remet en circulation l’eau du bassin. Le DT6 montre pour ce circuit une aspiration par crépine en fond de bassin et un refoulement en pleine eau.

### Q2.9

> [!INDICATION]
> Choisissez d’abord le graphique qui correspond à l’alimentation du moteur. À débit imposé, vérifiez la hauteur que chacune des courbes peut fournir.

> [!INDICATION]
> Une fois le type identifié par sa courbe, cherchez dans le tableau la référence qui correspond à ce type et à la tension triphasée.

#### Solution

Sur le graphique AV triphasé, on place 30 m³ par heure en abscisse et 2,5 m de HMT en ordonnée. La HMT est la hauteur d’eau équivalente à la charge hydraulique que la pompe doit fournir. Les courbes des modèles inférieurs s’arrêtent à des débits plus faibles. **L’AV 250** atteint le débit demandé et donne à 30 m³ par heure une HMT de l’ordre de 5 m, supérieure au besoin.

On sélectionne **l’AV 250 triphasée 400 V, référence 58 50 210**, de puissance 1,50 kW.

> [!METHODE]
> Le catalogue permet de vérifier que la pompe peut couvrir le besoin. Le point de fonctionnement réel se trouve à l’intersection de la courbe de pompe et de la courbe du réseau hydraulique. La courbe de ce réseau est nécessaire pour déterminer le débit réel avec précision.

**Éclairage du bassin des mérous et murènes**

### Q2.10

> [!INDICATION]
> Relevez la fonction principale dans le diagramme d’exigences. Dans le DT10, distinguez la quantité de lumière émise, sa couleur et son coût électrique. Pensez au rythme de la journée.

#### Solution

L’éclairage doit **mettre les poissons en valeur** pour l’observation et leur fournir des conditions lumineuses proches du milieu naturel.

- Le **flux lumineux** détermine la quantité de lumière émise. L’éclairement reçu varie avec la disposition des luminaires, leur orientation et la profondeur de l’eau.
- La **température de couleur** sert à évoquer une lumière chaude le matin et le soir et une lumière plus froide en pleine journée.
- L’**efficacité lumineuse**, en lumens par watt, permet de comparer la quantité de lumière produite pour une même puissance électrique.
- La **photopériode** fixe la durée des périodes éclairées et obscures, avec des horaires réguliers pour les rythmes biologiques.

> [!METHODE]
> Comparez l’efficacité de deux sources à flux lumineux donné. Le rapport du flux émis à la puissance électrique absorbée indique quelle source demande le moins de puissance pour fournir ce flux.

### Q2.11

> [!INDICATION]
> Parcourez les valeurs sur la vue de dessus du DT11 et cherchez les deux extrêmes. Le DT10 explique comment la lumière change avec la profondeur.

#### Solution

La grille en surface du DT11 indique **162 au minimum et 5 760 au maximum**, en « lm » selon la légende du document. La lumière pénètre sur 2,25 m d’eau pour atteindre le fond. Elle subit une réflexion partielle en surface et une atténuation dans l’eau. À conditions comparables, l’éclairement est plus faible au fond.

Les zones claires permettent aux visiteurs de mieux voir les poissons. Les zones atténuées offrent des abris et permettent à certaines espèces de s’éloigner d’une forte lumière. La répartition hétérogène de la lumière répond donc à la fois à la présentation du bassin et aux besoins des animaux.

> [!PIEGE]
> En photométrie, le lumen mesure le flux et le lux mesure l’éclairement reçu par unité de surface. Les deux extrêmes sont ici relevés tels qu’ils figurent sur la grille du DT11, dont la légende emploie le lumen. Une valeur précise au fond demanderait des données supplémentaires sur la répartition et l’atténuation de la lumière.

### Q2.12

> [!INDICATION]
> Sur deux lignes de temps distinctes, repérez les quatre changements d’état prévus par l’énoncé. Associez à chaque ligne les projecteurs de la bonne température de couleur dans le DT11.

> [!INDICATION]
> Dans le DR4, chaque losange attend un seuil horaire. Suivez la branche de retour si le seuil est encore à venir, puis placez l’action à exécuter quand il est atteint.

#### Solution

Du début de la journée jusqu’au crépuscule, le cycle utilise deux températures de couleur pour reproduire une évolution simple de la lumière du soleil. Le matin et en soirée, seuls les projecteurs chauds fonctionnent. Pendant la période de pleine journée, les projecteurs froids s’ajoutent. La nuit permet une phase de repos et l’horaire régulier stabilise les rythmes biologiques.

| Groupe de projecteurs | Type et repères DT11 | Température de couleur | Puissance unitaire | Flux unitaire |
|---|---|---:|---:|---:|
| Chaud | HQI 50 (L-1, L-5, L-6) | 3 000 K | 50 W | 930 lm |
| Froid | HQI 150 (L-2, L-3, L-4) | 6 000 K | 150 W | 12 500 lm |

On initialise le cycle avec les deux groupes éteints. Dans chaque losange du DR4, un test faux ramène au même losange. Un test vrai déclenche l’action puis fait avancer vers le test suivant.

| Étape | Test | Action lorsque le test réussit |
|---|---|---|
| 1 | Heure courante ≥ 8 h | Allumer les HQI 50. |
| 2 | Heure courante ≥ 9 h | Allumer les HQI 150. |
| 3 | Heure courante ≥ 19 h | Éteindre les HQI 150. |
| 4 | Heure courante ≥ 20 h | Éteindre les HQI 50 et terminer le cycle du jour. |

> [!METHODE]
> Pour contrôler le résultat, trouvez l’état des deux groupes entre deux horaires successifs. De 9 h à 19 h, les deux groupes sont allumés. L’extinction des HQI 150 à 19 h ouvre une dernière heure de lumière chaude.

### Q2.13

> [!INDICATION]
> Commencez par reprendre l’action attendue du visiteur dans le DT5. Pour la seconde conclusion, relevez ce que l’installation maintient dans le bassin et les moyens techniques qui se substituent aux phénomènes naturels.

#### Solution

**Le cas d’utilisation « Observer les mérous et murènes de Méditerranée » est satisfait.** Les parois transparentes et les zones éclairées permettent l’observation. La filtration aide à préserver la limpidité, l’échangeur maintient une eau proche de 18 °C et un brassage suffisant contribue à l’oxygénation. Les zones moins éclairées ménagent des refuges aux poissons.

**Le bassin recrée une partie des conditions du milieu méditerranéen.** Le LSS1 recycle une eau traitée et partiellement renouvelée. La faible végétalisation réduit le rôle des plantes dans l’équilibre de l’eau. Le brassage mécanique et le cycle d’éclairage à horaires fixes sont des moyens artificiels de retrouver des conditions de vie acceptables.

**Analyse de la gestion de l’entretien et de la maintenance de l’aquarium**

### Q2.14

> [!INDICATION]
> Suivez dans le DT13 le trajet entre la supervision distante et le bassin. Lisez les indications portées de chaque côté de l’équipement qui fait la jonction avec Internet.

#### Solution

**Le réseau sert à surveiller les paramètres du bassin, à remonter les alarmes et à permettre une supervision à distance.** Les mesures et états concernent notamment la température, le pH et le fonctionnement du brassage.

| Interface du routeur modem ADSL | Adresse au DT13 |
|---|---|
| Côté WAN, pour les communications via Internet | **89.250.10.17**, adresse publique |
| Côté LAN, pour les communications avec les équipements de l’aquarium | **192.168.1.1/24**, adresse privée |

Le TSX Micro, adressé en **192.168.1.42/24**, relie le bus Modbus des installations de gestion des bassins et de l’éclairage au réseau local de supervision.

### Q2.15

> [!INDICATION]
> Cherchez quel équipement se trouve à la fois sur Internet et sur le réseau interne. Suivez le chemin d’un paquet envoyé par un poste local au superviseur distant.

#### Solution

Le routeur modem ADSL constitue la **passerelle de sortie et d’entrée du LAN**. Il transfère les paquets entre le réseau local et le réseau externe. La partie modem établit la liaison avec le fournisseur d’accès par ADSL. Les échanges extérieurs des postes en adresse privée peuvent passer par une traduction d’adresses qui utilise l’adresse publique du routeur.

> [!METHODE]
> Le commutateur relie les équipements Ethernet à l’intérieur du LAN. Le routeur a des interfaces sur deux réseaux et peut faire passer des paquets de l’un à l’autre. Les informations de télémaintenance franchissent donc le routeur pour atteindre le WAN.

### Q2.16

> [!INDICATION]
> Lisez le préfixe commun en fin d’adresse. Transformez-le en masque, puis appliquez le ET logique décrit dans le DT12 à une adresse privée du schéma.

> [!INDICATION]
> Pour le comptage, utilisez les totaux des groupes écrits sur le DT13. Cherchez ensuite les autres interfaces qui ont une adresse IPv4 côté LAN.

#### Solution

Le préfixe /24 donne un masque à 24 bits de poids fort à 1, soit **255.255.255.0**. Par exemple, on applique ce masque à l’adresse 192.168.1.42 du TSX Micro. Les octets 192, 168 et 1 sont conservés et le dernier octet est mis à zéro. On obtient **le réseau 192.168.1.0/24**.

Le même calcul pour les autres appareils du LAN donne le même résultat, puisque leurs trois premiers octets sont identiques. Le DT13 montre leur raccordement Ethernet au switch. Chacun disposant de sa propre adresse dans ce sous-réseau, ils peuvent échanger directement sur le LAN.

| Équipements IPv4 visibles ou dénombrés au DT13 | Nombre |
|---|---:|
| PC des salles de réunion et de projection | 10 |
| Appareils de gestion technique des circuits et du traitement d’air | 6 |
| PC de la billetterie et des services | 10 |
| Supervision locale et TSX Micro | 3 |
| Imprimante en 192.168.1.35 | 1 |
| **Sous-total des équipements reliés au réseau local** | **30** |
| Interface du routeur en 192.168.1.1 | 1 |
| **Adresses IPv4 occupées sur le LAN** | **31** |

> [!METHODE]
> Le comptage des adresses suit les interfaces du LAN. Le TSX Micro compte comme équipement Ethernet dans le groupe de trois. Les appareils visibles en aval du TSX Micro sont sur Modbus et le switch du schéma n’a pas d’adresse IP répertoriée.

### Q2.17

> [!INDICATION]
> Les soigneurs doivent rester connectés en se déplaçant. Proposez un accès sans fil relié à l’infrastructure du LAN et expliquez par quel équipement les tablettes pourront atteindre Internet.

> [!INDICATION]
> Comptez les bits d’hôte, retirez les adresses réservées puis les adresses déjà occupées. Précisez l’effet de l’ajout de points d’accès sur ce nombre.

#### Solution

**Des points d’accès Wi-Fi raccordés au switch** offrent la mobilité voulue. Leur répartition doit couvrir les zones où se déplacent les soigneurs. Les tablettes accèdent aux données et alarmes sur le LAN, puis utilisent le routeur ADSL pour Internet et la messagerie.

Sur le réseau 192.168.1.0/24, il reste huit bits d’hôte. L’adresse 192.168.1.0 identifie le réseau. L’adresse 192.168.1.255 est réservée à la diffusion. Les adresses disponibles pour les interfaces sont donc celles de 192.168.1.1 à 192.168.1.254.

$$N_{\mathrm{utilisables}}=2^8-2$$

$$N_{\mathrm{utilisables}}=254$$

$$N_{\mathrm{libres}}=254-31$$

$$\boxed{N_{\mathrm{libres}}=223}$$

Les 223 adresses sont libres avant l’installation du Wi-Fi. Un point d’accès ayant une adresse de gestion sur ce même LAN laisse donc **au plus 222 tablettes**. Pour plusieurs points d’accès ainsi adressés, retrancher une adresse par point d’accès. Le nombre obtenu est une limite du plan d’adressage. La couverture et la capacité radio déterminent la capacité de connexion effective.

Les visiteurs pourraient accéder à un parcours multimédia sur leur téléphone grâce à un accès Wi-Fi distinct de la supervision. Des contenus liés à chaque bassin les aideraient à identifier les espèces et à comprendre les milieux qu’elles occupent. Cet usage renforcerait l’attractivité de l’aquarium.

## Bilan

- **Mécanique.** Repérer l’axe physique d’un mouvement, tracer les supports des forces puis leur polygone à l’échelle, et exploiter le maximum d’une courbe pour dimensionner l’actionneur.
- **Volumes et transports.** Distinguer capacité d’une rotation, nombre de rotations et kilomètres annuels. Vérifier la précision des données et convertir le facteur d’émission avant de calculer. Pour une durée de filtration, diviser le volume net à traiter par le débit du circuit.
- **Traitement et éclairage.** Suivre les flux dans le schéma, relier les équipements aux grandeurs qu’ils contrôlent et traduire un horaire en conditions et actions successives.
- **Réseau.** Appliquer le masque aux adresses, repérer les interfaces de la passerelle et compter d’abord les adresses utilisables, puis celles déjà affectées aux équipements.
