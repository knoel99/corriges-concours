# Mines-Ponts PC — Chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Deux problèmes indépendants occupent les quatre heures de l'épreuve. Dans le premier (Q1–Q31), on doit reconnaître le même squelette carboné au fil de deux synthèses : suivre **l'origine de l'oxygène du cycle** aide davantage que redessiner la molécule entière à chaque étape. Le second (Q32–Q65) change plusieurs fois d'échelle : espèce dissoute, film sur une électrode, maille cristalline, jonction entre matériaux. Un bilan en moles de zinc reste utile à chacune de ces échelles.

Une répartition possible est de consacrer environ 1 h 45 à la chimie organique, 2 h à la chimie du zinc et le reste aux vérifications. Les questions de protection (Q9, Q23), de comptage électronique (Q25, Q50–Q51) et les bilans Q45 et Q58 sont abordables indépendamment d'un mécanisme antérieur manqué. Sans calculatrice, garder les puissances de dix jusqu'au bout évite de compliquer les Q36–Q39.

**Mode de lecture.** Chercher d'abord avec l'indication, puis comparer la solution. Les figures absentes de l'extrait ne sont pas remplacées par des lectures fictives : ainsi les constantes permettent de retrouver les frontières de la figure 3, mais pas la position du point A1 de la figure 9.

## Le zoapatanol — Questions préliminaires

Il faut distinguer trois informations indépendantes : la connectivité, la perspective des liaisons et le déplacement chimique. Chacune répond à une question différente.

### Q1
> [!INDICATION]
> Pour départager deux substituants dont le premier atome est C, lister par numéro atomique décroissant les trois atomes suivants, sans revenir vers le centre étudié.

> [!INDICATION]
> En C2′, ne pas supposer que le quatrième substituant est H. Repérer d'abord lequel doit être orienté vers l'arrière pour lire le sens de rotation.

#### Solution

En C2′, O1′ l'emporte d'emblée. Pour les trois carbones directement liés, la comparaison est :

| Voie | Atomes rencontrés au rang suivant |
|---|---|
| Via C3′ | O, C, H |
| Via le méthylène de la chaîne latérale | C, H, H |
| Via le méthyle | H, H, H |

L'ordre est donc **O1′ > C3′ > chaîne latérale > Me**. En C3′, OH est premier, H dernier. Le carbone C2′ est lié à O et à deux C, tandis que C4′ est un méthylène : **OH > C2′ > C4′ > H**.

Il reste à orienter Me vers l'arrière pour C2′, H pour C3′. Dans chaque cas $1\to2\to3$ horaire se lit $R$ et antihoraire $S$ ; si le groupe 4 pointe vers soi, on inverse la lecture. **Les coins pleins ou hachurés sont perdus dans la source textuelle.** L'image miroir conserverait toutes les priorités ci-dessus en inversant les deux descripteurs.

> [!PIEGE]
> « Dextrogyre » décrit le résultat d'une mesure optique sur la molécule entière. Ce n'est pas une règle de nomenclature donnant $R$ à un centre particulier.

### Q2
> [!INDICATION]
> Chercher deux fragments du type ${=}\mathrm{CH-CH_2-X}$. Pour chaque fragment, prévoir séparément l'intégration et la multiplicité des deux signaux.

#### Solution

Le fragment exocyclique est $\mathrm{{=}CH(1'')-CH_2(2'')OH}$. Le méthylène, voisin d'oxygène, est le plus déblindé des deux méthylènes du tableau : **4,20 ppm, 2 H**. Dans la chaîne prényle on lit $\mathrm{{=}CH(3)-CH_2(4)-C(O)}$ : le méthylène allylique, également en $\alpha$ d'une cétone, donne **3,16 ppm, 2 H**. Chaque méthylène est couplé à **un** proton vinylique, d'où son doublet apparent.

Réciproquement, les deux protons vinyliques sont couplés chacun à deux H de méthylène avec le même $J$ à la résolution indiquée : **deux triplets de 1 H**. On attribue usuellement 5,30 ppm à H3 et 5,47 ppm à H1″. Les deux $J$ étant identiques, la seule multiplicité ne démontre pas l'ordre des deux déplacements.

Enfin C1 et C1‴ sont les deux méthyles du motif $\mathrm{(Me)_2C{=}CH}$. L'un est du même côté de la double liaison que le méthylène, l'autre du côté opposé. Ils donnent **1,73 et 1,63 ppm, deux singulets de 3 H** : il n'y a pas de H vicinal sur leur carbone de rattachement. Le tableau ne dit pas quel singulet est spécifiquement C1.

## Synthèse de R. Chen (1980)

Cette synthèse assemble deux fragments par une liaison C–C, puis ferme le cycle par une liaison C–O. On peut limiter les mécanismes aux atomes qui changent de voisins, à condition de conserver les distances le long de la chaîne.

### Q3
> [!INDICATION]
> L'une des trois doubles liaisons du dérivé du myrcène est voisine de OH. Comment faire intervenir ce groupe dans la sélection du site d'époxydation ?

#### Solution

Choisir une **époxydation dirigée d'alcool allylique**, par exemple par $\mathrm{tBuOOH}$ avec $\mathrm{VO(acac)_2}$ catalytique. L'alcool peut se lier au centre métallique ; le transfert d'oxygène depuis le peroxyde activé est alors favorisé sur la double liaison voisine plutôt que sur le diène éloigné. On obtient **5**, en conservant les deux liaisons $\pi$ utiles à l'étape suivante.

Pour le bilan électronique, comparer les deux carbones initialement vinyliques. La perte d'une composante de liaison C–C ne change pas leur nombre d'oxydation ; en revanche, dans l'époxyde, chacun partage un doublet avec un O plus électronégatif que lui. **Chacun s'oxyde d'une unité**, soit deux unités pour le squelette organique.

### Q4
> [!INDICATION]
> Numéroter successivement les quatre atomes du diène. Le dibromure de l'énoncé conserve une double liaison, mais pas à son emplacement initial.

> [!INDICATION]
> Après formation du premier lien C–Br, suivre la délocalisation possible de la charge positive avant de placer le bromure nucléophile.

#### Solution

Notons le diène $\mathrm{CH_2=C(R)-CH=CH_2}$. Comme dans le document 1, une double liaison attaque un atome de Br du dibrome pendant la rupture hétérolytique de Br–Br. On représente d'abord un pont bromonium sur cette double liaison. Dans ce système conjugué, son ouverture du côté du carbone interne s'écrit avec les deux formes limites :

$$\mathrm{BrCH_2-C^+(R)-CH=CH_2\ \longleftrightarrow\ BrCH_2-C(R)=CH-CH_2^+}$$

Le bromure peut donc attaquer **le carbone terminal opposé** : on rend compte de **6**, $\mathrm{BrCH_2-C(R)=CH-CH_2Br}$. Cette écriture décrit la répartition de la charge, sans exiger que l'on puisse isoler un carbocation libre. C'est une **addition 1,4**. Un équivalent de $\mathrm{Br_2}$ a fourni les deux Br de **6** ; un autre pourrait bromer la liaison centrale qui vient de se former.

> [!METHODE]
> Sur un diène, contrôler à la fin quatre choses : nombre de Br introduits, position des Br, position de la double liaison résiduelle et conservation du nombre de carbones.

### Q5
> [!INDICATION]
> Dans KOAc, identifier l'atome porteur du doublet nucléophile. L'énoncé emploie un excès de sel : chercher tous les sites substituables de même type.

#### Solution

Pour garder la trace du futur cycle, notons $E(X,Y,Z)$ la chaîne

$$\mathrm{X-CH_2-C_a(Me)-CH_b-(CH_2)_2-C(CH_2Y)=CH-CH_2Z}$$

où **un même O est lié à $a$ et à $b$** pour former l'époxyde. Dans **6**, $X=\mathrm{OH}$ et les deux autres groupes sont Br. L'éthanoate attaque par O un $\mathrm{CH_2Br}$ primaire, avec départ de bromure. La réaction se produit aux deux extrémités allyliques.

**7 est $E(\mathrm{OH,OAc,OAc})$** : il contient un alcool libre, deux esters $\mathrm{-CH_2-O-C(O)CH_3}$ et l'époxyde intact. L'acétone, solvant polaire aprotique, convient à ces substitutions.

### Q6
> [!INDICATION]
> Le site électrophile de TsCl n'est pas un carbone aromatique. Comparer $\mathrm{RCOCl}$ et $\mathrm{ArSO_2Cl}$ en repérant l'atome auquel est lié Cl.

#### Solution

Le seul OH libre de **7** possède un doublet disponible. Il attaque **le soufre** de $\mathrm{p\!-\!MeC_6H_4SO_2Cl}$ ; la substitution au soufre avec élimination de chlorure conduit à un ester sulfonique initialement protoné dans cette écriture. $\mathrm{Et_3N}$ capte le proton. Au total :

$$\mathrm{ROH+TsCl+Et_3N\longrightarrow ROTs+Et_3NH^+Cl^-}$$

**8 est $E(\mathrm{OTs,OAc,OAc})$**. L'intérêt est différé : lors du couplage, une attaque **au carbone** de $\mathrm{CH_2OTs}$ pourra expulser l'anion sulfonate, stabilisé par délocalisation. Elle aurait difficilement expulsé $\mathrm{OH^-}$ à partir de l'alcool.

> [!PIEGE]
> Tosyler un alcool ne rompt pas sa liaison C–O. L'attaque sur S aujourd'hui prépare la rupture C–O d'une autre étape.

### Q7
> [!INDICATION]
> Comparer **8** et **1** du côté des deux groupes acétyle. Pour libérer un alcool à partir d'un ester, dessiner l'intermédiaire tétraédrique sur le carbone d'acyle.

#### Solution

Le carbonate entretient un milieu modérément basique dans l'eau et le méthanol. Dans la voie d'hydrolyse, $\mathrm{HO^-}$ attaque $\mathrm{CH_3C(O)OR}$, donnant $\mathrm{CH_3C(OH)(O^-)(OR)}$. Le retour du doublet vers C=O expulse $\mathrm{RO^-}$. L'acide éthanoïque formé cède un proton : on obtient $\mathrm{ROH}$ et $\mathrm{CH_3CO_2^-}$. Dans le méthanol, une substitution analogue par $\mathrm{MeO^-}$ peut passer par l'acétate de méthyle.

Le même bilan de **déacétylation** a lieu deux fois. **1 est $E(\mathrm{OTs,OH,OH})$**. Les deux groupes alcool ainsi révélés sont ceux qu'il faudra prendre en compte dans la stœchiométrie de Q13.

### Q8
> [!INDICATION]
> Identifier le pôle nucléophile de C–Mg et le pôle électrophile de C=O. Dans le premier fragment, le site nucléophile est allylique : écrire les deux formes mésomères du modèle anionique.

#### Solution

Le métal s'insère dans la liaison du bromure allylique **9**. La liaison C–Mg étant polarisée vers C, on peut raisonner sur le fragment crotylique à l'aide du modèle :

$$\mathrm{Me-CH=CH-CH_2^-\ \longleftrightarrow\ Me-CH^--CH=CH_2}$$

Ce modèle explique comment la liaison au méthanal peut se faire du côté du CH portant Me, en laissant une double liaison terminale. Le doublet nucléophile attaque C de $\mathrm{H_2C=O}$ et les électrons de la liaison $\pi$ sont transférés vers O. On obtient $\mathrm{CH_2=CH-CH(Me)-CH_2OMgBr}$. L'hydrolyse protonne l'oxygène : **10 est $\mathrm{HOCH_2-CH(Me)-CH=CH_2}$**. Le carbone du méthanal est devenu le carbone de $\mathrm{CH_2OH}$, et non celui du méthyle ramifié.

### Q9
> [!INDICATION]
> Les deux protonations possibles d'un éther d'énol ne donnent pas des carbocations également stabilisés. Dans quel cas un doublet de O peut-il participer ?

#### Solution

Repérons dans le DHP la séquence $\mathrm{O-C_\alpha=C_\beta}$. La protonation par l'APTS sur $C_\beta$ crée le motif $\mathrm{O-C_\alpha^+}$, en résonance avec $\mathrm{O^+=C_\alpha}$. C'est un **oxocarbénium**. La protonation sur $C_\alpha$ laisserait la charge en $\beta$, sans cette stabilisation directe.

L'alcool **10** attaque $C_\alpha$ par son oxygène. L'oxonium obtenu perd un proton et redonne le catalyseur acide. Dans **11**, le carbone attaqué est lié à la fois à l'oxygène du cycle et à l'oxygène de l'alcool : le groupe protecteur est donc **un acétal THP**. Sa sensibilité ultérieure à l'eau acide est cohérente avec ce mécanisme.

### Q10
> [!INDICATION]
> Une hydratation ordinaire en milieu acide conviendrait-elle au carbone sur lequel on veut placer OH ? Penser à une addition dont on peut ensuite remplacer l'élément par OH.

#### Solution

Il faut amener OH sur le carbone terminal. On utilise successivement :

1. **12 : $\mathrm{BH_3\cdot THF}$**, hydroboration de l'alcène ;
2. **13 : $\mathrm{H_2O_2,NaOH}$ aqueux**, oxydation de l'organoborane.

Lors de l'addition concertée de B–H, B se lie préférentiellement au carbone le moins substitué. À l'oxydation, c'est l'emplacement de B qui devient celui de OH. On passe ainsi de $\mathrm{THPO-CH_2-CH(Me)-CH=CH_2}$ à **14, $\mathrm{THPO-CH_2-CH(Me)-CH_2-CH_2OH}$**. Les conditions ne nécessitent pas de soumettre l'acétal à une hydratation acide.

### Q11
> [!INDICATION]
> Choisir une activation de l'alcool compatible avec l'autre extrémité, protégée par THP. Sur l'alcool activé, envisager la concurrence entre substitution et élimination.

#### Solution

Une possibilité est **$\mathrm{CBr_4/PPh_3}$**, réaction d'Appel. L'alcool primaire est activé en dérivé oxyphosphonium et le bromure peut le substituer au carbone primaire. On obtient **$\mathrm{THPO-CH_2-CH(Me)-CH_2-CH_2Br}$**, avec notamment l'oxyde de triphénylphosphine et le bromoforme comme coproduits.

Sur le squelette organique, la perte du groupe partant accompagnée de l'arrachement d'un H sur le carbone voisin donnerait **l'alcène terminal 11**. La substitution est favorisée sur un carbone primaire. Avec un bromurant fortement acide, une autre réaction parasite à surveiller serait la **déprotection du THP** : on perdrait la différenciation des deux extrémités.

### Q12
> [!INDICATION]
> Écrire d'abord la formule obtenue en insérant Mg dans une seule liaison. Examiner ensuite ce que feraient au produit une goutte d'eau, l'air et le solvant.

#### Solution

L'insertion de Mg dans C–Br de **2** donne **16, $\mathrm{THPO-CH_2-CH(Me)-CH_2-CH_2MgBr}$**. Le fragment destiné à former la liaison C–C se termine maintenant par le carbone nucléophile de l'organomagnésien.

| Condition | Justification |
|---|---|
| Verrerie, réactifs et solvant secs | Une source de proton transforme $\mathrm{RMgBr}$ en RH. |
| Éther diéthylique | Solvant aprotique dont les doublets coordonnent Mg. |
| Atmosphère inerte | Ni oxydation par l'oxygène ni carboxylation par le dioxyde de carbone de l'air. |
| Addition contrôlée du bromure au Mg | La formation du magnésien peut démarrer après un délai et dégager rapidement de la chaleur. |

Le groupe THP a ici un rôle précis : sans lui, la fonction alcool serait incompatible avec la préparation du magnésien.

### Q13
> [!INDICATION]
> Avant de compter les équivalents nécessaires au couplage, compter les protons de **1** qui réagissent avec une base conjuguée d'un hydrocarbure.

#### Solution

Une réaction qui ne forme aucune liaison C–C est déjà très favorisée :

$$\mathrm{RMgBr+R'OH\longrightarrow RH+R'OMgBr}$$

L'écart d'acidité entre un alcool et un hydrocarbure explique que cette réaction consomme du magnésien. L'époxy-**diol** porte deux OH libres : **deux équivalents** de **16** peuvent donc être perdus de cette manière. Un **troisième** apporte le groupe carboné qui remplace OTs dans le couplage catalysé par le cuivre. Le rapport utilisé, environ $3{,}3$ équivalents de **16** pour un de **1**, est ainsi justifié.

On pourrait former les deux alcoolates en amont avec une base comme NaH, ou protéger les deux OH par des groupes compatibles, puis les libérer après couplage. Dans le second choix, on économise du fragment carboné au prix d'étapes de protection.

### Q14
> [!INDICATION]
> Comparer le pouvoir électrophile d'un époxyde neutre à celui de son oxonium. Pour comparer les acides, raisonner sur leurs bases conjuguées.

#### Solution

L'acide trifluoroéthanoïque donne transitoirement un proton à l'oxygène de l'époxyde. L'ouverture par attaque d'un OH de la même molécule devient plus facile : la rupture C–O libère un OH neutre sur l'autre carbone de l'époxyde au lieu de produire un alcoolate. La déprotonation de l'oxonium cyclique **régénère l'acide**, d'où une quantité catalytique.

Les valeurs du sujet sont **$-0{,}8$ pour $\mathrm{CF_3CO_2H}$ et $4{,}8$ pour $\mathrm{CH_3CO_2H}$**. Les trois F exercent un effet inductif attracteur qui stabilise la charge négative de $\mathrm{CF_3CO_2^-}$. L'acide correspondant est donc plus fort. Il ne s'agit pas d'une délocalisation mésomère de la charge du carboxylate jusque sur les F à travers le carbone saturé.

### Q15
> [!INDICATION]
> Partir du O du $\mathrm{CH_2OH}$ branché sur le carbone vinylique. Compter les atomes rencontrés si cet oxygène se lie à l'un ou l'autre des deux carbones de l'époxyde.

> [!INDICATION]
> Le composé numéroté **19** est celui que l'on sépare *après* le traitement à l'anhydride acétique.

#### Solution

Dans la notation de Q5, **17** est $E(R,\mathrm{OH},\mathrm{OH})$, avec $R$ apporté par le magnésien. Pour la fermeture désirée, le trajet est O, $\mathrm{CH_2}$, C vinylique branché, $\mathrm{CH_2}$, $\mathrm{CH_2}$, $b$, $a$, puis retour à O : sept chaînons. **Si le même O attaque $b$**, le trajet s'arrête un carbone plus tôt. On forme un cycle à six, et l'oxygène de l'ancien époxyde reste cette fois en $a$.

Après acétylation, le cycle de **19**, écrit en partant de son O et en reliant les deux bouts de la ligne, est :

$$\mathrm{O-CH\big(C(Me)(OAc)CH_2R\big)-CH_2-CH_2-C(=CH-CH_2OAc)-CH_2}$$

Cette écriture précise à la fois l'alcool devenu éther et les deux oxygènes devenus acétates. Une **chromatographie sur colonne** peut séparer **18** et **19** : il s'agit de régioisomères, non d'une paire d'énantiomères exigeant une discrimination chirale.

### Q16
> [!INDICATION]
> Examiner l'extrémité gauche de **21** : s'arrêter à l'alcool après déprotection laisserait-il le bon degré d'oxydation ?

#### Solution

Il faut convertir $\mathrm{THPO-CH_2-}$ en $\mathrm{HO_2C-}$. Le milieu d'une **oxydation de Jones** ($\mathrm{CrO_3}$, acide sulfurique aqueux, acétone) remplit les deux rôles. Il hydrolyse l'acétal THP ; l'alcool primaire libéré s'oxyde en aldéhyde puis, en présence d'eau et d'oxydant, en acide carboxylique. Une opération en milieu d'abord aqueux acide, puis addition du réactif oxydant dans le même récipient, réalise également cet enchaînement.

Il faut limiter le temps d'exposition en milieu acide pour ne pas hydrolyser inutilement les deux acétates. Un oxydant anhydre arrêtant l'oxydation à l'aldéhyde ne répondrait pas à la question.

### Q17
> [!INDICATION]
> Inventorier sur **21** les protons acides et les carbones d'acyle. Distinguer le moment de l'addition du nucléophile de celui où apparaît la cétone finale.

#### Solution

L'organolithien est à la fois base et nucléophile. Sur le $\mathrm{CO_2H}$ terminal, une première molécule de $\mathrm{R'Li}$ ne fait **que** former le carboxylate et $\mathrm{R'H}$. Une autre s'additionne au carboxylate : le carbone porte alors deux O liés au lithium et le groupe $\mathrm{R'}$. L'hydrolyse de cet intermédiaire donne la **cétone de la chaîne latérale**.

Il y a en outre **deux OAc**. Chacun peut subir une substitution d'acyle par $\mathrm{R'Li}$ qui expulse l'alcoolate du squelette ; la cétone détachée $\mathrm{MeCOR'}$ peut à son tour subir une addition. Les alcoolates du squelette deviennent les deux OH du produit lors de l'hydrolyse. L'excès est donc attendu même si **un seul groupe carboné** de l'organolithien se retrouve fixé dans le zoapatanol.

## Synthèse de J. Cossy (2005)

La construction est ici convergente. Il est utile de marquer, sur un fragment, le carbone qui porte I et, sur l'autre, celui qui porte B : ce sont ces deux carbones qui deviendront voisins.

### Q18
> [!INDICATION]
> Une bande vers $1730\ \mathrm{cm^{-1}}$ n'identifie pas à elle seule une fonction. Quel proton du spectre est nettement en dehors de la zone des H portés par un alcène ?

#### Solution

Le signal à **9,78 ppm pour 1 H** identifie un proton aldéhydique. Son triplet de faible constante est compatible avec le couplage à deux protons d'un $\mathrm{CH_2}$ adjacent. La bande intense à **$1730\ \mathrm{cm^{-1}}$** est alors attribuée à C=O de l'aldéhyde aliphatique ; on n'a pas besoin de supposer la présence d'un ester.

Une extrémité du diol est protégée, l'autre est oxydée : **24 est $\mathrm{TBSO-CH_2-CH_2-CH_2-CHO}$**. On peut employer le **PCC dans un solvant anhydre**, ou une oxydation de Swern. Un réactif conduisant directement à un acide en milieu aqueux ne préserverait pas le CHO nécessaire à l'oléfination.

### Q19
> [!INDICATION]
> Couper mentalement la nouvelle double liaison. L'un des carbones vient de l'aldéhyde ; quels substituants faut-il apporter avec l'autre carbone ?

#### Solution

Notons $\mathrm{U=TBSO-(CH_2)_3}$. La moitié $\mathrm{U-CH{=}}$ du produit vient de $\mathrm{U-CHO}$ ; la moitié complémentaire est $\mathrm{{=}C(I)Me}$. Un réactif de **Wittig** de constitution $\mathrm{Ph_3P=C(I)Me}$ fournit exactement cette seconde moitié :

$$\mathrm{U-CHO+Ph_3P=C(I)Me\longrightarrow U-CH=C(I)Me+Ph_3P{=}O}$$

L'oxygène du carbonyle est capté par le phosphore. L'iode reste **vinylique** et disponible pour la réaction catalysée par le palladium. Cette équation justifie la connectivité ; la sélection de la géométrie désirée de la double liaison est une question distincte.

### Q20
> [!INDICATION]
> Écrire ce que donnerait un seul équivalent de base. Le produit ainsi obtenu porte-t-il déjà le carbone nucléophile dont on a besoin en Q21 ?

#### Solution

Avec $\mathrm{27=R^1-CH_2-CO_2H}$, la première réaction acide-base donne $\mathrm{R^1-CH_2-CO_2Li}$ et la diisopropylamine. Elle ne crée pas de liaison C–C. Le second équivalent de LDA, base forte peu nucléophile, permet la déprotonation du carbone en $\alpha$ du carboxylate. **28** est le dianion dont deux écritures limites sont :

$$\mathrm{R^1-CH^--CO_2^-\ \longleftrightarrow\ R^1-CH=C(O^-)O^-}$$

Il faut compter **deux contre-ions $\mathrm{Li^+}$**. La première forme rend visible le site d'alkylation carbonée ; la seconde montre la stabilisation de la charge. $\mathrm{R^1}$ désigne la partie inchangée de **27**, dont le dessin topologique n'a pas été extrait.

### Q21
> [!INDICATION]
> Remonter de l'acide **30** à un nucléophile en $\alpha$ et un électrophile primaire. Le fragment porté par l'halogénure est celui qui n'était pas déjà présent dans **27**.

#### Solution

Le dianion de Q20 attaque un halogénure d'alkyle $\mathrm{R^2X}$ par son carbone $\alpha$ ; X part et l'hydrolyse restitue $\mathrm{R^1-CH(R^2)-CO_2H}$. Pour le fragment attendu, **30 est l'acide 2-méthylpent-4-énoïque**. Les deux groupes à réunir sur le carbone $\alpha$ sont donc **Me et $\mathrm{CH_2CH=CH_2}$**.

| Groupe déjà dans **27** | Groupe à faire entrer | Exemple de **29** |
|---|---|---|
| Allyle (acide pent-4-énoïque) | Méthyle | Iodométhane $\mathrm{CH_3I}$ |
| Méthyle (acide propanoïque) | Allyle | Bromure d'allyle $\mathrm{BrCH_2CH=CH_2}$ |

Les deux lignes donnent **le même 30**, mais il ne faut pas les intervertir pour un acide **27** donné. Sans les liaisons du premier dessin du schéma 6, le critère de choix est plus précis qu'une sélection arbitraire d'une des deux lignes.

### Q22
> [!INDICATION]
> Suivre le carbone carboxylique, pas l'oxygène du OH acide. Combien de carbones doit-il rester après réduction ?

#### Solution

Le réducteur $\mathrm{LiAlH_4}$ amène le carbone carboxylique au degré d'oxydation d'un **alcool primaire**. L'hydrolyse finale fournit le OH à partir d'un dérivé oxygéné de l'aluminium. La double liaison isolée, qui n'est pas un carbonyle électrophile, est conservée :

$$\mathrm{HO_2C-CH(Me)-CH_2-CH=CH_2\longrightarrow HOCH_2-CH(Me)-CH_2-CH=CH_2}$$

Le membre de droite est **31**. Il n'y a ni décarboxylation ni raccourcissement de la chaîne.

### Q23
> [!INDICATION]
> Dans le document 2, regarder ce qui change sur l'oxygène de l'alcool. Éviter de confondre les abréviations des deux groupes silylés du sujet.

#### Solution

L'oxygène nucléophile de **31** se lie au silicium électrophile de $\mathrm{ClSi(tBu)Ph_2}$ ; départ de chlorure et capture du proton par la triéthylamine donnent l'éther silylé. **32** est donc :

$$\mathrm{TBDPSO-CH_2-CH(Me)-CH_2-CH=CH_2}$$

Le groupe **TBDPS** contient deux phényles sur Si. Le **TBS** du premier fragment porte deux méthyles à leur place. Conserver ces deux étiquettes distinctes permet de suivre quel alcool sera libéré pour former la lactone.

### Q24
> [!INDICATION]
> Comparer avec Q10 : à quel moment s'arrêtait l'hydroboration *avant* l'ajout de peroxyde ? C'est cet intermédiaire, et non un alcool, que requiert le couplage.

#### Solution

La liaison B–H du 9-BBN s'additionne à l'alcène terminal de **32**, H sur le carbone interne et le bore encombré sur le carbone terminal. La séquence $\mathrm{-CH_2-CH=CH_2}$ devient donc $\mathrm{-CH_2-CH_2-CH_2-BBN}$. **33 est $\mathrm{TBDPSO-CH_2-CH(Me)-(CH_2)_3-BBN}$**.

On n'effectue pas d'oxydation par $\mathrm{H_2O_2}$. C'est la fonction **organoborane** qui permet le transfert ultérieur du groupe alkyle vers le palladium.

### Q25
> [!INDICATION]
> Distinguer les ligands qui se détacheraient formellement comme espèces neutres de ceux qui se détacheraient comme anions. Tous les complexes dessinés sont globalement neutres.

#### Solution

Dans **A**, les deux phosphines sont neutres : **Pd(0)**. Dans **B**, en plus des phosphines, on compte un iodure $(-1)$ et un ligand carboné vinylique $(-1)$ : **Pd(II)**. Dans **C**, le vinyle reste lié, et l'iodure est remplacé par un alkyle également compté $-1$ : **Pd(II)**.

> [!METHODE]
> Une transmétallation échange des groupes liés au métal. Remplacer un ligand anionique par un autre explique directement pourquoi le nombre d'oxydation ne change pas en passant de B à C.

### Q26
> [!INDICATION]
> À quelles étapes le nombre d'oxydation du palladium varie-t-il de deux unités ? Regarder en même temps le nombre de liaisons entre substrat et métal.

#### Solution

Lors de l'**étape 1**, Pd s'insère formellement dans C–I : deux liaisons au métal apparaissent et le métal passe de 0 à II. C'est une **addition oxydante**. Après la transmétallation, deux groupes carbonés sont portés par Pd(II). Lors de l'**étape 3**, ils se lient l'un à l'autre en quittant le palladium, qui retourne au degré 0 : c'est une **élimination réductrice**. La nouvelle liaison C–C relie précisément l'ancien carbone porteur de I à l'ancien carbone porteur de B.

### Q27
> [!INDICATION]
> Le qualificatif « syn » contraint le mode de formation des deux liaisons C–O. Chercher un intermédiaire cyclique contenant les deux carbones initialement vinyliques.

#### Solution

On peut traiter **34** par **$\mathrm{OsO_4}$ catalytique avec NMO comme cooxydant**, puis effectuer le traitement aqueux libérant le diol. L'addition sur une **même face** forme un ester osmiate cyclique. La libération des deux OH ne renverse pas les configurations des carbones : **36 est le diol syn**. Le cooxydant permet de régénérer le réactif à l'osmium.

Il faut partir ici du produit de couplage **34**, comme l'indique la flèche du schéma 9, et non de l'organoborane **33**. Une époxydation suivie d'une ouverture par attaque arrière ne serait pas équivalente pour la stéréochimie.

### Q28
> [!INDICATION]
> Comparer les deux OH du point de vue de l'acidité et de l'accessibilité de leur oxygène. Ne pas confondre le site déprotoné avec le carbone sur lequel part Br.

#### Solution

L'alcool de **C3′ est secondaire**, celui de C2′ est tertiaire. Les valeurs indicatives du sujet ($pK_A$ de 16,5 contre 17) vont dans le sens d'une déprotonation préférentielle du secondaire ; son oxygène est aussi moins encombré pour la réaction de benzylation. Avec NaH, la formation d'alcoolate s'accompagne d'un dégagement de $\mathrm{H_2}$. L'alcoolate substitue alors Br sur $\mathrm{PhCH_2Br}$.

On fixe ainsi préférentiellement **Bn sur O en C3′**, laissant disponible le OH tertiaire nécessaire à la cyclisation ultérieure. L'emploi d'un équivalent limite la double protection ; il **ne suffirait pas**, à lui seul, à expliquer lequel des deux OH réagit. La petite différence de $pK_A$ n'est pas non plus une preuve de sélectivité totale.

### Q29
> [!INDICATION]
> En C6′, compter les liaisons à des oxygènes. Pour revenir au carbonyle, déterminer laquelle de ces liaisons ouvre le cycle sans couper le squelette carboné.

#### Solution

C6′ porte un OH et un OR, ce dernier étant l'oxygène du cycle. Il conserve aussi un H : c'est **un hémiacétal cyclique dérivé d'un aldéhyde**, ou lactol. L'ouverture est l'inverse de l'addition intramoléculaire d'un alcool sur un aldéhyde. La liaison C6′–O du cycle s'ouvre ; le OH de C6′ fournit l'oxygène du carbonyle, tandis que l'ancien oxygène cyclique redevient OH sur C2′.

En notant $\mathrm{V=TBDPSO-CH_2-CH(Me)-(CH_2)_3-}$, on obtient la forme ouverte minoritaire :

$$\boxed{\mathrm{V-C(Me)(OH)-CH(OBn)-CH_2-CH_2-CHO}}$$

Le groupe OBn de C3′ et l'éther silylé n'interviennent pas dans cet équilibre.

### Q30
> [!INDICATION]
> Écrire le fragment carbonyle ouvert et l'alcène terminal **40** l'un sous l'autre. En déduire quel fragment doit être porté par le phosphore.

#### Solution

La transformation est $\mathrm{R-CHO\to R-CH=CH_2}$ : **39 est le méthylènetriphénylphosphorane $\mathrm{Ph_3P=CH_2}$**. La consommation de la forme ouverte déplace l'équilibre du lactol vers cette forme et permet la conversion du substrat, même si l'aldéhyde est minoritaire avant réaction.

Préparation en deux étapes :

1. la triphénylphosphine attaque le bromométhane par $\mathrm{S_N2}$, donnant le **bromure de méthyltriphénylphosphonium** ;
2. une base forte comme $\mathrm{nBuLi}$ enlève un proton du méthyle lié à P. L'ylure peut s'écrire $\mathrm{Ph_3P^+-CH_2^-}$ ou $\mathrm{Ph_3P=CH_2}$.

Le bilan d'oléfination libère $\mathrm{Ph_3P=O}$, comme en Q19, mais l'ylure est ici non substitué.

### Q31
> [!INDICATION]
> Dans **41**, l'une des doubles liaisons appartient à un éther vinylique. Une réaction entre les deux doubles liaisons de la même molécule peut expulser un petit alcène.

#### Solution

Un **carbène de ruthénium de type Grubbs**, par exemple le catalyseur de deuxième génération, catalyse une **métathèse cyclisante** (métathèse de fermeture de cycle). Les deux extrémités vinyliques se redistribuent : une double liaison reste dans le cycle à sept chaînons de **43**, l'autre molécule formée est **l'éthène**. La fermeture ne nécessite pas de substituer un groupe partant ; elle diffère ainsi de l'ouverture intramoléculaire d'époxyde dans la première synthèse.

## Le zinc : de l'ion en solution au matériau — I. Chimie du zinc en milieu aqueux

La notation $x=a(\mathrm{OH^-})$ permet de traiter la spéciation, la précipitation et le potentiel avec les mêmes expressions. On prendra $h=\mathrm{pH}$, $c^0=1\ \mathrm{mol\,L^{-1}}$, et des logarithmes décimaux sauf mention contraire.

### I.1. Espèces en solution aqueuse

### Q32
> [!INDICATION]
> Partir de la réaction qui forme le complexe à partir de l'ion libre, non du complexe qui le précède. Introduire les activités avant les concentrations.

#### Solution

Pour $Z_n=[\mathrm{Zn(OH)}_n]^{2-n}$, la réaction est $Z_0+n\,\mathrm{OH^-}\rightleftharpoons Z_n$, avec $Z_0=\mathrm{Zn^{2+}}$. D'où la **constante globale** :

$$\beta_n=\frac{a(Z_n)}{a(Z_0)x^n}$$

L'activité d'un soluté est $\gamma_i[i]/c^0$. En solution assez diluée, on prend $\gamma_i\simeq1$, ce qui donne :

$$\boxed{\beta_n\simeq\frac{[Z_n](c^0)^n}{[\mathrm{Zn^{2+}}][\mathrm{OH^-}]^n}}$$

Le facteur $c^0$ distingue la constante thermodynamique, sans dimension, d'un simple rapport de concentrations dimensionnées.

### Q33
> [!INDICATION]
> À pH croissant, examiner le rapport de deux concentrations consécutives. Pour la petite courbe qui ne devient pas majoritaire, utiliser aussi la hauteur et non seulement la position du maximum.

#### Solution

Les concentrations sont proportionnelles à $1,\beta_1x,\beta_2x^2,\beta_3x^3,\beta_4x^4$. Lorsque $x$ augmente, les termes de haut degré l'emportent progressivement. On identifie **(a) $\mathrm{Zn^{2+}}$** du côté acide, **(b) $\mathrm{ZnOH^+}$**, **(c) $\mathrm{Zn(OH)_2(aq)}$**, **(d) $\mathrm{Zn(OH)_3^-}$**, enfin **(e) $\mathrm{Zn(OH)_4^{2-}}$** du côté très basique.

On peut vérifier le cas de (c) sans le tracé : $Z_2$ l'emporte sur $Z_1$ pour $h>10{,}1$, mais $Z_3$ l'emporte déjà sur $Z_2$ pour $h>9{,}8$. Il n'y a donc pas d'intervalle où $Z_2$ domine simultanément ses deux voisins. Sa fraction peut avoir un maximum sans s'approcher de un.

> [!PIEGE]
> $\mathrm{Zn(OH)_2(aq)}$ et $\mathrm{Zn(OH)_2(s)}$ ont la même formule brute. Seul le premier figure dans une distribution des espèces **dissoutes**.

### Q34
> [!INDICATION]
> Le produit de solubilité fixe l'ion zinc libre. La question porte sur le zinc total : insérer l'expression de l'ion libre dans un bilan de matière.

#### Solution

En présence du solide, $K_s=a(\mathrm{Zn^{2+}})x^2$. D'autre part, dans le modèle dilué, chaque complexe contribue à raison d'un atome de Zn par entité :

$$\frac{[\mathrm{Zn}]_T}{c^0}=a(\mathrm{Zn^{2+}})\sum_{n=0}^4\beta_nx^n$$

On a posé $\beta_0=1$. En éliminant l'ion libre, on trouve :

$$\boxed{\frac{[\mathrm{Zn}]_T}{c^0}=K_s\left(\frac1{x^2}+\frac{\beta_1}{x}+\beta_2+\beta_3x+\beta_4x^2\right)}$$

Enfin, $K_e=a(\mathrm{H^+})x$ donne $x=K_e10^h$. Cette substitution fait de la formule une expression en fonction du pH seul, pour des constantes et une température fixées.

### Q35
> [!INDICATION]
> Examiner séparément les limites « peu d'hydroxyde » et « beaucoup d'hydroxyde ». Dans les deux cas, demander sous quelle forme peut repartir le zinc du solide.

#### Solution

Côté acide, la protonation des ions hydroxyde déplace la dissolution $\mathrm{Zn(OH)_2(s)\rightleftharpoons Zn^{2+}+2OH^-}$ vers la droite. Le terme $K_s/x^2$ est grand. Côté très basique, l'ion zinc est piégé dans des hydroxocomplexes solubles : par exemple $\mathrm{Zn(OH)_2(s)+2OH^-\rightleftharpoons Zn(OH)_4^{2-}}$. C'est maintenant le terme $K_s\beta_4x^2$ qui croît.

La concentration totale à saturation est donc élevée des deux côtés et passe par un **minimum aux pH intermédiaires**. Il s'agit de la double possibilité de dissolution d'un **hydroxyde amphotère**, non d'un changement de degré d'oxydation du zinc.

### Q36
> [!INDICATION]
> Les espèces extrêmes dominent loin du minimum. Chercher plutôt, de chaque côté du minimum, les espèces qui portent respectivement un OH de moins et un OH de plus que le solide.

> [!INDICATION]
> Dans l'expression de la solubilité, quel terme peut être important pour sa valeur mais ne joue aucun rôle dans sa dérivée ?

#### Solution

Autour de $h=10$, les termes variables principaux sont $K_s\beta_1/x$ et $K_s\beta_3x$. Pour $y=\log_{10}([\mathrm{Zn}]_T/c^0)$, les approximations de branche correspondantes sont :

$$y_-=\log_{10}K_s+\log_{10}\beta_1-(h-14)=3{,}7-h$$

$$y_+=\log_{10}K_s+\log_{10}\beta_3+(h-14)=h-16{,}2$$

Les pentes opposées viennent du degré $-1$ et du degré $+1$ en $x$. Au voisinage immédiat du minimum, la courbe n'est pas égale à l'une de ces droites : il faudrait sommer les contributions. Mais le terme $K_s\beta_2$ est **constant**. Une fois les petits termes extrêmes négligés, annuler la dérivée revient exactement à égaler les deux termes variables :

$$x_{\min}^2\simeq\frac{\beta_1}{\beta_3}$$

Ainsi $\log_{10} x_{\min}\simeq(6{,}2-14{,}3)/2=-4{,}05$, d'où **$h_{\min}\simeq9{,}95$**. L'abscisse est bien celle de l'intersection des deux asymptotes locales ; **son ordonnée**, en revanche, ne donne pas la solubilité minimale exacte.

### I.2. Diagramme potentiel-pH du zinc

### Q37
> [!INDICATION]
> À pH fixé, descendre dans le diagramme signifie diminuer le potentiel. Quelle forme a reçu les électrons du couple du zinc ?

#### Solution

Toutes les formes hydroxylées contiennent Zn(II), car $\mathrm{OH^-}$ est un ligand de charge $-1$. La seule forme plus réduite considérée est Zn de degré zéro. Aux potentiels bas du **domaine D**, le zinc est donc **métallique, $\mathrm{Zn(s)}$**. Aucune distinction de pH ne change l'identité de cette phase dans D.

### Q38
> [!INDICATION]
> Sur un graphe de solubilité, une précipitation commence lorsque la concentration effectivement introduite atteint celle de saturation. Quelle horizontale faut-il tracer ici ?

#### Solution

Avec une concentration imposée de $10^{-2}\ \mathrm{mol\,L^{-1}}$, il faut tracer **$y=-2$** sur la courbe de Q34. Entre les deux intersections, la solution ne peut pas garder tout le zinc dissous : **B est le domaine de $\mathrm{Zn(OH)_2(s)}$**. À gauche, la phase dissoute est dominée par **$\mathrm{Zn^{2+}}$ (A)** ; à droite, par **$\mathrm{Zn(OH)_4^{2-}}$ (C)**.

À gauche, $10^{-2}\simeq10^{-16{,}5}/x^2$, donc $\log_{10}x\simeq-7{,}25$ et **$h_{AB}\simeq6{,}75$**. À droite, $K_s\beta_4=10^{-1}$, d'où $10^{-2}\simeq10^{-1}x^2$ et **$h_{BC}\simeq13{,}5$**. Avec les complexes minoritaires, on obtiendrait environ 6,77 et 13,46 : retenir **6,8 et 13,5** à la précision d'un graphique.

### Q39
> [!INDICATION]
> Il n'est pas nécessaire de mémoriser trois potentiels standard. Conserver la formule de Nernst du couple $\mathrm{Zn^{2+}/Zn}$ et changer l'expression de l'activité libre.

#### Solution

La demi-équation $\mathrm{Zn^{2+}+2e^-\rightleftharpoons Zn}$ donne à $25\,^\circ\mathrm C$ :

$$E=-0{,}76+0{,}030\log_{10}a(\mathrm{Zn^{2+}})$$

- **A–D.** Le zinc dissous étant assimilé à l'ion libre, son activité vaut $10^{-2}$. On trouve **$E=-0{,}82\ \mathrm V$**.
- **B–D.** En présence de l'hydroxyde solide, $a(\mathrm{Zn^{2+}})=K_s/x^2$. Son logarithme vaut $11{,}5-2h$. On obtient **$E=(-0{,}415-0{,}060h)\ \mathrm V$**.
- **C–D.** L'activité du tétrahydroxozincate est assimilée à $10^{-2}$. L'activité libre est donc $10^{-2}/(\beta_4x^4)$, de logarithme $38{,}5-4h$. D'où **$E=(0{,}395-0{,}120h)\ \mathrm V$**.

> [!METHODE]
> Contrôle sans calculatrice : à $h=6{,}75$, les deux premières expressions doivent coïncider ; à $h=13{,}5$, ce sont les deux dernières. Une pente positive signalerait ici une erreur sur $x=10^{h-14}$ ou sur le quotient de Nernst.

### Q40
> [!INDICATION]
> Quelles espèces gazeuses obtient-on en oxydant ou en réduisant l'eau ? Écrire les demi-équations dans le même sens, celui de la réduction.

#### Solution

À la **limite supérieure $\mathrm d_1$**, le couple est $\mathrm{O_2/H_2O}$ :

$$\mathrm{O_2+4H^++4e^-\rightleftharpoons2H_2O}$$

À la **limite inférieure $\mathrm d_2$**, c'est le couple $\mathrm{H^+/H_2}$ :

$$\mathrm{2H^++2e^-\rightleftharpoons H_2}$$

Aux pressions standard, les potentiels sont respectivement **$1{,}23-0{,}060h$** et **$-0{,}060h$**, en volts par rapport à l'ESH. Les droites sont parallèles car le rapport « nombre de protons / nombre d'électrons » est le même. Entre elles se trouve le domaine thermodynamique de stabilité de l'eau.

### I.3. Électrodépôt de ZnO

### Q41
> [!INDICATION]
> Imposer deux conditions distinctes : l'une sur la phase de Zn souhaitée, l'autre sur le sens de réaction du dioxygène à l'électrode.

#### Solution

L'hydroxyde solide se forme dans **B**. Pour la concentration utilisée dans le diagramme, cela impose un **pH interfacial** entre environ 6,8 et 13,5 et un potentiel supérieur à celui de B–D ; en dessous, on favoriserait le dépôt du métal. Il faut en même temps pouvoir réduire $\mathrm{O_2}$, donc polariser l'électrode **sous $\mathrm d_1$**. Un choix dans B et entre $\mathrm d_2$ et $\mathrm d_1$ permet cette réduction sans rendre favorable celle des protons en $\mathrm{H_2}$ aux conditions du diagramme.

Le bain dans son ensemble peut rester plus acide : le document décrit justement un procédé qui déplace **localement** le pH lors du passage du courant.

### Q42
> [!INDICATION]
> Comparer le lieu où apparaît l'agent précipitant et le lieu où l'on souhaite recueillir la matière solide.

#### Solution

La réaction cathodique produit $\mathrm{OH^-}$ à la surface conductrice. Le produit des activités $a(\mathrm{Zn^{2+}})a(\mathrm{OH^-})^2$ peut y dépasser $K_s$ alors que le reste du bain demeure non saturé. Le précurseur hydroxyde apparaît donc **sur le substrat**, où sa déshydratation donne le film.

Un ajout de base dans la solution favoriserait la précipitation dans tout le volume : obtenir une poudre en suspension ne revient pas à recouvrir uniformément une électrode. La commande électrique permet aussi d'arrêter la production locale de base et, par la charge, d'estimer la quantité de film formée.

### Q43
> [!INDICATION]
> La même quantité d'électricité peut produire autant de moles d'oxyde que d'hydroxyde. Ce qui diffère entre les deux hypothèses est la masse d'une mole du film.

#### Solution

La réduction produit deux hydroxydes pour deux électrons ; ces deux hydroxydes précipitent un Zn. La déshydratation ne consomme pas d'électron. Si toute la charge sert au dépôt, la pente de $m/S$ en fonction de $|Q|/S$ doit donc être **$M/(2F)$**. Les masses molaires candidates sont $81{,}41$ et environ $99{,}4\ \mathrm{g\,mol^{-1}}$.

- **ZnO :** $0{,}422\ \mathrm{mg\,C^{-1}}$.
- **$\mathrm{Zn(OH)_2}$ :** $0{,}515\ \mathrm{mg\,C^{-1}}$.

Par exemple, à $600\ \mathrm{mC\,cm^{-2}}$, on attendrait respectivement **0,253 et $0{,}309\ \mathrm{mg\,cm^{-2}}$**. Ce sont deux **prédictions**, pas deux lectures. Sur la figure 4, on mesurerait de préférence une pente entre points éloignés : l'accord avec le premier coefficient plutôt qu'avec le second appuie l'identification **ZnO**. Le tracé lui-même manque dans le texte fourni.

> [!PIEGE]
> La légende « masse de ZnO » n'est pas la démonstration demandée. Il faut comparer des pentes ; l'interprétation suppose aussi que des réactions parasites ne consomment pas une part importante du courant.

### Q44
> [!INDICATION]
> Passer de la charge par unité d'aire à la masse par unité d'aire. Pour un film homogène, quelle est la masse d'un pavé de base $S$ et de hauteur $e$ ?

#### Solution

La charge est **$0{,}600\ \mathrm{C\,cm^{-2}}$**, et non 600 dans les unités du faraday. Avec le coefficient de ZnO, cela représente environ $0{,}253\ \mathrm{mg\,cm^{-2}}$. Pour un film dense de masse volumique $\rho$, $m/S=\rho e$, d'où :

$$e=\frac{81{,}41\times0{,}600}{2\times96500\times5{,}6}\ \mathrm{cm}$$

On trouve **$e\simeq4{,}5\times10^{-5}\ \mathrm{cm}=0{,}45\ \mathrm{\mu m}$**, soit environ 450 nm. C'est une estimation faradique, remplaçant ici la lecture de masse surfacique ; un film poreux de même masse aurait une épaisseur géométrique plus grande.

### Q45
> [!INDICATION]
> Additionner les trois réactions en éliminant l'eau, les hydroxydes et l'hydroxyde solide. Utiliser ensuite une quantité infinitésimale de charge.

#### Solution

Les ions $\mathrm{OH^-}$ produits par réduction sont consommés par précipitation, et la déshydratation rend l'eau consommée à la première étape. Le bilan est :

$$\mathrm{Zn^{2+}+\tfrac12 O_2+2e^-\longrightarrow ZnO(s)}$$

Il faut donc $2F$ coulombs par mole de ZnO. Pendant $\mathrm dt$, la charge cathodique en valeur absolue est $|j|S\,\mathrm dt$. La vitesse massique surfacique est :

$$\boxed{v_m=\frac1S\frac{\mathrm dm}{\mathrm dt}=\frac{M_{\mathrm{ZnO}}|j|}{2F}}$$

Avec $M$ en $\mathrm{g\,mol^{-1}}$ et $j$ en $\mathrm{A\,cm^{-2}}$, on obtient $\mathrm{g\,cm^{-2}\,s^{-1}}$. S'il existait un courant parasite, il faudrait employer le **courant partiel de dépôt** dans cette expression.

### Q46
> [!INDICATION]
> La figure 5b donne une quantité accumulée ; la figure 5a est liée à sa dérivée. Chercher des signatures équivalentes dans les deux panneaux, sans inclure le régime initial.

#### Solution

Une droite de masse surfacique en fonction du temps pour $t>500\ \mathrm s$ signifie que **la pente $v_m$ est constante**. La même information doit se lire sur le plateau du module de la densité de courant, d'après Q45. Ce comportement correspond à un **régime stationnaire, d'ordre global apparent zéro** dans l'expérience. Le texte sans tracé permet d'énoncer ce diagnostic, pas de mesurer les pentes ni de vérifier leur constance. Il ne faut pas en déduire que l'ordre partiel en oxygène est zéro : sa concentration a été fixée, non modifiée.

À chaque température, on relève un $v_m$ stationnaire. Pour une loi d'Arrhenius dans les mêmes conditions de composition :

$$\ln v_m=\text{constante}-\frac{E_{a,\mathrm{app}}}{RT}$$

La pente en fonction de $1/T$ (température en kelvins) donne **l'énergie d'activation apparente**. Employer $|j|$ au lieu de $v_m$ change l'ordonnée à l'origine, pas la pente.

## II. Le complexe hydroxo du zinc

L'étude porte d'abord sur les orbitales de $\mathrm{OH^-}$ isolé. Les électrons internes de O ne font pas partie du diagramme demandé. On passe ensuite au centre métallique du complexe.

### Q47
> [!INDICATION]
> Répondre à deux questions successives : le recouvrement est-il permis par symétrie ? Les deux orbitales ont-elles des énergies assez voisines pour interagir fortement ?

#### Solution

La $1s$ sphérique de H est de symétrie $\sigma$ autour de l'axe O–H, choisi comme axe $z$. Les orbitales **$2s$ et $2p_z$ de O** ont la bonne symétrie. Pour $2p_x$ ou $2p_y$, les contributions des deux lobes au recouvrement avec $1s$ s'annulent ; elles ne participent donc pas à la liaison $\sigma$.

La différence d'énergie avec $1s(\mathrm H)$ n'est que de **2,2 eV pour $2p_z(\mathrm O)$**, mais atteint **18,7 eV pour $2s(\mathrm O)$**. Le modèle à deux OA qui décrit le mieux la liaison proprement dite combine **$1s(\mathrm H)$ et $2p_z(\mathrm O)$**. Il ne faut pas justifier l'exclusion approximative de $2s$ par un argument de symétrie faux.

### Q48
> [!INDICATION]
> Commencer par placer les trois énergies atomiques fournies. Une combinaison liante s'abaisse en énergie, une antiliante s'élève, une orbitale sans partenaire reste au même niveau.

#### Solution

Voici un diagramme qualitatif de la partie valence ; les écarts verticaux ne sont pas à l'échelle.

```text
Énergie croissante vers le haut
O                            OH−                            H

                             sigma* (antiliante)
                                                            1s  −13,6 eV
2p  −15,8 eV                 pi_x et pi_y (non liantes)
                             sigma (liante O–H)


2s  −32,3 eV                 sigma_s (quasi non liante)
```

L'OM liante est plus basse que $2p_z(\mathrm O)$, mais pas plus basse que le niveau profond à caractère $2s$. L'antiliante est plus haute que $1s(\mathrm H)$. On a **un niveau profond, un niveau liant, deux niveaux $\pi$ dégénérés et un niveau antiliant**. Les données ne fixent pas des valeurs numériques pour les énergies des OM liantes et antiliantes.

### Q49
> [!INDICATION]
> Pour une liaison hétéroatomique décrite par deux OA, l'OM liante ressemble davantage à l'OA initialement la plus basse. Appliquer le raisonnement inverse pour l'antiliante.

#### Solution

| OM | Contribution principale | Interprétation |
|---|---|---|
| $\sigma_s$ | $2s(\mathrm O)$ presque pure | Énergie trop éloignée de $1s(\mathrm H)$ pour un fort mélange. |
| $\sigma$ | $2p_z(\mathrm O)$ et $1s(\mathrm H)$, poids supérieur sur O | Recouvrement constructif entre noyaux ; O porte l'OA la plus basse des deux. |
| $\pi_x$ | $2p_x(\mathrm O)$ | Pas de partenaire de symétrie convenable sur H. |
| $\pi_y$ | $2p_y(\mathrm O)$ | Même argument, même énergie. |
| $\sigma^\ast$ | $1s(\mathrm H)$ et $2p_z(\mathrm O)$, poids supérieur sur H | Recouvrement en opposition entre noyaux ; niveau corrélé surtout à l'OA la plus haute. |

Les trois OA de symétrie $\sigma$ peuvent en toute rigueur se mélanger ; les compositions indiquées sont les **caractères dominants**. Aucun coefficient numérique de combinaison n'est accessible avec les seules énergies atomiques.

### Q50
> [!INDICATION]
> Compter les électrons de valence des atomes neutres, corriger pour la charge, puis remplir les niveaux de Q48 en partant du bas.

#### Solution

O apporte six électrons de valence, H un, la charge négative un autre. Pour ces huit électrons, les occupations, dans l'ordre du diagramme, sont :

$$\boxed{(\sigma_s)^2(\sigma)^2(\pi_x)^2(\pi_y)^2(\sigma^\ast)^0}$$

La paire liante est occupée, la paire antiliante ne l'est pas : l'indice de liaison est $(2-0)/2=1$. Les trois paires restantes sont essentiellement non liantes sur O, en accord avec la formule de Lewis de l'ion hydroxo. Les deux électrons internes $1s$ de O n'ont été ni perdus ni comptés dans ces huit électrons.

### Q51
> [!INDICATION]
> Repérer le numéro atomique et le gaz noble précédent. À l'ionisation d'un métal de la première série de transition, ne pas simplement inverser mécaniquement l'ordre de remplissage.

#### Solution

Le zinc a $Z=30$. Après les 18 électrons du cœur [Ar], on remplit $4s$ à deux électrons et $3d$ à dix électrons : **$\mathrm{Zn}:[Ar]\,3d^{10}4s^2$**. Les électrons $4s$ externes sont ceux qui sont retirés pour former le cation. Il reste 28 électrons et une sous-couche $3d$ complète : **$\mathrm{Zn^{2+}}:[Ar]\,3d^{10}$**. La configuration $3d^84s^2$ résulterait d'un retrait dans la mauvaise sous-couche.

### Q52
> [!INDICATION]
> Compter les directions de liaison autour de Zn, et non les doublets libres autour de chaque oxygène. La sous-couche $d$ du métal est fermée.

#### Solution

Chaque ligand $\mathrm{OH^-}$ apporte une liaison de coordination par son oxygène. Autour de $\mathrm{Zn^{2+}}$, il y a donc quatre directions Zn–O, sans doublet non liant central à traiter comme un domaine stéréochimiquement actif. Le décompte VSEPR simple est **$\mathrm{AX_4}$** : ces directions s'écartent en formant un **tétraèdre**, d'angle idéal $109{,}5^\circ$.

Le raisonnement est ici un modèle pour Zn(II) à couche $d^{10}$. On ne peut pas en faire une règle universelle donnant la géométrie de tout complexe métallique à quatre ligands.

## III. L'oxyde de zinc : un matériau technologique

On compare d'abord des volumes **par formule ZnO**. À l'interface ZnO/Si, on distinguera ensuite une réaction chimiquement possible, une phase d'équilibre et une phase effectivement détectée après un temps fini.

### III.1. Les variétés cristallines de ZnO

### Q53
> [!INDICATION]
> Pour reconnaître le réseau de Bravais, suivre d'abord les positions d'ions d'une seule espèce. Les deux couleurs d'un cristal ionique ne sont pas interchangeables par une translation du réseau.

#### Solution

Dans la structure **A**, un sous-réseau est **cubique à faces centrées** ; les ions de signe opposé occupent les sites octaédriques de ce sous-réseau. On peut aussi décrire les deux sous-réseaux cfc comme décalés d'une demi-arête. Le **type structural est NaCl**, bien qu'il s'agisse ici d'un composé II–II et non I–I. Le réseau de Bravais reste **cfc avec un motif ZnO**, non un réseau cubique simple d'ions tous identiques.

### Q54
> [!INDICATION]
> Sur une arête du cube de type NaCl, quel ion se trouve entre deux ions de sommet ? Traduire le contact de deux ions de signes opposés.

#### Solution

Le long d'une arête, on passe d'un ion au sommet à un ion de l'autre signe au milieu, puis à un ion du premier signe au sommet suivant. La distance de plus proches voisins est donc $a/2$. Avec le modèle de sphères en contact :

$$a=2(r_{\mathrm{Zn^{2+}}}+r_{\mathrm{O^{2-}}})$$

L'application numérique donne **$a=2(0{,}074+0{,}140)=0{,}428\ \mathrm{nm}$**. Les trois paramètres de longueur sont égaux et les trois angles droits. Il n'a pas été nécessaire d'extraire une racine cubique du volume.

### Q55
> [!INDICATION]
> Placer mentalement Zn au centre et chercher un O dans chacune des directions positives et négatives des trois axes. Refaire l'opération en échangeant les espèces.

#### Solution

On trouve **six O autour de Zn**, à la même distance $a/2$. Les six sommets correspondants constituent un **octaèdre**. La structure se décrivant par deux sous-réseaux de même géométrie, il y a aussi **six Zn en octaèdre autour de O**. La coordinence est **6:6** ; le polyèdre demandé est celui des *premiers voisins*, pas le cube servant de maille.

### Q56
> [!INDICATION]
> Le nombre de motifs doit correspondre au volume de la maille effectivement utilisée. Ne pas associer le volume d'une maille hexagonale élémentaire au contenu d'un grand prisme de trois mailles.

#### Solution

Dans **A**, huit sommets partagés par huit mailles et six faces partagées par deux donnent **quatre ions** pour la première espèce. Pour la seconde, les douze milieux d'arête partagés par quatre et le centre du cube donnent aussi **quatre ions**. Dans la wurtzite **B**, chaque espèce forme un empilement hexagonal avec deux positions par maille élémentaire (deux couches successives). Il y a donc **deux Zn et deux O** pour le volume $V_B$ donné.

Notons $v$ la somme des volumes d'une sphère Zn et d'une sphère O. La compacité vaut $4v/V_A$ pour A, $2v/V_B$ pour B. Le volume $v$ s'élimine :

$$\boxed{\frac{\mathcal C_A}{\mathcal C_B}=\frac{2\times0{,}0476}{0{,}0784}\simeq1{,}21}$$

Ainsi **A est la plus compacte**. La comparaison des seuls volumes bruts de maille aurait suggéré à tort le contraire.

### Q57
> [!INDICATION]
> À même température, une augmentation de pression défavorise la phase de plus grand volume molaire. Comparer les volumes pour un nombre identique de motifs.

#### Solution

Les volumes par formule sont $V_A/4=0{,}0196\ \mathrm{nm^3}$ et $V_B/2=0{,}0238\ \mathrm{nm^3}$. À température fixée, $\mathrm dG_m=V_m\,\mathrm dp$ : l'énergie libre molaire de **A** croît moins vite avec la pression. **Le domaine du côté des pressions élevées est celui de A ; le domaine du côté des basses pressions est celui de B.**

Pour transcrire cette conclusion en numéros (1) et (2), il faut lire leurs positions sur la figure 7. Elle manque dans l'extraction. Le critère reste applicable que l'axe des pressions soit horizontal ou vertical.

### III.2. Réalisation d'une jonction ZnO sur silicium

### Q58
> [!INDICATION]
> La croissance de silice exige un apport d'oxygène au silicium. Chercher d'abord une source déjà présente dans la jonction, sans supposer un apport extérieur.

#### Solution

L'oxygène peut être transféré de la couche de ZnO au silicium du substrat. Comme une mole de silice contient deux oxygènes, le bilan est :

$$\boxed{\mathrm{2ZnO+Si\longrightarrow SiO_2+2Zn}}$$

Deux Zn(II) captent au total les quatre électrons perdus par Si(0). Ce bilan explique une **augmentation de la quantité de silice** à l'interface ; il ne suppose pas la disparition préalable de la fine couche naturelle de $\mathrm{SiO_2}$. C'est cette hypothèse de réaction entre matériaux de la jonction que permettent de tester les données thermodynamiques.

### Q59
> [!INDICATION]
> Calculer « produits moins réactifs » avec les coefficients de Q58. Les enthalpies de formation des corps simples sont nulles, pas leurs entropies molaires.

#### Solution

Pour la réaction consommant deux moles de ZnO, en unités d'enthalpie de la table :

$$\Delta_rH^0=(-900)+2(0)-2(-340)-0=-220\ \mathrm{kJ\,mol^{-1}}$$

Pour l'entropie :

$$\Delta_rS^0=117+2\times86-2\times103-48=35\ \mathrm{J\,K^{-1}\,mol^{-1}}$$

À $T=600+273=873\ \mathrm K$, le terme $T\Delta_rS^0$ vaut environ **$30{,}6\ \mathrm{kJ\,mol^{-1}}$**. On obtient **$\Delta_rG^0\simeq-250{,}6\ \mathrm{kJ\,mol^{-1}}$**. Pour les phases condensées pures prises dans leurs états de référence, $\Delta_rG=\Delta_rG^0$ : le sens direct est très favorable. Cela rend l'explication chimiquement possible, sans établir que cette réaction est la seule cause de croissance ni indiquer sa vitesse.

### Q60
> [!INDICATION]
> Pour un composé défini, lire sur deux axes différents : la composition sur l'axe horizontal, la température de disparition du solide sur l'axe vertical.

#### Solution

Le silicate intermédiaire attendu dans ce système est **$\mathrm{Zn_2SiO_4}$**, l'orthosilicate de zinc, de bilan de formation $\mathrm{2ZnO+SiO_2\to Zn_2SiO_4}$. Sur une échelle molaire des oxydes, sa signature est donc une **verticale à $1/3$ en silice**, ou à $2/3$ si l'axe représente la fraction de ZnO. Le rapport Zn/Si est deux, pas trois : le dénominateur trois compte toutes les moles d'oxydes de départ.

Pour sa fusion congruente, solide et liquide ont la même composition : la température cherchée est **l'ordonnée du sommet du liquidus au-dessus de cette verticale**. La figure 9 est réduite à sa légende dans l'extrait. On ne peut ni lire cette ordonnée ni la remplacer par une moyenne des températures de fusion de ZnO et de $\mathrm{SiO_2}$.

### Q61
> [!INDICATION]
> Comparer en kelvins les deux températures de recuit à l'indication « en dessous de 1700 K ». Si la différence d'observation ne correspond pas à un nouveau domaine d'équilibre, que reste-t-il à examiner ?

#### Solution

Les températures sont 873 et 1173 K, toutes deux inférieures à 1700 K. Dans le modèle du sujet, il n'y a donc pas lieu de faire apparaître un nouvel assemblage de phases d'équilibre simplement en passant de l'une à l'autre. Or **observer** des nanocristaux suppose qu'ils aient germé puis suffisamment grandi.

Une réaction entre solides est notamment limitée par le transport de matière jusqu'à la zone où la nouvelle phase se forme. À $600\,^\circ\mathrm C$, la diffusion peut être trop lente pour que des cristaux de silicate deviennent détectables durant le recuit. À $900\,^\circ\mathrm C$, une cinétique activée peut être beaucoup plus rapide. Cette explication est une **hypothèse cinétique**, non une mesure de seuil.

### Q62
> [!INDICATION]
> À la température d'un numéro de domaine, tracer une horizontale. Si elle joint deux frontières, identifier les phases à ses extrémités plutôt que d'attribuer la composition globale à chacune.

#### Solution

Voici comment reporter les étiquettes lorsque la figure 9a est disponible :

| Emplacement du numéro | État et constituants |
|---|---|
| Champ monophasé liquide | Un liquide contenant ZnO et $\mathrm{SiO_2}$. |
| Champ entre liquidus et isotherme de fusion, contre un domaine solide | Ce liquide et un solide : ZnO à l'extrémité zinc, $\mathrm{SiO_2}$ à l'extrémité silice, C sur une branche de cristallisation du silicate. |
| Champ sous l'eutectique, entre ZnO et C | Deux solides, ZnO et $\mathrm{Zn_2SiO_4}$. |
| Champ sous l'eutectique, entre C et silice | Deux solides, $\mathrm{Zn_2SiO_4}$ et $\mathrm{SiO_2}$. |
| Intérieur d'un dôme de démixtion liquide, si le numéro s'y trouve | Deux liquides contenant les mêmes composants à des teneurs différentes. |

**La numérotation (1), (2), (3) n'est pas une convention de phase.** Sans la position des trois numéros, on ne peut pas retenir trois lignes déterminées de ce tableau. La distinction entre *deux constituants dans un liquide* et *deux phases liquides* est essentielle.

### Q63
> [!INDICATION]
> Regarder où aboutit chaque flèche de repérage : à la rencontre de deux branches descendantes du liquidus, ou au sommet situé sur la verticale d'un composé défini ?

#### Solution

Les deux **creux** du liquidus, de part et d'autre du composé à fusion congruente, sont les **eutectiques**. À chacun, un liquide est en équilibre avec deux solides et, à pression fixée, la transformation est isotherme. Du côté ZnO, les deux solides sont ZnO et C ; du côté silice, ils sont C et $\mathrm{SiO_2}$.

C'est ainsi que se nomment « Point 1 » et « Point 2 » **si les deux flèches désignent ces creux**. En revanche, un point repérant le sommet de fusion du silicate serait un **point de fusion congruente** : le solide y fond en un liquide de même composition, sans troisième phase. Les flèches de la figure 9b ne sont pas reproduites, ce qui empêche de contrôler l'affectation graphique.

### Q64
> [!INDICATION]
> Fixer d'abord la base molaire : « moles de ZnO et de $\mathrm{SiO_2}$ introduites » et « moles de formules $\mathrm{Zn_2SiO_4}$ produites » ne comptent pas les entités de la même manière.

> [!INDICATION]
> Écrire le bilan de composition entre les deux bouts de la ligne d'équilibre passant par A1. La fraction d'une phase doit tendre vers un lorsque le point global s'approche de cette phase.

#### Solution

Choisissons $x=n_{\mathrm{SiO_2}}/(n_{\mathrm{ZnO}}+n_{\mathrm{SiO_2}})$ sur la base des oxydes, et $x_0$ l'abscisse de la verticale. Les **compositions des phases** sont les abscisses $x_\alpha,x_\beta$ de l'horizontale passant par A1 à ses extrémités. Les **proportions des phases** satisfont $f_\alpha+f_\beta=1$ et $f_\alpha x_\alpha+f_\beta x_\beta=x_0$. Pour $x_\alpha<x_\beta$ :

$$f_\alpha=\frac{x_\beta-x_0}{x_\beta-x_\alpha}$$

$$f_\beta=\frac{x_0-x_\alpha}{x_\beta-x_\alpha}$$

Ces fractions portent sur le nombre de moles d'**équivalents oxydes**. Dans un champ tout solide on peut aussi donner directement les quantités de **formules**. Partons d'une mole de mélange initial, soit $x_0$ mole de silice et $1-x_0$ mole de ZnO :

- **Si $x_0<1/3$**, toute la silice entre dans C. Les phases sont C ($x_C=1/3$) et ZnO pur ($x=0$) ; il y a $x_0$ mole de C et $1-3x_0$ moles de ZnO restant.
- **Si $x_0>1/3$**, tout ZnO entre dans C. Les phases sont C et silice pure ($x=1$) ; il y a $(1-x_0)/2$ mole de C et $(3x_0-1)/2$ moles de silice restante.

Pour obtenir des fractions en moles de formules, on normalise les deux quantités de la ligne retenue par leur somme. Si A1 est dans un champ **liquide + solide**, on utilise au contraire la composition du liquide lue sur le liquidus à sa température. **L'abscisse et la position de A1 manquent** : les résultats numériques ne sont pas déterminés.

### Q65
> [!INDICATION]
> À composition globale constante, suivre la verticale en montant. Distinguer un équilibre de trois phases à température imposée d'une fusion progressive sur un intervalle de température.

#### Solution

À pression et puissance de chauffage constantes, tracer $T$ en ordonnée et le temps en abscisse. Pour une verticale ordinaire coupant successivement un eutectique et un liquidus, la construction est la suivante :

```text
T
|                                 /  liquide
|                              __/   coude au liquidus
|                          ___/
|                      ___/          liquide + un solide
|           __________/              palier eutectique
|          /
|         /  deux solides
+---------------------------------------------- temps
```

Avant l'eutectique, la chaleur élève la température des deux solides. À l'eutectique, la chaleur fournie sert à former du liquide **à température constante** tant que les deux solides subsistent. Dès que l'un est épuisé, le solide restant fond progressivement ; la composition du liquide suit le liquidus, la température recommence à monter. À la disparition du dernier cristal, on n'a plus de chaleur de fusion à fournir : **coude, non palier**, puis échauffement du liquide seul.

Si la verticale est exactement eutectique, les deux solides finissent de fondre au palier. Si c'est la verticale du composé pur à fusion congruente, on observe le palier de sa propre fusion. Enfin, si A1 ou A2 est en cours de trajet, on tronque le dessin au bon domaine. La figure 9b manquante empêche de fixer les températures et de sélectionner ces extrémités pour le mélange particulier.

## Bilan

Quatre vérifications permettent de réutiliser ce sujet :

- **En synthèse**, marquer l'atome qui devient nucléophile, puis celui qui porte le groupe partant. La tosylation agit en S, le couplage suivant en C ; le carbone qui porte B devient un carbone de la nouvelle liaison, pas un alcool.
- **En solution**, différencier concentration analytique, concentration d'ion libre et activité. Q34 est le bilan de conservation, Q39 la loi de Nernst de l'ion libre : les confondre ferait perdre les pentes du diagramme.
- **Pour le dépôt**, vérifier les unités et l'espèce comptée. Deux électrons déterminent une quantité de zinc ; seule la masse molaire du solide transforme cette quantité en masse, et seule sa masse volumique transforme la masse surfacique en épaisseur.
- **Pour un diagramme de phases**, une verticale impose la composition globale, une horizontale donne les compositions coexistantes et une longueur de segment donne une proportion. Sans ces positions on peut établir les bilans, mais pas inventer une lecture numérique.
