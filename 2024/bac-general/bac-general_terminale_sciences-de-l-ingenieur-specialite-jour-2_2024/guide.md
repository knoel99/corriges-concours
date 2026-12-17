# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/912d3344cf850e4c301688b6ebb8d106e99ffcc9#diff-5ff4b04dd6fd1762738edbf84b6018262529f6ea626d4c195761670d62984433) |

## Présentation du sujet

Le sujet du jeudi 20 juin 2024 propose deux parties obligatoires sur des copies séparées. Le temps indicatif est de 3 h pour les sciences de l’ingénieur (coefficient 12) et de 1 h pour les sciences physiques (coefficient 4). La calculatrice avec mode examen actif ou la calculatrice sans mémoire est autorisée. Les DR1 et DR2 sont à joindre à la copie de sciences de l’ingénieur.

L’étude de l’attelle va du dimensionnement de M1 à la stabilisation de la vitesse, puis au traitement et à l’enregistrement des mesures. En physique, le premier exercice mobilise le travail d’une force et l’énergie cinétique. Le second relie l’énergie des photons au fonctionnement du panneau et aux mesures de charge d’un téléphone.

Les conversions de Q1.8, le DR2 et le calcul de transfert sont de bons points d’entrée. Les résultats intermédiaires fournis dans l’énoncé permettent de poursuivre après un calcul ou une lecture difficile. Garder du temps pour les comparaisons finales avec la fiche du téléphone et le rendement annoncé. En cas de blocage, ouvrir une indication et reprendre la recherche avant de lire la solution.

## Partie 1 — Sciences de l’ingénieur

L’attelle de rééducation d’épaule mobilise passivement le bras du patient. Le bloc-moteur M1 commande le mouvement d’épaule. On vérifie d’abord s’il peut entraîner le bras, puis on étudie sa vitesse sous charge et l’exploitation des mesures angulaires.

## Sous-partie 1 — Aptitude à la mise en mouvement du bras du patient

Le bras et l’avant-bras du patient chargent l’attelle. On examine d’abord la position la plus défavorable du modèle, puis on remonte de la sortie du réducteur vers l’arbre du moteur.

**Rappel de cours.** Pour les forces de la figure 4, le moment autour de l’axe $(O,\vec z)$ vaut, en valeur absolue, le produit de la norme de la force par son bras de levier. Dans le plan perpendiculaire à cet axe, le bras de levier est la distance de O à la droite d’action de la force. En rotation, la puissance mécanique est le produit du couple par la vitesse angulaire. Le rendement rapporte la puissance utile à la puissance absorbée.

### Q1.1

> [!INDICATION]
> Sur la figure 3, repérer le point commun au bâti et au sous-ensemble mobile. Quel mouvement l’arbre de M1 autorise-t-il ?

#### Solution

La liaison entre le sous-ensemble mobile S1 et le bâti S0 est un **pivot d’axe $(O,\vec z)$**. Le mouvement de S1 par rapport à S0 est une **rotation autour de cet axe**.

> [!METHODE]
> Pour identifier complètement l’axe d’une liaison, donner un point et une direction. Deux axes parallèles qui ne passent pas par le même point correspondent à des modèles différents.

### Q1.2

> [!INDICATION]
> Isoler S1. Repérer les trois forces verticales et le couple exercé par M1.

> [!INDICATION]
> Lire les bras de levier projetés suivant $\vec x$. Déterminer le signe de chaque moment en utilisant l’orientation de $\vec z$.

#### Solution

Les forces de normes $F_A$ et $F_B$ exercées en A et B, ainsi que le poids appliqué en G, sont dirigées suivant $-\vec y$. Leurs moments en O projetés sur $\vec z$ sont négatifs.

Les distances sont projetées suivant $\vec x$. On note ces projections $d_A$, $d_B$ et $d_G$. Le pivot idéal a un moment axial nul et le couple moteur agit dans le sens positif.

Le théorème du moment statique projeté sur $\vec z$ donne

$$
C_{\mathrm{MR1}}-d_A F_A-d_B F_B-d_G mg=0
$$

D’où, avec les distances exprimées en mètres,

$$
C_{\mathrm{MR1}}=0{,}400\times40+0{,}410\times20+0{,}435\times3{,}1\times10
$$

$$
\boxed{C_{\mathrm{MR1}}\simeq37{,}7\,\mathrm{N\cdot m}}
$$

> [!METHODE]
> Sur la figure 4, les points A, B et G sont à droite de O. Les forces verticales dirigées vers le bas en ces points tendent donc à faire tourner S1 dans le sens horaire. Pour chacune de ces forces de norme $F_X$ appliquée en X, le moment en O projeté sur $\vec z$ vaut $-d_X F_X$. Convertir les bras de levier en mètres pour obtenir des newtons-mètres.

### Q1.3

> [!INDICATION]
> Repérer le sommet le plus haut parmi les petites oscillations de la mesure. Lire son abscisse et son ordonnée en projetant ce même point sur les axes.

#### Solution

Sur la figure 6 du PDF, le point le plus haut de la courbe est légèrement sous la graduation $40\,\mathrm{N\cdot m}$. En le projetant sur les axes, on lit un **couple maximal d’environ $39\,\mathrm{N\cdot m}$** pour une **position angulaire d’environ $95^\circ$**.

> [!METHODE]
> Quand un sommet se trouve entre deux graduations, estimer sa position par interpolation visuelle. La précision dépend de l’espacement des graduations et de l’épaisseur du trait.

### Q1.4

> [!INDICATION]
> Prendre la mesure comme référence. Pour appliquer le seuil de 5 %, rapporter la valeur absolue de l’écart à cette référence et exprimer le résultat en pourcentage.

#### Solution

En prenant la mesure expérimentale comme référence,

$$
\varepsilon=\frac{\lvert C_{\mathrm{MR1,exp}}-C_{\mathrm{MR1}}\rvert}{C_{\mathrm{MR1,exp}}}\times100\,\%
$$

$$
\varepsilon\simeq\frac{\lvert39-37{,}7\rvert}{39}\times100\,\%
$$

$$
\boxed{\varepsilon\simeq3{,}3\,\%}
$$

Cet écart est inférieur à 5 %. **Le modèle est valide selon le critère du sujet pour ce chargement.** Des frottements dans la liaison et des incertitudes sur les mesures ou les efforts modélisés peuvent contribuer à l’écart.

> [!METHODE]
> Une validation expérimentale porte sur la grandeur et le chargement comparés. Préciser les conditions de l’essai quand on formule la conclusion.

### Q1.5

> [!INDICATION]
> Convertir la vitesse du bras en radians par seconde. Pour la vitesse du moteur, lire le rapport de réduction et utiliser le nombre de degrés dans un tour.

#### Solution

Le bras articulé tourne à $175\,^\circ\mathrm{\cdot min^{-1}}$. Pour convertir sa vitesse, on utilise $\pi/180$ radians par degré et $60$ secondes par minute.

$$
\omega_{\mathrm{MR1}}=175\,\frac{\pi}{180\times60}\,\mathrm{rad\cdot s^{-1}}
$$

$$
\boxed{\omega_{\mathrm{MR1}}\simeq5{,}09\times10^{-2}\,\mathrm{rad\cdot s^{-1}}}
$$

Le rapport de réduction $r$ de la figure 7 vaut $1/6000$ et correspond à la vitesse de sortie divisée par la vitesse d’entrée. Un tour représente $360^\circ$.

$$
N_{\mathrm{M1}}=\frac{175}{360\,r}\,\mathrm{tr\cdot min^{-1}}
$$

$$
\boxed{N_{\mathrm{M1}}\simeq2\,916{,}7\,\mathrm{tr\cdot min^{-1}}}
$$

On retrouve les $2\,916\,\mathrm{tr\cdot min^{-1}}$ annoncés dans la question à moins d’un tour par minute près.

> [!METHODE]
> Le moteur est à l’entrée du réducteur. Comme $r$ est inférieur à 1, sa vitesse est supérieure à celle du bras. Cette vérification permet de repérer une inversion du rapport.

### Q1.6

> [!INDICATION]
> Écrire la puissance mécanique de chaque côté du réducteur à partir d’un couple et d’une vitesse angulaire.

> [!INDICATION]
> Former le rapport sortie sur entrée. Utiliser le rapport de réduction pour éliminer les vitesses et choisir le couple de sortie prévu pour l’ensemble des exercices.

#### Solution

Avec le rendement $\eta_r$ du réducteur, le rapport des puissances mécaniques s’écrit

$$
\eta_r=\frac{C_{\mathrm{MR1}}\omega_{\mathrm{MR1}}}{C_{\mathrm{M1}}\omega_{\mathrm{M1}}}
$$

En remplaçant le rapport des vitesses angulaires par $r$, on obtient

$$
C_{\mathrm{M1}}=\frac{C_{\mathrm{MR1}}r}{\eta_r}
$$

L’application numérique utilise le couple de dimensionnement de $44\,\mathrm{N\cdot m}$ et le rendement de 24 % de la figure 7.

$$
C_{\mathrm{M1}}=\frac{44}{6000\times0{,}24}\,\mathrm{N\cdot m}
$$

$$
\boxed{C_{\mathrm{M1}}\simeq30{,}6\times10^{-3}\,\mathrm{N\cdot m}}
$$

> [!PIEGE]
> Relire le périmètre des calculs de couple. La Q1.2 concerne la posture de l’essai. La Q1.6 considère le cas de dimensionnement retenu pour l’ensemble des exercices.

### Q1.7

> [!INDICATION]
> Dans la figure 7, retrouver le couple et la vitesse nominaux sur le bloc M1. Comparer chaque grandeur à sa valeur calculée, dans les mêmes unités.

#### Solution

Le couple demandé d’environ $30{,}6\,\mathrm{mN\cdot m}$ est inférieur au couple nominal de $87\,\mathrm{mN\cdot m}$. La vitesse demandée d’environ $2\,917\,\mathrm{tr\cdot min^{-1}}$ est inférieure à la vitesse nominale de $6\,300\,\mathrm{tr\cdot min^{-1}}$ (figure 7). **Les deux comparaisons valident le choix du moteur pour le dimensionnement étudié.**

## Sous-partie 2 — Correction de vitesse angulaire

La simulation compare le mouvement en boucle ouverte, à tension moyenne fixée, au mouvement avec compensation du couple résistant. La vitesse à maintenir est $175\,^\circ\mathrm{\cdot min^{-1}}$.

**Rappel de cours.** En régime établi, la tension appliquée à un moteur à courant continu est la somme de la chute de tension résistive et de la force contre-électromotrice, proportionnelle à la vitesse. Un couple résistant plus fort demande plus de courant. À tension appliquée fixée, la chute de tension résistive augmente et la vitesse diminue. La commande MLI agit sur la tension moyenne en faisant varier la durée des impulsions.

### Q1.8

> [!INDICATION]
> Le décalage est un angle signé. Pour la vitesse, traiter séparément le changement d’unité d’angle et le changement d’unité de temps.

#### Solution

Le décalage de $-70^\circ$ vaut

$$
\mathrm{dec\_angle}=-70\,\frac{\pi}{180}\,\mathrm{rad}
$$

$$
\boxed{\mathrm{dec\_angle}\simeq-1{,}22\,\mathrm{rad}}
$$

Pour passer des radians aux degrés, on multiplie par $180/\pi$. Pour passer d’une vitesse par seconde à une vitesse par minute, on multiplie par 60. Le coefficient qui transforme une vitesse en radians par seconde en une vitesse en degrés par minute est donc

$$
K=60\,\frac{180}{\pi}
$$

$$
\boxed{K\simeq3\,438}
$$

> [!PIEGE]
> À vitesse constante, le déplacement angulaire en une minute est soixante fois celui en une seconde. La valeur numérique de la vitesse en radians par minute est donc soixante fois celle en radians par seconde.

### Q1.9

> [!INDICATION]
> Identifier la courbe de vitesse par son type de trait et lire sa plus petite valeur sur l’axe associé.

> [!INDICATION]
> Rapporter la baisse à la consigne. Penser ensuite à une commande qui adapte la tension aux variations de charge.

#### Solution

Sur la figure 10, on lit le minimum de la courbe pleine de vitesse sur l’axe de gauche. Il est d’environ $140\,^\circ\mathrm{\cdot min^{-1}}$, vers 29 s. Pour une consigne $\omega_{\mathrm c}$ de $175\,^\circ\mathrm{\cdot min^{-1}}$,

$$
\varepsilon_{\mathrm v}=\frac{\omega_{\mathrm c}-\omega_{\min}}{\omega_{\mathrm c}}\times100\,\%
$$

$$
\varepsilon_{\mathrm v}\simeq\frac{175-140}{175}\times100\,\%
$$

$$
\boxed{\varepsilon_{\mathrm v}\simeq20\,\%}
$$

**La tolérance de 5 % est dépassée.** On peut augmenter automatiquement la tension moyenne du moteur lorsque le courant augmente sous l’effet du couple résistant. Cette compensation limite la chute de vitesse.

> [!METHODE]
> Le maximum du couple résistant est proche du minimum de vitesse. Cette concordance est cohérente avec le comportement du moteur sous charge à tension fixée.

### Q1.10

> [!INDICATION]
> Suivre le trajet du signal issu de la mesure du courant jusqu’au bloc A. Déterminer ce que la correction doit faire à la tension de commande quand ce courant augmente.

#### Solution

Placer le signe **+** à l’entrée $U_V$ et le signe **+** à l’entrée $U_{\mathrm{compens}}$ du bloc A sur le DR1.

$$
\boxed{U_{\mathrm{corr}}=U_V+U_{\mathrm{compens}}}
$$

La tension mesurée $U_R$ augmente avec le courant moteur. Après amplification, sa contribution augmente la tension de commande.

> [!METHODE]
> La petite résistance de mesure transforme le courant en une tension qui lui est proportionnelle, selon la loi d’Ohm. L’amplification règle ensuite l’importance de la compensation.

### Q1.11

> [!INDICATION]
> Sur une période, pondérer chacune des deux tensions par la fraction de temps pendant laquelle elle est présente. Isoler le rapport cyclique.

#### Solution

Le signal MLI est à $12\,\mathrm V$ pendant la fraction $\delta_{90}$ de la période et à $0\,\mathrm V$ le reste du temps. Sa tension moyenne vaut $U_{\mathrm{alim}}\delta_{90}$. D’où

$$
\delta_{90}=\frac{U_{\mathrm{corr,mot}}}{U_{\mathrm{alim}}}
$$

$$
\delta_{90}=\frac{6{,}9}{12}
$$

$$
\boxed{\delta_{90}=57{,}5\,\%}
$$

> [!METHODE]
> Pour un signal rectangulaire, la tension moyenne est l’aire sous un motif divisée par la période. Le rapport cyclique est un rapport de durées compris entre 0 et 1.

### Q1.12

> [!INDICATION]
> Sur la figure 12, retrouver l’échelle réservée à la vitesse. Estimer le minimum avec les petites graduations, puis appliquer la méthode de Q1.9.

#### Solution

Sur la figure 12, le creux de la courbe pleine, lu sur l’axe de droite vers 24 à 25 s, donne environ $172{,}7\,^\circ\mathrm{\cdot min^{-1}}$. La chute maximale par rapport à la vitesse à vide $\omega_0$ vaut

$$
\varepsilon_{\mathrm v}=\frac{\omega_0-\omega_{\min}}{\omega_0}\times100\,\%
$$

$$
\varepsilon_{\mathrm v}\simeq\frac{175-172{,}7}{175}\times100\,\%
$$

$$
\boxed{\varepsilon_{\mathrm v}\simeq1{,}3\,\%}
$$

> [!PIEGE]
> Sur deux figures successives, une même grandeur peut changer d’axe et d’échelle. En figure 12, le fort grossissement vertical rend visible une faible variation de vitesse.

### Q1.13

> [!INDICATION]
> Déterminer l’intervalle autorisé par la tolérance. Vérifier que la courbe reste entre ses deux bornes pendant toute la simulation.

#### Solution

La tolérance est de $\pm5\,\%$ autour de $175\,^\circ\mathrm{\cdot min^{-1}}$. La plage autorisée va de $166{,}25\,^\circ\mathrm{\cdot min^{-1}}$ à $183{,}75\,^\circ\mathrm{\cdot min^{-1}}$. Sur la figure 12, la vitesse simulée reste entre environ $172{,}7\,^\circ\mathrm{\cdot min^{-1}}$ et $175\,^\circ\mathrm{\cdot min^{-1}}$. **La compensation statique satisfait l’exigence de vitesse pour l’exercice simulé.**

> [!METHODE]
> Le calcul d’une chute maximale vérifie la borne basse. Le maximum lu sur la courbe permet aussi de vérifier la borne haute.

## Sous-partie 3 — Gestion et suivi des mouvements

L’opérateur règle les limites de l’exercice sur la télécommande. Le potentiomètre lié à l’arbre de sortie de M1 fournit une tension proportionnelle à l’angle. Après filtrage et adaptation, le microcontrôleur numérise cette tension. L’enregistrement CSV permet de retrouver les données d’une séance à l’autre.

**Rappel de cours.** Un convertisseur analogique-numérique associe à une plage de tensions un ensemble fini de codes entiers. La transmission série envoie chaque octet de données dans une trame qui comprend aussi des bits de service. La capacité du support s’exprime ici en octets et le débit de transmission en bits par seconde.

### Q1.14

> [!INDICATION]
> Dans le tableau de la figure 14, croiser le mouvement étudié avec la ligne de réglage de la limite inférieure. Quelle extrémité de la plage fixe le minimum autorisé ?

#### Solution

Dans la colonne « Flexion/Extension » de la figure 14, la ligne « Limite inférieure » donne une plage de $20^\circ$ à $175^\circ$. La borne basse est $20^\circ$. Ligne 8 du DR2, écrire **`L_BASSE = 20`**.

> [!PIEGE]
> La figure 14 indique les plages de réglage. La figure 15 indique notamment la valeur initiale utilisée à défaut de valeur enregistrée. La constante du DR2 décrit une borne de réglage.

### Q1.15

> [!INDICATION]
> Retrouver la fonction dédiée à la lecture du clavier. Sa valeur de retour doit être affectée à `clav`, comme lors du rafraîchissement en fin de boucle.

#### Solution

Ligne 15 du DR2, écrire **`clav ← acqClavier()`** pour lire le code de la touche au début du traitement.

> [!METHODE]
> La condition de cette boucle est testée dès l’entrée. La première acquisition de la touche fournit le code sur lequel ce premier test s’applique.

### Q1.16

> [!INDICATION]
> Comparer le traitement de la touche « − » et celui de la touche « + ». Quel changement doit subir la valeur courante avant le contrôle de la borne ?

#### Solution

Ligne 20 du DR2, écrire **`limiteInf ← limiteInf - 1`**. Le test qui suit ramène la valeur à `L_BASSE` si celle-ci est franchie.

> [!METHODE]
> Une pression fait évoluer la valeur courante d’un pas. Le test suivant maintient la valeur à la borne si le pas la franchit.

### Q1.17

> [!INDICATION]
> Pour le quantum, diviser l’étendue de tension par le nombre de codes accessibles sur 10 bits.

> [!INDICATION]
> Utiliser la pente de la droite du potentiomètre pour obtenir les tensions. Les exprimer ensuite en multiples du quantum et préciser la convention utilisée pour obtenir des entiers.

#### Solution

Le CAN de 10 bits dispose de $2^{10}$ codes. Sur une plage de $0$ à $5\,\mathrm V$,

$$
q=\frac{U_{\max}-U_{\min}}{2^{10}}
$$

$$
q=\frac{5}{1024}\,\mathrm V
$$

$$
\boxed{q\simeq4{,}88\times10^{-3}\,\mathrm V}
$$

La caractéristique linéaire du potentiomètre (figure 16) donne, pour $\beta$ exprimé en degrés,

$$
U_\beta=\frac{5}{200}\,\beta\,\mathrm V
$$

$$
\boxed{U_{20^\circ}=0{,}50\,\mathrm V}
$$

$$
\boxed{U_{180^\circ}=4{,}50\,\mathrm V}
$$

Avec le quantum non arrondi, on obtient

$$
\frac{U_{20^\circ}}{q}=102{,}4
$$

$$
\frac{U_{180^\circ}}{q}=921{,}6
$$

Par arrondi à l’entier le plus proche, **$N_{20^\circ(10)}=102$** et **$N_{180^\circ(10)}=922$**. Les seuils de décision entre deux codes restent indéterminés. Avec une quantification par partie entière, les codes seraient 102 et 921.

> [!PIEGE]
> Les 1 024 codes du CAN sont numérotés de 0 à 1 023. Le nombre de codes et la plus grande valeur du code désignent deux grandeurs différentes. Garder le quantum exact jusqu’au calcul des codes évite qu’un arrondi intermédiaire change le résultat.

### Q1.18

> [!INDICATION]
> Calculer le nombre d’exercices du mois. Séparer la place occupée par l’en-tête de celle des lignes ajoutées à chaque exercice.

#### Solution

La prescription prévoit 120 exercices et un enregistrement par exercice. On ajoute la ligne d’en-tête une fois. En comptant 64 octets au maximum par enregistrement, on obtient

$$
V_{\max}=152+30\times4\times64
$$

$$
\boxed{V_{\max}=7\,832\,\text{octets}}
$$

Ce volume représente environ $7{,}8\,\mathrm{ko}$. La clé de $2\,\mathrm{Go}$ offre une capacité de $2\times10^9$ octets, **largement suffisante**, y compris pour une prescription de durée usuelle supérieure.

> [!METHODE]
> Si la durée vaut $d$ jours, le volume majoré en octets est $152+256d$. L’en-tête reste fixe et les nouvelles lignes occupent au plus 256 octets par jour.

### Q1.19

> [!INDICATION]
> Compter tous les bits de la trame qui transporte un octet de données.

> [!INDICATION]
> Mettre au numérateur le nombre de bits qui transitent pour l’ensemble de l’enregistrement et utiliser le débit en bits par seconde.

#### Solution

Chaque octet nécessite 11 bits sur la liaison UART, soit 1 bit de départ, 8 bits de données, 1 bit de parité et 1 bit d’arrêt. Pour 64 octets, on transmet donc 704 bits. Au débit binaire $D$ donné,

$$
t_{\mathrm{transfert}}=\frac{64\times11}{D}
$$

$$
t_{\mathrm{transfert}}=\frac{704}{9\,600}\,\mathrm s
$$

$$
\boxed{t_{\mathrm{transfert}}\simeq73\,\mathrm{ms}}
$$

Sous l’hypothèse de l’énoncé, **ce délai est très court à l’échelle d’un retrait manuel de la clé USB**.

> [!PIEGE]
> La parité paire fixe la valeur du bit de parité en fonction des données. Ce bit occupe une position dans chaque trame, quelle que soit sa valeur.

### Q1.20

> [!INDICATION]
> Reprendre ce que permettent le réglage, le capteur et le fichier sauvegardé. Utiliser le volume et le temps de transfert pour justifier le suivi dans la durée.

#### Solution

**L’attelle permet un suivi d’un patient au fil des séances.** Le réglage des limites personnalise l’exercice et le capteur fournit la position angulaire. Les enregistrements CSV sur la clé dédiée au patient permettent de conserver les données des séances, de comparer les amplitudes et d’ajuster les limites lors des séances suivantes. Le faible volume par enregistrement et le transfert d’environ 73 ms sont compatibles avec ce suivi.

## Partie 2 — Sciences physiques

Les deux exercices valent chacun 10 points. Les questions reprennent leur numérotation au début de chaque exercice.

## Exercice A — Les accélérateurs de particules au service de la médecine

On suit un proton initialement au repos entre les deux armatures, de O à A. On cherche le travail de la force électrique, puis on vérifie les hypothèses du calcul.

**Rappel de cours.** Dans la relation vectorielle entre force électrique et champ, la charge de la particule est algébrique. Le théorème de l’énergie cinétique relie la variation de l’énergie cinétique à la somme des travaux des forces extérieures sur le trajet étudié.

### Q1

> [!INDICATION]
> Partir de la relation vectorielle entre force électrique et champ. Utiliser le signe de la charge du proton au passage à la norme.

#### Solution

La force électrique sur le proton vérifie

$$
\vec F_{\mathrm e}=q\vec E
$$

La charge $q$ du proton étant positive, la norme vaut

$$
\boxed{F_{\mathrm e}=qE}
$$

> [!METHODE]
> Pour une charge quelconque, on multiplie la norme du champ par la valeur absolue de la charge. Le signe de la charge détermine le sens de la force.

### Q2

> [!INDICATION]
> Suivre le trajet indiqué de O à A. Le proton démarre au repos et il est soumis essentiellement à la force électrique. Utiliser ensuite le signe de sa charge pour orienter le champ.

#### Solution

La force électrique accélère le proton initialement au repos de O vers A. **Les deux vecteurs sont horizontaux et dirigés vers A, suivant le sens positif de l’axe $x$.** Les deux flèches partent de M et se superposent. On choisit des échelles indépendantes pour le champ $\vec E$ et la force $\vec F_{\mathrm e}$.

```text
          y
          ↑
          │           E        │
source ── O · · · •───→────→ · A ──→ x
          │       M        Fₑ  │
      armature O           armature A
```

### Q3

> [!INDICATION]
> Rappeler dans quel sens les lignes de champ traversent un condensateur entre ses armatures. Appliquer cette règle au sens trouvé en Q2.

#### Solution

Le champ électrique est dirigé de l’armature positive vers l’armature négative. Il pointe de O vers A, donc **l’armature en O est positive et celle en A est négative**.

### Q4

> [!INDICATION]
> Écrire le travail comme un produit scalaire. Quel est l’angle entre la force et le déplacement ?

#### Solution

La force électrique est constante et de même sens que le déplacement $\overrightarrow{OA}$. Le produit scalaire vaut donc

$$
\boxed{W_{O\to A}(\vec F_{\mathrm e})=qEL}
$$

> [!METHODE]
> Pour une force constante, le signe du travail est celui du cosinus de l’angle entre les vecteurs force et déplacement. Une force qui agit dans le sens du mouvement fournit un travail positif.

### Q5

> [!INDICATION]
> Appliquer le théorème de l’énergie cinétique entre O et A. Utiliser la condition initiale pour simplifier le membre de gauche.

> [!INDICATION]
> Reprendre le travail calculé en Q4. Isoler le champ, puis vérifier la cohérence des unités dans l’application numérique.

#### Solution

En négligeant le poids, le théorème de l’énergie cinétique donne

$$
E_{\mathrm c}(A)-E_{\mathrm c}(O)=qEL
$$

Le proton étant initialement au repos, $E_{\mathrm c}(O)$ est nul. On en déduit

$$
E=\frac{E_{\mathrm c}(A)}{qL}
$$

$$
E=\frac{6{,}4\times10^{-12}}{1{,}6\times10^{-19}\times1{,}0}\,\mathrm{V\cdot m^{-1}}
$$

$$
\boxed{E=4{,}0\times10^7\,\mathrm{V\cdot m^{-1}}}
$$

> [!METHODE]
> Un joule par coulomb correspond à un volt. Le quotient d’une énergie par une charge et une longueur s’exprime donc en volts par mètre.

### Q6

> [!INDICATION]
> Calculer séparément la norme de la force électrique et celle du poids. Former un rapport pour comparer leurs ordres de grandeur.

#### Solution

La norme de la force électrique vaut

$$
F_{\mathrm e}=qE
$$

$$
F_{\mathrm e}=1{,}6\times10^{-19}\times4{,}0\times10^7\,\mathrm N
$$

$$
\boxed{F_{\mathrm e}=6{,}4\times10^{-12}\,\mathrm N}
$$

La norme du poids vaut

$$
P=mg
$$

$$
P=1{,}7\times10^{-27}\times9{,}8\,\mathrm N
$$

$$
\boxed{P\simeq1{,}7\times10^{-26}\,\mathrm N}
$$

Le rapport $F_{\mathrm e}/P$ est d’environ $3{,}8\times10^{14}$. **Le poids est bien négligeable devant la force électrique.**

> [!METHODE]
> Le rapport des normes des forces est aussi celui des normes des accélérations qu’elles produiraient séparément sur le même proton. Une comparaison d’ordres de grandeur permet ainsi de vérifier l’hypothèse du calcul.

### Q7

> [!INDICATION]
> Utiliser l’énergie cinétique classique et isoler la vitesse.

> [!INDICATION]
> Exprimer la vitesse trouvée en fraction de la célérité de la lumière, puis examiner la précision que l’on peut attendre du modèle classique.

#### Solution

Dans le modèle classique, $E_{\mathrm c}(A)=mv_A^2/2$. On isole la vitesse

$$
v_A=\sqrt{\frac{2E_{\mathrm c}(A)}{m}}
$$

$$
v_A=\sqrt{\frac{2\times6{,}4\times10^{-12}}{1{,}7\times10^{-27}}}\,\mathrm{m\cdot s^{-1}}
$$

$$
\boxed{v_A\simeq8{,}7\times10^7\,\mathrm{m\cdot s^{-1}}}
$$

Cette vitesse représente environ $0{,}29\,c$. **Le modèle classique fournit une estimation. Une détermination précise demande de tenir compte des effets relativistes.**

## Exercice B — Chargeur solaire

L’exercice distingue la capacité du silicium à exploiter les photons, la durée de charge déduite des mesures et le rendement du panneau dans l’expérience.

**Rappel de cours.** L’énergie d’un photon est proportionnelle à sa fréquence. Dans le vide, la longueur d’onde est inversement proportionnelle à cette fréquence. Une puissance est une énergie transférée par unité de temps. Un rendement compare deux puissances qui correspondent au même fonctionnement.

### Q1

> [!INDICATION]
> Distinguer deux étapes dans la cellule. Que produit l’absorption d’un photon suffisamment énergétique et qu’est-ce qui permet de recueillir un courant ?

#### Solution

Par **effet photovoltaïque**, un photon suffisamment énergétique absorbé par le silicium peut libérer un électron mobile et laisser un trou. Le champ électrique interne de la cellule sépare ces charges. Leur collecte aux contacts permet d’alimenter le circuit extérieur fermé.

### Q2

> [!INDICATION]
> La constante de Planck est en joules-secondes. Commencer par exprimer le seuil d’énergie en joules.

> [!INDICATION]
> Isoler la fréquence dans la relation de Planck, puis utiliser la relation de propagation dans le vide.

#### Solution

Avec $1\,\mathrm{eV}$ correspondant à $1{,}60\times10^{-19}\,\mathrm J$, le seuil d’énergie vaut

$$
\Delta E=1{,}12\times1{,}60\times10^{-19}\,\mathrm J
$$

On utilise la relation de Planck puis la relation entre fréquence et longueur d’onde dans le vide.

$$
f_{\mathrm S}=\frac{\Delta E}{h}
$$

$$
\boxed{f_{\mathrm S}\simeq2{,}70\times10^{14}\,\mathrm{Hz}}
$$

$$
\lambda_{\mathrm S}=\frac{c}{f_{\mathrm S}}
$$

$$
\boxed{\lambda_{\mathrm S}\simeq1{,}1\,\mu\mathrm m}
$$

> [!METHODE]
> Des joules divisés par des joules-secondes donnent des hertz. Une célérité en mètres par seconde divisée par une fréquence en hertz donne des mètres.

### Q3

> [!INDICATION]
> Réécrire la condition sur l’énergie d’un photon comme une condition sur sa longueur d’onde. Comparer le seuil aux longueurs d’onde du visible.

#### Solution

Un photon peut libérer un électron si sa fréquence est au moins $f_{\mathrm S}$, donc si sa longueur d’onde est au plus $\lambda_{\mathrm S}$. Le rayonnement solaire comporte notamment de la lumière visible, de longueurs d’onde inférieures à $1{,}1\,\mu\mathrm m$. **Une partie du spectre solaire fournit donc des photons assez énergétiques pour faire fonctionner le panneau.**

> [!PIEGE]
> Une longueur d’onde plus courte correspond à une fréquence plus élevée. Dans le visible, on est entre environ 400 et 800 nm. Exprimer le seuil dans la même unité facilite la comparaison.

### Q4

> [!INDICATION]
> Calculer la durée et l’augmentation de charge qui séparent la première et la dernière mesure. Prolonger le rythme observé en annonçant l’hypothèse que cela suppose.

#### Solution

Sur l’intervalle observé, le taux de charge augmente de 10 points en cinq intervalles de $2{,}0\,\mathrm{min}$, soit 10 min. En supposant que ce rythme se maintient de 0 à 100 %,

$$
\Delta t_{\mathrm{charge}}=\frac{100}{60-50}\times5\,\Delta t
$$

$$
\boxed{\Delta t_{\mathrm{charge}}\simeq100\,\mathrm{min}}
$$

La durée estimée est **1 h 40 min**, par extrapolation.

> [!METHODE]
> Six relevés successifs délimitent cinq intervalles. Le gain exprimé en points de pourcentage est la différence des deux lectures. Ce gain sert à calculer le rythme de charge.

### Q5

> [!INDICATION]
> Relever la capacité de la batterie dans la fiche technique. Convertir les minutes en heures si le courant est exprimé en ampères.

> [!INDICATION]
> Comparer la charge transférée à la capacité de la batterie, ou comparer les deux durées à la même intensité.

#### Solution

À $I=0{,}84\,\mathrm A$, la charge électrique transférée pendant la durée estimée vaut

$$
Q_{\mathrm{transf}}=I\,\Delta t_{\mathrm{charge}}
$$

$$
Q_{\mathrm{transf}}=0{,}84\times\frac{100}{60}\,\mathrm{Ah}
$$

$$
Q_{\mathrm{transf}}\simeq1{,}4\times10^3\,\mathrm{mAh}
$$

La fiche technique du téléphone (figure 3) indique $Q_{\mathrm{nom}}=3\,227\,\mathrm{mAh}$. Fournir cette charge à la même intensité donnerait

$$
t_{\mathrm{nom}}=\frac{Q_{\mathrm{nom}}}{I}
$$

$$
t_{\mathrm{nom}}\simeq230\,\mathrm{min}
$$

**La durée extrapolée de 100 min est nettement inférieure à cette estimation à courant constant.** Elle est fondée sur la seule plage de 50 à 60 %. En outre, le courant a été mesuré à l’entrée du téléphone et le courant dans sa batterie peut être différent.

> [!METHODE]
> Une capacité exprimée en ampères-heures est une charge électrique. Pour une intensité constante, la capacité divisée par l’intensité fournit un temps en heures. Un ampère-heure correspond à 3 600 coulombs.

### Q6

> [!INDICATION]
> Utiliser les dimensions du panneau sur la figure 1. Chercher par quelle surface multiplier la valeur en watts par mètre carré pour obtenir des watts.

#### Solution

On assimile le panneau à un rectangle. Son aire $S$ est le produit de sa longueur par sa largeur. Les dimensions indiquées sont $24{,}2\,\mathrm{cm}$ et $17{,}8\,\mathrm{cm}$ (figure 1).

$$
S=0{,}242\times0{,}178\,\mathrm{m^2}
$$

$$
S\simeq4{,}31\times10^{-2}\,\mathrm{m^2}
$$

L’éclairement énergétique $\Phi$ donne la puissance reçue par unité de surface.

$$
P_{\text{reçue}}=\Phi S
$$

$$
P_{\text{reçue}}=570\times0{,}242\times0{,}178\,\mathrm W
$$

$$
\boxed{P_{\text{reçue}}\simeq24{,}6\,\mathrm W}
$$

> [!PIEGE]
> Pour passer des centimètres carrés aux mètres carrés, le facteur de conversion s’applique aux deux dimensions. On peut donc convertir la longueur et la largeur avant de calculer l’aire.

### Q7

> [!INDICATION]
> Dans le montage, identifier la tension aux bornes du récepteur et l’intensité qui le traverse. Former la puissance à l’aide de ces deux mesures.

#### Solution

La puissance électrique fournie au téléphone est

$$
P_{\mathrm{utile}}=UI
$$

$$
P_{\mathrm{utile}}=4{,}8\times0{,}84\,\mathrm W
$$

$$
\boxed{P_{\mathrm{utile}}\simeq4{,}0\,\mathrm W}
$$

> [!METHODE]
> Le voltmètre est en dérivation aux bornes du téléphone. L’ampèremètre est en série dans le circuit. Les deux appareils donnent les grandeurs du même point de fonctionnement.

### Q8

> [!INDICATION]
> Identifier la puissance fournie au téléphone et celle apportée par le Soleil. Mettre la puissance utile au numérateur et comparer le rapport aux données du constructeur.

#### Solution

Le rendement est le rapport de la puissance électrique utile à la puissance lumineuse reçue. Avec les valeurs intermédiaires avant arrondi,

$$
\eta=\frac{P_{\mathrm{utile}}}{P_{\text{reçue}}}
$$

$$
\eta=\frac{4{,}8\times0{,}84}{570\times0{,}242\times0{,}178}
$$

$$
\boxed{\eta\simeq16{,}4\,\%}
$$

**Le rendement obtenu est inférieur d’environ 6 points au rendement annoncé de $22{,}4\,\%$.** La mesure concerne le panneau alimentant ce téléphone dans les conditions de l’essai. L’éclairage, la température et le point de fonctionnement peuvent différer des conditions de la mesure normalisée.

> [!METHODE]
> Garder les valeurs avant arrondi pour former le rapport. Exprimer l’écart entre les deux rendements en points de pourcentage. Préciser à quelles conditions de mesure correspond le résultat.

## Bilan

- **Dimensionnement.** Choisir l’axe de projection avant de calculer les moments. Dans un réducteur, écrire le rapport des vitesses et celui des puissances permet de placer correctement le rendement dans le calcul du couple moteur.
- **Courbes et exigences.** Associer chaque courbe à son axe, relever son extrémum et mesurer l’écart par rapport à la consigne. Ici, la compensation réduit la chute de vitesse simulée d’environ 20 % à 1,3 %.
- **Chaîne numérique.** Suivre les unités depuis l’angle jusqu’au code du CAN. Séparer le volume en octets et le nombre de bits transmis. Le suivi mensuel représente au plus 7 832 octets et un enregistrement prend environ 73 ms sur la liaison.
- **Travail et énergie.** Dessiner le champ et le déplacement avant de calculer le travail. Appliquer le théorème de l’énergie cinétique, puis comparer les ordres de grandeur pour apprécier les hypothèses du modèle.
- **Mesures photovoltaïques.** Distinguer la capacité électrique en mAh, la puissance en W et l’éclairement énergétique en W par mètre carré. Les 100 min de charge extrapolent une plage de charge restreinte et le rendement de 16,4 % décrit les conditions de l’expérience.
