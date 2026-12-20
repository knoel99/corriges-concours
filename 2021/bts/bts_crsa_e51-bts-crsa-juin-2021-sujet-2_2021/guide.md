# BTS CRSA — e51 bts crsa juin — 2021 sujet 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5558b5e3f667e968bd555761ed116f595c2454db#diff-aa1a80a890168c961ee0bed6cb878296fb78520cb747846ed8edb81e9686ab66) |

## Présentation du sujet

L'épreuve E51 « Conception détaillée d'une chaîne fonctionnelle » dure quatre heures, coefficient 3. Le sujet 2 de la session 2021 étudie le conditionnement des savons de la savonnerie des Iscles. Les caisses avancent sur un convoyeur à rouleaux. Un robot collaboratif UR5e les ouvre, transfère des rangées de savons et remet leurs couvercles. Un dépileur fournit les petites boîtes qui reçoivent les échantillons de contrôle.

Les Q1 à Q5 dimensionnent le préhenseur par le calcul d'efforts et la lecture d'un catalogue. Les Q6 à Q8 vérifient la vitesse et la charge admissible du convoyeur. Les Q9 à Q14 combinent statique, frottement, choix d'un vérin et dessin d'un tiroir. Les Q15 à Q18 traitent le débit d'aspiration, la répartition des ventouses et le schéma pneumatique. Les calculs de masse, de vitesse et d'effort peuvent être menés rapidement. Garder du temps pour reporter les deux solutions graphiques sur les documents réponses des pages 25 et 26, à rendre avec la copie.

## Partie 1 — Étude du préhenseur à ventouses

La masse volumique relie masse et volume. Une fois la masse connue, l'effort de prise dépend aussi de la direction de l'accélération par rapport au plan de contact. Une ventouse à plat porte normalement le poids, tandis que l'effort de déplacement latéral est transmis par frottement.

### Q1

> [!INDICATION]
> Assimiler les savons à des pavés et placer leurs dimensions dans la même unité que la masse volumique avant de comparer les masses.

#### Solution

Le volume d'un savon de longueur $L$, largeur $l$ et hauteur $h$ vaut $Llh$. Sa masse s'en déduit par

$$m=\rho Llh$$

Un millimètre cube vaut $10^{-9}\,\mathrm{m^3}$. En partant des dimensions du cahier des charges,

$$V_A=63\,500\,\mathrm{mm^3}$$

$$V_B=39\,440\,\mathrm{mm^3}$$

À $960\,\mathrm{kg/m^3}$, les masses sont

$$\boxed{m_A=60{,}96\,\mathrm{g}}$$

$$\boxed{m_B\simeq37{,}86\,\mathrm{g}}$$

**Le savon A dimensionne la prise unitaire**, car il est plus lourd. La masse de $70\,\mathrm{g}$ donnée après la Q1 devient la donnée de calcul pour les questions suivantes sur la prise d'un savon.

> [!PIEGE]
> Le facteur de conversion agit sur chacune des trois longueurs. Avec des dimensions en millimètres, convertir le volume en mètres cubes avant de multiplier par la masse volumique en kilogrammes par mètre cube.

### Q2

> [!INDICATION]
> Relire la durée de la première rampe et prendre la pente du graphe de vitesse. Repérer la ligne du tableau de sécurité à laquelle le sujet fait référence.

#### Solution

L'accélération est la dérivée de la vitesse. La première rampe est rectiligne et part de l'arrêt. Sa pente vaut

$$a_1=\frac{V_{\max}}{0{,}4\,\mathrm{s}}$$

Le document ressources 1 contient, dans le tableau des fonctions de sécurité, une ligne « Limite de vitesse » à $50\,\mathrm{mm/s}$. C'est la vitesse que le fournisseur impose au robot, et l'énoncé la désigne comme vitesse limite de calcul. On obtient

$$\boxed{a_1=125\,\mathrm{mm/s^2}}$$

Le sujet impose ensuite $130\,\mathrm{mm/s^2}$, valeur légèrement supérieure à ce résultat. La colonne des valeurs porte l'en-tête « Tolérance », mais ces $50\,\mathrm{mm/s}$ sont bien la limite de vitesse. La vitesse nominale du TCP ($1\,\mathrm{m/s}$) n'est pas celle retenue, car l'énoncé impose la limite de la fonction de sécurité.

> [!METHODE]
> Sur un graphe de vitesse, la pente fournit l'accélération et l'aire fournit le déplacement. La Q6 fera intervenir l'autre lecture du même type de graphe.

### Q3

> [!INDICATION]
> Suivre l'orientation de la surface aspirante pendant les trois déplacements, puis associer séparément les phases verticales et la phase latérale aux cases de la ressource 2.

> [!INDICATION]
> Compter les ventouses qui participent à la tenue d'un seul savon. Employer l'accélération de calcul fixée après la Q2 et convertir ses unités.

#### Solution

La face aspirante reste horizontale. En montée et en descente, l'effort maximal sur la ventouse est atteint quand l'accélération est vers le haut, notamment au démarrage de la montée ou au freinage de la descente. C'est le **cas 1**. Pendant la translation horizontale, le contact doit aussi transmettre un effort tangentiel. C'est le **cas 2**. Le cas 3 de la ressource 2 concerne une ventouse dont la face est verticale.

Avec $m=0{,}070\,\mathrm{kg}$, $g=9{,}81\,\mathrm{m/s^2}$ et $a=0{,}130\,\mathrm{m/s^2}$, on applique les relations de la ressource 2. Le coefficient de frottement vaut $0{,}3$ et le facteur de sécurité vaut 2.

$$F_{\mathrm{TH},1}=m(g+a)S$$

$$\boxed{F_{\mathrm{TH},1}\simeq1{,}392\,\mathrm{N}}$$

$$F_{\mathrm{TH},2}=m\left(g+\frac{a}{\mu}\right)S$$

$$\boxed{F_{\mathrm{TH},2}\simeq1{,}434\,\mathrm{N}}$$

Dans ces conditions, l'effort tangentiel du cas 2 conduit au besoin le plus élevé. La force d'aspiration requise par ventouse vaut

$$F_{\mathrm S}=\frac{F_{\mathrm{TH},2}}{n}$$

Chaque savon est tenu individuellement. Avec une ventouse par savon, **il faut environ $1{,}43\,\mathrm{N}$ par ventouse**.

> [!PIEGE]
> Le nombre $n$ se rapporte au produit dont on a entré la masse dans le calcul. Il vaut un pour le savon individuel et sept pour le couvercle entier en Q5.

### Q4

> [!INDICATION]
> Repérer la colonne de la ressource 3 qui donne l'effort utilisable en aspiration. Encadrer le besoin de la Q3 entre deux diamètres de la gamme.

#### Solution

Le critère est une force d'aspiration de catalogue au moins égale à $1{,}434\,\mathrm{N}$. La FSGA de diamètre 14 mm fournit $1{,}20\,\mathrm{N}$ et reste sous le seuil. Celle de 16 mm fournit $2{,}30\,\mathrm{N}$ et le dépasse.

**On choisit le diamètre de 16 mm, modèle FSGA 16.**

> [!PIEGE]
> La ressource 3 donne aussi une force de rupture. Le choix se fait avec la force d'aspiration en fonctionnement, qui est plus faible.

### Q5

> [!INDICATION]
> Relever la masse du grand couvercle page 7. Reprendre les deux cas de charge du savon avec cette masse et compter les ventouses en contact avec le couvercle.

#### Solution

La fiche de propriétés de masse du grand couvercle donne $624{,}61\,\mathrm{g}$. Le couvercle est pris à plat, avec le même profil de déplacement que les savons. On utilise encore le facteur de sécurité de 2, le coefficient de frottement de $0{,}3$ et l'accélération de $0{,}130\,\mathrm{m/s^2}$.

Pour une masse $m_C$ de couvercle, les deux relations sont

$$F_{\mathrm{TH},1}=m_C(g+a)S$$

$$F_{\mathrm{TH},2}=m_C\left(g+\frac{a}{\mu}\right)S$$

L'effort théorique du cas vertical vaut $12{,}42\,\mathrm{N}$. Celui de la translation horizontale vaut $12{,}80\,\mathrm{N}$ et sert de seuil. Avec sept ventouses de $2{,}30\,\mathrm{N}$ chacune,

$$F_{\mathrm{disponible}}=7F_{\mathrm{ventouse}}$$

$$F_{\mathrm{disponible}}=16{,}1\,\mathrm{N}$$

**Le préhenseur convient.** Le besoin ramené à une ventouse est d'environ $1{,}83\,\mathrm{N}$ sous l'hypothèse de répartition de la ressource 2. La capacité par ventouse est supérieure à ce besoin.

## Partie 2 — Étude du convoyeur de caisses

Dans un convoyeur à accumulation sans pression, les quatre zones ont des commandes individuelles. Une caisse avance vers la zone aval lorsqu'elle est libérée. Le profil de transfert impose une vitesse de palier, et la masse répartie sur la longueur de la caisse détermine le cas de charge.

### Q6

> [!INDICATION]
> Identifier la distance entre deux positions d'arrêt homologues des caisses sur le convoyeur.

> [!INDICATION]
> Décomposer le graphe de vitesse en deux triangles et un rectangle. Retrancher les deux durées de rampe pour obtenir la durée du palier.

#### Solution

Une caisse parcourt la longueur d'une zone, $ZL=540\,\mathrm{mm}$, en $T=3\,\mathrm{s}$. Avec $t_a=t_d=0{,}5\,\mathrm{s}$, elle reste deux secondes au palier de vitesse. La distance est la somme des trois aires sous la courbe.

$$ZL=\frac{V_ct_a}{2}+V_c(T-t_a-t_d)+\frac{V_ct_d}{2}$$

Les deux demi-rampes et le palier totalisent une durée équivalente de $2{,}5\,\mathrm{s}$ à la vitesse maximale.

$$V_c=\frac{ZL}{T-\frac{t_a+t_d}{2}}$$

$$\boxed{V_c=0{,}216\,\mathrm{m/s}}$$

La ligne correspondant à la charge la plus élevée dans la ressource 4 donne une plage de $0{,}1$ à $0{,}8\,\mathrm{m/s}$. **La vitesse de palier calculée est disponible sur le convoyeur Interroll.**

> [!PIEGE]
> Diviser la longueur de zone par la durée totale donnerait la vitesse moyenne du transfert. Le réglage du variateur demandé porte sur le palier.

### Q7

> [!INDICATION]
> Sur le schéma de principe page 3, repérer la dimension extérieure d'une caisse orientée selon le mouvement.

#### Solution

Le schéma place la grande dimension $L$ de la caisse dans le sens du convoyage. La masse linéaire est le rapport de la masse pleine à cette dimension.

$$\lambda=\frac{m}{L}$$

| Type | Masse pleine | Longueur extérieure |
|---|---:|---:|
| A | 13,4 kg | 0,500 m |
| B | 10,7 kg | 0,390 m |

$$\boxed{\lambda_A=26{,}8\,\mathrm{kg/m}}$$

$$\boxed{\lambda_B\simeq27{,}4\,\mathrm{kg/m}}$$

> [!METHODE]
> La longueur de la zone sert pour le déplacement de Q6. La longueur extérieure de la caisse sert pour la répartition de sa masse en Q7.

### Q8

> [!INDICATION]
> Comparer le plus grand des deux résultats de Q7 à la ligne du catalogue qui s'exprime dans la même unité.

#### Solution

La caisse B, plus courte, a la plus grande masse par mètre. La capacité maximale indiquée pour le convoyeur est de $50\,\mathrm{kg/m}$.

$$27{,}4\,\mathrm{kg/m}<50\,\mathrm{kg/m}$$

**La capacité est suffisante dans le cas le plus défavorable**, donc pour les deux formats.

## Partie 3 — Étude du dépileur de boîtes échantillons

Le tiroir doit vaincre deux frottements pour extraire la boîte inférieure. Une fois le diamètre minimal du vérin obtenu par le rapport force-pression, le choix du composant dépend aussi de sa course et de son encombrement. Le tiroir doit continuer à soutenir la pile pendant l'extraction.

### Q9

> [!INDICATION]
> Identifier le couple de matériaux à chaque contact. Chercher d'abord le module de l'effort de frottement, puis donner son signe à partir du mouvement imminent.

#### Solution

À la limite du glissement, le module de la composante tangentielle vaut le produit du coefficient de frottement et du module de la composante normale.

$$|X|=\mu|Y|$$

En A, le bâti agit vers le haut avec une normale de $20\,\mathrm{N}$ et le coefficient bois–acier vaut $0{,}2$. En B, la pile appuie vers le bas avec une normale de même module et le coefficient bois–bois vaut $0{,}3$. Les deux contacts s'opposent à la sortie de la boîte vers $+x$.

$$X_A=-\mu_A|Y_A|$$

$$\boxed{X_A=-4\,\mathrm{N}}$$

$$X_B=-\mu_B|Y_B|$$

$$\boxed{X_B=-6\,\mathrm{N}}$$

> [!PIEGE]
> Le signe de la normale décrit le côté par lequel le contact pousse. Le signe du frottement se détermine séparément, d'après le glissement relatif au contact.

### Q10

> [!INDICATION]
> Isoler la boîte du bas. Projeter le bilan des forces sur l'axe selon lequel le tiroir pousse.

#### Solution

À la limite du glissement, l'équilibre des forces de la boîte (3) peut être écrit. Les réactions normales se compensent selon $y$ avec le poids propre de la boîte négligé. Selon $x$,

$$F_{2\to3}+X_A+X_B=0$$

$$F_{2\to3}=-(X_A+X_B)$$

$$\boxed{F_{2\to3}=10\,\mathrm{N}}$$

Ce résultat est l'effort seuil du modèle de frottement. La donnée de dimensionnement de la Q11 est $20\,\mathrm{N}$ après prise en compte du coefficient de sécurité.

### Q11

> [!INDICATION]
> Identifier la chambre alimentée à l'avance du tiroir, puis calculer l'aire de piston qui donne l'effort demandé sous la pression disponible.

#### Solution

Pour la sortie de tige, la pression agit sur la section pleine du piston côté fond. En négligeant les pertes et la contre-pression, le modèle s'écrit

$$F=p\frac{\pi D^2}{4}$$

On peut convertir directement les 6 bars en $0{,}6\,\mathrm{N/mm^2}$. Avec une force minimale de $20\,\mathrm{N}$,

$$D_{\min}=\sqrt{\frac{4F}{\pi p}}$$

$$\boxed{D_{\min}\simeq6{,}51\,\mathrm{mm}}$$

Le diamètre issu du calcul est un seuil. La Q13 impose en plus une vérification de la course disponible au catalogue.

> [!METHODE]
> Pour un piston à tige simple, la section côté tige est annulaire et donne un effort différent en rentrée. Identifier le sens de travail avant de calculer l'aire.

### Q12

> [!INDICATION]
> Dans la vue de côté de la ressource 5, repérer la position rentrée de la platine et la face que le tiroir touche quand la boîte est dépilée.

> [!INDICATION]
> Relever aussi la hauteur du segment d'appui à partir de la surface de pose. Appliquer l'échelle aux longueurs mesurées sur la page à sa taille native.

#### Solution

Le repère « surface d'appui du vérin en position rentré » fixe le point de départ du montage. La face droite de la boîte dépilée fixe la position de la face du tiroir en fin de poussée. On relève l'écart entre ces plans dans la direction du déplacement. Pour la hauteur, on mesure verticalement depuis le dessus du socle jusqu'au sommet du segment d'appui.

La lecture sur le PDF à sa taille native donne environ $15{,}5\,\mathrm{mm}$ horizontalement et $5{,}9\,\mathrm{mm}$ verticalement. À l'échelle $1:8$, chaque millimètre de dessin représente huit millimètres réels.

$$c_{\min}=8\ell_{\mathrm{course}}$$

$$\boxed{c_{\min}\simeq124\,\mathrm{mm}}$$

$$H_{\max}=8\ell_{\mathrm{hauteur}}$$

$$\boxed{H_{\max}\simeq47\,\mathrm{mm}}$$

Ce sont les estimations issues de la ressource 5, pour le déplacement direct de la face de poussée. Le dessin du document réponses 1, mesuré avec sa propre échelle, donne environ 94 mm et 35 mm. Cette divergence limite la précision du choix de composant.

> [!PIEGE]
> Une règle posée sur l'écran ou sur une impression ajustée à la page mesure un dessin redimensionné. Ramener d'abord la lecture à la taille native et conserver une marge d'incertitude près d'un seuil du catalogue.

### Q13

> [!INDICATION]
> Dans le tableau des DFM à paliers lisses, filtrer les couples diamètre–course en utilisant les Q11 et Q12, puis chercher la cote verticale du premier modèle restant.

> [!INDICATION]
> Décomposer la référence en type, diamètre, course, amortissement, détection et guidage.

#### Solution

Les gammes de la ressource 6 sont à double effet. En guidage à paliers lisses, les diamètres 6 et 10 mm offrent au plus 20 mm de course. Les diamètres 12, 16, 20 et 25 mm offrent au plus 100 mm. La course de 125 mm est proposée à partir du diamètre de 32 mm. Ce diamètre satisfait aussi le seuil d'effort de la Q11.

| Élément demandé | Code retenu |
|---|---|
| Vérin guidé à double effet | `DFM` |
| Diamètre compatible avec la course | `32` |
| Première course normalisée suffisante pour la lecture de la ressource 5 | `125` |
| Amortissement élastique des deux côtés | `P` |
| Détection par capteurs de proximité | `A` |
| Guidage à paliers lisses | `GF` |

**La désignation candidate est `DFM-32-125-P-A-GF`.** Pour valider le choix, comparer la hauteur globale du vérin dans son orientation de montage à la hauteur dégagée au pied du magasin. Les ressources 7 et 8 fournissent des plans pour les diamètres 6, 10, 12 et 16 mm. La vérification de la hauteur du diamètre 32 mm reste ouverte avec ces extraits.

Le dessin du document réponses 1, à l'échelle 1:5, donnerait environ 94 mm de course et 35 mm de hauteur, et pourrait conduire à une autre désignation, `DFM-12-100-P-A-GF` (cote `H1` de 28 mm, à comparer à la hauteur ainsi lue). Cette lecture ne porte pas sur la ressource 5 que la question désigne : elle n'est pas retenue ici.

### Q14

> [!INDICATION]
> Regarder le magasin en coupe. Que doit faire la surface située juste derrière la face qui pousse la boîte ?

> [!INDICATION]
> Vérifier les deux fins de course. À l'une, la pile doit encore être portée. À l'autre, toute l'ouverture doit être libre.

#### Solution

**Proposition à reporter sur le document réponses 1.** Dessiner un tiroir en forme de palette solidaire de la platine mobile. Sur la vue de côté, tracer sa face avant à droite de la boîte inférieure quand le vérin est rentré. Cette face doit prendre appui sur une surface large de la boîte, à une hauteur qui permet de la pousser sans accrocher le couvercle suivant. La prolonger par un plateau lisse, à arêtes arrondies et juste sous la face inférieure de la deuxième boîte.

Sur la vue de dessus, inscrire le plateau entre les guides du magasin avec un jeu latéral. Choisir un plateau assez large pour que la pile reste stable lorsqu'elle repose dessus. La longueur utile doit encore couvrir l'appui nécessaire lorsque la première boîte a atteint la position dépilée. Placer les fixations à la platine hors des surfaces de frottement ou les noyer.

| Étape | Action du tiroir | Appui de la boîte suivante |
|---|---|---|
| Départ, vérin rentré | Le tiroir libère le passage vertical. | La boîte est portée par celle du bas. |
| Sortie vers la gauche du dessin | La face avant pousse la boîte du bas. Le plateau entre sous la pile au fur et à mesure. | Le plateau remplace la boîte éjectée. |
| Rentrée du tiroir | Le plateau se retire de sous la pile, qui reste retenue latéralement par le magasin, et dégage l'ouverture. | La boîte descend par gravité jusqu'au plan de pose. |

> [!METHODE]
> Pour vérifier un tiroir de dépilage, suivre l'appui de la pile pendant tout le mouvement. Un contrôle limité aux deux positions extrêmes peut laisser un instant où la boîte suivante bascule dans le passage.

## Partie 4 — Étude du réseau pneumatique

Un éjecteur Venturi reçoit de l'air comprimé et fournit une dépression à son orifice de vide. Les ventouses raccordées à cet orifice forment un groupe. Le vérin double effet utilise pour sa part deux lignes de travail, chacune alternativement alimentée et mise à l'échappement par un distributeur 5/2.

### Q15

> [!INDICATION]
> Lire la capacité d'aspiration maximale de chaque éjecteur. Chercher le plus grand nombre entier de ventouses dont la somme des débits respecte cette capacité.

#### Solution

Avec $Q_{\mathrm{ventouse}}=8{,}3\,\mathrm{L/min}$, l'éjecteur doit satisfaire

$$nQ_{\mathrm{ventouse}}\leq Q_{\mathrm{asp,max}}$$

$$n_{\max}=\left\lfloor\frac{Q_{\mathrm{asp,max}}}{Q_{\mathrm{ventouse}}}\right\rfloor$$

| Éjecteur | Capacité maximale selon la ressource 9 | Vérification du nombre suivant | Nombre maximal |
|---|---:|---|---:|
| SCPS-07 | 16 L/min | Deux ventouses exigent 16,6 L/min. | **1** |
| SCPS-10 | 36 L/min | Cinq ventouses exigent 41,5 L/min. | **4** |

> [!PIEGE]
> La consommation d'air comprimé correspond à l'entrée de l'éjecteur. Pour cette question, on dimensionne son débit à l'orifice d'aspiration.

### Q16

> [!INDICATION]
> Partir du mode « échantillon ». Examiner quels autres orifices resteraient ouverts si sa ventouse partageait un éjecteur.

> [!INDICATION]
> Se demander combien de ventouses il doit rester possible d'ajouter au groupe échantillon pour chacun des deux formats. Tester la borne donnée par la Q15.

#### Solution

En mode échantillon, une seule ventouse est obturée par le savon. Elle doit constituer un groupe indépendant, car une ventouse libre sur le même éjecteur rendrait la dépression insuffisante. Avec deux éjecteurs au total, le premier alimenterait cette ventouse et le second pourrait en commander quatre au plus. La prise des sept savons A impose donc au moins trois éjecteurs.

On peut construire trois groupes en prenant la ventouse centrale pour l'échantillon, les quatre positions adjacentes pour compléter le format B et les deux extrémités pour compléter le format A.

| Éjecteur | Désignation et référence Schmalz | Ventouse(s) n° | Débit demandé |
|---|---|---|---:|
| 1 | `SCPS 07 G02 NO M12-5 PNP`, 10.02.02.04111 | 4 | 8,3 L/min |
| 2 | `SCPS 10 G02 NO M12-5 PNP`, 10.02.02.04113 | 2, 3, 5, 6 | 33,2 L/min |
| 3 | `SCPS 10 G02 NO M12-5 PNP`, 10.02.02.04113 | 1, 7 | 16,6 L/min |

Le groupe de deux demande déjà $16{,}6\,\mathrm{L/min}$, d'où l'emploi d'un second SCPS-10.

| Mode | Éjecteurs en aspiration | Ventouses en service |
|---|---|---|
| Échantillon | 1 | 4 |
| Cinq savons B | 1 et 2 | 2 à 6 |
| Sept savons A | 1, 2 et 3 | 1 à 7 |

**Trois éjecteurs sont nécessaires et suffisants.** Dans chaque mode, toutes les ventouses des groupes en aspiration doivent être en contact. L'affectation ci-dessus suppose un alignement centré de la rangée B et de l'échantillon sur le préhenseur.

### Q17

> [!INDICATION]
> Dans la ressource 10, sélectionner la famille de distributeurs correspondant au nombre d'orifices, aux deux positions et au retour automatique. Utiliser la ressource 11 pour former la désignation complète.

#### Solution

Le vérin double effet a besoin de deux voies de travail. Le distributeur comporte aussi une alimentation et deux échappements, soit cinq orifices. Le ressort conserve une seule position stable lorsque la bobine est hors tension. Le modèle de largeur 18 mm débite $700\,\mathrm{L/min}$, ce qui satisfait le seuil de $30\,\mathrm{L/min}$, et existe avec la tension et le connecteur demandés.

| Élément de désignation | Lecture des ressources 10 et 11 |
|---|---|
| `VSVA-B` | Famille normalisée pour montage sur embase |
| `M52` | Monostable, cinq orifices et deux positions |
| `MH` | Rappel par ressort mécanique, pilotage interne par défaut, commande manuelle auxiliaire monostable |
| `A2` | Taille ISO 02, 18 mm, orifices de travail sur embase G1/8 |
| `1C1` | Bobine 24 V continu, connexion DIN forme C |

**Référence retenue** `VSVA-B-M52-MH-A2-1C1`.

> [!METHODE]
> La désignation décrit le tiroir du distributeur. Le branchement aux chambres du vérin détermine quel mouvement correspond à la position de repos.

### Q18

> [!INDICATION]
> Repérer la sortie de YVG et les trois orifices de chaque éjecteur. Reprendre les groupes de Q16 pour tracer les liaisons de vide.

> [!INDICATION]
> Pour la case du ressort, identifier la chambre à alimenter pour rentrer la tige. Inverser les liaisons dans la case commandée et placer les deux régleurs en contrôlant le sens du passage libre.

#### Solution

**Alimentation et aspiration.** Conserver le trajet du document réponses 2 depuis le réseau, à travers le distributeur d'isolement et l'unité FRL, jusqu'au distributeur général YVG. Relier l'échappement de YVG au silencieux libre. Distribuer sa sortie vers les quatre branches d'air comprimé.

```text
Sortie de YVG
  ├─ 1 du 5/2 de 1A
  ├─ 1 de l'éjecteur 1       vide V vers la ventouse 4
  ├─ 1 de l'éjecteur 2       vide V vers les ventouses 2, 3, 5 et 6
  └─ 1 de l'éjecteur 3       vide V vers les ventouses 1 et 7
```

Les ventouses d'un groupe se branchent en parallèle. Sur le dessin, tracer trois départs de vide distincts et conserver le silencieux à l'échappement de chaque éjecteur. Dans la ressource 9, `NO` indique que l'aspiration est ouverte sans courant sur la commande propre de l'éjecteur. Le tableau de la Q16 donne les états d'aspiration à obtenir.

**Branche du vérin.** Dessiner le 5/2 avec un électroaimant du côté de la case commandée et un ressort du côté de la case de repos. Raccorder l'orifice 4 à la chambre côté fond de 1A et l'orifice 2 à la chambre côté tige. Les orifices 3 et 5 sont les échappements.

| Case du distributeur | Liaison d'alimentation | Liaison d'échappement | Orifice obturé |
|---|---|---|---|
| Repos, côté ressort, sous alimentation générale | 1 vers 2, chambre tige | 4 vers 5, chambre fond | 3 |
| Travail, côté électroaimant | 1 vers 4, chambre fond | 2 vers 3, chambre tige | 5 |

Insérer un régleur de débit unidirectionnel sur chaque ligne de chambre. Le symbole de la ressource 12 associe un étranglement réglable et un clapet en parallèle. Orienter le clapet pour que l'air entre librement dans la chambre et que l'air chassé passe par l'étranglement.

- **Sortie de tige.** Le fond se remplit librement. L'échappement de la chambre côté tige est étranglé.
- **Rentrée de tige.** La chambre côté tige se remplit librement. L'échappement du fond est étranglé.

> [!METHODE]
> Contrôler le schéma en suivant l'air dans la case du ressort, du collecteur jusqu'à la chambre active, puis de l'autre chambre jusqu'à l'atmosphère. Refaire le trajet dans la case commandée.

## Bilan

- **Q3 à Q5.** Associer géométrie et direction du mouvement au cas de charge. Comparer le besoin par ventouse à la force d'aspiration de catalogue.
- **Q6 à Q8.** Intégrer un profil de vitesse par les aires usuelles et vérifier la charge dans la même unité que la fiche constructeur.
- **Q9 à Q14.** Déduire les signes des frottements du mouvement imminent, puis vérifier séparément la force, la course et l'encombrement du vérin. Suivre le contact qui porte la pile à chaque instant.
- **Q15 à Q18.** Dimensionner les groupes d'aspiration par le débit et le contact des ventouses. Lire la position de repos côté ressort et régler chaque vitesse par l'échappement de la chambre qui se vide.
