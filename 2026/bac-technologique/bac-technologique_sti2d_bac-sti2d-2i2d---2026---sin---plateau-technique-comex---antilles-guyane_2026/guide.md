# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - SIN - Plateau technique COMEX - Antilles Guyane 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7150fe301d5e1eeef21c4995a7d569af8b2e0530#diff-207f289f239bf8ff11aecc26029a65321da8b30a13a12f3a58344c0c37346453) |

## Présentation du sujet

L’épreuve 26-2D2IDSINAG1 dure **3 h 30** et comporte **42 questions**. La calculatrice est autorisée en mode examen actif ou, pour le type collège, sans mémoire. Les deux parties se traitent sur des copies séparées, dans l’ordre de son choix. Les documents réponses DR1, DR2 et DRS1 sont à rendre, même vierges.

- **Partie commune (14 points, 2 h 30 indicatives).** Les parties 1 et 2 font établir un bilan de fonctionnement et dimensionner le stockage vidéo. Les parties 3 et 4 vérifient les charges, la rigidité du rail et l’épaisseur de béton sous les bassins. Les notions mobilisées sont les conversions, l’énergie, le débit d’information, la flexion et la pression.
- **Enseignement spécifique SIN (6 points, 1 h indicative).** Les parties A à C traitent de l’adressage IPv4 et du DHCP, de la conversion analogique-numérique et du décodage de deux trames Ethernet portant les mesures de pression.

La difficulté tient surtout au repérage des données dans plusieurs documents. Les calculs directs de Q1.1, Q2.3, Q3.3, Q4.2, QA.3 et QB.3 sont de bons points d’appui. Garder du temps pour reporter les valeurs dans les documents réponses et pour repérer les octets sur DRS1. Pour travailler avec ce guide, ouvrir une indication lors d’un blocage, reprendre le calcul, puis comparer sa démarche à la solution.

## Partie commune — Plateau technique d’essais et d’entraînement de la Compagnie Maritime d’Expertises (COMEX)

## Partie 1 — Quelle est la meilleure solution pour valoriser l’eau des petits bassins ?

Les deux options se comparent sur un même périmètre, celui d’un bassin pendant une année. Une consommation d’énergie s’obtient en multipliant la puissance par la durée cumulée de fonctionnement. Une masse de CO₂ s’obtient en multipliant chaque quantité consommée par le facteur d’émission qui lui correspond.

### Q1.1

> [!INDICATION]
> Relever dans DT1 les deux dimensions horizontales d’un petit bassin. Utiliser la hauteur d’eau donnée dans la question pour compléter le volume.

#### Solution

DT1 donne une longueur de 8 m et une largeur de 4 m. Pour un petit bassin, on multiplie ces deux cotes par la hauteur d’eau de 3,75 m.

$$
V = L \times l \times h
$$

$$
\boxed{V = 120\,\mathrm{m^3}}
$$

> [!PIEGE]
> Le calcul porte d’abord sur un bassin. DT1 donne la profondeur totale de la cuve. La cote verticale du volume rempli vient du texte de Q1.1.

### Q1.2

> [!INDICATION]
> Identifier l’unité de volume utilisée par le prix et celle utilisée par le facteur d’émission. Faire les deux calculs pour un remplissage avant de passer à l’année.

#### Solution

Le coût d’un remplissage est le produit du volume par le prix unitaire.

$$
C_{\text{remplissage}} = V \times c_{\text{eau}}
$$

$$
C_{\text{remplissage}} = 531{,}60\,\text{euros}
$$

Le volume représente 120 000 L. Avec un facteur d’émission de 0,13 g par litre, on obtient

$$
m_{\text{remplissage}} = 120\,000 \times 0{,}13\,\mathrm{g}
$$

$$
m_{\text{remplissage}} = 15{,}6\,\mathrm{kg}
$$

À raison d’un remplissage par essai et de deux essais par an, le coût et la masse de $\mathrm{CO_2}$ par bassin sont

$$
\boxed{C_{\text{an}} = 1\,063{,}20\,\text{euros}}
$$

$$
\boxed{m_{\text{an}} = 31{,}2\,\mathrm{kg}}
$$

> [!METHODE]
> Comme 1 m³ contient 1 000 L et 1 kg contient 1 000 g, le facteur de 0,13 g par litre peut aussi s’exprimer en 0,13 kg par mètre cube. Cela permet de garder le même volume pour le coût et pour les émissions.

### Q1.3

> [!INDICATION]
> Pour chaque mois à compléter, placer sa température moyenne de DT2 dans une tranche de DT3 et lire le nombre de cycles correspondant.

#### Solution

Pour chaque mois, on repère la tranche de traitement de DT3 qui contient la température moyenne donnée par DT2. En avril et en novembre, les températures de 14,2 °C et 17,3 °C conduisent à **2 cycles par jour**. En juillet et en septembre, celles de 21,8 °C et 21,6 °C conduisent à **3 cycles par jour**.

| Cycles par jour | Mois correspondants |
| ---: | --- |
| 1 | Janvier, février, mars |
| 2 | Avril, mai, juin, octobre, novembre, décembre |
| 3 | Juillet, août, septembre |

### Q1.4

> [!INDICATION]
> Calculer la durée de fonctionnement pendant un mois à partir du nombre de jours et du nombre de cycles quotidiens.

> [!INDICATION]
> Employer la durée en heures et la puissance de DT1 en kilowatts pour obtenir l’énergie dans l’unité du DR1.

#### Solution

DT1 donne une puissance de pompe de **1,5 kW**. Pour $n$ cycles par jour, de 4 h chacun, sur 30 jours, la consommation mensuelle est

$$
E_{\text{mois}} = P\,t_{\text{cycle}}\,n\,N_{\text{jours}}
$$

$$
E_{\text{mois}} = 180\,n\,\mathrm{kW\cdot h}
$$

| Case à compléter dans DR1 | Énergie (kW·h) |
| --- | ---: |
| Mars | **180** |
| Mai | **360** |
| Août | **540** |
| Décembre | **360** |

> [!METHODE]
> Vérifier la dimension du produit puissance × durée. En multipliant des kilowatts par des heures, on obtient des kilowattheures. Une durée par cycle devient une durée mensuelle après prise en compte des cycles par jour et des jours par mois.

### Q1.5

> [!INDICATION]
> Repérer les six mois à ajouter au sous-total fourni. Retrouver leurs consommations dans le DR1 complété.

#### Solution

Les mois restant à additionner sont mars, mai, juin, août, octobre et décembre.

$$
E_{\text{six autres mois}} = (180 + 360 + 360 + 540 + 360 + 360)\,\mathrm{kW\cdot h}
$$

$$
E_{\text{six autres mois}} = 2\,160\,\mathrm{kW\cdot h}
$$

On ajoute les 2 160 kW·h des six mois dont le sous-total est fourni.

$$
\boxed{E_{\text{an}} = 4\,320\,\mathrm{kW\cdot h}}
$$

### Q1.6

> [!INDICATION]
> Relever la consommation annuelle fixée dans le texte pour cette question. Faire apparaître séparément les deux postes de dépense.

#### Solution

Pour le chiffrage, l’énoncé fixe $E_{\text{an}}$ à 4 500 kW·h par bassin. Avec un tarif de 0,20 € par kW·h, la dépense électrique annuelle de la pompe vaut

$$
C_{\text{électricité}} = E_{\text{an}}\,c_{\text{électricité}}
$$

$$
\boxed{C_{\text{électricité}} = 900\,\text{euros}}
$$

L’ajout de 750 € de produits de traitement donne

$$
\boxed{C_{\text{traitement annuel}} = 1\,650\,\text{euros}}
$$

> [!PIEGE]
> Le résultat de Q1.5 vient du tableau mensuel. La question de coût fixe une nouvelle consommation de référence, et le bilan carbone de Q1.7 reprend les lignes du tableau.

### Q1.7

> [!INDICATION]
> Associer à chaque consommation du DR1 le facteur d’émission du même mois dans DT4.

> [!INDICATION]
> Déterminer l’unité du produit à partir de celles des deux tableaux. Convertir la masse en kilogrammes après avoir additionné les résultats mensuels.

#### Solution

Pour chaque mois, on multiplie la consommation du DR1 par le facteur d’émission mensuel de DT4.

$$
m_{\text{mois}} = E_{\text{mois}}\,e_{\text{mois}}
$$

Les cases à compléter sont juin et octobre. En juin, $360 \times 11$ donne **3 960 g**. En octobre, $360 \times 12$ donne **4 320 g**.

| Mois | Cycles par jour | Énergie (kW·h) | Masse de CO₂ (g) |
| --- | ---: | ---: | ---: |
| Janvier | 1 | 180 | 2 520 |
| Février | 1 | 180 | 2 160 |
| Mars | 1 | 180 | 1 980 |
| Avril | 2 | 360 | 3 240 |
| Mai | 2 | 360 | 2 520 |
| Juin | 2 | 360 | **3 960** |
| Juillet | 3 | 540 | 7 020 |
| Août | 3 | 540 | 8 640 |
| Septembre | 3 | 540 | 6 480 |
| Octobre | 2 | 360 | **4 320** |
| Novembre | 2 | 360 | 5 760 |
| Décembre | 2 | 360 | 4 680 |
| **Total annuel** | | **4 320** | **53 280** |

$$
\boxed{m_{\text{an}} = 53{,}28\,\mathrm{kg}}
$$

> [!METHODE]
> Chaque facteur d’émission est pondéré par la consommation de son mois. La somme des produits mensuels tient compte du fait que les mois les plus consommateurs ont plus de poids dans le bilan.

### Q1.8

> [!INDICATION]
> Comparer les deux méthodes à la même échelle, celle d’un bassin et d’une année. Chercher dans DT1 la destination de l’eau après l’essai.

#### Solution

| Solution pour un bassin | Coût annuel | Émissions annuelles calculées |
| --- | ---: | ---: |
| Renouveler l’eau à chaque essai | 1 063,20 € | 31,2 kg de CO₂ |
| Traiter l’eau par recirculation | 1 650 € | 53,28 kg de CO₂ |

**Le renouvellement suivi du recyclage est le plus économique et le moins émetteur de CO₂ dans le bilan proposé.** DT1 prévoit de transférer l’eau après l’essai dans une citerne afin de la mettre à la disposition des pompiers en cas d’incendie.

Les deux lignes mesurent des coûts annuels et les émissions calculées à partir des seuls facteurs fournis. Le gain de 586,80 € par an et par bassin se lit en soustrayant le coût du renouvellement au coût de la recirculation.

## Partie 2 — La caméra mise à disposition est-elle adaptée pour réaliser des séquences vidéo à haute vitesse ?

La taille d’une image brute dépend du nombre de pixels et du codage de chaque pixel. Le débit mesure le nombre de bits par seconde. Pour vérifier le stockage, il faut ramener le débit à la durée du clip, puis convertir la taille dans l’unité de la mémoire.

### Q2.1

> [!INDICATION]
> Calculer successivement le nombre de pixels d’une image et le nombre de bits d’un pixel couleur.

> [!INDICATION]
> Multiplier la taille d’une image par la cadence de sa propre ligne du DR2.

#### Solution

Le nombre de pixels est le produit des deux dimensions de l’image. Les trois couleurs codées sur 12 bits chacune occupent 36 bits par pixel. Pour une image de $H$ pixels par $V$ pixels et une fréquence $f$ d’images par seconde, le débit brut vaut

$$
D = H\,V \times 36 \times f
$$

| Résolution | Pixels par image | Images/s | Bits par pixel | Débit (bit·s⁻¹) |
| --- | ---: | ---: | ---: | ---: |
| 2 560 × 1 600 | **4 096 000** | 800 | 36 | **117 964 800 000** |
| 1 920 × 1 080 | 2 073 600 | 1 540 | 36 | 114 960 384 000 |
| 1 280 × 720 | **921 600** | 3 270 | 36 | **108 490 752 000** |
| 640 × 480 | 307 200 | 8 430 | 36 | 93 229 056 000 |

> [!PIEGE]
> Les 12 bits de DT5 s’appliquent à une composante de couleur. Un pixel RVB combine trois composantes. Le calcul du débit doit utiliser la profondeur du pixel complet.

### Q2.2

> [!INDICATION]
> Repérer la plus grande valeur dans la colonne des débits. Pour la convertir, se rappeler la valeur du préfixe giga.

#### Solution

Le mode **2 560 × 1 600 à 800 images/s** produit le plus grand débit. Un gigabit vaut $10^9$ bits.

$$
\boxed{D_{\max} = 117{,}9648\,\mathrm{Gbit\cdot s^{-1}}}
$$

Cela représente environ **118 Gbit·s⁻¹**.

> [!METHODE]
> La résolution et la cadence changent ensemble d’une ligne à l’autre. Comparer les produits calculés permet de choisir le mode qui dimensionne le stockage.

### Q2.3

> [!INDICATION]
> Chercher l’opération qui fait disparaître le facteur par seconde quand on utilise la durée de la vidéo. Utiliser ensuite le nombre de bits dans un octet.

#### Solution

La taille brute $S$ est le produit du débit par la durée. Avec le débit imposé de 118 Gbit·s⁻¹ et une durée de 7,5 s, on obtient

$$
S = D\,t
$$

$$
\boxed{S = 885\,\mathrm{Gbit}}
$$

Un octet contient huit bits.

$$
\boxed{S = 110{,}625\,\mathrm{Go}}
$$

### Q2.4

> [!INDICATION]
> Identifier la taille brute et la taille maximale permise en mémoire. L’écart entre les deux donne la taille minimale à supprimer.

> [!INDICATION]
> Rapporter la taille à supprimer à la taille brute pour obtenir une fraction de réduction.

#### Solution

La RAM intégrée contient 72 Go (DT5). En définissant le taux de compression comme la fraction de taille supprimée, on obtient le taux minimal quand la taille compressée occupe exactement cette capacité.

$$
\tau_{\min} = 1 - \frac{S_{\text{RAM}}}{S_{\text{brute}}}
$$

$$
\tau_{\min} = 1 - \frac{72}{110{,}625}
$$

$$
\boxed{\tau_{\min} \simeq 34{,}9\,\%}
$$

Pour choisir un réglage, il faut arrondir le taux minimal vers le haut. Une réduction de 34,9 % laisserait 65,1 % de la taille brute, soit environ 72,02 Go. Une réduction de 35 % donne environ 71,91 Go et respecte la capacité de stockage.

### Q2.5

> [!INDICATION]
> Vérifier le mode vidéo, le codage et la durée en croisant DT1 et DT5. Comparer ensuite la compression nécessaire au maximum accepté.

#### Solution

DT5 donne le mode **2 560 × 1 600 à 800 images/s**, la profondeur de **12 bits par couleur RVB** et une durée annoncée de **7,5 s** pour ce mode avec la mémoire maximale. Le document prévoit des formats compressés. Une réduction de 35 % suffit pour loger la séquence dans les 72 Go de RAM. Elle reste sous le maximum de 60 % de DT1. **La caméra est adaptée au service demandé avec un enregistrement compressé.**

> [!METHODE]
> DT5 associe le débit Ethernet au contrôle et au transfert des données. Pour la capture de 7,5 s, la contrainte de stockage se vérifie sur la RAM intégrée.

## Partie 3 — Le pont roulant respecte-t-il la norme NF EN 15011 ?

On établit d’abord les masses utilisées pour le levage et l’essai statique, puis on exploite les résultats de simulation pour contrôler la rigidité. Une masse s’exprime en kilogrammes, le poids correspondant en newtons. La flèche mesure le déplacement de la poutre sous charge.

### Q3.1

> [!INDICATION]
> Localiser la branche « Pont roulant » de DT1. Relever les deux contraintes chiffrées qui concernent le levage.

#### Solution

DT1 impose **une capacité nominale de 5 tonnes** et la possibilité de **manutentionner l’équipement spécifique de 4 800 kg**.

### Q3.2

> [!INDICATION]
> Identifier les masses suspendues à inclure dans cette vérification. Exprimer toutes les masses, capacité nominale comprise, dans la même unité.

#### Solution

On additionne la masse de la charge utile et celle des élingues, conformément au périmètre de calcul demandé.

$$
m_{\text{suspendue}} = m_{\text{charge utile}} + m_{\text{élingues}}
$$

$$
m_{\text{suspendue}} = 4\,820\,\mathrm{kg}
$$

La capacité nominale de 5 000 kg laisse une marge de 180 kg à ce stade. **La charge utile est compatible dans les conditions de cette vérification.**

> [!METHODE]
> Une capacité nominale se compare ici à une somme de masses. Les éléments de cette somme dépendent du périmètre indiqué dans la question.

### Q3.3

> [!INDICATION]
> Interpréter la masse linéique comme la masse d’un mètre de câble. Utiliser la longueur totale du câble.

#### Solution

La masse du câble de 20 m est le produit de sa longueur $L$ par sa masse linéique $\lambda$ de 0,8 kg·m⁻¹.

$$
m_{\text{câble}} = \lambda L
$$

$$
\boxed{m_{\text{câble}} = 16\,\mathrm{kg}}
$$

### Q3.4

> [!INDICATION]
> Parcourir les CMU de DT6 dans l’ordre croissant jusqu’au premier modèle qui atteint la charge utile. Sur cette ligne, lire aussi la désignation et la masse par pièce.

#### Solution

La CMU doit atteindre au moins 4 800 kg. Dans DT6, le premier crochet compatible est le **13-8**, de CMU **5 300 kg**. Sa masse est **4,8 kg**.

> [!PIEGE]
> La colonne CMU indique ce que le crochet peut supporter en service. La colonne « Poids par pièce (kg) » fournit la masse à ajouter pour le calcul de l’essai.

### Q3.5

> [!INDICATION]
> Repérer la masse à laquelle s’applique le coefficient d’essai et les deux masses à ajouter.

> [!INDICATION]
> Écrire la relation en traduisant le mot « supérieure », puis évaluer le seuil qui figure dans cette relation.

#### Solution

La charge d’essai statique doit dépasser le seuil donné par

$$
\mathrm{CES} > 1{,}25\,m_N + m_{\text{crochet}} + m_{\text{câble}}
$$

$$
\mathrm{CES} > (1{,}25 \times 5\,000 + 4{,}8 + 16)\,\mathrm{kg}
$$

$$
\boxed{\mathrm{CES} > 6\,270{,}8\,\mathrm{kg}}
$$

Une charge de **6 271 kg** convient si on arrondit au kilogramme entier supérieur. La suite de l’étude fixe la charge d’essai à 6 300 kg.

> [!METHODE]
> Avec une exigence écrite sous forme d’inégalité, distinguer le seuil calculé de la valeur d’essai retenue. Si l’essai doit dépasser le seuil, une valeur arrondie doit rester du bon côté de la borne.

### Q3.6

> [!INDICATION]
> Utiliser la charge d’essai imposée pour la suite et la masse du chariot. Quel facteur permet de passer de la masse totale au poids ?

#### Solution

La masse totale appliquée au rail comprend la charge d’essai de 6 300 kg et le chariot.

$$
\mathrm{CT} = \mathrm{CES} + m_{\text{chariot}}
$$

$$
\boxed{\mathrm{CT} = 6\,450\,\mathrm{kg}}
$$

Le poids correspondant vaut

$$
F_g = \mathrm{CT}\,g
$$

$$
\boxed{F_g = 63\,274{,}5\,\mathrm{N}}
$$

Cela représente environ 63,3 kN.

### Q3.7

> [!INDICATION]
> Comparer la direction de l’effort ponctuel à l’axe du rail. Observer la forme prise par le rail entre les appuis sur DT8.

#### Solution

La poutre est sollicitée principalement en **flexion**. L’effort ponctuel vertical est transversal à l’axe du rail. Le rail repose sur des appuis espacés (DT7) et se courbe sous la charge (DT8).

### Q3.8

> [!INDICATION]
> Repérer la simulation de la portée 4 dans DT8. Lire l’extrémité haute de son échelle de déplacement.

#### Solution

Le maximum de l’échelle de déplacement de la simulation de la portée 4 (DT8) donne **une flèche $f_4$ de 5,966 mm**.

### Q3.9

> [!INDICATION]
> Associer à chaque portée sa longueur sur DT7 et le déplacement fixé dans l’énoncé de la question.

> [!INDICATION]
> Calculer le rapport longueur sur déplacement. Pour expliquer le verdict, demander ce que traduit un indice élevé à longueur donnée.

#### Solution

DT7 donne 6 496 mm pour la portée 1 et 6 275 mm pour la portée 4. On divise 6 496 par 5 pour la portée 1 et 6 275 par 6 pour la portée 4, conformément aux déplacements fixés dans cette question.

$$
I_s = \frac{L}{\delta_{\text{stat}}}
$$

$$
\boxed{I_{s1} = 1\,299{,}2}
$$

$$
\boxed{I_{s4} \simeq 1\,045{,}8}
$$

**Les deux indices dépassent la borne supérieure de 1 000.** Sur les deux portées, la faible flèche favorise le positionnement de la charge. Le rail présente une rigidité supérieure à la plage recommandée, ce qui indique un surdimensionnement au regard de ce critère.

À longueur donnée, une plus petite flèche produit un indice plus grand. Pour la portée 1, un indice de 1 000 correspondrait à une flèche de 6,496 mm. Les 5 mm retenus expliquent le dépassement de la borne haute.

> [!PIEGE]
> Les valeurs lues dans DT8 décrivent la simulation. Pour les rapports de Q3.9, la consigne fournit les déplacements à utiliser. Les longueurs et les flèches étant toutes en millimètres, les indices sont sans unité.

## Partie 4 — Quelle épaisseur de radier faut-il choisir pour assurer la stabilité structurelle des petits bassins ?

Le radier reprend l’effort vertical transmis par le bassin. Le modèle proposé répartit cet effort sur une surface et donne une pression moyenne. Le tableau de dimensionnement relie cette pression et la nature du terrain à une épaisseur.

### Q4.1

> [!INDICATION]
> Convertir les tonnes en kilogrammes avant d’utiliser la valeur de l’accélération de pesanteur. Exprimer ensuite le résultat en kilonewtons.

#### Solution

Pour cette étude, la masse d’eau d’un bassin vaut 158 t, soit 158 000 kg. Le poids supporté par le radier vaut

$$
F_g = m_{\text{eau}} g
$$

$$
F_g = 1\,549{,}98\,\mathrm{kN}
$$

On retient **1 550 kN**.

### Q4.2

> [!INDICATION]
> Sur quelle surface l’effort normal est-il réparti dans cette question ? Diviser l’effort fourni par cette surface.

#### Solution

L’effort normal fourni est de 1 550 kN et la surface extérieure imposée est de 40 m². La pression moyenne est

$$
p = \frac{N}{S}
$$

$$
\boxed{p = 38{,}75\,\mathrm{kPa}}
$$

> [!METHODE]
> Un pascal correspond à un newton par mètre carré. Le même facteur kilo s’applique à la force et à la pression, ce qui autorise le calcul direct en kN·m⁻² et en kPa.

### Q4.3

> [!INDICATION]
> Dans DT9, choisir la colonne en vérifiant les bornes de la tranche de pression. Croiser cette colonne avec la ligne du type de sol.

#### Solution

La pression de 38,75 kN·m⁻² appartient à la tranche supérieure à 35 kN·m⁻² et inférieure ou égale à 60 kN·m⁻². Dans DT9, la ligne « rocailleux » et cette colonne donnent **45 cm** d’épaisseur de béton armé.

### Q4.4

> [!INDICATION]
> Retrouver l’épaisseur prévue dans DT1 et la comparer à l’épaisseur donnée par DT9. Utiliser l’identité structurelle des deux bassins.

#### Solution

DT1 prévoit un radier de **47 cm**, soit 2 cm de plus que l’épaisseur de 45 cm obtenue avec DT9. Les deux bassins étant structurellement identiques, **l’épaisseur prévue satisfait le critère de stabilité du sujet pour chacun**.

## Enseignement spécifique — Systèmes d’information et numérique · Caisson hyperbare projetable

## Partie A — Comment configurer le réseau informatique de l’entreprise pour une clientèle de passage en formation sur une journée ?

Un préfixe IPv4 fixe les bits communs du sous-réseau. Les bits restants numérotent les hôtes et permettent de compter les adresses. Le DHCP attribue temporairement une adresse avec les paramètres du réseau.

### QA.1

> [!INDICATION]
> Lire le préfixe du réseau invités. Répartir les bits de réseau et d’hôte en quatre octets pour écrire le masque.

#### Solution

Le réseau invités est `192.168.40.0/24` sur DTS1. Le masque contient 24 bits de poids fort à 1 puis 8 bits à 0.

- Masque binaire **`11111111.11111111.11111111.00000000`**.
- Masque décimal pointé **`255.255.255.0`**.

Pour un octet de huit bits à 1, la valeur décimale s’obtient en additionnant les poids des huit positions.

$$
(11111111)_2 = 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1
$$

La somme vaut 255. L’octet formé de zéros vaut 0.

### QA.2

> [!INDICATION]
> Compter les bits qui peuvent varier et les combinaisons possibles. Retirer ensuite les adresses de réseau et de diffusion.

#### Solution

Les 8 bits de numéro d’hôte donnent $2^8$ combinaisons.

$$
\boxed{N_{\text{adresses}} = 256}
$$

On retire l’adresse de réseau `192.168.40.0` et l’adresse de diffusion `192.168.40.255`.

$$
\boxed{N_{\text{hôtes}} = 254}
$$

> [!METHODE]
> Tracer les deux extrêmes du bloc en mettant tous les bits d’hôte à 0, puis tous à 1. Cela donne l’adresse de réseau et l’adresse de diffusion du sous-réseau.

### QA.3

> [!INDICATION]
> Calculer le nombre de secondes par heure, puis comparer la durée trouvée à celle d’une journée de formation.

#### Solution

Une heure contient 3 600 secondes. On divise les 86 400 secondes du bail par 3 600.

$$
\boxed{t = 24\,\mathrm{h}}
$$

**Ce bail couvre la durée d’une formation sur une journée.** Une adresse dont le bail expire peut être réattribuée.

### QA.4

> [!INDICATION]
> Vérifier que le bloc des invités est distinct des blocs déjà utilisés. Relever dans DTS1 les équipements avec adresse réservée, en incluant l’interface du routeur.

> [!INDICATION]
> Soustraire le nombre de réservations du total d’hôtes et comparer le nombre d’adresses encore disponibles à la demande.

#### Solution

Le bloc `192.168.40.0/24` est distinct des trois autres sous-réseaux de DTS1, `192.168.10.0/28`, `192.168.30.0/28` et `192.168.100.0/22`. Les dix stations, l’imprimante, le NAS et l’interface du routeur occupent treize adresses réservées. On les retranche des 254 adresses d’hôtes.

$$
\boxed{N_{\text{disponibles}} = 241}
$$

**Le réseau peut donc accueillir au moins 200 appareils mobiles.** Il faut borner la distribution DHCP aux adresses d’hôtes disponibles et exclure les treize adresses réservées. Le bail de 24 h correspond à la durée d’utilisation prévue.

> [!METHODE]
> Séparer le comptage des adresses utilisables du choix effectif de la plage DHCP. Les réservations doivent être prises en compte pour que l’attribution automatique reste compatible avec les adresses fixes.

## Partie B — Comment acquérir la valeur de la pression dans le caisson ?

La pression est convertie par le capteur en tension, puis la tension par le convertisseur en un code binaire. L’étendue de mesure est la différence entre les bornes supérieure et inférieure de la plage de mesure. Le pas de quantification est l’écart de tension associé à un changement d’un code et peut être ramené à un écart de pression.

### QB.1

> [!INDICATION]
> Parcourir les lignes qui décrivent l’environnement de la chambre dans DTS2. Retenir deux grandeurs mesurées en plus de la pression de service.

#### Solution

DTS2 indique notamment **la teneur en oxygène** et **la température de l’air**.

### QB.2

> [!INDICATION]
> Dans DTS2, se placer dans la colonne du cas classique. Lire la plage de pression de service et la convertir en bar.

#### Solution

Dans DTS2, la ligne « Pression de service » de la colonne « Accident de décompression (classique) » indique la plage à couvrir, de **0 à 500 kPa**, soit **0 à 5 bar**. L’étendue minimale requise est donc de **500 kPa (5 bar)**.

### QB.3

> [!INDICATION]
> Exprimer l’écart de 10 % en bar à partir de la consigne, puis appliquer cet écart dans les deux sens.

#### Solution

Pour une consigne $p_0$ de 2,5 bar, la demi-largeur de la marge vaut

$$
\Delta p = 0{,}10\,p_0
$$

$$
\Delta p = 0{,}25\,\mathrm{bar}
$$

En retranchant puis en ajoutant cette marge à la consigne, on obtient

$$
\boxed{p_{\min} = 2{,}25\,\mathrm{bar}}
$$

$$
\boxed{p_{\max} = 2{,}75\,\mathrm{bar}}
$$

### QB.4

> [!INDICATION]
> Sur DTS3, relever les pressions au début et à la fin de la descente. Utiliser la durée minimale précisée dans l’exemple.

> [!INDICATION]
> Calculer la variation de pression rapportée au temps. Interpréter le signe de la pente avant d’en donner la valeur absolue.

#### Solution

Sur le graphique de DTS3, la pression redescend de 2,5 bar à 1 bar. Pour la durée minimale de 25 minutes, la variation de pression par minute vaut

$$
v = \frac{p_f - p_i}{\Delta t}
$$

$$
v = \frac{1 - 2{,}5}{25}\,\mathrm{bar\cdot min^{-1}}
$$

La vitesse de décompression en valeur absolue vaut, pour ces 25 minutes,

$$
\boxed{|v| = 0{,}06\,\mathrm{bar\cdot min^{-1}}}
$$

Pour la même chute de pression sur une durée plus longue, la vitesse moyenne en valeur absolue est plus faible.

> [!METHODE]
> Pour lire une vitesse moyenne sur une courbe pression-temps, relever les deux ordonnées et les deux instants. La pente s’exprime en bar par minute si le temps est lu en minutes.

### QB.5

> [!INDICATION]
> Sur le schéma, relever la plage de tension d’entrée et le nombre de bits du convertisseur. Déterminer le nombre de codes binaires offerts.

#### Solution

Le schéma donne un convertisseur de 14 bits dont l’entrée couvre 0 à 5 V. Le quantum est la largeur de la plage de tension divisée par le nombre de codes.

$$
q_U = \frac{U_{\max}-U_{\min}}{2^{14}}
$$

$$
q_U = \frac{5}{16\,384}\,\mathrm V
$$

$$
\boxed{q_U \simeq 0{,}305\,\mathrm{mV}}
$$

> [!PIEGE]
> Le nombre de codes croît comme une puissance de deux. Par exemple, 3 bits offrent 8 codes. Le numéro du dernier code est 7 lorsque la numérotation commence à 0.

### QB.6

> [!INDICATION]
> À partir des deux bornes, exprimer combien de bars correspondent à un volt de variation de la sortie du capteur.

> [!INDICATION]
> Appliquer le coefficient de conversion en bar par volt au quantum exprimé en volts.

#### Solution

La sortie du capteur évolue de 0 à 5 V pour une pression de 0 à 6 bar. Avec la loi de conversion linéaire du capteur, un pas de tension $q_U$ correspond à

$$
q_p = \frac{\Delta p_{\text{capteur}}}{\Delta U_{\text{capteur}}}\,q_U
$$

$$
q_p = \frac{6}{16\,384}\,\mathrm{bar}
$$

$$
\boxed{q_p \simeq 3{,}66\times 10^{-4}\,\mathrm{bar}}
$$

### QB.7

> [!INDICATION]
> Vérifier l’étendue de mesure et la compatibilité des deux plages de tension. Comparer aussi le pas en bar à la marge de sécurité autour de la consigne.

#### Solution

Le capteur couvre 0 à 6 bar, ce qui englobe les 0 à 5 bar de l’application et les seuils de 2,25 et 2,75 bar du plateau. Sa sortie de 0 à 5 V utilise la plage d’entrée du convertisseur. Le pas de 0,000366 bar est très inférieur à la marge de 0,25 bar. **La chaîne est adaptée aux exigences d’étendue et de résolution pour la mesure de pression.**

> [!METHODE]
> Un quantum donne la distance entre deux codes consécutifs. Pour évaluer la justesse de la mesure complète, il faut aussi connaître les erreurs du capteur et du convertisseur.

## Partie C — Comment transmettre les données du caisson au serveur ?

Une trame Ethernet contient les adresses MAC. Le paquet IPv4 qu’elle transporte contient les adresses IP. Au niveau applicatif, la requête HTTP contient la valeur du capteur sous forme de caractères codés en ASCII.

### QC.1

> [!INDICATION]
> Repérer la méthode HTTP dans les trames et le port visé. Identifier quel équipement envoie une mesure et quel équipement héberge le script.

#### Solution

Les deux trames DRS1 transportent une requête HTTP `GET` de mesure à destination du port 80 (`00 50` en hexadécimal). Conformément à DTS4, la **source est la carte microcontrôleur** et la **destination est le serveur**.

### QC.2

> [!INDICATION]
> Reporter dans le DRS1 les positions des champs données par le modèle de DTS4. Compter les positions des octets en hexadécimal à partir de zéro.

> [!INDICATION]
> Lire six octets par adresse MAC, puis quatre octets par adresse IPv4. Pour chaque IPv4, convertir les quatre octets séparément.

#### Solution

Dans chacune des deux trames, on entoure les octets des adresses aux positions suivantes, comptées depuis le début de la trame en hexadécimal.

| Champ | Source | Destination |
| --- | --- | --- |
| Position MAC | `0006` à `000B` | `0000` à `0005` |
| Adresse MAC | `b8:a0:87:bd:de:2f` | `2a:cb:45:f9:ea:bb` |
| Position IPv4 | `001A` à `001D` | `001E` à `0021` |
| IPv4 en hexadécimal | `c0 a8 96 17` | `c0 a8 96 0a` |
| IPv4 en décimal pointé | **`192.168.150.23/22`** | **`192.168.150.10/22`** |

Par exemple, l’octet `96` en hexadécimal donne le troisième nombre de chacune des deux adresses IPv4.

$$
(96)_{16} = 9 \times 16 + 6
$$

La valeur de cet octet est donc 150 en décimal.

> [!PIEGE]
> Dans l’en-tête Ethernet de ces trames, la destination précède la source. Dans l’en-tête IPv4, la source précède la destination. Utiliser les positions de chaque champ.

### QC.3

> [!INDICATION]
> Dans la requête, repérer le signe égal qui suit la clé. Chercher l’espace qui précède la version HTTP.

> [!INDICATION]
> Décoder avec DTS5 les octets compris entre ces deux repères, à raison d’un caractère ASCII par octet.

#### Solution

On entoure les cinq octets après le signe `=` de `pression=`, soit `005B` à `005F` dans chaque trame. DTS5 permet de décoder ces octets en caractères ASCII.

| Paquet | Clé | Octets à entourer | Chaîne ASCII | Valeur décimale |
| --- | --- | --- | --- | ---: |
| 1 | `pression` | `31 2e 36 36 37` | `1.667` | **1,667 bar** |
| 2 | `pression` | `31 2e 37 30 30` | `1.700` | **1,700 bar** |

> [!PIEGE]
> Le champ pression est une chaîne de caractères. Dans la trame, le point décimal est lui aussi représenté par un octet ASCII.

### QC.4

> [!INDICATION]
> Regarder le sens de variation entre le premier paquet et le second. Comparer le niveau de pression à celui du plateau dans la séance de DTS3.

#### Solution

En 20 secondes, la pression passe de 1,667 à 1,700 bar. Elle augmente et reste sous la limite basse de 2,25 bar du plateau. **Les deux trames ont été capturées pendant la phase de COMPRESSION.**

La hausse de 0,033 bar est observée en un tiers de minute. La vitesse moyenne déduite des trames est donc

$$
v_{\text{trames}} \simeq 0{,}099\,\mathrm{bar\cdot min^{-1}}
$$

Elle est proche de la pente de compression de DTS3, qui passe de 1 à 2,5 bar en 15 minutes, soit 0,10 bar·min⁻¹.

### QC.5

> [!INDICATION]
> Appliquer le masque en préfixe /22 aux deux adresses IPv4. Relier ce résultat au sens des requêtes relevées dans les trames.

#### Solution

Avec le masque `255.255.252.0` correspondant au préfixe `/22`, les deux adresses de DRS1 appartiennent au réseau `192.168.148.0/22`. Les trames donnent la MAC du serveur comme destination Ethernet et son IPv4 comme destination du paquet. **La carte microcontrôleur et le serveur peuvent communiquer directement sur ce réseau autonome.** Les trames observées montrent l’envoi des mesures au serveur.

Le masque /22 conserve les 16 premiers bits et les 6 bits de poids fort du troisième octet. Les blocs du troisième octet avancent donc par groupes de quatre. Le nombre 150 est dans le bloc de 148 à 151, ce qui donne l’adresse de réseau commune.

> [!METHODE]
> Une trame de requête renseigne sur l’envoi, ses adresses et le contenu demandé. Pour documenter un enregistrement en base, il faut un élément issu du traitement sur le serveur.

## Bilan

Les méthodes de l’épreuve se retrouvent dans d’autres études de systèmes.

| Situation | Méthode à retenir | Questions pour s’entraîner |
| --- | --- | --- |
| Comparer deux fonctionnements annuels | Poser le périmètre, calculer les consommations puis appliquer les prix et les facteurs d’émission correspondants. | Q1.2 et Q1.4 à Q1.8 |
| Dimensionner une mémoire vidéo | Calculer le nombre de bits par image, multiplier par la cadence et la durée, puis convertir en octets et comparer à la capacité. | Q2.1 à Q2.5 |
| Contrôler une structure chargée | Distinguer masse, poids et pression. Vérifier les rapports de rigidité portée par portée et utiliser les critères du document de dimensionnement. | Q3.5, Q3.9 et Q4.1 à Q4.4 |
| Dimensionner un sous-réseau | Compter les bits d’hôte et réserver les adresses de réseau, de diffusion et des équipements fixes avant de fixer la capacité DHCP. | QA.1 à QA.4 |
| Qualifier une chaîne de mesure | Ramener le quantum à l’unité physique mesurée, puis le comparer à la tolérance et vérifier l’étendue. | QB.3 et QB.5 à QB.7 |
| Interpréter une mesure transmise | Localiser les champs Ethernet et IPv4, décoder le texte ASCII de la requête et replacer la variation observée dans le scénario physique. | QC.2 à QC.5 |

Les prérequis à revoir sont les conversions de volumes, d’énergies, de forces et de débits, la lecture d’un tableau d’exigences et d’une échelle de simulation, les préfixes IPv4 et la conversion entre hexadécimal, décimal et ASCII. Pour refaire l’épreuve, reporter chaque valeur dans le document réponse correspondant et réserver la dernière phrase de chaque vérification au verdict demandé.
