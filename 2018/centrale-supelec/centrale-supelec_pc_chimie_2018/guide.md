# Centrale-Supélec PC — Chimie 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le sujet pose une question commune à quatre systèmes : **que change le catalyseur, et comment le voir sur le produit ou sur la mesure ?** Les quatre parties peuvent être abordées séparément.

| Partie | Questions | Travail principal |
|---|---:|---|
| I. Métaux de transition | 1–15 | Construire des interactions orbitalaires, lire un cycle, préparer un ligand chiral |
| II. Acides α-aminés | 16–24 | Suivre les électrons, les groupes protecteurs et la stéréochimie dans une synthèse |
| III. Enzymes | 25–28 | Passer des intégrations RMN aux vitesses, puis d'une absorbance à une teneur massique |
| IV. Catalyse acido-basique | 29–40 | Doser des sites sur une résine, traduire une rotation optique en composition et en constante d'équilibre |

Sur quatre heures, une répartition possible est de consacrer 55 minutes à I, 70 à II, 50 à III, 50 à IV et 15 à la vérification. Les Q11, Q15–Q17, Q25, Q29–Q32 et Q34 peuvent être résolues même si une question de mécanisme résiste. La difficulté de Q28 n'est pas une nouvelle loi de spectroscopie : c'est l'enchaînement des changements de volume et d'unité.

La numérotation officielle est celle précédée de « Q » dans l'extrait. Plusieurs dessins moléculaires ont perdu leurs traits. On donne alors des descriptions par **liaisons formées ou rompues**, en distinguant ce qui découle des réactifs de ce qui demanderait de lire le dessin.

## Partie I — Catalyse asymétrique par les métaux de transition

Pour les orbitales, raisonner sur le signe des lobes vus depuis les ligands. Pour les mécanismes, tenir deux comptes séparés : celui des liaisons et celui du degré d'oxydation du rhodium.

### Q1
> [!INDICATION]
> Comparer d'abord les deux côtés de chaque flèche sans regarder le nom du catalyseur. Quelles liaisons ont changé ? Lesquelles auraient pu réagir mais sont encore là ?

> [!INDICATION]
> S'il apparaît un centre stéréogène, déterminer si les deux produits envisageables seraient énantiomères ou diastéréoisomères avant de nommer la sélectivité.

#### Solution

Pour une liaison C=C, l'hydrogénation fixe deux H, un sur chaque carbone, et consomme un $\mathrm{H_2}$. L'analyse d'un exemple comporte trois observations :

1. **Conditions.** Identifier la source d'hydrogène, le catalyseur, son caractère chiral ou non et, lorsqu'elles sont indiquées, la température et la pression. Un métal supporté et un complexe moléculaire ne décrivent pas le même milieu catalytique.
2. **Résultat.** Si une fonction est réduite en présence d'une autre fonction réductible intacte, il y a chimiosélectivité. Si deux faces peuvent conduire à des produits distincts, il faut préciser leur relation : favoriser un énantiomère est de l'énantiosélectivité, favoriser un diastéréoisomère est de la diastéréosélectivité.
3. **Stratégie.** Une fonction préservée reste disponible pour la suite ; un centre obtenu dans la bonne série évite un dédoublement ultérieur. Le bénéfice dépend de ce que montre effectivement la flèche.

**La figure 1 ne fournit pas de structures ni de conditions lisibles dans l'extrait.** Ces critères permettent de l'annoter sur l'original mais ne permettent pas d'attribuer un métal ou un produit précis à chacun des exemples.

> [!PIEGE]
> Une addition sur une même face de l'alcène n'implique pas, à elle seule, un excès énantiomérique : les deux faces peuvent être attaquées aussi souvent l'une que l'autre.

**I.A — Orbitales moléculaires d'un complexe de géométrie plan-carré**

### Q2
> [!INDICATION]
> Pour le métal de transition, distinguer la configuration de l'atome neutre et l'orbitale dont part l'électron lors de la première ionisation.

#### Solution

Après le cœur krypton, l'atome de rhodium possède neuf électrons : sa configuration fondamentale est $[\mathrm{Kr}]\,4d^8 5s^1$. L'électron $5s$ est enlevé dans $\mathrm{Rh^+}$ ; l'ion est donc **$4d^8$**, de sous-couche $5s$ vide. L'atome H gagne au contraire un électron en devenant hydrure : **$\mathrm{H^-}$ est $1s^2$**. Chaque hydrure apporte ainsi un doublet au fragment de ligands.

### Q3
> [!INDICATION]
> Imaginons une orbitale du métal seule au centre du carré. Relever le signe qu'elle présente en chacun des quatre sites : une combinaison de ligands peut-elle en reproduire le motif ?

> [!INDICATION]
> Séparer le motif tout en phase, les deux motifs qui changent comme une coordonnée du plan, et le motif qui change à chaque quart de tour.

#### Solution

Un changement simultané du signe de tous les lobes ne change rien ; seuls les **signes relatifs** interviennent. En prenant $z$ normal au plan :

- **$\phi_1$** est totalement symétrique. Elle peut interagir avec $5s$, mais aussi avec $4d_{z^2}$ : la ceinture de cette orbitale présente le même signe aux quatre ligands. Le poids de cette dernière interaction dépend du niveau de simplification énergétique retenu.
- **$\phi_2,\phi_3$** constituent une paire dégénérée. Une distribution de signes qui se transforme comme $x$ interagit avec $5p_x$ ; celle qui se transforme comme $y$ interagit avec $5p_y$. Si le couple dégénéré est dessiné dans une autre base, les combinaisons correspondantes de $5p_x,5p_y$ se transforment de la même façon.
- **$\phi_4$** change de signe quand on passe d'un sommet au suivant. Elle se combine avec la $4d$ à quatre lobes du plan qui vise les hydrures. C'est $4d_{x^2-y^2}$ si les liaisons sont portées par $Ox$ et $Oy$, $4d_{xy}$ si ces axes passent entre les liaisons.

L'extrait a conservé les noms des axes mais pas les lobes ni les positions graphiques nécessaires pour désigner, sans convention supplémentaire, « $\phi_2$ plutôt que $\phi_3$ » ou choisir entre les deux orientations du carré.

> [!METHODE]
> Pour départager deux orbitales de même énergie sur une figure, faire une réflexion $x\mapsto-x$ : $p_x$ change de signe, $p_y$ non. C'est plus sûr que de retenir un ordre de numérotation.

### Q4
> [!INDICATION]
> Chercher respectivement un recouvrement constructif, un recouvrement interdit et un recouvrement destructif entre métal et ligands.

#### Solution

La combinaison **liante** issue de $5s$ et de $\phi_1$ augmente la densité électronique entre Rh et les quatre H. À l'inverse, l'orbitale $4d_{xz}$ s'annule dans le plan $z=0$ ; ses contributions de part et d'autre du plan se compensent dans le recouvrement avec chaque $1s$. Elle est **non liante** dans ce modèle.

Pour une orbitale **antiliante**, prendre la $4d$ qui pointe vers les hydrures et $\phi_4$, avec des phases opposées de part et d'autre de chaque contact Rh–H. Il apparaît des nœuds internucléaires. Le niveau à dominante $d$ correspondant est repoussé vers les hautes énergies.

### Q5
> [!INDICATION]
> Remplir d'abord le diagramme à 16 électrons. Sur quelle sorte de niveau devraient aller les deux suivants ?

#### Solution

Les quatre combinaisons principalement liantes pour les quatre liaisons métal–ligand reçoivent huit électrons. Quatre niveaux du bloc $d$ peuvent ensuite accueillir huit électrons sans remplir la combinaison fortement antiliante de Q4. C'est la situation favorable du complexe **$d^8$ à 16 électrons**.

À 18 électrons, la dernière paire doit entrer dans cette orbitale antiliante dirigée vers les quatre ligands. La stabilisation des liaisons diminue : **une autre géométrie peut devenir préférable**. La règle des 18 électrons n'est donc pas une prescription indépendante de la forme du diagramme.

**I.A.1 — Extension au complexe de Wilkinson**

### Q6
> [!INDICATION]
> Le phosphore a cinq électrons de valence. Combien de domaines électroniques subsistent après formation de trois liaisons simples ?

#### Solution

Écrire trois liaisons simples de P aux carbones ipso des phényles, puis placer les deux électrons de valence restants en doublet sur P. Il n'y a aucune charge formelle. Il existe quatre domaines électroniques mais seulement trois atomes liés autour de P : **$\mathrm{AX_3E}$, pyramide trigonale**, et non molécule plane. Les angles C–P–C sont de l'ordre d'une centaine de degrés, voisins de l'ordre de grandeur tétraédrique ($100$ à $110^\circ$).

### Q7
> [!INDICATION]
> Pour chaque flèche, préciser qui possède le doublet au départ. L'étiquette $\sigma$ ou $\pi$ s'apprécie par rapport à l'axe métal–phosphore.

#### Solution

Dans la donation, la phosphine présente d'abord son doublet au métal. Les lobes se rencontrent **sur l'axe** Rh–P :

$$\underbrace{n_{\rm P}}_{\text{HO du ligand}}\longrightarrow
\underbrace{\text{orbitale vacante de Rh}}_{\text{recouvrement axial}}.$$

Dans la rétrodonation, le sens s'inverse. Une orbitale $4d$ occupée du rhodium assure, de part et d'autre de l'axe, un recouvrement avec les lobes de signes appropriés de l'orbitale vacante du ligand :

$$\underbrace{4d_\pi(\mathrm{Rh})}_{\text{donneur}}\longrightarrow
\underbrace{\mathrm{BV}(\mathrm{PPh_3})}_{\text{accepteur}}.$$

Cette BV a du caractère $\sigma^*$ pour des liaisons P–C, tout en permettant une interaction de type **$\pi$ par rapport à Rh–P**. Les termes $\sigma$-donneur et $\pi$-accepteur ne se contredisent pas : ils décrivent deux interactions différentes.

**I.A.2 — Étude du mécanisme de l'hydrogénation**

### Q8
> [!INDICATION]
> Faire le tour du cycle et rayer les espèces formées puis reprises. Compter les hydrogènes qui se retrouvent sur l'ancien alcène.

#### Solution

La double liaison devient simple ; chacun de ses carbones reçoit un hydrogène. Avec des $\mathrm R^i$ représentant des substituants ou H :

$$\boxed{\mathrm{R^1R^2C{=}CR^3R^4 + H_2 \longrightarrow R^1R^2CH{-}CHR^3R^4}}$$

Ni $\mathrm{PPh_3}$ ni le rhodium ne sont consommés à raison d'une mole par mole d'alcène. On peut indiquer le système catalytique sur la flèche, pas comme réactif stœchiométrique.

### Q9
> [!INDICATION]
> Comparer la formule du solide pesé à celle de l'espèce régénérée après un tour de cycle.

#### Solution

Le solide est $\mathrm{[RhCl(PPh_3)_3]}$. Il se transforme dans le solvant avant le cycle proprement dit :

$$\mathrm{[RhCl(PPh_3)_3]+S \rightleftharpoons [RhCl(PPh_3)_2(S)]+PPh_3}.$$

Le complexe de droite, **1**, est celui que le cycle consomme puis reforme. Wilkinson est donc **le précurseur du catalyseur actif** dans ces conditions. L'expression courante « catalyseur de Wilkinson » nomme le composé que l'on introduit et n'invalide pas cette distinction.

### Q10
> [!INDICATION]
> Compter d'abord les ligands X, comptés comme anions pour le degré d'oxydation. Puis regarder ce que deviennent un ligand hydrure et un ligand alcène lorsqu'une liaison C–H se forme.

#### Solution

**Étape 1.** Le complexe plan-carré fixe $\mathrm{H_2}$. Une coordination moléculaire de $\mathrm{H_2}$ ne suffirait pas à modifier le degré d'oxydation ; c'est la conversion en **deux hydrures** qui caractérise l'addition oxydante. La charge du complexe étant inchangée, Rh passe de $+\mathrm I$ à $+\mathrm{III}$ et gagne deux liaisons.

L'approche décrite dans le texte explique la rupture : l'orbitale occupée $\sigma(\mathrm{H_2})$ donne vers une orbitale métallique vacante accessible au-dessus du plan. L'orbitale $4d_{yz}$ occupée change de signe entre les deux côtés en $y$ et peut rétrodonner vers $\sigma^*(\mathrm{H_2})$ pour H–H parallèle à $y$. Dépeupler partiellement une orbitale liante et peupler une antiliante affaiblit la liaison H–H.

**Étape 3 du cycle usuel.** Après coordination de l'alcène, l'hydrure migre sur un carbone de la double liaison, tandis que l'autre carbone reste lié au métal. Le bilan local est « alcène coordonné + hydrure $\longrightarrow$ alkyle coordonné ». C'est une **insertion migratoire**, sans changement du degré d'oxydation : un ligand alkyle de type X remplace un hydrure de type X. La libération de l'alcane par couplage de l'alkyle avec l'autre hydrure est une étape distincte, l'élimination réductrice. Les flèches numérotées de la figure 5 ne sont pas visibles dans l'extraction.

**I.B — Hydrogénation énantiosélective en présence d'un complexe à ligands chiraux**

### Q11
> [!INDICATION]
> Partir des quatre couples de descripteurs possibles. Retourner ensuite la chaîne de l'acide tartrique bout pour bout.

#### Solution

Les deux carbones $\mathrm{CH(OH)}$ sont stéréogènes. Inverser les deux centres de $(R,R)$ donne $(S,S)$, image non superposable ; on a déjà deux isomères. En revanche, la chaîne porte COOH aux deux bouts : lire $(R,S)$ depuis l'autre extrémité donne $(S,R)$ sans changer de molécule. Cette forme est achirale par symétrie interne. Il existe donc **une paire d'énantiomères et une forme méso**, soit trois formes.

### Q12
> [!INDICATION]
> Dans la cible, repérer l'origine des carbones des deux groupes ester et celle du carbone lié aux deux oxygènes du cycle.

> [!INDICATION]
> Chacune des deux transformations peut être limitée par un équilibre. Penser à la composition du milieu, pas seulement au catalyseur.

#### Solution

Les carbones carboxyliques sont déjà présents dans l'acide tartrique ; il faut convertir les deux OH acides en OMe. On effectue une **double estérification de Fischer** par le méthanol en excès, sous catalyse acide, à reflux. Le méthanol peut servir de solvant. On isole le tartrate de diméthyle et on évite d'apporter l'eau d'estérification dans la suite.

Les deux OH alcooliques vicinaux attaquent ensuite le même carbone carbonylé d'une molécule d'acétone en catalyse acide. Après condensation, la séquence $\mathrm{C^*{-}O{-}C(Me)_2{-}O{-}C^*}$ ferme un cycle à cinq avec la liaison $\mathrm{C^*{-}C^*}$ préexistante. Travailler avec un excès d'acétone et éliminer l'eau, par exemple par séchage du milieu. Une variante est la transacétalisation par le 2,2-diméthoxypropane, avec élimination du méthanol. **On obtient le diester protégé en acétonide**, et non deux éthers méthyliques du diol.

### Q13
> [!INDICATION]
> Comparer $\mathrm{CO_2Me}$ et $\mathrm{CH_2PPh_2}$ : quel carbone faut-il conserver ? À quel moment ce carbone pourra-t-il subir une substitution ?

#### Solution

Le carbone à conserver est celui du carbonyle de chaque ester. Pour chaque bras, on peut utiliser la succession suivante :

$$\mathrm{-CO_2Me \longrightarrow -CH_2OH \longrightarrow -CH_2OTs
\longrightarrow -CH_2PPh_2}.$$

- **Réduction.** $\mathrm{LiAlH_4}$ en solvant éthéré anhydre, puis hydrolyse contrôlée des alcoolates, fournit le diol primaire. L'acétonide supporte la réduction ; une hydrolyse fortement acide prolongée le déprotégerait.
- **Activation.** TsCl en quantité suffisante pour les deux fonctions, avec une base telle que la pyridine, donne le ditosylate.
- **Substitution.** Deux équivalents de $\mathrm{KPPh_2}$ apportent le nucléophile $\mathrm{PPh_2^-}$ ; l'attaque sur les carbones primaires expulse le tosylate. Un milieu sec évite de protoner le phosphure. On obtient la diphosphine DIOP.

> [!PIEGE]
> Le phosphure n'a pas pour fonction d'expulser directement $\mathrm{HO^-}$ d'un alcool. L'activation intermédiaire change la qualité du groupe partant.

### Q14
> [!INDICATION]
> Conserver un dessin de la chaîne verticale de l'acide tartrique. Vérifier les priorités CIP dans le produit au lieu de déduire les lettres $R,S$ du seul mot « inchangées ».

#### Solution

Dans l'acide, les atomes directement liés à chaque centre sont O, C, C et H. L'oxygène est premier et H dernier. Entre les deux carbones, le carboxyle est classé avant le carbone asymétrique voisin : on compare $(\mathrm O,\mathrm O,\mathrm O)$ à $(\mathrm O,\mathrm C,\mathrm H)$.

Dans la DIOP, O du cycle est toujours premier. Cette fois, le bras $\mathrm{CH_2PPh_2}$ présente $(\mathrm P,\mathrm H,\mathrm H)$ ; P a un numéro atomique supérieur à O. **Le bras externe reste donc deuxième dans le produit final.** Si l'on garde les positions des liaisons aux deux centres, on obtient $(R,R)$.

```text
       CH2PPh2
          |
    H — C* — Oa
          |
   Ob — C* — H
          |
       CH2PPh2
```

C'est une Fischer, avec les liaisons horizontales dirigées vers le lecteur. Il faut **relier Oa et Ob par un seul pont $\mathrm{C(CH_3)_2}$**. Pour le centre du haut, le parcours « O à droite, bras du haut, carbone du bas » est antihoraire dans la page ; H étant en avant, on inverse la lecture, d'où $R$. Le même contrôle donne $R$ en bas. Ce dessin spécifie l'énantiomère demandé sans exploiter son signe de rotation.

### Q15
> [!INDICATION]
> L'excès est une différence, pas la fraction majoritaire. Quelle deuxième équation traduit le fait qu'il n'y a que deux énantiomères ?

#### Solution

Normalisons à une mole de produit. La quantité minoritaire peut être appariée à la même quantité de majoritaire ; ce qui reste est l'excès. Algébriquement :

$$x_{\rm maj}=\frac{1+ee}{2}.$$

$$x_{\rm min}=\frac{1-ee}{2}.$$

Avec $ee=0{,}95$, on trouve **97,5 % de majoritaire et 2,5 % de minoritaire**. Pour la synthèse de la L-Dopa, on vise le précurseur de série $S$. C'est l'identité de la cible qui apporte cette information, pas le nombre positif $|x_R-x_S|$.

## Partie II — Catalyse asymétrique par des acides α-aminés ou organocatalyse asymétrique

La proline possède à la fois une fonction acide et une amine secondaire. En solution aqueuse, on raisonne en termes de protonation ; dans une aldolisation, il faut suivre la formation temporaire d'une liaison covalente entre son azote et le substrat.

**II.A — À propos de la (S)-proline**

### Q16
> [!INDICATION]
> Reconstruire la grandeur à partir de ce que mesure réellement le polarimètre. Que faudrait-il préciser pour que deux laboratoires comparent leurs valeurs ?

#### Solution

L'appareil mesure un angle signé $\alpha$, pas directement un pouvoir spécifique. La loi de Biot rapporte l'angle à la longueur de solution traversée et à la concentration massique :

$$[\alpha]^T_\lambda=\frac{\alpha}{\ell c_m}.$$

Pour la proline, $25$ désigne la température en degrés Celsius et D la raie D du sodium, vers $589\,\mathrm{nm}$. L'unité $\mathrm{degré\,dm^{-1}\,mL\,g^{-1}}$ signifie que $\ell$ est exprimée en dm et $c_m$ en $\mathrm{g\,mL^{-1}}$. Le signe de $-86$ indique une rotation **lévogyre**. Pour comparer des pouvoirs spécifiques il faut aussi travailler dans le même solvant et dans des conditions de composition comparables.

> [!PIEGE]
> $S$ décrit un arrangement de substituants selon les règles CIP ; $(-)$ est le résultat d'une mesure optique. Il n'existe pas de correspondance générale entre les deux.

### Q17
> [!INDICATION]
> Comparer séparément le pH à chacun des deux $\mathrm pK_a$. Compter ensuite les liaisons de l'azote dans le cycle.

#### Solution

À $7>2{,}0$, c'est le carboxylate $\mathrm{COO^-}$ qui domine. À $7<10{,}6$, c'est la forme ammonium de l'amine qui domine. L'azote de la proline est déjà lié à **deux carbones** : protoné, il porte deux H et une charge $+1$, non trois H.

La structure est le cycle **$\mathrm{[-NH_2^+-CH(COO^-)-(CH_2)_3-]}$**, fermé entre la dernière unité méthylène et l'azote. La configuration $S$ est conservée. Les charges ne s'annulent que dans le bilan global : c'est un zwitterion, pas la forme $\mathrm{COOH}$/amine non protonée.

**II.B — Étude préliminaire sur le groupe alcool**

### Q18
> [!INDICATION]
> Traiter le fragment O=C–N=N comme un système conjugué. Déplacer des doublets $\pi$ sans déplacer aucun noyau.

> [!INDICATION]
> Après attaque de la phosphine, compter les liaisons sur P et les doublets de l'azote qui n'a pas été attaqué.

#### Solution

On peut déplacer le doublet $\pi$ de N=N vers la liaison avec le carbone carbonylé voisin et celui de C=O vers O. On obtient :

$$\mathrm{EtO{-}C(=O){-}N{=}N{-}CO_2Et}
\ \longleftrightarrow\
\mathrm{EtO{-}C(O^-){=}N{-}N^+{-}CO_2Et}.$$

La charge positive de cette forme explique le caractère électrophile de l'azote distal. On peut faire le même raisonnement depuis l'autre extrémité : il n'y a pas de préférence entre les deux N de la molécule libre.

Le doublet libre de P forme P–N et la liaison $\pi$ de N=N fournit un doublet à l'autre N. Le produit est donc **$\mathrm{EtO_2C{-}N(P^+Ph_3){-}N^-{-}CO_2Et}$**. P est tétracoordonné et positif ; l'azote négatif a deux liaisons simples. La neutralité totale est conservée.

### Q19
> [!INDICATION]
> Distinguer la préparation d'un bon groupe partant et l'étape qui modifie réellement la géométrie du carbone de l'alcool.

#### Solution

1. **Former le nucléophile.** L'azote chargé négativement du zwitterion capte le proton de $\mathrm{RCO_2H}$. Le carboxylate ainsi libéré est le nucléophile qui entrera dans l'ester.
2. **Activer l'alcool.** L'oxygène de l'alcool attaque le phosphore électrophile. Par transferts de protons et rupture de la liaison P–N, il se forme un alkoxyphosphonium $\mathrm{[R^*{-}O{-}PPh_3]^+}$. Le dérivé azo est finalement réduit en $\mathrm{EtO_2C{-}NH{-}NH{-}CO_2Et}$. À ce stade on n'a pas rompu la liaison entre le carbone stéréogène et son oxygène.
3. **Substituer au carbone.** Un oxygène du carboxylate attaque le carbone stéréogène du côté opposé à C–O. La formation de la nouvelle liaison et le départ de l'oxyde de triphénylphosphine sont couplés. L'ester est formé avec **inversion géométrique**, signature de la $\mathrm{S_N2}$.

> [!METHODE]
> Marquer mentalement l'oxygène de l'alcool. Dans une estérification de Fischer il peut rester lié au carbone de l'alcool ; ici il part avec P. Cette différence permet de retrouver le mécanisme et la stéréochimie.

**II.C — Synthèse du caryophyllène avec étape énantiosélective en présence de (S)-proline**

### Q20
> [!INDICATION]
> Dans la première transformation, repérer un proton acide et un accepteur conjugué. Dans la seconde, ne pas chercher une deuxième addition de Michael : la double liaison de la buténone a déjà servi.

> [!INDICATION]
> Écrire la chaîne apportée par la buténone sur le carbone central de la dicétone. À partir de son extrémité méthyle, compter les atomes jusqu'à un carbonyle du cycle initial.

#### Solution

**Construction de 2.** Soit $A$ le carbone compris entre les deux carbonyles de **1**. La base déprotone $A$ ; le doublet de l'énolate est délocalisé et sa réactivité carbonée permet de former une liaison C–C. Dans la but-3-èn-2-one, le carbone terminal de la double liaison est le carbone $\beta$ du système conjugué. Il constitue un site accepteur dans la BV de l'énone.

Le doublet nucléophile en $A$ forme la liaison $A{-}C_\beta$. En même temps, les électrons de C=C se déplacent vers la liaison au carbone carbonylé et ceux de C=O vers O. La protonation de l'énolate puis le retour à la cétone donnent la **trione 2**, où la partie nouvelle est :

$$\mathrm{A{-}CH_2^{\vphantom{1}}{-}CH_2{-}C(=O){-}CH_3}.$$

C'est une addition conjuguée **1,4**, et non une addition 1,2 au carbonyle qui laisserait C=C intacte.

**Fermeture donnant 3.** L'azote de la proline s'additionne à la cétone de la chaîne latérale. La carbinolamine se déshydrate en iminium ; la perte d'un proton du méthyle donne l'énamine, de terminaison $\mathrm{-C(N_{\rm prol}){=}CH_2}$. Son carbone terminal est nucléophile. Il attaque un des carbonyles du cycle initial, dont le doublet $\pi$ se déplace vers O.

Pour vérifier la taille du cycle, le parcourir à partir du carbonyle attaqué : **carbone attaqué, $A$, deux méthylènes, carbone lié à N, carbone terminal**, puis retour au carbone attaqué. Ce sont bien six atomes. Après protonation de l'alcoolate et hydrolyse de l'iminium, le carbonyle du bras est reconstitué et la proline libérée. **3 est un produit d'aldolisation, pas de crotonisation** : le OH issu du carbonyle attaqué doit rester sur le dessin.

### Q21
> [!INDICATION]
> Justifier chacun des éléments du nom : nature de l'espèce, régénération, distinction entre les deux voies stéréochimiques.

#### Solution

**Organo-** : l'espèce active est un acide aminé, pas un complexe métallique. **Catalyseur** : il est engagé dans une énamine puis régénéré par hydrolyse ; il fournit une voie plus rapide de cyclisation sans entrer dans la formule finale. **Asymétrique** : les façons de présenter l'énamine et le carbonyle l'un à l'autre, équivalentes par réflexion en l'absence d'environnement chiral, ne le sont plus en présence de la même (S)-proline. Les états de transition concurrents sont diastéréoisomères et leurs barrières peuvent différer. L'une des configurations est donc formée plus vite que l'autre.

Il ne s'agit pas de dire que la proline stabilise, à l'équilibre, un énantiomère libre par rapport à l'autre ; l'argument porte ici sur les **vitesses de formation**.

### Q22
> [!INDICATION]
> Suivre séparément les trois oxygènes de 3. Pourquoi n'emploie-t-on pas le réducteur chiral dès le début sur la dicétone ?

> [!INDICATION]
> Dans la séquence 3, identifier l'étape qui agit sur Si, celle qui agit sur le carbone carbonylé et celle qui enlève Si.

#### Solution

**Aménagement de 3 en 4.** $\mathrm{NaBH_4}$ fournit un hydrure à l'un des deux carbonyles ; après protonation, ce site est un alcool secondaire. On exploite une **différence de réactivité des carbonyles**, et non une réduction exhaustive de la dicétone. Le couple DEAD/$\mathrm{PPh_3}$ transforme l'alcool en groupe partant. Sur la voie d'élimination, la perte du groupe oxygéné et d'un H en $\beta$ installe une liaison C=C. Le bilan recherché est de modifier ce site tout en laissant une hydroxycétone **4**, dotée encore du OH de jonction et du second carbonyle. Les traits perdus ne permettent pas de reporter la nouvelle insaturation sur une formule topologique exacte.

**Réduction sélective de 4 en 5.** Le OH déjà présent est temporairement masqué par TMSOTf en présence d'imidazole. L'éther $\mathrm{R{-}O{-}SiMe_3}$ évite d'engager ce OH libre dans la réaction avec le borane. $\mathrm{BH_3}$, fourni complexé à $\mathrm{SMe_2}$, réduit le carbonyle restant ; l'inducteur chiral favorise une des deux faces et fixe l'orientation du nouvel alcool. Ce n'est pas $\mathrm{SMe_2}$ qui apporte la chiralité. Enfin le fluorure du réactif HF/triéthylamine attaque le silicium. La rupture O–Si et la protonation restituent le premier OH sans inverser son carbone.

**Intérêt de l'ordre choisi :** traiter différemment deux carbonyles, puis disposer dans **5** de deux OH dont la position relative permettra une fragmentation stéréocontrôlée.

### Q23
> [!INDICATION]
> Des deux alcools de 5, lequel offre à TsCl le site le moins encombré ? Lequel peut encore être déprotoné après cette opération ?

> [!INDICATION]
> Sur la chaîne à cinq atomes O–C–C–C–O du monotosylate, partir du doublet de l'alcoolate et pousser les électrons jusqu'au groupe partant.

#### Solution

Un équivalent de TsCl en pyridine tosyle préférentiellement **l'alcool secondaire issu de la réduction**, moins encombré que l'alcool tertiaire de jonction. Pour obtenir la structure de l'intermédiaire, conserver toutes les liaisons et configurations de **5**, remplacer le OH secondaire par $\mathrm{O{-}SO_2{-}C_6H_4{-}CH_3}$ (méthyle en para) et laisser le OH tertiaire inchangé. Il s'agit d'une réaction de l'oxygène sur le soufre : le carbone secondaire ne subit pas de substitution à ce stade.

Suivons la chaîne $\mathrm{HO{-}C_a{-}C_b{-}C_c{-}OTs}$. NaH arrache le proton du OH libre ; le dégagement de $\mathrm{H_2}$ accompagne la formation de l'alcoolate. Les flèches électroniques de la fragmentation sont alors :

| Doublet de départ | Destination |
|---|---|
| doublet de $\mathrm{O^-}$ | liaison $\pi$ de $\mathrm{O{=}C_a}$ |
| liaison $\sigma$ de $\mathrm{C_a{-}C_b}$ | liaison $\pi$ de $\mathrm{C_b{=}C_c}$ |
| liaison $\sigma$ de $\mathrm{C_c{-}O}$ | oxygène du tosylate sortant |

Les trois mouvements sont concertés. Les liaisons $\mathrm{C_a{-}C_b}$ et $\mathrm{C_c{-}O}$ doivent pouvoir se placer anti-périplanaires. C'est notamment pour cette raison que l'orientation du OH installé à la séquence précédente importe. **La rupture C–C ouvre la jonction entre les cycles et dégage le grand cycle à neuf, portant un carbonyle et une insaturation.**

> [!PIEGE]
> La base ne fait pas simplement une élimination de TsOH. Une telle élimination n'expliquerait ni l'apparition de la cétone ni la rupture d'une liaison du squelette.

### Q24
> [!INDICATION]
> Suivre le carbone de l'ester méthylique de 6. À quel degré de réduction faut-il l'amener pour que TsCl puisse agir ? Pour la dernière transformation, comparer le nombre de carbones de 7 à celui de la cible.

#### Solution

Le carbone carbonylé de $\mathrm{-CO_2Me}$ peut devenir un carbone de $\mathrm{-CH_2OH}$ par réduction au DIBAL puis hydrolyse. Il faut disposer d'assez d'hydrure et ne pas se placer dans le régime usuel d'arrêt à l'aldéhyde (quantité limitée à basse température). **C'est l'alcool, et non l'aldéhyde, que l'on peut ensuite tosyler.** Une autre fonction carbonylée libre et réductible ne saurait être supposée indifférente au DIBAL sans justification par la structure.

TsCl/pyridine fournit le tosylate primaire ; la pyridine reçoit l'acidité libérée. Le tert-butanolate de potassium est une base forte, volumineuse. Pour le motif $\mathrm{>{}CH{-}CH_2OTs}$, il peut arracher le H en $\beta$ pendant que part $\mathrm{TsO^-}$ : c'est une E2, qui donne $\mathrm{>C{=}CH_2}$. Il faut donc vérifier sur **6** la présence de ce H et sur **7** les deux carbones entre lesquels s'est formée la liaison.

Pour terminer, le caryophyllène exige notamment une **double liaison exocyclique $\mathrm{>C{=}CH_2}$**. Si le dessin de **7** est celui de la cétone correspondante, la transformation à proposer est :

$$\mathrm{>C{=}O + Ph_3P{=}CH_2 \longrightarrow >C{=}CH_2 + Ph_3P{=}O}.$$

L'ylure peut être préparé par déprotonation d'un sel de méthyltriphénylphosphonium. Cette proposition de Wittig **ajoute un carbone** ; elle ne s'applique pas si **7** présente déjà cet exométhylène et qu'il reste une autre fonction oxygénée à transformer. Les liaisons de **6** et **7** ne figurent pas dans le texte transmis : ni le repérage sur le cycle ni la dernière opération ne sont déterminés de façon univoque par les seuls noms des réactifs.

## Partie III — Catalyse asymétrique par des enzymes

Il y a deux expériences distinctes. Dans la première, la sélectivité de l'enzyme rend possible un bilan quantitatif à partir de deux signaux RMN. Dans la seconde, deux enzymes sont couplées pour obtenir un produit coloré à raison d'une molécule par molécule à doser.

**III.A — Suivi cinétique de l'hydrolyse d'un amide catalysée par l'acylase**

### Q25
> [!INDICATION]
> Couper la liaison amide, puis ajuster les formes acido-basiques des produits au pH demandé. Vérifier la charge totale.

#### Solution

La N-acétylméthionine porte $\mathrm{CH_3CO{-}NH{-}}$ et sa fonction carboxyle est sous forme carboxylate. L'hydrolyse rend à l'acide aminé sa fonction amine libre, qui est principalement **protonée** à pH 7. Le fragment à deux carbones est l'acétate, car le pH est supérieur au $\mathrm pK_a$ de l'acide acétique. En posant $\mathrm{R=CH_2CH_2SCH_3}$ :

$$\mathrm{CH_3CONH{-}CH(R){-}COO^- + H_2O
\longrightarrow CH_3COO^- + {}^+H_3N{-}CH(R){-}COO^-}.$$

La charge vaut $-1$ à gauche et à droite. Le centre asymétrique du substrat $S$ n'est pas le site de la coupure ; c'est la liaison entre N et le carbonyle de l'acétyle qui disparaît.

### Q26
> [!INDICATION]
> L'indice de $A_R$ désigne le signal des réactifs. Ce signal contient-il seulement l'énantiomère de configuration $R$ ?

> [!INDICATION]
> Normaliser par la somme des deux intégrations. Le nombre total de protons portés par les carbones asymétriques change-t-il ?

#### Solution

Notons $[R]$ et $[S]$ les concentrations des amides intacts, $[P]$ celle du produit. Il reste en permanence $C_0$ d'amide $R$, tandis que la matière de la série $S$ se répartit entre amide et produit :

$$[S]+[P]=C_0.$$

Au sein d'un même spectre, le facteur de proportionnalité $h$ des intégrales est commun aux deux signaux, puisqu'on intègre un proton par molécule. Il vient :

$$A_R=h(C_0+[S]).$$

$$A_P=h(C_0-[S]).$$

La somme vaut $2hC_0$ et la différence $2h[S]$. Le facteur instrumental disparaît dans le rapport :

$$\boxed{[S]=C_0\frac{A_R-A_P}{A_R+A_P}}$$

On répète l'opération pour chaque temps avec les aires à 4,1 et 3,7 ppm. La vitesse est l'opposé de la pente de $[S](t)$. Une estimation intérieure, si les instants voisins sont à peu près régulièrement espacés, est :

$$v_i\simeq-\frac{[S]_{i+1}-[S]_{i-1}}{t_{i+1}-t_{i-1}}.$$

On peut aussi ajuster localement la courbe avant de la dériver. Les concentrations en $\mathrm{mmol\,L^{-1}}$ et les temps en minutes donnent directement les unités du tableau. Rigoureusement $C_0$ est la concentration initiale **dans le tube** ; le sujet néglige la dilution par $0{,}010\,\mathrm{mL}$ ajoutés à $1{,}0\,\mathrm{mL}$.

> [!METHODE]
> Tester la formule aux limites : au départ $A_P=0$ et $[S]=C_0$ ; à hydrolyse complète de la série $S$, $A_R=A_P$ et $[S]=0$. Le signal des réactifs ne s'annule jamais.

### Q27
> [!INDICATION]
> Utiliser les douze points plutôt qu'une paire de valeurs. Dans la forme linéaire du document 2, repérer à quel paramètre correspond l'ordonnée à l'origine.

> [!INDICATION]
> Se demander si le plateau est mesuré ou seulement extrapolé, et quelles mesures une transformation en inverses fait peser le plus lourd.

#### Solution

Avec les unités du tableau, entrer $X_i=1/[S]_i$ et $Y_i=1/v_i$. La droite des moindres carrés est de la forme :

$$Y=aX+b.$$

Les valeurs numériques sont **$a\simeq13{,}57\,\mathrm{min}$** et **$b\simeq0{,}1487\,\mathrm{L\,min\,mmol^{-1}}$**. Dans la forme donnée par le document, $b=1/v_{\max}$ et $a=K_M/v_{\max}$. D'où :

$$\boxed{v_{\max}\simeq6{,}7\ \mathrm{mmol\,L^{-1}\,min^{-1}}}$$

$$\boxed{K_M\simeq91\ \mathrm{mmol\,L^{-1}}}$$

La droite rend assez bien compte du nuage ($R^2$ voisin de $0{,}99$ dans ces coordonnées), mais cela ne rend pas l'extrapolation précise. En effet, la plus forte concentration mesurée, $97{,}6\,\mathrm{mmol\,L^{-1}}$, est du même ordre que $K_M$, alors qu'il faudrait $[S]\gg K_M$ pour observer directement $v_{\max}$. D'autre part, une même erreur absolue sur $v$ entraîne une erreur beaucoup plus grande sur $1/v$ quand $v$ est faible.

Pour contrôler la sensibilité du calcul, on peut ajuster **les vitesses elles-mêmes**. Pour une valeur d'essai $K$, poser $f_i=[S]_i/(K+[S]_i)$ et minimiser la somme des $(v_i-Vf_i)^2$. À $K$ fixé, le meilleur $V$ vaut :

$$V=\frac{\sum_i f_i v_i}{\sum_i f_i^2}.$$

En faisant varier $K$, on trouve approximativement $K_M=0{,}114\,\mathrm{mol\,L^{-1}}$ et $v_{\max}=7{,}8\,\mathrm{mmol\,L^{-1}\,min^{-1}}$. La différence avec la double inversion reflète le choix des poids. **La saturation est compatible avec les données ; des décimales supplémentaires sur les deux paramètres ne sont pas justifiées**, d'autant que les vitesses sont des dérivées expérimentales.

**III.B — Dosage d'un exhausteur de goût mettant en œuvre deux enzymes**

### Q28
> [!INDICATION]
> Faire le bilan des deux réactions en éliminant le coenzyme. Quelle espèce mesurée est alors un compteur des molécules de glutamate ?

> [!INDICATION]
> Partir de la cuve, remonter à la prise d'essai, puis au gramme de poudre. Ne convertir en sachets qu'à la toute fin.

#### Solution

**1. Stœchiométrie.** La première enzyme produit un NADH par glutamate désaminé. La seconde consomme ce NADH et forme un formazan, ce qui entraîne la première transformation vers les produits. Pour un dosage conduit à son terme, $n_{\rm formazan}=n_{\rm glutamate}$ dans la prise. C'est le glutamate libre accessible à l'enzyme que l'on mesure, indépendamment de son origine dans le produit.

**2. Signal utile.** Le zéro ayant été réglé sur l'eau, les réactifs eux-mêmes contribuent à l'absorbance. On retient la variation dans l'essai **moins la variation du témoin** :

$$\Delta A=(0{,}216-0{,}102)-(0{,}105-0{,}100)=0{,}109.$$

Corriger aussi le très faible fond propre au potage pour la dilution lors de l'ajout final de GLDH ne changerait pas les chiffres significatifs.

**3. Cuve et prise d'essai.** Avec $\ell=1{,}0\,\mathrm{cm}$, on doit utiliser $\epsilon=1{,}99\times10^4\,\mathrm{L\,mol^{-1}\,cm^{-1}}$. Par Beer-Lambert :

$$c_{\rm formazan}=\frac{\Delta A}{\epsilon\ell}\simeq5{,}48\times10^{-6}\ \mathrm{mol\,L^{-1}}.$$

Le volume **final** est $3{,}10\,\mathrm{mL}$, GLDH comprise. La cuve contient donc environ $1{,}70\times10^{-8}\,\mathrm{mol}$ de formazan. À titre de contrôle, l'INT introduit représente $2{,}4\times10^{-7}\,\mathrm{mol}$ : il est bien en excès. Cette quantité de glutamate vient de seulement $0{,}10\,\mathrm{mL}$ de solution de poudre :

$$C_{\rm potage}=c_{\rm formazan}\frac{3{,}10}{0{,}10}
\simeq1{,}70\times10^{-4}\ \mathrm{mol\,L^{-1}}.$$

**4. De la poudre aux sachets.** La DJA du sujet étant donnée en **glutamate de sodium**, on traduit la quantité en masse de $\mathrm{C_5H_8NO_4Na}$ anhydre ($169{,}1\,\mathrm{g\,mol^{-1}}$), et non en masse de l'acide. On obtient $0{,}0287\,\mathrm g$ par litre de solution ; comme ce litre correspond à $1{,}00\,\mathrm g$ de poudre, la teneur est **$28{,}7\,\mathrm{mg\,g^{-1}}$**, soit $2{,}87\,\%$ en masse.

Pour une masse corporelle estimée à $70\,\mathrm{kg}$, la DJA de l'énoncé est $8{,}4\,\mathrm g$ de GMS, soit environ $293\,\mathrm g$ de poudre. Plus généralement, avec $M$ en kg et $m_s$ la masse sèche par sachet en g :

$$\boxed{N_{\max}=\left\lfloor\frac{120\,M}{28{,}7\,m_s}\right\rfloor}$$

C'est une **borne calculée si le potage est le seul apport considéré**. Il faut la masse nette de poudre de la figure 14 pour annoncer un nombre entier pour ce produit ; ni le volume d'eau de reconstitution ni la masse d'une assiette ne peuvent la remplacer.

## Partie IV — Catalyse asymétrique acido-basique

La résine fournit l'acide, la polarimétrie fournit la composition et le plateau fournit la constante d'équilibre. Aucun de ces trois rôles n'est interchangeable : en particulier, le catalyseur accélère l'établissement de l'équilibre sans en fixer la position.

**IV.A — Synthèse de la résine « Amberlyst 15 dry »**

### Q29
> [!INDICATION]
> Imaginer la fin de la manipulation : où se trouve l'acide, et comment le séparer du produit ?

#### Solution

Les groupes acides sont fixés sur des billes solides. On peut ainsi **séparer le catalyseur par filtration** au lieu de neutraliser un acide dissous et de séparer les sels obtenus. La récupération des billes permet aussi d'envisager leur réemploi. C'est un avantage de la catalyse hétérogène ; il n'est pas nécessaire de prétendre que la résine serait un acide plus fort que l'acide sulfurique.

### Q30
> [!INDICATION]
> Dessiner la base conjuguée et chercher plusieurs écritures qui ne diffèrent que par la position de la charge négative.

#### Solution

Après le départ de $\mathrm H^+$, on obtient le benzènesulfonate $\mathrm{C_6H_5SO_3^-}$. Dans une formule de Lewis usuelle, un oxygène porte la charge $-$ ; en déplaçant les doublets, chacun des trois oxygènes peut jouer ce rôle. La charge réelle est délocalisée sur ces atomes électronégatifs. La base conjuguée est ainsi fortement stabilisée et le groupe sulfonyle exerce également un effet inductif attracteur. **La déprotonation est très favorable dans l'eau.** L'explication principale ne réclame pas de délocaliser la charge dans le noyau benzénique.

### Q31
> [!INDICATION]
> Rétablir la double liaison dont l'ouverture donne le motif du polystyrène. Refaire le raisonnement pour un monomère portant deux de ces liaisons.

#### Solution

Le motif $\mathrm{-CH_2-CH(C_6H_5)-}$ provient du **styrène $\mathrm{CH_2{=}CH{-}C_6H_5}$**. Dans le divinylbenzène, deux fonctions vinyle sont attachées au même noyau. Si l'une s'incorpore à une chaîne et l'autre à une autre chaîne, le noyau les relie covalemment. La multiplication de ces ponts réalise la **réticulation**. Le réseau ne se dissout pas comme des macromolécules indépendantes, ce qui convient à une résine que l'on veut filtrer.

### Q32
> [!INDICATION]
> Le dosage porte sur 200 mg de produit final. Combien de protons une fonction sulfonique peut-elle fournir à la soude ?

#### Solution

Le bilan du titrage est :

$$\mathrm{ArSO_3H+HO^-\longrightarrow ArSO_3^-+H_2O}.$$

Il y a donc un équivalent de base par site acide accessible. On adopte le volume d'équivalence de la version numérotée « Q », soit $10{,}4\,\mathrm{mL}$. La quantité dans la prise d'essai est :

$$n=C_{\rm NaOH}V_E=1{,}04\times10^{-3}\ \mathrm{mol}.$$

D'où, pour $0{,}200\,\mathrm g$ de résine sèche :

$$\boxed{q=5{,}20\ \mathrm{mmol\,g^{-1}}}$$

On identifie cette capacité au nombre de millimoles de cycles sulfonés par gramme si chaque cycle fonctionnalisé porte un seul $\mathrm{SO_3H}$ et si les lavages ont éliminé l'acide libre.

### Q33
> [!INDICATION]
> Le gramme du résultat précédent est-il un gramme de polymère avant ou après sulfonation ? Écrire le gain de masse pour un site créé.

> [!INDICATION]
> Revenir à la masse du polymère avant traitement, puis compter un noyau par monomère en respectant les **fractions massiques** annoncées.

#### Solution

Lorsqu'un noyau passe de Ar–H à $\mathrm{Ar{-}SO_3H}$, il gagne globalement $\mathrm{SO_3}$, pas $\mathrm{H_2SO_4}$. Le gain molaire est $184-104=80\,\mathrm{g\,mol^{-1}}$. Sur une base de calcul de **$1{,}000\,\mathrm g$ de résine finale**, les $5{,}20\,\mathrm{mmol}$ dosées correspondent à $0{,}416\,\mathrm g$ gagnés. Il ne reste donc que $0{,}584\,\mathrm g$ de squelette initial.

Pour chaque gramme de ce squelette, $0{,}96\,\mathrm g$ étaient du styrène et $0{,}04\,\mathrm g$ du divinylbenzène. Malgré ses deux vinyles, le divinylbenzène apporte **un seul noyau**. Si l'on prend une monosulfonation possible par noyau :

$$n_{\rm sites,th}=0{,}584\left(\frac{0{,}96}{104}+\frac{0{,}04}{130}\right)
\simeq5{,}57\ \mathrm{mmol}.$$

Le rendement en sites sulfonés est donc :

$$\boxed{\eta=\frac{5{,}20}{5{,}57}\simeq93{,}4\,\%}$$

Si un modèle ne considère que les noyaux des unités styréniques comme fonctionnalisables, leur quantité est $0{,}584\times0{,}96/104\simeq5{,}39\,\mathrm{mmol}$. En attribuant tous les sites observés à ces unités, on obtient alors $96{,}5\,\%$. Ce second résultat correspond à un autre choix du nombre théorique de sites.

> [!PIEGE]
> Diviser une capacité en $\mathrm{mol/g}$ par celle d'une résine totalement sulfonée ne donne pas exactement la fraction de noyaux transformés : les deux grammes comparés ne contiennent pas la même masse de squelette initial.

**IV.B — Suivi cinétique de l'isomérisation de la (−)-menthone en (+)-isomenthone**

### Q34
> [!INDICATION]
> La longueur de la cuve, la concentration et les conditions de mesure doivent toutes pouvoir être retrouvées dans le protocole.

#### Solution

Peser le composé pur, préparer dans une fiole jaugée une solution éthanolique de concentration massique connue. Travailler à la température et à la longueur d'onde pour lesquelles on veut le pouvoir spécifique, par exemple $25\,^\circ\mathrm C$ et raie D du sodium. Avec la cuve de longueur $\ell$ connue, régler le zéro sur l'éthanol, puis remplir avec la solution sans laisser de bulle sur le faisceau. Mesurer la rotation **avec son signe**.

La loi de Biot conduit à $[\alpha]^T_\lambda=\alpha/(\ell c_m)$. Une gamme de concentrations permet de vérifier que $\alpha$ est proportionnel à $c_m$ ; la pente divisée par la longueur de cuve fournit alors le pouvoir spécifique. Avec $\ell$ en dm et $c_m$ en $\mathrm{g\,mL^{-1}}$, l'unité est celle de l'annexe.

### Q35
> [!INDICATION]
> L'énolisation rend localement un carbone plan. Est-ce que cette transformation inverse tous les centres stéréogènes de la molécule ?

#### Solution

Au voisinage du carbonyle, l'énol formé sous catalyse acide peut se reprotoner sur l'une ou l'autre face. C'est la configuration du carbone portant l'isopropyle qui peut ainsi changer ; le centre portant le méthyle ailleurs sur le cycle ne s'inverse pas. La menthone et l'isomenthone étudiées sont des **épimères**, donc des diastéréoisomères.

Les valeurs $-29{,}6$ et $+91{,}7$ ne sont pas exactement opposées. C'est normal pour deux diastéréoisomères : il n'y a pas de relation imposée entre leurs pouvoirs rotatoires. Leurs signes différents ne suffiraient absolument pas à les qualifier d'énantiomères.

### Q36
> [!INDICATION]
> Calculer la concentration massique **totale en cétones**, non celle du contenu entier de la cuve. La rotation du mélange est la somme de deux contributions signées.

> [!INDICATION]
> Faire le calcul aussi à $t=0$ ; ne pas remplacer la mesure initiale par une pureté supposée de 100 %.

#### Solution

Les $15\,\mathrm{mL}$ de matériau cétonique apportent, avec la densité donnée, environ $13{,}425\,\mathrm g$ d'isomères. Si les volumes s'additionnent, cette masse est répartie dans $30\,\mathrm{mL}$ : $c_T=0{,}4475\,\mathrm{g\,mL^{-1}}$. On néglige ici les différences de masse volumique entre isomères et on applique les pouvoirs spécifiques tabulés aux échantillons mesurés.

Posons $w_I$ la fraction massique d'isomenthone, $a_I=+91{,}7$ son pouvoir spécifique, $a_M=-29{,}6$ celui de la menthone. L'additivité s'écrit :

$$\alpha=\ell c_T\big((1-w_I)a_M+w_Ia_I\big).$$

Comme $\ell=1\,\mathrm{dm}$, le mélange entièrement constitué de menthone donnerait $-13{,}25^\circ$, celui entièrement constitué d'isomenthone environ $+41{,}0^\circ$. L'angle situe donc le mélange **entre ces deux valeurs**, et non entre deux rotations égales et opposées. La formule d'interpolation est :

$$w_I=\frac{\alpha/(\ell c_T)-a_M}{a_I-a_M}.$$

| Rotation utilisée | Fraction d'isomenthone | Fraction de menthone |
|---|---:|---:|
| $-10{,}3^\circ$ au départ | 0,054 | 0,946 |
| $+4{,}4^\circ$ au plateau | 0,325 | 0,675 |

Les fractions molaires sont les mêmes puisque les deux isomères ont la même masse molaire. **Au départ : environ 95 % de menthone ; à l'équilibre : encore environ 68 %.** Dans le modèle à deux constituants, le réactif de départ contient déjà un peu d'isomenthone. La température des lectures et l'approximation sur les volumes limitent la précision de ce diagnostic.

> [!PIEGE]
> Un angle final positif ne prouve pas une majorité de l'espèce dextrogyre. Ici, à masse égale, l'isomenthone fait tourner le plan de polarisation environ trois fois plus que la menthone en valeur absolue.

### Q37
> [!INDICATION]
> Écrire d'abord les deux lignes d'un tableau d'avancement volumique. Ne pas prendre la concentration initiale d'isomenthone nulle si l'on utilise le résultat précédent.

#### Solution

Notons $M_0$ et $I_0$ les concentrations **molaires** initiales. Au cours de la réaction de gauche à droite, on perd $x$ de menthone et on gagne $x$ d'isomenthone. L'étape directe a donc pour vitesse $k_1(M_0-x)$ et l'étape inverse $k_{-1}(I_0+x)$ dans le modèle à deux ordres un. La quantité de catalyseur et la température sont fixées.

La vitesse d'avancement est la différence de ces vitesses :

$$\frac{\mathrm dx}{\mathrm dt}=k_1(M_0-x)-k_{-1}(I_0+x).$$

En regroupant les termes :

$$\boxed{\frac{\mathrm dx}{\mathrm dt}+(k_1+k_{-1})x=k_1M_0-k_{-1}I_0}$$

La condition initiale est $x(0)=0$, même si $I_0\ne0$ : l'avancement est compté par rapport à l'état initial, ce n'est pas la concentration totale en produit.

### Q38
> [!INDICATION]
> Un plateau signifie que la vitesse nette s'annule, pas que chacune des deux réactions s'arrête.

#### Solution

À l'équilibre il n'y a plus de variation macroscopique de composition. Substituer $\mathrm dx/\mathrm dt=0$ à gauche de l'équation cinétique conduit à l'égalité des deux flux :

$$k_1(M_0-x_{\rm éq})=k_{-1}(I_0+x_{\rm éq}).$$

L'avancement limite vaut donc :

$$\boxed{x_{\rm éq}=\frac{k_1M_0-k_{-1}I_0}{k_1+k_{-1}}}$$

En soustrayant l'équation du plateau de celle à temps quelconque, on trouverait aussi $\mathrm dx/\mathrm dt=-(k_1+k_{-1})(x-x_{\rm éq})$ : l'écart au plateau décroît exponentiellement dans ce modèle.

### Q39
> [!INDICATION]
> Dans l'égalité des flux, regrouper les constantes de vitesse d'un côté et les concentrations à l'équilibre de l'autre. Bien garder le sens menthone vers isomenthone.

#### Solution

On obtient :

$$\frac{k_1}{k_{-1}}=\frac{I_0+x_{\rm éq}}{M_0-x_{\rm éq}}.$$

Le membre de droite n'est autre que le rapport des concentrations finales. Inutile de déterminer $x_{\rm éq}$ en $\mathrm{mol\,L^{-1}}$ : les deux concentrations ont le même facteur de proportionnalité à leur fraction molaire. Ainsi :

$$\boxed{\frac{k_1}{k_{-1}}\simeq\frac{0{,}325}{0{,}675}\simeq0{,}482}$$

Avec l'approximation des activités proportionnelles aux concentrations avec le même facteur, ce rapport est **$K^\circ$ à $65\,^\circ\mathrm C$**. Sa valeur inférieure à 1 est en accord avec la prédominance finale de la menthone.

### Q40
> [!INDICATION]
> Il s'agit de la variation d'une constante **d'équilibre**, non d'une constante de vitesse. Identifier d'abord le signe attendu, puis convertir les températures.

#### Solution

La relation de van 't Hoff est $\mathrm d\ln K^\circ/\mathrm dT=\Delta_{\rm r}H^\circ/(RT^2)$. En supposant l'enthalpie standard sensiblement constante entre les deux températures :

$$\ln\left(\frac{K_2^\circ}{K_1^\circ}\right)
=\frac{\Delta_{\rm r}H^\circ}{R}\left(\frac1{T_1}-\frac1{T_2}\right).$$

Les deux températures **d'équilibre** sont $338{,}15\,\mathrm K$ et $384{,}15\,\mathrm K$. Le $25\,^\circ\mathrm C$ de l'annexe de polarimétrie n'intervient pas dans cette différence. En conservant les constantes dans le même sens d'isomérisation :

$$\boxed{\Delta_{\rm r}H^\circ
=\frac{8{,}31\ln(1{,}38/0{,}482)}{1/338{,}15-1/384{,}15}
\simeq+2{,}47\times10^4\ \mathrm{J\,mol^{-1}}}$$

**Le sens direct est endothermique.** L'élévation de température augmente effectivement la constante d'équilibre en faveur de l'isomenthone.

## Bilan

- **Sélectivité :** désigner d'abord les deux voies concurrentes. Des faces, des fonctions ou des substrats différents ne définissent pas la même sélectivité.
- **Mécanismes :** suivre les doublets et un petit nombre d'atomes repères. L'oxygène de l'alcool en Mitsunobu, le méthyle de la buténone en aldolisation et les trois carbones contigus en fragmentation suffisent à retrouver les étapes décisives.
- **Mesures :** écrire ce que voit l'instrument avant de chercher la grandeur demandée. Une aire RMN additionne ici deux réactifs ; une absorbance concerne la cuve finale ; un angle polarimétrique additionne deux contributions de signes opposés.
- **Contrôles :** préciser la base de masse d'un rendement, comparer la plage de mesures au plateau cinétique attendu et vérifier le signe d'une enthalpie par le sens de variation de $K^\circ$.
