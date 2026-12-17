# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - EE - Plateau technique COMEX - Antilles Guyane 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6197ca22477e1d16cd482b29f03c870210690e2d#diff-fce62d853dfc2b9c7039a774b9c6b1f615cba5fb56dac5cda83521783266428d) |

## Présentation du sujet

L’épreuve du 17 juin 2026 étudie le plateau technique de la Compagnie Maritime d’Expertises (COMEX) à Marseille. Les petits bassins servent aux essais d’équipements et le pont roulant permet leur manutention. La spécialité Énergies et environnement reprend le thème du levage et étudie l’éclairage du caisson hyperbare CX1800.

- **Partie commune, 14 points, 2 h 30 conseillées.** Les questions 1.1 à 1.8 comparent le coût et les émissions de deux modes de gestion de l’eau. Les questions 2.1 à 2.5 vérifient les capacités d’une caméra rapide. Les questions 3.1 à 3.9 examinent les charges et la rigidité du pont roulant. Les questions 4.1 à 4.4 relient le poids de l’eau à l’épaisseur du radier.
- **Enseignement spécifique Énergies et environnement, 6 points, 1 h conseillée.** Les questions A.1 à A.6 remontent la chaîne de puissance du levage pour choisir le moteur. Les questions B.1 à B.6 exploitent la géométrie du caisson et les fiches techniques du ruban LED et de son alimentation.

Les 3 h 30 se répartissent entre deux parties indépendantes, sur des copies séparées. Les calculs directs comme Q1.2, Q2.3 et Q4.2 sont abordables dès que les unités sont posées. Réservez du temps au DR1 et au DR2, puis relisez les données imposées pour la suite avant d’enchaîner les calculs. Dans le guidé, essayez chaque question avant d’ouvrir l’indication, puis reprenez votre démarche avant de consulter la solution.

## Partie 1 — Quelle est la meilleure solution pour valoriser l’eau des petits bassins ?

Le remplissage et le traitement sont comparés pour **un petit bassin sur un an**. On calcule d’abord le coût et le CO₂ associés à un remplissage, puis on reconstitue douze mois de pompage.

**Rappels de cours.** Le volume d’un parallélépipède rectangle est le produit de l’aire de sa base par la hauteur remplie. Un mètre cube vaut mille litres. Une puissance constante en kilowatts multipliée par une durée en heures donne une énergie en kilowattheures. Un facteur d’émission en grammes par kilowattheure convertit ensuite cette énergie en masse de CO₂.

### Q1.1

> [!INDICATION]
> Relever la longueur et la largeur du petit bassin dans la case « Dimensions » du DT1. Repérer dans l’énoncé la hauteur effectivement remplie.

#### Solution

D’après le DT1, la base mesure $8\ \mathrm{m}$ par $4\ \mathrm{m}$. La hauteur d’eau est de $3{,}75\ \mathrm{m}$.

$$
V=L\ell h
$$

$$
V=8\times4\times3{,}75\ \mathrm{m^3}
$$

**Le volume d’eau d’un petit bassin est de 120 m³.**

> [!PIEGE]
> La profondeur indiquée dans le DT1 est de 4 m. Pour déterminer le volume d’eau, utilisez la cote de remplissage de 3,75 m. Le nombre de bassins ne servira que si l’on cherche un total pour le site.

### Q1.2

> [!INDICATION]
> Repérer l’unité de volume utilisée dans le prix et celle utilisée dans le facteur d’émission.

> [!INDICATION]
> Calculer les deux grandeurs pour un remplissage, puis tenir compte du nombre d’essais par bassin.

#### Solution

Pour un remplissage, $V_{\mathrm{L}}=120\,000\ \mathrm{L}$. En notant $c$ le prix par mètre cube et $k$ le facteur d’émission en grammes par litre, on obtient le coût et la masse de CO₂ en kilogrammes.

$$
C_{\mathrm{remplissage}}=cV
$$

$$
\boxed{C_{\mathrm{remplissage}}=531{,}60\ \text{euros}}
$$

$$
m_{\mathrm{remplissage}}=\frac{kV_{\mathrm{L}}}{1\,000}
$$

$$
\boxed{m_{\mathrm{remplissage}}=15{,}6\ \mathrm{kg}}
$$

Pour les deux remplissages, le coût de l’eau vaut **1 063,20 € par an** ($2\times531{,}60$) et les émissions s’élèvent à **31,2 kg de CO₂ par an** ($2\times15{,}6$) pour un bassin.

> [!METHODE]
> Les unités dictent les deux produits. Multipliez 120 m³ par le prix au mètre cube et 120 000 L par le facteur d’émission au litre. Convertissez ensuite les grammes de CO₂ en kilogrammes.

### Q1.3

> [!INDICATION]
> Pour chaque mois du DT2, chercher l’intervalle de température correspondant dans le DT3. Reporter le nombre de cycles associé.

#### Solution

Le croisement des températures du DT2 et des intervalles du DT3 donne les cadences suivantes. Dans la colonne des cycles du DR1, seules les cases d’avril, juillet, septembre et novembre sont à remplir.

| Nombre de cycles par jour | Mois |
| ---: | --- |
| 1 | Janvier, février, mars |
| 2 | Avril, mai, juin, octobre, novembre, décembre |
| 3 | Juillet, août, septembre |

Par exemple, la moyenne d’avril est de **14,2 °C**. Elle appartient à l’intervalle de 14,1 à 20 °C, qui correspond à deux cycles par jour. Les trois moyennes d’été de juillet à septembre dépassent 20,1 °C et restent inférieures à 24 °C.

### Q1.4

> [!INDICATION]
> Lire la puissance sur le DT1, puis calculer le temps de marche mensuel à partir de la durée d’un cycle et du nombre de jours retenu.

> [!INDICATION]
> Calculer l’énergie pour une seule cadence de pompage à la fois, puis l’appliquer à tous les mois de ce groupe.

#### Solution

La puissance de la pompe est **1,5 kW** selon le DT1. Avec $n$ cycles par jour, chaque mois compte 30 jours et un cycle dure 4 h.

$$
E_{\mathrm{mois}}=P\,n\,t_{\mathrm{cycle}}\,n_{\mathrm{jours}}
$$

$$
E_{\mathrm{mois}}=1{,}5\times30\times4n\ \mathrm{kWh}
$$

| Mois à compléter dans le DR1 | Énergie mensuelle (kWh) |
| --- | ---: |
| Mars | 180 |
| Mai, décembre | 360 |
| Août | 540 |

Les valeurs de **360 kWh** déjà inscrites pour juin et octobre correspondent à deux cycles par jour.

> [!METHODE]
> Pour deux cycles par jour, la pompe tourne 8 h quotidiennement, soit 240 h en 30 jours. À 1,5 kW, elle consomme 360 kWh. Les autres valeurs se déduisent par proportionnalité. Appliquer la convention des 30 jours à tous les mois, y compris février.

### Q1.5

> [!INDICATION]
> Repérer les six mois déjà compris dans le sous-total donné. Additionner les consommations des six autres mois.

#### Solution

Les mois restant à ajouter sont mars, mai, juin, août, octobre et décembre.

$$
E_{\mathrm{autres}}=(180+360+360+540+360+360)\ \mathrm{kWh}
$$

$$
E_{\mathrm{autres}}=2\,160\ \mathrm{kWh}
$$

En ajoutant les $2\,160\ \mathrm{kWh}$ fournis pour les six mois indiqués dans l’énoncé, on obtient

$$
\boxed{E_{\mathrm{an}}=4\,320\ \mathrm{kWh}}
$$

> [!METHODE]
> On peut contrôler ce total en regroupant les mois par cadence. Additionnez trois mois à 180 kWh, six à 360 kWh et trois à 540 kWh. La question suivante fournit une nouvelle valeur de référence pour son calcul de prix.

### Q1.6

> [!INDICATION]
> Prendre l’énergie annuelle donnée juste avant la question. Convertir le prix en euros par kilowattheure, puis inclure les produits de traitement.

#### Solution

Pour cette question, l’énoncé fixe $E_{\mathrm{an}}$ à $4\,500\ \mathrm{kWh}$. Avec le prix unitaire $c_e$ de 0,20 € par kWh, le coût électrique est

$$
C_{\text{électricité}}=E_{\mathrm{an}}c_e
$$

$$
\boxed{C_{\text{électricité}}=900\ \text{euros}}
$$

Les produits coûtent 750 € par an. Le total pour un bassin est donc

$$
C_{\mathrm{traitement}}=C_{\text{électricité}}+C_{\mathrm{produits}}
$$

$$
\boxed{C_{\mathrm{traitement}}=1\,650\ \text{euros par an}}
$$

> [!PIEGE]
> Le prix indiqué est de 20 centimes par kWh. Exprimez-le en euros avant la multiplication pour additionner directement les deux postes de dépense.

### Q1.7

> [!INDICATION]
> Associer à chaque consommation du DR1 le facteur d’émission du même mois dans le DT4.

> [!INDICATION]
> Additionner les résultats mensuels en gardant leur unité, puis convertir la somme en kilogrammes.

#### Solution

Pour un mois dont l’énergie consommée est $E_{\mathrm{mois}}$ et le facteur du DT4 est $k_{\mathrm{mois}}$, la masse de CO₂ en grammes est

$$
m_{\mathrm{mois}}=E_{\mathrm{mois}}k_{\mathrm{mois}}
$$

En juin, par exemple, on multiplie 360 kWh par 11 g de CO₂ par kWh. Le tableau récapitule les douze mois, y compris les données correspondant aux cases grisées du DR1. Dans la colonne du CO₂, seules les valeurs de juin et d’octobre sont à reporter.

| Mois | Cycles par jour | Énergie (kWh) | CO₂ (g) |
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

La pompe de traitement d’un bassin entraîne donc **53,28 kg de CO₂ par an**.

> [!METHODE]
> Des consommations identiques peuvent entraîner des émissions différentes. Juin et octobre consomment chacun 360 kWh, mais le facteur passe de 11 à 12 g de CO₂ par kWh. La somme des produits mensuels conserve cette différence.

### Q1.8

> [!INDICATION]
> Mettre les deux solutions sur la même base de comparaison, puis relire l’exigence « Eau » du DT1.

#### Solution

| Solution | Coût annuel pour un bassin | CO₂ annuel pour un bassin |
| --- | ---: | ---: |
| Renouvellement après chaque essai | 1 063,20 € | 31,2 kg |
| Traitement par recirculation | 1 650 € | 53,28 kg |

**Le renouvellement est le plus économique et émet le moins de CO₂ selon le bilan demandé.** Il permet aussi de valoriser l’eau vidangée selon le DT1. Après l’essai, elle est recueillie dans une citerne et mise à disposition des pompiers en cas d’incendie.

## Partie 2 — La caméra mise à disposition est-elle adaptée pour réaliser des séquences vidéo à haute vitesse ?

Le DR2 compare quatre modes vidéo. Le choix dépend du débit brut, de la durée à enregistrer et de la mémoire disponible. Les exigences vidéo du DT1 donnent ensuite les critères à vérifier.

**Rappels de cours.** Le produit des dimensions de l’image donne son nombre de pixels. Pour une image en couleurs RVB, les bits des trois composantes s’additionnent pour chaque pixel. À débit constant, la taille d’un enregistrement est le produit du débit par la durée. Un octet regroupe huit bits.

### Q2.1

> [!INDICATION]
> Combiner les dimensions en pixels, la profondeur de chaque composante de couleur et la fréquence d’images.

> [!INDICATION]
> Pour vérifier la méthode, refaire le calcul sur une ligne dont le débit est déjà donné dans le DR2.

#### Solution

Le nombre de pixels d’une image est $N_{\mathrm{pix}}=H\times V$. Les trois couleurs codées chacune sur 12 bits donnent 36 bits par pixel. Le débit brut pour une fréquence d’images $f$ est

$$
D=N_{\mathrm{pix}}\times36\times f
$$

| Résolution | Pixels par image | Images par seconde | Bits par pixel | Débit (bit/s) |
| --- | ---: | ---: | ---: | ---: |
| 2 560 × 1 600 | 4 096 000 | 800 | 36 | 117 964 800 000 |
| 1 920 × 1 080 | 2 073 600 | 1 540 | 36 | 114 960 384 000 |
| 1 280 × 720 | 921 600 | 3 270 | 36 | 108 490 752 000 |
| 640 × 480 | 307 200 | 8 430 | 36 | 93 229 056 000 |

> [!PIEGE]
> Les 12 bits de la fiche DT5 s’appliquent à une seule couleur. Le facteur trois intervient au moment de construire les 36 bits par pixel. Pour un même codage, le débit dépend autant du nombre de pixels d’une image que du nombre d’images par seconde.

### Q2.2

> [!INDICATION]
> Comparer la dernière colonne du DR2 complété. Penser au facteur de conversion du préfixe giga.

#### Solution

Le mode le plus exigeant est **2 560 × 1 600 pixels à 800 images par seconde**. En divisant son débit en bit/s par $10^9$, on obtient

$$
\boxed{D_{\max}=117{,}9648\ \mathrm{Gbit\cdot s^{-1}}}
$$

soit environ **118 Gbit/s**.

### Q2.3

> [!INDICATION]
> Multiplier le débit imposé par la durée. Pour exprimer la même quantité en gigaoctets, utiliser la relation entre l’octet et le bit.

#### Solution

Pour $D=118\ \mathrm{Gbit\cdot s^{-1}}$ et une durée $t$ de 7,5 s, la taille brute $S$ est

$$
S=Dt
$$

$$
\boxed{S=885\ \mathrm{Gbit}}
$$

Cette quantité correspond à

$$
S_{\mathrm{Go}}=\frac{885}{8}\ \mathrm{Go}
$$

$$
\boxed{S_{\mathrm{Go}}=110{,}625\ \mathrm{Go}}
$$

### Q2.4

> [!INDICATION]
> Comparer la taille brute et la capacité de la RAM dans la même unité. Déterminer la part de la taille brute qu’il faut retirer.

> [!INDICATION]
> Pour obtenir le seuil minimal de compression, prendre une taille après compression égale à la capacité maximale utilisable.

#### Solution

La mémoire intégrée du DT5 a une capacité $S_{\mathrm{RAM}}$ de **72 Go**. Pour ramener 110,625 Go à 72 Go, le taux minimal de réduction de la taille est

$$
\tau_{\min}=\frac{S_{\mathrm{brut}}-S_{\mathrm{RAM}}}{S_{\mathrm{brut}}}
$$

$$
\boxed{\tau_{\min}\approx34{,}9\ \%}
$$

Au seuil, le fichier stocké représente environ **65,1 %** de la taille brute, soit un facteur de compression taille brute sur taille stockée d’environ **1,54**.

> [!METHODE]
> Précisez la convention du pourcentage. Diviser 72 par 110,625 donne la part de la taille initiale conservée. Pour calculer la part supprimée, prenez le complément à 100 %. Le seuil exact vient de la capacité mémoire. Le pourcentage affiché est arrondi.

### Q2.5

> [!INDICATION]
> Vérifier dans le DT5 les caractéristiques du mode vidéo demandé par le DT1. Comparer aussi la réduction nécessaire de la taille au maximum de compression admis.

#### Solution

La Phantom VEO-E 340L dispose du mode **2 560 × 1 600 pixels à 800 images par seconde**, avec **12 bits par couleur RVB**, comme le demande le DT1. Le constructeur annonce **7,5 s** d’enregistrement dans ce mode avec la mémoire maximale. Le DT5 indique la prise en charge de formats compressés. La réduction d’environ **34,9 %** nécessaire pour les 72 Go est inférieure au maximum de **60 %** fixé par le DT1.

Une réduction de 34,9 % exactement laisserait environ 72,017 Go. Avec 35 % de réduction, la taille passe à $110{,}625\times0{,}65\approx71{,}91\ \mathrm{Go}$.

**La caméra est adaptée si le mode choisi ramène la séquence à 72 Go au plus sans dépasser 60 % de réduction.**

## Partie 3 — Le pont roulant respecte-t-il la norme NF EN 15011 ?

On vérifie d’abord que la charge et les accessoires peuvent être suspendus, puis on détermine la charge d’essai appliquée au rail. Les simulations du DT8 servent à caractériser la déformation de la poutre. Pour l’indice de rigidité, le sujet donne ensuite deux flèches de calcul arrondies et une plage recommandée issue de la NF ISO 4306-1.

**Rappels de cours.** Le poids d’une masse vaut $mg$ et s’exprime en newtons. Une poutre soumise à une charge transversale fléchit entre ses appuis. La flèche mesure son déplacement transversal. Le rapport de la portée à la flèche est sans unité si les deux distances sont dans la même unité.

### Q3.1

> [!INDICATION]
> Repérer la case « Pont roulant » du DT1. Relever les exigences chiffrées sur la capacité et sur l’équipement à manutentionner.

#### Solution

Le DT1 fixe une **capacité nominale de 5 tonnes** et demande de **lever et déplacer l’équipement spécifique de 4 800 kg**.

### Q3.2

> [!INDICATION]
> Additionner uniquement les masses suspendues retenues à cette étape, puis convertir la capacité nominale en kilogrammes.

#### Solution

En comptant l’équipement et les élingues, la masse suspendue dans ce premier calcul est

$$
m_{\mathrm{suspendue}}=m_{\mathrm{utile}}+m_{\text{élingues}}
$$

$$
m_{\mathrm{suspendue}}=4\,820\ \mathrm{kg}
$$

La capacité nominale est de $5\,000\ \mathrm{kg}$. **La charge utile est compatible dans la vérification demandée**, avec une marge de **180 kg** pour les autres charges suspendues.

> [!PIEGE]
> À cette étape, les 20 kg des élingues font partie de la charge suspendue. Le crochet et le câble seront dimensionnés aux questions suivantes. Le chariot est porté par le rail et sa masse intervient dans le calcul de Q3.6.

### Q3.3

> [!INDICATION]
> Associer la masse par mètre de câble à la longueur totale. Vérifier que l’unité finale est le kilogramme.

#### Solution

En notant $\mu$ la masse linéique et $L_{\text{câble}}$ la longueur du câble, on obtient

$$
m_{\text{câble}}=\mu L_{\text{câble}}
$$

$$
m_{\text{câble}}=0{,}8\times20\ \mathrm{kg}
$$

**La masse du câble de traction est de 16 kg.**

### Q3.4

> [!INDICATION]
> Parcourir la colonne CMU du DT6. Chercher le premier modèle dont la charge maximale d’utilisation atteint ou dépasse la charge utile.

#### Solution

Le crochet de **désignation 13-8** est le premier du DT6 dont la charge maximale d’utilisation (CMU) atteint 4 800 kg ou plus. Sa CMU est de **5 300 kg** et sa masse est de **4,8 kg**.

> [!METHODE]
> La charge à lever doit rester inférieure ou égale à la CMU du crochet. Le modèle immédiatement inférieur n’admet que 3 150 kg, ce qui permet de justifier le choix de la première ligne compatible.

### Q3.5

> [!INDICATION]
> Isoler le terme auquel s’applique le coefficient 1,25. Ajouter ensuite les masses du crochet et du câble.

#### Solution

La condition sur la masse d’essai statique est

$$
\mathrm{CES}>1{,}25m_N+m_{\mathrm{crochet}}+m_{\text{câble}}
$$

Le membre de droite donne le seuil de masse.

$$
\mathrm{CES}_{\mathrm{seuil}}=(1{,}25\times5\,000+4{,}8+16)\ \mathrm{kg}
$$

$$
\boxed{\mathrm{CES}_{\mathrm{seuil}}=6\,270{,}8\ \mathrm{kg}}
$$

**Il faut retenir une masse d’essai supérieure à 6 270,8 kg**, soit au moins 6 271 kg si elle est exprimée en kilogrammes entiers. Les 6 300 kg donnés pour la suite satisfont cette condition.

> [!PIEGE]
> Le coefficient majore la capacité nominale de 5 000 kg. La charge utile de 4 800 kg sert à vérifier la manutention étudiée, tandis que la base de l’essai est la capacité nominale.

### Q3.6

> [!INDICATION]
> Additionner les masses portées par le rail dans la configuration d’essai. Appliquer ensuite la relation entre masse et poids.

#### Solution

La charge totale CT comprend la masse du chariot et les $6\,300\ \mathrm{kg}$ imposés pour la charge d’essai statique.

$$
\mathrm{CT}=m_{\mathrm{chariot}}+\mathrm{CES}
$$

$$
\boxed{\mathrm{CT}=6\,450\ \mathrm{kg}}
$$

Le poids correspondant est

$$
P_{\mathrm{CT}}=\mathrm{CT}\,g
$$

$$
\boxed{P_{\mathrm{CT}}=63\,274{,}5\ \mathrm{N}}
$$

### Q3.7

> [!INDICATION]
> Comparer la direction de la force appliquée dans le DT8 à l’axe de la poutre représentée dans le DT7. Observer la forme prise entre les appuis.

#### Solution

L’effort ponctuel est dirigé verticalement sur une poutre horizontale. La charge transversale courbe la portée entre ses appuis dans le plan vertical. Le rail est donc principalement sollicité en **flexion**.

### Q3.8

> [!INDICATION]
> Utiliser la seconde simulation du DT8. Sur son échelle de déplacement, chercher la valeur maximale et lire l’unité.

#### Solution

L’extrémité haute de l’échelle « URES (mm) » de la simulation de la portée 4 affiche $5{,}966\times10^0$. La flèche maximale lue est donc

$$
\boxed{f_4=5{,}966\ \mathrm{mm}}
$$

> [!PIEGE]
> La courbure du dessin sert à localiser la déformation. Sa valeur numérique se lit sur l’échelle en millimètres. Les 6 mm de la question suivante sont la valeur arrondie à employer ensuite.

### Q3.9

> [!INDICATION]
> Relever les longueurs des portées 1 et 4, puis utiliser les deux flèches de calcul données dans l’énoncé.

> [!INDICATION]
> Comparer chaque quotient aux deux bornes recommandées. Penser à ce qu’indique un grand indice sur l’amplitude de la flèche.

#### Solution

Le DT7 donne $L_1=6\,496\ \mathrm{mm}$ et $L_4=6\,275\ \mathrm{mm}$. Avec les flèches de calcul de 5 et 6 mm, les indices valent

$$
I_{s1}=\frac{6\,496}{5}
$$

$$
\boxed{I_{s1}=1\,299{,}2}
$$

$$
I_{s4}=\frac{6\,275}{6}
$$

$$
\boxed{I_{s4}\approx1\,045{,}8}
$$

**Les deux indices dépassent 1 000.** Les deux portées sont plus rigides que ce que recommande la plage indiquée. Les faibles flèches sont favorables à la précision de positionnement de la charge. Le résultat indique un surdimensionnement au regard du seul critère de rigidité étudié.

> [!METHODE]
> À longueur donnée, le quotient augmente lorsque la flèche diminue. Un indice au-dessus de la borne haute correspond donc à un excès de rigidité par rapport à la plage indiquée. Ce calcul examine la précision de positionnement et le dimensionnement sur deux portées.

## Partie 4 — Quelle épaisseur de radier faut-il choisir pour assurer la stabilité structurelle des petits bassins ?

Le radier est la dalle d’appui du bassin. Dans le modèle retenu par le sujet, on répartit le poids de l’eau sur une surface donnée et on en déduit l’épaisseur requise pour le sol rocailleux.

**Rappels de cours.** La pression moyenne est le quotient de l’intensité de la force perpendiculaire à la surface par l’aire chargée. Un kilonewton par mètre carré vaut un kilopascal. Le tableau de dimensionnement fait intervenir à la fois le type de sol et l’intervalle de pression.

### Q4.1

> [!INDICATION]
> Prendre la masse d’eau donnée au début de la partie 4. La convertir en kilogrammes, puis convertir le poids obtenu en kilonewtons.

#### Solution

Pour $m_{\mathrm{eau}}=158\,000\ \mathrm{kg}$ et $g=9{,}81\ \mathrm{m\cdot s^{-2}}$, le poids vaut

$$
N=m_{\mathrm{eau}}g
$$

$$
\boxed{N=1\,549{,}98\ \mathrm{kN}}
$$

soit environ **1 550 kN**.

> [!PIEGE]
> La partie fixe la masse d’eau utilisée dans le modèle du radier. Le calcul s’applique à un bassin, puisque les deux radiers sont étudiés séparément.

### Q4.2

> [!INDICATION]
> Rapporter le poids donné pour la suite à la surface extérieure du bassin. Conserver le kilonewton pour lire directement le résultat en kilopascals.

#### Solution

La pression moyenne sur la surface extérieure $S$ du bassin vaut

$$
p=\frac{N}{S}
$$

Pour $N=1\,550\ \mathrm{kN}$ répartis sur $40\ \mathrm{m^2}$, on obtient

$$
\boxed{p=38{,}75\ \mathrm{kPa}}
$$

### Q4.3

> [!INDICATION]
> Dans le DT9, repérer la ligne du sol rocailleux puis la colonne qui contient la pression calculée.

#### Solution

La pression de 38,75 kPa se situe dans la plage supérieure à 35 kPa et inférieure ou égale à 60 kPa. Sur la ligne « Rocailleux » du DT9, l’épaisseur de radier en béton armé correspondante est **45 cm**.

### Q4.4

> [!INDICATION]
> Comparer l’épaisseur prévue dans la case « Radier » du DT1 à celle trouvée dans le DT9. Utiliser le fait que les bassins sont structurellement identiques.

#### Solution

Le DT1 prévoit une épaisseur de **47 cm** par radier. Elle dépasse de 2 cm les 45 cm requis par le DT9. **Les deux petits bassins satisfont le critère de stabilité structurelle vérifié dans cette étude.**

## Partie A — Quel moteur choisir pour le levage du pont roulant ?

La chaîne d’énergie va du moteur au réducteur, puis au tambour et à la charge. On remonte de la charge vers le moteur pour déterminer la puissance mécanique à fournir et la vitesse de l’arbre moteur.

**Rappels de cours.** En translation uniforme, à force et vitesse de même direction et de même sens, la puissance utile vaut $Fv$. Le rendement d’un organe est le rapport de la puissance utile en sortie à la puissance reçue en entrée. Pour obtenir la vitesse dans une autre unité, un tour représente $2\pi$ radians et une minute représente 60 secondes.

### QA.1

> [!INDICATION]
> Repérer dans le DTS1 les deux hauteurs successives entre la position basse et la position haute du crochet.

> [!INDICATION]
> Convertir le temps de montée en secondes avant de déterminer la vitesse.

#### Solution

La course va du fond du bassin au niveau du sol, puis du sol à la position haute du crochet. D’après le DTS1, ces deux longueurs verticales sont de 10 m et 5 m.

$$
H_{\max}=H_1+H_2
$$

$$
\boxed{H_{\max}=15\ \mathrm{m}}
$$

En 7 min, soit 420 s, la vitesse moyenne de montée est

$$
v=\frac{H_{\max}}{t}
$$

$$
\boxed{v\approx0{,}0357\ \mathrm{m\cdot s^{-1}}}
$$

### QA.2

> [!INDICATION]
> Utiliser la masse maximale propre à la partie spécifique. Déterminer la force liée à son poids, puis appliquer la relation de puissance en translation.

#### Solution

La charge maximale de 6 700 kg exerce une force verticale vers le bas sur le crochet. En montée uniforme, sa valeur est

$$
F=m_{\max}g
$$

$$
\boxed{F=65\,727\ \mathrm{N}}
$$

Le crochet exerce sur la charge une force de même valeur dirigée vers le haut. La puissance utile pour soulever la charge est

$$
P_4=Fv
$$

$$
\boxed{P_4\approx2{,}35\ \mathrm{kW}}
$$

> [!PIEGE]
> La force exercée par la charge sur le crochet et celle exercée par le crochet sur la charge ont des sens opposés. Pour la puissance transmise à la charge, utilisez l’effort vers le haut, de même sens que la vitesse de montée.

### QA.3

> [!INDICATION]
> Dans le DTS3, identifier l’organe compris entre $P_3$ et $P_4$. Écrire son rendement pour remonter vers sa puissance d’entrée.

#### Solution

D’après le DTS3, $P_3$ est la puissance reçue par le tambour. Son rendement $\eta_{\mathrm{tambour}}$ vaut 92 % et sa puissance utile en sortie est $P_4$.

$$
P_3=\frac{P_4}{\eta_{\mathrm{tambour}}}
$$

$$
\boxed{P_3\approx2{,}55\ \mathrm{kW}}
$$

> [!METHODE]
> En remontant de la charge vers la source, on divise par le rendement de l’organe traversé. Vérifiez que la puissance reçue par le tambour est supérieure à la puissance qu’il transmet à la charge.

### QA.4

> [!INDICATION]
> Convertir le rayon du tambour en mètres. Isoler la vitesse angulaire dans la relation entre la vitesse du câble et celle du tambour.

> [!INDICATION]
> Passer des radians par seconde aux tours par seconde, puis aux tours par minute.

#### Solution

Le rayon du tambour vaut $100\ \mathrm{mm}$, soit $0{,}100\ \mathrm{m}$, d’après le DTS3. La relation de l’énoncé donne

$$
\Omega_3=\frac{v}{r}
$$

$$
\boxed{\Omega_3\approx0{,}357\ \mathrm{rad\cdot s^{-1}}}
$$

La fréquence de rotation en tours par minute vaut

$$
N_3=\frac{60\Omega_3}{2\pi}
$$

$$
\boxed{N_3\approx3{,}41\ \mathrm{tr\cdot min^{-1}}}
$$

### QA.5

> [!INDICATION]
> Écrire le rapport de réduction sous la forme vitesse d’entrée sur vitesse de sortie. Utiliser la vitesse de sortie donnée.

> [!INDICATION]
> Pour la puissance, identifier la puissance utile du réducteur et exprimer le rendement sous forme décimale.

#### Solution

Le rapport de réduction $i$ est le quotient de la vitesse d’entrée par la vitesse de sortie. Avec $i=438{,}67$ et la valeur imposée $N_3=3{,}4\ \mathrm{tr\cdot min^{-1}}$, on obtient

$$
N_2=iN_3
$$

$$
\boxed{N_2\approx1\,491\ \mathrm{tr\cdot min^{-1}}}
$$

Le réducteur délivre 2,55 kW avec un rendement $\eta_{\text{réducteur}}$ de 0,70. La puissance d’entrée est

$$
P_2=\frac{P_3}{\eta_{\text{réducteur}}}
$$

$$
\boxed{P_2\approx3{,}64\ \mathrm{kW}}
$$

> [!METHODE]
> Le rapport de réduction relie deux vitesses. Le rendement relie deux puissances. Pour contrôler les sens des calculs, le réducteur reçoit ici un arbre rapide et délivre un arbre lent, avec une puissance utile inférieure à celle reçue.

### QA.6

> [!INDICATION]
> Croiser l’identifiant IEC et le type dans le DTS4. Comparer les deux valeurs nominales de la ligne retenue aux besoins calculés en A.5.

#### Solution

Le DTS4 indique pour **IEC 112 type M4** une puissance nominale de **4,00 kW** et une vitesse nominale de **1 450 tr/min**. Le moteur couvre le besoin de 3,64 kW. Sa vitesse nominale est proche des 1 491 tr/min calculés, avec un écart d’environ 2,8 %. À la vitesse nominale $N_{\mathrm{nom}}$, le tambour effectue $N_{\mathrm{nom}}/i$ tours par minute et enroule $2\pi r$ mètres de câble par tour. La durée de montée en secondes vaut donc

$$
t=\frac{60H_{\max}i}{2\pi r N_{\mathrm{nom}}}
$$

$$
t=\frac{60\times15\times438{,}67}{2\pi\times0{,}100\times1\,450}\approx433\ \mathrm{s}
$$

**Le modèle convient si une montée en 7 min 13 s est admise.** Pour garantir une montée en 7 min, il reste à vérifier la vitesse effective en charge.

> [!METHODE]
> Une puissance nominale supérieure au besoin laisse une marge. Pour la vitesse, précisez l’écart. Avec 1 450 tr/min et le rapport de réduction du sujet, le tambour tournerait à environ 3,31 tr/min. Multipliez ce nombre de tours par minute par la circonférence $2\pi r$ pour obtenir la vitesse du câble en mètres par minute, puis déduisez-en la durée de la montée.

## Partie B — Quelle solution est envisagée pour éclairer le caisson hyperbare CX1800 ?

L’étude de l’éclairage commence par l’éclairement du livre. Elle se poursuit avec le nombre de tronçons du ruban et la vérification de son alimentation électrique.

**Rappels de cours.** Dans le modèle du sujet, l’éclairement en lux décroît avec le carré de la distance à la source. L’intensité lumineuse s’exprime en candelas. En courant continu, la puissance électrique vaut le produit de la tension par le courant. Le premier chiffre d’un indice IP décrit la protection contre la pénétration de corps solides et le second la protection vis-à-vis de l’eau.

### QB.1

> [!INDICATION]
> Sur le plan d’éclairage du DTS5, lire la valeur en lux à la distance demandée. Isoler l’intensité lumineuse dans la formule fournie.

#### Solution

Le plan d’éclairage du DTS5 indique **243 lx à 1,2 m** du ruban. L’intensité lumineuse se déduit de l’éclairement lu.

$$
I=Ed^2
$$

$$
I=243\times1{,}2^2\ \mathrm{cd}
$$

$$
\boxed{I\approx350\ \mathrm{cd}}
$$

> [!PIEGE]
> Le plan indique aussi le diamètre de la zone éclairée. La distance $d$ est celle entre le ruban et l’objet éclairé. Le calcul utilise la valeur en lux placée au niveau de la distance demandée.

### QB.2

> [!INDICATION]
> Dans une section circulaire du caisson, relier la position du bandeau à celle du livre pour déterminer la distance $d$.

> [!INDICATION]
> Utiliser l’intensité imposée et comparer l’éclairement à la valeur minimale indiquée dans l’énoncé.

#### Solution

Le bandeau est au sommet du caisson et le livre au centre. Leur distance est le rayon du caisson de diamètre 1,8 m, soit **0,90 m** selon le DTS6.

$$
E=\frac{I}{d^2}
$$

Avec l’intensité de 350 cd demandée, on obtient

$$
\boxed{E\approx432\ \mathrm{lx}}
$$

Cette valeur dépasse les 300 lx demandés sur le livre. **L’éclairement permet la lecture dans les conditions de l’étude.**

### QB.3

> [!INDICATION]
> Comparer la longueur interne du caisson à celle d’un tronçon dans la même unité. Seuls les tronçons entiers peuvent être installés.

#### Solution

La longueur interne du caisson est $L_{\mathrm{int}}=2{,}6\ \mathrm{m}$ d’après le DTS6. Un tronçon mesure $\ell=0{,}0357\ \mathrm{m}$.

$$
\frac{L_{\mathrm{int}}}{\ell}\approx72{,}83
$$

Un total de 73 tronçons occuperait $2{,}6061\ \mathrm{m}$ et dépasserait la longueur disponible. La partie entière du quotient donne **72 tronçons installables**.

### QB.4

> [!INDICATION]
> Multiplier le nombre de tronçons par leur longueur. Relever dans le DTS5 la consommation par mètre de ruban.

#### Solution

Avec 72 tronçons de longueur $\ell$, la longueur installée vaut

$$
L=72\ell
$$

$$
\boxed{L=2{,}5704\ \mathrm{m}}
$$

Le DTS5 donne une puissance linéique $p_{\mathrm{lin}}$ de 10 W par mètre. La puissance du ruban vaut

$$
P=p_{\mathrm{lin}}L
$$

$$
\boxed{P\approx25{,}7\ \mathrm{W}}
$$

### QB.5

> [!INDICATION]
> Relever la tension continue du ruban et déterminer son courant à partir de sa puissance.

> [!INDICATION]
> Dans le DTS7, repérer la ligne de la référence demandée qui fournit la tension relevée. Comparer le courant et la puissance disponibles aux besoins du bandeau.

#### Solution

Le ruban du DTS5 fonctionne sous **24 V continus**. Il consomme le courant

$$
I_{\mathrm{ruban}}=\frac{P}{U}
$$

$$
\boxed{I_{\mathrm{ruban}}\approx1{,}07\ \mathrm{A}}
$$

Le DTS7 donne pour la **GPV-35-24V** une sortie de 24 V continus et des limites nominales de 1,5 A et 36 W. **L’alimentation convient** puisque sa tension est celle du ruban et que le courant de 1,07 A et la puissance de 25,7 W restent inférieurs aux capacités de cette sortie.

> [!PIEGE]
> La puissance nominale se lit sur la ligne 24 V de la fiche. À tension compatible fixée, comparer les courants revient à comparer les puissances. Ici, 24 V multipliés par 1,5 A confirment les 36 W indiqués.

### QB.6

> [!INDICATION]
> Lire l’indice annoncé pour l’alimentation dans le DTS7. Décoder séparément ses deux chiffres en utilisant le DTS8.

#### Solution

L’alimentation est **IP67** d’après le DTS7. Le DTS8 associe au premier chiffre, **6**, l’étanchéité totale à la poussière. Le second chiffre, **7**, indique la protection contre une entrée d’eau en cas d’immersion temporaire, jusqu’à 1 m pendant 30 min. Sur ce plateau d’essais en milieu aquatique, cette protection se justifie par le risque d’immersion accidentelle de l’alimentation dans ces limites.

> [!PIEGE]
> Le DTS8 illustre la lecture d’un indice avec l’exemple IP65. Pour l’alimentation choisie, repérez dans la colonne des liquides la ligne du deuxième chiffre relevé sur le DTS7.

## Bilan

- **Énergie et CO₂ (Q1.3 à Q1.8).** Calculez le temps de marche d’abord, puis l’énergie. Chaque mois a son facteur d’émission. Fixez l’unité de comparaison à un bassin sur un an et appliquez la donnée de 4 500 kWh là où l’énoncé l’impose.
- **Stockage numérique (Q2.1 à Q2.5).** Construisez le débit à partir des pixels, du codage et de la cadence. La durée donne une quantité de données. Exprimez la taille de la vidéo et la capacité de la RAM dans la même unité avant le calcul du pourcentage de réduction.
- **Dimensionnement mécanique (Q3.2 à Q4.4).** Inventoriez les masses comprises dans chaque configuration. Vérifiez les flèches et les longueurs dans la même unité pour interpréter l’indice de rigidité. Pour choisir un radier, transformez le poids en pression avant de consulter le tableau du sol.
- **Choix d’un moteur (QA.2 à QA.6).** Remontez la chaîne en divisant successivement par les rendements et en utilisant le rapport de réduction pour la vitesse. Vérifiez ensuite la puissance et la vitesse nominales sur la même ligne du catalogue.
- **Éclairage et alimentation (QB.1 à QB.6).** Déterminez la distance de la source à la surface éclairée, puis l’éclairement. Utilisez le nombre entier de tronçons pour trouver la longueur et la puissance. Contrôlez enfin la tension, le courant disponible et les deux chiffres de l’indice IP.

Les prérequis à revoir sont les conversions d’unités, le bilan énergétique d’une chaîne de puissance et la lecture de tableaux de caractéristiques. Q2.4, Q3.9 et QA.5 entraînent à lire un seuil, à interpréter un rapport sans unité et à remonter d’un besoin à une caractéristique d’entrée.
