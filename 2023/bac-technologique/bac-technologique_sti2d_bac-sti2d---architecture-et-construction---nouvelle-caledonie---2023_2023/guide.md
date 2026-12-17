# Bac technologique STI2D — Architecture et construction — Nouvelle-Calédonie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3d717e436f11b3f42631b3807f36dfb37cbf5ab3#diff-83260e3f6fb9e8fd948bc529d812f68cd227340ca0301ab56583802edc6835fc) |

## Présentation du sujet

L'épreuve de spécialité 2I2D dure 4 heures. Le centre de tri multiflux de Morsbach sert de support aux deux parties indépendantes, à traiter sur des copies séparées. Les documents réponses sont à rendre avec les copies. Le sujet autorise la calculatrice en mode examen ou une calculatrice sans mémoire de type collège.

- **Partie commune, 12 points et 2 h 30 à titre indicatif.** On étudie les flux annuels et l'énergie non renouvelable, puis la marche des convoyeurs, le décodage d'une communication série et la production photovoltaïque.
- **Partie spécifique, 8 points et 1 h 30 à titre indicatif.** On vérifie la résistance et la flèche de la poutre B2, puis la pression exercée par le poteau B3 et sa semelle.

Les calculs de répartition, de volume et de flèche admissible sont des entrées directes. Réserver du temps pour confronter les bits de DR3 aux codes de DT6 et reporter les résultats dans les tableaux. Avant d'ouvrir une solution, chercher la donnée utile dans le document correspondant et essayer de formuler le calcul ou la conclusion.

## Partie commune — Le centre de tri multiflux

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

Les trois couleurs de sac orientent les déchets vers des traitements différents. L'étude compare ensuite deux scénarios sur une même durée et avec un même indicateur d'énergie.

### Q1.1

> [!INDICATION]
> Déterminer le nombre annuel de jours où la collecte a lieu. Utiliser ensuite les trois pourcentages sur une même masse de référence.

#### Solution

Le produit des 5 jours par semaine par les 52 semaines représente 260 jours de collecte. La masse moyenne par jour de collecte est $m_j$. Si $d$ désigne le nombre de jours par semaine et $s$ le nombre de semaines, le total est

$$
M_{\mathrm{an}} = m_j d s
$$

Pour une catégorie de taux $t_i$ écrit sous forme décimale, sa masse vaut

$$
M_i = t_i M_{\mathrm{an}}
$$

| Désignation sur le DR1 | Détail du calcul | Taux | Masse annuelle |
|---|---:|---:|---:|
| Total | $760 \times 5 \times 52$ | 100 % | **197 600 t/an** |
| Déchets verts | $197\,600 \times 0{,}26$ | 26 % | **51 376 t/an** |
| Déchets recyclables | $197\,600 \times 0{,}34$ | 34 % | **67 184 t/an** |
| Déchets résiduels | $197\,600 \times 0{,}40$ | 40 % | **79 040 t/an** |

> [!METHODE]
> Vérifier que les trois masses redonnent le total puisque les trois taux couvrent 100 % de la collecte. La valeur déjà imprimée pour les déchets verts contrôle l'ordre de grandeur.

### Q1.2

> [!INDICATION]
> Sur le diagramme de contexte, suivre la liaison qui arrive au camion et lire le libellé du flux.

#### Solution

La liaison va de l'usine de méthanisation vers le camion et porte la mention « alimente en biométhane ». **Le camion de collecte multiflux utilise du biométhane comme carburant.** Les biodéchets des sacs verts alimentent l'usine de méthanisation selon les autres liaisons de la figure.

### Q1.3

> [!INDICATION]
> Associer chacun des numéros du graphique à son scénario. Repérer le zéro et lire les barres au-dessus et au-dessous de celui-ci.

> [!INDICATION]
> Donner un signe à chaque contribution et les additionner pour obtenir le total du cycle de vie.

#### Solution

Dans DT3, la barre 1 représente la collecte classique et la barre 2 la collecte multiflux. La partie supérieure représente le transport. Pour la production, la collecte classique a une contribution nulle sur le graphique et la collecte multiflux a une contribution négative, déjà inscrite dans DR1. On traite cette dernière comme un crédit dans la somme.

$$
C_{\mathrm{cycle}} = C_{\mathrm{transport}} + C_{\mathrm{production}}
$$

| Collecte | Phase de transport | Phase de production | Total sur le cycle de vie |
|---|---:|---:|---:|
| Classique (1) | $\simeq 1{,}95 \times 10^6$ | $0$ | **$\simeq 1{,}95 \times 10^6$** |
| Multiflux (2) | $\simeq 0{,}42 \times 10^6$ | $-1{,}25 \times 10^6$ | **$\simeq -0{,}83 \times 10^6$** |

L'unité de toutes les cases est l'équivalent jour d'un Européen moyen. Le tableau porte sur les 50 années de l'étude. Les contributions de transport sont estimées entre les graduations, ce qui donne aussi des totaux approchés.

> [!PIEGE]
> Le signe indique le sens de la contribution dans le bilan. Lire la hauteur par rapport au zéro, puis additionner les valeurs signées.

### Q1.4

> [!INDICATION]
> Comparer d'abord les deux lignes pour la seule phase de transport, puis replacer le résultat dans le bilan des phases étudiées.

#### Solution

La phase de transport passe d'environ 1,95 million à 0,42 million d'équivalents jours. **La consommation d'énergie non renouvelable attribuée au transport baisse donc dans le scénario multiflux.** DT3 compare des tournées séparées avec un carburant non renouvelable à une tournée commune avec un carburant renouvelable. Le résultat de la simulation porte sur ces deux changements pris ensemble.

Le crédit de production de la collecte multiflux fait passer le total sous zéro. **Le bilan des phases étudiées est favorable à la collecte simultanée pour l'indicateur d'énergie non renouvelable.** La valeur négative exprime le solde calculé après prise en compte du crédit.

## Partie 2 — L'exigence de cadence du centre de tri multiflux est-elle vérifiée ?

Le modèle de la sphère donne un ordre de grandeur du volume d'un sac. Pour relier la cadence d'une ligne à la vitesse de translation, on utilise la distance entre deux sacs orange successifs. Le pas de la vis intervient ensuite dans le calcul de la vitesse fournie par le motoréducteur.

### Q2.1

> [!INDICATION]
> Convertir la mesure en mètres et identifier la longueur qui doit être élevée au cube dans la formule fournie.

#### Solution

Le diamètre vaut $0{,}50\ \mathrm{m}$. Le rayon, moitié de ce diamètre, vaut $0{,}25\ \mathrm{m}$. En appliquant la formule de la sphère,

$$
V = \frac{4\pi R^3}{3}
$$

$$
V = \frac{4\pi(0{,}25\ \mathrm{m})^3}{3}
$$

$$
\boxed{V \simeq 0{,}065\ \mathrm{m^3}}
$$

> [!PIEGE]
> Prendre directement le diamètre pour $R$ double la longueur introduite dans la formule et multiplie le volume par huit.

### Q2.2

> [!INDICATION]
> Retrouver l'effectif de départ dans le paragraphe de la partie 2. Une majoration ajoute au total initial une fraction de ce même total.

#### Solution

Le calcul demandé part des **1 384 sacs théoriques** donnés par l'énoncé. Cet effectif correspond au nombre entier de volumes de $0{,}065\ \mathrm{m^3}$ contenus dans les $90\ \mathrm{m^3}$ de la remorque. On ajoute 25 sacs pour chaque centaine du nombre théorique, ce qui revient à appliquer un coefficient multiplicateur de 1,25.

$$
N = N_{\mathrm{th}}(1+t)
$$

$$
N = 1\,384 \times 1{,}25
$$

$$
\boxed{N = 1\,730\ \text{sacs}}
$$

La valeur de **1 800 sacs par remorque** est fixée par le sujet après ce calcul pour la suite de l'étude.

### Q2.3

> [!INDICATION]
> Repérer sur la figure 2 les deux sacs concernés par la cote. Identifier l'intervalle de temps séparant leurs passages devant un point fixe.

> [!INDICATION]
> Pour une vitesse constante, diviser la distance parcourue entre ces deux passages par le temps correspondant.

#### Solution

La cote de la figure 2 entre deux sacs orange successifs vaut 1,5 m. Lorsqu'un sac orange franchit un repère, le suivant doit parcourir cet espacement en au plus 5 s. La vitesse requise sur une ligne correspond au cas limite.

$$
v_{\min} = \frac{d}{\Delta t}
$$

$$
v_{\min} = \frac{1{,}5\ \mathrm{m}}{5\ \mathrm{s}}
$$

$$
\boxed{v_{\min} = 0{,}30\ \mathrm{m\cdot s^{-1}}}
$$

> [!METHODE]
> L'espacement des sacs d'une couleur donne la distance utilisée pour la cadence de cette couleur. Le pas de la vis donne l'avance par tour et sert au calcul de la question suivante.

### Q2.4

> [!INDICATION]
> Identifier la référence sur le croquis et dans DT5. Comparer la vitesse de déplacement de l'ensemble à celle exigée en Q2.3.

#### Solution

La figure 2 indique le NORD SK 9052.1 AZBH 132 LH/4 TF, modèle 1 du tableau. Un tour de vis fait avancer d'un pas $p$. La vitesse de sortie $n$ en tours par minute est celle de la vis entraînée. La division par 60 la convertit en tours par seconde. Pour $p$ en mètres, on obtient

$$
v = \frac{pn}{60}
$$

$$
v_1 = \frac{0{,}510 \times 37}{60}\ \mathrm{m\cdot s^{-1}}
$$

$$
v_1 = 0{,}3145\ \mathrm{m\cdot s^{-1}}
$$

Cette valeur du DT5 est supérieure à $0{,}30\ \mathrm{m\cdot s^{-1}}$. Elle correspond à un passage toutes les 4,77 s environ pour l'espacement de 1,5 m. **Le modèle 1 répond donc à l'exigence de cadence.** Le modèle 2, à $0{,}2295\ \mathrm{m\cdot s^{-1}}$, donnerait un intervalle d'environ 6,54 s et échouerait au critère.

> [!METHODE]
> La comparaison vérifie la cadence instantanée sur une ligne. Au débit minimal imposé, les cinq lignes traitent ensemble un sac orange par seconde. Remplir 18 remorques de 1 800 sacs à ce débit correspond à neuf heures de tri effectif, hors arrêts.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

L'adresse désigne le destinataire et le champ de données porte l'ordre dans les trames du sujet. La lecture du chronogramme utilise ensuite deux conventions distinctes, l'ordre temporel d'émission et l'ordre des poids binaires dans l'écriture d'un octet.

### Q3.1

> [!INDICATION]
> Suivre le trajet d'un sac sur DT1 et imaginer sa chute au passage au-dessus d'une trappe déjà ouverte lors du démarrage.

#### Solution

Une trappe ouverte dirige tout sac qui tombe à son aplomb vers un convoyeur associé. Avant la première détection, une ouverture restée active pourrait donc mélanger des couleurs. **La fermeture de toutes les trappes définit un état initial identique sur les cinq lignes et permet à chaque sac d'avancer jusqu'à son point d'aiguillage.** La détection de la couleur déclenche alors l'ouverture appropriée.

### Q3.2

> [!INDICATION]
> Chercher dans le bloc du poste de contrôle de DT6 la ligne correspondant à un message à toutes les chaînes. Distinguer la destination et l'ordre.

#### Solution

Le bloc 0 de DT6 associe la diffusion générale à **l'adresse hexadécimale 0x00**. On inscrit **00** dans la case « adresse » sur DR2. Dans la trame proposée, 0x10 figure dans le champ de fonction et 0x15 dans le champ de données. DT6 associe cette dernière valeur à la fermeture de toutes les trappes.

### Q3.3

> [!INDICATION]
> Décoder l'adresse de la chaîne dans DT6. Dans les sous-blocs de cette chaîne, rechercher la donnée et lire la manœuvre qu'elle désigne.

#### Solution

L'adresse 0x30 mène à la chaîne de tri **n° 3**. Son bloc 3.1 associe 0x01 à la commande « ouvrir » de la trappe des sacs orange. Comme le sac annoncé est orange, l'action oriente bien le sac vers sa filière.

| Case du DR2 | Réponse |
|---|---|
| N° de chaîne de tri concerné | **3** |
| Trappe associée | **Trappe des sacs orange** |
| Sens de manœuvre de la trappe | **Ouverture** |
| Objectif de tri atteint | **Oui** |

### Q3.4

> [!INDICATION]
> Énumérer dans l'ordre les champs de la figure 4 entre le début et la fin de l'envoi. Repérer les limites du champ de données sur DR3.

#### Solution

L'intervalle d'émission commence au bit de départ et se termine à la fin du bit d'arrêt. Les données occupent les huit positions centrales entre départ et parité.

$$
N_{\mathrm{bits}} = 1+8+1+1
$$

$$
\boxed{N_{\mathrm{bits}} = 11}
$$

Sur DR3, **entourer les huit cases du champ « octet à transmettre (donnée) »**, du bit 0 juste après le départ au bit 7 juste avant la parité. Le bus au repos se situe de part et d'autre de l'envoi.

> [!METHODE]
> Lorsque deux bits successifs ont la même valeur, le signal reste au même niveau pendant deux intervalles. Compter les intervalles du chronogramme donne le nombre de bits.

### Q3.5

> [!INDICATION]
> Repérer la cote d'un seul intervalle temporel sur DR3, la convertir en secondes et chercher combien de ces intervalles tiennent dans une seconde.

#### Solution

La double flèche de DR3 indique une durée $T_b$ de **104,16 µs**, soit $104{,}16 \times 10^{-6}\ \mathrm{s}$. Il passe un bit par intervalle. Le débit est donc

$$
D = \frac{1}{T_b}
$$

$$
D = \frac{1}{104{,}16 \times 10^{-6}\ \mathrm{s}}
$$

$$
\boxed{D \simeq 9{,}60 \times 10^3\ \mathrm{bit\cdot s^{-1}}}
$$

Un baud est un symbole par seconde. Ici, chaque symbole transporte un bit. **La vitesse calculée correspond aux 9 600 bauds configurés.** À ce débit, un bit dure $104{,}166\ldots\ \mathrm{\mu s}$, valeur tronquée à 104,16 µs sur le DR3.

### Q3.6

> [!INDICATION]
> Pour calculer la durée totale, reprendre le nombre d'intervalles de la Q3.4 et la durée d'un intervalle de la Q3.5.

#### Solution

Les onze bits occupent chacun la même durée. La durée de transmission comprend l'octet de données et les intervalles de départ, de parité et d'arrêt.

$$
T_{\mathrm{octet}} = N_{\mathrm{bits}} T_b
$$

$$
T_{\mathrm{octet}} = 11 \times 104{,}16\ \mathrm{\mu s}
$$

$$
T_{\mathrm{octet}} = 1\,145{,}76\ \mathrm{\mu s}
$$

$$
\boxed{T_{\mathrm{octet}} \simeq 1{,}146\ \mathrm{ms}}
$$

### Q3.7

> [!INDICATION]
> Compter les niveaux hauts sur les huit intervalles de données. Choisir le niveau de parité de sorte que le compte des 1, en incluant ce bit, soit pair.

#### Solution

Dans les cases du DR3, seuls le bit 0 et le bit 4 ont la valeur 1 parmi les données. Le compte de deux est déjà pair. **On écrit donc 0 pour le bit de parité** et on complète le chronogramme par un niveau bas pendant tout l'intervalle manquant. Le niveau remonte au début du bit d'arrêt.

> [!METHODE]
> Pour la parité paire, ajouter un 1 si le nombre de 1 dans l'octet est impair et un 0 si ce nombre est pair. Le calcul porte sur les données et le bit de parité.

### Q3.8

> [!INDICATION]
> Comparer l'ordre des bits dans la figure 4 à l'ordre des colonnes du tableau de DR3. Attribuer d'abord un numéro à chaque bit reçu.

> [!INDICATION]
> Former deux groupes de quatre bits dans l'ordre du tableau et calculer la valeur de chaque groupe.

#### Solution

Sur le chronogramme, on lit successivement **1 0 0 0 1 0 0 0**. La figure 4 place le bit 0, de poids $2^0$, en tête de cet ordre temporel. Pour remplir DR3, on écrit les mêmes valeurs avec le bit 7 en premier.

| Bit 7 | Bit 6 | Bit 5 | Bit 4 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

Les deux quartets sont 0001, chacun de valeur 1. En base dix, les deux bits à 1 donnent aussi la somme $2^4 + 2^0$, soit 17.

$$
\boxed{(0001\,0001)_2 = (11)_{16}}
$$

### Q3.9

> [!INDICATION]
> Chercher à quel ordre correspond la valeur obtenue dans DT6. Examiner son effet sur le trajet du sac bleu et ce que le contrôle de parité vérifie.

#### Solution

Dans la chaîne 3, le bloc 3.1 associe **0x11 à la fermeture de la trappe orange**. Cet ordre est cohérent avec l'arrivée d'un sac bleu, car il maintient fermé l'accès au bac orange. L'ouverture de la trappe des sacs bleus relève d'une commande distincte dont le code est 0x03.

**La transmission de l'octet est cohérente dans l'exemple** puisque le débit est conforme et que le contenu décodé satisfait l'exigence de fermer la trappe orange à l'arrivée d'un sac bleu. En Q3.7, on a calculé le bit de parité attendu. Pour vérifier la parité à la réception, il faudrait connaître le bit effectivement reçu, laissé en blanc sur le DR3.

Le bit de parité détecte tout nombre impair d'inversions dans les données et la parité. Deux inversions dans ces bits, par exemple, laissent le total des 1 pair. Le champ de contrôle de la trame complète est distinct de ce contrôle par octet.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

Le rendement rapporte la puissance utile à la puissance reçue. Pour l'étude économique et le calcul des émissions évitées, la donnée de départ est l'énergie annuelle en sortie alternative fournie par la simulation.

### Q4.1

> [!INDICATION]
> Identifier la forme d'énergie avant les panneaux et le composant qui relie la sortie DC à la sortie AC. Dans DT7, chercher la ligne correspondant au type de module indiqué sur DR4.

> [!INDICATION]
> Suivre une même quantité d'énergie à travers les deux conversions successives. Repérer la grandeur qu'Enedis doit connaître pour régler la revente.

#### Solution

| Élément du DR4 | Complément |
|---|---|
| Énergie à l'entrée des panneaux | Rayonnement solaire (énergie lumineuse) |
| Conversion dans les panneaux standard | Du rayonnement à l'énergie électrique continue, avec un rendement d'environ **15 %** |
| Second convertisseur | **Onduleur** |
| Fonction du second convertisseur | Convertir l'électricité DC en électricité AC, à 50 Hz et 400 V selon DT7 |
| Rendement du second convertisseur | **96 %** |
| Sortie alternative | Injection vers le réseau Enedis, avec mesure par le compteur d'énergie |

Le **compteur totalise l'énergie injectée, en kWh**, sur laquelle repose la facturation. Le rendement de chaque étage s'applique à l'énergie reçue par cet étage. Le rapport entre l'énergie électrique alternative et l'énergie lumineuse reçue est le produit des rendements.

$$
\eta_{\mathrm{global}} = \eta_{\mathrm{PV}}\eta_{\mathrm{ond}}
$$

$$
\eta_{\mathrm{global}} = 0{,}15 \times 0{,}96
$$

$$
\boxed{\eta_{\mathrm{global}} \simeq 14{,}4\ \%}
$$

> [!METHODE]
> Aux mêmes conditions de fonctionnement, multiplier les rendements successifs revient à écrire le rapport sortie finale sur entrée initiale. L'énergie continue intermédiaire se simplifie dans le produit des deux rapports.

### Q4.2

> [!INDICATION]
> Dans le tableau de résultats du DT8, chercher une énergie électrique annuelle disponible côté réseau, en kWh.

> [!INDICATION]
> Calculer le produit de cette énergie par le tarif unitaire. Chercher ensuite le nombre d'années de recettes nécessaires pour retrouver l'investissement.

#### Solution

La colonne « AC Energy », à la ligne « Annual », indique une énergie électrique alternative de **48 575 kWh/an**. C'est l'énergie annuelle que le sujet considère revendue. Avec le tarif $p$, la recette annuelle s'écrit

$$
R_{\mathrm{an}} = E_{\mathrm{AC,an}} p
$$

$$
R_{\mathrm{an}} = 48\,575 \times 0{,}19\,\text{EUR/an}
$$

**La recette annuelle est de 9 229,25 €.** Le nombre d'années pour couvrir l'investissement initial $I_0$ au même rythme est

$$
t_{\mathrm{retour}} = \frac{I_0}{R_{\mathrm{an}}}
$$

$$
t_{\mathrm{retour}} = \frac{150\,000}{9\,229{,}25}\,\text{ans}
$$

$$
\boxed{t_{\mathrm{retour}} \simeq 16{,}3\,\text{ans}}
$$

> [!PIEGE]
> La puissance crête de 49,68 kWc est une caractéristique de puissance. Prendre l'énergie annuelle de DT8 pour la revente. Cette valeur en AC intègre déjà le passage à la sortie alternative.

### Q4.3

> [!INDICATION]
> Associer le nombre de kWh de la Q4.2 à la masse de CO₂ émise pour chaque kWh, puis choisir une unité adaptée à la masse annuelle.

#### Solution

Dans la comparaison demandée, chaque kWh photovoltaïque se substitue à un kWh du mix électrique dont le facteur moyen vaut 80 g de CO₂ par kWh. On peut convertir ce facteur en $0{,}080\ \mathrm{kg/kWh}$ avant le calcul.

$$
m_{\mathrm{CO_2}} = E_{\mathrm{AC,an}} f_{\mathrm{CO_2}}
$$

$$
m_{\mathrm{CO_2}} = 48\,575 \times 0{,}080\ \mathrm{kg/an}
$$

Le résultat de 3 886 kg par an s'exprime en tonnes en divisant par 1 000.

$$
\boxed{m_{\mathrm{CO_2}} \simeq 3{,}89\ \mathrm{t/an}}
$$

### Q4.4

> [!INDICATION]
> Associer un résultat chiffré à chaque point de vue. Pour le critère économique, se demander sous quelle condition la revente couvre l'investissement.

#### Solution

**L'intérêt économique dépend de la durée d'exploitation.** Au tarif et à la production retenus, la recette annuelle de 9 229,25 € permet de retrouver les 150 000 € initiaux en environ 16,3 ans. Au-delà de ce délai, le cumul des recettes excède l'investissement dans le calcul simple demandé. Un bilan sur la durée devrait aussi chiffrer les frais d'exploitation et l'évolution de la production.

**La production simulée correspond à environ 3,89 t de CO₂ évitées par an**, sur la base du facteur moyen du sujet. Ce résultat quantifie l'effet de l'électricité produite et substituée au mix de référence. Un bilan environnemental complet inclurait également la fabrication et la fin de vie des équipements.

## Partie spécifique — Architecture et construction

## Partie A — Le dimensionnement de la poutre métallique B2 est-il conforme aux conditions de sécurité ?

La résistance se juge à partir de la contrainte en flexion et de la limite élastique. La condition de déformation compare un déplacement à une limite d'usage. Ces deux vérifications portent sur la même poutre et mobilisent des grandeurs différentes.

### QA.1

> [!INDICATION]
> Sélectionner dans DTS1 le diagramme correspondant à la sollicitation demandée. Dans DTS2, repérer le profilé de la poutre et l'axe de flexion.

> [!INDICATION]
> Appliquer le rapport donné page 20. Vérifier l'unité du résultat à partir des unités du moment et du module de flexion.

#### Solution

Le diagramme des moments de flexion de DTS1 indique le maximum en valeur absolue sur B2.

$$
|M_{fGz}|_{\max} = 1{,}71 \times 10^6\ \mathrm{N\cdot mm}
$$

Dans DTS2, on croise la ligne de l'IPE 120 et la colonne $\mu_{Gz}$.

$$
\mu_{Gz} = 43\,800\ \mathrm{mm^3}
$$

Le module de flexion dépend de la géométrie de la section. Il s'obtient comme le moment quadratique divisé par la distance de l'axe neutre à la fibre la plus éloignée. Ce quotient s'exprime en millimètres cubes. Pour obtenir la contrainte en newtons par millimètre carré, soit en mégapascals, on divise le moment de flexion par le module relevé dans DTS2.

$$
|\sigma_f|_{\max} = \frac{|M_{fGz}|_{\max}}{\mu_{Gz}}
$$

$$
|\sigma_f|_{\max} = \frac{1{,}71 \times 10^6}{43\,800}\ \mathrm{MPa}
$$

$$
\boxed{|\sigma_f|_{\max} \simeq 39{,}0\ \mathrm{MPa}}
$$

> [!PIEGE]
> La dernière colonne de DTS2 donne le module voulu en millimètres cubes. Les colonnes de moments quadratiques portent des longueurs à la puissance quatre et servent au calcul de rigidité.

### QA.2

> [!INDICATION]
> Isoler le coefficient dans la relation fournie entre limite élastique et contrainte de flexion, puis le comparer au minimum requis.

#### Solution

Le coefficient de sécurité exprime combien de fois la contrainte calculée peut être multipliée avant d'atteindre la limite élastique de l'acier.

$$
C_s = \frac{R_e}{|\sigma_f|_{\max}}
$$

$$
C_s = \frac{235 \times 43\,800}{1{,}71 \times 10^6}
$$

$$
\boxed{C_s \simeq 6{,}02}
$$

Les deux contraintes sont en MPa et leur rapport est sans unité. **La poutre respecte le coefficient de sécurité minimal de 3.** On pourrait obtenir la même conclusion en comparant la contrainte de Q A.1 au seuil de $R_e/3$, soit environ $78{,}3\ \mathrm{MPa}$.

### QA.3

> [!INDICATION]
> Convertir la portée en millimètres. Relever ensuite la valeur extrême sur le diagramme intitulé « Déformée » de DTS1.

#### Solution

Avec la portée $l$ de 8 m convertie en 8 000 mm, la limite de déformation vaut

$$
f_{\mathrm{adm}} = \frac{l}{500}
$$

$$
f_{\mathrm{adm}} = \frac{8\,000}{500}\ \mathrm{mm}
$$

$$
\boxed{f_{\mathrm{adm}} = 16\ \mathrm{mm}}
$$

La déformée de DTS1 donne **16,7 mm** en flèche maximale. La valeur calculée par simulation dépasse le seuil de 0,7 mm. **L'IPE 120 échoue au critère de déformation.**

> [!METHODE]
> Appliquer séparément les critères d'une même vérification. Le coefficient de sécurité de Q A.2 valide la résistance en flexion, puis la comparaison des flèches donne le verdict sur la déformation.

### QA.4

> [!INDICATION]
> Chercher dans DTS2 ce qui peut augmenter la rigidité en flexion autour de l'axe étudié, à matériau et portée identiques.

#### Solution

**On peut substituer un IPE 140 à l'IPE 120.** D'après DTS2, le moment quadratique $I_{Gz}$ de l'IPE 140 est de $435\ \mathrm{cm^4}$, supérieur aux $257\ \mathrm{cm^4}$ de l'IPE 120. Avec le même acier, le module $E$ est identique. La rigidité $EI_{Gz}$ augmente et la flèche diminue sous des charges et des appuis comparables. Une nouvelle simulation avec le profil choisi, qui modifie aussi le poids de la poutre, permet de valider la flèche.

## Partie B — Comment justifier une semelle isolée sous le poteau B3 ?

Le tableau de descente de charges détermine la force verticale transmise au sol. Pour un effort centré réparti sur la surface d'appui, la pression moyenne vaut la force divisée par cette surface.

### QB.1

> [!INDICATION]
> Partir des charges diverses déjà inscrites dans le DRS1. Identifier les longueurs de profilé à prendre en compte pour les deux poids propres.

> [!INDICATION]
> Une masse linéaire multipliée par une longueur donne une masse. La convertir en poids, puis appliquer les coefficients du tableau aux sommes de chaque famille de charges.

#### Solution

Le DRS1 demande la demi-longueur de B2, soit 4 m, et toute la hauteur de B3, soit 1,5 m. Le poids s'obtient à partir de la masse linéaire $m_\ell$, de la longueur $L$ et de l'accélération $g$.

$$
P = m_\ell L g
$$

L'unité du produit est le newton. On ajoute les deux poids calculés aux 1 088 N de charges diverses. Le tableau prend les actions verticales en valeur positive pour calculer l'effort de compression. Il néglige les charges d'exploitation.

| Liste des charges | Calcul | Charges permanentes (N) | Charges d'exploitation (N) |
|---|---:|---:|---:|
| Charges diverses | Valeur du DRS1 | 1 088 | 0 |
| Poids propre de la demi-poutre B2 | $10{,}4 \times 4 \times 9{,}81$ | 408,10 | 0 |
| Poids propre du poteau B3 | $26{,}2 \times 1{,}5 \times 9{,}81$ | 385,53 | 0 |
| Somme | | **1 881,63** | **0** |

Le DRS1 donne la combinaison à l'état limite ultime.

$$
N_u = 1{,}35 G + 1{,}5 Q
$$

$$
N_u \simeq 1{,}35 \times 1\,881{,}63\ \mathrm{N}
$$

$$
\boxed{N_u \simeq 2\,540\ \mathrm{N}}
$$

La question B.2 fournit ensuite **2 300 N** comme donnée de l'étude d'appui. Ce chiffre diffère de celui obtenu ici avec les valeurs de B.1. On adopte la donnée de B.2 pour les vérifications qui suivent.

### QB.2

> [!INDICATION]
> Utiliser l'effort donné en B.2 et la colonne « Section » du HE 120 B. Choisir l'unité de surface qui permet une comparaison directe avec la portance.

#### Solution

Le HE 120 B a une aire de section de $34\ \mathrm{cm^2}$ d'après DTS3. Elle correspond à la matière du profilé. On la convertit en $3\,400\ \mathrm{mm^2}$ puisque $1\ \mathrm{cm^2}$ représente $100\ \mathrm{mm^2}$. Pour un effort de 2 300 N, on calcule

$$
\sigma_{\mathrm{pied\,B3}} = \frac{N_u}{S}
$$

$$
\sigma_{\mathrm{pied\,B3}} = \frac{2\,300}{3\,400}\ \mathrm{N/mm^2}
$$

$$
\boxed{\sigma_{\mathrm{pied\,B3}} \simeq 0{,}676\ \mathrm{MPa}}
$$

Cette pression dépasse la portance $q_{\mathrm{sol}}$ de $0{,}10\ \mathrm{MPa}$. **L'appui direct est insuffisant.** Une semelle isolée agrandit la surface sur laquelle la même force se répartit. Une reprise sur une couche de sol présentant une portance suffisante constitue une autre solution de principe.

> [!PIEGE]
> Le produit des deux dimensions extérieures donne l'aire du rectangle enveloppe. Pour l'appui direct du profilé en H, prendre la section d'acier indiquée dans le tableau.

### QB.3

> [!INDICATION]
> Écrire le critère de portance en fonction de la surface recherchée. Chercher quelle surface donne exactement la pression maximale admise.

#### Solution

Le critère de pression moyenne est

$$
\frac{N_u}{S} \le q_{\mathrm{sol}}
$$

À effort fixé, la pression diminue quand la surface augmente. La plus petite surface acceptable correspond donc à l'égalité. Avec 2 300 N et une portance exprimée en $\mathrm{N/mm^2}$,

$$
S_{\min} = \frac{N_u}{q_{\mathrm{sol}}}
$$

$$
S_{\min} = \frac{2\,300\ \mathrm{N}}{0{,}10\ \mathrm{N/mm^2}}
$$

$$
\boxed{S_{\min} = 23\,000\ \mathrm{mm^2}}
$$

**L'appui doit offrir au moins $230\ \mathrm{cm^2}$**, soit $0{,}023\ \mathrm{m^2}$.

### QB.4

> [!INDICATION]
> Comparer les dimensions extérieures du poteau dans DTS3. Écrire l'aire de la semelle carrée à partir de son côté.

> [!INDICATION]
> Choisir un côté arrondi par excès à partir de la surface minimale. Vérifier la pression avec la dimension proposée.

#### Solution

Le HE 120 B a une hauteur de 120 mm et une largeur de 120 mm. L'homothétie des dimensions extérieures conduit à une semelle carrée. Pour le carré de côté $a$, la surface d'appui pleine est

$$
S = a^2
$$

On prend la racine carrée de la surface minimale.

$$
a_{\min} = \sqrt{S_{\min}}
$$

$$
a_{\min} = \sqrt{23\,000}\ \mathrm{mm}
$$

$$
\boxed{a_{\min} \simeq 151{,}7\ \mathrm{mm}}
$$

**Un côté de 160 mm convient.** La semelle de ce côté offre $25\,600\ \mathrm{mm^2}$ de contact et la vérification de pression donne

$$
\sigma_{\mathrm{sol}} = \frac{N_u}{a^2}
$$

$$
\sigma_{\mathrm{sol}} = \frac{2\,300}{160^2}\ \mathrm{N/mm^2}
$$

$$
\sigma_{\mathrm{sol}} \simeq 0{,}090\ \mathrm{MPa}
$$

Cette valeur est inférieure à $0{,}10\ \mathrm{MPa}$. **La semelle satisfait le dimensionnement en plan pour l'effort et la portance donnés.**

## Bilan

- **Bilans d'énergie.** Conserver la période et l'unité du graphique. Additionner les contributions avec leur signe et limiter la conclusion à l'indicateur étudié.
- **Cadence.** Déduire la vitesse requise de l'espacement des objets et de l'intervalle de passage. Déduire la vitesse fournie du pas et de la vitesse de sortie du motoréducteur.
- **Communication.** Repérer les champs de la trame, numéroter les bits dans l'ordre temporel, puis remettre l'octet dans l'ordre des poids avant la conversion en hexadécimal. Lire la manœuvre dans le diagramme de la chaîne.
- **Photovoltaïque.** Multiplier les rendements d'étages successifs. Pour le retour simple et le CO₂ évité, partir de l'énergie AC annuelle et identifier la valeur attribuée à chaque kWh.
- **Structure et appui.** Vérifier séparément la résistance de la poutre et sa flèche. À l'appui, calculer d'abord la force, puis une surface minimale en gardant des unités cohérentes jusqu'à la vérification de la pression.
