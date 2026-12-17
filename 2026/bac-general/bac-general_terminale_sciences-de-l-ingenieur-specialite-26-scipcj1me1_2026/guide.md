# Bac général Terminale — Sciences de l'ingénieur (spécialité) — 26-SCIPCJ1ME1 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/de370d71eb98a3c6626a50a988aebc7bb2fe38b3#diff-dae03b7ebf1535ea2b2c30ab1971e6cd032e4ae44da63a0adff2f9f562d62e69) |

## Présentation du sujet

L’épreuve de 3 h 30 demande de traiter les deux parties sur des copies séparées. Le sujet prévoit 2 h 30 pour les sciences de l’ingénieur et 1 h pour les sciences physiques. La calculatrice en mode examen ou sans mémoire est autorisée. Les documents réponses DR1 à DR3, où figurent notamment deux programmes et un chronogramme, sont à rendre.

Dans la première partie, le catamaran passe de la flottaison au vol grâce à la portance de ses foils. On étudie successivement ce changement de régime et la stabilisation du vol, l’autonomie et la mesure de charge, puis le codage et la transmission de la direction. Les relevés des figures 3 et 12 donnent rapidement plusieurs exigences chiffrées. Garder du temps pour les documents réponses, en particulier pour vérifier le sens de comptage et l’ordre des bits.

Les deux exercices de physique sont indépendants. Le premier fait passer d’un schéma de forces à l’exploitation de courbes expérimentales. Le second part d’un flux de conduction en watts et le relie à la variation d’énergie de l’air, exprimée en joules. La dernière question demande d’expliciter le système étudié et les puissances supposées constantes.

## Partie 1 — Sciences de l’ingénieur

**Catamaran électrique à foils**

## Sous-partie 1 — Capacité de vol du catamaran et stabilité

En mouvement rectiligne à vitesse constante, la résultante des forces est nulle. On peut projeter le bilan sur l’axe vertical pour étudier la sustentation du catamaran. À vitesse relative donnée, la portance de chaque foil est proportionnelle à sa surface et à son coefficient de portance. Pour le réglage du vol, on compare sur une courbe la cote finale à la consigne et on examine la réponse pendant la montée. L’altitude du foil et l’assiette du bateau peuvent varier de manière distincte.

### Q1.1

> [!INDICATION]
> Repérer dans le diagramme la case de vitesse de déjaugeage et celle des masses. Appliquer la conversion du nœud, puis passer des kilomètres par heure aux mètres par seconde.

#### Solution

La figure 3 annonce un déjaugeage à $8\ \mathrm{nd}$. On multiplie cette valeur par $1{,}852$ pour l’exprimer en kilomètres par heure, puis on la divise par $3{,}6$ pour l’exprimer en mètres par seconde.

$$
\boxed{V_\mathrm{annonce}\simeq4{,}12\ \mathrm{m\,s^{-1}}}
$$

La masse du bateau est de 100 kg et celle du pilote de 90 kg, soit une **masse totale de 190 kg**.

### Q1.2

> [!INDICATION]
> Isoler l’ensemble bateau et pilote. Repérer les points d’application du poids, des actions hydrodynamiques et de la poussée. Utiliser les axes dessinés sur le DR1.

> [!INDICATION]
> Projeter le bilan sur l’axe vertical et compter combien de foils contribuent de chaque côté du centre de gravité. Factoriser la vitesse au carré avant de résoudre.

#### Solution

Sur le DR1, l’axe $\vec x$ pointe vers l’avant, à gauche, et $\vec z$ vers le haut. On trace les actions suivantes sur l’ensemble formé par le bateau et son pilote.

$$
\begin{array}{c|l|c}
\text{Point} & \text{Action sur l’ensemble} & \text{Sens sur le DR1} \\ \hline
G & \text{Poids } \vec P & \downarrow\ (-\vec z) \\
A & \text{Portance des deux foils avant } 2\vec F_{z,\mathrm{avant}} & \uparrow\ (+\vec z) \\
A & \text{Traînée des deux foils avant } 2\vec F_{x,\mathrm{avant}} & \rightarrow\ (-\vec x) \\
B & \text{Portance du foil arrière } \vec F_{z,\text{arrière}} & \uparrow\ (+\vec z) \\
B & \text{Traînée du foil arrière } \vec F_{x,\text{arrière}} & \rightarrow\ (-\vec x) \\
C & \text{Poussée de l’eau sur l’hélice } \vec F_{\mathrm{eau}\to\mathrm{bateau}}\ (1\,200\ \mathrm N) & \leftarrow\ (+\vec x)
\end{array}
$$

Dans le modèle de vol coque hors de l’eau, les portances équilibrent le poids à vitesse constante. La projection du théorème de la résultante dynamique sur $\vec z$ donne

$$
2F_{z,\mathrm{avant}}+F_{z,\text{arrière}}-(m_B+m_P)g=0
$$

Chaque foil fournit une portance de norme $\frac12\gamma S C_z V^2$. On obtient

$$
\gamma C_z\left(S_\mathrm{avant}+\frac12 S_\text{arrière}\right)V_\text{déj}^{\,2}=(m_B+m_P)g
$$

$$
\boxed{V_\text{déj}=\sqrt{\frac{(m_B+m_P)g}{\gamma C_z\left(S_\mathrm{avant}+\frac12 S_\text{arrière}\right)}}}
$$

Avec $\gamma\simeq1{,}0\times10^3\ \mathrm{kg\,m^{-3}}$ pour l’eau et les données géométriques des foils, on trouve

$$
V_\text{déj}\simeq4{,}08\ \mathrm{m\,s^{-1}}
$$

$$
V_\text{déj}\simeq7{,}93\ \mathrm{nd}
$$

**Le résultat est cohérent avec le déjaugeage annoncé à 8 nœuds.**

> [!METHODE]
> Un bilan de forces commence par le choix du système. Les actions entre le bateau et son pilote sont internes à l’ensemble isolé. La projection retenue élimine la traînée et la poussée de propulsion, toutes deux horizontales, tout en conservant le poids et les portances.

### Q1.3

> [!INDICATION]
> Comparer la valeur finale de chacune des trois courbes à l’immersion de consigne donnée dans le texte. Repérer la courbe en tirets grâce à la légende.

> [!INDICATION]
> Examiner ensuite le voisinage du déjaugeage. La ligne horizontale à 0 m représente la surface et une cote négative correspond à un foil immergé.

#### Solution

**On choisit le correcteur 3.** Sur la figure 7, sa courbe en tirets rejoint la cote cible de $-0{,}30\ \mathrm m$ avec un transitoire peu oscillant. Le foil reste immergé. Le correcteur 1 fait franchir la surface au foil puis tend vers cette surface. Le correcteur 2 présente plusieurs oscillations et se stabilise vers $-0{,}35\ \mathrm m$, à une immersion supérieure à celle visée.

> [!METHODE]
> Pour comparer des correcteurs, lire à la fois la valeur finale et la réponse transitoire. Une courbe peut atteindre rapidement une consigne puis s’en écarter à cause des oscillations.

### Q1.4

> [!INDICATION]
> Pour deux variations de même signe, raisonner sur la variation de la somme des portances. Utiliser la première ligne du DR1 pour retrouver la convention de cote.

> [!INDICATION]
> Pour deux variations opposées, déterminer quel côté monte et quel côté descend. Comparer la rotation obtenue à la flèche positive du DR1.

#### Solution

Le signe d’immersion du DR1 suit la cote verticale. Lorsque les deux portances diminuent, le bateau descend, conformément au signe « − » déjà inscrit. Quand elles augmentent, le bateau monte et la variation de cote est positive. Une augmentation à l’avant combinée à une diminution à l’arrière fait monter le nez du bateau, placé à gauche. Cette rotation est horaire, donc négative selon le DR1. La combinaison inverse donne une rotation antihoraire, donc positive.

$$
\begin{array}{c|c|c|c}
\Delta\text{ portance arrière} & \Delta\text{ portance avant} & \Delta\text{ cote} & \text{Basculement}\\ \hline
- & - & - & \blacksquare \\
- & + & \blacksquare & \boldsymbol{-} \\
+ & - & \blacksquare & \boldsymbol{+} \\
+ & + & \boldsymbol{+} & \blacksquare
\end{array}
$$

> [!METHODE]
> On demande uniquement les signes dans les cellules ouvertes. Pour vérifier le basculement, placer une flèche verticale au niveau de chacun des foils et dessiner la rotation autour du centre de gravité.

### Q1.5

> [!INDICATION]
> Regrouper la vérification de la vitesse de déjaugeage, le choix du correcteur et l’action des foils sur la hauteur et l’assiette.

#### Solution

**Le modèle valide le déjaugeage vers 8 nœuds et la stabilisation à 300 mm d’immersion avec le correcteur 3.** En agissant dans le même sens sur les portances avant et arrière, on règle la hauteur de vol. Une action différentielle permet de redresser l’assiette en produisant une rotation dans le sens voulu.

## Sous-partie 2 — Autonomie du bateau

Une puissance multipliée par une durée donne une énergie. On peut travailler directement en kilowatts et en kilowattheures si on exprime le temps en heures. Pour l’alerte, suivre la grandeur mesurée dans l’ordre de la chaîne d’acquisition. La courbe de la batterie associe un état de charge à une tension. Le pont diviseur ramène cette tension dans la plage du convertisseur analogique-numérique, puis le CAN lui associe un code entier.

### Q1.6

> [!INDICATION]
> Lire la vitesse de référence et la durée dans l’exigence d’autonomie. Chercher ensuite l’énergie dans le bloc décrivant la batterie.

#### Solution

D’après la figure 3, l’autonomie attendue à 10 nœuds est de **2 h**. La batterie de tension nominale 48 V stocke **5,7 kWh**.

### Q1.7

> [!INDICATION]
> Relier les 8 nœuds à la transition entre les deux premiers régimes de navigation. Comparer les surfaces du bateau en contact avec l’eau avant et après cette transition.

> [!INDICATION]
> Sur la courbe, partir de l’abscisse de 10 nœuds et relever l’ordonnée en lisant l’unité portée par l’axe vertical.

#### Solution

À 8 nœuds, le bateau déjauge. Les foils soutiennent le bateau et la coque sort de l’eau. La traînée diminue, ce qui explique la chute de puissance nécessaire à la propulsion. La lecture de la figure 8 à 10 nœuds donne une puissance d’environ **2,0 kW**.

### Q1.8

> [!INDICATION]
> Exprimer l’énergie effectivement utilisable comme une fraction de l’énergie nominale. La profondeur de décharge désigne la fraction consommée.

> [!INDICATION]
> Utiliser la puissance lue à la question précédente pour convertir l’énergie disponible en durée, puis comparer au cahier des charges pour la même vitesse.

#### Solution

On dispose de 80 % de l’énergie nominale $E_\mathrm{bat}$.

$$
E_\mathrm{utile}=0{,}80\,E_\mathrm{bat}
$$

$$
E_\mathrm{utile}=4{,}56\ \mathrm{kWh}
$$

À la puissance $P_{10}$ relevée à 10 nœuds, en négligeant l’énergie de déjaugeage, on obtient

$$
t_\mathrm{aut}=\frac{E_\mathrm{utile}}{P_{10}}
$$

$$
\boxed{t_\mathrm{aut}\simeq2{,}28\ \mathrm h}
$$

Cela représente environ 2 h 17 min. **L’exigence de 2 h à 10 nœuds est satisfaite dans les conditions du calcul.**

> [!PIEGE]
> Dans une durée exprimée en heures décimales, la partie après la virgule représente une fraction d’heure. Multiplier cette fraction par 60 pour obtenir les minutes.

### Q1.9

> [!INDICATION]
> Repérer sur la figure 11 la résistance entre l’entrée du CAN et la borne commune. Le courant vers le CAN indiqué sur la figure permet de relier les courants des deux résistances.

> [!INDICATION]
> Utiliser la loi d’Ohm pour former le rapport de la tension de sortie à la tension totale, puis appliquer ce rapport à la tension de batterie la plus élevée de la courbe.

#### Solution

Le courant absorbé par l’entrée du CAN est nul dans le modèle de la figure 11. Les deux résistances, $R_1$ de $22\ \mathrm{k\Omega}$ et $R_2$ de $2\ \mathrm{k\Omega}$, sont donc traversées par le même courant. La tension de sortie du diviseur est prise aux bornes de $R_2$.

$$
U_\mathrm{CAN}=\frac{R_2}{R_1+R_2}\,U_\mathrm{BAT}
$$

$$
U_\mathrm{CAN}=\frac{1}{12}\,U_\mathrm{BAT}
$$

$$
U_\mathrm{CAN}\simeq0{,}083\,U_\mathrm{BAT}
$$

Le maximum de tension de la batterie est de 56 V à pleine charge sur la figure 10. À l’entrée du CAN, cela donne

$$
U_{\mathrm{CAN,max}}\simeq4{,}67\ \mathrm V
$$

**La tension d’entrée reste inférieure à la référence de 5 V.**

> [!METHODE]
> Comparer la référence du CAN à la tension conditionnée maximale sur toute la gamme de charge. La caractéristique de la figure 10 permet d’identifier la tension à pleine charge utilisée dans ce contrôle.

### Q1.10

> [!INDICATION]
> Lister la plus petite et la plus grande valeur représentables sur dix bits, puis compter les écarts d’un code à l’autre entre ces extrémités.

> [!INDICATION]
> Lire les deux tensions de batterie aux abscisses de charge demandées. L’échelle de charge va de 100 % à gauche à 0 % à droite.

> [!INDICATION]
> Calculer les tensions d’entrée avec le pont diviseur. Pour obtenir les codes entiers, exprimer la tension d’entrée en nombre de quanta.

#### Solution

Sur 10 bits, le CAN fournit 1 024 codes. Un découpage en 1 024 intervalles égaux donne un quantum de $5/2^{10}\ \mathrm V\simeq4{,}88\ \mathrm{mV}$. Pour le tableau du DR2, on adopte l’étalonnage qui associe 0 V au code 0 et 5 V au code 1023. Le pas entre deux codes vaut alors

$$
q=\frac{5\ \mathrm V}{2^{10}-1}
$$

$$
\boxed{q\simeq4{,}89\times10^{-3}\ \mathrm V}
$$

Avec les $4{,}66\ \mathrm V$ inscrits sur le DR2 à pleine charge, le quotient $U_\mathrm{CAN}/q$ vaut $953{,}436$, soit 953 après arrondi. En gardant la tension exacte de $56/12\ \mathrm V$ jusqu’au calcul du code, on obtiendrait $954{,}8$, soit 955. On conserve la ligne fournie.

La figure 10 donne environ 50 V à 50 % et 49 V à 30 %. On utilise le rapport $1/12$ du pont diviseur, puis on arrondit $U_\mathrm{CAN}/q$ à l’entier le plus proche, avec la demi-unité arrondie à l’entier supérieur. Les codes issus de la lecture graphique sont des estimations.

$$
\begin{array}{c|c|c|c}
\text{Charge} & U_\mathrm{BAT} & U_\mathrm{CAN} & N_\mathrm{CAN} \\ \hline
100\ \%\ \text{(ligne fournie)} & 56\ \mathrm V & 4{,}66\ \mathrm V & 953 \\
50\ \% & \simeq 50\ \mathrm V & \simeq 4{,}17\ \mathrm V & \simeq 853 \\
30\ \% & \simeq 49\ \mathrm V & \simeq 4{,}08\ \mathrm V & \simeq 835
\end{array}
$$

> [!METHODE]
> Arrondir les codes à la fin du calcul en gardant le rapport exact du pont diviseur et la valeur non arrondie du pas. Une petite variation de la tension lue sur la courbe peut alors déplacer le seuil de plusieurs codes.

### Q1.11

> [!INDICATION]
> Traduire chaque seuil de charge en une comparaison entre le code acquis et la constante qui lui correspond.

> [!INDICATION]
> Considérer un code inférieur aux deux seuils. Placer les tests de manière à afficher le message le plus urgent dans ce cas.

#### Solution

Quand la batterie se décharge, sa tension diminue et le code du CAN baisse. On teste d’abord le seuil le plus bas, puis le seuil de 50 %.

```python
def testBatterie():
    Ncan = can.read()
    if Ncan <= N30:
        afficherMessage("Charge inférieure à 30 %")
    elif Ncan <= N50:
        afficherMessage("Charge inférieure ou égale à 50 %")
    else:
        afficherMessage("Batterie suffisamment chargée")
```

**À chaque mesure, le programme distingue les deux niveaux d’alerte et l’état de charge suffisant.** Les tests incluent le code de chaque seuil. Le message « Charge inférieure à 30 % », imposé par le DR2, s’affiche donc aussi lorsque `Ncan == N30`.

> [!METHODE]
> Pour vérifier les conditions, essayer un code inférieur aux deux seuils, un code compris entre eux, puis un code supérieur aux deux. Vérifier aussi les deux cas d’égalité.

## Sous-partie 3 — Contrôle de la direction

Un codeur incrémental mesure une variation angulaire en comptant des impulsions. Deux voies déphasées donnent le sens de rotation par leur ordre de commutation. Après codage de la direction, la modulation FSK transmet chaque bit en choisissant l’une de deux fréquences. Pour une transmission répétée, le débit en bits par seconde sert à calculer le temps d’émission d’un mot. La cadence des informations dépend aussi des pauses.

### Q1.12

> [!INDICATION]
> Calculer l’angle parcouru d’une butée du volant à l’autre, puis appliquer le rapport de la transmission avant de convertir en tours.

> [!INDICATION]
> Comparer le nombre de valeurs que le compteur doit représenter aux capacités des mots binaires sur 7 et 8 bits. Le code zéro correspond à la position initiale choisie.

#### Solution

Entre $-45^\circ$ et $+45^\circ$, le volant parcourt $90^\circ$. Le rapport multiplicateur de 10 porte la rotation du codeur à $900^\circ$, soit 2,5 tours. À 100 impulsions par tour, le nombre d’impulsions vaut

$$
N_\mathrm{imp}=100\,\frac{10\times90^\circ}{360^\circ}
$$

$$
\boxed{N_\mathrm{imp}=250}
$$

En prenant 0 à la première butée, le compteur doit représenter les valeurs 0 à 250. Un compteur non signé sur 7 bits s’arrête à 127 et un compteur sur 8 bits va jusqu’à 255. **Le compteur 8 bits convient.**

### Q1.13

> [!INDICATION]
> Relever l’exigence chiffrée dans la figure 12. Calculer ensuite la variation d’angle du volant correspondant à une impulsion du codeur.

#### Solution

La figure 12 fixe une précision de **1°**. Le pas angulaire au volant est l’angle total parcouru divisé par le nombre d’impulsions.

$$
\delta\alpha=\frac{90^\circ}{250}
$$

$$
\boxed{\delta\alpha=0{,}36^\circ}
$$

Le pas obtenu est inférieur à 1°. **La résolution de la chaîne de mesure satisfait le critère.**

> [!METHODE]
> Le test compare un pas de quantification à la précision souhaitée. Une mesure réelle pourrait aussi dépendre du jeu de la transmission et de la référence choisie pour initialiser le compteur.

### Q1.14

> [!INDICATION]
> Sur chacun des deux chronogrammes, tracer mentalement une verticale à l’instant où A passe de l’état bas à l’état haut. Lire B au même instant.

> [!INDICATION]
> Associer à chaque niveau lu le sens de rotation qui lui correspond, puis l’opération sur le compteur indiquée par l’énoncé.

#### Solution

Sur les chronogrammes de la figure 15, au front montant de $A$, **$B$ vaut 0 en sens antihoraire** et **$B$ vaut 1 en sens horaire**. La fonction appelée à chaque front montant de $A$ s’écrit

```python
def comptage_decomptage(N: int) -> int:
    B = pinB.value()
    if B == 0:
        N += 1
    else:
        N -= 1
    return N
```

> [!PIEGE]
> Le programme lit B à l’instant du front montant de A. Le niveau de B peut changer au cours du reste de la période.

### Q1.15

> [!INDICATION]
> Comparer le nombre d’oscillations entre deux séparations verticales consécutives. Associer la fréquence la plus élevée au niveau haut.

> [!INDICATION]
> Attribuer à chaque bit son poids selon l’ordre d’arrivée. Réécrire ensuite la donnée avec le poids fort à gauche, puis former deux groupes de quatre bits pour le passage en hexadécimal.

> [!INDICATION]
> Compter les bits de donnée au niveau haut. Choisir le bit supplémentaire qui rend ce total pair.

#### Solution

Sur chaque intervalle du DR3, quatre périodes correspondent à la fréquence haute et deux à la fréquence basse. On lit la donnée dans l’ordre de transmission suivant.

$$
\begin{array}{l|cccccccc}
\text{Rang transmis} & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 \\ \hline
\text{Poids du bit} & 2^0 & 2^1 & 2^2 & 2^3 & 2^4 & 2^5 & 2^6 & 2^7 \\
\text{Nombre de périodes} & 4 & 2 & 4 & 4 & 2 & 4 & 2 & 4 \\
\text{Niveau logique} & 1 & 0 & 1 & 1 & 0 & 1 & 0 & 1
\end{array}
$$

En écrivant le bit de poids fort à gauche, la donnée est **$1010\,1101_2$**, soit **$\mathrm{AD}_{16}$**. Elle contient cinq bits à 1. **Le bit de parité est 1**, ce qui donne six bits à 1 au total.

> [!METHODE]
> La conversion vers l’hexadécimal conserve les poids du mot binaire. L’ordre d’écriture des groupes correspond aux poids décroissants, même lorsque la transmission commence par le poids faible.

### Q1.16

> [!INDICATION]
> Calculer le temps nécessaire pour transmettre une information avec son bit de parité. Le quotient du nombre de bits par le débit donne une durée en secondes.

> [!INDICATION]
> Pour calculer la cadence, mesurer la période entre le début d’une salve et le début de la suivante. Compter toutes les pauses comprises dans cet intervalle.

#### Solution

Pour un mot de 9 bits et un débit de $8\,000\ \mathrm{bit\,s^{-1}}$, la durée d’émission d’un mot vaut

$$
t_\mathrm{mot}=\frac{9\ \mathrm{bits}}{8\,000\ \mathrm{bit\,s^{-1}}}
$$

$$
t_\mathrm{mot}=1{,}125\ \mathrm{ms}
$$

Du début du premier mot à la fin du quatrième, la salve contient trois pauses de $10\ \mathrm{ms}$. Elle dure donc $34{,}5\ \mathrm{ms}$. La transmission étant continue, la quatrième pause sépare le dernier mot du premier de la salve suivante.

$$
T_\mathrm{cycle}=4t_\mathrm{mot}+4t_\mathrm{pause}
$$

$$
\boxed{T_\mathrm{cycle}=44{,}5\ \mathrm{ms}}
$$

$$
f=\frac1{T_\mathrm{cycle}}
$$

$$
\boxed{f\simeq22{,}5\ \mathrm{s^{-1}}}
$$

> [!METHODE]
> Pour une séquence qui se répète, écrire la durée d’un cycle autour d’un repère récurrent. On peut prendre le premier bit de la première information de chaque salve.

### Q1.17

> [!INDICATION]
> Lire la borne de fréquence de la figure 12 et vérifier à quelle cadence une même information revient dans la séquence.

#### Solution

La figure 12 exige l’envoi des informations **au moins 20 fois par seconde**. À raison d’un envoi de chaque information par cycle, la cadence de 22,5 envois par seconde et par information satisfait cette exigence, avec le débit spécifié de $8\ \mathrm{kbit\,s^{-1}}$.

## Partie 2 — Sciences physiques

Les deux exercices sont indépendants et reprennent chacun la numérotation à Q1.

## Exercice A — Mouvement sur un plan incliné

Dans le repère de l’expérience, un axe est tangent au plan incliné et l’autre lui est normal. La deuxième loi de Newton s’applique avec ces deux projections. Pour un mouvement rectiligne uniformément accéléré partant du repos, la vitesse augmente linéairement avec le temps et la distance parcourue varie comme le carré du temps. La pente du graphe de vitesse donne ainsi accès à l’accélération.

### Q1

> [!INDICATION]
> Utiliser la verticale du lieu pour orienter le poids et la normale au plan pour orienter la force de contact. Repérer le côté du plan où se trouve le mobile.

#### Solution

$$
\begin{array}{l}
\quad\nearrow\,y\\[-2pt]
O\\[-2pt]
\quad\diagdown\\[-2pt]
\qquad\diagdown\quad\nearrow\,\vec R\\[-2pt]
\qquad\quad M\\
\qquad\quad\;\downarrow\;\diagdown\\
\qquad\quad\,\vec P\quad\diagdown\\[-1pt]
\qquad\qquad\quad {\scriptstyle\theta}\ \searrow\,x\\
\hline
\end{array}
$$

Le plan fait un angle $\theta=30^\circ$ avec l’horizontale. Au point $M$, on trace le **poids $\vec P$**, vertical et orienté vers le bas. La **réaction normale $\vec R$** est perpendiculaire à la pente et dirigée du plan vers le mobile, dans le sens positif de l’axe $Oy$.

### Q2

> [!INDICATION]
> Identifier le système et le référentiel, puis écrire la somme vectorielle des forces extérieures en fonction de la masse et de l’accélération.

#### Solution

Dans le référentiel terrestre supposé galiléen, le poids et la réaction normale sont les forces extérieures exercées sur le mobile. La deuxième loi de Newton donne

$$
\boxed{\vec P+\vec R=m\vec a_M}
$$

### Q3

> [!INDICATION]
> Mettre en parallèle les composantes de l’accélération et celles de la résultante. Repérer le sens de la composante qui subsiste.

#### Solution

Le modèle donne une composante transverse de l’accélération nulle et une composante $a_x$ positive. En appliquant la deuxième loi de Newton, on obtient

$$
\vec P+\vec R=m a_x\,\vec i
$$

**La résultante est dirigée selon $Ox$, vers le bas de la pente.**

### Q4

> [!INDICATION]
> Repérer dans l’énoncé la loi qui donne la position, puis y substituer l’instant demandé. Veiller à appliquer le carré au temps.

#### Solution

On utilise la loi horaire fournie par la modélisation.

$$
x(t)=\frac12 a_x t^2
$$

Avec $a_x$ valant $4{,}92\ \mathrm{m\,s^{-2}}$, on obtient

$$
x(0{,}3\ \mathrm s)=\frac12\times4{,}92\times(0{,}3)^2\ \mathrm m
$$

$$
\boxed{x(0{,}3\ \mathrm s)\simeq0{,}22\ \mathrm m}
$$

### Q5

> [!INDICATION]
> Sur la figure 3a, monter verticalement depuis le temps demandé jusqu’au point de mesure. Reporter ensuite horizontalement vers l’axe des positions.

> [!INDICATION]
> Comparer à la valeur prédite au même instant. Indiquer le sens et l’ordre de grandeur de l’écart en mètres.

#### Solution

À l’abscisse $0{,}3\ \mathrm s$ sur la figure 3a, le point de mesure se situe entre 0,18 m et 0,19 m, vers **0,185 m**. La position mesurée est inférieure d’environ 0,04 m à la position calculée en Q4.

### Q6

> [!INDICATION]
> Tracer mentalement une droite représentative des points de la figure 3b. Associer l’accélération à la variation de vitesse par unité de temps.

> [!INDICATION]
> Choisir deux points suffisamment éloignés sur cette tendance. Former le rapport de l’écart vertical à l’écart horizontal et donner l’unité.

#### Solution

La vitesse croît presque linéairement. L’accélération est la pente de la droite qui représente la tendance des points.

$$
a_\mathrm{exp}\simeq\frac{\Delta v}{\Delta t}
$$

Avec environ $0{,}50\ \mathrm{m\,s^{-1}}$ à $0{,}10\ \mathrm s$ et $1{,}90\ \mathrm{m\,s^{-1}}$ à $0{,}40\ \mathrm s$, on obtient

$$
a_\mathrm{exp}\simeq\frac{1{,}90-0{,}50}{0{,}40-0{,}10}\ \mathrm{m\,s^{-2}}
$$

$$
\boxed{a_\mathrm{exp}\simeq4{,}7\ \mathrm{m\,s^{-2}}}
$$

> [!METHODE]
> Pour estimer une pente à partir de points expérimentaux, un intervalle de temps large diminue l’influence d’une incertitude donnée de lecture sur le quotient.

### Q7

> [!INDICATION]
> Comparer d’abord le sens de l’écart. Examiner ensuite si une force de contact négligée pourrait modifier la composante de la résultante selon la pente dans le sens observé.

#### Solution

La lecture expérimentale donne une accélération **légèrement inférieure à la valeur modélisée de $4{,}92\ \mathrm{m\,s^{-2}}$**. Des frottements, négligés dans le modèle, peuvent expliquer cet écart. Orientés vers le haut de la pente, ils réduisent la force résultante selon $Ox$ et donc l’accélération.

## Exercice B — Bilan thermique d’un avion en altitude de croisière

La résistance thermique relie une différence de température à un flux exprimé en watts. Une différence de température a la même valeur numérique en kelvins et en degrés Celsius. Dans le bilan d’énergie d’un système, adopter une convention de signe pour les puissances et la garder jusqu’à la conclusion. Une puissance nette reçue pendant une durée donne une énergie. La capacité thermique permet de traduire cette énergie en variation de température.

### Q1

> [!INDICATION]
> Comparer les températures des surfaces interne et externe. Appliquer le sens spontané d’un transfert thermique.

#### Solution

Le transfert thermique par conduction s’effectue **de l’intérieur vers l’extérieur**. La température de la paroi intérieure est de $20\,^\circ\mathrm C$ et celle de la paroi extérieure de $-53\,^\circ\mathrm C$. La chaleur passe de la face chaude à la face froide.

### Q2

> [!INDICATION]
> Écrire la loi reliant résistance, flux de conduction et différence de température. Introduire ensuite l’expression de la résistance cylindrique donnée dans le sujet.

#### Solution

Pour un flux positif de l’intérieur vers l’extérieur, la relation entre le flux de conduction et la différence de température est

$$
\Phi_\mathrm{cond}=\frac{T_\mathrm{int}-T_\mathrm{ext}}{R_\mathrm{th}}
$$

En remplaçant $R_\mathrm{th}$ par $\frac{e}{2\pi\lambda rL}$, on obtient bien

$$
\boxed{\Phi_\mathrm{cond}=(T_\mathrm{int}-T_\mathrm{ext})\frac{2\pi\lambda rL}{e}}
$$

### Q3

> [!INDICATION]
> Calculer l’écart de température en tenant compte du signe de la température extérieure. Faire l’application numérique en watts puis convertir en kilowatts.

#### Solution

L’écart de température vaut 73 K. Avec les dimensions et la conductivité fournies,

$$
\Phi_\mathrm{cond}=\frac{73\times2\pi\times0{,}030\times2{,}8\times60}{0{,}30}\ \mathrm W
$$

$$
\boxed{\Phi_\mathrm{cond}\simeq7{,}7\ \mathrm{kW}}
$$

### Q4

> [!INDICATION]
> Exprimer la masse d’air à partir du volume et de la masse volumique. Relier ensuite cette masse à la capacité thermique massique.

> [!INDICATION]
> Comparer en joules par kelvin la capacité de l’air seul à celle de l’habitacle entier.

#### Solution

La masse de l’air est $\rho_\mathrm{air}V$. Sa capacité thermique vaut

$$
C_\mathrm{air}=\rho_\mathrm{air}V c_\mathrm{air}
$$

$$
C_\mathrm{air}=1{,}3\times1{,}4\times10^3\times1{,}0\times10^3\ \mathrm{J\,K^{-1}}
$$

$$
\boxed{C_\mathrm{air}\simeq1{,}8\times10^6\ \mathrm{J\,K^{-1}}}
$$

La valeur calculée avant arrondi est d’environ 4 % inférieure à la capacité globale donnée, $C$ de $1{,}9\times10^6\ \mathrm{J\,K^{-1}}$.

> [!METHODE]
> Vérifier les unités avant le calcul. Les mètres cubes disparaissent dans le produit du volume par la masse volumique. La multiplication par la capacité thermique massique élimine ensuite les kilogrammes.

### Q5

> [!INDICATION]
> Isoler l’air de l’habitacle. Avec une convention positive pour les puissances qu’il reçoit, déterminer le signe des échanges avec le fuselage et avec les passagers.

> [!INDICATION]
> Exprimer la variation d’énergie interne sur une durée quelconque. Utiliser la température constante pour simplifier le bilan.

#### Solution

On compte positivement les puissances reçues par l’air. Les passagers apportent $P_\mathrm{pass}$, le dispositif fournit algébriquement $P_\mathrm{CVC}$ et la conduction retire $\Phi_\mathrm{cond}$. Sans travail mécanique dans ce modèle, le premier principe appliqué sur une durée $\Delta t$ s’écrit

$$
\Delta U_\mathrm{air}=(P_\mathrm{pass}+P_\mathrm{CVC}-\Phi_\mathrm{cond})\,\Delta t
$$

En régime permanent, l’énergie interne de l’air reste constante. Il vient

$$
\boxed{P_\mathrm{CVC}=\Phi_\mathrm{cond}-P_\mathrm{pass}}
$$

> [!PIEGE]
> Une température constante impose que les puissances reçues et cédées se compensent. Des transferts persistent à travers la paroi et depuis les passagers.

### Q6

> [!INDICATION]
> Utiliser la puissance de conduction de la Q3 et l’apport des passagers. Interpréter le signe du résultat du point de vue de l’air.

#### Solution

$$
P_\mathrm{CVC}\simeq(7{,}7-14)\ \mathrm{kW}
$$

$$
\boxed{P_\mathrm{CVC}\simeq-6{,}3\ \mathrm{kW}}
$$

**Le dispositif doit climatiser l’habitacle en retirant environ 6,3 kW à l’air.**

### Q7

> [!INDICATION]
> Partir de l’état avant la panne. Refaire le bilan de puissances en mettant à zéro l’apport du dispositif de CVC et en conservant le flux de conduction fixé par l’hypothèse.

> [!INDICATION]
> Transformer la puissance nette en énergie sur une heure. Choisir la capacité thermique du système étudié pour en déduire la variation de température.

> [!INDICATION]
> Ajouter cette variation à la température initiale. Justifier le sens de la variation avec les puissances du bilan.

#### Solution

Après la panne, les passagers continuent de chauffer l’air et la conduction reste supposée constante. D’après la Q4, l’air représente environ 96 % de la capacité thermique de l’habitacle. On néglige donc en première approximation l’énergie stockée par les autres éléments. Pour l’air seul, le bilan sur une heure s’écrit

$$
C_\mathrm{air}(T_\text{déf}-T_\mathrm{int})=(P_\mathrm{pass}-\Phi_\mathrm{cond})\,\Delta t
$$

$$
T_\text{déf}=T_\mathrm{int}+\frac{(P_\mathrm{pass}-\Phi_\mathrm{cond})\,\Delta t}{C_\mathrm{air}}
$$

La puissance nette reçue est d’environ $6{,}3\times10^3\ \mathrm W$ pendant $3\,600\ \mathrm s$. En conservant le flux non arrondi de la Q3 et la valeur $C_\mathrm{air}=1{,}82\times10^6\ \mathrm{J\,K^{-1}}$ de la Q4, on trouve une élévation de température d’environ $12{,}45\ \mathrm K$. On obtient

$$
\boxed{T_\text{déf}\simeq32\,^\circ\mathrm C}
$$

**L’habitacle se réchauffe sensiblement.** Les apports des passagers dépassent les pertes par conduction dans le modèle proposé.

Si l’air et le reste de l’habitacle sont modélisés comme un ensemble à température uniforme, employer la capacité globale $C$ conduit à environ $31{,}9\,^\circ\mathrm C$. Avec la résistance thermique de l’énoncé, une hausse de la température intérieure tendrait aussi à augmenter les pertes par conduction. La consigne de garder ce flux constant permet d’estimer la température sur une heure avec un bilan à puissances constantes.

## Bilan

Pour une validation d’exigence, relever la valeur cible et son unité, calculer ou mesurer la grandeur de même nature, puis énoncer le résultat de la comparaison. La vitesse de déjaugeage exige un bilan vertical et un comptage des foils. Le réglage de vol demande d’examiner l’immersion finale et toute la phase de montée.

Dans une chaîne d’acquisition, distinguer la grandeur physique, la tension conditionnée et le code numérique. Pour une transmission, vérifier la convention de poids des bits, puis compter les temps d’émission et de pause sur une période complète. Dans le cas du catamaran, une période couvre les quatre informations.

Sur un graphique de mécanique, une ordonnée donne une valeur à un instant et une pente donne une variation par unité de temps. Pour un bilan thermique, délimiter le système étudié, écrire les puissances échangées avec leurs signes, puis choisir l’écriture adaptée à la situation. En régime permanent, la somme des puissances est nulle. Pendant la panne, la puissance nette produit une variation d’énergie interne dont l’effet dépend de la capacité thermique.
