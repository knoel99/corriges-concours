# Bac technologique STI2D — 2023-SIN - Eclairage chemin cité scolaire 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ced11c12177a01d120456a644bc54109b1b77be3#diff-db937ae9f550fc3ec2fad8d1df2efaaf51e545b2fc11ce04856faa0ee0037534) |

## Présentation du sujet

Cet oral de contrôle de STI2D porte sur le nouvel accès piéton de la cité scolaire Sud d’Amiens. Des candélabres solaires doivent éclairer le chemin qui mène au nouvel arrêt de bus. Il faut vérifier l’autonomie des lampes, comprendre comment elles reçoivent leurs paramètres et examiner le choix de l’énergie solaire pour cet aménagement.

Les questions 1 à 5 suivent la chaîne d’énergie, de l’irradiation reçue jusqu’à la durée d’éclairage. Les questions 6 à 9 abordent la trame série asynchrone, le code ASCII et l’adressage IPv4. La question 10 confronte les deux modes d’alimentation à partir des enjeux de développement durable.

Pendant l’heure de préparation, traiter rapidement les lectures de documents des Q1 à Q3 et noter leurs unités avant de calculer. Réserver du temps aux chronogrammes et à l’explication de la Q10. Pour les dix minutes d’exposé au début de l’oral de vingt minutes, relier les calculs à deux résultats concrets, la durée d’éclairage disponible et le débit utile de la liaison.

## Partie relative aux enseignements communs

La chaîne d’énergie du candélabre associe un panneau qui convertit le rayonnement, une batterie qui stocke l’énergie et des LED qui produisent la lumière. Pour contrôler l’autonomie, on compare l’énergie stockée à l’énergie consommée pendant la durée demandée.

### Q1

> [!INDICATION]
> Dans le DTR1, repérer ce qui apporte l’énergie au candélabre. Dans le DTR2, suivre la branche sur l’étendue de la zone couverte jusqu’à la contrainte d’espacement.

#### Solution

Une source d’énergie primaire est une ressource disponible avant toute conversion. Le diagramme DTR1 fait apparaître **le rayonnement du Soleil** comme l’apport au système. Le panneau transforme une partie de l’énergie reçue en électricité, que la batterie stocke pour l’éclairage nocturne.

Le DTR2 rattache l’espacement des lanternes à l’exigence de couvrir le chemin de manière continue. L’exigence Id 1.6 indique un espacement maximal de 20 m et prévoit **l’implantation de 16 candélabres**.

### Q2

> [!INDICATION]
> Repérer, dans les paramètres mécaniques du DTR3, les deux dimensions qui définissent la face du panneau. Garder les longueurs en millimètres pour l’unité demandée.

#### Solution

La fiche indique 1 195 mm, 541 mm et 35 mm. La dernière dimension correspond à l’épaisseur. La face éclairée a pour longueur $L$ et pour largeur $\ell$. Sa surface est

$$
S = L\,\ell
$$

On multiplie donc $1\,195$ par $541$.

$$
\boxed{S = 646\,495\ \mathrm{mm}^{2}}
$$

Pour convertir cette aire en mètres carrés, on divise par un million, car un mètre carré correspond à $10^{6}\ \mathrm{mm}^{2}$.

$$
S = 0{,}646495\ \mathrm{m}^{2}
$$

Cette valeur s’arrondit à la surface utilisée dans la suite du sujet.

### Q3

> [!INDICATION]
> Croiser la colonne du mois demandé et la ligne correspondant à l’ensemble des apports sur le plan du panneau.

#### Solution

Le DTR4 présente l’irradiation sur un plan incliné de 45° et orienté à 0°. La colonne « déc », ligne « Globale (IGP) », donne

$$
\boxed{I_{\mathrm{GP}} = 0{,}89\ \mathrm{kWh}\,\mathrm{m}^{-2}\,\mathrm{jour}^{-1}}
$$

Ce nombre représente l’énergie solaire reçue en une journée moyenne de décembre par un mètre carré du plan considéré. On peut vérifier la lecture en additionnant les composantes directe, diffuse et réfléchie indiquées pour décembre.

$$
I_{\mathrm{GP}} = (0{,}48 + 0{,}39 + 0{,}02)\ \mathrm{kWh}\,\mathrm{m}^{-2}\,\mathrm{jour}^{-1}
$$

### Q4

> [!INDICATION]
> Partir de l’énergie reçue par mètre carré et par jour. Chercher l’opération qui tient compte de la surface de captage.

> [!INDICATION]
> Prendre le rendement dans la colonne de la puissance-crête du module étudié. Pour le calcul, exprimer le pourcentage sous forme décimale.

#### Solution

L’irradiation donne l’énergie disponible par unité de surface. En la multipliant par la surface du panneau, le facteur en $\mathrm{m}^{-2}$ se simplifie. Le résultat est une énergie par jour.

$$
E_T = I_{\mathrm{GP}}\,S
$$

En prenant la surface imposée de $0{,}65\ \mathrm{m}^{2}$, le produit $0{,}89 \times 0{,}65$ donne $0{,}5785\ \mathrm{kWh}\,\mathrm{jour}^{-1}$.

$$
\boxed{E_T \simeq 0{,}58\ \mathrm{kWh}\,\mathrm{jour}^{-1}}
$$

Le rendement d’un convertisseur rapporte l’énergie utile produite à l’énergie reçue. Pour le module de 85 Wc, le DTR3 donne un rendement $\eta$ de $13{,}1\,\%$. On en déduit l’énergie électrique produite.

$$
E_s = \eta\,E_T
$$

Le produit $0{,}131 \times 0{,}5785$ donne $0{,}0757835\ \mathrm{kWh}\,\mathrm{jour}^{-1}$.

$$
\boxed{E_s \simeq 0{,}076\ \mathrm{kWh}\,\mathrm{jour}^{-1}}
$$

Le panneau produit donc **environ 76 Wh par jour en moyenne en décembre** avec les hypothèses du sujet.

> [!PIEGE]
> Le watt-crête indique une puissance de référence du panneau. L’irradiation et le rendement servent ici à calculer l’énergie quotidienne en Wh ou en kWh.

### Q5

> [!INDICATION]
> Additionner les puissances des LED allumées simultanément. Utiliser la relation entre énergie, puissance et durée en associant les watts et les wattheures.

> [!INDICATION]
> Pour vérifier l’exigence Id 1.4, calculer aussi l’énergie qu’il faudrait à cette puissance pour tenir toute la durée prescrite.

#### Solution

Le 21 décembre, l’énoncé donne 85 Wh accumulés dans la batterie. Avec les douze LED allumées à leur puissance nominale, la puissance totale est

$$
P = 12\,P_{\mathrm{LED}}
$$

$$
P = 12\ \mathrm{W}
$$

On suppose les 85 Wh disponibles pour les LED et on néglige les pertes et les consommations auxiliaires. À puissance constante, on utilise

$$
t = \frac{E_{\mathrm{batterie}}}{P}
$$

Le quotient $85/12$ donne environ $7{,}08\ \mathrm{h}$. Une fois retranchées les sept heures entières, la fraction d’heure est $1/12$ d’heure, soit cinq minutes. La durée calculée est donc de **7 h 05 min**.

Pour les 10 h demandées, l’énergie nécessaire se calcule par

$$
E_{10} = P\,t_{10}
$$

Le produit de 12 W par 10 h donne

$$
E_{10} = 120\ \mathrm{Wh}
$$

**Il manque 35 Wh. L’exigence Id 1.4 n’est pas satisfaite à pleine puissance avec les 85 Wh accumulés ce jour-là.**

Le DTR1 prévoit aussi un éclairage en mode veille. Avec 85 Wh, tenir 10 h demanderait une puissance moyenne d’au plus 8,5 W dans le même modèle. Pour évaluer un fonctionnement alternant veille et pleine puissance, il faudrait connaître la puissance en veille et le temps passé dans chaque mode.

> [!METHODE]
> Prendre l’énergie disponible au point du système qui alimente la charge. Ici, les 85 Wh concernent la batterie lors d’une journée précise. L’estimation de la Q4 concerne la production moyenne du panneau sur le mois.

## Partie relative à l’enseignement spécifique

La télécommande radio sert à programmer le candélabre. Le réseau Ethernet sert au contrôle à distance et au suivi de la consommation. Pour lire la liaison série, deux repères sont nécessaires, la durée d’un bit et l’ordre de transmission des bits de données.

### Q6

> [!INDICATION]
> Isoler les huit intervalles de données entre les bits de départ et d’arrêt. Lire un seul niveau logique par intervalle, y compris lorsque le signal reste constant sur plusieurs d’entre eux.

> [!INDICATION]
> Regarder les repères LSB et MSB avant d’écrire le nombre. Regrouper les bits par quatre pour passer en hexadécimal, puis chercher le code dans le DTR5.

#### Solution

Le bit de départ correspond au niveau bas et le bit d’arrêt au niveau haut. Entre eux, le repère LSB désigne le bit de poids faible, transmis en premier. Le repère MSB désigne le bit de poids fort. Voici les niveaux de la figure 5 dans l’ordre temporel.

| Position | Départ | b₀ | b₁ | b₂ | b₃ | b₄ | b₅ | b₆ | b₇ | Arrêt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Niveau | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 1 |

Pour l’écriture usuelle du nombre, on commence par $b_7$ et on finit par $b_0$.

$$
\boxed{N = (0100\,1111)_2}
$$

Les deux groupes de quatre bits valent respectivement 4 et 15. Le symbole hexadécimal correspondant à 15 est F.

$$
\boxed{N = (\mathrm{4F})_{16}}
$$

Le 4 porte le poids 16 et F le poids unité. Le calcul $4 \times 16 + 15$ donne

$$
\boxed{N = 79}
$$

Sur la ligne correspondante de la table ASCII du DTR5, on trouve **la lettre « O » majuscule**.

> [!PIEGE]
> Un palier qui couvre plusieurs intervalles représente plusieurs bits identiques. Les traits verticaux du chronogramme délimitent les intervalles, même en l’absence d’un changement de niveau.

### Q7

> [!INDICATION]
> Utiliser l’écart de temps entre les deux curseurs de la figure 6. Convertir la durée en secondes avant de chercher combien de bits tiennent dans une seconde.

#### Solution

La lecture $\Delta t$ affichée sur l’oscilloscope donne la durée de l’impulsion encadrée, correspondant à un bit.

$$
\boxed{T_{\mathrm{bit}} = 104{,}0\ \mu\mathrm{s}}
$$

Un bit occupant une durée $T_{\mathrm{bit}}$, le débit binaire est

$$
D = \frac{1}{T_{\mathrm{bit}}}
$$

Une microseconde vaut $10^{-6}\ \mathrm{s}$. Le quotient de 1 par $104{,}0 \times 10^{-6}$ donne

$$
\boxed{D \simeq 9{,}615 \times 10^{3}\ \mathrm{bits}\,\mathrm{s}^{-1}}
$$

### Q8

> [!INDICATION]
> Dans le DTR6, chercher la durée nominale la plus proche de la mesure. Lire la vitesse normalisée sur la même ligne.

> [!INDICATION]
> Compter tous les bits qui occupent la liaison pour livrer un octet de données. Raisonner avec des trames envoyées à la suite.

#### Solution

Dans ce signal binaire, chaque symbole transporte un bit. La valeur en bauds, qui compte les symboles transmis par seconde, a donc la même valeur numérique que le débit binaire. La durée de bit de $104{,}167\ \mu\mathrm{s}$ est la plus proche de la mesure. La ligne correspondante du DTR6 donne **9 600 bauds**, soit un débit binaire normalisé $D_n$ de 9 600 bits par seconde.

Pour chaque octet transmis, la liaison consacre huit intervalles aux données, un au départ et un à l’arrêt. Un octet de données occupe donc dix intervalles de bit. Pour des trames consécutives, on obtient

$$
D_{\mathrm{utile}} = \frac{D_n}{10}
$$

$$
\boxed{D_{\mathrm{utile}} = 960\ \text{octets par seconde}}
$$

> [!METHODE]
> Compter les bits de service dans la durée de transmission de la trame. Si la liaison marque des pauses entre deux trames, le nombre d’octets effectivement reçus par seconde diminue.

### Q9

> [!INDICATION]
> Compter les bits à 1 dans le masque. Ils désignent la partie réseau, qui reste identique dans les adresses demandées.

> [!INDICATION]
> Écrire les deux valeurs extrêmes de la partie hôte. Pour la capacité, partir du nombre total de combinaisons de ces bits et tenir compte des adresses réservées.

#### Solution

Une adresse IPv4 comporte quatre octets. Dans le masque `255.255.255.0`, chaque `255` représente huit bits à 1. Les trois premiers octets forment donc le préfixe de réseau, de longueur 24 bits. Le quatrième octet donne la partie hôte, longue de 8 bits.

| Adresse | Préfixe commun | Dernier octet en binaire | IPv4 |
| --- | --- | --- | --- |
| Réseau | `192.168.0` | `00000000` | **`192.168.0.0`** |
| Diffusion | `192.168.0` | `11111111` | **`192.168.0.255`** |

Chacun des huit bits d’hôte a deux valeurs possibles. Il y a donc $2^8$ combinaisons, parmi lesquelles les deux adresses du tableau sont réservées. La capacité maximale en adresses d’hôtes est

$$
N_{\mathrm{max}} = 2^{8} - 2
$$

$$
\boxed{N_{\mathrm{max}} = 254}
$$

On peut attribuer les adresses de `192.168.0.1` à `192.168.0.254`. **Le maximum est de 254 candélabres** si tous les hôtes du sous-réseau sont des candélabres.

### Q10

> [!INDICATION]
> Comparer les deux installations pour le même service d’éclairage. Examiner les coûts à la pose et à l’usage, les impacts sur le cycle de vie et les conséquences pour les piétons.

#### Solution

À la pose, l’autonomie évite de réaliser l’alimentation électrique depuis le réseau, ce qui peut réduire les travaux lorsque le chemin en est éloigné. Le panneau et la batterie augmentent le coût d’équipement. En exploitation, le soleil alimente localement l’éclairage et la batterie doit être remplacée en fin de vie. Le candélabre raccordé a un coût de branchement et consomme de l’électricité facturée. Le coût total dépend donc de la distance de raccordement, des équipements et des frais d’exploitation.

Le panneau exploite une ressource renouvelable au lieu de consommation. La fabrication et la fin de vie du panneau et de la batterie font partie de son bilan environnemental. Pour un candélabre raccordé, le bilan dépend notamment de la production de l’électricité consommée et des travaux de câblage. La comparaison porte sur la durée de vie de l’installation et sur le service rendu.

L’autonomie facilite l’éclairage d’un cheminement éloigné d’une alimentation électrique et permet d’éclairer pendant une coupure si la batterie est suffisamment chargée. En hiver, une recharge faible peut raccourcir l’éclairage et réduire le service aux piétons. Avec un réseau électrique alimenté, l’éclairage peut être maintenu sur la durée programmée indépendamment de l’ensoleillement local. La création du raccordement peut gêner les usagers pendant les travaux.

**Pour le chemin de la cité scolaire, le solaire facilite le déploiement. La sécurité des piétons suppose que l’autonomie soit suffisante aux heures de passage, alors que le calcul du 21 décembre donne 7 h 05 min à pleine puissance pour une exigence de 10 h.**

## Bilan

- Relier l’irradiation, la surface et le rendement pour estimer une production d’énergie. Pour calculer l’autonomie, utiliser l’énergie disponible dans la batterie et la puissance totale de la charge.
- Lire un chronogramme intervalle par intervalle, puis remettre les bits de données dans l’ordre de leurs poids. Les bits de départ et d’arrêt occupent du temps sur la liaison.
- En IPv4, commencer par localiser les bits d’hôte grâce au masque. Les combinaisons extrêmes donnent les adresses de réseau et de diffusion.
- Dans une comparaison de solutions, appuyer le service rendu sur un critère vérifiable. Ici, la durée d’éclairage est décisive pour la sécurité du chemin en hiver.
