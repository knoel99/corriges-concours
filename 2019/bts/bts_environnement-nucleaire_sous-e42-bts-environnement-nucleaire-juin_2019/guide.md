# BTS Environnement nucléaire — sous e42 bts environnement nucleaire juin 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/03008b65216947723db101324ffa7c5c2825d065#diff-7d2cda9b6d59d4e96493deb89480093bc4d69d9ed5d7f54c1d4138e05897adfe) |

## Présentation du sujet

La sous-épreuve U42 dure quatre heures, avec un coefficient 3. La calculatrice est autorisée et les cinq documents-réponses sont à rendre avec la copie. Le cas étudié est l’installation de trois blocs transformateurs Augier pour alimenter les utilisateurs lors d’un remplacement de générateurs de vapeur.

- **Partie A (Q1 à Q13).** Le DT3 décompose l’intégration du transformateur. On passe ensuite du chemin de la charge au calcul de flexion, puis au dessin du bridage et au calcul d’un trajet à partir d’un profil de vitesse.
- **Partie B1 (Q14 à Q20).** Le schéma unifilaire situe les protections et le câble. Les calculs de court-circuit et de courant nominal servent à lire des références et des courbes de fusibles.
- **Partie B2 (Q21 à Q30).** Les réglages mettent en relation la mécanique, le moteur asynchrone, le variateur et l’automate. Le câblage, le Grafcet et les chronogrammes décrivent ensuite le démarrage, le déplacement et le freinage.

Les questions sur le câble, le courant primaire, les paliers du Grafcet et le convertisseur se traitent avec peu de données. Pour les calculs et les dessins plus longs, gardez le formulaire de flexion, le DT11 et les DR2 à DR5 ouverts aux questions qui y renvoient. La partie B2 fournit ses propres repères pour le profil anti-ballant. Chaque question porte aussi son repère d’origine. Cherchez d’abord à partir de l’énoncé, puis ouvrez une indication si nécessaire.

## Partie A — Analyse et dimensionnement des composants mécaniques

Un diagramme fonctionnel relie une fonction à ses moyens de réalisation. Pour passer du diagramme à un calcul de flexion, on isole ensuite la traverse et on remplace les actions transmises par des efforts sur le modèle de poutre. Dans la dernière étude, la pente du profil de vitesse donne l’accélération et son aire donne le déplacement.

### Q1

> [!INDICATION]
> Dans le DT3, suivre le transformateur depuis le stockage jusqu’à l’état final. Relever les verbes des trois blocs qui décomposent A2.

#### Solution

**A1.1.** **Approcher** le transformateur du caisson (A21), le **positionner** dans le caisson (A22), puis le **brider en position** (A23). Ces trois étapes décomposent la fonction A2 du DT3.

> [!METHODE]
> Au DT2, les actions A1 et A3 s’exercent sur le caisson ou sur sa protection. Pour une question centrée sur le transformateur, le bon niveau de détail est la décomposition de A2 au DT3.

### Q2

> [!INDICATION]
> Identifier ce qui déclenche le passage par A21 sur le diagramme du DT3. Suivre séparément le trajet du bloc qui arrive par la dalle.

#### Solution

**A1.2.** La fonction A21 concerne les **blocs n° 2 et n° 3**, dont les transformateurs sont approchés au pont polaire avec contrôle anti-ballant. Le DT3 indique un acheminement par roulage sur la dalle pour le n° 1.

### Q3

> [!INDICATION]
> Partir des fonctions écrites à gauche des cases vides. Associer à chaque verbe un élément de la nomenclature qui exerce précisément cette action.

> [!INDICATION]
> Consulter la note du DT6 pour l’appui des rails et lire le DT7 pour retrouver le chemin de l’effort entre galet, bride et entretoise.

#### Solution

**A1.3.** Cases à compléter sur le DR1 d’après les DT4 à DT7.

| Case du DR1 | Élément ou disposition |
|---|---|
| S2211 | Caillebotis en appui sur les longerons et les traverses, support des rails amovibles. |
| S2221 | Rails fixes **RF** dans le caisson. |
| S2223 | Cavaliers de bridage **CA** des rails fixes sur les traverses. |
| S22232 (FT2232) | Ajouter la traverse **T2** sous les galets gauches. |
| S22412 | Longeron extérieur **L2** côté mur. |
| S22422 | Doublages **D1** de T1 et **D2** de T2. |
| S231 | Quatre pattes de bridage **Z** sur les entretoises des rails fixes, serrées côté galets par les écrous de fixation des galets. |

> [!METHODE]
> Dans un diagramme FAST, un centreur positionne, un cavalier maintient et une entretoise reçoit la fixation. Les repères CE, CA et Z correspondent à des fonctions différentes, même s’ils apparaissent dans la même zone sur les perspectives.

### Q4

> [!INDICATION]
> Isoler la traverse entre ses deux appuis et distinguer l’abscisse de la charge de celle de la section où l’on lit le moment.

> [!INDICATION]
> Dans le formulaire, faire varier la position d’application de la charge. Chercher le maximum du produit des distances aux deux appuis.

#### Solution

**A2.1.** Pour une force verticale de module $F$ à l’abscisse $a$ sur la traverse d’appuis A et B de portée $L$, le moment maximal est atteint dans la section sous la charge. Le formulaire de la page 4 donne son module.

$$M(a)=\frac{Fa(L-a)}{L}$$

Le produit $a(L-a)$ est maximal pour $a=L/2$. **La position défavorable est le milieu C, à $1\,095\ \mathrm{mm}$ de A.**

> [!METHODE]
> Si l’on reconstruit la formule, l’équilibre des moments en B donne une réaction en A proportionnelle à la distance de la charge à B. Le bras de levier de cette réaction jusqu’à la section chargée vaut alors $a$. Sur chacun des deux tronçons, le moment varie linéairement entre l’appui et cette section.

### Q5

> [!INDICATION]
> Suivre les deux files de galets jusqu’aux traverses doublées sur le DT6. Répartir la surcharge entre les appuis supposés symétriques et convertir les décanewtons.

#### Solution

**A2.2.** Le transformateur repose par deux files de galets sur les deux traverses doublées T1 + D1 et T2 + D2. On répartit symétriquement la surcharge totale entre elles.

$$\boxed{F=\frac{1\,345\times10}{2}\ \mathrm{N}}$$

**Une traverse supporte une surcharge de $6\,725\ \mathrm{N}$.**

> [!PIEGE]
> Les $1\,345\ \mathrm{daN}$ sont pris ici comme surcharge due au transformateur, que reprennent ensemble les deux traverses. La réaction calculée à chaque extrémité d’une traverse dans la question suivante est une seconde répartition, après l’isolement de la traverse.

### Q6

> [!INDICATION]
> Prendre le cas de charge trouvé à la Q4. Rechercher le moment à cet endroit à partir de la réaction d’appui et de son bras de levier.

> [!INDICATION]
> Repérer sur la coupe l’axe neutre et les fibres les plus éloignées. Vérifier la conversion du moment quadratique avant de calculer la contrainte.

#### Solution

**A2.3.** Avec la charge centrée, chaque appui reprend $F/2$. Le moment fléchissant maximal est en C.

$$M_{\max}=\frac{FL}{4}$$

$$\boxed{M_{\max}\simeq 3{,}68\ \mathrm{kN}\cdot\mathrm{m}}$$

La hauteur de la section doublée est de $200\ \mathrm{mm}$. La fibre extrême est à $0{,}100\ \mathrm{m}$ de l’axe neutre et le moment quadratique $I_{Gz}$ vaut $8{,}57\times10^{-6}\ \mathrm{m^4}$.

$$|\sigma|_{\max}=\frac{M_{\max}|y|_{\max}}{I_{Gz}}$$

$$\boxed{|\sigma|_{\max}\simeq43{,}0\ \mathrm{MPa}}$$

> [!METHODE]
> En travaillant en newtons et en millimètres, convertir le moment en $\mathrm{N}\cdot\mathrm{mm}$ et utiliser $1\ \mathrm{cm^4}=10^4\ \mathrm{mm^4}$. La contrainte obtenue en $\mathrm{N}\cdot\mathrm{mm}^{-2}$ se lit directement en mégapascals.

### Q7

> [!INDICATION]
> Former le rapport entre la limite élastique et la contrainte de la Q6. Calculer ensuite la flèche admissible à partir de la portée, puis vérifier les deux critères.

#### Solution

**A2.4.** Le coefficient de sécurité sur la contrainte normale est le rapport de la limite élastique du S235 à la contrainte maximale.

$$s=\frac{R_e}{|\sigma|_{\max}}$$

$$s\simeq5{,}47$$

La limite de flèche vaut $2\,190/200$, soit $10{,}95\ \mathrm{mm}$. **Le doublage convient sous la répartition retenue.** Le coefficient dépasse 5 et la flèche donnée, $1{,}25\ \mathrm{mm}$, est inférieure à la limite.

> [!METHODE]
> Le critère de résistance peut aussi s’écrire comme une borne sur la contrainte, $R_e/5$, soit $47\ \mathrm{MPa}$. La flèche relève d’une vérification de rigidité à faire séparément, à partir du déplacement donné.

### Q8

> [!INDICATION]
> Superposer mentalement le mouvement imposé par les rails et la position des pattes lorsque celles-ci sont déjà boulonnées sur l’entretoise.

> [!INDICATION]
> Observer l’aile supérieure et l’écrou sur le DT7. Chercher comment la tige du galet peut entrer par translation dans la zone de serrage.

#### Solution

**A3.1.** Ouvrir une encoche en U sur l’aile haute de chacune des deux pattes arrière, dans l’axe du roulage et du côté de l’entrée du caisson. Les deux ailes basses restent boulonnées sur l’entretoise arrière des rails fixes.

```text
                       ______________________
                      /                     /
                     /____                 /
 Tige du galet  --->      )               /    aile haute
                   ______/               /
                  /_____________________/
                  |                     |      âme
              ____|_____________________|
             /     o               o   /       aile basse
            /_________________________/        fixée à l’entretoise RF
```

La patte opposée est symétrique, avec l’ouverture également tournée vers l’arrivée du transformateur. La tige de fixation du galet entre dans l’encoche par translation, sous la rondelle de l’écrou desserré. En position contre les butées BP, le serrage immobilise l’ensemble. La modification permet de boulonner les pattes sur l’entretoise avant l’insertion.

> [!METHODE]
> Tester le dessin par un mouvement de montage. La tige doit pouvoir parcourir le trajet d’introduction avec la bride fixée, puis être serrée lorsque le transformateur atteint sa butée. Conserver sur la patte la surface d’appui nécessaire au serrage.

### Q9

> [!INDICATION]
> Convertir la vitesse maximale en mètres par seconde. Sur le profil, comparer l’ordonnée de B à celle de D.

#### Solution

**A4.1.** À la fin de la première accélération, le chariot est au palier de demi-vitesse sur la courbe de la page 5.

$$V_D=\frac{14}{60}\ \mathrm{m}\cdot\mathrm{s}^{-1}$$

$$\boxed{V_D\simeq0{,}2333\ \mathrm{m}\cdot\mathrm{s}^{-1}}$$

$$V_B=\frac{V_D}{2}$$

$$\boxed{V_B\simeq0{,}1167\ \mathrm{m}\cdot\mathrm{s}^{-1}}$$

### Q10

> [!INDICATION]
> Sur AB, utiliser la pente comme rapport de l’augmentation de vitesse à la durée. La vitesse initiale se lit au point A.

#### Solution

**A4.2.** Le chariot part du repos et l’accélération constante sur AB vaut $0{,}10\ \mathrm{m}\cdot\mathrm{s}^{-2}$.

$$t_1=\frac{V_B}{a}$$

$$\boxed{t_1\simeq1{,}167\ \mathrm{s}}$$

### Q11

> [!INDICATION]
> Lire le segment horizontal coté sous la courbe de la page 5. Repérer quels débuts de phase il relie.

> [!INDICATION]
> Avec la même pente sur AB et CD, comparer les écarts de vitesse avant de calculer la durée de CD.

#### Solution

**A4.3.** Le début C de la seconde accélération est séparé de A d’une demi-période d’oscillation libre. Les deux accélérations de même pente durent chacune $t_1$, car elles produisent le même gain de vitesse.

$$\boxed{t_2=\frac{T}{2}}$$

$$t_2=5{,}115\ \mathrm{s}$$

$$t_3=t_2+t_1$$

$$\boxed{t_3\simeq6{,}282\ \mathrm{s}}$$

> [!METHODE]
> Dans le modèle de la charge suspendue, deux excitations identiques séparées d’une demi-période donnent des oscillations en opposition de phase. La cote $T/2$ sépare les débuts des rampes. La durée du palier intermédiaire est donc le temps qui reste après la première rampe.

### Q12

> [!INDICATION]
> Découper l’aire sous la courbe en trois surfaces, une par phase de A à D. Lire sur l’axe du temps la largeur de chaque surface.

> [!INDICATION]
> Pour CD, prendre en compte la vitesse déjà acquise en C. Utiliser le temps final imposé dans cette question.

#### Solution

**A4.4.** L’aire sous la courbe jusqu’à $t_3$ est la somme d’un triangle sur AB, d’un rectangle sur BC et d’un trapèze sur CD.

$$x_3=\frac{V_Bt_1}{2}+V_B(t_2-t_1)+\frac{V_B+V_D}{2}(t_3-t_2)$$

Avec les vitesses issues de $14\ \mathrm{m}\cdot\mathrm{min}^{-1}$ et $t_3$ fixé à $6{,}280\ \mathrm{s}$ pour cette question, les trois déplacements valent environ $0{,}0681$, $0{,}4606$ et $0{,}2039\ \mathrm{m}$.

$$\boxed{x_3\simeq0{,}733\ \mathrm{m}}$$

> [!PIEGE]
> Le trapèze de CD a deux bases non nulles. Le traiter comme un triangle sous-estime le déplacement de $V_B(t_3-t_2)$ et allonge le palier DE calculé à la question suivante.

### Q13

> [!INDICATION]
> Décomposer les 15 m entre les portions AD, DE et EF, puis isoler la distance sur le palier supérieur.

> [!INDICATION]
> Pour obtenir les instants absolus, ajouter successivement la durée du palier et celle de la rampe de freinage.

#### Solution

**A4.5.** Le déplacement DE s’obtient en retranchant du trajet total les déplacements AD et EF. Sur DE, la vitesse est constante et vaut $V_D$.

$$t_4-t_3=\frac{15\ \mathrm{m}-x_3-1{,}193\ \mathrm{m}}{V_D}$$

$$\boxed{t_4-t_3\simeq56{,}03\ \mathrm{s}}$$

Avec le $t_3$ imposé à la question précédente et une durée de freinage $T$ lue sur le profil de la partie A4, on obtient les temps suivants.

$$\boxed{t_4\simeq62{,}31\ \mathrm{s}}$$

$$t_5=t_4+T$$

$$\boxed{t_5\simeq72{,}54\ \mathrm{s}}$$

> [!METHODE]
> Conserver la valeur exacte de la conversion $14/60$ jusqu’au bout du calcul. Une petite différence sur la vitesse du palier, qui dure près d’une minute, se retrouve dans le temps final. Comme contrôle d’ordre de grandeur, l’aire de la rampe de freinage est voisine de $V_D T/2$.

## Partie B — Mise en place automatisée et raccordement des blocs AUGIER

## B1 — Justification des protections électriques des blocs AUGIER

Dans un réseau triphasé équilibré, la puissance apparente utilise la tension entre phases et le courant de ligne. Pour un court-circuit, on détermine d’abord le trajet du courant de défaut et la tension qui l’alimente. La tension de service, le calibre et le pouvoir de coupure répondent à trois questions différentes lors de la lecture d’une fiche de fusible.

### Q14

> [!INDICATION]
> Décomposer la désignation en quatre informations. Repérer en particulier l’indication relative au conducteur de protection.

#### Solution

**B1.1.1.** Le câble RGV B121 est en **cuivre** et comporte **cinq conducteurs de $25\ \mathrm{mm^2}$ chacun**, dont un vert-jaune de protection. La liaison triphasée est constituée des trois phases, du neutre et du conducteur PE. Le DT10 indique **27 m** de câble entre RGV 002TB et RGV 034CR.

### Q15

> [!INDICATION]
> Additionner les impédances prévues par le modèle de l’énoncé et identifier la tension appliquée à la boucle du défaut.

> [!INDICATION]
> Si les impédances sont par phase, tracer l’aller et le retour du courant pour un défaut biphasé. Pour le défaut triphasé équilibré, raisonner sur une phase.

#### Solution

**B1.1.2.** Selon le modèle additif de l’énoncé, la somme des impédances données est la suivante.

$$Z_{\Sigma}=Z_a+Z_c$$

$$Z_{\Sigma}=40{,}3\times10^{-3}\ \Omega$$

Si cette somme désigne l’impédance de boucle entre phases, le modèle donne directement le courant suivant.

$$I_{\mathrm{cc}}=\frac{400\ \mathrm{V}}{Z_{\Sigma}}$$

$$\boxed{I_{\mathrm{cc}}\simeq9{,}93\ \mathrm{kA}}$$

Si les impédances sont données **par phase**, deux phases sont parcourues en série pour un défaut biphasé. Le défaut triphasé équilibré se calcule, lui, avec la tension simple.

$$I_{\mathrm{cc,2}}=\frac{400\ \mathrm{V}}{2Z_{\Sigma}}$$

$$I_{\mathrm{cc,2}}\simeq4{,}96\ \mathrm{kA}$$

$$I_{\mathrm{cc,3}}=\frac{400\ \mathrm{V}}{\sqrt{3}Z_{\Sigma}}$$

$$I_{\mathrm{cc,3}}\simeq5{,}73\ \mathrm{kA}$$

**Dans ces lectures, le pouvoir de coupure de 25 kA de 201JA est supérieur au courant calculé pour le défaut en aval du câble.**

> [!METHODE]
> Pour un défaut entre deux phases, la tension d’alimentation de la boucle est composée. Dans le modèle par phase, le courant parcourt une phase à l’aller et l’autre au retour. Pour le court-circuit triphasé équilibré, on ramène en revanche le calcul à une seule impédance de phase sous tension simple. La valeur $16\ \mathrm{m}\Omega$ est cohérente avec une impédance par phase obtenue à partir des 4 % de tension de court-circuit du DT9. La réponse retenue suit le modèle additif de l’énoncé : 9,93 kA. Avec deux impédances de phase en série pour un défaut entre phases, le courant tombe à 4,96 kA. Dans les deux cas, le pouvoir de coupure de 25 kA suffit.

### Q16

> [!INDICATION]
> Sur le DT10, suivre séparément la connexion du point étoile du transformateur et la connexion de la masse du tableau. Utiliser les deux trajets pour déterminer les deux lettres.

#### Solution

**B1.2.1.** Au secondaire du RGV 002 TR, le point étoile est directement relié à la terre. Les masses du tableau RGV 002TB portent leur propre liaison à la terre sur le DT10. Le schéma représente donc un **régime TT au secondaire**. Le couplage Dyn11 du DT9 est cohérent avec un primaire en triangle et un secondaire en étoile à neutre sorti.

> [!METHODE]
> Dans le sigle TT, le premier T caractérise le point de l’alimentation lié directement à la terre, et le second T caractérise la mise à la terre des masses de l’installation. La notation Dyn11, elle, donne notamment la connexion des enroulements et la présence d’une borne de neutre au secondaire.

### Q17

> [!INDICATION]
> Dans la relation de puissance apparente triphasée du sujet, prendre la tension en amont du transformateur et convertir les kilovoltampères en voltampères.

#### Solution

**B1.2.2.** La puissance apparente vaut $400\ \mathrm{kVA}$ et la tension composée nominale au primaire est de $6{,}6\ \mathrm{kV}$.

$$I_{1n}=\frac{S}{\sqrt{3}\,U_1}$$

$$\boxed{I_{1n}\simeq35{,}0\ \mathrm{A}}$$

### Q18

> [!INDICATION]
> Repérer dans le DT11 les lignes compatibles avec la tension du réseau, puis chercher le calibre proposé immédiatement supérieur au courant nominal calculé.

> [!INDICATION]
> Lire la référence dans la colonne qui correspond à l’accessoire demandé.

#### Solution

**B1.2.3.** Dans le tableau DT11, la tension de service de $6{,}6\ \mathrm{kV}$ correspond à la série de tension nominale $7{,}2\ \mathrm{kV}$. Le premier calibre proposé au-dessus de $35{,}0\ \mathrm{A}$ est **63 A**. La référence **avec percuteur** est **55814**, à raison d’un fusible par phase.

> [!PIEGE]
> Le calibre s’exprime en ampères. La tension nominale de la série est indiquée en kilovolts et le pouvoir de coupure en kiloampères. La référence est à recopier seulement après avoir identifié la bonne ligne et la bonne colonne.

### Q19

> [!INDICATION]
> Dans le tableau, distinguer le courant que le fusible peut interrompre du courant qu’il porte en régime normal.

#### Solution

**B1.2.4.** Le DT11 indique un pouvoir de coupure de $50\ \mathrm{kA}$ efficaces pour ce modèle. **Il est supérieur au courant de court-circuit primaire estimé à $16\ \mathrm{kA}$.**

### Q20

> [!INDICATION]
> Reprendre le courant primaire nominal et appliquer le facteur de pointe. Repérer ensuite la courbe étiquetée au calibre de la Q18.

> [!INDICATION]
> La grille de l’abaque est logarithmique. Partir de l’abscisse du courant de pointe, monter à la courbe et lire la durée horizontalement.

#### Solution

**B1.2.5.** On porte le courant d’appel estimé sur l’axe horizontal logarithmique du DT11.

$$I_{\mathrm{appel}}=10I_{1n}$$

$$I_{\mathrm{appel}}\simeq350\ \mathrm{A}$$

L’intersection avec la courbe du fusible de 63 A se projette sur l’axe des temps **entre $1{,}5\ \mathrm{s}$ et $2\ \mathrm{s}$ environ**. Une pointe assimilée à une surintensité constante de 350 A doit être plus brève que ce temps de fusion moyen lu sur l’abaque.

> [!METHODE]
> Sur une échelle logarithmique, $350\ \mathrm{A}$ se situe un peu à droite du milieu de la décennie $100$ à $1\,000\ \mathrm{A}$. Le DT11 indique une courbe moyenne et une tolérance de ±10 % sur le courant. La résolution de lecture justifie une estimation de la durée de fusion.

## B2 — Gestion d’un des quatre variateurs des moteurs du pont polaire

Les paliers de vitesse se calculent en remontant du galet vers le variateur. Le Grafcet décrit les étapes actives et les conditions de passage entre elles. Le programme en langage à contacts précise quand les sorties sont mises à 1 ou à 0 et comment la temporisation du frein intervient.

### Q21

> [!INDICATION]
> Convertir d’abord la vitesse linéaire du galet en vitesse angulaire. Remonter ensuite au rotor par le rapport du réducteur et convertir la rotation en tours par seconde.

> [!INDICATION]
> Relier la fréquence de rotation synchrone à la fréquence électrique par le nombre de paires de pôles. Déduire la fréquence électrique en utilisant la définition du glissement.

> [!INDICATION]
> Pour les rampes, relever les durées des deux montées dans le DR4 et la durée de la descente sur le profil de la partie B2.

#### Solution

**B2.1.1.** Le DR2 donne un diamètre de galet $D$ de $0{,}63\ \mathrm{m}$ et un rapport de réduction $R$ de $1/203{,}6$. Pour les vitesses angulaires du galet et du rotor, puis la fréquence de rotation du rotor, on utilise les relations suivantes.

$$\omega_g=\frac{2V_g}{D}$$

$$\omega_r=\frac{\omega_g}{R}$$

$$n=\frac{\omega_r}{2\pi}$$

À 50 Hz, la vitesse synchrone du moteur est de $1\,500\ \mathrm{tr}\cdot\mathrm{min}^{-1}$, soit $25\ \mathrm{tr}\cdot\mathrm{s}^{-1}$. Le moteur a **deux paires de pôles**, et son glissement nominal est celui-ci.

$$g=\frac{1\,500-1\,440}{1\,500}$$

$$g=0{,}04$$

Avec $n_s=f_s/p$ et $n=(1-g)n_s$, la fréquence et la tension de consigne s’obtiennent par les relations suivantes.

$$f_s=\frac{pn}{1-g}$$

$$U=10\frac{f_s-\mathrm{LSP}}{\mathrm{HSP}-\mathrm{LSP}}$$

Le numérateur de la formule de fréquence sur le DR2 doit donc comporter $p n$. Pour les trois consignes du document, avec $\mathrm{LSP}=0\ \mathrm{Hz}$ et $\mathrm{HSP}=50\ \mathrm{Hz}$, on complète ainsi le tableau.

| $V_g$ ($\mathrm{m}\cdot\mathrm{s}^{-1}$) | $\omega_g$ ($\mathrm{rad}\cdot\mathrm{s}^{-1}$) | $\omega_r$ ($\mathrm{rad}\cdot\mathrm{s}^{-1}$) | $n$ ($\mathrm{tr}\cdot\mathrm{s}^{-1}$) | $f_s$ (Hz) | $U$ (V) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0,116 | 0,37 | ≈ 75,4 | 12 | 25 | 5 |
| 0,233 | 0,74 | 150,79 | 24 | 50 | 10 |

Sans le palier intermédiaire, les deux rampes de $1{,}160\ \mathrm{s}$ du DR4 donnent **Acc = $2{,}320\ \mathrm{s}$**. La rampe de E à F, repérée de $t_4$ à $t_5$ sur le profil de la page 7, donne **Dec = $10{,}229\ \mathrm{s}$**.

> [!PIEGE]
> Le glissement est calculé par rapport à la vitesse synchrone. À la demi-consigne, utiliser les valeurs arrondies cohérentes du DR2. Si l’on repart des seules vitesses linéaires affichées, on obtient environ $24{,}86\ \mathrm{Hz}$ et $49{,}93\ \mathrm{Hz}$, à comparer aux paliers nominaux du tableau. Le glissement de 4 % est une valeur nominale utilisée dans ce calcul, et la ligne à l’arrêt est directement renseignée par la consigne nulle.

### Q22

> [!INDICATION]
> Écrire le bilan de puissance du moteur en utilisant le rendement. Employer ensuite l’expression de la puissance active absorbée en triphasé.

#### Solution

**B2.1.2.** Le DR2 donne $7\,500\ \mathrm{W}$ de puissance utile, un rendement de 0,98 et un facteur de puissance de 0,86. La tension composée nominale vaut $400\ \mathrm{V}$.

$$P_{\mathrm{abs}}=\frac{P_u}{\eta}$$

$$I_n=\frac{P_{\mathrm{abs}}}{\sqrt{3}\,U_n\cos\varphi}$$

Le réglage thermique suit le courant nominal du moteur. Les trois cases du DR2 sont donc les suivantes.

| $P_{\mathrm{abs}}$ (W) | $I_n$ (A) | Réglage $I_{\mathrm{th}}$ (A) |
|---:|---:|---:|
| 7 653 | 12,84 | **12,8** |

> [!METHODE]
> Le rendement compare la puissance utile mécanique à la puissance active absorbée, qui doit être plus grande. Le facteur de puissance intervient ensuite pour passer de cette puissance active au produit de la tension et du courant de ligne.

### Q23

> [!INDICATION]
> Identifier les deux fils de la consigne analogique sur le DR3, puis distinguer les sorties à contact du module et les entrées logiques du variateur.

> [!INDICATION]
> Pour chaque bouton ou sélecteur, partir de l’adresse donnée dans l’énoncé et lire le numéro de borne en face sur le bornier des entrées.

#### Solution

**B2.2.** Sur le DR3, relier les points suivants.

| Liaison | Bornes à relier |
|---|---|
| Consigne analogique | Broche 1 de la voie de sortie 10 de l’automate (%QW0.10) vers AI1 du variateur. Relier le 0 V de référence analogique à COM. |
| Commun des sorties de sens | +24 V du variateur vers la borne 25 du module DMZ28DR. |
| Avant | Borne 22 (%Q2.1) vers LI1. |
| Arrière | Borne 23 (%Q2.2) vers LI2. |

Sur le module d’entrées, raccorder l’alimentation 24 V aux bornes 17 (+24 V) et 18 (0 V). Chaque contact reçoit le +24 V de cette alimentation. L’autre borne du contact rejoint l’entrée affectée ci-dessous.

| Contact | Adresse | Borne |
|---|---|---:|
| Rearm | %I1.2 | 3 |
| Manubar_auto | %I1.7 | 8 |
| Bp_av | %I1.10 | 11 |
| Bp_ar | %I1.13 | 14 |
| Au_barre, contact à ouverture | %I1.14 | 15 |

> [!METHODE]
> Suivre le courant de commande de bout en bout. Lorsqu’un relais de sortie ferme son contact, il applique le +24 V du variateur à LI1 ou LI2. La tension présente sur AI1 se mesure par rapport à COM. Sur le DR3, le potentiomètre et le circuit du frein sont déjà dessinés.

### Q24

> [!INDICATION]
> Lire sur le DR4 les réceptivités au départ de l’étape 1. Déterminer quel changement du sélecteur justifie le retour depuis l’étape d’attente 22.

> [!INDICATION]
> Localiser le passage de 28 à 29 sur le profil de la page 7. Convertir la durée de la phase associée dans l’unité demandée par le Grafcet.

#### Solution

**B2.3.1.** La **branche gauche** du DR4 est celle du **mode manuel**. La **branche droite** est celle du **mode automatique anti-ballant**. Le retour de l’étape 22 à l’étape 1 se fait lorsque le sélecteur quitte le mode automatique, soit quand **Mode vaut 0**. La transition de 28 à 29 intervient après la décélération **de $10\,229\ \mathrm{ms}$ à partir de l’activation de X28**.

> [!METHODE]
> Tant que le mode automatique reste sélectionné et qu’aucun bouton de sens n’est appuyé, l’étape 22 attend. Le temps de réponse du frein figure sur d’autres transitions, notamment celle qui suit l’étape 29.

### Q25

> [!INDICATION]
> Lire les instants d’appui, de relâchement et de changement de mode par rapport à la graduation de 100 ms. Déduire les étapes actives à l’aide du DR4.

> [!INDICATION]
> Utiliser le début de tracé déjà rempli pour le décompte de X2, puis repartir de zéro à l’entrée de X3. Distinguer la présence du signal à l’entrée du TON et sa sortie après le délai.

#### Solution

**B2.3.2.1.** Sur le DR5, une graduation représente $100\ \mathrm{ms}$. En prenant pour origine l’axe de gauche et en prolongeant le redémarrage du comptage figuré sur le DR5, on trace les signaux comme suit.

| Signal | Intervalles ou événements où le signal est à 1 |
|---|---|
| %X1 | Après le réarmement jusqu’à $0{,}30\ \mathrm{s}$, puis de $1{,}00$ à $1{,}10\ \mathrm{s}$ et de $2{,}80\ \mathrm{s}$ au passage en automatique vers $2{,}85\ \mathrm{s}$. |
| %X2 | De $0{,}30$ à $0{,}50\ \mathrm{s}$ lors de l’appui avant, puis de $1{,}10$ à $2{,}30\ \mathrm{s}$ lors de l’appui arrière en manuel. |
| %TM0.IN | De $0{,}30$ à $1{,}00\ \mathrm{s}$ et de $1{,}10$ à $2{,}80\ \mathrm{s}$, par X2 puis X3. Le nouvel appui en automatique le fait remonter via X23 vers $2{,}90\ \mathrm{s}$. |
| %TM0.Q = %M250 | Impulsion à $1{,}00\ \mathrm{s}$, puis niveau 1 de $1{,}60$ à $2{,}30\ \mathrm{s}$ pendant X2, puis impulsion à $2{,}80\ \mathrm{s}$. |
| %X3 | De $0{,}50$ à $1{,}00\ \mathrm{s}$, puis de $2{,}30$ à $2{,}80\ \mathrm{s}$. |

Les impulsions marquent les franchissements de 3 vers 1. Le premier appui avant dure seulement $0{,}20\ \mathrm{s}$, de sorte que la sortie avant reste à 0. La sortie arrière est active de $1{,}60$ à $2{,}30\ \mathrm{s}$ en manuel.

Le tracé prérempli redémarre le comptage à l’entrée de X3. Le listing DT12 maintient l’entrée du TON à 1 lors du passage de X2 à X3. Si l’on suit seulement le listing, sans repartir de zéro, X3 s’achève dès $0{,}80\ \mathrm{s}$ ; au second passage à $2{,}30\ \mathrm{s}$, %TM0.Q est déjà à 1 et X3 ne dure qu’un cycle automate.

> [!METHODE]
> Pour compléter le chronogramme, placer d’abord les bascules des étapes. Reporter ensuite le niveau du TON au bout de cinq graduations de 100 ms après le début de X2 ou de X3, le décompte repartant à l’entrée de X3 comme sur le tracé prérempli. Au passage en automatique, le nouvel appui appartient à la branche droite. Il active X23 avant toute mise en mouvement, et le délai n’est pas écoulé sur le reste du tracé fourni.

### Q26

> [!INDICATION]
> Placer sur une même verticale la perte d’alimentation de l’électro-aimant, l’application du frein et la vitesse du moteur. Examiner aussi la réponse d’une charge suspendue à un à-coup.

#### Solution

**B2.3.2.2.** À la retombée de %Q2.0, le frein à manque de courant s’applique alors que la vitesse du moteur est encore élevée. **Le frein statique travaille en frottement en mouvement**, avec risque d’échauffement, d’usure accélérée et de détérioration. **La charge suspendue se met à osciller** sous l’effet des changements rapides de vitesse, aggravés par le serrage prématuré du frein.

> [!METHODE]
> Le contact de commande à 1 alimente l’électro-aimant et libère le frein. C’est donc le front descendant de %Q2.0 qui correspond à l’ordre de serrage. Les 200 ms de mise en vitesse et les 400 ms de ralentissement décrivent un changement de vitesse très rapide pour la charge pendulaire.

### Q27

> [!INDICATION]
> Reporter l’instant du front « frein statique » du tracé inférieur sur le tracé supérieur. Mesurer l’écart vertical par rapport au palier à vitesse nulle.

> [!INDICATION]
> Convertir les divisions verticales en volts avec le calibre du tracé tachymétrique, puis utiliser le coefficient de la dynamo.

#### Solution

**B2.4.1.** Repérer le front du signal « frein statique » sur le tracé inférieur de la page 10. Au même instant, le tracé tachymétrique est à environ un demi-carreau au-dessus de son niveau à l’arrêt. Cela représente environ $25\ \mathrm{V}$ sur le calibre de $50\ \mathrm{V}$ par carreau.

$$N=\frac{U_{\mathrm{tachy}}}{0{,}06\ \mathrm{V}/(\mathrm{tr}\cdot\mathrm{min}^{-1})}$$

**La vitesse du moteur à l’activation du frein est de l’ordre de $400\ \mathrm{tr}\cdot\mathrm{min}^{-1}$.**

> [!PIEGE]
> Le signal de frein sert de repère temporel. Pour l’amplitude, comparer deux niveaux du tracé supérieur et utiliser ses $50\ \mathrm{V}$ par carreau. Le calibre de $5\ \mathrm{V}$ par carreau correspond au tracé inférieur.

### Q28

> [!INDICATION]
> Dans le DT8, repérer l’affectation du relais liée à une fréquence seuil. Vérifier l’état de son contact lorsque la fréquence est en dessous du seuil.

#### Solution

**B2.4.2.** Affecter le relais programmable à la fonction **seuil de fréquence atteint**, soit **r2 = FtA** dans le DT8. Régler **Ftd** à une faible fréquence positive correspondant à la vitesse jugée quasi nulle. Le contact normalement ouvert R2A–R2C se ferme au-dessus de ce seuil et s’ouvre en dessous. L’automate obtient l’indication de vitesse quasi nulle en inversant l’état de son entrée reliée à ce contact lorsque le variateur est en service.

> [!METHODE]
> Le seuil Ftd porte sur la fréquence de sortie du variateur. Pour exploiter un contact qui se ferme au-dessus du seuil, la condition « sous le seuil » correspond à une entrée automate à 0. Le réglage de la fréquence seuil et le choix de la fonction du relais sont deux opérations du paramétrage.

### Q29

> [!INDICATION]
> Compter les combinaisons possibles de tous les bits, en incluant la combinaison qui donne zéro.

> [!INDICATION]
> Exprimer la tension d’un code quelconque comme le produit du code par le pas du convertisseur.

#### Solution

**B2.5.1.** Un convertisseur de 8 bits dispose de **256 codes**, numérotés de 0 à 255.

$$q=\frac{10{,}24\ \mathrm{V}}{2^8}$$

$$\boxed{q=0{,}040\ \mathrm{V}}$$

La première tension non nulle, correspondant au code 1, vaut **40 mV**.

> [!PIEGE]
> Le pas vaut 40 mV avec la pleine échelle de $10{,}24\ \mathrm{V}$ du convertisseur. Le plus grand code, 255, fournit donc $10{,}20\ \mathrm{V}$. La consigne de $10\ \mathrm{V}$ du variateur se trouve quelques pas en dessous.

### Q30

> [!INDICATION]
> Reprendre les trois tensions de consigne du DR2. Pour chacune, compter combien de quanta sont nécessaires pour l’obtenir.

> [!INDICATION]
> Sur le DR4, associer chaque étape à la vitesse visée après sa rampe. Suivre la variable de consigne depuis sa déclaration à l’étape 0.

#### Solution

**B2.5.2.** La consigne analogique employée par le DR2 vaut $5\ \mathrm{V}$ à demi-vitesse, $10\ \mathrm{V}$ à pleine vitesse et $0\ \mathrm{V}$ pour demander l’arrêt. Le code à écrire est le quotient de la tension voulue par le quantum $q$.

$$C_1=\frac{5\ \mathrm{V}}{q}$$

$$\boxed{C_1=125}$$

$$C_2=\frac{10\ \mathrm{V}}{q}$$

$$\boxed{C_2=250}$$

La constante de décélération vaut **0**. Compléments à inscrire au DR4.

| Étape | Action |
|---|---|
| 24 | Affecter à Consi_vitesse la valeur Vitesse_moitie, soit Constante1 (125). |
| 26 | Affecter à Consi_vitesse la valeur Vitesse_max, soit Constante2 (250). |
| 28 | Affecter 0 à Consi_vitesse pour lancer la rampe de décélération. |

> [!METHODE]
> Les étapes 24, 26 et 28 écrivent des cibles de vitesse. Le variateur génère la montée ou la descente selon ses temps de rampe. Quand l’étape 28 impose une consigne nulle, le moteur est encore en train de ralentir jusqu’à la fin de la rampe.

## Bilan

- **Résistance des matériaux.** Isoler les pièces pour répartir les efforts, placer la charge au cas défavorable et calculer la contrainte à la fibre extrême. Dans ce sujet, vérifier également la flèche par rapport à la portée. Revoir les unités des moments et des moments quadratiques avant de refaire Q4 à Q7.
- **Cinématique.** Exploiter la pente et l’aire d’un profil de vitesse et distinguer durées et instants absolus. Les questions Q10 à Q13 se transposent à tout mouvement découpé en rampes linéaires et paliers.
- **Électrotechnique.** Revoir la puissance triphasée, les tensions simple et composée et les conventions d’impédance de défaut. Sur une documentation, savoir passer du courant nominal au calibre, puis du courant de défaut au pouvoir de coupure et du courant d’appel au temps de fusion. Q15 et Q18 à Q20 combinent ces lectures.
- **Commande.** Passer d’une vitesse linéaire à une fréquence et à une consigne analogique, puis suivre les étapes actives, les réceptivités et la réponse du temporisateur. Dans Q25 à Q28, les signaux de commande permettent de comprendre à quel moment le frein s’applique par rapport à la fin du déplacement.
