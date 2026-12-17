# Bac technologique STI2D — 4 - Culture de végétaux et élevage en aquaponie - EE 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c04862f87a00533b362677af73e90a33458ebd90#diff-3b4a35c29b9eeb1ab8dfb3ab7b0fce663916b885b9a1f689eb21ac1e60754902) |

## Présentation du sujet

Cet oral de contrôle du baccalauréat STI2D, en ingénierie, innovation et développement durable, relève de l’enseignement spécifique Énergie et Environnement. La préparation dure une heure, calculatrice autorisée. Sur les vingt minutes d’interrogation, dix servent à exposer les conclusions de la préparation avant les questions de l’examinateur.

Une ferme des Bouches-du-Rhône souhaite passer à cinq stations aquaponiques, chacune prévue pour 70 kg de truites arc-en-ciel et 25 m² de culture. La pompe envoie l’eau chargée de déjections vers le bac de culture. Après traitement dans le bac, l’eau retourne au bassin par gravité. Il s’agit de vérifier le dimensionnement d’une station avant l’agrandissement.

La partie commune mobilise les piliers du développement durable, la densité d’élevage, la déformation d’une poutre, la logique booléenne et l’adressage IPv4. La partie spécifique relie le débit et la hauteur de refoulement au choix de la motopompe, puis aux puissances et aux rendements. Les calculs sont courts. La difficulté principale est de retrouver dans les DTR le critère ou le point de fonctionnement qui s’applique à chaque question.

En préparation, les Q2, Q3 et Q6 permettent d’obtenir rapidement des résultats. Repère ensuite les seuils du DTR2 et les axes du DTR10 pour les Q4 et Q8. Pour l’exposé, pars du circuit de l’eau, puis résume chaque validation avec une exigence et la valeur ou le comportement qui lui répond.

## Partie relative aux enseignements communs

Le DTR2 est le point de départ pour les exigences de capacité, de déformation et de commande. Les autres documents précisent comment l’installation doit les satisfaire. Pour un critère numérique, commence par mettre l’exigence et le résultat dans la même unité.

### Q1

> [!INDICATION]
> Cherche dans le DTR1 ce que l’installation change pour les ressources utilisées, pour la production et pour les relations entre exploitants.

#### Solution

Les trois piliers du développement durable sont les suivants.

- **Environnemental.** La mise en circuit fermé limite l’utilisation d’eau neuve et les changements d’eau massifs. Dans le bac de culture, des bactéries transforment l’ammoniaque présente dans les rejets en nitrites puis en nitrates. Les plantes assimilent les nitrates et d’autres nutriments, ce qui limite le recours aux fertilisants chimiques. L’eau ainsi traitée peut retourner au bassin.
- **Économique.** L’installation produit à la fois des poissons et des végétaux commercialisables. Le DTR1 indique une productivité piscicole équivalente à celle de la pisciculture et des rendements végétaux comparables, parfois supérieurs, à ceux de l’hydroponie, avec une récolte qui peut être plus rapide. Les économies d’intrants et la valeur ajoutée des produits de qualité favorisent l’exploitation économique. Le dossier indique que l’activité est éligible à des subventions du FEAMP.
- **Social.** Les producteurs peuvent se regrouper en coopératives. Ces organisations favorisent l’entraide et facilitent les démarches communes de certification.

> [!METHODE]
> Relie chaque argument à son effet. Une réduction des prélèvements d’eau concerne directement l’environnement. Une baisse des dépenses d’intrants a aussi un effet économique.

### Q2

> [!INDICATION]
> Divise la masse visée pour un bassin par la quantité de poissons que peut accueillir un mètre cube. Utilise la limite donnée dans la question.

#### Solution

La masse visée pour **un bassin** est de 70 kg, d’après le DTR2. La densité d’élevage $d$ est la masse des poissons divisée par le volume d’eau $V$.

$$d=\frac{m_{\mathrm{truites}}}{V}$$

À masse fixée, la densité diminue lorsque le volume augmente. Pour obtenir le plus petit volume admissible, on impose la densité limite $d_{\max}$ de $20\,\mathrm{kg\,m^{-3}}$.

$$V_{\min}=\frac{m_{\mathrm{truites}}}{d_{\max}}$$

$$\boxed{V_{\min}=3{,}5\,\mathrm{m^3}}$$

La division de 70 kg par 20 kg par mètre cube donne bien un volume. **Un bassin doit disposer d’au moins 3,5 m³ d’eau pour élever 70 kg de truites.**

### Q3

> [!INDICATION]
> Identifie les deux poutres dans le DTR3. Répartis la charge entre elles, puis relève dans le DTR2 la règle qui lie la flèche admissible à la longueur.

> [!INDICATION]
> Relève le déplacement maximal de la poutre simulée dans le DTR4. Compare les deux flèches dans la même unité.

#### Solution

Les deux poutres longitudinales se partagent la charge à parts égales, soit 1 250 kg par poutre. La flèche est le déplacement transversal de la poutre sous cette charge. Le DTR2 fixe son maximum admissible à un cinq-centième de la portée $L$.

$$W_{\max}=\frac{L}{500}$$

Avec $L$ de 8 m, on obtient

$$\boxed{W_{\max}=0{,}016\,\mathrm{m}}$$

Cette limite correspond à 16 mm. Dans le DTR4, la valeur indiquée au point de flèche maximale de la poutre est de 0,01491 m, soit 14,91 mm. Il reste 1,09 mm de marge avant la limite. **Le critère de flèche est satisfait pour chacune des deux poutres dans la configuration étudiée.**

> [!METHODE]
> Pour vérifier une déformation, cite la limite du cahier des charges, la valeur issue de la simulation et le sens de la comparaison. La masse supportée sert à identifier le cas de charge auquel s’applique la simulation.

### Q4

> [!INDICATION]
> Lis les deux conditions de commande dans le DTR2. Associe chaque seuil au capteur placé à cette hauteur dans le DTR6.

> [!INDICATION]
> Pour chacun des six niveaux d’eau représentés, reporte l’état des cinq capteurs en appliquant la convention du DTR5. Repère dans la table les lignes qui déclenchent chaque commande.

#### Solution

Le DTR2 prescrit de lancer le pompage lorsque l’eau atteint le **niveau haut**, repéré par cf1. Il prescrit l’arrêt lorsque l’eau passe **strictement sous le niveau 3/4**, repéré par cf2. D’après le DTR5, un capteur vaut 1 dès que l’eau atteint sa hauteur. À la limite 3/4 elle-même, cf2 vaut donc encore 1.

| Niveau le plus haut atteint | cf1 | cf2 | cf3 | cf4 | cf5 | SET | RESET |
|---|---:|---:|---:|---:|---:|---:|---:|
| Haut | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 3/4 | 0 | 1 | 1 | 1 | 1 | 0 | 0 |
| 1/2 | 0 | 0 | 1 | 1 | 1 | 0 | 1 |
| 1/4 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
| Bas | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| Aucun | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

On note $c_i$ l’état du capteur de numéro $i$. En logique booléenne, la juxtaposition représente un ET, le signe $+$ un OU et la barre une négation.

La ligne de mise en marche exige que les cinq flotteurs soient atteints. Cela donne

$$\boxed{\mathrm{SET}=c_1c_2c_3c_4c_5}$$

Les quatre lignes d’arrêt ont en commun cf1 et cf2 à 0. Les deux premières ont aussi cf4 et cf5 à 1 et couvrent les deux valeurs de cf3. Les deux dernières ont cf3 et cf4 à 0 et couvrent les deux valeurs de cf5. En réunissant les deux groupes, on obtient

$$\boxed{\mathrm{RESET}=\overline{c_1}\,\overline{c_2}\left(c_4c_5+\overline{c_3}\,\overline{c_4}\right)}$$

La position des flotteurs rend ces équations équivalentes aux commandes suivantes sur les six états de la table.

$$\mathrm{SET}=c_1$$

$$\mathrm{RESET}=\overline{c_2}$$

Entre les seuils, SET et RESET valent tous les deux zéro. La pompe reste en marche si le niveau a baissé depuis le haut. Elle reste à l’arrêt si le niveau remonte depuis une position sous 3/4.

> [!METHODE]
> Une commande à deux seuils utilise la mémoire de l’état de l’actionneur. Pour une même hauteur intermédiaire, le comportement dépend du dernier seuil franchi.

### Q5

> [!INDICATION]
> Repère dans le DTR7 les adresses des deux appareils nommés dans la question. Applique le même masque à chacune et compare les préfixes obtenus.

#### Solution

Le DTR7 indique 192.168.65.10/24 pour le contrôleur de la station 1 et 192.168.65.11/24 pour le poste de supervision. L’adresse de réseau s’obtient par un ET bit à bit entre l’adresse IPv4 et le masque. Les trois octets à 255 conservent les bits correspondants. L’octet à 0 annule tous les bits de la partie hôte.

| Appareil | Adresse de l’hôte | Masque | Adresse du réseau |
|---|---|---|---|
| Contrôleur de la station 1 | 192.168.65.10 | 255.255.255.0 | 192.168.65.0/24 |
| Poste de supervision | 192.168.65.11 | 255.255.255.0 | 192.168.65.0/24 |

Le préfixe réseau est commun et les parties hôtes 10 et 11 sont distinctes. Comme les deux appareils sont raccordés au même commutateur, **ils peuvent communiquer directement sur le réseau local**.

> [!PIEGE]
> Applique le masque aux deux adresses des appareils étudiés. Le schéma montre aussi les adresses d’autres équipements et celle du routeur côté Internet.

## Partie relative à l’enseignement spécifique

La chaîne part de l’alimentation du moteur et aboutit à l’eau refoulée. Le débit mesure le volume déplacé par unité de temps. La hauteur manométrique totale exprime en mètres de colonne d’eau l’énergie par unité de poids que la pompe doit fournir.

### Q6

> [!INDICATION]
> Suis les flèches du schéma. Pour chaque flux, identifie ce qui transporte la puissance entre les deux éléments reliés.

#### Solution

| Flux | Nature | Élément qui transmet la puissance |
|---|---|---|
| 1 | **Électrique** | L’alimentation du moteur, caractérisée par une tension et un courant |
| 2 | **Mécanique de rotation** | L’arbre entre moteur et pompe, caractérisé par un couple et une vitesse de rotation |
| 3 | **Hydraulique** | L’eau en sortie de pompe, caractérisée par un débit et une hauteur fournie |

Le moteur convertit la puissance électrique en puissance mécanique. La pompe utilise cette puissance mécanique pour fournir de la puissance au fluide.

### Q7

> [!INDICATION]
> Cherche dans le DTR2 combien de volumes de bassin la pompe doit faire circuler par heure. Utilise le volume d’eau imposé dans la question.

> [!INDICATION]
> Dans le DTR8, suis le trajet de refoulement du groupe immergé au bac de culture et relève les dénivelés verticaux à additionner.

#### Solution

L’exigence du DTR2 correspond à au moins deux volumes de bassin pompés en une heure. On note $n$ cette fréquence minimale de $2\,\mathrm{h^{-1}}$. Pour un volume d’eau $V$ de 4 m³, le débit minimal est

$$Q_{\min}=nV$$

$$\boxed{Q_{\min}=8\,\mathrm{m^3\,h^{-1}}}$$

Un mètre cube représente 1 000 litres et une heure représente 60 minutes. On convertit donc ce débit ainsi

$$Q_{\min}=\frac{8\times 1000}{60}\,\mathrm{L\,min^{-1}}$$

$$\boxed{Q_{\min}\approx133{,}3\,\mathrm{L\,min^{-1}}}$$

Dans le DTR8, les cotes verticales de 1,20 m et de 0,70 m se suivent du niveau du groupe immergé au niveau de refoulement. En les notant $h_1$ et $h_2$, on obtient

$$H_R=h_1+h_2$$

$$\boxed{H_R=1{,}90\,\mathrm{mCE}}$$

> [!PIEGE]
> Pour situer le point sur les courbes de pompe, convertis le débit dans l’unité de l’axe horizontal. Pour la hauteur de refoulement, les cotes utiles sont les dénivelés verticaux.

### Q8

> [!INDICATION]
> Utilise la relation du DTR9. Vérifie que les trois termes ajoutés sont exprimés en mètres de colonne d’eau.

> [!INDICATION]
> À la hauteur imposée dans l’énoncé, trace une horizontale sur le DTR10. Lis le débit à chaque intersection avec une courbe et compare-le au débit minimal de la Q7.

#### Solution

La hauteur manométrique totale couvre le dénivelé $H_R$, la perte de charge au refoulement $J_R$ et la hauteur de pression résiduelle $P_R$ demandée au point de livraison.

$$H_{\mathrm{MT}}=H_R+J_R+P_R$$

$$H_{\mathrm{MT}}=(1{,}90+2+6)\,\mathrm{mCE}$$

$$\boxed{H_{\mathrm{MT}}=9{,}90\,\mathrm{mCE}}$$

Pour la sélection, l’énoncé fixe la hauteur à 10 mCE. Sur le DTR10, à cette ordonnée, on relève un débit d’environ 150 L/min pour TOP5 et d’environ 80 L/min pour TOP4. Les courbes inférieures ne fournissent pas les 133,3 L/min demandés sous cette hauteur. **La référence TOP5 est la seule qui couvre le besoin.** La lecture de débit pour ce modèle est cohérente avec le point donné à la Q9, à 9 m³/h.

> [!METHODE]
> Un modèle convient si, à la hauteur imposée, son débit atteint au moins le débit demandé. La même vérification peut se lire à débit fixé en comparant la hauteur fournie et la hauteur demandée.

### Q9

> [!INDICATION]
> Repars du débit imposé dans cette question et exprime-le dans l’unité demandée par le DTR9.

> [!INDICATION]
> Pour remonter de l’eau jusqu’à l’alimentation électrique, applique à rebours le rendement de chaque convertisseur rencontré sur la chaîne de la Q6.

#### Solution

Le point de fonctionnement de l’énoncé correspond à 9 m³/h, soit 150 L/min, sous 10 mCE. Le DTR9 donne la puissance utile fournie à l’eau, avec $Q$ en litres par minute et $g$ de $9{,}81\,\mathrm{m\,s^{-2}}$.

$$P_p=\frac{QH_{\mathrm{MT}}g}{60}$$

$$P_p=\frac{150\times 10\times 9{,}81}{60}\,\mathrm{W}$$

$$\boxed{P_p\approx245\,\mathrm{W}}$$

Un rendement $\eta$ est le rapport de la puissance utile sur la puissance absorbée. À la pompe, la puissance utile est hydraulique et la puissance absorbée est celle de l’arbre. Avec le rendement de 0,40, cela donne

$$P_{\mathrm{arbre}}=\frac{P_p}{\eta_p}$$

$$P_{\mathrm{arbre}}\approx613\,\mathrm{W}$$

La puissance d’arbre est à son tour la puissance utile du moteur. Le moteur ayant un rendement de 0,85, on trouve, en gardant les valeurs intermédiaires avant arrondi

$$P_{\mathrm{am}}=\frac{P_{\mathrm{arbre}}}{\eta_m}$$

$$\boxed{P_{\mathrm{am}}\approx721\,\mathrm{W}}$$

> [!METHODE]
> Les rendements des deux convertisseurs en série se multiplient. Le rendement global vaut ici 34 %. On retrouve donc la puissance électrique en divisant la puissance hydraulique utile par 0,34.

### Q10

> [!INDICATION]
> Reprends chaque exigence étudiée et place en face la valeur ou le comportement obtenu. Relie ensuite le circuit d’eau aux arguments de développement durable du DTR1.

#### Solution

**La recirculation de l’eau et la valorisation des déjections rendent le projet pertinent sur le plan environnemental.** L’exploitation tire également parti de deux productions commercialisables. L’organisation en coopératives peut faciliter l’entraide et la certification. À la dimension prévue, les cinq stations offrent ensemble 125 m² de culture et visent une production de 350 kg de truites.

| Exigence examinée | Vérification par station |
|---|---|
| Élever 70 kg de truites | Avec le volume de calcul de 4 m³, on obtient 17,5 kg/m³, sous la limite de 20 kg/m³. Le plus bas niveau de fonctionnement doit conserver au moins 3,5 m³ d’eau. |
| Supporter le bac de culture | La flèche simulée de 14,91 mm reste sous la limite de 16 mm. |
| Commander la circulation | Les capteurs déclenchent le démarrage au niveau haut et l’arrêt sous le niveau 3/4. Le poste de supervision peut communiquer avec le contrôleur sur le réseau local. |
| Faire circuler l’eau vers le bac de culture | La TOP5 fournit environ 9 m³/h sous 10 mCE, au-dessus des 8 m³/h demandés. Le moteur absorbe environ 0,72 kW à ce point. |

**La structure respecte la limite de flèche, la commande respecte les seuils et la motopompe fournit un débit suffisant en marche.** La vérification de la densité d’élevage sur tout le cycle se fait au niveau d’eau le plus bas, où la masse de poissons est rapportée au plus petit volume d’eau.

La commande de la Q4 peut interrompre le pompage. Pour vérifier que deux volumes de bassin circulent en une heure, on divise les 8 m³ exigés par le débit de 9 m³/h donné en Q9.

$$t_{\min}=\frac{8\,\mathrm{m^3}}{9\,\mathrm{m^3\,h^{-1}}}$$

Il faut donc au moins **53 min 20 s de marche cumulée par heure**. Le dossier ne précise pas la durée des arrêts et ne permet donc pas de confirmer le volume effectivement pompé en une heure.

## Bilan

Pour les calculs de dimensionnement, commence par une exigence du dossier, indique la grandeur qui permet de la vérifier, puis compare dans une unité commune. En logique, construis la table à partir des états des flotteurs réellement atteignables et repère ce que la mémoire de marche conserve entre les seuils. En IPv4, applique le masque avant de comparer les réseaux.

Pour un autre sujet de pompage, retrouve d’abord le débit requis et construis la hauteur manométrique en ajoutant dénivelé, pertes et pression de livraison. Lis ensuite la courbe du groupe au point demandé. Quand tu calcules l’alimentation nécessaire, remonte la chaîne de puissance en utilisant les rendements et distingue la puissance hydraulique de la puissance électrique.
