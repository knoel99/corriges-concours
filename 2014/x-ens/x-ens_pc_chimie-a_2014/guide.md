# X-ENS PC — Chimie A 2014 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice, et comporte deux parties indépendantes. La première se demande dans quelles conditions un liquide ionique dissout l’eau ou un gaz. Elle débute par deux dosages et une analyse infrarouge, passe à des isothermes de dissolution, puis construit un modèle d’interactions entre proches voisins. La seconde étudie deux voies de synthèse qui partent d’un même dérivé du phloroglucinol. Il faut y lire des structures, tracer les transferts de doublets et comprendre ce qui distingue la synthèse racémique de la synthèse énantiosélective.

Les bilans des deux dosages et les premières questions sur la loi de Henry sont accessibles rapidement. Pour la fin de la première partie, conserver le même repérage des espèces A et B jusqu’à la dérivation des potentiels chimiques. En organique, repérer au brouillon les liaisons qui apparaissent ou disparaissent. Les questions étoilées réclament une écriture de Lewis, avec les doublets pertinents et les formes mésomères utiles. Les transferts de doublets décrits dans le corrigé peuvent être reportés sur les formules topologiques du sujet. Les valeurs lues sur les graphiques sont approchées.

## 1 — Première partie — Dissolution des gaz dans les liquides ioniques

## 1.1 — Dosages dans les liquides ioniques

Le premier dosage mesure l’excès d’un réactif ajouté en quantité connue. Le suivant détermine directement la quantité d’eau par une réaction d’oxydoréduction. Dans les deux cas, les bilans stœchiométriques précèdent le calcul de concentration. L’infrarouge complète ces dosages en renseignant sur l’environnement de l’eau.

### Q1.1.1

> [!INDICATION]
> Chercher dans les données le sel d’argent qui associe les ions introduits et les ions à doser.

#### Solution

Le solide blanc est **le chlorure d’argent**.

$$
\mathrm{Ag^+_{(aq)}}+\mathrm{Cl^-_{(aq)}}\longrightarrow\mathrm{AgCl_{(s)}}
$$

### Q1.1.2

> [!INDICATION]
> Le filtrat contient l’excès du réactif de précipitation. Écrire sa réaction avec le titrant, puis identifier le sens de réaction auquel correspond le produit de solubilité.

#### Solution

Le thiocyanate titre les ions argent restants.

$$
\mathrm{Ag^+_{(aq)}}+\mathrm{SCN^-_{(aq)}}\longrightarrow\mathrm{AgSCN_{(s)}}
$$

La réaction est l’inverse de la dissolution du solide.

$$
K=\frac{1}{K_s(\mathrm{AgSCN})}
$$

$$
K\simeq 8\times10^{11}
$$

La précipitation est **quantitative** dans les conditions du titrage. On prélève les $15{,}0\ \mathrm{mL}$ de nitrate d’argent à la **pipette jaugée**, par exemple en utilisant successivement des pipettes de $10{,}0$ et de $5{,}0\ \mathrm{mL}$.

### Q1.1.3

> [!INDICATION]
> Suivre le devenir d’une goutte de thiocyanate avant l’équivalence puis juste après. Utiliser la couleur du complexe du fer(III) donnée par l’énoncé.

#### Solution

Tant que l’argent est en excès, la concentration de thiocyanate libre reste faible du fait de la précipitation de $\mathrm{AgSCN}$. Le léger excès de thiocyanate qui suit l’équivalence fait apparaître le complexe rouge sang.

$$
\mathrm{Fe^{3+}_{(aq)}}+\mathrm{SCN^-_{(aq)}}\rightleftharpoons[\mathrm{Fe(SCN)}]^{2+}_{(aq)}
$$

On relève la **première coloration rouge persistante après agitation**.

### Q1.1.4

> [!INDICATION]
> Faire deux bilans successifs sur l’argent. La quantité introduite se partage entre celle qui a précipité avec le chlorure et celle qui est titrée dans le filtrat.

#### Solution

Avec $V_0$ le volume prélevé de liquide ionique et $V_{\mathrm E}$ le volume équivalent de thiocyanate, la stœchiométrie des deux précipitations donne

$$
c_{\mathrm{Cl^-}}=\frac{c_{\mathrm{Ag^+}}V_{\mathrm{Ag^+}}-c_{\mathrm{SCN^-}}V_{\mathrm E}}{V_0}
$$

$$
c_{\mathrm{Cl^-}}=\frac{0{,}10\times15{,}0-0{,}050\times17{,}2}{10{,}0}\ \mathrm{mol\,L^{-1}}
$$

$$
\boxed{c_{\mathrm{Cl^-}}\simeq 6{,}4\times10^{-2}\ \mathrm{mol\,L^{-1}}}
$$

> [!METHODE]
> Dans un dosage en retour, une hausse du volume équivalent indique qu’il restait davantage de réactif après l’étape initiale. Pour une même quantité introduite, cela signifie que l’échantillon en avait consommé moins.

### Q1.1.5

> [!INDICATION]
> Combiner la dissolution du chlorure d’argent avec la précipitation du thiocyanate d’argent. Reporter ensuite l’effet sur le volume équivalent dans le bilan de Q1.1.4.

#### Solution

Sans filtration, les deux précipités peuvent s’échanger l’argent.

$$
\mathrm{AgCl_{(s)}}+\mathrm{SCN^-_{(aq)}}\rightleftharpoons\mathrm{AgSCN_{(s)}}+\mathrm{Cl^-_{(aq)}}
$$

$$
K=\frac{K_s(\mathrm{AgCl})}{K_s(\mathrm{AgSCN})}
$$

$$
K=10^{11{,}9-9{,}75}
$$

$$
K\simeq1{,}4\times10^2
$$

La transformation peut consommer une partie du thiocyanate versé, en plus de celui qui précipite l’argent du filtrat. Le volume de virage augmente et le calcul du dosage en retour **sous-estime la quantité de chlorure**.

### Q1.1.6

> [!INDICATION]
> Distinguer la netteté du virage et l’écart entre le volume de virage et le volume stœchiométrique. Le complexe coloré contient aussi du titrant.

#### Solution

À activité de thiocyanate libre donnée, augmenter la quantité de fer(III) accroît la quantité de complexe rouge et rend le virage plus facile à distinguer. Avec trop peu de fer(III), on risque de devoir dépasser sensiblement l’équivalence pour obtenir une coloration visible. Avec une quantité excessive, la complexation concurrence la précipitation près de l’équivalence et la couleur peut devenir perceptible alors qu’il reste encore de l’argent à titrer. On choisit **une petite quantité reproductible de fer(III), suffisante pour un virage net**.

> [!PIEGE]
> À activité du complexe fixée par le seuil visuel, la loi d’action des masses impose $a_{\mathrm{SCN^-}}=a_{[\mathrm{Fe(SCN)}]^{2+}}/(\beta a_{\mathrm{Fe^{3+}}})$. Plus l’activité du fer(III) est élevée, plus l’activité libre de thiocyanate nécessaire à l’observation est basse. La couleur peut donc dépendre fortement de l’indicateur à bilan stœchiométrique fixé.

### Q1.1.7

> [!INDICATION]
> Écrire les deux demi-équations en milieu acide en conservant les oxydes de soufre indiqués. Comparer ensuite les potentiels standard dans le sens où le diiode se réduit.

#### Solution

Le diiode se réduit et le dioxyde de soufre s’oxyde.

$$
\mathrm{I_2}+2\,\mathrm{e^-}\longrightarrow 2\,\mathrm{I^-}
$$

$$
\mathrm{SO_2}+\mathrm{H_2O}\longrightarrow\mathrm{SO_3}+2\,\mathrm{H^+}+2\,\mathrm{e^-}
$$

$$
\boxed{\mathrm{I_2}+\mathrm{SO_2}+\mathrm{H_2O}\longrightarrow2\,\mathrm{I^-}+\mathrm{SO_3}+2\,\mathrm{H^+}}
$$

L’écart des potentiels standard vaut $0{,}62-0{,}17$, soit $0{,}45\ \mathrm V$. Les deux électrons échangés donnent

$$
\log_{10}K=\frac{2\,\Delta E^\circ}{0{,}06\ \mathrm V}
$$

$$
\boxed{K\simeq10^{15}}
$$

Dans le modèle des couples donnés, la réaction est **très déplacée vers les produits**. Elle consomme une mole de diiode par mole d’eau.

> [!METHODE]
> Pour équilibrer la demi-équation du soufre, ajouter l’eau du côté déficitaire en oxygène, équilibrer les hydrogènes par des protons, puis équilibrer les charges par les électrons. Le facteur deux du calcul de $K$ vient de la dernière étape.

### Q1.1.8

> [!INDICATION]
> Examiner les deux types de produits électrophiles de Q1.1.7. La pyridine dispose d’un doublet non liant sur l’azote.

#### Solution

Notons $\mathrm{Py}$ la pyridine. L’azote se protone pour donner le pyridinium $\mathrm{PyH^+}$. L’ion iodure reste contre-ion. On peut donc écrire deux équivalents d’**iodure de pyridinium** par avancement unitaire de la réaction de dosage.

$$
\mathrm{Py}+\mathrm{H^+}\longrightarrow \mathrm{PyH^+}
$$

Le doublet de l’azote d’une autre pyridine se lie au soufre de $\mathrm{SO_3}$. L’**adduit pyridine–trioxyde de soufre** admet la représentation zwitterionique suivante, dans laquelle l’azote appartient au cycle aromatique et la charge négative se délocalise sur les oxygènes.

$$
\mathrm{Py}+\mathrm{SO_3}\longrightarrow\mathrm{Py^{+}{-}S(=O)_2{-}O^-}
$$

Dans le bilan en présence du méthanol, le soufre(VI) se retrouve lié au groupe méthoxy. Le produit correspondant est le **méthylsulfate de pyridinium**, formé des ions $\mathrm{PyH^+}$ et $\mathrm{CH_3O{-}S(=O)_2{-}O^-}$.

### Q1.1.9

> [!INDICATION]
> Comparer les quantités de matière introduites de diiode et de dioxyde de soufre. Calculer aussi la réserve en pyridine pour vérifier que les protons libérés peuvent être fixés.

#### Solution

Les masses molaires de $\mathrm{I_2}$ et $\mathrm{SO_2}$ sont respectivement $253{,}4$ et $64{,}1\ \mathrm{g\,mol^{-1}}$. Dans les $940\ \mathrm{mL}$ de réactif,

$$
n_{\mathrm{I_2}}=\frac{0{,}085}{253{,}4}\ \mathrm{mol}
$$

$$
n_{\mathrm{I_2}}\simeq3{,}35\times10^{-4}\ \mathrm{mol}
$$

$$
n_{\mathrm{SO_2}}=\frac{45\times2{,}77\times10^{-3}}{64{,}1}\ \mathrm{mol}
$$

$$
n_{\mathrm{SO_2}}\simeq1{,}94\times10^{-3}\ \mathrm{mol}
$$

La quantité de pyridine vaut $\rho_{\mathrm{Py}}V_{\mathrm{Py}}/M_{\mathrm{Py}}$, soit environ $3{,}34\ \mathrm{mol}$. Celle de méthanol, calculée de même, vaut environ $16{,}6\ \mathrm{mol}$. Le réactif apporte donc près de **six fois plus de $\mathrm{SO_2}$ que de $\mathrm{I_2}$**, avec un large excès de pyridine et de méthanol. Avant l’équivalence, le diiode apporté est consommé. Après l’équivalence, le premier excès de diiode donne une **coloration brune persistante**. Un indicateur du diiode tel que l’amidon peut rendre la détection plus visible, sous réserve de l’introduire sous une forme compatible avec le milieu et sans apport d’eau significatif. Un empois aqueux peut servir à un essai sur prélèvement séparé.

> [!PIEGE]
> La fiole a une capacité de $1\ \mathrm L$, mais l’énoncé donne le volume réellement préparé. Employer ce dernier pour le titre. Un indicateur ajouté en solution aqueuse dans la prise d’essai introduirait précisément l’espèce dosée.

### Q1.1.10

> [!INDICATION]
> Convertir la quantité de diiode préparée en concentration, puis écrire le bilan de Q1.1.7 à l’équivalence.

#### Solution

Si $V_{\mathrm R}$ est le volume total de réactif préparé, la quantité d’eau de la prise d’essai correspond à la quantité de diiode contenue dans le volume équivalent.

$$
c_{\mathrm{H_2O}}=\frac{n_{\mathrm{I_2}}V_{\mathrm E}}{V_{\mathrm R}V_0}
$$

$$
c_{\mathrm{H_2O}}=\frac{3{,}35\times10^{-4}}{0{,}940}\frac{14{,}9}{10{,}0}\ \mathrm{mol\,L^{-1}}
$$

$$
\boxed{c_{\mathrm{H_2O}}\simeq5{,}3\times10^{-4}\ \mathrm{mol\,L^{-1}}}
$$

### Q1.1.11

> [!INDICATION]
> Imaginer ce qui arrive si le réactif rencontre des traces d’humidité pendant son stockage. Examiner l’effet sur la quantité d’eau dosable avec un volume fixé.

#### Solution

Le réactif peut absorber l’humidité de l’air. L’eau ainsi introduite déclenche la réaction de dosage dans le flacon et consomme du diiode. **Le titre effectif peut diminuer au stockage**. Le titrage d’une quantité connue d’eau dans du méthanol permet de mesurer ce titre au moment de l’usage.

### Q1.1.12

> [!INDICATION]
> Associer les deux bandes de la vapeur aux mouvements des deux liaisons O–H. En phase liquide, examiner l’effet des liaisons hydrogène sur la raideur d’une liaison et sur la diversité des environnements.

#### Solution

La vapeur présente les élongations **antisymétrique** à $3756\ \mathrm{cm^{-1}}$ et **symétrique** à $3657\ \mathrm{cm^{-1}}$. Dans l’eau liquide, les liaisons hydrogène entre molécules diminuent la raideur effective des liaisons O–H. Le nombre d’onde décroît puisque, dans le modèle de l’oscillateur harmonique, il varie comme la racine carrée de cette raideur. La diversité des distances et des géométries des liaisons hydrogène élargit les bandes jusqu’à leur recouvrement. Le spectre présente ainsi une **large bande autour de $3300\ \mathrm{cm^{-1}}$**.

> [!METHODE]
> Traiter séparément position et largeur. La position renseigne sur une raideur de vibration typique. La largeur traduit ici une distribution d’environnements locaux dans le liquide.

### Q1.1.13

> [!INDICATION]
> Comparer la forme et la position des signaux O–H du liquide ionique avec ceux de l’eau pure, gazeuse puis liquide.

#### Solution

La figure 1 montre deux bandes O–H distinctes près de $3640$ et de $3560\ \mathrm{cm^{-1}}$ pour l’eau dans le liquide ionique. Leur allure est cohérente avec de l’**eau essentiellement dispersée sous forme moléculaire**. Les liaisons hydrogène eau–eau sont faibles ou peu nombreuses par rapport à celles du réseau de l’eau liquide. Le décalage par rapport à la vapeur est compatible avec la solvatation des molécules d’eau, notamment des interactions O–H avec l’anion $\mathrm{BF_4^-}$.

### Q1.1.14

> [!INDICATION]
> Sur la figure 2, comparer les positions et les formes des pics, puis leurs hauteurs. Pour l’application de Beer–Lambert, exprimer le trajet optique dans l’unité de longueur du coefficient d’absorption molaire.

#### Solution

L’intensité augmente avec le temps d’exposition à l’air. **Le liquide ionique absorbe l’humidité atmosphérique.** Les deux bandes restent distinctes, avec des positions et des formes voisines. Dans la gamme étudiée, l’environnement de l’eau reste donc du même type.

La loi de Beer–Lambert donne la concentration à partir de l’absorbance $\mathcal A$ au maximum vers $3640\ \mathrm{cm^{-1}}$.

$$
c=\frac{\mathcal A}{\varepsilon\ell}
$$

$$
\ell=1{,}1\times10^{-4}\ \mathrm{cm}
$$

Les lectures graphiques donnent les valeurs suivantes.

| Temps d’exposition | Absorbance maximale approximative | Concentration en eau ($\mathrm{mol\,L^{-1}}$) |
|---|---:|---:|
| 1 h | $0{,}0047$ | $0{,}43$ |
| 5 h | $0{,}0165$ | $1{,}5$ |
| 8 h | $0{,}0244$ | $2{,}2$ |

> [!PIEGE]
> L’absorbance est sans dimension et le coefficient molaire est donné par centimètre. Un micromètre vaut $10^{-4}$ centimètre. Un trajet optique très court explique que l’absorbance reste faible alors que la concentration atteint l’ordre de la mole par litre.

### Q1.1.15

> [!INDICATION]
> Rapprocher le spectre obtenu à forte teneur en eau de celui de l’eau liquide. Que devient la probabilité que deux molécules d’eau interagissent quand leur concentration augmente ?

#### Solution

À forte concentration dans le trifluoroéthanoate de 1-butyl-3-méthylimidazolium, les molécules d’eau peuvent s’associer par **liaisons hydrogène eau–eau**. La diversité de leurs environnements au sein des agrégats élargit les bandes d’élongation et les fait se recouvrir. La figure 3 montre le maximum de cette enveloppe vers $3410\ \mathrm{cm^{-1}}$. Une bande de cette forme est compatible avec des agrégats sans qu’une phase aqueuse séparée soit nécessaire.

### Q1.1.16

> [!INDICATION]
> Appliquer la relation de Van ’t Hoff à l’équilibre de dissolution. Pour éliminer l’eau, agir aussi sur sa pression partielle au-dessus du liquide.

#### Solution

Pour l’équilibre écrit dans le sens de la dissolution,

$$
\frac{\mathrm d\ln K_{\mathrm{diss}}}{\mathrm dT}=\frac{\Delta_{\mathrm{diss}}H^\circ}{RT^2}
$$

Comme $\Delta_{\mathrm{diss}}H^\circ$ est négative, $K_{\mathrm{diss}}$ décroît avec la température. **À pression de vapeur d’eau fixée, la solubilité diminue quand la température augmente.** On peut sécher le liquide ionique par **chauffage sous vide**, qui réduit aussi la pression partielle d’eau au-dessus du liquide.

### Q1.1.17

> [!INDICATION]
> Déterminer séparément les signes de l’enthalpie de dissolution et du terme entropique dans l’enthalpie libre. Estimer la valeur de ce deuxième terme à $298\ \mathrm K$.

#### Solution

L’entropie standard de dissolution est négative. Le passage de l’eau de la phase vapeur au liquide réduit sa liberté de translation, et ses interactions avec les ions restreignent aussi ses orientations possibles.

$$
\Delta_{\mathrm{diss}}G^\circ=\Delta_{\mathrm{diss}}H^\circ-T\Delta_{\mathrm{diss}}S^\circ
$$

$$
-T\Delta_{\mathrm{diss}}S^\circ(298\ \mathrm K)\simeq+15{,}9\ \mathrm{kJ\,mol^{-1}}
$$

$$
\boxed{\Delta_{\mathrm{diss}}G^\circ(298\ \mathrm K)\simeq-14{,}1\ \mathrm{kJ\,mol^{-1}}}
$$

**La dissolution est favorisée par le terme enthalpique**, qui l’emporte sur la contribution entropique défavorable.

> [!METHODE]
> Dans la comparaison, convertir $T\Delta S^\circ$ en kilojoules par mole avant de l’additionner à $\Delta H^\circ$. Une entropie négative ajoute ici un coût positif à l’enthalpie libre.

## 1.2 — Solubilité des gaz dans les liquides ioniques

> [!METHODE]
> En gravimétrie, transformer la prise de masse en quantité de gaz absorbée avant de calculer la fraction molaire. En thermodynamique, comparer les fractions molaires à pression et température fixées. La portion près de l'origine d'une courbe de solubilité permet de comparer les solvants au moyen d'une seule grandeur, la constante de Henry.

### Q1.2.1

> [!INDICATION]
> Examiner ce que contient le liquide avant l'expérience et ce que doit représenter la masse de référence.

#### Solution

Le vide favorise la désorption des gaz initialement dissous et le départ des impuretés volatiles, notamment de l'eau. La masse constante indique la fin du dégazage dans les conditions du protocole. **Cette masse sert de référence** pour attribuer à l'absorption du gaz introduit la prise de masse mesurée à l'équilibre.

### Q1.2.2

> [!INDICATION]
> Identifier les limites respectives du gaz et du soluté quand la pression tend vers zéro.

> [!INDICATION]
> La figure donne la fraction molaire en ordonnée. Pour interpréter sa pente à l'origine, écrire la loi limite sous la forme $x_B$ en fonction de $p_B$.

#### Solution

À basse pression, la phase gazeuse est assimilable à un gaz parfait et le soluté est à dilution infinie. Les écarts à ces deux limites peuvent expliquer la courbure à plus haute pression, lorsque la phase gazeuse devient non idéale et que l'environnement du soluté change avec sa concentration dans le liquide.

La fugacité s'écrit $f_B=\varphi_B p_B$, où $\varphi_B$ est le coefficient de fugacité. À basse pression, $\varphi_B$ tend vers 1 et $f_B$ est asymptotiquement égale à $p_B$.

Dans la convention de Henry, le coefficient d'activité $\gamma_B$ du **soluté dans le liquide** est défini par $f_B=K_H\gamma_B x_B$ à l'équilibre et tend vers 1 à dilution infinie. Il en résulte

$$
K_H=\left[\frac{\mathrm dx_B}{\mathrm dp_B}(0)\right]^{-1}.
$$

Les premiers points de la figure 4 servent à approcher la tangente à l'origine. Le point le plus proche de l'origine donne environ $x_B=0{,}026$ pour $p_B=2{,}3\ \mathrm{bar}$, d'où

$$
\boxed{K_H(50\,^\circ\mathrm C)\simeq 9\times10^1\ \mathrm{bar}.}
$$

> [!PIEGE]
> Le coefficient de fugacité décrit la phase gazeuse. Le coefficient d'activité décrit le soluté dans le liquide et sa limite dépend de la référence adoptée. L'unité de $K_H$ est ici une unité de pression, car une fraction molaire est sans dimension. Écarter les points de la zone courbe pour cette estimation.

### Q1.2.3

> [!INDICATION]
> Garder la pression partielle constante et isoler la fraction molaire dans la loi limite.

#### Solution

À faible pression, $x_B\simeq p_B/K_H$. À pression et température fixées, **plus $K_H$ est faible, plus le gaz est soluble** au sens de la fraction molaire dissoute.

### Q1.2.4

> [!INDICATION]
> Comparer les trois séries de la figure 5 à pression identique.

> [!INDICATION]
> Appliquer la relation de Van 't Hoff à l'équilibre gaz → soluté dilué. Exprimer d'abord la constante de cet équilibre en fonction de $K_H$.

#### Solution

À pression fixée, la série à $10\,^\circ\mathrm C$ présente la plus grande fraction molaire dissoute et celle à $50\,^\circ\mathrm C$ la plus faible. **La solubilité du dioxyde de carbone diminue quand la température augmente.**

Dans la limite diluée, avec $p^\circ$ la pression standard, la constante de dissolution vérifie

$$
K_{\mathrm{diss}}=\frac{p^\circ}{K_H}.
$$

La relation de Van 't Hoff donne

$$
\frac{\mathrm d\ln K_H}{\mathrm dT}=-\frac{\Delta_{\mathrm{diss}}H^\circ}{RT^2}.
$$

Comme $\Delta_{\mathrm{diss}}H^\circ=-16{,}1\ \mathrm{kJ\,mol^{-1}}$, $K_H$ croît avec $T$ et $x_B\simeq p_B/K_H$ décroît à pression fixée. Pour une enthalpie indépendante de $T$, on trouve à titre de comparaison

$$
\ln\!\left(\frac{K_H(323\ \mathrm K)}{K_H(283\ \mathrm K)}\right)=\frac{-\Delta_{\mathrm{diss}}H^\circ}{R}\left(\frac{1}{283\ \mathrm K}-\frac{1}{323\ \mathrm K}\right).
$$

Ce logarithme vaut environ $0{,}85$. Cela correspond à une augmentation de $K_H$ d'un facteur d'environ $2{,}3$ et à une baisse comparable de $x_B$ à faible pression, cohérente avec l'ordre de grandeur lu sur la figure.

> [!METHODE]
> La relation de Van 't Hoff porte sur la constante de la réaction dans le sens où l'on écrit le transfert. Quand le transfert va du gaz vers le liquide, la constante thermodynamique est inversement proportionnelle à $K_H$. Écrire ce quotient avant de raisonner sur le signe évite d'inverser l'effet de la température.

### Q1.2.5

> [!INDICATION]
> Comparer chaque ligne du tableau entre solvants, puis traduire l'ordre des constantes en ordre de solubilité.

#### Solution

À $298\ \mathrm K$, les valeurs de $K_H$ pour $\mathrm{H_2O}$ et $\mathrm{CO_2}$ dans le liquide ionique valent respectivement $0{,}17$ et $53{,}4\ \mathrm{bar}$. Dans chaque cas, la valeur est inférieure à celles disponibles pour les autres solvants. **L'eau et le dioxyde de carbone sont donc davantage solubilisés dans le liquide ionique** à pression partielle fixée dans le régime de Henry. Pour chacun des autres gaz du tableau, les valeurs disponibles placent les solvants organiques devant le liquide ionique.

### Q1.2.6

> [!INDICATION]
> Vérifier d'abord si les autres gaz portent un dipôle permanent. Se demander ensuite comment le champ électrique d'un ion peut déformer leur nuage électronique.

#### Solution

Pour les cinq autres gaz du tableau, le moment dipolaire est nul. Dans le liquide ionique, introduire ces molécules perturbe des interactions ioniques fortes. Les contacts entre ions et molécules apolaires sont notamment des interactions ion–dipôle induit. La **polarisabilité** du soluté est donc le paramètre pertinent parmi les données fournies. L'éthène, le plus polarisable de ces cinq gaz, y est le plus soluble. La polarisabilité donne une tendance, avec des écarts de classement comme pour $\mathrm{N_2}$ et $\mathrm{O_2}$.

Les solvants hydrocarburés, où la cohésion repose surtout sur les interactions de dispersion, accueillent mieux ces solutés apolaires. La solubilité résulte à la fois du coût de formation d'une cavité et des interactions établies avec le soluté.

> [!PIEGE]
> La polarisabilité mesure la facilité à induire un dipôle. Une molécule peut être très polarisable alors que son moment dipolaire permanent est nul. L'ordre de solubilité peut aussi faire intervenir la taille des cavités et les propriétés du solvant.

### Q1.2.7

> [!INDICATION]
> L'hydrogénation consomme deux gaz. Examiner les fractions molaires accessibles pour chacun au même ordre de grandeur de pression.

#### Solution

À pression modérée dans le domaine de Henry, l'éthène est peu soluble dans le liquide ionique, avec $K_H=173\ \mathrm{bar}$, et le dihydrogène l'est encore moins, avec $K_H>15\,000\ \mathrm{bar}$. À pressions partielles comparables, la concentration en dihydrogène dissous est donc particulièrement défavorable à l'hydrogénation en phase liquide. **Parmi les milieux présentés, le liquide ionique est un choix défavorable.**

En phase gazeuse, les réactifs peuvent atteindre directement la surface d'un catalyseur solide. On évite ainsi la limitation liée à leur dissolution et à leur transfert à travers le solvant.

### Q1.2.8

> [!INDICATION]
> Comparer la géométrie et la polarité de l'eau et du dioxyde de carbone. Chercher ensuite les interactions possibles avec un ion.

#### Solution

L'eau porte un dipôle permanent et peut former des liaisons hydrogène avec des sites appropriés du liquide ionique. Ce sont **les interactions ion–dipôle et les liaisons hydrogène soluté–solvant** qui rendent compte de son affinité particulière.

Le dioxyde de carbone linéaire est de moment dipolaire nul. Il possède cependant un quadrupôle et ses atomes n'ont pas tous la même densité électronique. Des **interactions ion–quadrupôle** et des contacts entre le carbone électrophile du $\mathrm{CO_2}$ et des sites riches en électrons du solvant peuvent contribuer à sa solubilisation.

> [!METHODE]
> Pour une molécule linéaire symétrique, l'annulation du moment dipolaire traduit la compensation des dipôles de liaison. Les oxygènes et le carbone du dioxyde de carbone restent des sites électroniques différents. Cette distinction permet de proposer une interaction sans déduire de la seule solubilité la géométrie d'un complexe.

## 1.3 — Modélisation des interactions soluté-solvant

> [!METHODE]
> Les grandeurs de mélange sont des différences entre l'état final et les corps purs de départ. Dans le modèle régulier, l'entropie de mélange conserve sa forme idéale. Le dénombrement des paires sert à établir la partie enthalpique et la dérivation de l'enthalpie libre fournit ensuite les potentiels chimiques.

### Q1.3.1

> [!INDICATION]
> Relier l'activité à la fraction molaire dans la convention corps pur, puis comparer les voisinages avant et après mélange.

#### Solution

Dans un mélange idéal, **l'activité de chaque constituant, dans la référence du corps pur, est égale à sa fraction molaire** sur tout le domaine de composition. À l'échelle des paires, les contacts A–B coûtent autant, en moyenne, que les contacts A–A et B–B qu'ils remplacent. Dans le modèle de la Q1.3.12, cette condition s’écrit $2V_{AB}=V_{AA}+V_{BB}$. Des énergies vérifiant $V_{AA}\simeq V_{BB}\simeq V_{AB}$ en donnent une réalisation microscopique. Des molécules de taille, de forme et de propriétés d'interaction comparables favorisent ce comportement.

### Q1.3.2

> [!INDICATION]
> Partir de la relation entre activité et potentiel chimique, puis appliquer l'identité d'Euler à l'enthalpie libre avant et après mélange.

#### Solution

Avec $x_A=1-x_B$, les potentiels chimiques dans le mélange idéal sont

$$
\mu_A=\mu_A^\ast+RT\ln(1-x_B).
$$

$$
\mu_B=\mu_B^\ast+RT\ln x_B.
$$

Avant mélange, les constituants sont purs et séparés.

$$
G_I=n\big[(1-x_B)\mu_A^\ast+x_B\mu_B^\ast\big].
$$

Après mélange, l'identité $G_F=n_A\mu_A+n_B\mu_B$ donne

$$
G_F=n\big[(1-x_B)\mu_A^\ast+x_B\mu_B^\ast\big]+nRT\big[(1-x_B)\ln(1-x_B)+x_B\ln x_B\big].
$$

Ainsi,

$$
\boxed{\Delta_{\text{mél}}G=nRT\big[(1-x_B)\ln(1-x_B)+x_B\ln x_B\big].}
$$

> [!METHODE]
> Dans une différence de mélange, traiter les références pures au même $T$ et au même $P$ des deux côtés. Les contributions de ces états se compensent. Cette simplification permet de dériver l'entropie de mélange sans connaître l'entropie de chaque corps pur.

### Q1.3.3

> [!INDICATION]
> Dériver la différence d'enthalpie libre par rapport à la température à composition fixée. Examiner ensuite le signe d'un logarithme de fraction molaire.

#### Solution

La relation $S=-(\partial G/\partial T)_{P,n_A,n_B}$ donne

$$
\boxed{\Delta_{\text{mél}}S=-nR\big[(1-x_B)\ln(1-x_B)+x_B\ln x_B\big].}
$$

Cette entropie est **strictement positive** pour $0<x_B<1$, car les logarithmes sont négatifs. Elle s'annule aux deux extrémités par continuité, puisque $x\ln x$ tend vers zéro quand $x$ tend vers zéro.

### Q1.3.4

> [!INDICATION]
> Reconstituer l'enthalpie à partir de l'enthalpie libre et de l'entropie. Comparer le résultat aux données sur la dissolution du dioxyde de carbone.

#### Solution

Par définition de l'enthalpie libre,

$$
\Delta_{\text{mél}}H=\Delta_{\text{mél}}G+T\Delta_{\text{mél}}S.
$$

Les deux contributions s'annulent dans le modèle idéal.

$$
\boxed{\Delta_{\text{mél}}H=0.}
$$

Des contacts équivalents avant et après mélange rendent ce résultat prévisible. Les interactions spécifiques discutées pour l'eau et pour le dioxyde de carbone donnent des raisons de chercher un modèle non idéal. Une comparaison quantitative demanderait de distinguer la dissolution du gaz et le mélange liquide–liquide, dont les états de référence diffèrent.

### Q1.3.5

> [!INDICATION]
> Comparer aussi bien la nature des interactions que les dimensions des espèces mises en présence.

#### Solution

L'écart était prévisible. Le solvant est formé d'ions relativement volumineux, avec une forte cohésion coulombienne, tandis que les gaz étudiés sont de petites molécules neutres. **Les contacts ion–ion, gaz–gaz et ion–gaz sont physiquement différents**, ce qui invalide l'hypothèse microscopique d'équivalence des paires.

### Q1.3.6

> [!INDICATION]
> Traduire « plus proches voisins » dans la terminologie d'un réseau cristallin.

#### Solution

**$z$ est le nombre de coordination** d'un site dans le réseau retenu, ou coordinence du site. Le modèle utilise un même nombre moyen de voisins pour les sites occupés par A et B.

### Q1.3.7

> [!INDICATION]
> Faire partir le comptage de chaque molécule de chaque phase pure. Combien de fois une même paire apparaît-elle dans cette somme ?

#### Solution

La phase A contient $N(1-x_B)$ molécules, chacune ayant $z$ voisins A. Chaque paire A–A est comptée deux fois dans le produit. Le même raisonnement s'applique à B.

$$
\boxed{N_{AA}=\frac{Nz}{2}(1-x_B).}
$$

$$
\boxed{N_{BB}=\frac{Nz}{2}x_B.}
$$

L'interface étant négligée, **$N_{AB}=0$**.

### Q1.3.8

> [!INDICATION]
> Associer à chaque catégorie de paires son énergie et additionner les contributions.

#### Solution

Il n'y a que des paires homogènes dans l'état initial du modèle.

$$
\boxed{U_I=\frac{Nz}{2}\big[(1-x_B)V_{AA}+x_BV_{BB}\big].}
$$

### Q1.3.9

> [!INDICATION]
> Une répartition au hasard permet de raisonner sur la probabilité d'occupation d'un site voisin.

#### Solution

Chaque voisin est A avec une probabilité $1-x_B$ et B avec une probabilité $x_B$ dans le modèle. Une molécule A a donc **en moyenne $z(1-x_B)$ voisins A et $zx_B$ voisins B**.

### Q1.3.10

> [!INDICATION]
> Compter les paires mixtes en partant uniquement des molécules A. Pour les paires homogènes, contrôler le nombre de fois où le même lien est rencontré.

#### Solution

Pour les paires homogènes, le comptage des voisins à partir de tous les centres A ou de tous les centres B compte deux fois chaque paire. Pour les paires mixtes, le comptage des voisins B à partir des seuls centres A compte une seule fois chaque paire.

$$
\boxed{N'_{AA}=\frac{Nz}{2}(1-x_B)^2.}
$$

$$
\boxed{N'_{BB}=\frac{Nz}{2}x_B^2.}
$$

$$
\boxed{N'_{AB}=Nzx_B(1-x_B).}
$$

> [!METHODE]
> Vérifier un dénombrement en sommant les trois effectifs. Dans ce modèle le mélange change la nature des contacts, tandis que le nombre total de paires reste $Nz/2$. Il suffit de reconnaître le carré de la somme des deux fractions molaires pour retrouver ce résultat.

### Q1.3.11

> [!INDICATION]
> Reprendre la somme pondérée des énergies de paire avec les effectifs de l'état mélangé.

#### Solution

$$
\boxed{U_F=\frac{Nz}{2}\big[(1-x_B)^2V_{AA}+x_B^2V_{BB}+2x_B(1-x_B)V_{AB}\big].}
$$

### Q1.3.12

> [!INDICATION]
> Factoriser la différence des deux énergies en faisant apparaître $x_B(1-x_B)$, puis exprimer $N$ à l'aide de $n$.

#### Solution

En soustrayant $U_I$ de $U_F$ selon l'hypothèse de l'énoncé,

$$
\Delta_{\text{mél}}H=\frac{Nz}{2}x_B(1-x_B)(2V_{AB}-V_{AA}-V_{BB}).
$$

Comme $N=nN_{\mathrm A}$, où $N_{\mathrm A}$ est la constante d'Avogadro,

$$
\boxed{\Delta_{\text{mél}}H=Knx_B(1-x_B).}
$$

$$
\boxed{K=zN_{\mathrm A}\left[V_{AB}-\frac{V_{AA}+V_{BB}}{2}\right].}
$$

> [!METHODE]
> Dans le dénombrement, $V_{ij}$ est l'énergie d'une seule paire. Le facteur d'Avogadro convertit cette échelle microscopique. $K$ s'exprime alors en énergie par mole, ce qui permet de vérifier l'homogénéité de l'enthalpie de mélange.

### Q1.3.13

> [!INDICATION]
> Examiner le coefficient de l'enthalpie ainsi que l'hypothèse sur l'entropie du modèle régulier.

#### Solution

Si $2V_{AB}=V_{AA}+V_{BB}$, **l'enthalpie de mélange est nulle** à toute composition. Avec l'entropie de mélange idéale postulée, l'enthalpie libre de mélange retrouve celle de la **solution idéale**.

### Q1.3.14

> [!INDICATION]
> Interpréter physiquement les compositions extrêmes avant de les substituer dans la formule.

#### Solution

Si $x_B$ vaut 0 ou 1, **$\Delta_{\text{mél}}H=0$**. Une seule espèce est présente, l'état initial et l'état final sont le même corps pur.

### Q1.3.15

> [!INDICATION]
> Isoler le facteur dont dépend le signe si les deux espèces sont présentes. Relier ensuite l'énergie d'une paire à son caractère favorable.

#### Solution

Pour $0<x_B<1$, $\Delta_{\text{mél}}H$ a le signe de $2V_{AB}-V_{AA}-V_{BB}$. Elle est négative si $2V_{AB}<V_{AA}+V_{BB}$, positive si $2V_{AB}>V_{AA}+V_{BB}$ et nulle en cas d'égalité. **Le facteur enthalpique favorise le mélange lorsque les contacts A–B sont plus stables que la moyenne des contacts A–A et B–B**, donc lorsque $\Delta_{\text{mél}}H<0$.

> [!PIEGE]
> Une enthalpie de mélange positive n'exclut pas un mélange thermodynamiquement favorable. À température et pression fixées, la différence d'enthalpie libre inclut aussi la contribution $-T\Delta_{\text{mél}}S$.

### Q1.3.16

> [!INDICATION]
> Ajouter à l'enthalpie libre des constituants purs les deux contributions du mélange régulier.

#### Solution

$$
G_F=n\big[(1-x_B)\mu_A^\ast+x_B\mu_B^\ast\big]+\Delta_{\text{mél}}H-T\Delta_{\text{mél}}S.
$$

Après substitution,

$$
\boxed{G_F=n\big[(1-x_B)\mu_A^\ast+x_B\mu_B^\ast+Kx_B(1-x_B)+RT\big((1-x_B)\ln(1-x_B)+x_B\ln x_B\big)\big].}
$$

### Q1.3.17

> [!INDICATION]
> Pour obtenir $\mu_A$, faire varier $n_A$ en maintenant $n_B$ constant. Déterminer quelles variables de $G_F=n g(x_B)$ varient dans cette opération.

> [!INDICATION]
> Mettre au besoin la contribution enthalpique sous la forme $Kn_An_B/(n_A+n_B)$ et appliquer la règle du quotient dans chaque dérivation.

#### Solution

Posons $g=G_F/n$. Température et pression sont fixées. En dérivant $x_B$ à quantité de B constante, on obtient

$$
\left(\frac{\partial x_B}{\partial n_A}\right)_{T,P,n_B}=-\frac{x_B}{n}
$$

À quantité de A constante, la dérivée vaut

$$
\left(\frac{\partial x_B}{\partial n_B}\right)_{T,P,n_A}=\frac{1-x_B}{n}
$$

La dérivation de $G_F=ng(x_B)$ donne alors

$$
\mu_A=g-x_Bg'.
$$

$$
\mu_B=g+(1-x_B)g'.
$$

Pour dériver la contribution entropique de $g$ par rapport à $x_B$, le terme issu de $(1-x_B)\ln(1-x_B)$ vaut $-\ln(1-x_B)-1$ et celui de $x_B\ln x_B$ vaut $\ln x_B+1$. Les constantes se compensent. On obtient

$$
\boxed{\mu_A=\mu_A^\ast+RT\ln(1-x_B)+Kx_B^2.}
$$

$$
\boxed{\mu_B=\mu_B^\ast+RT\ln x_B+K(1-x_B)^2.}
$$

> [!PIEGE]
> L'identité $G_F=n_A\mu_A+n_B\mu_B$ ne permet pas d'identifier les potentiels chimiques par simple lecture des facteurs de $n_A$ et de $n_B$ si ces facteurs dépendent de la composition. Il faut dériver à quantité de l'autre constituant fixée, même si le problème de mélange initial a été posé pour une quantité totale donnée.

### Q1.3.18

> [!INDICATION]
> Écrire le potentiel chimique de A avec son activité dans la convention corps pur et identifier le terme d'écart à l'idéalité.

#### Solution

Pour A, $\mu_A=\mu_A^\ast+RT\ln(\Gamma_A x_A)$. L'écart au potentiel chimique idéal vaut $RT\ln\Gamma_A=Kx_B^2$. Ainsi,

$$
\boxed{\Gamma_A=\exp\!\left(\frac{Kx_B^2}{RT}\right).}
$$

### Q1.3.19

> [!INDICATION]
> Appliquer la même définition à B. Identifier le terme enthalpique par symétrie entre les espèces.

#### Solution

Pour B, $\mu_B=\mu_B^\ast+RT\ln(\Gamma_Bx_B)$. L'identification donne $RT\ln\Gamma_B=K(1-x_B)^2$. Ainsi,

$$
\boxed{\Gamma_B=\exp\!\left(\frac{K(1-x_B)^2}{RT}\right).}
$$

> [!METHODE]
> Avec la référence corps pur, chaque coefficient tend vers 1 quand son propre constituant devient pur. À dilution infinie de B, la valeur limite de $\Gamma_B$ peut différer de 1. Passer à la convention de Henry revient à diviser $\Gamma_B$ par cette valeur limite et à décaler le potentiel chimique de référence de B.

### Q1.3.20

> [!INDICATION]
> Développer uniquement les termes réguliers en $x_B$. Repérer lesquels sont négligeables selon les approximations précisées dans l'énoncé.

#### Solution

Pour A, le terme $Kx_B^2$ est négligeable. Pour B, sous l'approximation supplémentaire $2x_B\ll 1$ donnée par l'énoncé, $(1-x_B)^2\simeq 1$. Il vient

$$
\boxed{\mu_A\simeq\mu_A^\ast+RT\ln x_A.}
$$

$$
\boxed{\mu_B\simeq\mu_B^\ast+K+RT\ln x_B.}
$$

> [!PIEGE]
> Le terme $K$ pour B subsiste même à dilution infinie. Il représente les interactions d'un soluté isolé avec son entourage, essentiellement constitué du solvant. Le terme $RT\ln x_B$ n'est pas développé en puissance de $x_B$ au voisinage de zéro.

### Q1.3.21

> [!INDICATION]
> Écrire l'égalité des potentiels chimiques entre phases pour A pur, puis pour le mélange. Éliminer le potentiel de référence de A gazeux en prenant la différence.

#### Solution

On assimile la vapeur à un gaz parfait et on néglige la variation du potentiel chimique du liquide pur avec la pression aux pressions considérées. Pour A pur à l'équilibre,

$$
\mu_A^\ast=\mu_{A,\mathrm g}^{\circ}+RT\ln\!\left(\frac{p_A^\ast}{p^\circ}\right).
$$

Pour A dans le mélange à l'équilibre,

$$
\mu_A^\ast+RT\ln x_A=\mu_{A,\mathrm g}^{\circ}+RT\ln\!\left(\frac{p_A}{p^\circ}\right).
$$

La différence donne la **loi de Raoult**.

$$
\boxed{p_A=x_Ap_A^\ast.}
$$

### Q1.3.22

> [!INDICATION]
> Reprendre les deux égalités liquide–vapeur pour B en conservant le décalage entre la référence du corps pur et celle de la dilution infinie.

#### Solution

Avec les mêmes hypothèses sur la vapeur et la phase condensée, on écrit pour le corps pur B

$$
\mu_B^\ast=\mu_{B,\mathrm g}^{\circ}+RT\ln\!\left(\frac{p_B^\ast}{p^\circ}\right).
$$

Dans le mélange à l'équilibre,

$$
\mu_B^\ast+K+RT\ln x_B=\mu_{B,\mathrm g}^{\circ}+RT\ln\!\left(\frac{p_B}{p^\circ}\right).
$$

En soustrayant et en prenant l'exponentielle, on obtient **la proportionnalité de $p_B$ à $x_B$** sous la forme $p_B=K_1x_B$, avec

$$
\boxed{K_1=p_B^\ast\exp\!\left(\frac{K}{RT}\right).}
$$

Cette écriture utilise la pression de vapeur saturante de B dans le cadre du modèle à deux constituants liquides adopté par le sujet. Si un état liquide pur saturé est inaccessible à la température étudiée, cette écriture fait intervenir une référence formelle.

### Q1.3.23

> [!INDICATION]
> Comparer la limite de $p_B/x_B$ issue du modèle à la définition de Henry, en précisant les hypothèses sur la phase gazeuse et la phase liquide.

#### Solution

Lorsque $x_B$ tend vers zéro, $p_B$ tend vers zéro et $f_B/p_B$ tend vers 1 dans le cadre du sujet. Il vient

$$
\boxed{K_H=K_1.}
$$

Le modèle suppose un liquide homogène dont les constituants sont répartis aléatoirement et dont les interactions se ramènent à des énergies de paires entre voisins. Son approximation diluée exige $x_B\ll1$ et des corrections de composition faibles dans les potentiels chimiques. Pour B, le terme relatif au premier ordre est gouverné par $2|K|x_B/(RT)$, qui doit rester petit devant 1 pour l’application de la loi limite. L'identification par les pressions suppose en outre une phase gazeuse proche du gaz parfait et une faible correction de pression des références liquides. **La zone quasi linéaire à basse pression des figures 4 et 5 correspond à ce régime.**

> [!METHODE]
> Dans une solution diluée, le solvant suit la loi de Raoult à proximité de l'état pur, avec une pente liée à sa propre pression saturante. Le soluté suit la loi de Henry au voisinage de la dilution infinie, avec une pente qui dépend du couple soluté–solvant. Les deux comportements proviennent de l'égalité des potentiels chimiques entre phases, appliquée près de deux états de référence différents.

## 2 — Deuxième partie — Les PPAPS

Dans les mécanismes, `X[··]₂` désigne un atome X portant deux doublets non liants. Les indices de `[··]` précisent le nombre de doublets, et les signes `⁺` et `⁻` indiquent les charges formelles. Ph désigne le phényle, Me le méthyle et Ac le groupe acétyle.

> [!METHODE]
> Une flèche courbe part du doublet qui se déplace, porté par un atome ou une liaison. Pour contrôler un mécanisme, compter les liaisons et les doublets sur les atomes dont la charge change. Relier par une flèche de mésomérie les formes d'une même espèce, et par une flèche de réaction les espèces entre lesquelles des atomes changent de place.

## 2.1 — Préparation du synthon précurseur de la (±)-clusianone

### Q2.1.1

> [!INDICATION]
> Identifier le groupe que le chlorure de benzoyle transfère au noyau et le rôle du trichlorure d'aluminium dans l'activation du réactif.

#### Solution

C'est une **acylation de Friedel–Crafts**, donc une substitution électrophile aromatique. Elle remplace un hydrogène du noyau phloroglucinol par le groupe benzoyle $\mathrm{-COPh}$. Le produit [2] est la (2,4,6-trihydroxyphényl)(phényl)méthanone.

### Q2.1.2

> [!INDICATION]
> Faire interagir un doublet du chlorure de benzoyle avec l'acide de Lewis. Quelle espèce électrophile obtient-on lorsque la liaison carbone–chlore se rompt ?

> [!INDICATION]
> Numéroter le noyau à partir du carbone attaquant. Repérer d'abord où se trouve la charge positive juste après la formation de la nouvelle liaison carbone–carbone, puis la déplacer avec les liaisons π restantes.

#### Solution

1. Le chlore du chlorure de benzoyle `Ph–C(=O[··]₂)–Cl[··]₃` donne un doublet à l'aluminium de $\mathrm{AlCl_3}$. La liaison carbone–chlore se rompt au profit du chlore et fournit $\mathrm{AlCl_4^-}$ (trois doublets sur chaque chlore) et l'ion acylium. Ses deux formes sont `Ph–C⁺=O[··]₂` et `Ph–C≡O⁺[··]₁`. On passe de la première à la seconde en engageant un doublet de l'oxygène dans la liaison au carbone.
2. Appelons C1 l'un des trois carbones équivalents qui portent un H sur [1]. Les O des groupes OH en C2, C4 et C6 portent chacun deux doublets. La liaison π C1=C2 fournit le doublet de la nouvelle liaison entre C1 et le carbone de l'acylium. En partant de la forme `Ph–C≡O⁺[··]₁`, une liaison π de l'acylium se rabat simultanément sur l'oxygène. L'adduit de Wheland porte en C1 à la fois H et `–C(=O[··]₂)–Ph`. Les trois formes carbonées usuelles sont les suivantes.

| Charge positive | Doubles liaisons du cycle |
|---|---|
| C2 | C3=C4 et C5=C6 |
| C4 | C2=C3 et C5=C6 |
| C6 | C2=C3 et C4=C5 |

3. Un chlore de $\mathrm{AlCl_4^-}$ reçoit le proton en C1. Le doublet de C1–H rétablit la liaison π C1=C2 dans la première forme du tableau. On régénère l'aromaticité. L'oxygène carbonylé de la cétone ainsi formée se coordonne à l'aluminium par un doublet. **L'hydrolyse acide libère [2]** de son complexe.

> [!PIEGE]
> C1 porte encore son hydrogène dans le complexe de Wheland. C'est le départ de ce proton qui restitue le système aromatique. La seule attaque de l'acylium crée un carbone tétraédrique dans le cycle.

### Q2.1.3

> [!INDICATION]
> Après réaromatisation, examiner si l'acide de Lewis est disponible pour une nouvelle activation du chlorure de benzoyle.

#### Solution

**Le chlorure d'aluminium est employé en excès.** La cétone formée se complexe fortement par le doublet de l'oxygène carbonylé avec $\mathrm{AlCl_3}$. Les oxygènes phénoliques peuvent également fixer l'acide de Lewis. Une partie du trichlorure d'aluminium demeure ainsi complexée jusqu'à l'hydrolyse finale.

### Q2.1.4

> [!INDICATION]
> Comparer les effets donneurs de OH et de Me sur le cycle, puis localiser les carbones libres du phloroglucinol par rapport aux OH.

#### Solution

Les trois groupes OH du phloroglucinol activent fortement le noyau par effet mésomère donneur. Chacun des carbones disponibles est en ortho de deux OH et en para du troisième. Le méthyle du toluène n'active que faiblement son cycle. **L'acylation est donc fortement favorisée sur le phloroglucinol**, ce qui permet d'utiliser le toluène comme solvant.

### Q2.1.5

> [!INDICATION]
> Numéroter d'un bout à l'autre la chaîne du diène. En protonant une extrémité, chercher le carbocation allylique qui admet une forme tertiaire.

> [!INDICATION]
> Pour le bromure de prényle, quel carbone de cet intermédiaire le nucléophile doit-il attaquer afin de laisser la double liaison en position centrale ?

#### Solution

L'isoprène est le 2-méthylbuta-1,3-diène, de structure `CH₂=C(Me)–CH=CH₂`. On numérote la chaîne de gauche à droite dans cette écriture. Le doublet π de C1=C2 capte le proton de `H–Br[··]₃`. La liaison H–Br fournit le quatrième doublet non liant de `Br⁻[··]₄`. La protonation en C1 forme le carbocation allylique ci-dessous. Le déplacement du doublet π de C3=C4 vers C2–C3 donne la deuxième forme.

```text
CH₃–C⁺(Me)–CH=CH₂  ↔  CH₃–C(Me)=CH–CH₂⁺
```

Un doublet de `Br⁻[··]₄` forme la liaison à C4. Le bromure de prényle `CH₃–C(Me)=CH–CH₂–Br[··]₃` est ainsi le **produit d'addition 1,4**.

> [!METHODE]
> Dans un diène conjugué, la protonation à une extrémité laisse subsister deux sites d'attaque du nucléophile. Les lire dans les deux formes de l'ion allylique puis numéroter les positions qui ont reçu H et Br.

### Q2.1.6

> [!INDICATION]
> Associer 16 Hz et 10 Hz aux positions relatives de deux H vinyliques. Chercher le proton qui présente ces deux couplages à la fois ainsi que la paire de H reliée par le petit couplage.

#### Solution

| Signal | Attribution | Justification |
|---|---|---|
| 5,5 ppm, dd, 16 et 3 Hz | H du $\mathrm{CH_2}$ terminal trans au H du $\mathrm{CH}$ | Couplages trans et géminé |
| 5,5 ppm, dd, 10 et 3 Hz | H du $\mathrm{CH_2}$ terminal cis au H du $\mathrm{CH}$ | Couplages cis et géminé |
| 5,0 ppm, dd, 16 et 10 Hz | H du $\mathrm{CH}$ vinylique | Couplage avec chacun des H terminaux |
| 1,2 ppm, s, 6 H | Deux méthyles équivalents | Ils sont liés au même carbone saturé, dépourvu de H |

Les trois premiers signaux identifient le fragment $\mathrm{CH_2=CH{-}}$. Le carbone saturé complète sa valence avec Br. L'isomère est **$\mathrm{CH_2=CH{-}C(Br)(CH_3)_2}$**, le 3-bromo-3-méthylbut-1-ène.

> [!METHODE]
> Les valeurs de $J$ se retrouvent dans les signaux des deux partenaires d'un couplage. Les deux protons de $\mathrm{CH_2=}$ ont ici le même déplacement à la précision annoncée. Leurs couplages cis et trans permettent de les attribuer séparément.

### Q2.1.7

> [!INDICATION]
> Réutiliser l'ion allylique de Q2.1.5. Localiser l'autre site de capture de cet ion par le bromure.

#### Solution

Dans la forme `CH₃–C⁺(Me)–CH=CH₂` de l'ion allylique, un doublet de `Br⁻[··]₄` forme la liaison C2–Br. La double liaison C3=C4 subsiste et l'on obtient `CH₃–C(Me)(Br[··]₃)–CH=CH₂`. C'est **l'adduit 1,2** de l'isoprène et de HBr.

### Q2.1.8

> [!INDICATION]
> Pendant la propagation, remplacer $\mathrm{Br^-}$ par le système π d'une autre molécule d'isoprène. Repérer ce qui reste de la conjugaison après chaque addition 1,4.

#### Solution

Il s'agit d'une **polymérisation en chaîne par addition cationique**. L'amorçage est la protonation de l'isoprène. Une molécule d'isoprène attaque ensuite l'extrémité carbocationique de la chaîne et donne une nouvelle extrémité allylique cationique. En propagation 1,4, le motif est **$\mathrm{-CH_2-C(CH_3)=CH-CH_2-}$**. Les deux segments de chaîne de part et d'autre de la double liaison résiduelle peuvent être du même côté ou de côtés opposés. On obtient les configurations **cis-1,4 ($Z$)** et **trans-1,4 ($E$)**.

> [!PIEGE]
> Le motif 1,4 contient les quatre carbones de la chaîne du diène. Les deux liaisons par lesquelles il se raccorde à ses voisins sont simples et séparées par la double liaison centrale.

### Q2.1.9

> [!INDICATION]
> Repérer les protons acides sur [2]. Comparer la nucléophilie de l'alcool phénolique et de sa base conjuguée.

#### Solution

$\mathrm{HO^-}$ déprotone un groupe phénolique de [2], en formant de l'eau. Le **phénolate** ainsi obtenu a des formes mésomères qui placent la charge négative sur l'oxygène et sur les carbones du cycle en ortho et en para. La base permet donc de produire le nucléophile requis pour l'alkylation.

### Q2.1.10

> [!INDICATION]
> Réutiliser la forme du phénolate où la charge négative est située sur l'oxygène. Examiner l'accessibilité du carbone porteur de Br.

#### Solution

Une **$S_\mathrm{N}2$ sur le bromure de prényle** peut donner un éther par O-alkylation, selon une synthèse de Williamson. Le doublet de `Ar–O⁻[··]₃` attaque par l'arrière le carbone primaire de `Br[··]₃–CH₂–CH=C(Me)₂` tandis que le doublet C–Br est transféré au brome. On obtient `Ar–O[··]₂–CH₂–CH=C(Me)₂` et `Br⁻[··]₄`.

> [!PIEGE]
> Le phénolate est ambident. Lier l'oxygène au carbone du groupe prényle donne une connectivité différente de celle de [A], où les liaisons nouvellement formées sont des liaisons carbone–carbone.

### Q2.1.11

> [!INDICATION]
> Repérer les deux carbones nouvellement substitués en passant de [2] à [A]. Chercher une forme mésomère du phénolate qui réagit sur chacun d'eux.

> [!INDICATION]
> Après la première alkylation sur le carbone du cycle, quel proton faut-il retirer pour rendre à ce carbone sa géométrie trigonale et récupérer l'aromaticité ?

#### Solution

On numérote le noyau de [2] à partir du groupe benzoyle en C1. Les OH sont en C2, C4 et C6, et les deux carbones initialement porteurs de H sont C3 et C5. La base `HO⁻[··]₃` capte le proton de l'OH en C4 en laissant le doublet O–H sur l'oxygène. Les oxygènes neutres de l'eau, des OH et de la cétone portent deux doublets. Dans la notation ci-dessous, le premier et le dernier carbone de chaque ligne sont reliés par la liaison terminale et les substituants inchangés sont omis.

| Localisation de la charge | Forme de Lewis du phénolate en C4 |
|---|---|
| O en C4 | `C1=C2–C3=C4(–O⁻[··]₃)–C5=C6–` |
| C3 | `C1=C2–C3⁻[··]₁–C4(=O[··]₂)–C5=C6–` |
| C1 | `C1⁻[··]₁–C2=C3–C4(=O[··]₂)–C5=C6–` |
| C5 | `C1–C2=C3–C4(=O[··]₂)–C5⁻[··]₁–C6=` |

Le doublet de C3 dans la deuxième forme attaque en $S_\mathrm{N}2$ le carbone porteur de Br du bromure de prényle. La liaison C–Br cède son doublet au brome, qui part sous forme `Br⁻[··]₄`. Le carbone C3 porte alors à la fois H et le prényle. La base prélève ce H. Le doublet C3–H forme C3=C4 en repoussant le doublet π C4=O sur l'oxygène. Le phénolate aromatique ainsi régénéré se prête à la même séquence en C5. La protonation de l'oxygène au traitement conduit à **[A], diprénylé en C3 et C5**.

> [!METHODE]
> Suivre séparément la formation de la liaison C–C et la réaromatisation. Après la substitution au carbone du bromure primaire, le produit sur le noyau est une diénone temporairement désaromatisée. L'élimination du proton du noyau est une deuxième étape.

## 2.2 — Synthèse de la (±)-clusianone

### Q2.2.1

> [!INDICATION]
> Suivre la polarisation du carbonyle aldéhydique, puis déplacer les doublets π du système conjugué jusqu'à son autre extrémité. Repérer aussi la fonction présente dans le groupe acétoxy.

#### Solution

[B] a la structure $\mathrm{CH_2=C[C(CH_3)_2OAc]-CHO}$. L'oxygène polarise la liaison carbonyle et rend **électrophile le carbone du groupe CHO**. La mésomérie de l'énal fait en outre apparaître une charge positive sur le **carbone $\beta$ terminal $\mathrm{CH_2}$**. En notant $X$ le substituant $\mathrm{C(CH_3)_2OAc}$, la forme polarisée du motif conjugué est `CH₂⁺–C(X)=CH–O⁻[··]₃`. Le carbonyle propre au groupe acétoxy a également un carbone électrophile. Les deux sites qui caractérisent l'énal sont ceux d'une addition 1,2 ou d'une addition conjuguée 1,4.

### Q2.2.2

> [!INDICATION]
> Comparer [A′] et [A″] avec le dessin du sujet. Relever le carbone du cycle devenu tétraédrique, le groupe OH devenu carbonyle et la chaîne apportée par [B].

> [!INDICATION]
> Appliquer les mêmes modifications à [A]. Conserver la nature de ses substituants aux positions que la transformation ne touche pas.

#### Solution

On numérote le cycle comme à la Q2.1.11, en choisissant C3 pour le carbone prénylé encadré par l'OH en C2 et l'OH en C4 qui correspond à OMe dans [A′]. C6 est alors le carbone situé en para de C3. Dans [A″], l'OH en C6 est devenu un carbonyle, tandis que le carbone C3 a fixé une chaîne dérivée de [B] en conservant son substituant initial.

**[I] est la cyclohexadiénone suivante.** Les liaisons du cycle sont C1=C2 et C4=C5, avec C6=O. C1 porte le benzoyle, C2 et C4 portent OH, C5 porte un prényle et C3 porte à la fois un prényle et le fragment **$\mathrm{-CH_2-C(CHO)=C(CH_3)_2}$**. Le groupe acétoxy de [B] est parti et l'aldéhyde est conservé.

> [!METHODE]
> L'expérience avec [A′] isole un produit de connectivité utile pour remonter à [I]. Localiser tous les changements sur [A″] avant de rétablir les substituants de [A]. Le remplacement de OMe par OH à la position correspondante redonne un site qui pourra former un énolate.

### Q2.2.3

> [!INDICATION]
> Former le phénolate donnant un site nucléophile au carbone identifié en Q2.2.2. Mettre ce site en regard des deux sites électrophiles de l'énal.

> [!INDICATION]
> Identifier, dans l'énolate issu de l'addition conjuguée, le carbone qui pourra former la nouvelle double liaison et la liaison dont le doublet doit accompagner le groupe partant.

#### Solution

Un doublet de l'ion hexaméthyldisilamidure `[(Me₃Si)₂N⁻[··]₂]` prend le proton de l'OH en C6 de [A]. Le doublet O–H revient sur `O⁻[··]₃` et l'amine `[(Me₃Si)₂NH[··]₁]` est formée. Le phénolate est conjugué. Les formes utiles pour suivre l'attaque sont les suivantes, en suivant le cycle à partir de C6.

| Localisation de la charge | Forme de Lewis |
|---|---|
| O en C6 | `C6(–O⁻[··]₃)=C1–C2=C3–C4=C5–` |
| C1 | `C6(=O[··]₂)–C1⁻[··]₁–C2=C3–C4=C5–` |
| C3 | `C6(=O[··]₂)–C1=C2–C3⁻[··]₁–C4=C5–` |
| C5 | `C6(=O[··]₂)–C1=C2–C3=C4–C5⁻[··]₁–` |

Dans [B], on note $C_\beta$ le $\mathrm{CH_2}$ terminal, $C_\alpha$ le carbone voisin de CHO et $C_\gamma$ le carbone qui porte les deux méthyles et le groupe acétoxy. Le doublet de C3 attaque $C_\beta$. Les électrons π de l'énal sont déplacés vers l'oxygène de CHO. Il se forme l'énolate dont les deux formes sont présentées ci-dessous, `OAc` représentant `O[··]₂–C(=O[··]₂)–Me`.

```text
C3–CH₂–Cα[Cγ(Me)₂OAc]=CH–O⁻[··]₃  ↔  C3–CH₂–Cα⁻[··]₁[Cγ(Me)₂OAc]–CH=O[··]₂
```

Le doublet porté par $C_\alpha$ forme la liaison π $C_\alpha=C_\gamma$ et la liaison $C_\gamma$–O se rompt au profit de l'oxygène. L'ion acétate part. Ses deux formes limites sont `Me–C(=O[··]₂)–O⁻[··]₃` et `Me–C(–O⁻[··]₃)=O[··]₂`. Cet enchaînement **addition conjuguée puis élimination de l'acétate** conduit à [I].

> [!PIEGE]
> L'addition directe au groupe CHO produirait un alcool après protonation et relierait les deux partenaires par le mauvais carbone. Le produit témoin [A″] garde le groupe CHO et révèle l'addition en bout du système conjugué.

### Q2.2.4

> [!INDICATION]
> Dans [I], entourer d'abord le motif de l'énal qui subsiste. Rechercher ensuite les carbones où l'on peut placer un doublet en déprotonant une fonction énol du cycle.

#### Solution

La chaîne greffée est elle aussi un énal. Ses deux sites électrophiles conjugués sont **le carbone du groupe CHO et le carbone distal $\mathrm{C(CH_3)_2}$** de la double liaison. Les carbones des deux autres groupes carbonyle, celui de la diénone et celui du benzoyle, sont électrophiles. Les oxygènes sont donneurs de doublet. Après déprotonation des OH énoliques, les énolates ont notamment des formes **nucléophiles en C5 à partir de l'OH en C4 et en C1 à partir de l'OH en C2**.

### Q2.2.5

> [!INDICATION]
> Comparer [I] et [3] en suivant les deux carbones porteurs de prényle. Identifier celui qui forme la deuxième liaison au fragment de [B] et repérer la fonction conservée sur ce fragment.

> [!INDICATION]
> Déprotoner l'OH voisin du nouveau point d'attache dans le cycle, puis compter les atomes de la boucle que ferme l'addition intramoléculaire à la double liaison de l'énal.

#### Solution

La base arrache le proton de l'OH énolique en C4. Le doublet O–H est transféré à l'oxygène. L'énolate ainsi formé présente les deux formes suivantes.

```text
C4(–O⁻[··]₃)=C5  ↔  C4(=O[··]₂)–C5⁻[··]₁
```

Le doublet de C5 attaque le carbone distal $C_\gamma$ de l'énal porté par C3. Les électrons de la liaison π $C_\gamma=C_\alpha$ forment la liaison π entre $C_\alpha$ et le carbone du CHO. Le doublet π de CHO bascule sur l'oxygène.

Si `R` et `R′` désignent les deux branches du nouveau cycle partant de $C_\alpha$, les formes du nouvel énolate sont `R–Cα(R′)=CH–O⁻[··]₃` et `R–Cα⁻[··]₁(R′)–CH=O[··]₂`. La protonation en $C_\alpha$ au traitement acide restitue CHO et installe le H du nouveau stéréocentre.

L'attaque **de Michael intramoléculaire** ferme le cycle `C3–Cβ–Cα–Cγ–C5–C4`. C3 et C5 deviennent les têtes de pont du bicyclo[3.3.1]nonane, et C4 le carbonyle du pont à un seul atome. Le dessin de [3] montre le groupe CHO orienté vers l'extérieur du bicyclique. En milieu achiral, les deux énantiomères de configuration relative représentée sont accessibles de manière équiprobable.

> [!METHODE]
> Une cyclisation de Michael rétablit le carbonyle de l'accepteur après protonation de son énolate. Dans le dessin de [3], le carbone porteur des deux méthyles est intégré au cycle et le CHO demeure un substituant. Le suivi de ces deux indices fixe le sens de l'addition.

### Q2.2.6

> [!INDICATION]
> Insérer le magnésium dans la liaison carbone–brome du bromure de vinyle en conservant la double liaison.

#### Solution

$$
\boxed{\mathrm{CH_2{=}CH{-}Br}+\mathrm{Mg}\longrightarrow\mathrm{CH_2{=}CH{-}MgBr}}
$$

L'organomagnésien mixte obtenu est le **bromure de vinylmagnésium**.

### Q2.2.7

> [!INDICATION]
> Déterminer à quel atome la polarisation de la liaison C–Mg confère un caractère basique. Écrire la réaction avec l'eau en suivant le transfert de proton.

#### Solution

Le carbone lié à Mg est basique en raison de la polarisation $\mathrm{C^{\delta-}{-}Mg^{\delta+}}$. L'eau lui cède un proton. Le carbone perd sa liaison à Mg et forme une liaison C–H. **L'organomagnésien est consommé** et, pour le dérivé vinylique, on forme de l'éthène.

$$
\mathrm{CH_2{=}CH{-}MgBr}+\mathrm{H_2O}\longrightarrow\mathrm{CH_2{=}CH_2}+\mathrm{Mg(OH)Br}
$$

### Q2.2.8

> [!INDICATION]
> Recenser les sources d'eau possibles dans le matériel, dans les réactifs et au contact de l'air.

#### Solution

On utilise de la **verrerie séchée**, du **THF anhydre** et des réactifs secs. On laisse refroidir la verrerie sous gaz inerte sec et on maintient cette atmosphère pendant la réaction, avec de l’argon ou du diazote. Une garde desséchante peut protéger une communication avec l'extérieur de l'humidité. L'eau est introduite au moment de l'hydrolyse de fin de réaction.

### Q2.2.9

> [!INDICATION]
> Examiner la polarisation des liaisons C=O du dioxyde de carbone. Anticiper le produit en ajoutant ce réactif à un organomagnésien puis en acidifiant.

#### Solution

Le carbone du $\mathrm{CO_2}$ est électrophile. L'addition du groupe vinyle y crée une liaison carbone–carbone et **consomme l'organomagnésien**. Le carboxylate magnésien formé donnerait de l'acide acrylique après hydrolyse acide.

$$
\mathrm{CH_2{=}CH{-}MgBr}+\mathrm{CO_2}\longrightarrow\mathrm{CH_2{=}CH{-}CO_2MgBr}
$$

### Q2.2.10

> [!INDICATION]
> Rappeler l'origine de l'alcool [5] et localiser sur la DMAP le doublet analogue à celui d'une pyridine. Faire réagir ce doublet sur l'un des carbonyles de l'anhydride.

> [!INDICATION]
> À partir du dérivé acylé de la DMAP, chercher comment transférer le groupe Ac à l'alcool et comment libérer la DMAP.

#### Solution

On représente [5] par `R–CH(O[··]₂–H)–CH=CH₂`, où R est le reste de la molécule. Les deux azotes de la DMAP neutre portent chacun un doublet. On suit le doublet de l'azote pyridinique, situé dans le cycle. Son doublet attaque un carbone carbonylé de l'anhydride acétique `Me–C(=O[··]₂)–O[··]₂–C(=O[··]₂)–Me`. Le doublet π se déplace sur O, ce qui donne un intermédiaire tétraédrique `Me–C(O⁻[··]₃)(O[··]₂–Ac)–N⁺Py` (`N⁺Py` représente l'azote pyridinique, qui a engagé son doublet).

L'oxygène chargé reforme le carbonyle et expulse l'acétate `Me–C(=O[··]₂)–O⁻[··]₃`, en mésomérie avec `Me–C(–O⁻[··]₃)=O[··]₂`. L'espèce acylante est alors l'**acétylpyridinium** `Me–C(=O[··]₂)–N⁺Py`.

L'oxygène de [5] attaque par un doublet le carbonyle de l'acétylpyridinium, dont le doublet π passe sur l'oxygène. L'intermédiaire tétraédrique porte `O⁻[··]₃` sur le carbone acyle et `O⁺[··]₁–H` sur l'oxygène issu de l'alcool. La diisopropyléthylamine capte ce proton par son doublet. Le premier oxygène reforme le carbonyle, et le doublet de la liaison carbone–azote revient à l'azote pyridinique. On libère **l'acétate [6]** `R–CH(O[··]₂–C(=O[··]₂)–Me)–CH=CH₂` et on régénère la DMAP. La DMAP est le **catalyseur nucléophile d'acylation**, tandis que la diisopropyléthylamine joue le rôle de base.

> [!METHODE]
> Le critère pour identifier le catalyseur est de le suivre sur tout le mécanisme. Il donne une liaison à l'acétyle au début et récupère son doublet quand cette liaison se rompt. La base encombrée récupère un proton et reste sous forme ammonium.

### Q2.2.11

> [!INDICATION]
> Dans la formule de [6], remplacer le groupe partant acétate par H pour lire la transformation organique. Équilibrer ensuite séparément les atomes et les charges de chaque demi-équation.

#### Solution

Le formiate est oxydé en dioxyde de carbone.

$$
\mathrm{HCO_2^-}\longrightarrow\mathrm{CO_2}+\mathrm{H^+}+2\,\mathrm{e^-}
$$

Dans le couple [6]/[7], la réduction correspond au remplacement de OAc par H.

$$
\mathrm{[6]}+\mathrm{H^+}+2\,\mathrm{e^-}\longrightarrow\mathrm{[7]}+\mathrm{CH_3CO_2^-}
$$

La somme des demi-équations consomme un formiate par mole de [6]. Les ions ammonium sont spectateurs.

### Q2.2.12

> [!INDICATION]
> Représenter le dipôle du DMSO. Quel pôle s'oriente vers chaque ion ? Chercher si le solvant peut entourer le chlorure par des liaisons hydrogène fortes.

#### Solution

Le DMSO est très polaire. Sa liaison soufre–oxygène est polarisée avec le pôle négatif du côté de l’oxygène et le pôle positif du côté du soufre. **$\mathrm{Li^+}$ est fortement solvaté** par interaction ion–dipôle et par coordination de plusieurs oxygènes du DMSO. Le chlorure interagit avec le pôle positif du dipôle. Sa solvatation est plus faible, le DMSO étant aprotique et dépourvu de groupe fortement donneur de liaison hydrogène. La permittivité élevée réduit l'attraction entre ions et la solubilité fournie est compatible avec une bonne dissolution du sel.

### Q2.2.13

> [!INDICATION]
> Relier la disponibilité de chaque ion à l'intensité de sa solvatation. Pour lequel le solvant occupe-t-il des sites de coordination ?

#### Solution

L'entourage d'oxygènes du solvant **atténue le caractère électrophile de $\mathrm{Li^+}$**. $\mathrm{Cl^-}$, plus faiblement solvaté, reste accessible au substrat. **Sa nucléophilie est élevée** par rapport à celle qu'il aurait dans un solvant protique qui le solvate fortement par liaison hydrogène.

### Q2.2.14

> [!INDICATION]
> Repérer laquelle des deux liaisons de l'oxygène du méthoxy mène à un carbone qui permet une substitution bimoléculaire.

> [!INDICATION]
> Après cette substitution, déplacer le doublet de l'oxygène chargé jusqu'au second oxygène du système conjugué. Comparer les sites de protonation avec la position de OH dans le produit dessiné.

#### Solution

On isole dans [8] le fragment `R–C(O[··]₂–Me)=C(–C(=O[··]₂)Ph)–C(=O[··]₂)–R′`. Un doublet de `Cl⁻[··]₄` attaque le méthyle par l'arrière tandis que le doublet de la liaison O–Me revient sur l'oxygène. La **$S_\mathrm{N}2$** donne `Me–Cl[··]₃` et un énolate. Sa charge se délocalise comme indiqué ci-dessous.

```text
R–C(O⁻[··]₃)=C(–C(=O[··]₂)Ph)–C(=O[··]₂)–R′
↔ R–C(=O[··]₂)–C⁻[··]₁(–C(=O[··]₂)Ph)–C(=O[··]₂)–R′
↔ R–C(=O[··]₂)–C(–C(=O[··]₂)Ph)=C(O⁻[··]₃)–R′
↔ R–C(=O[··]₂)–C(=C(O⁻[··]₃)Ph)–C(=O[··]₂)–R′
```

Lors du traitement aqueux, la protonation de l'oxygène de la troisième forme conduit à l'énol représenté pour la **(±)-clusianone**. Les formes cétoniques et énoliques peuvent s'interconvertir par tautomérie.

> [!PIEGE]
> Le départ du groupe méthyle ne supprime pas l'oxygène de l'éther d'énol. Cet oxygène reste sur le substrat. La délocalisation explique pourquoi la position de OH dans l'énol dessiné diffère de celle de OMe dans [8].

## 2.3 — Synthèse de la (−)-hyperibone K

### Q2.3.1

> [!INDICATION]
> Comparer les deux voies menant à des produits images l'un de l'autre. Une symétrie permet-elle d'échanger leurs états de transition en conservant la même base ?

#### Solution

En milieu achiral, les états de transition des deux voies énantiomères sont images dans un miroir. Ils ont la même énergie et les deux voies ont la même vitesse. Une base chirale donnée reste configurée de la même façon dans les deux voies. Les deux états de transition qui l'impliquent sont alors diastéréoisomères et leurs barrières peuvent différer.

```text
Base achirale                     Base chirale
                                  voie minoritaire   voie majoritaire
Énergie                          Énergie          Énergie
  ^            ‡                   ^        ‡         ^
  |           / \                  |       / \        |        ‡
  |          /   \                 |      /   \       |       / \
  |  _____ _/     \__              |  ___/     \__    |  ___ /   \__
  |  départ          deux          |  départ      P'  |  départ      P
  |                  produits      |                  |
  +--------------------->          +------------->    +------------->
   coordonnée réactionnelle            coordonnée         coordonnée
                                      réactionnelle      réactionnelle
```

Les profils sont qualitatifs. Pour la base achirale, les deux profils se superposent. Pour la base chirale, la voie vers le produit majoritaire P franchit la barrière la plus basse. Sous contrôle cinétique, la différence pertinente est celle des enthalpies libres d'activation. **La base achirale donne le racémique. Avec la base chirale, un excès énantiomérique de 90 % correspond à 95 % de l'énantiomère majoritaire et 5 % du minoritaire.**

> [!METHODE]
> L'excès énantiomérique est la différence des fractions des deux énantiomères. Leur somme vaut 1. Ces deux relations donnent la composition, tandis que le rendement de 71 % concerne la quantité totale isolée.

> [!PIEGE]
> Sous contrôle cinétique, comparer les hauteurs des maxima mesurées depuis les réactifs. Un même niveau final pour les deux énantiomères libres est compatible avec une forte différence des vitesses de formation.

### Q2.3.2

> [!INDICATION]
> Repérer dans les deux produits le carbone issu de l'ancien groupe aldéhyde, puis le carbone voisin qui le porte. Déterminer à quel endroit apparaît la liaison supplémentaire dans [9].

#### Solution

Le carbone issu de la position $\alpha$ de l'aldéhyde porte le groupe formyle après la fermeture de type Michael. **Dans la voie vers [9], sa configuration est inversée par rapport à celle du carbone correspondant de [3], pour une même configuration relative des têtes de pont.** Le groupe formyle est orienté vers le carbone du noyau portant le benzoyle. Notons X le carbone du formyle et Z le carbone portant le benzoyle. L’énolate possède une forme à charge délocalisée sur l’oxygène d’un carbonyle voisin et une forme `Z⁻[··]₁` qui porte le doublet nucléophile sur le carbone. Ce doublet forme la liaison Z–X, pendant que le doublet π de `X=O[··]₂` passe sur l’oxygène. La protonation de `X–O⁻[··]₃` donne le groupe $\mathrm{CH(OH)}$ de [9].

> [!METHODE]
> Suivre les atomes à travers chaque étape. L'oxygène de l'aldéhyde se retrouve sur l'alcool et le carbone de l'aldéhyde acquiert une liaison carbone–carbone. La position de cette nouvelle liaison permet de déduire l'orientation nécessaire du formyle avant l'addition.

### Q2.3.3

> [!INDICATION]
> Chercher le proton acide porté par un hétéroatome dans [9]. Reconnaître ensuite le motif qui pourrait subir la réaction inverse d'une aldolisation.

#### Solution

Notons X le carbone de [9] qui porte l'alcool, Y le carbone voisin issu de la position $\alpha$ de l'aldéhyde et Z le carbone du noyau qui porte le benzoyle. Dans [9], X est lié à Y et Z. Le diisopropylamidure de lithium déprotone le groupe OH de [9]. La lettre R représente le squelette de [9] lié à l'oxygène.

$$
\mathrm{ROH}+\mathrm{Li^+}\bigl[\mathrm{N(iPr)_2}\bigr]^-\longrightarrow\mathrm{Li^+}\bigl[\mathrm{RO}\bigr]^-+\mathrm{HN(iPr)_2}
$$

**[9′] est l'alcoolate de lithium de [9]**. La liaison X–Z est conservée et le carbone X porte le groupe $\mathrm{O^-}$. Le doublet de l'oxygène peut reformer le carbonyle en X, avec rupture de la liaison X–Z et transfert de son doublet vers Z. **[9″] porte donc le groupe aldéhyde Y–CHO et l'énolate de lithium centré sur Z.** Une forme mésomère place la charge sur Z et une autre la place sur l'oxygène d'une cétone adjacente à Z. Le reste du squelette bicyclique est conservé.

> [!METHODE]
> Une rétroaldolisation coupe la liaison entre le carbone qui porte l'alcoolate et le carbone en position $\alpha$ d'un carbonyle. L'ancien alcoolate devient un carbonyle et la rupture de la liaison forme l'énolate.

### Q2.3.4

> [!INDICATION]
> Des deux espèces de l'équilibre, chercher celle qui présente un aldéhyde. Repérer dans l'organomagnésien quel carbone porte la liaison polarisée vers le magnésium.

#### Solution

**[9″] réagit par son groupe aldéhyde.** Le doublet de la liaison C–Mg de $\mathrm{(CH_3)_2C{=}CHMgBr}$ forme une liaison entre le carbone vinylique et X, le carbone de l’aldéhyde. Le doublet π de `X=O[··]₂` passe sur l’oxygène. L’alcoolate de magnésium obtenu porte `X–O⁻[··]₃` et la chaîne $\mathrm{-CH=C(CH_3)_2}$ sur X. Au traitement aqueux, le doublet de l’oxygène fixe un proton et donne `X–O[··]₂–H`. La protonation de l’énolate en Z restaure la forme cétonique. On obtient [10], avec le substituant suivant porté par Y.

$$
\mathrm{Y{-}CH(OH){-}CH{=}C(CH_3)_2}
$$

La liaison X–Z reste ouverte. La liaison ondulée du groupe OH dans le sujet laisse la configuration de X indéterminée.

> [!PIEGE]
> Un organomagnésien vinylique forme la liaison par le carbone lié à Mg. Sa double liaison est conservée dans le substituant introduit.

### Q2.3.5

> [!INDICATION]
> Inclure les carbones dont le dessin laisse la configuration ouverte. Pour départager les branches numérotées, dresser la liste décroissante des numéros atomiques à chaque rang, en dupliquant les atomes engagés dans des liaisons multiples.

> [!INDICATION]
> Pour comparer les deux chemins qui partent d'une tête de pont vers des carbonyles, poursuivre la comparaison jusqu'aux carbones situés de l'autre côté de ces carbonyles. Appliquer le même principe aux deux chemins qui partent de deux groupes $\mathrm{CH_2}$.

#### Solution

**[10] possède cinq centres stéréogènes dans la forme cétonique dessinée.** Ce sont les deux têtes de pont étoilées, Y, le carbone X de l'alcool secondaire et le carbone Z lié au benzoyle. Z porte un hydrogène et ses deux chemins dans le cycle passent par des têtes de pont différentes. Les deux méthyles du carbone 1 sont identiques. La liaison ondulée à X indique que sa configuration n'est pas précisée sur le schéma.

À gauche, les atomes 3 et 4 sont des carbones de carbonyle, associés chacun à la liste $(\mathrm{O,O,C})$. Le carbone voisin de 3 est l'autre tête de pont, avec trois carbones, alors que celui de 4 est Z, avec deux carbones et un hydrogène. Le carbone 1 correspond à $(\mathrm{C,C,C})$ et le carbone 2 à $(\mathrm{C,H,H})$. En classant les atomes du plus prioritaire au moins prioritaire, on obtient

$$
\text{Priorités}=(3,4,1,2)
$$

À droite, les carbonyles 3 et 6 ont le même premier rang. Au rang suivant, 3 mène à la tête de pont gauche et 6 mène à Z. Le départ par 3 est donc prioritaire. Les carbones 5 et 7 sont deux groupes $\mathrm{CH_2}$. L'étape suivante donne $(\mathrm{C,C,H})$ dans les deux cas. La voie par 5 rencontre ensuite le carbone de l’alcool, dont les voisins comprennent un oxygène. La voie par 7 se poursuit dans la chaîne alcénique, où aucun oxygène n'intervient. Le classement du plus prioritaire au moins prioritaire donne

$$
\text{Priorités}=(3,6,5,7)
$$

Pour lire la perspective, notons U et V les têtes de pont gauche et droite. Les ponts partant de U dans l’ordre des trois premières priorités se dirigent vers V, Z et Y. Ceux partant de V se dirigent dans l’ordre vers U, Z et Y. Dans cette disposition tétraédrique, U est à gauche, V en bas, Z à droite et Y en haut. L’arête V–Y passe au premier plan, devant U–Z, comme le montre l’interruption du trait derrière le lien par 5. Les groupes prényle partent vers l’extérieur du squelette. Une fois le prényle placé à l’arrière pour chaque lecture, les priorités décrivent un sens antihoraire à gauche et horaire à droite. **Le carbone étoilé gauche est $S$ et le carbone étoilé droit est $R$.**

> [!METHODE]
> Une liaison multiple se traite comme une liaison vers un ou plusieurs atomes dupliqués. À un rang donné, comparer des listes triées dans l'ordre décroissant des numéros atomiques. La première différence suffit et se trouve parfois à plusieurs liaisons du carbone étudié.

### Q2.3.6

> [!INDICATION]
> Identifier la liaison rendue facile à rompre par la coordination de l'acide de Lewis. Faire ensuite circuler les électrons de la double liaison voisine.

#### Solution

L'oxygène du groupe OH coordonne le scandium, ce qui facilite la rupture hétérolytique de la liaison C–O. **[10′] porte un carbocation allylique sur la chaîne issue de l'alcool.** Le squelette est conservé et la charge est délocalisée entre X et le carbone lié aux deux méthyles. Les formes mésomères s'écrivent ainsi, Y désignant le point d'ancrage au squelette.

$$
\mathrm{Y{-}CH^{+}{-}CH{=}C(CH_3)_2}\longleftrightarrow\mathrm{Y{-}CH{=}CH{-}C^{+}(CH_3)_2}
$$

La conjugaison allylique stabilise le cation. Dans la seconde forme, le carbone cationique est tertiaire et ses groupes alkyle le stabilisent par effet donneur, notamment par hyperconjugaison.

> [!METHODE]
> Pour écrire la seconde forme d'un cation allylique, déplacer le doublet de la liaison $\pi$ vers la liaison voisine du centre chargé. La nouvelle lacune électronique se trouve à l'autre extrémité du système allylique.

### Q2.3.7

> [!INDICATION]
> Repérer la nouvelle liaison dans le produit final. Chercher comment le carbone du motif polycarbonylé peut devenir nucléophile par tautomérie.

#### Solution

Le carbone Z qui se lie au centre cationique X doit être **nucléophile**. Z porte un hydrogène et jouxte plusieurs carbonyles. Un isomère réactif de [10′] est son **tautomère énolique**, obtenu par transfert de l'hydrogène de Z sur l'oxygène d'un carbonyle voisin. Par exemple, avec le carbonyle 4 du dessin numéroté, l'énol contient le motif suivant.

$$
\mathrm{C_4(OH){=}Z}
$$

Le reste du squelette et le carbocation allylique sont conservés. Le doublet de cette liaison $\pi$ forme la liaison Z–X. Un doublet de l’oxygène reforme le carbonyle 4 sous forme protonée. La déprotonation fournit le motif cétonique du produit après hydrolyse.

> [!PIEGE]
> Le transfert du proton de Z vers l'oxygène change la position d'un noyau atomique. Il s'agit d'une tautomérie. Les deux formes du carbocation allylique de Q2.3.6 relèvent de la mésomérie et représentent la même espèce.

### Q2.3.8

> [!INDICATION]
> Examiner l'hybridation d'un carbone cationique allylique. Comparer les deux faces de l'orbitale lacunaire en tenant compte des centres stéréogènes conservés et de la liaison qui ferme le cycle.

#### Solution

Le carbone X cationique est **trigonal plan, de type $sp^2$**. Son orbitale $p$ se conjugue avec la liaison $\pi$ de la chaîne allylique. Les deux faces de ce système sont diastéréotopiques en raison des centres stéréogènes du squelette. Lors de la réaction intramoléculaire, le carbone Z est fixé au squelette bicyclique et le rapprochement de Z et de X privilégie la trajectoire accessible qui impose le moins de gêne et de contrainte au nouveau cycle ponté. La fermeture sélectionne donc une configuration à X. Dans la perspective du produit dessiné, le groupe alcényle est dirigé vers l'avant et l'hydrogène vers l'arrière.

> [!METHODE]
> Un centre trigonal perd la configuration qu'avait le carbone tétraédrique de départ. Le reste d'une molécule chirale peut toutefois différencier les deux faces de ce centre et imposer une nouvelle configuration lors de la formation de la liaison.

## Bilan

- **Dosages, Q1.1.1 à Q1.1.11.** Écrire les réactions et leurs bilans avant de calculer le volume ou la concentration. Dans un dosage en retour, toute consommation parasite du titrant se répercute avec un signe moins sur la quantité cherchée. Pour un dosage d’eau, tenir compte de l’humidité du réactif et des ajouts.
- **Infrarouge, Q1.1.12 à Q1.1.15.** La position, la largeur et l’intensité d’une bande apportent des informations différentes. Une même forme à des intensités croissantes indique ici une augmentation de concentration à environnement moléculaire comparable. Une large enveloppe décalée signale la diversité des liaisons hydrogène.
- **Dissolution et solutions régulières, Q1.1.16 à Q1.3.23.** Près de l’origine d’un graphe de fraction molaire contre pression, lire l’inverse de la pente pour obtenir la constante de Henry. Pour construire le modèle régulier, compter chaque paire une fois, puis effectuer les dérivées partielles de l’enthalpie libre en gardant la quantité de l’autre constituant constante. En limite diluée, les lois du solvant et du soluté correspondent à des états de référence différents.
- **Réactivité et stéréochimie, Q2.1.1 à Q2.3.8.** Déterminer d’abord quels atomes changent de voisins. Enchaîner les étapes en suivant les doublets et les charges. Pour une fermeture de cycle, vérifier que la liaison proposée donne la taille du cycle du produit et que les groupes qui réagissent peuvent se rencontrer dans l’espace. Dans une induction asymétrique sous contrôle cinétique, la comparaison porte sur les barrières d’activation.
