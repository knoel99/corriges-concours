# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b9bf4428e40ac37436b868c8c0931c6db881cc6f#diff-9d61dcdfa14bf29696d198e6cab4de716369f48d5cb54b843d674710d97fdfe5) |

## Présentation du sujet

« La maison écologique » est un sujet de sciences physiques et chimiques en laboratoire (21-TLSPCLME2, session 2021) d’une durée de 3 h. La partie 1 est obligatoire et vaut 8 points. Parmi A, B et C, le candidat choisit deux parties indépendantes de 6 points chacune et indique son choix sur sa copie. Les quatre parties sont corrigées ici. Le tracé demandé en C.1.4 se reporte sur le document-réponse de la page 13.

- La partie 1 va du volume de pluie annuel au niveau d’eau instantané. Elle combine une lecture de carte, des mesures de temps sur des oscillogrammes, l’exploitation d’un programme et un calcul d’incertitude.
- La partie A relie un diagramme de prédominance aux constantes d’acidité, puis utilise un quotient de concentrations pour qualifier l’eau de pluie.
- La partie B suit les étapes d’un titrage par précipitation, du choix de la verrerie à l’interprétation d’une concentration massique.
- La partie C associe identification spectroscopique, mécanismes de substitution et bilan thermique du chauffe-eau.

Parcourir les trois parties au choix pour repérer les deux dont on maîtrise le mieux les méthodes. En partie 1, les questions sur la nature du signal et l’incertitude sont accessibles indépendamment de la lecture de la carte. Garder quelques minutes pour vérifier les unités et, le cas échéant, compléter l’annexe.

## Partie 1 — Étude du volume d’eau de pluie dans la cuve

Une hauteur de précipitations multipliée par une surface donne un volume. Pour la mesure de niveau, l’écho effectue deux fois le trajet entre la sonde et la surface de l’eau. L’incertitude calculée à partir des mesures répétées renseigne sur la précision de leur moyenne.

### Q1.1

> [!INDICATION]
> Relever la pluviométrie annuelle près du repère d’Auxerre et la convertir dans l’unité demandée par le document 2.

> [!INDICATION]
> Choisir séparément le coefficient associé au toit et celui qui traduit l’entretien du filtre.

#### Solution

La carte donne environ $700\,\mathrm{mm}$ à Auxerre. On divise cette hauteur par $1000$ pour l’exprimer en mètres. Du document 2, on retient $K_{\mathrm T}=0{,}80$ pour le toit ondulé en pente de $50\,\mathrm{m^2}$ et $K_{\mathrm F}=0{,}90$ pour le filtre bien entretenu.

$$
V_{\max}=p\,S_{\mathrm{toit}}\,K_{\mathrm T}\,K_{\mathrm F}
$$

$$
V_{\max}\simeq0{,}700\times 50\times 0{,}80\times 0{,}90\,\mathrm{m^3}
$$

La valeur calculée est $25{,}2\,\mathrm{m^3}$, soit **environ $25\,\mathrm{m^3}$ par an**. La précision de la carte justifie cet arrondi.

> [!METHODE]
> Un millimètre de pluie sur un mètre carré représente un litre. On peut contrôler le calcul en estimant d’abord le volume brut en litres, puis en appliquant les deux coefficients et en convertissant en mètres cubes.

### Q1.2

> [!INDICATION]
> Calculer d’abord la capacité de la cuve à partir de sa base et de sa hauteur. Comparer ensuite deux volumes exprimés dans la même unité.

#### Solution

$$
V_{\mathrm{cuve}}=S_{\mathrm{cuve}}H
$$

$$
V_{\mathrm{cuve}}=5{,}00\times 1{,}00\,\mathrm{m^3}
$$

Pour calculer le nombre de remplissages de cette cuve de $5{,}00\,\mathrm{m^3}$, on garde le résultat avant arrondi de Q1.1.

$$
N=\frac{V_{\max}}{V_{\mathrm{cuve}}}
$$

$$
N\simeq \frac{25{,}2}{5{,}00}
$$

On obtient $5{,}04$, soit **environ cinq remplissages complets par an** si l’eau est utilisée entre les pluies de façon à libérer assez de volume.

### Q1.3

> [!INDICATION]
> Identifier l’onde décrite dans le document 4 et préciser ce qui, entre la sonde et l’eau, permet sa propagation.

#### Solution

La sonde émet des ondes sonores qui se propagent par variations de pression dans un milieu matériel, ici l’air entre la sonde et l’eau. Ce sont donc des **ondes mécaniques**.

### Q1.4

> [!INDICATION]
> Localiser sur l’axe du document 5 la fréquence donnée dans le document 4. Mettre d’abord toutes les valeurs dans la même unité.

#### Solution

La fréquence indiquée est $40\,\mathrm{kHz}$, soit $40\,000\,\mathrm{Hz}$. Le document 5 place la limite supérieure du domaine audible à $20\,000\,\mathrm{Hz}$. Au-delà de cette limite s’étend le domaine des **ultrasons**.

> [!PIEGE]
> Le document 4 distingue la fréquence des oscillations à l’intérieur de la salve et la durée de la salve entière. C’est la fréquence des oscillations qui détermine le domaine sonore.

### Q1.5

> [!INDICATION]
> Dans chaque situation, suivre le trajet de l’onde jusqu’à l’eau puis celui de l’écho. Repérer le trajet le plus court.

> [!INDICATION]
> Sur les deux oscillogrammes, comparer les décalages horizontaux entre les débuts des signaux émis et reçus.

#### Solution

L’eau est plus haute en A qu’en B. Le son parcourt donc une distance plus courte en A et revient plus vite, à la même célérité.

Les deux oscillogrammes ont la même échelle horizontale. Le décalage entre les débuts de la salve émise et de son écho est plus faible sur l’oscillogramme 2. Ainsi, **A correspond à l’oscillogramme 2** et **B à l’oscillogramme 1**.

> [!METHODE]
> Sur un oscillogramme, le retard se lit sur l’axe horizontal entre deux points homologues du signal, ici les débuts des salves. L’axe vertical renseigne sur l’amplitude.

### Q1.6

> [!INDICATION]
> Compter les carreaux entre les fronts de début des deux salves dans le document 6. Utiliser la durée associée à une division.

#### Solution

Le document 6 donne quatre divisions entre les débuts des deux salves et une sensibilité horizontale $s_h$ de $1{,}00\,\mathrm{ms}$ par division.

$$
\Delta t=N_{\mathrm{div}}s_h
$$

$$
\Delta t=4\times 1{,}00\,\mathrm{ms}
$$

Le temps écoulé entre l’émission et la réception est de **$4{,}00\,\mathrm{ms}$**.

### Q1.7

> [!INDICATION]
> Associer la durée mesurée à la totalité du trajet. Repérer combien de fois la distance recherchée est parcourue.

#### Solution

Le signal parcourt la distance $h$ à l’aller puis à nouveau $h$ après réflexion. La longueur totale, obtenue en multipliant la célérité par le temps de propagation, vérifie

$$
2h=c\Delta t
$$

$$
h=\frac{c\Delta t}{2}
$$

On convertit $\Delta t$ en secondes pour utiliser $c$ en mètres par seconde.

$$
h=\frac{340\times 4{,}00\times10^{-3}}{2}\,\mathrm m
$$

On obtient $0{,}680\,\mathrm m$, soit **$68{,}0\,\mathrm{cm}$**, comme annoncé.

### Q1.8

> [!INDICATION]
> Sur le document 3, repérer l’origine de chaque hauteur. Exprimer la position de la surface par rapport au fond avant de la comparer à celle de la prise d’eau.

#### Solution

La sonde est en haut de la cuve. En retranchant la distance sonde–surface à la hauteur totale, on ramène la hauteur de l’eau à la même origine que celle du point de pompage.

$$
h_{\mathrm{eau}}=H-h
$$

$$
h_{\mathrm{eau}}=1{,}00\,\mathrm m-0{,}680\,\mathrm m
$$

La surface se trouve à $32\,\mathrm{cm}$ du fond. Le point de pompage est à $25{,}0\,\mathrm{cm}$ du fond et se trouve ainsi sous environ $7\,\mathrm{cm}$ d’eau. **Le pompage est possible au niveau mesuré.**

### Q1.9

> [!INDICATION]
> Reprendre la relation distance–célérité–durée de Q1.7. Écrire les unités de `v`, de `t` et du résultat attendu.

> [!INDICATION]
> Convertir la durée avant de multiplier par la célérité, puis convertir la distance obtenue en centimètres.

#### Solution

La variable `t`, mesurée par `pulseIn` à la ligne 16, représente la durée d’un aller-retour en microsecondes. Une microseconde vaut $10^{-6}\,\mathrm{s}$. Avec `v` en mètres par seconde, la distance aller-retour en mètres vaut donc $v\,t\,10^{-6}$.

On divise cette longueur par 2 pour obtenir la distance sonde–surface. Un mètre vaut $10^2\,\mathrm{cm}$, d’où

$$
h_{\mathrm{cm}}=\frac{v\,t\,10^{-6}}{2}\times10^2
$$

Le produit des deux facteurs de conversion est $10^{-4}$. Le programme l’applique en divisant par $10\,000$.

$$
\boxed{h_{\mathrm{cm}}=\frac{v\,t}{2\times10\,000}}
$$

### Q1.10

> [!INDICATION]
> Compter les mesures et identifier, dans la relation du document 8, le rôle de l’écart type fourni.

#### Solution

On utilise les 15 mesures du tableau et l’écart type expérimental de $0{,}64\,\mathrm{cm}$ donné dans la question.

$$
u(h)=\frac{\sigma}{\sqrt{n}}
$$

$$
u(h)=\frac{0{,}64}{\sqrt{15}}\,\mathrm{cm}
$$

Le calcul donne **environ $0{,}17\,\mathrm{cm}$**, ce qui correspond à $1{,}7\,\mathrm{mm}$.

> [!METHODE]
> L’écart type expérimental décrit la dispersion des mesures individuelles. L’incertitude-type de leur moyenne est dans la même unité et se calcule en divisant par la racine carrée de l’effectif.

### Q1.11

> [!INDICATION]
> Mettre en regard le coût, la résistance à l’humidité, les moyens de lire la mesure et la précision des mesures documentées.

> [!INDICATION]
> Regarder à la fois l’incertitude calculée sur la moyenne et la valeur isolée dans le tableau de mesures du capteur de laboratoire.

#### Solution

- **Sonde commerciale.** L’étanchéité et la résistance aux vibrations sont utiles dans une installation en cuve. La connexion Bluetooth permet de consulter les mesures. Le prix est d’environ 1 000 €. L’incertitude-type de 10 mm compte lorsque le niveau varie près du point de pompage.
- **HC-SR04.** Le montage coûte environ 50 € hors ordinateur. La moyenne des 15 mesures a une incertitude-type statistique d’environ 1,7 mm dans l’essai. Le montage décrit utilise un ordinateur relié au microcontrôleur pour afficher les mesures. La lecture isolée de 65,5 cm montre qu’une mesure unique peut s’écarter du groupe proche de 68 cm. L’étanchéité du montage reste à vérifier avant de l’utiliser en cuve.

Pour comparer les mesures en cuve, il faudrait vérifier la justesse des deux sondes dans les mêmes conditions. L’incertitude de la moyenne dépend aussi du nombre de relevés.

## Partie A — Étude de l’acidité de l’eau de pluie récupérée dans la cuve

Selon Brønsted, un acide et sa base conjuguée se distinguent par un proton. À pH faible, la forme la plus protonée prédomine. La mesure de pH peut renseigner à la fois sur la forme prédominante et, si l’on connaît $K_a$, sur les proportions relatives.

### QA.1

> [!INDICATION]
> Penser à une méthode fondée sur un changement de couleur ou à un appareil de mesure du pH.

#### Solution

On dépose une goutte de solution sur **du papier pH** et on compare la teinte obtenue avec l’échelle de couleurs fournie. La lecture donne une estimation. Un **pH-mètre étalonné** fournit une valeur de pH mesurée.

### QA.2

> [!INDICATION]
> Appliquer la définition de l’acide de Brønsted en comparant la forme du dioxyde de carbone dissous à celle de son ion conjugué.

#### Solution

La forme $\mathrm{CO_2,H_2O}$ peut céder un proton et donner $\mathrm{HCO_3^-}$. Le retrait de $\mathrm{H^+}$ explique le passage de la charge nulle à la charge $-1$. **La forme dissoute indiquée est donc un acide de Brønsted.**

### QA.3

> [!INDICATION]
> Transformer les deux constantes d’acidité en valeurs à placer sur l’axe des pH.

> [!INDICATION]
> Pour chaque couple, placer sa forme acide du côté des pH faibles et sa forme basique du côté des pH élevés.

#### Solution

Pour un couple acide/base, les deux formes conjuguées ont des concentrations égales lorsque le pH vaut le $\mathrm{p}K_a$. On calcule chaque frontière avec la relation

$$
\mathrm{p}K_a=-\log_{10}K_a
$$

Pour le couple $\mathrm{CO_2,H_2O}/\mathrm{HCO_3^-}$, on a

$$
\mathrm{p}K_{a1}=-\log_{10}\left(4{,}3\times10^{-7}\right)
$$

La première frontière est à **6,37**. Pour le couple $\mathrm{HCO_3^-}/\mathrm{CO_3^{2-}}$, on a

$$
\mathrm{p}K_{a2}=-\log_{10}\left(5{,}0\times10^{-11}\right)
$$

La deuxième frontière est à **10,30**. Les domaines de prédominance se lisent dans l’ordre des pH croissants.

```text
                   6,37                10,30
────────────────────┼────────────────────┼────────────────────→ pH
     CO₂,H₂O        │      HCO₃⁻         │      CO₃²⁻
```

À $6{,}37$ environ, les concentrations de dioxyde de carbone dissous et d’hydrogénocarbonate sont égales. À $10{,}30$ environ, les concentrations d’hydrogénocarbonate et de carbonate sont égales.

> [!METHODE]
> Une espèce intermédiaire peut jouer les deux rôles. Ici, l’hydrogénocarbonate est la base du premier couple et l’acide du second, ce qui explique sa place entre les deux frontières.

### QA.4

> [!INDICATION]
> Reporter le pH mesuré sur l’axe construit en A.3 et lire l’espèce qui correspond à ce domaine.

#### Solution

Le pH mesuré est $4{,}8$. Il se situe dans le domaine de prédominance le plus acide, en dessous de la première frontière à $6{,}37$. **La forme $\mathrm{CO_2,H_2O}$ est majoritaire parmi les espèces carbonées considérées.**

### QA.5

> [!INDICATION]
> Écrire la forme conjuguée obtenue quand le premier acide perd un proton, puis identifier le produit formé quand l’eau reçoit ce proton.

#### Solution

Le transfert concerne un proton. L’acide $\mathrm{CO_2,H_2O}$ devient $\mathrm{HCO_3^-}$. La molécule d’eau qui capte le proton devient l’ion oxonium $\mathrm{H_3O^+}$.

$$
\boxed{\mathrm{CO_2,H_2O(aq)}+\mathrm{H_2O(l)}\rightleftharpoons\mathrm{HCO_3^-(aq)}+\mathrm{H_3O^+(aq)}}
$$

Les deux ions produits ont des charges opposées. La charge totale est donc conservée.

### QA.6

> [!INDICATION]
> Partir de l’équation d’équilibre et écrire les termes des produits au numérateur et ceux des réactifs au dénominateur. Tenir compte du rôle de l’eau liquide.

#### Solution

À l’équilibre, on prend le produit des concentrations des deux espèces dissoutes formées et on le divise par la concentration de l’acide dissous. L’eau liquide intervient comme solvant, avec un facteur égal à 1 dans la constante. En utilisant les valeurs numériques des concentrations molaires en $\mathrm{mol\,L^{-1}}$, on obtient

$$
\boxed{K_{a1}=\frac{[\mathrm{HCO_3^-}]_{\mathrm{eq}}\,[\mathrm{H_3O^+}]_{\mathrm{eq}}}{[\mathrm{CO_2,H_2O}]_{\mathrm{eq}}}}
$$

### QA.7

> [!INDICATION]
> Isoler le quotient des deux formes du premier couple dans la relation obtenue en A.6.

> [!INDICATION]
> Remplacer la concentration numérique en ions oxonium par son expression en fonction du pH. Lire le sens de l’inégalité dans le critère de l’énoncé.

#### Solution

La définition du pH, avec la même convention numérique que pour $K_{a1}$, donne

$$
[\mathrm{H_3O^+}]_{\mathrm{eq}}=10^{-\mathrm{pH}}
$$

En divisant l’expression de $K_{a1}$ par la concentration en oxonium, on isole le quotient demandé.

$$
\frac{[\mathrm{HCO_3^-}]_{\mathrm{eq}}}{[\mathrm{CO_2,H_2O}]_{\mathrm{eq}}}=\frac{K_{a1}}{10^{-\mathrm{pH}}}
$$

$$
\frac{[\mathrm{HCO_3^-}]_{\mathrm{eq}}}{[\mathrm{CO_2,H_2O}]_{\mathrm{eq}}}\simeq \frac{4{,}3\times10^{-7}}{10^{-4{,}8}}
$$

Le quotient est d’environ $0{,}027$. Il est inférieur à $0{,}040$. **La pluie récupérée est classée très acide selon le critère donné.**

> [!METHODE]
> D’après l’expression du quotient, diminuer le pH augmente la concentration en oxonium au dénominateur. Le quotient diminue et la proportion de la forme acide augmente. Ce sens de variation permet de contrôler l’interprétation.

## Partie B — Analyse des ions chlorure dans l’eau du robinet

À l’équivalence, les réactifs du titrage ont été apportés dans les proportions de l’équation support. Dans ce dosage par précipitation, l’apparition d’un second précipité signale le voisinage de l’équivalence. L’analyse se termine en comparant deux concentrations exprimées avec la même unité.

### QB.1

> [!INDICATION]
> Chercher la verrerie qui délivre précisément un volume fixé à l’avance.

#### Solution

On prélève $50{,}00\,\mathrm{mL}$ avec une **pipette jaugée de $50{,}00\,\mathrm{mL}$**. On utilise une propipette et on amène le bas du ménisque au trait de jauge avant de transférer l’échantillon.

### QB.2

> [!INDICATION]
> Sur le schéma, distinguer le récipient qui reçoit le réactif progressivement et la verrerie qui permet de mesurer le volume ajouté. Identifier l’ion réactif de chaque solution et l’espèce indicatrice.

#### Solution

```text
Burette graduée fixée sur un support
Solution titrante de nitrate d’argent (ions Ag⁺)
                    │
                  Robinet
                    ↓ ajout goutte à goutte
Bécher contenant 50,00 mL d’eau du robinet à pH 7 (ions Cl⁻)
et trois gouttes d’indicateur au chromate (ions CrO₄²⁻)
Barreau aimanté dans le bécher
Agitateur magnétique sous le bécher
```

Agiter avec le barreau pour repérer le premier précipité orangé persistant dans le mélange.

### QB.3

> [!INDICATION]
> Suivre le devenir des ions argent ajoutés tant que les ions chlorure sont présents, puis à partir du premier léger excès de solution titrante.

#### Solution

Au cours du dosage, les ions argent forment préférentiellement du chlorure d’argent $\mathrm{AgCl(s)}$, qui est blanc. Lorsque les ions chlorure ont été consommés lors du titrage, le léger excès d’ions argent peut faire précipiter les ions chromate selon l’équation

$$
2\,\mathrm{Ag^+(aq)}+\mathrm{CrO_4^{2-}(aq)}\longrightarrow\mathrm{Ag_2CrO_4(s)}
$$

Le chromate d’argent est rouge. Dans le mélange, le virage au précipité orangé prévu par le protocole permet de repérer expérimentalement l’équivalence. **Le chromate de potassium sert d’indicateur coloré.**

### QB.4

> [!INDICATION]
> Utiliser les coefficients de la réaction qui forme le précipité blanc pour relier la quantité initiale de chlorure à la quantité d’argent ajoutée à l’équivalence.

> [!INDICATION]
> À partir de la concentration molaire trouvée, calculer la masse d’ions chlorure contenue dans un litre et comparer avec la limite donnée.

#### Solution

La réaction support est

$$
\mathrm{Ag^+(aq)}+\mathrm{Cl^-(aq)}\longrightarrow\mathrm{AgCl(s)}
$$

Un ion argent réagit avec un ion chlorure. À l’équivalence, la quantité d’argent ajoutée est donc égale à la quantité initiale de chlorure.

$$
C_{\mathrm{Cl^-}}V=C_{\mathrm{Ag^+}}V_e
$$

On en déduit la concentration molaire recherchée. Les deux volumes sont en millilitres, unité qui se simplifie dans leur rapport.

$$
C_{\mathrm{Cl^-}}=C_{\mathrm{Ag^+}}\frac{V_e}{V}
$$

$$
C_{\mathrm{Cl^-}}=\left(2{,}0\times10^{-3}\right)\frac{4{,}6}{50{,}00}\,\mathrm{mol\,L^{-1}}
$$

On garde $1{,}84\times10^{-4}\,\mathrm{mol\,L^{-1}}$ pour la conversion en concentration massique.

$$
C_m=M_{\mathrm{Cl}}C_{\mathrm{Cl^-}}
$$

$$
C_m\simeq 35{,}5\times 1{,}84\times10^{-4}\,\mathrm{g\,L^{-1}}
$$

Le résultat vaut environ $6{,}5\times10^{-3}\,\mathrm{g\,L^{-1}}$, soit $6{,}5\,\mathrm{mg\,L^{-1}}$. La valeur est inférieure à $250\,\mathrm{mg\,L^{-1}}$. **La teneur en chlorure de l’échantillon respecte la limite donnée.**

> [!PIEGE]
> L’équation du précipité rouge sert à reconnaître le virage. Le calcul de la concentration en chlorure repose sur l’équation du précipité blanc et ses coefficients de 1 pour 1.

### QB.5

> [!INDICATION]
> Associer à chaque pictogramme du document 9 le type de danger signalé. Choisir deux dangers et donner une mesure concrète pour chacun.

#### Solution

- Le point d’exclamation est compatible avec un risque d’**irritation de la peau et des yeux** par la solution de chromate. Des lunettes, des gants adaptés et une blouse protègent l’opérateur des projections.
- Le pictogramme avec un arbre et un poisson signale un **danger pour le milieu aquatique**. Les résidus du titrage contenant du chrome et de l’argent sont recueillis dans le récipient prévu pour les déchets chimiques.

Le pictogramme représentant une silhouette indique en outre un danger grave pour la santé. Le port des protections réduit le risque d’exposition au réactif.

## Partie C — Étude du fluide caloporteur dans le chauffe-eau solaire

### C.1 — Étude du propylène glycol

La formule semi-développée permet de repérer les groupes caractéristiques. Le spectre infrarouge renseigne sur les liaisons présentes. Dans un mécanisme réactionnel, chaque flèche courbe suit un doublet électronique depuis son site de départ jusqu’à son site d’arrivée.

### QC.1.1

> [!INDICATION]
> Repérer, dans la formule semi-développée, le groupe porté à la fois par le carbone central et par le carbone terminal de droite.

#### Solution

Dans la formule $\mathrm{CH_3{-}CH(OH){-}CH_2OH}$, les deux groupes hydroxyle sont chacun liés à un carbone saturé. La **fonction alcool** est présente deux fois, aux positions 1 et 2 de la chaîne de trois carbones. C’est le propane-1,2-diol.

### QC.1.2

> [!INDICATION]
> À partir du document 12, trouver la zone d’absorption permettant d’identifier le groupe repéré en C.1.1. Regarder la position et la largeur des bandes.

> [!INDICATION]
> Utiliser aussi la région caractéristique du carbonyle pour départager les deux spectres.

#### Solution

Une bande d’absorption apparaît sous forme de creux lorsque l’ordonnée est la transmittance. Le spectre n° 1 possède une large bande centrée autour de $3300\,\mathrm{cm^{-1}}$. Elle se trouve dans la plage de $3200$ à $3600\,\mathrm{cm^{-1}}$ donnée pour les liaisons $\mathrm{O{-}H}$ d’alcools engagées dans des liaisons hydrogène.

Les bandes de $\mathrm{C{-}H}$ des carbones tétraédriques entre $2800$ et $3000\,\mathrm{cm^{-1}}$ sont aussi compatibles avec la formule.

Le spectre n° 2 présente une forte absorption autour de $1700\,\mathrm{cm^{-1}}$, caractéristique d’un carbonyle. Les groupes caractéristiques du propylène glycol étant les deux hydroxyles, on retient **le spectre n° 1**.

### QC.1.3

> [!INDICATION]
> Compter les domaines électroniques autour du carbone portant la charge positive dans l’intermédiaire du document 13. Déterminer s’il possède un doublet non liant.

#### Solution

Le carbone positif est relié par trois liaisons simples à $\mathrm{H}$, $\mathrm{CH_3}$ et $\mathrm{CH_2OH}$. Il possède trois domaines liants et aucun doublet non liant. En VSEPR, c’est un centre $AX_3$. Les trois liaisons s’écartent au maximum en se répartissant dans un plan autour du centre, avec des angles voisins de $120^\circ$. Le carbocation a une **géométrie trigonale plane** autour du carbone positif.

### QC.1.4

> [!INDICATION]
> Sur les réactifs du document-réponse, repérer le doublet disponible sur le nucléophile et le carbone de la liaison polarisée avec le brome.

> [!INDICATION]
> Suivre aussi le doublet de la liaison qui se rompt. Dans une substitution $S_\mathrm{N}2$, les deux déplacements ont lieu dans la même étape.

#### Solution

L’oxygène de l’ion hydroxyde $\mathrm{HO^-}$ fournit un doublet non liant. Le brome est plus électronégatif que le carbone, ce qui rend le carbone de la liaison $\mathrm{C{-}Br}$ partiellement positif. On trace les deux flèches courbes du côté des réactifs.

Le schéma reprend le réactif de l’annexe avec la liaison $\mathrm{C{-}Br}$ à l’horizontale. Seul le doublet libre qui participe à la réaction est représenté.

$$
\begin{array}{l}
\mathrm{H{-}}\overset{-}{\mathrm{O}}\overset{\displaystyle\curvearrowright}{\mathord{:}\;\underset{\displaystyle\vert}{\mathrm{C}}}\mathrm{H_2}\overset{\displaystyle\curvearrowright}{\mathrm{{-}Br}}\\
\phantom{\mathrm{H{-}O}\mathord{:}\;}\mathrm{CH(OH)CH_3}
\end{array}
$$

1. **Formation de la liaison $\mathrm{C{-}O}$.** Partir d’un doublet libre de l’oxygène de $\mathrm{HO^-}$ et pointer vers le carbone lié à Br, à droite de la chaîne dans le document-réponse.
2. **Rupture de la liaison $\mathrm{C{-}Br}$.** Partir du trait représentant la liaison $\mathrm{C{-}Br}$ et pointer vers l’atome de brome. Il récupère le doublet et devient $\mathrm{Br^-}$.

L’attaque du nucléophile s’effectue du côté opposé au groupe partant. Sur le document-réponse, Br est porté par un carbone terminal. Pour le 2-bromopropan-1-ol nommé dans le texte, Br est porté par le carbone central. Le même tracé s’applique en visant, dans chaque formule, le carbone effectivement lié à Br.

> [!METHODE]
> Commencer chaque flèche à l’emplacement du doublet déplacé. Pour la rupture d’une liaison, la flèche part du trait de liaison et pointe vers l’atome qui reçoit le doublet.

### C.2 — Étude du chauffage du fluide caloporteur

Le débit volumique relie une durée à un volume écoulé. La masse volumique convertit ce volume en masse. L’échauffement de cette masse donne une énergie, puis on divise cette énergie par la durée de circulation pour trouver la puissance thermique.

### QC.2.1

> [!INDICATION]
> Suivre le trajet de l’énergie depuis ce qui éclaire le toit jusqu’au fluide. Identifier son origine.

#### Solution

La source primaire est **le Soleil**. Le corps de chauffe absorbe l’énergie de son rayonnement.

### QC.2.2

> [!INDICATION]
> Considérer le contact entre le corps de chauffe plus chaud et le fluide. Préciser ensuite le rôle de la circulation imposée par la pompe.

#### Solution

Entre le corps de chauffe et le fluide, l’énergie est transmise par **transfert thermique**. La chaleur passe par conduction au contact immédiat de la paroi. La circulation imposée par la pompe renouvelle le liquide au contact de cette paroi et transporte l’énergie dans le fluide. À l’échelle de l’échange paroi–fluide, c’est un transfert par **convection forcée**.

### QC.2.3

> [!INDICATION]
> Convertir le débit en un volume écoulé pendant la durée considérée. Utiliser ensuite la grandeur exprimée en kilogrammes par litre.

#### Solution

Au débit de $20{,}0\,\mathrm{L\,h^{-1}}$, il s’écoule $20{,}0\,\mathrm L$ en une heure. La masse de fluide est le produit de ce volume par la masse volumique en kilogrammes par litre.

$$
m=\rho_{\mathrm{fluide}}D_V\Delta t
$$

$$
m=1{,}02\times20{,}0\,\mathrm{kg}
$$

**La masse de fluide écoulée en une heure est de $20{,}4\,\mathrm{kg}$.**

### QC.2.4

> [!INDICATION]
> Calculer l’échauffement entre l’entrée et la sortie, puis appliquer la relation fournie à la masse calculée pour une heure.

#### Solution

Le fluide s’échauffe de $20{,}3\,^\circ\mathrm C$. Le produit de la masse en kilogrammes, de la capacité thermique massique et de cet écart de température donne une énergie en joules.

$$
Q=mc(\theta_s-\theta_e)
$$

$$
Q=20{,}4\times3900\times(35{,}2-14{,}9)\,\mathrm J
$$

Le fluide reçoit **environ $1{,}62\times10^6\,\mathrm J$**. Le signe positif traduit un gain d’énergie pour le fluide.

### QC.2.5

> [!INDICATION]
> Partir de la définition du watt. Exprimer dans l’unité adaptée la durée sur laquelle l’énergie de C.2.4 a été transférée.

#### Solution

Un watt représente un joule transféré par seconde. L’énergie calculée en C.2.4 est reçue en une heure, soit $3600\,\mathrm s$.

$$
P_{\text{reçue}}=\frac{Q}{\Delta t}
$$

$$
P_{\text{reçue}}\simeq \frac{1{,}615\times10^6}{3600}\,\mathrm W
$$

**La puissance thermique reçue est d’environ $449\,\mathrm W$.**

### QC.2.6

> [!INDICATION]
> Identifier quelle puissance est utile au chauffage du fluide et quelle puissance est reçue par le corps de chauffe. Écrire le rendement de ce corps de chauffe.

#### Solution

La puissance utile est la puissance thermique reçue par le fluide. La puissance d’entrée pour le rendement demandé est celle absorbée par le corps de chauffe, $830\,\mathrm W$.

$$
\eta=\frac{P_{\text{reçue}}}{P_{\text{absorbée}}}
$$

$$
\eta\simeq\frac{449}{830}
$$

Le quotient, sans unité, vaut environ $0{,}54$. **Le rendement est donc d’environ $54\,\%$**, proche des $55\,\%$ annoncés.

### QC.2.7

> [!INDICATION]
> Interpréter le pourcentage en raisonnant pour une puissance absorbée de $100\,\mathrm W$. Chercher où va le complément en régime établi.

#### Solution

Sur $100\,\mathrm W$ absorbés par le corps de chauffe, environ $54\,\mathrm W$ sont transférés au fluide. En régime établi, le reste correspond aux pertes thermiques du corps de chauffe, par exemple vers l’air extérieur. Dans les conditions du sujet, cela représente environ $830\,\mathrm W$ moins $449\,\mathrm W$, soit environ $380\,\mathrm W$ de pertes.

## Bilan

- **Cuve et ultrasons.** Convertir une hauteur de pluie en volume à l’aide d’une surface et de coefficients. Pour un écho, mesurer le retard entre les fronts de début, diviser le trajet par deux et ramener les hauteurs au même point de référence. Pour la métrologie, revoir le lien entre effectif, écart type et incertitude-type sur la moyenne.
- **Équilibres acide-base.** Passer de $K_a$ au $\mathrm{p}K_a$, situer les espèces sur l’axe du pH, puis utiliser le pH pour calculer un rapport de concentrations.
- **Titrage.** Relier les quantités à l’équivalence par les coefficients de la réaction support et interpréter séparément le signal apporté par l’indicateur. Mettre la valeur mesurée dans l’unité de la limite à vérifier.
- **Synthèse et thermique.** Relier une bande infrarouge à un groupe caractéristique et tracer une flèche courbe à partir d’un doublet. Pour un fluide en circulation, dérouler les calculs dans l’ordre volume, masse, énergie, puissance et rendement.
