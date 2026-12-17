# Bac technologique ST2S — Épreuves écrites de spécialité hors mathématiques — st2s chimie biologie et physiopathologie humaines 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/afb0473c26a4081add1973eb2cf9e679ce3cee40#diff-a82d0d2673bb281bf1f34439585b7cb15d2b7e0b1f88a4f9c7eb9172e345f8c2) |

## Présentation du sujet

L’épreuve du 20 mars 2023 dure quatre heures et porte sur le suivi médical en périnatalité. Le sujet prévoit deux copies. Consacrez environ une heure à la chimie (coefficient 3) et trois heures à la biologie et physiopathologie humaines (coefficient 13). Les pages 7 et 17 sont les annexes à rendre avec les copies correspondantes.

Le Doppler, l’échographie et le titrage mobilisent des calculs courts. Écrivez les expressions littérales et vérifiez les unités avant de comparer une mesure à l’intervalle fourni. En biologie, les questions de vocabulaire et de lecture de tableau se traitent rapidement. Gardez du temps pour la traduction des séquences, l’échiquier de croisement et la synthèse du cas de Mme J. Pour les questions qui demandent une justification, appuyez-vous sur un repère, une valeur ou un lien de parenté précis.

## Partie Chimie — Suivi de la grossesse

Le premier exercice porte sur la propagation et la réflexion des ultrasons. Le deuxième associe un dosage par titrage et la lecture d’une formule topologique. Les deux exercices sont indépendants.

## Exercice 1 — Suivi de grossesse par échographie

L’exercice utilise deux mesures indépendantes, le décalage de fréquence dans un vaisseau et le délai entre deux échos au niveau de la tête du fœtus.

## Partie 1 — Suivi de l’écoulement sanguin par échographie Doppler

**Rappel de cours.** En échographie Doppler, le mouvement du réflecteur peut modifier la fréquence de l’onde reçue par la sonde. Dans la configuration étudiée, l’écart de fréquence mesuré permet de remonter à la vitesse du réflecteur.

### Q1

> [!INDICATION]
> Repérez, dans la légende de la formule du document 2, à quoi correspond la vitesse $v$.

#### Solution

Les réflecteurs en mouvement sont les **globules rouges**, ou hématies. Ils sont entraînés par l’écoulement sanguin. Le retour de l’onde vers la sonde après réflexion sur ces cellules produit le signal Doppler étudié.

### Q2

> [!INDICATION]
> Partez de la sonde, qui émet et reçoit. Repérez le sens des deux flèches de propagation et l’objet sur lequel elles se rejoignent.

#### Solution

Dans le **cadre supérieur**, inscrire **onde ultrasonore émise** ($f_e$). La flèche du haut part de la sonde vers la droite. Dans le **cadre inférieur gauche**, inscrire **onde ultrasonore réfléchie** ($f_r$). La flèche du bas repart vers la sonde. Dans le **cadre inférieur droit**, inscrire **globule rouge**. Le disque gris dans l’artère représente la cellule qui réfléchit l’onde incidente.

### Q3

> [!INDICATION]
> Dans la relation du document 2, commencez par faire passer la célérité $c$ de l’autre côté de l’égalité. Isolez ensuite $v$.

#### Solution

Le modèle du document 2 est

$$\Delta f=\frac{2f_e v}{c}$$

On multiplie les deux membres par $c$, puis on les divise par $2f_e$.

$$\boxed{v=\frac{c\,\Delta f}{2f_e}}$$

Le rapport de fréquences est sans unité. L’expression donne donc une vitesse dans la même unité que $c$.

### Q4

> [!INDICATION]
> Remplacez les grandeurs dans l’expression de Q3. Les deux fréquences sont déjà en hertz.

#### Solution

On utilise $c=1540\,\mathrm{m\cdot s^{-1}}$. Le document donne $3{,}9\times 10^3$ Hz pour le décalage et $4{,}5\times 10^6$ Hz pour la fréquence émise.

$$v=\frac{1540\times 3{,}9\times 10^3}{2\times 4{,}5\times 10^6}\,\mathrm{m\cdot s^{-1}}$$

$$\boxed{v\simeq 0{,}67\,\mathrm{m\cdot s^{-1}}}$$

Le résultat arrondi à deux chiffres significatifs est la vitesse d’écoulement dans l’artère du cordon ombilical étudiée.

### Q5

> [!INDICATION]
> Exprimez la vitesse trouvée et les deux bornes de référence dans la même unité.

#### Solution

Un mètre vaut 100 cm. La vitesse de $0{,}67\,\mathrm{m\cdot s^{-1}}$ correspond donc à $67\,\mathrm{cm\cdot s^{-1}}$. La valeur est comprise entre 55 et 90 cm·s⁻¹. **L’écoulement mesuré se situe dans l’intervalle normal.**

## Partie 2 — L’échographie

**Rappel de cours.** La distance parcourue à célérité constante est le produit de la célérité par la durée de propagation. Pour un écho, cette durée inclut le trajet vers l’interface réfléchissante et le trajet de retour à la sonde.

### Q6

> [!INDICATION]
> Comparez les trajets des deux échos. La partie du parcours située entre la sonde et la face proche est commune aux deux.

> [!INDICATION]
> Comptez le nombre de traversées supplémentaires de la tête pour l’écho de la face éloignée. Convertissez ensuite les microsecondes en secondes.

#### Solution

Soit $d$ la distance entre la sonde et la face proche de la tête. Le premier écho correspond à une distance parcourue de $2d$. Le deuxième est réfléchi à une distance $d+D_b$ et parcourt donc $2(d+D_b)$. La différence de trajet est de $2D_b$, un diamètre supplémentaire à l’aller et un au retour.

$$c\,\Delta t=2D_b$$

$$D_b=\frac{c\,\Delta t}{2}$$

L’écart de temps de 65 µs vaut $65\times 10^{-6}\,\mathrm s$.

$$D_b=\frac{1540\times 65\times 10^{-6}}{2}\,\mathrm{m}$$

$$\boxed{D_b\simeq 50\,\mathrm{mm}}$$

> [!METHODE]
> Un retard entre deux échos donne une différence de trajets aller-retour. La division par deux donne la distance entre les deux interfaces réfléchissantes sur le trajet de l’onde.

### Q7

> [!INDICATION]
> Utilisez l’intervalle correspondant à la semaine d’aménorrhée indiquée et vérifiez l’unité de la mesure.

#### Solution

Le diamètre bipariétal d’environ 50 mm est compris entre 46 et 57 mm, les valeurs de référence à 21 semaines d’aménorrhée. **Sur le seul critère du diamètre bipariétal, l’examen ne fait pas suspecter de retard de croissance.**

## Exercice 2 — Grossesse et ostéoporose

**Rappel de cours.** La concentration en quantité de matière exprime des moles par litre. La concentration en masse exprime des grammes par litre. La masse molaire, exprimée en grammes par mole, relie ces deux grandeurs. Dans la seconde partie de l’exercice, la formule topologique permet de repérer les liaisons du squelette carboné et les groupes contenant des hétéroatomes.

### Q1

> [!INDICATION]
> Lisez les coefficients stœchiométriques des deux réactifs dans l’équation du document 1.

#### Solution

L’équation support du titrage est

$$\mathrm{Ca}^{2+}_{(\mathrm{aq})}+\mathrm{Y}^{4-}_{(\mathrm{aq})}\longrightarrow\mathrm{CaY}^{2-}_{(\mathrm{aq})}$$

À l’équivalence, repérée ici par le changement de couleur, l’EDTA versé a réagi avec la totalité des ions calcium du prélèvement. Un ion EDTA est consommé pour chaque ion calcium.

$$\boxed{n_1=n_{2E}}$$

### Q2

> [!INDICATION]
> Exprimez les deux quantités de matière de Q1 en utilisant la concentration et le volume de chaque solution.

> [!INDICATION]
> Le volume côté calcium est celui de l’eau minérale prélevée. Côté EDTA, prenez le volume versé au changement de couleur.

#### Solution

La quantité de calcium contenue dans le prélèvement est le produit de la concentration de l’eau minérale par $V_1$. On l’égale à la quantité d’EDTA apportée dans le volume $V_{2E}$.

$$[\mathrm{Ca}^{2+}]V_1=[\mathrm{Y}^{4-}]V_{2E}$$

On divise par $V_1$.

$$[\mathrm{Ca}^{2+}]=[\mathrm{Y}^{4-}]\frac{V_{2E}}{V_1}$$

Les deux volumes sont exprimés en millilitres. Leur quotient a la même valeur si on les exprime tous les deux en litres.

$$[\mathrm{Ca}^{2+}]=2{,}00\times 10^{-2}\times\frac{14{,}6}{25{,}0}\,\mathrm{mol\cdot L^{-1}}$$

Le calcul donne $0{,}01168\,\mathrm{mol\cdot L^{-1}}$ avant arrondi.

$$\boxed{[\mathrm{Ca}^{2+}]\simeq 1{,}2\times 10^{-2}\,\mathrm{mol\cdot L^{-1}}}$$

> [!METHODE]
> Le volume $V_1$ correspond à l’échantillon dont on cherche la concentration initiale. Le rapport de volumes issu de l’équivalence suffit ici au calcul. Gardez des chiffres intermédiaires pour les questions suivantes.

### Q3

> [!INDICATION]
> Cherchez l’opération qui permet de passer de mol·L⁻¹ à g·L⁻¹ à l’aide de la masse molaire.

#### Solution

La concentration en masse est le quotient de la masse de calcium par le volume d’eau. En écrivant la masse comme produit de la masse molaire et de la quantité de matière, on trouve

$$C_m=M(\mathrm{Ca})[\mathrm{Ca}^{2+}]$$

On utilise la concentration calculée avant arrondi pour conserver la précision des données.

$$C_m=40{,}0\times 0{,}01168\,\mathrm{g\cdot L^{-1}}$$

$$\boxed{C_m\simeq 0{,}467\,\mathrm{g\cdot L^{-1}}}$$

### Q4

> [!INDICATION]
> Un litre fournit la masse de calcium trouvée en Q3. Écrivez la masse de calcium apportée par un volume quelconque et isolez ce volume.

#### Solution

Dans le modèle de la question, les 1,2 g de calcium doivent être fournis par cette seule eau minérale.

$$m=C_m V$$

$$V=\frac{m}{C_m}$$

$$V\simeq\frac{1{,}2}{0{,}4672}\,\mathrm{L}$$

$$\boxed{V\simeq 2{,}6\,\mathrm{L}}$$

### Q5

> [!INDICATION]
> Repérez, sur la formule du document 2, la branche dont les atomes sont écrits explicitement. Identifiez le groupe et la fonction qu’il caractérise.

#### Solution

Le fragment noté « HO » dans le document est lié au squelette par l’oxygène. Il correspond à un **groupe hydroxyle** $-\mathrm{OH}$. Puisqu’il est lié à un carbone saturé, il caractérise la fonction **alcool**.

### Q6

> [!INDICATION]
> Comparez la taille de la portion hydrocarbonée à la place occupée par le groupe polaire dans la molécule.

#### Solution

La vitamine D₃ possède un groupe hydroxyle polaire, qui peut interagir avec l’eau. Le reste de la molécule est formé de cycles carbonés et d’une longue chaîne hydrocarbonée. Cette partie apolaire est largement majoritaire et la molécule interagit favorablement avec les corps gras. **La vitamine D₃ est liposoluble.**

### Q7

> [!INDICATION]
> Comparez les quantités de vitamine D₃ en UI. Utilisez ce rapport pour calculer d’abord un volume d’huile.

> [!INDICATION]
> Utilisez la contenance d’une cuillère donnée dans le sujet. Pour le commentaire, relisez aussi la composition de l’huile en vitamine A.

#### Solution

Pour la même vitamine, le rapport des quantités en UI donne le facteur de proportionnalité entre les volumes d’huile. Le volume $V_0$ de 110 mL fournit une quantité $D_0$ de 10 000 UI. Le volume recherché fournit la quantité $D_{\mathrm{amp}}$ de 50 000 UI.

$$V_{\mathrm{huile}}=V_0\frac{D_{\mathrm{amp}}}{D_0}$$

$$V_{\mathrm{huile}}=110\times\frac{50\,000}{10\,000}\,\mathrm{mL}$$

$$V_{\mathrm{huile}}=550\,\mathrm{mL}$$

Si $V_{\text{cuillère}}$ est la contenance fixée à 2 mL par l’énoncé, le nombre de cuillères est donné par

$$N=\frac{V_{\mathrm{huile}}}{V_{\text{cuillère}}}$$

$$\boxed{N=275}$$

Ce volume dépasse un demi-litre. Il apporterait aussi cinq fois les 100 000 UI de vitamine A indiquées pour 110 mL, soit **500 000 UI de vitamine A**. **Cette huile est donc inadaptée comme substitut à l’ampoule prescrite.**

## Partie Biologie et physiopathologie humaines — Diagnostic, suivi de grossesse et dépistage néonatal

Le dossier suit Mme J. du test de grossesse au dépistage de la phénylcétonurie chez son enfant. Il demande de relier chaque examen à une question précise, puis de justifier les conclusions à partir des documents.

## 1. Diagnostic de la grossesse

**Rappel de cours.** Une glande ou un tissu endocrine libère un messager dans le sang. L’identification d’un signal hormonal suppose de retrouver son lieu de production, sa voie de transport et sa cible.

### Q1.1

> [!INDICATION]
> Reprenez les deux expressions soulignées dans le paragraphe d’introduction. Pour les urines, l’information concerne le volume émis.

#### Solution

- **Fatigue intense** → **asthénie**, sensation de fatigue ou de faiblesse importante.
- **Urines abondantes** → **polyurie**, augmentation du volume d’urine émis sur une durée donnée.

> [!PIEGE]
> Pour distinguer polyurie et pollakiurie, repérez la grandeur qui augmente. La polyurie concerne le volume total d’urine et la pollakiurie le nombre de mictions.

### Q1.2

> [!INDICATION]
> Isolez les éléments qui donnent le sens de chaque terme en gras. Un même mot peut renseigner sur un organe et sur le type de tissu qui le compose.

#### Solution

**Aménorrhée** se décompose en **a-**, absence, **mén(o)-**, règles, et **-rrhée**, écoulement. C’est l’**absence de règles**. Elle fait partie des signes évoquant une grossesse dans le cas de Mme J.

**Myomètre** se décompose en **myo-**, muscle, et **-mètre**, utérus. C’est la **couche musculaire de la paroi utérine**, qui assure les contractions de l’utérus. L’endomètre est la muqueuse qui tapisse sa cavité.

### Q1.3

> [!INDICATION]
> Utilisez la colonne vertébrale pour orienter le dessin. Placez l’utérus entre les organes digestif et urinaire visibles sur la coupe.

> [!INDICATION]
> Suivez le conduit qui relie l’utérus au pavillon de la trompe. La note sous le schéma donne un indice pour le repère 3.

#### Solution

| Repère du document 1 | Annotation | Indice de position sur la coupe |
|---|---|---|
| 1 | **Rectum** | En arrière de l’utérus et du vagin, vers la colonne vertébrale. |
| 2 | **Trompe utérine** | Conduit prolongé par le pavillon. |
| 3 | **Ovaire** | Organe partiellement masqué par le pavillon. |
| 4 | **Corps de l’utérus** | Partie supérieure de l’utérus, dont la flèche montre la paroi musculaire. |
| 5 | **Col de l’utérus** | Partie inférieure et rétrécie qui débouche dans le vagin. |
| 6 | **Vessie** | Organe situé en avant de l’utérus et du vagin. |
| 7 | **Vagin** | Conduit situé sous le col utérin. |

Le bassin est vu de profil et le dessin montre les rapports entre l’avant et l’arrière du bassin. Il s’agit d’une **coupe sagittale**.

### Q1.4

> [!INDICATION]
> Placez séparément la rencontre des gamètes, l’implantation de l’embryon et la transformation du follicule après l’ovulation.

#### Solution

La **fécondation** se fait dans la **trompe utérine**, le plus souvent dans son ampoule. L’embryon progresse ensuite vers la cavité utérine. Il se fixe dans l’**endomètre** lors de la **nidation**. Le **corps jaune** se développe dans l’**ovaire**, à l’emplacement du follicule qui a libéré l’ovocyte.

### Q1.5

> [!INDICATION]
> Lisez le début et la fin de la bande d’activité du corps jaune. Repérez la période où le placenta devient totalement fonctionnel.

> [!INDICATION]
> Comparez ensuite l’évolution de l’hCG et celle de la progestérone après le pic d’hCG. Demandez-vous quelle structure peut assurer la sécrétion de progestérone après la fin de l’activité du corps jaune.

#### Solution

Au début de la grossesse, l’hCG sécrétée par le tissu à l’origine du placenta maintient le corps jaune. Celui-ci sécrète la progestérone nécessaire au maintien de l’endomètre. La courbe d’hCG atteint un maximum vers 9 semaines d’aménorrhée, puis descend. Le document 2 situe le début du fonctionnement complet du placenta autour de 12 semaines d’aménorrhée et la fin de l’activité du corps jaune autour de 16 semaines. Il y a donc un recouvrement de leurs périodes d’activité.

La courbe de progestérone continue de monter après 16 semaines, alors que le corps jaune a cessé son activité. **Le placenta a progressivement pris le relais du corps jaune pour la sécrétion de progestérone.**

> [!METHODE]
> Reliez les tendances des concentrations aux périodes d’activité des organes. La valeur utile du graphique est ici la chronologie en abscisse, puisque l’ordonnée est exprimée en unités arbitraires.

### Q1.6

> [!INDICATION]
> Recherchez le tissu qui produit l’hCG, le milieu par lequel elle circule et les cellules sur lesquelles elle agit.

#### Solution

Une **hormone** est une molécule messagère sécrétée par des cellules endocrines dans le sang. Elle atteint des cellules cibles à distance et modifie leur activité.

Après la nidation, le tissu placentaire en développement libère l’hCG dans le **sang maternel**. L’hormone atteint le **corps jaune** ovarien et stimule la sécrétion de progestérone par ses cellules. Elle remplit donc les critères de la définition.

### Q1.7

> [!INDICATION]
> Reliez la circulation du sang maternel à l’organe qui forme l’urine. Indiquez comment la substance recherchée arrive jusqu’à cet organe.

#### Solution

L’hCG est d’abord libérée dans le **sang maternel** par le placenta. Elle atteint les **reins** par la circulation. Les reins filtrent le plasma au niveau des glomérules. Le filtrat est ensuite modifié par les tubules rénaux lors de la formation de l’urine définitive. Une partie de l’hCG circulante est éliminée par cette voie. **Le test urinaire reconnaît des formes d’hCG présentes dans l’urine.**

### Q1.8

> [!INDICATION]
> Testez la valeur mesurée dans chaque intervalle du tableau. Plusieurs lignes peuvent convenir.

> [!INDICATION]
> Reliez le recouvrement des intervalles au fait que la concentration d’hCG évolue au cours de la grossesse.

#### Solution

Le dosage révèle **4 300 mUI·mL⁻¹ d’hCG** dans le plasma. Cette valeur est compatible avec des concentrations usuelles de grossesse et confirme le résultat du test urinaire dans le cas présenté.

| Période compatible (semaines d’aménorrhée) | Concentrations usuelles (mUI·mL⁻¹) |
|---|---:|
| 5 à 6 | 850 à 20 800 |
| 6 à 7 | 4 000 à 100 200 |
| 16 à 29 | 1 400 à 53 000 |
| 29 à 41 | 940 à 60 000 |

Une même concentration peut être observée en début de grossesse, lorsque l’hCG augmente, et plus tard, lorsque la concentration est redescendue. La dispersion des valeurs usuelles accroît le recouvrement des intervalles. **Un dosage isolé d’hCG confirme ici la grossesse mais ne la date pas avec précision.** L’échographie de datation fournit une mesure de la taille de l’embryon qui peut être comparée à des références.

### Q1.9

> [!INDICATION]
> Décrivez successivement ce que la sonde envoie, ce qui se passe aux interfaces tissulaires et ce que la sonde reçoit.

#### Solution

La sonde émet des impulsions **ultrasonores**. Quand les ultrasons rencontrent une interface entre deux milieux, une partie de l’onde est réfléchie. La sonde reçoit ces **échos**. Le temps d’aller-retour, associé à la célérité des ultrasons, permet de calculer la distance jusqu’aux interfaces. L’intensité des différents échos permet de former les contrastes de l’image.

### Q1.10

> [!INDICATION]
> Identifiez la nature de l’onde utilisée dans chaque examen et indiquez laquelle peut ioniser la matière vivante.

#### Solution

L’échographie repose sur des **ultrasons**, des ondes mécaniques **non ionisantes**. Dans les conditions diagnostiques usuelles, elle permet l’observation de l’embryon sans risque lié à une irradiation ionisante. La radiographie emploie des **rayons X**, qui peuvent ioniser la matière. Une irradiation peut provoquer des lésions de l’ADN dans les cellules de l’embryon. Ses effets dépendent notamment de la dose reçue et du stade de développement.

## 2. Suivi de la grossesse

**Rappel de cours.** Les échanges par diffusion sont favorisés par une grande surface, une faible distance à franchir et le maintien d’un gradient de part et d’autre de la surface. Dans le document 4, le gradient de chaque gaz se lit à partir de sa pression partielle.

### Q2.1

> [!INDICATION]
> Suivez les circulations maternelle et fœtale jusqu’aux villosités. Identifiez sur le document les éléments qui déterminent la surface d’échange et la distance entre les deux sangs.

#### Solution

Le sang maternel arrive par l’artère utérine et circule autour des **villosités placentaires** avant de rejoindre la veine utérine. Les capillaires fœtaux cheminent à l’intérieur de ces villosités. Les nombreuses villosités augmentent la **surface de contact entre les tissus d’échange et le sang maternel**. La **barrière placentaire**, d’environ 3 µm sur le schéma, maintient les deux circulations séparées tout en laissant une faible distance de diffusion. Les débits sanguins amènent de nouvelles substances à échanger de chaque côté.

### Q2.2

> [!INDICATION]
> Repérez les vaisseaux du document 4 dont le sang présente la pression partielle de dioxygène la plus élevée.

#### Solution

Le sang hématosé a ici une pression partielle d’O₂ de 14 kPa et une pression partielle de CO₂ de 5,1 kPa. Le sang moins oxygéné présente le profil inverse, avec 5 kPa pour l’O₂ et 6,5 kPa pour le CO₂.

| Circulation | Vaisseau | Sang |
|---|---|---|
| Maternelle | Artère utérine | **Hématosé** |
| Maternelle | Veine utérine | **Non hématosé** |
| Fœtale | Artère ombilicale | **Non hématosé** |
| Fœtale | Veine ombilicale | **Hématosé** |

> [!PIEGE]
> Le nom du vaisseau indique la direction du flux par rapport au cœur. L’artère ombilicale conduit le sang du cœur fœtal vers le placenta et la veine ombilicale ramène le sang oxygéné vers le fœtus.

### Q2.3

> [!INDICATION]
> Comparez pour chaque gaz sa pression partielle dans les deux sangs qui arrivent au placenta. Déduisez le sens de diffusion à partir de la valeur la plus élevée.

#### Solution

Le **dioxygène** diffuse **du sang maternel vers le sang fœtal**. À l’arrivée des deux sangs au placenta, sa pression partielle est de 14 kPa dans l’artère utérine et de 5 kPa dans l’artère ombilicale. Après les échanges, le sang de la veine ombilicale est enrichi en O₂.

Le **dioxyde de carbone** diffuse **du sang fœtal vers le sang maternel**. Sa pression partielle à l’arrivée est de 6,5 kPa dans l’artère ombilicale et de 5,1 kPa dans l’artère utérine. Le sang de la veine utérine est enrichi en CO₂ après les échanges. Les deux observations concordent avec une diffusion de chaque gaz selon son propre gradient.

### Q2.4

> [!INDICATION]
> Suivez le monoxyde de carbone de la fumée jusqu’au sang maternel, puis appuyez-vous sur le document 5 pour examiner ce qui se passe côté fœtal.

> [!INDICATION]
> Dans la chaîne de conséquences, distinguez la baisse de l’oxygénation des deux sangs de l’effet final sur les tissus du fœtus.

#### Solution

Le CO inhalé passe dans le sang de la mère et se fixe à l’hémoglobine. Cette fixation forme de la carboxyhémoglobine et diminue la capacité du sang maternel à transporter le dioxygène. On parle ici d’**hypoxémie maternelle** au sens d’une diminution du contenu du sang en O₂. Même si la pression partielle d’O₂ reste normale, le sang maternel peut alors céder moins d’O₂ au sang fœtal à travers le placenta. Le CO passe aussi la barrière placentaire. En se liant à l’hémoglobine fœtale, il contribue à l’**hypoxémie fœtale**. La quantité de dioxygène apportée aux cellules du fœtus diminue. Cette **hypoxie fœtale** peut entraîner un ralentissement de la croissance et perturber le développement.

### Q2.5

> [!INDICATION]
> Lisez les éléments qui passent de la mère au fœtus dans le document 5. Choisissez trois expositions liées à des comportements que Mme J. peut modifier.

#### Solution

- **Arrêter de fumer.** Le CO et la nicotine traversent le placenta. Le CO diminue notamment le transport du dioxygène jusqu’aux tissus fœtaux.
- **S’abstenir de boire de l’alcool.** L’alcool consommé par la mère peut passer dans le sang fœtal et perturber le développement de l’enfant.
- **Demander un avis médical avant de prendre un médicament.** Le document indique que des médicaments peuvent atteindre le fœtus. L’avis médical permet d’adapter la prise d’un médicament à la grossesse.

### Q2.6

> [!INDICATION]
> Pour chaque terme, repérez la substance, le milieu où elle est mesurée et le préfixe éventuel qui indique une quantité excessive.

#### Solution

| Terme | Décomposition | Définition |
|---|---|---|
| **Hyperglycémie** | **hyper-** (excès), **glyc-** (glucose), **-émie** (sang) | Concentration sanguine de glucose supérieure à la valeur normale. « À jeun » précise les conditions du dosage. |
| **Glycosurie** | **glycos-** (glucose), **-urie** (urine) | Présence de glucose dans les urines. |
| **Hypercholestérolémie** | **hyper-** (excès), **cholestérol** (substance dosée), **-émie** (sang) | Concentration sanguine de cholestérol supérieure à la valeur normale. |

### Q2.7

> [!INDICATION]
> Comparez chaque mesure au seuil de la même ligne. Vérifiez ensuite combien de dépassements l’énoncé exige pour retenir le diagnostic.

#### Solution

L’HGPO consiste à mesurer la glycémie au début de l’épreuve à jeun, puis à 60 et 120 minutes après une prise orale de 75 g de glucose. Les seuils fournis valent pour le test effectué de 24 à 28 semaines d’aménorrhée.

| Moment | Glycémie de Mme J. (g·L⁻¹) | Seuil (g·L⁻¹) | Résultat |
|---|---:|---:|---|
| Début du test à jeun | 1,32 | 0,92 | Dépassement |
| 60 min | 2,10 | 1,80 | Dépassement |
| 120 min | 1,03 | 1,53 | Dans les valeurs de référence |

La mesure à 120 minutes est inférieure à son seuil. Le critère posé par le sujet est satisfait dès un dépassement, et le test en montre deux. **Ces résultats confirment le diabète gestationnel de Mme J.**

### Q2.8

> [!INDICATION]
> Demandez-vous quel résultat d’insulinémie on attendrait si les cellules bêta sécrétrices d’insuline étaient détruites. Comparez-le à la donnée du sujet.

#### Solution

Les cellules bêta des îlots de Langerhans sécrètent l’insuline. L’hormone fait baisser la glycémie en favorisant l’utilisation ou le stockage du glucose par ses tissus cibles. Si les cellules bêta étaient détruites, l’insulinémie diminuerait. Or, dans le cas étudié, elle est comparable à celle d’une personne en bonne santé alors que la glycémie reste trop élevée. L’**insulinorésistance** explique cette association. Les cellules cibles répondent moins bien à l’insuline et le glucose est insuffisamment retiré de la circulation.

## 3. Dépistage néonatal et ses conséquences

**Rappels de cours.** Les nutriments absorbés par les capillaires intestinaux rejoignent le foie par la veine porte hépatique. Pour étudier l’effet d’une mutation sur une protéine, on distingue la transcription, qui fournit un ARN messager complémentaire du brin transcrit, et la traduction, qui associe les codons de cet ARN à une séquence d’acides aminés.

### Q3.1

> [!INDICATION]
> Repérez le vaisseau qui relie l’intestin grêle au foie. Cherchez la veine qui ramène le sang de la partie basse du corps au cœur.

> [!INDICATION]
> Passez par la petite circulation avant de suivre une artère de la grande circulation jusqu’à l’encéphale.

#### Solution

La phénylalanine absorbée à travers la paroi de l’intestin grêle rejoint les **capillaires intestinaux**. Pour tracer les flèches sur le document 7, partir de ces capillaires et suivre le sang dans l’ordre suivant.

1. **Portion digestive.** Intestin grêle → veine porte hépatique → foie.
2. **Retour veineux.** Foie → veines hépatiques → veine cave inférieure → oreillette droite → ventricule droit.
3. **Circulation pulmonaire.** Ventricule droit → artère pulmonaire → capillaires pulmonaires → veines pulmonaires → oreillette gauche.
4. **Circulation vers l’encéphale.** Oreillette gauche → ventricule gauche → aorte → artère carotide → capillaires de l’encéphale.

Chez l’enfant atteint, le foie ne transforme qu’insuffisamment la phénylalanine. Une quantité excessive circule jusqu’à l’**encéphale**, où elle passe du sang au tissu nerveux et s’accumule.

### Q3.2

> [!INDICATION]
> Vérifiez l’orientation du brin fourni. Écrivez sous chaque base la base complémentaire de l’ARN, en tenant compte de l’uracile.

> [!INDICATION]
> Le fragment commence au nucléotide 829. Comptez les triplets complets qui le précèdent, puis lisez les codons de l’ARNm avec le tableau fourni.

#### Solution

Le sujet fournit le **brin transcrit** d’ADN, écrit de 3′ vers 5′. L’ARNm complémentaire se lit de 5′ vers 3′. Face à A, T, G et C de l’ADN matrice, on place respectivement U, A, C et G dans l’ARNm.

Les 828 bases qui précèdent le fragment forment exactement 276 triplets. On peut donc commencer le découpage en codons dès la première base fournie. Le code génétique donne, pour chaque triplet d’ARNm du fragment, l’acide aminé incorporé.

| Allèle | Brin transcrit (3′ → 5′) | Codons de l’ARNm (5′ → 3′) | Peptide (N-terminal → C-terminal) |
|---|---|---|---|
| Non muté | ATA TGG GGG CTT GGA CTG | UAU ACC CCC **GAA** CCU GAC | **Tyr–Thr–Pro–Glu–Pro–Asp** |
| Muté | ATA TGG GGG TTT GGA CTG | UAU ACC CCC **AAA** CCU GAC | **Tyr–Thr–Pro–Lys–Pro–Asp** |

> [!METHODE]
> Lisez par exemple la ligne U, la colonne A puis la troisième base U pour traduire le premier codon UAU. Appliquez ensuite la même lecture à chaque codon, en conservant l’ordre des acides aminés.

### Q3.3

> [!INDICATION]
> Comparez les peptides position par position. Reliez la modification observée au rôle métabolique de l’enzyme donné dans le sujet.

#### Solution

Une substitution au nucléotide 838 du brin transcrit change le triplet CTT en TTT. L’ARNm contient donc AAA à la place de GAA au quatrième codon du fragment. Il s’agit d’une **mutation faux-sens**. Elle remplace le glutamate **Glu** par la lysine **Lys**, tout en conservant le nombre d’acides aminés dans le fragment.

Le changement d’une chaîne latérale acide en une chaîne latérale basique peut modifier les interactions au sein de la protéine et perturber son activité. Chez l’enfant atteint, l’activité de la **phénylalanine hydroxylase** est insuffisante pour convertir la phénylalanine en tyrosine à un rythme normal. **La phénylalanine s’accumule.**

### Q3.4

> [!INDICATION]
> Repérez le phénotype d’IV1 et celui de ses deux parents. Que peut-on déduire de l’expression de l’allèle chez des parents qui le transmettent ?

#### Solution

Le document 8 représente IV1 par un cercle noir. Cette fille atteinte est issue de III3 et III4, dont les symboles blancs correspondent à des individus en bonne santé. Dans le modèle de transmission du sujet, un allèle dominant s’exprimerait chez un parent qui le porte. Ici les parents peuvent transmettre l’allèle de la maladie tout en restant en bonne santé. **L’allèle est récessif.**

### Q3.5

> [!INDICATION]
> Pour tester une transmission liée aux chromosomes sexuels, utilisez le sexe d’IV1 et le phénotype du parent qui lui transmet nécessairement son chromosome X paternel.

#### Solution

Une fille atteinte exclut la localisation du gène sur le chromosome Y. Si le gène était situé sur le chromosome X, il faudrait deux allèles mutés pour que la fille IV1 exprime une maladie récessive. L’un d’eux devrait se trouver sur le chromosome X transmis par son père III3. Or celui-ci ne possède qu’un X et serait alors atteint, alors que le symbole du document le montre en bonne santé. **Le gène étudié est porté par un autosome.**

### Q3.6

> [!INDICATION]
> Partez du génotype imposé par la maladie chez IV1. Remontez ensuite à l’allèle fourni par chaque parent et utilisez leur phénotype.

#### Solution

On note **$A$** l’allèle sauvage et **$a$** l’allèle muté récessif. Comme IV1 exprime la maladie, elle possède deux exemplaires de l’allèle muté et son génotype est **$a/a$**. Chacun de ses parents lui a transmis un allèle $a$. Leur phénotype sain montre qu’ils possèdent aussi un allèle $A$. **III3 et III4 sont donc tous deux hétérozygotes $A/a$.**

### Q3.7

> [!INDICATION]
> Placez les gamètes possibles du père en lignes et ceux de la mère en colonnes. Indiquez de quelle combinaison d’allèles dépend le phénotype atteint.

#### Solution

Chaque parent hétérozygote transmet soit $A$, soit $a$, avec une probabilité d’une chance sur deux pour chacun. La fécondation associe un gamète paternel et un gamète maternel.

| Gamètes de III3 ↓ / de III4 → | $A$ | $a$ |
|---|---|---|
| $A$ | $A/A$ (sain) | $A/a$ (sain) |
| $a$ | $A/a$ (sain) | **$a/a$ (atteint)** |

Les quatre cases ont la même probabilité. Une seule correspond au génotype atteint.

$$P(\text{enfant atteint})=\frac12\times\frac12$$

$$\boxed{P(\text{enfant atteint})=25\,\%}$$

Le risque s’applique à **chaque nouvelle grossesse** indépendamment du sexe de l’enfant et du résultat des grossesses précédentes.

### Q3.8

> [!INDICATION]
> Pensez au geste de prélèvement du liquide amniotique et à une complication possible pour la poursuite de la grossesse.

#### Solution

L’amniocentèse consiste à prélever du liquide amniotique par ponction. Parmi les complications possibles figure une **fausse couche**.

### Q3.9

> [!INDICATION]
> Comparez l’échelle de ce qu’observe un caryotype avec l’échelle de l’altération identifiée dans le gène de la PAH.

#### Solution

Un caryotype montre les chromosomes et permet de repérer une anomalie de leur nombre ou une modification assez importante de leur structure pour être visible. Dans ce cas, l’altération étudiée est la **substitution d’un seul nucléotide** du gène de la PAH. Elle échappe à la résolution du caryotype. **C’est le caryotype proposé sur cellules amniotiques qui est inadapté à la recherche de cette mutation.** Pour rechercher une substitution précise, il faudrait une analyse moléculaire ciblant l’ADN.

## 4. Synthèse

### Q4

> [!INDICATION]
> Organisez la réponse selon la chronologie du cas. À chaque étape, associez un examen à l’information qu’il apporte et les mesures de prévention à l’effet recherché.

#### Solution

| Moment | Examens et résultats | Mesures de prévention ou suites |
|---|---|---|
| **Début de la grossesse** | Le test urinaire révèle la présence d’hCG. Le dosage plasmatique confirme la grossesse. L’échographie de datation peut préciser son stade. | La confirmation permet d’engager le suivi de grossesse. |
| **Suivi de la grossesse** | Le bilan biologique relève une hyperglycémie à jeun, une glycosurie et une hypercholestérolémie. L’HGPO, programmée entre 24 et 28 semaines d’aménorrhée, confirme le diabète gestationnel. L’insulinémie oriente vers une insulinorésistance. | L’arrêt du tabac, l’abstention d’alcool et l’avis médical avant de prendre un médicament réduisent l’exposition du fœtus aux substances qui peuvent franchir le placenta. |
| **Trois jours après la naissance** | Le test de Guthrie analyse le sang du talon déposé sur un buvard. Il détecte un excès de phénylalanine dans le sang. Un résultat positif nécessite une confirmation. Dans le cas présenté, l’enfant est atteint de phénylcétonurie. | Un régime pauvre en phénylalanine limite son accumulation et vise à protéger le développement du système nerveux. |

## Bilan

- **Ondes et imagerie.** Distinguez le décalage de fréquence, qui renseigne sur la vitesse, du délai d’écho, qui donne une distance après prise en compte de l’aller-retour.
- **Dosage et structure moléculaire.** Partez des coefficients de la réaction à l’équivalence, puis passez des moles aux grammes avec la masse molaire. En formule topologique, raisonnez sur la proportion de la molécule occupée par la partie hydrocarbonée pour expliquer la liposolubilité.
- **Lecture de données biologiques.** Comparez chaque mesure à sa référence pertinente. Pour les échanges de gaz, comparez les pressions partielles des sangs entrants. Pour un dosage hormonal, lisez les intervalles et les courbes avant de conclure sur la datation.
- **Génétique.** Travaillez dans l’ordre ADN transcrit, ARNm puis peptide. Pour l’arbre généalogique, établissez d’abord la dominance ou la récessivité, puis exploitez le sexe et le phénotype des individus pour situer le gène. L’échiquier traduit les génotypes parentaux en probabilités pour chaque grossesse.
