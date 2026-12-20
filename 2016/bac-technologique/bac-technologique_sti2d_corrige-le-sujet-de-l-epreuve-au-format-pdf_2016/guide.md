# Bac technologique STI2D — Corrigé — Le sujet de l'épreuve au format Pdf 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2016/bac-technologique/bac-technologique_sti2d_corrige-le-sujet-de-l-epreuve-au-format-pdf_2016/guide.md) |

## Présentation du sujet

L'épreuve d'enseignements technologiques transversaux 16ET2D (4 h, coefficient 8, calculatrice autorisée) étudie une microcentrale située à Pagny-sur-Moselle, entre la Moselle et son canal latéral. Dans la première partie (3 h), vous suivez le projet depuis l'autorisation de prélèvement jusqu'au calcul de sa rentabilité, en passant par la structure, la chaîne d'énergie et la connexion de l'automate. Dans la seconde (1 h), vous étudiez comment le dégrilleur préserve le débit de la Kaplan.

Les deux parties sont indépendantes. Gardez le temps prévu pour chacune. Dans la première, avancez même si la construction statique vous arrête, car le DR3 fournit les charges de la vis pour dimensionner les micropieux. Les vitesses, les puissances, les adresses et les recettes sont des calculs indépendants de ce tracé. Dans la seconde, distinguez bien le diagramme de blocs, qui identifie les éléments du dégrilleur, du diagramme états-transitions, qui donne leur ordre de fonctionnement.

## Partie 1 — Comment augmenter la production d'une énergie renouvelable tout en préservant la biodiversité et en respectant la réglementation ?

**Rappels de cours** — Une variation relative se mesure par rapport à l'état initial. En hydraulique, la hauteur de chute et le débit caractérisent la ressource. La puissance réellement obtenue dépend du rendement de l'équipement et se lit ici sur l'abaque de la Kaplan.

### Q1.1

> [!INDICATION]
> Dans le DT1, rassemblez les puissances par année puis isolez la ligne hydraulique. Cherchez ensuite, dans les documents, des actions sur les ouvrages et des contraintes sur l'eau ou sur les espèces.

> [!INDICATION]
> Pour calculer une hausse relative, rapportez l'écart entre les puissances à la valeur de l'année de départ.

#### Solution

Le taux d'augmentation d'une puissance installée de $P_{2009}$ à $P_{2020}$ se calcule par $100(P_{2020}-P_{2009})/P_{2009}$.

| Domaine | Objectif | Puissance en 2009 | Puissance visée en 2020 | Hausse |
|---|---|---:|---:|---:|
| Énergies renouvelables | Développer la production d'électricité renouvelable | 41,3 GW | 61 GW | **47,7 %** |
| Hydraulique | Augmenter la production hydroélectrique | 25,3 GW | 28 GW | **10,67 %** |

Pour les renouvelables, les totaux proviennent de $25{,}3+2+5+0+9$ GW en 2009 et de $28+3+6+5+19$ GW en 2020. Les deux actions sont la création de nouvelles centrales et le suréquipement ou la modernisation des installations existantes. L'utilisation de l'eau du canal impose de préserver la qualité de l'eau, de respecter les débits réservés et de protéger les poissons, notamment les anguilles.

> [!METHODE]
> Pour la ligne hydraulique, le gain de 2,7 GW correspond à 10,67 % de la puissance de départ de 25,3 GW. Les gigawatts mesurent une puissance installée. La production sur une durée se mesure en unités d'énergie, par exemple en gigawattheures.

### Q1.2

> [!INDICATION]
> Sur la coupe DT2, repérez les deux surfaces libres. Cherchez la cote verticale qui les sépare et vérifiez son unité.

> [!INDICATION]
> Sur le DR1, vous connaissez la hauteur et le débit. Sur quelle courbe doit se trouver le point dont vous lisez l'ordonnée ?

#### Solution

Sur la coupe du DT2, la différence entre les deux niveaux d'eau est de **850 cm, soit 8,5 m**. Sur le DR1, mener la verticale issue de 8,5 m jusqu'à la courbe du débit maximal autorisé de $6{,}20\ \mathrm{m^3\,s^{-1}}$, puis projeter horizontalement sur l'axe des puissances. On lit une **puissance disponible d'environ 400 kW**. Le prélèvement à ce débit est autorisé si le débit dans le canal dépasse $25\ \mathrm{m^3\,s^{-1}}$.

> [!METHODE]
> Un abaque met en relation plusieurs variables. Ici les axes portent la hauteur et la puissance, et chaque courbe est repérée par son débit. Une fois le point placé, lisez la valeur recherchée par projection sur l'axe qui la porte. La précision est celle du graphique.

### Q1.3

> [!INDICATION]
> Reprenez le même abaque, cette fois avec une hauteur et une puissance connues. Repérez la courbe qui passe par leur intersection.

> [!INDICATION]
> Pour le débit que l'on peut affecter à la nouvelle unité, faites un bilan des prélèvements dans la limite réglementaire.

#### Solution

À l'intersection de la verticale de 8,5 m et de l'horizontale de 330 kW, le DR1 donne un débit utilisé d'environ **5,00 m³/s**. Le débit encore disponible dans la limite de l'autorisation vaut

$$Q_{\mathrm{disponible}}=Q_{\mathrm{max}}-Q_{\mathrm{Kaplan}}$$

$$\boxed{Q_{\mathrm{disponible}}=1{,}20\ \mathrm{m^3\,s^{-1}}}$$

> [!PIEGE]
> Les 400 kW lus pour la Kaplan correspondent au débit maximal de prélèvement. Le débit effectivement turbiné se lit à la puissance moyenne préconisée de 330 kW. C'est cet écart de fonctionnement qui laisse un débit exploitable par la vis.

### Q1.4

> [!INDICATION]
> Classez les critères du DT3 en deux groupes. Vérifiez d'abord les contraintes éliminatoires, puis les performances des solutions restantes.

> [!INDICATION]
> Testez séparément la hauteur de chute, le débit de la nouvelle unité et le passage des poissons.

#### Solution

Dans le DT3, Pelton, Kaplan, Francis et Banki sont classées comme non ichtyocompatibles. La turbine VLH est ichtyocompatible, mais sa plage de hauteurs (1,5 à 4,5 m) et de débits (10 à 27 m³/s) exclut le point de fonctionnement de la nouvelle unité.

**On choisit la vis hydrodynamique.** Ses plages de fonctionnement (1 à 10 m et 0 à 10 m³/s) contiennent le point étudié (8,5 m et 1,20 m³/s). Elle est ichtyocompatible et le rendement annoncé dans le tableau de choix est de 92 %.

> [!METHODE]
> Une solution passe le filtre seulement si elle vérifie l'ensemble des contraintes. La VLH satisfait le critère lié aux poissons mais sa plage d'utilisation ne contient ni la chute ni le débit du site. Pour le débit, prenez celui de la seconde unité.

### Q1.5

> [!INDICATION]
> Comparez la situation avant et après travaux. Vérifiez successivement le débit total, la puissance installée, le rendement annoncé et la protection des poissons.

#### Solution

L'ajout des 70 kW de la vis aux 330 kW de la Kaplan porte la puissance prévue à **400 kW**. Les deux unités prélèvent au total $5{,}00+1{,}20\ \mathrm{m^3\,s^{-1}}$, soit le plafond autorisé de **6,20 m³/s**. Le rendement annoncé de 92 % dans le comparatif satisfait le critère de sélection, fixé au-dessus de 90 %. Le passage des poissons reste possible par la vis ichtyocompatible. **Le choix répond aux objectifs techniques et environnementaux du dossier.**

> [!PIEGE]
> Le comparatif DT3 annonce 92 % pour la technologie retenue. Le DR4 utilise 0,90 comme rendement de vis dans son modèle de chaîne d'énergie. Identifiez le document associé à chaque valeur et distinguez la vis du système vis, multiplicateur et génératrice.

## Comment implanter la nouvelle unité hydroélectrique dans la digue sans la fragiliser ?

**Rappels de cours** — Pour un solide au repos, la somme des forces et celle des moments sont nulles. La force qu'un palier exerce sur la vis est opposée à celle que la vis exerce sur le palier. Pour obtenir les charges reprises par les micropieux, projetez les efforts sur la verticale.

### Q1.6

> [!INDICATION]
> Repérez la direction de l'axe de la vis dans le DT5. Cherchez, pour chacun des deux paliers, si la composante de force suivant cet axe peut exister.

#### Solution

En A, le guidage est une **liaison linéaire annulaire d'axe $\vec x_1$**. Elle laisse libre la translation axiale et transmet seulement des composantes de force transversales. En B, le guidage est une **liaison rotule de centre B**. Elle bloque les translations et peut notamment transmettre une composante selon $\vec x_1$. **Le palier B reprend donc l'effort axial.**

> [!METHODE]
> Le modèle de liaison parfaite relie les mouvements autorisés aux actions transmissibles. Un guidage qui laisse libre la translation axiale ne s'oppose pas à cette translation et ne transmet donc pas de force axiale.

### Q1.7

> [!INDICATION]
> Isolez la vis et recensez les trois actions. Avec deux supports connus, comment déterminer le troisième à partir de l'équilibre des moments ?

> [!INDICATION]
> Dans la construction au point D, partez de l'action dont vous connaissez le support, le sens et l'intensité. Fermez ensuite le polygone en utilisant les deux directions de réaction.

#### Solution

Isolons la vis. Elle est en équilibre sous les actions des paliers en A et B et sous la résultante $\vec R$ du poids et de l'eau appliquée en G. Les trois supports sont concourants. Le point I est l'intersection du support de $\vec R$ et de la droite menée par A selon $\vec y_1$. Le support de l'action en B est donc $(IB)$.

À partir de D, tracer $\vec R$ à l'échelle du DR2, soit une longueur $172/38$ cm, environ 4,53 cm. Par l'extrémité de $\vec R$, mener la parallèle à $(IB)$. Son intersection avec la parallèle à $\vec y_1$ passant par D ferme le triangle des forces. Dans l'orientation de la vue du DR2, on obtient les actions suivantes sur la vis.

| Action sur la vis | Point | Support et sens | Intensité | Composante verticale vers le haut |
|---|---|---|---:|---:|
| Poids et eau | G | Direction de $\vec R$, vers le bas et la droite | 172 kN | |
| Palier A | A | Selon $\vec y_1$, vers le haut et la droite | **55 kN** | **46 kN** |
| Palier B | B | Selon $(IB)$, vers le haut et la gauche | **144 kN** | **119 kN** |

Les actions de la vis sur les paliers ont les mêmes supports et intensités, avec des sens opposés. Les paliers subissent donc les composantes verticales **46 kN en haut et 119 kN en bas, dirigées vers le bas**.

> [!METHODE]
> Prendre les moments en I élimine les deux forces dont les supports y passent. Pour fermer l'équilibre des moments, le troisième support doit aussi passer par I. Ensuite, la mesure du triangle donne la norme de chaque force, et la projection sur la verticale donne la charge utile pour le calcul des micropieux.

### Q1.8

> [!INDICATION]
> Isolez le béton armé dans la coupe B-B. Décomposez la section en rectangles sans compter deux fois les coins du U.

> [!INDICATION]
> Quelle grandeur du DT6 faut-il multiplier par une surface pour obtenir une charge par mètre ?

#### Solution

La section de béton armé comprend deux voiles et un fond. En exprimant les dimensions de la coupe B-B en mètres, on trouve

$$S=2(2{,}50+0{,}15)\times0{,}30+3{,}40\times0{,}30$$

$$S=2{,}61\ \mathrm{m^2}$$

Le poids linéique est le produit de la section par le poids volumique $\gamma_{\mathrm{béton}}$, égal à 25 kN/m³.

$$p_{\mathrm{auge}}=\gamma_{\mathrm{béton}}S$$

$$\boxed{p_{\mathrm{auge}}=65{,}25\ \mathrm{kN\,m^{-1}}}$$

> [!PIEGE]
> Le DT6 fournit un poids volumique en kN/m³. Avec une section en m², le produit est déjà un poids par mètre. Le facteur de pesanteur intervient seulement dans la conversion d'une masse volumique en poids volumique.

### Q1.9

> [!INDICATION]
> Complétez d'abord la ligne de l'auge en multipliant le poids par mètre par la longueur. Appliquez ensuite la clé de répartition indiquée sous le DR3.

> [!INDICATION]
> Faites la somme de chaque colonne de charge pour retrouver le total et les valeurs sur les deux appuis.

#### Solution

Le poids de l'auge de longueur $L$ est $P_{\mathrm{auge}}=p_{\mathrm{auge}}L$. Avec une longueur de 15,81 m, il vaut environ 1 032 kN. La convention du DR3 affecte un tiers à l'appui haut, soit 344 kN, et deux tiers à l'appui bas, soit 688 kN.

| Poste du DR3 | Charge verticale (kN) | Appui haut (kN) | Appui bas (kN) |
|---|---:|---:|---:|
| Action de la vis sur la structure | 164 | 46 | 119 |
| Bac métallique | 38 | 13 | 25 |
| Auge en béton armé | 1 032 | 344 | 688 |
| Béton de scellement du bac | 506 | 169 | 337 |
| Eau dans la vis | 185 | 62 | 123 |
| Structure et eau à l'appui haut | 466 | 466 | 0 |
| Structure et eau à l'appui bas | 208 | 0 | 208 |
| **Total retenu** | **environ 2 600** | **1 100** | **1 500** |

La somme de la colonne des charges vaut 2 599 kN avec les valeurs affichées. La ligne « action de la vis » est déjà renseignée au DR3 : 164 kN, dont 46 kN en appui haut et 119 kN en appui bas. C'est la projection verticale de la résultante $\vec R$ du poids et de l'eau (172 kN, DR2). Les deux projections relevées au DR2, 46 kN et 119 kN, donnent 165 kN à l'arrondi près.

> [!METHODE]
> Additionnez les charges en kN après avoir appliqué les deux parts à l'auge. Les autres postes ont déjà leur propre répartition dans le DR3. Gardez des chiffres intermédiaires tant que possible lors des calculs à partir d'une lecture graphique.

### Q1.10

> [!INDICATION]
> Dans le DT7, repérez le passage de la charge limite à la charge admissible. Recopiez l'expression avec ses coefficients avant de remplacer la charge limite par sa valeur.

#### Solution

Pour un micropieu de diamètre 200 mm et de profondeur 18,50 m, le DT7 donne

$$Q_{\max}=\frac{0{,}7Q_{\mathrm{su}}}{1{,}40}$$

Avec $Q_{\mathrm{su}}=629\ \mathrm{kN}$, on obtient **314,5 kN par micropieu**, soit environ **315 kN**.

### Q1.11

> [!INDICATION]
> Placez-vous successivement à l'appui haut et à l'appui bas. À chaque appui, cherchez le premier nombre entier de micropieux dont la capacité couvre sa charge.

#### Solution

Pour chaque appui, le nombre entier minimal de micropieux est l'arrondi par excès du quotient de sa charge par la capacité d'un micropieu.

| Appui | Quotient à partir de 314,5 kN | Nombre minimal |
|---|---:|---:|
| Haut | $1\,100/314{,}5\approx3{,}50$ | **4** |
| Bas | $1\,500/314{,}5\approx4{,}77$ | **5** |

**Neuf micropieux suffisent au calcul des charges axiales verticales.** Les dix prévus suffisent donc : l'implantation ne fragilise pas la digue, dès lors que la répartition assure au moins quatre micropieux en haut et cinq en bas.

> [!PIEGE]
> Le total général sert à vérifier le bilan des charges. Pour dimensionner les appuis, comparez séparément chaque charge à la capacité du groupe de micropieux qui la reprend. Un pieu supplémentaire en haut ne compense pas un manque en bas.

## Comment exploiter l'énergie de la rotation lente de la vis hydrodynamique ?

**Rappels de cours** — La puissance mécanique de rotation est le produit du couple par la vitesse angulaire. Le rendement d'un bloc est le rapport de sa puissance utile de sortie à sa puissance d'entrée. Pour des blocs en série, les rendements se multiplient.

### Q1.12

> [!INDICATION]
> Suivez les flèches du DR4 de la ressource jusqu'au réseau. À chaque liaison, repérez ce qui circule réellement et précisez sa nature.

#### Solution

| Connexion du DR4 | Nature de l'énergie transportée |
|---|---|
| Eau → vis hydrodynamique | Hydraulique |
| Vis → multiplicateur | Mécanique de rotation |
| Multiplicateur → génératrice | Mécanique de rotation |
| Génératrice → transformateur | Électrique alternative triphasée |
| Transformateur → réseau | Électrique alternative triphasée |

> [!METHODE]
> Le multiplicateur modifie la vitesse et le couple, avec des pertes, tout en transmettant une énergie mécanique de rotation. La génératrice change la nature du flux. Le transformateur change le niveau de tension du flux électrique alternatif.

### Q1.13

> [!INDICATION]
> Relevez la vitesse et la puissance utiles dans le DT6. Convertissez la vitesse en radians par seconde avant d'utiliser la relation entre puissance et couple.

#### Solution

En sortie de vis, le DT6 donne **$P_V=85{,}79\ \mathrm{kW}$** et **$N_V=25{,}25\ \mathrm{tr\,min^{-1}}$**. La vitesse angulaire et le couple s'en déduisent.

$$\omega_V=\frac{2\pi N_V}{60}$$

$$\omega_V\approx2{,}644\ \mathrm{rad\,s^{-1}}$$

$$C_V=\frac{P_V}{\omega_V}$$

$$\boxed{C_V\approx32{,}4\ \mathrm{kN\,m}}$$

> [!METHODE]
> Une révolution correspond à $2\pi$ radians et une minute à 60 secondes. Pour obtenir le couple en N·m, utilisez la puissance en watts. Avec le nombre exprimé en kilowatts, le résultat est en kN·m.

### Q1.14

> [!INDICATION]
> Repérez dans le DT8 le tableau à six pôles, puis la ligne correspondant à la puissance choisie. Lisez les valeurs dans les colonnes de la vitesse et du rendement.

#### Solution

Pour la génératrice asynchrone triphasée de 75 kW à six pôles, le DT8 donne le **rendement nominal de 93,7 %** et la **vitesse nominale de 1 018 tr/min** à reporter dans le DR4.

> [!PIEGE]
> L'intitulé du tableau mentionne 1 000 tr/min, vitesse synchrone à 50 Hz pour six pôles. La vitesse de 1 018 tr/min est celle de la ligne de fonctionnement en génératrice. C'est cette dernière qui fixe la vitesse de sortie du multiplicateur.

### Q1.15

> [!INDICATION]
> Identifiez l'arbre menant et l'arbre mené. Vérifiez le sens du rapport à partir du mot « multiplicateur ».

#### Solution

La vitesse de sortie du multiplicateur est la vitesse nominale de la génératrice. Avec la convention sortie sur entrée, le rapport est

$$r=\frac{N_N}{N_V}$$

$$\boxed{r\approx40{,}3}$$

> [!METHODE]
> Avec la convention sortie sur entrée, un multiplicateur de vitesse a un rapport supérieur à un. Les deux vitesses sont exprimées dans la même unité, ce qui rend le rapport sans dimension.

### Q1.16

> [!INDICATION]
> Repérez les deux conversions entre la sortie de la vis et la sortie de la génératrice. Pour chacune, utilisez la puissance d'entrée du bloc et son rendement.

#### Solution

En partant de la puissance mécanique utile de la vis, on applique les rendements du multiplicateur et de la génératrice.

$$P_G=P_V\eta_M\eta_G$$

$$P_G=85{,}79\times0{,}874\times0{,}937\ \mathrm{kW}$$

$$\boxed{P_G\approx70{,}3\ \mathrm{kW}}$$

Le multiplicateur porte la rotation de la vis à la vitesse nominale de la génératrice. **La puissance électrique en sortie de génératrice atteint les 70 kW attendus.**

> [!METHODE]
> Les 85,79 kW du DT6 sont déjà la puissance utile en sortie de vis. Les multiplier de nouveau par le rendement de la vis ferait compter ses pertes deux fois. Le rendement du transformateur intervient plus en aval que la sortie demandée.

## Comment gérer à distance la production totale d'énergie de la nouvelle centrale ?

**Rappels de cours** — Le Wi-Fi décrit la liaison locale sans fil. Le masque IPv4 identifie la partie réseau de l'adresse, puis le test de connectivité vérifie qu'un autre équipement répond sur ce réseau.

### Q1.17

> [!INDICATION]
> Suivez précisément la liaison entre la carte réseau de l'API de la vis et la box. L'architecture représente aussi d'autres liaisons, dont celle du smartphone.

#### Solution

La carte réseau de l'automate programmable industriel (API) de la vis communique avec la box par **Wi-Fi**.

### Q1.18

> [!INDICATION]
> Écrivez chaque octet de l'adresse sur huit bits. Appliquez le masque par ET logique et comparez l'adresse réseau obtenue à celle du site.

#### Solution

L'adresse réseau s'obtient en appliquant un ET logique bit à bit entre l'adresse IPv4 et le masque.

| Donnée | Binaire | Décimal |
|---|---|---|
| Adresse de l'API | `11000000.10101000.00000010.00110010` | `192.168.2.50` |
| Masque | `11111111.11111111.11111111.00000000` | `255.255.255.0` |
| Résultat du ET | `11000000.10101000.00000010.00000000` | `192.168.2.0` |

**L'adresse appartient à `192.168.2.0/24`.** Le réseau de l'installation est `192.168.1.0/24`, donc l'API est dans un autre sous-réseau.

> [!METHODE]
> Avec un masque /24, les trois premiers octets sont conservés et le dernier est mis à zéro. Le troisième octet suffit donc à expliquer ici le résultat du test d'appartenance.

### Q1.19

> [!INDICATION]
> Déterminez ce qui peut varier dans une adresse du sous-réseau. Écartez ses deux adresses réservées, puis les adresses des équipements déjà raccordés.

#### Solution

La plage d'adresses attribuables est **`192.168.1.1` à `192.168.1.254`**. L'adresse `192.168.1.0` identifie le réseau et `192.168.1.255` sert à la diffusion. La box, la Kaplan, le dégrilleur, le poste et l'imprimante occupent respectivement les adresses de fin `.1`, `.10`, `.20`, `.30` et `.40`. On peut attribuer **`192.168.1.50`** à l'API de la vis, avec le masque `255.255.255.0`.

> [!PIEGE]
> Une adresse peut être dans le bon sous-réseau et déjà être utilisée. Après le calcul de la plage d'hôtes, vérifiez la disponibilité sur le schéma du réseau.

### Q1.20

> [!INDICATION]
> Lisez la ligne des statistiques de la capture. Quel équipement lance le test, et qu'établit exactement la réception des réponses ?

#### Solution

Quatre paquets sont envoyés, quatre réponses sont reçues et la perte est nulle. Les temps de réponse vont de 1 à 4 ms. **Le poste atteint l'API sur le réseau local.** Cette connectivité rend possible la supervision depuis le poste si le service de commande est disponible. Pour une gestion depuis l'extérieur, l'accès de l'application à l'API reste à vérifier séparément.

> [!METHODE]
> Une réponse au ping valide des échanges IP entre les deux points testés. La vérification du démarrage et de l'arrêt à distance demande un essai de la commande depuis les points d'accès envisagés.

## L'investissement engagé est-il rentable, l'entreprise viable et le choix technologique vivable ?

**Rappels de cours** — L'énergie est facturée en kWh et se distingue de la puissance en kW. Le tarif par kWh permet de convertir un supplément de production en recette annuelle. Le retour simple compare une dépense initiale à un gain annuel net.

### Q1.21

> [!INDICATION]
> Calculez le supplément de production pour chaque saison. Notez quelles primes s'appliquent en été et lesquelles s'appliquent en hiver.

> [!INDICATION]
> Convertissez les centimes d'euro en euros avant de faire la somme des recettes saisonnières.

#### Solution

Pour chaque saison, on soustrait la production avant travaux à celle après travaux. Le tarif d'été comprend le tarif de base et la prime de petite installation. Le tarif d'hiver ajoute la prime de régularité.

| Saison | Après travaux (kWh) | Avant travaux (kWh) | Surcroît (kWh) | Tarif (€/kWh) |
|---|---:|---:|---:|---:|
| Été | 1 857 936 | 1 591 152 | **266 784** | 0,0857 |
| Hiver | 1 449 672 | 1 264 680 | **184 992** | 0,1025 |

Avec les tarifs $t_{\mathrm{été}}$ et $t_{\mathrm{hiver}}$, la recette annuelle supplémentaire est

$$G=\Delta E_{\mathrm{été}}t_{\mathrm{été}}+\Delta E_{\mathrm{hiver}}t_{\mathrm{hiver}}$$

$$G=266\,784\times0{,}0857+184\,992\times0{,}1025$$

**La recette supplémentaire est de 41 825,07 € par an.**

> [!PIEGE]
> Le tarif de base de 6,07 c€/kWh vaut 0,0607 €/kWh. La prime de petite installation s'ajoute toute l'année. La prime de régularité est réservée à l'hiver, d'où deux tarifs distincts.

### Q1.22

> [!INDICATION]
> Déterminez ce que l'exploitant doit financer une fois les aides déduites et ce que lui rapporte l'installation chaque année après entretien.

> [!INDICATION]
> Vérifiez l'unité du quotient puis comparez-la au seuil économique donné dans le sujet.

#### Solution

Après 40 % de subventions, l'investissement net vaut $595\,000\times0{,}60$, soit 357 000 €. La recette supplémentaire diminuée des 1 000 € d'entretien représente un gain net de 40 825,07 € par an.

$$T=\frac{\text{investissement net}}{\text{gain annuel net}}$$

$$T\approx8{,}74\ \mathrm{ans}$$

**Le retour sur investissement est d'environ 9 ans**, sous le seuil de 13 ans fixé dans l'énoncé. La rentabilité satisfait le critère du dossier.

> [!METHODE]
> Exprimez le coût initial restant en euros et le gain net en euros par an. Le quotient donne un nombre d'années. Le critère imposé porte sur le retour simple, avec une recette annuelle supposée constante.

### Q1.23

> [!INDICATION]
> Vérifiez que les productions comparées correspondent à la même quantité d'électricité. Dans chaque catégorie, comparez les deux barres, puis mobilisez le résultat du calcul économique.

#### Solution

Pour une même quantité d'électricité, la production par la vis présente des valeurs plus faibles que le mix électrique français sur les huit indicateurs du graphique, notamment la consommation d'énergie non renouvelable, l'effet de serre et l'écotoxicité aquatique. Avec un retour sur investissement d'environ 9 ans, **l'ajout de la vis est justifié sur les plans économique et environnemental dans le cadre de l'étude**.

> [!METHODE]
> Le graphique permet une comparaison à service rendu égal, ici une même quantité d'électricité. Les résultats valent pour les indicateurs et les solutions comparés dans cette étude.

## Partie 2 — Comment garantir un débit d'eau nécessaire au bon fonctionnement de l'unité de production initiale (type Kaplan) ?

**Rappels de cours** — Une sonde linéaire associe un courant à un niveau d'eau. Le cycle de nettoyage commence par une condition sur la différence des niveaux. Au cours du cycle, les capteurs de position des vérins et une temporisation commandent les transitions.

### Q2.1

> [!INDICATION]
> Repérez ce que la grille arrête, puis expliquez l'effet d'une accumulation de déchets sur le passage de l'eau. Associez chaque rôle au bon équipement.

#### Solution

La **grille** retient les déchets et bloque l'accès des poissons à la turbine Kaplan, pour laquelle le dossier indique une mortalité directe de 70 %. Le **dégrilleur** enlève les déchets accumulés sur la grille afin de maintenir le débit d'eau vers la turbine.

> [!METHODE]
> Quand la grille se colmate, l'écoulement est davantage freiné et l'eau tend à s'accumuler en amont. L'écart de niveau de part et d'autre fournit alors un signal de déclenchement pertinent.

### Q2.2

> [!INDICATION]
> Distinguez les organes qui mesurent, déplacent, retiennent ou supportent. Pour les deux vérins, utilisez les repères du bras et du balancier sur le schéma du DT11.

#### Solution

| Fonction sur le DR6 | Bloc à identifier |
|---|---|
| Mesurer les niveaux d'eau de part et d'autre de la grille | Sonde de niveau, en deux exemplaires |
| Retenir les déchets et bloquer les poissons | Grille |
| Saisir les déchets | Râteau |
| Ouvrir et fermer le balancier OF | Vérin A |
| Monter et descendre le bras M/D | Vérin B |
| Recueillir les déchets | Bac de réception |
| Supporter le bras et guider le râteau | Bâti |

> [!PIEGE]
> Sur le diagramme de blocs, des pièces voisines dans le mécanisme peuvent rendre des services différents. Le râteau retire les déchets de la grille, puis le bac reçoit les déchets. Repérez séparément le vérin qui actionne le balancier et celui qui actionne le bras.

### Q2.3

> [!INDICATION]
> Dans le DT12, commencez par conserver seulement les relevés où le dégrilleur est actif. Cherchez ensuite le plus petit écart entre les deux courants.

> [!INDICATION]
> Convertissez les courants de ce relevé avec la pleine échelle de la sonde, puis écrivez la condition qui déclenche le cycle.

#### Solution

**a)** Les relevés avec dégrilleur actif sont les relevés 3, 11, 13 et 16. Les différences de courant correspondantes valent respectivement 1,6 mA, 1,8 mA, 2,1 mA et 1,9 mA. Le minimum correspond au relevé 3, soit **18,3 mA pour la sonde 1** et **16,7 mA pour la sonde 2**.

**b)** Pour une échelle de 0 à 2 m correspondant à 0 à 20 mA, avec $I$ en mA et $H$ en m, on a

$$H=\frac{2}{20}I$$

$$H_{\mathrm{S1}}=1{,}83\ \mathrm m$$

$$H_{\mathrm{S2}}=1{,}67\ \mathrm m$$

**c)** La différence au déclenchement est de 0,16 m. La condition à reporter dans le diagramme est

$$\boxed{H_{\mathrm{S1}}-H_{\mathrm{S2}}\geq 0{,}16\ \mathrm m}$$

> [!METHODE]
> On peut contrôler le seuil sur les autres relevés. Les deux écarts les plus élevés en fonctionnement inactif valent 1,5 mA et correspondent aux relevés 2 et 12. Ils restent sous la différence de 1,6 mA choisie parmi les relevés actifs.

### Q2.4

> [!INDICATION]
> Suivez le cycle du DT11 à partir de la position haute fermée. Recopiez les actions des vérins dans l'ordre des transitions et repérez les barres qui marquent des actions parallèles.

#### Solution

La position de repos est la position haute fermée, avec la tige A sortie et la tige B rentrée. Lorsque l'écart de niveaux atteint le seuil, le cycle s'enchaîne comme suit.

| Étape du DR8 | Action des vérins et condition de passage |
|---|---|
| 1 | Rentrer la tige A jusqu'à sa position intermédiaire. |
| 2 et 3 | En parallèle, continuer à rentrer A et sortir B. |
| 4 | Une fois A rentrée, continuer de sortir B. |
| 5 | Une fois B sortie, sortir A pour mettre le râteau en appui. |
| 6 et 7 | Après 5 s d'appui, poursuivre la sortie d'A et rentrer B en parallèle. |
| Repos | Retour lorsque A est sortie et B rentrée. |

> [!PIEGE]
> Une condition sur une flèche déclenche un changement d'état. Une instruction dans une case commande un mouvement. La barre de divergence lance deux actions en parallèle et la barre de convergence les réunit avant la transition suivante.

### Q2.5

> [!INDICATION]
> Sur les cartes du DT14, repérez le coefficient de sécurité le plus faible et la contrainte la plus forte. Utilisez le formulaire pour remonter à la limite élastique.

> [!INDICATION]
> Comparez ensuite les matériaux du DT13 en tenant compte de leur résistance mécanique et du milieu d'utilisation.

#### Solution

Le DT14 donne un coefficient de sécurité minimal de **6,14** et une contrainte maximale de von Mises de **44,91 MPa**. Avec $\sigma_{\mathrm{pe}}=\sigma_{\max}$, la définition de la limite pratique conduit à

$$\sigma_{e,\min}=C_S\sigma_{\max}$$

$$\sigma_{e,\min}\approx275{,}7\ \mathrm{MPa}$$

**On retient l'acier inoxydable du DT13**. Sa limite élastique de 280 MPa satisfait la valeur minimale calculée, et sa résistance à la corrosion est adaptée au milieu humide.

> [!METHODE]
> À coefficient de sécurité fixé, la contrainte de calcul doit rester au plus égale à la limite pratique. L'acier inoxydable à 280 MPa dépasse ici la limite élastique minimale calculée. Le choix final prend aussi en compte les contacts répétés avec l'eau.

### Q2.6

> [!INDICATION]
> Comparez la valeur mesurée et le déplacement maximal simulé au même endroit. Relisez l'hypothèse adoptée pour estimer l'effort lors de la remontée.

#### Solution

La mesure réelle à l'extrémité de la tige vaut **0,3 mm**. Le déplacement maximal simulé est **0,2735 mm**, sous un effort de 40 kN et avec des frottements négligés. Durant la remontée, les frottements s'opposent au mouvement et peuvent accroître l'effort transmis à la tige. Dans le domaine élastique, **un effort de traction plus élevé explique un allongement réel supérieur à celui du modèle**.

> [!METHODE]
> En traction élastique et pour une même tige, un effort plus élevé produit un allongement plus élevé. La différence mesurée est cohérente avec les frottements omis dans le calcul. Les valeurs fournies ne permettent pas de mesurer séparément leur contribution.

### Q2.7

> [!INDICATION]
> Reliez le déclenchement, le cycle mécanique et le résultat du dimensionnement de la tige à l'objectif de débit.

#### Solution

Les deux sondes détectent l'encrassement par l'écart de niveau. À partir du seuil de 0,16 m, le cycle du râteau évacue les déchets et rétablit le passage de l'eau à travers la grille. Le matériau de la tige satisfait le critère de résistance de la simulation. **Le système répond à l'objectif de maintenir un débit suffisant vers la turbine Kaplan.**

## Bilan

La production de la vis, environ 70,3 kW à la sortie de la génératrice, est vérifiée en suivant les conversions de puissance une à une. Pour transposer la méthode, recommencez aux Q1.2 à Q1.4 avec un autre couple hauteur-débit sur l'abaque, puis identifiez quels étages de Q1.13 à Q1.16 seraient touchés par un changement de rendement.

En statique, reprenez Q1.7 en nommant le système isolé et le sens de chaque force. Comparez ensuite son opposée à la force utilisée pour les appuis aux Q1.9 à Q1.11. En économie, refaites Q1.21 et Q1.22 en conservant les deux tarifs et en calculant séparément coût net et gain annuel net.

Pour le dégrilleur, refaites le passage des courants au seuil puis la lecture des actions parallèles aux Q2.3 et Q2.4. Comparez enfin les conditions de l'essai et de la simulation avant d'interpréter une différence de déplacement aux Q2.5 et Q2.6.
