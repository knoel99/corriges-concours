# Mines-Ponts PC — Chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le sujet comporte **51 questions en 4 h, sans calculatrice**. Les deux grands ensembles sont indépendants. Dans le premier, il faut suivre des atomes : celui qui reçoit un méthyle, celui qui perd son proton, celui qui devient un centre stéréogène. Dans le second, il faut choisir la bonne grandeur à comparer : deux potentiels chimiques, deux absorbances mesurées à la même longueur d'onde, ou deux fractions extraites rapportées chacune à son stock initial.

- **Q1–Q16 :** lire une synthèse à partir d'un intermédiaire chiral. Les difficultés sont la distinction entre protection et réduction, la lecture d'une demi-chaise et le déplacement des liaisons dans une allylation.
- **Q17–Q22 :** expliquer d'où vient l'asymétrie de cet intermédiaire. La RMN fixe d'abord la géométrie du crotonate ; les documents G et H donnent ensuite les règles de construction de l'état de transition.
- **Q23–Q39 :** passer des doublets d'un hétérocycle à l'équilibre entre phases d'un corps pur. Les Q29–Q35 forment une démonstration continue ; il est utile d'y garder les mêmes conventions de signe.
- **Q40–Q51 :** exploiter deux expériences, l'une à l'échelle d'un équilibre en solution, l'autre à celle d'une extraction végétale.

On peut réserver environ la moitié du temps à chaque grand ensemble, en gardant quelques minutes pour relire les unités. Les Q9, Q12, Q17, Q26, Q33 et Q41 sont de bons points d'entrée si une question de structure bloque la progression. Dans cette version texte, les formules dessinées et les courbes sont très inégalement conservées. On distingue ci-dessous ce que le raisonnement restitue de ce qui nécessiterait le dessin original.

## Synthèse énantiosélective du trifariénol B — Questions préliminaires

Pour comparer deux molécules, il faut vérifier dans l'ordre la connectivité, la configuration, puis seulement la conformation. Le signe du pouvoir rotatoire fournit ici un indice indépendant des dessins.

### Q1
> [!INDICATION]
> Chercher dans le texte comment sont désignés le produit de 1995 et le produit final de la synthèse étudiée. Qu'est-ce qui peut être racémique ?

#### Solution
Un racémique est un mélange équimolaire de deux énantiomères. La mention d'un premier trifariénol B racémique, puis de l'obtention du **(−)-trifariénol B**, établit que **la molécule est chirale** : la forme isolée et son image spéculaire ne sont pas superposables. Les contributions opposées des deux énantiomères s'annulent dans le mélange de 1995.

> [!PIEGE]
> Le signe $(−)$ est une observation polarimétrique. Il ne signifie pas que les centres ont une configuration $S$.

### Q2
> [!INDICATION]
> Sur une formule topologique, compléter mentalement les H. À un carbone cyclique, comparer les deux chemins dans le cycle avant de décider qu'il porte quatre groupes différents.

> [!INDICATION]
> Après avoir énuméré les choix binaires, rechercher ceux qui sont équivalents par symétrie ou impossibles à cause du squelette.

#### Solution
Un carbone tétraédrique portant quatre groupes différents fournit, pris isolément, deux possibilités. Si l'on trouve $n$ tels centres indépendants, on forme les suites de $n$ descripteurs $R/S$ : il y en a $2^n$. On examine à part les doubles liaisons : par exemple, un méthylène terminal $=\mathrm{CH_2}$ n'a pas deux configurations $E/Z$. Enfin, on ne doit compter deux fois ni une forme méso ni deux représentations d'une même configuration cyclique.

**Le nombre demandé est celui des configurations distinctes après ces vérifications, et non celui des conformations.** Les traits du squelette et des doubles liaisons ayant disparu de la formule initiale, il n'est pas possible de justifier un entier particulier avec cet extrait.

### Q3
> [!INDICATION]
> Fixer un même sens de parcours du squelette de A et de B. Pour chaque élément stéréogène, noter « conservé » ou « inversé ».

#### Solution
Pour des molécules à plusieurs centres et de même connectivité, une inversion partielle des centres avec conservation des autres caractérise des **diastéréoisomères**. Une inversion portant sur un seul centre donne le cas particulier des épimères. L'inversion de tous les centres d'une molécule chirale, en conservant les éventuelles géométries de doubles liaisons, donne son énantiomère.

Ce test nécessite les liaisons en avant et en arrière du plan ou une autre indication équivalente. La seule position typographique des deux « OH » dans le texte ne décrit pas leur orientation. **La relation exacte A/B ne peut pas être établie sur ce support.**

## Première partie : synthèse du trifariénol B à partir du cétoester 1

Numérotons localement le cycle : $C_1$ est le carbone de la cétone, $C_2$ son voisin portant Me et la chaîne latérale issue du crotonate, $C_6$ son autre voisin. Cette numérotation de travail permet de décrire les produits sans confondre le numéro d'un atome avec le numéro en gras d'un composé. $\mathrm{Bz}$ désigne le benzoyle $\mathrm{PhCO}$.

### Q4
> [!INDICATION]
> Séparer deux moments : l'action de l'hydrure dans le THF, puis le traitement aqueux. La fonction présente à la fin n'est pas forcément celle exposée à l'hydrure.

> [!INDICATION]
> Suivre le carbone de l'ester en passant par le degré d'oxydation de l'aldéhyde. Compter les liaisons C–H nouvellement créées à ce carbone.

#### Solution
Dans **2**, le carbonyle cyclique a été converti en éther d'énol silylé. L'ester méthylique de la chaîne latérale peut donc être réduit sans réduire simultanément la cétone de départ. L'attaque d'un hydrure sur l'ester donne un intermédiaire tétraédrique ; le départ du groupe méthoxy conduit à un aldéhyde, aussitôt attaqué par un second hydrure. Le carbone du $\mathrm{CO_2Me}$ devient celui d'un $\mathrm{CH_2OH}$ après hydrolyse.

Au traitement aqueux désilylant évoqué dans le sujet, l'éther d'énol redonne la cétone. **3 est ainsi la cyclohexanone portant en $C_2$ Me et $\mathrm{-CH(Me)CH_2CH_2OH}$**, avec la disposition des deux centres de **1** conservée. Ce bilan ne suppose pas qu'une cétone libre résiste à l'hydrure : elle est **régénérée après** son action.

Deux hydrures sont nécessaires par ester ; quatre sont disponibles par formule de réducteur. La proportion stœchiométrique théorique est donc **$0{,}50$ équivalent de $\mathrm{LiAlH_4}$ par équivalent de 2**.

### Q5
> [!INDICATION]
> Distinguer un benzoate $\mathrm{PhCO_2R}$ d'un éther benzylique $\mathrm{PhCH_2OR}$. Pour le rôle de la pyridine, suivre d'abord son doublet, puis le proton de l'alcool.

#### Solution
Le groupe hydroxyle primaire de **3** est benzoylé. Dans **4**, la chaîne de $C_2$ est donc $\mathrm{-CH(Me)CH_2CH_2O-C(=O)Ph}$. Ni les centres déjà en place ni le squelette du cycle n'ont été modifiés.

La pyridine peut attaquer le carbone électrophile du chlorure de benzoyle. Après départ de $\mathrm{Cl^-}$, on obtient un **acylpyridinium**, sur lequel l'alcool peut s'additionner. La reformation du carbonyle expulse la pyridine : c'est son rôle d'intermédiaire de **catalyse nucléophile**. Une molécule de pyridine peut d'autre part capter le proton de l'alcool acylé ; un ion pyridinium est alors formé. Cette fonction de **base**, qui neutralise l'équivalent de HCl produit, est distincte de la première.

> [!PIEGE]
> Il n'est pas nécessaire de postuler la transformation quantitative de l'alcool neutre en alcoolate par la pyridine.

### Q6
> [!INDICATION]
> Un carbonyle conjugué peut réagir à deux carbones différents. Identifier le couple donneur/accepteur d'orbitales, puis seulement comparer les sites sur l'accepteur.

> [!INDICATION]
> Pour vérifier les flèches, partir de la nouvelle liaison C–Me et remonter la chaîne conjuguée jusqu'à l'oxygène.

#### Solution
L'association du méthyllithium à CuI permet de représenter le nucléophile sous forme d'organocuprate :

$$2\,\mathrm{MeLi}+\mathrm{CuI}\longrightarrow \mathrm{Li[CuMe_2]}+\mathrm{LiI}$$

Le document B modélise le fragment transféré par $\mathrm{Me^-}$. Entre sa HO et la BV de la cétone modèle, la différence d'énergie en valeur absolue est $|0{,}58-(-0{,}068)|=0{,}648\ \mathrm{eV}$. Entre la HO de la cétone et une BV de $\mathrm{Me^-}$, elle vaut $|{-10{,}40}-13{,}48|=23{,}88\ \mathrm{eV}$. C'est **la première interaction** qu'on retient. Pour décider *où* a lieu l'attaque, il faut ensuite examiner la répartition de la BV de l'énone. Un grand lobe en $C_\beta$ favorise le recouvrement en ce point ; le tableau d'énergies seul ne permettrait pas de le localiser.

Un groupe méthyle se lie donc à $C_\beta$. Simultanément, on reporte la liaison $\pi$ entre les carbones $\alpha$ et $\beta$ vers la liaison entre $C_\alpha$ et le carbone carbonylé, et le doublet $\pi$ du carbonyle vers O. On a écrit un énolate. Sa protonation, éventuellement décrite comme protonation sur O puis tautomérie, ramène à la cétone **6**. **La fonction cétone est conservée au bilan, la double liaison éthylénique consommée : addition 1,4.**

### Q7
> [!INDICATION]
> Sur la demi-chaise I, placer d'abord les substituants déjà présents. Puis prolonger mentalement, sur le carbone attaqué, la direction de la liaison qui serait axiale dans la chaise saturée.

#### Solution
Les deux demi-chaises ne placent pas le gros groupe $R$ dans le même environnement. Dans I, $R$ est équatorial, et c'est le méthyle de $C_2$ qui est axial ; dans II, $R$ serait axial. Le calcul donné autorise à privilégier I dans le modèle d'approche des auteurs.

Le carbone $\beta$ est en position 1,4 par rapport à $C_2$. Les directions axiales d'une chaise aux positions 1 et 4 pointent vers des faces opposées. L'approche qui construit la nouvelle liaison suivant la direction pseudoaxiale sur I place ainsi **le méthyle entrant sur la face opposée au méthyle axial préexistant**, donc du côté de $R$. On obtient la relation trans entre méthyles de **6**. L'atome attaqué est initialement trigonal : l'expression « attaque axiale » anticipe la direction de la liaison en train de se former.

> [!METHODE]
> Dans ce raisonnement interviennent *deux* informations : le conformère privilégié et le type d'approche sur ce conformère. Une population conformationnelle, seule, n'est pas une vitesse d'attaque.

### Q8
> [!INDICATION]
> Encadrer, sur le schéma original, la partie différente entre **6** et **8**. Séparer le changement dû à la première flèche de celui dû à la seconde.

#### Solution
Le problème est celui d'un intermédiaire de synthèse, pas seulement d'un bilan global. **6** porte le benzoate et la cétone saturée ; **9** est désigné comme cétoester vinylique. Ces deux informations ne déterminent pas par quelles fonctions intermédiaires passe l'introduction du motif vinylique. Pour identifier **7**, il faut appliquer les réactifs de la première flèche, puis vérifier que les réactifs de la deuxième aboutissent à la connectivité exacte de **8**.

Dans l'extrait il ne reste que les mentions « étape 1 », « étape 2 » et quelques symboles d'atomes sur **8**. **Une formule particulière de 7 ne serait pas justifiée.**

### Q9
> [!INDICATION]
> Dans NaHMDS, identifier l'atome chargé négativement et l'encombrement créé autour de lui par les groupes triméthylsilyle.

#### Solution
L'ion hexaméthyldisilazoture $\mathrm{N(SiMe_3)_2^-}$ est la base conjuguée d'une amine très peu acide. C'est une base forte, mais volumineuse : on l'utilise pour **déprotoner en $\alpha$ du carbonyle** plutôt que pour faire une addition nucléophile sur ce carbonyle. La basse température convient à la formation contrôlée de l'énolate.

L'oxygène de l'énolate peut ensuite attaquer le réactif électrophile $\mathrm{PhNTf_2}$. On obtient un motif $\mathrm{C=C-O-Tf}$, qui fournit le dérivé vinylique activé pour le couplage. **NaHMDS est la base d'énolisation**, non le réactif de triflation.

### Q10
> [!INDICATION]
> À chaque flèche du cycle, comparer les ligands et le degré d'oxydation formel du métal. Repérer séparément l'instant où le groupe carboné quitte Mg et celui où le produit C–C est formé.

#### Solution
Le carbone vinylique est initialement lié à OTf. Lorsque le métal de basse valence s'insère dans cette liaison, il fixe les deux fragments : on reconnaît une **addition oxydante**, le degré d'oxydation augmentant de deux. Le passage d'un fragment carboné du magnésium au métal de transition est une **transmétallation**. Enfin, si les deux ligands carbonés s'unissent en une molécule organique avec retour du métal à un degré d'oxydation inférieur de deux, c'est une **élimination réductrice**.

Ces critères distinguent aussi les étapes annexes : fixer un ligand sans rompre de liaison dans ce ligand peut être une simple **coordination**, et perdre un ligand neutre une **dissociation**. Le document D, réduit à son titre dans l'extrait, ne permet pas de voir quels événements il sépare en cinq flèches. **On ne peut pas étiqueter avec certitude les flèches 1, 2 et 5 à partir du seul nom « Kumada-Corriu ».**

### Q11
> [!INDICATION]
> Pour retrouver un intermédiaire non isolé, remonter depuis **12** en annulant uniquement l'opération effectuée par la soude.

#### Solution
Le couplage et l'hydrolyse sont deux opérations successives. Après couplage, le carbone vinylique de **10** a échangé $\mathrm{-OTf}$ contre le groupe porté par le magnésium. À ce stade la chaîne qui, plus tard, portera l'aldéhyde est encore protégée.

Il existe donc une description exacte de **11** par rapport au produit suivant : **prendre 12 sans toucher à aucune liaison C–C, et remplacer le H de son OH primaire par $\mathrm{C(=O)Ph}$**. On retrouve $\mathrm{-CH_2OBz}$. Cette écriture inverse ne nécessite pas de deviner le libellé illisible du réactif de Grignard.

### Q12
> [!INDICATION]
> Dans un ester, quel carbone est polarisé positivement ? Vérifier que la fonction finale du fragment benzoyle est compatible avec le pH.

#### Solution
Notons $\mathrm{PhC(=O)OR}$ le benzoate **11**. Le doublet de $\mathrm{HO^-}$ attaque le carbone acyle et le doublet $\pi$ passe sur l'oxygène. On obtient $\mathrm{PhC(OH)(O^-)(OR)}$. Le doublet de $\mathrm{O^-}$ reforme le carbonyle, pendant que la liaison au groupe $\mathrm{OR}$ se rompt vers O. À ce stade de l'écriture, les fragments sont l'acide benzoïque et l'alcoolate correspondant à **12**.

L'acide carboxylique cède un proton à l'alcoolate, ce qui donne **$\mathrm{PhCO_2^-}$ et l'alcool $\mathrm{ROH}$**. Cette dernière réaction acido-basique explique pourquoi l'hydrolyse basique est efficace : on ne termine pas avec un acide carboxylique prêt à réestérifier l'alcool.

### Q13
> [!INDICATION]
> Numéroter les trois carbones de l'allylsilane en partant de Si. Après réaction, vérifier où se retrouve la liaison double : elle ne reste pas entre les deux mêmes atomes.

> [!INDICATION]
> Donner à $\mathrm{TiCl_4}$ son rôle d'acide de Lewis avant de faire attaquer l'aldéhyde.

#### Solution
Voici une carte d'atomes valable même sans le dessin complet de **13** :

```text
avant :   SiR3—Ca—Cb=Cc       et       Cf=O dans le même squelette
après :        Ca=Cb—Cc———————CfH(OH)
```

Le doublet de l'oxygène de l'aldéhyde est donné au titane ; le carbone $C_f$ devient plus électrophile. La liaison $\pi(C_b=C_c)$ attaque l'aldéhyde par son extrémité $C_c$, et la liaison $\pi(C_f=O)$ s'ouvre vers O. Cela ferme un cycle puisque les deux fonctions appartiennent au même squelette. Le caractère cationique qui se développe en $C_b$ est stabilisé par la liaison voisine $C_a-\mathrm{Si}$. La capture du silicium par un chlorure et le déplacement des électrons de cette liaison vers $C_a-C_b$ donnent la nouvelle double liaison.

Au traitement aqueux, la liaison O–Ti est hydrolysée. **Le carbone de l'aldéhyde est maintenant le carbone alcoolique, et le produit est un alcool homoallylique : c'est le bilan demandé pour 14.** Il ne faut pas ajouter un groupe allyle libre supplémentaire au nombre de carbones du squelette.

### Q14
> [!INDICATION]
> Exploiter les deux sens de lecture : esterifier **14**, ou annuler sur **16** la seule dihydroxylation.

#### Solution
À l'issue de Q13, l'oxygène du nouvel alcool est lié au carbone $C_f$. L'estérification transforme $\mathrm{C_fH-OH}$ en $\mathrm{C_fH-O-C(=O)R}$. La liaison $C_f-O$ n'est pas rompue : on conserve donc la disposition du centre stéréogène. **15 a les insaturations de 14 et le substituant acyloxy de 16.**

Si l'on dispose de la formule de **16**, une autre construction consiste à identifier les deux OH vicinaux introduits ensemble, à enlever ces deux OH et à rétablir la double liaison entre leurs carbones. On ne modifie pas l'ester. Le texte seul ne donne pas le groupe $R$ de l'acyle ; rien n'impose de le confondre avec le benzoyle utilisé beaucoup plus tôt.

### Q15
> [!INDICATION]
> Faire apparaître dans le cycle deux phénomènes différents : la livraison de deux oxygènes à l'alcène et le retour de l'osmium à son état d'oxydation initial.

#### Solution
1. Deux oxygènes de $\mathrm{OsO_4}$ s'attachent aux deux carbones de la double liaison **par la même face**. Il se forme un ester osmate cyclique : les atomes de l'anneau nouvellement formé se suivent dans l'ordre C–O–Os–O–C, les deux C restant liés.
2. L'hydrolyse des liaisons O–Os libère le diol **16**. On peut représenter le fragment minéral hydrolysé par $\mathrm{OsO_2(OH)_2}$, où l'osmium est au degré $+\mathrm{VI}$.
3. Le N-oxyde de N-méthylmorpholine réoxyde l'osmium en $\mathrm{OsO_4}$ et devient N-méthylmorpholine. Avec cette écriture, la régénération libère aussi une molécule d'eau.

Pour le cyclohexène, l'ester cyclique s'écrit par le pont $\mathrm{C_1-O-Os(=O)_2-O-C_2}$ posé d'un seul côté de la liaison $C_1-C_2$. L'hydrolyse place donc OH et OH sur la même face : **cis-cyclohexane-1,2-diol**. C'est un composé méso, que l'on peut repérer par $(1R,2S)$ ; l'autre choix de face ne constitue pas un second isomère isolable.

> [!METHODE]
> Un cycle catalytique n'est fermé que si le catalyseur initial réapparaît. Ici, c'est le NMO, et non l'osmium, qui doit être fourni en quantité stœchiométrique.

### Q16
> [!INDICATION]
> Déterminer le degré d'oxydation du samarium dans $\mathrm{SmI_2}$. Se demander si l'hydrolyse du seul ester donnerait bien le nombre final de fonctions alcool.

#### Solution
Les deux iodures imposent le degré $+\mathrm{II}$ au samarium. Celui-ci peut céder un électron et passer à $+\mathrm{III}$ : il est **réducteur**. L'étape de conversion de **16** en trifariénol B relève donc d'une **réduction**, avec disparition du substituant oxygéné d'estérification en tant que tel.

Une déprotection ordinaire par saponification restituerait le groupe OH de **14** en plus des deux OH introduits en Q15. Ce n'est pas la conversion en diol final indiquée. La comparaison trait par trait des liaisons affectées demanderait les structures dessinées de **16** et du produit.

## Deuxième partie : synthèse de 1

Le crotonate apporte à la fois une double liaison électrophile et l'information géométrique $E/Z$. L'amine chirale, elle, ne reste pas dans le produit final : son rôle est de distinguer deux approches au moment où se construit la liaison C–C.

### Q17
> [!INDICATION]
> Commencer par les deux signaux de 3 H. Pour les multiplets vinyliques, chercher deux groupes de quatre raies partageant la même grande séparation.

> [!INDICATION]
> Les fréquences sont déjà données en Hz : une constante de couplage se lit par soustraction, sans conversion à partir des ppm.

#### Solution
Dans $\mathrm{CH_3^a-CH^b=CH^c-C(=O)OCH_3^d}$, le méthyle sur O est plus déblindé que le méthyle allylique. Il n'a pas de proton vicinal usuel à travers l'oxygène et donne le **singulet à 3,67 ppm**. Le groupe $\mathrm{CH_3^a}$ apparaît vers **1,88 ppm**. Ainsi $568{,}27-561{,}40=6{,}87\ \mathrm{Hz}$, tandis que $568{,}27-566{,}61=1{,}66\ \mathrm{Hz}$ : le méthyle est couplé à deux H non équivalents.

Le signal vers **6,90 ppm** contient des raies espacées de $6{,}8$ à $6{,}9\ \mathrm{Hz}$, avec les intensités d'un quadruplet à l'intérieur de chaque groupe : c'est $H_b$, voisin des trois $H_a$. Les groupes sont décalés de $2088{,}2-2072{,}8=15{,}4\ \mathrm{Hz}$. Le signal vers **5,76 ppm** possède un écart principal analogue, $1738{,}1-1722{,}6=15{,}5\ \mathrm{Hz}$, mais un faible espacement d'environ $1{,}7\ \mathrm{Hz}$ dans chaque quadruplet : c'est $H_c$, couplé à longue distance au méthyle.

Les deux protons vinyliques se couplent donc avec **$J\simeq15{,}5\ \mathrm{Hz}$, caractéristique d'une disposition trans** dans cet alcène. Me et $\mathrm{CO_2Me}$ sont opposés : le crotonate est **$(E)$**.

> [!PIEGE]
> Deux raies consécutives d'un multiplet ne donnent pas systématiquement la constante recherchée : les deux quadruplets de $H_b$ se recouvrent partiellement.

### Q18
> [!INDICATION]
> Utiliser l'analogie carbonyle/énol en remplaçant O par $\mathrm{N-Aux}$. Il y a deux carbones du cycle en $\alpha$ de l'imine.

#### Solution
Écrivons l'imine sous la forme $\mathrm{C_1=N-Aux}$, avec $\mathrm{Aux=CH(Me)Ph}$ de configuration fixée par **18**. B prélève le H du carbone méthylé $C_2$. Les électrons de cette liaison C–H forment $\pi(C_2=C_1)$ et ceux de $\pi(C_1=N)$ passent sur l'azote. Cet anion est apparenté à un énolate. $\mathrm{BH^+}$ lui rend un proton, mais **sur l'azote** : il se forme $\mathrm{C_2=C_1-NH-Aux}$, l'énamine **19′**, et B est régénérée.

Le même mouvement en prélevant un proton de $C_6$ donne $\mathrm{C_6=C_1-NH-Aux}$, l'énamine **19″**. La première possède la double liaison du côté déjà méthylé, la seconde de l'autre côté. Ce ne sont pas deux simples conformations de l'énamine.

> [!METHODE]
> La formation de **19′** rend $C_2$ trigonal. La configuration que possédait ce carbone dans la 2-méthylcyclohexanone racémique n'impose donc pas celle du futur carbone quaternaire.

### Q19
> [!INDICATION]
> Le document G impose un seul acte élémentaire. Fermer un trajet de trois flèches où le proton transféré quitte N et où la fonction imine se reforme.

#### Solution
Notons $C_\alpha$ le carbone du crotonate voisin de $\mathrm{CO_2Me}$, et $C_\beta$ celui qui porte Me. Dans **19′**, le carbone nucléophile est $C_2$. La séquence suivante décrit **trois flèches simultanées**, non trois intermédiaires :

| Doublet déplacé | Liaison construite |
|---|---|
| $\pi(C_1=C_2)$ | $\sigma(C_2-C_\beta)$ |
| $\pi(C_\beta=C_\alpha)$ | $\sigma(C_\alpha-H)$ |
| $\sigma(N-H)$ | $\pi(N=C_1)$ |

Le crotonate possède maintenant un $\mathrm{CH_2}$ du côté de l'ester et un $\mathrm{CH(Me)}$ relié au cycle. L'azote est revenu à l'état d'imine. On retrouve ainsi **21**, avec sa branche $\mathrm{-CH(Me)CH_2CO_2Me}$. Ce bilan concerté de type ène fournit à la fois l'emplacement de la liaison nouvelle et celui du H.

### Q20
> [!INDICATION]
> Construire un tableau à deux entrées : quel carbone de l'énamine réagit, et à quelle extrémité du crotonate se lie-t-il ? Ne changer la configuration d'aucun centre pour fabriquer un « régioisomère ».

#### Solution
Si l'énamine engage $C_2$ comme en Q19, le substituant se place sur le carbone déjà méthylé du cycle. En partant de **19″**, c'est $C_6$ qui joue le rôle de carbone nucléophile : la nouvelle branche se place sur l'autre voisin de l'imine. Dans les deux cas le doublet N–H reforme la liaison $\pi$ de l'imine.

Pour une attaque au $C_\beta$ du crotonate, le H aboutit à $C_\alpha$ et la branche est $X=\mathrm{-CH(Me)CH_2CO_2Me}$. Pour l'orientation inverse, la liaison C–C se forme à $C_\alpha$, le H aboutit à $C_\beta$ et la branche est $Y=\mathrm{-CH(CO_2Me)CH_2Me}$. On a donc :

- $C_2-X$ : **21** ;
- $C_6-X$ : changement du site de l'énamine ;
- $C_2-Y$ : changement du site du crotonate ;
- $C_6-Y$ : changement des deux sites.

Il s'agit d'une **énumération de connectivités possibles**, non d'une prédiction de quatre quantités comparables. La polarisation de l'ester conjugué favorise la liaison au carbone $\beta$ ; l'énoncé regroupe expérimentalement les régioisomères.

### Q21
> [!INDICATION]
> Effectuer deux choix successifs. D'abord, de quel côté du plan de l'énamine faire venir l'alcène ? Ensuite, vers quoi orienter son carbonyle pour bénéficier du contact secondaire ?

> [!INDICATION]
> Garder la géométrie du crotonate trouvée en Q17 pendant qu'on le déplace. Le retourner n'est pas la même opération que le faire glisser vers l'énamine.

#### Solution
L'auxiliaire $(R)$ dans la conformation privilégiée de **19′** n'encombre pas également les deux demi-espaces. On présente **20** sur la **face la moins encombrée**, en évitant le côté masqué par le groupe volumineux de l'auxiliaire. Pour orienter **20** sur cette face, on utilise à la fois le contact primaire $C_2\cdots C_\beta$ et le contact secondaire entre N et **le carbone** du carbonyle de l'ester.

Schéma de superposition, vu depuis la face d'arrivée ; le dessin indique les contacts et non des angles de liaison mesurés :

```text
couche crotonate :    C(=O)OMe            H
                          \              /
                           Cα ========= Cβ
                          /              \
                         H                Me
                         ⋮                 ⋮
couche énamine :   N-H orienté vers Cα     C2
                   N proche de C(=O)       ║
                    └──────────────────── C1
```

Le trajet fermé $N-H\cdots C_\alpha=C_\beta\cdots C_2=C_1-N$ doit être replié en **chaise**, plus favorable que le bateau d'après le document H. La disposition est **syn** au sens du contact secondaire : $\mathrm{N\cdots C(=O)OMe}$. Pour la face d'énamine choisie, la nouvelle liaison arrive d'un côté déterminé sur $C_2$ ; une fois le carbonyle tourné vers N, la géométrie $(E)$ impose de quel côté se trouve Me sur $C_\beta$. On explique ainsi la sélection conjointe de la configuration quaternaire et de celle du $\mathrm{CH(Me)}$ latéral.

Le croquis d'orientation suffit à exposer le principe. Pour le traduire en coin plein ou hachuré *dans la perspective précise du sujet*, il faudrait la représentation lisible de la conformation de **19′** et du carbone étoilé de **21**.

### Q22
> [!INDICATION]
> Distinguer le centre dont la face est commandée par l'auxiliaire et celui qui vient de l'alcène. Pour le calcul, normaliser uniquement à l'intérieur de la famille de même connectivité.

#### Solution
Si la préférence diastéréofaciale de l'énamine demeure, le carbone quaternaire $C_2$ prend la même disposition. L'autre orientation du partenaire crotonate peut en revanche inverser le centre $C_\beta$. Le minoritaire attendu après hydrolyse est donc **1 inversé au seul carbone $\mathrm{CH(Me)}$ entre le cycle et le $\mathrm{CH_2CO_2Me}$**. L'auxiliaire a disparu : il ne faut pas dessiner un dérivé portant encore la phényléthylamine. Cette attribution utilise le modèle stérique ; la donnée « 2 % » ne suffit pas à attribuer un centre.

L'excès diastéréoisomérique compare la différence à la somme des quantités des deux diastéréoisomères :

$$e_d=\frac{n_{\rm maj}-n_{\rm min}}{n_{\rm maj}+n_{\rm min}}$$

Le calcul donne $(76{,}5-2)/(76{,}5+2)=74{,}5/78{,}5$, soit **environ 95 %**. Les $21{,}5\,\%$ de régioisomères affectent la pureté du mélange, pas cet excès. L'absence d'un pic détectable d'énantiomère n'est pas une mesure d'un excès énantiomérique rigoureusement égal à 100 %.

## La caféine — La famille des xanthines

Deux usages d'un doublet doivent rester distincts : participer au système $\pi$, ou fixer un proton sans détruire ce système. Le modèle imidazole/uracile sert à repérer ces possibilités dans un hétérocycle plus grand.

### Q23
> [!INDICATION]
> Appliquer VSEPR à chacun des deux azotes *avant* de prendre en compte la mésomérie. Les deux azotes n'ont pas le même nombre de liaisons $\sigma$.

#### Solution
Dans une forme de Lewis neutre, chaque carbone porte trois directions de liaison : il est de type $\mathrm{AX_3}$. L'azote qui participe à une double liaison du cycle possède deux directions de liaison et un doublet libre : $\mathrm{AX_2E}$. Ces atomes se prêtent à une construction à trois directions coplanaires.

Pour l'autre azote, le groupe NH, on trouve deux liaisons au cycle, une au H et un doublet libre. Une VSEPR localisée de type $\mathrm{AX_3E}$ suggère une pyramide, pas un azote trigonal plan. **Il n'y a donc pas accord complet avec cette seule prévision.** En réalité, mettre le doublet de NH dans une orbitale perpendiculaire au cycle permet son recouvrement avec les orbitales $\pi$ voisines. La conjugaison explique la planéité observée.

### Q24
> [!INDICATION]
> Conserver le H sur le même azote dans toutes les formes. Faire entrer le doublet de cet azote dans le cycle dans les deux sens possibles.

#### Solution
Adoptons l'ordre cyclique $N_1H-C_2-N_3-C_4-C_5$. La forme neutre possède $C_2=N_3$ et $C_4=C_5$. Quand le doublet de $N_1$ forme une double liaison, cet azote devient positif ; ailleurs il faut créer un doublet porteur d'une charge négative. Voici les formes à octets complets, toutes pour **la même molécule** :

| Position du doublet supplémentaire | Doubles liaisons du cycle | Charge sur $N_1$ |
|---|---|---|
| Aucune charge séparée | $C_2=N_3$, $C_4=C_5$ | 0 |
| Sur $N_3^-$ | $N_1=C_2$, $C_4=C_5$ | $+1$ |
| Sur $C_5^-$ | $N_1=C_2$, $N_3=C_4$ | $+1$ |
| Sur $C_4^-$ | $N_1=C_5$, $C_2=N_3$ | $+1$ |
| Sur $C_2^-$ | $N_1=C_5$, $N_3=C_4$ | $+1$ |

Le décompte le plus simple se fait dans la forme neutre : deux doublets $\pi$ et le doublet de NH, soit **six électrons délocalisés**. $N_3$ apporte déjà au système un électron de sa liaison $\pi$ ; son doublet libre, orienté dans le plan, ne fournit pas deux électrons de plus.

> [!PIEGE]
> Faire passer le H d'un azote à l'autre produit un tautomère, pas une forme mésomère.

### Q25
> [!INDICATION]
> Dessiner les deux cations possibles. Lequel conserve les six électrons délocalisés et permet deux écritures équivalentes de la charge ?

#### Solution
Le doublet de $N_3$, de type pyridine, peut fixer $\mathrm{H^+}$ sans prélever d'électrons dans le sextet délocalisé. Le cation possède alors un H sur chacun des deux azotes. Une première représentation place la charge positive sur $N_3$ ; un déplacement des doublets en donne une seconde où elle se trouve sur $N_1$. Les deux écritures sont équivalentes dans l'imidazolium non substitué.

En revanche, protoner le NH initial utiliserait précisément le doublet qui entretient la conjugaison. **Le site préféré est donc l'azote initialement non hydrogéné $N_3$.** La stabilité à comparer est celle des espèces protonées, pas seulement le nombre de doublets écrits sur chaque atome neutre.

### Q26
> [!INDICATION]
> Parcourir l'axe des pH dans l'ordre croissant ; à chaque frontière, enlever un proton à la forme qui prévalait à gauche.

#### Solution
Pour un couple acide/base, le rapport des activités base/acide est $10^{\mathrm{pH}-\mathrm{p}K_a}$. La forme la plus protonée domine donc à gauche de la première frontière :

```text
pH croissant :       6,9                   14,2
               ImH+   |         Im           |       Im−
```

À 6,9 les activités de $\mathrm{ImH^+}$ et de $\mathrm{Im}$ sont égales ; à 14,2 celles de $\mathrm{Im}$ et de $\mathrm{Im^-}$ le sont. La seconde dissociation enlève le H du groupe NH. **Sur l'essentiel du domaine basique usuel en solution aqueuse diluée, c'est encore l'imidazole neutre qui prédomine.**

### Q27
> [!INDICATION]
> Enlever fictivement chacun des protons NH de l'uracile. Comparer le nombre de carbonyles sur lesquels pourrait se délocaliser la charge négative obtenue.

#### Solution
L'azote situé **entre les deux groupes C=O** porte le proton le plus acide. Après départ de $\mathrm{H^+}$, on peut écrire une charge sur cet azote. Son doublet peut former une liaison $\pi$ avec l'un des deux carbones acyles, en repoussant vers l'oxygène les électrons du carbonyle. Le même raisonnement est possible de l'autre côté. Cette stabilisation sur deux motifs carbonylés est celle d'une base conjuguée d'imide.

Le site demandé est donc le **NH en position 3 de l'uracile**. Il ne faut pas le confondre avec l'oxygène indiqué dans l'énoncé comme *site de protonation* en milieu très acide.

### Q28
> [!INDICATION]
> Comparer les substituants de la caféine et de la théophylline. Pour chaque valeur de $\mathrm{p}K_a$, identifier d'abord qui *perd* le proton.

#### Solution
Dans la caféine, les trois sites initialement NH de la xanthine sont méthylés. Un $\mathrm{p}K_a$ de $0{,}7$ ne décrit donc pas la perte d'un H de ces groupes par la caféine neutre. C'est **l'acide conjugué de la caféine** qui perd un proton. Le modèle conduit à protoner l'azote imidazolique de type pyridine, N9. Son environnement, conjugué à la partie dicarbonylée, le rend nettement moins basique que l'imidazole : le $\mathrm{p}K_a$ de son acide conjugué est bien inférieur à 6,9.

La théophylline conserve un NH sur la partie imidazolique, en N7. **$8{,}8$ correspond au couple théophylline neutre/anion théophyllinate**. L'anion peut répartir sa charge dans le système conjugué, ce qui explique une déprotonation plus facile que pour le NH de l'imidazole isolé. Les deux nombres de la question ne mesurent donc pas tous deux la basicité de la molécule neutre.

## Formes polymorphes de la caféine

La vapeur ne conserve pas la structure du cristal dont elle est issue. C'est cette propriété qui permet d'utiliser deux expériences solide–vapeur pour comparer directement les deux solides.

### Q29
> [!INDICATION]
> Partir de $\mu_i=\mu_i^\circ+RT\ln a_i$. Pour le gaz, quelle pression partielle faut-il employer lorsqu'il est seul ?

#### Solution
La pression partielle du gaz pur est sa pression totale. S'il est parfait, son activité est $P/P^\circ$ et son potentiel vaut :

$$\mu_g(T,P)=\mu_g^\circ(T)+RT\ln(P/P^\circ)$$

$\mu_g^\circ$ désigne le potentiel du gaz parfait pur à $T$ sous $P^\circ=1\ \mathrm{bar}$. Pour un solide pur, l'état de référence est **ce solide**, dans la phase cristalline considérée, à $T$ et $P^\circ$. La correction de pression ferait intervenir l'intégrale du petit volume molaire solide entre $P^\circ$ et $P$ ; on la néglige ici. **Ainsi $\mu_s(T,P)\simeq\mu_s^\circ(T)$.** Le potentiel standard d'un solide n'est pas celui du gaz à la même température.

### Q30
> [!INDICATION]
> Différentier $G=U+PV-TS$. Éliminer la chaleur échangée entre le premier principe et le bilan d'entropie, sans remplacer $dS$ par $\delta Q/T$ en transformation irréversible.

#### Solution
Le système échange de la chaleur et du travail de pression, mais pas de matière avec l'extérieur. L'équilibre mécanique permet d'utiliser la pression $P$ dans le travail reçu $-P\,dV$. L'équilibre thermique permet d'écrire l'entropie échangée $\delta Q/T$. Il vient :

$$\begin{aligned}
dU&=\delta Q-P\,dV,\\
\delta Q&=T(dS-\delta_iS).
\end{aligned}$$

En reportant dans la différentielle de $G$, les contributions $P\,dV$ et $T\,dS$ s'annulent, et il reste $dG=V\,dP-S\,dT-T\delta_iS$. Dans la différentielle thermodynamique donnée par le sujet, ces mêmes deux premiers termes sont suivis de $\sum_i\mu_i\,dn_i$. Ainsi :

$$\boxed{\sum_i\mu_i\,dn_i=-T\delta_iS}$$

> [!PIEGE]
> Fermé ne veut pas dire que chaque $dn_i$ est nul. Une molécule peut quitter la phase solide et rejoindre la phase vapeur sans sortir du système.

### Q31
> [!INDICATION]
> Prendre comme avancement le transfert du solide vers la vapeur. Quel signe doit avoir le produit de l'écart de potentiel chimique par cet avancement ?

#### Solution
Pour ce choix, $dn_s=-dn_g$, et la Q30 donne $(\mu_g-\mu_s)dn_g=-T\delta_iS\leq0$. Une évolution spontanée nette diminue donc l'enthalpie libre à $T,P$ imposées. À l'équilibre diphasé, la matière peut être transférée sans écart de potentiel : $\mu_g(T,P_{\rm sat})=\mu_s(T,P_{\rm sat})$.

En remplaçant les deux potentiels par les expressions précédentes, on obtient la pression recherchée :

$$P_{\rm sat}(T)=P^\circ\exp\!\left(\frac{\mu_s^\circ(T)-\mu_g^\circ(T)}{RT}\right)$$

Une soustraction élimine alors les potentiels standard : $\mu_g(T,P)-\mu_s(T,P)=RT\ln(P/P_{\rm sat})$. À pression **supérieure** à la saturation, le gaz a le potentiel le plus haut : $dn_g$ est négatif lors du transfert spontané, et **le solide est favorisé**. À pression inférieure, le sens s'inverse : le solide peut se sublimer.

### Q32
> [!INDICATION]
> Les deux potentiels sont égaux au point A et encore égaux au point B. En déduire une égalité entre leurs variations, non entre leurs dérivées partielles prises séparément.

> [!INDICATION]
> Pour remplacer un saut d'entropie par un saut d'enthalpie, utiliser la valeur de l'enthalpie libre molaire *sur la courbe de coexistence*.

#### Solution
Sur cette courbe, $d\mu_g=d\mu_s$. En développant chaque membre, on trouve $-s_g\,dT+v_g\,dP=-s_s\,dT+v_s\,dP$, soit :

$$\frac{dP}{dT}=\frac{s_g-s_s}{v_g-v_s}$$

D'autre part, l'égalité des potentiels au même point s'écrit $h_g-Ts_g=h_s-Ts_s$. La différence des entropies vaut donc $\Delta_{\rm sub}h/T$. À ce stade, la relation exacte comporte au dénominateur $T(v_g-v_s)$.

Dans le régime de vapeur peu dense, le volume occupé par une mole de gaz est très supérieur à celui d'une mole de solide. Négliger $v_s$ **devant $v_g$**, et non poser que le solide n'occupe aucun volume, donne :

$$\boxed{\frac{dP}{dT}\simeq\frac{\Delta_{\rm sub}h}{Tv_g}}$$

La pente est positive, ce qui concorde avec une pression de sublimation qui croît à mesure que l'on chauffe.

### Q33
> [!INDICATION]
> Introduire la loi du gaz parfait dans le résultat précédent et séparer les variables. Vérifier le signe de la primitive de $1/T^2$.

#### Solution
Avec $v_g=RT/P$, on obtient $dP/P=(\Delta_{\rm sub}h/R)\,dT/T^2$. Si $\Delta_{\rm sub}h$ varie peu sur l'intervalle de température étudié, on peut le sortir de l'intégrale. La primitive de $1/T^2$ est $-1/T$, d'où :

$$\ln(P/P^\circ)=-\frac{\Delta_{\rm sub}h}{R}\frac{1}{T}+B$$

Dans l'écriture du sujet, **$A=\Delta_{\rm sub}h/R$**. Il est positif et s'exprime en kelvins. La pente est donc négative lorsqu'on prend l'inverse de la température pour abscisse, même si $P$ augmente avec $T$.

> [!METHODE]
> Un changement d'unité de pression ajoute une constante à l'ordonnée $\ln P$ : il change l'ordonnée à l'origine, pas la pente. Il faut employer la même unité pour comparer deux droites.

### Q34
> [!INDICATION]
> Évaluer le potentiel de chaque solide grâce à *sa propre* pression de sublimation. En soustrayant, quelle grandeur de référence est commune ?

#### Solution
À température donnée, on pourrait mesurer $P_{\rm I}$ au-dessus d'un échantillon pur de I et $P_{\rm II}$ au-dessus d'un échantillon pur de II. Dans chaque expérience, le potentiel du solide est égal au potentiel de la vapeur à la pression mesurée. Le potentiel **standard gazeux** est le même : une molécule en phase gaz n'est pas une variété cristalline.

Comme le potentiel d'un solide est supposé insensible aux petites différences de pression considérées, on peut comparer les deux potentiels solides par :

$$\mu_s^{\rm I}-\mu_s^{\rm II}=RT\ln\left(\frac{P_{\rm I}}{P_{\rm II}}\right)$$

Un rapport inférieur à 1 donne un potentiel inférieur pour I. **La variété ayant la pression de sublimation la plus basse est donc la plus stable.**

### Q35
> [!INDICATION]
> À la température de transition, les deux variétés solides peuvent coexister. Traduire cette propriété en une intersection dans le repère de Clausius-Clapeyron.

#### Solution
À $T_{\rm trs}$, les potentiels solides sont égaux. La Q34 impose donc $P_{\rm I}=P_{\rm II}$, puis l'égalité de leurs logarithmes. On résout :

$$-\frac{A_{\rm I}}{T_{\rm trs}}+B_{\rm I}=-\frac{A_{\rm II}}{T_{\rm trs}}+B_{\rm II}$$

Il en résulte :

$$\boxed{T_{\rm trs}=\frac{A_{\rm I}-A_{\rm II}}{B_{\rm I}-B_{\rm II}}}$$

Les différences doivent être prises **dans le même ordre**. Si les deux droites étaient parallèles et distinctes, il n'y aurait pas d'intersection dans ce modèle.

### Q36
> [!INDICATION]
> Avant toute lecture, recopier l'échelle de l'axe horizontal. Une pente mesurée contre $1000/T$ n'est pas la pente contre $1/T$.

#### Solution
Pour chaque variété $i$, on prélève deux points éloignés sur la droite d'ajustement et on calcule :

$$m_i=\frac{\ln P_2-\ln P_1}{(1000/T_2)-(1000/T_1)}$$

Puisque le coefficient de $1/T$ est $-\Delta_{\rm sub}h/R$, on a **$\Delta_{\rm sub}h(i)=-1000R\,m_i$ en $\mathrm{J\,mol^{-1}}$** si l'on prend la valeur fournie de $R$. Numériquement, avec l'abscisse du sujet, c'est donc $-8{,}3m_i$ en $\mathrm{kJ\,mol^{-1}}$. Si $x_*$ désigne l'abscisse de l'intersection, **$T_{\rm trs}=1000/x_*$ en K**.

Deux contrôles subsistent sans graduation : à basse température, donc à droite, c'est II qui doit avoir la plus petite pression ; la transition doit être au-dessus de $25\,^\circ\mathrm C$ et en dessous de $236\,^\circ\mathrm C$. La pente de II doit être plus négative que celle de I pour que les droites se croisent dans le bon sens. **Les coefficients et l'intersection chiffrés manquent dans l'extraction** ; les trois mesures numériques ne peuvent pas en être tirées.

### Q37
> [!INDICATION]
> Construire deux chemins allant du solide II à la *même vapeur*. L'un est direct ; l'autre commence par la transition recherchée.

#### Solution
Le chemin direct coûte $\Delta_{\rm sub}h(\mathrm{II})$. En passant par I, le bilan est $\Delta_{\rm trs}h+\Delta_{\rm sub}h(\mathrm{I})$. À la même température et avec la même vapeur finale, l'enthalpie, fonction d'état, donne :

$$\boxed{\Delta_{\rm trs}h=\Delta_{\rm sub}h(\mathrm{II})-\Delta_{\rm sub}h(\mathrm{I})}$$

Dans le repère précédent, cela vaut $1000R(m_{\rm I}-m_{\rm II})$. Le signe doit être positif : la droite de II est la plus pentue en valeur absolue. Pour une évaluation numérique, il manque les deux pentes de Q36.

Une erreur modeste sur chacune des grandes enthalpies de sublimation peut être une grande erreur relative sur **leur différence**. De plus, les droites fournissent des enthalpies moyennes sur des intervalles de température, alors que la transition se produit à une température précise ; des différences de capacités thermiques peuvent intervenir. Ces raisons permettent de comprendre un écart à la valeur tabulée de **$3{,}6\ \mathrm{kJ\,mol^{-1}}$** sans prendre cette dernière comme résultat de la mesure.

### Q38
> [!INDICATION]
> Identifier l'unité qui se répète dans le cristal. Pour envisager un réseau de liaisons hydrogène, vérifier la présence des donneurs aussi bien que celle des accepteurs.

#### Solution
Les unités sont des **molécules neutres et intactes** de caféine : le cristal est moléculaire. Il n'est tenu ni par un réseau de liaisons covalentes entre toutes les unités ni par l'interaction de cations et d'anions.

La caféine est polaire ; les interactions entre dipôles permanents contribuent à la cohésion, ainsi que les interactions de dispersion présentes entre toutes les molécules. Les parties conjuguées peuvent aussi s'empiler. Les oxygènes de carbonyle accepteraient des liaisons hydrogène, mais **aucune caféine voisine ne porte de OH ou de NH donneur**. Il ne faut donc pas faire d'un réseau classique $\mathrm{N-H\cdots O}$ la source de cohésion du solide pur.

### Q39
> [!INDICATION]
> Utiliser une même maille pour la masse et pour le volume. La base qui intervient ici est un losange d'angle $120^\circ$, pas un hexagone entier.

> [!INDICATION]
> Une projection peut superposer plusieurs molécules. Appliquer d'abord la multiplicité écrite, puis le facteur de partage avec les prismes voisins.

#### Solution
Le prisme étudié est engendré par deux vecteurs de longueur $a$ et d'angle $120^\circ$, puis par un vecteur perpendiculaire de longueur $c$. Son volume vaut :

$$V=a^2\sin120^\circ\,c\simeq1{,}33\times10^{-27}\ \mathrm{m^3}$$

On a utilisé $a=1{,}494\times10^{-9}\ \mathrm m$ et $c=6{,}90\times10^{-10}\ \mathrm m$. Chaque molécule apporte $M/N_A\simeq3{,}23\times10^{-25}\ \mathrm{kg}$. Pour $Z$ molécules en propre dans **ce même prisme**, il vient :

$$\boxed{\rho_{\rm I}\simeq 2{,}4\times10^2 Z\ \mathrm{kg\,m^{-3}}}$$

Sur la figure 1, il faudrait compter chaque sommet occupé pour $1/8$, une molécule strictement sur une arête pour $1/4$, une molécule de face pour $1/2$, une molécule intérieure pour 1. Ainsi un groupe de deux molécules intérieures indiqué « 2i » compte pour deux ; deux molécules sur une arête verticale comptent pour $2/4$, hors sommets. La légende indique le sens des symboles, pas le nombre de fois où ils apparaissent. **On ne peut pas déduire $Z$ de la seule légende.**

## Complexation de la caféine à un indicateur coloré

Le ligand n'est pas coloré, mais il modifie le spectre du colorant. La clé quantitative est de conserver la **quantité totale de colorant**, pas la quantité de colorant *libre*.

### Q40
> [!INDICATION]
> Relier l'énergie du photon à sa longueur d'onde. Comparer l'étendue des systèmes d'électrons délocalisés, sans supposer que tout système conjugué est visible à l'œil.

#### Solution
Un photon UV-visible peut porter un électron d'une orbitale occupée à une orbitale vacante : ce sont des **transitions électroniques**. Dans ces molécules, des transitions impliquant les orbitales $\pi$, ou un doublet non liant et une orbitale $\pi^*$, sont possibles.

Le chromophore du bleu de méthylène s'étend sur une grande partie de son squelette conjugué. Cela autorise une absorption d'énergie assez basse pour se situer dans le visible. L'absorption de certaines longueurs d'onde laisse une lumière transmise colorée. Le système conjugué de la caféine existe lui aussi, mais **ses absorptions sont dans l'UV** : une solution pure de caféine n'est donc pas bleue et n'ajoute pas sa propre bande visible à celle du colorant.

### Q41
> [!INDICATION]
> L'absorbance d'une cuve vide de soluté absorbant doit être nulle après correction du blanc. Utiliser ce test pour placer $I$ et $I_0$ dans le logarithme.

#### Solution
Si la transmittance est $I/I_0$, l'absorbance est **$A=-\log_{10}(I/I_0)$**. À longueur d'onde fixée, la loi de Beer-Lambert donne pour plusieurs espèces absorbantes :

$$A(\lambda)=\ell\sum_i\varepsilon_i(\lambda)[i]$$

Avec $\ell$ en cm et les concentrations en $\mathrm{mol\,L^{-1}}$, les coefficients s'expriment en $\mathrm{L\,mol^{-1}\,cm^{-1}}$. Les absorbances s'ajoutent ; les intensités transmises ne s'ajoutent pas de cette manière.

Les conditions utiles sont une lumière suffisamment monochromatique, un milieu homogène peu concentré, non diffusant, et des espèces de spectres propres bien définis. **En présence d'un équilibre, ce sont les concentrations réelles des espèces qui entrent dans la loi** ; l'absorbance n'a aucune raison d'être linéaire en la concentration analytique d'un réactif que l'on ajoute pour déplacer cet équilibre.

### Q42
> [!INDICATION]
> Le bleu de méthylène est cationique. Chercher la partie négative du dipôle de la caféine et les doublets qui ne sont pas rendus indisponibles par la conjugaison.

#### Solution
À pH 6,8, très au-dessus du $\mathrm{p}K_a$ de son acide conjugué, la caféine peut être considérée comme **neutre mais polaire**. Un oxygène carbonylé, de charge partielle négative, est un site raisonnable de rapprochement avec une région positive du colorant. Le doublet non liant de l'azote de type pyridine, N9, constitue aussi un site donneur possible. Les azotes amidés ne présentent pas un doublet aussi disponible.

Une telle **interaction ion–dipôle**, éventuellement accompagnée de contacts entre systèmes conjugués, n'exige pas la formation d'une liaison covalente. Ni une formule de Lewis ni une variation d'absorbance ne prouvent à elles seules lequel de ces contacts domine dans la géométrie réelle.

### Q43
> [!INDICATION]
> La concentration *totale* en bleu de méthylène et la longueur de la cuve restent constantes. Qui est donc responsable d'une variation d'absorbance dans le visible ?

#### Solution
Le tableau suffit à constater qu'à la longueur d'onde de travail l'absorbance **augmente** quand on ajoute du ligand : elle passe de 0,2593 à 0,8419. Comme le volume final et la concentration analytique en colorant sont constants et que la caféine libre n'absorbe pas dans le visible, cette variation traduit le remplacement d'une partie de $\mathrm{BM^+}$ par une **espèce de coefficient d'absorption différent**, $\mathrm{BML^+}$. À cette longueur d'onde, le complexe absorbe davantage.

Le texte décrit une modification limitée du spectre du colorant, compatible avec une association non covalente plutôt qu'avec une transformation profonde du chromophore. C'est une **présomption d'interaction modérée**, pas encore une mesure d'affinité. Les positions des maxima ne se lisant pas dans l'extrait, on ne peut pas chiffrer ou orienter leur déplacement.

### Q44
> [!INDICATION]
> Chercher la plus grande **différence** d'ordonnées entre spectres, pas nécessairement le point le plus haut d'un spectre pris isolément.

#### Solution
La quantité suivie est une différence par rapport au colorant libre. La sensibilité à la complexation est donc proportionnelle à $|\varepsilon_{\rm BML^+}-\varepsilon_{\rm BM^+}|$. Sur le graphique, on peut superposer mentalement les spectres des solutions 1, sans ligand, et 7, la plus riche en ligand. On choisit **une abscisse où leur écart vertical est grand et la mesure d'absorbance fiable**.

Une intersection où les deux espèces absorbent pareil serait un très mauvais choix : y former du complexe ne changerait pas le signal. La plage d'enregistrement 550–750 nm est connue, mais elle ne donne pas à elle seule **la valeur de $\lambda_T$**.

### Q45
> [!INDICATION]
> Écrire seulement deux équations : la loi d'action de masse et le bilan de matière portant sur le bleu de méthylène. Identifier quelle concentration peut être assimilée à sa valeur initiale.

#### Solution
Avec les activités rapportées à $c^\circ$, la constante vaut :

$$K=\frac{c^\circ[\mathrm{BML^+}]}{[\mathrm{BM^+}][\mathrm L]}$$

La préparation maintient $c_{\rm BM^+}=2{,}0\times10^{-5}\ \mathrm{mol\,L^{-1}}$. Dès la solution 2, $c_L=1{,}0\times10^{-3}\ \mathrm{mol\,L^{-1}}$ : même si tout le colorant était complexé, cela consommerait au plus 2 % du ligand. On peut remplacer $[\mathrm L]$ par $c_L$, mais surtout pas $[\mathrm{BM^+}]$ par $c_{\rm BM^+}$.

Posons $u=Kc_L/c^\circ$. Il y a $u$ fois plus de complexe que de colorant libre. Leur somme étant $c_{\rm BM^+}$, la répartition est :

$$\begin{aligned}
[\mathrm{BM^+}]&=\frac{c_{\rm BM^+}}{1+u},\\
[\mathrm{BML^+}]&=\frac{u}{1+u}\,c_{\rm BM^+}.
\end{aligned}$$

Pour $u=0$, tout le colorant est libre ; pour $u$ très grand, sa concentration complexée tend vers la concentration totale. Ces deux limites vérifient les expressions.

### Q46
> [!INDICATION]
> Écrire $A$ avec les deux espèces colorées, puis remplacer la concentration du colorant libre par « total moins complexe ». Reconnaître ce qui s'élimine dans $A-A_0$.

#### Solution
À $\lambda_T$, l'absorbance totale est $\ell(\varepsilon_{\rm BM^+}[\mathrm{BM^+}]+\varepsilon_{\rm BML^+}[\mathrm{BML^+}])$. En utilisant le bilan de Q45, le premier terme fournit à la fois le signal de référence et une correction proportionnelle au complexe :

$$A=A_0+\ell(\varepsilon_{\rm BML^+}-\varepsilon_{\rm BM^+})[\mathrm{BML^+}]$$

Notons $\Delta\varepsilon=\varepsilon_{\rm BML^+}-\varepsilon_{\rm BM^+}$. La différence mesurée vaut $\ell\Delta\varepsilon\,c_{\rm BM^+}u/(1+u)$. Son inverse, pour un ajout non nul de ligand, est donc :

$$\boxed{\frac{1}{A-A_0}=\frac{1}{\ell\Delta\varepsilon\,c_{\rm BM^+}}\left(1+\frac{c^\circ}{Kc_L}\right)}$$

On a une droite en $1/c_L$. Son ordonnée à l'origine correspond à la limite de **très grand** $c_L$, non à la solution sans ligand. Cette dernière a servi à mesurer $A_0$ ; on ne peut pas la placer comme point de la droite des inverses.

### Q47
> [!INDICATION]
> Identifier la pente *et* l'ordonnée à l'origine. Dans quel rapport le coefficient d'absorption inconnu disparaît-il ?

> [!INDICATION]
> Si l'exposant OCR de la pente paraît douteux, vérifier l'ordre de grandeur avec la dilution et l'absorbance de la solution 2.

#### Solution
Dans la relation précédente, si l'ordonnée à l'origine vaut $b$, la pente vaut $m=b c^\circ/K$. Pour lire correctement le coefficient numérique, la solution 2 donne $A-A_0=0{,}1003$, donc une ordonnée proche de 10, pour une abscisse $1/c_L=1000\ \mathrm{L\,mol^{-1}}$. Avec $b=1{,}45$, la pente est bien de l'ordre de $8{,}5\times10^{-3}\ \mathrm{mol\,L^{-1}}$. On emploie le coefficient de la régression, $8{,}59\times10^{-3}$.

$$\boxed{K=\frac{b c^\circ}{m}\simeq 1{,}7\times10^2}$$

La constante thermodynamique est sans dimension. Si l'on écrivait directement un quotient de concentrations, la constante apparente serait $K/c^\circ\simeq170\ \mathrm{L\,mol^{-1}}$. Pour interpréter ce nombre, le demi-remplissage correspond à $u=1$, donc à $c_L=c^\circ/K\simeq5{,}9\ \mathrm{mmol\,L^{-1}}$. **La complexation est appréciable avec un excès millimolaire de ligand, mais il ne s'agit pas d'une fixation de très haute affinité.** C'est cohérent avec l'hypothèse spectrale.

## Extraction de la caféine du thé vert

L'objectif n'est pas d'extraire le plus de matière possible : l'EGCG est précisément l'espèce qu'il faut laisser dans les feuilles. Un bon choix de conditions doit donc être défendu à l'aide de deux rendements.

### Q48
> [!INDICATION]
> Classer les arguments en trois groupes : pénétration dans la matrice, sélectivité pendant l'extraction et séparation du solvant à la sortie.

#### Solution
Le fluide supercritique est assez dense pour solvater des molécules organiques. Par rapport à un liquide usuel, sa faible viscosité et sa diffusivité favorable facilitent la pénétration dans les pores et le transport des solutés hors de la matrice végétale. Sa densité et son pouvoir solvant varient avec la pression et la température ; la proportion de cosolvant donne un réglage supplémentaire.

Après extraction, la détente permet d'éliminer le $\mathrm{CO_2}$ de l'extrait sans évaporer un solvant organique chloré. Il est disponible, ininflammable, et des températures modérées limitent la dégradation des composés thermosensibles. En contrepartie, la compression et l'appareillage haute pression ont un coût.

Enfin, l'intérêt n'est pas seulement technique : à $50\,^\circ\mathrm C$, l'eau extrait **83 % de la caféine mais aussi 92 % de l'EGCG**, et l'éthanol respectivement **21 % et 54 %**. Ni l'un ni l'autre ne privilégie la décaféination avec préservation de la catéchine. Cela motive un fluide **dont on puisse régler la sélectivité**.

### Q49
> [!INDICATION]
> Utiliser le document 3 pour proposer une affinité relative, puis le document 4 pour tenter de la vérifier. Les légendes des trois expériences à un paramètre variable ont un point de fonctionnement commun.

#### Solution
Le critère de Hildebrand indique qu'un soluté se dissout favorablement lorsque son $\delta$ est proche de celui du milieu. On cherche donc un mélange qui minimise l'écart avec **la caféine** sans réduire de la même façon l'écart avec **l'EGCG**. Ce critère guide le choix mais ne remplace pas une mesure d'extraction dans les feuilles.

Sur les figures de rendement, la comparaison utile consiste à suivre à la fois $f_{\rm caf}$, $f_{\rm E}$ et, si $f_{\rm E}$ n'est pas nul, leur rapport $f_{\rm caf}/f_{\rm E}$. Une grande valeur de ce rapport avec un rendement caféine presque nul ne serait pas satisfaisante. La pression accroît la densité du fluide ; chauffer modifie aussi la disponibilité du soluté et les interactions. Il n'existe donc pas de règle « prendre systématiquement la pression et la température les plus fortes ».

Les légendes identifient le réglage de référence commun : **$50\,^\circ\mathrm C$, $400\ \mathrm{bar}$, $7\,\%$ massiques d'eau**. Le débit est fixé à $28{,}08\ \mathrm{kg}$ de $\mathrm{CO_2}$ par kg de thé et par heure, pendant 5 h ; il ne fait pas partie des trois variables comparées. Ce point constitue le **candidat au compromis optimal** déductible du texte. Pour démontrer expérimentalement ce choix, il faudrait lire, aux autres points des figures 4–6, ce qu'on gagne ou perd en caféine et en EGCG. Les légendes seules n'établissent pas ce classement.

### Q50
> [!INDICATION]
> Comparer $\mathrm{CO_2}$, la caféine et les fonctions OH de l'EGCG du point de vue de la polarité. Distinguer un effet sur le fluide d'un effet possible sur les feuilles.

#### Solution
Le $\mathrm{CO_2}$ n'a pas de moment dipolaire permanent, tandis que la caféine est polaire et possède des sites accepteurs de liaison hydrogène. Un peu d'eau **modifie les interactions de solvatation** : le fluide modifié peut devenir plus favorable à la mise en solution de caféine que le fluide sec. C'est cette variation relative de compatibilité que la figure des paramètres $\delta$ doit tester. L'eau peut aussi humidifier et faire gonfler la matrice végétale, facilitant le transfert de caféine au fluide.

Augmenter l'humidité n'est pas automatiquement bénéfique. L'EGCG est un polyphénol à nombreux OH capable d'interagir fortement avec l'eau. Si sa coextraction augmente, le thé s'appauvrit dans l'espèce à conserver. **L'intérêt d'une teneur ajustée en eau est de déplacer un compromis, non de rendre le $\mathrm{CO_2}$ universellement meilleur pour tous les solutés.**

### Q51
> [!INDICATION]
> Déterminer d'abord les stocks initiaux dans un gramme de thé. Multiplier chacun par *son propre* rendement ; pour une quantité restant dans le thé, utiliser le complément à un.

#### Solution
Par gramme de thé, les stocks initiaux sont $32{,}9\ \mathrm{mg}$ de caféine et $122{,}8\ \mathrm{mg}$ d'EGCG. Si la lecture de la figure optimale donne des pourcentages $\eta_{\rm caf}$ et $\eta_{\rm E}$, on pose $f_{\rm caf}=\eta_{\rm caf}/100$ et $f_{\rm E}=\eta_{\rm E}/100$. Pour une masse $m$ exprimée en grammes :

| Grandeur | Caféine | EGCG |
|---|---|---|
| Masse initiale (mg) | $32{,}9m$ | $122{,}8m$ |
| Masse dans l'extrait (mg) | $32{,}9m f_{\rm caf}$ | $122{,}8m f_{\rm E}$ |
| Masse restant dans le thé (mg) | $32{,}9m(1-f_{\rm caf})$ | $122{,}8m(1-f_{\rm E})$ |

Sur la base de comparaison de **30 g de thé**, les stocks valent respectivement $0{,}987\ \mathrm g$ et $3{,}684\ \mathrm g$. **Les quantités obtenues dans l'extrait sont donc $0{,}987f_{\rm caf}$ g et $3{,}684f_{\rm E}$ g.** Le document 5 indique 30 g pour les essais classiques ; le résultat par gramme reste valable indépendamment de la taille de l'essai supercritique.

> [!PIEGE]
> Les seuls rendements chiffrés conservés dans le texte sont ceux de l'eau et de l'éthanol à 1 bar. Les appliquer aux stocks ci-dessus ne donnerait pas le bilan du procédé supercritique. Il manque ses deux ordonnées de rendement pour achever le calcul.

## Bilan

Trois méthodes se réemploient au-delà de ce sujet :

- **Cartographier les atomes avant de nommer la réaction.** Dans l'allylation de Q13 comme dans la réaction de Q19, repérer l'extrémité qui construit C–C et celle qui reçoit le doublet ou le proton empêche de dessiner le mauvais régioisomère. La stéréochimie se traite ensuite, à connectivité fixée.
- **Choisir un état de référence commun.** La même vapeur permet de comparer deux cristaux ; le colorant sans ligand permet d'isoler optiquement la fraction complexée. Dans les deux cas, une soustraction élimine la grandeur inconnue commune.
- **Vérifier ce qu'une mesure identifie réellement.** Une pente en $1000/T$ comporte un facteur 1000 ; un diagramme de prédominance ne signifie pas absence totale de l'espèce minoritaire ; une sélectivité d'extraction ne donne pas à elle seule les deux masses extraites.

Pour reprendre le sujet sur papier, les pièces les plus utiles à rétablir sont les structures stéréographiques initiales, le schéma **6 → 9**, le cycle D, la perspective du document H, les droites de sublimation, la projection de maille et les courbes de rendement.
