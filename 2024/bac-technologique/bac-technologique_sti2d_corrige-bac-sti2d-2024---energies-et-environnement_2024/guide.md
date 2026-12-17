# Bac technologique STI2D — Énergies et Environnement 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f2b494d08048c225e40470464068368cdd46dc29#diff-d455d636d9de1b8e60fb0b97ed1d1f72c3b9c23f65d9a7eaf3c387cd9d54d0e1) |

## Présentation du sujet

Comment transporter des voyageurs entre l’université Paul-Sabatier (UPS) et l’Oncopole, via le CHU de Rangueil, tout en limitant la consommation électrique ? Une seconde difficulté apparaît entre les gares. Une cabine n’est plus en contact avec les rails de recharge et doit continuer à alimenter ses équipements, même en cas d’arrêt prolongé.

L’épreuve de 4 h comprend **50 questions** réparties en deux ensembles indépendants. Le candidat traite les deux ensembles sur des copies séparées et rend tous les documents réponses.

| Temps indicatif | Travail | Questions |
|---|---|---|
| 2 h 30, 12 points | Partie commune. Comparer les transports, étudier la traction, contrôler l’accès, la vidéoprotection et la ventilation. | 1.1 à 5.5, soit 29 questions |
| 1 h 30, 8 points | Énergies et Environnement. Étudier la continuité de service, la super-capacité, les batteries et le balisage autonome. | A.1 à D.5, soit 21 questions |

Les lectures directes des DT et DTS, en particulier en Q1.1, Q2.1, Q4.5, QB.2 et QD.2, permettent d’avancer rapidement. Réserver du temps au tableau DR3 et aux bilans électriques. Une donnée fournie au début d’une nouvelle question peut servir à poursuivre même si le calcul précédent est inachevé.

**Pour travailler avec le guide**, chercher d’abord la grandeur demandée et son unité. En cas de blocage, ouvrir une indication, reprendre le calcul, puis comparer la conclusion à la solution. Les tableaux indiquent ce qui doit figurer sur les documents réponses.

## Partie 1 — Le téléphérique de Toulouse est-il une solution de mobilité urbaine durable et environnementale ?

Le trajet, le débit et les émissions décrivent trois aspects différents du service. **Rappel de cours.** Un débit de voyageurs se rapporte à une durée et à un sens de circulation. Une émission en grammes par passager-kilomètre se rapporte au transport d’un voyageur sur un kilomètre.

### Q1.1

> [!INDICATION]
> Suivre les libellés des deux diagrammes du DT2 d’une année à l’autre. Pour chaque mode demandé, soustraire la part initiale de la part finale.

#### Solution

En 2019, la part de la voiture dépasse la moitié des déplacements en France métropolitaine. **La voiture reste donc majoritaire.**

| Mode | Part en 2008 | Part en 2019 | Évolution |
|---|---:|---:|---:|
| Voiture | 65 % | 63 % | **−2 points** |
| Transports en commun | 8 % | 9 % | **+1 point** |

> [!PIEGE]
> La différence entre deux parts exprimées en pourcentage se lit en points de pourcentage. Une variation relative demanderait en plus de diviser cette différence par la part de départ.

### Q1.2

> [!INDICATION]
> Relever dans le bloc « Permettre un débit » du DT1 la situation initiale, l’évolution attendue et les caractéristiques du trajet.

> [!INDICATION]
> Comparer chaque colonne du DT3 aux trois critères. Commencer par la ligne de longueur maximale du câble.

#### Solution

L’exigence 11 demande **1 500 voyageurs par heure et par sens** à la mise en service. L’ajout de cabines doit permettre d’atteindre **2 000 voyageurs par heure et par sens**. Les cabines doivent pouvoir se déplacer à **7,5 m/s** sur les **3 km** de la ligne.

Ces débits sont accessibles aux quatre familles du DT3. La distance les départage. Le tableau donne couramment de 150 à 300 m pour le monocâble, jusqu’à 800 m pour le double monocâble et 1 500 m pour le bicâble. Le tricâble atteint 3 000 m, accepte 7,5 m/s et peut transporter jusqu’à 4 500 voyageurs par heure et par sens.

**Le choix du 3S est justifié.** Les deux câbles porteurs supportent les cabines et le troisième câble assure la traction.

### Q1.3

> [!INDICATION]
> La vitesse est en mètres par seconde. Convertir la longueur du trajet puis ajouter le temps passé en gare intermédiaire avant de passer en minutes.

#### Solution

Dans le modèle de cette question, la cabine parcourt les 3 000 m à vitesse constante en dehors de l’arrêt. Le temps de mouvement vaut

$$t_{\mathrm{mouvement}}=\frac{d}{v}$$

$$t_{\mathrm{mouvement}}=\frac{3\,000}{7{,}5}\,\mathrm{s}$$

Il faut ajouter aux 400 s de mouvement les 20 s au CHU. Le temps total vaut donc 420 s.

$$\boxed{t_{\mathrm{trajet}}=7\,\mathrm{min}}$$

On retranche cette durée à celle du trajet automobile. Le gain vaut **7 min en circulation normale** sur les 14 min prévues, et **21 min en pointe** sur les 28 min prévues. La durée du trajet est divisée respectivement par deux et par quatre.

> [!METHODE]
> Le véhicule suit son propre itinéraire. Les 7,4 km indiqués pour la route n’interviennent pas dans la durée du trajet par câble.

### Q1.4

> [!INDICATION]
> Repérer l’unité commune du DT4. Placer au numérateur le mode indiqué en premier dans le rapport demandé, puis lire l’annonce du DT5.

#### Solution

Pour transporter une personne sur un kilomètre, le DT4 indique 300 g de CO₂ en voiture et 10 g en téléphérique. Les unités s’éliminent dans le rapport.

$$r=\frac{e_{\mathrm{voiture}}}{e_{\text{téléphérique}}}$$

$$r=\frac{300}{10}$$

$$\boxed{r=30}$$

Le téléphérique émet donc un trentième de la quantité émise par la voiture **à nombre de passagers et distance identiques**. Ce résultat confirme le facteur 30 du document de Tisséo (DT5).

> [!PIEGE]
> Multiplier chaque valeur par la longueur de son itinéraire donnerait une comparaison des émissions par trajet complet. Les deux itinéraires ont des longueurs différentes.

### Q1.5

> [!INDICATION]
> Construire la conclusion en deux phrases. Appuyer la première sur la comparaison des durées et la seconde sur les émissions. Préciser dans quel cas le trafic routier peut baisser.

#### Solution

**Sur le plan fonctionnel**, Téléo dessert l’UPS, le CHU et l’Oncopole sans emprunter la rocade. Dans le cas de la Q1.3, le gain passe de 7 min à 21 min lorsque la circulation routière se dégrade.

**Sur le plan environnemental**, ses 10 g de CO₂ par passager-kilomètre constituent la valeur la plus basse du DT4. Chaque déplacement qui se reporte de la voiture vers Téléo réduit les émissions associées au transport sur la liaison étudiée. Si ce report évite des trajets en voiture, il réduit aussi la circulation sur la rocade.

## Partie 2 — Quelles solutions mettre en œuvre pour optimiser la consommation énergétique du téléphérique ?

On choisit d’abord une chaîne de traction, puis on chiffre l’effet d’une exploitation à deux vitesses avec un seul moteur actif. **Rappel de cours.** Le rendement est la fraction de puissance absorbée qui devient utile. Une puissance en kilowatts décrit un fonctionnement instantané. Pour connaître l’énergie en kilowattheures, il faut aussi connaître la durée en heures.

### Q2.1

> [!INDICATION]
> Suivre le câble tracteur sur le DT6. Associer à chaque poulie soit un moteur, soit un mécanisme de réglage de la tension.

#### Solution

Les moteurs **M1 et M2** entraînent chacun une poulie. La poulie mobile de déviation sert à régler la tension du câble et à garantir l’adhérence sur les premières. Il y a donc **deux moteurs installés et trois poulies en contact avec le câble, dont deux peuvent être motrices**. Le choix d’utiliser un seul moteur dans la suite concerne l’exploitation.

### Q2.2

> [!INDICATION]
> Lire les deux diagrammes du DR1 de gauche à droite. Identifier l’organe qui modifie les caractéristiques électriques puis celui qui convertit l’électricité en mouvement.

> [!INDICATION]
> Pour chaque système, rechercher où la vitesse et le couple prennent les valeurs directement utilisables par la poulie.

#### Solution

Le variateur fournit au moteur une alimentation électrique modulée. Le moteur délivre un couple et une vitesse de rotation. Dans le premier système, le réducteur adapte ces deux grandeurs à la poulie. Dans le second, le moteur sans balais est dimensionné pour entraîner la poulie sur le même arbre.

| Emplacement | Système 1 | Système 2 |
|---|---|---|
| Entrée du variateur | Énergie électrique | Énergie électrique |
| Du variateur au moteur | Énergie électrique modulée | Énergie électrique modulée |
| Du moteur au réducteur | Énergie mécanique de rotation | Pas de réducteur |
| Vers la poulie | Énergie mécanique de rotation adaptée par le réducteur | Énergie mécanique de rotation adaptée dès la sortie du moteur |

**Le dernier flux est de même nature dans les deux chaînes.** Le système 2 assure cette fonction avec un composant de moins.

### Q2.3

> [!INDICATION]
> Dans une chaîne en série, la puissance en sortie d’un composant est la puissance d’entrée du composant suivant. Écrire le rendement de chaque composant sous forme de quotient.

> [!INDICATION]
> Comparer les puissances que les deux systèmes doivent absorber pour fournir une même puissance à la poulie.

#### Solution

Les puissances intermédiaires se simplifient lorsque l’on multiplie les rendements. Pour le système 1, il faut tenir compte du variateur, du moteur asynchrone et du réducteur.

$$r_1=\eta_{\mathrm{var}}\eta_{\mathrm{asynchrone}}\eta_{\text{réd}}$$

$$r_1=0{,}97\times0{,}96\times0{,}92$$

$$\boxed{r_1\approx85{,}7\,\%}$$

Le système 2 comporte uniquement le variateur et le moteur sans balais.

$$r_2=\eta_{\mathrm{var}}\eta_{\text{sans balais}}$$

$$r_2=0{,}97\times0{,}95$$

$$\boxed{r_2=92{,}15\,\%}$$

Le rendement du moteur seul passe de 96 à 95 %, mais le second système évite les pertes du réducteur. **La prise directe, dite Direct Drive, donne le meilleur rendement global.** Pour fournir la même puissance mécanique, la chaîne 2 demande donc moins d’électricité.

> [!METHODE]
> Pour donner un sens aux valeurs, imaginer 100 kW électriques à l’entrée de chaque chaîne. Les poulies recevraient respectivement environ 85,7 kW et 92,15 kW.

### Q2.4

> [!INDICATION]
> Sur le graphique « Vitesse 2 » du DT7, lire l’ordonnée du palier et l’abscisse de l’arrivée. Distinguer l’arrêt intermédiaire et la fin du parcours.

#### Solution

Le premier passage à vitesse nulle après le départ correspond au CHU. La courbe repart, puis rejoint l’axe du temps à l’Oncopole, un peu après 500 s. Le palier de la seconde courbe se situe un petit carreau sous 7 m/s.

Pour comparer les durées, on convertit les 14 min de trajet routier en secondes, soit $14\times60$ s ou 840 s.

| DR3 | Vitesse 1, heures normales | Vitesse 2, heures de pointe |
|---|---:|---:|
| Vitesse maximale | 6 m/s | **6,8 m/s** |
| Durée du trajet | 560 s (donnée du DR3) | **Entre 500 et 510 s** (lecture du DT7) |
| Comparaison à 840 s | Inférieure | **Inférieure** |

**Les deux réglages sont plus rapides que la voiture en circulation normale.** La précision de lecture du DT7 suffit à trancher.

> [!PIEGE]
> Le quotient de la distance par la vitesse maximale ne tient pas compte des phases de démarrage, de ralentissement et d’arrêt visibles sur le graphique.

### Q2.5

> [!INDICATION]
> Pendant un tour de poulie, quelle longueur de câble passe sur sa périphérie en l’absence de glissement ? Relier cette longueur à une rotation de $2\pi$ radians.

#### Solution

Un tour fait défiler une longueur $2\pi R$ de câble. La vitesse du câble est donc la vitesse tangentielle de la poulie.

$$v_2=R\omega_2$$

Le diamètre vaut 4,55 m. On utilise le rayon de 2,275 m.

$$\omega_2=\frac{v_2}{R}$$

$$\omega_2=\frac{6{,}8}{2{,}275}\,\mathrm{rad\,s^{-1}}$$

$$\boxed{\omega_2\approx2{,}99\,\mathrm{rad\,s^{-1}}}$$

La vitesse 1 de 6 m/s donne environ 2,64 rad/s, ce qui confirme la cohérence avec la première colonne du DR3.

### Q2.6

> [!INDICATION]
> Le moteur et la poulie tournent à la même vitesse. Chercher la relation qui donne la puissance mécanique en rotation à partir du couple et de la vitesse angulaire.

#### Solution

La puissance transmise par un arbre en rotation est

$$P=C\omega$$

Le couple de l’énoncé est de **307 kN·m**. Avec une vitesse en radians par seconde, ce choix d’unité conduit directement à une puissance en kilowatts. On reprend le quotient de la question précédente pour conserver tous les chiffres.

$$P_2=307\times\frac{6{,}8}{2{,}275}\,\mathrm{kW}$$

$$\boxed{P_2\approx917{,}6\,\mathrm{kW}}$$

On vérifie la valeur du DR3. La puissance mécanique s’accroît avec la vitesse puisque le couple est ici constant.

> [!PIEGE]
> Une vitesse déjà arrondie à 2,99 rad/s donnerait 917,93 kW. Conserver la valeur de calcul jusqu’au résultat demandé évite cet écart.

### Q2.7

> [!INDICATION]
> Identifier la puissance utile et la puissance absorbée dans la définition du rendement. Relever l’hypothèse numérique placée immédiatement au-dessus de la question.

#### Solution

La poulie reçoit la puissance mécanique calculée en Q2.6. Le variateur et le moteur absorbent ensemble la puissance électrique recherchée.

$$\eta=\frac{P_2}{P_{a2}}$$

Pour cette étude horaire, l’énoncé fixe directement le rendement global à 95 % pour les deux vitesses.

$$P_{a2}=\frac{P_2}{\eta}$$

$$P_{a2}\approx\frac{917{,}6}{0{,}95}\,\mathrm{kW}$$

$$\boxed{P_{a2}\approx965{,}9\,\mathrm{kW}}$$

La puissance électrique est supérieure à la puissance mécanique de 48,3 kW environ, ce qui correspond aux pertes de la chaîne dans ce modèle.

> [!PIEGE]
> Les 92,15 % de la Q2.3 servent à comparer deux architectures. En Q2.7, les 95 % portent déjà sur tout l’ensemble variateur-moteur. Appliquer une seconde fois le rendement du variateur compterait deux fois ses pertes.

### Q2.8

> [!INDICATION]
> Sélectionner la puissance électrique de la colonne « Vitesse 2 » et la durée cumulée de fonctionnement dans cette plage sur une journée.

#### Solution

Pour une puissance constante, l’énergie consommée est proportionnelle au temps de marche. Ici, la vitesse 2 est utilisée pendant 2 h par jour.

$$E_2=P_{a2}\Delta t_2$$

$$E_2\approx965{,}9\times2\,\mathrm{kWh}$$

$$\boxed{E_2\approx1\,931{,}8\,\mathrm{kWh}}$$

Les deux colonnes du DR3 sont maintenant complètes. La première regroupe les données fournies, la seconde les résultats obtenus pour les heures de pointe.

| Grandeur | Vitesse 1 | Vitesse 2 |
|---|---:|---:|
| Vitesse angulaire de la poulie | 2,64 rad/s | 2,99 rad/s |
| Puissance mécanique | 809,67 kW | 917,6 kW |
| Puissance électrique absorbée | 852,28 kW | 965,9 kW |
| Énergie quotidienne de la plage | 13 636,55 kWh | 1 931,8 kWh |

En additionnant les deux énergies de la dernière ligne, on trouve une consommation proche de 15,57 MWh par jour.

### Q2.9

> [!INDICATION]
> Utiliser les deux bilans journaliers fournis dans cette question. Déterminer la quantité d’électricité évitée, puis utiliser le tarif avec son unité.

#### Solution

Les deux situations comparées sont une marche permanente à vitesse maximale et une exploitation alternant les deux vitesses. L’écart journalier est

$$\Delta E=E_{\text{vitesse maximale}}-E_{\text{deux vitesses}}$$

$$\Delta E=(19\,200-15\,569)\,\mathrm{kWh}$$

$$\boxed{\Delta E=3\,631\,\mathrm{kWh}}$$

Le prix TTC est de 0,075 € par kilowattheure. Le gain sur une journée est

$$G=p\,\Delta E$$

$$G=0{,}075\times3\,631\,\text{euros}$$

Le produit vaut 272,325 €. Avec un arrondi au centime, **l’économie est de 272,33 € par jour**.

> [!METHODE]
> Pour donner l’évolution en pourcentage, rapporter l’économie à la consommation de départ. Les 3 631 kWh représentent environ 18,9 % des 19 200 kWh de référence.

### Q2.10

> [!INDICATION]
> Distinguer ce qui relève du choix des composants et ce qui relève de la conduite de la ligne. Pour qualifier le service rendu, comparer les durées observées aux deux seuils du DT1.

#### Solution

**La prise directe limite les pertes mécaniques.** Elle apporte environ 6,5 points de rendement supplémentaire dans la comparaison de la Q2.3.

**Le réglage horaire réduit la puissance demandée quand la fréquentation est plus faible.** Les cabines atteignent 6 m/s en heures normales et 6,8 m/s en pointe. Ce réglage économise 3 631 kWh par jour par rapport à la marche à vitesse maximale.

| Période | Durée du trajet | Limite de temps de parcours du DT1 |
|---|---:|---:|
| Faible affluence | 560 s (DR3) | 12 min, soit 720 s |
| Pointe | Entre 500 et 510 s (DT7) | 10 min, soit 600 s |

Les durées restent également sous les 840 s de la voiture en circulation normale. **L’économie s’accompagne donc du respect des temps de parcours demandés.**

## Partie 3 — Comment faciliter l’accès du Téléo aux personnes à mobilité réduite (P.M.R.) ?

L’accès au quai s’étudie depuis la place de stationnement. **Rappel de cours.** Le dévers correspond à une pente transversale. La pente longitudinale décrit la montée dans le sens du déplacement. Les deux critères ont ici des limites différentes.

### Q3.1

> [!INDICATION]
> Repérer sur le DT8 les places du parc de stationnement puis la zone d’arrêt minute. Les compter séparément avant de compléter les rubriques manquantes du DR4.

> [!INDICATION]
> Pour chaque ligne, préciser si l’exigence porte sur un minimum, un maximum ou la présence d’un équipement. Chercher la valeur ou l’indication correspondante sur le plan.

#### Solution

Le parc principal comporte 500 places. Le nombre de places adaptées demandé est le produit de l’effectif total par le taux imposé.

$$N_{\mathrm{PMR}}=\frac{2}{100}\,N_{\mathrm{total}}$$

$$N_{\mathrm{PMR}}=0{,}02\times500$$

Les deux rangées de cinq places repérées près de la rampe fournissent les dix places attendues. L’arrêt minute en offre une de plus. La vérification complète, avec le repérage déjà renseigné dans le DR4, est la suivante.

| Exigence | Conforme | Justification |
|---|:---:|---|
| Situation | Oui | Les dix places adaptées sont proches de la rampe d’accès au quai. |
| Repérage | Oui | Le marquage au sol et les panneaux verticaux sont indiqués. |
| Nombre | Oui | $500\times0{,}02=10$ places requises et présentes, plus une place à l’arrêt minute. |
| Dévers | Oui | Le maximum de 1,75 % est inférieur à 2 %. |
| Largeur | Oui | Les places ont la largeur minimale de 3,30 m. |
| Longueur | Oui | Elles mesurent 5 m. La place en épi de l’arrêt minute mesure 6,25 m, soit une surlongueur de 1,25 m pour 1,20 m requis. |
| Atteinte et usage | Oui | Les bornes basses disposent d’un interphone vidéo permettant de voir le conducteur. |

**Les cinq familles d’exigences sont vérifiées.** En particulier, la cote de 3,30 m satisfait une largeur minimale de 3,30 m, puisque l’égalité est admise.

### Q3.2

> [!INDICATION]
> Sur le profil en long du DT9, distinguer les altitudes et les cotes horizontales. Vérifier les unités de chacune des deux séries de nombres.

> [!INDICATION]
> Marquer les deux profils extrêmes demandés. Combien d’intervalles séparent ces six profils ? Additionner seulement les cotes de ces intervalles.

#### Solution

La dénivelée est l’altitude d’arrivée moins l’altitude de départ. Les deux altitudes sont en mètres.

$$H=z_{\mathrm{6N}}-z_{\mathrm{1N}}$$

$$H=(145{,}649-144{,}414)\,\mathrm{m}$$

$$H=1{,}235\,\mathrm{m}$$

Les longueurs horizontales sont cotées en millimètres. On additionne les cinq intervalles en s’arrêtant à 6N.

$$L=(7\,310+4\,700+7\,680+4\,700+7\,680)\,\mathrm{mm}$$

$$L=32{,}070\,\mathrm{m}$$

Pour exprimer en pourcentage la dénivelée rapportée à la distance horizontale, on multiplie le quotient par 100.

$$p=100\frac{H}{L}$$

$$p=100\frac{1{,}235}{32{,}070}$$

$$\boxed{p\approx3{,}85\,\%}$$

> [!PIEGE]
> La cote totale en haut du dessin va jusqu’au profil 7N. L’utiliser avec l’altitude de 6N conduirait à sous-estimer la pente.

### Q3.3

> [!INDICATION]
> Rassembler les deux contrôles précédents. Relire la légende du profil pour savoir jusqu’où porte la vérification.

#### Solution

Le parking satisfait les exigences de situation, de repérage, de nombre, de dimensions et d’usage des équipements. La pente moyenne de la rampe est de 3,85 %, pour une limite de 6 %. Elle se situe donc 2,15 points sous cette limite.

**Les critères étudiés sont satisfaits pour le parking et la rampe nord.** Le profil simplifié ne montre pas tous les détails du cheminement. Les éventuels ressauts et la hauteur des garde-corps restent à contrôler.

## Partie 4 — Comment identifier une personne à distance ?

Deux vérifications sont nécessaires pour les caméras du CHU. Il faut disposer d’adresses pour tous les équipements et obtenir suffisamment de pixels sur le visage filmé. **Rappel de cours.** Un préfixe IPv4 fixe un nombre de bits communs aux appareils du réseau. En optique, un angle de champ horizontal est l’angle total entre les deux bords de l’image.

### Q4.1

> [!INDICATION]
> Comparer les adresses déjà portées sur le DR2. Identifier les octets imposés par le masque puis choisir une plage libre pour les quatre appareils du CHU.

#### Solution

Un octet contient huit bits. Le masque `/16`, soit `255.255.0.0`, fixe les deux premiers octets à `172.20`. Le routeur, le serveur et le poste de vigie sont déjà adressés. Les caméras des deux autres gares utilisent notamment les fins d’adresse de 11 à 14 et de 21 à 24 dans la série `172.20.0.x`.

Une attribution possible, en conservant cette organisation par gare, est la suivante.

| Caméra | Adresse IPv4 et préfixe |
|---|---|
| V_CHU01 | `172.20.0.31/16` |
| V_CHU02 | `172.20.0.32/16` |
| V_CHU03 | `172.20.0.33/16` |
| V_CHU04 | `172.20.0.34/16` |

Les quatre adresses sont **distinctes et disponibles dans le réseau du DR2**. Toute autre attribution d’adresses d’hôtes libres du même sous-réseau répondrait également à la question.

### Q4.2

> [!INDICATION]
> Partir des 32 bits d’une adresse IPv4. Après retrait du préfixe, compter les combinaisons de la partie hôte et identifier les deux adresses réservées.

#### Solution

Le préfixe occupe 16 bits. Il reste 16 bits pour les hôtes, donc $2^{16}$ combinaisons. L’adresse `172.20.0.0` désigne le réseau et `172.20.255.255` est l’adresse de diffusion. Le nombre maximal d’adresses attribuables à des interfaces est donc

$$N=2^{32-16}-2$$

$$\boxed{N=65\,534}$$

**Le masque convient largement aux 280 caméras**, même en comptant aussi le routeur, le serveur et le poste local.

> [!METHODE]
> Le masque détermine quels bits doivent rester communs. La répartition par gare est une convention d’attribution supplémentaire, choisie pour faciliter la lecture du plan.

### Q4.3

> [!INDICATION]
> Dessiner le triangle formé par la caméra et les deux bords du champ au niveau des portes. Le partager en deux triangles rectangles par l’axe de visée.

> [!INDICATION]
> Dans l’un des triangles, la distance caméra-portes est le côté adjacent. Exprimer le côté opposé avec la tangente avant de revenir à la largeur entière.

#### Solution

L’angle total de vue vaut 70°. Le demi-angle vaut donc 35° et la demi-largeur du champ vaut $L/2$. Avec $d$ la distance entre caméra et portes, on écrit

$$\tan\left(\frac{\alpha}{2}\right)=\frac{L/2}{d}$$

$$L=2d\tan\left(\frac{\alpha}{2}\right)$$

$$L=2\times6\times\tan(35^\circ)\,\mathrm{m}$$

$$\boxed{L\approx8{,}40\,\mathrm{m}}$$

> [!PIEGE]
> Régler la calculatrice en degrés. Le demi-angle donne d’abord la largeur d’une seule moitié du champ.

### Q4.4

> [!INDICATION]
> Reprendre la largeur donnée juste avant la question. Quelle division donnera une unité en centimètres par pixel ?

#### Solution

L’énoncé fixe la largeur à prendre pour la suite à **8,5 m**, soit 850 cm. Ces 850 cm sont représentés par 2 688 pixels horizontaux. La largeur réelle représentée par un pixel dans le plan des portes vaut

$$\ell=\frac{L}{N_{\mathrm{horizontal}}}$$

$$\ell=\frac{850}{2\,688}\,\mathrm{cm/pixel}$$

$$\boxed{\ell\approx0{,}316\,\mathrm{cm/pixel}}$$

Un pixel correspond donc à environ 3,16 mm au niveau des portes. Pour la suite, l’énoncé arrondit cette valeur à 0,32 cm par pixel.

### Q4.5

> [!INDICATION]
> Retrouver dans le DT1 le besoin opérationnel dérivé de la sécurité. Choisir ensuite dans le DT10 la colonne portant exactement ce libellé.

#### Solution

L’exigence 20 demande une **identification dans de bonnes conditions**. Dans le DT10, cette colonne correspond à **40 pixels horizontaux au minimum sur la largeur d’un visage**. Les seuils de 20 et 80 pixels se rapportent respectivement à la reconnaissance et à l’identification en conditions difficiles.

### Q4.6

> [!INDICATION]
> Chercher combien de fois la largeur réelle couverte par un pixel est contenue dans la largeur d’un visage. Comparer ce nombre au seuil de la colonne choisie.

#### Solution

La largeur de référence est de 16 cm et chaque pixel représente 0,32 cm. Leur quotient s’exprime en pixels.

$$n=\frac{l_{\mathrm{visage}}}{\ell}$$

$$n=\frac{16}{0{,}32}$$

$$\boxed{n=50\ \text{pixels}}$$

On dispose de 10 pixels au-delà du seuil de 40, soit 25 % de marge. **Le critère de résolution horizontale est vérifié dans les conditions prévues.**

## Partie 5 — Comment assurer le confort thermique des passagers dans une cabine ?

Le mouvement de la cabine favorise le renouvellement naturel de l’air. Quand la cabine s’immobilise, la ventilation active joue un rôle essentiel. **Rappel de cours.** Une table de vérité associe à chaque combinaison d’entrées l’état de toutes les sorties. Un algorigramme exprime les mêmes décisions sous la forme d’une succession de tests et d’actions.

### Q5.1

> [!INDICATION]
> Relire le bloc de confort thermique du DT1. Identifier la grandeur limitée et les deux situations de fonctionnement auxquelles correspondent les seuils.

#### Solution

La grandeur contrôlée par temps chaud est la surchauffe de l’air intérieur par rapport à l’air extérieur.

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$$

L’exigence 22 impose **au plus +2 °C en fonctionnement normal** et **au plus +5 °C en arrêt prolongé**. Pour une température extérieure donnée, on obtient donc le plafond de température intérieure en ajoutant l’écart autorisé.

### Q5.2

> [!INDICATION]
> Utiliser le dessin sans passager pour repérer l’avant de la cabine. Distinguer les grilles passives, les ventilateurs bas et l’extracteur de toiture.

> [!INDICATION]
> Repérer, dans chaque mode avec passagers, ce qui provoque le rejet de l’air. Pour chaque ouverture, décider si la flèche va vers la cabine ou vers l’extérieur.

#### Solution

Sur le DR5, la cabine avance vers la gauche. Les deux ventilateurs bas (VB) sont actifs en présence de passagers dans les deux modes. Ils insufflent de l’air vers les occupants.

| Flux à représenter | Fonctionnement normal | Arrêt prolongé |
|---|---|---|
| Grilles avant, haute et basse | Entrée → | Entrée → |
| Grilles arrière, haute et basse | Sortie → | Entrée ← |
| VB avant et arrière | Vers le centre → ← | Vers le centre → ← |
| Ventilateur de toit VEX | Arrêté, aucune flèche de sortie | Rejet vertical vers l’extérieur ↑ |

**En marche**, la grille haute avant admet l’air et la grille haute arrière le rejette. Le déplacement entraîne aussi un rejet par la grille arrière basse, distincte du VB arrière. La sortie de toit est barrée.

**En arrêt prolongé**, les deux grilles hautes et les deux grilles basses admettent de l’air. La flèche verticale sortante sur le toit représente l’extraction assurée par VEX.

### Q5.3

> [!INDICATION]
> Regrouper les huit lignes du DR5 par paires ayant le même code B1 B0. Dans chaque paire, faire varier uniquement la présence DP.

#### Solution

DP vaut 1 lorsqu’une personne est détectée. Une commande de ventilateur à 1 le met en marche. Dans les deux premiers modes, les ventilateurs bas suivent la présence. Le ventilateur de toit est arrêté en marche normale et suit la présence en arrêt prolongé. Les deux derniers modes imposent directement l’état des ventilateurs.

| Mode | B1 | B0 | DP | VB | VEX |
|---|---:|---:|---:|---:|---:|
| Normal | 0 | 0 | 0 | 0 | 0 |
| Normal | 0 | 0 | 1 | 1 | 0 |
| Arrêt prolongé | 0 | 1 | 0 | 0 | 0 |
| Arrêt prolongé | 0 | 1 | 1 | 1 | 1 |
| Extraction | 1 | 0 | 0 | 1 | 1 |
| Extraction | 1 | 0 | 1 | 1 | 1 |
| Parking | 1 | 1 | 0 | 0 | 0 |
| Parking | 1 | 1 | 1 | 0 | 0 |

**La colonne VB se lit, de haut en bas, 0, 1, 0, 1, 1, 1, 0, 0.**

> [!METHODE]
> Pour vérifier une paire de lignes, masquer la colonne DP. Si le mode impose seul la commande, les deux valeurs de la sortie doivent rester identiques.

### Q5.4

> [!INDICATION]
> Suivre les losanges du DR6 dans l’ordre. Lorsque le chemin d’une branche est déterminé, retrouver dans le DR5 la ou les lignes qu’elle représente.

> [!INDICATION]
> Examiner le point où les chemins « présence » et « absence » se rejoignent en mode normal. Quelle commande peut être écrite une seule fois à cet endroit ?

#### Solution

En mode normal, seule la commande de VB dépend de la présence. Les deux chemins se rejoignent avant la commande commune d’arrêt de VEX. En arrêt prolongé, les deux sorties dépendent de la présence. Les deux autres modes ne nécessitent aucun test du détecteur.

```text
Répéter
    Si mode NORMAL
        Si présence de passagers
            Activer VB
        Sinon
            Arrêter VB
        Fin si
        Arrêter VEX
    Sinon si mode ARRÊT PROLONGÉ
        Si présence de passagers
            Activer VB
            Activer VEX
        Sinon
            Arrêter VB
            Arrêter VEX
        Fin si
    Sinon si mode EXTRACTION
        Activer VB
        Activer VEX
    Sinon (mode PARKING)
        Arrêter VB
        Arrêter VEX
    Fin si
Fin répéter
```

**Chaque parcours aboutit à une commande de VB et à une commande de VEX.** Par exemple, si une cabine occupée passe de l’arrêt prolongé à la marche normale, VB continue à fonctionner et VEX s’arrête.

> [!PIEGE]
> Une action d’arrêt oubliée peut laisser un ventilateur dans l’état imposé au passage précédent. Tester une transition entre deux modes permet de repérer ce défaut.

### Q5.5

> [!INDICATION]
> Fixer les deux températures intérieures maximales à partir de la température extérieure du jour des essais. Contrôler séparément les deux colonnes de mesures du DT11 pour chaque paire de spoilers.

#### Solution

La température extérieure vaut 37,5 °C. Avec les écarts autorisés en Q5.1, les plafonds intérieurs sont de **39,5 °C en marche** et **42,5 °C en arrêt prolongé**.

| Essai | Spoilers | Température en marche | Écart | Température à l’arrêt | Écart |
|---|---|---:|---:|---:|---:|
| 1 | Aucun | 38,5 °C | +1,0 °C | 44,0 °C | +6,5 °C |
| 2 | Arrière seul | 38,0 °C | +0,5 °C | 42,7 °C | +5,2 °C |
| 3 | Avant seul | 38,5 °C | +1,0 °C | 42,7 °C | +5,2 °C |
| 4 | Les deux | 37,7 °C | +0,2 °C | 42,0 °C | +4,5 °C |

En marche, chaque configuration convient. À l’arrêt, l’essai 1 dépasse la limite de 1,5 °C et les essais 2 et 3 la dépassent encore de 0,2 °C. L’essai 4 laisse une marge de 0,5 °C.

**Les spoilers avant et arrière sont donc tous deux nécessaires parmi les configurations testées.** Leur forme canalise l’air, ce qui favorise le renouvellement de l’air dans la cabine.

## Partie A — Comment ramener en gare les usagers lors d’une défaillance sur le système motorisé principal d’entraînement du câble tracteur ou d’un défaut d’alimentation en énergie électrique ?

La continuité de service dépend à la fois des moteurs disponibles et de leur alimentation. **Rappel de cours.** Une fonction est redondante lorsque plusieurs moyens peuvent l’assurer. Pour analyser une panne, il faut suivre toute la chaîne depuis une source disponible jusqu’au câble.

### QA.1

> [!INDICATION]
> Dans le DTS1, repérer la poulie concernée par chaque mode. Pour le mode principal, recenser toutes les combinaisons de moteurs possibles.

#### Solution

Chaque moteur principal est dimensionné pour entraîner seul le câble. Les deux peuvent aussi se partager l’effort. Les modes de secours font appel à des motoréducteurs distincts qui entraînent une couronne dentée solidaire de la poulie.

| Mode | Moteurs en service | Transmission |
|---|---|---|
| L0, principal | **M1 seul, M2 seul ou les deux à puissance réduite** | M1 entraîne directement la poulie 1 et M2 la poulie 2. |
| L1, secours | **M11 et M12** | Les deux motoréducteurs entraînent la poulie 1 par pignons et couronne. |
| L2, secours | **M21 et M22** | Les deux motoréducteurs entraînent la poulie 2 par pignons et couronne. |

**Le changement de mode modifie le chemin de transmission du couple au câble.** Les motoréducteurs de secours permettent une marche à vitesse réduite.

### QA.2

> [!INDICATION]
> Sur le DTS2, remonter chaque circuit depuis ses moteurs. Distinguer les éléments qui apportent l’énergie électrique de ceux qui en modifient la tension.

#### Solution

On compte **quatre sources**. Les deux arrivées du réseau peuvent alimenter les entraînements principaux. Le circuit des motoréducteurs de secours peut aussi utiliser le réseau, ou le groupe dédié au mode considéré.

| Source | Utilisation possible |
|---|---|
| Arrivée Enedis 1, principale | L0 et alimentation des circuits de secours |
| Arrivée Enedis 2, de secours | L0 et alimentation des circuits de secours |
| Groupe électrogène principal GE1 | Secours L1 |
| Groupe électrogène de sécurité GE2 | Secours L2 |

Les transformateurs et les variateurs adaptent l’alimentation disponible. Ils ne constituent donc pas des sources supplémentaires.

### QA.3

> [!INDICATION]
> Traiter chaque ligne du DRS1 en deux étapes. Identifier d’abord l’arrivée retenue, puis les groupes de départs correspondant aux moteurs qui doivent tourner.

> [!INDICATION]
> Un disjoncteur fermé permet le passage du courant. Vérifier la contrainte de verrouillage figurant dans la légende du DTS2.

#### Solution

Le schéma de L0 associe DIS1_1 à l’arrivée Enedis 1 et DIS2_1 à l’arrivée Enedis 2. Le verrouillage mécanique empêche leur fermeture simultanée. Une fois l’arrivée sélectionnée, les quatre premiers départs desservent M1 et les quatre suivants M2.

| Cas en L0 | DIS1_1 | DIS2_1 | DIS1 à DIS4 | DIS5 à DIS8 |
|---|---|---|---|---|
| M1 et M2 sur Enedis 1 | Fermé | Ouvert | Fermés | Fermés |
| M1 seul sur Enedis 1 | Fermé | Ouvert | Fermés | Ouverts |
| M2 seul sur Enedis 2 | Ouvert | Fermé | Ouverts | Fermés |

**L’arrivée et le moteur se choisissent séparément.** Ainsi, les deux moteurs peuvent fonctionner ensemble avec la seule arrivée Enedis 1.

> [!METHODE]
> Pour contrôler une ligne du tableau, tracer mentalement le trajet du courant jusqu’à chaque moteur demandé. Un trajet doit être complet pour chaque moteur en service et interrompu pour chaque moteur à l’arrêt.

### QA.4

> [!INDICATION]
> Dans le DTS3, remonter depuis les deux exigences opérationnelles relatives à l’énergie électrique et à la chaîne cinématique jusqu’à leur exigence commune.

#### Solution

L’exigence 18 demande de pouvoir continuer à disposer d’énergie électrique. L’exigence 19 prévoit une seconde chaîne capable d’entraîner le câble en cas de défaillance de la chaîne principale. Toutes deux découlent du besoin de service **1.3 « Assurer une continuité de service »**.

### QA.5

> [!INDICATION]
> Examiner successivement l’indisponibilité d’un moteur principal, celle de l’entraînement principal complet et celle du réseau. Dans chaque cas, préciser comment un retour en gare reste possible.

#### Solution

Si un moteur principal tombe en panne, le second permet encore d’entraîner le câble en L0. Si la prise directe est indisponible, les motoréducteurs entraînent la poulie 1 en L1 ou la poulie 2 en L2. Le câble peut alors avancer à 1,5 m/s.

La deuxième arrivée peut prendre le relais de la première. Si le réseau est indisponible, le groupe GE1 alimente le secours L1 ou GE2 le secours L2.

**La redondance électrique et mécanique permet donc de ramener les passagers en gare dans les situations étudiées.** En mode de secours, la fonction prioritaire est le retour des voyageurs, même si la vitesse est réduite.

## Partie B — Comment déterminer la valeur de la super-capacité de stockage de l’énergie électrique à embarquer dans la cabine ?

Entre deux stations, la super-capacité alimente les récepteurs de la cabine et participe à la recharge de la batterie. **Rappel de cours.** En courant continu, une branche sous tension $U$ parcourue par un courant $I$ absorbe une puissance $P=UI$. Un watt pendant une seconde fournit un joule. Un farad mesure la capacité d’un condensateur.

### QB.1

> [!INDICATION]
> Partir de l’arrivée électrique en gare et suivre les conducteurs du DRS2 vers la cabine. Localiser le redresseur puis chaque régulateur et relever la tension attendue par les récepteurs raccordés à sa sortie.

#### Solution

Le redresseur transforme la tension alternative (AC) de la gare en tension continue (DC). Les rails et les frotteurs transmettent cette tension à la cabine. Les deux régulateurs changent ensuite le niveau de la tension continue.

| Convertisseur | Entrée | Sortie et utilisation |
|---|---|---|
| Redresseur en gare | 400 V AC monophasé | **69 V DC** aux rails, aux frotteurs et aux bornes de la super-capacité chargée |
| Régulateur de charge | 69 V DC au maximum | **27,2 V DC** pour la charge des batteries, l’éclairage et la ventilation |
| Régulateur de l’électronique | 27,2 V DC en fonctionnement normal | **24 V DC** pour les réseaux CRSE et RMS, le client Wi-Fi et l’automate |

Le premier régulateur fournit la tension de charge des batteries. Le deuxième maintient la tension demandée par l’électronique. **La chaîne comporte donc une conversion AC/DC suivie de deux régulations DC/DC.**

> [!PIEGE]
> Les 69 V correspondent à la tension maximale de la super-capacité à la recharge. La tension à ses bornes diminue lorsqu’elle fournit de l’énergie en ligne.

### QB.2

> [!INDICATION]
> Choisir sur le DTS4 le schéma à la vitesse d’exploitation demandée. Repérer les stations où la cabine peut reprendre de l’énergie.

#### Solution

À 5 m/s, le trajet Oncopole–CHU dure 400 s et le trajet CHU–UPS dure 186 s. La cabine peut se recharger au CHU. Le stockage doit donc couvrir le plus long des deux intervalles.

$$\Delta t_{\max}=\max(t_{\mathrm{ONC-CHU}},t_{\mathrm{CHU-UPS}})$$

$$\boxed{\Delta t_{\max}=400\,\mathrm{s}}$$

**Le tronçon dimensionnant relie l’Oncopole et le CHU.**

### QB.3

> [!INDICATION]
> Utiliser le tableau du mode normal dans le DTS5. Regrouper les récepteurs qui partagent la même tension avant de calculer la puissance de chaque groupe.

> [!INDICATION]
> Vérifier l’unité du produit d’une tension en volts, d’une intensité en ampères et d’une durée en secondes. Effectuer la conversion demandée à la fin.

#### Solution

Les courants moyens s’additionnent au sein de chaque groupe. On multiplie chaque somme par la tension correspondante.

| Groupe en mode normal | Tension | Somme des intensités | Puissance |
|---|---:|---:|---:|
| Ventilation et éclairage | 27,2 V | $8{,}75+1{,}9$ A, soit 10,65 A | 289,68 W |
| CRSE, RMS, client Wi-Fi et automate | 24 V | $3{,}8+1{,}9$ A, soit 5,7 A | 136,80 W |

On additionne les puissances pour obtenir les 426,48 W demandés par l’ensemble des récepteurs. Sur le tronçon le plus long, l’énergie consommée vaut

$$E_1=(U_a I_a+U_b I_b)\Delta t_{\max}$$

$$E_1=(289{,}68+136{,}80)\times400\,\mathrm{J}$$

$$E_1=170\,592\,\mathrm{J}$$

$$\boxed{E_1=170{,}592\,\mathrm{kJ}}$$

> [!PIEGE]
> La ventilation et l’éclairage fonctionnent ici sous la tension de 27,2 V. Calculer toute la puissance sous 24 V sous-estimerait leur consommation.

### QB.4

> [!INDICATION]
> Répertorier les deux utilisations de l’énergie prélevée sur le stockage. Les exprimer dans la même unité avant de faire le bilan.

#### Solution

L’alimentation des appareils consomme $E_1$. La recharge de la batterie prélève simultanément une énergie supplémentaire $E_2$ de 6,74 kJ. Les deux contributions sont déjà exprimées pour le même intervalle de temps.

$$E_{\mathrm{totale}}=E_1+E_2$$

$$E_{\mathrm{totale}}=(170{,}592+6{,}74)\,\mathrm{kJ}$$

$$\boxed{E_{\mathrm{totale}}=177{,}332\,\mathrm{kJ}}$$

La recharge est une dépense pour la super-capacité, même si la batterie reçoit cette énergie.

### QB.5

> [!INDICATION]
> Lire la désignation et la quantité des modules du DTS6. Suivre les fils de leurs bornes positives puis négatives pour identifier les points communs.

#### Solution

La nomenclature indique deux supercondensateurs de **130 F chacun**, de tension maximale 69 V. Les bornes de même polarité rejoignent les mêmes conducteurs de sortie. Les deux modules sont donc **en parallèle**.

Les condensateurs sont soumis à la même tension. Les charges qu’ils emmagasinent s’ajoutent, donc leurs capacités aussi.

$$C_{\text{installée}}=C_1+C_2$$

$$C_{\text{installée}}=(130+130)\,\mathrm{F}$$

$$\boxed{C_{\text{installée}}=260\,\mathrm{F}}$$

### QB.6

> [!INDICATION]
> La garantie porte sur une fraction de la valeur initiale. Appliquer cette fraction à la capacité réellement installée, puis comparer au besoin fixé par le bureau d’études.

#### Solution

Les conditions d’utilisation peuvent réduire la capacité. La valeur minimale garantie sur dix ans est

$$C_{\min}=0{,}80\,C_{\text{installée}}$$

$$C_{\min}=0{,}80\times260\,\mathrm{F}$$

$$\boxed{C_{\min}=208\,\mathrm{F}}$$

Le bureau d’études demande 206 F. La marge reste positive, de **2 F** au minimum. **L’association convient pendant les dix années couvertes par la garantie.**

> [!METHODE]
> On peut aussi remonter à la capacité initiale minimale. Il faut disposer au départ de $206/0{,}80$ F, soit 257,5 F. Les 260 F installés dépassent ce minimum de 2,5 F.

## Partie C — Comment justifier le choix des batteries embarquées dans la cabine ?

Le dimensionnement des batteries couvre le retour des passagers et le maintien de la commande à distance pendant l’interruption d’exploitation. **Rappel de cours.** Une capacité en ampères-heures exprime une quantité de charge. Pour un courant constant ou moyen, le produit du courant en ampères par la durée en heures donne directement cette charge en Ah.

### QC.1

> [!INDICATION]
> Sélectionner le tableau « Mode Secours » du DTS5. Comparer les tensions d’alimentation des quatre lignes pour décider si les intensités peuvent s’additionner directement.

> [!INDICATION]
> Écrire les minutes comme fraction d’une heure. Une fois la multiplication effectuée, relire la consigne d’arrondi.

#### Solution

Les quatre groupes de récepteurs fonctionnent tous sous 24 V. Les courants de ventilation, d’éclairage, des réseaux et du couple client Wi-Fi–automate s’ajoutent.

$$I_{\mathrm{secours}}=(25{,}8+1{,}2+3{,}8+1{,}9)\,\mathrm{A}$$

$$I_{\mathrm{secours}}=32{,}7\,\mathrm{A}$$

Les 45 min représentent trois quarts d’heure. La durée de décharge est donc de 1,75 h.

$$Q_1=I_{\mathrm{secours}}\Delta t$$

$$Q_1=32{,}7\times1{,}75\,\mathrm{Ah}$$

$$Q_1=57{,}225\,\mathrm{Ah}$$

Il faut disposer d’une charge au moins égale à ce résultat. **L’arrondi à l’unité supérieure donne 58 Ah.**

> [!PIEGE]
> Une durée de 1,45 h ne représente que 1 h 27 min. Pour passer de minutes à une fraction d’heure, diviser le nombre de minutes par 60.

### QC.2

> [!INDICATION]
> En dehors des heures d’exploitation, quels appareils restent alimentés ? Ajouter leur besoin donné dans la question en conservant l’arrondi demandé pour le secours.

#### Solution

De 0 h 30 à 5 h 15, le client Wi-Fi et l’automate restent alimentés pour permettre la remise sous tension à distance. Le courant de 1,9 A pendant 4,75 h correspond à environ 9 Ah, valeur donnée pour $Q_2$.

$$Q_{\mathrm{totale}}=Q_1+Q_2$$

$$Q_{\mathrm{totale}}=(58+9)\,\mathrm{Ah}$$

$$\boxed{Q_{\mathrm{totale}}=67\,\mathrm{Ah}}$$

C’est le besoin cumulé avant application de la réserve de sécurité.

### QC.3

> [!INDICATION]
> Relever les deux grandeurs de la ligne « Batterie LiFePO4 » dans la nomenclature du DTS6. Rechercher la tension commune aux récepteurs en mode secours dans le DTS5.

#### Solution

Chaque batterie LiFePO₄ est donnée pour **12 V continus et 125 Ah**. Les appareils de la cabine en mode secours demandent 24 V. La mise en série permet d’obtenir la tension nominale voulue.

$$U_{\mathrm{parc}}=U_1+U_2$$

$$U_{\mathrm{parc}}=(12+12)\,\mathrm{V}$$

$$\boxed{U_{\mathrm{parc}}=24\,\mathrm{V}}$$

Les 27,2 V de la partie B correspondent à la tension du régulateur pendant la charge.

### QC.4

> [!INDICATION]
> Imaginer une décharge durant une heure. Dans une branche en série, quel courant traverse chacune des deux batteries par rapport à celui reçu par les appareils ?

#### Solution

Le courant est le même dans les deux batteries et le temps de décharge est commun. Chaque batterie fournit donc la même quantité de charge au cours de la décharge du parc. Avec deux batteries identiques en série, **la capacité disponible reste de 125 Ah**.

> [!METHODE]
> Un contrôle par l’énergie nominale permet de vérifier le raisonnement. Une batterie stocke environ $12\times125$ Wh, soit 1 500 Wh. Le parc de 24 V et 125 Ah représente bien le double, soit 3 000 Wh.

### QC.5

> [!INDICATION]
> Appliquer la majoration à la totalité de la charge calculée en QC.2. Vérifier ensuite séparément la tension du parc et la réserve dont il dispose.

#### Solution

Le besoin initial comprend les 1 h 45 de récupération des passagers et les 4 h 45 d’alimentation du client Wi-Fi et de l’automate. Une majoration de 50 % ajoute la moitié du besoin initial.

$$Q_{\mathrm{requise}}=Q_{\mathrm{totale}}+0{,}50\,Q_{\mathrm{totale}}$$

$$Q_{\mathrm{requise}}=1{,}50\times67\,\mathrm{Ah}$$

$$\boxed{Q_{\mathrm{requise}}=100{,}5\,\mathrm{Ah}}$$

La tension nominale du parc est bien de 24 V et sa capacité de 125 Ah dépasse le besoin majoré de 24,5 Ah. **Le parc de deux batteries en série convient.**

> [!PIEGE]
> La garantie de la partie B réduit la valeur disponible. La réserve de la partie C augmente la valeur à fournir. Il faut identifier la grandeur à laquelle s’applique le pourcentage avant de calculer.

## Partie D — Comment fournir l’alimentation en énergie électrique de l’éclairage de sécurité installé sur les cavaliers servant de balisage de câbles ?

Sur les cavaliers qui maintiennent les câbles, le balisage nocturne est autonome. Le panneau recharge la batterie de jour et la lampe la décharge la nuit. **Rappel de cours.** Le SOC désigne l’état de charge, exprimé en pourcentage de la capacité de la batterie. Il sert ici à vérifier la recharge sur un cycle, puis l’autonomie en l’absence de recharge.

### QD.1

> [!INDICATION]
> Dans les tableaux du DTS8, distinguer les caractéristiques électriques de la construction du module. Comparer les indices des symboles de la fiche et ceux des huit champs du DRS3.

> [!INDICATION]
> Séparer les essais à vide et en court-circuit du fonctionnement à puissance maximale. Pour les coefficients de température, identifier la grandeur concernée et conserver le signe.

#### Solution

Le bloc « PV Array » décrit un module dont les caractéristiques sont définies par l’utilisateur. Le nombre de cellules se lit dans les caractéristiques mécaniques. Le module comporte trois rangées de douze cellules. Les autres paramètres proviennent des tableaux électriques.

| Paramètre | Valeur |
|---|---:|
| Puissance maximale | **50 W** |
| Cellules par module | 36 |
| Tension à vide $V_{\mathrm{oc}}$ | 21,8 V |
| Courant de court-circuit $I_{\mathrm{sc}}$ | 3,2 A |
| Tension au point de puissance maximale $V_{\mathrm{mp}}$ | 17,5 V |
| Courant au point de puissance maximale $I_{\mathrm{mp}}$ | 2,9 A |
| Coefficient de température de $V_{\mathrm{oc}}$ | −0,36 %/°C |
| Coefficient de température de $I_{\mathrm{sc}}$ | +0,05 %/°C |

Au point de puissance maximale, les valeurs arrondies de tension et de courant donnent un produit de 50,75 W, proche des 50 Wc annoncés. **La valeur nominale à entrer dans le champ de puissance est 50 W.**

> [!PIEGE]
> Le coefficient de −0,46 %/°C concerne la puissance maximale. Les deux champs thermiques du bloc demandent les coefficients de la tension à vide et du courant de court-circuit.

### QD.2

> [!INDICATION]
> Identifier la batterie mentionnée dans la description du kit solaire. Distinguer ses caractéristiques permanentes de la condition initiale imposée pour la simulation.

#### Solution

Le DTS7 décrit une batterie au plomb-acide, distincte du parc qui équipe les cabines. Le DRS3 se complète comme suit.

| Champ du bloc batterie | Réglage |
|---|---|
| Technologie | Plomb-acide (`Lead-Acid`) |
| Tension nominale | **12 V** |
| Capacité nominale | **32 Ah** |
| État de charge initial | **100 %** |
| Temps de réponse déjà indiqué | 30 s |

L’état initial signifie que la simulation commence avec la totalité de la charge disponible.

### QD.3

> [!INDICATION]
> Relever le courant de la lampe allumée dans le DTS7 et le convertir en ampères. Isoler la résistance dans la loi d’Ohm puis contrôler le résultat avec la puissance annoncée.

#### Solution

Le courant de 250 mA vaut 0,25 A. Pour que le modèle résistif absorbe le même courant sous la même tension que la lampe allumée, on applique la loi d’Ohm.

$$R=\frac{U}{I}$$

$$R=\frac{12}{0{,}25}\,\Omega$$

$$\boxed{R=48\,\Omega}$$

Dans le bloc du DRS3, on choisit le type **R** et on entre **48** dans le champ de résistance en ohms. La puissance obtenue fournit un contrôle.

$$P=UI$$

$$P=12\times0{,}25\,\mathrm{W}$$

On retrouve bien les **3 W** de la lampe du DTS7.

### QD.4

> [!INDICATION]
> Identifier la courbe de SOC dans le DTS9. Comparer ses valeurs à une même heure, au début et à la fin du cycle de simulation.

#### Solution

La simulation commence à 16 h et s’achève le lendemain à 16 h. La courbe de l’état de charge indique **100 % au début et 100 % à la fin**. La charge diminue pendant l’allumage nocturne, puis remonte lorsque le panneau reçoit suffisamment de lumière. Elle atteint de nouveau son maximum avant la fin du cycle.

**Pendant la journée de janvier simulée à Toulouse, le kit compense toute la consommation de la nuit.** Le bilan sur 24 h satisfait l’exigence d’autonomie journalière.

> [!METHODE]
> Une batterie qui retrouve son état initial sur un cycle ne présente pas de déficit cumulé sur ce cycle. La profondeur de sa décharge au cours de la nuit sert à une autre vérification, celle de l’autonomie.

### QD.5

> [!INDICATION]
> Repérer l’intervalle où le courant de la lampe est non nul. Sur les mêmes abscisses, lire la baisse de SOC depuis le départ jusqu’au minimum.

> [!INDICATION]
> Supposer que chacune des nuits prélève la même quantité de charge. Cumuler ces prélèvements sans créditer la batterie de la recharge diurne.

#### Solution

La courbe de courant situe l’allumage de la fin d’après-midi au lendemain matin. Le SOC descend de 100 % à un peu moins de 90 %, autour de 89 %. La baisse lue est donc d’environ 11 points. Pour le calcul d’autonomie, on retient la valeur prudente de **12 % de la capacité par nuit**.

Si le panneau ne recharge plus la batterie, la même durée d’allumage consomme chaque jour la même fraction de la capacité nominale. Pour six nuits, on a

$$d_6=6\,d_{\mathrm{nuit}}$$

$$d_6=6\times12\,\%$$

$$\boxed{d_6=72\,\%}$$

Partant de la pleine charge, il reste **28 %** dans cette estimation. **Le kit satisfait l’objectif de six jours d’autonomie dans les hypothèses du modèle.**

> [!PIEGE]
> Les 12 % se rapportent à la capacité nominale. Il faut donc retrancher à chaque nuit la même quantité de charge. Appliquer un pourcentage au solde restant ferait diminuer artificiellement la consommation d’une nuit à l’autre.

## Bilan

Pour reprendre l’épreuve, commencer par trois vérifications qui se retrouvent dans d’autres études techniques.

- **Choisir les unités d’après la grandeur demandée.** Une vitesse angulaire et un couple donnent une puissance. Les kW multipliés par des heures donnent des kWh. Les ampères multipliés par des heures donnent des Ah.
- **Identifier les éléments à inclure dans le calcul.** En Q2.7, le rendement couvre déjà la chaîne variateur-moteur. En QB.3, les récepteurs relèvent de deux tensions différentes. En QC.1, ils fonctionnent tous sous 24 V.
- **Formuler la conclusion avec le seuil et la marge.** Les 208 F garantis laissent 2 F de marge. Les 125 Ah installés laissent 24,5 Ah après majoration du besoin. Pour le balisage, le retour à 100 % en 24 h et la réserve après six nuits répondent à deux exigences distinctes.

Pour s’entraîner, refaire le DR3 en gardant la vitesse angulaire non arrondie, traduire la table du DR5 en décisions sans regarder le DR6, puis refaire les bilans des parties B et C en justifiant à chaque étape l’unité obtenue.
