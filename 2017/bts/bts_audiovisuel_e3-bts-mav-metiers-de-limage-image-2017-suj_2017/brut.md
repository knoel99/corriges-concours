# BTS Audiovisuel — e3 bts mav metiers de limage — image 2017 suj 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8ac88925a9eb82517c84babd41bbe01f4a617441#diff-01491004dab48622ba06ad7e1595dd38bbd8f7253a31197383dba4a9f88f7fac) |

## Présentation du sujet

Le journal télévisé est produit en **1080/50i**. Sur le même plateau, quatre caméras Sony HDC-2500 filment une personne éclairée et un décor qui comprend vingt écrans. Il faut conserver la continuité des images, accorder les blancs et régler l’exposition sans perdre les détails du fond.

L’épreuve U3 dure **6 h** et a pour coefficient 4. La première partie traite des écrans, des objectifs, de l’éclairage et des réglages des caméras. La deuxième vérifie les choix par la colorimétrie, la photométrie, l’électricité, l’optique et le codage DMX. Chaque partie dispose de 3 h et reprend sa propre numérotation.

## Première partie — Technologie des équipements et supports

## 1. Optimisation de l’affichage sur mur d’écran

### Q1.1
#### Solution
L’annexe 1a donne une surface active de 1 209,6 mm sur 680,4 mm pour 1 920 colonnes et 1 080 lignes. Sur un côté de longueur utile $a$ portant $n$ pixels, la résolution vaut $r=n/a$.

$$r_H=\frac{1\,920}{1\,209{,}6}\ \mathrm{px/mm}$$

$$r_V=\frac{1\,080}{680{,}4}\ \mathrm{px/mm}$$

Les deux quotients donnent **1,587 pixel par millimètre**, soit un pas de **0,630 mm**.

### Q1.2
#### Solution
La ligne « Bezel Width » de l’annexe 1a indique **2,25 mm à gauche et en haut**, **1,25 mm à droite et en bas**.

### Q1.3
#### Solution
L’espace entre deux images actives vaut $e=b_{\mathrm{droit}}+b_{\mathrm{gauche}}$, soit 3,50 mm. On retrouve le même espace en superposant deux écrans.

$$n_{\mathrm{joint}}=e\,r$$

$$n_{\mathrm{joint}}\simeq 3{,}50\times 1{,}587$$

La coupure représente 5,56 pixels. Dans la fenêtre de l’annexe 2, sélectionner **« Bezel Correction » et régler 6 pixels pour « All Vertical » et 6 pixels pour « All horizontal »**, à chaque jonction.

## 2. Intégration du mur d’image dans le dispositif de captation

## 2.1. Filmage d’écrans en multi-caméra

### Q2.1.1
#### Solution
Quand la caméra s’écarte de la normale à un LCD, la transmission des cellules dépend de la direction d’observation. **La luminance, le niveau des noirs et le contraste apparent peuvent varier**, avec une dérive de teinte ou de saturation. Ces écarts se voient au raccord entre caméras.

### Q2.1.2
#### Solution
La dalle IPS a un angle de vision annoncé de 178° horizontalement et verticalement (annexe 1a). L’écart maximal à la normale correspondant à cette spécification vaut

$$\theta_{\mathrm{limite}}=\frac{178^\circ}{2}$$

**Les 50° prévus sont à l’intérieur des 89° de part et d’autre de l’axe.** La dalle convient au regard de cette spécification. La constance exacte du rendu à 50° reste à vérifier sur mire.

### Q2.1.3
#### Solution
Le « Panel Surface Treatment » est un **traitement antireflet diffusant, « Anti-glare treatment (Haze 44%) »** (annexe 1a). Il étale l’image spéculaire des sources.

### Q2.1.4
#### Solution
**Il vaut mieux éviter de monter des polarisants sur les objectifs.** La lumière utile émerge déjà polarisée du LCD. Selon l’orientation du filtre de prise de vue, l’image peut s’assombrir jusqu’à l’extinction. Les écrans au format portrait et paysage risquent en outre de réagir différemment. On privilégie le placement et la découpe des faisceaux.

## 2.2. Paramétrages colorimétriques des écrans

### Q2.2.1
#### Solution
Dans le menu « Picture » de l’annexe 1b, le paramètre **« Colour Temperature »** règle le point blanc de l’écran.

### Q2.2.2
#### Solution
**Oui.** La liste de préréglages va de 3 200 K à 10 700 K et comporte précisément **3 200 K**, température de couleur nominale des lampes tungstène-halogène de studio. On choisit ce préréglage pour accorder les écrans à l’éclairage et à la balance des caméras.

### Q2.2.3
#### Solution
Deux stratégies sont possibles avec un écran bloqué sur D65 et des sources à 3 200 K.

| Intervention | Effet recherché | Contraintes pour le JT |
|---|---|---|
| Filtrer les écrans en orangé (CTO adapté) ou corriger les signaux RVB dans les serveurs | Ramener le blanc du mur vers 3 200 K en atténuant surtout le bleu | Moins de luminance disponible. Des gélatines sur vingt dalles exigent une pose uniforme et peuvent ajouter des reflets. La correction vidéo réduit la marge de signal et doit rester propre aux sorties du décor. |
| Filtrer le tungstène en bleu (CTB adapté à la conversion vers D65) | Élever la température de couleur de la lumière reçue par le décor et le visage | Perte de flux, compensation en puissance ou en nombre de sources, échauffement et entretien des filtres. Les autres sources doivent suivre ce réglage. |

**La balance des caméras doit viser le blanc commun.** Une seule balance globale laisse un écart si les deux blancs restent différents.

## 2.3. Prise en compte des écrans de diffusion dans le dimensionnement de l’éclairage du plateau

### Q2.3.1
#### Solution
L’annexe 1a indique, à la ligne « Brightness », une **luminance typique du blanc de $700\ \mathrm{cd/m^2}$**. C’est la grandeur à considérer pour exposer la lumière émise par la dalle.

### Q2.3.2
#### Solution
L’annexe 4a donne **$f/11$ à 2 000 lx, 3 200 K et 89,9 % de réflexion en 1080/50i**. Pour 50 trames par seconde, sans obturation raccourcie, on prend $T=1/50\ \mathrm{s}$.

$$S_{\mathrm{ISO}}=\frac{245\,N^2}{E\,T}$$

$$S_{\mathrm{ISO}}=\frac{245\times11^2\times50}{2\,000}$$

La sensibilité calculée est de 741 ISO. On règle la cellule sur **environ 740 ISO** ou sur la position disponible la plus proche.

### Q2.3.3
#### Solution
À temps de pose et sensibilité fixes, la référence de l’annexe 4a donne

$$E(N)=E_{\mathrm{ref}}\left(\frac{N}{N_{\mathrm{ref}}}\right)^2$$

$$E_{\min}=2\,000\left(\frac{5{,}6}{11}\right)^2\ \mathrm{lx}$$

$$E_{\max}=2\,000\ \mathrm{lx}$$

La plage nominale va donc **d’environ 518 à 2 000 lx**, soit à peu près 500 à 2 000 lx en comptant deux diaphragmes entiers.

## 3. Choix et réglage des objectifs de prise de vue

## 3.1. Choix d’objectifs adaptés à la captation

### Q3.1.1
#### Solution
L’annexe 4a indique **trois CCD de format 2/3 de pouce**, de définition 1 920 × 1 080. Le cadrage dépend des dimensions utiles du format 16/9, soit **9,6 mm en largeur et 5,4 mm en hauteur**.

### Q3.1.2
#### Solution
Dans l’annexe 3, le bord proche du mur de cinq écrans se trouve sur la même horizontale du plan que la caméra 2. Il donne une première direction horizontale vers la droite. Pour viser l’extrémité gauche du mur de douze écrans, le décalage vers la droite vaut $7{,}6-5{,}6$, soit 2,0 m, et le décalage perpendiculaire vaut 4,6 m.

$$\alpha=\arctan\left(\frac{4{,}6}{7{,}6-5{,}6}\right)$$

$$\boxed{\alpha\simeq66{,}5^\circ}$$

C’est le **champ horizontal total** à couvrir pour le plan d’ensemble.

### Q3.1.3
#### Solution
On lit les angles horizontaux en **16/9, multiplicateur désengagé** (annexes 5 et 6).

| Zoom | Focale courte | Champ horizontal maximal | Plan d’ensemble |
|---|---:|---:|---|
| Canon HJ40×10B | 10 mm | 51,3° | Non |
| Canon HJ17ex6.2B | 6,2 mm | 75,5° | Oui |
| Fujinon HA18×5.5 | 5,5 mm | 82°10′ | Oui |
| Fujinon HA18×7.6 | 7,6 mm | 64°30′ | Non |

**Le Canon 17× et le Fujinon 18×5,5 couvrent les 66,5° demandés.**

### Q3.1.4
#### Solution
La position la plus éloignée exige la plus longue focale. À la distance $D$ de 8 m, le champ vertical $H$ de 500 mm doit donner une image de hauteur $H'$ de 5,4 mm. Pour le grandissement absolu, puis pour la focale de la lentille mince, on obtient

$$g=\frac{H'}{H}$$

$$g=\frac{5{,}4}{500}$$

$$f'_{\max}=\frac{Dg}{1+g}$$

$$f'_{\max}=\frac{8\,000\times5{,}4}{500+5{,}4}\ \mathrm{mm}$$

Il faut **environ 85,5 mm**. L’approximation de prise de vue lointaine $f'\simeq Dg$ donne **86,4 mm**.

### Q3.1.5
#### Solution
Sans multiplicateur, les plages sont 6,2–106 mm pour le Canon et 5,5–100 mm pour le Fujinon. Toutes deux permettent de passer sans interruption du plan d’ensemble au plan poitrine. Le plus faible rapport est **17×, Canon HJ17ex6.2B IRSE S/IASE S** (annexe 5), contre 18× pour le Fujinon.

### Q3.1.6
#### Solution
Le Canon ouvre à $f/1{,}8$ jusqu’à 65,8 mm puis à $f/2{,}9$ à 106 mm. Les deux extrémités de la zone de perte d’ouverture correspondent à une pupille d’entrée maximale voisine de 36,6 mm. Avec ce diamètre limite,

$$d_{\max}\simeq\frac{65{,}8}{1{,}8}\ \mathrm{mm}$$

$$N_{\min}(85\ \mathrm{mm})\simeq\frac{85\ \mathrm{mm}}{d_{\max}}$$

On trouve **$N_{\min}\simeq2{,}33$ à 85 mm**. On règle **$f/2{,}4$ au demi-diaphragme**, ou $f/2{,}8$ en crans entiers, pour garder une ouverture constante.

## 3.2. Détermination du réglage d’ouverture pour répondre à la demande artistique

### Q3.2.1
#### Solution
La caméra 1 regarde vers le mur de **cinq écrans** (annexe 3). Il est 2 m derrière la personne sur laquelle on fait le point à 5 m. La limite arrière doit donc être à 7 m au moins.

$$\frac{D_2}{D}=\frac{D+2\ \mathrm{m}}{D}$$

$$\boxed{\frac{D_2}{D}=1{,}40}$$

### Q3.2.2
#### Solution
Sur l’annexe 8, l’horizontale d’ordonnée 1,40 coupe la branche supérieure $D_2/D$ à l’abscisse **$h/D\simeq3{,}5$**.

$$h\simeq3{,}5\times5\ \mathrm{m}$$

$$\boxed{h\simeq17{,}5\ \mathrm{m}}$$

### Q3.2.3
#### Solution
À 34 mm et 17,5 m, l’intersection dans l’annexe 7 se lit **au voisinage de $f/8$**, entre les droites 8 et 9,5. Avec le cercle de confusion $c=0{,}008\ \mathrm{mm}$ indiqué sur l’abaque, le seuil théorique est

$$N_{\mathrm{seuil}}\simeq\frac{f'^2}{c\,h}$$

$$N_{\mathrm{seuil}}\simeq\frac{34^2}{0{,}008\times17\,500}$$

On trouve 8,26. **Au demi-diaphragme le plus proche de cette valeur, on retient $f/8$.** Avec $f/8$, le dernier plan net est à 6,9 m, soit 9 cm en deçà des 7 m demandés. Fermer au demi-cran suivant, $f/9{,}5$, garantirait les 7 m, mais il s’éloigne davantage de la valeur calculée, alors que la question demande le réglage « au plus juste ».

## 3.3. Choix du niveau de lumière à produire sur le plateau

### Q3.3.1
#### Solution
La cellule autorise les nombres d’ouverture de 5,6 à 11. La production retient ici $N\geq8$. Leur intersection est

$$\boxed{N\in[8\,;\,11]}$$

**On choisit $f/8$**. C’est la plus grande ouverture physique admissible selon cette consigne. Comme l’éclairement requis varie en $N^2$, elle minimise les besoins de lumière et d’énergie.

### Q3.3.2
#### Solution
Avec le réglage précédent, à 50 trames par seconde et au gain de référence,

$$E_8=E_{\mathrm{ref}}\left(\frac{8}{N_{\mathrm{ref}}}\right)^2$$

$$E_8=2\,000\left(\frac{8}{11}\right)^2\ \mathrm{lx}$$

On vise **environ 1 060 lx sur le décor et le présentateur**, soit de l’ordre de **1 000 lx** à un diaphragme de la référence.

## 4. Étude et réglage du dispositif d’éclairage

## 4.1. Technologie et utilisation des projecteurs

### Q4.1.1
#### Solution
Les annexes 9a, 9b et 11a permettent de comparer les appareils à distance de travail comparable.

| Critère | Fresnel à LED, série L | Panneau à LED S120-C |
|---|---|---|
| Optique et faisceau | Lentille circulaire à échelons, diamètre de 175 mm pour le L7. Faisceau dirigé, sensiblement rond, à bord progressif. | Surface diffusante rectangulaire de 1 290 × 300 mm. Distribution très large, enveloppante, à transitions très étalées. |
| Réglage optique | Focalisation du spot au flood, de 15° à 50° pour le L7. Les volets limitent les débordements. | Ouverture annoncée de 115°. Pas de focalisation continue indiquée. Diffusions standard, légère ou forte et intensificateur disponibles. |
| Ombres | Source apparente plus petite, ombres dessinées et pénombre relativement étroite. | Source étendue, ombres douces à large pénombre, particulièrement dans la direction de la grande dimension. |

**Le Fresnel permet un éclairage localisé. Le panneau adoucit les transitions d’ombre sur le visage.**

### Q4.1.2
#### Solution
F1 pour la caméra 1 et F2 pour la caméra 4 donnent **la direction principale et le modelé du visage**. Les panneaux apportent **un remplissage doux** qui débouche les ombres sans créer une seconde ombre dure. Le dosage des deux familles règle le contraste et facilite le raccord entre les axes.

## 4.2. Choix d’un modèle de projecteur

### Q4.2.1
#### Solution
Pour une largeur de champ $l$ à la distance $d$, la demi-ouverture du cône intercepte le rayon $l/2$.

$$\alpha=2\arctan\left(\frac{l}{2d}\right)$$

$$\alpha=2\arctan\left(\frac{1}{4}\right)$$

Il faut **environ 28° d’ouverture totale**. Un réglage à **30°** couvre les 2 m avec une petite marge.

### Q4.2.2
#### Solution
On retient les données « Middle 30° » à 3 200 K de l’annexe 9b et les puissances nominales de l’annexe 9a. À partir de la colonne 5 m,

$$E_4=E_5\left(\frac{5}{4}\right)^2$$

| Modèle à blanc variable | À 5 m | À 4 m | Puissance nominale |
|---|---:|---:|---:|
| L5-T | 448 lx | 700 lx | 115 W |
| L7-T | 768 lx | 1 200 lx | 160 W |
| L10-T | 1 840 lx | 2 875 lx | 400 W |

On choisit **le L7-T à blanc variable (L7-TT)**. Parmi les modèles qui dépassent 1 000 lx à 4 m, c’est celui dont la puissance nominale est la plus faible.

### Q4.2.3
#### Solution
Pour le S120-C à 3 200 K, avec diffusion standard, l’annexe 11a donne 488 lx à 5 m.

$$d_{\max}=d_0\sqrt{\frac{E_0}{E_{\mathrm{cible}}}}$$

$$d_{\max}=5\sqrt{\frac{488}{500}}\ \mathrm{m}$$

La distance maximale est donc **4,94 m** pour atteindre 500 lx. À 5 m, le niveau tombe à 488 lx, soit 2,4 % sous la cible.

## 4.3. Câblage et contrôle à distance des projecteurs

### Q4.3.1
#### Solution
Pour chacun des trois panneaux, prévoir **un bloc secteur compatible 230 V alternatif, sortie 48 V continu**, avec son cordon secteur et son câble de tête. L’annexe 11a donne 430 W au maximum par tête.

$$I_{\max}=\frac{P_{\max}}{U_{\mathrm{DC}}}$$

$$I_{\max}\simeq8{,}96\ \mathrm{A}$$

Il faut donc une sortie par panneau capable de fournir au moins 430 W sous 48 V. L’entrée de tête est une **XLR 3 mâle, 15 A**, broche 1 négative et broche 2 positive.

### Q4.3.2
#### Solution
Chaîner les quatre L7-TT en **DMX512 avec des câbles de données de 120 $\Omega$ et des connecteurs XLR à 5 broches**. L’annexe 9a indique les prises DMX IN et Through. Suivre l’ordre console OUT → F1 IN, puis chaque THRU vers l’IN du suivant, de F1 jusqu’à F4. Sur le dernier THRU, placer une **terminaison de 120 $\Omega$ entre les broches 2 et 3**. Attribuer des plages d’adresses distinctes.

### Q4.3.3
#### Solution
En mode 1, le canal 2 du L7-TT commande la température de 2 600 à 3 600 K sur 8 bits. La ligne 3 200 K de la colonne TT de l’annexe 10 donne **153 pour F1 et F2**. On le vérifie par interpolation.

$$v=255\,\frac{T-T_{\min}}{T_{\max}-T_{\min}}$$

$$v=255\,\frac{3\,200-2\,600}{3\,600-2\,600}$$

Le canal 3 de correction vert-magenta doit rester dans une plage neutre, par exemple au code 128 (plage 120 à 145).

### Q4.3.4
#### Solution
La température réciproque en mireds vaut $m=10^6/T$ avec $T$ en kelvins. À 3 200 K, on part de 312,5 mireds. La correction chaude ajoute 64 mireds et porte le total à 376,5 mireds.

$$T_{\mathrm{F3}}=\frac{10^6}{10^6/T_0+\Delta m}$$

$$\boxed{T_{\mathrm{F3}}\simeq2\,656\ \mathrm{K}}$$

### Q4.3.5
#### Solution
La conversion du canal 2 est linéaire en kelvins. En mode 1,

$$v_{\mathrm{F3}}=255\,\frac{T_{\mathrm{F3}}-2\,600}{3\,600-2\,600}$$

$$v_{\mathrm{F3}}\simeq14{,}29$$

Il faut envoyer **14** au canal 2 de F3.

### Q4.3.6
#### Solution
Dans l’annexe 11b, le mode 16 « GEL » code les choix par plages. Pour **chacun des panneaux P2 et P3**, on peut programmer les valeurs suivantes.

| Canal relatif | Choix | Codes admis | Exemple |
|---|---|---:|---:|
| 2 | Blanc de base à 3 200 K | 0 à 128 | **64** |
| 4 | LEE Filters | 129 à 255 | **192** |
| 5 | Catégorie 1, correction de couleur | 0 à 50 | **25** |
| 6 | LEE 203, 1/4 CTB | 8 ou 9 | **8** |

Le blanc de base est ainsi refroidi par la simulation du quart de CTB.

## 5. Réglage des caméras

### Q5.1
#### Solution
Régler la roue de correction colorée sur **CC B, 3 200 K** et la roue de densités neutres sur **ND 1, CLEAR** (annexe 4a). Le premier réglage correspond au blanc retenu pour les projecteurs et les écrans. L’éclairement calculé assure déjà l’exposition voulue à $f/8$ sans atténuation supplémentaire.

### Q5.2
#### Solution
Dans **P07 « KNEE »**, activer KNEE et placer **K POINT** au niveau où la compression doit commencer. Le contraste des hautes lumières dépend de **K SLOPE**. Réduire la pente au-dessus du coude permet de faire tenir les nuances brillantes du mur dans le signal de sortie sans toucher au diaphragme, tant que le capteur ne sature pas.

### Q5.3
#### Solution
Dans **P11 « SKIN DETAIL »**, activer **SKIN DTL**. Sélectionner la carnation avec HUE, affiner PHASE, WIDTH et SAT en contrôlant la sélection avec SKIN GATE. Diminuer LEVEL pour atténuer le détail de peau. Activer **ZOOM LINK** et ajuster **TELE et WIDE** pour appliquer l’adoucissement en plan serré et conserver tout le détail au grand-angle.

### Q5.4
#### Solution
Dans **P06 « SATURATION »**, activer la correction **LOW KEY SAT** et augmenter sa valeur au-dessus de zéro pour redonner de la couleur aux zones sombres. Le paramètre **RANGE** délimite les niveaux touchés, de LOW à HIGH.

## Deuxième partie — Physique

## 1. Étude des écrans de diffusion et de l’éclairage du plateau

## 1.1. Réglage colorimétrique des écrans

### Q1.1.1
#### Solution
**D65 est l’illuminant normalisé de la CIE représentant une lumière du jour de température de couleur proximale voisine de 6 500 K.** La lettre D renvoie à la lumière du jour (*daylight*). Le nombre 65 exprime cette température en centaines de kelvins.

### Q1.1.2
#### Solution
Les trois facteurs de luminance sont strictement positifs et leur somme vaut 1. Chaque commande étant limitée à 1, le maximum de luminance ne peut être atteint que pour

$$\boxed{(E_{R1},E_{G1},E_{B1})=(1,1,1)}$$

**Les trois primaires sont commandées à 100 %.**

### Q1.1.3
#### Solution
Pour trois commandes unitaires, le dénominateur commun de la page 14 vaut

$$D=0{,}6442+1{,}192+1{,}2033$$

$$D=3{,}0395$$

Le numérateur de $x$ vaut $0{,}4123+0{,}3576+0{,}1805$. Celui de $y$ est la somme des trois coefficients de luminance.

$$x=\frac{0{,}9504}{3{,}0395}$$

$$y=\frac{1}{3{,}0395}$$

On retrouve **$x\simeq0{,}3127$ et $y\simeq0{,}3290$**, coordonnées du blanc D65.

### Q1.1.4
#### Solution
Sur le document-réponse 1, on reporte les abscisses $x$ horizontalement vers la droite et les ordonnées $y$ verticalement vers le haut.

| Point à placer | $x$ | $y$ |
|---|---:|---:|
| R | 0,640 | 0,330 |
| G | 0,300 | 0,600 |
| B | 0,150 | 0,060 |
| D65 | 0,3127 | 0,3290 |
| M | 0,425 | 0,400 |

On relie R, G et B. **Les deux blancs sont intérieurs au triangle. M est à droite et au-dessus de D65.**

Le croquis situe les cinq points sur la partie utile du diagramme. Le tableau donne les coordonnées à reporter avec précision.

```text
      y
      │
0,6   │                       ● G
      │                      ·  ··
      │                      ·    ···
      │                     ·        ··
0,5   │                     ·          ···
      │                    ·              ··
      │                    ·                ···
      │                   ·                    ··
0,4   │                   ·             ● M      ···
      │                  ·                          ··
      │                  ·                            ···
      │                 ·      ● D65                   ··● R
0,3   │                ·                           ····
      │                ·                        ···
      │               ·                     ····
      │               ·                  ···
0,2   │              ·               ····
      │              ·           ····
      │             ·         ···
      │             ·     ····
0,1   │            ·  ····
      │            ···
      │           ● B
      │
0,0   └───────┬───────┬───────┬───────┬───────┬───────┬───────┬
      0,0     0,1     0,2     0,3     0,4     0,5     0,6     0,7   x
```

### Q1.1.5
#### Solution
De D65 vers M, le mélange s’éloigne du bleu et se rapproche du côté RG. Il faut **renforcer le rouge et le vert par rapport au bleu, avec un renforcement plus marqué du rouge**. Ainsi le rapport rouge/vert augmente aussi. Comme chaque commande est bornée à 100 %, on agit par diminution : le rouge reste à son maximum, le vert et surtout le bleu baissent.

### Q1.1.6
#### Solution
Le rouge doit avoir la commande relative la plus forte. Pour conserver le maximum de luminance compatible avec la nouvelle chromaticité, **on laisse le rouge à 100 %, on baisse le vert et on baisse davantage le bleu**.

## 1.2. Calcul du niveau d’éclairement

### Q1.2.1
#### Solution
Pour le blanc D65, l’annexe 1a donne **$L_1=700\ \mathrm{cd/m^2}$**. Comme le signal normalisé vaut 1,

$$k_L=\frac{L_1}{E_{Y1}}$$

$$\boxed{k_L=700\ \mathrm{cd/m^2}}$$

### Q1.2.2
#### Solution
On applique les pondérations de luminance aux commandes corrigées.

$$E_{Y3}=0{,}2126\,E_{R3}+0{,}7152\,E_{G3}+0{,}0722\,E_{B3}$$

$$E_{Y3}=0{,}2126+0{,}7152\times0{,}51+0{,}0722\times0{,}19$$

$$\boxed{E_{Y3}=0{,}59107}$$

$$L_3=k_L\,E_{Y3}$$

$$\boxed{L_3\simeq414\ \mathrm{cd/m^2}}$$

Il reste **59,1 % de la luminance native**, soit une perte d’environ **40,9 %** en passant de D65 au blanc de studio.

### Q1.2.3
#### Solution
Pour une feuille lambertienne, la loi de Lambert s’écrit $\pi L=\rho_W E$. En imposant à la feuille la luminance du blanc corrigé,

$$E_3=\frac{\pi L_3}{\rho_W}$$

$$E_3=\frac{\pi\times700\times0{,}59107}{0{,}9}\ \mathrm{lx}$$

$$\boxed{E_3\simeq1\,444\ \mathrm{lx}}$$

## 1.3. Emplacement des projecteurs d’éclairage

### Q1.3.1
#### Solution
Sur le document-réponse 2, nommer B le bas et H le haut du miroir. Construire, au besoin sur le prolongement de la figure, le symétrique $C'$ de C à 7 m derrière le plan des écrans, à 1,60 m du sol. Tracer les segments BC et HC, orientés vers C. Prolonger les droites $C'B$ et $C'H$ au-delà de B et H vers la gauche, côté plateau, avec les flèches incidentes dirigées vers les bords.

**Hachurer devant le mur le secteur compris entre ces deux prolongements**, limité en bas par le sol si nécessaire. **P est au-dessus de la limite haute. Le projecteur n’apparaît donc pas par réflexion dans la caméra 4.**

Sur cette coupe schématique, les points figurent les hachures du champ réfléchi. Les flèches indiquent le sens de propagation de la lumière.

```text
z (m)                          Vue de côté
4,0  ─────────P──────────────────────────  gril

3,4  ────╲
     ·  · ╲─────→──╲
       ·  ·  ·  ·  ·╲────────╲
      ·  ·  ·  ·  ·  ·  ·  ·  ╲──────→─╲
2,5  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  · ╲H
       ·  ·  ·  ·  ·  ·  ·  ·  ╱────←───╱│
      ·  ·  ·  ·  ·  ╱────────╱ ·  ·  ·  │
     ·  ·  ╱──←─────╱ ·  ·  ·  ·  ·  ·  ·│
1,6  C────╱  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·│
      ╲────╲  ·  ·  ·  ·  ·  ·  ·  ·  ·  │
     ·  ·  ·╲──←─╲  ·  ·  ·  ·  ·  ·  ·  │
       ·  ·  ·  · ╲────╲  ·  ·  ·  ·  ·  │
      ·  ·  ·  ·  ·  ·  ╲────╲ ·  ·  ·  ·│
     ·  ·  ·  ·  ·  ·  ·  ·  ·╲──←─╲ ·  ·│
0,4    ·  ·  ·  ·  ·  ·  ·  ·  ·  · ╲────B
      ·  ·  ·  ·  ·  ·  ·  ·  ╱────→────╱
0,0  ────────────────────────╱────────────  sol
```

### Q1.3.2
#### Solution
Le document-réponse 2 place le haut du mur à $0{,}4+2{,}1$, soit 2,50 m du sol. P est à 4 m de haut et à $3{,}5+1{,}8$, soit 5,30 m horizontalement du mur. La caméra est à 7 m du mur, à 1,60 m de haut. Par triangles semblables, la hauteur limite au droit de P vaut

$$z_{\mathrm{lim}}=z_H+\frac{z_H-z_C}{d_C}\,d_P$$

$$z_{\mathrm{lim}}=\left(2{,}50+\frac{2{,}50-1{,}60}{7}\times5{,}30\right)\ \mathrm{m}$$

$$\boxed{z_{\mathrm{lim}}\simeq3{,}18\ \mathrm{m}}$$

**P dépasse la limite de 0,82 m.** Il est hors du champ réfléchi.

## 2. Étude de l’alimentation électrique du plateau

### Q2.1
#### Solution
Les puissances actives à retenir **par appareil** sont les suivantes.

| Équipement | Annexe | Puissance maximale retenue |
|---|---|---:|
| Écran Panasonic TH-55LFV70W | 1a, « Power Consumption » | **330 W** |
| Fresnel Arri L7-TT | 10, « Maximum » | **220 W** |
| SkyPanel SPC 120, tête S120-C | 11a, « Maximum » | **430 W** |

Pour l’écran, 168 W est une moyenne en fonctionnement et 355 VA une puissance apparente.

### Q2.2
#### Solution
En supposant tous les appareils simultanément au maximum et en reprenant les puissances fournies,

$$P_{\mathrm{totale}}=20P_{\text{écran}}+4P_{\mathrm{L7}}+3P_{\mathrm{panneau}}+P_{\text{tungstène}}+P_{\mathrm{audio}}$$

$$P_{\mathrm{totale}}=(20\times330+4\times220+3\times430+6\,000+1\,100)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{totale}}=15\,870\ \mathrm{W}}$$

### Q2.3
#### Solution
Pour un départ monophasé, la puissance apparente disponible vaut

$$S_{\text{départ}}=U I_{\max}$$

$$S_{\text{départ}}=230\ \mathrm{V}\times16\ \mathrm{A}$$

On dispose donc de **3 680 VA**, correspondant à **3 680 W à facteur de puissance unitaire**. Sous cette hypothèse de calcul, le nombre minimal de départs est

$$n_{\min}=\left\lceil\frac{P_{\mathrm{totale}}}{P_{\text{départ}}}\right\rceil$$

$$n_{\min}=\left\lceil\frac{15\,870}{3\,680}\right\rceil$$

Il faut **au moins cinq départs de 16 A**. La répartition réelle doit aussi respecter le courant de chaque départ, compte tenu des facteurs de puissance et des alimentations.

## 3. Étude de la prise de vue

### Q3.1
#### Solution
Le champ vertical $H$ sur le visage mesure 30 cm, soit 300 mm. La hauteur $H'$ de l’image est celle du capteur.

$$\lvert\gamma\rvert=\frac{H'}{H}$$

$$\lvert\gamma\rvert=\frac{5{,}4}{300}$$

$$\boxed{\lvert\gamma\rvert=0{,}018}$$

### Q3.2
#### Solution
On utilise la relation donnée page 17, avec $AC=5\,200\ \mathrm{mm}$.

$$\frac{1}{f'}=\frac{1}{AC}\left(\frac{1}{\lvert\gamma\rvert}+1\right)$$

$$f'=\frac{AC\,\lvert\gamma\rvert}{1+\lvert\gamma\rvert}$$

$$f'=\frac{5\,200\times0{,}018}{1+0{,}018}\ \mathrm{mm}$$

$$\boxed{f'\simeq91{,}9\ \mathrm{mm}}$$

### Q3.3
#### Solution
**Oui.** Le Fujinon HA18×7.6BERD couvre **7,6 à 137 mm** sans multiplicateur (annexe 6). La focale d’environ 92 mm appartient à cette plage.

### Q3.4
#### Solution
On utilise les dimensions hors tout d’un écran, cadre inclus, soit 1 213 mm de large et 684 mm de haut (annexe 1a). Les quatre colonnes et trois rangées donnent

$$H_{\mathrm{mur}}=3\times684\ \mathrm{mm}$$

$$l_{\mathrm{mur}}=4\times1\,213\ \mathrm{mm}$$

**Le mur mesure 2,052 m de haut et 4,852 m de large.**

### Q3.5
#### Solution
À la focale minimale, le mur se trouve à $L=7\,000\ \mathrm{mm}$. Pour $L$ très grand devant $f'$, la relation de la page 17 donne

$$\lvert\gamma\rvert\simeq\frac{f'}{L}$$

$$\lvert\gamma\rvert\simeq\frac{7{,}6}{7\,000}$$

On trouve **un grandissement absolu de $1{,}086\times10^{-3}$**. Il s’applique aux deux dimensions du mur.

$$H'=\lvert\gamma\rvert H_{\mathrm{mur}}$$

$$l'=\lvert\gamma\rvert l_{\mathrm{mur}}$$

L’image mesure **2,23 mm de haut et 5,27 mm de large**.

### Q3.6
#### Solution
**Oui, les douze écrans tiennent dans l’image.** La largeur de 5,27 mm est inférieure aux 9,6 mm disponibles et la hauteur de 2,23 mm aux 5,4 mm du capteur. Le mur occupe environ **55 % de la largeur et 41 % de la hauteur**.

## 4. Étude de la télécommande des projecteurs du plateau TV

### Q4.1
#### Solution
En mode 2 du L7-TT (annexe 10), la température de couleur occupe **deux canaux DMX**, le **3 pour l’octet de poids fort** et le **4 pour l’octet de poids faible**.

### Q4.2
#### Solution
En mode 2, chaque appareil utilise les canaux 1 et 2 pour l’intensité, 3 et 4 pour la température de couleur, 5 et 6 pour la correction vert-magenta. Pour quatre projecteurs commandés indépendamment,

$$n_{\mathrm{canaux}}=n_{\mathrm{projecteurs}}\times n_{\mathrm{fonctions}}\times n_{\mathrm{octets}}$$

$$n_{\mathrm{canaux}}=4\times3\times2$$

Il faut **24 canaux DMX**.

### Q4.3
#### Solution
Avec deux états indépendants pour chacun des $n$ bits, le nombre de mots est $2^n$. Pour un octet,

$$2^8=256$$

On dispose de **256 valeurs, de 0 à 255 inclus**.

### Q4.4
#### Solution
Dans le mot **1000 0000**, seul le bit de poids $2^7$ est actif. Le code décimal est donc **128**. Avec 0 lx au code 0 et 1 000 lx au code 255, la loi linéaire donne

$$E(v)=E_{\max}\frac{v}{2^8-1}$$

$$E(128)=1\,000\frac{128}{255}\ \mathrm{lx}$$

On obtient **environ 502 lx**, soit pratiquement les **500 lx** demandés.

### Q4.5
#### Solution
Avec deux octets indépendants pour la même fonction,

$$2^{16}=65\,536$$

On dispose de **65 536 valeurs, de 0 à 65 535 inclus**.

### Q4.6
#### Solution
Quand seul le bit de poids faible change d’état, le code varie d’une unité en valeur absolue. Avec les bornes 0 et 1 000 lx incluses, le quantum vaut

$$q(n)=\frac{E_{\max}-E_{\min}}{2^n-1}$$

$$q_1=\frac{1\,000}{255}\ \mathrm{lx}$$

$$\boxed{q_1\simeq3{,}92\ \mathrm{lx}}$$

$$q_2=\frac{1\,000}{65\,535}\ \mathrm{lx}$$

$$\boxed{q_2\simeq0{,}0153\ \mathrm{lx}}$$

### Q4.7
#### Solution
Au niveau de 500 lx, le seuil de discrimination donné est

$$\Delta E_{\mathrm{seuil}}=0{,}05\,E$$

$$\Delta E_{\mathrm{seuil}}=25\ \mathrm{lx}$$

Le pas de 3,92 lx en 8 bits est déjà inférieur à 25 lx. **Le passage à 16 bits n’apporte pas de gain perceptible pour un pas de réglage autour de 500 lx selon le critère fourni.**

## Bilan

**Le mur et les caméras.** La compensation vaut 6 pixels par joint. Les écrans et les sources sont accordés à 3 200 K. Le Canon 17× répond aux deux cadrages de la caméra 2. La consigne pratique de $f/8$ conduit à environ 1 060 lx.

**Le plateau.** À 4 m sous 30°, le L7-TT fournit environ 1 200 lx. La puissance maximale cumulée donnée par l’inventaire atteint 15,87 kW, soit au moins cinq départs dans le modèle retenu.

**La vérification physique.** Le blanc corrigé à 414 cd/m² correspond à environ 1 444 lx sur la feuille blanche. Le projecteur P reste hors du champ réfléchi. Le zoom de la caméra 4 permet le gros plan et le plan large. Autour de 500 lx, le pas de commande sur 8 bits est inférieur au seuil visuel indiqué.
