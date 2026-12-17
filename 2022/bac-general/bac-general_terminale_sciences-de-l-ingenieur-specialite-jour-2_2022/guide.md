# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e96a7e53089f46d239059be42eadd01225151123#diff-396f80ea77ccde5ba5d09caa9707b9a3af7d654f2236aeeb560452d101e16987) |

## Présentation du sujet

Le sujet du 12 mai 2022 prévoit quatre heures avec calculatrice autorisée. Les deux parties se rendent sur des copies séparées. En sciences de l’ingénieur (trois heures indicatives), la sous-partie 1 est obligatoire. Le candidat choisit ensuite A ou B et complète les documents réponses de son parcours. En sciences physiques (une heure indicative), il choisit deux exercices parmi A, B et C. Ce guide traite toutes les questions pour permettre de travailler chaque option.

- Dans la **sous-partie 1**, on passe d’une exigence à des angles et à des positions sur le DR1, puis de la tension du potentiomètre au pas de déclivité effectivement mesurable.
- Dans le **choix A**, le modèle multiphysique relie la chaîne de puissance, l’effort à vaincre et la durée d’une variation d’inclinaison. Les bras de levier du DR3 sont décisifs pour l’équilibre.
- Dans le **choix B**, le nombre délivré par un CAN sert à piloter le moteur. La fin de l’option demande de décoder un caractère puis de calculer une durée de transmission.
- En **sciences physiques**, les trois exercices mobilisent respectivement l’énergie et le repère de Frenet, les interférences et les incertitudes, puis les transferts thermiques et une équation différentielle.

Pour choisir les exercices de physique, repérer dès la lecture les documents qu’il faudra mesurer ou annoter. Les calculs de conversion de la sous-partie 1 et le refroidissement passif se traitent en suivant directement les relations de l’énoncé. Les tracés du DR1 et les mesures optiques gagnent à être préparés avant de substituer les valeurs numériques.

## Partie 1 — Sciences de l’ingénieur

Le simulateur de pente remplace la roue avant d’un vélo sur home-trainer. L’étude porte sur la plage et la résolution d’inclinaison, puis sur la mise en mouvement ou la commande et la communication du simulateur.

## Sous-partie 1 — Garantir une inclinaison précise de l’ensemble {vélo + cycliste}

La figure 9 fixe la définition à employer et le DR1 fournit le tracé à l’échelle. Une fois la plage explorée, la chaîne d’acquisition ramène un incrément numérique à un déplacement, puis à une variation de déclivité.

Dans un triangle rectangle, la **projection verticale** d’un segment de longueur $e$ qui fait un angle $\alpha$ avec l’horizontale vaut $e\sin\alpha$. Pour un CAN, le quantum est la largeur en volts d’un pas de quantification. Pour une poulie de rayon $R$ tournant d’un angle $\theta$ exprimé en radians, la courroie avance de $R\theta$ en l’absence de glissement.

### Q1.1

> [!INDICATION]
> Chercher dans le diagramme l’exigence qui chiffre les déclivités. Relever séparément les bornes dans les deux sens et le critère de précision.

#### Solution

L’exigence 2 impose d’atteindre **au moins +20 % en montée et −10 % en descente**, avec une précision de **0,2 point de pourcentage** de déclivité.

### Q1.2

> [!INDICATION]
> Dans le triangle de la figure 9, repérer le côté qui correspond à la distance parcourue et celui qui correspond au dénivelé.

> [!INDICATION]
> Écrire le rapport de ces deux côtés avec une fonction trigonométrique, puis exprimer l’angle pour chaque valeur extrême.

#### Solution

La figure 9 définit la déclivité décimale $\delta$ comme le dénivelé signé rapporté à la distance parcourue sur la pente. Le triangle donne $\delta=\sin\alpha$.

$$
\boxed{\alpha=\arcsin\delta}
$$

Les bornes théoriques sont $\arcsin(-0{,}10)$ et $\arcsin(0{,}20)$, soit **−5,74° en bas et +11,54° en haut**.

> [!PIEGE]
> Le sujet utilise la distance mesurée sur la pente. Pour choisir entre sinus et tangente, la place du segment au dénominateur est déterminante. Régler la calculatrice en degrés pour l’application numérique.

### Q1.3

> [!INDICATION]
> Suivre le cadre dans son mouvement par rapport au bâti. Quel point reste fixe et quelle longueur reste constante ?

> [!INDICATION]
> Utiliser le segment de référence du DR1 pour reporter les angles trouvés à la question précédente.

#### Solution

Le cadre tourne autour du point fixe $A$. Sur le DR1, tracer **l’arc de cercle de centre $A$ et de rayon $AB$** passant par le point $B$ de référence. L’arc est du côté avant du vélo.

Depuis la demi-droite horizontale $[AB)$, tracer une demi-droite à **+11,54°** pour placer $B_1$ et une autre à **−5,74°** pour placer $B_2$, à leurs intersections avec l’arc. À l’échelle $1/5$, le rayon correspondant à l’empattement de 1 010 mm vaut 202 mm.

> [!METHODE]
> Pour construire une position sur un arc de rotation, tracer d’abord le rayon dans la direction de la position voulue, puis repérer son intersection avec l’arc du côté utile.

### Q1.4

> [!INDICATION]
> Sur le DR1, utiliser l’échelle pour reporter les deux niveaux en partant du sol.

> [!INDICATION]
> Pour calculer les angles, repérer la différence d’altitude entre B et A. Utiliser le signe de cette différence.

#### Solution

Sur le DR1, tracer deux horizontales à 49,4 mm et 108,2 mm au-dessus du sol à l’échelle $1/5$. Elles représentent les altitudes réelles de 247 mm et 541 mm. Leur intersection avec l’arc, du côté de $B$, donne les deux positions mesurées.

Avec $h=390\ \mathrm{mm}$ et $e=1\,010\ \mathrm{mm}$, la projection verticale de $\overrightarrow{AB}$ donne, pour l’altitude $y_B$,

$$
\delta=\frac{y_B-h}{e}
$$

Les angles s’en déduisent par $\alpha=\arcsin\delta$.

| Position mesurée | Dénivelé par rapport à $A$ | Déclivité | Inclinaison |
|---|---:|---:|---:|
| Basse | $-143\ \mathrm{mm}$ | **−14,2 %** | **−8,14°** |
| Haute | $+151\ \mathrm{mm}$ | **+15,0 %** | **+8,60°** |

Le niveau à 390 mm est celui du point $A$ et aussi celui de $B$ pour le vélo horizontal. Une différence négative signifie que la fourche est en dessous de l’axe arrière.

### Q1.5

> [!INDICATION]
> Se placer à une même extrémité du mouvement sur les deux tracés. Dans quelle direction mesure-t-on l’écart d’altitude ?

#### Solution

L’altitude théorique d’une butée de déclivité $\delta_{\rm cible}$ se calcule avec

$$
y_{\rm th}=h+e\,\delta_{\rm cible}
$$

On lit les écarts sur le DR1 en mesurant verticalement, puis en multipliant la longueur du dessin par 5. Le calcul donne **42 mm en position basse** entre 289 mm et 247 mm, et **51 mm en position haute** entre 592 mm et 541 mm.

> [!METHODE]
> Un écart absolu est positif quel que soit l’ordre de soustraction. Du bas vers le haut, le sens de l’écart entre théorie et mesure peut rester le même malgré le changement de signe de l’inclinaison.

### Q1.6

> [!INDICATION]
> Dans la figure 12, comparer les cotes géométriques susceptibles de changer la référence du vélo horizontal.

> [!INDICATION]
> Reprendre l’expression de Q1.4 avec la nouvelle référence. Vérifier séparément la montée et la descente.

#### Solution

Le paramètre à modifier est **$h$, la hauteur de l’axe arrière $A$**. L’abaisser décale la plage vers des déclivités plus positives à altitudes de butée fixées. Le home-trainer à entraînement direct abaisse $h$ de 50 mm, de 390 mm à 340 mm. En reportant les deux altitudes mesurées à titre d’estimation, les déclivités iraient de **−9,2 % à +19,9 %** avec ce montage.

Avec le montage à transmission par roue, la montée plafonne à +15,0 %. Avec l’entraînement direct, la borne haute est proche de la cible et la borne basse estimée reste à 0,8 point de la cible. **L’atteinte des deux bornes pour les deux types de home-trainer n’est donc pas validée.** Pour un même empattement et des altitudes de butée inchangées, leur écart de 294 mm est inférieur aux 303 mm nécessaires pour couvrir 30 points de déclivité.

Si les altitudes extrêmes de $B$ conservaient leurs valeurs mesurées, atteindre +20 % demanderait $h\leq339\ \mathrm{mm}$. Atteindre −10 % demanderait $h\geq348\ \mathrm{mm}$. Ces deux conditions confirment qu’un simple décalage de référence ne suffit pas dans ce modèle à butées fixes. Le sujet fournit les mesures de butées du montage à transmission par roue. Les déclivités de 12 % et 16 % données dans la figure 12 caractérisent la résistance au pédalage simulée par les deux home-trainers. Le calcul de l’inclinaison du cadre s’appuie sur les hauteurs de fixation.

### Q1.7

> [!INDICATION]
> Combien de nombres distincts peut-on écrire avec huit bits ? Répartir ensuite la tension de référence sur les pas de conversion.

#### Solution

Le CAN idéal répartit la plage de 5 V en $2^8$ pas. Son quantum est

$$
q=\frac{V_{\rm ref}}{2^{\rm Res}}
$$

Le premier pas non nul correspond à **une tension $V_S=q\simeq19{,}5\ \mathrm{mV}$**.

> [!METHODE]
> Une résolution exprimée en bits caractérise le nombre de codes. Le quantum trouvé à partir d’une plage exprimée en volts est une tension.

### Q1.8

> [!INDICATION]
> Convertir la fraction de tour du potentiomètre en radians. Exploiter la proportionnalité donnée pour revenir au premier pas de tension.

> [!INDICATION]
> Suivre les liaisons sur la figure 13 du potentiomètre jusqu’à la courroie. À quel côté du réducteur la poulie est-elle entraînée ?

#### Solution

Sur la plage donnée, 5 V correspondent à un déplacement angulaire de $11/12$ de tour. La proportionnalité donne

$$
\theta_s=\frac{V_S}{5\ \mathrm{V}}\times\frac{11}{12}\times 2\pi
$$

Pour un quantum, **$\theta_s\simeq 0{,}0225\ \mathrm{rad}$**. Le rapport du réducteur à engrenage vaut $r=24/100$ en sortie sur entrée.

$$
\theta_e=\frac{\theta_s}{r}
$$

On obtient **$\theta_e\simeq 0{,}0937\ \mathrm{rad}$**. La courroie parcourt une longueur d’arc de la poulie de diamètre $D_{\rm poulie}$.

$$
d=\frac{D_{\rm poulie}}{2}\,\theta_e
$$

Avec $D_{\rm poulie}=35{,}65\ \mathrm{mm}$, on trouve **$d\simeq 1{,}67\ \mathrm{mm}$**.

> [!PIEGE]
> Remonter du réducteur vers son entrée demande l’opération inverse de celle qui calcule sa sortie. Pour la longueur d’arc, utiliser le rayon et un angle en radians.

### Q1.9

> [!INDICATION]
> Repérer la position correspondant au premier pas de la courroie. Quelle différence y a-t-il entre la déclivité lue à cette position et sa variation depuis la position de référence ?

#### Solution

La figure 14 ajuste la déclivité par la fonction suivante, avec $x$ en mm et $f(x)$ lu en pourcentage.

$$
f(x)=10^{-5}x^2+0{,}1061x+0{,}0158
$$

Au premier pas de 1,7 mm à partir de $x=0$, l’ajustement donne **$f(1{,}7)\simeq0{,}196\,\%$**. Comme $f(0)=0{,}0158\,\%$, la variation mesurable vaut

$$
\Delta f=f(1{,}7)-f(0)
$$

On trouve **environ 0,18 point de déclivité**. Pour un pas de 1,7 mm à partir d’une position quelconque $x$, on obtient

$$
f(x+1{,}7)-f(x)=0{,}1803989+0{,}000034x
$$

Sur le domaine de la figure 14, $x\leq250\ \mathrm{mm}$, donc cet écart reste inférieur à 0,19 point. **La résolution respecte le seuil de 0,2 point sur toute la plage étudiée.** D’après Q1.6, les deux déclivités extrêmes ne sont toutefois pas garanties avec les deux montages.

Le terme constant de l’ajustement s’élimine dans la différence. Cette comparaison porte sur la résolution théorique de la chaîne. La précision globale dépendrait aussi des erreurs mécaniques et de l’étalonnage.

## Sous-partie 2 (choix A) — Assurer la mise en mouvement de l’ensemble {vélo + cycliste}

Il faut compléter le modèle du DR2, puis l’exploiter pour estimer la réactivité. Le DR3 fournit la géométrie de l’équilibre dans la configuration chargée.

En **statique plane**, l’équilibre impose une résultante nulle et un moment total nul. Le moment d’une force autour d’un point est son intensité multipliée par la distance perpendiculaire du point au support de la force, avec le signe du sens de rotation.

### Q1.10

> [!INDICATION]
> Chercher un critère qui fixe la charge à entraîner et un critère qui chiffre la réactivité.

#### Solution

La figure 6 fixe **une masse maximale de 113 kg** pour l’ensemble vélo et cycliste (exigence 3) et **un temps maximal de 1 s pour une variation de 4°** (exigence 1.2.2.3).

### Q1.11

> [!INDICATION]
> Sur le DR2, partir de la sortie physique du moteur. Repérer dans la figure 7 quels éléments se trouvent entre le moteur et l’axe de fixation.

> [!INDICATION]
> Pour chaque liaison, examiner le mouvement de l’organe qui transporte l’énergie.

#### Solution

Sur le DR2, reporter les paramètres de la chaîne de puissance de la figure 7.

| Bloc | Désignation et caractéristiques |
|---|---|
| 1 | Réducteur roue et vis sans fin, rapport $1/60$ et rendement $0{,}30$ |
| 2 | Système poulies-courroie, diamètre de poulie $35{,}65\ \mathrm{mm}$ |

| Liaison du DR2 | Nature de l’énergie transférée | Grandeurs de puissance |
|---|---|---|
| ① du moteur au réducteur | Mécanique de rotation | Couple et vitesse angulaire |
| ② du réducteur à la poulie | Mécanique de rotation | Couple et vitesse angulaire |
| ③ de la courroie à l’axe de fixation | Mécanique de translation | Force et vitesse linéaire |

> [!METHODE]
> En mécanique, la puissance transmise associe un couple à une vitesse angulaire, ou une force à une vitesse de translation. Identifier ces deux grandeurs aide à nommer le transfert.

### Q1.12

> [!INDICATION]
> Isoler uniquement le simulateur. Quels points d’interface restent en contact avec les éléments de l’extérieur ?

> [!INDICATION]
> À l’équilibre, considérer successivement la somme des forces et le moment total choisi au point d’application de l’une d’elles.

#### Solution

Le simulateur seul, de poids négligé, subit la force de la fourche en $B$ et la réaction du sol en $C$. Le théorème de la résultante statique donne

$$
\vec F_{\mathrm{fourche}\to\mathrm{simulateur}}+\vec C_{\mathrm{sol}\to E}=\vec 0
$$

Les deux forces ont la même intensité et des sens opposés. Le moment statique nul en $B$ impose que la droite d’action de la force en $C$ passe par $B$. **La réaction du sol a pour support la droite $(CB)$**, conformément au DR3, et est orientée de $C$ vers $B$.

> [!METHODE]
> Un solide soumis à deux forces appliquées en deux points est en équilibre si elles ont même support, même intensité et sens opposés, dans le modèle sans couple appliqué.

### Q1.13

> [!INDICATION]
> Changer le périmètre du système isolé. Quelles actions franchissent maintenant sa frontière ?

> [!INDICATION]
> Utiliser le moment en D pour éliminer une inconnue. Relever dans le DR3 les longueurs perpendiculaires aux deux supports qui restent.

#### Solution

Sur le DR3, tracer les trois actions extérieures.

- En $G$, tracer $\vec P$ verticalement vers le bas.
- En $C$, tracer $\vec C_{\mathrm{sol}\to E}$ vers le haut sur $(CB)$.
- En $D$, tracer $\vec D_{\mathrm{sol}\to E}$ vers le haut sur le support oblique indiqué, côté arrière.

Le moment de la réaction en $D$ est nul autour de $D$. Les bras de levier perpendiculaires valent 0,450 m pour le poids et 0,830 m pour la réaction en $C$. En prenant positifs les moments dans le sens antihoraire, l’équilibre donne

$$
\lVert\vec C_{\mathrm{sol}\to E}\rVert\,0{,}830-(M_1+M_2)g\,0{,}450=0
$$

$$
\lVert\vec C_{\mathrm{sol}\to E}\rVert=(M_1+M_2)g\,\frac{0{,}450}{0{,}830}
$$

Avec $g=9{,}81\ \mathrm{m}\cdot\mathrm{s}^{-2}$, l’intensité vaut **$6{,}91\times 10^2\ \mathrm{N}$**, arrondie à 700 N pour la suite.

Dans le modèle statique global, l’action entre fourche et simulateur est interne. Pour la réaction en $C$, le bras de levier est la cote oblique perpendiculaire de 830 mm du DR3. Pour le poids, dont le support est vertical, il s’agit de la cote horizontale de 450 mm.

> [!PIEGE]
> Un bras de levier se lit perpendiculairement au support. La distance entre les deux contacts au sol ne donne le bon bras que dans des configurations particulières.

### Q1.14

> [!INDICATION]
> Reprendre l’action reçue par l’axe en B quand le moteur soulève la fourche. Dans quel sens se projette cette action sur l’axe du mouvement ?

#### Solution

Le bloc 3 représente un **effort résistant de 700 N**. L’action de la fourche sur l’axe mobile en $B$ est opposée à la réaction du sol en $C$ (Q1.12). En prenant la montée de l’axe comme sens positif, **la force signée à appliquer sur l’axe mobile vaut −700 N**.

> [!METHODE]
> Associer à la force un sens positif. En phase de montée, le produit de la force résistante signée par la vitesse positive est négatif.

### Q1.15

> [!INDICATION]
> Comparer les entrées et sorties de la figure 17 et du bloc 5. Identifier la grandeur à isoler dans l’équation de la droite.

> [!INDICATION]
> Relever les unités de part et d’autre du bloc 4.

#### Solution

La figure 17 représente la position $x_B$ en millimètres en fonction de l’inclinaison $\alpha$ en degrés.

$$
x_B=16{,}196\,\alpha-0{,}9883
$$

Le bloc 5 doit effectuer la conversion inverse.

$$
\boxed{\alpha=\frac{x_B+0{,}9883}{16{,}196}}
$$

Le bloc 4 multiplie la position fournie en mètres par **1 000** avant son passage au bloc 5.

> [!PIEGE]
> En inversant la relation affine, transférer aussi le terme constant. Le gain du bloc 4 convertit la longueur avant d’appliquer les coefficients numériques de l’ajustement.

### Q1.16

> [!INDICATION]
> Placer un curseur à chaque niveau angulaire sur la courbe. Quelle mesure exprime la durée du passage de l’un à l’autre ?

#### Solution

Les curseurs de la figure 18 donnent $t_{4^\circ}\simeq0{,}948\ \mathrm{s}$ et $t_{8^\circ}\simeq1{,}911\ \mathrm{s}$.

$$
\Delta t=t_{8^\circ}-t_{4^\circ}
$$

La variation de 4° prend **0,963 s environ**. Avec l’effort résistant de 700 N correspondant à la charge maximale de 113 kg pour l’ensemble vélo et cycliste, **la durée simulée respecte la limite de 1 s**.

> [!METHODE]
> Pour une exigence définie sur une variation donnée, calculer une différence d’abscisses entre les deux niveaux choisis. Comparer ensuite exclusivement cette durée à la limite.

## Sous-partie 2 (choix B) — Communiquer avec le home-trainer et utiliser ses ordres de commande

L’option suit deux chaînes d’information. La mesure d’inclinaison commande le moteur en mode manuel. Le codage ASCII et le débit servent ensuite à étudier la liaison avec le home-trainer.

Un potentiomètre à trois bornes constitue un **diviseur de tension**. Le CAN transforme la tension du curseur en un entier. Dans une liaison série asynchrone, les bits de départ et d’arrêt délimitent le caractère. L’ordre temporel des bits utiles est défini par le protocole.

### Q1.17

> [!INDICATION]
> Remplacer les deux résistances dans la formule du diviseur. Simplifier d’abord leur somme.

> [!INDICATION]
> Exprimer l’excursion totale en points de déclivité pour en déduire la variation par point.

#### Solution

Le diviseur de tension a pour résistance totale $R_1+R_2=P$. Comme $R_2=kP$,

$$
\boxed{U_{\rm INC}=kV_{\rm REF}}
$$

On suppose que $k$ varie de façon affine avec la déclivité, de 0 à 0,176 sur 30 points. Pour une augmentation d’un point,

$$
\Delta U_{\rm INC}=V_{\rm REF}\,\frac{0{,}176}{30}
$$

Avec une référence de 5 V, on obtient **environ 29,3 mV par point de déclivité**.

La course électrique décrite correspond à une variation de tension de 0 à 0,88 V dans cette option. On exploite la caractéristique affine sur l’intervalle complet.

### Q1.18

> [!INDICATION]
> Diviser la variation de tension par la variation qui représente un pas numérique. Vérifier que les deux tensions sont exprimées dans la même unité.

#### Solution

Dans le modèle de cette sous-partie, un pas du CAN représente $q_B=4{,}88\ \mathrm{mV}$. Pour un point de déclivité,

$$
\Delta N=\frac{\Delta U_{\rm INC}}{q_B}
$$

Le quotient vaut 6,01, soit **environ 6 unités du CAN**.

> [!PIEGE]
> Cette option donne son propre pas de tension. Reprendre le quantum de la sous-partie obligatoire changerait le nombre de pas de la commande.

### Q1.19

> [!INDICATION]
> Lire l’ordonnée du point de départ sur la figure 22. Compter ensuite les points de déclivité sur toute la plage.

#### Solution

La figure 22 donne **$N_0=0$** à $-10\,\%$. La valeur numérique augmente de 6 unités par point de déclivité. Entre $-10\,\%$ et $+20\,\%$, l’écart est de 30 points.

$$
N_{\rm MAX}=N_0+30\times 6
$$

À l’inclinaison maximale, **$N_{\rm MAX}=180$**.

> [!METHODE]
> L’origine des codes se trouve à la borne basse de la plage physique. Pour convertir une déclivité en code, compter l’écart à cette borne.

### Q1.20

> [!INDICATION]
> Conserver la mesure prise au moment de l’impulsion pour définir la cible. À quoi sert la nouvelle mesure dans chaque boucle ?

> [!INDICATION]
> Reprendre les valeurs de Marche et de Sens de la figure 20. Prévoir un arrêt à la cible et un arrêt à la butée.

#### Solution

Une impulsion demande un déplacement de 6 unités du CAN à partir de la lecture initiale. Les seuils de 0 et 180 arrêtent le moteur si une butée est atteinte avant la cible.

```text
Début
Tant que vrai
    val = lire_CAN()
    Si ↑bp_monter et val < 180
        Répéter
            Marche = 1
            Sens = 0
            new_val = lire_CAN()
        Jusqu’à new_val >= val + 6 OU new_val >= 180
        Marche = 0
    Sinon si ↑bp_descendre et val > 0
        Répéter
            Marche = 1
            Sens = 1
            new_val = lire_CAN()
        Jusqu’à new_val <= val - 6 OU new_val <= 0
        Marche = 0
    Sinon
        Marche = 0
    Fin si
Fin tant que
Fin
```

Par exemple, si la lecture initiale est 177, l’ordre de monter doit se terminer à la butée 180. La cible relative resterait au-delà de cette borne. Les inégalités arrêtent aussi la boucle si une lecture franchit le seuil entre deux échantillons.

> [!PIEGE]
> La variable initiale doit rester fixe jusqu’à la fin de la manœuvre. Si elle suivait chaque lecture, la cible se déplacerait pendant le mouvement.

### Q1.21

> [!INDICATION]
> Encadrer la fenêtre des huit bits utiles du chronogramme de la première trame. Relever les niveaux dans l’ordre de transmission.

> [!INDICATION]
> Lister les poids binaires selon la règle de la liaison. Puis traduire l’octet dans la base demandée.

#### Solution

Sur la figure 25, les huit bits utiles lus dans le temps sont **1 0 0 0 1 1 0 0**. Le bit de poids faible arrive en premier. En notation binaire usuelle, l’octet est **00110001**, soit **31 en hexadécimal**, correspondant au caractère ASCII **« 1 »**. Avec les bits de cadrage, la séquence est `0 | 1 0 0 0 1 1 0 0 | 1`.

En attribuant au premier bit le poids $2^0$, les bits à 1 portent les poids $2^0$, $2^4$ et $2^5$. Leur somme vaut 49, que l’on peut aussi écrire en deux chiffres hexadécimaux.

### Q1.22

> [!INDICATION]
> Déterminer quels bits encadrent les données d’un caractère. Compter les caractères que l’énoncé demande d’émettre.

#### Solution

Chaque trame comprend un bit de départ, huit bits utiles et un bit d’arrêt.

$$
N_{\rm bits}=1+8+1
$$

Quatre trames enchaînées forment le message.

$$
N_{\rm tot}=4N_{\rm bits}
$$

Il faut **10 bits par caractère et 40 bits pour la valeur complète**.

> [!PIEGE]
> Le point décimal est un caractère à part entière. Le symbole de l’unité est exclu par le format de message donné.

### Q1.23

> [!INDICATION]
> Faire l’analyse d’unités avec un nombre de bits et un débit en bits par seconde. Convertir le résultat dans l’unité de l’exigence.

#### Solution

Pour un débit $D_b=57{,}6\times10^3\ \mathrm{bit}\cdot\mathrm{s}^{-1}$,

$$
t_{\rm trans}=\frac{N_{\rm tot}}{D_b}
$$

Le temps de transmission des quatre trames est **0,694 ms**. Il est inférieur à la limite de 1 ms de l’exigence 1.2.2.1 dans le modèle série de l’énoncé.

Le calcul suppose les quatre trames enchaînées comme dans le modèle série. La comparaison concerne donc le temps d’émission calculé au débit spécifié.

## Partie 2 — Sciences physiques

## Exercice A — Valoriser l’énergie cinétique d’une rame de métro

Le profil de vitesse permet de chiffrer l’énergie disponible et la puissance du freinage. La dernière partie étudie le mouvement d’un point du volant de stockage.

L’**énergie cinétique** de translation est $E_c=\tfrac12 mv^2$. Une puissance moyenne est un transfert d’énergie divisé par sa durée. Dans le repère de Frenet, le vecteur unitaire tangent suit le mouvement et le vecteur unitaire normal pointe vers le centre de courbure.

### Q1

> [!INDICATION]
> La forme de la trajectoire est donnée dans le texte. Sur chaque segment du graphique, relever le signe et la régularité de la pente.

#### Solution

La trajectoire donnée est rectiligne. Les trois segments de la figure 1 correspondent aux mouvements suivants.

| Phase | Lecture de la vitesse | Nature du mouvement |
|---|---|---|
| 1, de 0 à 10 s | Croît linéairement de 0 à $55\ \mathrm{km}\cdot\mathrm{h}^{-1}$ | Rectiligne uniformément accéléré |
| 2, de 10 à 160 s | Reste à $55\ \mathrm{km}\cdot\mathrm{h}^{-1}$ | Rectiligne uniforme |
| 3, de 160 à 175 s | Décroît linéairement jusqu’à zéro | Rectiligne uniformément ralenti |

> [!METHODE]
> Pour un mouvement rectiligne qui garde son sens, une vitesse affine du temps correspond à une accélération constante. Un palier traduit une accélération nulle.

### Q2

> [!INDICATION]
> Identifier les vitesses au début et à la fin du freinage. Quelle réserve d’énergie peut diminuer sur une voie horizontale ?

> [!INDICATION]
> Relever la durée du freinage et mettre la vitesse en unités SI avant de calculer la puissance.

#### Solution

Sur la trajectoire horizontale, la récupération idéale au freinage correspond à l’énergie cinétique perdue entre la vitesse de palier $v_p$ et l’arrêt. La puissance moyenne maximale récupérable est

$$
P_{\text{récup}}=\frac{m v_p^{\,2}}{2\,\Delta t_{\rm frein}}
$$

La figure donne $v_p=55\ \mathrm{km}\cdot\mathrm{h}^{-1}$, soit environ $15{,}3\ \mathrm{m}\cdot\mathrm{s}^{-1}$, et $\Delta t_{\rm frein}=15\ \mathrm{s}$. Avec $m=1{,}4\times10^5\ \mathrm{kg}$, on obtient **$P_{\text{récup}}\simeq1{,}1\ \mathrm{MW}$**. C’est de l’ordre de la puissance de 550 bouilloires électriques de 2 kW allumées ensemble.

Au freinage, la variation d’énergie cinétique de la rame est négative. L’énergie récupérable est la valeur positive de la perte. Avec les lectures du graphique, elle représente environ 16 MJ, en accord avec les 4,5 kWh fournis avant la question 4.

### Q3

> [!INDICATION]
> Comparer les bornes de vitesse du démarrage et du freinage. Sur quelle grandeur les deux phases diffèrent-elles alors ?

#### Solution

Le démarrage fait gagner la même énergie cinétique, en 10 s. Dans le modèle idéal,

$$
P_{\rm min}=\frac{m v_p^{\,2}}{2\,\Delta t_{\text{démarrage}}}
$$

$$
\frac{P_{\rm min}}{P_{\text{récup}}}=\frac{\Delta t_{\rm frein}}{\Delta t_{\text{démarrage}}}
$$

Le rapport vaut 1,5. **La puissance moyenne minimale de démarrage, environ 1,6 MW, est supérieure à la puissance moyenne maximale récupérable.**

> [!METHODE]
> Pour deux transferts de même énergie, la phase de plus courte durée demande la plus forte puissance moyenne.

### Q4

> [!INDICATION]
> Ramener l’énergie à stocker à l’unité du tableau. Combien d’éléments de chaque technologie faut-il pour atteindre cette capacité ?

> [!INDICATION]
> Une fois le nombre d’éléments trouvé, exploiter la colonne de volume. Vérifier aussi si ces éléments peuvent recevoir l’énergie pendant la durée du freinage.

#### Solution

Pour stocker les $4{,}5\ \mathrm{kWh}$ indiqués, on divise cette énergie par l’énergie nominale d’un élément et on arrondit le nombre $n$ à l’entier supérieur. Le volume total vaut $nV_{\text{élément}}$.

| Stockage | Énergie par élément | Nombre d’éléments | Volume total |
|---|---:|---:|---:|
| Batterie Ni-Cd | 162 Wh | 28 | $42{,}3\ \mathrm{dm}^3$ |
| Supercondensateur | 4,37 Wh | 1 030 | $957{,}9\ \mathrm{dm}^3$ |
| Volant d’inertie | 400 Wh | 12 | $1\,980\ \mathrm{dm}^3$ |

**La batterie Ni-Cd est le stockage le moins encombrant pour ce seul critère de capacité énergétique.**

Si l’on impose aussi d’absorber la puissance moyenne du freinage, il faut que $nP_{\text{élément}}\geq P_{\text{récup}}$. On retient le plus grand des deux effectifs requis par l’énergie et par la puissance. Avec la valeur non arrondie de Q2, on obtient les volumes suivants.

| Stockage | Nombre d’éléments retenu | Volume total arrondi |
|---|---:|---:|
| Batterie Ni-Cd | 2 697 | 4 072 dm³ |
| Supercondensateur | 1 030 | 958 dm³ |
| Volant d’inertie | 34 | 5 610 dm³ |

**Les supercondensateurs sont les moins encombrants sous ces deux contraintes.** Ce calcul sur la puissance moyenne ne garantit pas l’absorption de la pointe de puissance en début de freinage.

> [!PIEGE]
> Un dimensionnement doit garantir une capacité suffisante. Arrondir le nombre d’éléments vers le haut avant de calculer le volume, en utilisant les 4,5 kWh donnés.

### Q5

> [!INDICATION]
> Utiliser la durée du freinage pour identifier un critère que le calcul de volume par capacité ne prenait pas en compte.

> [!INDICATION]
> Comparer les puissances unitaires du tableau et l’ordre de grandeur du nombre d’éléments à installer.

#### Solution

L’énergie du freinage est transférée en une quinzaine de secondes. La puissance est donc aussi un critère de dimensionnement. Un volant accepte **33 kW par élément**, contre 2,10 kW pour un supercondensateur et 0,404 kW pour un élément Ni-Cd. Les 28 éléments Ni-Cd de Q4 plafonnent ensemble à 11,3 kW. À la puissance moyenne calculée en Q2, il faut de l’ordre de **34 volants** pour absorber cette puissance, avec un rendement global de 0,88. Le nombre d’éléments à intégrer reste faible devant le millier de supercondensateurs requis par la capacité d’énergie. Cela fournit un motif possible du choix du volant.

Les douze volants dimensionnés sur la seule énergie atteindraient 396 kW au total. Il faut également dimensionner la puissance, d’où la trentaine de volants estimée sur la moyenne. Les supercondensateurs ont ici un rendement supérieur et restent avantageux en volume. L’intégration d’un nombre réduit de modules est un motif plausible, à distinguer d’un classement sur tous les critères.

### Q6

> [!INDICATION]
> Dessiner d’abord, au point A, la tangente dans le sens du mouvement et le rayon orienté vers le centre.

> [!INDICATION]
> Projeter mentalement chaque accélération proposée sur la tangente. Quel signe doit avoir cette projection quand la vitesse diminue ?

#### Solution

**Le schéma b** représente le ralentissement. La vitesse est tangente au cercle dans le sens de rotation. L’accélération possède une composante normale vers l’axe et une composante tangentielle opposée à $\vec v_A$ puisque la norme de la vitesse diminue.

> [!METHODE]
> Dans le repère de Frenet, la composante tangentielle est la dérivée de la norme de la vitesse. La composante normale mesure le changement de direction de la vitesse.

### Q7

> [!INDICATION]
> Repérer dans l’expression de Frenet le terme qui subsiste pour une vitesse de norme constante. Convertir le rayon en mètres.

#### Solution

Dans le repère de Frenet, la composante normale est dirigée vers le centre de la trajectoire.

$$
a_{An}=\frac{v_A^2}{R}
$$

Avec $v_A=280\ \mathrm{m}\cdot\mathrm{s}^{-1}$ et $R=0{,}35\ \mathrm{m}$, **$a_{An}\simeq2{,}2\times10^5\ \mathrm{m}\cdot\mathrm{s}^{-2}$**, soit environ **$2{,}3\times10^4\,g$**. Cette forte accélération centripète implique des contraintes mécaniques importantes dans le rotor.

Le rapport à l’intensité de la pesanteur s’obtient en divisant par $g\simeq9{,}81\ \mathrm{m}\cdot\mathrm{s}^{-2}$. Il mesure ici l’ordre de grandeur de la sollicitation centripète par rapport à l’effet du poids par unité de masse.

## Exercice B — Intervalle entre les buses d’une tête d’impression

On mesure le même pas entre buses de deux façons. Le micromètre fournit une référence par observation directe. Le motif d’interférences donne une mesure indirecte dont il faut estimer l’incertitude.

L’**interfrange** se mesure perpendiculairement aux franges. Avec plusieurs ouvertures régulièrement espacées, la relation fournie relie le pas des ouvertures à celui des maxima sur l’écran. Pour passer d’une longueur mesurée sur la reproduction à une longueur physique, utiliser le rapport à l’échelle sur la même image.

### Q1

> [!INDICATION]
> Utiliser la rangée dont les centres sont les plus nets. Choisir deux buses éloignées et compter les intervalles entre leurs centres.

> [!INDICATION]
> Convertir la distance lue par comparaison avec plusieurs divisions du micromètre.

#### Solution

Sur la rangée supérieure de la figure 1, mesurer du centre de la deuxième buse au centre de la douzième. Les dix intervalles couvrent environ 8,4 grandes divisions de 0,10 mm sur le micromètre, soit 0,84 mm.

$$
a_1=\frac{L_{10}}{10}
$$

On prend pour référence **$a_1\simeq0{,}084\ \mathrm{mm}$**, soit **84 µm**.

> [!METHODE]
> Le nombre d’intervalles vaut le nombre de centres comptés, diminué d’une unité. Mesurer une grande longueur atténue l’effet d’un décalage à l’une des extrémités.

### Q2

> [!INDICATION]
> Les différentes buses laissent passer des ondes cohérentes issues du même laser. Quel phénomène donne des zones brillantes séparées par des zones sombres ?

#### Solution

Les raies verticales résultent des **interférences** des ondes lumineuses issues des différentes buses de la même rangée. Les raies brillantes correspondent à des interférences constructives.

### Q3

> [!INDICATION]
> Mesurer plusieurs espacements en travers des raies de la figure 2a. Utiliser la flèche pour identifier le pas du quadrillage et étalonner la mesure sur plusieurs grandes divisions.

> [!INDICATION]
> Isoler le pas des buses dans la relation d’interfrange. Mettre la distance à l’écran, l’interfrange et la longueur d’onde dans des unités compatibles.

#### Solution

Sur la figure 2a, la flèche « 1 cm » repère une grande division du quadrillage. À mi-hauteur, la distance horizontale du centre de la première raie à celui de la septième vaut environ 0,80 fois la largeur de neuf grandes divisions. Ces six intervalles couvrent donc $L_6\simeq 0{,}80\times90\ \mathrm{mm}$, soit environ 72 mm sur l’écran.

$$
i_a=\frac{L_6}{6}
$$

Avec **$i_a\simeq12{,}0\ \mathrm{mm}$**, la relation d’interfrange donne

$$
a_2=\frac{\lambda D}{i_a}
$$

Pour $\lambda=532\ \mathrm{nm}$ et $D=1{,}900\ \mathrm{m}$, **$a_2\simeq84{,}2\ \mathrm{\mu m}$**.

Sur le tirage A4, on mesure environ 50,1 mm pour six interfranges et 62,7 mm pour neuf grandes divisions. Le rapport de ces longueurs reste le même si le PDF est agrandi uniformément. L’étalonnage sur plusieurs divisions réduit l’effet d’une erreur de pointage aux extrémités de la flèche.

> [!PIEGE]
> L’image au microscope et celle de l’écran ont des étalons différents. Reporter l’étalon de la figure effectivement mesurée.

### Q4

> [!INDICATION]
> Évaluer la précision avec laquelle on peut pointer les deux centres extrêmes sur la reproduction. Convertir cette estimation sur l’écran, puis tenir compte du nombre d’intervalles.

> [!INDICATION]
> Dans la formule d’incertitude sur $a_2$, comparer les trois contributions sous la racine avant de donner un résultat arrondi.

#### Solution

Sur la reproduction A4, une grande division de 1 cm sur l’écran mesure en moyenne 7,0 mm. Une marge de pointage de l’ordre de 1 mm sur la reproduction à chaque extrémité, modélisée par une loi uniforme, donne une incertitude-type de $1/\sqrt{3}\ \mathrm{mm}$ sur chaque pointé. En supposant ces lectures indépendantes et en utilisant le facteur d’échelle $10/7{,}0$, on obtient

$$
u(i_a)\simeq\frac{10}{7{,}0}\,\frac{\sqrt{2}}{6\sqrt{3}}\ \mathrm{mm}
$$

On trouve 0,19 mm, soit **0,2 mm** après arrondi. En prenant $u(\lambda)=3\ \mathrm{nm}$ et $u(D)=0{,}001\ \mathrm{m}$,

$$
u(a_2)=a_2\sqrt{\left(\frac{u(\lambda)}{\lambda}\right)^2+\left(\frac{u(D)}{D}\right)^2+\left(\frac{u(i_a)}{i_a}\right)^2}
$$

On obtient **$u(a_2)\simeq1{,}5\ \mathrm{\mu m}$**. La lecture de l’interfrange est la principale source d’incertitude.

Une marge maximale de 1 mm sur chaque centre de la reproduction donne une incertitude-type plus petite, car le modèle prend toutes les positions dans cette marge comme équiprobables. L’échelle de l’image est prise comme donnée. Les six intervalles divisent l’incertitude attachée à la longueur totale.

### Q5

> [!INDICATION]
> Prendre la valeur de référence de Q1. Exprimer l’écart de la mesure interférentielle en nombre d’incertitudes-types.

#### Solution

En prenant $a_1$ comme valeur de référence, on calcule l’écart normalisé

$$
z=\frac{\lvert a_2-a_1\rvert}{u(a_2)}
$$

En conservant les valeurs non arrondies de $a_2$ et de $u(a_2)$ calculées avec $i_a=12{,}0\ \mathrm{mm}$, on obtient **$z\simeq0{,}16$**, nettement inférieur au seuil usuel de 2. **La mesure interférentielle est compatible avec la référence de 84 µm.**

Avec les valeurs arrondies, l’intervalle de deux incertitudes-types de part et d’autre de la mesure s’étend de 81,2 à 87,2 µm. Il contient bien la valeur de référence.

### Q6

> [!INDICATION]
> Observer ce qui reste du motif vertical quand les deux rangées sont éclairées. Dans quelle direction apparaît un nouvel espacement ?

> [!INDICATION]
> Associer à chaque direction du motif la séparation des ouvertures dans la direction correspondante.

#### Solution

Avec les deux rangées, les maxima s’organisent en **colonnes de taches lumineuses**. Les buses successives d’une même rangée produisent l’espacement horizontal des colonnes. La séparation verticale entre rangées produit des interférences supplémentaires et module la lumière selon la verticale. Comme les deux rangées sont plus éloignées que deux buses voisines d’une rangée, **le pas des taches selon la verticale est plus petit que l’interfrange horizontal**.

> [!METHODE]
> La relation d’interfrange fait varier dans des sens opposés la période du motif sur l’écran et la séparation des ouvertures. La comparer dans les deux directions explique lequel des deux pas observés est le plus petit.

## Exercice C — Étude d’un système de refroidissement pour microprocesseur

La première étude concerne la conduction à travers la pâte. La seconde porte sur la convection et l’évolution de la température du ventirad entier.

Un **flux thermique** est une puissance. La résistance thermique relie la différence de température à ce flux. La capacité thermique $C$, en joules par kelvin, représente l’énergie à fournir au système pour élever sa température d’un kelvin.

### Q1

> [!INDICATION]
> Relever les températures des deux surfaces en contact avec la pâte. Orienter une flèche pour représenter le flux spontané.

#### Solution

```text
Capsule à 72 °C  →  pâte thermique  →  embase à 60 °C
```

Le transfert thermique spontané se fait **de la capsule chaude vers l’embase plus froide**.

### Q2

> [!INDICATION]
> Écrire la relation entre le flux thermique, l’écart de température et la résistance. Choisir le sens de flux déterminé en Q1.

#### Solution

Le flux thermique $\Phi_{\rm cond}$ est compté positivement de la capsule vers l’embase.

$$
R_{\rm th}=\frac{T_{\rm capsule}-T_{\rm embase}}{\Phi_{\rm cond}}
$$

Avec un écart de 12 K et un flux de 65 W, **$R_{\rm th}\simeq0{,}18\ \mathrm{K}\cdot\mathrm{W}^{-1}$**.

> [!METHODE]
> Un écart de température a la même valeur numérique exprimé en kelvins ou en degrés Celsius. Les deux échelles diffèrent par une constante qui disparaît lors de la soustraction.

### Q3

> [!INDICATION]
> Calculer l’aire de la zone de contact en unités SI avant d’isoler l’épaisseur dans la relation de l’énoncé.

> [!INDICATION]
> Pour le commentaire, comparer l’épaisseur trouvée aux dimensions latérales de la capsule.

#### Solution

L’aire de contact est $S=1{,}104\times10^{-3}\ \mathrm{m}^2$, d’après les dimensions de la capsule.

$$
e=\lambda S R_{\rm th}
$$

En gardant la valeur de $R_{\rm th}$ avant arrondi, on obtient **$e\simeq0{,}61\ \mathrm{mm}$**. L’épaisseur calculée est faible devant les dimensions latérales de la capsule, ce qui est cohérent avec le modèle de couche mince. Une couche mince permet de remplir les irrégularités du contact tout en limitant sa résistance thermique.

> [!PIEGE]
> Convertir les deux longueurs avant de les multiplier. Un millimètre carré représente $10^{-6}\ \mathrm{m}^2$.

### Q4

> [!INDICATION]
> À différence de température fixée, raisonner sur l’efficacité de l’échange avec de l’air renouvelé plus rapidement.

#### Solution

Lorsque le débit d’air augmente, la convection forcée évacue davantage d’énergie par unité de temps pour un même écart de température. La loi de Newton implique que **le coefficient $h$ augmente**.

Pour un ventirad chaud, le flux entrant est négatif. Il devient plus négatif lorsque le débit augmente, ce qui traduit une perte d’énergie plus rapide du ventirad.

### Q5

> [!INDICATION]
> Isoler le ventirad et inventorier les échanges après l’arrêt. Relier la variation d’énergie interne à celle de la température.

> [!INDICATION]
> Substituer la loi de Newton en respectant le signe du flux entrant.

#### Solution

Le ventirad passif échange de la chaleur avec l’air. En l’absence de travail et d’alimentation thermique, son taux de variation d’énergie interne est le flux thermique entrant.

$$
\frac{\mathrm dU}{\mathrm dt}=\Phi_{\rm th}
$$

La température est homogène et la capacité thermique est $C$.

$$
C\frac{\mathrm dT}{\mathrm dt}=hS(T_{\rm air}-T)
$$

$$
\boxed{\frac{\mathrm dT}{\mathrm dt}=-\frac{hS}{C}(T-T_{\rm air})}
$$

> [!PIEGE]
> La loi de l’énoncé compte positivement le flux reçu par le ventirad. Pour un système plus chaud que l’air, la dérivée de la température doit être négative.

### Q6

> [!INDICATION]
> Écrire les unités de la dérivée temporelle et de l’écart de température. En déduire l’unité du rapport de coefficients.

#### Solution

La dérivée $\mathrm dT/\mathrm dt$ s’exprime en $\mathrm{K}\cdot\mathrm{s}^{-1}$ et l’écart $T-T_{\rm air}$ en K. Le facteur $hS/C$ a donc pour unité $\mathrm{s}^{-1}$. **La grandeur $C/(hS)$ est en secondes.**

On peut aussi utiliser directement les grandeurs physiques. La capacité thermique s’exprime en joules par kelvin et $hS$ en watts par kelvin. Leur rapport est en joules par watt, donc en secondes.

### Q7

> [!INDICATION]
> Identifier la température initiale et la valeur pour laquelle le flux s’annule. Déterminer le signe de la dérivée entre ces deux valeurs.

> [!INDICATION]
> Comparer la vitesse de refroidissement au début et au voisinage de l’équilibre.

#### Solution

Avec $\tau=C/(hS)$ et $T$ exprimée en degrés Celsius, la solution qui vérifie la condition initiale est

$$
T(t)=22+38\exp(-t/\tau)
$$

L’allure est celle d’une **courbe décroissante et convexe partant de 60 °C**, qui tend vers l’**asymptote horizontale à 22 °C**.

```text
T (°C)
   ↑
60 ●
   │ ╲
   │   ╲
   │     ╲___
   │         ╲________
22 ┆····························
   └───────────────────────────→ t
   0
```

> [!METHODE]
> Tracer l’horizontale d’équilibre en pointillés puis l’allure de la courbe. Le taux de refroidissement diminue avec l’écart à cette horizontale.

### Q8

> [!INDICATION]
> Évaluer l’équation différentielle à l’instant initial. Repérer le facteur qui multiplie l’écart de température.

> [!INDICATION]
> Pour interpréter le temps caractéristique, observer ce que vaut la solution à cet instant.

#### Solution

L’équation différentielle donne la pente initiale.

$$
T'(0)=-\frac{38\ \mathrm K}{\tau}
$$

Plus $\tau$ est grand, plus la pente en valeur absolue est faible et plus le refroidissement est lent. **$\tau=C/(hS)$ est la constante de temps thermique.** Au bout de $\tau$, l’écart à la température de l’air est divisé par $\exp(1)$ et vaut environ 37 % de sa valeur initiale.

Une plus grande capacité thermique et une plus faible conductance thermique $hS$ augmentent toutes deux la durée caractéristique. Dans le premier cas, une même énergie échangée modifie moins la température. Dans le second, à même écart de température, la puissance échangée diminue.

## Bilan

- **Inclinaison et mesure.** Partir de la définition géométrique de la déclivité. Passer d’une exigence à des altitudes, puis d’un pas de CAN à une variation de déclivité. Q1.4 et Q1.6 entraînent à signer un dénivelé et à séparer ce qui est mesuré de ce qui est estimé.
- **Équilibre, commande et transmission.** En statique, choisir le point de calcul des moments pour éliminer une réaction. Dans la commande impulsionnelle, conserver la mesure de départ et arrêter la manœuvre à la première limite atteinte. Pour le temps de communication, compter les bits de trame avant d’utiliser le débit.
- **Énergie du métro.** Séparer le dimensionnement en capacité de celui en puissance. Savoir lire une durée et convertir la vitesse en unités SI permet de traiter toute la première moitié de l’exercice.
- **Interférences et incertitudes.** Mesurer sur plusieurs intervalles, calibrer sur la même image et relativiser la comparaison par l’incertitude. Q4 et Q5 de l’exercice B distinguent la précision d’une mesure de son accord avec une référence.
- **Refroidissement.** Écrire le bilan de puissance avec le signe du flux, puis identifier la température d’équilibre et la constante de temps. Le même raisonnement s’applique à un objet dont la température peut être considérée uniforme.
