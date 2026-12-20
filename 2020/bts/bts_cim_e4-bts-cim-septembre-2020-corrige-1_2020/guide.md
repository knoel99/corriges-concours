# BTS CIM — Épreuve E4 de septembre 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d26118d37b0988116dc72cee9e2a4cb83da7c529#diff-1415bcff13038393a2d4252d05e35a6e1edbd7c479be7dcd4274073c89d4208c) |

## Présentation du sujet

Une imprimante doit reconnaître une cassette, faire avancer plusieurs rubans, imprimer par transfert thermique puis découper l’étiquette. Le film translucide et le ruban encreur passent ensemble sous la tête. Le film imprimé est ensuite assemblé au ruban adhésif. Cette succession explique la présence de deux galets et d’un dévidoir entraînés par le même moteur. Un second moteur assure la découpe.

L’épreuve E4 de conception préliminaire d’un système microtechnique dure **4 h**, coefficient 2. Les 34 questions font alterner mécanique et électronique. Après les 30 min de lecture conseillées au TD1, on peut répartir le temps ainsi.

- **Activités 1 et 2, Q1 à Q11** (15 et 40 min). Coder la cassette, puis calculer la vitesse et le couple d’entraînement.
- **Activités 3 et 4, Q12 à Q22** (30 et 20 min). Câbler les ponts, séquencer l’avance et dimensionner le voyant.
- **Activités 5 et 6, Q23 à Q30** (15 et 40 min). Choisir le mécanisme et le moteur de coupe.
- **Activités 7 et 8, Q31 à Q34** (30 et 20 min). Détecter la fin du tour et vérifier l’autonomie.

Les Q1 à Q3, Q16, Q19 à Q22 et Q32 à Q34 sont accessibles indépendamment des calculs de transmission. Les difficultés principales sont le passage du pas moteur à l’avance réelle et le changement de solide isolé en Q24. Garder le temps prévu pour la Q31, qui demande deux vues cohérentes. Les repères DT, TD et DR désignent respectivement les documents techniques, le travail demandé et les documents réponses.

## Activité 1 — Conception de l’acquisition « couleur de cassette »

**Rappel de cours.** Une entrée numérique associe un état logique à une plage de tensions. Un contact mécanique peut fermer un circuit ou l’interrompre. À l’ouverture, il faut encore que le potentiel de l’entrée soit défini.

### Q1

> [!INDICATION]
> Partir d’un seul emplacement de puits et compter ses états possibles. Que devient le nombre de configurations quand on ajoute un emplacement indépendant ?

#### Solution

Un détecteur fournit un bit selon que le palpeur s’enfonce dans un puits ou prend appui sur le capot. Avec $n$ détecteurs, le nombre de mots possibles est

$$M=2^n$$

On cherche le plus petit entier $n$ pour lequel $M$ atteint ou dépasse 26. Quatre détecteurs donnent 16 mots et cinq en donnent 32. Il faut donc **cinq détecteurs**. Six mots restent disponibles.

### Q2

> [!INDICATION]
> Traiter séparément les deux lignes du DR2. Repérer le sens de circulation de l’information, puis la nature de la donnée à acquérir.

#### Solution

L’état du contact est imposé par le relief de la cassette. Le microcontrôleur le lit sur une **entrée**. Il doit distinguer deux états, puits présent ou absent. Une **entrée logique** convient. Sur le DR2, rayer « sortie » et « analogique ».

### Q3

> [!INDICATION]
> Dessiner d’abord le trajet du courant quand le contact est fermé. Examiner ensuite ce qui fixe la tension de PA0 quand ce trajet est coupé.

> [!INDICATION]
> Le contact fermé impose directement l’un des deux potentiels. Placer la résistance du DR2 entre le nœud d’entrée et l’autre potentiel.

#### Solution

Le boîtier sans puits appuie sur le détecteur. Le contact fermé doit alors porter PA0 à 0 V. Il faut donc le placer entre PA0 et la masse. Le nœud PA0 est aussi relié au 3,3 V par la **résistance de tirage vers le haut de 100 kΩ**.

```text
+3,3 V ──[ 100 kΩ ]──┬── PA0
                     │
                 contact
                     │
                    0 V
```

- **Sans puits**, le contact est fermé. PA0 est à 0 V et le bit lu vaut 0.
- **Avec puits**, le contact est ouvert. PA0 est à 3,3 V et le bit lu vaut 1.

À l’ouverture, le courant d’entrée est négligeable. La chute de tension dans la résistance l’est donc aussi. À la fermeture, la résistance limite le courant issu de l’alimentation à $U/R$, soit 33 µA.

> [!PIEGE]
> Un contact ouvert laisse une entrée isolée à un potentiel indéterminé si aucun composant ne la polarise. Vérifier le montage dans les deux positions du palpeur.

## Activité 2 — Validation du moteur d’entraînement des rubans

**Rappel de cours.** Sans glissement, le ruban avance de la longueur d’arc parcourue à la périphérie du galet. Pour un rayon $R$, un angle $\theta$ en radians et une vitesse angulaire $\omega$, on utilise

$$s=R\theta$$

$$v=R\omega$$

Le rapport de réduction est pris en valeur absolue, sortie divisée par entrée. Le rendement intervient dans le bilan de puissance et laisse inchangé le rapport géométrique des vitesses.

### Q4

> [!INDICATION]
> Sur le DT4, distinguer la dimension d’un point le long de la rangée des 128 éléments et celle qui est parallèle au déplacement du film.

> [!INDICATION]
> Sur la figure 2 du TD3, décomposer la largeur d’une empreinte en zone commune à deux chauffes et zone nouvellement couverte.

#### Solution

L’élément mesure 0,141 mm de haut. Dans le sens de l’avance, sa largeur $b$ vaut 0,180 mm. Le taux de recouvrement $p$ de 20 % s’applique à cette largeur.

$$\Delta s=p\,b$$

$$\boxed{\Delta s=0{,}036\ \mathrm{mm}}$$

Entre deux impressions, il faut déplacer le ruban de la partie restante.

$$X_{\text{dépl}}=b-\Delta s$$

$$\boxed{X_{\text{dépl}}=0{,}144\ \mathrm{mm}}$$

La nouvelle empreinte couvre donc 36 µm de la précédente et ajoute 144 µm. La somme redonne les 180 µm de la zone chauffée.

### Q5

> [!INDICATION]
> Repérer l’arc correspondant à l’angle unitaire sur la figure 1 du TD3. Le symbole devant la cote du galet désigne un diamètre.

#### Solution

L’angle unitaire correspond à la petite longueur de recouvrement. Le rayon est la moitié du diamètre de 14 mm, soit 7 mm. En exprimant les deux longueurs en millimètres,

$$\Delta\Theta_2=\frac{\Delta s}{R}$$

$$\Delta\Theta_2\simeq 0{,}005143\ \mathrm{rad}$$

Un demi-tour vaut $\pi$ radians. Pour obtenir l’angle en degrés, on applique le facteur de conversion à la valeur non arrondie.

$$\Delta\Theta_2=\frac{0{,}036}{7}\,\frac{180^\circ}{\pi}$$

$$\boxed{\Delta\Theta_2\simeq 0{,}295^\circ}$$

> [!METHODE]
> Contrôler les décimales en revenant à une longueur. Un angle de 0,005 rad sur un rayon de 7 mm donne un arc de 0,035 mm, du même ordre que le recouvrement calculé.

### Q6

> [!INDICATION]
> Comparer les angles d’entrée et de sortie pour un seul pas. Exprimer les deux angles dans la même unité et vérifier que le galet tourne moins que le moteur.

#### Solution

Le rapport des vitesses est aussi celui des rotations pendant un même intervalle de temps. Pendant un pas, le moteur tourne d’un angle $\alpha$ de 15° et le galet doit tourner de l’angle unitaire de la Q5.

$$i_2=\frac{\omega_2}{\omega_m}$$

$$i_2=\frac{\Delta\Theta_2}{\alpha}$$

$$i_2\simeq 0{,}01964$$

L’inverse vaut environ 50,9. Pour environ 51 tours moteur par tour du galet, on retient

$$\boxed{i_2=\frac{1}{51}}$$

### Q7

> [!INDICATION]
> L’angle de la Q5 concerne la résolution. Refaire le calcul d’arc pour le déplacement entre deux colonnes imprimées.

> [!INDICATION]
> Remonter de l’angle du galet à celui du moteur, puis diviser par l’angle d’un pas. Contrôler avec le rapport des deux longueurs de la Q4.

#### Solution

La rotation du galet doit entraîner 0,144 mm de ruban. On obtient successivement

$$\Theta_2=\frac{X_{\text{dépl}}}{R}$$

$$\Theta_2\simeq 0{,}02057\ \mathrm{rad}$$

$$\boxed{\Theta_2\simeq 1{,}179^\circ}$$

Avec la réduction de 1/51, l’arbre moteur tourne d’un angle 51 fois supérieur.

$$\Theta_m=\frac{\Theta_2}{i_2}$$

$$\Theta_m\simeq 60{,}11^\circ$$

Le quotient de cet angle par 15° donne environ 4,007 pas. La commande en pas entiers la plus proche est **quatre pas par ligne**. On retrouve ce nombre en constatant que l’avance utile vaut quatre fois le recouvrement.

Avec quatre pas et le rapport retenu, le moteur effectue un sixième de tour. L’avance qui en résulte est

$$X_4=\frac{2\pi R}{6\times51}$$

$$X_4\simeq 0{,}14373\ \mathrm{mm}$$

L’écart avec les 0,144 mm nominaux vient de l’arrondi du rapport de réduction. Pour le comptage des lignes, le TD5 fixe l’avance nominale.

### Q8

> [!INDICATION]
> Trouver la longueur de bande entraînée par un tour de galet. Comparer cette longueur à celle qui doit défiler en une minute.

#### Solution

La bande avance à 30 mm/s. Avec un rayon de 7 mm, la vitesse angulaire du galet s’écrit

$$\omega_2=\frac{v}{R}$$

$$\omega_2\simeq 4{,}286\ \mathrm{rad/s}$$

On divise par $2\pi$ pour obtenir des tours par seconde, puis on multiplie par 60 pour passer en tours par minute.

$$N_2=\frac{60\,v}{2\pi R}$$

$$\boxed{N_2\simeq 40{,}93\ \mathrm{tr/min}}$$

Un tour entraîne presque 44 mm de ruban. Avec 40,93 tours en une minute, on retrouve les 1 800 mm attendus.

### Q9

> [!INDICATION]
> Utiliser le rapport imposé même si la Q6 n’a pas abouti. Compter combien de pas constituent un tour du moteur avant de passer aux pas par seconde.

#### Solution

Le moteur effectue 51 tours pendant que le galet en fait un. Sa fréquence de rotation est donc

$$N_m=\frac{N_2}{i_2}$$

$$\boxed{N_m\simeq 2\,087\ \mathrm{tr/min}}$$

Un tour de 360° exige 24 pas de 15°. Le moteur faisant environ 34,79 tours par seconde, la fréquence de commande vaut

$$f_{\text{pas}}=\frac{24\,N_m}{60}$$

$$\boxed{f_{\text{pas}}\simeq 835\ \mathrm{pas/s}}$$

> [!METHODE]
> Le contrôle inverse consiste à multiplier le nombre de groupes de quatre pas par seconde par l’avance réelle d’un groupe. Environ 209 groupes de 0,14373 mm redonnent les 30 mm/s demandés.

### Q10

> [!INDICATION]
> Isoler la branche du réducteur qui entraîne le galet 2. Écrire le bilan des puissances mécaniques de rotation avant de remplacer le rapport des vitesses.

#### Solution

Le couple de 56 mN·m mesuré sur le galet tient déjà compte de la résistance au roulement de l’élastomère. À l’entrée, on cherche la contribution $C_{m,2}$ du galet 2 au couple moteur. Le rendement $\eta_2$ vaut 0,70.

$$C_2\omega_2=\eta_2 C_{m,2}\omega_m$$

On divise par la vitesse du moteur et par le rendement.

$$C_{m,2}=\frac{C_2\,i_2}{\eta_2}$$

$$C_{m,2}=\frac{56}{51\times0{,}70}\ \mathrm{mN\cdot m}$$

$$\boxed{C_{m,2}\simeq 1{,}57\ \mathrm{mN\cdot m}}$$

> [!PIEGE]
> Un réducteur idéal demanderait environ 1,10 mN·m au moteur. Avec des pertes, le couple d’entrée nécessaire augmente. Ce contrôle fixe la place du rendement dans la fraction.

### Q11

> [!INDICATION]
> Relever dans le TD4 les autres organes entraînés par ce moteur. Sur le DR2, choisir la courbe qui renseigne sur un départ direct à la fréquence de travail.

> [!INDICATION]
> Lire l’unité de couple sur l’axe de gauche. La graduation de droite sert au courant.

#### Solution

Le moteur entraîne aussi le galet 1 et le dévidoir. Le couple total fourni par le TD4 vaut 4 mN·m. L’axe de gauche est gradué en $10^{-4}\ \mathrm{N\cdot m}$, soit 0,1 mN·m par unité.

1. Sur le DR2, tracer la verticale d’abscisse **835 pas/s**.
2. Y placer la charge à l’ordonnée **40**, pour 4 mN·m.
3. Remonter jusqu’à la courbe verte *pull-in*. L’ordonnée est proche de 120, soit **12 mN·m**.

```text
Couple en unités de 0,1 mN·m
 120 ┤             ○  seuil de démarrage
     │             │
  80 ┤             │
     │             │
  40 ┤             ×  point demandé
     │             │
   0 └─────────────┴────────────────── fréquence (pas/s)
                  835
```

La limite de démarrage est environ trois fois le couple demandé. **Le moteur convient**, y compris pour démarrer et s’arrêter sans perte de pas dans les conditions du DR2.

> [!PIEGE]
> La courbe *pull-out* concerne un moteur déjà en rotation. Si le point se trouvait entre les deux courbes, la marche serait possible mais le démarrage direct à cette fréquence resterait à vérifier.

## Activité 3 — Conception de la commande du moteur d’entraînement des rubans

**Rappel de cours.** Les commandes d’un pont en H permettent d’imposer l’un ou l’autre sens de circulation du courant dans un enroulement. Une résistance de mesure en série transforme le courant en une tension que le circuit peut comparer à une consigne.

### Q12

> [!INDICATION]
> Consulter les caractéristiques des sorties du microcontrôleur et celles d’une phase au TD4. Comparer tension, courant et possibilités d’inversion.

#### Solution

Une broche logique délivre 3,3 V sous 4 mA au maximum. Une phase demande 9 V et 210 mA, soit plus de 50 fois le courant disponible sur la broche. De plus, les signes de la séquence du DT10 montrent que le courant doit changer de sens dans chaque bobine.

Le **BD6380 assure l’interface de puissance**. Il reçoit les ordres logiques et utilise l’alimentation moteur pour fournir le courant. Ses deux ponts en H pilotent les deux phases indépendamment. Le circuit peut interrompre l’alimentation d’une phase au seuil fixé.

### Q13

> [!INDICATION]
> Sur le DT16, séparer les broches d’alimentation, les sorties des ponts et la référence de tension. Sur le DT10, relever les deux couleurs associées à chaque phase.

> [!INDICATION]
> Suivre le nom de chaque borne jusqu’au fil du moteur. Vérifier en particulier l’ordre des deux sorties du second pont sur le DR3.

#### Solution

La logique est alimentée en 3,3 V sur VCC. Les deux entrées de puissance VM1 et VM2 sont communes sur le rail VH du DR3. La tension de 9 V prévue pour le fonctionnement se trouve dans la plage de 9 à 12 V indiquée sur ce rail.

```text
Broche  Nom    Raccordement sur le DR3
──────  ─────  ───────────────────────────────────
     9  VM1    VH, alimentation moteur de 9 à 12 V
    10  OUT1A  A1, fil noir
    11  OUT1B  A3, fil marron
    14  OUT2B  B3, fil jaune
    15  OUT2A  B1, fil orange
    16  VM2    VH, commun à la broche 9
    23  VREF   Laisser en l’air
    24  VCC    3.3_VCC, logique à 3,3 V
```

La bobine A se trouve entre OUT1A et OUT1B. La bobine B se trouve entre OUT2A et OUT2B. Les sorties de chaque pont imposent ainsi une tension aux bornes d’une bobine complète.

> [!PIEGE]
> La broche VREF du BD6380 fournit une tension de référence. Dans ce montage, le microcontrôleur fournit déjà la consigne externe `MCU_VREF` aux entrées VLIM1 et VLIM2. Relier la broche 23 à ce nœud mettrait deux sorties en parallèle.

### Q14

> [!INDICATION]
> Suivre les liaisons partant de SENSE1 et SENSE2. Repérer les résistances traversées par le courant de phase et appliquer la loi d’Ohm à une seule voie.

#### Solution

SENSE1 mesure la tension aux bornes de R132. SENSE2 fait de même pour R133. Chaque résistance vaut 0,68 Ω. Pour une phase, le courant de 210 mA représente 0,210 A. À la limite de courant,

$$U_{\text{consigne}}=R_{\text{mesure}}\,I_{\text{phase}}$$

$$U_{\text{consigne}}=0{,}68\times0{,}210\ \mathrm{V}$$

$$U_{\text{consigne}}=0{,}1428\ \mathrm{V}$$

La même tension est appliquée aux broches 3 et 22.

$$\boxed{U_{\mathrm{MCU\_VREF}}\simeq 143\ \mathrm{mV}}$$

Le courant de chaque enroulement traverse sa propre résistance de mesure. Additionner les deux courants doublerait à tort la tension de seuil.

### Q15

> [!INDICATION]
> Comparer la consigne trouvée aux niveaux disponibles sur une broche logique. Dans quel sens doit s’effectuer la conversion entre une valeur en mémoire et une tension ?

#### Solution

Le microcontrôleur doit produire une tension intermédiaire entre 0 et 3,3 V. Il faut une **sortie analogique commandée par un convertisseur numérique-analogique (CNA)**. Le programme fournit le code numérique qui fixe la tension sur les deux entrées de limitation.

## Activité 4 — Conception de la communication et du traitement de l’information

**Rappel de cours.** Un entier non signé de $b$ bits peut prendre toutes les valeurs de zéro à $2^b-1$. Le poids d’un bit du port est fixé par son indice. Dans une boucle, la valeur testée dépend de la place de l’incrémentation par rapport au test.

### Q16

> [!INDICATION]
> Le TD5 donne directement l’avance d’une ligne. Comparer le quotient obtenu à la plus grande valeur représentable par chacun des formats proposés.

#### Solution

Pour cet exemple, la longueur à imprimer est de 72 mm. On compte une ligne chaque fois que le film avance de 0,144 mm.

$$N_{\text{ligne}}=\frac{L_{\text{étiquette}}}{X_{\text{dépl}}}$$

$$\boxed{N_{\text{ligne}}=500}$$

Un booléen ne représente que 0 et 1. Le plus grand entier sur un octet non signé est 255. Neuf bits permettent de compter jusqu’à 511. Le plus petit format proposé qui convienne est donc **l’entier de 16 bits**. En non signé, il couvre les valeurs de 0 à 65 535.

### Q17

> [!INDICATION]
> Lire le tableau du DT10 de haut en bas pour le sens horaire. Repérer les fils positifs à chaque pas.

> [!INDICATION]
> Reconstituer d’abord l’un des mots déjà renseignés sur le DR4, en tenant compte de l’ordre des colonnes du port.

#### Solution

Le tableau constructeur présente les fils dans l’ordre noir, orange, marron, jaune. Le DR4 impose l’ordre **jaune, orange, marron, noir**, du bit PB3 au bit PB0. On affecte 1 au signe positif, 0 au signe négatif. Au premier pas, les fils noir et jaune sont positifs, ce qui redonne `1001`.

Au troisième pas, les fils orange et marron sont positifs, d’où **`0110`**. Au quatrième, les fils marron et jaune donnent **`1010`**.

```text
                 Phase B         Phase A
                PB3    PB2      PB1    PB0
                 B3     B1       A3     A1
 n   PB[n]    jaune  orange   marron   noir
───  ─────    ─────  ──────   ──────   ────
 0   1001        1      0        0      1
 1   0101        0      1        0      1
 2   0110        0      1        1      0
 3   1010        1      0        1      0
```

> [!METHODE]
> Lire séparément les deux paires PB3–PB2 et PB1–PB0. Chacune vaut `01` ou `10`. D’une ligne à la suivante, une seule paire change de polarité. Ce contrôle fonctionne aussi pour le retour de la dernière ligne à la première.

### Q18

> [!INDICATION]
> Suivre la branche « non » de chaque losange sur le DR4. L’une fait progresser le moteur, l’autre prépare une nouvelle impression.

> [!INDICATION]
> À quel moment le dernier mot valide de `PB` a-t-il été écrit ? Pour le compteur de lignes, choisir une valeur initiale et un sens de comptage compatibles avec le test de fin.

#### Solution

Le premier passage écrit `PB[0]` puis incrémente `n`. Après l’écriture de `PB[3]`, l’indice atteint 4. La ligne peut alors être imprimée. Pour une numérotation de 1 à 500, on initialise `Nligne` à 500 et on décompte les lignes restantes.

1. **Premier losange** — `n = 4 ?` Si oui, imprimer. Sinon, écrire le mot suivant.
2. **Rectangle** — `Nligne ← Nligne - 1` pour décompter la ligne qui vient d’être imprimée.
3. **Second losange** — `Nligne = 0 ?` Si oui, terminer. Sinon, revenir à `n ← 0`.

L’algorigramme correspond à ces deux boucles imbriquées.

```text
Nligne ← 500
Répéter
    n ← 0
    Répéter
        Écrire PB[n] sur PB3 à PB0 du port B
        n ← n + 1
        Attendre 1,15 ms
    Jusqu’à n = 4
    Imprimer LIGNE[Nligne]
    Nligne ← Nligne - 1
Jusqu’à Nligne = 0
```

On imprime ainsi les lignes 500 à 1, soit 500 appels du sous-programme pour 2 000 commandes de pas. Avec une numérotation de 0 à 499, on peut aussi démarrer à zéro, incrémenter après chaque impression et sortir quand `Nligne` atteint 500.

> [!PIEGE]
> La temporisation de 1,15 ms est déjà portée sur le DR4. En Q9, l’intervalle moyen entre deux commandes est d’environ 1,20 ms. La temporisation seule ne donne pas la durée totale du traitement, qui inclut aussi les instructions et l’appel d’impression.

### Q19

> [!INDICATION]
> Sur le TD5, partir de la masse, identifier l’émetteur de T et repérer ce qui commande le passage du courant dans la diode.

#### Solution

Le transistor NPN a son émetteur à la masse. Un niveau haut sur `CMD_LED` permet un courant de base. Le transistor saturé relie alors la cathode de D1 à la masse. Le courant traverse la résistance puis la diode en sens direct. **D1 s’allume pour `CMD_LED = 1`.**

### Q20

> [!INDICATION]
> Écrire la loi des mailles en utilisant le modèle donné pour le transistor saturé. Quelle part des 3,3 V se retrouve aux bornes de la résistance ?

#### Solution

On néglige la chute de tension collecteur-émetteur. La tension directe de D1 vaut 2,2 V.

$$U_R=U_{\text{alim}}-V_f$$

$$U_R=1{,}1\ \mathrm{V}$$

La résistance et D1 sont en série. Elles sont traversées par le même courant de 15 mA, soit 0,015 A.

$$R=\frac{U_R}{I_f}$$

$$\boxed{R\simeq 73{,}3\ \Omega}$$

### Q21

> [!INDICATION]
> Encadrer la valeur théorique par les deux valeurs voisines de la série E12 du DT15. Comparer les courants qui en résulteraient.

#### Solution

À tension directe supposée constante, le courant diminue quand la résistance augmente.

$$I=\frac{1{,}1\ \mathrm{V}}{R}$$

- Avec 68 Ω, on obtient 16,2 mA, soit 1,2 mA au-dessus de la cible.
- Avec 82 Ω, on obtient 13,4 mA, soit 1,6 mA au-dessous de la cible.

On choisit **68 Ω** pour s’approcher au mieux du courant indiqué. **82 Ω** est l’autre choix admis si l’on souhaite rester en dessous de la cible.

### Q22

> [!INDICATION]
> Recalculer la puissance avec la résistance normalisée. Le facteur de sécurité porte sur la puissance que doit supporter le composant.

#### Solution

**Rappel de cours.** Pour une résistance, la puissance dissipée par effet Joule est le produit de sa tension par le courant qui la traverse. Ici, on connaît sa tension de 1,1 V. La loi d’Ohm donne

$$P_R=\frac{U_R^2}{R}$$

Le facteur de sécurité demande au boîtier de supporter au moins le double de cette puissance.

$$P_{\text{adm}}\geq 2P_R$$

```text
Résistance  Puissance dissipée  Minimum admissible
──────────  ──────────────────  ──────────────────
      68 Ω             17,8 mW             35,6 mW
      82 Ω             14,8 mW             29,5 mW
```

Le premier boîtier du DT15 est aussi le plus petit. Sa puissance admissible de 1/16 W représente 62,5 mW. Elle dépasse même le besoin le plus élevé. **Le format 0402 convient aux deux choix.**

## Activité 5 — Choix du système de coupe de l’étiquette

Le réducteur commun aux trois mécanismes permet de comparer les couples au même endroit de la chaîne, sur la roue 3. Les simulations des DT11 à DT13 utilisent toutes un effort de 7 N appliqué à la lame.

### Q23

> [!INDICATION]
> Suivre le mouvement depuis la roue de sortie jusqu’à la lame. Pour chaque solution, imaginer ce qui se passe une fois la coupe terminée si le moteur continue dans le même sens.

> [!INDICATION]
> Lire les couples dans la même unité. Pour la complexité, identifier le guidage de la lame et les surfaces à réaliser sur les pièces en contact.

#### Solution

**Solution 1.** Un engrenage entraîne la lame en rotation autour d’un pivot. La réalisation est simple, mais le retour exige une inversion. Le DT11 indique environ 0,372 N·m, soit 372 mN·m sur la roue 3.

**Solution 2.** Le pignon déplace la crémaillère. Le mouvement de retour impose là aussi de changer le sens de rotation. Il faut guider la lame en translation tout en maintenant l’engrènement. Le couple indiqué sur le DT12 est de 80,6 mN·m environ.

**Solution 3.** Le doigt excentré décrit un cercle et coulisse dans la rainure d’un levier pivotant. Sur un tour, le levier effectue l’aller puis le retour. La rainure ajoute une surface de guidage, mais le mouvement ne demande aucune inversion. Le couple du DT13 varie approximativement de 33 à 41 mN·m. Même son maximum reste inférieur au couple du pignon-crémaillère.

Les critères ont le même poids dans la somme du DR5. On donne 4 à une très bonne performance et 1 à une mauvaise.

```text
Critère                Engrenage  Crémaillère  Excentrique
─────────────────────  ─────────  ───────────  ───────────
Retour sans inversion          2            2            4
Faible couple requis           1            2            4
Simplicité                     4            2            3
─────────────────────  ─────────  ───────────  ───────────
Total sur 12                   7            6           11
Classement                    2e           3e          1er
```

**L’excentrique et le levier à rainure oblongue arrivent en tête avec 11 points sur 12.** Le gain sur le couple et sur la simplicité du mécanisme compense la réalisation de la rainure.

> [!METHODE]
> Avant de noter les solutions, orienter tous les critères dans le même sens. Une bonne note récompense ici un couple faible, un retour facile et une construction simple.

## Activité 6 — Choix de l’actionneur de la chaîne d’énergie du coupe-étiquette

**Rappel de cours.** Dans le plan, le moment d’une force par rapport à un point s’obtient en multipliant son intensité par la distance perpendiculaire de ce point à sa droite d’action. Son signe dépend du sens de rotation qu’elle tend à provoquer. Une force dont la droite d’action passe par le point choisi a un moment nul.

### Q24

> [!INDICATION]
> Isoler d’abord la lame. Dans une rainure sans frottement, chercher la direction de l’action du doigt. Choisir le sens qui s’oppose au moment de l’effort de coupe autour du pivot.

> [!INDICATION]
> Dans chaque figure, placer B, C et D sur la ligne de la rainure. La position du doigt par rapport au centre de la roue change la distance de B à C.

> [!INDICATION]
> Isoler ensuite la roue. Quelle action faut-il retourner sur le dessin ? Autour de quel axe faut-il désormais écrire l’équilibre des moments ?

#### Solution

**24.1 — Tracé sur le DR6.** L’action recherchée est celle du doigt de la roue 3 sur le flanc de la rainure de la lame 4. Elle est normale à la rainure dans le modèle sans frottement. L’effort en A tend à faire tourner la lame dans le sens trigonométrique autour de B. La force en C doit donc produire un moment horaire.

Dans les deux cas, C est à droite de B. Tracer en C **une flèche perpendiculaire à la rainure, dirigée vers le bas et légèrement vers la droite**. Pour repérer C par rapport à D, on a ramené la rainure à l’horizontale sur les deux croquis. La normale y est donc verticale.

```text
a   B ───────────────────── D ─── C     roue horaire
                                  ↓

b   B ─────────────── C ─── D           roue trigonométrique
                      │
                      ↓
```

**24.2 — Intensité de l’effort sur la lame.** On note $F_C$ la norme de $\vec C_{3\to4}$. Le choix de B élimine la réaction inconnue du pivot. Dans la position étudiée, les forces en A et C sont perpendiculaires aux bras correspondants. En comptant les moments trigonométriques positivement,

$$AB\,F_A-BC\,F_C=0$$

$$F_C=\frac{AB\,F_A}{BC}$$

L’effort de 7 N sur un bras de 34 mm produit un moment de 238 N·mm. Le centre D est à 48 mm de B et le doigt est décalé de 9 mm par rapport à D.

- **Figure a.** Le bras $BC$ mesure $48+9$ mm, soit 57 mm. L’effort de $238/57$ N vaut **4,18 N** à l’arrondi près.
- **Figure b.** Le bras $BC$ mesure $48-9$ mm, soit 39 mm. L’effort de $238/39$ N vaut **6,10 N** à l’arrondi près.

Si les deux flèches sont tracées à la même échelle, celle de b doit donc être plus longue.

**24.3 — Couple à fournir à la roue.** La lame exerce sur le doigt l’action opposée en C.

$$\vec C_{4\to3}=-\vec C_{3\to4}$$

La réaction de l’axe de roue passe par D. L’action en C a maintenant pour bras de levier l’excentration $e$, identique dans les deux cas. Le couple d’entraînement équilibre ce moment. En valeur absolue,

$$C_{\text{red}}=e\,F_C$$

En conservant les fractions jusqu’à la fin, on multiplie respectivement $238/57$ et $238/39$ par 9 mm. Un N·mm vaut un mN·m.

$$\boxed{C_{\text{red},a}\simeq 37{,}58\ \mathrm{mN\cdot m}}$$

$$\boxed{C_{\text{red},b}\simeq 54{,}92\ \mathrm{mN\cdot m}}$$

La première valeur est proche du couple de référence de 37 mN·m et se situe dans la plage de la simulation du DT13.

> [!PIEGE]
> Le bras $BC$ permet de calculer l’action sur la lame. Au passage à la roue, le pivot est en D et le bras devient $DC$. Conserver $BC$ à la seconde étape redonnerait toujours le moment de 238 N·mm calculé en B.

### Q25

> [!INDICATION]
> Choisir le cas le plus favorable au moment de la coupe. Suivre ensuite chaque contact de dentures extérieures, de la roue 3 jusqu’au moteur.

#### Solution

Le couple d’entraînement est d’autant plus faible que le bras $BC$ est grand. C’est le cas a, avec 57 mm de bras de levier et environ 37,6 mN·m sur la roue. La **roue excentrique tourne dans le sens horaire**.

Chaque engrènement extérieur inverse le sens de rotation. Deux roues solidaires sur un même mobile tournent ensemble. Depuis la roue 3, on remonte au mobile 2 (sens trigonométrique), puis au mobile 1 (sens horaire) et enfin au **pignon moteur (sens trigonométrique)**.

### Q26

> [!INDICATION]
> Suivre la puissance à travers les étages. Compter les contacts entre dentures et les guidages en rotation pris en compte par le modèle du TD7.

#### Solution

Le rendement d’un étage est le quotient de la puissance qu’il restitue par celle qu’il reçoit. En cascade, les puissances intermédiaires se simplifient lorsqu’on multiplie les rendements.

Les mobiles 1 et 2 puis la roue 3 donnent trois pivots. Il y a aussi trois engrènements. Les rendements respectifs d’un pivot et d’un engrènement sont 0,95 et 0,90.

$$\eta_g=\eta_{\text{eng}}^3\eta_{\text{pivot}}^3$$

$$\eta_g=(0{,}90\times0{,}95)^3$$

$$\boxed{\eta_g\simeq 0{,}625}$$

La roue 3 reçoit donc environ 62,5 % de la puissance mécanique du moteur.

### Q27

> [!INDICATION]
> Sur le DT13, noter pour chaque étage le nombre de dents du pignon menant et celui de la roue menée. Écrire le rapport dans l’ordre sortie sur entrée.

#### Solution

Au contact, les vitesses tangentielles des deux cercles primitifs ont même norme. Le nombre de dents étant proportionnel au diamètre primitif pour un même module, le rapport des vitesses est inverse de celui des dentures.

Les trois pignons menants ont chacun 14 dents. Ils entraînent successivement la roue de 63 dents du mobile 1, celle de 76 dents du mobile 2 et la roue excentrique de 64 dents.

Pour les vitesses prises en valeur absolue,

$$r=\frac{\omega_{\text{red}}}{\omega_m}$$

$$r=\frac{14^3}{63\times76\times64}$$

$$r\simeq 0{,}008955$$

$$\boxed{r\simeq \frac{1}{111{,}7}}$$

Un tour de la roue 3 demande environ 111,7 tours moteur. Le sens inverse établi en Q25 donnerait un signe négatif en convention algébrique commune.

### Q28

> [!INDICATION]
> Reprendre le bilan de la Q10 en remplaçant le galet par la roue excentrique. Repérer la valeur de couple fixée au début du TD8.

#### Solution

Pour les puissances mécaniques, le rendement global du réducteur donne

$$P_{\text{red}}=\eta_g P_m$$

En développant chaque puissance de rotation, on obtient

$$C_{\text{red}}\omega_{\text{red}}=\eta_g C_m\omega_m$$

$$C_m=\frac{C_{\text{red}}\,r}{\eta_g}$$

Le TD8 fixe le couple de sortie à 37 mN·m. En utilisant les résultats des Q26 et Q27,

$$C_m\simeq \frac{37}{111{,}7\times0{,}625}\ \mathrm{mN\cdot m}$$

$$\boxed{C_m\simeq 0{,}53\ \mathrm{mN\cdot m}}$$

Si l’on conserve les 37,58 mN·m de la figure a, le même calcul donne **0,54 mN·m**. L’écart provient du couple de sortie retenu.

### Q29

> [!INDICATION]
> Le DT6 limite une durée et le mécanisme effectue une coupe par tour. Déterminer d’abord la vitesse limite de la roue, puis remonter vers le moteur.

#### Solution

Le cycle doit être achevé en **2 s au maximum**. Un tour en 2 s correspond à un demi-tour par seconde. La fréquence minimale de la roue, en tours par minute, vaut

$$N_{\text{red,min}}=\frac{60}{t_{\max}}$$

$$N_{\text{red,min}}=30\ \mathrm{tr/min}$$

Le moteur tourne plus vite que la roue.

$$N_{m,\min}=\frac{N_{\text{red,min}}}{r}$$

Le calcul avec les nombres de dents donne environ 3 350,2 tr/min. On arrondit par excès pour respecter la durée limite.

$$\boxed{N_{m,\min}\simeq 3\,351\ \mathrm{tr/min}}$$

### Q30

> [!INDICATION]
> Lire le couple en tête du DR6. Le reporter en N·m sur l’axe du DT14, puis utiliser les échelles indiquées à côté des courbes de vitesse, courant et puissance.

> [!INDICATION]
> Pour cocher la ligne de puissance, calculer la puissance mécanique au couple de comparaison et à la vitesse minimale. Examiner ensuite quel critère élimine des moteurs.

#### Solution

Le point fixé pour la comparaison est **0,50 N·mm**, soit 0,00050 N·m. Sur le graphique à 6 V du DT14, la verticale correspondante passe entre les graduations 0,00039 et 0,00059. On lit environ 4,2 sur la courbe de vitesse, 0,7 sur celle du courant et 2,2 sur celle de puissance. Leurs facteurs respectifs sont 1 000 tr/min, 100 mA et 100 mW.

La puissance mécanique minimale pour le couple du tableau s’obtient en convertissant la vitesse de la Q29 en radians par seconde.

$$P_{\min}=C_m\,\frac{2\pi N_{m,\min}}{60}$$

$$P_{\min}\simeq 175\ \mathrm{mW}$$

Une croix signale une caractéristique satisfaisante. Pour le premier et le troisième moteur, les valeurs sont fournies sur le DR6.

```text
Moteur                   tr/min     mA     mW  Critères
──────────────────────  ───────  ─────  ─────  ────────
Mabuchi RF-300EA-1D390  5 780 ×  110    330 ×   2 sur 3
Mabuchi RF-300EA-8Z485  4 200 ×   70 ×  220 ×   3 sur 3
Maxon RE10-118387       5 900 ×  130    350 ×   2 sur 3
```

Les trois moteurs dépassent les seuils de vitesse et de puissance. Les courants de 110 et 130 mA excèdent la limite de 100 mA. On valide donc **le Mabuchi RF-300EA-8Z485**, qui ne demande qu’environ 70 mA au point étudié.

Le DT14 donne un diamètre de 24,4 mm et une longueur de 12,8 mm depuis la face de fixation jusqu’à l’arrière du moteur. À 4 200 tr/min, la durée de la coupe est celle d’un tour en sortie du réducteur.

$$t_{\text{coupe}}=\frac{60}{r\,N_m}$$

$$\boxed{t_{\text{coupe}}\simeq 1{,}60\ \mathrm{s}}$$

Au couple moteur de 0,54 mN·m calculé en Q28 à partir de la figure a, les lectures d’environ 4 150 tr/min et 80 mA satisfont encore les deux limites.

> [!METHODE]
> Pour vérifier la lecture de puissance du moteur retenu, multiplier le couple de 0,50 mN·m par la vitesse de 4 200 tr/min convertie en rad/s. On retrouve environ 220 mW. Le produit de la tension par le courant donnerait la puissance électrique absorbée.

## Activité 7 — Recherche d’une solution pour actionner le détecteur « Fin de découpe »

**Rappel de cours.** La mise en position (MIP) localise une pièce par rapport au bâti. Le maintien en position (MAP) la garde au contact de ses appuis. Pour détecter un tour, le mécanisme doit fournir un repère angulaire unique et retrouver le même état à chaque cycle.

### Q31

> [!INDICATION]
> Repérer sur le DR7 l’organe qui fait exactement un tour par coupe. Chercher une surface accessible qui puisse actionner le capteur sans perturber la transmission.

> [!INDICATION]
> Réserver un emplacement fixe pour le corps du microrupteur. Relier la zone de rotation à la lamelle par un levier dont le pivot est solidaire du bâti.

> [!INDICATION]
> Dessiner deux positions du mécanisme, au repos puis pendant la rotation. Vérifier comment distinguer le départ du retour alors que le capteur présente le même état à ces deux instants.

#### Solution

On choisit de faire porter à la roue 3 **une came à une seule bosse**. Un levier coudé transmet le déplacement du profil à la lamelle du microrupteur. La coupe A-A du DR7 sert à placer les pièces dans le plan du mouvement. La vue de côté permet de régler leur position le long des axes.

```text
Coupe A-A à l’origine            Vue de côté (axes horizontaux)
   O ●─────────┐                 Bâti │ épaulement │ levier │ arrêt
     │         ↓                      └────── axe O ─────────┘
     │    ────╱ lamelle
     │   [ o   o ] capteur       Bâti │ appui │ capteur │ vis
     └──╲      _____
         ╲   /       ╲           Patin          ┌───┐
  patin ← ◇<    D     )          Roue 3      ┃──┴───┘ piste
             ╲_______/                       ┃
           ↑
      bosse unique
```

**1. Placer et fixer le microrupteur.** Sur la vue A-A, placer le corps au-dessus de la roue, lamelle tournée vers le bras supérieur du levier. Pour le tracé sur le DR7, appliquer l’échelle 3/2 aux dimensions du DT15. Par exemple, la longueur de corps de 12,8 mm occupe 19,2 mm sur la feuille. Le croquis ci-dessus est sans échelle.

Sur la vue de côté, dessiner une patte solidaire du bâti. Le flanc du boîtier s’appuie sur sa face plane. Un pion cylindrique engagé dans le premier trou fixe la position dans le plan. Un second pion, dégagé dans la direction qui joint les trous, bloque la rotation tout en tolérant un écart d’entraxe. Deux vis avec rondelles dans les pions taraudés assurent le maintien. Laisser les bornes accessibles.

**2. Transmettre le mouvement.** Placer le pivot O du levier au-dessus et à gauche de D. L’axe épaulé, parallèle à celui de la roue, guide le levier. Un arrêt en bout d’axe le retient avec un jeu suffisant pour pivoter. Le bras inférieur porte un patin arrondi. Le bras supérieur agit sur l’extrémité libre de la lamelle.

Le DT15 cote deux positions de la lamelle à 8,7 et 6,8 mm au-dessus de l’axe des trous. Leur écart de 1,9 mm représente 2,85 mm sur le DR7. Pour en déduire la levée de came, il faudrait connaître les bras de levier de part et d’autre du pivot O.

Sur la face de la roue, ajouter une piste circulaire centrée en D et la raccorder progressivement à la bosse. Dans la vue de côté, décaler le patin pour qu’il porte sur cette piste. Vérifier sur un tour le dégagement de la denture, du doigt excentré et de la lame. Prévoir un ressort de rappel du levier et limiter la levée pour actionner le contact sans mettre la lamelle en butée.

**3. Vérifier le cycle.** Caler la première rampe de la bosse pour que la fermeture du contact corresponde à l’origine. La bosse pousse le patin vers la gauche. Le levier pivote dans le sens horaire autour de son axe O et son bras supérieur descend. Avec le contact normalement ouvert, la succession est la suivante.

1. La commande lance le cycle malgré le contact fermé à l’origine.
2. Le patin revient sur le cercle de base. L’ouverture du contact indique que la roue a quitté l’origine.
3. La bosse revient et le contact se ferme. La commande arrête le moteur.

**La première fermeture après l’ouverture repère la fin du tour.** Une seule bosse donne un seul retour par révolution.

> [!PIEGE]
> Si la commande teste simplement « contact fermé » dès la mise en marche, elle peut arrêter le moteur avant même que le repère ait quitté le patin.

## Activité 8 — Validation de la contrainte d’autonomie

**Rappel de cours.** L’aire sous la courbe du courant en fonction du temps représente la charge consommée. Pour un palier, cette aire est celle d’un rectangle de hauteur $I$ et de largeur $\Delta t$.

### Q32

> [!INDICATION]
> Distinguer l’étiquette de l’exercice de programmation de l’étiquette type du DT17. Sur le modèle de courant, repérer toutes les phases entre deux départs successifs.

> [!INDICATION]
> Multiplier chaque courant par la durée correspondante. Vérifier le total des durées avant de diviser la charge par la période.

#### Solution

L’essai d’autonomie concerne une étiquette de 24 mm sur **50 mm**. Le premier palier sert à éjecter la bande morte. Une coupe intervient avant l’impression, l’autre après. Le repos entre deux impressions compte une seule fois.

```text
Phase                Durée (s)  I (mA)  Charge (mA·s)
───────────────────  ─────────  ──────  ─────────────
Éjection de 30 mm          1       600            600
Première coupe             2       120            240
Éjection 50 mm + impression 1,7     800          1 360
Seconde coupe              2       120            240
Repos                     10        60            600
───────────────────  ─────────  ──────  ─────────────
Cycle complet             16,7                  3 040
```

La période est bien de 16,7 s. Le courant moyen est le courant constant qui fournirait la même charge pendant cette durée.

$$I_{\text{moy}}=\frac{\sum_k I_k\,t_k}{T_{\text{cycle}}}$$

$$I_{\text{moy}}=\frac{3\,040}{16{,}7}\ \mathrm{mA}$$

$$\boxed{I_{\text{moy}}\simeq 182\ \mathrm{mA}}$$

> [!METHODE]
> Les dix secondes au repos consomment exactement autant que la seconde d’éjection de la bande morte. Ce contrôle illustre pourquoi une simple moyenne des hauteurs des paliers serait fausse.

### Q33

> [!INDICATION]
> Retrouver la charge d’un cycle avec le courant moyen. Seule l’unité de temps change quand on passe des mA·s aux mA·h.

#### Solution

Un cycle complet, repos compris, correspond à une étiquette. Le produit du courant moyen non arrondi par la période redonne la somme de la dernière colonne du tableau.

$$Q_{\text{étiquette}}=I_{\text{moy}}\,T_{\text{cycle}}$$

$$\boxed{Q_{\text{étiquette}}=3\,040\ \mathrm{mA\cdot s}}$$

Une heure contient 3 600 secondes. On divise donc la charge exprimée en mA·s par 3 600.

$$Q_{\text{étiquette}}=\frac{3\,040}{3\,600}\ \mathrm{mA\cdot h}$$

$$\boxed{Q_{\text{étiquette}}\simeq 0{,}8444\ \mathrm{mA\cdot h}}$$

### Q34

> [!INDICATION]
> Interpréter l’association 6S1P. Quel courant traverse chacune des piles ? Comparer la capacité du jeu de piles et la consommation d’une étiquette dans la même unité.

#### Solution

Les six piles AA de 1,5 V sont en série. Leurs tensions s’ajoutent pour fournir 9 V. Le même courant traverse chacune des piles, donc le jeu conserve la capacité de **3 000 mA·h** d’une pile.

Le nombre d’étiquettes entièrement produites se calcule en prenant la partie entière du quotient. Il est préférable de conserver la fraction de la Q33.

$$N=\left\lfloor\frac{C_{\text{piles}}}{Q_{\text{étiquette}}}\right\rfloor$$

$$N=\left\lfloor\frac{3\,000\times3\,600}{3\,040}\right\rfloor$$

$$\boxed{N=3\,552\ \text{étiquettes}}$$

Le cahier des charges exige 3 000 étiquettes. Le modèle prévoit **552 étiquettes supplémentaires** à capacité nominale. La contrainte d’autonomie est respectée.

> [!METHODE]
> On peut vérifier la conclusion sans calculer le nombre exact d’étiquettes. Pour 3 000 étiquettes avec 3 000 mA·h, le budget unitaire est de 1 mA·h. La charge calculée en Q33 reste inférieure à ce budget.

## Bilan

Trois contrôles permettent de reprendre les calculs essentiels de cette épreuve.

- **De l’impression à la commande.** Quatre pas font avancer le ruban d’environ 0,144 mm. À 835 pas/s, on retrouve les 30 mm/s. Une ligne doit donc déclencher une seule impression après un parcours complet des quatre états du port B.
- **De la lame au moteur.** Repérer le pivot du solide isolé, calculer le moment de l’action de contact, puis remonter la puissance à travers le réducteur. Le RF-300EA-8Z485 entraîne la roue en 1,60 s par tour et respecte la limite de courant.
- **Du cycle aux piles.** Travailler sur l’étiquette de longueur prescrite, compter les deux coupes et le repos, puis convertir la charge une seule fois. L’aire de 3 040 mA·s par cycle donne plus de 3 500 impressions dans les conditions du modèle.
