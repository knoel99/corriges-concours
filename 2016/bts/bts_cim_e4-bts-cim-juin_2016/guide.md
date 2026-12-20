# BTS CIM — e4 bts cim juin 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/29ab517b7fbb64a9457f36cdbbdb6aa3afc1201d#diff-717db307c5b2dd44e8e3550b0695904d33c00a75dbfec5b42a0075d4ed6d6f68) |

## Présentation du sujet

Le chargeur étudié présente des composants montés en surface (CMS) à la pince d’une machine de placement. Les composants arrivent dans les alvéoles d’une bande perforée, recouverte d’un film. À chaque prise, il faut amener l’alvéole suivante sous la pince et tirer le film sans dérégler cette position. Cette double exigence explique la présence de deux entraînements.

L’épreuve E4 de conception préliminaire d’un système microtechnique dure **4 h**, coefficient 2. La calculatrice autonome est autorisée. Le dossier propose de consacrer **20 min à la lecture**, puis de répartir le travail ainsi.

- **Activité 1, Q1 à Q6, 25 min.** Compléter l’algorigramme, choisir les composants du voyant et coder l’écriture en mémoire sur DR1 à DR3.
- **Activité 2, Q7 à Q27, 2 h.** Vérifier l’irréversibilité, placer le point moteur, câbler la détection sur DR4 et implanter les liaisons sur DR5.
- **Activité 3, Q28 à Q31, 1 h 15.** Isoler le levier sur DR6, comparer deux ressorts et proposer un tendeur sur DR7.

Les conversions de cadence (Q9 à Q11) et le seuil de surcharge (Q21 à Q23) se traitent directement avec les données. Deux questions demandent plus de soin graphique. En Q27, la position de la bande impose celle de l’axe de sortie. En Q28, une force oblique impose de construire son bras de levier. Pour ces questions, les croquis ci-dessous accompagnent les cotes à reporter sur les documents-réponse.

## Activité 1 — Module de réglage du pas d’avance de la bande de composants CMS

Le technicien choisit le pas avec deux poussoirs. Le programme convertit le nombre de pressions en une longueur, puis code cette longueur sur un mot binaire. La LED confirme le choix et la mémoire le conserve après coupure.

**Rappel de cours.** Un bouton maintenu fournit un niveau logique pendant plusieurs passages dans une boucle de programme. Pour compter des appuis distincts, on peut interdire tout nouveau comptage jusqu’au relâchement du bouton.

### Q1

> [!INDICATION]
> Suivre d’abord le trajet du programme lorsque le bouton vert reste enfoncé. Repérer la branche sur laquelle un nouvel appui jaune peut être compté.

> [!INDICATION]
> Simuler un appui jaune très long, puis trois appuis brefs. Examiner à chaque fois le test qui autorise l’incrémentation et celui qui autorise le retour en début de boucle.

#### Solution

Sur DR1, `Cpt_BPJ` est initialisé à zéro. La branche « Non » du test d’appui vert de plus de 2 s va directement à la fin. La branche « Oui » ouvre le réglage et arrive au test « BPVert relâché ? ».

Tant que le vert reste appuyé, on complète la partie droite de DR1.

1. Écrire **« BPJaune appuyé ? »** dans le losange du haut à droite. La branche « Non » part à droite et revient au test de BPVert. La branche « Oui » descend.
2. Tester `Cpt_BPJ < 2`. Si le test est vrai, passer au rectangle d’incrémentation. Sinon, rejoindre directement le test de relâchement du jaune.
3. Inscrire **`Cpt_BPJ ← Cpt_BPJ + 1`** dans le rectangle.
4. Écrire **« BPJaune relâché ? »** dans le losange du bas. La branche « Non » boucle sur ce test. La branche « Oui » remonte au test de BPVert.

Au relâchement du vert, le test `Cpt_BPJ = 1` conduit à l’un des deux rectangles de gauche.

- **Oui** — choisir un pas de **2 mm** et générer **un flash** sur la LED jaune.
- **Non** — choisir un pas de **4 mm** et générer **deux flashs** sur la LED jaune.

Les deux chemins rejoignent la sauvegarde du pas, puis la fin. Pour trois pressions, le compteur prend successivement les valeurs 1, 2 et 2. Le réglage mémorisé reste bien de 4 mm.

> [!PIEGE]
> L’énoncé ne définit pas le cas où le technicien maintient le vert plus de 2 s sans appuyer sur le jaune. En suivant DR1 à la lettre, le compteur reste nul et la branche « Non » conduit à 4 mm. Un maintien du réglage antérieur exigerait un test supplémentaire.

### Q2

> [!INDICATION]
> Distinguer le trajet du courant fourni par P1.2 et celui du courant qui traverse la LED. Repérer les deux courants qu’il faut limiter.

#### Solution

On utilise le NPN de DR2 comme interrupteur entre la cathode de la LED et la masse. P1.2 commande sa base. Le courant de la LED est fourni par le +5 V.

```text
                      +5 V
                        │
                      R_LED
                        │
                    anode LED
                   cathode LED
                        │
                        C
                       ╱
P1.2 ─── R_B ─── B ──┤    NPN
                       ↘
                        E
                        │
                    0 V commun
```

B, C et E désignent la base, le collecteur et l’émetteur. La résistance $R_B$ limite le courant de base. Au niveau bas, le transistor est bloqué et le courant dans la LED est nul dans le modèle idéal. Au niveau haut, on dimensionne la commande pour saturer le NPN. La LED s’allume.

**Rappel de cours.** Dans le circuit du collecteur, la tension d’alimentation se répartit entre la résistance, la LED et le transistor saturé. La loi des mailles donne

$$
U_{\mathrm{alim}}=R_{\mathrm{LED}}I_F+U_F+U_{CE\,\mathrm{sat}}.
$$

On en déduit la résistance de limitation de la LED.

$$
\boxed{R_{\mathrm{LED}}=\frac{5\,\mathrm V-U_F-U_{CE\,\mathrm{sat}}}{I_F}}
$$

Les deux résistances ont ainsi des fonctions différentes. La valeur exacte de la tension de saturation n’est pas donnée et le schéma demandé ne nécessite pas de la fixer.

### Q3

> [!INDICATION]
> Comparer les intensités aux courants indiqués par DT4, puis comparer les prix pour une même quantité. Vérifier aussi la cohérence de la couleur entre le titre et les caractéristiques de chaque référence.

#### Solution

Le seuil est de 40 mcd. On prend par exemple le prix unitaire hors taxes pour une pièce.

- **D1 KPH-1608YC.** 80 mcd à 20 mA. Le boîtier CMS mesure 1,6 × 0,8 mm et coûte 0,0844 €. L’intitulé annonce une LED jaune, mais le tableau donne la couleur rouge et 630 nm.
- **D2 MULTICOMP 703-0088.** 50 mcd à 20 mA, jaune à 590 nm. Le boîtier traversant de diamètre 3 mm coûte 0,206 €.
- **D3 LYT67K-K2M1-26-Z.** 22,4 mcd à 2 mA, jaune à 587 nm. Ce modèle CMS coûte 0,273 €.

D3 ne fournit que 22,4 mcd au point documenté. Aucune autre caractéristique de DT4 ne permet de lui attribuer 40 mcd.

En prenant pour référence la couleur annoncée dans les intitulés, **D1 est le choix le plus économique et le plus compact**. Ses 80 mcd valent deux fois le minimum. La ligne « Rouge » de son tableau contredit cependant l’intitulé.

**Faute de confirmation de la couleur jaune de D1, on retient D2.** Elle dépasse le seuil de 10 mcd et sa couleur jaune est cohérente dans tout DT4. Son boîtier prend plus de place. Aucune cote maximale ne l’exclut explicitement.

> [!METHODE]
> Pour justifier un choix sur catalogue, séparer les exigences vérifiables, les critères de préférence et les données contradictoires. Ici, la couleur change le classement, tandis que le courant à commuter reste de 20 mA dans les deux choix possibles.

### Q4

> [!INDICATION]
> Commencer par la polarité nécessaire au montage de Q2. Comparer ensuite le courant admissible et le prix des candidats d’une même tranche de commande.

#### Solution

Le schéma de DR2 demande un NPN. Pour D1 comme pour D2, le transistor doit laisser passer 20 mA et supporter au moins la tension d’alimentation de 5 V lorsqu’il est bloqué. Les prix suivants sont ceux d’une commande de cinq pièces.

```text
Repère et type       Courant maximal   Prix HT    Appréciation
Q1 BC856-215   PNP        100 mA       0,0208 €   Polarité inadaptée
Q2 BC547B      NPN        100 mA       0,393  €   Traversant, cher
Q3 BC846       NPN        100 mA       0,031  €   CMS, économique
Q4 MJD31CT4    NPN          3 A        0,352  €   Surdimensionné
```

On choisit **Q3, NXP BC846**. Il admet 65 V entre collecteur et émetteur et cinq fois le courant de la LED. Sur le symbole de DT5, sa base est la broche 1, son émetteur la broche 2 et son collecteur la broche 3.

> [!PIEGE]
> Le gain de 110 cité dans DT5 est un gain en courant. Le quotient du courant de collecteur par ce gain donne un ordre de grandeur en régime actif. Pour garantir la saturation, il faudrait aussi vérifier le courant de base disponible et les conditions de saturation du composant.

### Q5

> [!INDICATION]
> Les noms des broches sont donnés du point de vue de la mémoire. Identifier le composant qui fournit l’horloge, puis celui qui émet les données pendant une lecture.

#### Solution

DT7, DR2 et les questions désignent la **X24C44**. C’est sa table de brochage que l’on utilise, malgré la mention X24C24 sur le schéma de TD3.

```text
Microcontrôleur                    X24C44
entrée de lecture   ←──── DO ───── broche 4
sortie de données   ───── DI ────→ broche 3
sortie d’horloge    ───── SK ────→ broche 2
sortie de sélection ───── CE ────→ broche 1
```

**DI** reçoit l’instruction, l’adresse éventuelle et les bits à écrire. **DO** fournit les données lors d’une lecture et reste à haute impédance le reste du temps. **SK** cadence les échanges. **CE** sélectionne la mémoire à l’état haut. Son retour à zéro prépare l’instruction suivante.

Les broches 6 et 7 permettent les transferts internes par commande matérielle. La liaison proposée par DR2 suffit pour commander ces transferts par des instructions série.

### Q6

> [!INDICATION]
> Dans la table des instructions de DT7, distinguer l’écriture d’un mot à une adresse et la sauvegarde du tableau de RAM. Repérer les bits qui restent indifférents dans la seconde opération.

> [!INDICATION]
> Écrire 400 comme une somme de puissances de deux. Sur DR3, lire soigneusement les indices du premier et du dernier bit de la donnée avant de remplir les cases.

#### Solution

La RAM comporte 16 mots de 16 bits. Quatre bits suffisent à sélectionner l’un des 16 mots. Le pas se trouve à l’adresse 6, donc le champ $A_3$ à $A_0$ est `0110`. L’adresse 9 concerne la cadence.

**Chronogramme n° 1.** Le code WRITE de DT7 est `1 AAAA 011`. Les cinq premières cases reçoivent **`1 0 1 1 0`**. Les trois bits `011` sont déjà tracés. Pour les 16 cases suivantes, la valeur de 4 mm exprimée en centièmes de millimètre donne

$$
400=256+128+16.
$$

Les bits $D_8$, $D_7$ et $D_4$ valent 1. Tous les autres valent 0. L’écriture binaire usuelle est `0000 0001 1001 0000`. Le chronogramme commence la donnée par le poids faible, de sorte que le transfert se lit ainsi.

```text
Coups SK       1   2 à 5   6 à 8   9 à 12  13 à 16  17 à 20  21 à 24
Champ        début adresse  WRITE   D0…D3   D4…D7   D8…D11  D12…D15
DI             1    0110     011     0000    1001    1000    0000
```

**Chronogramme n° 2.** L’instruction STO transfère la RAM vers l’EEPROM. Son format est `1 XXXX 001`. Les trois cases sous $I_2$, $I_1$ et $I_0$ reçoivent **`0 0 1`**. On peut prendre les quatre bits indifférents à zéro, ce qui donne par exemple `10000001`. Aucune donnée supplémentaire n’est à transmettre.

CE reste au niveau haut durant les 24 coups d’horloge de la première trame et les 8 de la seconde. Il redescend entre les trames et après la seconde. L’écriture doit être autorisée au préalable, au besoin par une trame WREN séparée, `1 XXXX 100`.

> [!METHODE]
> Pour contrôler le sens de transmission, numéroter les cases de données à partir de zéro. Dans `0000 1001 1000 0000`, les trois 1 sont aux indices 4, 7 et 8. Relire l’ensemble de la trame à l’envers modifierait aussi l’instruction.

## Activité 2 — Module d’entraînement de la bande de composants CMS

On part de l’avance demandée à la bande pour remonter jusqu’au moteur. On vérifie ensuite comment commander, surveiller et positionner les organes de la transmission.

**Rappel de cours.** Le rapport de transmission relie des vitesses. Le rendement relie des puissances. Dans un mécanisme sans glissement, les nombres de dents imposent les vitesses, tandis que les pertes augmentent le couple à fournir à l’entrée.

### Q7

> [!INDICATION]
> Suivre les trois schémas de TD4 et TD5 en partant de la roue à picots. Chercher un contact où l’effort exercé en sortie peut être équilibré par le frottement.

#### Solution

La séparation de l’opercule tire sur la bande. Cette traction peut faire tourner la roue à picots et tendre à entraîner le moteur depuis la sortie.

Dans la solution 1, les renvois sont réalisés par des couples coniques. La solution 3 associe des engrenages droits et un couple conique. Ces dispositions transmettent le mouvement dans les deux sens entre entrée et sortie, même avec une réduction importante.

La **solution 2** comporte une roue et une vis sans fin. Le moteur entraîne la vis, qui fait tourner la roue. Lorsque la roue tend à entraîner la vis, le frottement peut empêcher le mouvement si l’inclinaison du filet est suffisamment faible. C’est la solution qui permet d’assurer la fonction FT133 de DT3. La condition quantitative reste à vérifier.

### Q8

> [!INDICATION]
> Repérer dans DT6 la ligne des deux matériaux et la colonne correspondant à l’état des surfaces. La ligne d’en-tête précise la relation entre le coefficient recherché et l’angle.

#### Solution

La vis est en acier, la roue en bronze et le contact graissé. La colonne « Frottement, lubrifié » donne 0,09. Le coefficient d’adhérence lubrifiée de 0,10 appartient à une autre colonne.

La définition de l’angle de frottement s’écrit

$$
\tan\varphi=f.
$$

En mode degrés, on calcule

$$
\varphi=\arctan(0{,}09)
$$

$$
\boxed{\varphi\simeq5{,}14^\circ}
$$

L’angle d’hélice de la roue vaut 5°, valeur strictement inférieure aux 5,14° obtenus. On vérifie donc le critère de TD5.

$$
\beta_R<\varphi
$$

**La transmission est irréversible dans les conditions du sujet.**

> [!PIEGE]
> Un arrondi au degré ramènerait les deux angles à 5°. Pour garder la précision, on peut comparer directement le coefficient à la tangente de 5°, qui vaut environ 0,08749. L’écart reste faible avec les valeurs indicatives de DT6.

### Q9

> [!INDICATION]
> Écrire le nombre de secondes contenues dans l’intervalle de temps auquel se rapporte la cadence annoncée.

#### Solution

La cadence maximale $N_h$ représente 40 000 composants en une heure. Une heure comporte 60 fois 60 secondes. Le débit moyen de composants par seconde vaut

$$
N_c=\frac{N_h}{3\,600}
$$

$$
N_c=\frac{40\,000}{3\,600}\ \mathrm{s^{-1}}
$$

$$
\boxed{N_c\simeq11{,}11\ \text{composants par seconde}}
$$

Un résultat non entier est normal pour un débit moyen. Le temps disponible par composant est de 90 ms.

### Q10

> [!INDICATION]
> Imaginer une marque sur la bande. De combien se déplace-t-elle chaque fois qu’une nouvelle alvéole arrive sous la pince ?

#### Solution

La durée séparant deux prises est $1/N_c$. Pendant cette durée la bande parcourt un pas $p$ de 4 mm. Le quotient de la distance par cette durée donne

$$
V_{\mathrm{bande}}=pN_c.
$$

On conserve la fraction exacte de Q9 pour le calcul.

$$
V_{\mathrm{bande}}=4\times\frac{40\,000}{3\,600}\ \mathrm{mm\,s^{-1}}
$$

$$
\boxed{V_{\mathrm{bande}}\simeq44{,}44\ \mathrm{mm\,s^{-1}}}
$$

Pour les calculs de puissance, on utilisera 0,04444 m/s. TD7 assimile l’avance à une translation uniforme sur cette étape de l’étude.

### Q11

> [!INDICATION]
> Identifier le rayon du point de contact et écrire la vitesse tangentielle d’un point d’un solide en rotation. Exploiter les perforations de la bande.

#### Solution

Les ergots solidaires de la roue entraînent la bande sans glissement. Au contact, la vitesse périphérique égale celle de la bande. Le rayon $R$ est la moitié du diamètre de 57 mm indiqué dans TD6, soit 28,5 mm.

$$
V_{\mathrm{bande}}=R\,\omega_{\mathrm{picots}}
$$

$$
\omega_{\mathrm{picots}}=\frac{2V_{\mathrm{bande}}}{D}
$$

En conservant les millimètres au numérateur et au dénominateur, on obtient

$$
\boxed{\omega_{\mathrm{picots}}\simeq1{,}559\ \mathrm{rad\,s^{-1}}}.
$$

> [!METHODE]
> Un tour de roue fait avancer la bande de la circonférence, environ 179 mm. Une vitesse de 44,4 mm/s correspond donc à peu près à un quart de tour par seconde, ce qui confirme l’ordre de grandeur.

### Q12

> [!INDICATION]
> Sur le schéma de TD6, regrouper les pièces solidaires avant d’écrire les rapports élémentaires. Identifier ce qui joue le rôle du nombre de dents sur une vis sans fin.

#### Solution

Le pignon 1 est sur l’arbre moteur SE2. En un tour du pignon, 12 dents défilent au contact de la roue 2 à 18 dents. En valeurs absolues,

$$
\frac{\omega_2}{\omega_m}=\frac{12}{18}.
$$

La vis 3 est solidaire de la roue 2 au sein de SE3. Un tour de cette vis à un filet fait progresser la roue 4 d’une dent sur 60.

$$
\frac{\omega_4}{\omega_3}=\frac{1}{60}
$$

La roue 4 et la roue à picots appartiennent toutes deux à SE4. Le rapport global sortie sur entrée vaut donc

$$
r_g=\frac{Z_1}{Z_2}\frac{Z_{\mathrm{vis}\,3}}{Z_4}
$$

$$
\boxed{r_g=\frac{1}{90}}
$$

Il faut **90 tours moteur pour un tour de la roue à picots**. Le rapport est donné en modules, les deux axes extrêmes étant perpendiculaires.

### Q13

> [!INDICATION]
> Déterminer quel arbre tourne le plus vite. Une fois la vitesse du moteur exprimée en radians par seconde, convertir les radians en tours puis les secondes en minutes.

#### Solution

On connaît la vitesse de sortie. Pour remonter au moteur, il faut diviser par le rapport de Q12.

$$
\omega_m=\frac{\omega_{\mathrm{picots}}}{r_g}
$$

$$
\omega_m\simeq140{,}35\ \mathrm{rad\,s^{-1}}
$$

Un tour représente $2\pi$ radians. Le nombre de tours parcourus en 60 secondes est

$$
N_m=\frac{60\,\omega_m}{2\pi}
$$

$$
\boxed{N_m\simeq1\,340\ \mathrm{tr\,min^{-1}}}.
$$

> [!METHODE]
> Retrouver le pas de TD7 à partir du diamètre. Un tour moteur donne un quatre-vingt-dixième de tour de roue, donc une avance de $\pi D/90$, soit 1,99 mm. En utilisant directement les 2 mm nominaux par tour, on trouverait environ 1 333 tr/min. Le faible écart provient de l’arrondi de l’avance par tour.

### Q14

> [!INDICATION]
> Suivre la puissance depuis l’arbre moteur jusqu’à la bande. Cocher sur TD6 chaque passage par un guidage, y compris ceux qui ne figurent pas dans les rectangles de la chaîne d’énergie.

#### Solution

**Rappel de cours.** Le rendement d’un organe est le quotient de sa puissance utile par sa puissance reçue. Pour des organes en série, la puissance qui sort de l’un entre dans le suivant. Le produit des rendements élimine les puissances intermédiaires.

```text
Engrenage parallèle 1–2         0,90
Guidage L1 de SE3               0,95
Vis 3 et roue 4                 0,50
Guidage L2 de SE4               0,95
Entraînement de la bande        0,90
```

Les deux guidages distincts possèdent le même rendement $\eta_4$. Ainsi,

$$
\eta_g=\eta_1\eta_2\eta_3\eta_4^2
$$

$$
\eta_g=0{,}9\times0{,}5\times0{,}9\times0{,}95^2
$$

$$
\boxed{\eta_g\simeq36{,}55\,\%}.
$$

Ce rendement porte sur la transmission mécanique, de l’arbre moteur à la bande. Il suffit pour calculer le couple demandé à l’arbre.

### Q15

> [!INDICATION]
> Partir de la force de traction et de la vitesse de la bande. En remontant vers l’arbre moteur, la puissance à fournir doit tenir compte des pertes.

> [!INDICATION]
> Identifier la vitesse angulaire à associer au couple recherché. Vérifier que les unités du produit donnent des watts.

#### Solution

En translation, la puissance d’une force parallèle à la vitesse est le produit de leurs intensités. Avec 4 N et une vitesse de 0,04444 m/s,

$$
P_{\mathrm{bande}}=F_{\mathrm{bande}}V_{\mathrm{bande}}
$$

$$
P_{\mathrm{bande}}\simeq0{,}1778\ \mathrm W.
$$

Pour compenser les pertes, le moteur fournit une puissance mécanique supérieure.

$$
P_m=\frac{P_{\mathrm{bande}}}{\eta_g}
$$

$$
P_m\simeq0{,}4864\ \mathrm W
$$

Sur l’arbre moteur, la puissance vaut $C_m\omega_m$. D’où

$$
C_m=\frac{F_{\mathrm{bande}}V_{\mathrm{bande}}}{\eta_g\omega_m}
$$

$$
C_m\simeq0{,}003465\ \mathrm{N\,m}
$$

$$
\boxed{C_m\simeq3{,}47\ \mathrm{mN\,m}}.
$$

> [!METHODE]
> On peut refaire le calcul sans utiliser la cadence. Le couple utile équivalent à la périphérie est le produit de 4 N par 28,5 mm, soit 114 N·mm. En le multipliant par $r_g/\eta_g$, on retrouve 3,47 N·mm à l’arbre. Le newton-millimètre et le millinewton-mètre représentent le même couple.

### Q16

> [!INDICATION]
> Repérer sur DT8 les deux échelles d’abscisses. Choisir celle correspondant à la grandeur calculée en Q15 et identifier le sens de la zone colorée dans la légende.

#### Solution

Sur l’abaque de DT8, on repère **3,47 mN·m** sur l’axe $M$ du couple. On monte verticalement jusqu’à l’horizontale issue de **1 340 tr/min** sur l’axe $n$. Le point ainsi placé est dans la zone rouge « Continuous operation ». À cette faible vitesse, la limite de couple lue sur la frontière est supérieure à 4 mN·m.

**Le RE016 convient pour le fonctionnement permanent calculé.** La puissance mécanique de 0,486 W est également inférieure aux 4,5 W indiqués. L’hypothèse de TD7 écarte les accélérations et freinages. La conclusion concerne donc le fonctionnement à vitesse constante.

> [!PIEGE]
> Une puissance faible peut correspondre à un couple élevé si la vitesse est faible. La comparaison à la seule puissance nominale laisserait de côté la limite thermique visible sur le diagramme.

### Q17

> [!INDICATION]
> Séparer les deux moitiés de U3 sur DR4. D’un côté, alimenter une diode en continu. De l’autre, obtenir sur P1.3 une tension définie même quand le phototransistor est bloqué.

#### Solution

**Rappel de cours.** Une fourche optique associe un émetteur lumineux et un phototransistor. La partie pleine du disque interrompt le faisceau. La fente le laisse parvenir au récepteur une fois par tour.

Le schéma de TD9 identifie l’anode, la cathode, le collecteur et l’émetteur. Sur DR4, les quatre broches se raccordent ainsi.

- **Diode émettrice.** La broche 1 est l’anode, reliée au $+V$ par R6. La broche 2 est la cathode, reliée au 0 V.
- **Phototransistor.** Le collecteur, broche 4, rejoint P1.3 et la borne inférieure de R5. La borne supérieure de R5 est au $+V$. L’émetteur, broche 3, est au 0 V commun à U3 et CI1.

```text
+V ── R6 ── 1 ── diode émettrice ── 2 ── 0 V
                        ⇣ lumière
+V ── R5 ──┬── 4 ── phototransistor ── 3 ── 0 V
           └── P1.3
```

R6 limite le courant dans la diode. Quand le disque masque le faisceau, R5 ramène le collecteur au niveau haut. Lorsque la fente arrive, le phototransistor éclairé conduit et abaisse le potentiel du collecteur. **Le passage de la fente produit une impulsion basse sur P1.3.**

> [!METHODE]
> Pour vérifier une sortie à collecteur ouvert, représenter successivement le transistor par un circuit ouvert puis par un interrupteur fermé entre collecteur et émetteur. Le premier dessin explique le rôle de la résistance de rappel.

### Q18

> [!INDICATION]
> Comparer séparément les tensions et les courants de DT8. Distinguer la limite d’une broche de celle d’un port complet.

#### Solution

Le microcontrôleur fournit l’ordre logique et le moteur appelle l’énergie nécessaire au mouvement. Les chiffres de DT8 permettent de vérifier si une connexion directe serait possible.

- **Tension.** Le RE016 demande 24 V nominaux. L’alimentation de l’AT89C52 est limitée à 6,6 V et son niveau haut de sortie indiqué est de 2,4 V.
- **Courant.** Le moteur absorbe 23 mA à vide, 299 mA en charge et 2 A au blocage. Les limites du microcontrôleur sont de 10 mA par broche et de 15 mA pour l’ensemble du port 1.

Le courant à vide dépasse déjà la limite d’une broche. En charge, le moteur demande environ 30 fois cette limite. Les 24 V du moteur dépassent aussi la tension maximale de 7 V indiquée pour une broche par rapport à la masse.

**FP13 est indispensable.** Ses composants de puissance commutent l’alimentation du moteur sur ordre de FP12. Les diodes offrent un chemin au courant inductif lors des commutations.

### Q19

> [!INDICATION]
> Reprendre les trois phases de DT9, en particulier ce qui se produit juste après le dépassement. Examiner les polarités que chacune des structures de TD9 permet d’appliquer entre les deux bornes du moteur.

#### Solution

La première impulsion fait avancer la bande. À la coupure, la came dépasse légèrement sa position de référence. La deuxième impulsion doit faire tourner le moteur en sens inverse jusqu’à l’appui de la came contre le pion.

La **structure n° 1** est un pont en H. Les repères suivants sont ceux de TD9.

```text
Première diagonale   +V → Q3 → moteur de gauche à droite → Q2 → 0 V
Autre diagonale      +V → Q4 → moteur de droite à gauche → Q1 → 0 V
```

Ces deux diagonales imposent des tensions de signes opposés. La structure n° 2 comporte un interrupteur unique et une diode de roue libre. Elle permet la marche et la coupure dans un seul sens d’entraînement.

Ce choix porte sur le principe du pont. Pour alimenter le moteur sous 24 V, la commande des transistors du haut doit aussi adapter les niveaux logiques du microcontrôleur.

> [!PIEGE]
> L’irréversibilité de Q8 empêche la roue de remonter la chaîne jusqu’à la vis. Le moteur, lui, peut entraîner la vis dans les deux sens. Pour inverser la commande du pont, on coupe d’abord la diagonale active afin d’éviter de fermer simultanément les deux interrupteurs d’un même bras.

### Q20

> [!INDICATION]
> Sur DR4, partir du sens du courant dans R50. Repérer la borne dont le potentiel augmente lorsque le moteur force.

> [!INDICATION]
> Pour choisir les entrées de U1:A, raisonner au-delà du seuil et déterminer le signe que doit prendre la différence des tensions d’entrée pour obtenir NL1.

#### Solution

**Rappel de cours.** Un amplificateur linéaire intégré employé en comparateur compare ses tensions d’entrée. La sortie va vers le niveau haut quand la tension de l’entrée non inverseuse dépasse celle de l’entrée inverseuse.

On relie les trois fonctions du schéma de DR4.

```text
Fs151    retour du courant de FP14
                       │
                       ├── U_R50 ────── 3 (+) de U1:A
                      R50
                       │
                      0 V

Fs152                 +5 V
                       │
                      R51
                       │
                       ├── U_ref ────── 2 (−) de U1:A
                      R52
                       │
                      0 V

Fs153    U1:A alimenté par 4 au +5 V et 11 au 0 V
         sortie 1 ─── U_surcharge ───→ FP12
```

- **Fs151** fait passer le courant moteur dans R50, de 0,47 Ω et 1 W. La tension mesurée au-dessus de R50 croît avec le courant.
- **Fs152** produit une tension fixe au milieu du pont. R51 est du côté du +5 V et R52, de 22 kΩ, du côté de la masse.
- **Fs153** reçoit la mesure sur la broche 3 et la référence sur la broche 2. Les deux branches utilisent la même masse.

Le franchissement du seuil dans le sens croissant produit donc **NL1 sur la broche 1**. FP12 peut alors arrêter le pilotage.

> [!METHODE]
> Tester le câblage moteur à l’arrêt sans courant. La mesure vaut zéro et la référence est positive. La sortie doit être basse. En inversant les deux entrées, on signalerait à tort un défaut dans ce cas.

### Q21

> [!INDICATION]
> Repérer sur DT8 la situation mécanique pour laquelle la vitesse du rotor est nulle malgré la commande. Appliquer à ce courant le pourcentage de TD10.

#### Solution

DT8 distingue le courant en charge de 0,299 A et le **courant de blocage de 2 A**. Un composant tombé dans le mécanisme peut immobiliser la transmission. La protection doit intervenir avant d’atteindre le courant de blocage.

$$
I_{\mathrm{surcharge}}=0{,}60\,I_{\mathrm{blocage}}
$$

$$
\boxed{I_{\mathrm{surcharge}}=1{,}20\ \mathrm A}
$$

Cette valeur est le seuil demandé pour les calculs de Q22 à Q24. Le choix d’une résistance normalisée modifiera légèrement le seuil réel du modèle.

### Q22

> [!INDICATION]
> Lire séparément les deux inscriptions de R50 sur DR4. Calculer la puissance dissipée par effet Joule en utilisant le courant du cas demandé.

#### Solution

Le marquage de R50 associe une résistance de 0,47 Ω et une puissance admissible de 1 W. La puissance dissipée par une résistance parcourue par un courant continu est le produit de sa résistance par le carré du courant.

$$
P_{50}=R_{50}I_{\mathrm{surcharge}}^2
$$

$$
P_{50}=0{,}47\times1{,}20^2\ \mathrm W
$$

$$
\boxed{P_{50}=0{,}6768\ \mathrm W}
$$

Le calibre de 0,5 W serait dépassé. **La puissance nominale de 1 W portée sur DR4 convient à la surcharge étudiée.**

> [!PIEGE]
> Si le courant restait à 2 A, la dissipation atteindrait 1,88 W. Le calcul précédent justifie la résistance au seuil d’intervention. Il suppose que la commande coupe effectivement l’entraînement en cas de défaut.

### Q23

> [!INDICATION]
> Reprendre la branche Fs151 et choisir la borne de référence de la mesure. Utiliser la loi d’Ohm.

#### Solution

Le courant entre par le haut de R50 et la borne inférieure est à la masse. Avec le sens de la flèche de DR4, la tension est positive.

$$
U_{R50}=R_{50}I_{\mathrm{surcharge}}
$$

$$
\boxed{U_{R50}=0{,}564\ \mathrm V}
$$

C’est la tension à reproduire sur l’entrée de référence au seuil souhaité. En multipliant 0,564 V par 1,20 A, on retrouve les 0,6768 W de Q22.

### Q24

> [!INDICATION]
> Écrire la loi du diviseur avec la résistance reliée à la masse au numérateur. Multiplier par le dénominateur avant d’isoler la résistance inconnue.

#### Solution

Le pont de Fs152 est alimenté sous 5 V. On néglige le courant qui entre dans le comparateur. Les résistances R51 et R52 sont donc traversées par le même courant. On a

$$
U_{\mathrm{ref}}=U_{\mathrm{alim}}\frac{R_{52}}{R_{51}+R_{52}}.
$$

Au seuil de basculement, on fixe la référence à la tension de Q23. On isole d’abord la résistance totale du diviseur.

$$
R_{51}+R_{52}=\frac{U_{\mathrm{alim}}R_{52}}{U_{\mathrm{ref}}}
$$

$$
R_{51}=R_{52}\left(\frac{U_{\mathrm{alim}}}{U_{\mathrm{ref}}}-1\right)
$$

Comme R52 vaut 22 kΩ, on peut effectuer tout le calcul en kiloohms.

$$
R_{51}=22\left(\frac{5}{0{,}564}-1\right)\mathrm{k\Omega}
$$

$$
\boxed{R_{51}\simeq173{,}04\ \mathrm{k\Omega}}
$$

> [!METHODE]
> La référence représente un peu plus du dixième de l’alimentation. La résistance du bas doit donc représenter un peu plus du dixième de la résistance totale. Ce contrôle permet de détecter une inversion de R51 et R52.

### Q25

> [!INDICATION]
> Encadrer le résultat de Q24 entre les valeurs de la bonne décennie E12. Pour chaque voisine, examiner dans quel sens se déplace le courant de déclenchement.

#### Solution

La série E12 fournit ici 150 kΩ et 180 kΩ. Augmenter R51 réduit la référence et avance le déclenchement. En combinant le diviseur et la loi d’Ohm au seuil, on obtient

$$
I_{\mathrm{seuil}}=\frac{U_{\mathrm{alim}}R_{52}}{R_{50}(R_{51}+R_{52})}.
$$

```text
R51        Référence nominale    Courant de déclenchement
150 kΩ          0,640 V                    1,36 A
180 kΩ          0,545 V                    1,16 A
```

On choisit **R51 de 180 kΩ**. C’est la valeur la plus proche de 173,04 kΩ. Elle déclenche légèrement avant les 1,20 A visés. Ce contrôle porte sur les valeurs nominales, les tolérances des composants n’étant pas précisées.

### Q26

> [!INDICATION]
> Identifier les deux couples de pièces en prise sur TD6. Distinguer les nombres de dents du mécanisme et ceux qui illustrent la relation générale sur DT10.

> [!INDICATION]
> Pour le second étage, repérer quel angle figure dans les deux dénominateurs de la formule encadrée. Vérifier que la calculatrice travaille en degrés.

#### Solution

**Engrenage parallèle.** Pour une roue droite de module $m$ et de $Z$ dents, le diamètre primitif est $mZ$. Le pignon 1 et la roue 2 ont des diamètres primitifs de 6 et 9 mm. Pour une denture extérieure, la distance entre axes est la somme des rayons primitifs.

$$
a_1=\frac{m(Z_1+Z_2)}{2}
$$

$$
a_1=\frac{0{,}5(12+18)}{2}\ \mathrm{mm}
$$

$$
\boxed{a_1=7{,}50\ \mathrm{mm}}
$$

**Roue et vis sans fin.** Les angles d’hélice de la roue et de la vis sont complémentaires, respectivement 5° et 85°. Pour employer le module réel de 0,5 mm avec l’angle de la roue, DT10 donne

$$
a_2=\frac{m_n}{2}\left(\frac{Z_v}{\sin\beta_R}+\frac{Z_R}{\cos\beta_R}\right).
$$

La vis compte un filet et la roue 60 dents. Les deux diamètres primitifs valent respectivement environ 5,74 mm et 30,11 mm.

$$
a_2=\frac{0{,}5}{2}\left(\frac{1}{\sin5^\circ}+\frac{60}{\cos5^\circ}\right)\mathrm{mm}
$$

$$
\boxed{a_2\simeq17{,}93\ \mathrm{mm}}
$$

> [!PIEGE]
> Le diamètre de 57 mm concerne la roue à picots. La roue 4 tourne à la même vitesse, mais possède son propre diamètre primitif. C’est ce dernier qui intervient dans l’entraxe avec la vis.

### Q27

> [!INDICATION]
> Repérer sur DR5 le seul point de la chaîne dont la position est déjà matérialisée. Partir de la tangence entre la bande et la roue à picots pour remonter la transmission.

> [!INDICATION]
> En vue de face, utiliser TD6 pour savoir quels axes sont au-dessus des autres. En vue de gauche, se demander lesquels apparaissent de bout et reporter les hauteurs par projection.

> [!INDICATION]
> Sur DT11, repérer les deux références du moteur et comparer l’épaisseur du disque à la largeur libre de la fourche. Rechercher séparément l’emplacement du pion dans DT9.

#### Solution

**1. Construire les trois niveaux.** Sur la vue de face de DR5, prendre $x$ horizontal vers la droite et $y$ vertical vers le haut. L’axe $z$ traverse la platine. Nommer $T$ le point d’entraînement déjà fléché. Pour faciliter le tracé, compter positivement les distances $d$ **vers le bas depuis la bande**, indépendamment de l’origine de la platine.

Le point de contact est au sommet de la roue à picots. Tracer sa verticale et y descendre d’un rayon. On obtient la trace de l’axe L2.

$$
d_{L2}=\frac{D}{2}
$$

La vis est située sous la roue 4. L’axe L1, commun à la roue 2 et à la vis, se situe donc plus bas que L2.

$$
d_{L1}=d_{L2}+a_2
$$

Le pignon moteur est au-dessus de la roue 2. Il faut remonter d’un entraxe $a_1$ pour placer le centrage S1.

$$
d_{S1}=d_{L1}-a_1
$$

```text
Repère    Sous la bande   Vue de face     Vue de gauche
L2 (z)      28,50 mm      Croix sous T    Horizontale
S1 (x)      38,93 mm      Horizontale     Croix sur le plan P1
L1 (x)      46,43 mm      Horizontale     Croix sous celle de S1
```

**2. Projeter les surfaces.** Le croquis suivant donne la disposition des deux vues. Les nombres sont les cotes de report en millimètres. Les signes + représentent des axes vus en bout. Les projections sont à tracer en grandeur réelle sur DR5.

```text
 d         Face                                     Gauche
 0       bande ───────────────────────── T ────      rainure
                                         ┆
             E2     L3                   ┆             E2
            ────     ┆          P1       ┆            ────
28,50                ┆           │       + L2        ─────── L2
                     ┆           │                      ┆ L3
38,93       disque  came ─── S1 ─┤ 1                    + S1
46,43                              2 ── vis ── L1       + L1
```

- **L2, pivot de SE4.** La croix fixe le centre commun de la roue 4 et de la roue à picots. Dans la vue de gauche, reporter l’horizontale de ce centre. La roue à picots doit passer au droit de la ligne des perforations de la bande.
- **L1, pivot de SE3.** Sur l’horizontale inférieure, la zone filetée doit passer sous la roue 4. Vers la gauche, la roue 2 doit se trouver dans le plan du pignon 1. La projection de l’axe sur la vue de gauche est dans la même verticale que celle du moteur pour la disposition de TD6.
- **E1, encastrement de SE1.** Le centrage cylindrique S1 de diamètre 5 mm impose l’axe moteur. Tracer seulement son axe. Le plan P1 est perpendiculaire à $x$, côté pignon. Il apparaît de chant par un trait vertical en face. En vue de gauche, représenter l’appui plan autour de la croix de S1. Le corps de largeur 15 mm occupe l’épaisseur de la platine. L’axe du moteur est à mi-largeur, soit 7,5 mm de chaque face latérale.
- **E2, encastrement de SE5.** À partir de P1, porter 54,70 mm vers la gauche pour atteindre la face extérieure du disque. Le disque de 1 mm a son plan médian à 54,20 mm de P1. Tracer un méplat fixe horizontal pour la patte de la fourche, les branches vers le disque. En centrant l’ouverture de 2 mm sur ce plan médian, il reste 0,50 mm de chaque côté. En vue de gauche, placer l’appui de sorte que le faisceau coupe la zone fendue du disque de diamètre 13,20 mm. Vérifier l’encombrement du capteur de 15 × 6 × 9 mm.
- **L3, pivot glissant de SE6.** En face, entre le disque et le carter, tracer la verticale du pion dans le plan de la came. En vue de gauche, placer sa projection verticale à l’aplomb de l’axe moteur. Le pion peut ainsi suivre la came sous l’action du ressort, puis faire butée au retour comme sur DT9.

**3. Contrôler le tracé.** L’enveloppe de la platine est de 185 × 67 × 15 mm. Réserver le débord du pignon de 7,80 mm à droite de P1 et la place du capteur à gauche du moteur. L’abscisse de P1 peut être choisie dans l’espace disponible en respectant l’alignement des dentures. La longueur entre roue 2 et vis 3 n’est pas cotée.

> [!METHODE]
> Inscrire les cotes à l’échelle 1:1 sur les deux vues orthogonales. La mention 1:2 de DR5 s’applique à la perspective. Pour vérifier le report, mesurer entre les niveaux de S1 et de L1, puis entre ceux de L1 et de L2. On doit retrouver les deux entraxes de Q26.

## Activité 3 — Module d’entraînement de l’opercule

Le FAST de DT12 distingue deux fonctions. FT423 supprime le glissement en serrant le film entre deux molettes. FT43 limite les à-coups en faisant varier la longueur de film disponible entre l’entraînement et le point de séparation.

**Rappel de cours.** Dans le plan, le moment d’une force par rapport à un point a pour intensité le produit de la force par la distance perpendiculaire du point à sa ligne d’action. Dans un équilibre statique, la somme algébrique des moments est nulle. Un pivot parfait ne transmet aucun couple autour de son axe.

### Q28

> [!INDICATION]
> Isoler le levier avec sa contre-molette. Dresser l’inventaire des actions extérieures, puis choisir un point de calcul qui élimine les deux composantes inconnues de la réaction du pivot.

> [!INDICATION]
> Prolonger la direction oblique indiquée sur DR6 jusqu’à la verticale du pivot. Repérer quelle composante de l’action en B crée un moment lorsqu’on utilise la cote de 18 mm.

#### Solution

On néglige le poids de l’ensemble. Sur DR6, il faut représenter **trois actions** sur le solide isolé.

- **En A**, le pivot parfait exerce une réaction de deux composantes inconnues dans le plan.
- **En B**, la réaction de contact de 20 N est orientée vers le haut et la gauche, à 31° de la verticale.
- **En C**, le ressort comprimé pousse verticalement vers le haut, à droite de A.

Le film et la molette repoussent la contre-molette. La force dessinée sur le levier est donc opposée à la force de pincement que celui-ci exerce au contact.

```text
                      24 mm
             A ───────────────── C ↑ poussée du ressort
             │ ↘ réaction du pivot
       18 mm │
          ↖  │
           ╲ │
            ╲│
             B   contact de 20 N à 31° de la verticale
```

La ligne d’action du contact coupe la verticale de A à 18 mm sous A. À cette intersection, on décompose l’action en deux forces. La composante verticale passe par A et son moment y est nul. La composante horizontale vaut en module $F_{\mathrm{presseur}}\sin31^\circ$. On peut aussi utiliser directement le bras de levier perpendiculaire.

$$
d_B=18\sin31^\circ\ \mathrm{mm}
$$

$$
d_B\simeq9{,}27\ \mathrm{mm}
$$

La réaction en A n’a pas de moment en A. Avec le sens antihoraire positif, le ressort tend à faire tourner le levier en sens positif et le contact en sens négatif. L’équilibre des moments, en N·mm, s’écrit

$$
24F_{\mathrm{ressort}}-18F_{\mathrm{presseur}}\sin31^\circ=0.
$$

$$
F_{\mathrm{ressort}}=\frac{18\times20\sin31^\circ}{24}\ \mathrm N
$$

$$
\boxed{F_{\mathrm{ressort}}\simeq7{,}73\ \mathrm N}.
$$

La réaction du pivot équilibre la somme des deux forces. Sur DR6, sa flèche part de A vers la droite et le bas. Elle compense les 10,30 N de la composante horizontale du contact et les 24,87 N de poussée verticale totale.

> [!PIEGE]
> La cote de 18 mm est verticale et la force est oblique. Utiliser 18 mm comme bras de levier reviendrait à supposer la force horizontale. DR6 porte la mention « Figure non à l’échelle ». Seules les cotes et la direction indiquée permettent le calcul.

### Q29

> [!INDICATION]
> Remplacer le ressort en C par un ressort monté sur le pivot. Rechercher quelle grandeur doit rester identique pour que le serrage en B reste le même.

#### Solution

Le ressort de torsion est monté en A. Il doit faire tourner le levier dans le même sens que la poussée verticale appliquée à droite de A. Avec une distance horizontale $h$ de 24 mm, le couple à reproduire est

$$
C_A=F_{\mathrm{ressort}}h.
$$

En reprenant l’expression de Q28 avant arrondi, on trouve

$$
C_A=18\times20\sin31^\circ\ \mathrm{N\,mm}
$$

$$
\boxed{C_A\simeq185{,}4\ \mathrm{N\,mm}}.
$$

Le couple agit dans le **sens antihoraire** de DR6. Il vaut environ 0,185 N·m. La réaction en A peut changer lors du remplacement du ressort puisque la poussée en C disparaît.

Pour la suite, TD14 demande de prendre **8 N** pour la force du ressort. Le couple de dimensionnement correspondant vaut alors

$$
C_{\mathrm{dim}}=8\times24\ \mathrm{N\,mm}
$$

$$
\boxed{C_{\mathrm{dim}}=192\ \mathrm{N\,mm}}.
$$

> [!METHODE]
> Refaire le calcul des moments à partir du seul contact en B constitue un contrôle. Le couple du ressort de torsion doit équilibrer celui de cette action. Une force appliquée en C et un couple appliqué en A ont ici le même effet sur la rotation du levier.

### Q30

> [!INDICATION]
> Lire les deux lois de raideur au bas de DT12. Associer à chaque déformation la grandeur mécanique qui lui correspond.

> [!INDICATION]
> Contrôler l’unité angulaire demandée pour le ressort de torsion et reprendre la valeur imposée sur TD14 pour le dimensionnement.

#### Solution

**Ressort de compression.** Dans le modèle linéaire de DT12, l’effort est proportionnel à la flèche. Le ressort doit fournir 8 N avec une flèche de travail de 10 mm.

$$
K_1=\frac{F_{\mathrm{ressort}}}{f}
$$

$$
\boxed{K_1=0{,}80\ \mathrm{N\,mm^{-1}}}
$$

**Ressort de torsion.** Le couple est proportionnel à la déformation angulaire. L’angle d’enroulement de 22° doit être exprimé en radians.

$$
\alpha=\frac{22\pi}{180}\ \mathrm{rad}
$$

$$
\alpha\simeq0{,}38397\ \mathrm{rad}
$$

Avec le couple équivalent à l’effort conventionnel de 8 N,

$$
K_2=\frac{C_{\mathrm{dim}}}{\alpha}
$$

$$
K_2=\frac{192}{22\pi/180}\ \mathrm{N\,mm\,rad^{-1}}
$$

$$
\boxed{K_2\simeq500\ \mathrm{N\,mm\,rad^{-1}}}
$$

La valeur de 500 N·mm par radian correspond à 0,500 N·m par radian. Si l’on applique la consigne de 8 N au seul ressort de compression et que l’on reprend pour la torsion le couple de 185,4 N·mm calculé en Q29, la même loi donne **483 N·mm par radian**. Le premier choix applique la même charge de dimensionnement aux deux solutions.

> [!PIEGE]
> Diviser le couple par 22 donnerait une raideur par degré. Pour contrôler l’unité et la conversion, multiplier la raideur annoncée par 0,384 rad. On doit retrouver le couple utilisé pour la dimensionner.

### Q31

> [!INDICATION]
> Superposer mentalement F et F′ sur les deux vues de TD15. Observer quelle coordonnée du centre du galet varie et dans quel sens le film tire sur le galet.

> [!INDICATION]
> Distinguer le guidage du support et la rotation propre du galet. Placer la cible du capteur sur une pièce dont le déplacement informe directement sur la tension.

#### Solution

La position de référence est celle du point fixe I. Le centre du galet est à 15 mm sous I en position basse F et à 5 mm sous I en position haute F′. La course utile à prévoir vaut

$$
\Delta l=d_F-d_{F'}
$$

$$
\boxed{\Delta l=10\ \mathrm{mm}}.
$$

**Proposition à reporter dans le cadre de DR7.** Le galet est porté par un coulisseau à déplacement vertical. Un ressort comprimé entre la platine et le coulisseau le pousse vers le bas. Un drapeau solidaire du coulisseau se déplace devant un capteur optique de position fixé à la platine.

```text
                        Platine fixe
                   ──────────┬──────────
                            /\/\   ressort préchargé
                             ↓
       guide fixe      ║ coulisseau ║── drapeau ↕ [capteur fixe]
                       ║     │      ║
  vers les molettes          │                vers I
                     ╲       │       ╱
                      ╲      │      ╱
                       ╲   ( ⊙ )   ╱   galet libre en rotation
                        ╲___╰─╯___╱
                          opercule
```

1. Tracer une **glissière verticale** entre la platine et le tendeur sur l’axe déjà dessiné. Le centre du galet peut ainsi aller de F à F′.
2. Au centre du galet, dessiner un **pivot d’axe perpendiculaire au dessin** entre le galet et le tendeur. Le galet tourne librement au défilement de l’opercule.
3. Placer le **ressort de compression** entre l’appui fixe supérieur et le coulisseau. Il compense la traction vers le haut des deux brins de film.
4. Repérer la **zone de détection** le long des 10 mm parcourus par le drapeau. Le capteur de position fixé sur la platine mesure sa hauteur pour commander la vitesse de récupération.

Le film passe **sous le galet**. Quand la bande avance et libère du film, le galet descend. Le trajet entre I et les molettes s’allonge et absorbe l’excédent. Quand les molettes récupèrent du film, le galet remonte.

- En F, le film est détendu. La commande augmente la vitesse de récupération.
- En F′, le film est tendu. La commande ralentit ou arrête la récupération.

La régulation ramène ainsi le galet vers une position intermédiaire. Le ressort de ce tendeur assure FT43. Les raideurs de Q30 concernent le pincement FT423.

> [!METHODE]
> Pour vérifier le sens de la régulation, imaginer que le moteur de récupération tire trop vite. Le galet remonte et le capteur doit alors faire diminuer la vitesse commandée. Une augmentation de vitesse amplifierait la tension initiale.

## Bilan

Trois vérifications permettent de retrouver les principaux résultats sans reprendre tous les calculs.

- **Tester une commande par ses états extrêmes.** Un appui jaune prolongé doit compter une fois. Sur la fourche, masquer le faisceau doit ramener P1.3 au niveau haut. Dans le comparateur, un courant nul doit laisser la sortie basse.
- **Remonter la transmission depuis le mouvement utile.** Le rapport de 1/90 donne environ 2 mm par tour moteur. Les deux guidages interviennent dans le rendement de 36,55 %. Le couple de 3,47 mN·m à 1 340 tr/min place le point dans la zone continue. Pour l’implantation, repartir du même contact avec la bande et reporter les entraxes de 7,50 et 17,93 mm.
- **Contrôler un équilibre par les moments.** Les 20 N du contact agissent avec un bras de levier de 9,27 mm. L’effort du ressort agit avec un bras de 24 mm. Les deux moments se compensent. En conservant 8 N pour dimensionner les ressorts, on retrouve 0,80 N/mm en compression et 500 N·mm par radian en torsion.

Pour reprendre le sujet sans aide, les exercices les plus utiles sont de remplir DR3 à partir des seuls indices des bits, de retrouver le seuil de 1,16 A après choix de R51, puis de redessiner sur DR7 les positions du galet aux deux limites de sa course.
