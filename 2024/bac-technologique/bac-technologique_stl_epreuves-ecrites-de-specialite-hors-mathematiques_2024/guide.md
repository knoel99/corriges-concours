# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a09fabcec1bc9b49132d69ad94b258a9f6b3c74b#diff-916b027b76bfbc5e638ea9d85c2e7a9868c50ba2aba242393e03ec71cc1b12b6) |

## Présentation du sujet

L’épreuve de sciences physiques et chimiques en laboratoire du 20 juin 2024 dure trois heures. Les quatre parties indépendantes et obligatoires suivent la fabrication d’un savon jusqu’au moulage.

| Partie | Notions mobilisées | Points | Questions du corrigé |
|---|---|---:|---|
| A | Fonctions chimiques, mécanisme d’un ester, stœchiométrie et rendement | 4 | Q1 à Q6 |
| B | Solubilité, dilution, titrage conductimétrique et incertitude | 8 | Q7 à Q17 |
| C | Échange thermique, ultrasons et débit volumique | 4 | Q18 à Q23 |
| D | Résonance, amortissement, numérisation et condition de seuil | 4 | Q24 à Q30 |

Prévoir davantage de temps pour la partie B, qui porte sur huit points. Les questions de calcul direct comme A.4 et C.5 sont abordables dès la première lecture. Garder du temps pour compléter les groupes et les flèches sur la page 13, puis les légendes et le tracé de l’équivalence sur la page 14.

## Partie A — Étude de la transformation de saponification

On suit les doublets pour expliquer le mécanisme, puis on exploite le bilan de la transformation pour déterminer le rendement.

### Q1

> [!INDICATION]
> Suivre le squelette carboné de chaque molécule, repérer les motifs oxygénés qui se répètent et regarder comment leurs atomes d’oxygène se lient au carbone.

#### Solution

**A.1.** Dans un ester, le carbone du carbonyle est aussi lié à un oxygène par une liaison simple. Sur le triester du document-réponse, entourer chacun des **trois motifs ester** $\mathrm{-C(=O)-O-}$, en incluant les deux oxygènes de chaque motif.

Dans le glycérol, chacun des trois carbones porte un groupe $\mathrm{-OH}$. Entourer ces **trois groupes hydroxyle**, caractéristiques de la **fonction alcool** lorsqu’ils sont liés à un carbone saturé.

### Q2

> [!INDICATION]
> Comparer les liaisons du carbone du carbonyle avant et après l’étape 1. Chercher ce qui se fixe et vérifier si un fragment quitte la molécule à cette étape.

#### Solution

**A.2.** Un doublet libre de l’ion hydroxyde permet de former une liaison entre son oxygène et le carbone du carbonyle de l’ester. Le doublet de la liaison $\pi$ se reporte sur l’oxygène du carbonyle. On obtient un intermédiaire tétraédrique dont le carbone central porte à la fois le groupe $\mathrm{-OH}$ ajouté et le groupe $\mathrm{-OR'}$ de départ. Cette étape est une **addition nucléophile**.

### Q3

> [!INDICATION]
> Une flèche courbe suit un doublet. Comparer les structures avant et après chaque étape pour repérer les liaisons qui se forment ou se rompent.

> [!INDICATION]
> Repérer les oxygènes riches en électrons. Lorsqu’une liaison au carbone central se forme, contrôler le nombre de liaisons de ce carbone pour déterminer le déplacement de l’autre doublet.

#### Solution

**A.3.** Ajouter deux flèches courbes par étape sur le document-réponse.

- **Étape 1.** Partir d’un doublet libre de l’oxygène de $\mathrm{HO^-}$ et pointer le carbone du carbonyle. Partir ensuite de la liaison $\pi$ du carbonyle et pointer son oxygène. Le premier transfert établit la liaison avec l’hydroxyde et le second place la charge négative sur l’ancien oxygène du carbonyle.
- **Étape 2.** Partir d’un doublet libre de l’oxygène chargé négativement et pointer sa liaison au carbone central pour reformer le carbonyle. Partir de la liaison entre le carbone central et l’oxygène du groupe $\mathrm{-O-R'}$ et pointer cet oxygène. L’ion alcoolate $\mathrm{R'O^-}$ emporte ce doublet et l’autre produit est l’acide carboxylique.

> [!METHODE]
> Placer la queue de la flèche sur le doublet de départ et sa pointe sur l’atome ou la liaison qui reçoit les électrons. La structure d’arrivée permet de vérifier les nouvelles liaisons et les charges.

### Q4

> [!INDICATION]
> Relier la masse introduite à la masse d’une mole de triester. Vérifier l’unité du quotient.

#### Solution

**A.4.** Diviser la masse $m_1$ par la masse molaire $M_1$, qui correspond à la masse d’une mole de triester.

$$
n_1=\frac{m_1}{M_1}
$$

Le quotient de grammes par des grammes par mole s’exprime en moles.

$$
n_1=\frac{100{,}0}{884}\,\mathrm{mol}
$$

$$
\boxed{n_1\simeq 0{,}113\,\mathrm{mol}}
$$

### Q5

> [!INDICATION]
> Identifier le réactif qui fixe la quantité maximale de produit. Comparer ensuite dans le document 1 les coefficients du triester et du savon.

#### Solution

**A.5.** La transformation totale consomme tout le triester puisque l’hydroxyde de sodium est en excès. Le document 1 donne trois moles de savon par mole de triester consommée.

$$
n_{\max}=3n_1
$$

Avec la valeur de $n_1$ avant arrondi,

$$
n_{\max}=\frac{3\times100{,}0}{884}\,\mathrm{mol}
$$

$$
\boxed{n_{\max}\simeq 0{,}339\,\mathrm{mol}}
$$

### Q6

> [!INDICATION]
> Convertir la masse obtenue en quantité de matière de savon. Identifier la valeur théorique qui doit figurer au dénominateur du rendement.

#### Solution

**A.6.** La quantité de matière de savon recueillie s’obtient avec la masse molaire du savon.

$$
n_{\mathrm{obtenu}}=\frac{m_2}{M_2}
$$

$$
n_{\mathrm{obtenu}}\simeq 0{,}251\,\mathrm{mol}
$$

Le rendement compare les deux quantités d’un même produit. On utilise directement $m_2/M_2$ dans le quotient pour conserver sa précision.

$$
\eta=\frac{m_2}{M_2n_{\max}}
$$

$$
\eta\simeq \frac{76{,}4}{304\times 0{,}339}
$$

$$
\boxed{\eta\simeq 74{,}1\,\%}
$$

> [!METHODE]
> Un calcul par les masses est aussi possible. Il faut alors diviser la masse obtenue par la masse théorique de savon $M_2n_{\max}$, qui vaut environ $103\,\mathrm g$.

## Partie B — Contrôle qualité des réactifs de la transformation de saponification

La concentration se déduit du bilan de matière à l’équivalence et du facteur de dilution. La comparaison à la référence mobilise la moyenne des neuf titrages et son incertitude.

### Q7

> [!INDICATION]
> Relever les parties du corps exposées d’après la mention H314. Associer à chacune une protection contre les projections.

#### Solution

**B.1.** Le document 2 signale que la lessive de soude peut provoquer des brûlures graves de la peau et des lésions graves des yeux. Porter une **blouse fermée** pour protéger la peau, des **gants de protection chimique** pour les mains et des **lunettes de sécurité** contre les projections vers les yeux.

### Q8

> [!INDICATION]
> Dans l’équation de dissolution, relever les espèces dissoutes et leurs coefficients. Écrire l’expression à saturation.

#### Solution

**B.2.** L’équation de dissolution s’écrit

$$
\mathrm{NaOH(s)}\rightleftharpoons \mathrm{Na^+(aq)}+\mathrm{HO^-(aq)}
$$

Le produit de solubilité se définit à l’équilibre avec le solide. Dans le modèle en concentrations de l’exercice, les deux ions figurent chacun à la puissance 1, donnée par leur coefficient stœchiométrique. Avec la concentration de référence $c^\circ$ égale à $1\,\mathrm{mol\cdot L^{-1}}$,

$$
\boxed{K_{\mathrm S}=\frac{[\mathrm{Na^+}]_{\mathrm{sat}}[\mathrm{HO^-}]_{\mathrm{sat}}}{(c^\circ)^2}}
$$

La normalisation par $c^\circ$ rend $K_{\mathrm S}$ sans unité.

### Q9

> [!INDICATION]
> Exprimer la quantité de chaque ion formé par mole de solide dissoute. En déduire les concentrations à saturation et les reporter dans l’expression de $K_{\mathrm S}$.

#### Solution

**B.3.** La solubilité molaire $s$ est la quantité de solide dissoute par litre de solution saturée. Chaque mole dissoute donne une mole de chaque ion. Les concentrations à saturation valent donc chacune $s$ dans le modèle du sujet.

$$
K_{\mathrm S}=\left(\frac{s}{c^\circ}\right)^2
$$

On retient la racine positive.

$$
s=c^\circ\sqrt{K_{\mathrm S}}
$$

$$
s=\sqrt{742{,}6}\,\mathrm{mol\cdot L^{-1}}
$$

$$
\boxed{s\simeq 27{,}25\,\mathrm{mol\cdot L^{-1}}}
$$

### Q10

> [!INDICATION]
> Partir du volume final et utiliser le facteur de dilution pour trouver le volume à prélever. Repérer l’instrument adapté à chacun de ces deux volumes.

#### Solution

**B.4.** La dilution conserve la quantité de soluté contenue dans le prélèvement. En notant $V_p$ le volume prélevé dans $S_0$ et $V_f$ le volume final de $S_{\mathrm B}$,

$$
C_0 V_p=C_{\mathrm B} V_f
$$

Le facteur de dilution $F$ est donc le rapport du volume final au volume du prélèvement.

$$
F=\frac{V_f}{V_p}
$$

On isole $V_p$ et on utilise le facteur 25.

$$
V_p=\frac{V_f}{F}
$$

$$
V_p=\frac{500{,}0\,\mathrm{mL}}{25}
$$

$$
V_p=20{,}0\,\mathrm{mL}
$$

La **pipette jaugée de 20,0 mL** sert à prélever la solution mère. La **fiole jaugée de 500,0 mL** fixe le volume final de la solution diluée.

### Q11

> [!INDICATION]
> Repérer successivement ce qui délivre la solution titrante, ce qui mesure la conductivité dans la solution et les deux éléments qui assurent l’agitation.

#### Solution

**B.5.** Reporter les légendes suivantes sur le document-réponse.

| Repère | Légende | Rôle |
|---|---|---|
| 1 | Burette graduée | Mesure le volume d’acide versé |
| 2 | Sonde conductimétrique | Mesure la conductivité avec le conductimètre auquel elle est reliée |
| 3 | Barreau aimanté | Tourne dans le bécher et homogénéise la solution |
| 4 | Agitateur magnétique | Met le barreau en rotation |

### Q12

> [!INDICATION]
> Partir de l’équation support et comparer la quantité titrante versée à la quantité titrée initiale en tenant compte de leurs coefficients.

#### Solution

**B.6.** À l’équivalence, la quantité de titrant versée et la quantité initiale de réactif titré sont dans les **proportions stœchiométriques** de la réaction support. Le titrant a été ajouté en quantité juste suffisante pour consommer le réactif titré.

Dans ce cas, un ion oxonium réagit avec un ion hydroxyde. La quantité d’ions oxonium versée à l’équivalence égale donc la quantité d’ions hydroxyde du prélèvement.

$$
C_{\mathrm A}V_{\mathrm E}=C_{\mathrm B}V_{\mathrm B}
$$

### Q13

> [!INDICATION]
> Pour un même ajout d’acide, repérer le devenir des ions oxonium et chlorure avant, puis après l’équivalence.

> [!INDICATION]
> Dans la loi de Kohlrausch, comparer les conductivités molaires ioniques des espèces dont les concentrations évoluent. Expliquer le signe de la pente dans chaque domaine.

#### Solution

**B.7.** La loi de Kohlrausch additionne les contributions des ions présents.

$$
\sigma=\sum_i \lambda_i^\circ[X_i]
$$

Les ions sodium, apportés dès le prélèvement, sont spectateurs. La rupture de pente correspond au moment où l’apport d’acide a consommé les ions hydroxyde du prélèvement.

- **Avant l’équivalence**, les ions oxonium versés réagissent avec les ions hydroxyde. Chaque ion hydroxyde consommé est remplacé par un ion chlorure apporté par l’acide. Le chlorure a une conductivité molaire ionique de 7,63, contre 19,9 pour l’hydroxyde, en $\mathrm{mS\cdot m^2\cdot mol^{-1}}$. Le remplacement fait baisser la conductivité et l’augmentation du volume renforce cette baisse.
- **Après l’équivalence**, les ions chlorure et oxonium apportés par l’acide s’accumulent. Les ions oxonium, dont la conductivité molaire ionique vaut $35{,}0\,\mathrm{mS\cdot m^2\cdot mol^{-1}}$, contribuent fortement à la conductivité. Celle-ci augmente.

### Q14

> [!INDICATION]
> Chercher la rupture de pente. Ajuster séparément les points de part et d’autre, puis reporter l’abscisse de l’intersection.

#### Solution

**B.8.** Sur la page 14, tracer une droite qui suit le nuage descendant et une autre qui suit le nuage montant. Les prolonger jusqu’à leur intersection, vers $3\,\mathrm{mS\cdot cm^{-1}}$ en ordonnée. Reporter le point verticalement sur l’axe des volumes d’acide versés.

$$
\boxed{V_{\mathrm E}\simeq 14{,}0\,\mathrm{mL}}
$$

L’accord avec le voisinage du minimum fournit un contrôle visuel du tracé.

### Q15

> [!INDICATION]
> Utiliser la relation de l’équivalence pour le prélèvement effectivement titré. Appliquer ensuite le facteur de dilution pour remonter à la solution mère.

#### Solution

**B.9.** Le prélèvement titré est de $20{,}0\,\mathrm{mL}$ de solution $S_{\mathrm B}$. On isole sa concentration dans la relation d’équivalence.

$$
C_{\mathrm B}=\frac{C_{\mathrm A}V_{\mathrm E}}{V_{\mathrm B}}
$$

Les volumes forment un rapport et peuvent tous deux être exprimés en millilitres.

$$
C_{\mathrm B}\simeq 0{,}500\times\frac{14{,}0}{20{,}0}\,\mathrm{mol\cdot L^{-1}}
$$

$$
C_{\mathrm B}\simeq 0{,}350\,\mathrm{mol\cdot L^{-1}}
$$

La solution mère est 25 fois plus concentrée.

$$
C_0=25C_{\mathrm B}
$$

$$
\boxed{C_0\simeq 8{,}75\,\mathrm{mol\cdot L^{-1}}}
$$

### Q16

> [!INDICATION]
> Repérer dans le document 3 la formule adaptée à la moyenne d’une série. Identifier le nombre de mesures et l’écart-type expérimental.

#### Solution

**B.10.** L’écart-type expérimental $\sigma_{n-1}$ décrit la dispersion des mesures individuelles. Le document 3 donne l’incertitude-type sur leur moyenne.

$$
u(\overline{C_0})=\frac{\sigma_{n-1}}{\sqrt{N}}
$$

Pour neuf titrages et un écart-type expérimental de $0{,}094\,\mathrm{mol\cdot L^{-1}}$,

$$
u(\overline{C_0})=\frac{0{,}094}{\sqrt{9}}\,\mathrm{mol\cdot L^{-1}}
$$

$$
\boxed{u(\overline{C_0})\simeq 0{,}031\,\mathrm{mol\cdot L^{-1}}}
$$

### Q17

> [!INDICATION]
> Rapporter la distance entre la moyenne et la référence à l’incertitude-type de la moyenne. Utiliser le seuil du document 3 pour interpréter le rapport.

#### Solution

**B.11.** Utiliser la moyenne des neuf titrages, $8{,}73\,\mathrm{mol\cdot L^{-1}}$, dans le calcul de l’écart normalisé.

$$
z=\frac{\lvert\overline{C_0}-C_{\text{réf}}\rvert}{u(\overline{C_0})}
$$

$$
z=\frac{\lvert 8{,}73-8{,}75\rvert}{0{,}094/\sqrt{9}}
$$

$$
\boxed{z\simeq 0{,}64}
$$

Comme $z<2$, la moyenne est compatible avec $8{,}75\,\mathrm{mol\cdot L^{-1}}$ au sens du document 3. **Le critère de qualité portant sur la concentration est satisfait.**

## Partie C — Préparation de la pâte à savon et moulage

Le circuit d’eau transporte de l’énergie de la lessive vers l’huile. Les questions suivantes portent sur les ultrasons dans le réacteur et le débit de pâte vers le moule.

### Q18

> [!INDICATION]
> Identifier le sens des flèches sur les deux profils du document 5. Situer les entrées des deux fluides.

#### Solution

**C.1.** Le profil de l’eau chaude baisse le long de l’échangeur, tandis que le profil de l’huile froide monte. Sur les deux courbes, les flèches pointent de gauche à droite. Les deux fluides entrent du même côté et circulent dans le même sens. **E2 est un échangeur à co-courant.**

> [!METHODE]
> Le sens de circulation se lit sur les flèches ou se déduit de la position des entrées et des sorties. Les pentes des profils renseignent sur l’évolution de la température le long de l’axe.

### Q19

> [!INDICATION]
> Relever les trois facteurs qui donnent la puissance dans le document 5. Exprimer les deux puissances dans la même unité avant d’appliquer le critère donné.

#### Solution

**C.2.** Le coefficient global $U$ donne la puissance par unité de surface et d’écart de température.

$$
P_2=U S\Delta\theta_{\mathrm{m2}}
$$

Avec les valeurs du document 5,

$$
P_2=1200\times1{,}0\times19\,\mathrm W
$$

Le produit donne $22{,}8\,\mathrm{kW}$, soit environ **23 kW**. L’échangeur E1 transfère $28\,\mathrm{kW}$.

$$
P_2<P_1
$$

Or l’énoncé exige que $P_1<P_2$. Les puissances sont dans l’ordre inverse. **Un circuit d’eau unique n’est donc pas envisageable selon le critère du sujet.**

### Q20

> [!INDICATION]
> Relever dans le document 6 l’effet local de l’implosion des bulles. Relier cet effet à un facteur cinétique.

#### Solution

**C.3.** D’après le document 6, l’implosion des bulles de cavitation élève localement la température. La température est un facteur cinétique. Sa hausse augmente la proportion de chocs efficaces entre réactifs et **accélère la saponification**.

### Q21

> [!INDICATION]
> Choisir deux maxima du signal qui encadrent plusieurs oscillations complètes. Compter les intervalles entre maxima pour obtenir le nombre de périodes.

> [!INDICATION]
> Utiliser l’inverse de la période exprimée en secondes et comparer la fréquence ainsi obtenue à la frontière du document 7.

#### Solution

**C.4.** Une période correspond à l’intervalle de temps entre deux maxima successifs. Sur la courbe du document 8, le maximum vers $30\,\mu\mathrm s$ et celui vers $150\,\mu\mathrm s$ délimitent cinq périodes.

$$
T\simeq\frac{(150-30)\,\mu\mathrm s}{5}
$$

$$
T\simeq 24\,\mu\mathrm s
$$

La période est de $24\times 10^{-6}\,\mathrm s$ environ. La tension et l’onde émise ont la même fréquence.

$$
f=\frac{1}{T}
$$

$$
f\simeq\frac{1}{24\times10^{-6}}\,\mathrm{Hz}
$$

$$
\boxed{f\simeq 42\,\mathrm{kHz}}
$$

La fréquence dépasse $20\,\mathrm{kHz}$, limite indiquée au document 7. **La sonotrode émet des ultrasons.**

> [!METHODE]
> La mesure sur plusieurs périodes réduit l’effet des erreurs de lecture des deux dates sur le calcul de $T$.

### Q22

> [!INDICATION]
> Chercher le volume qui doit entrer dans le moule chaque seconde. Mettre la durée dans l’unité cohérente avec le débit demandé.

#### Solution

**C.5.** Le débit volumique moyen est le volume transféré par unité de temps. Pour remplir un moule de volume $V$ en une durée $\Delta t$,

$$
Q_v=\frac{V}{\Delta t}
$$

La durée de $5{,}0\,\mathrm{min}$ correspond à $300\,\mathrm s$.

$$
Q_v=\frac{0{,}040}{300}\,\mathrm{m^3\cdot s^{-1}}
$$

$$
\boxed{Q_v\simeq 1{,}3\times10^{-4}\,\mathrm{m^3\cdot s^{-1}}}
$$

### Q23

> [!INDICATION]
> Relier le débit au volume balayé en une seconde à travers la section de la canalisation. Utiliser ensuite l’aire du disque, exprimée avec le diamètre.

#### Solution

**C.6.** En une durée $\Delta t$, la pâte balaie un volume $Sv\Delta t$. En divisant par la durée, on obtient

$$
Q_v=vS
$$

L’énoncé donne l’aire de la section en fonction du diamètre.

$$
S=\frac{\pi D^2}{4}
$$

On combine les deux relations et on retient la racine positive pour la longueur $D$.

$$
D=\sqrt{\frac{4Q_v}{\pi v}}
$$

$$
D\simeq\sqrt{\frac{4\times 1{,}3\times10^{-4}}{\pi\times0{,}20}}\,\mathrm m
$$

$$
\boxed{D\simeq 2{,}9\,\mathrm{cm}}
$$

Le quotient $Q_v/v$ s’exprime en mètres carrés, ce qui confirme l’unité de $D$ après la racine carrée.

## Partie D — Contrôle du remplissage du moule

Le premier détecteur utilise l’amortissement d’une lame au contact du fluide. Le second convertit une tension en signal numérique pour déclencher une alerte de masse.

### Q24

> [!INDICATION]
> Le document 10 donne une tension qui traduit l’amplitude des oscillations. Chercher à quelle fréquence la réponse est la plus forte.

#### Solution

**D.1.** En régime forcé, la résonance correspond à l’amplitude maximale. Sur le document 10, projeter le sommet du pic, d’environ $800\,\mathrm{mV}$, sur l’axe des fréquences.

$$
\boxed{f_{\mathrm r}\simeq 20{,}3\,\mathrm{Hz}}
$$

### Q25

> [!INDICATION]
> Partir de la tension maximale sur le document 10. Déterminer le niveau de tension à tracer avec le facteur indiqué dans le document 11.

> [!INDICATION]
> Lire les abscisses des deux points d’intersection. Chercher comment les utiliser pour mesurer la largeur de la bande de fréquences.

#### Solution

**D.2.** La tension est proportionnelle à l’amplitude de vibration. On peut donc appliquer à la tension le même seuil relatif qu’à l’amplitude dans le document 11.

$$
U_{\mathrm{seuil}}=\frac{U_{\max}}{\sqrt 2}
$$

$$
U_{\mathrm{seuil}}\simeq 566\,\mathrm{mV}
$$

Tracer l’horizontale à cette valeur sur le document 10. Projeter les deux intersections avec le pic sur l’axe des fréquences. On obtient les lectures graphiques suivantes.

$$
f_-\simeq 19{,}9\,\mathrm{Hz}
$$

$$
f_+\simeq 20{,}7\,\mathrm{Hz}
$$

La largeur est la différence entre les deux abscisses.

$$
\Delta f=f_+-f_-
$$

$$
\Delta f\simeq 0{,}8\,\mathrm{Hz}
$$

D’après le document 11,

$$
Q=\frac{f_{\mathrm r}}{\Delta f}
$$

$$
Q\simeq\frac{20{,}3}{0{,}8}
$$

$$
\boxed{Q\simeq 25}
$$

Le quotient de deux fréquences est sans unité. La précision de $Q$ dépend surtout de la lecture de la largeur du pic.

### Q26

> [!INDICATION]
> Suivre le contour dessiné par les extrema successifs de la tension. Comparer sa hauteur au début et à la fin de l’enregistrement n°2.

#### Solution

**D.3.** À partir d’environ $4\,\mathrm s$, l’enveloppe de $U_R$ se resserre autour de zéro. L’amplitude passe d’environ $0{,}75\,\mathrm V$ au début à environ $0{,}1\,\mathrm V$ en fin d’enregistrement. **Cette diminution traduit l’amortissement de la lame au contact du fluide.**

### Q27

> [!INDICATION]
> Relier la dissipation d’énergie dans le fluide à la forme d’un pic de résonance lorsque l’amortissement de l’oscillateur augmente.

#### Solution

**D.4.** Le fluide freine la lame et augmente les pertes d’énergie mécanique. Un amortissement plus fort donne un pic de résonance moins aigu et une bande de résonance plus large. La lame présente donc **un facteur de qualité plus faible au contact du fluide**.

### Q28

> [!INDICATION]
> Calculer l’écart entre les deux bornes signées de la plage d’entrée. Utiliser ensuite le nombre d’intervalles entre les codes extrêmes donné par la relation du sujet.

#### Solution

**D.5.** Le quantum est l’écart de tension entre deux niveaux voisins du convertisseur analogique-numérique. L’étendue $\Delta U$ est la différence entre les deux bornes de conversion.

$$
\Delta U=U_{\max}-U_{\min}
$$

$$
\Delta U=\bigl(40-(-40)\bigr)\,\mathrm{mV}
$$

$$
\Delta U=0{,}080\,\mathrm V
$$

Avec $N$ bits, il existe $2^N$ codes, donc $2^N-1$ intervalles entre les codes extrêmes. La relation donnée dans le sujet conduit à

$$
q=\frac{\Delta U}{2^N-1}
$$

$$
q=\frac{0{,}080}{2^{24}-1}\,\mathrm V
$$

$$
\boxed{q\simeq 4{,}8\,\mathrm{nV}}
$$

### Q29

> [!INDICATION]
> Repérer la broche reliée à la DEL sur le schéma, puis chercher dans le programme l’instruction qui met cette broche à l’état haut.

#### Solution

**D.6.** La **ligne 13**, `digitalWrite(8, HIGH);`, met la broche 8 à l’état haut et allume la DEL. La ligne 15 met la broche à l’état bas dans l’autre branche du test.

### Q30

> [!INDICATION]
> Relire la formulation du seuil. Vérifier quelle branche du test doit s’exécuter pour une masse exactement égale à 200 g.

#### Solution

**D.7.** La variable `masse` est exprimée en grammes. Avec le seuil de 200 g inclus, la comparaison s’écrit `>=` à la ligne 12.

```cpp
if (masse >= 200) {
```

Pour une mesure de 200 g, la condition est vraie et la ligne 13 s’exécute. En dessous du seuil, le programme passe par la ligne 15.

## Bilan

- En chimie organique, faire correspondre chaque flèche à un doublet et à la modification de liaison observée. Un rendement compare deux quantités du même produit.
- En titrage conductimétrique, le point d’intersection des deux tendances donne un volume. La stœchiométrie le convertit en concentration de la solution titrée, puis le facteur de dilution permet de remonter à la solution mère. Le contrôle qualité s’appuie sur la moyenne et son incertitude.
- Pour exploiter une courbe, choisir la construction adaptée à la grandeur recherchée. Mesurer plusieurs périodes améliore la lecture de la fréquence. Une horizontale au seuil donné permet de lire la largeur d’une résonance.
- Dans un calcul appliqué, déduire l’unité du résultat avant l’application numérique. Pour une commande à seuil, tester mentalement la valeur limite dans la condition du programme.
