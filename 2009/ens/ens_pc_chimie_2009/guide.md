# ENS PC — Chimie 2009 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de chimie, commune aux ENS de Paris, Lyon et Cachan, dure cinq heures. Les calculatrices sont interdites et les réponses doivent être justifiées. Les deux problèmes sont indépendants.

- **Les agents de contraste en IRM.** Le premier problème relie le spin du gadolinium et la complexation des lanthanides au choix d’un agent de contraste. Il étudie ensuite l’hydratation du complexe, sa stabilité en milieu physiologique et le mécanisme d’échange de son ligand eau.
- **Synthèse d’une molécule antibiotique.** Le deuxième problème suit la préparation des synthons A et B de l’amphotéricine B, puis leur assemblage. Il mobilise la stéréochimie, les mécanismes de substitution et d’addition, la spectroscopie, les protections d’alcools et la préparation d’un macrocycle.

Le numéro placé juste après Q identifie le problème. Les lettres et chiffres suivants reprennent les repères du sujet. La demande finale, sous le titre C du problème 2, est repérée Q2.C.

Commencez par repérer les questions qui se résolvent à partir d’un seul tableau ou d’une seule transformation. Le choix du métal, les équilibres acido-basiques et les protections d’alcools offrent des points d’entrée directs. L’analyse des états de transition et la fin de la synthèse demandent davantage de temps. Pour préparer ces questions, recopiez la liaison ou les centres concernés et leurs voisins immédiats. Reportez ensuite les conclusions sur la structure entière.

Cherchez chaque question avant d’ouvrir son indication. En cas de blocage sur un calcul, posez d’abord le bilan de matière ou la relation littérale. En chimie organique, comparez réactif et produit pour localiser les liaisons qui changent, puis suivez le doublet qui amorce chaque étape.

## Problème 1 · Partie A — Conception d’un agent de contraste

> [!METHODE]
> **Rappels de cours.** Pour former un cation, on retire les électrons de valence les moins liés. Dans des orbitales de même énergie, la règle de Hund donne d’abord un électron par orbitale avec des spins parallèles. En thermodynamique, la stabilité d’un complexe se juge par sa constante de formation. Pour comparer deux constantes, décomposer la différence d’enthalpie libre en une différence d’enthalpie et une contribution entropique.

### Q1.A.I.1

> [!INDICATION]
> Classez les orbitales de valence par énergie croissante, puis repérez les trois électrons les moins liés dans la configuration donnée.

#### Solution

La configuration de l’atome est $[\mathrm{Xe}]\,6s^2 4f^7 5d^1$. Parmi les orbitales occupées, le tableau 1 donne $6s$ et $5d$ moins liées que $4f$. On enlève les deux électrons $6s$ et l’électron $5d$.

$$\boxed{\mathrm{Gd}^{3+}:\ [\mathrm{Xe}]\,4f^7}$$

### Q1.A.I.2

> [!INDICATION]
> Comparez le coût des ionisations successives et identifiez la sous-couche dont provient l’électron arraché lors de la quatrième.

#### Solution

Les trois premières ionisations coûtent respectivement $593$, $1\,167$ et $1\,990\ \mathrm{kJ\,mol^{-1}}$. Le coût augmente à mesure que la charge positive de l’ion augmente. La quatrième coûte à elle seule $4\,250\ \mathrm{kJ\,mol^{-1}}$, davantage que les trois premières réunies. Elle arrache un électron $4f$, plus fortement lié, et rompt la configuration demi-remplie $4f^7$. **Le saut après la troisième ionisation favorise le degré +III.**

> [!PIEGE]
> La croissance des énergies d’ionisation existe même si les électrons retirés sont dans la même sous-couche. Ici, on s’appuie sur l’ampleur du saut et sur le changement de sous-couche pour justifier le degré privilégié.

### Q1.A.I.3

> [!INDICATION]
> Comptez les orbitales de la sous-couche $4f$ et placez les électrons selon la règle de Hund. Faites le même décompte maximal pour les sous-couches $s$, $p$ et $d$.

> [!INDICATION]
> Parmi les espèces atteignant le maximum de spin, examinez quels états d’oxydation sont usuels en solution et quelle série présente des problèmes de radioactivité.

#### Solution

Les sept orbitales $4f$ portent chacune un électron. Les sept spins sont parallèles selon la règle de Hund.

$$\boxed{S(\mathrm{Gd}^{3+})=\frac72}$$

Dans les blocs $s$ et $p$, les sous-couches correspondantes comptent respectivement une et trois orbitales. Même en ajoutant un électron $ns$ célibataire à la sous-couche $p$, le spin reste inférieur à $7/2$. Dans le bloc $d$, la sous-couche $d$ ne donne au plus que cinq électrons célibataires. Un éventuel électron $ns$ célibataire porterait le total à six. Le bloc $f$ permet sept célibataires dans les sept orbitales $f$. Parmi les lanthanides trivalents, seul $\mathrm{Gd}^{3+}$ a cette configuration. $\mathrm{Eu}^{2+}$ et $\mathrm{Tb}^{4+}$ sont aussi $4f^7$, mais leurs degrés d’oxydation se maintiennent moins facilement en milieu aqueux ordinaire. Les actinides peuvent également présenter une sous-couche $5f$ demi-remplie, avec l’inconvénient de leur radioactivité. **Le gadolinium réunit le spin élevé recherché et un degré d’oxydation usuel, +III.**

### Q1.A.II.1.a

> [!INDICATION]
> Comptez les atomes donneurs d’un ligand ammoniac puis ceux de l’éthane-1,2-diamine. Chaque donneur remplace une molécule d’eau.

#### Solution

On note $\mathrm{en}$ le ligand bidentate $\mathrm{H_2N{-}CH_2{-}CH_2{-}NH_2}$. Les bilans des réactions 5 et 6 sont respectivement

$$\mathrm{[Ni(H_2O)_6]^{2+}}+6\,\mathrm{NH_3}\rightleftharpoons \mathrm{[Ni(NH_3)_6]^{2+}}+6\,\mathrm{H_2O}$$

$$\mathrm{[Ni(H_2O)_6]^{2+}}+3\,\mathrm{en}\rightleftharpoons \mathrm{[Ni(en)_3]^{2+}}+6\,\mathrm{H_2O}$$

### Q1.A.II.1.b

> [!INDICATION]
> Appariez les réactions du tableau 3 selon le nombre de liaisons Ni–N. Pour chaque paire, calculez de combien varient $\Delta_\mathrm{r}H^\circ$ et $T\Delta_\mathrm{r}S^\circ$ quand on passe au bidentate.

#### Solution

Les couples à comparer sont 1/2, 3/4 et 5/6, avec deux, quatre et six donneurs azotés respectivement. Les écarts ci-dessous sont pris dans le sens « éthane-1,2-diamine moins ammoniac ».

| Réaction bidentate moins réaction monodentate | Écart de $\Delta_\mathrm{r}H^\circ$ ($\mathrm{kJ\,mol^{-1}}$) | Écart de $T\Delta_\mathrm{r}S^\circ$ ($\mathrm{kJ\,mol^{-1}}$) |
| --- | ---: | ---: |
| 2 moins 1 | −5,1 | +8,0 |
| 4 moins 3 | −11,3 | +19,6 |
| 6 moins 5 | −17 | +32,3 |

À même sphère de coordination, les deux écarts abaissent l’enthalpie libre de formation du chélate, puisque $\Delta_\mathrm{r}G^\circ=\Delta_\mathrm{r}H^\circ-T\Delta_\mathrm{r}S^\circ$. Dans chaque cas, la contribution due à l’écart d’entropie a la plus grande amplitude. **L’effet chélate est principalement entropique pour ces réactions.**

### Q1.A.II.1.c

> [!INDICATION]
> Pour une sphère de coordination donnée, comptez les ligands libres consommés et les molécules d’eau rendues au solvant dans les deux bilans.

#### Solution

Pour $2m$ donneurs azotés, les deux réactions libèrent $2m$ molécules d’eau par ion nickel. La première fixe $2m$ molécules d’ammoniac. La seconde fixe $m$ molécules d’éthane-1,2-diamine. Dans la seconde, la fixation d’un azote accroche déjà le ligand au métal, et l’autre azote se fixe par fermeture intramoléculaire. Il y a donc moins de molécules libres à immobiliser pour le même nombre de liaisons Ni–N. **Cette différence favorise l’entropie de formation du chélate.**

> [!PIEGE]
> L’eau est le solvant et son activité est prise égale à un dans les constantes usuelles. Le comptage moléculaire explique qualitativement le gain relatif de degrés de liberté. Il ne donne pas à lui seul la valeur de l’entropie standard en solution.

### Q1.A.II.1.d

> [!INDICATION]
> Relevez la différence d’enthalpie entre les réactions 2 et 4, puis entre les réactions 4 et 6. Reliez chaque écart à la même substitution locale.

#### Solution

Les enthalpies standard des réactions 2, 4 et 6 sont respectivement $-37{,}7$, $-76{,}6$ et $-117\ \mathrm{kJ\,mol^{-1}}$. Chaque ligand bidentate supplémentaire remplace deux liaisons Ni–O de l’aquacomplexe par deux liaisons Ni–N. Le bilan, qui comprend aussi la réorganisation de la solvatation, est exothermique d’environ $39$ à $40\ \mathrm{kJ}$ par mole de ligand supplémentaire. **Dans cette série, les contributions enthalpiques des substitutions sont approximativement additives.**

### Q1.A.II.1.e

> [!INDICATION]
> Repérez le signe et l’évolution de $T\Delta_\mathrm{r}S^\circ$. Dans le complexe saturé, quels mouvements supplémentaires les ligands perdent-ils par rapport au complexe qui conserve quatre eaux ?

#### Solution

$T\Delta_\mathrm{r}S^\circ$ passe de $+4{,}2$ pour la réaction 2 à $-16{,}0\ \mathrm{kJ\,mol^{-1}}$ pour la réaction 6. La libération de deux eaux par ligand fixé fournit un gain de liberté moléculaire. En contrepartie, la fixation supprime des degrés de liberté des diamines, et l’encombrement mutuel des trois ligands dans $\mathrm{[Ni(en)_3]^{2+}}$ peut restreindre davantage leurs conformations. Les différences de solvatation participent également au bilan. **Dans la réaction 6, l’ensemble des contributions entropiques est défavorable.** Son entropie de réaction reste néanmoins supérieure à celle de la réaction monodentate 5 de même sphère de coordination.

> [!PIEGE]
> Le bilan de Q1.A.II.1.b compare deux complexes de même sphère de coordination. Ici, le nombre de donneurs azotés change entre 2 et 6. Un avantage entropique relatif pour le chélate est compatible avec une entropie de formation négative.

### Q1.A.II.2.a

> [!INDICATION]
> Comparez les conformations accessibles à la tétraamine linéaire libre et à la même chaîne repliée de façon à présenter ses quatre doublets au nickel.

#### Solution

Pour que ses quatre azotes puissent se lier au nickel, la chaîne acyclique A se replie. Elle doit adopter des torsions qui peuvent s’écarter de ses conformations les plus stables et rapprocher des groupes auparavant éloignés. La perturbation de la solvatation peut aussi coûter de l’enthalpie. **La réorganisation de A est endothermique dans le découpage proposé.**

### Q1.A.II.2.b

> [!INDICATION]
> Pensez au nombre de conformations que peut explorer A avant le repliement, puis au nombre de celles qui orientent correctement les quatre donneurs.

#### Solution

Le repliement sélectionne un petit ensemble de conformations parmi celles de A libre et restreint ses mouvements internes. **L’entropie standard de réorganisation de A est négative dans ce modèle.**

### Q1.A.II.2.c

> [!INDICATION]
> Observez comment les quatre donneurs sont reliés dans B. Comparez la réorganisation nécessaire à celle de la chaîne ouverte.

#### Solution

Dans le macrocycle B, la fermeture de l’anneau maintient déjà les quatre azotes proches d’une disposition de coordination. Il reste des ajustements possibles, mais le coût enthalpique et la perte d’entropie de réorganisation sont plus faibles qu’avec A. **Au premier ordre, on peut négliger les deux termes de réorganisation pour B dans le modèle du sujet.**

### Q1.A.II.2.d

> [!INDICATION]
> Écrivez le bilan une fois chaque ligand réorganisé. Repérez les liaisons formées et le nombre de molécules d’eau libérées dans les deux cas. Utilisez ensuite B pour estimer les termes de cette étape.

#### Solution

Les deux ligands réorganisés présentent quatre azotes donneurs au nickel. Dans chaque bilan, quatre liaisons Ni–N remplacent quatre liaisons Ni–O, et quatre molécules d’eau sont libérées. Il est donc raisonnable d’attribuer à cette étape des grandeurs proches pour A et B dans le modèle du sujet. Comme la réorganisation de B est faible, le tableau 4 indique **une enthalpie standard négative pour la complexation** (de l’ordre de $-62\ \mathrm{kJ\,mol^{-1}}$) et **une entropie standard positive** (de l’ordre de $+86\ \mathrm{J\,K^{-1}\,mol^{-1}}$). Le bilan exothermique des liaisons et la libération des eaux de coordination rendent compte de ces signes.

### Q1.A.II.2.e

> [!INDICATION]
> À $298\ \mathrm{K}$, comparez directement l’écart d’enthalpie à la contribution de l’écart d’entropie. Expliquez leur signe à partir des étapes précédentes.

#### Solution

La réorganisation plus coûteuse de A rend sa complexation moins exothermique et lui fait perdre davantage d’entropie. Les écarts B moins A lus ou calculés à partir du tableau 4 valent

$$\Delta\Delta_\mathrm{r}H^\circ=-17{,}5\ \mathrm{kJ\,mol^{-1}}$$

$$\Delta\Delta_\mathrm{r}S^\circ=+19{,}3\ \mathrm{J\,K^{-1}\,mol^{-1}}$$

$$-T\Delta\Delta_\mathrm{r}S^\circ\simeq -5{,}8\ \mathrm{kJ\,mol^{-1}}$$

$$\Delta\Delta_\mathrm{r}G^\circ\simeq -23{,}3\ \mathrm{kJ\,mol^{-1}}$$

La différence de $\log K^\circ$ est $4{,}1$, soit un rapport des constantes de l’ordre de $10^4$ en faveur de B. **L’effet macrocycle a ici une origine principalement enthalpique, avec un renfort entropique.**

> [!METHODE]
> Comparez $\Delta H^\circ$ et $T\Delta S^\circ$ dans la même unité. Une différence de plusieurs unités de $\log K^\circ$ reste possible pour une différence d’enthalpie libre de quelques dizaines de kilojoules par mole.

### Q1.A.III.1

> [!INDICATION]
> Après la première substitution, repérez le nucléophile et le groupe partant encore présents. Sur quelle autre molécule pourraient-ils réagir ?

#### Solution

Après une première $\mathrm{S_N2}$ sur le 1,2-dibromoéthane, une même molécule porte une extrémité bromoéthyle et des azotes nucléophiles. Pour fermer le cycle, l’azote terminal opposé attaque le carbone lié au brome et expulse $\mathrm{Br^-}$. L’extrémité bromoéthyle peut aussi subir l’attaque d’une amine d’une autre molécule. Inversement, un azote de l’intermédiaire peut attaquer un autre dibromoéthane. **Ces substitutions intermoléculaires donnent des produits d’alkylation multiples, notamment des oligomères.**

### Q1.A.III.2

> [!INDICATION]
> Écrivez les vitesses de disparition du même intermédiaire par les deux voies. Dans laquelle figure la concentration d’un partenaire extérieur ?

#### Solution

Avec $I$ l’intermédiaire qui peut se cycliser et $P$ un partenaire extérieur, les vitesses locales des deux voies sont

$$v_\mathrm{intra}=k_\mathrm{intra}[I]$$

$$v_\mathrm{inter}=k_\mathrm{inter}[I][P]$$

À concentration plus faible, le rapport $v_\mathrm{inter}/v_\mathrm{intra}$ diminue proportionnellement à $[P]$. **La haute dilution favorise la cyclisation parmi les voies de consommation de l’intermédiaire déjà formé.**

> [!PIEGE]
> La dilution peut ralentir la première substitution, qui fait intervenir deux partenaires distincts. Le gain de sélectivité vient de la compétition qui suit cette étape.

### Q1.A.III.3

> [!INDICATION]
> Reprenez le rôle de la géométrie de coordination dans la préorganisation. Que devient la distance entre les deux extrémités réactives ?

#### Solution

La coordination de la chaîne polyaminée au nickel maintient ensemble ses donneurs azotés. Elle rapproche l’azote terminal et le carbone porteur du brome à l’autre extrémité de l’intermédiaire et favorise une orientation compatible avec la substitution intramoléculaire. Le métal agit comme **gabarit de cyclisation** et accroît la concentration effective de l’extrémité nucléophile au voisinage de l’électrophile.

### Q1.A.III.4

> [!INDICATION]
> Examinez le volume de solvant par mole de produit, puis demandez-vous sous quelle forme se trouve le ligand en fin de réaction.

#### Solution

La haute dilution exige de grands volumes de solvant, ce qui limite la production par unité de volume et accroît les coûts de traitement du mélange. Le macrocycle coordonne fortement le nickel. Obtenir le ligand libre et pur impose donc une décomplexation et une élimination poussée du nickel résiduel. **Le procédé tel qu’il est décrit se prête mal à la production en grande quantité de ligand pur.**

### Q1.A.III.5

> [!INDICATION]
> Repérez le carbone électrophile du bromoester. Placez d’abord un bras identique sur chacun des quatre azotes, puis transformez les esters en carboxylates.

#### Solution

Chaque amine secondaire du 1,4,7,10-tétraazacyclododécane attaque par son doublet le carbone $\mathrm{CH_2Br}$ du bromoacétate de méthyle. Le bromure part par $\mathrm{S_N2}$, puis une base déprotone l’ammonium intermédiaire. Quatre substitutions, avec quatre équivalents de bromoester et une base pour capter les protons libérés, donnent le tétraester où chaque azote porte un bras $\mathrm{{-}CH_2CO_2Me}$. On saponifie les quatre esters en milieu aqueux basique. On obtient **le DOTA sous forme tétracarboxylate**, avec un bras $\mathrm{{-}CH_2CO_2^-}$ par azote. Une acidification permet d’isoler la forme acide.

> [!METHODE]
> La position du brome fixe la connectivité du bras. L’azote se lie au méthylène par substitution. La fonction ester sert à introduire le carboxylate à l’étape suivante.

## Problème 1 · Partie B — Les agents de contraste dans l’organisme

**B.I. Détermination de la structure des complexes de gadolinium**

> [!METHODE]
> En fluorescence résolue dans le temps, l’impulsion établit une population initiale d’états excités. La décroissance qui suit combine les voies radiatives et l’ensemble des voies de dissipation non radiatives du modèle.

### Q1.B.I.1

> [!INDICATION]
> Écrire la variation de la concentration excitée après l’arrêt de l’irradiation. Chacune des deux voies puise dans le même réactif.

> [!INDICATION]
> Une fois la concentration calculée, identifier la voie qui émet effectivement les photons.

#### Solution

Après l’excitation, les deux voies de désexcitation sont des actes du premier ordre parallèles. La disparition du complexe excité suit donc la loi

$$\frac{\mathrm d[\mathrm C^*]}{\mathrm dt} = -(k_1+k_2)[\mathrm C^*].$$

En posant $k_{\mathrm{obs}}=k_1+k_2$ et en intégrant à partir de l’extinction de l’irradiation, on obtient

$$\boxed{I(t)=I(0)\exp(-k_{\mathrm{obs}}t).}$$

Le flux de photons émis est proportionnel à la vitesse de la seule voie radiative, donc $I(0)$ est proportionnelle à $k_1[\mathrm C^*](0)$ pour une géométrie de détection fixée.

> [!METHODE]
> Pour des voies parallèles d’ordre un, les probabilités de sortie de l’état excité par unité de temps s’ajoutent. Ce réflexe donne directement la constante de décroissance. La fraction des désexcitations qui émettent un photon vaut $k_1/(k_1+k_2)$ si chaque acte radiatif en émet un.

### Q1.B.I.2

> [!INDICATION]
> Écrire la force de rappel sur chacun des deux atomes, puis soustraire leurs accélérations pour obtenir le mouvement de leur séparation.

#### Solution

Pour un faible écart $x$ à la longueur d’équilibre, la soustraction des deux équations de Newton conduit à l’équation du mouvement relatif

$$\mu\ddot{x}+\kappa x=0.$$

La masse réduite est

$$\mu=\frac{m_A m_B}{m_A+m_B}.$$

On en déduit la fréquence de vibration

$$\boxed{\nu=\frac{1}{2\pi}\sqrt{\frac{\kappa}{\mu}}.}$$

> [!METHODE]
> Dans un modèle diatomique libre, le mouvement du centre de masse se sépare du mouvement relatif. Comme les deux atomes se déplacent, la réponse vibrationnelle fait intervenir une masse réduite. Si l’un des atomes devient très lourd devant l’autre, la masse réduite tend vers la masse de l’atome léger.

### Q1.B.I.3

> [!INDICATION]
> Relier la raideur à l’énergie potentielle de la liaison. Comparer ensuite les structures électroniques des isotopes H et D.

#### Solution

H et D sont deux isotopes du même élément. Ils ont la même charge nucléaire et le même cortège électronique. À géométrie fixée, leur substitution laisse donc pratiquement inchangée la courbe d’énergie électronique de la liaison avec O. **On assimile les deux raideurs**, qui mesurent la courbure de cette courbe au voisinage du minimum.

### Q1.B.I.4

> [!INDICATION]
> Comparer les masses réduites à raideur égale, puis suivre la chaîne qui relie la fréquence de vibration à la constante de vitesse observée.

#### Solution

La masse réduite est une fonction croissante de la masse de l’atome lié à O. On a donc $\mu_{\mathrm{OD}}>\mu_{\mathrm{OH}}$ et $\nu_{\mathrm{OD}}<\nu_{\mathrm{OH}}$ à raideurs égales. La désexcitation vibrationnelle est alors plus rapide avec la liaison O–H. En prenant la contribution radiative sensiblement identique, $k_{\mathrm{obs}}(\mathrm{H_2O})$ est supérieur à $k_{\mathrm{obs}}(\mathrm{D_2O})$. Puisque $\Delta k_{\mathrm{obs}}=\alpha n$ avec $n>0$, **$\alpha$ est positif**.

### Q1.B.I.5

> [!INDICATION]
> Distinguer le nombre de molécules d’eau d’un complexe individuel du nombre déduit d’une mesure de fluorescence sur toute la solution.

#### Solution

Chaque complexe possède un nombre entier de molécules d’eau coordonnées. La fluorescence mesure un ensemble de complexes et le $n$ obtenu par la relation empirique s’interprète comme un **nombre d’hydratation moyen**. Une population majoritairement monohydratée et une petite fraction de complexes dihydratés peuvent ainsi donner $n=1{,}1$. La valeur est compatible avec une molécule d’eau liée au complexe majoritaire.

> [!PIEGE]
> Une valeur expérimentale proche de 1 confirme l’hydratation majoritaire à une molécule d’eau. Plusieurs populations différentes peuvent conduire à cette même moyenne.

### Q1.B.I.6

> [!INDICATION]
> Relier le nombre d’onde IR à la fréquence de vibration. Réutiliser la comparaison des masses réduites.

#### Solution

Le nombre d’onde d’une vibration est $\widetilde{\nu}=\nu/c_{\mathrm{lumière}}$. La masse réduite plus grande de O–D déplace les bandes d’élongation de l’eau coordonnée **vers des nombres d’onde plus faibles**. Dans le modèle harmonique local,

$$\frac{\widetilde{\nu}_{\mathrm{OD}}}{\widetilde{\nu}_{\mathrm{OH}}}=\sqrt{\frac{\mu_{\mathrm{OH}}}{\mu_{\mathrm{OD}}}}.$$

**B.II. Stabilité thermodynamique de l’agent de contraste dans le milieu physiologique**

> [!METHODE]
> Une constante de formation intrinsèque se rapporte à des espèces bien définies. À pH imposé, une constante apparente peut se rapporter à toutes les formes libres du ligand réunies. La conversion passe par la fraction dont la forme est apte à complexer le métal.

### Q1.B.II.1.a

> [!INDICATION]
> Partir des équilibres de formation du complexe et de dissociation des acides. Suivre l’ordre dans lequel le ligand entièrement déprotoné reprend des protons.

#### Solution

La dissociation du complexe est l’inverse de sa formation. Pour chaque proton fixé par le ligand libéré, on ajoute ensuite un équilibre de protonation, inverse de l’équilibre d’acidité correspondant. Les constantes se multiplient.

$$\widetilde K_0=\frac{1}{\beta}.$$

$$\widetilde K_A=\frac{1}{\beta K_5}.$$

$$\widetilde K_B=\frac{1}{\beta K_5K_4}.$$

$$\widetilde K_C=\frac{1}{\beta K_5K_4K_3}.$$

$$\widetilde K_D=\frac{1}{\beta K_5K_4K_3K_2}.$$

$$\widetilde K_E=\frac{1}{\beta K_5K_4K_3K_2K_1}.$$

> [!METHODE]
> Inverser une équation inverse sa constante. Additionner des équations multiplie leurs constantes. Pour une suite d’acidités, le dernier équilibre écrit dans le sens de la déprotonation est le premier à inverser quand on part de la base entièrement déprotonée.

### Q1.B.II.1.b

> [!INDICATION]
> Faire le bilan de matière sur le ligand passé en solution après dissociation. Exprimer ses concentrations à l’aide d’une seule forme du ligand.

#### Solution

On prend la convention de l’énoncé avec $c^\circ$ implicite. Posons $g=[\mathrm{Gd}^{3+}]_{\text{relargué}}$ et $h=[\mathrm{H_3O^+}]$. Pour $i$ de 1 à 5, les équilibres acido-basiques donnent

$$[\mathrm{H}_i\mathrm{Z}^{(i-5)}]=[\mathrm{Z}^{5-}]\frac{h^i}{\prod_{j=0}^{i-1}K_{5-j}}.$$

La dissociation de chaque complexe libère un ion gadolinium et un ligand. Le bilan de matière donne

$$g=[\mathrm{Z}^{5-}]\left(1+\sum_{i=1}^{5}\frac{h^i}{\prod_{j=0}^{i-1}K_{5-j}}\right).$$

En multipliant ce bilan par $g$ et en utilisant $\beta=[\mathrm{Gd(Z)}^{2-}]/(g[\mathrm{Z}^{5-}])$, il vient

$$\boxed{g^2=\frac{[\mathrm{Gd(Z)}^{2-}]}{\beta}\left(1+\sum_{i=1}^{5}\frac{h^i}{\prod_{j=0}^{i-1}K_{5-j}}\right).}$$

> [!METHODE]
> Le facteur $D(h)$ est le rapport entre la concentration totale de ligand non fixé au gadolinium et la concentration de $\mathrm{Z}^{5-}$ lorsque les équilibres considérés sont uniquement acido-basiques. L’inverse est donc la fraction libre sous la forme complexante. Cette écriture se retrouve pour d’autres ligands polyacides.

### Q1.B.II.1.c

> [!INDICATION]
> La concentration du complexe est reliée à la concentration initiale par le bilan de gadolinium. À quel endroit l’hypothèse de faible relargage simplifie-t-elle le calcul ?

#### Solution

Soit $D(h)$ le facteur entre parenthèses obtenu en Q1.B.II.1.b. La conservation du gadolinium impose $[\mathrm{Gd(Z)}^{2-}]=C_0-g$. Si $g\ll C_0$, cette concentration s’assimile à $C_0$ et l’on obtient

$$\boxed{g\simeq\sqrt{\frac{C_0}{\beta_{\mathrm{app}}}}.}$$

La constante apparente est

$$\boxed{\beta_{\mathrm{app}}=\frac{\beta}{D(h)}.}$$

### Q1.B.II.1.d

> [!INDICATION]
> Comparer les termes successifs du facteur de protonation en calculant le rapport de chacun au précédent. Les écarts entre le pH et les différents $\mathrm{p}K_i$ donnent tous ces rapports.

#### Solution

À $\mathrm{pH}=7{,}4$, les rapports $h/K_i$ pour $i=5$, $4$ et $3$ valent respectivement $10^3$, $10^{1{,}4}$ et $10^{-3}$. Les deux rapports suivants sont encore plus petits. Dans $D(h)$, les termes de rangs 1, 2 et 3 valent ainsi $10^3$, $10^{4{,}4}$ et $10^{1{,}4}$. Celui de rang 2, associé à $\mathrm{H_2Z}^{3-}$, domine. Il vient

$$\boxed{\log_{10}\beta_{\mathrm{app}}\simeq 22{,}4-4{,}4.}$$

On obtient donc $\beta_{\mathrm{app}}\simeq 10^{18}$.

**La complexation reste très favorisée par rapport à la dissociation à ce pH** dans le modèle sans cations concurrents. Le rapport $g/C_0$ est très petit tant que la valeur numérique de $C_0$ en $\mathrm{mol\,L^{-1}}$ est grande devant $10^{-18}$.

> [!PIEGE]
> À pH fixé, comparer séparément les $\mathrm{p}K_i$ au pH donne les rapports entre deux formes voisines. Pour identifier la forme la plus abondante, suivre l’ensemble de la chaîne. Les termes successifs de $D(h)$ augmentent tant que le rapport dépasse 1, puis décroissent.

### Q1.B.II.2

> [!INDICATION]
> Reprendre le bilan sur le ligand sorti du complexe. La présence d’un cation M donne une forme supplémentaire du ligand à comptabiliser.

#### Solution

La complexation du ligand libre par le métal concurrent donne

$$[\mathrm{M(Z)}^{(n-5)}]=\beta_M[\mathrm M^{n+}][\mathrm Z^{5-}].$$

L’exposant $(n-5)$ désigne la charge algébrique du complexe. La concentration en ligand sorti du complexe du gadolinium est toujours $g$. Elle inclut maintenant le ligand fixé à M, donc

$$g=[\mathrm Z^{5-}]\left(D(h)+\beta_M[\mathrm M^{n+}]\right).$$

En utilisant la loi de formation du complexe du gadolinium et en prenant $[\mathrm{Gd(Z)}^{2-}]\simeq C_0$ lorsque le relargage est faible, on trouve

$$\boxed{g\simeq\sqrt{\frac{C_0}{\beta_{\mathrm{physio}}}}.}$$

$$\boxed{\beta_{\mathrm{physio}}=\frac{\beta}{D(h)+\beta_M[\mathrm M^{n+}]}.}$$

La concentration de M est celle du cation **libre** à l’équilibre, dans la convention de l’énoncé. La présence de M diminue la constante apparente.

> [!METHODE]
> Si plusieurs cations sont en solution et que chacun ne fixe que $\mathrm Z^{5-}$ en proportion 1:1, chaque complexe concurrent ajoute son terme $\beta_M[\mathrm M^{n+}]$ au dénominateur de la constante apparente. Un bilan supplémentaire sur M est nécessaire si on ne connaît que sa concentration totale et que sa complexation est significative.

### Q1.B.II.3.a

> [!INDICATION]
> La donnée de toxicité porte sur le gadolinium libre. Remonter d’abord à la concentration initiale de complexe, puis utiliser le volume sanguin par kilogramme.

#### Solution

Le seuil donné pour le gadolinium libre est $g_{\mathrm{lim}}=10^{-5}\ \mathrm{mol\,L^{-1}}$. La concentration initiale correspondante en complexe est $C_{0,\mathrm{lim}}\simeq\beta_{\mathrm{physio}}g_{\mathrm{lim}}^2$ dans la convention où $c^\circ$ est implicite.

$$C_{0,\mathrm{lim}}\simeq10^{-3}\ \mathrm{mol\,L^{-1}}.$$

Le seuil libre représente alors environ 1 % de la concentration initiale, ce qui est cohérent avec l’approximation. Pour un volume sanguin par unité de masse $V_{\mathrm s}/m=0{,}070\ \mathrm{L\,kg^{-1}}$, la dose calculée est

$$D_{\mathrm{lim}}=C_{0,\mathrm{lim}}\frac{V_{\mathrm s}}m.$$

$$\boxed{D_{\mathrm{lim}}\simeq 7{,}0\times10^{-5}\ \mathrm{mol\,kg^{-1}}.}$$

> [!PIEGE]
> Le seuil de toxicité du modèle est une concentration libre. Appliquer directement le volume sanguin à ce seuil donnerait une quantité de gadolinium libre et sous-estimerait la quantité initiale de chélate. La masse de la souris se simplifie si l’on emploie dès le début le volume sanguin par kilogramme.

### Q1.B.II.3.b

> [!INDICATION]
> Comparer le temps nécessaire pour établir l’équilibre et le temps pendant lequel le complexe reste dans l’organisme.

#### Solution

La dose létale expérimentale est environ 70 fois celle du modèle. L’équilibre utilisé dans le calcul décrit un état final. La dissociation du chélate est susceptible d’être suffisamment lente pour qu’une partie importante du complexe soit éliminée avant la libération des ions $\mathrm{Gd}^{3+}$. **L’inertie cinétique et l’élimination du complexe** expliquent ainsi que la dose expérimentale puisse être plus élevée que la dose prévue à l’équilibre.

### Q1.B.II.3.c

> [!INDICATION]
> Partir de la dose expérimentale ramenée au niveau imposé par l’énoncé. Passer de cette dose par kilogramme à une quantité de matière puis au volume de la solution préparée.

#### Solution

Pour les données de l’exercice, la dose retenue vaut $5{,}0/50=0{,}10\ \mathrm{mmol\,kg^{-1}}$. La quantité de complexe correspondante pour une masse de $70\ \mathrm{kg}$ est donc $n=7{,}0\ \mathrm{mmol}$. Avec une solution à $C_{\mathrm{inj}}=0{,}5\ \mathrm{mol\,L^{-1}}$, son volume vaut

$$V_{\mathrm{inj}}=\frac{n}{C_{\mathrm{inj}}}.$$

$$\boxed{V_{\mathrm{inj}}\simeq14\ \mathrm{mL}.}$$

Le volume sanguin permet d’estimer une concentration après dilution. Le calcul du volume demandé utilise la dose en quantité de matière par kilogramme.

## Problème 1 · Partie C — Effet de l’agent de contraste sur l’image IRM

> [!METHODE]
> Dans une substitution sur un complexe métallique, suivre la coordinence permet de distinguer des mécanismes qui donnent le même bilan chimique. Les lettres $a$ et $b$ servent uniquement à suivre l’origine de deux molécules d’eau.

### Q1.C.1

> [!INDICATION]
> Pour chaque mécanisme, déterminer si la liaison entrante se forme avant, pendant ou après la rupture de la liaison sortante.

> [!INDICATION]
> Associer un maximum à chaque acte élémentaire. Quand un complexe intermédiaire a une durée de vie propre, placer son minimum entre les deux maxima.

#### Solution

On note $X$ le fragment chélaté du gadolinium, $a$ l’eau initialement coordonnée et $b$ l’eau entrante. Les trois chemins conduisent de $Xa+b$ à $Xb+a$.

**Voie dissociative.** Il y a d’abord rupture de la liaison Gd–$a$, puis fixation de $b$. L’intermédiaire est le complexe de coordinence inférieure $X$.

$$Xa \rightleftharpoons X+a.$$

$$X+b \rightleftharpoons Xb.$$

**Voie concertée.** La formation de Gd–$b$ et la rupture de Gd–$a$ appartiennent au même acte élémentaire.

$$Xa+b\rightleftharpoons Xb+a.$$

**Voie associative.** Il y a d’abord fixation de $b$, puis départ de $a$. L’intermédiaire est le complexe de coordinence supérieure $Xab$.

$$Xa+b\rightleftharpoons Xab.$$

$$Xab\rightleftharpoons Xb+a.$$

Sur les profils qualitatifs ci-dessous, les sommets sont les états de transition, $I_{\mathrm d}$ représente $X+a+b$ et $I_{\mathrm a}$ représente $Xab$. La coordonnée réactionnelle croît de gauche à droite.

```text
Voie dissociative      Voie concertée        Voie associative
E                      E                     E
↑        /\    /\      ↑         /\          ↑        /\    /\
|       /  \__/  \     |        /  \         |       /  \__/  \
|  ____/    Id    \__  |  _____/    \_____   |  ____/    Ia    \__
+------------------→   +------------------→  +------------------→
```

> [!METHODE]
> Un profil à deux maxima permet de repérer un intermédiaire dans la vallée. La coordinence de cet intermédiaire indique le type de première étape. Elle diminue si un ligand part et augmente si un ligand supplémentaire se fixe.

### Q1.C.2

> [!INDICATION]
> Repérer la molécularité du départ simple et celle de la substitution concertée. Pour la voie associative, écrire les termes de production et de disparition de son intermédiaire.

#### Solution

On considère la vitesse initiale de formation de $Xb$ et une quantité d’eau $b$ très supérieure à celle d’eau $a$ libre.

**Voie dissociative.** Si le départ de $a$ est l’étape lente et que $b$ capte rapidement le complexe vacant, la vitesse est celle de la dissociation unimoléculaire.

$$v_{\mathrm d}=k_{\mathrm d}[Xa].$$

**Voie concertée.** L’échange direct est un acte bimoléculaire.

$$v_{\mathrm c}=k_{\mathrm c}[Xa][b].$$

**Voie associative.** Avec $k_+$ et $k_-$ pour l’association et son inverse, et $k_2$ pour la perte de $a$ par l’intermédiaire, l’approximation de l’état quasi stationnaire donne

$$[Xab]\simeq\frac{k_+[Xa][b]}{k_-+k_2}.$$

On en déduit

$$v_{\mathrm a}\simeq\frac{k_+k_2}{k_-+k_2}[Xa][b].$$

Lorsque l’association est lente par rapport au départ de $a$ et que ce départ l’emporte sur la perte de $b$, la constante bimoléculaire se réduit à $k_+$.

> [!PIEGE]
> L’ordre global d’une succession d’étapes dépend de la dynamique de l’intermédiaire et des conditions d’observation. La molécularité s’applique à un seul acte élémentaire. Le calcul ci-dessus concerne le début de l’échange, avant que la voie inverse depuis $Xb$ contribue significativement.

### Q1.C.3

> [!INDICATION]
> Repérer le rôle singulier de l’eau entrante dans l’expérience. Peut-on faire varier significativement son activité tout en conservant l’eau comme solvant ?

#### Solution

L’eau entrante est le solvant. Son activité est pratiquement constante et sa concentration reste pratiquement inchangée pendant l’échange. Elle est donc absorbée dans la constante de vitesse mesurée pour les voies concertée et associative. **Les trois voies présentent un ordre apparent de un** pour le complexe dans ces conditions.

> [!METHODE]
> Une espèce présente en grand excès fournit un facteur pratiquement constant dans une loi de vitesse. Le produit de ce facteur et de la constante intrinsèque s’appelle une constante apparente. Le résultat s’applique aussi lorsqu’on suit une hydrolyse dans l’eau.

### Q1.C.4

> [!INDICATION]
> Écrire le quotient d’activités associé à la formation de l’état de transition. En déduire sa concentration, puis la vitesse de formation de C.

#### Solution

Notons $X^\#$ le complexe activé $[A\cdots B]^\#$. L’hypothèse de prééquilibre donne

$$K^\#=\frac{\gamma^\#[X^\#]c^\circ}{\gamma_A\gamma_B[A][B]}.$$

La vitesse est $v=\nu[X^\#]$. En l’identifiant à $k[A][B]$, on tire

$$\boxed{k=\frac{\nu K^\#}{c^\circ}\frac{\gamma_A\gamma_B}{\gamma^\#}.}$$

### Q1.C.5

> [!INDICATION]
> Poser $x=h\nu/(k_{\mathrm B}T)$. Développer le dénominateur à son premier ordre non nul autour de $x=0$.

#### Solution

Pour $x=h\nu/(k_{\mathrm B}T)\ll1$, $1-\exp(-x)\simeq x$. En remplaçant $K^\#$ par l’expression donnée, le facteur $\nu$ s’élimine.

$$\boxed{k\simeq\frac{k_{\mathrm B}T}{h\,c^\circ}K\frac{\gamma_A\gamma_B}{\gamma^\#}.}$$

> [!PIEGE]
> À cet ordre, remplacer seulement l’exponentielle par 1 annule le dénominateur. Il faut conserver le premier terme qui subsiste après la soustraction.

### Q1.C.6

> [!INDICATION]
> Faire tendre la fréquence vers l’infini dans la définition qui relie $K^\#$ et $K$. Revenir ensuite au résultat de la question précédente et examiner les coefficients d’activité.

#### Solution

Dans la limite $\nu\to+\infty$ utilisée pour définir l’enthalpie libre standard d’activation, le facteur $1/[1-\exp(-h\nu/(k_{\mathrm B}T))]$ tend vers 1. Ainsi,

$$K=\exp\!\left(-\frac{\Delta_r G^{0\#}}{RT}\right).$$

Dans l’expression obtenue en Q1.C.5, on assimile les coefficients d’activité à 1 pour une solution idéale diluée, ou plus généralement leur rapport $\gamma_A\gamma_B/\gamma^\#$ à 1. On retrouve

$$\boxed{k\simeq\frac{k_{\mathrm B}T}{h\,c^\circ}\exp\!\left(-\frac{\Delta_r G^{0\#}}{RT}\right).}$$

> [!METHODE]
> Les deux limites jouent des rôles distincts dans le modèle du sujet. La limite de haute fréquence sert à identifier $K$ par la définition de $\Delta_r G^{0\#}$. Le développement de basse fréquence fournit le préfacteur cinétique, une fois le mode réactionnel isolé dans la relation entre $K^\#$ et $K$.

### Q1.C.7

> [!INDICATION]
> Reprendre le quotient d’activités avec un réactif unique. Vérifier que le préfacteur obtenu a bien les dimensions d’une constante de vitesse d’ordre un.

#### Solution

Pour un acte unimoléculaire, $K^\#=a_{X^\#}/a_A$. Les deux facteurs $1/c^\circ$ se simplifient. Avec les approximations précédentes, on obtient

$$\boxed{k\simeq\frac{k_{\mathrm B}T}{h}\exp\!\left(-\frac{\Delta_r G^{0\#}}{RT}\right).}$$

La constante de vitesse est ici en $\mathrm{s^{-1}}$.

### Q1.C.8

> [!INDICATION]
> Rappeler la dérivée de l’enthalpie libre molaire par rapport à la pression à température fixée. L’appliquer à l’écart qui intervient dans l’exponentielle.

#### Solution

À température constante, la dérivée d’une enthalpie libre molaire par rapport à la pression est un volume molaire. Le volume d’activation mesure **la variation de volume molaire du système pour passer des réactifs à l’état de transition**, en tenant compte de leur environnement de solvatation.

$$\Delta_r V^\#=\left(\frac{\partial \Delta_r G^{0\#}}{\partial P}\right)_T.$$

Un volume d’activation positif correspond à une diminution de $k$ quand on augmente la pression.

### Q1.C.9

> [!INDICATION]
> Lire ensemble les signes du volume et de l’entropie d’activation. Demander dans quel mécanisme l’état de transition peut être à la fois moins compact et moins contraint.

#### Solution

Pour les complexes à base de DTPA et de DOTA, le tableau 5 donne des volumes d’activation positifs, respectivement $12{,}5$ et $10{,}5\ \mathrm{cm^3\,mol^{-1}}$, et des entropies d’activation également positives, respectivement $53$ et $49\ \mathrm{J\,K^{-1}\,mol^{-1}}$. Le volume augmente et la perte d’une molécule d’eau coordonnée libère des degrés de liberté. Ces deux indices indiquent un état de transition à caractère dissociatif. **Parmi les trois mécanismes proposés, on retient la voie dissociative pour les deux complexes.**

> [!METHODE]
> Le volume d’activation traduit la réponse de la vitesse à la pression et dépend aussi de la solvatation. La convergence des indices de volume et d’entropie soutient l’attribution à la voie dissociative dans le modèle proposé.

### Q1.C.10

> [!INDICATION]
> Dans le mécanisme retenu, identifier la liaison qui doit être altérée pour atteindre l’état de transition.

#### Solution

Dans la voie dissociative, la liaison de coordination Gd–O avec l’eau sortante est affaiblie au cours de l’activation. Il faut fournir de l’énergie pour l’étirer avant le départ de l’eau. Cela explique **l’enthalpie standard d’activation positive**, de l’ordre de $50\ \mathrm{kJ\,mol^{-1}}$ pour les deux complexes.

### Q1.C.11

> [!INDICATION]
> Pour chacune des deux voies restantes, peser les effets de la coordination d’une molécule entrante et de la perte de la molécule sortante.

#### Solution

- **Voie associative.** Le rapprochement et la fixation d’une seconde molécule d’eau conduisent à un état de transition plus compact, où cette molécule perd des degrés de liberté. On attend $\Delta_r V^\#<0$ et $\Delta_r S^{0\#}<0$, avec des amplitudes typiques de l’ordre de $10\ \mathrm{cm^3\,mol^{-1}}$ et de quelques dizaines de $\mathrm{J\,K^{-1}\,mol^{-1}}$.
- **Voie concertée.** Les effets opposés de l’entrée et du départ de l’eau se compensent en partie. Les amplitudes attendues sont plus faibles, proches de zéro pour un échange synchrone. Le signe résiduel dépend du degré d’avancement de chacune des deux modifications de liaison dans l’état de transition.

### Q1.C.12

> [!INDICATION]
> Décomposer l’enthalpie libre d’activation en contributions enthalpique et entropique. Chercher l’ordonnée qui ôte le facteur $T$ du préfacteur avant de prendre le logarithme.

#### Solution

On mesure $k$ à plusieurs températures et on utilise $\Delta_r G^{0\#}=\Delta_r H^{0\#}-T\Delta_r S^{0\#}$. Pour l’équation bimoléculaire (1), la linéarisation donne

$$\ln\!\left(\frac{khc^\circ}{k_{\mathrm B}T}\right)=\frac{\Delta_r S^{0\#}}R-\frac{\Delta_r H^{0\#}}R\frac1T.$$

On trace l’ordonnée logarithmique en fonction de $1/T$ sur une plage où les paramètres d’activation sont sensiblement constants. L’enthalpie d’activation est $-R$ fois la pente et l’entropie d’activation est $R$ fois l’ordonnée à l’origine. Pour les constantes unimoléculaires du tableau 5, on supprime $c^\circ$ dans le logarithme conformément à Q1.C.7.

> [!PIEGE]
> Dans un tracé d’Eyring, il faut tenir compte du facteur $T$ du préfacteur. Le logarithme d’un rapport sans dimension permet aussi de lire l’ordonnée à l’origine directement sous la forme $\Delta_r S^{0\#}/R$.

### Q1.C.13

> [!INDICATION]
> Maintenir une variable expérimentale fixe et linéariser l’autre dépendance de $k$ en prenant un logarithme.

#### Solution

On maintient la température fixe et on mesure la constante de vitesse à plusieurs pressions. Sur un domaine où le volume d’activation varie peu, l’équation (2) donne

$$\ln\!\left(\frac{k(P)}{k(P_{\mathrm{ref}})}\right)=-\frac{\Delta_r V^\#}{RT}(P-P_{\mathrm{ref}}).$$

Le produit de la pente par $-RT$ donne $\Delta_r V^\#$. Avec $P$ en pascals, le résultat est en $\mathrm{m^3\,mol^{-1}}$.

### Q1.C.14

> [!INDICATION]
> Relier successivement l’irrigation, la quantité d’eau et de complexe dans le tissu, puis l’intensité du signal au codage de l’image donné dans le sujet.

#### Solution

Dans les conditions d’acquisition du sujet, les zones les plus irriguées contiennent davantage d’eau, donc davantage de protons susceptibles de contribuer au signal. L’irrigation y favorise aussi l’apport du complexe de gadolinium. Le renouvellement rapide de l’eau coordonnée transmet l’effet du complexe aux molécules d’eau environnantes. Dans le modèle qui associe un signal intense à une zone blanche, **les régions cancéreuses, fortement hydratées et irriguées, apparaissent plus claires** que les régions moins irriguées.

> [!PIEGE]
> Dans le modèle dissociatif retenu, le départ de l’eau coordonnée est unimoléculaire. L’hydratation accrue augmente le nombre de protons qui contribuent au signal dans la zone observée, sans imposer une augmentation de la constante d’échange elle-même.

## Problème 2 · Partie A — Synthèse du synthon A

On suit les protections du tartrate, puis les deux étapes qui fixent le squelette de **C**. La réaction de Horner–Wadsworth–Emmons sert ensuite à allonger deux fois la chaîne. Dans les formules condensées, Bn désigne le benzyle et Me le méthyle.

### Q2.A.I.1.a

> [!INDICATION]
> Aux deux centres, comparez les listes d'atomes portés par le carbone de l'ester et par le carbone stéréogène voisin. Repérez ensuite le côté où se trouve l'hydrogène.

#### Solution

À chacun des centres du tartrate **0**, les priorités CIP décroissent dans l'ordre OH, $\mathrm{CO_2Et}$, carbone stéréogène voisin, H. Au deuxième rang, le carbone de l'ester est considéré comme lié à $[\mathrm{O,O,O}]$, contre $[\mathrm{O,C,H}]$ pour le carbone stéréogène voisin. Au centre du haut de l'annexe A, le parcours des trois premiers substituants est antihoraire mais H pointe vers l'observateur. Au centre du bas, il est horaire et H pointe vers l'arrière. **Le composé est donc le tartrate de diéthyle $(2R,3R)$, chiral**, dont l'image dans un miroir est le $(2S,3S)$.

> [!PIEGE]
> Une liaison double est traitée par duplication de l'atome pour l'ordre CIP. La présence de deux centres stéréogènes avec les mêmes quatre types de substituants ne suffit pas à rendre la molécule méso.

### Q2.A.I.1.b

> [!INDICATION]
> Identifiez ce que l'orthoformiate protège et ce qui reste accessible à l'hydrure. Suivez les deux carbones des carbonyles.

#### Solution

L'orthoformiate réunit les deux oxygènes du diol secondaire dans un orthoester cyclique stable dans les conditions basiques de réduction. Cette protection évite que les deux OH consomment de l'hydrure et servira à la préparation du chlorure **4**. Après réduction et hydrolyse du milieu réactionnel, **2** possède le squelette $\mathrm{HOCH_2{-}CH(O_A){-}CH(O_B){-}CH_2OH}$, avec le pont cyclique $\mathrm{O_A{-}CH(OEt){-}O_B}$ de **1**. La géométrie des deux centres est conservée. Chaque ester a donné $\mathrm{CH_2OH}$ après addition d'hydrure, départ de l'éthanolate, nouvelle addition et protonation. Le THF, éther aprotique, solvate le réactif. À l'état anhydre, il préserve l'hydrure d'une réaction avec l'eau qui dégagerait du dihydrogène.

### Q2.A.I.1.c

> [!INDICATION]
> Cherchez les deux protons labiles de **2**. Quel type d'éther donne la réaction d'un alcoolate avec le bromure de benzyle ?

#### Solution

NaH transforme les deux OH primaires en alcoolates. Chacun attaque le carbone benzylique de $\mathrm{PhCH_2Br}$ par $\mathrm{S_N2}$. **3** possède le même cycle et les mêmes centres que **2**, ses deux extrémités étant désormais $\mathrm{CH_2OBn}$. Cette protection empêche $\mathrm{PCl_3}$ de transformer les alcools primaires en dérivés chlorés. Elle réserve la réaction à l'orthoester cyclique.

### Q2.A.I.1.d

> [!INDICATION]
> Le groupe formiate de **4** porte le carbone que l'on retrouve dans HCOOMe. Cherchez un nucléophile produit à partir du méthanol et identifiez quel alcoolate part.

#### Solution

Le carbonate engendre du méthanolate en faible concentration. Dans **4**, le doublet de $\mathrm{MeO^-}$ attaque le carbonyle de $\mathrm{H{-}C(=O){-}OR}$. Le doublet de la liaison $\pi$ passe sur l'oxygène carbonylé. Le retour de ce doublet pour reformer $\mathrm{C=O}$ rompt la liaison acyle–OR et donne du formiate de méthyle. **L'intermédiaire est le chloroalcoolate** $\mathrm{BnOCH_2{-}CH(O^-){-}CH(Cl){-}CH_2OBn}$, de même géométrie que **4**. L'oxygène chargé porte trois doublets libres.

### Q2.A.I.1.e

> [!INDICATION]
> Comparez l'orientation de l'oxygène dans **3**, celle du chlore dans **4** et celle de l'oxygène cyclique dans **5**, au même carbone de la chaîne.

#### Solution

Le doublet de l'alcoolate attaque par l'arrière le carbone voisin portant Cl. La liaison $\mathrm{C{-}Cl}$ cède son doublet à Cl. La substitution intramoléculaire $\mathrm{S_N2}$ ferme un cycle à trois chaînons avec inversion au carbone qui portait Cl. Les deux groupes $\mathrm{CH_2OBn}$ sont **trans dans l'époxyde 5**. Le passage de **3** à **4** avait déjà remplacé, avec inversion, la liaison au même carbone de l'oxygène de l'orthoester par la liaison C–Cl. La succession de ces deux inversions rend compte de la stéréochimie de **5**.

> [!METHODE]
> Pour vérifier une double inversion, suivez l'arrangement spatial des liaisons autour du même atome. Le descripteur $R$ ou $S$ dépend aussi des priorités CIP et peut changer indépendamment de cette géométrie.

### Q2.A.I.2.a

> [!INDICATION]
> Regardez si une rotation propre de l'époxyde échange les deux carbones du cycle. L'attaque du magnésien suit la géométrie d'une substitution au carbone.

#### Solution

Le carbone nucléophile de $\mathrm{MeMgI}$ attaque par l'arrière l'un des carbones de l'époxyde **5**. Le doublet de la liaison C–O se reporte sur O, ce qui ouvre le cycle. Le carbone attaqué s'inverse et le second conserve sa géométrie. Les deux sites de l'époxyde trans sont homotopes, échangés par un axe de rotation d'ordre deux, si bien que les deux attaques donnent **un seul stéréoisomère** après protonation de l'alcoolate. En numérotant depuis l'extrémité voisine du OH, **6** est le $(2R,3R)$-$\mathrm{BnOCH_2{-}CH(OH){-}CH(Me){-}CH_2OBn}$. L'hydrogénolyse des deux éthers benzyliques fournit le triol **7** de même géométrie.

### Q2.A.I.2.b

> [!INDICATION]
> Numérotez le triol à partir de l'extrémité la plus proche du OH secondaire. Pour chaque couple d'alcools, comptez les atomes du cycle en incluant le carbone de l'acétone.

#### Solution

Dans $\mathrm{HOCH_2{-}CH(OH){-}CH(Me){-}CH_2OH}$, numéroté de gauche à droite, **8** est l'acétonide des oxygènes en C1 et C2. Le pont commun $\mathrm{-O{-}C(Me)_2{-}O-}$ ferme un 1,3-dioxolane, sur lequel la chaîne issue de C2 se prolonge par $\mathrm{-CH(Me){-}CH_2OH}$. Les géométries héritées de **7** sont conservées. Des cétals intramoléculaires à six chaînons (C2 et C4) ou à sept chaînons (C1 et C4) sont aussi envisageables.

L'APTS protonne l'oxygène de l'acétone et augmente l'électrophilie de son carbone. Le doublet d'un O du diol attaque ce carbone, avec transfert du doublet $\pi$ à l'oxygène carbonylé. Après transferts de proton, l'hémicétal perd de l'eau par rupture de la liaison au groupe $\mathrm{OH_2^+}$, ce qui donne un oxocarbenium. Le doublet du second O attaque intramoléculairement son carbone et la déprotonation de l'oxonium fournit **8** en régénérant l'acide.

### Q2.A.I.2.c

> [!INDICATION]
> Quel alcool reste libre dans **8** ? Comparez l'hydratation possible du produit carbonylé en présence ou en absence d'eau.

#### Solution

**(i)** Le PCC oxyde l'alcool primaire libre de **8** en aldéhyde. **9** est donc l'acétonide 1,2 de la chaîne $\mathrm{HOCH_2{-}CH(OH){-}CH(Me){-}CHO}$, avec les mêmes géométries aux deux centres que dans **8**.

**(ii)** En présence d'eau, l'aldéhyde pourrait s'hydrater en diol geminal et subir une suroxydation en acide carboxylique.

**(iii)** Le tamis moléculaire adsorbe l'eau résiduelle dans ses pores et entretient l'anhydrie du milieu.

**(iv)** En IR, la large bande OH de l'alcool disparaît. On attend une bande $\mathrm{C=O}$ d'aldéhyde vers $1720\ \mathrm{cm^{-1}}$, et des bandes C–H aldéhydiques typiquement vers $2720$ et $2820\ \mathrm{cm^{-1}}$. En RMN du proton, **un proton aldéhydique apparaît vers 9,5–10 ppm**, tandis que disparaissent les signaux du $\mathrm{CH_2OH}$ libre et de son proton OH.

**(v)** Le réactif de Schiff donne une coloration rose à magenta en présence de l'aldéhyde de **9**.

> [!METHODE]
> Pour une transformation ciblée, attribuez les signaux apparus et disparus aux deux motifs qui s'échangent. Ici, les autres oxygènes appartiennent à un cétal qui est conservé.

### Q2.A.I.2.d

> [!INDICATION]
> Les deux bandes carbonylées de **10** sont portées par le motif N-acylé de l'auxiliaire. La bande à 3060 est à relier au Ph. Comparez ensuite **11** au pivalate **12** de l'annexe A.

#### Solution

**(i)** Les bandes de **10** à $3470$, $3060$ et $2900\ \mathrm{cm^{-1}}$ correspondent respectivement à OH, C–H aromatique et C–H aliphatique. La bande à $1780\ \mathrm{cm^{-1}}$ provient du carbonyle du carbamate cyclique et celle à $1695\ \mathrm{cm^{-1}}$ du carbonyle amide exocyclique. **11** conserve l'acétonide et la chaîne stéréochimique de **10**, avec $\mathrm{-CH_2OH}$ à la place du groupe acyle lié à l'azote de l'auxiliaire. Les bandes OH et C–H aliphatique sont compatibles avec ce diol et les trois bandes caractéristiques de la partie N-acylée disparaissent.

**(ii)** Il s'agit d'une coupure réductrice de la liaison acyle–N. Une addition d'hydrure au carbonyle exocyclique est suivie d'un départ de l'auxiliaire par reformation du carbonyle. L'aldéhyde ainsi produit reçoit un deuxième hydrure et l'alcoolate est protoné à l'hydrolyse. Le THF est utilisé sec et l'argon maintient une atmosphère inerte à l'abri de l'humidité et de l'air.

**(iii)** La quantité employée représente $15{,}4/7{,}0$, soit **2,2 équivalents de $\mathrm{LiBH_4}$**. Deux transferts d'hydrure par molécule de substrat sont nécessaires à la réduction de l'acyle en alcool. L'OH déjà présent peut aussi consommer de l'hydrure avec dégagement de $\mathrm{H_2}$. Un excès de réactif favorise la conversion complète. Le nombre d'équivalents de borohydrure ajouté est distinct du nombre de transferts d'hydrure de la coupure.

**(iv)** Le passage à **12** demande d'acyler sélectivement l'OH primaire de **11** en pivalate. On peut introduire environ un équivalent de chlorure de pivaloyle dans le dichlorométhane anhydre avec une base, par exemple la pyridine avec une quantité catalytique de DMAP, à $0\,^\circ\mathrm C$, puis laisser revenir à température ambiante et suivre la conversion. Le chlorure encombré rencontre plus facilement l'alcool primaire que le secondaire. Une quantité proche d'un équivalent et l'arrêt après consommation de **11** limitent la diacylation.

### Q2.A.I.2.e

> [!INDICATION]
> Numérotez la chaîne à partir de l'aldéhyde. Au centre portant OTBS, développez les chaînes jusqu'à distinguer leurs ramifications. De part et d'autre du centre suivant, comparez ce que portent les oxygènes.

#### Solution

Dans **C**, on numérote depuis le carbone de CHO. Les priorités s'établissent ainsi, par ordre décroissant.

| Centre | Priorité 1 | Priorité 2 | Priorité 3 | Priorité 4 |
|---|---|---|---|---|
| C2 | CHO | C3 | Me | H |
| C3 | OTBS | C2 | C4 | H |
| C4 | C3 | C5 | Me | H |
| C5 | OTHP | C4 | Me | H |

En C2, $[\mathrm{O,O,H}]$ du CHO l'emporte sur $[\mathrm{O,C,H}]$ de C3. En C3, après égalité des voisins directs de C2 et C4, la branche CHO l'emporte sur la branche C5, par comparaison de $[\mathrm{O,O,H}]$ à $[\mathrm{O,C,H}]$. En C4, les oxygènes rencontrés sont liés à Si du côté C3 et à C du côté C5, d'où la priorité de C3. En C5, C4 l'emporte sur le méthyle. Le H est derrière le plan en C3 et devant en C2, C4 et C5. La lecture des parcours donne **$(2R,3S,4S,5S)$**, hors centre du groupement THP.

### Q2.A.I.3.a

> [!INDICATION]
> Le triflate de dibutylbore est un acide de Lewis. Suivez les doublets de l'oxygène carbonylé de la chaîne propionyle et la liaison C–H qui devient une liaison $\pi$.

#### Solution

**(i)** La diisopropyléthylamine est une base encombrée qui arrache un proton en $\alpha$ au groupe propionyle de **S** activé par le bore.

**(ii)** Le doublet de l'oxygène du carbonyle exocyclique se coordonne au bore de $\mathrm{(n{-}Bu)_2BOTf}$. Quand le doublet de la liaison B–O du triflate part avec ce ligand, on peut écrire l’adduit avec un oxygène carbonylé portant une charge formelle positive et lié à B. Cette coordination active le carbonyle. Un doublet de l'azote de l'amine prélève ensuite un proton en $\alpha$. Le doublet de C–H forme la liaison $\mathrm{C=C}$ et celui de $\mathrm{C=O}$ passe à O, dont la charge formelle redevient nulle. On obtient l'énolate O-boré **T**, préférentiellement $Z$ dans les conditions du sujet, et le sel d'ammonium du triflate.

### Q2.A.I.3.b

> [!INDICATION]
> Dans l'anneau de l'Annexe B, placez X et R₂ dans la position imposée par l'énolate. Quelles positions restent possibles pour R₁ ? Construisez aussi l'image miroir de chaque chaise.

> [!INDICATION]
> Pour reconnaître syn et anti, ouvrez la chaise en conservant l'orientation aux deux centres et redessinez la chaîne $\mathrm{R_1{-}C_\beta{-}C_\alpha{-}C(=O){-}X}$ en zig-zag. Dans la chaise, cherchez les contacts 1,3-diaxiaux supplémentaires.

#### Solution

**(i)** On note $O_{\rm a}$ et $O_{\rm e}$ les oxygènes de l'aldéhyde et de l'énolate, $C_\beta$ l'ancien carbone de l'aldéhyde, $C_\alpha$ le carbone qui porte R₂ et $C_{\rm e}$ l'ancien carbone carbonylé de l'énolate. La chaise ci-dessous indique la connectivité des six centres et les liaisons en formation. Les quatre placements en perspective sont spécifiés par les directions axiales et équatoriales du tableau. Chaque O est lié au bore. Le bore porte en outre deux groupes n-butyle, l’un axial et l’autre équatorial.

~~~text
                 Oa ┄┄┄ B
                ╱        ╲
              Cβ          Oe
                ┊         ╱
                 Cα ─── Ce
~~~

Dans la chaise I, les directions axiales en $C_{\rm e}$, $C_\beta$ et B sont vers le haut, celles en $C_\alpha$, $O_{\rm a}$ et $O_{\rm e}$ vers le bas. La chaise II est son image miroir, avec les orientations inversées. Les positions équatoriales sont du côté opposé à la direction axiale au même sommet. Le H en $C_\alpha$ occupe le site laissé libre par R₂ et le H en $C_\beta$ celui laissé libre par R₁.

| Chaise | X en $C_{\rm e}$ | R₂ en $C_\alpha$ | R₁ en $C_\beta$ | Produit |
|---|---|---|---|---|
| I, R₁ équatorial | axial haut | axial bas | équatorial bas | syn |
| II, R₁ équatorial | axial bas | axial haut | équatorial haut | syn miroir |
| I, R₁ axial | axial haut | axial bas | axial haut | anti |
| II, R₁ axial | axial bas | axial haut | axial bas | anti miroir |

**(ii)** L'hydrolyse donne OH sur $C_\beta$. En dépliant le cycle suivant le zig-zag $\mathrm{R_1{-}C_\beta{-}C_\alpha{-}C(=O){-}X}$, les substituants OH et R₂ sont du même côté pour R₁ équatorial, de côtés opposés pour R₁ axial. La réflexion inverse les deux centres et conserve le caractère syn ou anti. En choisissant la vue du zig-zag dans laquelle la chaise I à R₁ équatorial donne OH et R₂ en coins pleins, les coins sont tous deux hachurés pour II à R₁ équatorial. Dans la chaise I à R₁ axial, OH est hachuré et R₂ en coin plein. Dans son image miroir II, OH est en coin plein et R₂ hachuré.

**(iii)** Les deux états de transition de chaque paire miroir ont la même énergie dans le modèle achiral. Les chaises menant au syn ont l'avantage d'éviter les contacts 1,3-diaxiaux supplémentaires de R₁ avec X et avec le substituant axial du bore.

**(iv)** À $-78\,^\circ\mathrm C$, le couple syn est majoritaire sous contrôle cinétique, car les voies qui lui correspondent présentent les barrières d'activation les plus basses dans le modèle.

**(v)** En milieu achiral à partir du modèle symétrique, les deux voies miroir sont équiprobables. **Le couple syn est racémique**, avec autant de chacun des énantiomères.

**(vi)** À autres paramètres égaux, le rapport syn/anti augmente quand X devient plus encombrant. L'interaction défavorable R₁–X croît dans la chaise à R₁ axial.

> [!PIEGE]
> Les mots syn et anti désignent les positions relatives de OH et R₂ dans le zig-zag du produit. Sur le dessin de la chaise, les positions axiales et équatoriales décrivent l'état de transition.

### Q2.A.I.3.c

> [!INDICATION]
> Reportez X, R₁ et R₂ de l'Annexe B sur les deux partenaires réels. Quels centres appartiennent déjà à **9** ou à l'auxiliaire ? Pour l'énolate $E$, permutez Me et H en $C_\alpha$ dans la chaise de référence.

#### Solution

**(i)** L'énolate $Z$ réagit par une chaise à R₁ équatorial. Le passage par une chaise à R₁ axial, défavorisée par les contacts 1,3-diaxiaux, est trop minoritaire pour que des anti soient détectés dans les conditions indiquées.

**(ii)** **10′** conserve le squelette et les centres déjà présents dans **9** et dans l'auxiliaire. Les deux nouveaux centres sont inversés simultanément. Sur le dessin de **10** de l'annexe A, on remplace le coin plein du OH par un coin hachuré et le coin hachuré du Me en $\alpha$ de l'imide par un coin plein, sans changer les autres liaisons. **10 et 10′ sont des diastéréoisomères syn.**

**(iii)** Le rapport $11:1$ ne correspond pas à l'égalité des deux voies miroir du modèle achiral. Ici, les deux chaises sont diastéréoisomères dès les réactifs. X, l'auxiliaire oxazolidinone, est chiral et masque l'une des faces de l'énolate. Le fragment R₁ de **9** est lui aussi chiral et peut privilégier une face de l'aldéhyde. R₂ est un méthyle dans le repérage de la figure b. Son encombrement module ses interactions avec les fragments chiraux, mais un méthyle seul ne lève pas l’équivalence de deux voies miroir.

**(iv)** Avec l'énolate $E$, on reprend la chaise d'approche de **10** avec X axial et R₁ équatorial. En $C_\alpha$, Me est maintenant équatorial et H axial. En conservant cette approche, on obtient **l'anti épimère de 10 en $C_\alpha$**. Dans l'annexe A, seul le coin du Me en $\alpha$ de l'imide s'inverse, celui du OH reste plein. La chaise de face opposée, avec les mêmes placements axial et équatorial, donnerait l'autre diastéréoisomère anti. La géométrie du modèle fixe la relation anti et le choix de la face de **10** identifie le produit représenté.

### Q2.A.II.1.a

> [!INDICATION]
> Après l'attaque du doublet de P, identifiez le cation formé et son contre-ion. Quel carbone ce contre-ion doit-il attaquer pour que le sous-produit soit le bromoéthane ?

#### Solution

**(i)** Dans $\mathrm{P(OEt)_3}$, P porte trois liaisons simples P–O et un doublet libre. Chaque O porte une liaison P–O, une liaison O–C et deux doublets libres.

**(ii)** Le doublet de P en fait le site nucléophile opérant du phosphite. Les oxygènes possèdent aussi des doublets et les carbones des éthyles liés à O sont des sites d'attaque potentiels une fois le phosphonium formé. Le carbone portant Br et le carbone carbonylé sont les deux sites électrophiles du bromoacétate d'éthyle. Les oxygènes et le brome portent des doublets, le second fournissant le nucléophile $\mathrm{Br^-}$ après départ.

**(iii)** Le doublet de P déplace $\mathrm{Br^-}$ du carbone $\mathrm{CH_2Br}$ par $\mathrm{S_N2}$, donnant le phosphonium $\mathrm{[(EtO)_3P^+{-}CH_2CO_2Et]}$. Le bromure attaque par l'arrière le carbone d'un groupe OEt lié à P. La liaison O–Et transfère son doublet à l'oxygène, donnant $\mathrm{EtBr}$ et le motif $\mathrm{P^+{-}O^-}$, usuellement représenté par $\mathrm{P=O}$ dans **le phosphonoacétate $\mathrm{(EtO)_2P(=O)CH_2CO_2Et}$**.

> [!METHODE]
> Dans un mécanisme d'Arbuzov, la nature du sous-produit permet de remonter à l'alkyle perdu par l'intermédiaire phosphonium.

### Q2.A.II.1.b

> [!INDICATION]
> Repérez le CH₂ dont la base conjuguée est stabilisée par deux fonctions. Identifiez aussi l'acide conjugué de l'ion hydrure.

#### Solution

NaH fournit $\mathrm{H^-}$, qui déprotone le CH₂ situé entre le phosphonate et l'ester. Le carbanion obtenu est stabilisé par les deux groupements électroattracteurs et peut attaquer le carbonyle de la cétone. Le dihydrogène formé s'échappe, ce qui favorise la déprotonation. NaH sert de base forte dans cette étape et le gaz est éliminé du milieu.

### Q2.A.II.2.a

> [!INDICATION]
> Comparez l'acidité du méthylène en $\alpha$ du phosphonate de **D** à celle de la diisopropylamine. Cherchez les motifs qui stabilisent sa base conjuguée.

#### Solution

Le LDA arrache un proton du $\mathrm{CH_2}$ lié à P. Le carbanion est stabilisé par le phosphonate et par conjugaison avec le diène portant l'ester. Le proton sur **D** est donc beaucoup plus acide que le proton N–H de la diisopropylamine et **l'équilibre de déprotonation est très déplacé vers l'anion de D**.

### Q2.A.II.2.b

> [!INDICATION]
> Dans une oléfination de Horner–Wadsworth–Emmons, la double liaison relie le carbone initialement carbonylé au carbone déprotoné du phosphonate. Les doubles liaisons déjà présentes dans **D** sont conservées.

#### Solution

On écrit **C** sous la forme $\mathrm{R_C{-}CHO}$ avec la géométrie donnée sur la chaîne $\mathrm{R_C}$. L'addition du carbanion de **D** sur le carbonyle puis l'élimination du motif phosphoré créent une double liaison $E$. **13** est le triénoate $\mathrm{R_C{-}CH{=}CH{-}CH{=}CH{-}CH{=}CH{-}CO_2Et}$ à trois doubles liaisons $E$. Les protections THP et TBS et la géométrie des centres stéréogènes de $\mathrm{R_C}$ sont conservées.

### Q2.A.II.2.c

> [!INDICATION]
> La deuxième oléfination exige un nouveau carbonyle terminal. Comparez le groupe terminal de **13** à celui de **A** et vérifiez quelle protection de **C** a disparu dans **A**.

#### Solution

On ramène l'ester terminal de **13** à l'aldéhyde, par exemple par réduction partielle au DIBAL-H à basse température avec hydrolyse contrôlée. Une nouvelle oléfination avec **D** déprotoné par le LDA ajoute un second motif triénique pour donner l'hexaénoate. On transforme son ester en aldéhyde selon la même méthode puis on déprotège l'éther THP par méthanolyse sous catalyse acide douce et contrôlée, en préservant OTBS. **A** porte désormais le motif terminal $\mathrm{-CH{=}CH{-}CH{=}CH{-}CH{=}CH{-}CH{=}CH{-}CH{=}CH{-}CH{=}CH{-}CHO}$ et le OH secondaire libre de l'autre côté de la chaîne.

> [!METHODE]
> On peut vérifier le nombre de doubles liaisons à chaque oléfination en additionnant celles déjà présentes dans chaque partenaire et celle formée par élimination.

## Problème 2 · Partie B — Synthèse du synthon B

### Q2.B.I.1

> [!INDICATION]
> Repérer les centres stéréogènes déjà présents dans 15, puis examiner les deux faces du carbonyle et compter les centres que la réduction crée.

#### Solution

Le carbone trigonal C11 de la cétone reçoit un hydrure sur l’une ou l’autre face. Le doublet de la liaison $\pi_{\mathrm{C=O}}$ passe sur l’oxygène. L’hydrolyse protone l’alcoolate et donne un alcool secondaire, dont C11 porte quatre substituants différents. Dans la représentation de 15 de la figure 3, on conserve la chaîne C10–C11–C12 dans le plan et tous les centres préexistants.

| Produit possible | Liaison C11–OH, dirigée vers le haut | Liaison C11–H |
|---|---|---|
| C11 de configuration $R$ | Coin plein | Coin hachuré |
| C11 de configuration $S$ | Coin hachuré | Coin plein |

En effet, au nouveau centre l’ordre des priorités est OH, branche C12, branche C10, H. C12 porte déjà un groupe oxygéné et précède C10, qui est un méthylène. **Les deux produits sont des épimères en C11 et donc des diastéréoisomères.**

> [!METHODE]
> Pour comparer deux produits d’addition, conserver le même tracé du squelette et inverser uniquement les deux liaisons hors du plan au carbone devenu tétraédrique. Les stéréocentres distants restent les mêmes des deux côtés du tableau.

### Q2.B.I.2

> [!INDICATION]
> Placer C11 au premier plan, puis prendre l’oxygène du carbonyle comme direction de référence. Traduire le sens des coins pleins et hachurés à C12 lorsqu’on regarde depuis C11.

#### Solution

On regarde de C11 vers C12. À l’avant, C11 est au centre de la projection. **L’oxygène est à 12 h et $R_1$ à 6 h**, puisque ces deux directions se projettent de part et d’autre de l’axe dans le plan du carbonyle. À l’arrière, dans la conformation représentée page 19, **$R_2$ est à 12 h, OR à 4 h et H à 8 h**. Le coin plein de OR se projette à droite et le coin hachuré de H à gauche avec ce choix de vue.

> [!PIEGE]
> L’atome avant est trigonal. Ses deux liaisons visibles dans la projection sont espacées de 180° et le cercle arrière porte les trois liaisons espacées de 120°.

### Q2.B.I.3

> [!INDICATION]
> Comparer une position où OR éclipse l’un des groupes avant à une position où OR s’écarte également des deux.

#### Solution

On note $\theta$ l’angle compté dans le sens horaire de la direction avant C11=O vers la direction arrière C12–OR. Les répulsions retenues ont la même importance pour O et pour $R_1$. L’éclipse de OR avec l’un ou l’autre donne deux maxima équivalents. Dans les positions les moins encombrées, OR se projette perpendiculairement aux deux directions avant, à 90° de chacune. Le profil stérique qualitatif est le suivant.

| $\theta$ | 0° | 90° | 180° | 270° | 360° |
|---|---:|---:|---:|---:|---:|
| Énergie relative | Maximum | Minimum | Maximum | Minimum | Maximum |

La courbe est décroissante, croissante, décroissante puis croissante entre ces positions dans ce modèle stérique. Les deux conformères de plus basse énergie, avec O à 12 h et $R_1$ à 6 h, se représentent ainsi.

| Conformère | OR | $R_2$ | H |
|---|---:|---:|---:|
| $\theta=90^\circ$ | 3 h | 11 h | 7 h |
| $\theta=270^\circ$ | 9 h | 5 h | 1 h |

> [!METHODE]
> Faire tourner tout le triplet arrière du même angle. La permutation de deux seules liaisons à l’arrière changerait la configuration de C12.

### Q2.B.I.4

> [!INDICATION]
> Identifier l’orbitale vide qui reçoit le doublet du nucléophile, puis examiner comment éviter la région occupée de l’oxygène tout en gardant un bon recouvrement.

#### Solution

Le nucléophile donne son doublet vers l’orbitale vacante $\pi^\ast$ du carbonyle, dont le lobe utile est principalement porté par C. Une approche presque perpendiculaire au plan du carbonyle assure un fort recouvrement. En inclinant la trajectoire du côté opposé à l’oxygène, on conserve ce recouvrement tout en réduisant les répulsions avec les orbitales occupées du côté de O. Ce compromis explique qualitativement **un angle C=O/C···Nu supérieur à 90°, voisin de 105°**. La valeur numérique est celle fournie par le sujet.

> [!METHODE]
> Dans une interaction donneur–accepteur, localiser le lobe accessible de l’orbitale vacante et comparer aussi la rencontre avec les orbitales occupées. Le dessin de la seule orbitale vacante indique une direction approchée.

### Q2.B.I.5

> [!INDICATION]
> Tracer les deux approches de part et d’autre du plan carbonylé sur chaque Newman. Comparer les écarts angulaires vis-à-vis de OR, puis de H et de $R_2$.

#### Solution

Sur chaque Newman, une flèche de la périphérie vers C11 représente l’approche du nucléophile. Les deux flèches se placent de part et d’autre de l’axe O–$R_1$ et s’inclinent légèrement vers $R_1$. Dans la construction idéale, la trajectoire fait 105° avec C=O dans le plan contenant C=O et la normale au plan du carbonyle. La projection sur le plan du Newman conserve la composante normale et multiplie la composante selon C=O par $\sin120^\circ$. L’azimut projeté $\varphi$ d’une attaque vérifie donc

$$\cos\varphi=\frac{\cos105^\circ\sin120^\circ} {\sqrt{\cos^2 105^\circ\sin^2 120^\circ+\sin^2 105^\circ}}.$$

Les azimuts vus de C11 vers C12 sont environ **103° et 257°**, très voisins des positions 105° et 255° du croquis usuel. Les écarts angulaires absolus les plus courts sont les suivants.

| $\theta$ | Azimut de la flèche | Écart avec OR | Écart avec $R_2$ | Écart avec H |
|---|---:|---:|---:|---:|
| 90° | 103° | 13° | 133° | 107° |
| 90° | 257° | 167° | 73° | 47° |
| 270° | 103° | 167° | 47° | 73° |
| 270° | 257° | 13° | 107° | 133° |

Dans les deux conformères, l’approche qui passe près de OR est très encombrée. Pour les deux approches opposées à OR, celle à 257° sur le premier conformère passe du côté de H. Celle à 103° sur le second passe du côté de $R_2$.

> [!PIEGE]
> L’angle de 105° est défini en trois dimensions avec la liaison C=O. Son report direct sur le Newman est une approximation graphique qui conserve ici l’ordre des gênes stériques.

### Q2.B.I.6

> [!INDICATION]
> Parmi les deux directions éloignées de OR, comparer l’encombrement du substituant arrière le plus proche de la trajectoire. Suivre ensuite le côté duquel entre H.

#### Solution

L’attaque cinétiquement favorisée est celle **du côté de H, vers 257° dans le conformère $\theta=90^\circ$**. Elle évite OR et rencontre le moins encombrant des deux autres substituants arrière. En gardant la chaîne $R_1$–C11–C12 dans le plan comme sur le dessin modèle page 19, l’hydrure arrive du côté arrière. Après protonation de l’alcoolate, **OH est en coin plein et H en coin hachuré sur C11**. La configuration de C12 est conservée.

> [!METHODE]
> Le contrôle cinétique compare les barrières d’addition. Une fois la trajectoire sélectionnée, le nouveau C–H pointe vers la face d’arrivée du nucléophile. Le groupe OH vient de l’oxygène initial.

### Q2.B.I.7.a

> [!INDICATION]
> Lire lequel des deux produits est toujours le plus abondant, puis transférer le résultat du modèle à la chaîne réelle de 15.

#### Solution

**16a est l’alcool de configuration $R$ en C11**, issu de l’approche du côté du H porté par C12, à l’opposé du volumineux OR. En réutilisant le dessin de 15 de la figure 3, OH est dirigé vers le haut en coin plein et H est en coin hachuré. **16b est l’épimère $S$ en C11**, pour lequel on inverse ces deux coins. Les autres centres de 15 et les protections restent inchangés.

### Q2.B.I.7.b

> [!INDICATION]
> Relier le rapport des quantités de produits au rapport des vitesses sous contrôle cinétique. Examiner le poids relatif d’un écart de barrières lorsqu’on refroidit.

#### Solution

Sous contrôle cinétique, pour des conformères en équilibre rapide, le rapport des quantités reflète le rapport des vitesses des deux voies. En notant $\Delta G_a^\ddagger$ et $\Delta G_b^\ddagger$ leurs barrières libres effectives, on obtient

$$\frac{n_{\mathrm{16a}}}{n_{\mathrm{16b}}} \simeq \exp\left(\frac{\Delta G_b^\ddagger-\Delta G_a^\ddagger}{RT}\right).$$

La voie la moins encombrée est favorisée et l’effet relatif de la différence de barrières s’accentue quand la température baisse dans les conditions étudiées. On passe de 3:1 à 0 °C à 5:1 à −78 °C. À −110 °C, l’expérience ne détecte plus 16b. **16 est donc 16a, de configuration $R$ en C11**, avec les deux acétonides, l’éther benzylique et l’éther TBS de 15 conservés.

> [!PIEGE]
> Un rapport expérimental 1:0 signifie que le produit minoritaire est sous le seuil de détection. Il ne fixe pas une valeur numérique de l’écart des barrières.

### Q2.B.II.1

> [!INDICATION]
> Repérer l’alcool libre de 16 et distinguer les deux éthers silylés après l’action de TPSCl. Utiliser la réactivité relative donnée pour le fluorure.

#### Solution

On conserve la numérotation de la figure 3. **17 est 16 avec C11–OH remplacé par C11–OTPS**. L’oxygène de l’alcool attaque le silicium de TPSCl, ce qui fixe TPS sur l’oxygène sans modifier la configuration du carbone. Le méthylène terminal C16 reste lié à OTBS. Un seul équivalent de fluorure enlève préférentiellement TBS, par formation d’une liaison Si–F. **18 porte C11–OTPS et un alcool primaire terminal C16–OH**. La séquence démasque l’alcool primaire pour la suite tout en protégeant l’alcool secondaire qui vient d’être créé.

> [!METHODE]
> Suivre séparément chaque oxygène protégé. L’orthogonalité peut venir d’une différence de vitesse, exploitée ici par la quantité limitée de fluorure.

### Q2.B.II.2.a

> [!INDICATION]
> Identifier le site électrophile de MsCl et le groupe nucléophile de 18. Déterminer quelle espèce acide est produite au bilan.

#### Solution

**19 est le mésylate primaire de 18**, avec $\mathrm{C16H_2-O-S(=O)_2-Me}$ à la place de $\mathrm{C16H_2-OH}$. Un doublet de l’oxygène de l’alcool attaque le soufre du chlorure de mésyle. La substitution au soufre expulse $\mathrm{Cl^-}$. La triéthylamine reprend le proton sur l’oxygène devenu oxonium, ce qui conduit à l’ester sulfonique. Le bilan s’écrit, où $R$ représente le squelette jusqu’à C15,

$$\mathrm{RCH_2OH}+\mathrm{MeSO_2Cl}+\mathrm{Et_3N} \longrightarrow \mathrm{RCH_2OMs}+\mathrm{Et_3NH^+}+\mathrm{Cl^-}.$$

La triéthylamine sert de base et piège l’acidité produite. Les centres stéréogènes du substrat sont conservés.

> [!METHODE]
> Dans le mécanisme, faire partir les flèches du doublet de O vers S, de la liaison S–Cl vers Cl, du doublet de N vers H puis de la liaison O–H vers O.

### Q2.B.II.2.b

> [!INDICATION]
> Comparer les aptitudes au départ de $\mathrm{HO^-}$ et de $\mathrm{MsO^-}$. L’iodure intervient sur un carbone primaire.

#### Solution

Dans l’acétone, $\mathrm{I^-}$ déplace $\mathrm{OMs}$ par une substitution $\mathrm{S_N2}$ sur le méthylène C16. **20 est l’iodure primaire $\mathrm{RCH_2I}$**, avec les mêmes centres et protections que 19 sur le reste de la chaîne. Sa formule brute est $\mathrm{C_{42}H_{59}IO_6Si}$. Le traitement préalable par MsCl installe un groupe partant favorable, l’ion mésylate stabilisé par résonance. L’alcool de départ devrait expulser $\mathrm{HO^-}$, beaucoup plus basique et mauvais groupe partant.

### Q2.B.II.3

> [!INDICATION]
> Marquer le carbone lié au phosphore dans 21 et le carbone du carbonyle de G. Après leur jonction, inventorier les éthers silylés sur les deux fragments.

#### Solution

Écrivons **21** sous la forme $\mathrm{R{-}CH_2{-}P(=O)(OMe)_2}$, où le $\mathrm{CH_2}$ est C16 et $R$ est la chaîne de l’annexe C jusqu’à C15. Notons $\mathrm{R_G{-}CHO}$ l’aldéhyde **G**, avec $R_G$ portant le benzylidène et les deux protections TBS. Le LDA arrache un proton à C16. Le carbanion obtenu s’additionne sur le carbone de l’aldéhyde, puis l’intermédiaire élimine un phosphate suivant la réaction de Horner–Wadsworth–Emmons. **22 est l’alcène $E$ $\mathrm{R{-}CH=CH{-}R_G}$**. La nouvelle double liaison joint C16 et l’ancien carbone du formyle de G. Les centres préexistants sont conservés.

Le fluorure en excès clive les trois éthers silylés. **23 a la même double liaison et les mêmes centres que 22**. Son alcool de C11 est libre, ainsi que l’alcool secondaire et l’alcool primaire du fragment G. Les deux acétonides, le benzylidène et l’éther benzylique demeurent. Le bilan des trois désilylations donne bien $\mathrm{C_{40}H_{58}O_{10}}$.

> [!METHODE]
> Le carbone $\alpha$ du phosphonate et le carbone carbonylé deviennent les deux carbones de l’alcène. Les méthyles des groupes OMe liés au phosphore quittent la molécule avec le phosphore.

### Q2.B.II.4.a

> [!INDICATION]
> Calculer la quantité de LiOH introduite. Comparer le bilan en carbone d’une hydrolyse de l’acétate terminal et celui de l’ouverture de la lactone.

#### Solution

La quantité d’hydroxyde vaut

$$n(\mathrm{LiOH})=cV.$$

$$n(\mathrm{LiOH})=1{,}66\ \mathrm{mmol}.$$

Cela représente

$$\frac{n(\mathrm{LiOH})}{n(\mathrm{24})}\simeq 1{,}10.$$

On emploie donc **un équivalent pour saponifier une fonction ester, avec 10 % d’excès**. Le nombre de carbones de la molécule conservée écarte la coupure de l’acétate terminal qui ôterait son unité acétyle. C’est la lactone qui s’ouvre. L’hydroxyde s’additionne sur son carbonyle, puis l’intermédiaire tétraédrique expulse l’alcoolate du cycle. Le transfert de proton donne l’alcool et le carboxylate avant traitement.

**25 est la forme acide de la lactone ouverte**. On conserve le squelette de 24, y compris l’acétate terminal, l’anneau du méthylcétal ainsi que tous les centres représentés. Le carbone de l’anneau du méthylcétal qui portait le bras lactonique $\mathrm{CH_2{-}O}$ porte maintenant $\mathrm{CH_2OH}$, de même orientation. Le carbone voisin de ce même anneau, lié à son oxygène endocyclique, porte le bras $\mathrm{CH_2COOH}$. Ces deux bras ne sont plus reliés.

> [!METHODE]
> Briser sur le schéma la liaison entre le carbone acyle et l’oxygène de la lactone. Cet oxygène devient l’oxygène de l’alcool, tandis que le carbone acyle devient celui de l’acide.

### Q2.B.II.4.b

> [!INDICATION]
> Distinguer l’arrêt de la réaction en milieu basique et l’état acido-basique du produit avant extraction.

#### Solution

**Le chlorure d’ammonium consomme l’excès d’hydroxyde et abaisse le pH**, ce qui arrête la saponification et favorise la forme acide extractible du produit. L’extraction de cette forme déplace le partage. L’énoncé ne précise pas la concentration de la solution de $\mathrm{NH_4Cl}$, de sorte que le pH final et la fraction protonée ne se calculent pas.

### Q2.B.II.4.c

> [!INDICATION]
> Comparer la solubilité des sels et du produit organique dans les phases aqueuse et éthérée.

#### Solution

**L’éther diéthylique sert à extraire le produit organique dans une phase organique séparable**. Les sels de lithium et d’ammonium restent principalement dans la phase aqueuse. Le solvant organique peut ensuite être éliminé pour isoler 25.

### Q2.B.II.5.a

> [!INDICATION]
> Compter les électrons de valence et chercher deux répartitions des liaisons qui octroient l’octet aux deux azotes et au carbone.

#### Solution

Les deux formes mésomères principales sont

$$\mathrm{H_2C=N^+=N^-} \leftrightarrow \mathrm{{}^-CH_2{-}N^+\equiv N}.$$

Dans la première, l’azote terminal porte deux doublets non liants. Dans la seconde, le carbone et l’azote terminal en portent chacun un. L’azote central a quatre liaisons et aucun doublet libre dans les deux écritures. **Tous les atomes lourds ont l’octet et la charge négative est délocalisée entre le carbone et l’azote terminal**, ce qui stabilise la molécule.

> [!METHODE]
> Une charge formelle positive sur un azote à quatre liaisons est compatible avec l’octet. L’autre charge formelle conserve la neutralité de l’ensemble.

### Q2.B.II.5.b

> [!INDICATION]
> Dessiner la réaction acide–base qui précède la substitution. S’appuyer sur la forme mésomère où le carbone a un doublet libre.

#### Solution

Le carbone du diazométhane reçoit le proton de l’acide carboxylique. Le doublet de la liaison O–H reste sur l’oxygène. Cette étape produit le carboxylate et l’ion méthyldiazonium.

$$\mathrm{RCOOH}+\mathrm{{}^-CH_2{-}N^+\equiv N} \longrightarrow \mathrm{RCOO^-}+\mathrm{CH_3{-}N^+\equiv N}.$$

Un doublet de l’oxygène anionique attaque le carbone méthylique par $\mathrm{S_N2}$. Le doublet de la liaison C–N part sur l’azote et donne du diazote.

$$\mathrm{RCOO^-}+\mathrm{CH_3{-}N^+\equiv N} \longrightarrow \mathrm{RCOOCH_3}+\mathrm{N_2}.$$

**26 est 25 dont le bras $\mathrm{CH_2COOH}$ devient $\mathrm{CH_2COOMe}$**, l’alcool primaire et toutes les autres fonctions étant conservés. La formule indiquée $\mathrm{C_{42}H_{80}O_{13}Si_2}$ est compatible avec le gain net de $\mathrm{CH_2}$.

### Q2.B.II.5.c

> [!INDICATION]
> Identifier le groupe expulsé lors de la formation de la liaison O–Me et examiner sous quelle forme il quitte le milieu.

#### Solution

**La formation puis le dégagement de diazote** entraînent la réaction. Le groupe partant donne une molécule neutre à liaison triple très stable, qui s’échappe sous forme gazeuse.

### Q2.B.II.6.a

> [!INDICATION]
> Dans 30, identifier la fonction qui réagit d’abord avec une base forte. Suivre ensuite le carbone du réactif phosphoré jusqu’au produit.

#### Solution

Le premier équivalent de $\mathrm{(MeO)_2P(=O)CH_2Li}$ déprotone l’acide carboxylique libre de 30. Le second équivalent attaque le carbonyle de l’ester méthylique terminal du bras $\mathrm{-CH_2COOMe}$. L’alcoolate tétraédrique reforme C=O en expulsant $\mathrm{MeO^-}$. Le travail aqueux restitue le groupe COOH du synthon B tel qu’il est représenté. **Un équivalent est donc consommé comme base et l’autre introduit le motif $\mathrm{-CH_2C(=O)CH_2P(=O)(OMe)_2}$.**

> [!METHODE]
> Compter d’abord les protons qui consomment un organolithien. Sur un ester, la substitution nucléophile d’acyle conserve le carbonyle, car l’intermédiaire dispose d’un groupe partant.

### Q2.B.II.6.b

> [!INDICATION]
> Comparer l’accès aux deux carbonyles d’esters de 30. Demander sous quelle forme se trouve l’acide libre après le premier équivalent.

#### Solution

L’autre ester méthylique, directement attaché à un carbone de l’anneau du méthylcétal, est aussi électrophile. **Son environnement est plus encombré que celui de l’ester du bras méthylène**, dont l’attaque est favorisée. Quant à l’acide libre, il est sous forme carboxylate après le premier équivalent. Sa charge négative délocalisée désactive le carbone acyle vis-à-vis du carbanion. Les éthers et acétals sont compatibles avec ces conditions basiques.

## Problème 2 · Partie C — Fin de la synthèse de l’amphotéricine B

### Q2.C

> [!INDICATION]
> Suivre les atomes du macrolactone et de la double liaison nouvelle jusqu’aux deux fragments A et B. Les deux liaisons entre fragments se construisent par des réactions différentes.

> [!INDICATION]
> Dans le précurseur, comparer les états d’oxydation et les protections aux mêmes positions dans A et B. Repérer l’ester méthylique destiné à devenir un acide.

#### Solution

**Une fermeture par oléfination intramoléculaire** permet de construire le macrolactone après avoir relié les deux fragments par leur liaison ester.

1. **Joindre A et B par la liaison ester.** Activer le COOH libre de B par un système de couplage d’acides et d’alcools, par exemple DCC et DMAP catalytique. Le seul OH libre de A, le secondaire à l’extrémité portant Me, donne l’ester. Cette étape fixe la liaison acyle–O du futur macrolactone et conserve la configuration du carbone porteur de l’oxygène. Le COOMe de B et l’aldéhyde de A restent disponibles.
2. **Fermer le macrocycle.** Déprotoner le $\mathrm{CH_2}$ de B entre le carbonyle et le phosphonate. À haute dilution, l’anion s’additionne sur l’aldéhyde de A désormais lié au même substrat, puis l’intermédiaire élimine le phosphate. Cette Horner–Wadsworth–Emmons intramoléculaire forme la dernière double liaison $E$ du polyène. L’ancien carbone aldéhydique de A et l’ancien carbone lié au phosphore de B sont les deux carbones de cette liaison. La cétone de B devient une cétone conjuguée.
3. **Réduire la cétone conjuguée en alcool allylique.** Choisir une réduction 1,2, par exemple par $\mathrm{NaBH_4}$ en présence de $\mathrm{CeCl_3}$, en préservant les doubles liaisons. Identifier et isoler au besoin par séparation des diastéréoisomères l’alcool dont OH est en coin plein sous la chaîne sur le dessin demandé. À ce centre, OH vient en premier, le côté vinylique en deuxième, le côté méthylène en troisième et H en quatrième. Le produit représenté est l’alcool $R$ à ce centre.
4. **Ajuster les protections.** Cliver les trois éthers TBS par un fluorure et hydrolyser les deux acétonides en milieu acide contrôlé pour libérer les diols. Le méthylcétal cyclique doit être présent dans le produit. Si la déacétalisation ouvre aussi ce cycle, la cétone et l’alcool de la même chaîne permettent de reformer le méthylcétal cyclique sous catalyse acide en méthanol, puis d’isoler l’anomère dessiné. Convertir $\mathrm{COOMe}$ en $\mathrm{COOH}$ en conservant le macrolactone. Une désalkylation de l’ester méthylique par un nucléophile sur son méthyle, par exemple par LiI suivie d’un traitement protonant, évite de viser les carbones acyles des deux esters.

Ce schéma attribue les deux jonctions et les transformations de fonctions demandées. La sélectivité et le rendement des opérations de déprotection sur ce substrat complexe doivent être établis expérimentalement.

> [!METHODE]
> Une première jonction transforme le second couplage en fermeture intramoléculaire. La haute dilution défavorise alors les couplages entre deux molécules différentes, qui donneraient des oligomères.

> [!PIEGE]
> Le précurseur a encore le méthylcétal cyclique et possède un macrolactone. La basicité et l’acidité des étapes finales doivent être choisies en tenant compte de ces deux fonctions.

## Bilan

Dans le premier problème, le gadolinium(III) possède sept électrons célibataires. L’effet chélate est surtout entropique pour les réactions de nickel étudiées. La préorganisation du macrocycle procure ici un avantage surtout enthalpique. La protonation du ligand libre et la compétition avec d’autres métaux abaissent la stabilité apparente. Les paramètres d’activation indiquent un échange d’eau de caractère dissociatif.

Dans le second problème, les substitutions et l’ouverture d’époxyde transmettent l’information stéréochimique du tartrate. L’aldolisation et la réduction de la cétone créent de nouveaux centres de façon diastéréosélective. Les groupes protecteurs rendent possibles les transformations successives, puis une estérification et une oléfination réunissent les deux synthons et ferment le macrocycle.

**Méthodes à reprendre.** Pour une stabilité conditionnelle, comptez le ligand sous toutes ses formes et gardez dans la loi d’action des masses la seule forme réactive. Comparez ensuite l’ordre de grandeur des termes de protonation avant de simplifier. Pour un diagramme d’activation, identifiez d’abord l’espèce dont la concentration gouverne le flux et distinguez les grandeurs de réaction des grandeurs d’activation.

En stéréochimie, fixez le sens d’observation avant de tracer un Newman et indiquez le substituant de priorité 4 avant de lire un descripteur. Dans une aldolisation, dessinez d’abord la chaise avec les substituants imposés de l’énolate, puis comparez les positions du substituant porté par l’aldéhyde. Enfin, pour un assemblage de fragments, repérez sur le produit les deux nouvelles liaisons et déterminez quelle fermeture profite du caractère intramoléculaire.
