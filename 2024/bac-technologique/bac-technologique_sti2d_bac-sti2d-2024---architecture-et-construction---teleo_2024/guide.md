# Bac technologique STI2D — Bac STI2D 2024 - Architecture et Construction - Téléo 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d6e8b07ab7d2e3fb1f85406602fb70684a8a1752#diff-9ef551cc2f75797ae0504a075275fb1bdb132e90db8fd39e3899eb0b225dc353) |

## Présentation du sujet

L’épreuve d’Ingénierie, innovation et développement durable dure quatre heures. Elle étudie Téléo, le téléphérique urbain de Toulouse qui relie l’Université Paul Sabatier (UPS) à l’Oncopole en passant par le CHU de Rangueil. La partie commune (12 points, 2 h 30 indicatives) porte sur la mobilité, l’entraînement du câble, l’accessibilité, la vidéoprotection et la ventilation des cabines. La partie spécifique Architecture et Construction (8 points, 1 h 30 indicative) étudie l’éclairage du local vigie, les performances thermiques du garage-atelier et la traverse de toiture.

Compte environ cinq minutes par question dans la partie commune et six dans la partie spécifique, avec davantage de temps pour compléter les documents réponses et pour relire les unités. Les deux parties sont indépendantes et se rédigent sur des copies séparées. Les lectures directes de Q2.1, Q4.5, QA.1 et QC.2 peuvent être traitées rapidement. Pour une question de validation, relie la valeur calculée à l’exigence chiffrée et termine par une conclusion. En cas de blocage, lis une indication, reprends ton calcul, puis vérifie-le dans la solution.

## Partie 1 — Le téléphérique de Toulouse Téléo est-il une solution de mobilité urbaine durable et environnementale ?

Les données nationales donnent les parts des déplacements. Les documents Téléo fournissent ensuite des objectifs de service et un comparatif par passager. Ramène les grandeurs à une unité commune avant de comparer les modes.

### Q1.1

> [!INDICATION]
> Lis d’abord le diagramme de 2019. Pour chacune des deux catégories demandées, soustrais la part de 2008 à celle de 2019.

#### Solution

En 2019, **la voiture** est le mode majoritaire en France métropolitaine avec **63 % des déplacements**. De 2008 à 2019, sa part passe de 65 % à 63 %, soit une baisse de **2 points de pourcentage**. La part des transports en commun passe de 8 % à 9 %, soit une hausse de **1 point de pourcentage** (DT2).

> [!METHODE]
> Une différence entre deux parts en pourcentage s’exprime en points de pourcentage. Le pourcentage de variation relative se calcule en divisant cette différence par la part initiale.

### Q1.2

> [!INDICATION]
> Dans le DT1, trouve le bloc qui fixe le débit et repère l’exigence initiale et la possibilité d’augmentation.

> [!INDICATION]
> Dans le DT3, vérifie ensemble le débit, la capacité d’une cabine, la vitesse et la longueur que chaque configuration permet d’atteindre.

#### Solution

Le DT1 demande **1 500 voyageurs par heure et par sens**, avec la possibilité d’atteindre **2 000 voyageurs par heure et par sens** par ajout de cabines. Le même bloc fixe une vitesse maximale possible de **7,5 m/s** sur les **3 km** de parcours.

La circulation continue permet d’espacer régulièrement les départs et d’augmenter le débit en ajoutant des cabines. Le **tricâble 3S** atteint, d’après le DT3, 4 500 voyageurs par heure et par sens, 35 places par cabine, 7,5 m/s et 3 000 m de longueur de câble. La capacité par cabine est compatible avec les 34 places du projet. Dans le comparatif, seul le 3S présente une longueur de 3 km.

> [!METHODE]
> Le débit par sens dépend du nombre de places par cabine et du nombre de cabines qui passent par heure. Ajouter des cabines à une ligne continue permet de réduire l’intervalle entre deux passages, dans les limites de l’installation.

### Q1.3

> [!INDICATION]
> Calcule le temps en mouvement à partir de la distance en mètres. Ajoute la durée passée à l’arrêt et convertis le total en minutes.

#### Solution

À la vitesse indiquée, le temps de trajet est la durée de déplacement augmentée de l’arrêt au CHU.

$$t_{\text{Téléo}}=\frac{d}{v}+t_{\text{arrêt}}$$

$$t_{\text{Téléo}}=\frac{3\,000\,\mathrm{m}}{7{,}5\,\mathrm{m\,s^{-1}}}+20\,\mathrm{s}$$

On obtient **420 s, soit 7 min**. Le téléphérique fait gagner **7 min en temps normal** (14 min moins 7 min) et **21 min en heure de pointe** (28 min moins 7 min).

> [!METHODE]
> Le modèle de cette question suppose une vitesse de translation constante pendant le mouvement. Dans la partie 2, les graphes incluent les phases d’accélération et de freinage et conduisent à des durées propres à chaque profil.

### Q1.4

> [!INDICATION]
> Relève les deux émissions exprimées dans la même unité au DT4. Place celle de la voiture au numérateur.

#### Solution

Le DT4 donne 300 g de CO₂ par kilomètre et par passager pour la voiture et 10 g pour le téléphérique, à unité identique.

$$\frac{e_{\mathrm{voiture}}}{e_{\text{Téléo}}}=\frac{300}{10}$$

**Le rapport vaut 30**, en accord avec l’annonce de Tisséo au DT5, interprétée sur l’indicateur d’émissions du DT4.

> [!METHODE]
> Les unités se simplifient dans un rapport entre deux intensités d’émission. Pour obtenir les grammes émis par un passager sur un trajet, on multiplie l’intensité par la distance de ce trajet.

### Q1.5

> [!INDICATION]
> Reprends un résultat qui décrit le service au voyageur et un résultat qui mesure l’effet environnemental. Précise les conditions de comparaison.

#### Solution

Téléo dessert **les trois pôles UPS, CHU et Oncopole**. Son tracé de 3 km et son temps de parcours calculé de 7 min en font une alternative à la voiture, surtout aux heures où le réseau routier est saturé. L’installation est électrique et, selon le DT4, **ses émissions de CO₂ par voyageur-kilomètre sont trente fois plus faibles** que celles de la voiture.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

**Rappel de cours.** En chaîne d’énergie, le rendement associe une puissance utile à une puissance absorbée. Pour un arbre de machine, la puissance mécanique est le produit du couple par la vitesse angulaire. Le passage d’une puissance en kW à une énergie en kWh fait intervenir une durée en heures.

### Q2.1

> [!INDICATION]
> Suis le câble tracteur sur le dessin du DT6. Sépare les poulies entraînées par un moteur de celle qui guide le câble.

#### Solution

Le système principal comprend **deux moteurs**, M1 et M2, et **trois poulies** en contact avec le câble tracteur. **Deux poulies peuvent être motrices**, chacune entraînée par son moteur. La troisième dévie le câble et permet d’en contrôler la tension (DT6).

> [!METHODE]
> Une poulie de déviation participe au cheminement du câble. Son déplacement peut régler la tension et favoriser l’adhérence du câble sur les poulies entraînées.

### Q2.2

> [!INDICATION]
> Commence par repérer les ports d’entrée et de sortie du variateur.

> [!INDICATION]
> Localise l’endroit où le moteur convertit l’énergie et demande-toi à quel endroit la rotation a les caractéristiques voulues pour la poulie.

#### Solution

Les quatre cartouches du DR1 se complètent de gauche à droite comme suit.

| Cartouche | Nature du flux | Emplacement |
|---|---|---|
| 1 | Énergie électrique | Entrée du variateur dans les deux systèmes |
| 2 | Énergie électrique modulée | Du variateur au moteur dans les deux systèmes |
| 3 | Énergie mécanique de rotation | Du moteur asynchrone au réducteur, système 1 |
| 4 | Énergie mécanique de rotation adaptée | Sortie du réducteur, système 1, et sortie directe du moteur brushless, système 2 |

> [!METHODE]
> Un réducteur adapte les valeurs de couple et de vitesse d’une transmission. En prise directe, le moteur est choisi pour fournir lui-même la rotation à la vitesse demandée par la poulie.

### Q2.3

> [!INDICATION]
> Écris le rapport entre la puissance de sortie et la puissance d’entrée de chaque composant. Multiplie les rapports et observe ce que deviennent les puissances intermédiaires.

#### Solution

Le rendement d’une chaîne est le produit des rendements de ses éléments. Les données du DR1 donnent les résultats suivants.

$$r_1=0{,}97\times0{,}96\times0{,}92$$

$$\boxed{r_1\simeq85{,}67\,\%}$$

$$r_2=0{,}97\times0{,}95$$

$$\boxed{r_2=92{,}15\,\%}$$

**Le système 2 en prise directe est le plus avantageux.** Pour la même puissance mécanique utile, il absorbe moins de puissance électrique.

> [!PIEGE]
> Repère à chaque question le périmètre du rendement fourni. Le DR1 sert à comparer les deux chaînes. À partir de Q2.7, l’énoncé fixe un autre rendement global pour l’étude de l’exploitation.

### Q2.4

> [!INDICATION]
> Lis la vitesse en ordonnée sur le plateau du graphique Vitesse 2. Sur ce même graphique, repère en abscisse l’arrivée à ONC, après le second plateau.

#### Solution

Sur le graphe Vitesse 2 (DT7), le plateau est à 6,8 m/s et l’arrivée à l’Oncopole se lit vers 500 s. Le repère pour la voiture est de 14 min, soit 840 s. Les trois premières lignes du DR3 se complètent ainsi.

| Grandeur | Vitesse 1 | Vitesse 2 |
|---|---:|---:|
| Vitesse maximale | 6 m/s | **6,8 m/s** |
| Durée du trajet | 560 s | **environ 500 s** |
| Comparaison au temps normal en voiture | $<$ | **$<$** |

> [!METHODE]
> Une même vitesse nulle apparaît au départ, au CHU et à l’arrivée. L’abscisse du dernier retour à zéro représente la durée complète, arrêt intermédiaire compris.

### Q2.5

> [!INDICATION]
> Prends pour rayon la moitié du diamètre. Relie la vitesse linéaire du câble à la vitesse d’un point sur la jante de la poulie.

#### Solution

Le câble suit la périphérie de la poulie sans glissement. Pour le diamètre $D$ de 4,55 m, on a

$$\omega_2=\frac{2V_2}{D}$$

$$\boxed{\omega_2\simeq2{,}99\,\mathrm{rad\,s^{-1}}}$$

Cette valeur est à reporter dans le DR3.

> [!METHODE]
> Sur un tour de poulie, le câble avance d’une longueur $2\pi R$. La poulie a alors tourné de $2\pi$ radians. Le déplacement linéaire par radian vaut donc $R$, d’où la relation $v=R\omega$.

### Q2.6

> [!INDICATION]
> Associe le couple de la poulie et sa vitesse angulaire pour obtenir une puissance mécanique. Garde quelques décimales sur la vitesse jusqu’au résultat final.

#### Solution

Le moteur en prise directe fournit à la poulie de couple $C$ la puissance mécanique suivante.

$$P_2=C\omega_2$$

$$P_2=307\,\mathrm{kN\,m}\times\frac{2\times6{,}8\,\mathrm{m\,s^{-1}}}{4{,}55\,\mathrm{m}}$$

$$\boxed{P_2\simeq917{,}6\,\mathrm{kW}}$$

> [!METHODE]
> Un couple en N·m multiplié par une vitesse en rad/s donne une puissance en W. Avec un couple en kN·m, le résultat est directement en kW.

### Q2.7

> [!INDICATION]
> Identifie la puissance utile et la puissance absorbée dans la définition du rendement. Isole la puissance qui figure à l’entrée de la chaîne.

#### Solution

Avec le rendement global de 0,95 donné pour cette étude, la puissance absorbée par l’ensemble variateur-moteur vaut

$$P_{a2}=\frac{P_2}{\eta_{\mathrm{global}}}$$

$$P_{a2}=\frac{917{,}6\,\mathrm{kW}}{0{,}95}$$

$$\boxed{P_{a2}\simeq965{,}9\,\mathrm{kW}}$$

> [!METHODE]
> À rendement inférieur à l’unité, la puissance absorbée doit être supérieure à la puissance utile. Cette comparaison permet de contrôler le sens de la division.

### Q2.8

> [!INDICATION]
> Prends la durée pendant laquelle le système fonctionne à V2 chaque jour. Associe-la à la puissance électrique de Q2.7.

#### Solution

La contribution journalière des deux heures à V2 s’obtient avec la puissance électrique absorbée.

$$E_2=P_{a2}\Delta t_2$$

$$E_2=\frac{917{,}6\,\mathrm{kW}}{0{,}95}\times2\,\mathrm{h}$$

$$\boxed{E_2\simeq1\,931{,}8\,\mathrm{kW\,h}}$$

> [!METHODE]
> Une énergie s’obtient par produit de la puissance et de la durée si la puissance est constante. Avec des kW et des heures, elle s’exprime en kWh.

### Q2.9

> [!INDICATION]
> Détermine d’abord les kWh économisés en prenant l’écart des deux consommations journalières. Utilise ensuite le prix d’un kWh.

#### Solution

L’économie d’énergie journalière est la différence entre les deux consommations données.

$$\Delta E=19\,200\,\mathrm{kW\,h}-15\,569\,\mathrm{kW\,h}$$

$$\Delta E=3\,631\,\mathrm{kW\,h}$$

Pour le tarif $p$ de 0,075 € par kWh, le gain journalier vaut

$$G=\Delta E\,p$$

$$\boxed{G\simeq272{,}33\,\text{euros par jour}}$$

> [!METHODE]
> Pour exprimer un gain financier, conserve la précision des consommations et du tarif jusqu’au calcul du montant, puis arrondis au centime.

### Q2.10

> [!INDICATION]
> Identifie l’effet de la prise directe sur le rendement et l’effet d’une baisse de vitesse à couple constant. Vérifie ensuite les durées de parcours dans les deux plages horaires.

#### Solution

La prise directe améliore le rendement de l’entraînement. En heures normales, la vitesse réduite à 6 m/s diminue la puissance requise à couple fixé. Avec la gestion à deux vitesses, l’économie est de 3 631 kWh par jour, soit environ **18,9 %** par rapport au fonctionnement à vitesse maximale. Le trajet à V1 dure **9 min 20 s**, encore inférieur aux 14 min en voiture en temps normal. La vitesse V2 maintient un trajet d’environ **8 min 20 s** en pointe. Les deux durées respectent les plafonds correspondants du DT1, 12 min en faible affluence et 10 min en pointe.

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

Le contrôle du parking s’appuie sur les seuils du DR4 et sur le plan du DT8. Pour la rampe, la pente mesure le dénivelé par unité de distance horizontale. Une pente de 1 % correspond à 1 cm de montée par mètre horizontal.

### Q3.1

> [!INDICATION]
> Suis chaque ligne du DR4 et associe-lui une cote, un équipement ou un emplacement du plan.

> [!INDICATION]
> Pour le nombre de places, calcule le minimum avec la capacité du parking et compte les pictogrammes de stationnement adapté dans ce parking.

#### Solution

Le DT8 permet de compléter les cases du DR4.

| Exigence | Conforme | Justification |
|---|---|---|
| Situation | **Oui** | Les places adaptées sont regroupées près de la gare et de l’accès aux rampes. |
| Nombre | **Oui** | Le minimum est de 2 % de 500, soit 10 places. Le plan en montre deux groupes de cinq dans le parking. |
| Dévers | **Oui** | Le maximum annoncé est de 1,75 %, inférieur à 2 %. |
| Largeur | **Oui** | Les places adaptées mesurent 3,30 m de large, la valeur minimale prévue. |
| Longueur | **Oui** | Elles mesurent 5,00 m de long, la valeur minimale prévue. |
| Atteinte et usage | **Oui** | Les entrées sont équipées d’interphones vidéo sur bornes basses qui permettent de visualiser le conducteur. |

> [!PIEGE]
> Le DT8 repère aussi une place PMR dans l’arrêt-minute. Pour vérifier les 2 % des 500 places du parking, base le décompte sur les deux rangées de places adaptées propres à ce parking.

### Q3.2

> [!INDICATION]
> Repère les altitudes du tablier en 1N et 6N. Calcule leur différence pour obtenir la hauteur franchie.

> [!INDICATION]
> Additionne les cinq distances horizontales entre ces profils et exprime la distance et le dénivelé dans la même unité.

#### Solution

Les altitudes de tablier sont de 144,414 m en 1N et de 145,649 m en 6N. Le dénivelé est donc de 1,235 m. Les cinq cotes horizontales du DT9 donnent

$$L_{\mathrm{1N-6N}}=(7{,}310+4{,}700+7{,}680+4{,}700+7{,}680)\,\mathrm{m}$$

La distance horizontale vaut 32,070 m. La pente moyenne est le rapport du dénivelé à cette distance, exprimé en pourcentage.

$$p=\frac{H}{L}$$

$$\boxed{p\simeq3{,}85\,\%}$$

> [!METHODE]
> La pente repose sur la distance horizontale. Sur un profil en long, relève l’altitude du cheminement aux deux extrémités, puis les cotes entre profils qui servent à calculer cette distance.

### Q3.3

> [!INDICATION]
> Rassemble le résultat de la vérification des places et celui du calcul de pente. Compare la pente au maximum de l’énoncé.

#### Solution

La pente de la rampe nord sur le tronçon étudié est de **3,85 %**, inférieure au seuil de **6 %**. Avec les critères du DR4 vérifiés en Q3.1, **la zone « parking Oncopole » et cette rampe satisfont les exigences d’accessibilité contrôlées dans le sujet**.

## Partie 4 — Comment identifier une personne à distance ?

La première étape porte sur les adresses IPv4. La seconde utilise une vue de dessus pour transformer un angle de champ en une largeur réelle, puis exprimer cette largeur en pixels. Les exigences du DT10 portent sur la largeur du visage dans l’image.

### Q4.1

> [!INDICATION]
> Détermine quels octets sont communs aux équipements du DR2 avec le masque indiqué. Choisis ensuite quatre valeurs d’hôte compatibles et distinctes.

#### Solution

Toutes les caméras appartiennent au réseau 172.20.0.0/16. Quatre adresses d’hôte distinctes et libres dans le DR2 conviennent, par exemple les suivantes.

| Caméra | Adresse et préfixe |
|---|---|
| V_CHU01 | **172.20.0.31/16** |
| V_CHU02 | **172.20.0.32/16** |
| V_CHU03 | **172.20.0.33/16** |
| V_CHU04 | **172.20.0.34/16** |

> [!METHODE]
> Avec le masque 255.255.0.0, le numéro de réseau occupe les deux premiers octets. Dans cet exemple, 172.20.0.0 est l’adresse du réseau et 172.20.255.255 l’adresse de diffusion.

### Q4.2

> [!INDICATION]
> Soustrais la longueur du préfixe à la longueur d’une adresse IPv4. Compte les combinaisons des bits d’hôte et retire les deux adresses réservées.

#### Solution

Le préfixe fixe 16 des 32 bits d’une adresse IPv4. Parmi les $2^{16}$ adresses du sous-réseau, une identifie le réseau et une sert à la diffusion.

$$N_{\text{hôtes}}=2^{16}-2$$

$$\boxed{N_{\text{hôtes}}=65\,534}$$

Le masque **/16** offre donc assez d’adresses pour les **280 caméras** et les autres équipements indiqués.

> [!METHODE]
> Chaque bit libre a deux valeurs possibles. On élève donc 2 à la puissance du nombre de bits d’hôte pour compter toutes les combinaisons.

### Q4.3

> [!INDICATION]
> Coupe le champ de vision en deux par l’axe optique pour former un triangle rectangle.

> [!INDICATION]
> Dans ce triangle, identifie les côtés opposé et adjacent au demi-angle de champ. Utilise la tangente, puis reconstitue la largeur totale.

#### Solution

L’axe de la caméra divise le champ horizontal de 70° en deux angles de 35°. Le demi-champ et la distance axiale $d$ de 6 m sont les côtés opposé et adjacent du triangle rectangle. La largeur totale vaut

$$\ell=2d\tan\left(\frac{70^\circ}{2}\right)$$

$$\boxed{\ell\simeq8{,}40\,\mathrm{m}}$$

> [!PIEGE]
> Les 70° sont l’angle entre les deux bords du champ. Le triangle rectangle utilise l’angle entre un seul bord et l’axe. Fais le calcul de tangente en mode degrés.

### Q4.4

> [!INDICATION]
> Convertis en centimètres la largeur fournie pour cette question, puis répartis-la sur le nombre de pixels en largeur.

#### Solution

Avec les 8,5 m retenus pour cette question, un pixel représente sur la largeur du champ

$$\ell_{\mathrm{pixel}}=\frac{\ell}{N_{\mathrm{pixels}}}$$

$$\ell_{\mathrm{pixel}}=\frac{850\,\mathrm{cm}}{2\,688}$$

$$\boxed{\ell_{\mathrm{pixel}}\simeq0{,}32\,\mathrm{cm}}$$

> [!METHODE]
> Cette valeur donne une largeur réelle par pixel au niveau de la cabine, à la distance considérée. Quand la distance augmente à angle constant, le champ d’une image s’élargit et chaque pixel représente une plus grande largeur réelle.

### Q4.5

> [!INDICATION]
> Repère le libellé de l’exigence opérationnelle dans le DT1 avant de choisir une colonne du tableau du DT10.

#### Solution

Le DT1 impose **l’identification des personnes dans de bonnes conditions**. Le DT10 fixe alors un minimum de **40 pixels horizontaux sur la largeur du visage**.

### Q4.6

> [!INDICATION]
> Utilise la largeur réelle représentée par un pixel pour exprimer la largeur du visage en nombre de pixels. Compare avec le seuil de Q4.5.

#### Solution

Pour un visage de largeur $b$ et un pixel représentant 0,32 cm, on obtient

$$N_{\mathrm{visage}}=\frac{b}{\ell_{\mathrm{pixel}}}$$

$$N_{\mathrm{visage}}=\frac{16\,\mathrm{cm}}{0{,}32\,\mathrm{cm}}$$

**50 pixels** couvrent le visage. Cette valeur étant supérieure aux **40 pixels** requis, **le critère d’identification dans de bonnes conditions est satisfait**.

> [!METHODE]
> Le seuil porte sur le nombre de pixels dans une seule direction. Pour ce calcul, utilise la largeur du visage et la résolution horizontale, dans les conditions de prise de vue retenues.

## Partie 5 — Comment assurer le confort thermique des passagers d’une cabine ?

Les grilles assurent les échanges passifs. Les ventilateurs VB introduisent de l’air par le bas lorsqu’ils sont activés, et le ventilateur VEX peut extraire l’air en toiture. Pour suivre la commande, le code de mode et l’information du détecteur DP donnent les entrées de la table de vérité.

### Q5.1

> [!INDICATION]
> Dans le DT1, repère la grandeur thermique limitée et relève la valeur maximale dans chacun des deux états de la cabine.

#### Solution

Par temps chaud, le DT1 limite l’excès de la température intérieure sur la température extérieure à **2 °C en fonctionnement normal** et à **5 °C en arrêt prolongé**.

### Q5.2

> [!INDICATION]
> En fonctionnement normal, repère l’avant de la cabine à l’aide de la flèche de déplacement et suis les chemins de la ventilation passive.

> [!INDICATION]
> Distingue ensuite les flèches pour les grilles et pour les ventilateurs. Le DT11 montre le sens du flux quand chaque ventilateur fonctionne.

#### Solution

Sur le DR5, en mode normal l’avant est à gauche, du côté où se déplace la cabine. Les flèches à ajouter dans les zones pointillées sont les suivantes.

| Zone | Normal avec passagers | Arrêt prolongé avec passagers |
|---|---|---|
| Grille haute avant | Extérieur → cabine | Extérieur → cabine |
| Grille haute arrière | Cabine → extérieur | Extérieur → cabine |
| Ventilateur bas avant | Extérieur → cabine | Extérieur → cabine |
| Ventilateur bas arrière | Extérieur → cabine | Extérieur → cabine |
| VEX en toiture | À l’arrêt | Cabine → extérieur, vers le haut |

Les flèches déjà tracées sur les **grilles basses** montrent l’entrée à l’avant et la sortie à l’arrière en mode normal. Elles montrent deux entrées en arrêt prolongé.

> [!METHODE]
> Sur un dessin de ventilation, indique le sens à chaque ouverture. Une entrée aux ventilateurs bas peut coexister avec une sortie à la grille basse arrière, car le ventilateur et la grille sont deux passages distincts.

### Q5.3

> [!INDICATION]
> Pour chaque mode, prépare une ligne avec DP à 0 et une ligne avec DP à 1. Traduis la consigne de marche des ventilateurs bas en un bit.

#### Solution

Sur le DR5, la colonne complétée est **VB**. Les valeurs de VEX sont reprises pour situer les lignes.

| Fonctionnement | B1 | B0 | DP | VB | VEX |
|---|---:|---:|---:|---:|---:|
| Normal | 0 | 0 | 0 | **0** | 0 |
| Normal | 0 | 0 | 1 | **1** | 0 |
| Arrêt prolongé | 0 | 1 | 0 | **0** | 0 |
| Arrêt prolongé | 0 | 1 | 1 | **1** | 1 |
| Extraction | 1 | 0 | 0 | **1** | 1 |
| Extraction | 1 | 0 | 1 | **1** | 1 |
| Parking | 1 | 1 | 0 | **0** | 0 |
| Parking | 1 | 1 | 1 | **0** | 0 |

> [!METHODE]
> Avec trois entrées binaires, il existe huit combinaisons. Les modes codés sur deux bits donnent quatre groupes de lignes, et l’entrée DP donne deux lignes dans chaque groupe.

### Q5.4

> [!INDICATION]
> Parcours le DR6 du premier test jusqu’à chaque case d’action. Repère la branche qui correspond au mode et, si la question est posée, au résultat du détecteur.

> [!INDICATION]
> Retrouve chaque action dans la table de vérité et traduis son état par le verbe demandé. Vérifie aussi les cases communes à deux branches.

#### Solution

Le DR6 teste successivement les modes normal, arrêt prolongé et extraction. Un test de présence figure sous les deux premiers modes. Les cases d’action se complètent ainsi.

| Branche | Action sur VB | Action sur VEX |
|---|---|---|
| Normal, présence | **Activer** | **Arrêter** |
| Normal, absence | **Arrêter** | **Arrêter** |
| Arrêt prolongé, présence | **Activer** | **Activer** |
| Arrêt prolongé, absence | **Arrêter** | **Arrêter** |
| Extraction | **Activer** | **Activer** |
| Parking, issu de « non » au test Extraction | **Arrêter** | **Arrêter** |

En normal, les deux branches de présence rejoignent la même case « Arrêter VEX ». Chaque branche revient ensuite au test initial.

### Q5.5

> [!INDICATION]
> Pour chaque essai, ramène les deux mesures à un écart par rapport à l’air extérieur. Vérifie simultanément les deux limites du DT1.

#### Solution

L’air extérieur est à 37,5 °C pendant les essais. On soustrait cette valeur à chaque température intérieure du DT11.

| Spoilers montés | Écart en normal | Écart en arrêt prolongé | Respect des deux limites |
|---|---:|---:|---|
| Aucun | 1,0 °C | 6,5 °C | Non |
| Arrière seul | 0,5 °C | 5,2 °C | Non |
| Avant seul | 1,0 °C | 5,2 °C | Non |
| Avant et arrière | 0,2 °C | 4,5 °C | **Oui** |

Les quatre essais satisfont la limite de 2 °C en normal. **Seule la cabine munie des deux spoilers respecte aussi la limite de 5 °C en arrêt prolongé.**

> [!METHODE]
> Un contrôle équivalent consiste à calculer les températures intérieures admissibles en ajoutant à 37,5 °C les deux écarts autorisés. Les seuils sont alors de 39,5 °C en normal et de 42,5 °C en arrêt prolongé.

## Partie A — Comment assurer le confort visuel des utilisateurs du « local vigie » tout en optimisant l’efficacité énergétique de l’éclairage ?

L’enseignement spécifique commence par le local vigie. L’IRC décrit le rendu des couleurs et la température de couleur décrit la teinte de la lumière. Le flux lumineux se mesure en lumens, l’éclairement reçu en lux et l’efficacité de la source en lumens par watt.

### QA.1

> [!INDICATION]
> Lis la ligne correspondant au code 840 et relève l’éclairement propre au local vigie. Reporte les valeurs sur les deux axes de la courbe de Kruithof.

#### Solution

La ligne 840 du DTS1 donne un IRC de **82 à 85**, dans la plage de confort indiquée de 80 à 100. La température de couleur est de **4 000 K** et l’éclairement réglementaire moyen du local vigie de **500 lx**. L’intersection de ces deux valeurs sur la courbe de Kruithof est en **zone B**, ce qui correspond à une ambiance lumineuse confortable.

> [!METHODE]
> L’IRC est un indice de fidélité des couleurs et la température de couleur est exprimée en kelvins. La courbe de Kruithof croise cette température avec un niveau d’éclairement exprimé en lux.

### QA.2

> [!INDICATION]
> Repère les niveaux chiffrés en bordure et autour du centre de la carte. Relève l’uniformité dans la ligne correspondant au plan de travail.

> [!INDICATION]
> Le seuil est donné pour l’éclairement moyen. Avec la définition de l’uniformité, déduis le minimum qui suffirait à atteindre ce seuil.

#### Solution

Sur le plan utile, les isovaleurs extrêmes chiffrées du DTS2 sont **500 lx** dans les zones les moins éclairées repérées sur la carte et **600 lx** autour de la zone la plus éclairée. Elles donnent l’ordre de grandeur des extrema. La valeur tabulée sur le plan utile, **$U=0{,}759$**, dépasse le minimum de **0,6**.

À cette uniformité, l’éclairement moyen atteint 500 lx dès que le minimum vaut au moins 379,5 lx.

$$E_{\min,\,\mathrm{seuil}}=0{,}759\times500\,\mathrm{lx}$$

La courbe à 500 lx ne donne pas à elle seule le minimum. En quadrillant le plan utile du DTS2, on estime que plus de la moitié de sa surface reçoit au moins 550 lx et que les coins sous 500 lx en occupent moins d’un dixième. Pour obtenir une estimation basse de la moyenne sur le plan, on retient donc 550 lx sur la moitié de la surface, 500 lx sur 40 % supplémentaires et le minimum sur les 10 % restants.

$$E_{\mathrm{moy}}\geq 0{,}5\times 550\,\mathrm{lx}+0{,}4\times 500\,\mathrm{lx}+0{,}1 E_{\min}$$

En remplaçant $E_{\min}$ par $0{,}759 E_{\mathrm{moy}}$, on obtient une borne inférieure estimée pour la moyenne.

$$E_{\mathrm{moy}}\geq\frac{475\,\mathrm{lx}}{1-0{,}1\times 0{,}759}\simeq 514\,\mathrm{lx}$$

**L’éclairement moyen satisfait donc le seuil de 500 lx à la précision de la lecture graphique.** La conformité en uniformité est établie par la valeur tabulée. Une vérification numérique exacte de l’éclairement moyen demanderait le minimum ou la moyenne calculés sur le plan utile.

> [!PIEGE]
> Une courbe portant 600 lx relie les points où l’éclairement vaut 600 lx. Des points à l’intérieur de cette courbe peuvent recevoir davantage. Pour une vérification exacte, prends la moyenne sur le maillage du plan utile ou exploite le minimum issu du même maillage.

### QA.3

> [!INDICATION]
> Dans la liste des luminaires, prends le flux de la lampe puis le flux sortant du luminaire. Associe chacun à la puissance consommée correspondante.

#### Solution

L’efficacité lumineuse est le flux émis divisé par la puissance électrique consommée.

$$\eta_v=\frac{\Phi}{P}$$

$$\eta_{\mathrm{lampe}}=\frac{5\,190\,\mathrm{lm}}{36{,}0\,\mathrm{W}}$$

$$\boxed{\eta_{\mathrm{lampe}}\simeq144{,}2\,\mathrm{lm\,W^{-1}}}$$

$$\eta_{\mathrm{luminaire}}=\frac{3\,992\,\mathrm{lm}}{36{,}0\,\mathrm{W}}$$

$$\boxed{\eta_{\mathrm{luminaire}}\simeq110{,}9\,\mathrm{lm\,W^{-1}}}$$

Le diffuseur opaque répartit la lumière. Le flux sortant est plus faible que celui des LED à cause des pertes optiques dans le luminaire, pour la même puissance consommée.

> [!METHODE]
> Le rapport des flux sortant et émis vaut environ 0,769 ici. On peut également calculer les efficacités avec les flux totaux et les 144 W des quatre appareils, puisque la puissance et le flux sont multipliés par le même facteur.

### QA.4

> [!INDICATION]
> Prends comme référence une lampe de la technologie classique. Exprime le gain d’efficacité en divisant l’écart des efficacités par celle de cette lampe.

#### Solution

Par rapport à la lampe classique de référence d’efficacité 100 lm/W, le gain relatif de la lampe SMD est

$$g=\frac{\eta_{\mathrm{SMD}}-\eta_{\mathrm{classique}}}{\eta_{\mathrm{classique}}}$$

$$g\simeq\frac{144{,}17-100}{100}$$

$$\boxed{g\simeq44{,}2\,\%}$$

**Le choix est cohérent avec les contraintes étudiées.** Il présente le confort visuel de QA.1 et des résultats d’éclairage compatibles avec les niveaux demandés en QA.2. Le gain d’efficacité réduit la puissance électrique requise à flux lumineux de lampe identique.

> [!METHODE]
> À flux fixé, on déduit la puissance nécessaire de $P=\Phi/\eta_v$. La puissance est inversement proportionnelle à l’efficacité. Le pourcentage de gain d’efficacité et le pourcentage d’économie de puissance ont donc des valeurs différentes.

## Partie B — La performance thermique de la station UPS est-elle conforme à la réglementation ?

Pour un même écart de température, un faible coefficient de transmission thermique traduit de plus faibles déperditions à travers la paroi. La simulation thermique dynamique utilise l’ensemble du bâtiment et sert à interpréter ses besoins et ses consommations.

### QB.1

> [!INDICATION]
> Calcule la résistance du béton et celle de la laine pour chaque paroi. Vérifie l’unité des épaisseurs avant la division.

> [!INDICATION]
> Repère dans le DTS3 le sens du flux pour le mur et pour le plancher haut. Utilise les valeurs de surface correspondant à un local chauffé qui donne sur l’extérieur.

#### Solution

Pour une couche d’épaisseur $e_i$ exprimée en mètres et de conductivité $\lambda_i$, on calcule sa résistance par

$$R_i=\frac{e_i}{\lambda_i}$$

On ajoute les deux résistances superficielles à la somme des résistances des couches, puis on inverse le total.

$$R=R_{\mathrm{si}}+\sum_iR_i+R_{\mathrm{se}}$$

$$U=\frac{1}{R}$$

Le DTS3 donne $R_{\mathrm{se}}=0{,}04$ dans les deux cas. Pour le mur, le flux est horizontal et $R_{\mathrm{si}}=0{,}13$. Pour le plancher haut, le flux est ascendant et $R_{\mathrm{si}}=0{,}10$. On obtient le DRS1 suivant.

| Paroi | Béton, $e/\lambda$ (m²·°C/W) | Laine, $e/\lambda$ (m²·°C/W) | $R_{\mathrm{si}}+R_{\mathrm{se}}$ (m²·°C/W) | $R$ (m²·°C/W) | $U$ (W/(m²·°C)) |
|---|---:|---:|---:|---:|---:|
| Mur extérieur | $0{,}20/0{,}800$ soit $0{,}250$ | $0{,}14/0{,}038$ soit $3{,}684$ | 0,17 | **4,104** | **0,244** |
| Toiture-terrasse | $0{,}20/0{,}800$ soit $0{,}250$ | $0{,}20/0{,}038$ soit $5{,}263$ | 0,14 | **5,653** | **0,177** |

> [!METHODE]
> Pour un transfert à travers les couches successives, les résistances s’additionnent. Prends l’inverse de la résistance totale avec les surfaces incluses pour obtenir le coefficient de transmission.

### QB.2

> [!INDICATION]
> Associe chaque paroi à sa ligne dans le tableau de recommandations. Utilise l’inégalité dans le sens donné pour le coefficient de transmission.

#### Solution

Le **mur extérieur** respecte la recommandation fabricant, avec $0{,}244<0{,}25$ en W/(m²·°C). La **toiture-terrasse** dépasse le maximum recommandé, avec $0{,}177>0{,}125$ dans la même unité. Le DTS3 présente ces valeurs comme des recommandations par paroi. La comparaison réglementaire du projet porte sur les indicateurs globaux du DTS4.

> [!METHODE]
> Le coefficient U représente la puissance transférée par mètre carré pour un écart d’un degré. L’isolation s’améliore lorsque U diminue et que la résistance thermique totale augmente.

### QB.3

> [!INDICATION]
> Sur le graphique en barres, compare chaque résultat à sa propre valeur maximale. Sur le diagramme circulaire, classe les postes de consommation pour déterminer les priorités.

#### Solution

La simulation du garage-atelier donne un Bbio de **239,4 pour un maximum de 240** et un Cep de **287,3 pour un maximum de 290**. Les deux indicateurs sont donc sous leurs plafonds avec de faibles écarts.

Les deux premiers postes sont le **chauffage (46 %)** et les **auxiliaires de ventilation (24 %)**, soit 70 % des consommations affichées. Pour réduire la consommation, on peut diminuer les déperditions de chauffage, notamment par la toiture, et améliorer l’efficacité ou le pilotage des ventilateurs en conservant le renouvellement d’air requis. L’éclairage et l’eau chaude sanitaire représentent chacun 11 %, et le refroidissement 7 %.

> [!METHODE]
> Le Bbio mesure les besoins liés à la conception du bâti pour le chauffage, le refroidissement et l’éclairage. Le Cep inclut la consommation d’énergie primaire des systèmes étudiés. Agir sur l’isolation traite les besoins, et agir sur le rendement ou le pilotage des équipements traite leur consommation.

## Partie C — La structure porteuse de la station UPS garantit-elle la sécurité et le service attendus ?

**Rappel de cours.** L’état limite ultime (ELU) sert ici à vérifier la résistance de la traverse. L’état limite de service (ELS) sert à contrôler la déformation en usage. Le DRS2 donne les charges en kN/m. Le DTS8 présente les moments en kN·m et les déplacements en mm sur des diagrammes distincts.

### QC.1

> [!INDICATION]
> Détermine la surface reprise par un mètre de traverse en utilisant la distance entre deux traverses voisines.

> [!INDICATION]
> Construis la charge permanente de chaque zone. Applique ensuite les coefficients ELU à la charge permanente totale et à la neige, avec des termes exprimés en kN/m.

#### Solution

On multiplie la charge surfacique $p_{\text{vég}}$ par l’entraxe $b$ de 1,922 m pour obtenir la charge linéique de la bande végétalisée.

$$q_{\text{vég}}=p_{\text{vég}}b$$

$$q_{\text{vég}}=1{,}18\,\mathrm{kN\,m^{-2}}\times1{,}922\,\mathrm{m}$$

$$\boxed{q_{\text{vég}}\simeq2{,}268\,\mathrm{kN\,m^{-1}}}$$

On ajoute le clos et couvert et le poids propre pour former $q_G$. La combinaison prépondérante du DTS6 donne

$$q_{\mathrm{ELU}}=1{,}35q_G+1{,}5q_S$$

Avec les valeurs arrondies du DRS2, on obtient les intensités descendantes suivantes.

| Zone de la traverse | Calcul en kN/m | Charge ELU en kN/m |
|---|---|---:|
| Extrémité côté A, 3,530 m | $1{,}35(1{,}442+0{,}750+0{,}127)+1{,}5\times0{,}692$ | **4,169** |
| Bande centrale, 9,000 m | $1{,}35(2{,}268+0{,}750+0{,}127)+1{,}5\times0{,}692$ | **5,284** |
| Extrémité côté D, 3,530 m | Même charge qu’à l’extrémité côté A | **4,169** |

> [!PIEGE]
> L’entraxe de 1,922 m est la largeur reprise par la traverse pour passer des kN/m² aux kN/m. Les 9 m donnent la longueur le long de la traverse où s’applique la charge végétalisée. Le DTS6 fixe pour ce calcul la combinaison permanente et neige.

### QC.2

> [!INDICATION]
> Cherche la ligne IPE 140 et le module plastique selon l’axe fort. Pense à convertir une unité au cube.

#### Solution

Pour l’IPE 140, la colonne du module plastique suivant l’axe fort $y$ donne **88,34 cm³** au DTS7. Un centimètre cube représente $10^3\,\mathrm{mm^3}$.

$$\boxed{W_{\mathrm{pl},y}=88\,340\,\mathrm{mm^3}}$$

> [!METHODE]
> Dans le tableau, utilise le module plastique, en cm³. Le moment quadratique est exprimé en cm⁴. Ces deux grandeurs servent à des calculs différents.

### QC.3

> [!INDICATION]
> Utilise la courbe de moment à l’ELU. Compare les valeurs absolues des pics positifs et négatifs.

#### Solution

Le diagramme ELU du DTS8 donne un maximum positif de 9,64 kN·m et un minimum de −14,12 kN·m sur les appuis intérieurs. La flexion dimensionnante est la plus grande valeur absolue.

$$\boxed{M_{\mathrm{Ed}}=14{,}12\,\mathrm{kN\,m}}$$

> [!METHODE]
> Le signe du moment dépend du sens de flexion. Pour une traverse continue, les pics négatifs se trouvent fréquemment aux appuis intermédiaires et peuvent dimensionner la section.

### QC.4

> [!INDICATION]
> Combine le module plastique en mm³ et la limite élastique en N/mm² avec le coefficient partiel. Ramène les deux moments à la même unité avant la vérification.

#### Solution

Le moment résistant de la traverse vaut

$$M_{\mathrm{c,Rd}}=\frac{W_{\mathrm{pl},y}f_y}{\gamma_{\mathrm{M0}}}$$

$$M_{\mathrm{c,Rd}}=\frac{88\,340\,\mathrm{mm^3}\times235\,\mathrm{N\,mm^{-2}}}{1}$$

Un kN·m correspond à $10^6\,\mathrm{N\,mm}$.

$$\boxed{M_{\mathrm{c,Rd}}\simeq20{,}76\,\mathrm{kN\,m}}$$

$$\frac{M_{\mathrm{Ed}}}{M_{\mathrm{c,Rd}}}\simeq0{,}680$$

Le rapport est inférieur à 1. **La résistance en flexion à l’ELU est vérifiée.**

> [!METHODE]
> Le taux de travail en flexion est le rapport moment appliqué sur moment résistant. Compare-le au seuil de 1. Pour le calculer, les deux valeurs peuvent être exprimées en N·mm ou en kN·m.

### QC.5

> [!INDICATION]
> Lis les deux intensités de charge dans la zone de l’appui A sur le DRS2. Repère la charge de référence au dénominateur, puis calcule l’excès relatif.

#### Solution

Au droit de l’appui A, les charges linéiques portées sur les schémas du DRS2 sont de 4,169 kN/m à l’ELU et de 3,069 kN/m à l’ELS.

À l’ELS, la somme $G+S$ du tableau donne pourtant $1{,}442+0{,}750+0{,}127+0{,}692=3{,}011$ kN/m. L’écart dépasse les erreurs d’arrondi. Pour calculer $s$, on retient les deux valeurs directement indiquées sur les schémas à l’appui A.

$$s=\frac{q_{\mathrm{ELU},A}}{q_{\mathrm{ELS},A}}$$

$$s=\frac{4{,}169}{3{,}069}$$

$$\boxed{s\simeq1{,}36}$$

$$m=s-1$$

$$\boxed{m\simeq35{,}8\,\%}$$

La marge est **inférieure d’environ 14 points** à la valeur usuelle de 50 % citée dans le sujet.

> [!METHODE]
> Le rapport de charges décrit le passage local de la combinaison de service à la combinaison ultime. Soustraire 1 donne la part de charge ajoutée, exprimable en pourcentage de la charge de service.

### QC.6

> [!INDICATION]
> Sur le graphique de flèche à l’ELS, repère le plus grand déplacement vertical en valeur absolue. Lis le résultat dans l’unité indiquée.

#### Solution

Sur le diagramme de flèche à l’ELS du DTS8, le plus grand déplacement vertical vers le bas est de −15,53 mm avec la convention de signe du graphe. Sa valeur absolue donne

$$\boxed{f_{\max}=15{,}53\,\mathrm{mm}}$$

### QC.7

> [!INDICATION]
> Reprends les résultats de résistance, de marge et de flèche. Associe chacun à son repère de vérification et conclus séparément pour les trois critères.

#### Solution

| Point vérifié | Comparaison | Conclusion |
|---|---|---|
| Résistance | 14,12 kN·m < 20,76 kN·m | **Flexion à l’ELU vérifiée.** |
| Sécurité de conception | Marge de 35,8 % contre environ 50 % usuellement | **Marge positive, inférieure à l’attendu usuel.** Le sujet donne 50 % comme repère de comparaison. |
| Déformation | 15,53 mm < 17 mm | **Flèche à l’ELS conforme** à la limite fixée pour l’écoulement des eaux pluviales. |

## Bilan

Téléo offre un trajet plus rapide que la voiture dans les conditions étudiées. La prise directe et la variation de vitesse réduisent la consommation. Les critères examinés pour l’accès PMR et la résolution d’identification sont satisfaits. Les deux spoilers sont nécessaires pour respecter les deux plafonds thermiques dans les essais.

Le local vigie atteint l’uniformité demandée et la lecture de la carte est compatible avec le niveau d’éclairement visé. Les indicateurs thermiques globaux simulés restent sous leurs plafonds malgré le dépassement de la recommandation pour la toiture. La traverse IPE 140 respecte les limites de flexion et de flèche, avec une marge de conception locale inférieure à la valeur usuelle citée.

- **Mobilité et énergie.** Compare des durées converties dans la même unité et utilise un rapport pour comparer des émissions ramenées au passager-kilomètre. Pour une chaîne d’entraînement, pars du couple et de la vitesse pour calculer la puissance utile, remonte à la puissance absorbée par le rendement et multiplie par la durée pour obtenir l’énergie.
- **Accessibilité, caméra et ventilation.** Lis le plan avec le document qui fixe les seuils. Pour un champ de vision, découpe l’angle total en deux et construis le triangle rectangle. Passe des exigences textuelles aux états logiques en examinant chaque combinaison d’entrées.
- **Éclairage et thermique du bâtiment.** Associe l’uniformité à la moyenne sur le bon plan de travail. Pour une paroi multicouche, convertis les épaisseurs en mètres et additionne les résistances des couches et des surfaces. Appuie la conclusion réglementaire sur les indicateurs de projet et leurs plafonds.
- **Structure.** Utilise l’entraxe pour convertir une charge de toiture surfacique en charge linéique de traverse. Choisis la combinaison d’actions adaptée à l’état limite, puis compare des amplitudes avec la même unité.

Pour t’entraîner, reprends Q2.5 à Q2.9 pour le bilan énergétique, Q4.3 à Q4.6 pour la géométrie et la résolution, QB.1 pour les résistances en série et QC.2 à QC.4 pour la flexion.
