# Bac technologique STI2D — Innovation technologique et éco-conception, Nouvelle-Calédonie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0091a3efc0d7f4c12338ddabbc16e0b0933e2c0b#diff-64675744abb5fa8585f2581482d105e60874b77f808593b64274c4872e5fad24) |

## Présentation du sujet

À Morsbach, le Sydeme ramasse les trois couleurs de sacs en une seule tournée. Le centre doit ensuite les séparer sans erreur et assez vite pour expédier les déchets valorisables. Un sac orange suit un parcours que l’on peut reconstituer de la collecte au bac de recyclage, en passant par la vis d’Archimède et la trappe commandée par le poste de contrôle.

L’épreuve dure **4 h**. Les **deux parties indépendantes** se traitent sur des copies séparées, dans l’ordre choisi. Les documents réponses sont à rendre. La calculatrice est autorisée en mode examen actif ou sans mémoire de type collège.

- **Partie commune, 12 points, 21 questions (2 h 30).** Comparer les collectes, vérifier la cadence, décoder les ordres Modbus et évaluer l’installation solaire.
- **Partie spécifique ITEC, 8 points, 10 questions (1 h 30).** Choisir le matériau de l’auge, exploiter une simulation mécanique et vérifier la motorisation.

Les calculs de volumes et de proportions sont courts. La difficulté consiste surtout à choisir la bonne donnée dans chaque document. Dans la partie commune, traiter d’abord les lectures directes des DT2 et DT5 et garder du temps pour le chronogramme du DR3. Dans la partie spécifique, repérer l’axe de la vis avant tout calcul et réserver quelques minutes au tableau final de comparaison.

## Partie commune — Le centre de tri multiflux (12 points)

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

On commence par calculer les masses en une année. On change ensuite d’échelle pour comparer deux scénarios sur tout le cycle de vie.

**Rappel de cours.** La part d’un flux dans un ensemble vaut le rapport de sa masse à la masse totale. Dans un bilan environnemental, les contributions s’ajoutent avec leur signe, à condition d’utiliser le même indicateur, la même durée et la même unité.

### Q1.1
> [!INDICATION]
> Le site reçoit les sacs de nombreuses communes. Chercher dans le DT2 combien de jours le site fonctionne pendant une année.

> [!INDICATION]
> Calculer d’abord la masse totale. Appliquer ensuite séparément les trois pourcentages à cette même masse.

#### Solution

La collecte fonctionne 5 jours par semaine pendant 52 semaines. Les camions livrent donc des déchets au centre pendant 260 jours. Si $m_j$ est la masse moyenne livrée chaque jour et $n$ le nombre de jours de collecte, la masse annuelle vaut

$$M=m_j n$$

$$M=760\times5\times52\ \mathrm{t}$$

$$\boxed{M=197\,600\ \mathrm{t}}$$

Pour chaque flux de fraction massique $f$, on calcule $M_f=fM$. Le DR1 se remplit ainsi.

```text
Flux de déchets       Calcul           Part  Masse (t/an)
────────────────────  ──────────────  ─────  ────────────
Tous les sacs         760 × 5 × 52    100 %       197 600
Biodéchets (vert)     197 600 × 0,26   26 %        51 376
Recyclables (orange)  197 600 × 0,34   34 %        67 184
Résiduels (bleu)      197 600 × 0,40   40 %        79 040
```

Les trois masses ont bien pour somme 197 600 t. On retrouve aussi la masse des sacs verts déjà inscrite sur le DR1.

> [!METHODE]
> La ligne renseignée permet un second calcul du total. Diviser la masse des biodéchets par la fraction 0,26 permet de repérer une erreur sur le nombre de jours travaillés.

### Q1.2
> [!INDICATION]
> Sur la figure 1, suivre la flèche qui arrive au camion depuis l’installation qui traite les sacs verts.

#### Solution

Les biodéchets des sacs verts rejoignent l’usine de méthanisation. Celle-ci alimente le camion en **biométhane**. Le transport utilise donc un carburant issu de la valorisation d’une partie des déchets collectés.

### Q1.3
> [!INDICATION]
> Identifier les scénarios 1 et 2 du DT3. Repérer le zéro de l’axe vertical avant d’estimer la hauteur des barres.

> [!INDICATION]
> La contribution de la production multiflux figure déjà sur le DR1. Conserver son signe dans la somme.

#### Solution

Le DT3 représente la consommation d’énergie non renouvelable pour **50 ans**. Une unité correspond à la consommation d’un Européen moyen pendant un jour. L’écart entre deux grandes graduations vaut un million de ces unités.

La barre de transport du scénario classique s’arrête un peu au-dessous de deux millions. Celle du multiflux atteint environ quatre dixièmes de million. Pour la production, seule la collecte multiflux présente une barre sous le zéro.

$$B=E_{\mathrm{transport}}+E_{\mathrm{production}}$$

$$B_{\mathrm{multiflux}}\simeq 400\,000-1\,250\,000$$

```text
Collecte              Transport  Production  Total sur 50 ans
────────────────────  ─────────  ──────────  ────────────────
Classique             1 950 000           0         1 950 000
Multiflux simultanée    400 000  −1 250 000          −850 000
```

Les chiffres sont approchés, compte tenu de la graduation. Le total négatif traduit un crédit d’énergie non renouvelable supérieur à la consommation du transport.

> [!PIEGE]
> Une barre sous l’axe représente ici une consommation évitée. Additionner les longueurs des deux barres sans leur signe inverserait la conclusion.

### Q1.4
> [!INDICATION]
> Faire deux comparaisons successives, d’abord pour le transport seul, puis pour le total. Relier chacune à une caractéristique de la collecte.

#### Solution

La collecte classique exige des tournées séparées pour chaque type de déchets. La collecte simultanée réunit les trois couleurs dans un même camion une fois par semaine et utilise un carburant renouvelable. La baisse relative de l’indicateur de transport, en prenant la collecte classique comme référence, vaut

$$r=\frac{E_{\mathrm{classique,transport}}-E_{\mathrm{multiflux,transport}}}{E_{\mathrm{classique,transport}}}$$

$$r\simeq\frac{1\,950\,000-400\,000}{1\,950\,000}$$

$$\boxed{r\simeq 79\,\%}$$

Le crédit d’énergie non renouvelable lié au biométhane dépasse la consommation du transport. Le gain total s’obtient en soustrayant le bilan multiflux du bilan classique.

$$\Delta B=B_{\mathrm{classique}}-B_{\mathrm{multiflux}}$$

$$\Delta B\simeq 1\,950\,000-(-850\,000)$$

**Le multiflux économise environ 2 800 000 équivalents-jours en 50 ans.** La collecte est donc avantageuse pour l’indicateur d’énergie non renouvelable étudié. Ce bilan ne mesure ni la totalité des impacts environnementaux ni l’autonomie électrique du site.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

Le centre doit pouvoir expédier au moins 18 remorques de sacs orange par jour. La partie relie cet objectif à un temps de passage sur chacune des cinq lignes.

**Rappel de cours.** Un débit de sacs se mesure par un nombre de passages par seconde. À espacement régulier, chaque passage correspond à une avance égale à la distance entre deux sacs de la couleur étudiée.

### Q2.1
> [!INDICATION]
> Dessiner le diamètre de la sphère et marquer son centre. Quelle longueur intervient au cube dans la formule du volume ?

#### Solution

Le diamètre $D$ de 50 cm représente 0,50 m. Pour utiliser la formule du volume en mètres cubes, on prend le rayon en mètres.

$$R=\frac{D}{2}$$

$$R=0{,}25\ \mathrm{m}$$

Le volume maximal est celui d’une sphère de ce rayon.

$$V_{\mathrm{sac}}=\frac{4\pi R^3}{3}$$

$$V_{\mathrm{sac}}=\frac{4\pi(0{,}25)^3}{3}\ \mathrm{m^3}$$

$$\boxed{V_{\mathrm{sac}}\simeq 0{,}06545\ \mathrm{m^3}}$$

Un mètre cube contient mille litres. On obtient donc **environ 65 L** pour un sac.

> [!PIEGE]
> Introduire le diamètre à la place du rayon multiplierait le volume par huit. C’est l’effet du cube sur une longueur doublée.

### Q2.2
> [!INDICATION]
> Repérer le nombre théorique de sacs déjà fourni pour les 90 m³. La majoration porte sur le nombre de sacs que l’on peut charger.

#### Solution

La remorque accepte théoriquement 1 384 sacs. Les sacs souples et partiellement remplis occupent moins de volume. Pour une majoration de taux $t$, on conserve l’effectif de départ et on lui ajoute la fraction $t$ de cet effectif.

$$N_{\text{réel}}=N_{\mathrm{th}}(1+t)$$

$$N_{\text{réel}}=1\,384(1+0{,}25)$$

$$\boxed{N_{\text{réel}}=1\,730\ \text{sacs par remorque}}$$

La majoration représente 346 sacs supplémentaires. Le sujet adopte ensuite une valeur de dimensionnement de **1 800 sacs** pour la suite de l’étude.

> [!METHODE]
> L’énoncé fournit ici l’effectif théorique. Refaire la division du volume de la benne par celui d’un sac peut donner un nombre légèrement différent selon l’arrondi sur le volume.

### Q2.3
> [!INDICATION]
> Imaginer un repère fixe sur le convoyeur. Quelle distance parcourt le deuxième sac orange entre deux passages consécutifs devant ce repère ?

#### Solution

La figure 2 cote l’écart entre deux sacs orange à 1,5 m. Pendant les 5 s autorisées entre deux passages, le sac suivant doit donc avancer de 1,5 m.

Le débit minimal par ligne, en sacs orange par seconde, est l’inverse de l’intervalle maximal entre deux passages.

$$Q_{\min}=\frac{1}{\Delta t}$$

$$Q_{\min}=0{,}20\ \mathrm{s^{-1}}$$

En multipliant par l’écartement $d$, on obtient la vitesse linéaire minimale.

$$v_{\min}=Q_{\min}d$$

$$v_{\min}=0{,}20\times1{,}5\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v_{\min}=0{,}30\ \mathrm{m\cdot s^{-1}}}$$

> [!PIEGE]
> Entre deux sacs orange passent aussi des sacs verts et bleus. La distance de 1,5 m est celle entre les centres des deux sacs orange. Le pas de la vis sert à calculer l’avance par tour.

### Q2.4
> [!INDICATION]
> Relever la référence du motoréducteur sur la figure 2 et chercher la colonne du DT5 dont l’unité est celle d’une vitesse linéaire.

#### Solution

La référence de la figure 2 est **NORD SK 9052.1 AZBH 132 LH/4 TF**, soit le modèle 1. Pour la vis de pas 510 mm, le DT5 permet la comparaison suivante.

```text
Ensemble     Sortie      Avance  Seuil de 0,30 m/s
────────  ─────────  ──────────  ─────────────────
Modèle 1  37 tr/min  0,3145 m/s  Respecté
Modèle 2  27 tr/min  0,2295 m/s  Non atteint
```

On peut aussi vérifier le temps séparant deux sacs orange avec le modèle 1.

$$\Delta t_1=\frac{d}{v_1}$$

$$\Delta t_1=\frac{1{,}5}{0{,}3145}\ \mathrm{s}$$

$$\boxed{\Delta t_1\simeq 4{,}77\ \mathrm{s}}$$

**Le délai maximal de 5 s par ligne est respecté.**

> [!METHODE]
> Pour relier ce seuil à l’objectif quotidien, additionner les débits des cinq lignes. Au seuil, l’ensemble traite un sac orange par seconde. Les 18 remorques de 1 800 sacs représentent 32 400 sacs, donc 9 h de tri effectif à cette cadence. Les arrêts éventuels restent à prendre en compte pour prévoir une journée réelle.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

**Étude de la technologie de communication**

Le poste de contrôle pilote cinq chaînes de tri. On étudie d’abord le destinataire et le sens des messages, puis les niveaux logiques qui permettent au récepteur de lire un octet.

**Rappel de cours.** La liaison RS 485 assure le transport physique de l’information. Le protocole Modbus organise les échanges. Dans les trames simplifiées du DR2, l’adresse désigne le destinataire, la fonction précise le type d’opération et la donnée précise ici l’ordre à exécuter. Le préfixe `0x` indique une valeur hexadécimale.

### Q3.1
> [!INDICATION]
> Suivre le trajet du tout premier sac sur le DT4 en supposant que la trappe située en amont de sa destination est restée ouverte.

#### Solution

Le sac progresse devant plusieurs trappes. Si la trappe orange, par exemple, était restée ouverte à l’arrêt du centre, un sac bleu pourrait tomber dans le bac des recyclables avant d’arriver à sa trappe.

L’ordre général de fermeture impose aux cinq chaînes **un état initial connu**. Une trappe ne s’ouvrira alors qu’en réponse à l’ordre d’aiguillage correspondant à la couleur reconnue.

### Q3.2
> [!INDICATION]
> Distinguer les inscriptions du bloc « poste de contrôle » de celles des blocs de chaque chaîne dans le DT6. Le champ à compléter répond à la question « à qui ? ».

#### Solution

Le poste envoie le même ordre aux cinq chaînes en une seule transmission. Dans le DT6, l’adresse réservée à cette diffusion générale est **`0x00`**. La donnée `0x15` déjà écrite dans le DR2 demande de fermer toutes les trappes.

```text
Début  Adresse  Fonction  Donnée  Contrôle  Fin
─────  ───────  ────────  ──────  ────────  ───
start  00       10        15      XX        end
```

Seuls les deux chiffres **00** sont à inscrire dans le champ d’adresse. La case de contrôle reste celle fournie par le document.

### Q3.3
> [!INDICATION]
> Chercher d’abord la chaîne portant l’adresse de la trame. Dans cette branche du DT6, retrouver le code de donnée parmi les ordres d’ouverture et de fermeture.

#### Solution

Le DR2 indique successivement `0x30`, `0x06` et `0x01` pour les champs adresse, fonction et donnée. L’adresse conduit au bloc 3. Le code `0x01` apparaît à la ligne d’ouverture du bloc 3.1.

```text
Rubrique du DR2          Réponse
───────────────────────  ───────────────────────
Chaîne concernée         N° 3 (adresse 0x30)
Trappe associée          Sacs orange (bloc 3.1)
Sens de manœuvre         Ouverture (donnée 0x01)
Objectif de tri atteint  Oui
```

**L’objectif est atteint.** Le sac détecté est orange. La trappe ouverte le dirige vers le convoyeur du bac des recyclables.

> [!PIEGE]
> La même donnée peut figurer sur plusieurs chaînes. Pour identifier une trappe sans ambiguïté, il faut associer la donnée à l’adresse.

## Partie 3 (suite) — Étude de la fiabilité de la communication par décodage d’une trame Modbus

Le DR3 représente cette fois l’arrivée d’un **sac bleu sur la chaîne n° 3**. Pour déterminer la commande envoyée, il faut distinguer les bits utiles des bits d’encadrement.

**Rappel de cours.** Pendant une transmission série asynchrone, chaque bit occupe un intervalle de temps. Le niveau peut rester constant pendant plusieurs intervalles. Le récepteur repère le début du caractère grâce au bit de départ, puis lit les bits dans l’ordre indiqué par le format de transmission.

### Q3.4
> [!INDICATION]
> Comparer la figure 4 et le DR3. Compter les cases comprises entre le début du départ et la fin de l’arrêt, en laissant de côté les périodes de repos.

#### Solution

Un octet contient huit bits utiles. Le format RTU choisi ajoute un bit de départ, un bit de parité et un bit d’arrêt.

$$n=n_{\text{départ}}+n_{\text{données}}+n_{\text{parité}}+n_{\text{arrêt}}$$

$$n=1+8+1+1$$

$$\boxed{n=11\ \text{bits}}$$

Sur le DR3, la première descente du signal marque le début du départ. On laisse passer cette première case et on entoure les huit cases suivantes, délimitées ci-dessous par les crochets.

```text
Temps       →     b0 b1 b2 b3 b4 b5 b6 b7
Repos   Départ   [       Données          ]   Parité   Arrêt   Repos
  1        0     [ 1  0  0  0  1  0  0  0 ]     P        1       1
```

> [!METHODE]
> Compter des intervalles de même durée évite de perdre des bits lorsqu’un plateau horizontal s’étend sur plusieurs cases.

### Q3.5
> [!INDICATION]
> Relever la largeur temporelle d’une seule case au-dessus du chronogramme. Combien de ces intervalles tiennent dans une seconde ?

#### Solution

La double flèche du DR3 mesure **104,16 µs**. Le préfixe micro correspond à un millionième. La durée d’un bit exprimée en secondes vaut donc

$$T_b=104{,}16\times10^{-6}\ \mathrm{s}$$

Le débit en bits par seconde est

$$D=\frac{1}{T_b}$$

$$D=\frac{1}{104{,}16\times10^{-6}}\ \mathrm{bit\cdot s^{-1}}$$

$$\boxed{D\simeq 9\,600\ \mathrm{bit\cdot s^{-1}}}$$

Le baud mesure le nombre de symboles transmis par seconde. Ici, un symbole représente un bit. La durée relevée est donc **conforme au réglage de 9 600 bauds**, à la précision du DR3.

### Q3.6
> [!INDICATION]
> Multiplier la durée élémentaire par le nombre de cases réellement transmises pour un caractère complet.

#### Solution

Chaque bit d’encadrement occupe autant de temps qu’un bit de donnée. Le temps d’émission d’un octet avec son encadrement est donc

$$T_{\mathrm{car}}=nT_b$$

$$T_{\mathrm{car}}=11\times104{,}16\ \mathrm{\mu s}$$

$$\boxed{T_{\mathrm{car}}=1\,145{,}76\ \mathrm{\mu s}}$$

Cela donne environ **1,146 ms**. Le temps de repos du bus avant et après le caractère est exclu de ce calcul.

> [!PIEGE]
> Multiplier la durée d’un bit par huit donne seulement le temps occupé par les données. Une trame complète transporte en général plusieurs octets ainsi encadrés.

### Q3.7
> [!INDICATION]
> Dans les huit cases entourées, compter les niveaux hauts. Chercher la valeur qui rend pair le nombre de niveaux hauts dans l’ensemble « données et parité ».

#### Solution

Les seules cases à 1 sont celles de $b_0$ et $b_4$. Le compte vaut déjà deux. Il faut donc conserver un nombre pair de bits à 1 en ajoutant **un bit de parité à 0**.

Le dernier bit de donnée est bas. Le signal se prolonge au niveau bas pendant la case à compléter, puis monte au début de l’arrêt.

```text
           b7     parité   arrêt    repos
Niveau 1                   ┌──────────────
Niveau 0 ──────────────────┘
Valeur      0        0        1        1
```

### Q3.8
> [!INDICATION]
> Vérifier quel rang arrive en premier dans la figure 4 et quel rang se trouve à gauche du tableau du DR3.

> [!INDICATION]
> Placer chaque bit dans sa colonne de rang, puis regrouper les colonnes par quatre.

#### Solution

La figure 4 place le bit 0 au début de la transmission des données. La suite temporelle est `1 0 0 0 1 0 0 0`. Le tableau de numération commence par le bit 7, donc on lit cette suite dans l’ordre inverse.

```text
Rang du bit       7  6  5  4     3  2  1  0
Valeur binaire    0  0  0  1     0  0  0  1
Hexadécimal           1              1
```

Le groupe de poids fort `0001` et celui de poids faible `0001` valent chacun 1. On obtient **`0001 0001` en binaire et `0x11` en hexadécimal**.

> [!METHODE]
> Vérifier la conversion par les puissances de deux. Les rangs actifs donnent $2^4+2^0$, soit 17 en décimal. Le nombre hexadécimal `0x11` vaut bien une fois seize plus une unité.

### Q3.9
> [!INDICATION]
> Dans la branche de la chaîne concernée du DT6, comparer le code obtenu aux deux ordres de la trappe orange. Que doit-il se passer devant cette trappe à l’arrivée du sac bleu ?

> [!INDICATION]
> Pour apprécier la portée du contrôle de parité, envisager l’inversion d’un bit puis celle de deux bits.

#### Solution

Pour la trappe des sacs orange, le DT6 associe `0x01` à l’ouverture et `0x11` à la fermeture. L’octet décodé ordonne donc la **fermeture de la trappe orange de la chaîne n° 3**. Le sac bleu peut passer devant le bac des recyclables sans y tomber.

L’ordre est cohérent avec la situation et les deux bits à 1 satisfont la parité paire. **Aucune erreur n’est détectée sur ce caractère.** L’inversion d’un seul bit de donnée ou de parité rendrait le compte impair et serait détectée.

Deux inversions peuvent en revanche préserver la parité. Par exemple, si les deux bits à 1 passaient à 0, l’octet reçu serait nul, mais le nombre de bits à 1 resterait pair. La parité seule ne garantit donc pas une transmission sans erreur.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

L’étude suit le trajet de l’énergie depuis la toiture jusqu’au compteur de vente. Elle utilise ensuite une même production annuelle pour calculer les recettes et les émissions évitées.

**Rappel de cours.** Le rendement d’un convertisseur est le rapport de l’énergie utile en sortie à l’énergie reçue en entrée. Lorsque la sortie d’un étage alimente le suivant, leurs rendements se multiplient.

### Q4.1
> [!INDICATION]
> Dans le DT7, rechercher la ligne correspondant au type de module déjà inscrit sur le DR4. Identifier ensuite le composant nécessaire entre les modules et le réseau.

> [!INDICATION]
> Imaginer que les panneaux reçoivent 100 unités d’énergie solaire. Sur combien de ces unités le second appareil travaille-t-il ?

#### Solution

Les modules convertissent le rayonnement solaire en électricité continue. L’onduleur adapte cette électricité aux caractéristiques du réseau, qui reçoit du courant alternatif à 50 Hz sous 400 V.

```text
Énergie solaire
    ↓
Convertir  ──  Modules photovoltaïques standard (15 %)
    ↓
Énergie électrique continue (DC)
    ↓
Adapter    ──  Onduleur (96 %)
    ↓
Énergie électrique alternative (AC, 400 V, 50 Hz)
    ↓
Compteur d’énergie
    ↓
Réseau Enedis
```

Le **compteur d’énergie** se situe sur la liaison entre l’onduleur et le réseau Enedis. Il totalise les kWh réellement injectés. Cette mesure justifie la somme à verser au Sydeme pour l’électricité vendue.

L’onduleur reçoit les 15 % de l’énergie solaire que les panneaux ont convertis. Il en restitue 96 % sous forme électrique alternative.

$$\eta_{\mathrm{global}}=\eta_{\mathrm{PV}}\eta_{\mathrm{ond}}$$

$$\eta_{\mathrm{global}}=0{,}15\times0{,}96$$

$$\boxed{\eta_{\mathrm{global}}=14{,}4\,\%}$$

> [!PIEGE]
> Le DT7 emploie deux fois le nombre 15 %. La part estimée des besoins du tri optique et le rendement d’un module standard se rapportent à deux énergies de référence différentes. Pour le DR4, il faut lire le tableau des types de modules.

### Q4.2
> [!INDICATION]
> Repérer dans le DT8 la colonne qui donne en kWh la production disponible côté réseau. Chercher le tarif applicable dans l’énoncé.

> [!INDICATION]
> Calculer d’abord ce que rapporte une année complète. Quel quotient donne ensuite une durée en années ?

#### Solution

La ligne `Annual` de la colonne `AC Energy` donne **48 575 kWh par an**. Il s’agit de l’énergie électrique alternative que la simulation prévoit à la sortie de l’installation. Le sujet suppose que toute cette production est revendue.

Pour un tarif $t$ de 0,19 € par kWh, la recette annuelle $G$ est

$$G=E_{\mathrm{an}}t$$

$$G=48\,575\times0{,}19\ \text{euros par an}$$

$$\boxed{G=9\,229{,}25\ \text{euros par an}}$$

En supposant cette recette constante et en laissant de côté les frais, la durée $T$ nécessaire pour récupérer l’investissement initial $I$ est

$$T=\frac{I}{G}$$

$$T=\frac{150\,000}{9\,229{,}25}\ \mathrm{ans}$$

$$\boxed{T\simeq 16{,}25\ \mathrm{ans}}$$

Un quart d’année correspond à trois mois. Le **temps de retour simple est d’environ 16 ans et 3 mois**.

> [!PIEGE]
> La puissance crête de 49,68 kWc décrit le système dans des conditions de référence. La simulation tient déjà compte du passage à l’électricité alternative. Appliquer encore le rendement de la chaîne aux 48 575 kWh compterait les pertes une seconde fois.

### Q4.3
> [!INDICATION]
> Écrire les unités du facteur d’émission à côté des kWh produits en un an. Choisir une seule unité de masse pour effectuer la multiplication.

#### Solution

Le sujet attribue à la production électrique de référence 80 g de CO₂ par kWh. En divisant par mille, on obtient un facteur $f_{\mathrm{CO_2}}$ de 0,080 kg par kWh. L’électricité photovoltaïque est supposée remplacer la même quantité d’électricité de référence.

$$m_{\mathrm{CO_2}}=E_{\mathrm{an}}f_{\mathrm{CO_2}}$$

$$m_{\mathrm{CO_2}}=48\,575\times0{,}080\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{CO_2}}=3\,886\ \mathrm{kg}}$$

L’économie sur une année est donc de **3,886 t de CO₂**, soit environ **3,89 t**.

> [!METHODE]
> Faire un contrôle avec 50 000 kWh. Cette quantité d’énergie donnerait exactement 4 t de CO₂ au facteur imposé. La production du DT8 est légèrement inférieure, le résultat doit donc être juste en dessous de 4 t.

### Q4.4
> [!INDICATION]
> Séparer l’effet sur les émissions et la récupération de la dépense initiale. Pour chaque aspect, choisir un chiffre et préciser ce qu’il permet de conclure.

#### Solution

**Sur le plan environnemental**, les 216 panneaux valorisent 420 m² d’une toiture existante. Bien que la chaîne convertisse seulement 14,4 % de l’énergie solaire reçue, elle livre près de 48,6 MWh par an. Dans le modèle de substitution du sujet, cette production évite environ **3,89 t de CO₂ chaque année**. Ce calcul concerne l’électricité produite en phase d’exploitation.

**Sur le plan économique**, la recette brute d’environ 9 229 € par an rembourse les 150 000 € investis au bout d’un peu plus de 16 ans dans le calcul simplifié. L’installation présente donc un intérêt économique si sa durée d’exploitation permet aussi de couvrir les frais d’entretien et de remplacement. Les documents ne donnent ni ces frais ni la durée de vie de l’onduleur. **La rentabilité nette reste à établir.**

## Partie spécifique — Innovation technologique et éco-conception (8 points)

On étudie maintenant un convoyeur. Sa vis repose dans une auge en U. Le motoréducteur entraîne la vis par une extrémité, l’autre reste libre. La première étude porte sur la structure fixe, la seconde sur l’entraînement de la charge.

## Partie A — La forme de la structure de l’auge est-elle validée au regard du matériau choisi et des contraintes mécaniques ?

**Rappel de cours.** Un mouvement se décrit toujours par rapport à un autre solide. Une rotation autour d’un axe conserve la position des points de l’axe. Dans un mouvement hélicoïdal, la rotation s’accompagne d’une translation suivant ce même axe, avec une avance fixée par tour.

### QA.1
> [!INDICATION]
> Pour chaque ligne du DRS1, imaginer un observateur lié au deuxième élément. Commencer par les deux lignes où cet observateur est lié à l’auge.

> [!INDICATION]
> Suivre une marque peinte sur la vis pendant un tour complet, puis le centre d’un sac pendant le même temps. Comparer leurs déplacements le long de l’axe.

#### Solution

L’accouplement impose à la vis de tourner sur place. À chaque tour, le profil incliné de la spire pousse les sacs le long de l’auge. Pour compléter le DRS1, on modélise les sacs en translation sans rotation propre, avec l’avance d’un pas par tour du DTS6.

- **Vis d’Archimède / auge** — **Rotation** autour de $x$. La marque tourne et retrouve sa position après un tour.
- **Vis d’Archimède / sacs** — **Hélicoïdal** dans le modèle idéal. L’observateur avance avec le sac. Il voit la vis tourner et reculer d’un pas par tour.
- **Sacs / auge** — **Translation** suivant $x$. Le centre du sac avance dans l’auge.

La particularité qui assure l’entraînement est **la forme en hélice de la spire**. Dans le convoyeur réel, le contact vis/sac peut donner lieu à un glissement, et les sacs peuvent rouler ou se déformer. Le mouvement relatif vis/sacs devient alors plus complexe.

> [!PIEGE]
> Une pièce en forme d’hélice peut tourner sans avancer. Pour trancher, suivre l’extrémité accouplée au motoréducteur. Si la vis avançait d’un pas dans l’auge à chaque tour, cette extrémité devrait se déplacer elle aussi.

### QA.2
> [!INDICATION]
> Regrouper les éléments qui restent solidaires. D’un côté se trouve le carter du motoréducteur. De l’autre se trouve son arbre de sortie.

> [!INDICATION]
> Choisir dans le DTS8 la liaison qui admet exactement le mouvement relatif de ces deux groupes. Vérifier sur la vue d’ensemble comment se termine la vis.

#### Solution

On modélise deux classes d’équivalence cinématique.

- **Le bâti 0** comprend les pieds, l’auge et le carter du motoréducteur M.
- **L’ensemble mobile 1** comprend l’arbre de sortie et la vis d’Archimède, solidaires en rotation.

Le seul mouvement de 1 par rapport à 0 est une rotation autour de l’axe longitudinal $x$. On représente donc une **liaison pivot motorisée d’axe $x$** au niveau de l’entraînement.

```text
           pivot d’axe x          vis (1)
              ───────
 [ M ]───────│───────│────╱──╱──╱──╱──╱──╱──     → x
   │          ───┬───                         libre
   └─────────────┴───────────────────────────────┘
                        auge (0)
                           ┴
                          ///
```

Les deux traits parallèles au-dessus et au-dessous de l’arbre représentent le guidage du pivot, solidaire du bâti. Les arrêts latéraux empêchent l’arbre de se déplacer suivant $x$. Les traits obliques figurent les spires. L’extrémité opposée à M reste **libre**, sans second palier.

> [!METHODE]
> Pour contrôler un schéma cinématique, compter les mouvements encore possibles. Ici, le guidage doit interdire toute translation de l’arbre et laisser tourner la vis. Le frottement de la spire sur l’auge intervient ensuite dans le bilan des efforts.

### QA.3
> [!INDICATION]
> Dans le DTS1, chercher les familles qui atteignent des duretés élevées sans se trouver parmi les plus denses. Retrouver ces familles sur le DTS2.

> [!INDICATION]
> Deux matériaux de dureté comparable peuvent se comporter différemment face à la corrosion. Reprendre la liste des critères placée avant la question.

#### Solution

Le fond de l’auge subit le frottement de la vis et celui des sacs. Une dureté élevée aide à résister à l’usure. Il faut également tenir compte de la corrosion, de la masse de la structure et du prix de la matière.

- **Dureté.** Le domaine du DTS1 atteint plusieurs centaines d’unités Vickers (HV) selon la nuance.
- **Masse volumique.** Elle est voisine de $7\,800\ \mathrm{kg\cdot m^{-3}}$, du même ordre que celle des autres aciers et inférieure à celle du bronze.
- **Coût.** Sur le DTS2, le prix avoisine 5 €/kg. Il est supérieur à celui des aciers au carbone et inférieur à celui des superalliages à base de nickel.
- **Corrosion.** La résistance de l’inox à la corrosion est favorable au contact des déchets.

**L’acier inoxydable offre le compromis recherché.** Son surcoût par rapport à un acier au carbone se justifie par le critère de corrosion. À volume d’auge identique, sa masse reste comparable à celle d’une auge en acier au carbone.

> [!METHODE]
> La dureté est en abscisse dans le DTS1 et en ordonnée dans le DTS2. Les domaines couvrent des familles entières. La lecture donne des ordres de grandeur, sans fixer la nuance exacte à acheter.

### QA.4
> [!INDICATION]
> Identifier la grandeur et l’unité de chaque légende. Lire les maxima en haut des échelles et repérer à part la limite d’élasticité du matériau.

> [!INDICATION]
> Vérifier deux conditions indépendantes. Comparer chaque maximum au seuil qui lui correspond.

#### Solution

La contrainte équivalente de von Mises se compare à la limite d’élasticité $R_e$. Le déplacement se compare à la limite géométrique de 2 mm fixée par le cahier des charges.

La flèche sous la légende du DTS3 donne

$$\boxed{R_e=1{,}724\times10^8\ \mathrm{N\cdot m^{-2}}}$$

Les maxima affichés par la simulation se lisent en haut des échelles. La contrainte de von Mises atteint environ 20,83 MPa sur le DTS3, pour une limite de 172,4 MPa.

$$2{,}083\times10^7\ \mathrm{N\cdot m^{-2}}<1{,}724\times10^8\ \mathrm{N\cdot m^{-2}}$$

Le déplacement atteint environ 0,6568 mm sur le DTS4, pour une limite de 2 mm.

$$0{,}6568\ \mathrm{mm}<2\ \mathrm{mm}$$

Les flèches relient les zones entourées à des plages de valeurs sur les échelles. Les repères de 15,63 MPa et 0,4926 mm repris dans le corrigé officiel se situent dans ces plages.

**La résistance et la rigidité de l’auge sont suffisantes pour le chargement simulé. Sa forme peut être conservée.**

> [!PIEGE]
> Une pièce peut rester dans le domaine élastique tout en se déplaçant trop pour assurer sa fonction. C’est pourquoi il faut utiliser les deux résultats de simulation. L’allure déformée du dessin ne donne pas à elle seule le déplacement réel.

## Partie B — Le choix des motoréducteurs d’entraînement de la spirale est-il validé ?

Le choix du motoréducteur dépend de deux grandeurs de sortie, la vitesse de rotation et le couple. Pour les relier au mouvement des sacs, on suit deux calculs qui se rejoignent dans le DRS3. Le poids donne l’effort à vaincre et le pas de l’hélice donne l’avance par tour.

**Rappel de cours.** La masse s’obtient en multipliant la masse volumique par le volume. Le poids est une force verticale, exprimée en newtons. Sur un plan incliné, seule sa projection parallèle au déplacement s’oppose directement à la montée dans le modèle sans frottement.

### QB.1
> [!INDICATION]
> Relever sur le DTS7 le diamètre et la longueur du cylindre demandé. La cote de longueur se lit le long de l’auge.

> [!INDICATION]
> Passer du volume à la masse, puis de la masse au poids. Vérifier l’unité après chaque multiplication.

#### Solution

Le modèle impose un cylindre complet de diamètre $d$ de 0,60 m et de longueur $\ell$ de 8 m. Son volume est le produit de l’aire du disque de base par sa longueur.

$$V=\frac{\pi d^2}{4}\ell$$

$$V=\frac{\pi(0{,}60)^2}{4}\times8\ \mathrm{m^3}$$

$$V\simeq 2{,}262\ \mathrm{m^3}$$

Avec la masse volumique de $2\,000\ \mathrm{kg\cdot m^{-3}}$, on obtient la masse totale des sacs.

$$m=\rho V$$

$$m\simeq 4\,524\ \mathrm{kg}$$

L’accélération de la pesanteur vaut $9{,}81\ \mathrm{m\cdot s^{-2}}$. En conservant le volume non arrondi dans le calcul, le poids des déchets seuls est

$$P_{\text{déchets}}=\rho Vg$$

$$P_{\text{déchets}}=2\,000\times\frac{\pi(0{,}60)^2}{4}\times8\times9{,}81\ \mathrm{N}$$

$$\boxed{P_{\text{déchets}}\simeq 44\,380\ \mathrm{N}}$$

On trouve donc environ **44,4 kN**. Le corrigé fourni emploie ensuite une estimation de 45 kN. L’écart est d’environ 1,4 %.

> [!PIEGE]
> La coupe réelle de l’auge est en U. Le calcul demandé porte néanmoins sur le volume d’un cylindre entier. Les 0,50 m de la partie commune désignaient le diamètre d’un sac, les 0,60 m désignent ici celui du cylindre de charge.

### QB.2
> [!INDICATION]
> Sur le DTS7, tracer à partir du point d’application du poids un axe parallèle à la vis. Dans quel sens les déchets tendraient-ils à glisser si on les laissait libres ?

#### Solution

L’axe $x$ pointe vers le haut du convoyeur. Le poids est vertical vers le bas. Sa projection parallèle à la vis est donc orientée **vers le bas de la pente**, dans le sens opposé à $x$.

La force motrice devra compenser la valeur absolue de cette composante. Pour une inclinaison $\alpha$ de 30° par rapport à l’horizontale, cette valeur est

$$F_{\mathrm{axiale}}=P_{\text{déchets}}\sin\alpha$$

$$F_{\mathrm{axiale}}\simeq 44\,380\times0{,}5\ \mathrm{N}$$

$$\boxed{F_{\mathrm{axiale}}\simeq 22\,190\ \mathrm{N}}$$

Avec la valeur de référence de 45 000 N, on obtient **22 500 N**. À l’échelle du DTS7, la flèche de la composante axiale mesure donc environ 22 mm, soit la moitié de la longueur de la flèche du poids.

> [!METHODE]
> Pour choisir entre sinus et cosinus, faire tendre la pente vers zéro. Lorsque le convoyeur est horizontal, le poids ne s’oppose plus directement à l’avance. La projection axiale doit alors s’annuler.

### QB.3
> [!INDICATION]
> Le DTS9 indique deux régimes de rotation pour chaque ensemble. Repérer la pièce directement accouplée à la vis pour choisir le bon régime.

> [!INDICATION]
> Convertir les tours par minute en radians par seconde. Reporter le résultat sur l’axe horizontal du DRS2, puis contrôler la lecture à l’aide de l’avance par tour.

#### Solution

**Vitesse de rotation.** Le DTS5 désigne le modèle 1. Son moteur tourne à 1 450 tr/min, mais le réducteur entraîne la vis à 37 tr/min. Un tour représente $2\pi$ radians et une minute dure 60 secondes.

$$\omega=\frac{2\pi N}{60}$$

$$\omega=\frac{2\pi\times37}{60}\ \mathrm{rad\cdot s^{-1}}$$

$$\boxed{\omega\simeq 3{,}87\ \mathrm{rad\cdot s^{-1}}}$$

**Lecture du DRS2.** Placer 3,87 entre les graduations 3,5 et 4 de l’axe horizontal. Monter verticalement jusqu’à la droite, puis rejoindre horizontalement l’axe des vitesses. On lit une avance d’**environ 0,29 m/s**.

**Contrôle par le pas.** La vis fait avancer les sacs d’un pas $p$ par tour dans le modèle du DTS6. On convertit les 510 mm du pas en 0,510 m. Pour un radian, la valeur absolue du facteur de transformation vaut

$$\lvert\lambda\rvert=\frac{p}{2\pi}$$

$$\lvert\lambda\rvert=\frac{0{,}510}{2\pi}\ \mathrm{m\cdot rad^{-1}}$$

$$\lvert\lambda\rvert\simeq 0{,}08117\ \mathrm{m\cdot rad^{-1}}$$

Les facteurs $2\pi$ se simplifient lorsque l’on multiplie l’avance par radian par la vitesse angulaire.

$$v=\lvert\lambda\rvert\omega$$

$$v=\frac{pN}{60}$$

$$v=\frac{0{,}510\times37}{60}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v=0{,}3145\ \mathrm{m\cdot s^{-1}}}$$

La pente de la droite du DRS2 donne une avance inférieure d’environ 0,02 m/s à celle obtenue avec le pas du DTS9. On inscrit la valeur calculée, **environ 0,31 m/s**, dans la colonne A du DRS3. La vitesse d’avance désigne celle communiquée aux sacs par la vis, dont l’arbre reste fixe en position axiale.

> [!METHODE]
> Le pas donne des mètres par tour, tandis que le facteur de transformation donne des mètres par radian. Associer au premier des tours par seconde et au second des radians par seconde. Les deux calculs doivent aboutir à la même avance.

### QB.4
> [!INDICATION]
> Dans la ligne « Charges » du DTS6, chercher quelle composante de la force est associée au couple. Reprendre la valeur du facteur de transformation calculée en B.3.

#### Solution

En régime établi et en négligeant les frottements, la vis doit vaincre la composante du poids parallèle à l’auge. Pour le dimensionnement, on calcule la valeur absolue du couple.

$$C=\lvert\lambda\rvert F_{\mathrm{axiale}}$$

$$C\simeq\frac{0{,}510}{2\pi}\times22\,190\ \mathrm{N\cdot m}$$

$$C\simeq 1\,801\ \mathrm{N\cdot m}$$

On reporte donc **1 800 N·m** sur la ligne du couple dans la colonne A du DRS3. Avec la force approchée de 22 500 N et le facteur arrondi à 0,081 m par radian, on trouverait 1 822,5 N·m, soit encore **1,8 kN·m** à deux chiffres significatifs.

> [!METHODE]
> Vérifier l’ordre de grandeur par la puissance mécanique. Le produit du couple par la vitesse angulaire doit retrouver le produit de la force axiale par la vitesse d’avance dans ce modèle idéal. Ici, chacune des deux puissances est voisine de 7,0 kW.

### QB.5
> [!INDICATION]
> Pour la vitesse, rapprocher la valeur issue du pas et du régime de celle fournie par le constructeur. Pour le couple, identifier de quel côté de l’inégalité doit se trouver le besoin de la charge.

#### Solution

Les données déjà inscrites dans la colonne C du DRS3 correspondent au modèle 1 du DTS9. La vitesse calculée coïncide avec la vitesse annoncée une fois les arrondis pris en compte. Le couple à fournir à la charge doit rester inférieur au couple disponible en sortie.

```text
Grandeur            A. Étude  B  C. Constructeur  D. Conforme
─────────────────  ─────────  ─  ───────────────  ───────────
Vitesse d’avance    0,31 m/s  ≈       0,3145 m/s  Oui
Couple sur la vis  1 800 N·m  <        2 407 N·m  Oui
```

D’après le calcul et le DTS9, le modèle 1 est **adapté en vitesse et en couple**. Sa réserve de couple est voisine de 600 N·m. En revanche, l’écart relatif au minimum d’avance de la partie commune est faible.

$$r_v=\frac{v_1-v_{\min}}{v_{\min}}$$

$$r_v=\frac{0{,}3145-0{,}30}{0{,}30}$$

$$\boxed{r_v\simeq 4{,}8\,\%}$$

L’ensemble est donc **dimensionné au plus juste en vitesse**. Le modèle 2 fournirait également un couple supérieur au besoin idéal avec 1 956 N·m, mais son avance de 0,2295 m/s serait insuffisante.

> [!PIEGE]
> Le signe de la ligne « vitesse » du DRS3 compare deux estimations de l’avance du même ensemble. La comparaison au seuil de cadence de 0,30 m/s répond à une autre question. Ces deux contrôles sont complémentaires.

### QB.6
> [!INDICATION]
> Reprendre les contacts décrits au début de la partie A. Distinguer ensuite ce que doit faire le moteur pour entretenir la rotation et pour la lancer.

#### Solution

Le calcul idéal ne prend en compte que l’effet de la pesanteur sur les sacs. Plusieurs phénomènes modifient le fonctionnement réel.

- **La vis frotte contre le fond de l’auge.** Le moteur doit fournir un couple supplémentaire pour vaincre ce frottement.
- **Les sacs glissent dans l’auge et contre les spires.** Les frottements s’opposent au déplacement et le glissement peut réduire l’avance effective par tour.
- **La vis possède une inertie de rotation.** Au démarrage, il faut accélérer la spirale et mettre les sacs en mouvement. Le couple demandé peut alors dépasser celui du régime établi.

Ces effets peuvent expliquer **la réserve de couple du modèle 1**. Leur quantification demanderait des données de frottement et de démarrage supplémentaires.

## Bilan

Quatre vérifications permettent de retrouver les principaux résultats de l’étude.

- **Conserver le périmètre du bilan.** Les 197 600 t concernent un an de collecte. Les 2 800 000 équivalents-jours économisés concernent 50 ans et un indicateur précis. Pour la toiture, l’économie de 3,89 t de CO₂ concerne une année de production.
- **Passer du signal à l’action.** Repérer les huit bits utiles parmi les onze, les remettre dans l’ordre des poids puis décoder la donnée pour la chaîne concernée. Le sac bleu est protégé d’un mauvais aiguillage par la fermeture de la trappe orange.
- **Relier chaque contrainte à son seuil.** La limite d’élasticité contrôle la résistance de l’auge, la limite de 2 mm contrôle sa rigidité. La structure vérifie les deux conditions.
- **Distinguer rotation, avance et effort.** Le pas relie les 37 tours par minute à l’avance de 0,3145 m/s. La projection du poids puis le même facteur de transformation donnent un couple de 1,8 kN·m. Sur un autre convoyeur, la même démarche permet de vérifier séparément le respect de la cadence et la capacité d’entraînement.
