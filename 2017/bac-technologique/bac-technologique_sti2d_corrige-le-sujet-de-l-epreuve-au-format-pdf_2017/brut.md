# Bac technologique STI2D — Corrigé — Le sujet de l'épreuve au format Pdf 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2017/bac-technologique/bac-technologique_sti2d_corrige-le-sujet-de-l-epreuve-au-format-pdf_2017/brut.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux de la session 2017 étudie l’aquarium Mare Nostrum de Montpellier. Elle dure 4 heures, avec calculatrice et sans document personnel, pour un coefficient de 8. Les deux parties sont indépendantes. La première vérifie le fonctionnement du simulateur de tempête et dimensionne son vérin. La seconde examine l’implantation de l’aquarium puis le traitement de l’eau, l’éclairage et la supervision du bassin A3, consacré aux mérous et aux murènes de Méditerranée.

## Partie 1 — Étude du simulateur de tempête

### Q1.1

#### Solution

Le graphe du DR1 forme une boucle entre les quatre solides.

| Solides reliés | Liaison |
| --- | --- |
| Bâti {0} et bateau {1} | Pivot d’axe $(C,\vec z)$ |
| Bateau {1} et tige {3} | Pivot d’axe $(A,\vec z)$ |
| Tige {3} et corps du vérin {2} | Pivot glissant en $V$, d’axe $\vec y$ |
| Corps du vérin {2} et bâti {0} | Pivot d’axe $(B,\vec z)$ |

Un **1** désigne un mouvement autorisé par la liaison prise isolément.

| Axe | Translation en A | Rotation en A | Translation en V | Rotation en V |
| --- | ---: | ---: | ---: | ---: |
| $x$ | 0 | 0 | 0 | 0 |
| $y$ | 0 | 0 | 1 | 1 |
| $z$ | 0 | 1 | 0 | 0 |

### Q1.2

#### Solution

Le solide {1} tourne par rapport au bâti {0} autour du pivot en C. Le point A, solidaire du bateau, reste à distance CA constante de C. Il décrit **un arc de cercle de centre C et de rayon CA**. La rotation autour de l’axe transversal $(C,\vec z)$ du schéma cinématique fait successivement monter et descendre l’avant du bateau. Elle reproduit **le tangage**.

### Q1.3

#### Solution

On isole le bateau {1}, visiteurs compris. Le poids a pour intensité $P=mg$.

$$P=5\,000\times 10\ \mathrm{N}$$

$$P=50\,000\ \mathrm{N}$$

La tige pousse suivant l’axe du vérin, porté par $(AB)$. Les supports de la poussée et du poids se coupent au point $I$, intersection de $(AB)$ et de la verticale passant par G. À l’équilibre, les trois forces sont coplanaires, leurs supports concourent en $I$ et leur somme est nulle. La réaction du bâti a donc pour support $(CI)$.

$$\vec P+\vec F_{3\to 1}+\vec F_{0\to 1}=\vec 0$$

À l’échelle du DR2, 1 mm représente 500 N. On trace le poids de 100 mm vers le bas. On trace par sa pointe une parallèle à $(AB)$ et par son origine une parallèle à $(CI)$. Leur intersection ferme le triangle des forces. Les longueurs lues dans ce triangle sont d’environ 54 mm pour l’action du vérin et 56 mm pour la réaction du bâti.

| Action | Point d’application | Direction | Sens | Intensité |
| --- | --- | --- | --- | ---: |
| Poids | $G$ | Verticale | Vers le bas | 50 000 N |
| Effort de la tige sur le bateau | $A$ | $(AB)$ | De $B$ vers $A$ | **27 000 N** |
| Réaction du bâti sur le bateau | $C$ | $(CI)$ | De $I$ vers $C$ | **28 000 N** |

### Q1.4

#### Solution

À $t=3\ \mathrm{s}$, le bateau est horizontal. La courbe du DT2 donne **27 612 N**. L’écart avec les 27 000 N de la résolution graphique vaut 612 N, soit environ 2,2 % de la valeur simulée. La précision du tracé et de la lecture du triangle des forces, ainsi que les différences éventuelles de modélisation, expliquent que les deux résultats puissent différer légèrement.

### Q1.5

#### Solution

L’effort maximal est **27 642 N**, en position haute, à la fin de la sortie du vérin représentée sur le DT2. La pression de 30 bar vaut $3{,}0\times10^6\ \mathrm{Pa}$. En poussée, la pression s’applique sur la section pleine du piston, de diamètre $D$.

$$F_{\max}=p\frac{\pi D^2}{4}$$

$$D=\sqrt{\frac{4F_{\max}}{\pi p}}$$

$$D=\sqrt{\frac{4\times27\,642}{\pi\times3{,}0\times10^6}}\ \mathrm{m}$$

$$\boxed{D\simeq108\ \mathrm{mm}}$$

Dans le catalogue DT3, le vérin **DE70120100** a un alésage de 120 mm et une course de 1 000 mm. Il satisfait les deux conditions.

### Q1.6

#### Solution

Le bateau réel peut subir trois translations (cavalement, embardée et pilonnement) et trois rotations (roulis, tangage et lacet). **La fidélité mécanique est partielle**, puisque le simulateur reproduit le seul tangage. Le mouvement de la cabine, la vidéo de la mer, le vent, le tonnerre, les éclairs et les paquets d’eau renforcent ensemble l’impression de tempête. **L’attraction répond donc en partie à la fonction du cas d’utilisation : elle fait ressentir les sensations d’une tempête, mais son mouvement reste limité au tangage.**

## Partie 2 — Étude du bassin des mérous et murènes (Méditerranée)

### Q2.1

#### Solution

- Renforcement de l’offre ludique et de l’attractivité du quartier Odysseum.
- Accès routier par l’autoroute A9 et la route des plages RD66.
- Desserte par les lignes 1 et 3 du tramway.

### Q2.2

#### Solution

Chaque semaine, on renouvelle 5 % des 2 300 m³ d’eau de mer.

$$V_{\mathrm{hebdo}}=\frac{5}{100}\times2\,300\ \mathrm{m^3}$$

$$\boxed{V_{\mathrm{hebdo}}=115\ \mathrm{m^3}}$$

Avec environ 38,33 m³ par citerne, la réponse retient trois allers-retours hebdomadaires. La distance hebdomadaire vaut donc $3\times2\times10\ \mathrm{km}$, soit 60 km. Le facteur d’émission du camion est $1{,}218\ \mathrm{kg\ de\ CO_2/km}$.

$$m_{\mathrm{an}}=52\times60\times1{,}218\ \mathrm{kg\ de\ CO_2}$$

$$\boxed{m_{\mathrm{an}}\simeq3\,800\ \mathrm{kg\ de\ CO_2}}$$

Ce résultat considère la capacité de la citerne comme arrondie. Avec 38,33 m³ pris comme plafond strict, trois chargements totaliseraient 114,99 m³ et un quatrième aller-retour hebdomadaire porterait le total à environ 5 067 kg de CO₂ par an.

### Q2.3

#### Solution

Quatre personnes occupent chaque voiture. Le nombre d’allers-retours annuels est donc $400\,000/4$, soit 100 000. À 20 km par aller-retour, la distance annuelle parcourue est de 2 000 000 km. Le facteur d’émission vaut $0{,}120\ \mathrm{kg\ de\ CO_2/km}$.

$$m_{\mathrm{an}}=2\,000\,000\times0{,}120\ \mathrm{kg\ de\ CO_2}$$

$$\boxed{m_{\mathrm{an}}=240\,000\ \mathrm{kg\ de\ CO_2}}$$

Ces trajets automobiles représenteraient environ 240 tonnes de CO₂ par an, contre environ 3,8 tonnes pour les livraisons d’eau à Odysseum. **La comparaison des deux postes étudiés favorise Odysseum.** Un bilan global demanderait aussi de comparer l’ensemble des déplacements et les autres émissions des deux implantations.

### Q2.4

#### Solution

| Repère du DT8 | Matériel | Fonction |
| --- | --- | --- |
| 1 | Filtre biologique | Éliminer les nitrates. |
| 2 | Écumeur et ozoneur | Extraire par écumage des matières organiques, oxyder des composés organiques par l’ozone et contribuer à l’oxygénation de l’eau. |
| 3 | Filtre à sable | Retenir les particules en suspension. |
| 4 | Stérilisateur à rayonnement ultraviolet | Inactiver les agents pathogènes de l’eau, dont les virus, bactéries et parasites visés par le traitement. |
| 5 | Échangeur de chaleur à plaques | Maintenir l’eau du bassin autour de 18 °C. |

### Q2.5

#### Solution

| Symbole du DR3 | Nature de l’eau dans le circuit |
| --- | --- |
| Trait interrompu en tirets | Eau sortant des bassins par surverse et à traiter. |
| Flèche évidée | Eau de mer usée évacuée du circuit. |
| Trait continu | Eau traitée alimentant les bassins par refoulement. |

Les cinq apports extérieurs du DT8 sont **l’air d’aération, l’eau de mer neuve, l’eau douce, l’ozone et l’air de décolmatage**.

### Q2.6

#### Solution

Le volume à traiter vaut $V=21\ \mathrm{m^3}$. Le refoulement et la surverse concernent la même circulation, de débit $Q=13\ \mathrm{m^3/h}$.

$$t=\frac{V}{Q}$$

$$t=\frac{21}{13}\ \mathrm{h}$$

$$\boxed{t\simeq96{,}92\ \mathrm{min}}$$

Le temps de filtration nominal est **inférieur à 97 minutes**.

### Q2.7

#### Solution

Le filtre à sable retient des particules et peut se colmater. Il faut donc le décolmater par lavage, ce qui produit de l’eau de mer usée. La circulation forcée mobilise aussi de l’énergie pour le pompage, et l’eau de mer neuve arrive par camion-citerne, ce qui ajoute des déplacements de camions. Le bassin étant peu végétalisé, l’absorption des nitrates par les plantes et les algues contribue peu à l’épuration. Le traitement technique et le renouvellement de l’eau compensent cette faible régulation naturelle. **L’eau de mer usée doit être traitée avant son rejet vers le réseau d’eaux usées de la métropole.**

### Q2.8

#### Solution

Une **pompe de brassage** met en circulation l’eau du bassin. Le mouvement de surface favorise la dissolution de l’oxygène et l’évacuation du dioxyde de carbone vers l’air. Le courant limite également le film de surface et les zones stagnantes, maintient les particules en mouvement et facilite leur entraînement vers la zone de décantation.

### Q2.9

#### Solution

Dans le DT9, on utilise les courbes des pompes **triphasées**. À l’abscisse $30\ \mathrm{m^3/h}$, seule la courbe AV 250 atteint le débit demandé et fournit une hauteur supérieure aux 2,5 m requis. On retient **l’AV 250 triphasée, 400 V, référence 58 50 210**. Le débit réellement obtenu dépend de l’intersection de sa courbe avec celle du circuit hydraulique.

### Q2.10

#### Solution

L’éclairage doit mettre les mérous et les murènes en valeur pour les visiteurs et reproduire des conditions lumineuses favorables au rythme biologique des animaux. Les trois critères du DT5 sont **le flux lumineux**, qui doit approcher les conditions du milieu naturel, **la température de couleur**, qui doit suivre l’évolution de la lumière du jour, et **l’efficacité lumineuse** en lumens par watt, appelée rendement lumineux dans le DT10.

### Q2.11

#### Solution

La carte du DT11, à la surface de l’eau située à 2,25 m du fond, donne **un maximum de 5 760 et un minimum de 162**, en lumens selon le document. L’éclairement au sens physique s’exprime en lux. On conserve ici l’unité imprimée sur la carte.

La lumière est atténuée en traversant l’eau. Le fond reçoit donc moins de lumière que la surface. Des zones lumineuses facilitent l’observation par les visiteurs et des zones ombragées offrent des refuges aux poissons. L’ensemble restitue une diversité d’ambiances propre à leur habitat.

### Q2.12

#### Solution

La lumière chaude en début et en fin de journée évoque le lever et le coucher du soleil. Les projecteurs froids ajoutent en journée une lumière plus vive, proche de celle de midi. Ce cycle régulier suit le rythme jour-nuit des poissons, limite le stress lié aux changements d’éclairage et s’accorde avec les horaires de visite.

| Couleur | Projecteurs | Type | Puissance par lampe | Flux par lampe | Température de couleur |
| --- | --- | --- | ---: | ---: | ---: |
| Chaude | L-1, L-5, L-6 | HQI 50 | 50 W | 930 lm | 3 000 K |
| Froide | L-2, L-3, L-4 | HQI 150 | 150 W | 12 500 lm | 6 000 K |

Dans le DR4, chaque test est répété tant que l’heure courante est inférieure au seuil. Quand le test devient vrai, on exécute l’action puis on avance au seuil suivant.

| Seuil horaire | Action |
| --- | --- |
| 08 h 00 | Allumer les HQI 50 W. |
| 09 h 00 | Allumer les HQI 150 W. |
| 19 h 00 | Éteindre les HQI 150 W. |
| 20 h 00 | Éteindre les HQI 50 W puis terminer le cycle. |

### Q2.13

#### Solution

**Le bassin A3 répond au cas d’utilisation du DT5.** Les parois transparentes, la clarté de l’eau filtrée et les zones éclairées permettent aux visiteurs d’observer les poissons. Les refuges, notamment les tuyaux dissimulés dans le décor, les zones d’ombre et l’alternance jour-nuit rapprochent les conditions du milieu naturel. L’eau est renouvelée, oxygénée et maintenue à température. **La reconstitution reste partielle**, notamment parce que le bassin est peu végétalisé et que des dispositifs techniques assurent une grande part de la régulation de l’eau.

### Q2.14

#### Solution

Le réseau permet la **surveillance à distance des paramètres et des alarmes du bassin**, par exemple la température, le pH et les défauts de brassage. Sur le DT13, l’interface du routeur côté Internet possède l’adresse publique **89.250.10.17**, utilisée pour la communication avec la supervision distante. Son interface côté aquarium possède l’adresse privée **192.168.1.1**.

### Q2.15

#### Solution

Le routeur-modem ADSL relie le LAN de l’aquarium à Internet. Son interface **192.168.1.1** sert de **passerelle par défaut** aux appareils du LAN pour joindre un réseau extérieur. Le modem assure la liaison d’accès ADSL, tandis que le routeur achemine les paquets entre les deux réseaux.

### Q2.16

#### Solution

Le préfixe **/24** correspond à 24 bits à 1 suivis de 8 bits à 0, soit le masque **255.255.255.0**. Le ET logique entre ce masque et toute adresse de la forme 192.168.1.x donne **192.168.1.0/24**. Les appareils du DT13 reliés au commutateur et dotés de ce préfixe appartiennent au même sous-réseau et peuvent donc communiquer directement sur le LAN.

Le décompte du DT13 comprend 10 PC du premier groupe, 6 appareils techniques, 10 PC du second groupe, 1 imprimante, 3 appareils de supervision locale et 1 interface du routeur. **Cela représente 31 équipements adressés sur le LAN.**

### Q2.17

#### Solution

Des **points d’accès Wi-Fi** reliés au LAN, ou un routeur Wi-Fi configuré en point d’accès, permettent aux soigneurs de consulter les mesures et alarmes, de naviguer sur Internet et d’utiliser la messagerie en se déplaçant. Leur implantation doit couvrir l’ensemble du bâtiment.

Le préfixe /24 laisse 8 bits pour la partie hôte. L’adresse de réseau et l’adresse de diffusion occupent deux des 256 combinaisons.

$$N_{\mathrm{hôtes}}=2^8-2$$

$$N_{\mathrm{libres}}=254-31$$

$$\boxed{N_{\mathrm{libres}}=223}$$

Cela donne **223 tablettes au maximum selon le décompte d’adresses de l’exercice**, avant de déduire d’éventuelles adresses réservées aux nouveaux équipements Wi-Fi. Le nombre effectivement utilisable dépend aussi de la capacité des points d’accès.

Un accès Wi-Fi destiné aux visiteurs pourrait proposer un parcours interactif avec fiches sur les espèces, vidéos et quiz accessibles près des bassins. Cette médiation aiderait les visiteurs à identifier les animaux qu’ils observent et à comprendre les particularités de leur habitat.

## Bilan

Le mécanisme produit un tangage et le vérin retenu satisfait les conditions d’effort et de course. À Odysseum, les émissions du transport d’eau sont inférieures aux émissions des trajets automobiles envisagés pour Palavas-les-Flots. Le traitement, le brassage, l’éclairage et la supervision du bassin A3 offrent de bonnes conditions d’observation et permettent de reproduire plusieurs caractéristiques du milieu méditerranéen.
