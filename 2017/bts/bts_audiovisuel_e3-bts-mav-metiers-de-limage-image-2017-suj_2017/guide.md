# BTS Audiovisuel — e3 bts mav metiers de limage — image 2017 suj 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8ac88925a9eb82517c84babd41bbe01f4a617441#diff-6306336617785e66fe8d93c257d85d080bc1ecb113111ddd3184247936b26def) |

## Présentation du sujet

Le journal télévisé est produit en **1080/50i**. Sur le même plateau, quatre caméras Sony HDC-2500 filment une personne éclairée et un décor qui comprend vingt écrans. Il faut conserver la continuité des images, accorder les blancs et régler l’exposition sans perdre les détails du fond.

L’épreuve U3 dure **6 h** et a pour coefficient 4. La première partie traite des écrans, des objectifs, de l’éclairage et des réglages des caméras. La deuxième vérifie les choix par la colorimétrie, la photométrie, l’électricité, l’optique et le codage DMX. Chaque partie dispose de 3 h et reprend sa propre numérotation.

La calculatrice autonome est autorisée. Les deux parties se rendent sur des copies séparées, avec les documents-réponses 1 et 2 pour la physique. Le sujet compte 35 pages. Les annexes techniques commencent page 19.

| Travail proposé | Temps | Points de vigilance |
|---|---|---|
| Technologie, sections 1 et 2 | 45 min | Distinguer bord et surface utile, éclairage du plateau et lumière émise par la dalle |
| Technologie, section 3 | 55 min | Construire l’angle sur le plan puis lire les deux abaques dans le bon ordre |
| Technologie, sections 4 et 5 | 70 min | Comparer les projecteurs à distance égale et retrouver les bons menus |
| Physique, section 1 | 70 min | Relier les commandes au blanc et construire le champ du miroir |
| Physique, sections 2 et 3 | 60 min | Contrôler les unités et vérifier les deux dimensions de l’image |
| Physique, section 4 | 40 min | Séparer le nombre de codes et le nombre d’intervalles |

Il reste dix minutes de relecture par copie. Les relevés de caractéristiques, les positions des filtres et les décomptes de canaux sont accessibles indépendamment des calculs d’optique. Les difficultés se concentrent sur les changements de modèle, notamment entre une mesure au spotmètre et un calcul de luminance.

## Première partie — Technologie des équipements et supports

On suit le trajet de l’image depuis le mur jusqu’à la sortie de la caméra. Les annexes 1 à 4 décrivent le plateau et la captation. Les annexes 5 à 8 concernent l’optique, puis les annexes 9 à 11 les projecteurs.

## 1. Optimisation de l’affichage sur mur d’écran

**Rappel de cours.** Le pas $p$ est la distance entre les centres de deux pixels successifs. La résolution linéaire est son inverse. Une correction de bord simule la portion de scène que masquerait un montant placé devant une image unique.

### Q1.1
> [!INDICATION]
> Dans la fiche de la dalle, chercher la largeur qui correspond exactement aux colonnes lumineuses. Vérifier le résultat avec la hauteur.

#### Solution
L’annexe 1a donne une surface active de 1 209,6 mm sur 680,4 mm pour 1 920 colonnes et 1 080 lignes. Sur un côté de longueur utile $a$ portant $n$ pixels, la résolution vaut $r=n/a$.

$$r_H=\frac{1\,920}{1\,209{,}6}\ \mathrm{px/mm}$$

$$r_V=\frac{1\,080}{680{,}4}\ \mathrm{px/mm}$$

Les deux quotients donnent **1,587 pixel par millimètre**, soit un pas de **0,630 mm**.

Le pas se retrouve directement en divisant 1 209,6 mm par 1 920. L’égalité des deux pas confirme que les pixels sont carrés.

> [!PIEGE]
> La diagonale commerciale de 55 pouces et les dimensions du boîtier incluent des arrondis ou des parties inactives. La rubrique utile est « Effective Display Area ».

### Q1.2
> [!INDICATION]
> Repérer les mentions « left/top » et « right/bottom » dans les caractéristiques mécaniques.

#### Solution
La ligne « Bezel Width » de l’annexe 1a indique **2,25 mm à gauche et en haut**, **1,25 mm à droite et en bas**.

Le cadre est dissymétrique. Sur deux écrans accolés de même orientation, un bord fin touche toujours un bord large.

### Q1.3
> [!INDICATION]
> Repérer les deux bords qui se font face. Quelle longueur de l’image continue serait cachée par ces deux bords réunis ?

> [!INDICATION]
> La fenêtre NVIDIA attend un nombre entier de pixels. Convertir la longueur avec la résolution de Q1.1 et arrondir à la fin.

#### Solution
L’espace entre deux images actives vaut $e=b_{\mathrm{droit}}+b_{\mathrm{gauche}}$, soit 3,50 mm. On retrouve le même espace en superposant deux écrans.

$$n_{\mathrm{joint}}=e\,r$$

$$n_{\mathrm{joint}}\simeq 3{,}50\times 1{,}587$$

La coupure représente 5,56 pixels. Dans la fenêtre de l’annexe 2, sélectionner **« Bezel Correction » et régler 6 pixels pour « All Vertical » et 6 pixels pour « All horizontal »**, à chaque jonction.

Une diagonale du décor doit ressortir de l’autre côté du joint dans le prolongement de sa première portion. Avec quatre colonnes, on rencontre trois joints verticaux. La ligne « All Vertical » de l’annexe 2 couvre tous ces joints : une seule valeur suffit pour les trois.

> [!METHODE]
> Vérifier la correction sur une mire de lignes obliques. L’appliquer à un seul étage de la chaîne pour éviter de masquer deux fois la même bande.

## 2. Intégration du mur d’image dans le dispositif de captation

Le réalisateur peut passer d’une caméra à l’autre pendant que la même image reste affichée. La dalle doit donc garder un aspect comparable hors axe, puis s’accorder avec le plateau en couleur et en exposition.

## 2.1. Filmage d’écrans en multi-caméra

**Rappel de cours.** Un angle de vue constructeur est généralement une ouverture totale autour de la normale. La lumière reçue par la caméra comprend la lumière émise par l’écran et la lumière du studio réfléchie par sa surface.

### Q2.1.1
> [!INDICATION]
> Imaginer la même mire de gris vue de face puis de côté. Examiner d’abord le noir et le blanc, puis les plages colorées.

#### Solution
Quand la caméra s’écarte de la normale à un LCD, la transmission des cellules dépend de la direction d’observation. **La luminance, le niveau des noirs et le contraste apparent peuvent varier**, avec une dérive de teinte ou de saturation. Ces écarts se voient au raccord entre caméras.

Un noir qui s’éclaircit de biais donne une image délavée alors même que le signal envoyé au mur n’a pas changé.

### Q2.1.2
> [!INDICATION]
> Ramener l’angle de vision de la fiche et l’inclinaison de la caméra à la même origine angulaire.

#### Solution
La dalle IPS a un angle de vision annoncé de 178° horizontalement et verticalement (annexe 1a). L’écart maximal à la normale correspondant à cette spécification vaut

$$\theta_{\mathrm{limite}}=\frac{178^\circ}{2}$$

**Les 50° prévus sont à l’intérieur des 89° de part et d’autre de l’axe.** La dalle convient au regard de cette spécification. La constance exacte du rendu à 50° reste à vérifier sur mire.

La fiche fixe une étendue de vision et ne donne aucune courbe de luminance ni d’écart colorimétrique en fonction de l’angle. Un contrôle utile consiste à comparer les gris et les barres de couleur des différentes caméras à réglages identiques.

### Q2.1.3
> [!INDICATION]
> Chercher dans l’annexe 1a la ligne qui décrit la face avant de la dalle.

#### Solution
Le « Panel Surface Treatment » est un **traitement antireflet diffusant, « Anti-glare treatment (Haze 44%) »** (annexe 1a). Il étale l’image spéculaire des sources.

Une source réfléchie peut alors former une tache plus large et moins distincte. Le chiffre de 44 % caractérise le voile diffusant et ne permet pas de calculer directement une réduction de 44 % des reflets.

### Q2.1.4
> [!INDICATION]
> Identifier ce qui polarise la lumière dans un écran à cristaux liquides.

> [!INDICATION]
> Regarder la disposition des écrans page 3. Un filtre unique agit sur toute l’image d’une caméra.

#### Solution
**Il vaut mieux éviter de monter des polarisants sur les objectifs.** La lumière utile émerge déjà polarisée du LCD. Selon l’orientation du filtre de prise de vue, l’image peut s’assombrir jusqu’à l’extinction. Les écrans au format portrait et paysage risquent en outre de réagir différemment. On privilégie le placement et la découpe des faisceaux.

Pour une lumière linéairement polarisée, la loi de Malus donne, avec $\theta$ l’angle entre la polarisation et l’axe d’un analyseur idéal,

$$I=I_0\cos^2\theta$$

Une rotation de 90° peut donc faire disparaître une image qui était bien visible. C’est particulièrement gênant si deux murs différemment orientés figurent dans le même cadre.

## 2.2. Paramétrages colorimétriques des écrans

**Rappel de cours.** La balance des blancs s’applique à l’ensemble du cadre. Pour qu’une feuille blanche et un blanc vidéo paraissent neutres ensemble, il faut d’abord rapprocher leurs chromaticités.

### Q2.2.1
> [!INDICATION]
> Rechercher le paramètre associé à une suite de valeurs exprimées en kelvins.

#### Solution
Dans le menu « Picture » de l’annexe 1b, le paramètre **« Colour Temperature »** règle le point blanc de l’écran.

« Colour » règle la saturation. « Backlight » agit sur le niveau de lumière du rétroéclairage. Ces deux réglages ont donc une autre fonction.

### Q2.2.2
> [!INDICATION]
> Faire correspondre la température des sources de studio à l’une des positions proposées dans la notice.

#### Solution
**Oui.** La liste de préréglages va de 3 200 K à 10 700 K et comporte précisément **3 200 K**, température de couleur nominale des lampes tungstène-halogène de studio. On choisit ce préréglage pour accorder les écrans à l’éclairage et à la balance des caméras.

La présence de la valeur voulue dans la liste est importante puisque les préréglages sont discrets. Un contrôle du blanc à la caméra permet ensuite de déceler une éventuelle dominante résiduelle.

### Q2.2.3
> [!INDICATION]
> Chercher deux façons de faire coïncider les blancs en choisissant tour à tour le mur et le tungstène comme référence.

> [!INDICATION]
> Associer à chaque correction le côté du spectre à atténuer, puis traduire la perte de lumière en contrainte de production.

#### Solution
Deux stratégies sont possibles avec un écran bloqué sur D65 et des sources à 3 200 K.

| Intervention | Effet recherché | Contraintes pour le JT |
|---|---|---|
| Filtrer les écrans en orangé (CTO adapté) ou corriger les signaux RVB dans les serveurs | Ramener le blanc du mur vers 3 200 K en atténuant surtout le bleu | Moins de luminance disponible. Des gélatines sur vingt dalles exigent une pose uniforme et peuvent ajouter des reflets. La correction vidéo réduit la marge de signal et doit rester propre aux sorties du décor. |
| Filtrer le tungstène en bleu (CTB adapté à la conversion vers D65) | Élever la température de couleur de la lumière reçue par le décor et le visage | Perte de flux, compensation en puissance ou en nombre de sources, échauffement et entretien des filtres. Les autres sources doivent suivre ce réglage. |

**La balance des caméras doit viser le blanc commun.** Une seule balance globale laisse un écart si les deux blancs restent différents.

On peut estimer la force de conversion nécessaire, en mireds, à partir des températures de départ et d’arrivée.

$$\Delta m=10^6\left(\frac{1}{T_{\text{arrivée}}}-\frac{1}{T_{\text{départ}}}\right)$$

De 6 500 K vers 3 200 K, l’écart est proche de +159 mireds. Dans le sens opposé, il est proche de −159 mireds. Le choix d’une combinaison de filtres dépend de la conversion effective indiquée par le fabricant.

> [!PIEGE]
> Un filtre prévu pour atteindre 5 600 K à partir de 3 200 K laisse un écart avec D65. Vérifier la cible avant de choisir sa densité.

## 2.3. Prise en compte des écrans de diffusion dans le dimensionnement de l’éclairage du plateau

**Rappel de cours.** L’éclairement $E$, en lux, mesure la lumière incidente par unité de surface. La luminance $L$, en candelas par mètre carré, décrit ce que la surface envoie dans la direction de prise de vue. Le spotmètre vise le blanc autoémissif du mur. Son indication en mode « hautes lumières » donne déjà le diaphragme qui place ce blanc au niveau de référence.

### Q2.3.1
> [!INDICATION]
> Quelle grandeur photométrique peut-on mesurer depuis la caméra en visant directement une petite plage du mur ?

#### Solution
L’annexe 1a indique, à la ligne « Brightness », une **luminance typique du blanc de $700\ \mathrm{cd/m^2}$**. C’est la grandeur à considérer pour exposer la lumière émise par la dalle.

Le même mot anglais apparaît dans le menu de l’annexe 1b pour un réglage des nuances sombres. Ici, l’unité de la spécification permet d’identifier la grandeur physique demandée.

### Q2.3.2
> [!INDICATION]
> Lire la ligne « Sensitivity » dans le format de production. Distinguer la cadence des trames de celle des images complètes.

> [!INDICATION]
> Isoler la sensibilité dans la formule donnée page 8. Le blanc de référence est déjà pris en compte dans la spécification de la caméra.

#### Solution
L’annexe 4a donne **$f/11$ à 2 000 lx, 3 200 K et 89,9 % de réflexion en 1080/50i**. Pour 50 trames par seconde, sans obturation raccourcie, on prend $T=1/50\ \mathrm{s}$.

$$S_{\mathrm{ISO}}=\frac{245\,N^2}{E\,T}$$

$$S_{\mathrm{ISO}}=\frac{245\times11^2\times50}{2\,000}$$

La sensibilité calculée est de 741 ISO. On règle la cellule sur **environ 740 ISO** ou sur la position disponible la plus proche.

Le format entrelacé fournit 25 images complètes par seconde, formées de deux trames successives. Prendre $1/25\ \mathrm{s}$ diviserait ici la sensibilité trouvée par deux. La valeur $f/10$ de la case voisine concerne le 1080/59,94i.

### Q2.3.3
> [!INDICATION]
> Écrire la loi d’exposition pour la mesure et pour la référence constructeur. Diviser les deux expressions pour éliminer la sensibilité et la durée.

#### Solution
À temps de pose et sensibilité fixes, la référence de l’annexe 4a donne

$$E(N)=E_{\mathrm{ref}}\left(\frac{N}{N_{\mathrm{ref}}}\right)^2$$

$$E_{\min}=2\,000\left(\frac{5{,}6}{11}\right)^2\ \mathrm{lx}$$

$$E_{\max}=2\,000\ \mathrm{lx}$$

La plage nominale va donc **d’environ 518 à 2 000 lx**, soit à peu près 500 à 2 000 lx en comptant deux diaphragmes entiers.

Le nombre 5,6 est le plus petit des deux nombres d’ouverture. Il laisse passer davantage de lumière, donc demande le moins d’éclairement du plateau. En comptant les graduations $5{,}6$, $8$, $11$, on double deux fois l’éclairement. Les nombres gravés étant arrondis, ce calcul donne un facteur quatre approché.

> [!METHODE]
> Conserver une seule convention pour toute la suite. Avec les nombres écrits dans le sujet, le rapport des carrés permet de retrouver les valeurs sans arrondir préalablement les ISO.

## 3. Choix et réglage des objectifs de prise de vue

Le plan d’ensemble impose une focale assez courte. Le plan poitrine au bout du travelling impose la focale longue. Le maintien de la netteté sur le fond introduit ensuite une contrainte sur l’ouverture.

## 3.1. Choix d’objectifs adaptés à la captation

**Rappel de cours.** Pour une dimension utile $a$ du capteur et une focale $f'$, l’angle de champ à grande distance vaut $2\arctan(a/(2f'))$. Choisir la dimension horizontale ou verticale selon le cadrage. Sur un plan coté en vue de dessus, l’angle entre les rayons qui visent les bords extrêmes se mesure directement.

### Q3.1.1
> [!INDICATION]
> Repérer « Pickup device » puis chercher, dans les tableaux des zooms, la ligne de champ correspondant au format de diffusion.

#### Solution
L’annexe 4a indique **trois CCD de format 2/3 de pouce**, de définition 1 920 × 1 080. Le cadrage dépend des dimensions utiles du format 16/9, soit **9,6 mm en largeur et 5,4 mm en hauteur**.

Le prisme sépare les composantes colorées. Les trois capteurs reçoivent le même cadrage et leurs largeurs ne s’ajoutent pas. Le 2/3 de pouce est une appellation de format optique.

### Q3.1.2
> [!INDICATION]
> Tracer depuis CAM 2 les deux visées vers les extrémités libres des murs en L. Prendre les faces intérieures du décor comme repères.

> [!INDICATION]
> Utiliser la différence des deux cotes horizontales pour former un triangle rectangle. Vérifier où se trouve l’angle cherché.

#### Solution
Dans l’annexe 3, le bord proche du mur de cinq écrans se trouve sur la même horizontale du plan que la caméra 2. Il donne une première direction horizontale vers la droite. Pour viser l’extrémité gauche du mur de douze écrans, le décalage vers la droite vaut $7{,}6-5{,}6$, soit 2,0 m, et le décalage perpendiculaire vaut 4,6 m.

$$\alpha=\arctan\left(\frac{4{,}6}{7{,}6-5{,}6}\right)$$

$$\boxed{\alpha\simeq66{,}5^\circ}$$

C’est le **champ horizontal total** à couvrir pour le plan d’ensemble.

En prenant la caméra comme origine, l’axe horizontal vers la droite et l’autre axe vers le haut du plan, les bords visés ont pour coordonnées en mètres $(7{,}6\,;\,0)$ et $(2\,;\,4{,}6)$. La première visée a un azimut nul. L’angle entre elles est donc l’azimut de la seconde.

> [!PIEGE]
> Le facteur deux de la formule de champ s’emploie quand on calcule un demi-angle par rapport à l’axe optique. Ici, le triangle donne directement l’angle entre les deux visées extrêmes.

### Q3.1.3
> [!INDICATION]
> Comparer le premier angle du couple horizontal × vertical à la valeur de Q3.1.2, pour chaque zoom à sa plus courte focale.

#### Solution
On lit les angles horizontaux en **16/9, multiplicateur désengagé** (annexes 5 et 6).

| Zoom | Focale courte | Champ horizontal maximal | Plan d’ensemble |
|---|---:|---:|---|
| Canon HJ40×10B | 10 mm | 51,3° | Non |
| Canon HJ17ex6.2B | 6,2 mm | 75,5° | Oui |
| Fujinon HA18×5.5 | 5,5 mm | 82°10′ | Oui |
| Fujinon HA18×7.6 | 7,6 mm | 64°30′ | Non |

**Le Canon 17× et le Fujinon 18×5,5 couvrent les 66,5° demandés.**

On peut contrôler la sélection avec la focale qui donnerait juste le champ demandé.

$$f'_{\mathrm{limite}}=\frac{9{,}6}{2\tan(\alpha/2)}\ \mathrm{mm}$$

$$f'_{\mathrm{limite}}\simeq7{,}32\ \mathrm{mm}$$

Le zoom doit descendre au moins jusqu’à cette valeur. En particulier, le 7,6 mm manque de champ malgré un écart de focale assez faible.

### Q3.1.4
> [!INDICATION]
> À cadrage constant, repérer la position du travelling où le sujet apparaît le plus petit à focale fixe.

> [!INDICATION]
> Comparer des hauteurs exprimées dans la même unité. La relation de conjugaison de la page 17 permet de préciser le résultat obtenu par triangles semblables.

#### Solution
La position la plus éloignée exige la plus longue focale. À la distance $D$ de 8 m, le champ vertical $H$ de 500 mm doit donner une image de hauteur $H'$ de 5,4 mm. Pour le grandissement absolu, puis pour la focale de la lentille mince, on obtient

$$g=\frac{H'}{H}$$

$$g=\frac{5{,}4}{500}$$

$$f'_{\max}=\frac{Dg}{1+g}$$

$$f'_{\max}=\frac{8\,000\times5{,}4}{500+5{,}4}\ \mathrm{mm}$$

Il faut **environ 85,5 mm**. L’approximation de prise de vue lointaine $f'\simeq Dg$ donne **86,4 mm**.

À cette distance, le grandissement vaut 0,0108. La distance entre l’objectif mince et le plan image est donc de 86,4 mm. Au point sur un objet à distance finie, ce tirage dépasse légèrement la focale. Les deux estimations conduisent au même choix de zoom.

### Q3.1.5
> [!INDICATION]
> Partir des objectifs retenus au grand-angle, éliminer ceux qui seraient trop courts au téléobjectif, puis appliquer le critère de départage demandé.

#### Solution
Sans multiplicateur, les plages sont 6,2–106 mm pour le Canon et 5,5–100 mm pour le Fujinon. Toutes deux permettent de passer sans interruption du plan d’ensemble au plan poitrine. Le plus faible rapport est **17×, Canon HJ17ex6.2B IRSE S/IASE S** (annexe 5), contre 18× pour le Fujinon.

Les appellations IRSE S et IASE S figurent sur la même colonne de l’annexe. Le cadre et la plage de focales suffisent pour sélectionner cette colonne. Ils ne départagent pas les deux variantes de commande.

### Q3.1.6
> [!INDICATION]
> À quelle focale le constructeur cesse-t-il d’annoncer l’ouverture maximale du grand-angle ?

> [!INDICATION]
> Calculer le diamètre de pupille correspondant à chaque extrémité de la zone de perte. Appliquer ce diamètre à la limite de zoom fixée dans cette question.

#### Solution
Le Canon ouvre à $f/1{,}8$ jusqu’à 65,8 mm puis à $f/2{,}9$ à 106 mm. Les deux extrémités de la zone de perte d’ouverture correspondent à une pupille d’entrée maximale voisine de 36,6 mm. Avec ce diamètre limite,

$$d_{\max}\simeq\frac{65{,}8}{1{,}8}\ \mathrm{mm}$$

$$N_{\min}(85\ \mathrm{mm})\simeq\frac{85\ \mathrm{mm}}{d_{\max}}$$

On trouve **$N_{\min}\simeq2{,}33$ à 85 mm**. On règle **$f/2{,}4$ au demi-diaphragme**, ou $f/2{,}8$ en crans entiers, pour garder une ouverture constante.

**Rappel de cours.** Le nombre d’ouverture est le rapport de la focale au diamètre apparent de la pupille d’entrée. Une fois le diamètre maximal atteint, ce nombre augmente avec la focale. L’autre point de l’annexe donne $106/2{,}9\simeq36{,}55$ mm, ce qui confirme le modèle à la précision des données. À $f/2{,}4$, la pupille nécessaire à 85 mm mesure environ 35,4 mm, ce qui laisse une petite marge.

> [!PIEGE]
> La question fixe ici la limite à 85 mm. Prendre l’ouverture annoncée à 106 mm conduirait à fermer davantage que nécessaire.

## 3.2. Détermination du réglage d’ouverture pour répondre à la demande artistique

**Rappel de cours.** La mise au point fixe le plan de netteté maximale à la distance $D$. La tolérance choisie pour le flou délimite une zone acceptable de $D_1$ à $D_2$. À focale et mise au point constantes, fermer le diaphragme diminue l’hyperfocale et éloigne la limite arrière de netteté.

### Q3.2.1
> [!INDICATION]
> Suivre la visée de CAM 1 sur le plan. Identifier le mur situé derrière le visage sur cet axe, puis rapporter les deux distances à la caméra.

#### Solution
La caméra 1 regarde vers le mur de **cinq écrans** (annexe 3). Il est 2 m derrière la personne sur laquelle on fait le point à 5 m. La limite arrière doit donc être à 7 m au moins.

$$\frac{D_2}{D}=\frac{D+2\ \mathrm{m}}{D}$$

$$\boxed{\frac{D_2}{D}=1{,}40}$$

Le recul de 1,80 m concerne le mur de douze écrans dans l’axe de la caméra 4. Pour lire l’abaque, on compte la distance totale caméra-fond, en mètres dans la formule ci-dessus.

### Q3.2.2
> [!INDICATION]
> L’axe vertical porte deux rapports. Choisir celui qui décrit un objet situé au-delà du plan de mise au point, puis redescendre sur l’axe horizontal.

#### Solution
Sur l’annexe 8, l’horizontale d’ordonnée 1,40 coupe la branche supérieure $D_2/D$ à l’abscisse **$h/D\simeq3{,}5$**.

$$h\simeq3{,}5\times5\ \mathrm{m}$$

$$\boxed{h\simeq17{,}5\ \mathrm{m}}$$

La relation approchée qui sert à construire la branche arrière permet de vérifier la lecture. En posant $u=h/D$ et $r=D_2/D$, on obtient

$$r=\frac{u}{u-1}$$

$$u=\frac{r}{r-1}$$

Le quotient de 1,40 par 0,40 redonne 3,5. Une hyperfocale plus grande ramènerait le dernier plan net en avant des écrans.

### Q3.2.3
> [!INDICATION]
> Sur l’annexe 7, croiser la verticale de la focale et l’horizontale de l’hyperfocale. Suivre l’oblique jusqu’à sa légende.

> [!INDICATION]
> Comparer la graduation la plus proche de la valeur calculée à la graduation voisine, en lisant la limite de netteté de chacune.

#### Solution
À 34 mm et 17,5 m, l’intersection dans l’annexe 7 se lit **au voisinage de $f/8$**, entre les droites 8 et 9,5. Avec le cercle de confusion $c=0{,}008\ \mathrm{mm}$ indiqué sur l’abaque, le seuil théorique est

$$N_{\mathrm{seuil}}\simeq\frac{f'^2}{c\,h}$$

$$N_{\mathrm{seuil}}\simeq\frac{34^2}{0{,}008\times17\,500}$$

On trouve 8,26. **Au demi-diaphragme le plus proche de cette valeur, on retient $f/8$** (écart de 0,26, contre 1,24 pour $f/9{,}5$).

On peut quantifier l’écart en réutilisant la branche arrière de l’abaque, dans la même approximation.

$$D_2\simeq\frac{hD}{h-D}$$

| Réglage | Hyperfocale calculée | Dernier plan net |
|---|---:|---:|
| $f/8$ | 18,06 m | 6,91 m |
| $f/9{,}5$ | 15,21 m | 7,45 m |

L’écart au fond est d’environ neuf centimètres avec la graduation f/8. Fermer à $f/9{,}5$ garantirait les 7 m, mais la question demande le réglage « au plus juste » ; la section 3.3 fixe d’ailleurs la borne pratique à 8.

## 3.3. Choix du niveau de lumière à produire sur le plateau

Les limites de la cellule et la condition pratique de la production s’appliquent simultanément. La consommation est comparée à durée d’exposition, gain, implantation et efficacité lumineuse inchangés.

### Q3.3.1
> [!INDICATION]
> Écrire séparément les contraintes d’exposition et de netteté fixées pour cette section. Classer ensuite les réglages restants par besoin de lumière.

#### Solution
La cellule autorise les nombres d’ouverture de 5,6 à 11. La production retient ici $N\geq8$. Leur intersection est

$$\boxed{N\in[8\,;\,11]}$$

**On choisit $f/8$**. C’est la plus grande ouverture physique admissible selon cette consigne. Comme l’éclairement requis varie en $N^2$, elle minimise les besoins de lumière et d’énergie.

Passer de 8 à 11 demanderait de multiplier l’éclairement par $(11/8)^2$, soit environ 1,89. On peut ainsi vérifier le sens du choix sans calculer la puissance électrique de chaque source.

### Q3.3.2
> [!INDICATION]
> Repartir du couple éclairement–diaphragme de l’annexe 4a. Appliquer le même rapport des carrés qu’en Q2.3.3.

#### Solution
Avec le réglage précédent, à 50 trames par seconde et au gain de référence,

$$E_8=E_{\mathrm{ref}}\left(\frac{8}{N_{\mathrm{ref}}}\right)^2$$

$$E_8=2\,000\left(\frac{8}{11}\right)^2\ \mathrm{lx}$$

On vise **environ 1 060 lx sur le décor et le présentateur**, soit de l’ordre de **1 000 lx** à un diaphragme de la référence.

Le réglage du mur doit être tel que la cellule visant la bande blanche indique à son tour 8. On raccorde ainsi le blanc du décor et le signal des écrans avec un même diaphragme.

## 4. Étude et réglage du dispositif d’éclairage

Le plan de feu distingue quatre Fresnel F1 à F4 et trois panneaux P1 à P3. On s’intéresse d’abord à l’effet des sources sur le visage, puis aux niveaux atteignables et à leur commande depuis le pupitre.

## 4.1. Technologie et utilisation des projecteurs

**Rappel de cours.** L’angle du faisceau renseigne sur la surface couverte. La taille apparente de la source depuis le sujet gouverne la largeur de la pénombre. Ces deux aspects interviennent différemment dans un portrait.

### Q4.1.1
> [!INDICATION]
> Séparer la forme de la tache éclairée sur un mur et celle de l’ombre portée par le nez sur la joue.

> [!INDICATION]
> Comparer le diamètre de la lentille et les dimensions du diffuseur, puis relever les angles annoncés.

#### Solution
Les annexes 9a, 9b et 11a permettent de comparer les appareils à distance de travail comparable.

| Critère | Fresnel à LED, série L | Panneau à LED S120-C |
|---|---|---|
| Optique et faisceau | Lentille circulaire à échelons, diamètre de 175 mm pour le L7. Faisceau dirigé, sensiblement rond, à bord progressif. | Surface diffusante rectangulaire de 1 290 × 300 mm. Distribution très large, enveloppante, à transitions très étalées. |
| Réglage optique | Focalisation du spot au flood, de 15° à 50° pour le L7. Les volets limitent les débordements. | Ouverture annoncée de 115°. Pas de focalisation continue indiquée. Diffusions standard, légère ou forte et intensificateur disponibles. |
| Ombres | Source apparente plus petite, ombres dessinées et pénombre relativement étroite. | Source étendue, ombres douces à large pénombre, particulièrement dans la direction de la grande dimension. |

**Le Fresnel permet un éclairage localisé. Le panneau adoucit les transitions d’ombre sur le visage.**

Avec le panneau placé horizontalement, des points lumineux très écartés à gauche et à droite éclairent différemment les côtés d’un relief. La pénombre s’étale donc davantage horizontalement. Une lentille de Fresnel peut donner un bord de faisceau progressif tout en dessinant une ombre assez franche.

### Q4.1.2
> [!INDICATION]
> Observer où se trouvent F1 et F2 par rapport aux caméras 1 et 4. Chercher ce qui permet de conserver du détail sur la joue opposée à la source principale.

#### Solution
F1 pour la caméra 1 et F2 pour la caméra 4 donnent **la direction principale et le modelé du visage**. Les panneaux apportent **un remplissage doux** qui débouche les ombres sans créer une seconde ombre dure. Le dosage des deux familles règle le contraste et facilite le raccord entre les axes.

Par exemple, on peut régler d’abord la lumière principale pour obtenir le relief voulu sur le nez et les pommettes. Une fois cette direction fixée, on dose le panneau en observant le niveau de la joue à l’ombre.

## 4.2. Choix d’un modèle de projecteur

**Rappel de cours.** À angle de faisceau fixé et dans l’axe, l’éclairement d’une surface perpendiculaire varie approximativement comme l’inverse du carré de la distance. Le produit $Ed^2$ permet de transporter une mesure du constructeur à la distance du plateau.

### Q4.2.1
> [!INDICATION]
> Faire une coupe du cône par son axe. Quel segment du champ de 2 m appartient au triangle rectangle construit sur cet axe ?

#### Solution
Pour une largeur de champ $l$ à la distance $d$, la demi-ouverture du cône intercepte le rayon $l/2$.

$$\alpha=2\arctan\left(\frac{l}{2d}\right)$$

$$\alpha=2\arctan\left(\frac{1}{4}\right)$$

Il faut **environ 28° d’ouverture totale**. Un réglage à **30°** couvre les 2 m avec une petite marge.

À 30°, la largeur obtenue est $2d\tan(15^\circ)$, soit environ 2,14 m à 4 m. La colonne « Middle » de la documentation convient donc pour comparer les sources.

### Q4.2.2
> [!INDICATION]
> Comparer les trois modèles au même angle, à la même température de couleur et à la même distance.

> [!INDICATION]
> Ramener chaque valeur de la ligne intermédiaire à 4 m, puis écarter les modèles qui ne satisfont pas le seuil avant de comparer les watts.

#### Solution
On retient les données « Middle 30° » à 3 200 K de l’annexe 9b et les puissances nominales de l’annexe 9a. À partir de la colonne 5 m,

$$E_4=E_5\left(\frac{5}{4}\right)^2$$

| Modèle à blanc variable | À 5 m | À 4 m | Puissance nominale |
|---|---:|---:|---:|
| L5-T | 448 lx | 700 lx | 115 W |
| L7-T | 768 lx | 1 200 lx | 160 W |
| L10-T | 1 840 lx | 2 875 lx | 400 W |

On choisit **le L7-T à blanc variable (L7-TT)**. Parmi les modèles qui dépassent 1 000 lx à 4 m, c’est celui dont la puissance nominale est la plus faible.

Pour le L7, la vérification à partir de 3 m donne aussi $2\,133(3/4)^2\simeq1\,200$ lx. Les deux colonnes concordent. Le choix repose sur la puissance nominale indiquée pour chaque modèle, la consommation à gradation partielle n’étant pas fournie.

> [!PIEGE]
> Une moyenne arithmétique des éclairements à 3 m et 5 m surestime la valeur à 4 m. La décroissance de l’éclairement avec la distance est non linéaire.

### Q4.2.3
> [!INDICATION]
> Dans le tableau du panneau, sélectionner le diffuseur et la température du plateau. Isoler la distance dans la loi photométrique.

#### Solution
Pour le S120-C à 3 200 K, avec diffusion standard, l’annexe 11a donne 488 lx à 5 m.

$$d_{\max}=d_0\sqrt{\frac{E_0}{E_{\mathrm{cible}}}}$$

$$d_{\max}=5\sqrt{\frac{488}{500}}\ \mathrm{m}$$

La distance maximale est donc **4,94 m** pour atteindre 500 lx.

À 5 m, on manque 12 lx, soit 2,4 % de l’objectif. Pour exiger au moins 500 lx à pleine puissance, il faut donc rapprocher légèrement le panneau. La colonne de 3 m, à 1 356 lx, conduit à la même distance limite.

## 4.3. Câblage et contrôle à distance des projecteurs

**Rappel de cours.** L’alimentation apporte l’énergie à la tête du projecteur. Le DMX512 transporte des consignes numériques. La signification de chaque canal dépend du modèle, du mode choisi et de l’adresse de départ.

### Q4.3.1
> [!INDICATION]
> Distinguer « Lamphead Voltage Input » de « Battery DC Voltage Range ». Quelle conversion le réseau doit-il subir avant la tête ?

#### Solution
Pour chacun des trois panneaux, prévoir **un bloc secteur compatible 230 V alternatif, sortie 48 V continu**, avec son cordon secteur et son câble de tête. L’annexe 11a donne 430 W au maximum par tête.

$$I_{\max}=\frac{P_{\max}}{U_{\mathrm{DC}}}$$

$$I_{\max}\simeq8{,}96\ \mathrm{A}$$

Il faut donc une sortie par panneau capable de fournir au moins 430 W sous 48 V. L’entrée de tête est une **XLR 3 mâle, 15 A**, broche 1 négative et broche 2 positive.

Le câble de tête se termine donc par la fiche femelle correspondante côté projecteur. La prise batterie à quatre broches correspond à une entrée distincte de 23 à 36 V et la fiche indique alors une puissance lumineuse réduite.

### Q4.3.2
> [!INDICATION]
> Repérer l’entrée et la sortie de recopie des L7, puis se demander comment doit se terminer une ligne de transmission.

#### Solution
Chaîner les quatre L7-TT en **DMX512 avec des câbles de données de 120 $\Omega$ et des connecteurs XLR à 5 broches**. L’annexe 9a indique les prises DMX IN et Through. Suivre l’ordre console OUT → F1 IN, puis chaque THRU vers l’IN du suivant, de F1 jusqu’à F4. Sur le dernier THRU, placer une **terminaison de 120 $\Omega$ entre les broches 2 et 3**. Attribuer des plages d’adresses distinctes.

La première paire transporte les données sur les broches 2 (−) et 3 (+), avec le commun en 1. Pour une commande indépendante en mode 1, on peut, sur une ligne libre, adresser F1 en 1, F2 en 4, F3 en 7 et F4 en 10. Chaque machine possède alors ses trois canaux.

> [!METHODE]
> Le canal relatif 2 d’un appareil est situé une adresse après son adresse de départ. La consigne peut être identique sur deux projecteurs dont les adresses absolues diffèrent.

### Q4.3.3
> [!INDICATION]
> Dans le tableau des valeurs types de l’annexe 10, croiser la température de la balance, la résolution voulue et la variante précise du L7.

#### Solution
En mode 1, le canal 2 du L7-TT commande la température de 2 600 à 3 600 K sur 8 bits. La ligne 3 200 K de la colonne TT de l’annexe 10 donne **153 pour F1 et F2**. On le vérifie par interpolation.

$$v=255\,\frac{T-T_{\min}}{T_{\max}-T_{\min}}$$

$$v=255\,\frac{3\,200-2\,600}{3\,600-2\,600}$$

Le canal 3 de correction vert-magenta doit rester dans une plage neutre, par exemple au code 128 (plage 120 à 145).

La position voulue est à 60 % de la course. Sur 8 bits, le plus grand code vaut 255. La colonne du L7-C utilise une autre étendue de températures et donne donc un code différent pour le même blanc.

### Q4.3.4
> [!INDICATION]
> La correction s’additionne dans l’échelle des températures réciproques. Changer d’échelle avant et après l’addition.

#### Solution
La température réciproque en mireds vaut $m=10^6/T$ avec $T$ en kelvins. À 3 200 K, on part de 312,5 mireds. La correction chaude ajoute 64 mireds et porte le total à 376,5 mireds.

$$T_{\mathrm{F3}}=\frac{10^6}{10^6/T_0+\Delta m}$$

$$\boxed{T_{\mathrm{F3}}\simeq2\,656\ \mathrm{K}}$$

Une correction CTO positive doit rendre le blanc plus orangé. La température en kelvins doit donc baisser. Le résultat reste accessible au L7-TT, à 56 K environ du bas de sa plage.

### Q4.3.5
> [!INDICATION]
> Réutiliser la conversion de Q4.3.3 à partir de la température corrigée. Effectuer un seul arrondi sur le code final.

#### Solution
La conversion du canal 2 est linéaire en kelvins. En mode 1,

$$v_{\mathrm{F3}}=255\,\frac{T_{\mathrm{F3}}-2\,600}{3\,600-2\,600}$$

$$v_{\mathrm{F3}}\simeq14{,}29$$

Il faut envoyer **14** au canal 2 de F3.

Le contrôle inverse donne une température de $2\,600+1\,000\times14/255$, soit environ 2 655 K. L’écart d’un kelvin est inférieur à un demi-pas de commande.

### Q4.3.6
> [!INDICATION]
> Dans « Base channels », sélectionner successivement le blanc de départ, le fabricant puis la famille de filtres.

> [!INDICATION]
> Chercher la référence du filtre dans la colonne « Number » de cette famille et lire la colonne « Value » sur la même ligne.

#### Solution
Dans l’annexe 11b, le mode 16 « GEL » code les choix par plages. Pour **chacun des panneaux P2 et P3**, on peut programmer les valeurs suivantes.

| Canal relatif | Choix | Codes admis | Exemple |
|---|---|---:|---:|
| 2 | Blanc de base à 3 200 K | 0 à 128 | **64** |
| 4 | LEE Filters | 129 à 255 | **192** |
| 5 | Catégorie 1, correction de couleur | 0 à 50 | **25** |
| 6 | LEE 203, 1/4 CTB | 8 ou 9 | **8** |

Le blanc de base est ainsi refroidi par la simulation du quart de CTB.

Le mode 16 porte un numéro de mode. L’en-tête indique bien « 8 bit per function ». Pour le choix d’une gélatine, tous les codes d’une même plage déclenchent la même fonction.

> [!PIEGE]
> 203 est la référence du catalogue LEE. Envoyer ce nombre au canal 6 tomberait dans la plage réservée de la catégorie 1.

## 5. Réglage des caméras

**Rappel de cours.** Les filtres optiques agissent avant le capteur. Une fois l’image formée, les menus de traitement permettent de modifier sélectivement la courbe des hautes lumières, le détail de peau et la saturation des basses lumières. Les noms ci-dessous reprennent les annexes 4a et 4b.

### Q5.1
> [!INDICATION]
> Traiter séparément la roue qui adapte le blanc et celle qui règle la quantité de lumière. Repartir des hypothèses du calcul d’éclairement.

#### Solution
Régler la roue de correction colorée sur **CC B, 3 200 K** et la roue de densités neutres sur **ND 1, CLEAR** (annexe 4a). Le premier réglage correspond au blanc retenu pour les projecteurs et les écrans. L’éclairement calculé assure déjà l’exposition voulue à $f/8$ sans atténuation supplémentaire.

Une densité 1/4 ND, par exemple, diviserait par quatre la lumière transmise. Conserver le même diaphragme et le même gain demanderait alors quatre fois plus d’éclairement.

### Q5.2
> [!INDICATION]
> Chercher la partie de la courbe vidéo qui traite les niveaux élevés. Distinguer l’endroit où la correction commence de la façon dont le signal évolue ensuite.

#### Solution
Dans **P07 « KNEE »**, activer KNEE et placer **K POINT** au niveau où la compression doit commencer. Le contraste des hautes lumières dépend de **K SLOPE**. Réduire la pente au-dessus du coude permet de faire tenir les nuances brillantes du mur dans le signal de sortie sans toucher au diaphragme, tant que le capteur ne sature pas.

En réglage manuel, garder AUTO KNEE désactivé et agir sur le réglage maître pour traiter les composantes ensemble. Deux plages claires de luminances voisines doivent encore donner deux niveaux différents au moniteur de profil. Un écrêtage dès le capteur a déjà supprimé cette différence.

### Q5.3
> [!INDICATION]
> Chercher une fonction qui puisse limiter le traitement à une gamme de teintes.

> [!INDICATION]
> Quel sous-menu fait dépendre ce traitement de la position du zoom ?

#### Solution
Dans **P11 « SKIN DETAIL »**, activer **SKIN DTL**. Sélectionner la carnation avec HUE, affiner PHASE, WIDTH et SAT en contrôlant la sélection avec SKIN GATE. Diminuer LEVEL pour atténuer le détail de peau. Activer **ZOOM LINK** et ajuster **TELE et WIDE** pour appliquer l’adoucissement en plan serré et conserver tout le détail au grand-angle.

Procéder en deux contrôles. En plan serré, vérifier avec la porte de sélection que la zone de peau est couverte sans englober des objets de teinte voisine. En dézoomant, vérifier que l’effet décroît jusqu’à retrouver la netteté du plan large. L’annexe ne fixe aucune valeur universelle pour les deux positions.

### Q5.4
> [!INDICATION]
> Le défaut concerne la couleur de certaines plages de luminance. Repérer dans le menu le réglage de dosage et celui d’étendue.

#### Solution
Dans **P06 « SATURATION »**, activer la correction **LOW KEY SAT** et augmenter sa valeur au-dessus de zéro pour redonner de la couleur aux zones sombres. Le paramètre **RANGE** délimite les niveaux touchés, de LOW à HIGH.

Le dosage est réglable de −99 à +99. On le monte progressivement en surveillant les ombres colorées et le bruit chromatique. Le gamma des noirs modifierait d’abord la restitution tonale, et une saturation générale toucherait aussi les zones déjà correctes.

## Deuxième partie — Physique

La numérotation repart au début. On vérifie d’abord la cohérence des blancs et la position des reflets. On dimensionne ensuite l’alimentation, le cadre de la caméra 4 et la commande numérique des Fresnel.

## 1. Étude des écrans de diffusion et de l’éclairage du plateau

Les documents-réponses sont le diagramme de chromaticité de la page 34 et la coupe verticale de la page 35. Les tableaux et les constructions donnés dans les solutions indiquent les tracés à y reporter.

## 1.1. Réglage colorimétrique des écrans

**Rappel de cours.** En synthèse additive, les composantes tristimulus s’additionnent. Les coordonnées $x$ et $y$ décrivent la chromaticité, tandis que $Y$ porte la luminance. Dans le modèle linéaire de l’énoncé, multiplier les trois commandes par un même facteur positif change le niveau de lumière tout en conservant le point du diagramme.

### Q1.1.1
> [!INDICATION]
> Décomposer la désignation en une famille d’illuminants et un indice numérique. Quelle caractéristique physique est liée à la teinte d’un blanc ?

#### Solution
**D65 est l’illuminant normalisé de la CIE représentant une lumière du jour de température de couleur proximale voisine de 6 500 K.** La lettre D renvoie à la lumière du jour (*daylight*). Le nombre 65 exprime cette température en centaines de kelvins.

La température est dite proximale car on rapproche la chromaticité de l’illuminant de celle d’un corps noir. Il s’agit d’une référence de couleur, sans indication sur la température matérielle de la dalle.

### Q1.1.2
> [!INDICATION]
> Additionner les trois coefficients de luminance et examiner le maximum de chaque terme lorsque les commandes sont bornées.

#### Solution
Les trois facteurs de luminance sont strictement positifs et leur somme vaut 1. Chaque commande étant limitée à 1, le maximum de luminance ne peut être atteint que pour

$$\boxed{(E_{R1},E_{G1},E_{B1})=(1,1,1)}$$

**Les trois primaires sont commandées à 100 %.**

On peut raisonner sur le déficit par rapport au maximum.

$$1-E_Y=0{,}2126(1-E_R)+0{,}7152(1-E_G)+0{,}0722(1-E_B)$$

Chaque terme est positif ou nul. La somme ne peut s’annuler que si les trois termes sont nuls. Une baisse de la commande bleue, même peu pondérée, diminue donc la luminance.

### Q1.1.3
> [!INDICATION]
> Reporter les commandes de Q1.1.2 dans les deux expressions en calculant une seule fois leur dénominateur commun.

#### Solution
Pour trois commandes unitaires, le dénominateur commun de la page 14 vaut

$$D=0{,}6442+1{,}192+1{,}2033$$

$$D=3{,}0395$$

Le numérateur de $x$ vaut $0{,}4123+0{,}3576+0{,}1805$. Celui de $y$ est la somme des trois coefficients de luminance.

$$x=\frac{0{,}9504}{3{,}0395}$$

$$y=\frac{1}{3{,}0395}$$

On retrouve **$x\simeq0{,}3127$ et $y\simeq0{,}3290$**, coordonnées du blanc D65.

La deuxième fraction illustre la différence entre la luminance normalisée, qui atteint ici 1, et la coordonnée de chromaticité obtenue après division par le dénominateur.

### Q1.1.4
> [!INDICATION]
> Identifier le pas du quadrillage entre deux valeurs chiffrées. Placer les trois sommets avant les blancs afin de contrôler graphiquement le mélange.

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

Une petite maille représente 0,05 sur chaque axe. Le vert se trouve exactement au croisement 0,30 et 0,60. D65 est légèrement à gauche et au-dessous du point E déjà imprimé. M se place sur la ligne 0,40, à mi-distance des verticales 0,40 et 0,45.

### Q1.1.5
> [!INDICATION]
> Dans une synthèse additive, dans quel sens se déplace le point si l’on réduit une seule primaire ?

> [!INDICATION]
> Prolonger la droite issue de B passant par D65, puis tracer la droite passant par R et M. Leur intersection fournit une étape intermédiaire.

#### Solution
De D65 vers M, le mélange s’éloigne du bleu et se rapproche du côté RG. Il faut **renforcer le rouge et le vert par rapport au bleu, avec un renforcement plus marqué du rouge**. Ainsi le rapport rouge/vert augmente aussi.

Appelons J l’intersection de la droite passant par B et D65 avec la droite RM. On lit approximativement $x_J\simeq0{,}37$ et $y_J\simeq0{,}42$. Une diminution du bleu seul éloigne le mélange de B sur la droite BD65, jusqu’à J. Puis un ajout relatif de rouge déplace le mélange de J vers R, en passant par M. Cette construction précise pourquoi une simple diminution du bleu ne suffit pas.

### Q1.1.6
> [!INDICATION]
> À chromaticité fixée, augmenter toutes les commandes dans la même proportion jusqu’à ce que la première atteigne la butée. Utiliser les rapports trouvés à la question précédente.

#### Solution
Le rouge doit avoir la commande relative la plus forte. Pour conserver le maximum de luminance compatible avec la nouvelle chromaticité, **on laisse le rouge à 100 %, on baisse le vert et on baisse davantage le bleu**.

Une solution qui laisserait les trois commandes en dessous de leur maximum pourrait encore être amplifiée sans déplacer le point M. Les rapports imposés par M font que la composante rouge atteint sa limite en premier. La suite fournit les deux autres commandes arrondies.

## 1.2. Calcul du niveau d’éclairement

**Rappel de cours.** Le signal $E_Y$ est une somme pondérée sans unité. Sa conversion en luminance dépend de la dalle. Pour une feuille mate lambertienne, la luminance se déduit de l’éclairement reçu et de la fraction de flux réfléchie.

### Q1.2.1
> [!INDICATION]
> Reprendre le niveau de blanc obtenu avec trois commandes unitaires. Quelle est l’unité du facteur qui le transforme en luminance réelle ?

#### Solution
Pour le blanc D65, l’annexe 1a donne **$L_1=700\ \mathrm{cd/m^2}$**. Comme le signal normalisé vaut 1,

$$k_L=\frac{L_1}{E_{Y1}}$$

$$\boxed{k_L=700\ \mathrm{cd/m^2}}$$

La ligne « Brightness » fournit l’étalonnage absolu pour ce calcul. Ni le rapport de contraste ni une consommation électrique ne permettraient de retrouver ce facteur.

### Q1.2.2
> [!INDICATION]
> Pondérer séparément les trois signaux, puis reprendre le coefficient d’étalonnage. Pour conclure, rapporter la perte au blanc initial.

#### Solution
On applique les pondérations de luminance aux commandes corrigées.

$$E_{Y3}=0{,}2126\,E_{R3}+0{,}7152\,E_{G3}+0{,}0722\,E_{B3}$$

$$E_{Y3}=0{,}2126+0{,}7152\times0{,}51+0{,}0722\times0{,}19$$

$$\boxed{E_{Y3}=0{,}59107}$$

$$L_3=k_L\,E_{Y3}$$

$$\boxed{L_3\simeq414\ \mathrm{cd/m^2}}$$

Il reste **59,1 % de la luminance native**, soit une perte d’environ **40,9 %** en passant de D65 au blanc de studio.

L’atténuation du vert cause à elle seule une perte de $0{,}7152\times0{,}49$, soit environ 35 points de pourcentage de la luminance initiale. La baisse du bleu, pourtant plus forte en commande, n’en coûte qu’environ six.

> [!PIEGE]
> Les signaux fournis sont arrondis. Les réinjecter dans les formules de chromaticité donne environ 0,4248 et 0,3992. Il est inutile de modifier les données pour forcer une égalité exacte au point M.

### Q1.2.3
> [!INDICATION]
> Égaler la luminance réfléchie par la feuille à celle du mur. Faire intervenir la réflectance de la feuille dans la loi de Lambert.

#### Solution
Pour une feuille lambertienne, la loi de Lambert s’écrit $\pi L=\rho_W E$. En imposant à la feuille la luminance du blanc corrigé,

$$E_3=\frac{\pi L_3}{\rho_W}$$

$$E_3=\frac{\pi\times700\times0{,}59107}{0{,}9}\ \mathrm{lx}$$

$$\boxed{E_3\simeq1\,444\ \mathrm{lx}}$$

Une surface qui réfléchit 90 % du flux reçu demande davantage d’éclairement qu’un blanc parfaitement réfléchissant pour une même luminance. Cela permet de vérifier la place de la réflectance au dénominateur.

> [!METHODE]
> En technologie, on adaptait le réglage de l’écran à un diaphragme choisi. Ici, on impose la luminance du mur pour un triplet de commandes donné. Les deux calculs ont donc des valeurs de départ différentes.

## 1.3. Emplacement des projecteurs d’éclairage

**Rappel de cours.** Dans un miroir plan, les angles d’incidence et de réflexion sont égaux par rapport à la normale locale. Remplacer la caméra par son symétrique derrière le miroir permet de construire le trajet brisé à partir d’une seule droite.

### Q1.3.1
> [!INDICATION]
> Quels points de la surface réfléchissante donnent les deux rayons extrêmes en coupe verticale ?

> [!INDICATION]
> Si le symétrique de la caméra tombe hors de la feuille, construire les rayons incidents par symétrie des directions autour des normales horizontales aux bords.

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

Pour tracer sans sortir du document, dessiner à chaque bord une horizontale vers le plateau. À H, le segment allant vers C descend en allant vers la gauche. Le prolongement incident à construire monte vers la gauche du même angle. À B, inverser les deux sens verticaux. Les hachures doivent s’élargir en s’éloignant de l’écran.

> [!PIEGE]
> Le triangle BCH représente les trajets entre le miroir et la caméra. Les sources susceptibles d’être vues par réflexion occupent le secteur des rayons incidents, plus large côté plateau.

### Q1.3.2
> [!INDICATION]
> Additionner les cotes nécessaires pour trouver l’altitude du bord supérieur et la distance horizontale du projecteur au plan du miroir.

> [!INDICATION]
> La pente du rayon limite entre le bord supérieur et la caméra donne, en valeur absolue, celle de la branche incidente.

#### Solution
Le document-réponse 2 place le haut du mur à $0{,}4+2{,}1$, soit 2,50 m du sol. P est à 4 m de haut et à $3{,}5+1{,}8$, soit 5,30 m horizontalement du mur. La caméra est à 7 m du mur, à 1,60 m de haut. Par triangles semblables, la hauteur limite au droit de P vaut

$$z_{\mathrm{lim}}=z_H+\frac{z_H-z_C}{d_C}\,d_P$$

$$z_{\mathrm{lim}}=\left(2{,}50+\frac{2{,}50-1{,}60}{7}\times5{,}30\right)\ \mathrm{m}$$

$$\boxed{z_{\mathrm{lim}}\simeq3{,}18\ \mathrm{m}}$$

**P dépasse la limite de 0,82 m.** Il est hors du champ réfléchi.

On peut aussi calculer à quelle altitude la droite $PC'$ traverse le plan du miroir. Appelons I cette intersection.

$$z_I=z_C+(z_P-z_C)\frac{d_C}{d_C+d_P}$$

$$z_I=\left(1{,}60+(4-1{,}60)\frac{7}{7+5{,}30}\right)\ \mathrm{m}$$

On obtient **2,97 m**. Pour voir P, il faudrait un miroir qui monte jusqu’à cette hauteur. L’intersection est environ 47 cm au-dessus du bord H. Les 47 cm se mesurent au mur, les 82 cm à la verticale du projecteur.

## 2. Étude de l’alimentation électrique du plateau

**Rappel de cours.** La puissance active se mesure en watts. En monophasé, le produit de la tension efficace par le courant efficace est la puissance apparente, en voltampères. Les deux valeurs numériques coïncident pour un facteur de puissance égal à 1. Il faut aussi distinguer la consommation moyenne d’un appareil de son maximum.

### Q2.1
> [!INDICATION]
> Regrouper les valeurs qui ont la même unité et correspondent au même régime de fonctionnement. Comparer les deux annexes du L7.

#### Solution
Les puissances actives à retenir **par appareil** sont les suivantes.

| Équipement | Annexe | Puissance maximale retenue |
|---|---|---:|
| Écran Panasonic TH-55LFV70W | 1a, « Power Consumption » | **330 W** |
| Fresnel Arri L7-TT | 10, « Maximum » | **220 W** |
| SkyPanel SPC 120, tête S120-C | 11a, « Maximum » | **430 W** |

Pour l’écran, 168 W est une moyenne en fonctionnement et 355 VA une puissance apparente.

L’annexe 9a indique 160 W nominaux pour le L7. L’annexe 10 complète cette donnée avec la puissance maximale. De même, le panneau est annoncé à 400 W nominaux et peut atteindre 430 W.

### Q2.2
> [!INDICATION]
> Revenir à l’inventaire complet de la page 16. Vérifier quels nombres sont unitaires et quelle puissance est déjà celle d’un groupe.

#### Solution
En supposant tous les appareils simultanément au maximum et en reprenant les puissances fournies,

$$P_{\mathrm{totale}}=20P_{\text{écran}}+4P_{\mathrm{L7}}+3P_{\mathrm{panneau}}+P_{\text{tungstène}}+P_{\mathrm{audio}}$$

$$P_{\mathrm{totale}}=(20\times330+4\times220+3\times430+6\,000+1\,100)\ \mathrm{W}$$

$$\boxed{P_{\mathrm{totale}}=15\,870\ \mathrm{W}}$$

Les vingt écrans demandent 6 600 W, les quatre Fresnel 880 W et les trois panneaux 1 290 W. À ces 8 770 W s’ajoutent le tungstène et le son. Le chiffre de 6 kW désigne déjà tout le lot de lampes tungstène.

### Q2.3
> [!INDICATION]
> Calculer le produit tension-courant d’un départ. Énoncer l’hypothèse qui permet de le comparer directement à la somme de la question précédente.

> [!INDICATION]
> Pour tester le nombre entier obtenu, vérifier que le nombre immédiatement inférieur ne suffit pas.

#### Solution
Pour un départ monophasé, la puissance apparente disponible vaut

$$S_{\text{départ}}=U I_{\max}$$

$$S_{\text{départ}}=230\ \mathrm{V}\times16\ \mathrm{A}$$

On dispose donc de **3 680 VA**, correspondant à **3 680 W à facteur de puissance unitaire**. Sous cette hypothèse de calcul, le nombre minimal de départs est

$$n_{\min}=\left\lceil\frac{P_{\mathrm{totale}}}{P_{\text{départ}}}\right\rceil$$

$$n_{\min}=\left\lceil\frac{15\,870}{3\,680}\right\rceil$$

Il faut **au moins cinq départs de 16 A**. La répartition réelle doit aussi respecter le courant de chaque départ, compte tenu des facteurs de puissance et des alimentations.

Quatre départs à 3 680 W ne permettraient que 14 720 W. Le quotient théorique est voisin de 4,31. Cinq départs offrent ensemble 18 400 VA. Ce calcul fixe un minimum global. Les données ne détaillent ni les courants de tous les blocs secteur ni la répartition des lampes de 6 kW.

> [!PIEGE]
> Pour les vingt écrans, l’annexe 1a donne 355 VA par écran, soit 7 100 VA au total. Cette donnée sert à vérifier les courants. L’introduire dans la somme des watts de Q2.2 mélangerait deux grandeurs.

## 3. Étude de la prise de vue

La caméra 4 conserve sa position. L’objectif change de focale et la distance de l’objet considéré passe du visage au mur. **Rappel de cours.** Pour une lentille mince formant une image réelle, le grandissement absolu est à la fois le rapport des tailles et le rapport des distances au centre optique. On travaille ci-dessous avec les longueurs positives.

### Q3.1
> [!INDICATION]
> Associer la dimension verticale du capteur à la hauteur du sujet. Exprimer les deux longueurs dans la même unité avant de les diviser.

#### Solution
Le champ vertical $H$ sur le visage mesure 30 cm, soit 300 mm. La hauteur $H'$ de l’image est celle du capteur.

$$\lvert\gamma\rvert=\frac{H'}{H}$$

$$\lvert\gamma\rvert=\frac{5{,}4}{300}$$

$$\boxed{\lvert\gamma\rvert=0{,}018}$$

Le rapport est sans unité. Sa petite valeur est cohérente avec la formation d’une image de quelques millimètres d’un visage de plusieurs dizaines de centimètres.

### Q3.2
> [!INDICATION]
> Inverser toute l’expression de la vergence. Pour supprimer la fraction intérieure, multiplier ensuite le numérateur et le dénominateur par le grandissement absolu.

#### Solution
On utilise la relation donnée page 17, avec $AC=5\,200\ \mathrm{mm}$.

$$\frac{1}{f'}=\frac{1}{AC}\left(\frac{1}{\lvert\gamma\rvert}+1\right)$$

$$f'=\frac{AC\,\lvert\gamma\rvert}{1+\lvert\gamma\rvert}$$

$$f'=\frac{5\,200\times0{,}018}{1+0{,}018}\ \mathrm{mm}$$

$$\boxed{f'\simeq91{,}9\ \mathrm{mm}}$$

La distance image vaut $AC\,\lvert\gamma\rvert$, soit 93,6 mm. Pour former cette image réelle à distance finie, la lentille doit avoir une focale légèrement plus courte que cette distance. C’est bien le cas.

### Q3.3
> [!INDICATION]
> Lire la ligne « Focal Length » de la bonne référence dans la colonne 1×.

#### Solution
**Oui.** Le Fujinon HA18×7.6BERD couvre **7,6 à 137 mm** sans multiplicateur (annexe 6). La focale d’environ 92 mm appartient à cette plage.

La valeur de 103 mm sur une autre ligne indique la fin de la plage à pleine ouverture constante. La course mécanique du zoom se poursuit jusqu’à 137 mm.

### Q3.4
> [!INDICATION]
> Quelles parties de chaque écran occupent de l’espace dans l’image du mur assemblé ? Distinguer la fiche mécanique de la surface d’affichage utile.

#### Solution
On utilise les dimensions hors tout d’un écran, cadre inclus, soit 1 213 mm de large et 684 mm de haut (annexe 1a). Les quatre colonnes et trois rangées donnent

$$H_{\mathrm{mur}}=3\times684\ \mathrm{mm}$$

$$l_{\mathrm{mur}}=4\times1\,213\ \mathrm{mm}$$

**Le mur mesure 2,052 m de haut et 4,852 m de large.**

La cote de 2,1 m du schéma de réflexion est arrondie. La longueur de 5,6 m du plan d’implantation inclut du décor. La question demande les dimensions des douze appareils seuls.

### Q3.5
> [!INDICATION]
> Identifier la distance de l’objet dont on cherche maintenant l’image.

> [!INDICATION]
> Conserver le grandissement non arrondi pour le produit avec chacune des dimensions du mur en millimètres.

#### Solution
À la focale minimale, le mur se trouve à $L=7\,000\ \mathrm{mm}$. Pour $L$ très grand devant $f'$, la relation de la page 17 donne

$$\lvert\gamma\rvert\simeq\frac{f'}{L}$$

$$\lvert\gamma\rvert\simeq\frac{7{,}6}{7\,000}$$

On trouve **un grandissement absolu de $1{,}086\times10^{-3}$**. Il s’applique aux deux dimensions du mur.

$$H'=\lvert\gamma\rvert H_{\mathrm{mur}}$$

$$l'=\lvert\gamma\rvert l_{\mathrm{mur}}$$

L’image mesure **2,23 mm de haut et 5,27 mm de large**.

En isolant le grandissement dans la relation de conjugaison, on obtiendrait exactement, dans le modèle de la lentille mince,

$$\lvert\gamma\rvert=\frac{f'}{L-f'}$$

Soustraire 7,6 mm à 7 000 mm ne change ici le résultat que d’environ 0,11 %. L’approximation indiquée dans le sujet est adaptée.

### Q3.6
> [!INDICATION]
> Comparer les largeurs entre elles et les hauteurs entre elles. Vérifier également que l’axe de la caméra, dirigé vers la présentatrice, laisse de la place aux bords.

#### Solution
**Oui, les douze écrans tiennent dans l’image.** La largeur de 5,27 mm est inférieure aux 9,6 mm disponibles et la hauteur de 2,23 mm aux 5,4 mm du capteur. Le mur occupe environ **55 % de la largeur et 41 % de la hauteur**.

Avec un axe perpendiculaire au mur, les demi-champs à 7 m sont d’environ $4{,}8/\lvert\gamma\rvert$ horizontalement et $2{,}7/\lvert\gamma\rvert$ verticalement, soit 4,42 m et 2,49 m. Sur le plan, les deux extrémités du décor de 5,6 m sont à 3,6 m et 2 m de l’axe. En hauteur, les écarts entre l’axe à 1,6 m et les bords du mur sont d’environ 1,2 m et 0,9 m. Le décentrage reste compatible avec le cadrage.

## 4. Étude de la télécommande des projecteurs du plateau TV

**Rappel de cours.** Un canal DMX porte un octet. En associant deux canaux, on transmet un mot de 16 bits dont le premier octet porte les poids forts (HI) et le second les poids faibles (LO). Pour les calculs d’éclairement, on suppose une variation linéaire du minimum au maximum indiqués, avec les deux extrémités représentées.

### Q4.1
> [!INDICATION]
> Lire les repères HI et LO dans les lignes associées à « Color temperature CCT » du mode demandé.

#### Solution
En mode 2 du L7-TT (annexe 10), la température de couleur occupe **deux canaux DMX**, le **3 pour l’octet de poids fort** et le **4 pour l’octet de poids faible**.

Si les deux octets valent respectivement $a$ et $b$, le code de température transmis est $256a+b$. Ce mode permet donc un réglage fin de la même grandeur physique.

### Q4.2
> [!INDICATION]
> Compter les fonctions du tableau complet et le nombre d’octets consommés par chacune avant de considérer les quatre Fresnel.

#### Solution
En mode 2, chaque appareil utilise les canaux 1 et 2 pour l’intensité, 3 et 4 pour la température de couleur, 5 et 6 pour la correction vert-magenta. Pour quatre projecteurs commandés indépendamment,

$$n_{\mathrm{canaux}}=n_{\mathrm{projecteurs}}\times n_{\mathrm{fonctions}}\times n_{\mathrm{octets}}$$

$$n_{\mathrm{canaux}}=4\times3\times2$$

Il faut **24 canaux DMX**.

Un adressage possible sur une ligne libre consiste à réserver les canaux 1 à 6 pour F1, 7 à 12 pour F2, 13 à 18 pour F3 et 19 à 24 pour F4. Le numéro du premier canal de chaque plage devient l’adresse de départ de l’appareil.

### Q4.3
> [!INDICATION]
> Compter les combinaisons possibles, en incluant le mot dont tous les bits valent zéro.

#### Solution
Avec deux états indépendants pour chacun des $n$ bits, le nombre de mots est $2^n$. Pour un octet,

$$2^8=256$$

On dispose de **256 valeurs, de 0 à 255 inclus**.

Le dernier code d’un compteur partant de zéro est inférieur d’une unité au nombre de combinaisons. Cette différence intervient dès que l’on associe un éclairement à chaque code.

### Q4.4
> [!INDICATION]
> Numéroter les positions du mot binaire à partir de zéro, depuis la droite.

> [!INDICATION]
> Établir une proportion qui envoie le plus petit code et le plus grand code sur les deux extrémités du réglage.

#### Solution
Dans le mot **1000 0000**, seul le bit de poids $2^7$ est actif. Le code décimal est donc **128**. Avec 0 lx au code 0 et 1 000 lx au code 255, la loi linéaire donne

$$E(v)=E_{\max}\frac{v}{2^8-1}$$

$$E(128)=1\,000\frac{128}{255}\ \mathrm{lx}$$

On obtient **environ 502 lx**, soit pratiquement les **500 lx** demandés.

Le milieu exact de la plage correspondrait au code 127,5. Les codes 127 et 128 encadrent donc 500 lx à égale distance, vers 498 et 502 lx. L’approximation à mi-échelle donne directement 500 lx.

### Q4.5
> [!INDICATION]
> Chaque valeur possible de l’octet de poids fort peut être combinée avec toutes celles de l’octet de poids faible.

#### Solution
Avec deux octets indépendants pour la même fonction,

$$2^{16}=65\,536$$

On dispose de **65 536 valeurs, de 0 à 65 535 inclus**.

On retrouve le même dénombrement par le produit de 256 possibilités pour HI et de 256 possibilités pour LO. Le tableau du mode 2 confirme la valeur maximale du code.

### Q4.6
> [!INDICATION]
> Sur un axe gradué, compter les intervalles entre la première et la dernière valeur. Répartir l’étendue d’éclairement sur ces intervalles.

#### Solution
Quand seul le bit de poids faible change d’état, le code varie d’une unité en valeur absolue. Avec les bornes 0 et 1 000 lx incluses, le quantum vaut

$$q(n)=\frac{E_{\max}-E_{\min}}{2^n-1}$$

$$q_1=\frac{1\,000}{255}\ \mathrm{lx}$$

$$\boxed{q_1\simeq3{,}92\ \mathrm{lx}}$$

$$q_2=\frac{1\,000}{65\,535}\ \mathrm{lx}$$

$$\boxed{q_2\simeq0{,}0153\ \mathrm{lx}}$$

Un exemple sur 2 bits permet de vérifier ce décompte. Les quatre codes 0, 1, 2 et 3 délimitent trois intervalles. On applique le même raisonnement aux deux résolutions de la console.

> [!PIEGE]
> La convention qui divise la pleine échelle par le nombre de codes donne 3,906 lx et 0,01526 lx. Ici, les tableaux du constructeur associent explicitement le code maximal à 100 %, d’où le choix des intervalles entre bornes.

### Q4.7
> [!INDICATION]
> Traduire le pourcentage en lux autour du niveau de travail. Comparer ce seuil au plus grand des deux pas.

#### Solution
Au niveau de 500 lx, le seuil de discrimination donné est

$$\Delta E_{\mathrm{seuil}}=0{,}05\,E$$

$$\Delta E_{\mathrm{seuil}}=25\ \mathrm{lx}$$

Le pas de 3,92 lx en 8 bits est déjà inférieur à 25 lx. **Le passage à 16 bits n’apporte pas de gain perceptible pour un pas de réglage autour de 500 lx selon le critère fourni.**

Le pas de 8 bits représente environ 0,78 % de 500 lx. Le même pas représenterait une proportion plus importante à très faible éclairement. La conclusion porte donc sur le niveau et le seuil précisés par le sujet.

## Bilan

**Le mur et les caméras.** La compensation vaut 6 pixels par joint. Les écrans et les sources sont accordés à 3 200 K. Le Canon 17× répond aux deux cadrages de la caméra 2. La consigne pratique de $f/8$ conduit à environ 1 060 lx.

**Le plateau.** À 4 m sous 30°, le L7-TT fournit environ 1 200 lx. La puissance maximale cumulée donnée par l’inventaire atteint 15,87 kW, soit au moins cinq départs dans le modèle retenu.

**La vérification physique.** Le blanc corrigé à 414 cd/m² correspond à environ 1 444 lx sur la feuille blanche. Le projecteur P reste hors du champ réfléchi. Le zoom de la caméra 4 permet le gros plan et le plan large. Autour de 500 lx, le pas de commande sur 8 bits est inférieur au seuil visuel indiqué.

**Trois contrôles à refaire sans aide**

- **Sur le plan**, retrouver les deux directions qui imposent le champ de la caméra 2, puis identifier le mur situé derrière la personne pour chaque axe. Un changement de caméra peut changer la cote utile, même si le point reste sur le visage.
- **En photométrie**, préciser la grandeur maintenue constante avant de calculer. À exposition constante, l’éclairement croît avec le carré du nombre d’ouverture. À faisceau fixe, il décroît avec le carré de la distance. Pour une feuille lambertienne, sa luminance est proportionnelle à l’éclairement reçu.
- **Sur la console**, retrouver la ligne du modèle, le mode, la fonction et son canal relatif. Séparer une table de choix par plages, comme celle des gélatines, d’une commande continue quantifiée, comme celle du gradateur.

**Pour la relecture**, vérifier les unités des surfaces actives et des boîtiers, les bornes de chaque réglage et le sens des arrondis. Sur les documents-réponses, contrôler les cinq points du diagramme CIE et les deux branches du trajet de chaque rayon limite.
