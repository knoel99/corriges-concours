# Bac technologique STI2D — sti2d polynesie juin 2017 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/471bea8530a6de3f5722250144400b5fe7eeba7c#diff-8540d997b19c797851e6d2f401dee62cd3b4513969ff75a767148cb533deb5ca) |

## Présentation du sujet

À l’hôpital Sainte Musse de Toulon, huit TRANSCAR distribuent et collectent chaque jour 460 conteneurs. L’épreuve d’enseignements technologiques transversaux (17ET2D, coefficient 8) demande de confronter les performances de ces véhicules aux besoins de l’hôpital, puis de choisir une passerelle pour desservir un autre bâtiment.

**Les deux parties sont indépendantes.** La calculatrice est autorisée. Sur les 4 h d’épreuve, le sujet propose de consacrer 3 h à la robotisation et 1 h à la passerelle.

- **Q1.1 à Q1.3.** Effets sur le travail et l’environnement (présentation, DT2).
- **Q1.4 à Q1.11.** Lecture des courbes de déplacement et bilan d’énergie (DT2, DT3, DR2).
- **Q1.12 à Q1.15.** Tracé de la transmission et vérification du couple disponible (DT4, DR2, courbe page 6).
- **Q1.16 à Q1.22.** Répartition des tâches de supervision et étude du réseau (DT1, DT2, DT5 à DT7, DR1).
- **Q2.1 à Q2.6.** Comparaison des déformations et des contraintes des trois passerelles (formulaire page 8, DT8, DT9).

Les lectures directes de Q1.1, Q1.4, Q1.16 et Q1.20 sont rapides. Réserver du temps au bilan d’énergie et au tracé de la courroie. En cas de difficulté sur la transmission, reprendre en Q1.16. Avant de rendre la copie, contrôler les unités et joindre le DR1 et le DR2.

## Partie 1 — Analyse de la solution de robotisation du service « logistique » du nouvel hôpital de Toulon

Le DT2 regroupe les exigences à vérifier. Pour l’énergie, le périmètre du calcul change au fil du sujet. On étudie successivement la flotte, un moteur de déplacement et un véhicule complet.

### Q1.1

> [!INDICATION]
> Repérer dans la présentation ce qui change dans une journée de travail pour les agents et ce qui en découle pour les patients.

#### Solution

Les TRANSCAR acheminent les conteneurs sept jours sur sept entre les unités techniques et les services de soins. La division par quatre du nombre de manutentions **réduit la pénibilité et le risque d’accident**. Les agents peuvent consacrer davantage de temps aux patients.

### Q1.2

> [!INDICATION]
> Vérifier à quoi se rapporte la consommation quotidienne avant de passer à une année entière.

> [!INDICATION]
> Suivre les unités. Le facteur d’émission transforme des kilowattheures en grammes de CO₂. Quelle opération donne ensuite des mètres carrés à partir de grammes absorbés par mètre carré ?

#### Solution

Les 2,3 kWh par jour couvrent les transports des **huit véhicules réunis**. Sur 365 jours, on obtient

$$E_{\mathrm{an}}=365\,E_{\mathrm{jour}}$$

$$E_{\mathrm{an}}=365\times2{,}3\ \mathrm{kWh}$$

$$E_{\mathrm{an}}=839{,}5\ \mathrm{kWh}$$

L’empreinte carbone est exprimée ici en masse de **dioxyde de carbone**. Le facteur d’émission $k$ vaut 83 g de CO₂ par kWh. La masse émise en un an est donc

$$m_{\mathrm{CO_2}}=k\,E_{\mathrm{an}}$$

$$m_{\mathrm{CO_2}}=83\times839{,}5\ \mathrm{g}$$

$$m_{\mathrm{CO_2}}=69\,678{,}5\ \mathrm{g}$$

$$\boxed{m_{\mathrm{CO_2}}\approx69{,}68\ \mathrm{kg}}$$

Chaque mètre carré absorbe 272 g en un an. La surface qui absorbe exactement les émissions de l’année est

$$S=\frac{m_{\mathrm{CO_2}}}{272\ \mathrm{g/m^2}}$$

$$S=\frac{69\,678{,}5}{272}\ \mathrm{m^2}$$

$$\boxed{S\approx256{,}17\ \mathrm{m^2}}$$

Avec 256 m², on absorberait 69 632 g, soit un peu moins que la masse émise. Il faut **257 m²** si la surface est comptée en mètres carrés entiers.

> [!PIEGE]
> Un arrondi trop précoce à la dizaine de kilogrammes ferait perdre l’écart avec le seuil du DT2. Conserver la masse en grammes jusqu’à la comparaison.

### Q1.3

> [!INDICATION]
> Suivre les trois branches de l’exigence 1.4. Repérer pour chacune la grandeur à contrôler et le moyen technique associé.

> [!INDICATION]
> Relever aussi la période inscrite après l’unité d’énergie dans le DT2. Un plafond annuel doit être comparé à une consommation annuelle.

#### Solution

- **Gaz à effet de serre (1.4.1).** Les émissions annuelles de 69,68 kg de CO₂ sont inférieures à 70 kg. Ce critère est respecté.
- **Compensation sur site (1.4.1.2).** Les 300 m² boisés dépassent les 256,17 m² nécessaires. Ce critère est respecté.
- **Dépense énergétique (1.4.1.1).** Les 839,5 kWh annuels représentent 839 500 Wh. Le plafond de 2 500 Wh par an est dépassé.

On peut vérifier la compensation par la quantité absorbée en un an sur le site.

$$m_{\mathrm{absorbable}}=300\times272\ \mathrm{g}$$

$$m_{\mathrm{absorbable}}=81{,}6\ \mathrm{kg}$$

Les solutions choisies sont les **batteries électriques** pour la traction, les **parcours planifiés** pour éviter les déplacements inutiles et l’**espace boisé de 300 m²** pour compenser les émissions.

**L’exigence 1.4 n’est que partiellement satisfaite.** Les 2 300 Wh quotidiens de la flotte respecteraient un seuil de 2 500 Wh *par jour*. Le DT2 indique toutefois *par an*.

### Q1.4

> [!INDICATION]
> Distinguer le ralentissement en virage du freinage provoqué par l’obstacle. Lire les deux dates qui délimitent ce dernier.

#### Solution

L’exigence 1.1 du DT2 donne la vitesse de déplacement et la portée minimale du scanner.

$$\boxed{v_0=1{,}5\ \mathrm{m\,s^{-1}}}$$

$$\boxed{d_{\min}=5\ \mathrm{m}}$$

Sur le premier graphique du DT3, la vitesse diminue à partir de 60 s et s’annule à 63 s. Cette descente correspond à la phase 7.

$$t_f=t_{\text{arrêt}}-t_{\text{détection}}$$

$$\boxed{t_f=3\ \mathrm{s}}$$

La période qui suit, jusqu’à la reprise du mouvement à 70 s, est une attente à l’arrêt.

### Q1.5

> [!INDICATION]
> Choisir comme origine des temps le début du freinage. La pente d’un segment du graphique de vitesse donne l’accélération sur ce segment.

> [!INDICATION]
> Pour contrôler le calcul, chercher la figure délimitée par la courbe de vitesse et l’axe des temps pendant le freinage.

#### Solution

**Rappel de cours.** Une vitesse qui varie linéairement correspond à une accélération constante. On prend le sens du déplacement pour sens positif. Comme la vitesse finale est nulle,

$$a=\frac{v_f-v_0}{t_f}$$

$$a=\frac{0-1{,}5}{3}\ \mathrm{m\,s^{-2}}$$

$$a=-0{,}5\ \mathrm{m\,s^{-2}}$$

On retrouve la décélération du DT2. En prenant l’origine des distances au point de détection, la formule du sujet donne

$$D=\frac{1}{2}a\,t_f^2+v_0t_f$$

$$D=\left[\frac{1}{2}\times(-0{,}5)\times3^2+1{,}5\times3\right]\mathrm{m}$$

$$\boxed{D=2{,}25\ \mathrm{m}}$$

> [!METHODE]
> La distance parcourue à vitesse positive est l’aire sous la courbe de vitesse. Le triangle a pour base 3 s et pour hauteur 1,5 m/s. Le demi-produit donne bien 2,25 m.

### Q1.6

> [!INDICATION]
> Placer sur une même droite la position du véhicule à la détection, sa position à l’arrêt et l’obstacle. Calculer l’écart entre les deux dernières positions.

#### Solution

Dans le scénario du DT3, le freinage commence dès la détection. Pour un obstacle fixe détecté à la distance minimale, la marge vaut

$$d_{\mathrm{reste}}=d_{\min}-D$$

$$d_{\mathrm{reste}}=(5-2{,}25)\ \mathrm{m}$$

$$\boxed{d_{\mathrm{reste}}=2{,}75\ \mathrm{m}}$$

**Le TRANSCAR s’arrête avant l’obstacle.** L’exigence 1.1 est satisfaite dans ce scénario. Un délai de réaction ajouterait la distance parcourue avant la décélération.

### Q1.7

> [!INDICATION]
> Pour remplir le DR2, parcourir uniquement la courbe de vitesse. Donner à chaque segment le signe de sa pente, y compris lorsque le segment se confond avec l’axe du temps.

#### Solution

**Rappel de cours.** Sur un graphique de vitesse en fonction du temps, la hauteur du tracé représente la vitesse et sa pente représente l’accélération. Ici le mouvement se fait toujours dans le même sens.

```text
Segment du DT3   Régime du DR2       Phases
--------------   -----------------   ----------------
Horizontal       Vitesse constante   2, 4, 6, 8 et 10
Montant          Accélération        1, 5 et 9
Descendant       Décélération        3, 7 et 11
```

Les phases 2, 6 et 10 se déroulent à 1,5 m/s et la phase 4 à 0,8 m/s. En phase 8, le véhicule reste immobile. Sa vitesse est donc constante et nulle. Les onze phases apparaissent chacune une seule fois dans le tableau.

### Q1.8

> [!INDICATION]
> Sur les trois graphiques du DT3, isoler la même tranche de temps. Observer ce qui reste constant et ce qui décroît pendant la phase 7.

> [!INDICATION]
> Pour une rampe linéaire de tension, utiliser la moyenne des deux valeurs extrêmes. Examiner ensuite le signe du produit de cette tension moyenne par le courant.

#### Solution

**Rappel de cours.** En convention récepteur, le moteur absorbe de l’énergie électrique lorsque le produit de la tension par le courant est positif. Un produit négatif traduit une restitution d’énergie au circuit électrique.

Pendant les 3 s du freinage, le courant vaut $I_7=-2\ \mathrm{A}$. La tension passe linéairement de 40 V à 0 V. Sa valeur moyenne est

$$\overline U_7=\frac{U_{\text{début}}+U_{\text{fin}}}{2}$$

$$\overline U_7=20\ \mathrm{V}$$

Comme le courant est constant, la puissance moyenne se calcule directement.

$$\overline P_7=\overline U_7 I_7$$

$$\overline P_7=20\times(-2)\ \mathrm{W}$$

$$\overline P_7=-40\ \mathrm{W}$$

L’énergie algébrique reçue par le moteur est

$$E_7=\overline P_7\,\Delta t_7$$

$$\boxed{E_7=-120\ \mathrm{J}}$$

Le moteur convertit une partie de l’énergie cinétique du véhicule en électricité. Grâce au variateur réversible, les batteries peuvent récupérer cette énergie, ce qui réduit la consommation nette. **Le moteur restitue 120 J** avant les pertes de stockage.

> [!PIEGE]
> Inscrire la valeur négative dans la colonne « Énergie » du DR2. La quantité récupérée, elle, s’annonce en valeur positive.

### Q1.9

> [!INDICATION]
> Compléter la ligne manquante au moyen du calcul précédent. Vérifier la somme des durées à l’aide de la dernière date du DT3.

> [!INDICATION]
> Faire le bilan algébrique d’un trajet avant de tenir compte du retour. Pour convertir en wattheures, repartir de la définition du watt et de la durée d’une heure en secondes.

#### Solution

Pour chaque phase, on multiplie la puissance moyenne en watts par la durée en secondes pour obtenir l’énergie en joules.

$$E_i=\overline P_i\,\Delta t_i$$

Par exemple, pendant la phase 5, le moteur absorbe une puissance moyenne de 132 W durant 2 s. Cette phase apporte 264 J au bilan. En phase 7, les 120 J restitués sont à soustraire.

```text
Phase  U moy (V)  I (A)  P moy (W)  Δt (s)  E (J)
-----  ---------  -----  ---------  ------  -----
1             20      6        120       4    480
2             40      2         80      31  2 480
3             33      0          0       2      0
4             26      2         52      10    520
5             33      4        132       2    264
6             40      2         80      11    880
7             20     −2        −40       3   −120
8              0      0          0       7      0
9             20      6        120       4    480
10            40      2         80      36  2 880
11            20     −2        −40       3   −120
-----  ---------  -----  ---------  ------  -----
Aller                                  113  7 744
```

La phase 8 dure **7 s** sur le DT3, de 63 s à 70 s, malgré le zéro imprimé sur le DR2. On retrouve ainsi les 113 s du trajet. Le moteur de déplacement ne consomme rien durant l’arrêt.

La somme des énergies positives atteint 7 984 J. Les freinages des phases 7 et 11 restituent chacun 120 J.

$$E_{\mathrm{aller}}=(7\,984-120-120)\ \mathrm{J}$$

$$\boxed{E_{\mathrm{aller}}=7\,744\ \mathrm{J}}$$

Le retour demande la même dépense. Une heure dure 3 600 s, donc un wattheure représente 3 600 J.

$$E_{\text{aller-retour}}=2E_{\mathrm{aller}}$$

$$E_{\text{aller-retour}}=15\,488\ \mathrm{J}$$

$$E_{\text{aller-retour}}=\frac{15\,488}{3\,600}\ \mathrm{Wh}$$

$$\boxed{E_{\text{aller-retour}}\approx4{,}30\ \mathrm{Wh}}$$

> [!METHODE]
> La puissance de 150 W caractérise le moteur. Pour calculer sa consommation sur ce trajet, il faut tenir compte de la puissance effectivement échangée à chaque phase.

### Q1.10

> [!INDICATION]
> Dans un montage en série, le même courant traverse chaque batterie. En déduire comment se combinent leurs tensions et leurs capacités en ampères-heures.

> [!INDICATION]
> Isoler la fraction d’énergie que l’on peut prélever. Choisir ensuite la dépense qui inclut aussi la table élévatrice et les accessoires. Vérifier qu’un trajet supplémentaire ne pourrait pas être terminé.

#### Solution

**Rappel de cours.** Pour des batteries identiques en série, les tensions s’ajoutent. La même charge électrique traverse les quatre batteries. La capacité du bloc reste donc de 63 Ah.

$$U_{\mathrm{bloc}}=4U_{\mathrm{batterie}}$$

$$U_{\mathrm{bloc}}=48\ \mathrm{V}$$

Le produit d’une tension en volts par une capacité en ampères-heures donne l’énergie nominale en wattheures.

$$E_{\mathrm{nom}}=U_{\mathrm{bloc}}\,Q$$

$$E_{\mathrm{nom}}=48\times63\ \mathrm{Wh}$$

$$\boxed{E_{\mathrm{nom}}=3\,024\ \mathrm{Wh}}$$

La limite de décharge laisse 30 % d’énergie en réserve. On peut donc utiliser au maximum

$$E_{\mathrm{utile}}=0{,}70\,E_{\mathrm{nom}}$$

$$\boxed{E_{\mathrm{utile}}=2\,116{,}8\ \mathrm{Wh}}$$

Les 4,30 Wh de Q1.9 concernent le moteur de déplacement seul. La dépense $e$ du véhicule complet est de **36 Wh par aller-retour**.

$$\frac{E_{\mathrm{utile}}}{e}=\frac{2\,116{,}8}{36}$$

$$\frac{E_{\mathrm{utile}}}{e}=58{,}8$$

- Pour **58 allers-retours**, le véhicule consomme 2 088 Wh, dans la limite autorisée.
- Pour **59 allers-retours**, il lui faudrait 2 124 Wh, soit 7,2 Wh de trop.

Le maximum est donc de **58 allers-retours complets** par charge.

> [!PIEGE]
> Pour une autonomie, on arrondit par défaut au nombre de trajets réalisables. Pour la surface minimale en Q1.2, on arrondissait par excès. Dans les deux cas, c’est l’inégalité à respecter qui décide du sens de l’arrondi.

### Q1.11

> [!INDICATION]
> Relire le nombre d’allers-retours demandé avant recharge au DT2. Le comparer à l’autonomie utilisable ou calculer la dépense correspondante.

#### Solution

L’exigence 1.3 demande 50 allers-retours. Leur consommation totale vaut

$$E_{50}=50\times36\ \mathrm{Wh}$$

$$E_{50}=1\,800\ \mathrm{Wh}$$

Cette dépense reste inférieure aux 2 116,8 Wh autorisés. Les 316,8 Wh encore utilisables permettent huit allers-retours entiers de plus. **L’exigence d’autonomie est respectée.**

### Q1.12

> [!INDICATION]
> Observer les détails A et B du DT4. Distinguer la face dentée de la courroie et son dos lisse. Identifier la face qui porte sur chaque type de roue.

> [!INDICATION]
> Sur la poulie 3, tracer les rayons aux deux points de tangence. Chacun est perpendiculaire au brin rectiligne correspondant. Suivre l’arc réellement couvert par la courroie.

#### Solution

Le tracé alterne segments tangents et arcs de contact. La face dentée porte sur les poulies et le dos lisse sur les galets. Sur ce schéma de parcours, M désigne la motrice et les cercles vides représentent les galets.

```text
     (1) ──────────────────────→ (2)
       ↖                         ↙
        ○                       ○
        ↑                       ↓
        │                       ○ ──────→ (M)
        │                                ↙
        ○                       ○ ←─────┘
       ↗                         ↘
     (3) ←────────────────────── (4)
```

- Depuis la poulie 1, suivre le brin supérieur jusqu’à la poulie 2 et contourner celle-ci par la droite. Passer à gauche des deux premiers galets de droite.
- Faire le tour de la motrice par l’extérieur, revenir vers le galet inférieur droit, puis contourner la poulie 4 jusqu’en bas.
- Tracer le brin horizontal inférieur jusqu’au bas de la poulie 3. Contourner cette poulie par la gauche, passer à droite des deux galets de gauche et refermer la boucle sur la poulie 1.

Sur la poulie 3, le premier rayon est vertical vers le bas, au repère $0^\circ$. Le second est dirigé en haut à gauche, entre les repères $135^\circ$ et $180^\circ$, plus près de $135^\circ$ que de $180^\circ$. La tangente commune passe entre la poulie 3 et le galet situé juste au-dessus.

$$\boxed{\alpha\approx145^\circ}$$

Selon la précision du tracé, on lit environ 145 à 150 degrés.

> [!METHODE]
> L’angle d’enroulement est celui que balaie le rayon pendant le contact. Pour le lire, suivre le bord de la poulie à partir du point de contact du brin inférieur. L’angle aigu entre les droites qui portent les deux brins donnerait ici une autre valeur.

### Q1.13

> [!INDICATION]
> Un tour complet de poulie porte 30 dents régulièrement espacées. Calculer l’angle correspondant à un pas, puis le nombre de pas couverts par la courroie.

#### Solution

Un pas de denture correspond à l’angle

$$\theta_{\mathrm{pas}}=\frac{360^\circ}{z}$$

$$\theta_{\mathrm{pas}}=12^\circ$$

Le nombre de pas engagés est proportionnel à l’angle d’enroulement.

$$z_p\simeq z\frac{\alpha}{360^\circ}$$

$$z_p\simeq30\times\frac{145}{360}$$

On trouve environ 12,1 pas. On retient **12 dents entières en prise** pour calculer l’effort transmissible. Selon le modèle de l’énoncé, chaque dent peut transmettre 55 N.

$$F_{\mathrm{mc}}=z_p\,F_{\mathrm{dmax}}$$

$$F_{\mathrm{mc}}=12\times55\ \mathrm{N}$$

$$\boxed{F_{\mathrm{mc}}=660\ \mathrm{N}}$$

### Q1.14

> [!INDICATION]
> Identifier le bras de levier de l’effort tangentiel de la courroie. Convertir cette longueur dans l’unité adaptée à un couple en newtons-mètres.

#### Solution

**Rappel de cours.** Le moment d’une force tangente à un cercle par rapport à l’axe du cercle a pour valeur le produit de l’intensité de la force par le rayon. La donnée de 47,8 mm est le diamètre primitif.

$$r_0=\frac{d_0}{2}$$

$$r_0=0{,}0239\ \mathrm{m}$$

Le couple maximal transmissible à la poulie 3 est alors

$$C_{\mathrm{mp}}=F_{\mathrm{mc}}\,r_0$$

$$C_{\mathrm{mp}}=660\times0{,}0239\ \mathrm{N\,m}$$

$$\boxed{C_{\mathrm{mp}}\approx15{,}8\ \mathrm{N\,m}}$$

### Q1.15

> [!INDICATION]
> Repérer l’instant où la courroie est le plus sollicitée sur la courbe de la page 6. Examiner ce qui arriverait à la hauteur d’un coin de la table si l’une des poulies se décalait d’une dent.

#### Solution

Le pic de démarrage, voisin de **6,25 N·m**, dépasse le palier de 4,1 N·m. Il reste toutefois inférieur aux 15,8 N·m transmissibles à la poulie 3.

Les galets augmentent l’enroulement et répartissent l’effort sur davantage de dents. La denture assure un entraînement sans glissement et le couple disponible évite le saut de dent sous la charge étudiée.

Les quatre poulies de 30 dents effectuent le même nombre de tours. Avec quatre vis de même pas, les quatre coins se déplacent donc de la même hauteur. **La transmission choisie préserve l’horizontalité d’une table initialement réglée de niveau.**

> [!METHODE]
> Pour tester l’effet de l’incertitude du tracé, on peut prendre comme borne basse la graduation de $135^\circ$ déjà dépassée. Onze dents entières suffiraient alors à transmettre 605 N, soit environ 14,5 N·m. La conclusion reste la même.

### Q1.16

> [!INDICATION]
> Dans le DT5, séparer les opérations exécutées automatiquement en arrière-plan des informations et commandes accessibles à l’opérateur.

#### Solution

**Rappel de cours.** Dans cette architecture client-serveur, le serveur TCMS2 communique en permanence avec les TRANSCAR, les chargeurs et les automates PLC. Il organise les déplacements. Le client est l’interface graphique utilisée par l’opérateur.

```text
Tâche du DR1                           Serveur   Client
------------------------------------   -------   ------
Gérer le trafic des TRANSCAR              ×
Gérer les automates PLC                   ×
Afficher les positions en temps réel               ×
Modifier le planning                               ×
Piloter un véhicule à distance                     ×
Gérer la charge des batteries             ×
Affecter une mission aux véhicules        ×
```

Pour la position, le DR1 vise l’affichage en temps réel que consulte l’opérateur. Pour la charge, il s’agit de la gestion automatique en liaison avec les chargeurs. Enfin, la modification du planning passe par le client, puis le serveur affecte les missions aux véhicules.

### Q1.17

> [!INDICATION]
> Utiliser les deux lignes binaires déjà fournies au DR1. Pour chacune des 32 positions, se demander si les deux bits superposés valent 1.

> [!INDICATION]
> Observer l’effet d’un octet de masque composé de huit 1. Étudier séparément le dernier octet du masque.

#### Solution

**Rappel de cours.** L’opération ET donne 1 uniquement lorsque ses deux entrées valent 1. Un bit de masque à 1 conserve le bit de l’adresse. Un bit de masque à 0 met le résultat à 0.

Les trois premiers octets du masque valent 255. Dans le dernier octet de l’adresse, 129 correspond à 128 plus 1. Le masque 128 conserve le bit de poids 128 et efface celui de poids 1.

```text
DR1              Octet 1   Octet 2   Octet 3   Octet 4
--------------  --------  --------  --------  --------
Premier hôte    00001010  00000001  01110010  10000001
Masque          11111111  11111111  11111111  10000000
ET logique      00001010  00000001  01110010  10000000
Réseau décimal        10         1       114       128
```

Les 24 bits des trois premiers octets et le premier bit du quatrième constituent le préfixe réseau. On obtient **10.1.114.128**, avec un préfixe de **25 bits**, soit **10.1.114.128/25**.

### Q1.18

> [!INDICATION]
> Compter les positions laissées libres par le masque, puis utiliser la formule du DT6. Identifier les deux adresses qui ont un rôle collectif.

#### Solution

Une adresse IPv4 comprend 32 bits. Le préfixe en fixe 25. Il reste donc 7 bits pour identifier les machines. Chacun peut prendre deux valeurs, ce qui donne 128 combinaisons.

Quand les sept bits valent tous 0, on obtient l’adresse du réseau, 10.1.114.128. Quand ils valent tous 1, on obtient l’adresse de diffusion, 10.1.114.255. Ces deux adresses sont réservées.

$$N_{\max}=2^{32-n}-2$$

$$N_{\max}=2^7-2$$

$$\boxed{N_{\max}=126\ \text{hôtes}}$$

On peut attribuer aux appareils les adresses de **10.1.114.129 à 10.1.114.254** incluses.

### Q1.19

> [!INDICATION]
> Relever les bornes du tableau des appareils dans le DT6. Pour contrôler la formule de dénombrement, imaginer une liste réduite à un seul appareil.

#### Solution

Le DT6 donne **10.1.114.129** pour le premier appareil (point d’accès 01) et **10.1.114.218** pour le dernier (TRANSCAR n° 8).

Les trois premiers octets sont identiques. On compte les valeurs prises par le quatrième entre 129 et 218, bornes incluses.

$$N=\text{dernier numéro}-\text{premier numéro}+1$$

$$N=218-129+1$$

$$\boxed{N=90\ \text{hôtes}}$$

Ce décompte suppose une attribution continue. Le DT6 ne permet pas de repérer d’éventuelles adresses libres à l’intérieur de la plage.

> [!PIEGE]
> La différence entre les deux numéros compte les intervalles. L’ajout de 1 inclut le premier appareil. On a déjà exclu les adresses réservées en déterminant la plage utilisable.

### Q1.20

> [!INDICATION]
> Suivre sur le DT1 les traits qui partent des points d’accès Wi-Fi vers les équipements mobiles. Distinguer les différentes liaisons sans fil représentées.

#### Solution

Sur le schéma, les liaisons radio des points d’accès aboutissent aux **TRANSCAR**, au **terminal mobile PDA** et au **PC portable de maintenance**.

L’étiquette RFID communique avec son lecteur par une liaison distincte. Le lecteur est relié au réseau par Ethernet.

### Q1.21

> [!INDICATION]
> Dans les caractéristiques du point d’accès Cisco du DT7, distinguer l’alimentation de la borne, la transmission radio et la protection des échanges. Lire la note associée au chiffrement.

#### Solution

La fiche du Cisco Aironet 1242 mentionne **WPA2**. Sa note indique l’emploi de **CCMP**. Avec WPA2 configuré, l’authentification contrôle l’admission au réseau et le chiffrement protège les données transmises. CCMP permet également de contrôler l’intégrité des échanges.

> [!PIEGE]
> Le PoE permet au câble Ethernet d’alimenter la borne. Cette caractéristique facilite l’installation. La fonction à retenir pour la protection du WLAN est WPA2.

### Q1.22

> [!INDICATION]
> Reprendre séparément les trois exigences rattachées au pilotage dans le DT2. Pour l’extension, calculer combien d’adresses resteraient après l’installation actuelle.

#### Solution

**Mobilité, exigence 1.5.2.** Le DT1 montre la liaison Wi-Fi des véhicules. Le DT7 recense 42 bornes sur le site. Les robots échangent leurs données avec TCMS2 en se déplaçant sans câble. **L’architecture satisfait au critère de mobilité.**

**Adaptabilité, exigence 1.5.3.** Le réseau peut adresser les 126 hôtes demandés. Sous l’hypothèse de 90 adresses occupées, la réserve vaut

$$N_{\mathrm{libre}}=N_{\max}-N$$

$$\boxed{N_{\mathrm{libre}}=36\ \text{adresses}}$$

Les adresses de 10.1.114.219 à 10.1.114.254 restent disponibles. **L’exigence est respectée.** L’extension au bâtiment satellite pourra rester dans ce sous-réseau si elle nécessite au plus 36 adresses supplémentaires.

**Sécurité, exigence 1.5.1.** La prise en charge de WPA2 permet de répondre à l’exigence **sous réserve de son activation et du contrôle des accès**. La fiche du matériel ne permet pas de vérifier ces réglages à l’hôpital.

## Partie 2 — Vérifier la résistance de la passerelle pour le « TRANSCAR »

La passerelle de 10 m accueille un seul TRANSCAR à la fois. On compare les flèches des trois modèles, puis on contrôle les sollicitations des barres et la résistance du matériau.

### Q2.1

> [!INDICATION]
> Comparer les appuis de la solution 1 du DT8 à ceux du cas C1 du formulaire. Repérer la position de la charge et la section où la flèche est donnée.

> [!INDICATION]
> Dans l’application numérique, mettre la portée au cube et conserver les puissances de dix du module d’élasticité et du moment quadratique.

#### Solution

**Rappel de cours.** La flèche mesure le déplacement transversal de la poutre. Pour une poutre sur deux appuis chargée verticalement en son milieu, la flèche maximale se situe à mi-portée. On utilise sa valeur absolue pour la comparer à une limite.

La solution 1 correspond au cas C1 du formulaire de la page 8. La charge ponctuelle totale est de 6 867 N et la portée de 10 m. Le module d’élasticité vaut $E=2{,}1\times10^{11}\ \mathrm{Pa}$. Le moment quadratique vaut $I=3\times10^{-6}\ \mathrm{m^4}$.

$$f_1=\frac{PL^3}{48EI}$$

$$f_1=\frac{6\,867\times10^3}{48\times2{,}1\times10^{11}\times3\times10^{-6}}\ \mathrm{m}$$

$$\boxed{f_1\approx0{,}227\ \mathrm{m}}$$

Le tablier s’abaisse donc d’environ **227 mm** en son milieu.

> [!PIEGE]
> La valeur $P/2$ dans le formulaire est la réaction de chaque appui. La formule de flèche utilise la charge totale $P$ appliquée au milieu.

### Q2.2

> [!INDICATION]
> Exprimer la limite et les trois flèches dans la même unité. Lire les valeurs inscrites dans les encadrés du DT8, car la déformation dessinée est amplifiée.

#### Solution

L’exigence 1 limite la flèche à un trois-centième de la portée. En millimètres, la portée vaut 10 000 mm.

$$f_{\mathrm{adm}}=\frac{L}{300}$$

$$f_{\mathrm{adm}}=\frac{10\,000}{300}\ \mathrm{mm}$$

$$\boxed{f_{\mathrm{adm}}\approx33{,}3\ \mathrm{mm}}$$

```text
Solution   Flèche maximale   Écart au seuil
--------   ---------------   ---------------------
1                   227 mm   Dépassement de 194 mm
2                    30 mm   Marge de 3,3 mm
3                    10 mm   Marge de 23,3 mm
```

**Seules les solutions 2 et 3 satisfont à l’exigence 1.** La solution 3 présente la plus faible flèche. Il reste à contrôler les contraintes dans les deux structures.

### Q2.3

> [!INDICATION]
> Sur la vue « Avant » du modèle 3, repérer les deux rangées de barres numérotées. Sur la vue « Après », observer de quel côté de la courbure les nœuds se rapprochent.

#### Solution

**Rappel de cours.** Une barre qui travaille en traction s’allonge. Une barre qui travaille en compression se raccourcit. Dans le modèle articulé du sujet, chaque barre est sollicitée suivant son axe.

La charge dirigée vers le bas fait fléchir la passerelle. La partie inférieure se trouve à l’extérieur de la courbure et s’allonge. La partie supérieure se trouve à l’intérieur et se raccourcit.

- Les **barres 1 à 4**, en bas du treillis côté tablier, sont en **traction**.
- Les **barres 5 à 8**, en haut du garde-corps, sont en **compression**.

### Q2.4

> [!INDICATION]
> Sur chaque carte du DT9, repérer les zones de teinte la plus foncée. Lire la valeur maximale dans l’encadré associé à chaque modèle.

> [!INDICATION]
> Comparer la forme des panneaux des deux passerelles. Examiner l’effet d’une diagonale sur la déformation d’un cadre, puis chiffrer deux effets à l’aide des DT8 et DT9.

#### Solution

Les contraintes les plus élevées se concentrent au voisinage des assemblages. Les deux cartes du DT9 ont des échelles distinctes.

- **Modèle 2.** Les angles des cadres, à la jonction des montants et des barres horizontales, présentent les plus fortes contraintes. Le maximum indiqué est de **600 MPa**.
- **Modèle 3.** Les zones les plus chargées se trouvent aux extrémités des diagonales, notamment au nœud inférieur central. Le maximum indiqué est de **230 MPa**.

Dans le modèle 2, les assemblages encastrés reprennent des moments de flexion. Dans le modèle 3, les diagonales triangulent les cadres. Les barres travaillent en traction ou en compression, avec deux avantages visibles dans les simulations.

- **Une plus grande rigidité.** La flèche passe de 30 à 10 mm. Elle est divisée par trois.
- **Des contraintes maximales plus faibles.** Le maximum diminue de 370 MPa. Rapportée aux 600 MPa initiaux, cette baisse est d’environ 62 %.

> [!METHODE]
> Pour localiser une zone sollicitée, nommer les pièces qui s’y rejoignent. Pour chiffrer la contrainte, utiliser le maximum annoncé pour le modèle. La graduation la plus élevée d’une échelle graphique peut dépasser les valeurs présentes sur les barres.

### Q2.5

> [!INDICATION]
> Passer des newtons par mètre carré aux mégapascals avant de comparer la limite du matériau à la contrainte de la solution 3.

#### Solution

**Rappel de cours.** La limite d’élasticité $R_e$ est le seuil à partir duquel le matériau risque de conserver une déformation après déchargement. Ici on compare à cette limite la contrainte maximale donnée par la simulation.

Un newton par mètre carré correspond à un pascal. Il faut donc diviser par un million pour passer aux mégapascals.

$$R_e=\frac{282\,685\,049}{10^6}\ \mathrm{MPa}$$

$$R_e\approx282{,}7\ \mathrm{MPa}$$

Avec une contrainte de 230 MPa, la marge est

$$\Delta\sigma=R_e-\sigma_{\max,3}$$

$$\boxed{\Delta\sigma\approx52{,}7\ \mathrm{MPa}}$$

L’écart est positif. **La solution 3 reste dans le domaine élastique pour le chargement étudié.** L’exigence 3 est satisfaite.

### Q2.6

> [!INDICATION]
> Pour chaque solution, chercher un éventuel critère éliminatoire. Distinguer ensuite la comparaison des trois modèles et les vérifications qu’exigerait une passerelle utilisée chaque jour.

#### Solution

- **Solution 1.** La flèche de 227 mm suffit à l’écarter. Le DT9 ne donne pas sa contrainte maximale.
- **Solution 2.** La flèche de 30 mm est admissible, mais les 600 MPa dépassent la limite d’élasticité de 282,7 MPa.
- **Solution 3.** La flèche de 10 mm respecte la limite de 33,3 mm. La contrainte maximale de 230 MPa est la plus faible des deux modèles comparés au DT9 et reste sous la limite d’élasticité.

**On choisit la solution 3, avec garde-corps et contreventement.** Elle satisfait aux trois exigences pour un seul TRANSCAR. Le cas de la solution 2 montre pourquoi il faut vérifier les contraintes même lorsque la flèche est acceptable.

**Les exigences suffisent à départager les propositions, mais la vérification de l’ouvrage en service reste incomplète.** Le rapport de la limite d’élasticité à la contrainte maximale vaut environ 1,23. Aucun coefficient de sécurité minimal n’est indiqué. Il faut aussi étudier le flambement des barres comprimées, les assemblages, les efforts dynamiques et la fatigue due aux passages répétés.

## Bilan

- **Lire un graphique de vitesse.** La pente donne l’accélération. L’aire sous la courbe donne ici la distance parcourue. Les deux lectures permettent de contrôler les 2,25 m de freinage.
- **Établir un bilan d’énergie.** Conserver les signes lors des freinages, additionner les joules avant de convertir en wattheures et identifier les équipements inclus dans chaque consommation.
- **Valider une transmission.** Partir de l’arc en contact pour trouver le nombre de dents engagées, puis passer de l’effort au couple par le rayon primitif. Comparer le résultat au pic de démarrage.
- **Dimensionner un réseau.** Distinguer le nombre d’adresses utilisables, le nombre d’appareils installés et la réserve pour l’extension. Distinguer aussi une fonction de protection disponible de son activation effective.
- **Choisir une structure.** La flèche renseigne sur la rigidité et la contrainte sur la résistance du matériau. Le cas de la solution 2 permet de vérifier qu’on sait appliquer les deux critères séparément.
