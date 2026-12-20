# DNB Professionnelle — Sciences 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/98144b18e0ba16af27fe76caf8701e5224f4ce06#diff-e4909fc019f107c9b27fecf67e34e4d58182ff657d9543d8d0b0c87b59147e9e) |

## Présentation du sujet

L’épreuve dure **1 h** et vaut **50 points**. La calculatrice est autorisée. Les deux disciplines se traitent sur la même copie, avec une numérotation qui reprend à Q1 en technologie.

- **Physique-chimie, 30 minutes et 25 points.** Les questions 1 à 4 demandent de mesurer un pH et d’interpréter des tests de reconnaissance d’ions. Les questions 5 à 7 permettent de vérifier si les appareils d’un atelier peuvent fonctionner ensemble.
- **Technologie, 30 minutes et 25 points.** On lit un graphique sur l’assistance au pédalage, puis on classe six composants du vélo avant de compléter un programme.

La lecture du pH et le tableau A sont rapides à traiter. Prévoir plus de temps pour justifier l’identification du flacon et lire le graphique. Réserver quelques minutes à la vérification des unités et des documents réponses des **pages 6 et 7**, à rendre avec la copie.

## Physique-chimie

Comment retrouver le contenu d’un flacon dont l’étiquette est illisible ? Le pH et les tests d’ions donnent des renseignements complémentaires.

### Q1

> [!INDICATION]
> Penser à un indicateur coloré. Comment passer d’une couleur à une valeur numérique ?

> [!INDICATION]
> Décrire le trajet d’une goutte depuis le prélèvement jusqu’au support de mesure.

#### Solution

Le matériel comprend du **papier pH et son nuancier**, une coupelle propre et sèche, un bécher propre et une pipette munie d’une poire.

1. Je verse une petite quantité de solution dans le bécher. Je place une bandelette de papier pH dans la coupelle.
2. À l’aide de la pipette, je prélève un peu de solution dans le bécher et j’en dépose une goutte sur le papier.
3. J’attends le temps indiqué sur la boîte. Je compare la zone colorée au nuancier fourni avec le papier.
4. Je relève le nombre inscrit en face de la teinte la plus proche. Il donne **une valeur approchée du pH, sans unité**.

> [!METHODE]
> Pour éviter de contaminer le flacon, déposer une goutte sur le papier à l’aide de la pipette. Ne jamais reverser le contenu du bécher dans le flacon.

### Q2

> [!INDICATION]
> En cas de projection, quelles parties du corps faut-il protéger ? Reprendre ensuite les gestes de la question 1, du prélèvement au rangement.

#### Solution

Au laboratoire, je tiens compte du risque de projection de produits corrosifs.

- **Avant la mesure**, je mets une blouse fermée, des lunettes de protection et des gants adaptés. J’attache mes cheveux s’ils sont longs.
- **Pendant la mesure**, je manipule de petites quantités pour limiter les projections. J’utilise la poire de la pipette et je n’aspire jamais à la bouche. Je ne goûte pas les produits, je ne les sens pas directement et je ne les mélange pas.
- **Après la mesure**, je dépose les déchets dans les récipients indiqués, je retire mes gants et je me lave les mains.

### Q3

> [!INDICATION]
> Relever le pH sur la ligne « Flacon A » du document 3. Le situer sur l’échelle du document 2.

#### Solution

**Rappel de cours.** Sur l’échelle du document 2, une solution est acide si son pH est inférieur à 7, neutre s’il vaut 7 et basique s’il est supérieur à 7.

Pour le flacon A, on lit un pH de **6** dans le document 3. Comme 6 est inférieur à 7, **la solution A est légèrement acide**.

> [!PIEGE]
> Les solutions A et B sont toutes deux acides. Le seul caractère acide ne permet donc pas de reconnaître l’acide chlorhydrique.

### Q4

> [!INDICATION]
> Pour chaque solide apparu dans les tests de la ligne A, relever sa couleur et le réactif utilisé.

> [!INDICATION]
> Identifier les ions grâce au document 1, puis chercher le produit qui les contient tous les deux, page 2.

#### Solution

**Rappel de cours.** Un précipité est un solide qui apparaît dans une solution au cours d’une réaction. Dans le document 3, la lettre « x » indique qu’aucun solide ne s’est formé.

| Réactif ajouté à la solution A | Observation (document 3) | Interprétation (document 1) |
|---|---|---|
| Nitrate d’argent | Aucun solide | Le test ne révèle pas d’ions chlorure. |
| Hydroxyde de sodium | Précipité bleu | Présence d’ions cuivre(II) $\mathrm{Cu}^{2+}$ |
| Chlorure de baryum | Précipité blanc | Présence d’ions sulfate $\mathrm{SO}_{4}^{2-}$ |

Les deux tests positifs révèlent les ions du sulfate de cuivre. Parmi les trois produits proposés, seule la bouillie bordelaise en contient. **Le flacon A contient donc de la bouillie bordelaise.**

> [!PIEGE]
> Un précipité blanc révèle les ions chlorure avec le nitrate d’argent et les ions sulfate avec le chlorure de baryum. La couleur seule ne suffit pas.

### Q5

> [!INDICATION]
> Lister les trois types d’appareils et leur nombre. Repérer le mot « chacune » dans la phrase sur les lampes.

#### Solution

**Rappel de cours.** Les puissances des appareils en fonctionnement s’additionnent. Pour des appareils identiques, on multiplie la puissance d’un appareil par leur nombre.

$$P = 2P_{\text{radiateur}} + P_{\text{fer}} + 3P_{\text{lampe}}$$

$$P = (2 \times 2\,000 + 130 + 3 \times 10)\,\mathrm{W}$$

$$P = (4\,000 + 130 + 30)\,\mathrm{W}$$

$$\boxed{P = 4\,160\,\mathrm{W}}$$

> [!METHODE]
> Les deux radiateurs représentent déjà 4 000 W. Une réponse proche de 2 000 W invite à les recompter.

### Q6

> [!INDICATION]
> Quelle puissance faut-il utiliser dans la formule pour tenir compte des six appareils ?

#### Solution

La puissance totale $P$ est exprimée en watts et la tension du secteur $U$ en volts. La relation du sujet donne l’intensité $I$ en ampères.

$$I = \frac{P}{U}$$

On utilise la puissance de 4 160 W calculée en Q5 et la tension de 230 V.

$$I = \frac{4\,160}{230}\,\mathrm{A}$$

$$I \approx 18{,}1\,\mathrm{A}$$

En arrondissant à l’ampère près, on trouve **environ 18 A**, comme annoncé.

### Q7

> [!INDICATION]
> Identifier la grandeur surveillée par le disjoncteur. Parmi les résultats précédents, lequel possède la même unité que son calibre ?

#### Solution

Le disjoncteur coupe le courant si son intensité dépasse le seuil indiqué dans le sujet. On compare donc l’intensité calculée pour les six appareils au calibre de 20 A.

$$18{,}1\,\mathrm{A} < 20\,\mathrm{A}$$

**Oui, le disjoncteur permet le fonctionnement simultané des six appareils.** Dans les conditions étudiées, leur utilisation ne provoque pas de surcharge.

> [!METHODE]
> Pour vérifier, multiplier 230 V par 20 A. La puissance correspondant au calibre du disjoncteur est de 4 600 W, au-dessus des 4 160 W demandés.

## Technologie — Vélo à assistance électrique

Sur un vélo à assistance électrique (VAE), comment l’aide du moteur évolue-t-elle au cours d’un trajet ? On étudie le graphique, les composants, puis la commande du moteur.

### Q1

> [!INDICATION]
> Repérer dans la légende de la figure 1 le motif qui représente l’assistance. Comparer la hauteur de cette partie d’une barre à l’autre.

> [!INDICATION]
> Repérer, en haut de la figure, la situation « Sur le plat à pleine vitesse ». À quelle vitesse le motif disparaît-il ?

#### Solution

Sur la figure 1, la partie grise représente l’effort musculaire du cycliste et la partie quadrillée représente l’assistance du moteur. La zone quadrillée est la plus haute **en montée, vers 10 km/h**. Elle disparaît **sur le plat à pleine vitesse, dès 25 km/h**. L’assistance est alors nulle.

Au démarrage, il faut accélérer le vélo. En montée, la pesanteur tend à le faire redescendre. Le moteur utilise l’énergie électrique de la batterie pour soulager le cycliste. Le calculateur ajuste l’aide selon la vitesse et le couple de pédalage, qui traduit l’effort de rotation exercé sur le pédalier.

Jusqu’à environ 15 km/h, le moteur fournit la moitié du couple représenté. Or la barre est plus haute en montée qu’au démarrage. **La moitié d’un couple plus élevé représente une aide plus grande.** Entre 15 et 25 km/h, l’aide décroît progressivement. Dès 25 km/h, la directive européenne impose la coupure, pour que le VAE reste un vélo et non un cyclomoteur. Seule l’énergie musculaire assure alors la propulsion.

> [!PIEGE]
> Les dernières barres sont très hautes, mais entièrement grises. Leur hauteur traduit alors le seul effort du cycliste.

### Q2

> [!INDICATION]
> Souligner le verbe de chaque ligne du tableau A. Pour les deux lignes qui commencent par « mesurer », repérer aussi la grandeur mesurée.

#### Solution

**Document réponse n° 1 — Tableau A**

| Fonction | Composant associé et repère de la figure 2 |
|---|---|
| Renseigner le cycliste | **5** — Console de visualisation avec calculateur intégré |
| Transmettre de la puissance à la roue arrière | **6** — Chaîne de transmission |
| Mesurer la vitesse du vélo | **4** — Capteur de vitesse |
| Mesurer le couple de pédalage | **3** — Capteur de couple |
| Convertir l’énergie électrique en énergie mécanique | **2** — Moteur électrique |
| Stocker l’énergie | **1** — Batterie |

Sur la figure 2, le moteur au centre de la roue arrière **convertit** l’énergie électrique en mouvement de rotation. La chaîne qui relie le pédalier à cette roue **transmet** la puissance mécanique du cycliste.

### Q3

> [!INDICATION]
> Reprendre les verbes du tableau A. Lesquels décrivent le travail sur les données et lesquels concernent la propulsion ?

#### Solution

**Rappel de cours.** La chaîne d’information sert à acquérir, traiter et communiquer des informations. La chaîne d’énergie regroupe ici les composants qui stockent l’énergie, la convertissent ou transmettent la puissance mécanique.

**Document réponse n° 1 — Tableau B**

| Composant | Chaîne d’information | Chaîne d’énergie |
|---|:---:|:---:|
| Batterie | | X |
| Moteur électrique | | X |
| Capteur de couple | X | |
| Capteur de vitesse | X | |
| Console de visualisation et calculateur | X | |
| Chaîne de transmission | | X |

Les deux capteurs fournissent les mesures au calculateur, qui commande l’assistance. La console communique les informations au cycliste.

> [!PIEGE]
> La console consomme de l’électricité. C’est sa fonction d’affichage qui détermine son classement.

### Q4

> [!INDICATION]
> Comparer le losange de la figure 3 au bloc vert de la figure 4. Quel élément manque dans le test ?

> [!INDICATION]
> Suivre séparément les flèches « oui » et « non ». À quelle branche du programme correspond chacune d’elles ?

#### Solution

**Rappel de cours.** Dans une instruction « si… alors… sinon… », le programme exécute la branche « alors » si la condition est vraie et la branche « sinon » si elle est fausse.

À réception de la demande d’assistance, le calculateur teste la vitesse $v$ du vélo.

$$v < 25\,\mathrm{km/h}$$

Le signe « inférieur à » est déjà présent dans la figure 4. Seul le nombre manque dans le bloc vert.

**Document réponse n° 2 — Figure 4**

| Cadre | Contenu à inscrire | Justification |
|---|---|---|
| A | **25** | Le seuil de la figure 3 est 25 km/h. |
| B | **Mise en marche de l’assistance** | La branche « oui » correspond à « alors ». |
| C | **Arrêt de l’assistance** | La branche « non » correspond à « sinon ». |

> [!METHODE]
> À 24 km/h, le test est vrai et le programme exécute B. À **25 km/h exactement**, le test est faux et le programme exécute C, comme à 26 km/h. Le vélo peut continuer à rouler sans assistance.

## Bilan

- **Reconnaître un ion.** Toujours associer le réactif à la couleur du précipité. Les deux tests positifs du flacon A permettent d’identifier la bouillie bordelaise.
- **Comparer des grandeurs.** Additionner les puissances en watts, puis calculer l’intensité pour comparer les 18,1 A demandés aux 20 A du disjoncteur.
- **Vérifier une condition.** Essayer une valeur de chaque côté du seuil et la valeur exacte du seuil. Ici, le graphique et le programme confirment que l’assistance s’arrête dès 25 km/h.
