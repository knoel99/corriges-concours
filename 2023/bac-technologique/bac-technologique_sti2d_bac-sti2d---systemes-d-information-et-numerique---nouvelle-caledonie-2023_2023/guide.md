# Bac technologique STI2D — Systèmes d’information et numérique — Nouvelle-Calédonie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bb85d76341d88cb2445094a87ad279ff9ddca38f#diff-f69ba5a2b6573effa9e4c4d5caa5ff8de1d387af48c5a91c9804a2552c3e71fd) |

## Présentation du sujet

Les deux parties de cette épreuve de quatre heures sont indépendantes. La partie commune (12 points, 2 h 30 indicatives) suit les flux de déchets, puis l’énergie et les messages qui circulent dans le centre de Morsbach. La partie spécifique SIN (8 points, 1 h 30 indicative) étudie la chaîne d’information, depuis la photographie d’un sac jusqu’à l’alarme de trappe.

Les calculs de masse, le débit binaire et les conversions RVB peuvent être traités rapidement à partir des données. Prévoyez davantage de temps pour les documents réponses qui demandent de suivre un trajet, de lire un chronogramme ou de comparer plusieurs critères. La calculatrice est autorisée dans les conditions de l’énoncé. Chaque partie se traite sur une copie distincte et les documents réponses sont à rendre.

## Partie commune (12 points)

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

Le bilan du DT3 compare deux scénarios sur 50 ans. **Rappel de cours.** Un taux massique s’applique à la masse totale. Dans une comparaison environnementale, le signe et l’unité de chaque contribution font partie du résultat.

### Q1.1

> [!INDICATION]
> Distinguer la masse collectée un jour donné de la masse sur une année. Combien de jours de collecte le DT2 indique-t-il par semaine et sur combien de semaines ?

> [!INDICATION]
> Appliquer ensuite chaque pourcentage au même total annuel. Utiliser la somme des trois masses pour contrôler le tableau.

#### Solution

Le DT2 indique 5 jours de collecte par semaine pendant 52 semaines. La masse annuelle est le produit de la masse moyenne journalière par le nombre de jours de collecte.

$$M_{\text{an}} = m_{\text{jour}}\,n_{\text{jours}}$$

Le DR1 complété donne les résultats suivants.

| Déchets collectés | Détail du calcul | Taux | Masse (t/an) |
| --- | ---: | ---: | ---: |
| Total | $760 \times 5 \times 52$ | 100 % | **197 600** |
| Verts | $197\,600 \times 0{,}26$ | 26 % | **51 376** |
| Recyclables | $197\,600 \times 0{,}34$ | 34 % | **67 184** |
| Résiduels | $197\,600 \times 0{,}40$ | 40 % | **79 040** |

### Q1.2

> [!INDICATION]
> Sur le diagramme de contexte, suivre jusqu’au camion le lien qui représente son alimentation. Lire le libellé porté par ce lien.

#### Solution

Le camion de collecte est alimenté en **biométhane**, fourni par l’usine de méthanisation d’après le diagramme de contexte.

Les biodéchets des sacs verts alimentent l’usine qui fournit ce carburant.

### Q1.3

> [!INDICATION]
> Repérer les scénarios 1 et 2, puis la ligne du zéro et l’unité de l’axe vertical.

> [!INDICATION]
> Lire les extrémités des barres et additionner les contributions avec leur signe. Une case du DR1 donne une valeur plus précise que la lecture graphique.

#### Solution

Dans le DT3, on lit les barres au-dessus de zéro pour le transport et au-dessous de zéro pour la production. Le total est la somme algébrique des deux phases. Le DR1 donne la valeur de production du multiflux.

| Collecte | Transport | Production | Total sur le cycle de vie |
| --- | ---: | ---: | ---: |
| Classique | Environ $1{,}94 \times 10^6$ | $0$ | Environ **$1{,}94 \times 10^6$** |
| Multiflux simultanée | Environ $0{,}42 \times 10^6$ | $-1{,}25 \times 10^6$ | Environ **$-0{,}83 \times 10^6$** |

Les valeurs sont exprimées en équivalents-jours d’un Européen moyen, pour les 50 ans de la simulation.

La barre classique de transport arrive un peu sous la graduation de deux millions. Pour le multiflux, on lit un peu plus de quatre dixièmes du premier million. Le calcul à reporter dans la dernière case du DR1 conserve le signe donné pour la production.

$$E_{\text{NR, multiflux}} \approx \bigl(0{,}42 - 1{,}25\bigr)\times 10^6\ \text{équivalents-jours}$$

> [!METHODE]
> Dans un bilan de cycle de vie, une contribution négative traduit un crédit pour le scénario modélisé. Pour déterminer le total, garder cette contribution négative jusqu’à la somme.

### Q1.4

> [!INDICATION]
> Comparer d’abord les deux barres de transport. Comparer ensuite les deux totaux qui tiennent compte de la phase de production.

#### Solution

Sur le transport, la collecte simultanée au biométhane ramène l’indicateur d’énergie non renouvelable d’environ 1,94 million à 0,42 million d’équivalents-jours. La phase de production apporte en outre un crédit de $1{,}25 \times 10^6$ équivalents-jours. **La collecte multiflux simultanée présente un intérêt environnemental sur l’indicateur étudié**, avec un bilan net négatif dans la simulation.

Le nombre de tournées et le type de carburant varient simultanément. Le DT3 mesure l’effet combiné de ces deux choix.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

On passe d’une capacité par remorque à une cadence sur une ligne. **Rappel de cours.** Une vitesse linéaire est une distance parcourue par unité de temps. Avec une vis, elle peut se calculer en multipliant le pas par la fréquence de rotation en tours par seconde.

### Q2.1

> [!INDICATION]
> Convertir le diamètre en mètres et le diviser par deux avant d’appliquer la formule du volume.

#### Solution

Le diamètre de 50 cm donne un rayon de 0,25 m.

$$V = \frac{4\pi R^3}{3}$$

$$\boxed{V \approx 0{,}06545\ \mathrm{m^3}}$$

### Q2.2

> [!INDICATION]
> Traduire « majorer de 25 % » par un coefficient multiplicateur. Repartir du nombre théorique donné au début de la partie.

#### Solution

On majore de 25 % le nombre théorique de 1 384 sacs donné dans l’énoncé.

$$N_{\text{réel}} = 1{,}25\,N_{\text{théorique}}$$

$$N_{\text{réel}} = 1{,}25 \times 1\,384$$

La remorque contient ainsi **environ 1 730 sacs** selon cette estimation. Pour la suite, l’énoncé fixe la capacité de calcul à 1 800 sacs.

Avec le volume sphérique non arrondi, le quotient donne environ 1 375 sacs, soit environ 1 719 après majoration. La base donnée de 1 384 sacs correspond au quotient de 90 m³ par 0,065 m³ arrondi à l’entier inférieur.

> [!PIEGE]
> Utiliser la capacité fixée dans l’énoncé à partir de la Q2.3. Elle est donnée après l’estimation et sert de nouvelle valeur de dimensionnement.

### Q2.3

> [!INDICATION]
> Sur le croquis, relever la distance qui sépare deux sacs orange successifs. Faire correspondre cette distance au temps qui sépare leur arrivée.

#### Solution

La figure 2 donne une distance de 1,5 m entre deux sacs orange successifs. La vis doit les faire avancer de cette distance en 5 s.

$$v_{\min} = \frac{d}{\Delta t}$$

$$\boxed{v_{\min} = 0{,}30\ \mathrm{m\,s^{-1}}}$$

> [!PIEGE]
> La distance entre deux sacs d’une couleur et le pas de la vis répondent à deux questions différentes. La première donne la vitesse linéaire requise. Le pas donne le déplacement par tour de la vis.

### Q2.4

> [!INDICATION]
> Relever la référence du motoréducteur sur la figure 2 et retrouver la ligne correspondante dans le DT5.

> [!INDICATION]
> Pour retrouver la vitesse donnée dans le tableau, utiliser le déplacement par tour et le nombre de tours par seconde en sortie du réducteur.

#### Solution

Le motoréducteur de la figure 2 est le **NORD SK 9052.1 AZBH 132 LH/4 TF** (modèle 1 du DT5). Sa sortie tourne à $n=37\ \mathrm{tr\,min^{-1}}$ et la vis a un pas $p=0{,}510\ \mathrm{m}$.

$$v = \frac{n\,p}{60}$$

$$v = 0{,}3145\ \mathrm{m\,s^{-1}}$$

Cette vitesse dépasse les $0{,}30\ \mathrm{m\,s^{-1}}$ exigés. **Le modèle 1 est conforme en vitesse.** Le modèle 2 fournit $0{,}2295\ \mathrm{m\,s^{-1}}$, valeur inférieure au minimum requis.

L’objectif quotidien de 18 remorques de 1 800 sacs correspond à 32 400 sacs. Avec cinq lignes qui traitent chacune un sac orange toutes les cinq secondes, ce volume demande neuf heures à la cadence minimale.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

Le DT6 donne le sens des commandes utilisées par l’installation, et le DR3 leur représentation sous forme de bits. **Rappel de cours.** La liaison RS 485 transporte le signal. Le protocole Modbus définit le sens et l’organisation des champs. L’encadrement d’un octet en série ajoute ici trois bits aux données.

### Q3.1

> [!INDICATION]
> Imaginer le passage d’un sac au-dessus d’une trappe restée ouverte avant que l’ordre correspondant à sa couleur ait été exécuté. Trouver l’état de départ qui évite cette situation.

#### Solution

Les sacs arrivent mélangés et leur couleur commande l’ouverture de la trappe correspondante (DT1, DT6). Une trappe restée ouverte ferait tomber un sac avant son aiguillage normal. **Fermer toutes les trappes à l’initialisation impose un état de départ connu et évite un aiguillage prématuré.**

### Q3.2

> [!INDICATION]
> Chercher dans le bloc « poste de contrôle » du DT6 l’adresse associée à un message destiné à toutes les chaînes. Le champ à modifier est celui du destinataire.

#### Solution

D’après le DT6, l’adresse de diffusion à toutes les chaînes est **`00` en hexadécimal**. On inscrit `$00` dans le champ « adresse » du DR2. Les champs « fonction » et « donnée » portent respectivement `$10` et `$15`, cette dernière valeur commandant la fermeture de toutes les trappes.

### Q3.3

> [!INDICATION]
> Utiliser l’adresse pour repérer la chaîne dans le DT6, puis la donnée pour repérer la trappe et le sens de manœuvre.

> [!INDICATION]
> Vérifier que le résultat est cohérent avec la couleur reconnue, indiquée dans l’énoncé.

#### Solution

| Champ demandé sur le DR2 | Réponse |
| --- | --- |
| Chaîne concernée | **N° 3**, d’adresse `$30` |
| Trappe associée | **Sacs orange** (bloc 3.1 du DT6) |
| Sens de manœuvre | **Ouverture**, d’après la donnée `$01` |
| Objectif de tri atteint | **Oui**, la trappe ouverte correspond au sac orange reconnu |

### Q3.4

> [!INDICATION]
> Distinguer les bits de données des bits qui les encadrent. Compter ces derniers dans la durée d’émission de l’octet.

#### Solution

L’octet utile comporte 8 bits. Le format RTU utilisé ajoute un bit de start, un bit de parité et un bit de stop.

$$N_{\text{bits}} = 1 + 8 + 1 + 1$$

Il faut **11 bits** au total. Sur le DR3, entourer les huit cases juste après le start et avant la parité, du bit 0 au bit 7 dans l’ordre de transmission.

Le premier niveau bas après le repos marque le start. Sur ce chronogramme, les huit cases suivantes ont toutes la même durée, y compris quand le niveau reste constant.

> [!PIEGE]
> Les cases où le bus est au repos, avant le start et après le stop, ne font pas partie des bits émis pour l’octet. Une suite de cases au même niveau peut représenter plusieurs bits.

### Q3.5

> [!INDICATION]
> Relever la durée associée à une seule case dans le DR3. Convertir des microsecondes aux secondes avant de prendre l’inverse.

#### Solution

Le DR3 donne **104,16 µs par bit**. La vitesse de transmission vaut l’inverse de cette durée.

$$D = \frac{1}{T_b}$$

$$D \approx 9\,600{,}6\ \mathrm{bit\,s^{-1}}$$

Compte tenu de la précision de la durée lue, **le débit est conforme aux 9 600 bauds** configurés, puisque chaque symbole transporte ici un bit.

L’application numérique s’écrit en exprimant la durée en secondes.

$$D = \frac{1}{104{,}16 \times 10^{-6}\ \mathrm{s}}$$

Le réglage donne réciproquement une durée d’environ 104,167 µs par bit, cohérente avec la graduation du DR3.

### Q3.6

> [!INDICATION]
> Multiplier le temps d’une case par le nombre de cases nécessaires à l’émission, obtenu en Q3.4.

#### Solution

On compte la durée des 11 bits nécessaires à l’émission d’un octet.

$$T_{\text{octet}} = 11\,T_b$$

$$T_{\text{octet}} = 1\,145{,}76\ \mathrm{\mu s}$$

Le temps d’émission vaut **environ 1,146 ms**.

Le temps d’émission d’une trame entière dépend de son nombre d’octets et des intervalles éventuels entre les émissions.

### Q3.7

> [!INDICATION]
> Compter les bits à 1 parmi les données seules. Choisir la valeur de la parité pour que les données et ce bit totalisent un nombre pair de 1.

#### Solution

Les huit bits utiles lus de gauche à droite sont `1 0 0 0 1 0 0 0`. Ils contiennent deux bits à 1. Pour conserver un nombre pair de bits à 1, **le bit de parité vaut 0**. Sur le DR3, prolonger le niveau bas pendant la case « parité », puis remonter au niveau haut pour le stop.

> [!PIEGE]
> Le stop est au niveau haut dans ce format, mais il reste hors du contrôle de parité. Le décompte porte sur les données et le bit de parité.

### Q3.8

> [!INDICATION]
> Comparer l’ordre de transmission de la figure 4 avec l’ordre des colonnes du DR3. Repérer la position du bit de poids faible.

> [!INDICATION]
> Pour la conversion en hexadécimal, lire les huit positions dans l’ordre d’écriture usuel et les regrouper par quatre.

#### Solution

Le bit 0 est transmis en premier. On reporte la donnée dans le DR3 en plaçant le bit 7 à gauche.

| Bit 7 | Bit 6 | Bit 5 | Bit 4 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

Les deux groupes `0001` et `0001` donnent chacun le chiffre hexadécimal 1. L’octet est **`00010001` en binaire, soit `$11` en hexadécimal**.

On peut vérifier la conversion grâce aux poids. Les seules positions à 1 sont les bits 4 et 0.

$$N = 2^4 + 2^0$$

Le résultat est 17 en décimal, cohérent avec les deux chiffres hexadécimaux de l’octet.

### Q3.9

> [!INDICATION]
> Chercher l’octet obtenu parmi les données du DT6. Identifier quelle trappe est commandée et dans quel sens, puis relier cette action à la couleur du sac.

> [!INDICATION]
> Se demander si l’inversion de deux bits change nécessairement la parité.

#### Solution

Le DT6 associe `$11` à la **fermeture de la trappe orange**, alors que `$01` l’ouvrirait. Pour l’arrivée d’un sac bleu en chaîne n° 3, cette commande maintient fermé l’accès au bac orange. L’ouverture de la trappe bleue correspond à une commande distincte, de donnée `$03`.

Le message étudié est cohérent avec l’objectif de tri et son octet satisfait le contrôle de parité paire. Ce contrôle détecte notamment une erreur sur un bit. Deux inversions de bits peuvent conserver une parité paire.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

La chaîne met en jeu deux conversions successives, puis la mesure de l’énergie injectée. **Rappel de cours.** Un rapport d’énergies donne un rendement sans unité. Une recette de revente se calcule sur une énergie en kWh. Le kWc du DT8 désigne la puissance nominale crête.

### Q4.1

> [!INDICATION]
> Suivre la nature de l’énergie avant les panneaux, entre les convertisseurs et au point d’injection dans le réseau.

> [!INDICATION]
> Exprimer le rendement de la chaîne par le rapport de l’énergie en sortie à l’énergie en entrée. Introduire l’énergie intermédiaire pour faire apparaître deux rapports.

#### Solution

| Emplacement sur le DR4 | Complément |
| --- | --- |
| Flèche d’entrée | **Énergie solaire rayonnante** |
| Premier bloc, panneaux photovoltaïques standard | Conversion de l’énergie solaire en énergie électrique continue (DC), rendement **15 %** (DT7) |
| Second bloc, **onduleur** | Conversion de l’énergie électrique du continu (DC) vers l’alternatif (AC), rendement **96 %** (DR4) |
| Sortie vers le réseau Enedis | Le compteur mesure en kWh l’énergie alternative injectée pour facturer sa revente. |

Les deux convertisseurs étant en série, leurs rendements se multiplient.

$$\eta_{\text{global}} = \eta_{\text{panneaux}}\,\eta_{\text{onduleur}}$$

$$\boxed{\eta_{\text{global}} = 14{,}4\ \%}$$

Pour 100 unités d’énergie solaire, les modules livrent 15 unités électriques en continu et l’onduleur en livre 14,4 en alternatif. Le DT7 précise que l’alternatif fourni est à 50 Hz et 400 V.

> [!PIEGE]
> Le rendement de 15 % des modules standard provient du tableau des modules du DT7. Ce document donne aussi une autre estimation à 15 %, qui porte sur la part de la consommation du site que la production pourrait couvrir.

### Q4.2

> [!INDICATION]
> Dans le DT8, repérer l’énergie alternative annuelle. Utiliser sa valeur en kWh et le prix de revente donné dans l’énoncé.

> [!INDICATION]
> Exprimer le temps nécessaire pour que les recettes cumulées soient égales à l’investissement de départ.

#### Solution

Le tableau DT8 donne, à la ligne « Annual » de la colonne « AC Energy », **48 575 kWh/an** injectés et revendus dans le modèle de l’énoncé. Pour un tarif $p$ de 0,19 €/kWh, la recette annuelle est

$$G_{\text{an}} = E_{\text{an}}\,p$$

$$\boxed{G_{\text{an}} = 9\,229{,}25\ \text{euros/an}}$$

Le retour simple sur l’investissement initial $C_0$ de 150 000 € vaut

$$t_{\text{retour}} = \frac{C_0}{G_{\text{an}}}$$

$$\boxed{t_{\text{retour}} \approx 16{,}3\ \mathrm{ans}}$$

### Q4.3

> [!INDICATION]
> Appliquer le facteur exprimé en grammes par kWh à l’énergie annuelle. Convertir ensuite les grammes en tonnes.

#### Solution

Avec un facteur d’émission $e$ de 80 g de CO₂ par kWh, la masse évitée annuellement s’obtient par le produit de l’énergie produite et du facteur d’émission.

$$m_{\mathrm{CO_2}} = E_{\text{an}}\,e$$

$$m_{\mathrm{CO_2}} = 3\,886\,000\ \mathrm{g/an}$$

Cela représente **environ 3,9 tonnes de CO₂ évitées par an** selon l’hypothèse de l’énoncé.

En exprimant le facteur à $0{,}080\ \mathrm{kg/kWh}$, on obtient directement 3 886 kg de CO₂ par an.

### Q4.4

> [!INDICATION]
> S’appuyer sur un résultat chiffré pour chaque volet. Pour l’économie, comparer les recettes cumulées au coût de départ. Pour l’environnement, préciser la production de référence à laquelle l’électricité solaire se substitue.

#### Solution

La toiture produit une énergie renouvelable dont la revente rapporte environ **9 229 € par an**. À production et tarif constants, l’investissement est couvert au bout d’environ **16,3 ans**, dans un calcul hors frais. La production solaire évite environ **3,9 t de CO₂ par an** par substitution à la production électrique de référence. Ce calcul porte sur la phase de production d’électricité.

Sur le volet économique, l’intérêt suppose une durée de service suffisante pour atteindre le retour simple. Sur le volet environnemental, les émissions évitées sont calculées avec le facteur moyen fourni pour le kWh de référence. Un bilan de cycle de vie demanderait aussi les données de fabrication, d’installation et de fin de vie.

## Partie spécifique — Systèmes d’information et numérique (8 points)

## Partie A — Quel est le temps mis pour trier un sac ?

Le DRS1 donne la chronologie du tri après détection du sac. **Rappel de cours.** Pour chronométrer un diagramme d’états, additionner les durées du trajet réellement parcouru et compter chaque passage dans une boucle.

### QA.1

> [!INDICATION]
> Suivre la branche « présence sac » et la première branche de reconnaissance qui convient. Lister les losanges et les actions parcourus.

> [!INDICATION]
> Les décisions ont aussi une durée. Convertir toutes les durées en millisecondes avant de les additionner.

#### Solution

Chemin à tracer en vert sur le DRS1, du début à la fin.

```text
Début → présence sac → prise de vue → traitement image
      → sac vert reconnu → ouverture trappe vert → fin
```

On compte deux décisions de 0,1 ms, une prise de vue de 20 ms, un traitement d’image de 30 ms et une ouverture de 600 ms.

$$t_{\min} = t_{\text{présence}} + t_{\text{photo}} + t_{\text{image}} + t_{\text{test vert}} + t_{\text{trappe}}$$

$$\boxed{t_{\min} = 650{,}2\ \mathrm{ms}}$$

### QA.2

> [!INDICATION]
> Repérer le point précis où revient la flèche « non » du test « 10ème prise de vue ? ». En déduire les tâches et les décisions répétées.

> [!INDICATION]
> Séparer les étapes parcourues une seule fois du bloc répété. Repérer la trappe qui s’ouvre lorsque le dernier essai échoue.

#### Solution

Le test de présence est effectué une fois. Pour chacune des dix prises de vue, le système prend la photo, traite l’image et passe par quatre décisions de 0,1 ms (vert, orange, bleu, dixième prise de vue). La branche « non » ramène à la prise de vue pour les neuf premiers essais. Au dixième essai, la branche « oui » commande l’ouverture de la trappe des sacs non reconnus en 600 ms. Cette trappe renvoie le sac en début de tri.

$$t_{\max} = t_{\text{présence}} + 10\bigl(t_{\text{photo}} + t_{\text{image}} + 4\,t_{\text{décision}}\bigr) + t_{\text{trappe}}$$

$$t_{\max} = \bigl(0{,}1 + 10(20 + 30 + 4 \times 0{,}1) + 600\bigr)\ \mathrm{ms}$$

$$\boxed{t_{\max} = 1\,104{,}1\ \mathrm{ms}}$$

Chaque passage dans la boucle dure 50,4 ms. La boucle ajoute donc 504 ms au test de présence et à l’ouverture de la trappe.

> [!PIEGE]
> La question compte dix prises de vue au total. La première est comprise dans ce décompte. Le test sur le nombre d’essais est parcouru y compris lors de la sortie de boucle.

### QA.3

> [!INDICATION]
> Pour vérifier une durée maximale, utiliser le chemin le plus défavorable en Q A.2 et exprimer la limite dans la même unité.

#### Solution

Le DTS1 impose un tri en moins de 1,5 s. Le cas le plus long, après détection du sac, reste dans ce délai.

$$1\,104{,}1\ \mathrm{ms} < 1\,500\ \mathrm{ms}$$

**L’exigence « Trier les sacs » est satisfaite** avec une marge de 395,9 ms.

Ce résultat valide l’exigence générale de durée de tri. Le sous-critère distinct « Évacuer le sac » demande strictement moins de 0,6 s. Le DRS1 donne 0,6 s pour la tâche d’ouverture, donc cette donnée seule ne démontre pas le respect strict du sous-critère.

## Partie B — Comment reconnaitre la couleur d’un sac ?

Trois vérifications se succèdent. Il faut établir la cadence de la caméra, confronter son format et son type aux spécifications, puis tester le classement des couleurs. **Rappel de cours.** Chaque composante RVB est codée sur un octet, soit deux chiffres hexadécimaux.

### QB.1

> [!INDICATION]
> Prendre la durée de l’étape « prise de vue » dans le DRS1. Diviser la durée d’une seconde par le temps d’une prise de vue.

#### Solution

Le DRS1 donne une durée de **20 ms** par prise de vue. Le nombre de photographies par seconde est l’inverse de cette durée exprimée en secondes.

$$f_{\text{photo}} = \frac{1}{t_{\text{photo}}}$$

$$\boxed{f_{\text{photo}} = 50\ \mathrm{images\,s^{-1}}}$$

La cadence de prise de vue est conforme aux **50 images par seconde** exigées par le DTS1.

Cette cadence concerne la caméra seule. La durée du tri inclut le traitement, les décisions et l’ouverture de la trappe.

### QB.2

> [!INDICATION]
> Dresser la liste des trois critères du DTS1, puis les confronter colonne par colonne au tableau du DTS2.

> [!INDICATION]
> Comparer les deux dimensions du format demandé à celles du format indiqué. Un écart sur une dimension suffit si le format est imposé exactement.

#### Solution

| Critère du DTS1 | Caméra LXG-20CP (DTS2) | Vérification |
| --- | --- | --- |
| Cadence de 50 images par seconde | 50 images par seconde | Conforme |
| Reconnaissance couleur de type Raw Bayer | Raw Bayer | Conforme |
| Format de 2 048 × 1 048 pixels | 2 048 × 1 088 pixels | Écart de 40 lignes |

La **LXG-20CP** est le seul modèle qui réunit le type de reconnaissance couleur et la cadence demandés. La LXG-20C est limitée à 26 images par seconde, et les deux autres caméras sont monochromes. **Au format exact écrit dans le DTS1, aucune caméra du tableau ne satisfait les trois critères.** La LXG-20CP conviendrait si un format de 2 048 × 1 088 pixels était accepté ou si un recadrage au format exigé était possible.

Le critère de taille porte sur l’image fournie en sortie de caméra. Un éventuel recadrage devrait préserver le format final demandé, la cadence et le type de données couleur. Le tableau atteste la taille native annoncée pour la LXG-20CP et ne documente aucun réglage de format.

### QB.3

> [!INDICATION]
> Pour chacun des trois octets, écrire la contribution du chiffre de poids fort et celle du chiffre de poids faible en base 16. Comparer les trois composantes obtenues.

#### Solution

En base 16, le chiffre de gauche est pondéré par 16. Les chiffres A, B, D et E valent respectivement 10, 11, 13 et 14.

$$R = 1 \times 16 + 10$$

$$V = 11 \times 16 + 14$$

$$B = 2 \times 16 + 13$$

Le triplet décimal **(26, 190, 45)** est dominé par la composante **verte**.

### QB.4

> [!INDICATION]
> Appliquer au niveau de vert ses bornes absolues. Calculer ensuite un seuil à partir du niveau de vert et le comparer séparément au rouge et au bleu.

#### Solution

Le DTS1 impose une composante verte comprise entre 80 et 200. Les composantes rouge et bleue doivent chacune rester sous 30 % de la composante verte. Pour l’image étudiée, ce seuil vaut

$$0{,}30\,V = 57$$

| Composante moyenne | Niveau relevé | Vérification |
| --- | ---: | --- |
| Rouge | 26 | Inférieur à 57 |
| Vert | 190 | Compris entre 80 et 200 |
| Bleu | 45 | Inférieur à 57 |

**Le triplet RVB moyen satisfait les trois critères de la nuance verte.**

> [!PIEGE]
> Les 30 % s’appliquent au niveau vert effectivement mesuré. La valeur 255 est le maximum du codage de chaque canal.

### QB.5

> [!INDICATION]
> Reprendre le test du temps maximal puis distinguer la couleur du triplet moyen du nombre de pixels classés dans cette couleur.

> [!INDICATION]
> Traduire le pourcentage exigé en un nombre minimal de pixels et chercher si l’énoncé donne un effectif à lui comparer.

#### Solution

**Le temps de tri est conforme** et le triplet moyen de l’image est compatible avec la couleur verte. L’exigence de reconnaissance fixe un effectif minimal de pixels classés dans la même couleur autorisée.

$$N_{\min} = 0{,}80\,N_{\text{pixels}}$$

Sur 182 000 pixels, **il faut au moins 145 600 pixels classés dans cette couleur**. La moyenne RVB laisse cet effectif indéterminé. Il faut le comptage par couleur pour valider la détection de ce sac.

Une moyenne combine les valeurs individuelles et perd leur répartition. Pour trancher, on délimite l’image du sac, on classe chaque pixel selon les critères de couleur, puis on compte les pixels de la classe la plus représentée. Le sac peut être déclaré vert si la classe verte atteint le seuil.

## Partie C — Comment générer l’alarme d’une trappe bloquée ?

Le système compare une mesure du courant à un seuil, puis croise le dépassement avec l’information de position. **Rappel de cours.** Le comparateur établit un état logique à partir de deux tensions analogiques. En algèbre de Boole, la barre indique un NON, le signe $+$ un OU et le point un ET.

### QC.1

> [!INDICATION]
> Identifier les signaux qui représentent une grandeur variable et ceux qui répondent à une question du type « oui ou non ? ».

#### Solution

Les tensions de mesure et de référence sont analogiques. Les états de position, de dépassement de seuil et d’alarme sont binaires.

| Information du DRS3 | To | Tf | Vref | Vim | Imax | Alarme |
| --- | --- | --- | --- | --- | --- | --- |
| Nature | Logique | Logique | Analogique | Analogique | Logique | Logique |

### QC.2

> [!INDICATION]
> Pour chaque lien, chercher quel élément produit l’information et lequel l’utilise. Orienter la flèche du premier vers le second.

#### Solution

Reporter sur le DRS2 les sens suivants.

| Information | Origine | Destination |
| --- | --- | --- |
| To, trappe ouverte | Capteur de position ouverte | Traitement |
| Tf, trappe fermée | Capteur de position fermée | Traitement |
| Vim, tension image du courant moteur | Mesure du courant moteur | Détection courant |
| Vref, tension de seuil | Référence courant | Détection courant |
| Imax, courant moteur maximal dépassé | Détection courant | Traitement |
| Alarme, défaut trappe | Traitement | Sortie d’alarme |

> [!METHODE]
> Dans une chaîne d’information, une tension issue de la mesure peut entrer dans un comparateur et ressortir sous forme d’un état binaire. Suivre le rôle de chaque bloc permet de localiser ce changement de nature.

### QC.3

> [!INDICATION]
> Repérer la position du curseur qui donne la tension minimale, puis celle qui donne la tension maximale. Utiliser la relation donnée à la position haute.

> [!INDICATION]
> Isoler la résistance fixe en commençant par multiplier de part et d’autre par la résistance totale.

#### Solution

Le curseur du potentiomètre délivre 0 V en butée côté masse. À l’autre butée, la tension maximale vaut celle aux bornes de $P$. Pour imposer une limite de 3 V, on isole $R_d$ dans la relation du diviseur.

$$R_d = P\left(\frac{V_{\mathrm{cc}}}{V_{\text{ref,max}}} - 1\right)$$

$$R_d = 33\ \mathrm{k\Omega}\left(\frac{5}{3} - 1\right)$$

$$\boxed{R_d = 22\ \mathrm{k\Omega}}$$

Le courant du diviseur traverse la résistance fixe et la piste entière du potentiomètre. La position du curseur sélectionne une fraction de la tension aux bornes de la piste. Le calcul à 3 V se fait donc avec la résistance totale de 33 kΩ entre le haut de la piste et la masse.

### QC.4

> [!INDICATION]
> Traduire l’intitulé « courant moteur maxi dépassé » par une comparaison stricte des deux tensions. Traiter explicitement le cas d’égalité.

#### Solution

Le DRS4 se complète en activant Imax uniquement au-dessus du seuil.

| Comparaison | Imax |
| --- | ---: |
| $V_{\mathrm{im}} \le V_{\mathrm{ref}}$ | **0** |
| $V_{\mathrm{im}} > V_{\mathrm{ref}}$ | **1** |

### QC.5

> [!INDICATION]
> Lire l’équation à la page numérotée 23/28 du sujet (page 27 du fichier PDF). Repérer précisément la portée des barres au-dessus des variables.

> [!INDICATION]
> Pour chaque ligne du DRS5, inverser les entrées concernées, puis évaluer le OU dans la parenthèse et enfin le ET avec Imax.

#### Solution

L’équation donnée sur la page 23 du sujet porte une négation sur $T_o$ et sur $T_f$ séparément.

$$D = \bigl(\overline{T_o} + \overline{T_f}\bigr)\cdot I_{\max}$$

Le terme entre parenthèses vaut 1 pour les trois couples de positions du DRS5. La colonne à compléter est donc celle-ci.

| To | Tf | Imax | Défaut trappe |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | **0** |
| 0 | 0 | 1 | **1** |
| 0 | 1 | 0 | **0** |
| 0 | 1 | 1 | **1** |
| 1 | 0 | 0 | **0** |
| 1 | 0 | 1 | **1** |

Sur la ligne (0, 0, 1), les deux entrées niées valent 1. Leur OU vaut 1 et le ET avec Imax conserve cette valeur.

> [!PIEGE]
> Une négation sur chacune des deux entrées change la table. Sur les lignes proposées, au moins une des deux entrées de position vaut toujours 0.

### QC.6

> [!INDICATION]
> Choisir la ligne de la table de vérité correspondant à une trappe bloquée en position intermédiaire avec un courant trop élevé. Suivre la sortie « Défaut trappe » jusqu’au destinataire.

#### Solution

Une trappe bloquée entre ses deux positions extrêmes donne To et Tf à 0. Si le courant moteur dépasse le seuil, Imax passe à 1 et le bloc « Traitement » active la sortie « Alarme ». **Le système peut donc signaler à l’opérateur un blocage qui provoque un dépassement du seuil de courant.**

D’après la table, le dépassement déclenche aussi l’alarme quand une fin de course est active. La vérification de l’arrêt du moteur, également demandé dans le DTS1, exigerait le schéma de sa commande de coupure.

## Bilan

- **Collecte et convoyage.** Faire apparaître la période du bilan, la base du pourcentage et le signe des contributions. Pour passer d’une cadence à une vitesse, associer la distance entre sacs à la durée entre deux passages.
- **Communication série.** Identifier le destinataire et la donnée avant d’interpréter l’ordre. Délimiter les données par le start et la parité, puis remettre les bits dans l’ordre d’écriture avant la conversion hexadécimale.
- **Photovoltaïque.** Multiplier les rendements des conversions successives. Pour la recette et les émissions évitées, utiliser l’énergie annuelle alternative déjà disponible dans le résultat de simulation.
- **Reconnaissance optique.** Compter les décisions et le nombre de passages dans la boucle. Les critères sur la nuance vérifient un triplet RVB. La validation de l’image demande un comptage des pixels classés et une comparaison au seuil de 80 %.
- **Signalement de défaut.** Séparer le réglage d’une tension de seuil, la comparaison des tensions et la logique des états de position. Refaire une ligne de table de vérité à la fois, en tenant compte de la portée de chaque négation.
