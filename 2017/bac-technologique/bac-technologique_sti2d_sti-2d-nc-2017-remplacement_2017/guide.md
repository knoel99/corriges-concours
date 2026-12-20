# Bac technologique STI2D — sti 2d nc 2017 remplacement 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2d408330b91a7e7fd13bdbe39c2689303f4e7897#diff-219665383112f9eb5c1ede542936e333893402568250312d3856878849da6103) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux 17ET2D dure quatre heures, avec calculatrice autorisée. Elle étudie deux systèmes indépendants en 35 questions. Les documents réponses DR1 à DR4 sont à rendre avec la copie.

- **Partie 1, trois heures** — Les quatre études suivent le tram-train Mulhouse–Vallée de la Thur. On compare ses émissions à celles de la voiture, on vérifie l’accès des personnes à mobilité réduite, on étudie le passage en roue libre entre deux réseaux électriques et on examine le repérage de la rame en cas de panne du GPS.
- **Partie 2, une heure** — On complète le bilan des charges du pont Foch, puis on vérifie que les appareils d’appui supportent l’effort vertical à l’état limite ultime et les déplacements dus aux variations de température.

Les lectures simples de tableaux et de schémas donnent des points de départ dans les deux parties. En partie 1, repérer dans chaque étude les données qui serviront aux questions suivantes, comme la vitesse de sortie du marchepied ou la distance représentée par une impulsion. Pour le pont, garder du temps pour les deux vérifications finales, qui exploitent des lignes différentes du DT14.

## Partie 1 — Étude du système tram-train

Une même rame circule sur le réseau urbain et sur le réseau ferré national. Cette double exploitation se retrouve dans les gabarits de quai et les alimentations étudiés.

**Étude 1.1 — Quel est l’impact du tram-train sur les émissions de GES liées au trafic routier ?**

Un facteur d’émission en grammes par passager-kilomètre mesure l’émission associée au déplacement d’un passager sur un kilomètre. Pour remonter de l’émission d’un trajet au total annuel, il faut ensuite préciser le nombre de personnes, de trajets par jour et de jours.

### Q1.1.1

> [!INDICATION]
> Repérer les facteurs d’émission du DT1 pour la voiture selon le milieu traversé et pour le mode assimilé au tram-train.

> [!INDICATION]
> Décomposer les 25 km routiers en deux longueurs. Associer chaque longueur à son facteur, puis convertir le total dans l’unité demandée.

#### Solution

Sur les 25 km routiers, 20 km sont périurbains et 5 km urbains. Les facteurs du DT1 sont exprimés en grammes de CO₂ par passager-kilomètre. On multiplie chacun par la distance correspondante, puis on convertit les grammes en kilogrammes.

$$
E_{\mathrm{voiture}} = \frac{20 \times 161{,}7 + 5 \times 206}{1\,000}\,\mathrm{kg}
$$

$$
\boxed{E_{\mathrm{voiture}} = 4{,}264\,\mathrm{kg}}
$$

Sur 22 km, le tram-train est assimilé au RER.

$$
E_{\text{tram-train}} = \frac{22 \times 6{,}2}{1\,000}\,\mathrm{kg}
$$

$$
\boxed{E_{\text{tram-train}} = 0{,}1364\,\mathrm{kg}}
$$

Ces émissions s’entendent **par passager et par trajet simple**.

### Q1.1.2

> [!INDICATION]
> L’effectif de 30 000 voitures est donné pour un seul sens et concerne tous les motifs de déplacement. Isoler d’abord les navetteurs.

> [!INDICATION]
> Convertir le nombre de navetteurs en nombre de trajets simples sur une journée, puis utiliser le nombre de jours travaillés.

#### Solution

Le nombre de navetteurs quotidiens est le trafic dans un sens multiplié par la part domicile-travail.

$$
N = 30\,000 \times 0{,}30
$$

Chacun des 9 000 navetteurs effectue deux trajets par jour. Sur une année, on compte 230 jours travaillés.

$$
M_{\mathrm{jour}} = 2N E_{\mathrm{voiture}}
$$

$$
\boxed{M_{\mathrm{jour}} = 76{,}752\,\mathrm{t}}
$$

$$
M_{\mathrm{an}} = 230 M_{\mathrm{jour}}
$$

$$
\boxed{M_{\mathrm{an}} = 17\,652{,}96\,\mathrm{t}}
$$

Le débit domicile-travail représente 18 000 trajets simples par jour, avec un aller et un retour par navetteur. Le produit par 4,264 kg donne 76 752 kg de CO₂. La conversion en tonnes se fait en divisant cette masse par 1 000.

### Q1.1.3

> [!INDICATION]
> Identifier la population à laquelle s’applique le taux de report modal.

> [!INDICATION]
> Pour un trajet passé de la voiture au tram-train, comptabiliser les émissions évitées et celles qui sont générées par le nouveau mode.

#### Solution

Le report concerne $0{,}05N$, soit 450 navetteurs et donc 207 000 trajets simples sur l’année. Pour chacun, l’économie est la différence entre les émissions de la voiture et du tram-train.

$$
\Delta M_{\mathrm{an}} = 2 \times 230 \times 0{,}05N \left(E_{\mathrm{voiture}}-E_{\text{tram-train}}\right)
$$

$$
\boxed{\Delta M_{\mathrm{an}} \approx 854\,\mathrm{t}}
$$

> [!PIEGE]
> Les 207 000 trajets transférés économisent 882,65 t côté voiture et génèrent 28,23 t côté tram-train. L’économie nette est leur différence, soit 854,41 t : les montants ci-dessus sont arrondis, le calcul garde les valeurs exactes. Elle représente environ 4,84 % des émissions annuelles initiales des trajets domicile-travail en voiture.

### Q1.1.4

> [!INDICATION]
> Quels déplacements le calcul modélise-t-il ? Quels déplacements la figure 2 du DT1 comptabilise-t-elle ?

> [!INDICATION]
> Comparer les années de départ et d’arrivée du graphique et remettre l’économie du scénario à l’échelle du bilan routier de la zone.

#### Solution

**Le report modal étudié contribue à l’objectif de réduction des émissions du PDU.** Il économiserait environ 854 tonnes de CO₂ par an sur les déplacements domicile-travail d’un axe qui représente 20 % des GES routiers de la zone. À l’échelle de tout le PDU, la figure 2 du DT1 indique une baisse des émissions routières de 475 à 440 kilotonnes d’équivalent CO₂ entre 2010 et 2013. Le graphique mesure une évolution globale des émissions de GES du transport routier de la zone. Le calcul du report modal chiffre un effet de moindre ampleur, limité aux trajets transférés dans le scénario.

> [!METHODE]
> Le taux de report de 5 % s’applique aux trajets domicile-travail en voiture sur l’axe. La part de 20 % concerne les GES de l’ensemble du trafic de l’axe dans le bilan routier du PDU. Préciser le périmètre de chaque quantité évite d’attribuer au seul report étudié la baisse mesurée à l’échelle du PDU.

**Étude 1.2 — Comment faciliter l’accès au tram-train des passagers PMR ?**

La lacune est l’écart entre le seuil de la rame et le quai. Les dessins donnent des cotes par rapport à l’axe de la voie, qui servent de référence commune. Pour suivre le déplacement du marchepied, partir de l’alimentation du moteur et suivre l’énergie jusqu’à la translation de la plateforme.

### Q1.2.1

> [!INDICATION]
> Chercher dans le DT2 les prescriptions pour l’interface entre le quai et la rame, puis celles pour un ressaut sur le cheminement accessible.

#### Solution

Selon l’arrêté du 18 janvier 2008 reproduit dans le DT2, les lacunes maximales entre le quai et le seuil accessible sont de **50 mm horizontalement et 50 mm verticalement**, dans les conditions de référence définies par l’arrêté. L’extrait du 1er août 2006 concerne le cheminement accessible. Il admet un **ressaut de 20 mm au plus**, à bord arrondi ou chanfreiné, lorsque cet écart de niveau est inévitable. En cas de dénivellation nécessitant un plan incliné, la pente indiquée est de **5 % au plus**.

Pour la lacune quai-rame, les 50 mm sont mesurés sur un matériel neuf, à vide, centré sur une voie en ligne droite et par rapport à un nez de quai théorique. La limite de 20 mm s’applique au ressaut aménagé du cheminement. Le DT2 cite le comble-lacunes parmi les dispositifs embarqués possibles lorsque les lacunes prescrites ne peuvent être atteintes.

### Q1.2.2

> [!INDICATION]
> Sur une voie droite, représenter l’axe, le seuil de la rame et le bord du quai dans une même coupe.

> [!INDICATION]
> Une rame centrée perd la même largeur de chaque côté. Pour passer d’un quai à l’autre, comparer les distances horizontales entre l’axe de la voie et les bords des quais.

#### Solution

La rame est centrée, si bien que la réduction de largeur de 34 mm éloigne le seuil de chaque quai de 17 mm. En zone urbaine, on ajoute ce retrait à la lacune nominale du tramway.

$$
H_{\mathrm{urbain}} = 35\,\mathrm{mm} + 17\,\mathrm{mm}
$$

$$
\boxed{H_{\mathrm{urbain}} = 52\,\mathrm{mm}}
$$

Selon le DT3, la distance de l’axe de la voie au nez du quai est de 1 555 mm sur le réseau ferré national et de 1 337 mm en zone urbaine. On ajoute la différence de ces cotes à la lacune urbaine.

$$
H_{\mathrm{RFN}} = H_{\mathrm{urbain}} + (1\,555-1\,337)\,\mathrm{mm}
$$

$$
\boxed{H_{\mathrm{RFN}} = 270\,\mathrm{mm}}
$$

**Les deux lacunes horizontales dépassent 50 mm.** Dans les deux cas, le seuil fixe seul est insuffisant pour respecter la limite du DT2.

On peut vérifier le calcul en positionnant le seuil par rapport à l’axe. En zone urbaine, le seuil du tramway est à une distance de $1\,337-35$ mm de l’axe. Celui du tram-train est encore 17 mm plus près de l’axe, ce qui le place à 1 285 mm. On retrouve les deux lacunes en retranchant cette distance aux cotes des deux quais.

> [!PIEGE]
> La différence de 34 mm concerne la largeur totale des rames. La correction de cote sur un côté vaut la moitié de cette différence. Les cotes de 300 mm du DT3 portent sur la hauteur des quais.

### Q1.2.3

> [!INDICATION]
> Repérer dans le DT5 les constituants des unités de commande, d’entraînement et de poussée.

> [!INDICATION]
> Associer chaque constituant au rôle qu’il joue depuis la source électrique jusqu’au déplacement de la plateforme.

#### Solution

On complète la figure 1 du DR1 selon l’ordre de la chaîne d’énergie.

| Fonction | Constituant |
| --- | --- |
| Alimenter | Réseau électrique de la rame du tram-train |
| Distribuer | Contacteurs de l’unité de commande |
| Convertir | Moteur électrique de l’unité d’entraînement |
| Adapter | Réducteur de l’unité d’entraînement |
| Transmettre | Ensemble pignon-crémaillère de l’unité de poussée |

> [!METHODE]
> Un contacteur établit ou coupe l’alimentation. Le moteur change la forme de l’énergie, d’électrique à mécanique. Le réducteur agit sur la vitesse de rotation et le couple. Le pignon et la crémaillère transmettent l’effort à la plateforme en changeant le type de mouvement.

### Q1.2.4

> [!INDICATION]
> Pour chaque liaison fléchée du DR1, identifier la forme de l’énergie et le type de mouvement à cet endroit.

> [!INDICATION]
> Suivre la liaison qui relie les deux unités. Elle transporte le même flux à ses deux extrémités.

#### Solution

Les cinq cartouches à compléter sur le DR1, figure 2, se rapportent aux liaisons suivantes.

| Emplacement | Flux à inscrire |
| --- | --- |
| Entrée de l’unité d’entraînement, vers le moteur | W électrique |
| Du moteur au réducteur | W mécanique rotation |
| Sortie du réducteur, à la sortie de l’unité d’entraînement | W mécanique rotation adaptée |
| Entrée de l’unité de poussée, vers le pignon | W mécanique rotation adaptée |
| Sortie de la crémaillère, à la sortie de l’unité de poussée | W mécanique translation |

### Q1.2.5

> [!INDICATION]
> Calculer la vitesse de rotation du pignon et son diamètre primitif.

> [!INDICATION]
> Chercher la distance dont avance la crémaillère pendant un tour du pignon. Utiliser ensuite la fréquence de rotation exprimée par seconde.

#### Solution

Pour le pignon, le diamètre primitif est le produit du module par le nombre de dents.

$$
d_p = m Z_p
$$

$$
d_p = 24\,\mathrm{mm}
$$

Le rapport de réduction est pris comme le rapport de la fréquence de sortie à celle du moteur.

$$
n_p = rn
$$

$$
n_p = 100\,\mathrm{tr\,min^{-1}}
$$

La crémaillère avance d’une circonférence primitive par tour du pignon. Une fois $d_p$ converti en mètres et $n_p$ exprimé en tours par minute, la vitesse en mètres par seconde s’obtient par la relation suivante.

$$
v = \pi d_p \frac{n_p}{60}
$$

$$
\boxed{v \approx 0{,}126\,\mathrm{m\,s^{-1}}}
$$

> [!METHODE]
> Une rotation complète du pignon fait défiler au contact l’équivalent de son périmètre primitif. On retrouve la relation $v=R_p\omega_p$ si l’on exprime la rotation en radians par seconde et que l’on prend pour rayon la moitié du diamètre primitif.

En une minute, les 100 tours du pignon font donc avancer la crémaillère de $100 \times \pi \times 0{,}024\,\mathrm{m}$. On divise cette distance par 60 pour obtenir la distance parcourue en une seconde.

### Q1.2.6

> [!INDICATION]
> Relever la cote du DT4 sur la vue déployée. Pour le calcul, l’exprimer dans la même unité de longueur que celle utilisée pour la vitesse.

> [!INDICATION]
> Comparer la durée calculée au seuil de l’exigence 21 du DT6.

#### Solution

Le DT4 indique une **course maximale de 370 mm**. Avec la vitesse constante de Q1.2.5, le temps est le quotient de la course par la vitesse.

$$
t = \frac{c_{\max}}{v}
$$

$$
\boxed{t \approx 2{,}94\,\mathrm{s}}
$$

**Le déploiement respecte la durée maximale de 3 s** fixée par l’exigence 21 du DT6 dans les conditions du calcul.

> [!PIEGE]
> La marge est d’environ 0,06 s. Garder la vitesse calculée avec suffisamment de chiffres jusqu’à la division. La durée obtenue correspond à l’hypothèse de vitesse constante posée par le sujet.

**Partie 1.3 — Comment passer du réseau électrique Tram au réseau SNCF ?**

Le train et le tram utilisent des alimentations différentes. Dans la section neutre, la rame poursuit son mouvement en roue libre. Le DT8 donne sa vitesse au cours du temps, tandis que le DR2 suit sa position pendant le même essai.

### Q1.3.1

> [!INDICATION]
> Lire dans le dossier sujet les caractéristiques électriques des deux réseaux. Pour les interrupteurs, suivre les cartouches reliés par une flèche à chacun des trois états du DT7.

#### Solution

Le DT7 associe à chacun des trois états de la rame une configuration des interrupteurs. Le DR2 se complète ainsi.

| Grandeur | Zone SNCF (Train) | Zone de transition | Zone urbaine (Tram) |
| --- | --- | --- | --- |
| Forme d’onde | Alternative, 50 Hz | Absence de tension d’alimentation | Continue |
| Valeur de tension | 25 000 V | 0 V | 750 V |
| État de Qsncf | Fermé | Fermé | Ouvert |
| État de Qtram | Ouvert | Fermé | Fermé |
| État de Qcouplage | Ouvert | Fermé | Fermé |

> [!PIEGE]
> Le DT7 associe explicitement trois interrupteurs fermés à la section neutre. L’absence de tension dans cette section décrit l’alimentation de la voie, tandis que l’ouverture ou la fermeture décrit la configuration des interrupteurs de la rame.

### Q1.3.2

> [!INDICATION]
> Repérer le point où la courbe du DT8 atteint l’axe horizontal. Quelle grandeur lit-on sur cet axe ?

#### Solution

Sur le DT8, on relève l’abscisse du point où la vitesse atteint zéro.

$$
\boxed{t_{\text{arrêt}} \approx 42\,\mathrm{s}}
$$

### Q1.3.3

> [!INDICATION]
> Reporter sur le graphe de position le temps d’arrêt lu au DT8. Pour la valeur au centimètre, utiliser ensuite la ligne de mesure correspondante.

#### Solution

Sur la courbe de position du DR2, tracer la verticale à l’abscisse 42 s jusqu’à la courbe, puis l’horizontale jusqu’à l’axe des positions. Cette ordonnée donne la distance d’arrêt puisque la position de départ est nulle. Le tableau donne 173,46 m à 42 s, puis le même relevé à 44 s et à 46 s.

$$
\boxed{d_{\text{arrêt}} = 173{,}46\,\mathrm{m}}
$$

> [!METHODE]
> Une position constante sur le plateau du DR2 correspond à une vitesse nulle. Le plateau permet donc de contrôler l’arrêt observé sur le DT8. La graduation du graphe donne un ordre de grandeur. Le tableau fournit la valeur à reporter.

### Q1.3.4

> [!INDICATION]
> Comparer la distance que la rame peut parcourir en roue libre avec la longueur qu’elle doit parcourir sans alimentation.

#### Solution

À 30 km/h en entrée de zone, la distance d’arrêt en roue libre dépasse la longueur de la section neutre.

$$
173{,}46\,\mathrm{m} > 100\,\mathrm{m}
$$

**La rame peut franchir la zone de transition dans les conditions de l’essai.** Elle atteint la fin de la section avant de s’arrêter.

La rame s’arrête donc 73,46 m après la fin de la section neutre, soit 173,46 m − 100 m.

**Étude 1.4 — Comment informer les voyageurs en l’absence de GPS ?**

Le système d’information des voyageurs, ou SIV, associe le repérage de la rame à la commande des annonces et des affichages. L’UKR est l’ordinateur qui traite les données de repérage. L’odomètre transforme la rotation d’une roue en une estimation de la distance roulée.

### Q1.4.1

> [!INDICATION]
> Suivre les branches du DT9 qui partent de l’exigence « Information automatique des voyageurs ». À quelles sorties visibles ou sonores aboutissent-elles ?

#### Solution

Le SIV doit déclencher automatiquement les informations visuelles et acoustiques selon l’endroit atteint (DT9).

- **Affichage interne** — il est commandé d’après les données du GPS ou les impulsions de l’odomètre.
- **Affichage externe** — les voyageurs à quai voient la destination, c’est-à-dire la gare terminus.
- **Annonces vocales** — avant l’entrée en gare, le SIV annonce le prochain arrêt et le nom de la gare.

### Q1.4.2

> [!INDICATION]
> Dans le cas normal du DT10, repérer la condition de réception du GPS, puis le lien entre le calcul de la position et les sorties du SIV.

#### Solution

**a)** Le récepteur GPS exploite les signaux d’au moins trois satellites de puissance suffisante selon le DT10. L’ordinateur UKR utilise les coordonnées obtenues pour repérer la rame sur le parcours.

**b)** Les annonces et affichages des arrêts en gare sont **déclenchés automatiquement** par le SIV en fonction de la position obtenue.

### Q1.4.3

> [!INDICATION]
> Repérer les trois opérations incluses dans le calcul de la position en stratégie A.

> [!INDICATION]
> Identifier l’acteur relié au déclenchement des annonces et des affichages.

#### Solution

**a)** L’UKR combine le sens de marche déterminé à l’aide du gyromètre avec la distance déduite des impulsions. Le DT10 prévoit, en stratégie A, une **synchronisation par l’ouverture des portes avant deux minutes de trajet**.

**b)** Le conducteur déclenche **manuellement** les annonces et les affichages des arrêts en gare via l’IHM.

La distance issue du comptage décrit l’avancement depuis un repère. Le sens de marche aide à situer cet avancement sur l’itinéraire. Un arrêt en gare reconnu par l’ouverture des portes peut fournir un nouveau repère à l’UKR dans les conditions indiquées par le DT10.

### Q1.4.4

> [!INDICATION]
> Dans le diagramme de la stratégie B, relever la grandeur mesurée, la condition liée aux portes et l’acteur chargé des annonces.

#### Solution

**a)** En stratégie B, l’UKR calcule la distance parcourue depuis le dernier repère à partir des impulsions de l’odomètre. Dans cet état, le DT10 indique une absence de synchronisation via les portes après deux minutes de trajet.

**b)** Le conducteur déclenche **manuellement** les annonces et les affichages des arrêts en gare via l’IHM.

> [!METHODE]
> À partir d’une position de référence connue sur la ligne, l’UKR ajoute le déplacement odométrique pour estimer la position. La référence et la distance parcourue depuis cette référence sont deux données différentes. La précision du repérage dépend de la précision de chacune.

### Q1.4.5

> [!INDICATION]
> Chercher dans le DT11 comment le boîtier obtient la position et ce qui se passe lors d’une remise à zéro.

#### Solution

Il s’agit d’un **codeur incrémental**. Le passage des créneaux devant les détecteurs à effet Hall produit des impulsions. Le boîtier les compte ou les décompte suivant le sens de rotation et obtient ainsi une position relative à la dernière remise à zéro.

Un codeur incrémental signale des déplacements angulaires élémentaires. La partie commande reconstruit la position par accumulation. Un codeur absolu associe directement une valeur numérique à chaque position angulaire du disque.

### Q1.4.6

> [!INDICATION]
> Se reporter à la définition de la résolution dans le DT11. Compter les passages de créneaux pendant une rotation complète.

#### Solution

Chaque créneau donne une impulsion de distance comptée. La roue possède 64 créneaux, donc la **résolution est de 64 impulsions par tour**.

Les 64 incréments couvrent ensemble un tour de 360°. Le pas angulaire vaut donc 5,625°, la résolution demandée restant exprimée en impulsions par tour.

### Q1.4.7

> [!INDICATION]
> Relier la distance de roulement au périmètre de la roue en contact avec le rail. La roue crénelée est solidaire de cette roue.

> [!INDICATION]
> Répartir la distance obtenue sur les incréments d’une rotation complète.

#### Solution

En roulement sans glissement, un tour correspond à la circonférence de la roue du tram-train, de diamètre $D = 0{,}6\,\mathrm{m}$, valeur donnée par l’énoncé.

$$
d_{\mathrm{tour}} = \pi D
$$

$$
\boxed{d_{\mathrm{tour}} \approx 1{,}885\,\mathrm{m}}
$$

Le pas de distance est cette circonférence divisée par le nombre $N_p$ d’impulsions par tour.

$$
p = \frac{d_{\mathrm{tour}}}{N_p}
$$

$$
\boxed{p \approx 0{,}02945\,\mathrm{m}}
$$

> [!PIEGE]
> Le diamètre utile est celui de la roue du tram-train, car c’est elle qui roule sur le rail. La roue crénelée donne le nombre d’incréments angulaires sur ce même tour. Le pas obtenu représente environ 2,95 cm.

### Q1.4.8

> [!INDICATION]
> Associer au nombre total d’impulsions la distance élémentaire calculée à Q1.4.7. Garder les chiffres du pas jusqu’au résultat final.

#### Solution

Avec $N$ le nombre d’impulsions reçues, la distance estimée vaut $Np$. On garde le pas avant arrondi pour le calcul.

$$
d_{\mathrm{est}} = 64\,286 \times \frac{\pi \times 0{,}6}{64}\,\mathrm{m}
$$

$$
\boxed{d_{\mathrm{est}} \approx 1\,893{,}38\,\mathrm{m}}
$$

Arrondir le pas à 3 cm donnerait ici une distance supérieure à la valeur calculée d’environ 35 m. Comme la question suivante compare deux distances voisines, cet arrondi intermédiaire modifierait fortement l’erreur cherchée.

### Q1.4.9

> [!INDICATION]
> Mettre la distance de référence et l’estimation dans la même unité. Définir le sens de la soustraction avant d’interpréter le signe.

#### Solution

On retranche la distance réelle de 1 884 m à la distance estimée.

$$
e = d_{\mathrm{est}} - d_{\mathrm{ref}}
$$

$$
\boxed{e \approx +9{,}38\,\mathrm{m}}
$$

L’odomètre surestime la distance.

### Q1.4.10

> [!INDICATION]
> Diviser l’écart du premier tronçon par sa longueur réelle. Appliquer ce même rapport à la longueur réelle du parcours total.

#### Solution

On rapporte l’erreur à la distance réelle du premier tronçon pour obtenir la dérive relative.

$$
\tau = \frac{e}{d_{\mathrm{ref}}}
$$

$$
\tau \approx 0{,}498\,\%
$$

À dérive relative constante, l’erreur sur 22 km est proportionnelle à la distance.

$$
e_{\mathrm{total}} = \tau \times 22\,000\,\mathrm{m}
$$

$$
\boxed{e_{\mathrm{total}} \approx +110\,\mathrm{m}}
$$

> [!METHODE]
> Une dérive de 0,498 % correspond à environ 5 m d’erreur par kilomètre. Multiplier cet ordre de grandeur par les 22 km aide à vérifier la cohérence du résultat et le passage du pourcentage au rapport décimal.

### Q1.4.11

> [!INDICATION]
> Revenir aux hypothèses du calcul du pas. Qu’est-ce qui pourrait changer la distance effectivement parcourue à chaque tour de roue ?

#### Solution

**L’usure des roues** peut rendre leur diamètre réel inférieur au diamètre d’étalonnage. Chaque impulsion représente alors une distance réelle plus courte que celle calculée. **Le patinage** peut aussi fausser le comptage de la distance parcourue sur la voie.

### Q1.4.12

> [!INDICATION]
> Associer l’ouverture des portes à un point connu de la ligne. Sur quelle longueur l’erreur peut-elle alors s’accumuler ?

> [!INDICATION]
> Relire la question et le DT10 pour situer le rôle des portes dans le scénario de recalage et dans la stratégie B décrite par le diagramme.

#### Solution

Si l’événement d’ouverture est associé à une gare connue, le recalage étudié dans cette question rétablit la position de référence à chaque arrêt. **L’erreur s’accumule alors sur un seul trajet intergare**, au lieu d’atteindre environ 110 m sur toute la ligne à dérive constante. L’odométrie est donc pertinente pour estimer la position entre deux gares avec ce recalage. Dans la stratégie B décrite par le DT10, le calcul odométrique sert au suivi du parcours et les annonces restent déclenchées manuellement par le conducteur. Ce raisonnement suppose que l’ouverture des portes recale la position à chaque gare. Or le DT10 exclut cette synchronisation en stratégie B après deux minutes de trajet : la conclusion vaut donc pour les intergares parcourues dans ce délai.

> [!METHODE]
> Le recalage en gare efface l’écart accumulé jusque-là en redonnant une référence de position. La distance estimée sur le tronçon suivant dépend encore de l’étalonnage du diamètre et des conditions de roulement.

## Partie 2 — Étude du pont Foch

Les appareils d’appui reçoivent les charges des poutres et transmettent les efforts aux culées. Leurs feuillets d’élastomère permettent aussi un mouvement horizontal et une rotation. Le sujet demande de vérifier séparément la capacité verticale et le déplacement horizontal admissible.

### Q2.1

> [!INDICATION]
> Sur le DT12, relever les acteurs qui franchissent le pont. Les pictogrammes à gauche permettent de préciser les différentes catégories.

#### Solution

Le DT12 classe les usagers qui franchissent le pont en quatre catégories : **les usagers en voiture** (automobilistes), **les usagers légers** (piétons et cyclistes), **les usagers spéciaux** (camions) et **les usagers en transports en commun** (voyageurs du tram-train).

### Q2.2

> [!INDICATION]
> Suivre le trajet vertical d’une charge de la circulation jusqu’à la culée. Sur la vue A, repérer la dalle, les éléments qui la portent puis la pièce à leur extrémité.

#### Solution

Sur la vue A du DR3, inscrire **« tablier »** au repère supérieur, qui pointe la dalle portant la chaussée et les voies, et **« poutres »** au repère de gauche, qui pointe les éléments sous la dalle. Le repère inférieur de droite désigne l’**« appareil d’appui »**, interposé entre une poutre et la culée.

> [!METHODE]
> La chaussée charge le tablier. Les poutres reprennent cette charge et la transmettent aux appareils d’appui, puis aux culées. Ce trajet des efforts aide à distinguer les trois éléments sur une vue en perspective.

### Q2.3

> [!INDICATION]
> Lire l’unité de la donnée de masse dans chaque ligne du DR4. Elle indique s’il faut calculer un volume, une surface ou une longueur.

> [!INDICATION]
> Calculer la masse d’une poutre avant de multiplier par le nombre de poutres. Additionner ensuite les masses des différents postes.

#### Solution

Pour chaque poste, le DR4 donne une masse par unité de volume, de surface ou de longueur. On multiplie cette donnée par le volume, la surface ou la longueur correspondants. Les valeurs du tableau ci-dessous sont en tonnes.

| Poste du DR4 | Calcul de la masse | Masse en t |
| --- | --- | ---: |
| Tablier | $28{,}234 \times 16{,}5 \times 0{,}15 \times 2{,}5$ | 174,70 |
| Poutres | $0{,}30 \times 0{,}60 \times 16{,}5 \times 2{,}5 \times 57$ | **423,23** |
| Revêtement | $28{,}234 \times 16{,}5 \times 0{,}16$ | **74,54** |
| Bordure | $82{,}876 \times 0{,}280 + 382{,}985 \times 0{,}925$ | 377,47 |
| Garde-corps | $0{,}105 \times 16{,}5$ | 1,73 |
| Corniche | $0{,}950 \times 16{,}5$ | **15,68** |

La masse totale est la somme des six postes.

$$
M = \sum_i m_i
$$

$$
\boxed{M \approx 1\,067{,}33\,\mathrm{t}}
$$

En additionnant les valeurs déjà arrondies du tableau, on obtient 1 067,35 t.

> [!PIEGE]
> La masse surfacique du revêtement incorpore déjà la masse sur un mètre carré de couche. On la multiplie par la surface. Pour les poutres, la masse volumique impose en revanche de prendre le produit des trois dimensions avant de multiplier par le nombre d’éléments.

### Q2.4

> [!INDICATION]
> Compter les appareils d’appui en tenant compte des deux extrémités de chaque poutre. Utiliser ensuite l’hypothèse de répartition uniforme.

#### Solution

Chaque poutre repose sur deux appareils d’appui. La charge verticale due au poids propre se répartit uniformément sur les 114 appareils. En tonnes, comme dans le DR4, elle s’exprime par la masse équivalente suivante.

$$
G = \frac{M}{2 \times 57}
$$

$$
\boxed{G \approx 9{,}36\,\text{t par appui}}
$$

### Q2.5

> [!INDICATION]
> Comparer, pour un même appareil d’appui, les valeurs des trois cas de charge d’exploitation du tableau.

#### Solution

Les trois cas de surcharge donnés valent 4,79 t, 12,29 t et 12,73 t par appui. Le cas le plus défavorable est donc **la surcharge du tramway, de 12,73 t par appui**.

### Q2.6

> [!INDICATION]
> Identifier dans la formule de l’ELU les valeurs de la charge permanente et de la surcharge retenue. Appliquer à chacune le coefficient qui lui correspond.

#### Solution

On applique la combinaison à l’état limite ultime au poids propre de 9,36 t et à la surcharge du tramway de 12,73 t.

$$
P_u = 1{,}35G + 1{,}50Q
$$

$$
P_u = (1{,}35 \times 9{,}36 + 1{,}50 \times 12{,}73)\,\mathrm{t}
$$

$$
\boxed{P_u \approx 31{,}73\,\mathrm{t}}
$$

### Q2.7

> [!INDICATION]
> Décomposer la référence selon le gabarit de désignation donné par le DT14.

> [!INDICATION]
> Repérer deux fois la référence dans le tableau de charges admissibles, par ses dimensions en plan puis par sa famille d’épaisseurs.

#### Solution

La référence $150 \times 200 \times 2\,(8+2)$ indique des dimensions en plan de **150 mm sur 200 mm**, **deux frettes en acier**, un feuillet intermédiaire d’**élastomère de 8 mm** et une épaisseur de **2 mm par frette**. Selon la disposition illustrée dans le DT14, les deux couches extérieures d’élastomère font chacune 4 mm.

Le DT14 donne une charge verticale admissible de 45 t à la ligne $150 \times 200$ et dans la colonne $n(8+2)$.

$$
31{,}73\,\mathrm{t} < 45\,\mathrm{t}
$$

**La référence choisie supporte la charge verticale à l’ELU.**

Pour retrouver l’empilement, placer un feuillet d’élastomère entre les deux frettes, puis une couche d’élastomère à chacune des faces extérieures. Cela donne 16 mm d’élastomère et 4 mm d’acier, soit 20 mm d’épaisseur totale. Le tableau du DT14 fournit la capacité verticale pour l’ensemble.

### Q2.8

> [!INDICATION]
> Prendre la longueur d’une poutre dans le DT13. Appliquer les deux déformations unitaires de courte durée à cette même longueur.

> [!INDICATION]
> Pour comparer les cas de charge thermique, examiner la grandeur des déplacements dans les deux sens.

#### Solution

La variation de longueur de la poutre est le produit de la déformation unitaire $\varepsilon$ par sa longueur $L$, de 16,5 m d’après le DT13.

$$
\Delta L = \varepsilon L
$$

En courte durée, la dilatation maximale est obtenue pour $\varepsilon = 3 \times 10^{-4}$.

$$
\boxed{\Delta L_{+} = +4{,}95\,\mathrm{mm}}
$$

La contraction maximale correspond à $\varepsilon = -4 \times 10^{-4}$.

$$
\boxed{\Delta L_{-} = -6{,}60\,\mathrm{mm}}
$$

**La contraction de courte durée est le cas le plus défavorable.** Son amplitude de 6,60 mm dépasse celle du déplacement de longue durée, de 3,86 mm.

> [!METHODE]
> Une déformation unitaire de longueur est le rapport entre la variation de longueur et la longueur initiale. On retrouve donc une variation en mètres en la multipliant par une longueur en mètres. Le signe indique le sens du mouvement. La valeur absolue sert à comparer les déplacements.

### Q2.9

> [!INDICATION]
> Dans le DT14, retrouver la limite de déplacement pour la famille d’épaisseurs retenue. Tenir compte du nombre de frettes.

> [!INDICATION]
> Comparer le déplacement thermique maximal à la limite dans le même sens, puis utiliser la vérification verticale précédente pour conclure.

#### Solution

Avec deux couches extérieures de 4 mm et le feuillet intermédiaire de 8 mm, la hauteur nette d’élastomère est de **16 mm**. Pour vérifier l’appareil, on lui applique le déplacement longitudinal le plus défavorable de la poutre, soit une déformation horizontale de **6,60 mm en valeur absolue**.

Le DT14 donne une déformation admissible de $\pm 4n$ mm pour la colonne $n(8+2)$, soit $\pm 8$ mm avec deux frettes.

$$
6{,}60\,\mathrm{mm} < 8\,\mathrm{mm}
$$

**La référence $150 \times 200 \times 2\,(8+2)$ convient** aux sollicitations verticale et thermique étudiées.

> [!METHODE]
> En service, le déplacement de la poutre cisaille les couches d’élastomère. Le DT14 donne directement le déplacement maximal admissible. La marge horizontale est de 1,40 mm en attribuant tout le déplacement défavorable à l’appui étudié.

## Bilan

Pour reprendre les démarches du sujet, partir de la grandeur recherchée et suivre les unités à chaque étape.

- **Émissions** — Pondérer par les distances dans chaque milieu, passer du trajet simple à l’aller-retour annuel, puis comparer les émissions des deux modes pour les seuls trajets transférés (Q1.1.1 à Q1.1.4).
- **Accessibilité et mouvement** — Ramener les cotes à une même origine, puis suivre la rotation du pignon jusqu’à la translation de la crémaillère. Le diamètre primitif et les conversions de vitesse servent à d’autres entraînements pignon-crémaillère (Q1.2.2 et Q1.2.5).
- **Lecture d’essai** — Repérer l’arrêt sur une courbe de vitesse et reporter ce temps sur une courbe de position. On compare ainsi la distance atteinte à la longueur d’une zone à franchir (Q1.3.2 à Q1.3.4).
- **Repérage** — Calculer la distance associée à une impulsion, estimer la dérive en proportion du trajet et identifier le repère qui permet de remettre la mesure à jour (Q1.4.5 à Q1.4.12).
- **Appareils d’appui** — Passer des masses de l’ouvrage à la charge par appui, appliquer la combinaison à l’ELU, puis comparer à la valeur admissible. Pour la dilatation, comparer le déplacement trouvé en millimètres à la capacité horizontale de la même référence (Q2.3 à Q2.9).
