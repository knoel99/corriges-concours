# Bac technologique STI2D — sti 2d polynesie remplacement 2017 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a6203dfc2d675f1824a53c97c89f829af5a95a8d#diff-42c63ac162683d1a45210e659945e31a872b718b2b0c20ffde51bf02fac9b35b) |

## Présentation du sujet

Cette épreuve d’enseignements technologiques transversaux (17ET2DPNC2) dure quatre heures et comporte 33 questions. Elle prend pour support Australia, un bâtiment tertiaire conçu pour réduire sa consommation et produire une partie de son énergie. Les deux parties peuvent être traitées dans l’ordre de son choix.

- **Partie 1, trois heures.** On suit la chaîne d’information du capteur jusqu’à la commande du chauffage, puis on étudie les échanges thermiques aux façades et l’équilibre mécanique d’une attache de la double peau.
- **Partie 2, une heure.** On remonte la chaîne de conversion photovoltaïque à l’aide de ses rendements, on vérifie la cible de production annuelle et on calcule les masses évitées grâce à la production d’août 2012.

Les questions de choix de capteur, de puissance crête et de surface sont courtes. Garder du temps pour le diagramme d’états, les lectures du chronogramme et la construction graphique des forces. Les réponses à transcrire se répartissent sur les cinq documents DR1 à DR5.

## PARTIE 1 – Limiter les dépenses énergétiques

### Analyse des cibles BBC (Bâtiment basse consommation)

### Q1.1

> [!INDICATION]
> Sur le DT2, partir de la case « Label BBC » et suivre ses deux branches de premier niveau. Relever le verbe et la valeur cible associés à chacune.

#### Solution

Les deux actions prévues par le diagramme d’exigences sont les suivantes.

- **Limiter la consommation d’énergie primaire** du bâtiment à 45 kWh par m² et par an.
- **Produire de l’électricité avec les panneaux photovoltaïques** pour un apport équivalent à 10 kWh d’énergie primaire par m² et par an.

La production est déduite de la consommation dans ce bilan. La cible nette est donc de **35 kWh d’énergie primaire par m² et par an**.

> [!METHODE]
> Dans un diagramme d’exigences, repérer l’endroit où se situe la question. Les branches qui partent d’une exigence donnent les objectifs qui la composent. Les blocs satisfaisant ces exigences nomment des solutions techniques.

### Problématique 1 – Optimisation de la consommation de l’énergie

### Q1.2

> [!INDICATION]
> Dans le DT3, relever ce que la supervision suit et repérer les équipements qui fournissent les mesures. Relier ces mesures à une décision de réglage.

#### Solution

La supervision donne à l’exploitant une vue d’ensemble de la performance énergétique. Elle suit **les consommations, le confort, les facteurs d’influence** comme la météo ou l’occupation, **et l’efficacité des équipements**. Deux éléments essentiels pour disposer de ces données sont **les capteurs** de température et d’humidité et **les compteurs** d’électricité, de gaz ou d’eau.

La gestion technique du bâtiment (GTB) fait remonter ces données vers l’outil de supervision. Par exemple, l’exploitant peut comparer le fonctionnement du chauffage et les conditions extérieures pour savoir si un réglage est à corriger. Il peut ensuite suivre l’effet du réglage sur la consommation et le confort.

### Q1.3

> [!INDICATION]
> Imaginer ce que l’exploitant doit retrouver s’il veut comparer le fonctionnement de cette semaine à celui du mois précédent.

#### Solution

L’archivage rassemble et conserve les relevés dans le temps. On obtient un **historique consultable** pour comparer les périodes, repérer un équipement dont la consommation dérive et évaluer les effets d’une action d’optimisation. En rapprochant les mesures des conditions d’occupation et de météo, on peut aussi expliquer une partie des variations observées.

### Q1.4

> [!INDICATION]
> Lire l’axe des ordonnées du relevé 2011, puis classer les paliers par hauteur. Reporter les libellés des trois plus hauts.

#### Solution

L’ordonnée donne une énergie finale en kWh pour chaque usage. Le palier du **chauffage RT** est le plus élevé, à environ 500 000 kWh. Les deux paliers suivants sont ceux de la **bureautique**, puis de l’**éclairage RT**, légèrement en dessous. C’est la hauteur de chaque palier au droit de son libellé qui indique le rang de l’usage.

### Q1.5

> [!INDICATION]
> Suivre un câble en cuivre depuis l’extraction de sa matière première jusqu’à sa fin de vie. Repérer ensuite dans le DT4 l’effet de l’architecture simplifiée pendant l’exploitation.

#### Solution

Le DT4 indique qu’avec les anneaux optiques et la distribution locale, le réseau emploie environ 90 % de cuivre en moins que le câblage habituel. Il faut donc **extraire et transformer moins de cuivre**. La réduction de la masse de câbles diminue aussi les besoins de transport et la quantité de câbles à traiter en fin de vie.

Le dossier de presse associe en outre la diminution du nombre de composants à un dégagement de chaleur moindre et à une réduction de la consommation électrique du réseau. La réduction de matière et le gain énergétique concernent deux étapes différentes, le déploiement et l’exploitation.

### Q1.6

> [!INDICATION]
> Pour chaque ligne du DR1, traduire l’écart chiffré en conséquence concrète pour l’installation, l’exploitation ou l’aménagement du bâtiment.

#### Solution

| Rubrique du DR1 | Comparaison | Principal avantage à inscrire |
| --- | --- | --- |
| Poids des composants | 13,22 t puis 0,94 t | Réduction de la masse à transporter et à manutentionner lors du déploiement. |
| Impact écologique | 242,67 km puis 10,20 km de câble cuivre quatre paires | Économie de cuivre et baisse de la quantité de câbles à traiter en fin de vie. |
| Durée d’installation | 614 puis 157 jours estimés | Déploiement plus court, et donc mise à disposition plus rapide du réseau. |
| Consommation électrique | 14,38 puis 9,94 W par port switché | Puissance absorbée moindre. À durée de fonctionnement égale, l’énergie consommée et la chaleur dégagée diminuent. |
| Surface utile | 11 puis 0 locaux techniques d’étage | Récupération des surfaces de ces locaux pour d’autres usages. |

> [!PIEGE]
> La ligne en watts compare une puissance par port. Le DT4 évoque une économie d’énergie à l’échelle du réseau. Pour exploiter un pourcentage, préciser le périmètre de la grandeur comparée.

### Q1.7

> [!INDICATION]
> Une adresse IPv4 comporte quatre octets. Utiliser /16 pour trouver combien de bits de poids fort appartiennent au réseau.

> [!INDICATION]
> Écrire le masque, appliquer un ET bit à bit pour trouver l’adresse réseau, puis lire les bits d’hôte dans l’adresse initiale.

#### Solution

Le masque binaire commence par 16 bits à 1 et se termine par 16 bits à 0. Dans un ET logique, un bit masqué par 1 est conservé et un bit masqué par 0 devient 0. Il reste les deux premiers octets de l’adresse IP dans le numéro de réseau.

| Ligne du DR2 | Octet 1 | Octet 2 | Octet 3 | Octet 4 |
| --- | --- | --- | --- | --- |
| Adresse IP | 172 | 20 | 25 | 45 |
| Adresse IP en binaire | 10101100 | 00010100 | 00011001 | 00101101 |
| Masque en binaire | 11111111 | 11111111 | 00000000 | 00000000 |
| Adresse réseau en binaire | 10101100 | 00010100 | 00000000 | 00000000 |
| Adresse réseau | 172 | 20 | 0 | 0 |

Le masque en décimal est 255.255.0.0. **L’adresse réseau est 172.20.0.0/16 et la partie hôte est 25.45.** Si le numéro d’hôte doit s’écrire comme un entier, l’octet 25 est l’octet de poids fort.

$$
N_{\text{hôte}}=25\times 2^8+45
$$

$$
N_{\text{hôte}}=6\,445
$$

Cette adresse appartient à l’automate qui relie le capteur au réseau Ethernet.

### Q1.8

> [!INDICATION]
> Dans le paragraphe sur les déperditions, relever l’événement qui exige une coupure des équipements de la pièce.

#### Solution

L’information à transmettre est **la position de la fenêtre parmi deux états, ouverte ou fermée**. Son changement d’état informe la gestion du bâtiment dès que la fenêtre est ouverte.

### Q1.9

> [!INDICATION]
> Reprendre les états utiles de Q1.8 et chercher la sortie la plus simple qui permette de les distinguer.

#### Solution

Le **capteur tout ou rien** suffit. Ses deux niveaux de sortie se représentent par un bit. La convention du DT6 est **0 pour fenêtre ouverte** et **1 pour fenêtre fermée**. Cette convention doit être reprise pour la commande du chauffage et pour la lecture du chronogramme.

### Q1.10

> [!INDICATION]
> Comparer les grandeurs de sortie des deux capteurs étudiés. Dans le DT5, relever ce que représente la tension quand elle prend une valeur intermédiaire.

#### Solution

La température varie de façon continue. La gestion du chauffage a besoin d’une mesure qui puisse prendre des valeurs intermédiaires et être comparée à la consigne de 19 °C. Le capteur analogique du DT5 fournit **une tension variable de façon continue entre 0 et 5 V, proportionnelle à la température**. Chaque variation de température se traduit ainsi par une variation de tension sur la plage de mesure.

### Q1.11

> [!INDICATION]
> Suivre dans le DT5 le chemin entre la sortie du capteur et la fonction « Traiter ». Déterminer la forme de donnée que peut exploiter l’automate.

#### Solution

La sortie analogique du capteur est une tension. Le convertisseur analogique-numérique **associe à cette tension un code binaire**. À chaque acquisition, il choisit le code correspondant à l’intervalle de tension dans lequel tombe la mesure. L’automate peut exploiter le code pour calculer la température, la comparer à la consigne, effectuer un enregistrement ou envoyer la mesure au superviseur.

### Q1.12

> [!INDICATION]
> Compter les valeurs de température à distinguer avec un pas de 1 °C, en tenant compte des deux extrémités de la plage. Comparer le total aux puissances de deux voisines.

#### Solution

Les valeurs entières vont de 0 à 50 °C, ce qui fait 51 températures possibles. Pour $n$ bits, le nombre de codes disponibles est

$$
N_{\mathrm{codes}}=2^n
$$

Avec cinq bits, on dispose de 32 codes. Avec six bits, on dispose de 64 codes. **Il faut donc au moins 6 bits** pour distinguer les températures au degré près sur toute la plage. Le pas de quantification d’un convertisseur idéal à 64 intervalles uniformes serait d’environ 0,78 °C.

> [!METHODE]
> Pour un codeur sur toute une plage, compter tous les niveaux requis, puis choisir la première puissance de deux qui les couvre. Pour vérifier la résolution d’un convertisseur à intervalles uniformes, diviser l’étendue de la plage par le nombre d’intervalles.

### Q1.13

> [!INDICATION]
> Repérer dans le DT6 la condition qui autorise l’entrée dans l’état composé « Chauffage de la pièce ».

> [!INDICATION]
> Une fois cette autorisation obtenue, relever la garde de la transition vers l’état « Chauffer la pièce ». Suivre sur le DR3 les deux branches qui rejoignent le même rectangle.

#### Solution

Le DR3 commande le chauffage à partir de deux tests successifs. Les mentions à reporter sont les suivantes.

| Emplacement dans le DR3 | Mention |
| --- | --- |
| Premier losange | `power = 1 ?` |
| Second losange | `T_int < T_des ?` |
| Rectangle de gauche, après deux « oui » | `heat input ← 1` |
| Rectangle de droite, atteint après un « non » | `heat input ← 0` |

La fermeture de la fenêtre autorise la régulation. Le deuxième test utilise la température intérieure, que la température extérieure influence à travers les échanges thermiques de la pièce. La température intérieure doit être sous la consigne pour que l’organigramme commande la chauffe. À l’égalité, le deuxième losange prend la branche « non ». Le DT6, lu comme un diagramme d’états, donne des gardes strictes dans les deux sens. Fenêtre fermée, l’égalité y conserve l’état courant.

> [!METHODE]
> Une garde est la condition permettant de franchir une transition. Dans un diagramme d’états, toujours vérifier les transitions sortant de l’état courant et le cas d’égalité quand les comparaisons sont strictes.

### Q1.14

> [!INDICATION]
> Sur le graphe du DR4, chercher le moment où les oscillations de la température intérieure au voisinage de la consigne font place à une chute. Reporter cette abscisse dans le chronogramme.

> [!INDICATION]
> Utiliser la convention de `power` du DT6 pour traduire chacun des deux niveaux du capteur.

#### Solution

La température intérieure oscille près de 19 °C au début. La chute de la courbe bleue **vers 15 min** marque l’arrêt du chauffage. Ensuite, la température intérieure se rapproche de la température extérieure et suit ses variations avec un décalage.

| Intervalle du chronogramme | Niveau du capteur | Inscription à reporter |
| --- | --- | --- |
| Du début à environ 15 min | 1 | **Fenêtre fermée** |
| D’environ 15 min à la fin du relevé | 0 | **Fenêtre ouverte** |

> [!METHODE]
> Pour relier deux tracés, déterminer une abscisse à partir du changement de comportement du premier, puis retrouver cette même abscisse sur l’axe des temps du second.

### Q1.15

> [!INDICATION]
> Expliquer ce que ferait la régulation si la température descendait sous la consigne pendant l’ouverture. Préciser comment l’état de la fenêtre intervient dans la décision.

#### Solution

Quand la fenêtre s’ouvre, de l’air extérieur entre et les pertes thermiques augmentent en période de chauffage. Le capteur donne à la GTB l’information nécessaire pour **bloquer la commande de chauffe tant que la fenêtre est ouverte**. La régulation de température est de nouveau autorisée à la fermeture. Le même signal sert, selon le mode de fonctionnement, à interrompre la climatisation et la ventilation de la salle comme décrit dans le sujet.

### Problématique 2 – Optimisation thermique des façades

### Q1.16

> [!INDICATION]
> Pour chaque couche du mur, relever son épaisseur en mètres et sa conductivité dans le DT7. Ajouter les résistances d’échange aux deux faces de la paroi.

> [!INDICATION]
> Pour comparer les deux dispositions, examiner l’effet de la permutation du béton et de l’isolant dans l’expression du total.

#### Solution

**Rappel de cours.** Une couche plane d’épaisseur $e$ et de conductivité $\lambda$ apporte une résistance surfacique $e/\lambda$. Le même flux traverse successivement les couches d’une paroi plane en régime permanent, d’où l’addition de leurs résistances. Le DT7 indique $0{,}17\,\mathrm{m^2{\cdot}K/W}$ pour la somme des résistances superficielles de la paroi verticale.

$$
R_t=R_{si}+R_{se}+\frac{e_{\text{béton}}}{\lambda_{\text{béton}}}+\frac{e_{\mathrm{isolant}}}{\lambda_{\mathrm{isolant}}}
$$

$$
R_t=\left(0{,}17+\frac{0{,}180}{1{,}750}+\frac{0{,}160}{0{,}032}\right)\,\mathrm{m^2{\cdot}K/W}
$$

$$
\boxed{R_t\approx 5{,}27\,\mathrm{m^2{\cdot}K/W}}
$$

L’isolant apporte à lui seul $5{,}00\,\mathrm{m^2{\cdot}K/W}$. Déplacer l’isolant de l’intérieur vers l’extérieur conserve les deux termes de couche et les termes d’échange. **Les deux résistances sont identiques pour la paroi courante.** La couche d’acier de 5 mm du tableau DT7 n’entre pas dans ce calcul : son terme $e/\lambda$ vaut $0{,}0001\,\mathrm{m^2{\cdot}K/W}$, négligeable, et la question ne vise que le mur et l’isolant. L’effet des jonctions se traite à la Q1.18.

### Q1.17

> [!INDICATION]
> Utiliser la valeur arrondie de résistance imposée par l’énoncé. Former l’écart entre intérieur et extérieur avant de faire la division.

#### Solution

L’écart intérieur-extérieur est de 24 K. On utilise la résistance de $5{,}3\,\mathrm{m^2{\cdot}K/W}$ fournie pour cette question.

$$
\varphi=\frac{T_i-T_e}{R_t}
$$

$$
\varphi=\frac{19-(-5)}{5{,}3}\,\mathrm{W/m^2}
$$

$$
\boxed{\varphi\approx 4{,}5\,\mathrm{W/m^2}}
$$

Le flux va du côté chaud au côté froid, donc de l’intérieur vers l’extérieur. La puissance totale traversant la surface $S$ se calcule par

$$
\Phi=S\varphi
$$

Pour $S=1\,\mathrm{m^2}$, **les deux parois perdent environ 4,5 W dans le modèle étudié**.

> [!PIEGE]
> Le quotient par la résistance surfacique s’exprime en watts par mètre carré. Le produit par la surface donne la puissance en watts. Les deux résultats numériques coïncident ici parce que la surface est d’un mètre carré.

### Q1.18

> [!INDICATION]
> Suivre les bandes chaudes à hauteur des étages sur les exemples d’isolation intérieure. Associer leur position à un élément de la structure.

> [!INDICATION]
> Examiner si ce motif se retrouve sur les deux vues d’Australia et repérer où se trouvent les zones claires qui subsistent.

#### Solution

Dans les exemples d’isolation intérieure, les bandes claires horizontales se situent **aux jonctions des planchers avec les murs extérieurs**, près des nez de dalle. Le plancher interrompt localement l’isolation intérieure à sa rencontre avec la façade. Les ouvertures et leurs pourtours présentent aussi des zones chaudes.

Sur les vues d’Australia, les zones chaudes apparaissent surtout **au droit des ouvertures, notamment sur leurs contours**. Les bandes chaudes continues correspondant aux étages sont bien moins visibles. En passant à l’extérieur, l’isolant peut envelopper les nez de dalle et maintenir une couche continue devant les jonctions. Cette continuité **réduit les ponts thermiques plancher-façade**.

> [!METHODE]
> Sur une thermographie de façade, chercher des motifs chauds liés à la géométrie du bâtiment. Interpréter chaque image avec sa propre échelle de températures. Une comparaison quantitative des deux bâtiments demanderait des conditions de mesure comparables.

### Q1.19

> [!INDICATION]
> Identifier le mode de transfert qui permet à l’énergie du Soleil d’arriver à la façade. Relier les perforations de la tôle au besoin d’éclairage naturel.

#### Solution

Les trois modes de transmission de chaleur sont

- **la conduction**, par transfert à travers un matériau, par exemple le béton de la façade
- **la convection**, par échange thermique avec un fluide en mouvement, par exemple l’air au contact de la façade
- **le rayonnement**, par ondes électromagnétiques, par exemple le rayonnement solaire.

La tôle perforée fait écran à une partie du **rayonnement solaire incident**. Elle diminue l’échauffement de la façade et les apports solaires dans les locaux, tout en laissant passer une partie de la lumière du jour. Ce rôle de protection solaire justifie sa pose devant les façades qui reçoivent directement le soleil.

### Q1.20

> [!INDICATION]
> Placer d’abord l’action verticale au point imposé par l’énoncé. Pour chercher la direction de l’autre action, isoler le tirant entre ses deux articulations et faire le bilan de ses forces.

#### Solution

Sur le DR5, tracer depuis C la flèche $\vec F_C$ **verticale vers le bas**. À l’échelle de 500 N par centimètre, la force de 2 400 N se représente par une flèche de **4,8 cm**.

Le tirant est articulé en A et B, et son poids est négligé. Les deux actions de liaison qui s’exercent sur lui sont opposées et leurs supports se confondent. On peut le vérifier en écrivant l’équilibre des moments autour d’une des articulations. La droite support de l’action du tirant sur l’attache en B est donc **la droite reliant A et B**, à tracer sur le dessin de l’attache.

### Q1.21

> [!INDICATION]
> Chercher le point où se croisent les supports des deux forces déjà dirigées. Utiliser l’équilibre des moments pour en déduire la droite support de la troisième force.

> [!INDICATION]
> À partir de la flèche connue dans la zone des forces, fermer un triangle avec des côtés parallèles aux deux supports trouvés. Mesurer le côté qui représente l’action du tirant en B et tenir compte de la symétrie du module.

#### Solution

On isole l’attache inférieure soumise aux actions en C, B et D. On appelle $I$ le croisement de la verticale de C et de la droite $(AB)$. Les deux forces portées par ces droites ont un moment nul en $I$. Pour que l’équilibre des moments soit réalisé, la force en D doit aussi passer par $I$. Son support est **$(DI)$**, presque horizontal sur le DR5.

L’équilibre des forces impose

$$
\vec F_C+\vec F_B+\vec F_D=\vec 0
$$

Dans la zone de construction du DR5, nommer P l’origine et Q l’extrémité de la flèche donnée pour $\vec F_C$. Depuis Q, tracer une parallèle à $(AB)$. Depuis P, tracer une parallèle à $(DI)$. Leur intersection R ferme le triangle.

| Côté orienté du triangle | Action représentée | Sens |
| --- | --- | --- |
| De P vers Q | Poids transmis en C | Vers le bas |
| De Q vers R | Action des tirants en B | Vers le haut et la droite, de B vers A sur l’attache |
| De R vers P | Action du bâtiment en D | Vers la gauche, le long de $(DI)$ |

Le côté QR mesure environ 5,0 cm à l’échelle donnée. La norme de l’action représentée en B est donc **d’environ 2 500 N**. Le côté RP mesure environ 1,5 cm, soit environ 750 N pour la réaction en D. Les deux tirants identiques se partagent l’action en B dans le modèle symétrique.

$$
F_{\mathrm{tirant}}=\frac{\lVert\vec F_B\rVert}{2}
$$

$$
\boxed{F_{\mathrm{tirant}}\approx 1\,250\,\mathrm{N}}
$$

> [!METHODE]
> Sur le dessin du solide, les supports servent à déterminer les moments. Dans le triangle des forces, on reporte leurs directions et on place les vecteurs bout à bout à l’échelle. Leur fermeture traduit une somme vectorielle nulle.

### Q1.22

> [!INDICATION]
> Prendre l’effort fixé pour cette vérification. Exprimer la contrainte à partir de l’effort axial et de la section. Dans le DT9, repérer la propriété qui fixe la limite du domaine élastique.

#### Solution

En traction simple, la contrainte normale moyenne est l’effort axial rapporté à la section du tirant. L’énoncé fixe un effort majoré de 1 600 N par tirant pour la vérification.

$$
\sigma=\frac{F_{\mathrm{tirant}}}{S}
$$

$$
\sigma=\frac{1\,600}{3\,200}\,\mathrm{N/mm^2}
$$

Un newton par millimètre carré correspond à un mégapascal.

$$
\boxed{\sigma=0{,}50\,\mathrm{MPa}}
$$

La limite élastique de l’acier S-275-JR vaut 275 MPa. La contrainte de traction calculée est largement inférieure à cette valeur. **Le matériau convient pour la sollicitation étudiée.**

> [!METHODE]
> Le module d’élasticité relie la contrainte à la déformation dans le domaine élastique. La limite élastique est la valeur de référence pour vérifier que la contrainte calculée reste dans ce domaine.

### Q1.23

> [!INDICATION]
> Associer chacun des dispositifs à un besoin énergétique saisonnier. Revenir ensuite aux deux branches du bilan BBC dans le DT2.

#### Solution

En hiver, l’isolant extérieur freine les pertes de chaleur à travers la paroi et réduit les ponts thermiques aux jonctions. Le chauffage doit donc compenser des pertes plus faibles. En été, la double peau intercepte une partie du rayonnement solaire et réduit le besoin de rafraîchissement. Ces dispositifs contribuent ensemble au poste « limitation de la consommation énergétique » du DT2, dont la cible est de 45 kWh d’énergie primaire par m² et par an.

Le DT2 prévoit en plus un apport photovoltaïque de 10 kWh d’énergie primaire par m² et par an.

$$
e_{\mathrm{net,cible}}=(45-10)\,\mathrm{kWh_{ep}/(m^2{\cdot}an)}
$$

$$
\boxed{e_{\mathrm{net,cible}}=35\,\mathrm{kWh_{ep}/(m^2{\cdot}an)}}
$$

Ce calcul traduit le bilan visé par la conception. L’isolation et la protection solaire agissent sur le terme de consommation.

## PARTIE 2 – Produire de l’énergie

La chaîne étudiée convertit le rayonnement en électricité continue dans les panneaux, adapte le niveau de tension par un convertisseur DC-DC et fournit une sortie alternative par un convertisseur DC-AC.

### Problématique 1 – Comment s’effectue la conversion d’énergie solaire-électrique ?

### Q2.1

> [!INDICATION]
> Relever la production électrique mesurée en août dans le DT11 et situer cette énergie à la sortie de la chaîne de conversion.

> [!INDICATION]
> Écrire le rendement global des trois étages. Remonter de l’énergie produite pendant le mois à l’énergie reçue, puis passer à une journée moyenne.

#### Solution

**Rappel de cours.** Le rendement d’un convertisseur est le rapport de l’énergie utile en sortie à l’énergie reçue en entrée. En cascade, la sortie de chaque étage est l’entrée du suivant, ce qui donne le produit des rendements.

$$
\eta_{\mathrm{glob}}=\eta_1\eta_2\eta_3
$$

$$
\eta_{\mathrm{glob}}=0{,}15\times0{,}90\times0{,}96
$$

$$
\eta_{\mathrm{glob}}=0{,}1296
$$

Le mois d’août 2012 a une production électrique réelle de 7 200 kWh. Dans le modèle des rendements donnés,

$$
E_{\text{élec, août}}=\eta_{\mathrm{glob}}E_{\text{solaire, août}}
$$

On divise donc la production électrique par le rendement global, puis par 31 jours.

$$
E_{\mathrm{solaire,j}}=\frac{E_{\text{élec, août}}}{31\,\eta_{\mathrm{glob}}}
$$

$$
E_{\mathrm{solaire,j}}=\frac{7\,200}{31\times0{,}1296}\,\mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{solaire,j}}\approx 1{,}79\times10^3\,\mathrm{kWh/j}}
$$

Il s’agit de **l’énergie solaire reçue en moyenne par jour par l’ensemble des panneaux en août 2012**, déduite de la mesure mensuelle.

### Q2.2

> [!INDICATION]
> Relever le nombre de panneaux donné pour la centrale dans la partie 2. Appliquer la règle d’addition des puissances crêtes des modules.

#### Solution

Le watt-crête caractérise la puissance électrique nominale du panneau dans des conditions de référence. Pour 216 panneaux de 240 Wc chacun,

$$
P_{\mathrm{c,tot}}=N P_{\mathrm{c,panneau}}
$$

$$
P_{\mathrm{c,tot}}=51\,840\,\mathrm{Wc}
$$

$$
\boxed{P_{\mathrm{c,tot}}=51{,}84\,\mathrm{kWc}}
$$

> [!PIEGE]
> Les watts-crête décrivent la puissance installée. Les kWh du DT11 mesurent l’énergie fournie pendant une période donnée.

### Q2.3

> [!INDICATION]
> Dans le DT12, sélectionner les deux dimensions qui décrivent la face d’un panneau. Les convertir avant de calculer l’aire.

#### Solution

La face du panneau est un rectangle de longueur 1,640 m et de largeur 0,990 m. La troisième dimension est l’épaisseur. La surface d’un module vaut

$$
S_{\mathrm{panneau}}=L\,l
$$

$$
S_{\mathrm{panneau}}=1{,}640\times0{,}990\,\mathrm{m^2}
$$

$$
\boxed{S_{\mathrm{panneau}}=1{,}6236\,\mathrm{m^2}}
$$

On garde la valeur avant arrondi pour calculer la surface totale des 216 modules.

$$
S_{\mathrm{tot}}=N S_{\mathrm{panneau}}
$$

$$
S_{\mathrm{tot}}=350{,}6976\,\mathrm{m^2}
$$

$$
\boxed{S_{\mathrm{tot}}\approx 351\,\mathrm{m^2}}
$$

### Q2.4

> [!INDICATION]
> Sur le premier tracé du DT13, repérer la ligne qui marque l’amplitude positive une fois le régime permanent atteint.

> [!INDICATION]
> Pour vérifier l’ordre de grandeur avec la valeur efficace, rappeler la relation entre valeur efficace et amplitude dans le cas d’une sinusoïde.

#### Solution

Après le transitoire, la ligne horizontale marquée sur le premier graphe du DT13 indique le sommet des alternances positives de la tension du convertisseur DC-AC.

$$
\boxed{U_{\max}\approx 325\,\mathrm{V}}
$$

Une **sinusoïde** de 230 V efficaces aurait pour crête

$$
U_{\max,\mathrm{sin}}=\sqrt{2}\,U_{\mathrm{eff}}
$$

$$
U_{\max,\mathrm{sin}}\approx 325{,}3\,\mathrm{V}
$$

Le repère de 325 V du DT13 confirme cette valeur, à la précision d’une lecture graphique, la tension simulée étant à commutations et non sinusoïdale.

### Q2.5

> [!INDICATION]
> Sur les deux tracés du convertisseur DC-DC, comparer les niveaux atteints après le démarrage. Examiner ensuite si la tension venant des panneaux change de signe.

#### Solution

Le DT13 montre une tension d’entrée d’environ **280 V** et une tension de sortie d’environ **325 V** en régime permanent. Le niveau de sortie est plus élevé que le niveau d’entrée. Le convertisseur DC-DC fonctionne en **élévateur de tension**.

La tension d’entrée du convertisseur est celle délivrée par les panneaux. Elle reste positive autour de son niveau moyen, avec une faible ondulation. Les panneaux délivrent ainsi **une tension continue**, que le convertisseur adapte avant la conversion en alternatif.

### Problématique 2 – La production photovoltaïque du bâtiment permet-elle de rentrer dans la cible de production de 10 kWh ep/m²/an ?

### Q2.6

> [!INDICATION]
> Choisir une seule ligne du tableau DT11 pour représenter l’année observée. Additionner toutes les colonnes de janvier à décembre.

#### Solution

Chaque case de la ligne « Production réelle » donne l’énergie électrique produite pendant le mois. En groupant ces valeurs par trimestre, on peut vérifier la somme.

| Période | Production réelle |
| --- | --- |
| Janvier à mars | 7 900 kWh |
| Avril à juin | 14 700 kWh |
| Juillet à septembre | 17 800 kWh |
| Octobre à décembre | 4 800 kWh |

$$
E_{\text{élec, 2012}}=(7\,900+14\,700+17\,800+4\,800)\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{élec, 2012}}=45\,200\,\mathrm{kWh}}
$$

### Q2.7

> [!INDICATION]
> Appliquer la correspondance donnée entre 1 kWh électrique renouvelable et l’énergie primaire. Identifier ensuite le dénominateur qui permet une comparaison par mètre carré de bâtiment.

#### Solution

Les 45 200 kWh électriques produits en 2012 sont convertis en leur équivalent d’énergie primaire avec le coefficient de l’énoncé.

$$
E_{\mathrm{ep}}=2{,}58\,E_{\text{élec, 2012}}
$$

$$
\boxed{E_{\mathrm{ep}}=116\,616\,\mathrm{kWh_{ep}}}
$$

La cible se rapporte à un mètre carré de bâtiment sur un an. La surface de référence est donc de $10\,000\,\mathrm{m^2}$ et la période est l’année 2012.

$$
e_{\mathrm{ep}}=\frac{E_{\mathrm{ep}}}{S_{\text{bâtiment}}}
$$

$$
e_{\mathrm{ep}}=11{,}6616\,\mathrm{kWh_{ep}/(m^2{\cdot}an)}
$$

**La production est d’environ 11,7 kWh d’énergie primaire par m² et par an. Elle dépasse la cible de 10.**

> [!PIEGE]
> Pour comparer les résultats, reprendre l’unité complète de la cible. La surface des panneaux sert à décrire l’installation. La surface du bâtiment sert ici à normaliser son bilan énergétique.

### Problématique 3 – Comment l’impact environnemental de la production réelle photovoltaïque est-il minimisé ?

### Q2.8

> [!INDICATION]
> Associer le facteur en kg/kWh à l’énergie électrique réellement produite pendant la période demandée. Vérifier l’unité qui reste après multiplication.

#### Solution

La production électrique réelle en août est 7 200 kWh. Pour chaque kilowattheure remplacé, le facteur donné représente 0,089 kg de CO₂ évité.

$$
m_{\mathrm{CO_2}}=k_{\mathrm{CO_2}}E_{\text{élec, août}}
$$

$$
m_{\mathrm{CO_2}}=0{,}089\times 7\,200\,\mathrm{kg}
$$

Le résultat avant arrondi vaut 640,8 kg. **Environ $6{,}4\times10^2\,\mathrm{kg}$ de CO₂ sont évités en août 2012.**

### Q2.9

> [!INDICATION]
> Reprendre l’énergie électrique du même mois avec le facteur de cette question. Lire attentivement l’unité de masse portée par le facteur.

#### Solution

Le facteur vaut 0,0034 g de matières hautement radioactives à longue durée de vie par kilowattheure électrique. La masse évitée vaut

$$
m_{\mathrm{rad}}=k_{\mathrm{rad}}E_{\text{élec, août}}
$$

$$
m_{\mathrm{rad}}=0{,}0034\times 7\,200\,\mathrm{g}
$$

Le produit vaut 24,48 g. **Environ 24 g de ces matières sont évités en août 2012.**

### Q2.10

> [!INDICATION]
> Relier les deux masses évitées à l’électricité de réseau remplacée par l’électricité photovoltaïque. Préciser à quelle période correspondent les résultats.

#### Solution

La production photovoltaïque locale couvre une partie de la production électrique qu’aurait fournie le réseau. Les facteurs de l’énoncé traduisent le bénéfice de cette substitution en deux grandeurs. Pour août 2012, elle correspond à **environ 640 kg de CO₂** et **24 g de matières hautement radioactives à longue durée de vie** évités.

## Bilan

- Pour une chaîne d’information, identifier la grandeur détectée, la nature du signal, le besoin de codage et l’action déclenchée. On peut vérifier une commande en examinant séparément l’autorisation du chauffage, la comparaison à la consigne et le cas d’égalité.
- Pour un mur, calculer la résistance des couches en partie courante, puis chercher où la géométrie interrompt l’isolant. La thermographie aide à localiser ces pertes. Pour une pièce en équilibre sous trois forces, rechercher leurs supports avant de construire le triangle à l’échelle.
- Pour un bilan photovoltaïque, poser les conversions dans l’ordre des énergies. Le rendement relie le rayonnement reçu à l’énergie électrique produite. Le coefficient d’énergie primaire sert à vérifier la cible du bâtiment. Les facteurs d’impact s’appliquent à la production électrique réelle du mois demandé.
