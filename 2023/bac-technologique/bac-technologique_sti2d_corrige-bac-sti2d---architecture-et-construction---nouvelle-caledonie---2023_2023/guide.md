# Bac technologique STI2D — Architecture et construction — Nouvelle-Calédonie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/24d04d005f5d01aa010c7e5cb64cdebc02e404d2#diff-41678f731fe50164ccac0756e8aa5da741f919fa33c315790f91d340e0bf178e) |

## Présentation du sujet

À Morsbach, le Sydeme collecte les sacs verts, orange et bleus dans un même camion. L’étude suit le trajet d’un sac jusqu’à la trappe qui l’évacue vers la bonne filière. Elle porte aussi sur la toiture photovoltaïque et sur la structure métallique qui soutient les convoyeurs.

L’épreuve dure **4 h**. Les deux parties sont indépendantes et se traitent sur des copies séparées. Il faut rendre les documents réponses. La calculatrice en mode examen ou de type collège est autorisée.

- **Partie commune, 2 h 30, 12 points.** Comparer deux collectes, vérifier la cadence, décoder les commandes Modbus et évaluer la production solaire. Compléter les DR1 à DR4.
- **Architecture et construction, 1 h 30, 8 points.** Contrôler la résistance et la déformation de B2, puis dimensionner l’appui de B3. Compléter le DRS1.

Parmi les **29 questions**, Q1.1, Q2.4 et QA.1 sont abordables par lecture des tableaux. Les principales difficultés sont l’ordre de lecture des bits et les conversions d’aires. Si la descente de charges de QB.1 pose problème, la question suivante fournit une valeur pour poursuivre.

## Partie commune — Le centre de tri multiflux

Les sacs verts alimentent l’usine de méthanisation, les sacs orange contiennent les recyclables et les sacs bleus les déchets résiduels. Cette correspondance sert à la fois au bilan des déchets et au contrôle de l’aiguillage.

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

**Rappel de cours.** Une répartition en masse s’applique à une masse totale sur une période donnée. Un bilan d’énergie additionne les contributions avec leur signe. Les deux tableaux du DR1 concernent des périodes différentes.

### Q1.1

> [!INDICATION]
> Rechercher dans le DT2 le nombre de jours de collecte au cours d’une semaine et le nombre de semaines travaillées.

> [!INDICATION]
> Une fois le tonnage annuel obtenu, utiliser pour chaque catégorie sa fraction du total. La ligne déjà remplie du DR1 offre un contrôle indépendant.

#### Solution

Le centre reçoit en moyenne 760 tonnes par jour de collecte. À raison de 5 jours par semaine sur 52 semaines, on compte 260 jours de collecte. La masse annuelle se déduit de la masse journalière $m_j$ et du nombre $J$ de jours.

$$M=m_j J$$

$$M=760\times260\ \mathrm{t}$$

On collecte **197 600 t par an**. Pour une catégorie représentant $p\,\%$ du total, sa masse vaut $M\times p/100$.

```text
DR1 — Flux             Part  Calcul (t/an)   Masse (t/an)
Ensemble              100 %  760 × 5 × 52         197 600
Biodéchets (vert)      26 %  —                     51 376
Recyclables (orange)   34 %  197 600 × 0,34        67 184
Résiduels (bleu)       40 %  197 600 × 0,40        79 040
```

La somme des trois masses redonne le total annuel. On retrouve également les 51 376 t déjà portées sur le DR1.

> [!METHODE]
> Pour retrouver un total à partir d’une partie, diviser la masse connue par sa fraction du total. Ici, $51\,376/0{,}26$ fournit le même tonnage que le calcul par jours de collecte.

### Q1.2

> [!INDICATION]
> Dans le diagramme de contexte de la page 3, suivre la flèche qui arrive au camion depuis l’usine de méthanisation.

#### Solution

Le diagramme montre que l’usine de méthanisation alimentée par les biodéchets fournit du **biométhane** au camion. Une partie des déchets collectés sert ainsi à produire le carburant des tournées suivantes.

### Q1.3

> [!INDICATION]
> Identifier les deux scénarios numérotés sur le DT3. Pour chacun, partir du zéro de l’axe vertical et distinguer la contribution de chaque phase.

> [!INDICATION]
> Repérer la valeur déjà donnée dans le DR1. Que signifie sa position par rapport à la ligne de zéro du graphique ?

#### Solution

Le DT3 compare sur **50 ans** les collectes séparées (1) et la tournée simultanée (2). Une graduation verticale représente un million d’équivalents-jours de consommation d’énergie non renouvelable d’un Européen moyen.

Les barres orange du transport atteignent près de deux graduations pour la collecte classique et environ quatre dixièmes de graduation pour le multiflux. La barre bleue de production se lit sous le zéro. Le DR1 en précise la valeur.

```text
DR1 — Collecte  Transport  Production  Total sur 50 ans
Classique       1 950 000           0         1 950 000
Multiflux         400 000  −1 250 000          −850 000
```

Le total se calcule par addition algébrique.

$$B=B_{\mathrm{transport}}+B_{\mathrm{production}}$$

$$B_{\mathrm{multiflux}}\simeq 400\,000-1\,250\,000$$

$$\boxed{B_{\mathrm{multiflux}}\simeq -850\,000}$$

Les lectures du graphique restent approximatives. Le signe négatif traduit une économie nette d’énergie non renouvelable dans cette simulation.

> [!PIEGE]
> L’équivalent-jour est une unité de comparaison de consommations. Une valeur d’un million d’équivalents-jours ne décrit pas la durée du ramassage.

### Q1.4

> [!INDICATION]
> Comparer d’abord les seules dépenses de transport, puis les deux totaux. Relier chaque différence à une caractéristique concrète de la collecte.

#### Solution

La collecte classique demande des passages distincts selon les déchets. Le multiflux regroupe les trois couleurs dans la tournée hebdomadaire et emploie un carburant renouvelable. Pour le seul transport, la baisse relative de consommation d’énergie non renouvelable vaut

$$r=\frac{B_{\mathrm{transport,classique}}-B_{\mathrm{transport,multiflux}}}{B_{\mathrm{transport,classique}}}$$

$$r\simeq\frac{1\,950\,000-400\,000}{1\,950\,000}$$

Le transport consomme donc environ **80 % de moins** sur cet indicateur. Pour mesurer le gain sur le cycle entier, on retranche le bilan du multiflux de celui de la collecte classique.

$$\Delta B=B_{\mathrm{classique}}-B_{\mathrm{multiflux}}$$

$$\Delta B\simeq 1\,950\,000-(-850\,000)$$

Le gain atteint **environ 2 800 000 équivalents-jours sur 50 ans**. La production de biométhane compense plus que la dépense de transport. **Le multiflux présente donc un bilan énergétique positif** sur le périmètre étudié. L’économie nette se traduit par un signe négatif dans la colonne de consommation.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

L’objectif est de livrer au moins 18 semi-remorques de recyclables par jour. On estime la capacité d’une remorque, puis on vérifie si la vis d’Archimède peut assurer le débit minimal par ligne.

**Rappel de cours.** Une cadence compte les objets passant par unité de temps. Si la distance entre deux objets successifs est connue, la cadence et la vitesse d’avance sont liées par cette distance.

### Q2.1

> [!INDICATION]
> Dans la formule de la sphère, repérer la grandeur élevée au cube. Commencer par l’exprimer en mètres.

#### Solution

Le diamètre de 50 cm vaut 0,50 m. Le rayon est la moitié du diamètre.

$$R=\frac{D}{2}$$

On obtient un rayon de 0,25 m. Le volume maximal s’écrit alors

$$V=\frac{4\pi R^3}{3}$$

$$V=\frac{4\pi(0{,}25)^3}{3}\ \mathrm{m^3}$$

$$\boxed{V\simeq 0{,}0654\ \mathrm{m^3}}$$

Un mètre cube contient 1 000 L. Le volume maximal d’un sac est donc de l’ordre de **65 L**.

> [!PIEGE]
> Employer le diamètre à la place du rayon multiplierait le volume par huit. L’erreur porte sur une longueur qui est ensuite élevée au cube.

### Q2.2

> [!INDICATION]
> Repérer le nombre théorique donné à la fin de la page 4. Identifier la grandeur à laquelle s’applique la majoration.

#### Solution

La remorque de 90 m³ contient théoriquement 1 384 sacs. Comme ils sont déformables et partiellement remplis, on peut en charger davantage. Le taux de majoration $t$ vaut 25 %, soit 346 sacs supplémentaires.

$$N_{\text{réel}}=N_{\mathrm{th}}(1+t)$$

$$N_{\text{réel}}=1\,384(1+0{,}25)$$

$$\boxed{N_{\text{réel}}=1\,730\ \text{sacs par remorque}}$$

L’énoncé fixe ensuite **1 800 sacs par remorque** pour l’étude de cadence. Cette nouvelle hypothèse s’applique aux questions suivantes.

> [!METHODE]
> Le quotient du volume de la remorque par celui du sac dépend de l’arrondi de Q2.1. Reprendre le nombre théorique fourni pour ne pas propager cet écart.

### Q2.3

> [!INDICATION]
> Repérer les deux sacs qui délimitent la cote sur la figure 2. La cadence prescrite concerne les sacs d’une couleur donnée.

> [!INDICATION]
> Pour observer deux passages successifs au même point du convoyeur, quelle distance le deuxième sac doit-il parcourir pendant l’intervalle de temps disponible ?

#### Solution

Le temps maximal séparant deux sacs orange sur une ligne est de 5 s. Le débit minimal de cette ligne vaut donc

$$Q_{\min}=\frac{1}{\Delta t}$$

$$Q_{\min}=0{,}20\ \mathrm{s^{-1}}$$

Sur la figure 2, la distance $d$ entre deux sacs orange successifs vaut 1,5 m. Les sacs verts et bleus intercalés ne changent pas cette distance. La vitesse minimale est l’espacement multiplié par la cadence.

$$v_{\min}=d\,Q_{\min}$$

$$v_{\min}=1{,}5\times0{,}20\ \mathrm{m\,s^{-1}}$$

$$\boxed{v_{\min}=0{,}30\ \mathrm{m\,s^{-1}}}$$

> [!PIEGE]
> La consigne d’un sac orange en cinq secondes s’applique déjà à une ligne. Le facteur cinq lié aux lignes en parallèle sert à calculer le débit total du centre.

### Q2.4

> [!INDICATION]
> Faire correspondre la référence du motoréducteur de la figure 2 à l’une des lignes du DT5. Comparer la dernière colonne à la vitesse minimale.

> [!INDICATION]
> Pour contrôler la valeur du tableau, utiliser le déplacement produit par un tour de vis et la vitesse de rotation en sortie du réducteur.

#### Solution

La référence **NORD SK 9052.1 AZBH 132 LH/4 TF** correspond au modèle 1. La vis avance les sacs d’un pas $p$ de 510 mm, soit 0,510 m, par tour. On divise la vitesse de sortie $n$ de 37 tr/min par 60 pour obtenir des tours par seconde.

$$v=\frac{p\,n}{60}$$

$$v=\frac{0{,}510\times37}{60}\ \mathrm{m\,s^{-1}}$$

$$\boxed{v=0{,}3145\ \mathrm{m\,s^{-1}}}$$

On retrouve la valeur du DT5. **Le modèle 1 convient**, car sa vitesse dépasse le minimum de 0,30 m/s. Le modèle 2, à 0,2295 m/s, ne l’atteint pas.

> [!METHODE]
> Pour relier la cadence à l’objectif journalier, les cinq lignes au débit minimal fournissent ensemble un sac orange par seconde. Les 18 remorques de 1 800 sacs représentent alors 32 400 s, soit 9 h de marche effective à ce débit. La vérification de vitesse ne renseigne pas sur les éventuels arrêts.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

**Étude de la technologie de communication**

Le poste de contrôle communique avec les cinq chaînes par une liaison RS 485 utilisant le protocole Modbus. Le DR2 présente des messages complets sous une forme simplifiée. Le DR3 montre comment un seul octet est transmis dans le temps.

**Rappel de cours.** Dans le format du DR2, l’adresse sélectionne le destinataire, la fonction précise le type d’opération et la donnée code ici l’ordre à exécuter. Les valeurs de ces champs sont écrites en hexadécimal.

### Q3.1

> [!INDICATION]
> Suivre le chemin du premier sac en imaginant que la dernière opération de la veille a laissé une trappe ouverte.

#### Solution

Une trappe ouverte fait tomber le sac vers un bac déterminé. Un sac bleu arrivant devant la trappe des sacs orange restée ouverte serait donc envoyé vers les recyclables, avant même d’atteindre son propre point d’évacuation.

**La fermeture générale impose un état initial connu** sur chaque chaîne. Seule la trappe commandée après la reconnaissance de la couleur doit alors s’ouvrir. Si une trappe était déjà fermée, l’ordre la laisse dans l’état voulu.

### Q3.2

> [!INDICATION]
> Le destinataire est collectif. Examiner les indications du bloc du poste de contrôle du DT6 et distinguer ce qui désigne les destinataires de ce qui désigne l’action.

#### Solution

Le bloc 0 du DT6 donne l’adresse de diffusion **`00` en hexadécimal** pour joindre toutes les chaînes. La donnée `15` commande la fermeture de toutes les trappes. Seule la case d’adresse est à compléter dans le DR2.

```text
Début  Adresse  Fonction  Donnée  Contrôle  Fin
start     00       10       15       XX     end
```

> [!PIEGE]
> Un code se lit dans son champ. Ici, `10` indique la fonction. En position d’adresse, ce même code désignerait la chaîne n° 1.

### Q3.3

> [!INDICATION]
> Dans la seconde trame du DR2, retrouver d’abord le bloc dont l’adresse correspond au message. Examiner ensuite les codes de ses trappes.

> [!INDICATION]
> Confronter l’ordre décodé à la couleur du sac annoncé par le technicien. Suivre la chute du sac pour répondre à la dernière ligne du tableau.

#### Solution

Dans la trame du DR2, l’adresse hexadécimale `30` sélectionne la troisième chaîne. Après la fonction `06`, la donnée `01` correspond dans le bloc 3.1 à l’ouverture de la trappe des sacs orange.

- **Chaîne concernée** — n° 3.
- **Trappe associée** — sacs orange.
- **Manœuvre** — ouverture.
- **Objectif de tri atteint** — oui.

Le sac reconnu est orange. L’ouverture de cette trappe l’évacue vers le bac des sacs orange, destiné au recyclage.

## Partie 3 (suite) — Étude de la fiabilité de la communication par décodage d’une trame Modbus

**Rappel de cours.** Un octet comporte huit bits de données. Sur une liaison série asynchrone, des bits supplémentaires délimitent ou contrôlent chaque caractère transmis. La figure 4 précise leur ordre. Le temps s’écoule de gauche à droite sur le DR3.

### Q3.4

> [!INDICATION]
> Repérer la sortie du niveau de repos. Reporter, case par case, le format de la figure 4 sur le chronogramme du DR3.

#### Solution

Le bus est au niveau haut au repos. Le premier passage au niveau bas marque le début du bit de départ. Les huit intervalles qui le suivent constituent les données. La parité puis l’arrêt terminent le caractère.

$$n=n_{\text{départ}}+n_{\text{données}}+n_{\text{parité}}+n_{\text{arrêt}}$$

$$n=1+8+1+1$$

Il faut **11 bits pour transmettre l’octet**. Les crochets délimitent exactement ce qu’il faut entourer sur le DR3.

```text
Repos  Départ       b0 à b7        Parité  Arrêt   Repos
 1 1      0      [1 0 0 0 1 0 0 0]    P      1    1 1 1 1
```

> [!METHODE]
> Une suite de bits identiques produit un seul palier. Compter les intervalles de durée d’un bit à l’intérieur du palier pour retrouver le nombre de bits.

### Q3.5

> [!INDICATION]
> Lire la largeur de l’intervalle fléché sur le DR3. Quelle opération permet de passer d’une durée par bit à un nombre de bits par seconde ?

#### Solution

La flèche du DR3 couvre une seule case. On relève **104,16 µs par bit**. Une microseconde vaut un millionième de seconde.

$$T_b=104{,}16\times10^{-6}\ \mathrm{s}$$

Le débit binaire est le nombre d’intervalles de cette durée contenus dans une seconde.

$$D=\frac{1}{T_b}$$

$$D=\frac{1}{104{,}16\times10^{-6}}\ \mathrm{bit\,s^{-1}}$$

$$\boxed{D\simeq9\,600\ \mathrm{bit\,s^{-1}}}$$

Un baud correspond à un symbole par seconde. Ici, un symbole code un bit. La calculatrice donne 9 600,6 bit/s. L’écart de moins d’un bit par seconde tient à la précision du relevé. **Le débit est conforme aux 9 600 bauds configurés.**

### Q3.6

> [!INDICATION]
> Compter tous les intervalles depuis le début du bit de départ jusqu’à la fin du bit d’arrêt.

#### Solution

Le récepteur doit attendre le caractère complet, bits d’encadrement compris. Chaque intervalle dure $T_b$. La durée de transmission est donc

$$T_{\mathrm{car}}=nT_b$$

$$T_{\mathrm{car}}=11\times104{,}16\ \mu\mathrm{s}$$

$$\boxed{T_{\mathrm{car}}=1\,145{,}76\ \mu\mathrm{s}}$$

Il faut environ **1,146 ms par octet transmis**. Cette durée concerne un seul caractère de la trame.

### Q3.7

> [!INDICATION]
> Compter les niveaux hauts parmi les huit bits entourés, puis choisir le niveau de parité pour que le nombre total de 1 dans les données et la parité soit pair.

#### Solution

Dans la suite `1 0 0 0 1 0 0 0`, seuls les bits de rangs 0 et 4 sont à 1. Pour conserver un nombre pair de 1, **le bit de parité vaut 0**.

Sur le DR3, inscrire 0 dans la case vide, prolonger le dernier palier bas d’une durée de bit et remonter au niveau haut au début du bit d’arrêt.

```text
Départ      Données        Parité    Arrêt
   0     1 0 0 0 1 0 0 0      0        1
```

> [!PIEGE]
> Le bit d’arrêt et les niveaux hauts du repos sont extérieurs au groupe contrôlé. Les compter fausserait le raisonnement sur la parité.

### Q3.8

> [!INDICATION]
> Comparer le numéro du premier bit de donnée envoyé, sur la figure 4, avec celui de la première colonne du tableau du DR3.

> [!INDICATION]
> Après avoir rangé les bits par poids décroissant, former deux groupes de quatre bits. Chaque groupe donne un chiffre hexadécimal.

#### Solution

La liaison émet d’abord $b_0$, de poids $2^0$. Le tableau commence par $b_7$. On place donc la première donnée reçue dans la colonne de droite et les autres successivement vers la gauche.

```text
Rang          7  6  5  4     3  2  1  0
Binaire       0  0  0  1     0  0  0  1
Hexadécimal        1              1
```

Les quatre bits de poids fort forment `0001`, soit 1. Les quatre bits de poids faible donnent le même chiffre.

$$\boxed{(0001\,0001)_2=(11)_{16}}$$

> [!METHODE]
> Les deux bits à 1 apportent les poids 16 et 1. L’octet représente donc 17 en décimal, ce qui confirme les deux chiffres 1 en base seize.

### Q3.9

> [!INDICATION]
> Reprendre la situation décrite juste avant Q3.7. Quelle trappe le sac qui arrive doit-il franchir sans tomber ? Comparer avec le code du bloc correspondant dans le DT6.

> [!INDICATION]
> Pour apprécier la portée du contrôle de parité, imaginer l’inversion d’un bit de donnée, puis l’inversion de deux bits.

#### Solution

Il s’agit cette fois d’un sac bleu sur la chaîne n° 3. Le numéro de la chaîne est donné par la situation. L’octet étudié est la donnée de commande. Au bloc 3.1 du DT6, `01` en hexadécimal ouvre la trappe orange et **`11` la ferme**. Le sac bleu peut donc passer devant cette trappe sans tomber dans le bac des recyclables.

**La commande convient et le contrôle de parité est satisfait.** Une inversion isolée parmi les bits contrôlés donnerait un nombre impair de 1 et serait détectée. Si les deux 1 des données passaient à 0, la parité resterait paire malgré la modification de l’octet. La parité seule ne garantit donc pas l’absence de toute erreur.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

**Rappel de cours.** Le rendement est le rapport de l’énergie utile à l’énergie reçue. Pour des conversions successives, la sortie du premier étage devient l’entrée du deuxième. Les rendements se multiplient. Une fois l’énergie annuelle vendue connue, elle sert de base aux deux bilans, en euros et en kilogrammes de CO₂.

### Q4.1

> [!INDICATION]
> Partir des formes d’énergie indiquées sur le DR4. Dans le DT7, identifier l’appareil qui transforme le courant continu en courant compatible avec le réseau.

> [!INDICATION]
> Pour les panneaux, relever le rendement à la ligne du type de module précisé sur le DR4. Chercher ensuite quelle énergie doit être mesurée pour rémunérer le producteur.

#### Solution

Les modules standard convertissent une partie du rayonnement solaire en énergie électrique continue. L’onduleur adapte cette énergie au réseau en fournissant un courant alternatif à 50 Hz sous 400 V, selon le DT7.

```text
Énergie solaire
       ↓
Convertir l’énergie
Panneaux photovoltaïques standard (15 %)
       ↓  Énergie électrique continue (DC)
Adapter l’énergie
Onduleur (96 %)
       ↓  Énergie électrique alternative (AC)
Compteur d’énergie
       ↓
Réseau Enedis
```

Le **compteur d’énergie** se place en sortie d’onduleur, avant le réseau Enedis. Il cumule les kWh effectivement injectés, qui déterminent la somme due au Sydeme.

Le rendement des modules porte sur l’énergie solaire reçue. Celui de l’onduleur ne s’applique qu’à l’énergie électrique fournie par les modules. On a donc

$$\eta_{\mathrm{g}}=\eta_{\mathrm{PV}}\times\eta_{\mathrm{ond}}$$

$$\eta_{\mathrm{g}}=0{,}15\times0{,}96$$

$$\boxed{\eta_{\mathrm{g}}=0{,}144}$$

**Le rendement global vaut 14,4 %.** Pour 100 unités d’énergie solaire reçues, les panneaux en délivrent 15 et l’onduleur en restitue 14,4 au réseau.

> [!PIEGE]
> Le DT7 mentionne aussi 15 % des besoins du tri optique. Cette part compare deux énergies électriques. Pour obtenir le rendement de conversion, utiliser le tableau des types de modules.

### Q4.2

> [!INDICATION]
> Dans le DT8, choisir la colonne donnant l’énergie en sortie d’onduleur. Repérer la ligne dont la période correspond à celle demandée.

> [!INDICATION]
> Calculer la recette d’une année au prix du kWh. Si la même recette est perçue tous les ans, combien d’années faut-il pour cumuler le montant de l’investissement ?

#### Solution

À l’intersection de la ligne « Annual » et de la colonne « AC Energy » du DT8, la simulation donne **48 575 kWh par an**. Cette énergie est déjà disponible en sortie d’onduleur. Le sujet suppose qu’elle est entièrement revendue à 0,19 € par kWh.

La recette annuelle, en euros, est le produit de l’énergie revendue par le prix unitaire.

$$R=E_{\mathrm{an}}\,p_{\mathrm{kWh}}$$

$$R=48\,575\times0{,}19$$

On obtient **9 229,25 € par an**. Le temps de retour simple s’obtient en divisant l’investissement de départ par cette recette annuelle, en supposant celle-ci constante et en négligeant les frais.

$$T=\frac{I_0}{R}$$

$$T=\frac{150\,000}{9\,229{,}25}\ \mathrm{ans}$$

$$\boxed{T\simeq16{,}25\ \mathrm{ans}}$$

Le quart d’année représente trois mois. La mise initiale est récupérée en **16 ans et 3 mois environ**.

> [!PIEGE]
> Les 49,68 kWc du DT8 décrivent une puissance de crête. Le compteur enregistre une énergie en kWh. Appliquer une seconde fois le rendement de Q4.1 à la colonne « AC Energy » décompterait deux fois la conversion.

### Q4.3

> [!INDICATION]
> Écrire le facteur d’émission dans l’unité de masse souhaitée par kWh, puis utiliser l’énergie annuelle de Q4.2.

#### Solution

Le sujet attribue 80 g de CO₂ à chaque kWh de production électrique moyenne remplacé par un kWh photovoltaïque. En kilogrammes par kWh, ce facteur vaut 0,080. Pour un an,

$$m_{\mathrm{CO_2}}=E_{\mathrm{an}}\,f_{\mathrm{CO_2}}$$

$$m_{\mathrm{CO_2}}=48\,575\times0{,}080\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{CO_2}}=3\,886\ \mathrm{kg}}$$

L’économie vaut **3,886 t de CO₂ par an** dans cette comparaison.

> [!METHODE]
> Un contrôle mental donne un repère utile. Pour 50 000 kWh à 80 g par kWh, on obtiendrait 4 t. La production simulée est légèrement inférieure à ce seuil.

### Q4.4

> [!INDICATION]
> Distinguer la recette annuelle, le temps nécessaire pour récupérer la mise et les dépenses qui pourraient s’ajouter. Délimiter aussi les émissions prises en compte.

#### Solution

**Sur le plan environnemental**, les panneaux occupent 420 m² de toiture et produisent de l’électricité à partir du rayonnement solaire. Avec le facteur donné, la production simulée évite environ **3,9 t de CO₂ par an**. Ce calcul porte sur la production électrique remplacée. Un bilan sur tout le cycle de vie demanderait aussi les émissions de fabrication, d’installation et de fin de vie.

**Sur le plan économique**, les ventes annuelles représentent environ **9 229 €**. L’investissement est important et le retour simple exige un peu plus de **16 ans**. Pour que le projet dégage un gain net, il faut que les ventes cumulées dépassent à la fois l’investissement initial et les frais d’exploitation, y compris les éventuels remplacements. La durée de fonctionnement et ces frais restent à connaître pour chiffrer ce gain.

## Partie spécifique — Architecture et construction

La vis tourne dans une auge supportée par une poutre B2 entre deux poteaux B1 et B3. On étudie d’abord la poutre, puis on suit la charge jusqu’au sol sous B3.

## Partie A — Le dimensionnement de la poutre métallique B2 est-il conforme aux conditions de sécurité ?

**Rappel de cours.** En flexion, le moment fléchissant mesure la sollicitation, la contrainte se compare à la limite d’élasticité de l’acier et la flèche mesure la déformation de la pièce. Les deux critères de vérification se traitent séparément.

### QA.1

> [!INDICATION]
> Identifier dans le DTS1 le diagramme gradué en newtons-millimètres. Chercher la valeur maximale en valeur absolue sur B2.

> [!INDICATION]
> Dans la ligne IPE 120 du DTS2, choisir le module de flexion relatif à l’axe de la sollicitation. Vérifier l’unité de la colonne avant de diviser.

#### Solution

Le diagramme des moments de flexion du DTS1 indique un maximum de **$1{,}71\times10^6\ \mathrm{N\,mm}$**. La colonne $\mu_{Gz}$ du DTS2 donne pour l’IPE 120 un module de flexion de **43 800 mm³**. Les deux données sont exprimées avec le millimètre comme unité de longueur.

$$\lvert\sigma_f\rvert_{\max}=\frac{\lvert M_{fGz}\rvert_{\max}}{\mu_{Gz}}$$

$$\lvert\sigma_f\rvert_{\max}=\frac{1{,}71\times10^6}{43\,800}\ \mathrm{N\,mm^{-2}}$$

Un newton par millimètre carré correspond à un mégapascal. On obtient donc

$$\boxed{\lvert\sigma_f\rvert_{\max}\simeq39\ \mathrm{MPa}}$$

Avec une lecture graphique approchée de $1{,}70\times10^6\ \mathrm{N\,mm}$, on trouve 38,8 MPa, soit aussi 39 MPa à l’unité près.

> [!PIEGE]
> Le module de flexion s’exprime en mm³. La colonne du moment quadratique, en cm⁴, sert à comparer les rigidités. Une division par cette grandeur ne donnerait pas une contrainte.

### QA.2

> [!INDICATION]
> Isoler le coefficient dans la relation donnée entre la limite d’élasticité de l’acier et la contrainte maximale. Comparer le quotient au minimum du sujet.

#### Solution

Le coefficient de sécurité $C_s$ exprime combien de fois la limite d’élasticité de l’acier dépasse la contrainte de flexion obtenue. Les deux contraintes doivent avoir la même unité.

$$C_s=\frac{R_e}{\lvert\sigma_f\rvert_{\max}}$$

$$C_s\simeq\frac{235}{39}$$

$$\boxed{C_s\simeq6{,}0}$$

Ce rapport est sans unité. Il dépasse le minimum de 3 fixé par le sujet. **La résistance de B2 en flexion est suffisante** pour les charges étudiées.

### QA.3

> [!INDICATION]
> Exprimer la portée dans l’unité de la déformée du DTS1. Repérer laquelle des deux flèches est une limite à ne pas dépasser.

#### Solution

La poutre s’étend sur 8 m entre ses appuis. La portée à utiliser pour obtenir la flèche admissible en millimètres est donc de 8 000 mm.

$$f_{\mathrm{adm}}=\frac{L}{500}$$

$$f_{\mathrm{adm}}=\frac{8\,000}{500}\ \mathrm{mm}$$

La flèche admissible vaut **16 mm**. Le dernier schéma du DTS1 donne une flèche maximale de **16,7 mm**. La flèche dépasse la limite de 0,7 mm.

**La poutre est suffisamment résistante, mais trop souple.** Les deux critères doivent être respectés pour valider l’IPE 120.

> [!METHODE]
> Noter le sens de chaque comparaison avant de conclure. Le coefficient de sécurité doit atteindre un minimum. La flèche doit rester sous un maximum.

### QA.4

> [!INDICATION]
> Comparer dans le DTS2 les moments quadratiques des profilés successifs pour l’axe de flexion considéré. Quel changement de géométrie rendrait la poutre plus rigide ?

#### Solution

À matériau identique, augmenter le moment quadratique $I_{Gz}$ augmente la rigidité de flexion $E I_{Gz}$. **On peut adopter un profilé plus haut**, par exemple un IPE 140. Le DTS2 indique 435 cm⁴ pour cet IPE contre 257 cm⁴ pour l’IPE 120. À chargement et portée identiques, la flèche diminue.

Une autre solution consiste à **ajouter un poteau intermédiaire** pour réduire la portée libre. Il faudra contrôler la nouvelle déformée en tenant compte de la solution choisie et de son poids propre.

## Partie B — Comment justifier une semelle isolée sous le poteau B3 ?

**Rappel de cours.** La descente de charges consiste à suivre les efforts repris par les éléments porteurs jusqu’à la fondation. Un même effort transmis sur une surface plus grande produit une pression moyenne plus faible. Les calculs de cette partie conservent la poutre IPE 120 de la modélisation initiale.

### QB.1

> [!INDICATION]
> Isoler mentalement le poteau de droite. Distinguer l’effort déjà inscrit dans le DRS1 des poids propres qu’il reste à ajouter.

> [!INDICATION]
> Le poids de la poutre est réparti uniformément entre les deux appuis. Quelle fraction de sa longueur faut-il affecter à B3 ? Quelle longueur faut-il retenir pour le poteau lui-même ?

#### Solution

Le DRS1 donne 1 088 N de charges diverses transmises à B3. Les deux appuis se partagent à égalité le poids propre de la poutre de 8 m. B3 reprend donc le poids de 4 m d’IPE 120, auquel s’ajoute le poids des 1,5 m de HE 120 B.

Multiplier la masse linéique $m_\ell$ par la longueur $\ell$ donne une masse en kilogrammes. Pour passer au poids en newtons, on multiplie encore par $g=9{,}81\ \mathrm{m\,s^{-2}}$.

$$P=m_\ell\,\ell\,g$$

Les deux poids propres sont des charges permanentes $G$. Les charges d’exploitation $Q$ sont négligées. On conserve les décimales intermédiaires dans le tableau.

```text
DRS1 — Origine    Calcul (N)               G (N)  Q (N)
Charges diverses  —                        1 088      —
Demi-poutre B2    (8/2) × 10,4 × 9,81    408,096      —
Poteau B3         1,5 × 26,2 × 9,81      385,533      —
Somme                                  1 881,629      0
```

On applique ensuite la combinaison indiquée au bas du DRS1.

$$N_u=1{,}35G+1{,}5Q$$

$$N_u=(1{,}35\times1\,881{,}629+1{,}5\times0)\ \mathrm{N}$$

$$\boxed{N_u\simeq2\,540\ \mathrm{N}}$$

Avec des poids propres arrondis à 408 N et 385,5 N, le total des charges permanentes est de 1 881,5 N. L’effort ultime arrondi au newton reste identique.

> [!PIEGE]
> Seul le poids propre de la poutre se partage par moitié. Les 1 088 N du DRS1 représentent déjà la part des charges diverses transmise à B3.

### QB.2

> [!INDICATION]
> Relire la première phrase de B.2 pour choisir l’effort de référence. Dans le DTS3, repérer l’aire de matière de la section du HE 120 B.

> [!INDICATION]
> Pour obtenir des mégapascals à partir de newtons, dans quelle unité d’aire doit-on exprimer la surface de contact ?

#### Solution

La question B.2 donne expressément **2 300 N** pour la suite. On adopte cette valeur pour le calcul au sol, en conservant le résultat de QB.1 pour le tableau de descente de charges.

Le tableau DTS3 donne une section de 34 cm². Un centimètre carré correspond à un carré de 10 mm de côté, donc à 100 mm². La section d’appui direct est ainsi de **3 400 mm²**.

$$\sigma_{\mathrm{pied}}=\frac{N_u}{S_{\mathrm{B3}}}$$

$$\sigma_{\mathrm{pied}}=\frac{2\,300}{3\,400}\ \mathrm{N\,mm^{-2}}$$

$$\boxed{\sigma_{\mathrm{pied}}\simeq0{,}676\ \mathrm{MPa}}$$

La pression moyenne représente presque sept fois la capacité portante du sol de 0,10 MPa. **Le poteau ne peut pas porter directement sur ce sol dans le modèle étudié.**

On pourrait alléger la structure, renforcer le sol ou agrandir l’aire de contact. **La semelle isolée** élargit la surface d’appui sans modifier la structure porteuse.

> [!PIEGE]
> Le HE 120 B a une section en forme de H. Le carré extérieur de 120 mm de côté contient des vides. Il donne l’encombrement du profilé, alors que la colonne « Section » fournit l’aire d’acier en contact.

### QB.3

> [!INDICATION]
> Écrire la condition de pression admissible avec la surface inconnue au dénominateur. En déduire si la valeur limite de la surface est un minimum ou un maximum.

#### Solution

Pour que le sol puisse recevoir l’effort transmis par B3 sur une aire $S$, il faut respecter

$$\frac{N_u}{S}\leq q_{\mathrm{sol}}$$

La surface et la capacité portante sont positives. On multiplie donc par $S$, puis on divise par $q_{\mathrm{sol}}$ sans changer le sens des inégalités.

$$N_u\leq S\,q_{\mathrm{sol}}$$

$$S\geq\frac{N_u}{q_{\mathrm{sol}}}$$

La valeur numérique de la capacité portante en newtons par millimètre carré est 0,10. La surface minimale avant ajout du poids de la semelle vaut

$$S_{\min}=\frac{2\,300}{0{,}10}\ \mathrm{mm^2}$$

$$\boxed{S_{\min}=23\,000\ \mathrm{mm^2}}$$

Un mètre carré contient un million de millimètres carrés. La surface d’appui doit donc être **au moins égale à 0,023 m²**.

> [!METHODE]
> Contrôler le sens de l’inégalité par un essai mental. Doubler la surface divise la pression par deux. Toutes les surfaces supérieures au minimum conviennent pour ce seul critère à charge constante.

### QB.4

> [!INDICATION]
> Comparer la hauteur et la largeur extérieures du profilé dans le DTS3. Passer de la surface minimale au côté du carré, puis choisir une dimension qui conserve une marge.

> [!INDICATION]
> En interposant une semelle entre B3 et le sol, quelle charge permanente ajoute-t-on à la descente de charges ? Quel coefficient du DRS1 faut-il lui appliquer ?

#### Solution

Le HE 120 B mesure 120 mm de haut et 120 mm de large en section. La semelle doit reprendre cette proportion. Son emprise est un carré d’aire $a^2$.

$$a_{\min}=\sqrt{S_{\min}}$$

$$a_{\min}=\sqrt{0{,}023}\ \mathrm{m}$$

$$a_{\min}\simeq0{,}15166\ \mathrm{m}$$

Le minimum est donc d’environ **152 mm**. Un côté de 150 mm donnerait seulement 22 500 mm², en dessous des 23 000 mm² requis. On choisit **une semelle de 0,20 m × 0,20 m**, soit 40 000 mm² au contact du sol.

On vérifie d’abord la pression due au seul effort transmis par le poteau.

$$\sigma_0=\frac{N_u}{a^2}$$

$$\sigma_0=\frac{2\,300}{200^2}\ \mathrm{N\,mm^{-2}}$$

$$\boxed{\sigma_0=0{,}0575\ \mathrm{MPa}}$$

Cette pression est inférieure à 0,10 MPa. Pour terminer le contrôle, il faut inclure le poids propre $G_s$ de la semelle. C’est une charge permanente que la combinaison du DRS1 pondère par 1,35. L’effort de 2 300 N est déjà un effort ultime.

$$N_{u,\mathrm{total}}=N_u+1{,}35G_s$$

$$\frac{N_{u,\mathrm{total}}}{a^2}\leq q_{\mathrm{sol}}$$

Pour la dimension choisie, l’effort total maximal que le sol peut recevoir est

$$N_{\lim}=q_{\mathrm{sol}}\,a^2$$

$$N_{\lim}=0{,}10\times40\,000\ \mathrm{N}$$

Sur les 4 000 N admissibles, le poteau en mobilise 2 300. Le poids de la semelle doit donc respecter

$$1{,}35G_s\leq1\,700\ \mathrm{N}$$

**Le côté de 20 cm convient en prédimensionnement.** Pour conclure, il faut connaître le poids de la semelle ou le calculer à partir de son épaisseur et de son poids volumique. Le dossier ne donne pas ces valeurs.

## Bilan

- **Repérer la durée et le système étudiés.** Le DR1 juxtapose un tonnage annuel et une comparaison énergétique sur 50 ans. La cadence est donnée pour une ligne, alors que l’objectif journalier concerne les cinq lignes.
- **Décoder dans le bon ordre.** Repérer d’abord les champs du message, puis l’ordre de transmission des bits. Sur le DR3, la première donnée reçue occupe la colonne de droite. Une parité correcte ne suffit pas à exclure une erreur double.
- **Identifier le point de mesure.** Le compteur mesure l’énergie en sortie d’onduleur. Les 48 575 kWh annuels servent directement à estimer les recettes et les émissions évitées.
- **Séparer les vérifications mécaniques.** B2 satisfait au critère de résistance et dépasse de 0,7 mm la flèche admissible. Sous B3, une surface de 0,023 m² constitue un minimum avant ajout du poids de la semelle. Revenir à la pression après le choix d’un côté de 20 cm permet de mesurer la marge disponible.
