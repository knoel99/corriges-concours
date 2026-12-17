# ENS de Lyon Second concours — Chimie 2012 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Le thème « Le brome » relie quatre domaines de la chimie dans une épreuve de trois heures, calculatrice autorisée. Les 57 questions alternent des réponses courtes et des raisonnements qui réutilisent les résultats précédents. Le repère d’origine est indiqué au début de chaque solution.

- **I — Généralités sur le brome.** Configuration électronique, état physique des dihalogènes et structures de Lewis. Les questions sur le groupe et les états physiques sont rapidement accessibles.
- **II — Le brome en solution.** Le diagramme potentiel-pH mobilise les demi-équations redox et la loi de Nernst. Le titrage mobilise surtout la stœchiométrie et les produits de solubilité.
- **III — Le brome à l’état condensé.** Les demi-équations de l’électrolyse servent à compléter la figure de la dernière page. La cristallographie mène de la maille NaCl à un calcul de population à l’équilibre.
- **IV — En chimie organique.** La partie étudie la substitution radicalaire, l’addition sur une liaison double et le couplage catalysé. La stéréochimie du but-2-ène mérite un schéma au brouillon.

À titre de repère, on peut consacrer 20 minutes à la partie I, puis 50 minutes à chacune des trois autres parties, en gardant 10 minutes pour vérifier les bilans et compléter le document réponse. En cas de blocage sur la construction du diagramme ou la statistique des défauts, les sous-parties de précipitation et de réactivité organique restent accessibles.

## I — Généralités sur le brome

La configuration de valence permet de situer l’élément dans le tableau périodique. Dans les molécules, distinguer le nombre d’oxydation, obtenu en attribuant les électrons de liaison à l’atome le plus électronégatif, et la charge formelle, obtenue en partageant chaque doublet liant.

## I.A — L’élément brome

**Rappel de cours.** Une sous-couche $s$ contient une orbitale, une sous-couche $p$ en contient trois et une sous-couche $d$ en contient cinq. Dans les orbitales de même énergie, on occupe d’abord chaque orbitale avec un électron avant de former les paires.

### Q1

> [!INDICATION]
> Partir du numéro atomique et remplir les sous-couches par ordre de remplissage. Abréger les couches internes avec le gaz noble précédent.

#### Solution

**I.A.1.** L’atome neutre de brome, de numéro atomique 35, possède 35 électrons. Sa configuration fondamentale est **$[\mathrm{Ar}]\,3d^{10}\,4s^2\,4p^5$**.

La somme des exposants du cœur argon et des sous-couches qui suivent donne $18+10+2+5$, soit 35. Ce comptage contrôle la configuration, notamment lorsque l’ordre de remplissage place $4s$ avant $3d$.

### Q2

> [!INDICATION]
> Repérer le nombre d’électrons de valence, puis situer la sous-couche en cours de remplissage dans le tableau périodique.

#### Solution

**I.A.2.** La configuration de valence $4s^24p^5$ place le brome dans le **groupe 17 (VIIA), celui des halogènes**, et dans la quatrième période.

### Q3

> [!INDICATION]
> Se demander ce que mesure la masse molaire pour un échantillon naturel contenant deux sortes de noyaux de même numéro atomique.

#### Solution

**I.A.3.** Le brome naturel est un mélange de deux isotopes stables, $\mathrm{{}^{79}Br}$ et $\mathrm{{}^{81}Br}$, en proportions voisines. Sa masse molaire est la moyenne des masses molaires isotopiques pondérée par leurs abondances. Pour une fraction isotopique $x$ de $\mathrm{{}^{79}Br}$, on a

$$M(\mathrm{Br})=xM(\mathrm{{}^{79}Br})+(1-x)M(\mathrm{{}^{81}Br})$$

**Cette moyenne vaut environ $79{,}9\ \mathrm{g\,mol^{-1}}$.** Les nombres 79 et 81 comptent des nucléons.

Dans cette moyenne, les deux fractions molaires ont une somme égale à 1. La masse molaire élémentaire est donc comprise entre celles des deux isotopes. Les masses des isotopes eux-mêmes tiennent compte de l’énergie de liaison des noyaux.

### Q4

> [!INDICATION]
> Tracer un axe d’énergie vertical. Donner autant de cases à chaque sous-couche qu’elle contient d’orbitales, puis les remplir selon la règle de Hund.

> [!INDICATION]
> Pour chaque orbitale $p$, repérer l’axe portant les lobes et le plan perpendiculaire qui contient le noyau.

#### Solution

**I.A.4.** Dans le modèle de l’atome isolé, les trois orbitales $4p$ sont dégénérées et au-dessus de $4s$. La répartition en cases quantiques suit la règle de Hund et respecte le principe de Pauli.

```text
Énergie ↑
        │  4px [↑↓]    4py [↑↓]    4pz [↑ ]
        │
        │  4s  [↑↓]
```

L’orbitale **$4s$ est sphérique**. Chaque orbitale **$4p$ possède deux lobes de phases opposées**, alignés sur l’un des trois axes $x,y,z$. Le plan nodal angulaire est le plan passant par le noyau et perpendiculaire à cet axe.

```text
4s (coupe)     4p selon son axe
   ( ○ )         (−) • (+)
```

Les signes des lobes désignent la phase de la fonction d’onde. La densité de probabilité est positive de part et d’autre et s’annule dans le plan nodal. La direction choisie pour la case contenant l’électron célibataire est arbitraire dans la représentation de l’atome isolé.

## I.B — Le dibrome

### Q5

> [!INDICATION]
> Identifier les interactions qui subsistent entre molécules homonucléaires apolaires. Relier leur intensité à la cohésion du liquide ou du solide.

#### Solution

**I.B.1.** Dans les conditions normales, **$\mathrm{Cl_2}$ est gazeux, $\mathrm{Br_2}$ liquide et $\mathrm{I_2}$ solide**. Ces molécules homonucléaires sont apolaires. Les interactions de dispersion de London augmentent avec la polarisabilité du nuage électronique, donc de $\mathrm{Cl_2}$ à $\mathrm{I_2}$. La cohésion des phases condensées et les températures de changement d’état augmentent en conséquence.

> [!METHODE]
> Pour comparer des changements d’état, raisonner sur les interactions entre molécules. La liaison entre les deux atomes du dihalogène subsiste lors de la fusion ou de la vaporisation.

### Q6

> [!INDICATION]
> Suivre la taille du nuage électronique le long de la colonne. Chercher dans quel sens le nuage se déforme le plus facilement.

#### Solution

**I.B.2.** Pour les halogènes usuels, l’ordre croissant de polarisabilité est **$\mathrm{F}<\mathrm{Cl}<\mathrm{Br}<\mathrm{I}$**.

En descendant la colonne, le nuage de valence est plus étendu et se déforme plus facilement sous l’action d’un champ électrique.

L’astate se place au-delà de l’iode dans cette tendance.

## I.C — Molécules bromées

**Rappel de cours.** Dans $AX_mE_n$, on compte $m$ directions de liaison et $n$ doublets libres autour de l’atome de référence. La forme moléculaire est définie par les positions des atomes. Les doublets libres interviennent dans la répartition des domaines électroniques.

### Q7

> [!INDICATION]
> Compter les électrons de valence en tenant compte de la charge, puis construire le squelette et placer les doublets restants.

> [!INDICATION]
> Déterminer la géométrie à partir des domaines électroniques autour de l’atome central. Calculer à part le nombre d’oxydation du brome.

#### Solution

**I.C.1.** Dans le tableau, DL désigne un doublet libre. Le modèle VSEPR compte une liaison multiple comme un seul domaine.

| Espèce | Nombre d’oxydation de Br | Structure de Lewis | VSEPR | Géométrie |
| --- | --- | --- | --- | --- |
| $\mathrm{BrO^-}$ | **$+\mathrm{I}$** | Br–O⁻, trois DL sur chacun des deux atomes | $AX_1E_3$ si Br sert de référence | Linéaire, car diatomique |
| $\mathrm{BrF_5}$ | **$+\mathrm{V}$** | Cinq liaisons simples Br–F, un DL sur Br, trois sur chaque F | $AX_5E_1$ | Pyramide à base carrée, un F au sommet et le DL à la position opposée |
| $\mathrm{PBr_3}$ | **$-\mathrm{I}$** | Trois liaisons simples P–Br, un DL sur P, trois sur chaque Br | $AX_3E_1$ autour de P | Pyramide trigonale, les trois Br forment la base |
| $\mathrm{BrO_4^-}$ | **$+\mathrm{VII}$** | Trois liaisons Br=O et une liaison Br–O⁻, aucun DL sur Br. Deux DL sur chaque O doublement lié, trois sur O⁻. Quatre formes mésomères équivalentes | $AX_4$ | Tétraèdre, Br au centre et O aux sommets |

Pour vérifier les nombres d’oxydation, la somme doit redonner la charge de l’espèce. Dans $\mathrm{BrO_4^-}$, quatre oxygènes au degré $-\mathrm{II}$ donnent une contribution totale de $-8$ et le brome complète jusqu’à $-1$. Pour VSEPR, les quatre directions Br–O restent équivalentes malgré le choix d’une seule forme mésomère pour écrire Lewis.

## II — Le brome en solution

Le diagramme prévoit les espèces thermodynamiquement favorisées à un potentiel et un pH donnés. Pour la précipitation, on passe d’un raisonnement sur les concentrations en solution à un bilan des quantités de matière à l’équivalence.

## II.A — Diagramme E-pH

**Rappel de cours.** Pour une demi-équation de réduction qui consomme $m$ protons et $n$ électrons, la pente de la frontière vaut $-mb/n$ si les activités des autres espèces dissoutes sont fixées. Quand on additionne des demi-équations, on additionne leurs enthalpies libres standard, ce qui revient à pondérer les potentiels par le nombre d’électrons transférés.

### Q8

> [!INDICATION]
> Écrire les demi-équations dans le sens de la réduction. Équilibrer l’oxygène avec l’eau, l’hydrogène avec les protons, puis les charges avec les électrons.

> [!INDICATION]
> Dans la loi de Nernst, remplacer les activités des espèces bromées par la valeur de tracé. Le nombre de protons échangés fixe la dépendance en pH.

#### Solution

**II.A.1.** Le bromate $\mathrm{BrO_3^-}$ contient du brome au degré $+\mathrm{V}$. À $298\ \mathrm K$, on note $b$ le facteur décimal de Nernst. On assimile les activités des espèces bromées dissoutes sur les frontières à $0{,}10$ et celle de l’eau à 1.

$$b=\frac{RT\ln 10}{F}$$

$$b\simeq0{,}05916\ \mathrm V$$

Pour le couple $\mathrm{Br_2/Br^-}$, la réduction s’écrit

$$\mathrm{Br_2}+2\mathrm e^-\rightleftharpoons 2\mathrm{Br^-}$$

$$E=1{,}08+\frac b2\log_{10}\!\left(\frac{a(\mathrm{Br_2})}{a(\mathrm{Br^-})^2}\right)$$

$$\boxed{E_{\mathrm{Br_2/Br^-}}\simeq1{,}110\ \mathrm V}$$

La demi-équation de réduction vers le dibrome est

$$2\mathrm{BrO_3^-}+12\mathrm H^++10\mathrm e^-\rightleftharpoons\mathrm{Br_2}+6\mathrm{H_2O}$$

$$E=1{,}50+\frac b{10}\log_{10}\!\left(\frac{a(\mathrm{BrO_3^-})^2a(\mathrm H^+)^{12}}{a(\mathrm{Br_2})}\right)$$

$$\boxed{E_{\mathrm{BrO_3^-/Br_2}}\simeq(1{,}494-0{,}0710\,\mathrm{pH})\ \mathrm V}$$

Les potentiels sont rapportés à l’électrode standard à hydrogène (ESH).

Dans la première demi-équation, le rapport d’activités vaut 10 parce qu’une activité de dibrome est divisée par le carré de l’activité du bromure. Dans la seconde, le rapport des activités bromées vaut $0{,}10$. Les douze protons introduisent le facteur $-12\,\mathrm{pH}$ dans le logarithme, qui est ensuite multiplié par $b/10$.

### Q9

> [!INDICATION]
> Placer l’oxydant et le réducteur de part et d’autre de chaque droite. Chercher pour quels pH les deux contraintes sur le potentiel du dibrome peuvent être vérifiées ensemble.

#### Solution

**II.A.2.** Le domaine du dibrome exige un potentiel au-dessus de la frontière $\mathrm{Br_2/Br^-}$ et au-dessous de la frontière $\mathrm{BrO_3^-/Br_2}$. Ces droites se coupent à

$$\mathrm{pH}_*=\frac{(1{,}50-1{,}08)\,\mathrm V-3b/5}{6b/5}$$

$$\boxed{\mathrm{pH}_*\simeq5{,}42}$$

**Sous ce pH, le dibrome possède un domaine de prédominance. Au-dessus, il se dismute**, selon le bilan du système simplifié

$$3\mathrm{Br_2}+3\mathrm{H_2O}\longrightarrow\mathrm{BrO_3^-}+5\mathrm{Br^-}+6\mathrm H^+$$

> [!METHODE]
> La présence d’un domaine se vérifie par un intervalle de potentiel admissible. Si les bornes s’inversent, combiner les demi-équations dans le sens qui consomme l’espèce intermédiaire.

### Q10

> [!INDICATION]
> Combiner les deux réductions de Q8 de façon à éliminer le dibrome. Convertir les potentiels standard en enthalpies libres avant de les additionner.

> [!INDICATION]
> Tracer d’abord les trois droites au voisinage de leur intersection. Pour chaque branche, vérifier si une troisième espèce prédomine.

#### Solution

**II.A.3.** La réduction directe du bromate s’écrit

$$\mathrm{BrO_3^-}+6\mathrm H^++6\mathrm e^-\rightleftharpoons\mathrm{Br^-}+3\mathrm{H_2O}$$

Pour une mole de bromate, sa réduction en dibrome transfère cinq moles d’électrons, et la réduction du dibrome ainsi produit en bromure en transfère une. L’additivité des enthalpies libres standard donne

$$E^\circ_{\mathrm{BrO_3^-/Br^-}}=\frac{5E^\circ_{\mathrm{BrO_3^-/Br_2}}+E^\circ_{\mathrm{Br_2/Br^-}}}{6}$$

$$E^\circ_{\mathrm{BrO_3^-/Br^-}}=1{,}43\ \mathrm V$$

Les activités du bromate et du bromure sont égales sur la frontière. La loi de Nernst donne alors

$$\boxed{E_{\mathrm{BrO_3^-/Br^-}}\simeq(1{,}430-0{,}05916\,\mathrm{pH})\ \mathrm V}$$

Cette droite est une frontière effective pour $\mathrm{pH}>\mathrm{pH}_*$. À gauche, les deux frontières de Q8 encadrent le domaine du dibrome. À droite, le bromate prédomine au-dessus de la droite et le bromure au-dessous.

```text
E (V/ESH)
   ↑              BrO₃⁻
   │╲
   │  ╲  Br₂
   │    ╲
   │      ╲
   │        ╲
   │──────────●       E du point triple ≈ 1,110 V
   │            ╲
   │  Br⁻         ╲
   │                ╲
   └──────────┴──────────────────→ pH
   0         5,42
```

Le passage à la frontière effective se vérifie par le raisonnement suivant. À gauche du point triple, le potentiel d’équilibre direct entre bromate et bromure se trouve dans l’intervalle où le dibrome est favorisé. À droite du point triple, cet intervalle a disparu. Le segment oblique de gauche part de $1{,}494\ \mathrm V$ à pH 0. La frontière oblique de droite atteint environ $0{,}602\ \mathrm V$ à pH 14.

### Q11

> [!INDICATION]
> Penser à un oxacide du brome qui se forme au contact de l’eau. Quel ion sa déprotonation produit-elle en milieu basique ?

#### Solution

**II.A.4.** En milieu basique apparaît **l’ion hypobromite $\mathrm{BrO^-}$**, où le brome est au degré $+\mathrm I$. C’est la base conjuguée de l’acide hypobromeux $\mathrm{HBrO}$.

### Q12

> [!INDICATION]
> Écrire l’équilibre acide-base du degré d’oxydation ajouté. Dans les demi-équations qui font intervenir les deux formes, compter les protons pour déterminer les pentes.

> [!INDICATION]
> Pour savoir si une espèce a un domaine d’équilibre, comparer ses frontières formelles à celles déjà tracées. La possibilité d’observer un intermédiaire relève aussi de la cinétique.

#### Solution

**II.A.5.** Le couple acide-base $\mathrm{HBrO/BrO^-}$ introduit une limite de spéciation du brome au degré $+\mathrm I$ à $\mathrm{pH}=pK_a$ pour des activités égales. Les frontières redox faisant intervenir ce degré changent de pente lors de la déprotonation.

En milieu acide, la frontière formelle $\mathrm{HBrO/Br_2}$ est donnée par la réduction suivante et la loi de Nernst.

$$2\mathrm{HBrO}+2\mathrm H^++2\mathrm e^-\rightleftharpoons\mathrm{Br_2}+2\mathrm{H_2O}$$

$$E_{\mathrm{HBrO/Br_2}}=1{,}60\ \mathrm V-b/2-b\,\mathrm{pH}$$

Pour $0\le\mathrm{pH}\le\mathrm{pH}_*$, cette droite est au-dessus de celle de $\mathrm{BrO_3^-/Br_2}$. Le bromate prend donc le dessus avant que $\mathrm{HBrO}$ puisse prédominer.

Pour $\mathrm{pH}_*<\mathrm{pH}<pK_a$, on compare à la frontière entre bromate et bromure. En combinant les couples $\mathrm{HBrO/Br_2}$ et $\mathrm{Br_2/Br^-}$, puis en considérant la déprotonation de $\mathrm{HBrO}$, on obtient les droites formelles

$$E_{\mathrm{HBrO/Br^-}}=1{,}34\ \mathrm V-\frac b2\,\mathrm{pH}$$

$$E_{\mathrm{BrO^-/Br^-}}=1{,}34\ \mathrm V+\frac b2pK_a-b\,\mathrm{pH}$$

Ces droites se situent au-dessus de la frontière $\mathrm{BrO_3^-/Br^-}$ dans leurs intervalles respectifs au-delà de $\mathrm{pH}_*$, car $pK_a$ de l’acide hypobromeux est voisin de 8,7. **En tenant compte du bromate, les domaines d’équilibre de Q10 subsistent. Le degré $+\mathrm I$ figure sur un tracé de frontières formelles et peut être observé transitoirement.**

Pour décrire l’évolution à court terme, on peut tracer le diagramme restreint aux degrés $-\mathrm I$, $0$ et $+\mathrm I$. À droite de la verticale de déprotonation, le domaine de l’hypobromite est au-dessus de la frontière formelle $\mathrm{BrO^-/Br^-}$.

Dans ce diagramme restreint, le dibrome possède un domaine entre ses deux frontières jusqu’à l’intersection des droites $\mathrm{Br_2/Br^-}$ et $\mathrm{HBrO/Br_2}$. La valeur correspondante est

$$\mathrm{pH}_{\mathrm{int}}=\frac{(1{,}60-1{,}08)\ \mathrm V}{b}-1$$

Elle vaut environ 7,79. Entre ce pH et $pK_a$, la frontière pertinente du tracé restreint est celle entre l’acide hypobromeux et le bromure.

On peut vérifier directement la dismutation de l’hypobromite. Au-dessus de $pK_a$, les deux demi-équations formelles qui encadreraient le degré $+\mathrm I$ sont

$$\mathrm{BrO^-}+2\mathrm H^++2\mathrm e^-\rightleftharpoons\mathrm{Br^-}+\mathrm{H_2O}$$

$$\mathrm{BrO_3^-}+4\mathrm H^++4\mathrm e^-\rightleftharpoons\mathrm{BrO^-}+2\mathrm{H_2O}$$

La seconde a la même pente que la première. Le potentiel de la frontière $\mathrm{BrO_3^-/Br^-}$ est la moyenne des deux potentiels pondérée par quatre et deux électrons. Avec l’expression obtenue pour $\mathrm{BrO^-/Br^-}$, la différence entre les deux frontières du degré $+\mathrm I$ vaut

$$E_{\mathrm{BrO^-/Br^-}}-E_{\mathrm{BrO_3^-/BrO^-}}=\frac{3b}{4}\,pK_a-0{,}135\ \mathrm V$$

Elle est positive dès que $pK_a$ dépasse environ $3{,}04$. La dismutation est donc favorable avec le $pK_a$ usuel de l’acide hypobromeux. La valeur de ce $pK_a$ n’est pas fournie par l’annexe et la formule permet de conserver le raisonnement sous forme paramétrée.

### Q13

> [!INDICATION]
> Établir le bilan de dismutation dans une solution contenant des ions hydroxyde, puis examiner le devenir du produit qui contient du brome au degré intermédiaire.

#### Solution

**II.A.6.** Tant que le milieu reste basique, le dibrome donne d’abord du bromure et de l’hypobromite par dismutation.

$$\boxed{\mathrm{Br_2}+2\mathrm{OH^-}\longrightarrow\mathrm{Br^-}+\mathrm{BrO^-}+\mathrm{H_2O}}$$

L’hypobromite peut ensuite se dismuter, réaction favorisée cinétiquement par le chauffage.

$$3\mathrm{BrO^-}\longrightarrow 2\mathrm{Br^-}+\mathrm{BrO_3^-}$$

Le bilan à l’équilibre en milieu basique s’obtient en additionnant les deux étapes avec leurs coefficients.

$$\boxed{3\mathrm{Br_2}+6\mathrm{OH^-}\longrightarrow 5\mathrm{Br^-}+\mathrm{BrO_3^-}+3\mathrm{H_2O}}$$

> [!PIEGE]
> Préciser le temps d’observation et les conditions du milieu. Une équation peut décrire les produits immédiatement formés tandis qu’une autre décrit le bilan après évolution.

## II.B — Précipitation

**Rappel de cours.** Pour le solide $\mathrm{AgX(s)}$, le produit ionique vaut $a(\mathrm{Ag^+})a(\mathrm{X^-})$. En présence du précipité à l’équilibre, ce produit vaut $K_s$. En titrage, un ion argent consommé correspond à un ion halogénure précipité.

### Q14

> [!INDICATION]
> Associer les deux ions monovalents dans la proportion qui donne un solide électriquement neutre.

#### Solution

**II.B.1.** Les ions argent(I) et bromure précipitent dans un rapport stœchiométrique de un pour un.

$$\boxed{\mathrm{Ag^+(aq)}+\mathrm{Br^-(aq)}\longrightarrow\mathrm{AgBr(s)}}$$

### Q15

> [!INDICATION]
> Convertir la masse de nitrate d’argent en quantité d’ions argent. Utiliser la stœchiométrie de Q14 pour déterminer le réactif en excès.

> [!INDICATION]
> Évaluer l’ordre de grandeur de l’argent libre qui peut rester à l’équilibre grâce au produit de solubilité.

#### Solution

**II.B.2.** La quantité d’argent apportée, avec $M(\mathrm{AgNO_3})\simeq169{,}87\ \mathrm{g\,mol^{-1}}$, vaut

$$n_0(\mathrm{Ag^+})=\frac{m(\mathrm{AgNO_3})}{M(\mathrm{AgNO_3})}$$

$$n_0(\mathrm{Ag^+})\simeq0{,}400\ \mathrm{mol}$$

Le bromure est en excès. Le faible produit de solubilité de $\mathrm{AgBr}$ rend négligeable la quantité d’argent qui reste dissoute devant l’excès de bromure. Avec un volume final assimilé à $0{,}100\ \mathrm L$,

$$c(\mathrm{Br^-})\simeq\frac{n_0(\mathrm{Br^-})-n_0(\mathrm{Ag^+})}{V}$$

$$\boxed{c(\mathrm{Br^-})\simeq1{,}00\ \mathrm{mol\,L^{-1}}}$$

La teneur massique $c(\mathrm{Br^-})M(\mathrm{Br})$ est d’environ **$80\ \mathrm{g\,L^{-1}}$ de bromure**.

On peut contrôler l’approximation en posant $c^\circ=1\ \mathrm{mol\,L^{-1}}$. Dans le modèle des concentrations assimilées aux activités, on estime

$$c(\mathrm{Ag^+})=\frac{K_s(\mathrm{AgBr})(c^\circ)^2}{c(\mathrm{Br^-})}$$

On trouve environ $5\times10^{-13}\ \mathrm{mol\,L^{-1}}$ d’argent libre. La solution est très concentrée et cette valeur constitue un ordre de grandeur dans le modèle idéal. La teneur résiduelle en bromure est gouvernée par le bilan stœchiométrique.

### Q16

> [!INDICATION]
> Identifier l’ion dont on peut retrouver la quantité à partir du volume d’une solution d’argent de titre connu.

#### Solution

**II.B.3.** Cette précipitation sert au **dosage argentométrique des ions bromure**, par une solution étalon d’argent(I) dont on repère l’équivalence, par exemple par potentiométrie.

### Q17

> [!INDICATION]
> À activités voisines des deux halogénures, comparer la quantité d’argent libre nécessaire pour atteindre chacun des deux produits de solubilité.

> [!INDICATION]
> Calculer les quantités dans la prise d’essai avec $n=cV$. Le second volume est compté depuis le début du titrage.

#### Solution

**II.B.4.** À $298\ \mathrm K$, $K_s(\mathrm{AgBr})$ est environ 300 fois plus petit que $K_s(\mathrm{AgCl})$. Aux concentrations initiales égales, le bromure d’argent précipite en premier. On associe au premier saut l’équivalence du bromure et au second l’équivalence cumulée des deux halogénures.

$$V_{E1}=\frac{c_{\mathrm{Br^-}}V_0}{c_{\mathrm{Ag^+}}}$$

$$\boxed{V_{E1}=0{,}0300\ \mathrm{mL}}$$

$$V_{E2}=\frac{(c_{\mathrm{Br^-}}+c_{\mathrm{Cl^-}})V_0}{c_{\mathrm{Ag^+}}}$$

$$\boxed{V_{E2}=0{,}0600\ \mathrm{mL}}$$

Les valeurs mesurées annoncées sont de l’ordre de cent fois ces volumes. Avec les concentrations initiales centimolaires du sujet, des volumes théoriques de $3{,}00$ et $6{,}00\ \mathrm{mL}$ correspondraient à un titrant à $0{,}0100\ \mathrm{mol\,L^{-1}}$.

Au tout début, l’activité d’argent nécessaire pour précipiter le chlorure est donnée par $K_s(\mathrm{AgCl})/a(\mathrm{Cl^-})$. À l’approche du premier saut, l’activité du bromure a beaucoup diminué et les deux précipitations peuvent se recouvrir. Les volumes théoriques calculés sont les volumes stœchiométriques. Avant de comparer des écarts de l’ordre du pour mille, on vérifie l’échelle des volumes, ici incompatible avec les concentrations imprimées.

### Q18

> [!INDICATION]
> Calculer la variation relative de chaque volume et l’exprimer dans la même unité que la répétabilité.

#### Solution

**II.B.5.** En présence d’acide chlorhydrique, le premier volume diminue de $0{,}45\ \mathrm{mL}$, soit environ **13 %**, largement au-delà de la répétabilité de 3 ‰ annoncée. Le second augmente de $0{,}02\ \mathrm{mL}$, soit environ **3,3 ‰**, un écart de l’ordre de cette répétabilité. L’acidification rapproche les volumes mesurés des valeurs $3{,}00$ et $6{,}00\ \mathrm{mL}$ de l’hypothèse centimolaire pour le titrant. Avec le titrant indiqué, l’écart d’ordre de grandeur demeure.

> [!METHODE]
> Comparer une variation relative à une répétabilité exprimée dans la même unité. Pour juger la cohérence du dosage, utiliser aussi la concentration du titrant et la stœchiométrie.

### Q19

> [!INDICATION]
> Inventorier les espèces apportées par l’acide chlorhydrique. À l’apparition du second précipité, chercher une relation entre les activités des deux halogénures.

#### Solution

**II.B.6.** L’acide chlorhydrique apporte du chlorure. Pour un même volume de prise, cet apport augmente le besoin total en argent(I) et laisse inchangée la quantité de bromure à titrer. Lorsque les deux précipités coexistent, leurs produits de solubilité imposent

$$\frac{a(\mathrm{Br^-})}{a(\mathrm{Cl^-})}=\frac{K_s(\mathrm{AgBr})}{K_s(\mathrm{AgCl})}$$

Davantage de chlorure permet donc à $\mathrm{AgCl}$ d’apparaître alors qu’il reste davantage de bromure en solution. Ce recouvrement peut déplacer le premier saut repéré par potentiométrie. **Une modification du repérage du premier saut est compatible avec la quasi-constance du second volume.** La quantité d’acide et les courbes de titrage seraient nécessaires pour chiffrer l’effet.

Le rapport des produits de solubilité vaut environ $3{,}34\times10^{-3}$. Cela fixe la fraction d’activité de bromure encore présente, rapportée à celle du chlorure, au moment de la coexistence des solides. La comparaison des deux volumes de Q18 fait donc intervenir deux choses, la quantité totale d’halogénures et la forme des sauts sur la courbe de potentiel.

### Q20

> [!INDICATION]
> Conserver la quantité de matière de la prise d’essai. Déterminer le nouveau volume puis convertir la concentration obtenue en masse par litre.

#### Solution

**II.B.7.** La quantité de bromure apportée est conservée lors de la dilution. Le volume de solution testé est la somme des volumes de la prise d’essai et de l’eau ajoutée. Avec $c_0$ la concentration initiale et $V_0$ le volume de la prise d’essai, la concentration massique au seuil retenu est

$$\gamma_{\min}=\frac{c_0 V_0 M(\mathrm{Br})}{V_0+V_{\mathrm{eau}}}$$

$$\boxed{\gamma_{\min}\simeq1{,}2\times10^{-2}\ \mathrm{g\,L^{-1}}}$$

> [!PIEGE]
> Le seuil de 5 ‰ sert de critère expérimental pour choisir la dilution. L’expression de la concentration massique est le quotient de la masse de bromure conservée par le volume total.

### Q21

> [!INDICATION]
> Chercher une électrode dont le potentiel suit l’activité des ions apportés par le titrant. Prévoir une seconde électrode de potentiel stable.

#### Solution

**II.B.8.** On mesure la différence de potentiel entre **une électrode indicatrice d’argent et une électrode de référence à potentiel constant**, par exemple Ag/AgCl à double jonction et pont externe de nitrate de potassium. Le potentiel indicateur dépend de l’activité de l’argent(I) libre selon

$$E_{\mathrm{Ag}}=E^\circ_{\mathrm{Ag^+/Ag}}+b\log_{10}a(\mathrm{Ag^+})$$

Cette activité varie fortement au voisinage des équivalences. Le pont externe au nitrate évite l’apport d’ions chlorure par la référence.

> [!METHODE]
> Pour un titrage par précipitation, l’ion suivi par l’électrode peut être celui du titrant. À l’équivalence, son activité libre change rapidement.

## III — Le brome à l’état condensé

On étudie d’abord les deux compartiments d’une cellule chlore-soude. Puis on décrit le cristal $\mathrm{AgBr}$ issu d’une précipitation. La géométrie donne les sites disponibles et la thermodynamique détermine leur occupation.

## III.A — Corps pur

### Q22

> [!INDICATION]
> Identifier dans la saumure l’espèce susceptible de céder des électrons à l’anode. À la cathode, examiner quelle espèce du milieu aqueux peut capter les électrons.

#### Solution

**III.A.1.** À l’anode, les ions chlorure de la saumure sont oxydés.

$$\boxed{2\mathrm{Cl^-}\longrightarrow\mathrm{Cl_2(g)}+2\mathrm e^-}$$

À la cathode, l’eau est réduite.

$$\boxed{2\mathrm{H_2O}+2\mathrm e^-\longrightarrow\mathrm{H_2(g)}+2\mathrm{OH^-}}$$

### Q23

> [!INDICATION]
> Associer les flèches ascendantes aux demi-équations de Q22. Pour chaque sortie liquide, partir de l’alimentation correspondante et suivre ce qui a été consommé ou formé.

#### Solution

**III.A.2.** Les produits gazeux sont indiqués au-dessus de leur électrode. Les sorties liquides s’identifient en suivant les flèches depuis chaque alimentation.

| Case de la figure 1 | À inscrire |
| --- | --- |
| Gaz au-dessus de l’anode, à gauche | **Dichlore $\mathrm{Cl_2}$** |
| Gaz au-dessus de la cathode, à droite | **Dihydrogène $\mathrm{H_2}$** |
| Sortie liquide en bas à gauche, côté anode | **Saumure appauvrie en chlorure de sodium** |
| Sortie liquide à droite, vers le haut, côté cathode | **Solution d’hydroxyde de sodium plus concentrée** |

### Q24

> [!INDICATION]
> Faire un bilan de charges dans chaque compartiment. Identifier le porteur de charge qui peut passer à travers la membrane.

#### Solution

**III.A.3.** Les ions **$\mathrm{Na^+}$ migrent du compartiment anodique vers le compartiment cathodique** à travers la membrane. Cette migration compense la consommation de $\mathrm{Cl^-}$ à l’anode et la production de $\mathrm{OH^-}$ à la cathode, tout en assurant le courant ionique. La membrane retient les anions dans leurs compartiments. Elle limite ainsi le contact du dichlore avec les hydroxydes et la formation d’hypochlorite.

Au bilan électrique de l’anode, retirer un ion chlorure laisse un excès relatif de charges positives. À la cathode, la production d’un ion hydroxyde appelle une charge positive. Un ion sodium qui traverse la membrane répond à ces deux bilans. Le contact entre le dichlore et la soude conduirait à la réaction parasite suivante.

$$\mathrm{Cl_2}+2\mathrm{OH^-}\longrightarrow\mathrm{Cl^-}+\mathrm{ClO^-}+\mathrm{H_2O}$$

### Q25

> [!INDICATION]
> Écrire la réduction du dichlore et l’oxydation des bromures avec le même nombre d’électrons, puis sommer.

#### Solution

**III.A.4.** Le dichlore est l’oxydant et le bromure le réducteur. Le potentiel standard du couple $\mathrm{Cl_2/Cl^-}$, voisin de $1{,}36\ \mathrm V$, est supérieur à celui du couple $\mathrm{Br_2/Br^-}$.

$$\boxed{\mathrm{Cl_2}+2\mathrm{Br^-}\longrightarrow2\mathrm{Cl^-}+\mathrm{Br_2}}$$

### Q26

> [!INDICATION]
> Établir le potentiel du couple du dioxygène au pH de la saumure et le comparer au couple impliquant le dibrome. Penser aussi à la vitesse de réaction.

#### Solution

**III.A.5.** Pour une pression partielle de dioxygène de $1\ \mathrm{bar}$, le potentiel du couple $\mathrm{O_2/H_2O}$ à $298\ \mathrm K$ varie avec le pH selon

$$E_{\mathrm{O_2/H_2O}}\simeq(1{,}23-0{,}05916\,\mathrm{pH})\ \mathrm V$$

Dans une saumure voisine de la neutralité, il vaut environ $0{,}82\ \mathrm V$ à pH 7, contre $1{,}11\ \mathrm V$ pour le couple $\mathrm{Br_2/Br^-}$ de Q8. **Le dioxygène est alors trop peu oxydant pour produire du dibrome en quantité appréciable.** À la convention de tracé de Q8, il faudrait un pH inférieur à environ 2 sous $1\ \mathrm{bar}$ de dioxygène pour inverser cette comparaison. La lenteur de la réduction du dioxygène en l’absence de catalyse constitue aussi un obstacle cinétique.

Le potentiel du couple $\mathrm{Cl_2/Cl^-}$ étant encore plus élevé dans les conditions usuelles, cette comparaison est aussi défavorable à la production de dichlore par le dioxygène dans la saumure.

La demi-équation de réduction qui fixe la pente est

$$\mathrm{O_2}+4\mathrm H^++4\mathrm e^-\rightleftharpoons 2\mathrm{H_2O}$$

Comme le rapport des coefficients des protons et des électrons vaut un, la pente est $-b$. À pression partielle quelconque, le potentiel comporte en plus le terme $(b/4)\log_{10}(p_{\mathrm{O_2}}/p^\circ)$. Au contact de l’air, ce terme abaisse encore le potentiel par rapport au calcul sous dioxygène pur à $1\ \mathrm{bar}$.

## III.B — Cristal de bromure d’argent

**Rappel de cours.** Le nombre de voisins immédiats définit la coordinence. La population est un comptage des ions de la maille avec leur fraction d’appartenance. Pour un défaut de Frenkel, le déplacement d’un seul ion crée deux objets à placer dans le cristal, une lacune et un interstitiel.

### Q27

> [!INDICATION]
> Dessiner une maille cubique à faces centrées pour les anions, puis chercher les sites entourés de six anions dans ce réseau.

#### Solution

**III.B.1.** Dans la maille cubique conventionnelle de type NaCl, les **ions bromure occupent les sommets et les centres des faces** du cube. Les **ions argent(I) occupent les centres des arêtes et le centre du cube**, soit les sites octaédriques du réseau cubique à faces centrées des bromures. Les deux coupes ci-dessous représentent la maille. Dans chaque coupe, les trois positions dans chaque direction sont espacées de $a/2$.

```text
Faces du bas et du haut        Plan à mi-hauteur
Br⁻   Ag⁺   Br⁻                Ag⁺   Br⁻   Ag⁺
Ag⁺   Br⁻   Ag⁺                Br⁻   Ag⁺   Br⁻
Br⁻   Ag⁺   Br⁻                Ag⁺   Br⁻   Ag⁺
```

### Q28

> [!INDICATION]
> Pour la coordinence, partir de l’ion au centre du cube et chercher les plus proches voisins. Pour la population, compter les mailles qui partagent chaque site.

#### Solution

**III.B.2.** Autour d’un ion, les plus proches voisins de charge opposée se trouvent à la distance $a/2$, dans les deux sens de chacun des trois axes du cube. **La coordinence est $6:6$.** Pour la population, un sommet appartient à huit mailles, une face à deux et une arête à quatre.

$$N_{\mathrm{Br^-}}=8\times\frac18+6\times\frac12$$

$$N_{\mathrm{Ag^+}}=12\times\frac14+1$$

**La maille contient quatre ions de chaque type, soit quatre motifs $\mathrm{AgBr}$.**

> [!PIEGE]
> Le nombre de voisins mesure l’environnement d’un ion donné. Pour la population, refaire un comptage séparé en pondérant chaque site par sa fraction d’appartenance à la maille.

### Q29

> [!INDICATION]
> Écrire la masse d’une maille à partir du nombre de motifs et exprimer son volume en fonction de l’arête.

#### Solution

**III.B.3.** La masse d’une maille est $4M(\mathrm{AgBr})/N_A$ et son volume vaut $a^3$. Le paramètre de maille se déduit de la masse volumique.

$$a=\left(\frac{4M(\mathrm{AgBr})}{N_A\rho(\mathrm{AgBr})}\right)^{1/3}$$

Avec $M(\mathrm{AgBr})\simeq187{,}77\ \mathrm{g\,mol^{-1}}$, $N_A\simeq6{,}022\times10^{23}\ \mathrm{mol^{-1}}$ et $\rho=6{,}473\ \mathrm{g\,cm^{-3}}$, on trouve

$$\boxed{a\simeq5{,}78\times10^{-8}\ \mathrm{cm}}$$

**Le paramètre de maille vaut donc environ $5{,}78\ \text{Å}$.**

### Q30

> [!INDICATION]
> Sur une face du cube, comparer la distance entre voisins de signes opposés à celle entre deux anions voisins. Imposer le contact des premiers et l’absence de recouvrement des seconds.

#### Solution

**III.B.4.** Dans le modèle des sphères dures, on prend $r_+\le r_-$ et le contact entre ions voisins de signes opposés impose

$$a/2=r_++r_-$$

La distance minimale entre deux anions est $a/\sqrt{2}$. L’absence de recouvrement impose

$$a/\sqrt{2}\geq 2r_-$$

$$\boxed{\frac{r_+}{r_-}\geq\sqrt{2}-1}$$

Le seuil géométrique est donc d’environ $0{,}414$. La règle empirique des rapports de rayons associe à la coordinence octaédrique l’intervalle de $0{,}414$ à $0{,}732$. La borne supérieure $\sqrt{3}-1$ correspond au seuil géométrique de la coordinence huit dans un site cubique.

Dans la section carrée d’une face, un cation est au milieu d’une arête entre deux anions, et un autre anion est au centre de la face. Deux anions voisins sont donc séparés par une demi-diagonale de face. Pour le seuil en coordinence huit, on place huit anions jointifs aux sommets d’un cube d’arête $2r_-$. Leur distance au centre vaut $\sqrt{3}\,r_-$, ce qui donne la borne empirique citée.

### Q31

> [!INDICATION]
> Calculer le rapport des rayons et distinguer ce qu’impose la géométrie de ce que prévoit la règle empirique de coordinence. Comparer aussi le paramètre de contact à celui de Q29.

#### Solution

**III.B.5.** Avec les rayons de l’annexe,

$$\frac{r_+}{r_-}=\frac{1{,}55}{1{,}95}$$

$$\boxed{\frac{r_+}{r_-}\simeq0{,}795}$$

Ce rapport satisfait la borne minimale d’insertion octaédrique et dépasse la borne empirique usuelle de coordinence six. De plus, le contact supposé entre les deux ions donnerait $a=2(r_++r_-)$, soit $7{,}00\ \text{Å}$, contre $5{,}78\ \text{Å}$ obtenu par la masse volumique. **Le paramètre de maille mesuré montre la limite du modèle des sphères dures appliqué aux rayons tabulés.**

### Q32

> [!INDICATION]
> Choisir un site octaédrique puis un site tétraédrique voisin dans la maille. Décrire ce qui reste à l’emplacement de départ quand l’ion se déplace.

#### Solution

**III.B.6.** Il s’agit d’un **défaut de Frenkel cationique**. Un ion argent quitte un site octaédrique du réseau, y laisse une lacune et devient interstitiel dans un site tétraédrique. Par exemple, dans la maille de Q27, le déplacement en coordonnées fractionnaires est

$$\underbrace{\left(\tfrac12,\tfrac12,\tfrac12\right)}_{\text{site octaédrique}}\xrightarrow{\ \mathrm{Ag^+}\ }\underbrace{\left(\tfrac14,\tfrac14,\tfrac14\right)}_{\text{site tétraédrique}}$$

Un ion argent reste présent pour chaque ion bromure. La paire conserve donc la stœchiométrie et la neutralité du cristal.

Le site d’arrivée a quatre plus proches bromures. En coordonnées fractionnaires, ce sont le sommet $(0,0,0)$ et les centres des trois faces adjacentes à ce sommet. Compter les ions avant et après le déplacement permet de reconnaître un défaut de Frenkel, formé par transfert interne d’un ion.

### Q33

> [!INDICATION]
> Relier l’enthalpie à la chaleur échangée lors d’une transformation à pression constante.

#### Solution

**III.B.7.** **L’enthalpie de formation du défaut est positive.** Sa formation absorbe de la chaleur à pression constante.

> [!PIEGE]
> L’enthalpie de formation compare le cristal avec et sans défaut. La barrière d’activation mesure l’énergie qui sépare l’état initial de l’état de transition de la migration.

### Q34

> [!INDICATION]
> Écrire le potentiel thermodynamique adapté à température et pression fixées. Compter séparément l’enthalpie de toutes les paires et l’entropie de leurs configurations.

#### Solution

**III.B.8.** À température $T$, la relation de formation est

$$\boxed{\Delta_fG^\circ=\Delta_fH^\circ-T\Delta_fS^\circ}$$

Pour $n_D$ paires, on note $h=\Delta_fH^\circ$ l’enthalpie de formation **par paire**. L’enthalpie libre du cristal dépend de l’entropie de configuration totale $S_{\mathrm{conf}}(n_D)$ donnée dans le sujet.

$$G(n_D)-G(0)=n_D h-T S_{\mathrm{conf}}(n_D)$$

### Q35

> [!INDICATION]
> Poser l’état sans défaut comme référence. Comparer le poids statistique d’un état défectueux à celui d’un état intact.

#### Solution

**III.B.9.** Le rapport des poids de Boltzmann d’un état avec une paire et d’un état de référence sans paire, à configurations spécifiées, est $\exp[-h/(kT)]$. Si l’on modélise provisoirement $N$ positions indépendantes, avec un état intact et un état défectueux chacune, on obtient

$$n_D^{\mathrm{ind}}=\frac{N}{1+\exp[h/(kT)]}$$

$$\boxed{n_D^{\mathrm{ind}}\simeq N\exp[-h/(kT)]}$$

Cette dernière approximation vaut pour des défauts rares dans ce modèle à deux états. Le dénombrement des lacunes et des interstitiels séparément conduit à la loi de Q37.

> [!METHODE]
> Séparer le poids de Boltzmann d’une configuration du nombre de configurations ayant la même énergie. Le deuxième facteur devient déterminant quand le solide peut placer deux types de défauts indépendamment.

### Q36

> [!INDICATION]
> Prendre le nombre de paires comme variable interne. À température et pression fixées, traduire la condition d’extremum sur le potentiel thermodynamique.

#### Solution

**III.B.10.** À température et pression fixées, **l’équilibre minimise $G$** par rapport au nombre de défauts. Dans l’approximation continue, pour un minimum intérieur,

$$\boxed{\left(\frac{\partial G}{\partial n_D}\right)_{T,P}=0}$$

La dérivée seconde est positive au minimum obtenu avec l’expression de l’entropie du sujet.

Avec l’entropie du sujet, la dérivée seconde s’écrit

$$\frac{\partial^2 G}{\partial n_D^2}=2kT\!\left(\frac{1}{n_D}+\frac{1}{N-n_D}\right)$$

Elle est positive pour $0<n_D<N$. La solution stationnaire ainsi trouvée correspond bien au minimum intérieur.

### Q37

> [!INDICATION]
> Utiliser la dérivée de $x\ln x$ dans le terme en $n_D$ et dans celui en $N-n_D$.

> [!INDICATION]
> Après avoir isolé le logarithme, passer à l’exponentielle. L’approximation de faible fraction intervient à la fin.

#### Solution

**III.B.11.** La dérivée de l’entropie de configuration fournie vaut

$$\frac{\mathrm dS_{\mathrm{conf}}}{\mathrm dn_D}=2k\ln\!\left(\frac{N-n_D}{n_D}\right)$$

En annulant la dérivée de $G(n_D)$, on trouve

$$h=2kT\ln\!\left(\frac{N-n_D}{n_D}\right)$$

$$\frac{n_D}{N-n_D}=\exp\!\left(-\frac{h}{2kT}\right)$$

Si $n_D\ll N$, on en déduit

$$\boxed{n_D\simeq N\exp\!\left(-\frac{\Delta_fH^\circ}{2kT}\right)}$$

Le facteur 2 remonte au facteur $2k$ dans l’entropie. On choisit les positions des lacunes et, indépendamment, les positions des ions interstitiels, avec le même nombre de chaque. Le sujet utilise le même nombre effectif de sites possibles pour les deux choix. C’est ce double choix qui modifie l’exponentielle obtenue dans le modèle local de Q35.

### Q38

> [!INDICATION]
> Mettre l’énergie de formation et l’énergie thermique dans la même unité avant de calculer l’exponentielle. Vérifier l’exposant de la constante dans l’annexe.

#### Solution

**III.B.12.** L’exposant correct de la constante de Boltzmann en unités SI est $-23$. Pour exploiter l’enthalpie donnée en électronvolts par paire, on prend $k\simeq8{,}617\times10^{-5}\ \mathrm{eV\,K^{-1}}$ et $T=298{,}15\ \mathrm K$.

$$\frac{n_D}{N}\simeq\exp\!\left(-\frac{h}{2kT}\right)$$

$$\boxed{\frac{n_D}{N}\simeq7{,}2\times10^{-11}}$$

Cela représente environ **une paire pour $1{,}4\times10^{10}$ sites cationiques** selon le modèle statistique du sujet.

L’énergie thermique $kT$ vaut environ $0{,}0257\ \mathrm{eV}$. Le rapport $h/(2kT)$ vaut donc environ $23{,}4$. Ce calcul intermédiaire justifie l’approximation de défauts rares utilisée en Q37.

### Q39

> [!INDICATION]
> Relier l’agglomération de l’argent métallique à l’enregistrement des zones éclairées d’un support.

#### Solution

**III.B.13.** C’est le principe de la **photographie argentique**. La lumière crée des porteurs de charge. Des électrons réduisent des ions argent(I) et forment des agrégats d’argent métallique.

$$\mathrm{Ag^+}+\mathrm e^-\longrightarrow\mathrm{Ag^0}$$

Ces germes constituent l’image latente du grain. Le développement amplifie la réduction en argent métallique dans les grains exposés.

> [!METHODE]
> Distinguer le germe formé pendant l’exposition de l’argent métallique supplémentaire produit pendant le développement. Quelques atomes d’argent peuvent suffire pour amorcer le développement d’un grain.

## IV — En chimie organique

Le substrat détermine le premier mécanisme à envisager. L’alcane bromé sous irradiation conduit à une chaîne radicalaire. L’alcène et le dibrome réagissent par addition électrophile. Un dérivé bromé peut ensuite être employé comme partenaire de couplage.

## IV.A — Réactions de bromation

## Bromation des alcanes

**Rappel de cours.** En chimie radicalaire, l’amorçage crée les radicaux, la propagation les renouvelle et la terminaison les consomme. Pour obtenir une proportion de produit, on multiplie la vitesse par site par le nombre de sites équivalents.

### Q40

> [!INDICATION]
> Repérer les types de liaisons C–H dans le 2-méthylpropane. À chaque substitution, comptabiliser le devenir de l’hydrogène et des deux atomes de brome.

#### Solution

**IV.A.1.** La monobromation photochimique du 2-méthylpropane remplace un hydrogène par un brome et libère du bromure d’hydrogène.

$$\mathrm{(CH_3)_3CH}+\mathrm{Br_2}\xrightarrow{h\nu}\mathrm{(CH_3)_3CBr}+\mathrm{HBr}$$

$$\mathrm{(CH_3)_3CH}+\mathrm{Br_2}\xrightarrow{h\nu}\mathrm{(CH_3)_2CH{-}CH_2Br}+\mathrm{HBr}$$

Les produits monobromés possibles sont le **2-bromo-2-méthylpropane** et le **1-bromo-2-méthylpropane**, respectivement.

### Q41

> [!INDICATION]
> Identifier le premier radical et l’étape qui le régénère. Pour chaque rupture homolytique, suivre le destin d’un électron à la fois.

#### Solution

**IV.A.2.** L’amorçage est l’homolyse de la liaison Br–Br.

$$\mathrm{Br_2}\xrightarrow{h\nu}2\mathrm{Br}^{\bullet}$$

En propagation, le radical brome arrache un atome d’hydrogène. Selon la liaison C–H rompue, le radical formé est $\mathrm{(CH_3)_3C}^{\bullet}$ ou $\mathrm{(CH_3)_2CH{-}CH_2}^{\bullet}$.

$$\mathrm{R{-}H}+\mathrm{Br}^{\bullet}\longrightarrow\mathrm R^{\bullet}+\mathrm{HBr}$$

$$\mathrm R^{\bullet}+\mathrm{Br_2}\longrightarrow\mathrm{R{-}Br}+\mathrm{Br}^{\bullet}$$

L’arrachement d’hydrogène forme la liaison H–Br avec un électron du radical et un de la liaison C–H. L’autre électron de cette liaison reste sur le carbone. L’attaque du dibrome par le radical carboné régénère le radical brome. La chaîne se termine par recombinaison de deux radicaux.

$$2\mathrm{Br}^{\bullet}\longrightarrow\mathrm{Br_2}$$

$$\mathrm R^{\bullet}+\mathrm{Br}^{\bullet}\longrightarrow\mathrm{R{-}Br}$$

$$2\mathrm R^{\bullet}\longrightarrow\mathrm{R{-}R}$$

Pour dessiner l’amorçage, partir de la liaison Br–Br avec deux flèches à une pointe, l’une vers chaque brome. Pendant la seconde propagation, un électron du radical carboné et un électron de Br–Br forment la liaison C–Br. Le deuxième électron de Br–Br est attribué à l’autre atome. Il reste ainsi un radical porteur de chaîne à l’issue des deux étapes de propagation.

### Q42

> [!INDICATION]
> Comparer l’énergie d’un photon à l’énergie nécessaire pour dissocier une molécule de dibrome. Vérifier l’unité de l’énergie de dissociation.

#### Solution

**IV.A.3.** La lumière amorce la chaîne par photodissociation du dibrome. Si $D_{\mathrm m}$ désigne l’énergie molaire de dissociation de la liaison Br–Br et $c$ la vitesse de la lumière, un photon absorbé doit satisfaire

$$\frac{hc}{\lambda}\geq\frac{D_{\mathrm m}}{N_A}$$

$$\boxed{\lambda\leq\frac{N_Ahc}{D_{\mathrm m}}}$$

La longueur d’onde doit aussi permettre l’absorption par le dibrome.

> [!PIEGE]
> Le facteur d’Avogadro apparaît quand l’énergie tabulée est donnée par mole de liaisons. On compare l’énergie d’un photon à l’énergie de rupture d’une seule liaison.

### Q43

> [!INDICATION]
> Comparer les deux radicaux produits à l’arrachement d’hydrogène. Relier leur stabilisation à la barrière de l’étape endothermique.

#### Solution

**IV.A.4.** Le produit majoritaire est le **2-bromo-2-méthylpropane**. Son précurseur est le radical tert-butyle, stabilisé par hyperconjugaison avec les trois groupes méthyle. L’arrachement de l’hydrogène tertiaire a une barrière plus faible que celui d’un hydrogène primaire. L’étape d’arrachement étant endothermique, son état de transition ressemble au radical qu’elle forme, d’après le postulat de Hammond.

### Q44

> [!INDICATION]
> Dénombrer les hydrogènes équivalents dans chaque environnement. Préciser l’unité statistique à laquelle s’applique le rapport 1700.

#### Solution

**IV.A.5.** En interprétant 1700 comme la réactivité usuelle **par hydrogène**, on compte un hydrogène tertiaire et neuf hydrogènes primaires équivalents. Les vitesses de formation des produits sont proportionnelles au produit de la multiplicité par la constante par site.

$$f_{\mathrm{tert}}=\frac{1700}{1700+9}$$

$$f_{\mathrm{prim}}=\frac{9}{1700+9}$$

**On obtient ainsi $99{,}47\,\%$ de dérivé tertiaire et $0{,}53\,\%$ de dérivé primaire.** Une lecture littérale par atome de carbone compte un carbone tertiaire et trois carbones primaires. Avec un rapport de 1700 déjà défini par carbone, les fractions seraient $1700/1703$ et $3/1703$, soit **$99{,}82\,\%$ et $0{,}18\,\%$**.

Dès que les deux vitesses ont été pondérées par leurs multiplicités, leur somme fournit le dénominateur des fractions. Les neuf hydrogènes primaires conduisent au même régioisomère et leurs contributions s’additionnent.

### Q45

> [!INDICATION]
> Former le quotient des lois d’Arrhenius et prendre le logarithme. Employer la température absolue et préciser le rôle des facteurs préexponentiels.

#### Solution

**IV.A.6.** À température commune et en supposant les facteurs préexponentiels d’Arrhenius égaux pour l’arrachement d’un hydrogène, on déduit l’écart de barrières de la sélectivité par hydrogène.

$$E_{a,\mathrm{prim}}-E_{a,\mathrm{tert}}=RT\ln\!\left(\frac{k_{\mathrm{tert}}}{k_{\mathrm{prim}}}\right)$$

Avec $T=423{,}15\ \mathrm K$ et un rapport de 1700 par hydrogène,

$$\boxed{E_{a,\mathrm{prim}}-E_{a,\mathrm{tert}}\simeq26{,}2\ \mathrm{kJ\,mol^{-1}}}$$

L’état de transition d’arrachement tertiaire est le plus bas. Si le rapport de 1700 était donné par carbone, le rapport par hydrogène serait $3\times1700$ et l’écart par liaison C–H serait d’environ **$30{,}0\ \mathrm{kJ\,mol^{-1}}$**.

Le rapport de vitesses par site s’écrit

$$\frac{k_{\mathrm{tert}}}{k_{\mathrm{prim}}}=\frac{A_{\mathrm{tert}}}{A_{\mathrm{prim}}}\exp\!\left(\frac{E_{a,\mathrm{prim}}-E_{a,\mathrm{tert}}}{RT}\right)$$

La valeur numérique de l’écart d’énergies d’activation correspond à $A_{\mathrm{tert}}=A_{\mathrm{prim}}$. Le rapport global des quantités de produits comporte aussi la multiplicité des sites et doit être ramené au rapport par liaison C–H.

### Q46

> [!INDICATION]
> Traiter le rapport 80 comme une sélectivité cinétique par site. Ramener les deux comparaisons à une référence commune et préciser ce que mesure l’écart calculé.

#### Solution

**IV.A.7.** À $423{,}15\ \mathrm K$ et sous la même hypothèse sur les facteurs préexponentiels, l’écart de barrières entre arrachements primaire et secondaire vaut

$$E_{a,\mathrm{prim}}-E_{a,\mathrm{sec}}=RT\ln 80$$

$$\boxed{E_{a,\mathrm{prim}}-E_{a,\mathrm{sec}}\simeq15{,}4\ \mathrm{kJ\,mol^{-1}}}$$

En prenant la référence primaire comme comparable pour les deux alcanes et le rapport 1700 par hydrogène, le rapport tertiaire/secondaire est d’environ 21 et l’écart de barrières correspondant d’environ **$10{,}8\ \mathrm{kJ\,mol^{-1}}$**. Le postulat de Hammond relie l’ordre des barrières à la stabilisation des radicaux **tertiaire, puis secondaire, puis primaire**. Les données mesurent une sélectivité cinétique. Un écart d’enthalpie entre radicaux se déterminerait avec des enthalpies de dissociation C–H.

> [!PIEGE]
> Préciser la grandeur comparée. La sélectivité permet d’estimer des écarts de barrières sous les hypothèses cinétiques. La stabilité thermodynamique demande de définir un état de référence et de disposer de données d’enthalpie.

## Bromation des alcènes

**Rappel de cours.** Une addition est anti lorsque les deux nouveaux groupes se fixent sur des faces opposées de l’alcène. Pour attribuer $R$ ou $S$ en projection de Fischer, les liaisons horizontales pointent vers l’observateur et les verticales vers l’arrière.

### Q47

> [!INDICATION]
> Repérer les deux carbones de la double liaison. Conserver le squelette et identifier les éventuels carbones stéréogènes dans le produit.

#### Solution

**IV.A.8.** Le dibrome s’additionne sur la double liaison du pent-1-ène.

$$\mathrm{CH_2{=}CH{-}CH_2{-}CH_2{-}CH_3}+\mathrm{Br_2}\longrightarrow\mathrm{BrCH_2{-}CHBr{-}CH_2{-}CH_2{-}CH_3}$$

Le produit est le **1,2-dibromopentane**, obtenu en mélange racémique en milieu achiral, puisque seul le carbone 2 est stéréogène.

### Q48

> [!INDICATION]
> Suivre le devenir de chacun des deux atomes du dibrome. Chercher un intermédiaire qui rend compte de la contrainte de face lors de l’ouverture.

> [!INDICATION]
> Repérer le côté depuis lequel un nucléophile peut atteindre un carbone de cet intermédiaire et ouvrir le cycle.

#### Solution

**IV.A.9.** Les électrons $\pi$ polarisent le dibrome et forment une liaison avec le brome électrophile pendant que la liaison Br–Br se rompt vers le bromure. Dans la même étape, un doublet du brome électrophile forme la seconde liaison C–Br du pont. On obtient un **ion bromonium cyclique** et un ion bromure. En notant Pr le groupe propyle linéaire, le pont a la structure suivante.

```text
       Br⁺
      /   \
    CH₂ ─ CH–Pr
```

Le bromure attaque par la face opposée au pont et ouvre le cycle. Le doublet du nucléophile forme la nouvelle liaison C–Br et celui de la liaison rompue revient au brome du pont. Les deux bromes s’ajoutent donc **en anti**.

> [!METHODE]
> Dans une addition électrophile, dessiner le pont avant d’assigner la stéréochimie du produit. La face d’attaque du nucléophile découle de la géométrie de l’ouverture.

### Q49

> [!INDICATION]
> Dessiner l’alcène $Z$ puis appliquer la géométrie d’addition déduite en Q48. Vérifier les deux configurations absolues à l’aide des priorités CIP.

#### Solution

**IV.A.10.** Le $(Z)$-but-2-ène donne le **2,3-dibromobutane** par addition anti. En projection de Fischer, chaîne carbonée verticale, les deux bromes se retrouvent sur des côtés opposés. Une face conduit au $(2R,3R)$ et l’autre au $(2S,3S)$.

```text
    CH₃               CH₃
     |                 |
Br — C — H        H — C — Br
     |                 |
 H — C — Br      Br — C — H
     |                 |
    CH₃               CH₃
   (2R,3R)           (2S,3S)
```

L’ouverture anti est **stéréospécifique**. Les deux énantiomères se forment en quantités égales en milieu achiral.

Pour le carbone 2, Br est prioritaire, puis vient le carbone 3 porteur du second Br, puis le méthyle et enfin H. Le même raisonnement s’applique au carbone 3. Dans la première projection, H est horizontal aux deux centres, ce qui impose de lire les deux sens en les inversant. La projection miroir permute ensuite les deux configurations.

### Q50

> [!INDICATION]
> Après l’attaque de l’eau, suivre le proton éliminé lors de la formation de l’alcool. Écrire le bilan avec les formes ioniques présentes dans l’eau.

#### Solution

**IV.A.11.** L’eau ouvre l’ion bromonium et la déprotonation donne la bromhydrine. Le bilan en solution aqueuse est

$$\mathrm{(CH_3)_2C{=}CH_2}+\mathrm{Br_2}+2\mathrm{H_2O}\longrightarrow\mathrm{BrCH_2{-}C(OH)(CH_3)_2}+\mathrm{H_3O^+}+\mathrm{Br^-}$$

Le produit organique est le **1-bromo-2-méthylpropan-2-ol**.

### Q51

> [!INDICATION]
> Comparer la capacité des deux carbones du pont à porter un caractère cationique. Identifier celui où l’eau forme sa liaison.

#### Solution

**IV.A.12.** Dans le bromonium dissymétrique, le carbone 2, lié à deux méthyles, stabilise mieux le caractère carbocationique et porte davantage de charge positive partielle. L’eau attaque ce carbone par la face opposée au pont, rompant la liaison du pont avec le carbone 2. Après déprotonation de l’oxonium, **le groupe hydroxyle est en position 2 et le brome reste en position 1**.

L’attaque forme d’abord un oxonium. Une autre molécule d’eau lui prend un proton et rend à l’oxygène de l’alcool un doublet libre.

$$\mathrm{BrCH_2{-}C(OH_2^+)(CH_3)_2}+\mathrm{H_2O}\longrightarrow\mathrm{BrCH_2{-}C(OH)(CH_3)_2}+\mathrm{H_3O^+}$$

Les deux méthyles du carbone portant l’alcool sont identiques. La régiosélectivité de l’ouverture s’exprime donc ici par la position du groupe OH.

## IV.B — Réactions des dérivés bromés

**Rappel de cours.** En couplage organométallique, l’addition oxydante et l’élimination réductrice modifient le degré d’oxydation du métal. La transmétallation transfère un groupe carboné d’un métal à l’autre.

### Q52

> [!INDICATION]
> Comparer les électronégativités et placer les charges partielles sur la liaison carbone–brome.

#### Solution

**IV.B.1.** Le brome est plus électronégatif que le carbone. La liaison est polarisée $\mathrm{C}^{\delta+}{-}\mathrm{Br}^{\delta-}$ et **le carbone porteur du brome est électrophile**.

### Q53

> [!INDICATION]
> Chercher quelle polarisation prend une liaison carbone–métal avec un métal très électropositif, puis proposer un mode de formation de cette liaison.

#### Solution

**IV.B.2.** On insère du magnésium dans la liaison carbone–brome en solvant éthéré anhydre pour former un **organomagnésien mixte**, ou réactif de Grignard.

$$\mathrm{R{-}Br}+\mathrm{Mg}\longrightarrow\mathrm{R{-}MgBr}$$

La liaison est polarisée $\mathrm{C}^{\delta-}{-}\mathrm{Mg}^{\delta+}$. Le carbone devient nucléophile.

> [!METHODE]
> Les solvants éthérés coordonnent le magnésium. Un milieu anhydre préserve la liaison carbone–magnésium, qui se protone facilement au contact d’un donneur de proton.

### Q54

> [!INDICATION]
> Retrouver dans le cumène les deux fragments du départ. Choisir lequel introduire sous forme organométallique et lequel engager comme électrophile.

#### Solution

**IV.B.3.** On prépare le bromure d’isopropylmagnésium à partir du 2-bromopropane. On le fait réagir avec le bromobenzène, partenaire électrophile, par **couplage de Kumada catalysé par un complexe de nickel**. En notant Ph le phényle et iPr l’isopropyle, le bilan est

$$\mathrm{Ph{-}Br}+\mathrm{iPr{-}MgBr}\xrightarrow{\text{cat. Ni}}\mathrm{Ph{-}iPr}+\mathrm{MgBr_2}$$

Le produit est le **cumène, ou isopropylbenzène**.

### Q55

> [!INDICATION]
> Chercher comment réunir les deux fragments carbonés sur le métal et comment la liaison entre eux peut se former en régénérant le catalyseur.

> [!INDICATION]
> Pour chaque étape, vérifier quels ligands changent et si le degré d’oxydation du métal évolue.

#### Solution

**IV.B.4.** Le cycle formel emploie un nickel(0) à ligands neutres $L$. L’addition oxydante du bromobenzène transforme le nickel(0) en nickel(II).

$$L_n\mathrm{Ni}^{0}+\mathrm{Ph{-}Br}\longrightarrow L_n\mathrm{Ni}^{\mathrm{II}}(\mathrm{Ph})(\mathrm{Br})$$

La transmétallation transfère l’isopropyle du magnésium au nickel.

$$L_n\mathrm{Ni}^{\mathrm{II}}(\mathrm{Ph})(\mathrm{Br})+\mathrm{iPrMgBr}\longrightarrow L_n\mathrm{Ni}^{\mathrm{II}}(\mathrm{Ph})(\mathrm{iPr})+\mathrm{MgBr_2}$$

L’élimination réductrice unit les groupes phényle et isopropyle en position cis et régénère le nickel(0).

$$L_n\mathrm{Ni}^{\mathrm{II}}(\mathrm{Ph})(\mathrm{iPr})\longrightarrow L_n\mathrm{Ni}^{0}+\mathrm{Ph{-}iPr}$$

L’addition oxydante installe sur le nickel les fragments phényle et bromure. La transmétallation remplace le bromure lié au nickel par l’isopropyle et maintient le métal au degré $+\mathrm{II}$. La dernière étape crée la liaison entre carbones et ramène le métal au degré zéro. En additionnant les trois étapes, on retrouve le bilan de Q54.

### Q56

> [!INDICATION]
> Retrouver l’éponymie des trois familles de couplages au palladium associées au prix de 2010.

#### Solution

**IV.B.5.** Le prix Nobel de chimie 2010 a récompensé **Richard F. Heck, Ei-ichi Negishi et Akira Suzuki** pour les couplages croisés catalysés par le palladium en synthèse organique. Dans le couplage de Suzuki–Miyaura, l’acide boronique est le partenaire qui transfère son groupe organique lors de la transmétallation.

### Q57

> [!INDICATION]
> Partir du motif commun aux sulfonates. Placer les formes mésomères de l’anion libéré et examiner l’effet du groupe lié au soufre.

#### Solution

**IV.B.6.** Le **tosylate**, noté $\mathrm{OTs}$ dans un ester, part sous forme d’anion $p\text{-}\mathrm{CH_3{-}C_6H_4{-}SO_3^-}$. Le **triflate**, noté $\mathrm{OTf}$ dans un ester, part sous forme d’anion $\mathrm{CF_3{-}SO_3^-}$.

Dans les deux esters, le carbone est lié à l’oxygène du motif $\mathrm{R{-}O{-}S(=O)_2{-}R'}$, avec $R'$ égal au para-tolyle ou à $\mathrm{CF_3}$.

Ces sulfonates sont les bases faibles d’acides forts. Leur charge est délocalisée sur les trois oxygènes. Le groupe $\mathrm{CF_3}$ exerce un effet inductif attracteur qui stabilise encore davantage le triflate. **La stabilité des anions formés favorise le départ du groupe.**

> [!METHODE]
> Évaluer la facilité de départ en dessinant la forme sous laquelle le groupe quitte le substrat. Ici, l’anion sulfonate combine délocalisation électronique et effets inductifs.

## Bilan

Dans les équilibres en solution, refaire les demi-équations avant de lire une pente de Nernst et vérifier qu’une frontière correspond à deux espèces stables. En titrage, calculer d’abord les quantités de matière puis comparer les domaines de précipitation et les ordres de grandeur des volumes. En cristallographie, s’exercer à compter les sites dans une maille et à relier la dégénérescence des configurations à l’entropie.

En chimie organique, trois vérifications se transposent à d’autres sujets. Pour une chaîne radicalaire, compter les sites équivalents avant de convertir une sélectivité en proportion de produits. Pour un alcène, dessiner l’intermédiaire ponté avant d’assigner les configurations absolues. Pour un couplage, suivre les deux fragments carbonés jusqu’au métal et sommer les étapes pour retrouver le bilan global.
