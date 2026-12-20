# Bac technologique STI2D — Corrigé — sti 2d polynesie remplacement 2017 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2017/bac-technologique/bac-technologique_sti2d_corrige-sti-2d-polynesie-remplacement-2017_2017/guide.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (4 heures, coefficient 8, calculatrice autorisée) étudie la performance énergétique du bâtiment tertiaire Australia. Elle compte 33 questions réparties en deux parties indépendantes.

- **Partie 1, 3 heures.** Le label BBC et le suivi des consommations introduisent le réseau, les capteurs et la commande du chauffage. Les dernières questions portent sur l’isolation, la double peau et l’équilibre mécanique de son attache.
- **Partie 2, 1 heure.** Il faut suivre l’énergie à travers la chaîne photovoltaïque, calculer une production annuelle et interpréter les indicateurs environnementaux.

Les questions de lecture, le codage d’une mesure et les premiers calculs photovoltaïques s’abordent directement à partir des documents. Prévoyez du temps pour reporter les résultats sur les DR1 à DR5, notamment pour le chronogramme et le tracé à l’échelle du triangle des forces.

## Partie 1 — Limiter les dépenses énergétiques

Les données suivent trois étapes. On acquiert les grandeurs physiques, on les traite, puis on commande les équipements. La surveillance du chauffage complète l’action de l’enveloppe, dont on étudie les propriétés thermiques et le dispositif de protection solaire.

### Q1.1

> [!INDICATION]
> Remontez à l’exigence principale du DT2. Quels sont les deux leviers qui modifient le bilan énergétique net ?

#### Solution

Pour obtenir le label BBC, Australia **limite sa consommation d’énergie** et **produit localement de l’électricité grâce aux panneaux photovoltaïques**. Le DT2 fixe une consommation de $45\ \mathrm{kWh_{ep}/(m^2\cdot an)}$ avant déduction d’une production photovoltaïque équivalente à $10\ \mathrm{kWh_{ep}/(m^2\cdot an)}$. La cible nette est donc de $35\ \mathrm{kWh_{ep}/(m^2\cdot an)}$.

> [!METHODE]
> Un bilan net s’obtient en retranchant une production d’une consommation après avoir exprimé les deux grandeurs dans la même unité et pour la même surface. Ici, la comparaison porte sur l’énergie primaire par mètre carré et par an.

### Q1.2

> [!INDICATION]
> Dans le DT3, séparez l’objectif de la supervision des objets qui fournissent les mesures.

#### Solution

La supervision **mesure et évalue la performance énergétique et technique** d’Australia en suivant les consommations, le confort, les facteurs d’influence et l’efficacité des équipements. Elle repose notamment sur des **capteurs** (température, humidité) et des **compteurs** (électricité, gaz ou eau).

> [!METHODE]
> Un compteur cumule une grandeur sur une durée, par exemple l’énergie électrique en kWh. Un capteur de température renseigne sur l’état du bâtiment au moment de la mesure. Le suivi simultané des consommations et du confort donne un contexte aux variations relevées.

### Q1.3

> [!INDICATION]
> Imaginez la comparaison de deux périodes de consommation. Quelle propriété des données archivées rend cette comparaison possible ?

#### Solution

L’archivage **centralise les mesures et en conserve l’historique**. Leur restitution permet de comparer les consommations dans le temps, de repérer des écarts et de choisir des actions qui réduisent les dépenses énergétiques.

> [!METHODE]
> Une série datée permet de comparer deux journées en tenant compte de leur contexte, par exemple la météo ou l’occupation. Elle permet aussi de vérifier l’effet d’un réglage en comparant les périodes avant et après son changement.

### Q1.4

> [!INDICATION]
> Repérez les trois plus grandes ordonnées sur le relevé et associez chacune à la catégorie située dessous.

#### Solution

Les trois usages les plus consommateurs du relevé d’énergie finale du DT3 sont le **chauffage RT**, nettement en tête (environ 500 000 kWh), puis la **bureautique** et l’**éclairage RT**. Ces deux derniers paliers sont voisins (environ 230 000 à 240 000 kWh) : leur ordre ne se lit pas sur le graphique.

> [!METHODE]
> L’ordonnée se lit au niveau du palier de chaque usage. Le chauffage RT domine nettement. La bureautique et l’éclairage RT ont des paliers voisins : leur ordre ne se lit pas, mais ils figurent tous deux dans le trio.

### Q1.5

> [!INDICATION]
> Comparez la matière nécessaire aux deux réseaux et suivez l’effet du nombre de composants sur la chaleur dégagée.

#### Solution

Le remplacement d’une grande partie des câbles par des anneaux optiques **économise environ 90 % du cuivre habituellement déployé**, selon le DT4. La diminution du nombre de composants réduit le dégagement de chaleur dans les locaux techniques et **diminue les besoins de refroidissement et la consommation électrique**.

> [!PIEGE]
> Les chiffres du dossier de presse décrivent l’architecture EcoFlex’IT dans son ensemble. Les valeurs du DR1 comparent des grandeurs précises, par exemple la longueur de câble cuivre à quatre paires ou la puissance par port. Chaque pourcentage doit rester associé à la grandeur dont il provient.

### Q1.6

> [!INDICATION]
> Parcourez le DR1 ligne par ligne. Traduisez chaque baisse chiffrée en conséquence concrète pour le bâtiment ou pour le réseau.

#### Solution

| Caractéristique du DR1 | Câblage traditionnel | EcoFlex’IT | Avantage |
|---|---:|---:|---|
| Masse des câbles | 13,22 t | 0,94 t | **Charge réduite sur les supports de câbles**, dont le dimensionnement peut être allégé. |
| Longueur de câble cuivre quatre paires | 242,67 km | 10,20 km | **Moindre quantité de cuivre** à déployer. |
| Durée de déploiement | 614 jours | 157 jours | **Installation plus rapide**, ce qui raccourcit le délai de déploiement du réseau. |
| Puissance électrique par port commuté | 14,38 W | 9,94 W | **Économie d’énergie** à durée de fonctionnement égale. |
| Locaux techniques d’étage | 11 | 0 | **Gain de surface utile** par suppression de ces locaux. |

> [!METHODE]
> Pour justifier un gain, reliez la grandeur à son usage. Les watts mesurent une puissance. À durée de fonctionnement et à usage égaux, la réduction de cette puissance entraîne une baisse de l’énergie consommée.

### Q1.7

> [!INDICATION]
> Le nombre placé après la barre oblique donne la longueur du préfixe réseau. Construisez le masque en binaire.

> [!INDICATION]
> Appliquez le ET logique bit à bit. Repérez ensuite les octets de l’adresse d’origine qui forment la partie hôte.

#### Solution

Le préfixe /16 place les 16 premiers bits dans la partie réseau. On applique un ET logique entre l’adresse IPv4 de l’automate et le masque de sous-réseau.

| Donnée du DR2 | Octet 1 | Octet 2 | Octet 3 | Octet 4 |
|---|---|---|---|---|
| Adresse IP en binaire | 10101100 | 00010100 | 00011001 | 00101101 |
| Masque en binaire | 11111111 | 11111111 | 00000000 | 00000000 |
| Adresse réseau en binaire | 10101100 | 00010100 | 00000000 | 00000000 |
| Adresse réseau en décimal | 172 | 20 | 0 | 0 |

L’**adresse réseau est 172.20.0.0/16**. Les deux derniers octets donnent l’**identifiant d’hôte 25.45** de l’automate auquel est relié le capteur.

> [!METHODE]
> Dans un masque, un bit à 1 laisse passer le bit correspondant de l’adresse lors du ET logique. Un bit à 0 le force à 0. Le masque est donc 255.255.0.0 en décimal. Pour retrouver l’identifiant d’hôte, lisez les 16 bits de l’adresse d’origine situés après le préfixe.

### Q1.8

> [!INDICATION]
> Quel changement du côté de la fenêtre doit déclencher l’action de la gestion technique ?

#### Solution

Le capteur détecte **l’état de la fenêtre, ouverte ou fermée**.

### Q1.9

> [!INDICATION]
> Comptez les états à distinguer et comparez ce nombre avec les types de signaux proposés.

#### Solution

Un **capteur tout ou rien (TOR)** convient, puisque deux niveaux de sortie suffisent à distinguer les deux états de la fenêtre.

> [!PIEGE]
> L’information utile porte sur un état logique. Un capteur qui donnerait l’angle d’ouverture serait pertinent si cet angle était utilisé par la commande.

### Q1.10

> [!INDICATION]
> Comparez deux températures proches. Quelle propriété de la grandeur mesurée doit avoir son image électrique ?

#### Solution

La température est une grandeur qui peut varier continûment. Le capteur analogique du DT5 la représente par **une tension proportionnelle à la température**, comprise entre 0 et 5 V sur sa plage de mesure.

### Q1.11

> [!INDICATION]
> Suivez le signal entre la sortie du capteur et l’entrée du microcontrôleur. Examinez la forme d’information que chacun utilise.

#### Solution

Le capteur fournit une information analogique, qui varie continûment avec la température, alors que le microcontrôleur ne traite que des valeurs binaires. Le convertisseur analogique-numérique **associe une valeur codée en binaire à la tension délivrée par le capteur** : le microcontrôleur peut ainsi traiter la mesure et la comparer à la consigne.

> [!METHODE]
> Un convertisseur analogique-numérique discrétise la tension mesurée puis code l’intervalle obtenu sur un nombre fini de bits. Plus il existe de codes sur une même plage de tension, plus on peut distinguer des variations fines.

### Q1.12

> [!INDICATION]
> Comptez les valeurs séparées par un pas de 1 °C en tenant compte des deux bornes.

> [!INDICATION]
> Cherchez la plus petite puissance de deux qui permette d’attribuer un code distinct à chaque valeur.

#### Solution

De 0 à 50 °C inclus, avec un pas de 1 °C, il faut distinguer **51 valeurs**. Un code de cinq bits offre $2^5$ possibilités, soit 32, tandis qu’un code de six bits en offre $2^6$, soit 64. La largeur minimale est donc de **6 bits**.

> [!METHODE]
> Avec un pas fixé, l’écart entre les bornes donne le nombre d’intervalles. Ajoutez une unité à ce nombre pour compter les valeurs lorsque les deux extrémités doivent être codées.

### Q1.13

> [!INDICATION]
> Repérez quel test peut interdire la chauffe indépendamment de la température.

> [!INDICATION]
> Le second test compare la mesure à la consigne. Complétez les affectations des branches « oui » et « non » de l’organigramme.

#### Solution

Dans l’organigramme du DR3, on teste d’abord la fermeture de l’ouvrant puis, si l’ouvrant est fermé, le besoin de chauffage. On complète les branches ainsi : losange 1 `power = 1`, losange 2 `T_int < T_des`, rectangle de gauche (sortie « oui » du second test) `heat input = 1`, rectangle de droite (sorties « non » des deux tests) `heat input = 0`.

~~~text
Début
Si power = 1 alors
    Si T_int < T_des alors
        heat input ← 1
    Sinon
        heat input ← 0
    Fin si
Sinon
    heat input ← 0
Fin si
Fin
~~~

**Le chauffage est activé lorsque la fenêtre est fermée et que la température intérieure est strictement inférieure à la consigne.** Le DR3 envoie l’égalité vers la branche d’arrêt. Dans le DT6, la transition commandée par la température pour quitter l’état de chauffe est étiquetée par une inégalité stricte dans l’autre sens.

> [!PIEGE]
> Le DR3 statue à chaque évaluation du test. À température égale à la consigne, la branche « non » coupe le chauffage. Dans le diagramme d’états du DT6, les deux transitions liées à la température sont strictes. Si la fenêtre est déjà fermée et que la température est exactement égale à la consigne, aucune de ces deux transitions ne se déclenche et l’état peut se maintenir.

### Q1.14

> [!INDICATION]
> Repérez le passage des oscillations près de la consigne à une baisse durable de la température intérieure.

> [!INDICATION]
> Alignez cet événement avec le front du signal du capteur sur l’autre graphique, puis utilisez la convention de DT6.

#### Solution

La température intérieure oscille autour de la consigne de 19 °C puis commence à chuter au moment où le signal du capteur passe de 1 à 0. Sur le DR4, l’arrêt du chauffage se situe **vers 15 min**.

| Intervalle du chronogramme | Niveau du capteur | Information à inscrire |
|---|---:|---|
| Avant le front descendant, de 0 à environ 15 min | 1 | **Fenêtre fermée** |
| Après le front descendant, jusqu’à la fin du tracé à 60 min | 0 | **Fenêtre ouverte** |

> [!METHODE]
> La température intérieure répond progressivement à la coupure à cause de l’inertie thermique de la pièce. Le chronogramme fournit l’instant de commutation. Le minimum de la température intérieure survient plus tard.

### Q1.15

> [!INDICATION]
> Reliez la détection de l’ouverture aux ordres transmis aux équipements et à l’intérêt énergétique de cette commande.

#### Solution

Le capteur signale immédiatement l’ouverture de la fenêtre à la gestion technique du bâtiment. **L’ouverture provoque la coupure du chauffage dans l’algorithme étudié, ainsi que celle de la climatisation et de la ventilation selon le fonctionnement décrit dans l’énoncé.** Cela évite de dépenser de l’énergie pour conditionner une pièce alors qu’elle échange directement de l’air avec l’extérieur.

### Q1.16

> [!INDICATION]
> Calculez la résistance de chaque couche avec son épaisseur et sa conductivité. Ajoutez les résistances de surface.

> [!INDICATION]
> Pour comparer les deux dispositions, examinez l’effet de la permutation de deux couches sur la somme.

#### Solution

La résistance thermique surfacique totale est la somme des résistances superficielles et des résistances des couches traversées. Le DT7 néglige la lame d’air.

$$
R_t = R_{si} + R_{se} + \sum_j \frac{e_j}{\lambda_j}
$$

$$
R_t = 0{,}13+0{,}04+\frac{0{,}160}{0{,}032}+\frac{0{,}180}{1{,}750}+\frac{0{,}005}{50}
$$

$$
\boxed{R_t \simeq 5{,}273\ \mathrm{m^2\cdot K/W}}
$$

Les mêmes termes s’ajoutent quel que soit l’ordre des couches. **Pour une portion courante de mur, la résistance surfacique calculée est la même en isolation intérieure et extérieure.**

> [!METHODE]
> Une conductivité faible donne, à épaisseur égale, une résistance plus grande. L’isolant apporte ici à lui seul 5,00 m²·K/W. L’intérêt supplémentaire d’une isolation extérieure apparaît au niveau des jonctions, où le modèle de couches planes ne représente plus la géométrie locale.

### Q1.17

> [!INDICATION]
> Relevez la résistance prescrite pour la suite. Écrivez l’écart de température en gardant le signe de la température extérieure.

> [!INDICATION]
> Identifiez l’unité de la grandeur obtenue avant de passer à la puissance traversant toute la surface.

#### Solution

On prend la résistance de $5{,}3\ \mathrm{m^2\cdot K/W}$ prescrite pour la suite de l’étude. Le flux surfacique est dirigé de l’intérieur vers l’extérieur.

$$
\varphi = \frac{T_i-T_e}{R_t}
$$

$$
\varphi = \frac{19-(-5)}{5{,}3}\ \mathrm{W/m^2}
$$

$$
\boxed{\varphi \simeq 4{,}53\ \mathrm{W/m^2}}
$$

La puissance thermique traversant une surface $S$ s’obtient par $\Phi=\varphi S$. Pour **1 m², elle vaut environ 4,53 W**. Avec la résistance non arrondie de Q1.16, on obtient environ **4,55 W/m²**.

> [!PIEGE]
> Une température extérieure de −5 °C donne un écart intérieur–extérieur de 24 K. La division par la résistance surfacique donne une puissance par mètre carré. Sur 1 m², la valeur numérique de la puissance totale coïncide avec celle du flux surfacique, avec deux unités différentes.

### Q1.18

> [!INDICATION]
> Repérez les jonctions où un élément structurel peut traverser le plan de l’isolant intérieur.

> [!INDICATION]
> Sur les clichés, comparez les motifs au niveau de ces jonctions en vous reportant à l’échelle propre à chaque vue.

#### Solution

Avec une isolation intérieure, les jonctions entre la façade et les **planchers ou les voiles de refend** interrompent l’isolant. Sur les thermogrammes pris de l’extérieur, ces liaisons apparaissent comme des bandes plus chaudes. Chez Australia, ces bandes sont beaucoup moins marquées. **L’isolation extérieure enveloppe la façade et maintient la continuité de l’isolant au droit des jonctions**, ce qui réduit les ponts thermiques. Les échelles des clichés permettent une comparaison qualitative des motifs.

> [!METHODE]
> Comparez la position des zones chaudes au sein de chaque cliché. Deux teintes identiques sur des clichés étalonnés différemment peuvent représenter des températures distinctes. Les thermogrammes illustrent l’effet des jonctions sans fournir ici un bilan chiffré des déperditions.

### Q1.19

> [!INDICATION]
> Associez chaque mode de transfert à son mécanisme. Demandez-vous comment l’énergie solaire arrive jusqu’à la façade.

#### Solution

- **Conduction** : transfert de chaleur à travers un matériau ou entre des corps en contact, sans déplacement macroscopique de matière.
- **Convection** : transfert de chaleur lié au mouvement d’un fluide, par exemple l’air au contact d’une paroi.
- **Rayonnement** : transfert d’énergie par ondes électromagnétiques, possible à travers le vide.

La tôle perforée de la double peau fait office de **brise-soleil** et réduit l’échauffement dû au **rayonnement solaire**. Le dispositif est installé sur les façades les plus ensoleillées, **Est et Sud** dans le dossier, où la protection limite le plus les apports solaires directs.

> [!METHODE]
> Le brise-soleil intercepte une partie du rayonnement direct avant qu’il atteigne la façade. Le choix d’une tôle perforée laisse passer une partie de la lumière naturelle, ce qui répond aussi à un besoin de confort visuel.

### Q1.20

> [!INDICATION]
> Utilisez le point d’application, le sens de la pesanteur et l’échelle du DR5 pour préparer le vecteur.

> [!INDICATION]
> Isolez le tirant et comptez les actions mécaniques en négligeant son poids.

#### Solution

Sur le DR5, tracer depuis **C une flèche verticale vers le bas**, représentant la résultante des actions de pesanteur de norme 2 400 N. À l’échelle de 500 N par centimètre, la longueur est de **4,8 cm**.

Le tirant isolé reçoit seulement les deux actions aux articulations A et B, son poids étant négligé. À l’équilibre, elles ont la même droite support. **L’action du tirant sur l’attache inférieure en B est portée par la droite (AB).**

> [!METHODE]
> Un solide en équilibre soumis à deux forces a une résultante et un moment résultant nuls. Pour satisfaire ces deux conditions, les forces doivent être de même norme, de sens opposés et sur une droite commune.

### Q1.21

> [!INDICATION]
> Déterminez graphiquement le support de la troisième force en utilisant l’équilibre de l’attache.

> [!INDICATION]
> Translatez les vecteurs sans changer leur direction pour fermer le polygone. Lisez ensuite l’effort à l’échelle puis utilisez la symétrie du montage.

#### Solution

L’attache inférieure est en équilibre sous trois forces non parallèles. Leurs droites supports sont concourantes. Noter $I$ l’intersection de la verticale menée par C et de la droite (AB). La réaction du bâtiment est portée par (DI), horizontale sur le DR5.

Dans la zone de construction, tracer d’abord la force en C. Depuis son extrémité, tracer une parallèle à (AB) jusqu’à l’horizontale menée par l’origine du vecteur en C. Fermer le triangle en revenant à cette origine. À l’échelle du DR5, on lit environ 5,0 cm pour l’action en B et 1,4 cm pour celle en D.

| Action sur l’attache | Direction et sens | Intensité |
|---|---|---:|
| Résultante des poids en C | Verticale, vers le bas | 2 400 N |
| Action des tirants en B | Suivant (AB), vers A | Environ **2 500 N** |
| Réaction du bâtiment en D | Horizontale, vers la gauche | Environ **700 N** |

Par symétrie, les deux tirants se partagent à parts égales l’effort représenté en B.

$$
\boxed{F_{\text{tirant}} \simeq 1\,250\ \mathrm{N}}
$$

> [!METHODE]
> Sur le schéma des pièces, les droites supports se rencontrent en un point. Dans le triangle des forces, on assemble les vecteurs bout à bout. Pour justifier la concurrence, prenez les moments au point d’intersection des deux supports connus. Les deux forces correspondantes y ont un moment nul, donc le support de la troisième passe lui aussi par ce point.

### Q1.22

> [!INDICATION]
> Relevez l’effort donné pour la vérification et la section résistante.

> [!INDICATION]
> Calculez la contrainte moyenne et exprimez-la dans l’unité utilisée pour la limite élastique.

#### Solution

On utilise l’effort de traction majoré de 1 600 N imposé pour cette vérification, sur une section de 3 200 mm².

$$
\sigma = \frac{F}{S}
$$

$$
\sigma = \frac{1\,600}{3\,200}\ \mathrm{N/mm^2}
$$

Comme 1 N/mm² vaut 1 MPa, on obtient

$$
\boxed{\sigma = 0{,}50\ \mathrm{MPa}}
$$

Cette contrainte est inférieure à la limite élastique de **275 MPa** de l’acier S-275-JR. **Le matériau convient pour le critère de traction étudié.**

> [!PIEGE]
> L’effort de 1 600 N est la valeur de dimensionnement fixée pour cette question. Le partage entre les deux tirants a déjà servi à déterminer l’effort individuel en Q1.21. L’effort imposé en Q1.22 s’applique directement à un tirant.

### Q1.23

> [!INDICATION]
> Pour chaque protection, reliez la chaleur qu’elle limite au poste de consommation concerné selon la saison.

#### Solution

**L’isolation extérieure limite les pertes de chaleur et réduit le besoin de chauffage en hiver. La double peau diminue les apports solaires directs et réduit le besoin de climatisation en été.** Les deux dispositifs contribuent ainsi à la cible de $35\ \mathrm{kWh_{ep}/(m^2\cdot an)}$ de consommation nette, après déduction de la production photovoltaïque.

> [!METHODE]
> Reliez d’abord chaque dispositif à un besoin énergétique différent. Pour vérifier numériquement la cible annuelle du bâtiment, il faudrait disposer du bilan des postes de consommation et de la production à déduire.

## Partie 2 — Produire de l’énergie

Dans une chaîne de conversion, chaque rendement est le rapport de l’énergie utile en sortie à l’énergie reçue en entrée. Les données mensuelles du DT11 servent aux bilans d’énergie, tandis que les courbes du DT13 permettent de lire les tensions en régime établi.

### Q2.1

> [!INDICATION]
> Sélectionnez la production réelle d’août et ramenez-la à une journée moyenne.

> [!INDICATION]
> Suivez la chaîne des rendements dans le sens inverse pour retrouver l’énergie solaire reçue.

#### Solution

Le DT11 donne 7 200 kWh d’électricité photovoltaïque produite pendant les 31 jours d’août 2012. L’énergie électrique moyenne par jour est obtenue en divisant la production mensuelle par le nombre de jours $n$.

$$
E_{\text{élec,j}}=\frac{E_{\text{août}}}{n}
$$

$$
E_{\text{élec,j}} \simeq 232{,}26\ \mathrm{kWh/j}
$$

Le rendement total est le produit des rendements des trois étages : panneaux $\eta_1 = 0{,}15$, modulateur DC-DC $\eta_2 = 0{,}90$, modulateur DC-AC $\eta_3 = 0{,}96$.

$$
\eta_{\mathrm{tot}} = \eta_1\eta_2\eta_3
$$

$$
\eta_{\mathrm{tot}} = 0{,}15 \times 0{,}90 \times 0{,}96 = 0{,}1296
$$

$$
E_{\mathrm{sol,j}}=\frac{E_{\text{élec,j}}}{\eta_{\mathrm{tot}}}
$$

$$
\boxed{E_{\mathrm{sol,j}} \simeq 1\,792\ \mathrm{kWh/j}}
$$

Cette valeur représente **l’énergie solaire moyenne reçue par l’ensemble des panneaux lors d’une journée d’août**.

> [!METHODE]
> Le produit des rendements vaut 0,1296. Diviser par ce nombre, inférieur à 1, donne une énergie reçue supérieure à l’énergie électrique livrée. Le DT11 contient un total mensuel. La division par 31 fournit une moyenne journalière, qui ne décrit pas la météo d’une journée précise.

### Q2.2

> [!INDICATION]
> Repérez le nombre de panneaux et la donnée de puissance crête par panneau.

#### Solution

La puissance crête de la centrale est la somme des puissances crêtes de ses 216 panneaux identiques, chacun de 240 Wc.

$$
P_{\text{crête}}=N P_{\mathrm{panneau}}
$$

$$
\boxed{P_{\text{crête}}=216 \times 240\ \mathrm{Wc}=51\,840\ \mathrm{Wc}}
$$

Cela représente **51,84 kWc**.

> [!PIEGE]
> Le watt-crête mesure une puissance nominale dans des conditions de référence. Les kilowattheures de Q2.1 mesurent une énergie produite pendant une durée.

### Q2.3

> [!INDICATION]
> Convertissez les deux dimensions utiles dans la même unité. À quel moment l’arrondi modifie-t-il le moins le résultat final ?

#### Solution

La longueur et la largeur du panneau (DT12) sont de 1,640 m et 0,990 m.

$$
S_{\mathrm{panneau}}=L\ell
$$

$$
S_{\mathrm{panneau}}=1{,}640\times 0{,}990\ \mathrm{m^2}
$$

$$
S_{\mathrm{tot}}=N S_{\mathrm{panneau}}
$$

$$
S_{\mathrm{tot}}=216\times 1{,}6236\ \mathrm{m^2}
$$

**Un panneau a une surface d’environ 1,62 m². Les 216 panneaux totalisent environ 351 m².**

> [!METHODE]
> L’épaisseur du panneau n’intervient pas dans sa surface de face. Conservez 1,6236 m² par panneau jusqu’à la multiplication par 216 pour éviter un écart à l’arrondi final.

### Q2.4

> [!INDICATION]
> Partez de la valeur efficace donnée dans l’énoncé et rappelez comment elle se relie à la valeur maximale d’une tension sinusoïdale. Le premier tracé du DT13 sert ensuite de contrôle en régime établi.

#### Solution

La tension alternative de sortie a une valeur efficace de 230 V. En supposant une grandeur sinusoïdale, sa valeur maximale vaut la valeur efficace multipliée par $\sqrt{2}$.

$$
U_{\max}=\sqrt{2}\,U_{\text{eff}}
$$

$$
U_{\max}=\sqrt{2}\times 230\ \mathrm{V}\simeq 325\ \mathrm{V}
$$

**La tension maximale de sortie est donc d’environ 325 V.** Le tracé du DT13, dont l’enveloppe atteint 325 V en régime établi, confirme ce résultat.

> [!PIEGE]
> La valeur efficace et la valeur de crête décrivent la même tension sous deux angles. Pour une tension sinusoïdale, la crête vaut $\sqrt{2}$ fois la valeur efficace, et non deux fois, ce qui donnerait 460 V. Le tracé du DT13 est commuté (créneaux) : son enveloppe, à 325 V, sert de contrôle.

### Q2.5

> [!INDICATION]
> Comparez les niveaux des deux tracés du DC-DC après le transitoire. Examinez le signe et les variations du signal fourni par les panneaux.

#### Solution

Après le régime transitoire, le DT13 indique environ 280 V à l’entrée du modulateur DC-DC et 325 V à sa sortie. **La tension de sortie est supérieure à celle d’entrée, donc le modulateur est élévateur.** La tension fournie par les panneaux, à son entrée, reste positive et voisine d’une valeur fixe en régime établi. **Le signal délivré est continu.**

> [!METHODE]
> Lisez les niveaux une fois le démarrage passé. L’ondulation du signal d’entrée est faible devant sa valeur moyenne. Cette lecture suffit à identifier une entrée continue et à la comparer au niveau établi en sortie.

### Q2.6

> [!INDICATION]
> Lisez la ligne correspondant aux mesures. Regroupez ses colonnes par trimestre pour contrôler le total.

#### Solution

On additionne les douze valeurs mensuelles de la ligne « Production réelle » du DT11.

$$
E_{2012}=\sum_m E_m
$$

Les sous-totaux trimestriels sont de 7 900, 14 700, 17 800 et 4 800 kWh. **La production photovoltaïque réelle de 2012 est de 45 200 kWh.**

> [!PIEGE]
> Le DT11 donne une ligne mesurée et une ligne estimée. Choisissez la ligne une fois, puis utilisez-la pour les douze mois sans basculer vers l’autre lors du calcul.

### Q2.7

> [!INDICATION]
> Appliquez le facteur d’équivalence à l’énergie annuelle. Déterminez ensuite la surface de référence imposée par la question.

#### Solution

Le coefficient d’équivalence $k$ vaut 2,58 kWh d’énergie primaire par kilowattheure électrique produit. On l’applique à la production annuelle puis on rapporte le résultat aux 10 000 m² du bâtiment.

$$
E_{\mathrm{ep}}=k E_{2012}
$$

$$
\boxed{E_{\mathrm{ep}}=116\,616\ \mathrm{kWh_{ep}}}
$$

$$
e_{\mathrm{ep}}=\frac{E_{\mathrm{ep}}}{S_{\text{bâtiment}}}
$$

$$
\boxed{e_{\mathrm{ep}}\simeq 11{,}66\ \mathrm{kWh_{ep}/(m^2\cdot an)}}
$$

**La cible de 10 kWh d’énergie primaire par mètre carré et par an est dépassée en 2012.**

> [!PIEGE]
> La cible annuelle est rapportée à la surface du bâtiment. La surface de panneaux calculée en Q2.3 décrit le générateur. Elle répond à une autre question physique.

### Q2.8

> [!INDICATION]
> Prenez la production électrique réelle de la période demandée et combinez les unités du facteur d’émission et de l’énergie.

#### Solution

Pour les 7 200 kWh produits en août, on applique le facteur $f_{\mathrm{CO_2}}$ de 0,089 kg par kilowattheure.

$$
m_{\mathrm{CO_2}}=E_{\text{août}}f_{\mathrm{CO_2}}
$$

$$
\boxed{m_{\mathrm{CO_2}}=640{,}8\ \mathrm{kg}}
$$

> [!METHODE]
> Le facteur est défini par kilowattheure électrique produit. Le calcul utilise directement les kWh du relevé photovoltaïque, avant toute conversion en énergie primaire.

### Q2.9

> [!INDICATION]
> Reprenez la même période que pour le CO₂. Regardez en quelle unité le facteur du sujet exprime la masse.

#### Solution

On applique à la production d’août le facteur $f_{\mathrm{rad}}$ de 0,0034 g de matières hautement radioactives à longue durée de vie par kilowattheure.

$$
m_{\mathrm{rad}}=E_{\text{août}}f_{\mathrm{rad}}
$$

$$
\boxed{m_{\mathrm{rad}}=24{,}48\ \mathrm{g}}
$$

> [!METHODE]
> Le produit s’exprime en grammes, car le facteur vaut 0,0034 gramme par kWh. Pour exprimer le résultat en kilogrammes, il faudrait diviser la masse en grammes par mille.

### Q2.10

> [!INDICATION]
> Identifiez ce que représentent les deux résultats précédents et le périmètre dans lequel on peut les interpréter.

#### Solution

Pour l’électricité remplacée et selon les facteurs du sujet, **la production photovoltaïque réduit les émissions de CO₂ et la quantité de matières hautement radioactives à longue durée de vie produites**.

> [!METHODE]
> Chaque indicateur évité dépend d’une quantité d’électricité remplacée et d’un coefficient donné. Une analyse du cycle de vie demanderait en plus des données sur la fabrication des équipements, leur exploitation et leur fin de vie.

## Bilan

Pour réviser, reprenez les questions en vérifiant à chaque fois la grandeur utilisée et l’échelle de temps.

- En supervision, distinguez une mesure de son codage et de l’ordre envoyé à un appareil. Reconstituez le chronogramme en lisant ensemble les courbes de température et le signal logique.
- En thermique, calculez d’abord la résistance de la portion courante du mur puis examinez les jonctions. En statique, refaites le tracé des supports avant de fermer le triangle des forces.
- En photovoltaïque, distinguez la puissance crête, l’énergie électrique mesurée et son équivalent en énergie primaire. Au moment de comparer une intensité énergétique à une cible, vérifiez la surface et la période de référence.
