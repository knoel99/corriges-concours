# Bac technologique STI2D — Énergies et environnement — Nouvelle-Calédonie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/58ecbca1b008090c430b128243c0d45305ce70e2#diff-23d3ccb8d5844dead5622bf9ba73ccdafa2891559b49148fedcad5b15cc5a2dd) |

## Présentation du sujet

À Morsbach, en Moselle, les habitants trient leurs déchets dans des sacs de trois couleurs. Un seul camion les ramasse ensemble. Comment les séparer à l’arrivée, puis tirer parti des biodéchets et de la chaleur disponible sur le site ? Les **33 questions** suivent les flux de matière, d’information et d’énergie du centre du Sydeme et de la serre de Méthavalor.

| Étude | Temps conseillé et barème | Travail à prévoir |
|---|---|---|
| Partie commune, Q1.1 à Q4.4 | 2 h 30, 12 points | Comparer deux collectes, vérifier un convoyeur, décoder des messages Modbus et évaluer la production photovoltaïque. |
| Partie spécifique, QA.1 à QB.5 | 1 h 30, 8 points | Comparer deux modes de production de chaleur et d’électricité, puis choisir la régulation de la serre de 200 m². |

L’épreuve dure 4 h, avec calculatrice autorisée en mode examen ou de type collège sans mémoire. Les deux parties sont indépendantes et se traitent sur des copies séparées. Tous les documents réponses sont à rendre.

Les calculs sont courts. La difficulté tient surtout au choix des valeurs dans les documents techniques. Les questions Q1.1, Q2.1, Q3.1, QA.1 et QA.5 offrent des points de départ rapides. Garder du temps pour le chronogramme du DR3, la répartition des puissances du DTS4 et la comparaison des simulations du DTS7. Pour chaque vérification, préciser le critère avant de conclure.

## Partie commune — Le centre de tri multiflux

Les documents DT1 à DT8 décrivent le trajet des sacs, la commande des équipements et l’installation solaire. Les tableaux et les indications de tracé ci-dessous correspondent aux documents réponses DR1 à DR4.

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

La première comparaison porte sur les tonnages d’une année, la seconde sur une simulation de 50 ans. **Rappel de cours.** Une proportion en pourcentage s’applique à une valeur de référence. Une réduction relative se calcule en divisant l’économie réalisée par la valeur de départ.

### Q1.1
> [!INDICATION]
> Dans le DT2, relever la masse d’une journée de collecte. Combien de journées de ce type le site connaît-il en un an ?

> [!INDICATION]
> Appliquer chaque pourcentage à la même masse annuelle. La ligne des sacs verts, déjà renseignée sur le DR1, permet de vérifier le calcul.

#### Solution

Le centre reçoit les déchets 5 jours par semaine pendant 52 semaines, soit 260 jours. Si $m_j$ désigne la masse collectée par jour et $N_j$ le nombre de jours, la masse annuelle vaut

$$
M=m_j N_j.
$$

$$
M=760\times 260\ \mathrm{t}
$$

On trouve **197 600 tonnes par an**. Pour un flux représentant $p$ pour cent du total, on calcule sa masse par

$$
M_{\mathrm{flux}}=\frac{p}{100}M.
$$

| Ligne du DR1 | Part en masse | Calcul | Masse (t/an) |
|---|---:|---:|---:|
| Total du site | 100 % | $760\times 5\times 52$ | **197 600** |
| Verts, biodéchets | 26 % | $197\,600\times 0{,}26$ | **51 376** |
| Orange, recyclables | 34 % | $197\,600\times 0{,}34$ | **67 184** |
| Bleus, résiduels | 40 % | $197\,600\times 0{,}40$ | **79 040** |

> [!METHODE]
> Vérifier les deux colonnes séparément. Les parts doivent totaliser 100 % et les trois masses doivent redonner la masse annuelle. On peut également retrouver le total en divisant la masse des biodéchets par leur proportion.

### Q1.2
> [!INDICATION]
> Repérer le camion sur la figure 1. Suivre la flèche qui aboutit au camion et lire son libellé.

#### Solution

La flèche part de l’usine de méthanisation et précise que le camion est alimenté en **biométhane**. Les sacs verts fournissent les biodéchets à l’origine de ce carburant.

### Q1.3
> [!INDICATION]
> Repérer le zéro et les phases de transport et de production sur le DT3. Qu’indique l’absence de barre pour une phase donnée ?

> [!INDICATION]
> Pour remplir la dernière colonne du DR1, conserver le signe de chaque contribution. La valeur déjà fournie pour la production permet de contrôler l’échelle.

#### Solution

L’indicateur est la consommation d’énergie non renouvelable exprimée en **jours équivalents de consommation d’un Européen moyen**. Les valeurs lues représentent l’ensemble des 50 ans. Le transport consomme de l’énergie. Le biocarburant produit se substitue à une énergie non renouvelable et son effet se compte négativement.

| Collecte | Transport | Production | Total sur 50 ans |
|---|---:|---:|---:|
| Classique | 1 950 000 | 0 | **1 950 000** |
| Multiflux simultanée | 400 000 | −1 250 000 | **−850 000** |

La lecture graphique est approximative. Pour le multiflux, la somme des deux contributions donne, en jours équivalents,

$$
C_{\mathrm{multiflux}}=400\,000-1\,250\,000.
$$

$$
\boxed{C_{\mathrm{multiflux}}\simeq -850\,000}
$$

> [!PIEGE]
> La hauteur de la barre située sous l’axe mesure un crédit. En ajoutant sa valeur absolue, on transformerait une consommation évitée en consommation supplémentaire.

### Q1.4
> [!INDICATION]
> Commencer par comparer les transports seuls. Examiner ensuite si la production de biocarburant compense tout ou partie de la consommation du transport multiflux.

#### Solution

Le camion ramasse les sacs des trois couleurs en une tournée hebdomadaire. Dans le scénario classique du DT3, chaque catégorie donne lieu à une tournée distincte. On note $C_1$ la consommation du transport classique et $C_2$ celle du transport multiflux. Pour cette phase, le taux de réduction vaut

$$
r=\frac{C_1-C_2}{C_1}.
$$

$$
r=\frac{1\,950\,000-400\,000}{1\,950\,000}
$$

$$
\boxed{r\simeq 80\,\%}
$$

La production de biocarburant compense ensuite toute la consommation du transport multiflux. L’écart entre les bilans sur le cycle de vie vaut, en jours équivalents,

$$
\Delta C=C_{\mathrm{classique}}-C_{\mathrm{multiflux}}.
$$

$$
\Delta C\simeq 1\,950\,000-(-850\,000)
$$

**Le multiflux économise environ 2 800 000 jours équivalents sur 50 ans** par rapport à la collecte classique. Le crédit net propre au multiflux, calculé en Q1.3 sur l’indicateur d’énergie non renouvelable, est d’environ 850 000 jours équivalents.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

L’objectif de 18 remorques de recyclables par jour est traduit dans l’énoncé par une cadence minimale sur chaque ligne. **Rappel de cours.** Le débit compte des sacs par seconde. La vitesse mesure la distance parcourue en une seconde. L’écartement entre deux sacs de même couleur relie ces deux grandeurs.

### Q2.1
> [!INDICATION]
> La formule du volume utilise le rayon. Convertir le diamètre en mètres avant de passer à la puissance trois.

#### Solution

Le diamètre est de 50 cm, soit 0,50 m. Le rayon $R$ vaut $D/2$, soit 0,25 m. Pour la sphère modélisant un sac plein,

$$
V=\frac{4\pi R^3}{3}.
$$

$$
V=\frac{4\pi\times 0{,}25^3}{3}\ \mathrm{m^3}
$$

$$
\boxed{V\simeq 0{,}06545\ \mathrm{m^3}}
$$

On retient **environ 0,065 m³**, soit **65 L**, puisqu’un mètre cube contient 1 000 litres.

> [!PIEGE]
> Employer le diamètre à la place du rayon multiplie le volume par huit. La conversion en litres donne un moyen rapide de repérer cette erreur.

### Q2.2
> [!INDICATION]
> Relire la présentation de la remorque de 90 m³. L’énoncé y donne le nombre théorique auquel appliquer la majoration.

#### Solution

Une remorque contient théoriquement 1 384 sacs. La déformation et le remplissage partiel réduisent la place occupée par chacun. Le nombre de sacs augmente donc de 25 %. L’augmentation seule représente $0{,}25\times 1\,384$, soit 346 sacs.

$$
N_{\text{réel}}=N_{\mathrm{th}}\left(1+\frac{25}{100}\right)
$$

$$
N_{\text{réel}}=1\,384\times 1{,}25
$$

$$
\boxed{N_{\text{réel}}=1\,730\ \text{sacs par remorque}}
$$

> [!METHODE]
> Le modèle sphérique de Q2.1 fournit un volume approché. Reprendre l’effectif théorique explicite pour la majoration. Pour vérifier la cadence, l’énoncé adopte ensuite une nouvelle valeur de dimensionnement de 1 800 sacs par remorque.

### Q2.3
> [!INDICATION]
> Sur la figure 2, repérer deux sacs orange successifs. Quelle distance doit avancer la file pendant le temps qui sépare leurs passages ?

#### Solution

Sur une ligne, le débit minimal d’un sac orange toutes les 5 s correspond à $Q=0{,}20\ \mathrm{sac/s}$. Le croquis cote 1,5 m entre deux sacs orange successifs, même si des sacs d’autres couleurs s’intercalent.

$$
v_{\min}=\frac{d}{\Delta t_{\max}}
$$

$$
v_{\min}=\frac{1{,}5}{5}\ \mathrm{m\cdot s^{-1}}
$$

$$
\boxed{v_{\min}=0{,}30\ \mathrm{m\cdot s^{-1}}}
$$

On retrouve la même valeur par $v_{\min}=Qd$ en prenant 1,5 m d’avance par sac orange.

> [!PIEGE]
> Le débit imposé concerne déjà une ligne. Les cinq lignes travaillent en parallèle. À la cadence minimale, elles traitent ensemble un sac orange par seconde. Les 18 remorques de 1 800 sacs représentent alors 32 400 sacs, soit 9 h de tri effectif à cette cadence.

### Q2.4
> [!INDICATION]
> Comparer la référence inscrite sous la vis de la figure 2 aux deux références du DT5. Lire la vitesse en sortie de l’ensemble vis et motoréducteur.

> [!INDICATION]
> Pour contrôler la valeur du tableau, chercher quelle longueur la vis fait avancer en un tour, puis convertir les tours par minute en tours par seconde.

#### Solution

La référence **NORD SK 9052.1 AZBH 132 LH/4 TF** correspond au modèle 1. La vis a un pas $p$ de 510 mm, soit 0,510 m. L’arbre de sortie du réducteur tourne à $n=37\ \mathrm{tr/min}$. En une minute, la vis fait avancer les sacs de $pn$ mètres.

$$
v=\frac{pn}{60}
$$

$$
v=\frac{0{,}510\times 37}{60}\ \mathrm{m\cdot s^{-1}}
$$

$$
\boxed{v=0{,}3145\ \mathrm{m\cdot s^{-1}}}
$$

La valeur concorde avec le DT5 et dépasse les 0,30 m/s requis. Le temps entre deux sacs orange successifs donne une seconde vérification.

$$
\Delta t=\frac{d}{v}
$$

$$
\Delta t\simeq 4{,}77\ \mathrm{s}
$$

**Le modèle 1 respecte l’intervalle maximal de 5 s.** Le modèle 2, à 0,2295 m/s, ne convient pas.

> [!METHODE]
> Lorsqu’un critère porte sur un débit minimal, une vitesse supérieure au minimum convient. Avec le même espacement, cela correspond à une durée inférieure au maximum autorisé.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

## Étude de la technologie de communication

Le poste de contrôle communique par Modbus sur une liaison RS 485. **Rappel de cours.** L’adresse désigne le ou les destinataires. Pour comprendre ce qu’ils doivent faire, il faut ensuite interpréter les champs de fonction et de donnée à l’aide du document propre à l’installation.

### Q3.1
> [!INDICATION]
> Imaginer qu’une trappe soit restée dans la position commandée pour le dernier sac de la veille. Que risque le premier sac du matin ?

#### Solution

Un sac qui arrive devant une trappe ouverte peut tomber dans le bac associé, quelle que soit sa couleur. Le poste de contrôle commence donc par **fermer toutes les trappes des cinq chaînes**. Ce retour à un état connu évite une erreur de tri dès le premier passage. L’ordre convient aussi aux trappes déjà fermées.

### Q3.2
> [!INDICATION]
> Dans le DT6, lire le bloc du poste de contrôle. Chercher le champ qui permet de joindre les cinq chaînes en un seul envoi.

#### Solution

Le DT6 autorise le préfixe `X` pour écrire une valeur hexadécimale. Le bloc du poste de contrôle indique **`X00` pour diffuser un message à toutes les chaînes**. La donnée commandant la fermeture de l’ensemble des trappes est déjà présente dans le DR2.

| Début | Adresse | Fonction | Donnée | Contrôle | Fin |
|---|---|---|---|---|---|
| start | **`X00`** | `X10` | `X15` | `XX` | end |

> [!PIEGE]
> Les mots « toutes les chaînes » et « toutes les trappes » renvoient à deux champs différents. Le premier fixe les destinataires, le second précise la portée de la manœuvre.

### Q3.3
> [!INDICATION]
> Suivre le DT6 de haut en bas. Chercher d’abord le bloc portant l’adresse du DR2, puis la ligne d’ouverture ou de fermeture qui contient la donnée reçue.

#### Solution

La trame contient successivement `X30`, `X06` et `X01` dans les champs adresse, fonction et donnée. L’adresse conduit à la chaîne n° 3. Parmi ses trappes, le bloc 3.1 associe `X01` à l’ouverture pour les sacs orange.

| Rubrique du DR2 | Valeur à reporter |
|---|---|
| N° de chaîne de tri | **3** |
| Trappe associée | **Sacs orange** |
| Sens de manœuvre | **Ouvrir** |
| Objectif de tri atteint | **Oui** |

Le capteur a reconnu un sac orange. En s’ouvrant, la trappe choisie le dirige vers le convoyeur du bac des recyclables. **La commande correspond à la couleur détectée.**

## Étude de la fiabilité de la communication — Décodage d’une trame Modbus

**Rappel de cours.** Un octet contient huit bits de données. Le mode RTU retenu ajoute des bits de synchronisation et de contrôle. Le chronogramme représente l’ordre d’émission, alors que l’écriture habituelle d’un nombre binaire place le bit de poids fort à gauche.

### Q3.4
> [!INDICATION]
> Partir du premier passage du bus au niveau bas. Comparer les cases de la figure 4 à celles du DR3 et écarter les intervalles de repos.

#### Solution

Avant le caractère, le bus est au repos au niveau haut. Le bit de départ marque le début de la transmission. On additionne les durées élémentaires du départ à l’arrêt inclus.

| Champ | Départ | Données | Parité | Arrêt |
|---|---:|---:|---:|---:|
| Nombre de bits | 1 | 8 | 1 | 1 |

$$
N=1+8+1+1
$$

$$
\boxed{N=11\ \text{bits par caractère}}
$$

Sur le DR3, **entourer les huit cases de données** comprises entre la fin du départ et le début de la parité. Elles occupent les positions 2 à 9 du caractère.

| Rang dans l’ordre d’émission | Bit 0 | Bit 1 | Bit 2 | Bit 3 | Bit 4 | Bit 5 | Bit 6 | Bit 7 |
|---|---|---|---|---|---|---|---|---|
| Niveau | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |

> [!METHODE]
> Un palier bas qui dure trois intervalles correspond à trois zéros. Pour compter les bits, se servir de la largeur d’une case, même quand le signal ne change pas de niveau.

### Q3.5
> [!INDICATION]
> Lire la durée indiquée par la double flèche du DR3. La convertir en secondes avant de chercher combien de fois cette durée tient dans une seconde.

#### Solution

On lit **104,16 µs par bit**. Une microseconde vaut un millionième de seconde. Le débit est l’inverse de la durée $T_b$ d’un bit.

$$
D=\frac{1}{T_b}
$$

$$
D=\frac{1}{104{,}16\times 10^{-6}}\ \mathrm{bit\cdot s^{-1}}
$$

$$
D\simeq 9\,600{,}6\ \mathrm{bit\cdot s^{-1}}
$$

La durée du DR3 est donnée avec une précision limitée. On retrouve **environ 9 600 bit/s**, en accord avec les 9 600 bauds configurés puisque chaque symbole représente ici un bit.

### Q3.6
> [!INDICATION]
> Pour chronométrer le caractère complet, retrouver le nombre d’intervalles décomptés en Q3.4.

#### Solution

Chaque intervalle dure $T_b$. Pour les onze intervalles du caractère, on obtient

$$
T_{\mathrm{car}}=N T_b.
$$

$$
T_{\mathrm{car}}=11\times104{,}16\ \mathrm{\mu s}
$$

$$
T_{\mathrm{car}}=1\,145{,}76\ \mathrm{\mu s}
$$

Il faut donc **environ 1,146 ms pour transmettre un octet encadré**.

> [!PIEGE]
> Le produit de huit par la durée d’un bit mesure seulement la partie utile. Il manquerait le départ, la parité et l’arrêt.

### Q3.7
> [!INDICATION]
> Compter les niveaux hauts parmi les seules données. Décider si l’ajout d’un niveau haut dans la case libre permettrait d’obtenir un nombre pair de 1.

#### Solution

Le DR3 comporte deux bits de données à 1, aux rangs 0 et 4. En parité paire, le total sur les huit données et la parité doit rester pair. **Le bit de parité vaut donc 0.**

Le dernier bit de données vaut déjà 0. On prolonge le palier bas d’une case entière puis on remonte au niveau haut du bit d’arrêt.

| Départ | Données dans le temps | Parité | Arrêt |
|---|---|---|---|
| `0` | `1 0 0 0 1 0 0 0` | **`0`** | `1` |

### Q3.8
> [!INDICATION]
> La figure 4 commence l’émission par le bit de poids faible. Observer où ce bit doit être placé dans la grille du DR3.

> [!INDICATION]
> Une fois les bits rangés, les grouper par quatre pour obtenir les chiffres hexadécimaux.

#### Solution

Le premier bit transmis, $b_0$, doit occuper la dernière case à droite. Le cinquième bit émis est $b_4$. Ces deux bits sont les seuls à 1.

| Rang demandé | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| Valeur binaire | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

Les deux groupes `0001` valent chacun 1. Les valeurs à écrire sont **`0001 0001` en binaire** et **`X11` en hexadécimal**.

> [!METHODE]
> Pour vérifier le sens de lecture, additionner les poids des bits à 1. On trouve $2^4+2^0$, soit 17 en décimal. Un groupe de seize et une unité donnent bien les deux chiffres hexadécimaux obtenus.

### Q3.9
> [!INDICATION]
> Revenir au bloc de la chaîne concernée dans le DT6. Un sac bleu arrive. Que doit-il se passer lorsqu’il passe au droit du bac orange ?

> [!INDICATION]
> Pour discuter la portée de la parité, imaginer successivement l’inversion d’un bit, puis de deux bits.

#### Solution

Pour la chaîne n° 3 indiquée dans l’énoncé, le code `X11` demande de **fermer la trappe des sacs orange**. Le sac bleu peut ainsi passer devant ce bac sans y tomber. Le message a le sens attendu et le nombre de 1 est pair. **Aucune erreur n’est détectée sur cet octet.**

La parité change si un seul bit est inversé. Elle détecte plus généralement un nombre impair d’inversions dans les données et la parité. Par exemple, si les deux 1 des données devenaient tous deux des 0, la parité resterait paire malgré le changement d’octet.

> [!PIEGE]
> Le code de la manœuvre s’interprète dans le champ de donnée. L’identification de la chaîne vient du contexte de la question ou du champ d’adresse. Le contrôle de parité, lui, porte sur les bits transmis.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

La production de la toiture est vendue au réseau. **Rappel de cours.** Un rendement compare l’énergie utile à l’énergie reçue sur la même durée. Si toute la sortie du premier convertisseur alimente le second, leurs rendements se multiplient.

### Q4.1
> [!INDICATION]
> Suivre l’énergie depuis le Soleil jusqu’au réseau. Dans le DT7, relever le rendement correspondant au type de module indiqué sur le DR4.

> [!INDICATION]
> Se demander quelle grandeur doit être connue pour appliquer un tarif en euros par kilowattheure et à quel endroit la mesurer.

#### Solution

Les cellules des panneaux produisent du courant continu. L’onduleur adapte cette production aux caractéristiques du réseau. Le DR4 se complète dans le sens du transfert.

| Dispositif | Énergie reçue | Fonction et résultat |
|---|---|---|
| Panneaux standard, 15 % | Solaire | Convertir le rayonnement en énergie électrique continue (DC) |
| Onduleur, 96 % | Électrique continue | Adapter l’énergie au réseau en produisant du courant alternatif (AC) à 400 V et 50 Hz |
| Compteur, en amont du réseau Enedis | Électrique alternative | Comptabiliser en kWh l’énergie effectivement livrée |

**Le compteur établit la quantité d’énergie à payer au Sydeme.** En le plaçant après l’onduleur, on mesure ce qui parvient au réseau après les pertes de conversion.

Sur 100 unités d’énergie solaire, les modules en restituent 15. L’onduleur transmet 96 % de ces 15 unités.

$$
\eta_{\mathrm{global}}=\eta_{\mathrm{modules}}\eta_{\mathrm{onduleur}}
$$

$$
\eta_{\mathrm{global}}=0{,}15\times0{,}96
$$

$$
\boxed{\eta_{\mathrm{global}}=14{,}4\,\%}
$$

### Q4.2
> [!INDICATION]
> Dans le tableau du DT8, distinguer l’ensoleillement de l’énergie électrique délivrée en alternatif. Sélectionner la ligne qui couvre l’année entière.

> [!INDICATION]
> Former une recette en euros par an. Choisir ensuite le sens du quotient qui donne une durée en années.

#### Solution

La colonne « AC Energy » de la ligne « Annual » indique **48 575 kWh**. Cette valeur est déjà celle de l’énergie électrique en sortie d’onduleur. Toute la production est vendue au prix unitaire $p$ de 0,19 €/kWh.

$$
G=E_{\mathrm{an}}p
$$

$$
G=48\,575\times0{,}19\ \text{euros/an}
$$

$$
\boxed{G=9\,229{,}25\ \text{euros/an}}
$$

À tarif et production constants, cette recette se répète chaque année. Le temps de retour simple pour un coût initial $I$ est donc

$$
t_r=\frac{I}{G}.
$$

$$
t_r=\frac{150\,000}{9\,229{,}25}\ \text{ans}
$$

$$
\boxed{t_r\simeq16{,}25\ \text{ans}}
$$

Un quart d’année représente trois mois. Il faut **environ 16 ans et 3 mois** pour que les ventes cumulées couvrent l’investissement, hors autres dépenses.

> [!PIEGE]
> Les 49,68 kWc caractérisent la puissance crête de l’installation. La vente porte sur des kWh. Multiplier de nouveau l’énergie annuelle du DT8 par le rendement de Q4.1 reviendrait à compter deux fois les conversions.

### Q4.3
> [!INDICATION]
> Utiliser la quantité annuelle d’électricité livrée. Convertir le facteur d’émission en kilogrammes par kilowattheure avant le produit.

#### Solution

Selon l’hypothèse de l’énoncé, chaque kilowattheure solaire livré remplace un kilowattheure dont la production aurait émis en moyenne 80 g de CO₂. Le facteur $f$ représente donc 0,080 kg de CO₂ par kWh.

$$
m_{\mathrm{CO_2}}=E_{\mathrm{an}}f
$$

$$
m_{\mathrm{CO_2}}=48\,575\times0{,}080\ \mathrm{kg}
$$

$$
\boxed{m_{\mathrm{CO_2}}=3\,886\ \mathrm{kg}}
$$

L’économie annuelle ainsi estimée est de **3,886 tonnes de CO₂**.

### Q4.4
> [!INDICATION]
> Distinguer les recettes annuelles, le délai nécessaire pour retrouver la mise de départ et les émissions évitées. De quelles données aurait-on besoin pour conclure sur toute la durée d’exploitation ?

#### Solution

**Sur le plan environnemental**, les 216 panneaux occupent 420 m² de toiture existante. Ils permettent d’éviter environ 3,9 t de CO₂ par an avec le facteur de l’énoncé. Cette évaluation porte sur la production d’électricité remplacée.

**Sur le plan économique**, les recettes brutes de 9 229 € par an sont appréciables, mais le retour simple dépasse 16 ans. L’exploitation doit durer assez longtemps pour couvrir aussi l’entretien et les éventuels remplacements. **Le bilan environnemental étudié est favorable et la rentabilité finale reste conditionnée aux coûts et à la durée de service.**

> [!METHODE]
> Pour discuter un investissement, rattacher chaque conclusion à un résultat chiffré. Une recette annuelle permet d’évaluer le temps de retour simple. Pour calculer un bénéfice, il faut connaître les autres dépenses.

## Partie spécifique — Énergies et environnement — Serre pédagogique

Les biodéchets alimentent le digesteur de Méthavalor. La serre récupère une partie de la chaleur produite sur place. Il faut d’abord vérifier si cette ressource couvre ses besoins, puis examiner comment maintenir la température souhaitée.

## Partie A — L’intérêt environnemental de la solution de cogénération et de l’échangeur de chaleur est-il vérifié ?

**Rappel de cours.** Un bilan de puissance compare, en kW, l’entrée d’un système à ses sorties utiles et à ses pertes. Le choix du système est important. Une même puissance peut sortir d’un équipement et devenir l’entrée du suivant.

### QA.1
> [!INDICATION]
> Sur le DTS3, suivre jusqu’à la serre les différentes sorties de l’unité de méthanisation. Dans le DTS1, comparer les besoins d’une serre tropicale à ceux des deux autres serres.

#### Solution

Le groupe de cogénération produit de l’électricité revendue et dégage de la chaleur. C’est **la chaleur récupérée et transportée par l’eau chaude** qui contribue directement au chauffage de la serre.

Les plantes tropicales demandent une ambiance chaude et très humide, difficile à conserver dehors en hiver en Lorraine. Utiliser cette chaleur disponible sur place permet aux élèves **d’observer des espèces peu adaptées au climat local**. La serre illustre aussi la valorisation des biodéchets par la méthanisation et l’emploi du compost.

### QA.2
> [!INDICATION]
> Sur le DRS1, repérer l’arbre reliant le moteur à l’alternateur. Identifier la nature de la puissance de part et d’autre de chacun des deux appareils.

> [!INDICATION]
> Observer où aboutissent les deux flèches qui quittent le groupe en dehors de la sortie électrique. L’une des deux alimente un autre équipement.

#### Solution

Le digesteur produit du **biogaz**. Sa combustion dans le moteur entraîne la rotation de l’arbre de l’alternateur. Celui-ci convertit la puissance mécanique reçue en puissance électrique.

| Flèche du DRS1 | Indication à porter |
|---|---|
| Vers le moteur | Biogaz, apport de puissance chimique de 1 719 kW |
| Du moteur à l’alternateur | Puissance mécanique |
| De l’alternateur vers le réseau | Puissance électrique de 727 kW |
| Du groupe vers l’échangeur principal | Puissance thermique utile de 706 kW |
| Vers le bas, hors du groupe | Pertes thermiques et mécaniques |

La puissance mécanique est **interne au groupe**. Le bilan du groupe complet fait intervenir les deux sorties utiles et les pertes.

### QA.3
> [!INDICATION]
> Entourer mentalement l’ensemble moteur et alternateur. Parmi les flèches qui traversent ce contour, lesquelles correspondent à un service rendu ?

#### Solution

Pour le groupe en fonctionnement établi, la puissance chimique entrante se répartit entre les deux puissances valorisées et les pertes. La part utile est

$$
P_{\mathrm{utile}}=P_{\text{élec}}+P_{\mathrm{th}}.
$$

$$
P_{\mathrm{utile}}=(727+706)\ \mathrm{kW}
$$

On obtient 1 433 kW utiles. La différence avec l’entrée donne les pertes.

$$
P_{\mathrm{pertes}}=P_{\text{entrée}}-P_{\mathrm{utile}}
$$

$$
P_{\mathrm{pertes}}=(1\,719-1\,433)\ \mathrm{kW}
$$

$$
\boxed{P_{\mathrm{pertes}}=286\ \mathrm{kW}}
$$

Le rendement global rapporte la puissance utile totale à la puissance du biogaz consommé.

$$
\eta=\frac{P_{\mathrm{utile}}}{P_{\text{entrée}}}
$$

$$
\eta=\frac{1\,433}{1\,719}
$$

$$
\boxed{\eta\simeq83{,}4\,\%}
$$

> [!PIEGE]
> Le quotient $727/1\,719$ donne le seul rendement électrique. Comme l’eau chaude est utilisée, la puissance thermique récupérée compte aussi dans le rendement de cogénération.

### QA.4
> [!INDICATION]
> Les deux solutions doivent livrer les mêmes puissances électrique et thermique. Pour chaque filière séparée, la puissance de sortie et le rendement sont connus.

> [!INDICATION]
> Isoler l’entrée dans la formule du rendement. Pour évaluer l’économie relative, prendre comme référence la somme des consommations des deux filières séparées.

#### Solution

La puissance à fournir sous forme de combustible est plus grande que la puissance utile, puisque chaque filière a des pertes.

$$
P_{\mathrm{comb}}=\frac{P_{\mathrm{utile}}}{\eta}
$$

| Filière du DRS2 | Sortie imposée | Rendement | Calcul en kW | Entrée combustible |
|---|---:|---:|---:|---:|
| Centrale électrique | 727 kW | 50 % | $727/0{,}50$ | **1 454 kW** |
| Chaudière | 706 kW | 93 % | $706/0{,}93$ | **Environ 759 kW** |

Les deux filières ont donc besoin d’environ **2 213 kW** de puissance de combustible. Avec la cogénération, 1 719 kW suffisent pour les mêmes productions. L’écart est

$$
\Delta P=P_{\text{séparé}}-P_{\text{cogénération}}.
$$

$$
\Delta P\simeq(2\,213-1\,719)\ \mathrm{kW}
$$

$$
\boxed{\Delta P\simeq494\ \mathrm{kW}}
$$

Pour une même durée de fonctionnement, la diminution relative d’énergie consommée est

$$
r=\frac{\Delta P}{P_{\text{séparé}}}.
$$

$$
\boxed{r\simeq22{,}3\,\%}
$$

**La cogénération réduit d’environ 22 % l’énergie consommée sous forme de combustible à service égal.** Elle tire parti de la chaleur dégagée lors de la production électrique. Elle peut ainsi réduire le recours aux énergies fossiles selon les sources remplacées.

> [!METHODE]
> Contrôler le bilan par les pertes. Les filières séparées perdent environ 780 kW sur les 2 213 kW reçus. En retranchant les 286 kW perdus en cogénération, on retrouve les 494 kW économisés.

### QA.5
> [!INDICATION]
> Dans le circuit de récupération du DTS3, suivre les conduites du moteur et celles de l’eau de chauffage. Chercher leur point de transfert thermique.

#### Solution

Le composant commun aux deux circuits est **l’échangeur de chaleur**. Le fluide le plus chaud cède de l’énergie au plus froid à travers une paroi. Les deux fluides restent séparés.

### QA.6
> [!INDICATION]
> Dans le DTS4, partir de l’entrée de l’échangeur principal et appliquer d’abord son efficacité. Repérer ensuite les deux branches alimentées par la sortie utile.

> [!INDICATION]
> L’une des branches chauffe le digesteur. Quelle puissance reste-t-il pour l’émetteur de la serre ?

#### Solution

La puissance thermique de 706 kW du DRS1 est arrondie. Le DTS4 donne 706,31 kW à l’entrée de l’échangeur. Son efficacité $e$ vaut 95 % dans le modèle du sujet.

$$
P_{\mathrm{utile}}=eP_{\text{entrée}}
$$

$$
P_{\mathrm{utile}}=0{,}95\times706{,}31\ \mathrm{kW}
$$

$$
\boxed{P_{\mathrm{utile}}\simeq671\ \mathrm{kW}}
$$

La puissance utile se répartit entre le digesteur et l’émetteur de la serre. Le digesteur reçoit 87,23 kW. En gardant les décimales du premier calcul, il reste

$$
P_{\mathrm{serre}}=P_{\mathrm{utile}}-P_{\mathrm{digesteur}}.
$$

$$
P_{\mathrm{serre}}=(670{,}9945-87{,}23)\ \mathrm{kW}
$$

$$
\boxed{P_{\mathrm{serre}}\simeq584\ \mathrm{kW}}
$$

> [!PIEGE]
> La dérivation vers le digesteur se situe après l’échangeur. Retrancher son prélèvement avant d’appliquer l’efficacité modifierait le bilan des deux branches.

### QA.7
> [!INDICATION]
> Pour garantir le chauffage dans les deux configurations du DTS2, retenir celle qui laisse s’échapper le plus de chaleur. La comparer à la puissance qui parvient effectivement à la serre.

#### Solution

Les deux simulations concernent 200 m² de serre à 28 °C. Les déperditions calculées sont de 389 kW pour le verre double vitrage et de 412 kW pour le polycarbonate. Le second cas exige donc le plus de chauffage. On remplit le DRS3 avec les valeurs suivantes.

| Grandeur | Valeur |
|---|---:|
| Puissance nécessaire dans le cas du polycarbonate | **412 kW** |
| Puissance disponible à l’émetteur | **584 kW** |

En régime établi, la puissance de chauffage doit au moins compenser les déperditions. La marge s’évalue par différence.

$$
P_{\mathrm{marge}}=P_{\mathrm{serre}}-P_{\mathrm{besoin,max}}
$$

$$
P_{\mathrm{marge}}\simeq(584-412)\ \mathrm{kW}
$$

$$
\boxed{P_{\mathrm{marge}}\simeq172\ \mathrm{kW}}
$$

**La récupération suffit pour le chauffage de la serre**, y compris pour le matériau le plus défavorable, tant que le groupe fournit la puissance étudiée. Aucun apport de chaleur payant supplémentaire n’est nécessaire dans cette situation.

## Partie B — La stabilité de la régulation de température de la serre pédagogique est-elle vérifiée ?

Après la vérification de la puissance disponible, il reste à décider quand chauffer. **Rappel de cours.** Dans une boucle de régulation, le comparateur calcule l’écart entre la consigne et la mesure. Une commande tout ou rien possède deux états. Avec une hystérésis, le passage d’un état à l’autre dépend de deux seuils et l’état précédent est conservé entre eux.

### QB.1
> [!INDICATION]
> Placer la consigne sur le même axe que les deux courbes du DRS4. Pour trouver l’écart maximal, repérer les deux extrêmes de la température intérieure sans chauffage.

> [!INDICATION]
> Distinguer l’écart entre intérieur et extérieur de l’écart entre intérieur et consigne. Lequel est demandé pour vérifier l’ambiance de la serre ?

#### Solution

Sur le DRS4, **tracer une horizontale à 28 °C**, entre les graduations 25 et 30 °C, de janvier à décembre. La température intérieure non chauffée suit l’évolution saisonnière de la température extérieure. Elle lui reste supérieure. L’écart entre les deux courbes est plus marqué en été.

| Mois | Extérieur | Intérieur sans chauffage | Consigne moins intérieur |
|---|---:|---:|---:|
| Janvier | −3,7 °C | 0 °C | +28 °C |
| Juillet | 15,3 °C | 32 °C | −4 °C |
| Août | 14,4 °C | 30 °C | −2 °C |

La valeur absolue de l’écart à la consigne est maximale en janvier.

$$
\Delta T_{\max}=\lvert T_{\mathrm{consigne}}-T_{i,\mathrm{janvier}}\rvert
$$

$$
\Delta T_{\max}=\lvert28-0\rvert\ ^\circ\mathrm{C}
$$

$$
\boxed{\Delta T_{\max}=28\ ^\circ\mathrm{C}}
$$

**Il faut chauffer en hiver et pouvoir évacuer l’excès de chaleur en été.** En juillet, la température intérieure dépasse déjà la consigne de 4 °C sans chauffage.

### QB.2
> [!INDICATION]
> Repérer sur le DTS5 l’indice de protection du boîtier. Dans le DTS6, identifier le chiffre qui concerne les liquides et consulter la définition correspondante.

> [!INDICATION]
> Vérifier séparément la plage de mesure et les conditions ambiantes admissibles. Les comparer au climat tropical du DTS1.

#### Solution

La plage de température ambiante du DTTH va de −40 à +60 °C. Elle contient la consigne de 28 °C. La fiche annonce un boîtier **IP65**.

| Chiffre | Signification dans le DTS6 |
|---|---|
| 6, protection contre les solides | Boîtier étanche à la poussière |
| 5, protection contre les liquides | Protection contre les jets d’eau de toutes directions |

**Le critère demandé pour les jets d’eau est satisfait.** Il reste une réserve concernant l’humidité. Le transmetteur mesure de 0 à 100 % d’humidité relative, mais le constructeur spécifie une humidité ambiante de 0 à 90 % sans condensation. Or le DTS1 indique 98 % pour la serre tropicale.

**Le fonctionnement du boîtier directement exposé à 98 % d’humidité relative n’est donc pas garanti.** Pour valider l’ensemble, il faudrait que les conditions ambiantes à son emplacement respectent les limites du DTS5.

> [!METHODE]
> Distinguer trois vérifications sur une fiche de capteur. La plage de mesure concerne la grandeur observée. Les conditions d’emploi concernent le milieu où l’appareil fonctionne. L’indice IP décrit la protection de son enveloppe.

### QB.3
> [!INDICATION]
> Repérer les signes du comparateur sur le DRS5. Tester une température intérieure trop basse puis une température trop élevée pour trouver le signe de l’écart dans chaque cas.

#### Solution

Sur les deux schémas, on écrit **28 °C** à l’entrée de consigne. La consigne entre avec le signe positif. La température $T_i$ mesurée par le transmetteur revient avec le signe négatif.

$$
\varepsilon=T_{\mathrm{consigne}}-T_i
$$

En hiver, si la température tombe sous 27 °C, l’écart dépasse un degré dans le sens positif. En été, si elle dépasse 29 °C, l’écart devient inférieur à moins un degré.

| Boucle du DRS5 | Perturbation | Inscription au comparateur | Effet recherché |
|---|---|---|---|
| Hiver | Déperditions thermiques | $\boxed{\varepsilon>+1\,^\circ\mathrm{C}}$ | Déclencher le chauffage |
| Été | Apports thermiques | $\boxed{\varepsilon<-1\,^\circ\mathrm{C}}$ | Arrêter le chauffage |

> [!METHODE]
> À 26 °C, l’écart vaut +2 °C. À 30 °C, il vaut −2 °C. Ces deux essais permettent de contrôler les signes des inégalités avant de les reporter sur le schéma.

### QB.4
> [!INDICATION]
> Sur le DRS6, partir du bloc de consigne et suivre les flèches jusqu’à l’interrupteur. Quel bloc reçoit l’écart et conserve la mémoire de l’état de la commande ?

> [!INDICATION]
> Pour chaque scénario du DTS7, regarder d’abord la courbe de température intérieure, puis les impulsions du chauffage en bas du graphique. Comparer les deux réglages sur la même durée.

#### Solution

Sur le DRS6, **entourer le petit bloc portant une boucle rectangulaire fléchée**, immédiatement après le sommateur $\Sigma$ et avant la commande de l’interrupteur. C’est le relais à hystérésis. Le sommateur, lui, calcule simplement l’écart.

Pour une consigne $T_c$ et un réglage symétrique de demi-largeur $h$, les seuils de température sont

$$
T_{\mathrm{bas}}=T_c-h.
$$

$$
T_{\mathrm{haut}}=T_c+h.
$$

Lorsque la température descend jusqu’au seuil bas, le chauffage se met en marche. Il reste en marche jusqu’au seuil haut. Il demeure ensuite arrêté tant que la température ne redescend pas jusqu’au seuil bas.

| Simulation | Réglage | Seuil bas | Seuil haut | Observation sur le DTS7 |
|---|---:|---:|---:|---|
| 1 | ±0,1 °C | 27,9 °C | 28,1 °C | Température très proche de la consigne, nombreuses impulsions brèves |
| 2 | ±1 °C | 27 °C | 29 °C | Oscillations plus amples, commutations nettement moins fréquentes |

Les deux courbes restent dans la plage admise de 27 à 29 °C. **On choisit le scénario 2, avec une hystérésis de ±1 °C autour de 28 °C.** Il maintient l’ambiance demandée tout en limitant le nombre de manœuvres de l’interrupteur et l’usure des organes de commande.

> [!PIEGE]
> Compter les démarrages permet de discuter l’usure. Pour comparer les énergies consommées, il faudrait aussi connaître la puissance et additionner les durées de marche. Une impulsion longue peut remplacer plusieurs impulsions courtes.

### QB.5
> [!INDICATION]
> Relier la mesure d’ambiance à l’utilisation des équipements. Examiner les effets sur la dépense d’énergie, la maintenance et les plantations.

#### Solution

Le transmetteur renseigne la régulation sur les conditions réelles de la serre. Le chauffage et le débit d’air peuvent alors être adaptés aux besoins. **Éviter les périodes de chauffage et de ventilation inutiles limite les dépenses énergétiques** et permet de réserver une partie de la chaleur récupérée à d’autres usages.

**L’hystérésis de ±1 °C réduit les commutations** tout en conservant une température favorable aux plantes. Les organes de commande sont moins sollicités, ce qui limite l’usure et les remplacements. Ce bénéfice suppose une mesure fiable, avec un transmetteur placé dans les conditions d’emploi admises par sa fiche technique.

## Bilan

Trois vérifications permettent de reprendre les points les plus délicats du sujet.

- **Choisir la référence.** En Q1.4, la réduction au transport se rapporte à la collecte classique. En QA.4, l’économie de combustible se rapporte aux filières séparées. Dans les deux cas, il faut comparer des services identiques sur la même durée.
- **Suivre le trajet de la grandeur.** Pour une donnée série, repérer le premier bit émis avant de remplir la grille. Pour une puissance, repérer les conversions et les dérivations avant de calculer. Cette démarche explique à la fois la lecture du DR3, le choix de la colonne du DT8 et le prélèvement du digesteur dans le DTS4.
- **Vérifier chaque exigence séparément.** Le convoyeur dépasse la vitesse minimale. La serre dispose de suffisamment de chaleur et la régulation maintient la température simulée entre 27 et 29 °C. Le boîtier résiste aux jets d’eau, mais l’humidité prévue pour la serre dépasse la limite d’emploi annoncée.

Pour s’entraîner, refaire le décodage du DR3 en masquant le tableau, retrouver le bilan des puissances à partir des flèches du DRS1, puis expliquer pourquoi, à 28 °C, le chauffage peut être en marche ou à l’arrêt selon le dernier seuil franchi.
