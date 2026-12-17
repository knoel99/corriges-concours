# Mines-Ponts PSI — Chimie 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve propose 22 questions en 1 h 30, sans calculatrice. Un même élément sert à comparer trois expériences : **reconnaître un complexe en solution**, **obtenir le métal à haute température**, puis **former un solide sur une électrode sans réduire l'ion métallique**.

- **A — Q1 à Q8.** Les premières questions fixent les espèces chimiques. La difficulté est ensuite de passer du signal optique à une stœchiométrie, puis d'une série de mesures à une constante d'équilibre.
- **B — Q9 à Q17.** Trois questions courtes sur la maille cubique centrée précèdent l'exploitation d'un diagramme binaire. Pour la métallurgie, le choix des états physiques conditionne tout le calcul thermodynamique.
- **C — Q18 à Q22.** Le produit de solubilité fixe le seuil de dépôt. Le bilan électronique fixe la masse que l'on peut espérer déposer en une minute.

Une répartition possible est de consacrer 30 minutes à A, 35 à B, 20 à C et 5 à la relecture. Les Q1 à Q3, Q9 à Q11 et Q18 à Q20 peuvent être traitées sans avoir résolu les questions de lecture graphique. Dans l'extrait fourni, les tracés ne sont pas tous conservés : on précise quelle grandeur il faudrait lire plutôt que de lui attribuer une valeur.

## A) L'ion $\mathrm{Gd^{3+}}$

Dans cette partie, il faut distinguer trois quantités : la concentration **apportée** d'un réactif, sa concentration **libre** à l'équilibre et la concentration du **complexe**. Elles ne jouent pas le même rôle dans la définition de $q$, la loi de Beer-Lambert et la loi d'action de masse.

### Q1
> [!INDICATION]
> Partir du cœur xénon. Pour départager deux sous-couches de même valeur de $n+\ell$, examiner leur nombre quantique principal $n$.

#### Solution

Le cœur $[\mathrm{Xe}]$ représente 54 électrons. La règle de Klechkowski affecte d'abord deux des dix électrons restants à $6s$. Les sous-couches $4f$ et $5d$ ont toutes deux $n+\ell=7$ ; la première à remplir d'après la règle est donc $4f$, de plus petit $n$. Sa capacité est de quatorze électrons : les huit électrons restants peuvent tous y entrer.

$$\boxed{\text{Configuration prévue : }[\mathrm{Xe}]\,4f^8\,6s^2}$$

Il n'y a pas de contradiction avec le sujet : il demande la prévision de la règle empirique, précisément pour la comparer à la configuration fondamentale observée.

### Q2
> [!INDICATION]
> Cette fois, utiliser la configuration observée. Examiner l'occupation des orbitales qui subsistent après le départ des électrons externes.

#### Solution

Dans $[\mathrm{Xe}]\,4f^7\,5d^1\,6s^2$, les deux électrons $6s$ et l'électron $5d$ peuvent être enlevés en laissant intact le groupe $4f^7$. La charge de l'ion formé est $+3$.

$$\boxed{\mathrm{Gd^{3+}}:\ [\mathrm{Xe}]\,4f^7}$$

Une sous-couche $f$ comporte sept orbitales. Avec sept électrons, chacune peut être occupée par un électron, les spins étant parallèles selon la règle de Hund. Ce demi-remplissage est particulièrement stable. Il est donc favorable de conserver $4f^7$ plutôt que de poursuivre l'ionisation aux dépens de cette sous-couche.

### Q3
> [!INDICATION]
> Identifier d'abord la forme obtenue après la dissociation forte. N'utiliser les trois $\mathrm pK_a$ qu'à partir de cette forme.

#### Solution

En solution aqueuse, le premier proton de $\mathrm{H_4Ch}$ est cédé quantitativement dans le modèle du sujet. La première espèce à placer est donc $\mathrm{H_3Ch^-}$. À chaque nouvelle déprotonation, un H disparaît et la charge algébrique diminue d'une unité.

| pH croissant | Espèce prédominante du ligand libre |
|---|---|
| $\mathrm{pH}<2{,}2$ | $\mathrm{H_3Ch^-}$ |
| $2{,}2<\mathrm{pH}<4{,}7$ | $\mathrm{H_2Ch^{2-}}$ |
| $4{,}7<\mathrm{pH}<11{,}8$ | $\mathrm{HCh^{3-}}$ |
| $11{,}8<\mathrm{pH}$ | $\mathrm{Ch^{4-}}$ |

Les frontières sont les pH d'égalité des concentrations de deux formes conjuguées. C'est la conséquence de la relation $\mathrm{pH}=\mathrm pK_a+\log_{10}([\mathrm{base}]/[\mathrm{acide}])$. À pH 5,9, le rapport de la concentration de $\mathrm{HCh^{3-}}$ à celle de $\mathrm{H_2Ch^{2-}}$ vaut environ 16 : **la forme trianionique prédomine**, sans que cela signifie que les autres concentrations soient rigoureusement nulles.

### Q4
> [!INDICATION]
> La couleur observée est celle de la lumière transmise, non celle de la lumière absorbée. Pour expliquer les courbes, suivre séparément le ligand libre et le ligand lié.

#### Solution

Le suivi du complexe se fait à $545\,\mathrm{nm}$, dans le vert. Lorsque la bande visible dominante élimine le vert de la lumière blanche, la lumière restante donne une **teinte pourpre à rouge violacé**, complémentaire du vert. C'est la couleur attendue ici ; une nuance exacte nécessiterait l'ensemble du spectre visible.

La première courbe est celle du ligand libre, puisque le mélange ne contient pas encore de gadolinium. Lors de chaque ajout :

- du ligand libre disparaît : l'absorbance diminue aux longueurs d'onde où sa contribution dominait ;
- du complexe apparaît : la bande qui lui est caractéristique croît, notamment dans le vert ;
- à ligand entièrement complexé, ajouter encore du gadolinium n'augmente plus la concentration en espèce colorée, si le volume varie de façon négligeable.

> [!METHODE]
> Pour interpréter une famille de spectres, raisonner longueur d'onde par longueur d'onde. Un éventuel point commun à tous les spectres correspond à une longueur d'onde où la conversion du ligand libre en ligand complexé ne change pas l'absorbance totale.

### Q5
> [!INDICATION]
> Identifier le réactif limitant, puis se demander combien de moles de gadolinium sont nécessaires pour former une mole de complexe.

> [!INDICATION]
> Écrire le bilan du ligand avant d'employer la loi de Beer-Lambert. Le coefficient d'absorption $e_c$ se rapporte à une mole de complexe, et non à une mole de ligand lié.

#### Solution

Le ligand représenté dans la réaction est $\mathrm{HCh^{3-}}$. La conservation des charges donne :

$$x\,\mathrm{Gd^{3+}}+y\,\mathrm{HCh^{3-}}\rightleftharpoons\big[\mathrm{Gd}_x(\mathrm{HCh})_y\big]^{3(x-y)}$$

Si le ligand est en excès et la transformation quantitative, la concentration **totale apportée** en Gd, $qC_L$, est convertie en complexe. Pour une concentration $c_c$ en complexe, il a fallu $xc_c$ de gadolinium et $yc_c$ de ligand. D'où les concentrations absorbantes :

$$\begin{aligned}
c_c&=\frac{qC_L}{x},\\
c_{L,\mathrm{libre}}&=C_L\left(1-\frac{yq}{x}\right).
\end{aligned}$$

La loi de Beer-Lambert s'applique à leur somme pondérée, $A=\ell(e_L c_{L,\mathrm{libre}}+e_c c_c)$. Ainsi :

$$\boxed{A(q)=\ell C_L\left[e_L+\frac{e_c-ye_L}{x}\,q\right]}$$

Cette expression ne s'applique que tant que $c_{L,\mathrm{libre}}$ est positif ou nul. Pour $q=0$, on retrouve bien l'absorbance du ligand seul, $\ell e_L C_L$.

### Q6
> [!INDICATION]
> Prolonger les deux portions de la courbe : que change, pour l'absorbance, un ajout de gadolinium effectué après épuisement du ligand ?

#### Solution

Avant l'épuisement du ligand, l'absorbance est affine en $q$ d'après la Q5. Après cet épuisement, c'est le ligand qui limite la concentration en complexe :

$$c_c=\frac{C_L}{y}$$

L'absorbance vaut désormais $\ell e_c C_L/y$ quel que soit l'excès de gadolinium : on attend un plateau. Son intersection avec la première droite correspond à la consommation simultanée des deux réactifs. À cet endroit, $qC_L/x=C_L/y$, donc l'abscisse $q_*$ de la cassure donne $x/y$.

La figure 2 n'a pas conservé ses points dans l'extrait, mais la suite du texte identifie le rapport stœchiométrique à $1{,}5$ et indique le couple minimal $(3,2)$ :

$$\boxed{\frac{x}{y}=\frac32}$$

> [!PIEGE]
> L'abscisse est le rapport des quantités apportées Gd/ligand, pas la fraction de Gd dans le mélange. La cassure ne distingue pas à elle seule un complexe à indices $(3,2)$ d'un complexe à indices $(6,4)$.

### Q7
> [!INDICATION]
> Employer un avancement par litre. Calculer d'abord sa valeur maximale à partir des concentrations apportées, puis sa valeur réelle à partir du taux de formation.

> [!INDICATION]
> Utiliser dans la loi d'équilibre les concentrations **libres** du métal et du ligand. Pour les protons, tenir compte du rôle du tampon.

#### Solution

La nouvelle équation consomme $x$ ions gadolinium, $y$ ligands et $z$ protons pour une unité de complexe. Contrairement à la Q5, on ne suppose plus la réaction totale. Comme $q=x/y$, le nombre maximal de moles de complexe par litre est le même qu'on le calcule à partir du métal ou du ligand :

$$u_{\max}=\frac{C_L}{y}$$

Notons $u$ l'avancement volumique et $h$ la concentration en protons imposée par le tampon. Le tableau du modèle est le suivant :

| État | Métal libre | Ligand libre $\mathrm{HCh^{3-}}$ | Complexe protoné | Protons |
|---|---:|---:|---:|---:|
| Apport initial | $1{,}5C_L$ | $C_L$ | $0$ | $h$ |
| Avancement $u$ | $1{,}5C_L-xu$ | $C_L-yu$ | $u$ | $h$ |
| À $u=a u_{\max}$ | $1{,}5C_L(1-a)$ | $C_L(1-a)$ | $aC_L/y$ | $h$ |

La colonne des protons reste constante parce que le milieu est tamponné, non parce que le coefficient $z$ serait nul. En solution diluée, avec les concentrations exprimées en unités de $c^\circ=1\,\mathrm{mol\,L^{-1}}$, la loi d'action de masse donne :

$$K_{xyz}=\frac{aC_L/y}{(1{,}5)^x C_L^{x+y}(1-a)^{x+y}h^z}$$

Deux regroupements suffisent. L'exposant de $C_L$ au numérateur final est $1-x-y$, puisque la concentration en complexe comporte elle-même un facteur $C_L$. L'exposant de $(1-a)$ est $-x-y$. Avec $x=1{,}5y$, il vient :

$$\boxed{K_{xyz}=(1{,}5)^{-1{,}5y}\,a(1-a)^{-2{,}5y}\,y^{-1}C_L^{1-2{,}5y}[\mathrm{H^+}]^{-z}}$$

> [!PIEGE]
> « Apport stœchiométrique » fixe les quantités **initiales**. Cela n'impose pas $a=1$ à l'équilibre : c'est justement l'écart à la transformation totale qui rend possible la mesure de la constante.

### Q8
> [!INDICATION]
> À pH fixé, l'absorbance est affine en la concentration en complexe. Chercher deux absorbances de référence qui permettent de repérer l'avancement sur cette échelle.

> [!INDICATION]
> Une fois la constante conditionnelle calculée pour chaque essai, choisir une représentation qui transforme une puissance de l'activité des protons en une pente.

#### Solution

On travaille à température fixée avec les mêmes $C_L$ et $q=1{,}5$. On change le pH du tampon d'un essai à l'autre. À chaque pH, on mesure l'absorbance d'équilibre $A$ et on utilise deux références pour le même $C_L$ et la même épaisseur de cuve :

- $A_0$, ligand sans gadolinium ;
- $A_1$, ligand entièrement complexé, obtenu par saturation ou par étalonnage.

Le signal du mélange est $A=(1-a)A_0+aA_1$, car la fraction de ligand engagée dans le complexe est ici $a$. On en tire $a=(A-A_0)/(A_1-A_0)$. Prendre les références au pH de l'essai évite d'attribuer à la complexation un changement du spectre du ligand dû au pH.

En fixant $x=3$ et $y=2$, on calcule, pour les mesures où $0<a<1$ :

$$K'_{32z}=\frac{a}{2(1{,}5)^3 C_L^4(1-a)^5}$$

C'est cette grandeur qui dépend du pH. En effet, la définition donnée est $K_{32z}=K'_{32z}[\mathrm{H^+}]^{-z}$. En prenant les logarithmes décimaux :

$$\boxed{\log_{10}K'_{32z}=-z\,\mathrm{pH}+\log_{10}K_{32z}}$$

On ajuste une droite : **l'opposé de la pente donne $z$ ; dix élevé à la puissance de l'ordonnée à l'origine donne $K_{32z}$.** Cette exploitation suppose que le bilan du ligand libre de la Q7 est valable dans le domaine de pH étudié.

> [!METHODE]
> Vérification du signe : si la complexation consomme des protons, augmenter le pH la défavorise. Pour $z>0$, la constante conditionnelle doit donc décroître avec le pH.

## B) Le gadolinium métal : cristallographie et métallurgie

On passe de l'atome à la maille, puis de la maille aux phases macroscopiques. Dans le diagramme binaire, l'abscisse est une composition ; dans les calculs thermodynamiques qui suivent, c'est surtout l'état physique associé à chaque ligne des tables qu'il faut surveiller.

### Q9
> [!INDICATION]
> Se placer sur l'atome central et chercher tous les atomes situés à la plus petite distance de lui, sans appliquer de coefficient de partage.

#### Solution

Les huit sommets du cube sont à la distance $\sqrt{3}\,a/2$ de son centre. Les autres centres de maille les plus proches sont à la distance $a$, plus grande. Les huit atomes de sommet constituent donc la première couche de voisins de l'atome central. Tous les sites du réseau cubique centré étant équivalents :

$$\boxed{\text{Coordinence}=8}$$

### Q10
> [!INDICATION]
> Pour la masse volumique, il ne s'agit plus de compter des voisins : déterminer la masse qui appartient en propre à un cube de volume $a^3$.

#### Solution

L'atome du centre appartient entièrement à la maille. Un atome de sommet est commun à huit cubes, donc il ne compte que pour $1/8$ dans chacun. La population du cube est ainsi $1+8/8=2$. Puisque la masse d'un atome est $M(\mathrm{Gd})/N_A$, il vient :

$$\boxed{\rho_\beta=\frac{2M(\mathrm{Gd})}{N_Aa^3}}$$

À titre de vérification d'unités, avec $M=0{,}15725\,\mathrm{kg\,mol^{-1}}$ et $a=4{,}06\times10^{-10}\,\mathrm m$, on obtient environ $7{,}8\times10^3\,\mathrm{kg\,m^{-3}}$, du même ordre que la masse volumique tabulée.

### Q11
> [!INDICATION]
> Repérer une droite passant par trois centres successifs, sommet–centre–sommet. Relier la distance entre deux plus proches voisins au rayon.

#### Solution

Dans le modèle des sphères dures, les sphères en contact ont leurs centres distants de $2r$. Une grande diagonale contient deux segments joignant des plus proches voisins ; elle mesure donc $4r$. Sa longueur géométrique est $\sqrt{a^2+a^2+a^2}$.

$$\boxed{r=\frac{\sqrt{3}}{4}a}$$

Pour $a=406\,\mathrm{pm}$, on trouve environ $176\,\mathrm{pm}$, ou $178\,\mathrm{pm}$ en utilisant l'approximation $\sqrt{3}\simeq7/4$ proposée. **L'accord avec $180\,\mathrm{pm}$ est satisfaisant** : le rayon déduit du contact n'en diffère que de quelques picomètres.

> [!PIEGE]
> Dans une structure cubique centrée, les atomes des deux extrémités d'une arête ne sont pas en contact. Écrire $a=2r$ surestimerait le rayon.

### Q12
> [!INDICATION]
> Chercher d'abord les compositions intérieures qui demeurent fixes dans le solide. Pour chacune, examiner ce que devient ce solide lorsqu'on le chauffe à sa composition exacte.

#### Solution

Un composé défini est un solide de stœchiométrie fixée. Dans un diagramme température–composition, son domaine monophasé est représenté par un segment vertical à son abscisse $x_i$. On compte ces **compositions intérieures** : les corps purs Cu et Gd aux extrémités ne sont pas des composés binaires.

Pour sélectionner les fusions congruentes, on suit chaque verticale vers le haut :

- si le solide donne un liquide de composition identique, la fusion est congruente ; la verticale aboutit au liquidus, généralement en un maximum local ;
- si le composé se décompose en un autre solide et un liquide de composition différente, notamment sur un palier péritectique, la fusion est non congruente.

Pour convertir l'abscisse en formule, une unité $\mathrm{Cu}_n\mathrm{Gd}_r$ contient $r$ atomes de Gd sur $n+r$ atomes. D'où :

$$\frac{n}{r}=\frac{1-x_i}{x_i}$$

On essaie $r=1$, puis $r=2$ si nécessaire, pour obtenir la formule irréductible demandée. **Aucune abscisse de composé ni aucun sommet de liquidus de la figure 3 n'est visible dans l'extrait.** Il n'y a donc pas de dénombrement ni de liste de formules justifiables à partir de ce seul texte.

### Q13
> [!INDICATION]
> Sur un diagramme d'équilibre, refroidir un alliage fermé conserve sa composition globale. Suivre la verticale correspondante et noter chaque frontière réellement traversée.

> [!INDICATION]
> Pour les proportions finales, écrire le bilan du gadolinium sur une mole d'atomes de l'alliage. Prendre les compositions des deux solides aux extrémités de la ligne de conjugaison finale.

#### Solution

On place la composition globale $x_0=0{,}60$ en Gd, soit $0{,}40$ en Cu, puis on descend depuis $1000\,^\circ\mathrm C$. Les températures de rupture sont les ordonnées des intersections de cette verticale avec les frontières de phases. Elles ne s'obtiennent pas à partir d'une moyenne des températures de fusion des corps purs.

Voici comment construire la courbe **dans le cas d'une solidification avec solide primaire puis eutectique** ; l'identification du parcours effectif nécessite le diagramme.

| Étape traversée | Phases | Tracé de $T$ en fonction du temps |
|---|---|---|
| Au-dessus du liquidus | Liquide $L$ | Descente régulière |
| Entrée au liquidus $T_L(x_0)$ | Apparition de $S_1$ | Cassure : début de la solidification |
| Entre liquidus et invariant | $L+S_1$ | Descente avec libération de chaleur latente |
| À $T_E$ | $L+S_1+S_2$ | Palier tandis que le liquide résiduel donne les deux solides |
| Sous $T_E$, tant que le domaine ne change pas | $S_1+S_2$ | Reprise de la descente |

À pression imposée, la coexistence à l'équilibre de trois phases d'un binaire fixe la température, d'où le palier. Si l'horizontale rencontrée est péritectique, la transformation au palier est au contraire $L+S_1\rightarrow S_2$ ; il faut alors poursuivre la lecture dans le domaine effectivement atteint.

Pour deux solides finals de fractions atomiques en Gd $x_1$ et $x_2$, notons $f_i$ la fraction des atomes de l'alliage qui se trouvent dans le solide $i$. Les bilans sont :

$$\begin{aligned}
f_1+f_2&=1,\\
x_1f_1+x_2f_2&=0{,}60.
\end{aligned}$$

On obtient les segments inverses :

$$f_1=\frac{x_2-0{,}60}{x_2-x_1}$$

$$f_2=\frac{0{,}60-x_1}{x_2-x_1}$$

Si l'on veut comparer des nombres de moles **d'unités de formule**, il faut encore diviser chaque $f_i$ par le nombre d'atomes dans l'unité correspondante, puis normaliser. **La figure 3 manquante empêche de nommer les solides, de chiffrer les ruptures et d'appliquer numériquement le levier.** Le texte permet néanmoins d'exclure la variété $\beta$ pour du Gd pur à température ambiante.

> [!PIEGE]
> La composition $60\,\%$ en Gd est celle de l'ensemble du mélange. Elle n'est, en général, ni la composition du liquide résiduel ni celle d'un solide qui cristallise.

### Q14
> [!INDICATION]
> Au point terminal, utiliser à la fois la composition du corps pur et sa température de fusion. Dériver la relation du liquidus avant de remplacer ces deux grandeurs.

> [!INDICATION]
> L'approximation de la question remplace une tangente par une corde. Identifier les deux points qui la définissent et vérifier si l'axe de composition est gradué en fraction ou en pourcentage.

#### Solution

La relation admise est mal transcrite dans l'extrait. On retrouve sa forme usuelle pour un solide pur en équilibre avec un liquide idéal riche en Gd : l'équilibre impose $RT\ln x=-\Delta_{\mathrm{fus}}G^\circ(T)$. Pour une enthalpie de fusion constante et avec $\Delta_{\mathrm{fus}}G^\circ(T_f)=0$, cela donne :

$$\ln x=\frac{\Delta_{\mathrm{fus}}H^\circ}{R}\left(\frac{1}{T_f}-\frac{1}{T}\right)$$

La dérivation donne une pente positive :

$$\frac{1}{x}=\frac{\Delta_{\mathrm{fus}}H^\circ}{RT^2}\frac{\mathrm dT}{\mathrm dx}$$

Au point de fusion du gadolinium pur :

$$\boxed{m_1=\left.\frac{\mathrm dT}{\mathrm dx}\right|_{1}=\frac{RT_f^2}{\Delta_{\mathrm{fus}}H^\circ}}$$

Sur le graphique, il faudrait lire la composition $x_E$ et la température $T_E$ du point eutectique du côté Gd. Si l'on assimile le liquidus au segment joignant ce point à $(1,T_f)$, on mesure $m_1\simeq(T_f-T_E)/(1-x_E)$. Le résultat à exploiter est :

$$\boxed{\Delta_{\mathrm{fus}}H^\circ\simeq\frac{RT_f^2(1-x_E)}{T_f-T_E}}$$

**Comparaison accessible sans le tracé.** Dans l'approximation où l'on néglige les corrections de capacité thermique et l'allotropie, la différence des enthalpies tabulées de Gd liquide et solide est $10\,\mathrm{kJ\,mol^{-1}}$. L'estimation par $T_f(S^\circ_l-S^\circ_s)$ donne aussi environ $9{,}5\,\mathrm{kJ\,mol^{-1}}$. On s'attend donc à une pente d'ordre $2{,}1\times10^3\,\mathrm K$ par unité de $x$. Ce calcul fixe **l'échelle de comparaison** ; faute de coordonnées de l'eutectique, il ne constitue pas une mesure sur le diagramme.

> [!PIEGE]
> Une différence de températures a la même valeur numérique en kelvins et en degrés Celsius, mais le facteur $T_f^2$ exige une température absolue. En outre, une pente lue par point de pourcentage doit être multipliée par 100 pour devenir une pente par unité de fraction molaire.

### Q15
> [!INDICATION]
> Équilibrer le gadolinium puis le chlore. Interpréter ensuite la rencontre des ions oxyde et ammonium comme un transfert de protons.

#### Solution

Une mole de $\mathrm{Gd_2O_3}$ donne deux moles de chlorure mixte. Comme chaque unité contient cinq Cl, les réactifs doivent contenir dix $\mathrm{NH_4Cl}$. Quatre ions ammonium restent dans le chlorure mixte. Les six autres peuvent céder chacun un proton pour donner six $\mathrm{NH_3}$, les six protons transformant les trois oxygènes de l'oxyde en trois molécules d'eau.

À $230\,^\circ\mathrm C$, le chlorure d'ammonium est employé sous sa forme solide ; l'ammoniac et l'eau sont dégagés sous forme gazeuse :

$$\boxed{\mathrm{Gd_2O_3(s)}+10\,\mathrm{NH_4Cl(s)}\longrightarrow2\,\mathrm{(NH_4)_2[GdCl_5](s)}+6\,\mathrm{NH_3(g)}+3\,\mathrm{H_2O(g)}}$$

Le gadolinium conserve son degré d'oxydation $+\mathrm{III}$ : cette étape prépare un chlorure, elle ne produit pas le métal.

### Q16
> [!INDICATION]
> Convertir la température en kelvins, puis lire les deux lignes utiles pour chaque substance : la température indiquée sur une ligne « liquide » est celle de vaporisation.

> [!INDICATION]
> Faire deux bilans « produits moins réactifs », l'un pour les enthalpies, l'autre pour les entropies. Vérifier leurs unités avant de les combiner.

#### Solution

La température de réaction est $T\simeq1623\,\mathrm K$. Le choix des états physiques peut être vérifié substance par substance :

| Substance | Position de $1623\,\mathrm K$ sous pression standard | État |
|---|---|---|
| $\mathrm{GdCl_3}$ | Entre $875$ et $1853\,\mathrm K$ | Liquide |
| $\mathrm{Ca}$ | Entre $1112$ et $1757\,\mathrm K$ | Liquide |
| $\mathrm{Gd}$ | Au-dessus de $1585\,\mathrm K$, en dessous de la vaporisation | Liquide |
| $\mathrm{CaCl_2}$ | Au-dessus de $1045\,\mathrm K$, en dessous de la vaporisation | Liquide |

L'équation à étudier, sans faire intervenir l'argon inerte, est donc :

$$2\,\mathrm{GdCl_3(l)}+3\,\mathrm{Ca(l)}\longrightarrow2\,\mathrm{Gd(l)}+3\,\mathrm{CaCl_2(l)}$$

Dans l'approximation d'Ellingham, on néglige pour ces états la variation des grandeurs standard de réaction avec $T$ pour $\Delta_r H^\circ$ et $\Delta_r S^\circ$. On utilise directement les lignes « liquide » des données à $298\,\mathrm K$ :

$$\begin{aligned}
\Delta_r H^\circ&\simeq[2(10)+3(-768)-2(-967)-3(9)]\,\mathrm{kJ\,mol^{-1}}\\
&=-377\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

$$\begin{aligned}
\Delta_r S^\circ&\simeq[2(74)+3(131)-2(198)-3(50)]\,\mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-5\,\mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}$$

Le terme entropique ne corrige ici la valeur de l'enthalpie que d'environ $8\,\mathrm{kJ\,mol^{-1}}$. On obtient :

$$\boxed{\Delta_r G^\circ(1623\,\mathrm K)\simeq-377-1623(-0{,}005)\simeq-369\,\mathrm{kJ\,mol^{-1}}}$$

Cette valeur se rapporte à la réaction qui produit **deux moles de Gd**. La relation $\ln K^\circ=-\Delta_r G^\circ/(RT)$ donne $\ln K^\circ\simeq27$, soit une constante de l'ordre de $10^{12}$. La réduction est très favorable thermodynamiquement ; ce calcul n'en prédit pas la vitesse.

### Q17
> [!INDICATION]
> La pression de vapeur saturante d'un corps pur augmente avec la température. Comparer la température de traitement aux deux températures données pour la même pression de $0{,}1\,\mathrm{Pa}$.

#### Solution

Le calcium est employé en léger excès. Il est très peu soluble dans le gadolinium solide et il peut en rester dans le bloc de métal brut après séparation des sels. Le dernier traitement remet le métal en fusion, mais cette fois sous un vide poussé.

À $1623\,\mathrm K$, on est **au-dessus** de $790\,\mathrm K$ pour le calcium : sa pression de vapeur saturante dépasse la pression imposée. Pour Gd, on est encore **en dessous** de $1680\,\mathrm K$ : sa pression de vapeur saturante reste inférieure à cette même pression. Le chauffage sous vide réalise donc une **purification par volatilisation sélective du calcium résiduel**. Il est bref pour limiter la perte du métal recherché ; une pression de vapeur faible n'est pas une pression de vapeur nulle.

## C) Électrodéposition cathodique d'hydroxyde de gadolinium

Deux phénomènes ont lieu au même endroit : une réaction électronique fournit de la base, puis une réaction de précipitation consomme cette base. Les traiter séparément permet d'expliquer aussi bien le seuil de pH que la masse déposée.

### Q18
> [!INDICATION]
> Écrire le produit ionique juste avant l'apparition du premier solide. À cet instant, la précipitation n'a pas encore appauvri la solution en gadolinium.

#### Solution

Pour la dissolution de $\mathrm{Gd(OH)_3(s)}$, le produit ionique s'écrit, en concentrations réduites, $Q_s=[\mathrm{Gd^{3+}}][\mathrm{OH^-}]^3$. Au seuil, il est égal à $K_s$. En prenant pour concentration libre en Gd la concentration apportée, soit $0{,}01\,\mathrm{mol\,L^{-1}}$, on obtient :

$$[\mathrm{OH^-}]_*^3=2\times10^{-21}\,(\mathrm{mol\,L^{-1}})^3$$

Ainsi $[\mathrm{OH^-}]_*=2^{1/3}\times10^{-7}\,\mathrm{mol\,L^{-1}}$. Cette concentration est légèrement supérieure à celle d'une solution neutre à $298\,\mathrm K$. Avec $\mathrm pK_e=14$ :

$$\boxed{\mathrm{pH}_*=7+\tfrac13\log_{10}2\simeq7{,}1}$$

Dès que le produit ionique dépasse le produit de solubilité, la précipitation est thermodynamiquement favorisée. Le pH pertinent est **celui du voisinage de la cathode** où se forment les ions hydroxyde ; il n'est pas nécessaire d'alcaliniser tout le bain jusqu'à ce pH.

### Q19
> [!INDICATION]
> Écrire d'abord la demi-équation où interviennent les électrons, puis l'équation où intervient le produit de solubilité. Éliminer l'espèce intermédiaire commune.

#### Solution

À la cathode, l'eau reçoit les électrons :

$$2\,\mathrm{H_2O(l)}+2e^-\longrightarrow\mathrm{H_2(g)}+2\,\mathrm{OH^-(aq)}$$

La précipitation, elle, n'échange aucun électron :

$$\mathrm{Gd^{3+}(aq)}+3\,\mathrm{OH^-(aq)}\longrightarrow\mathrm{Gd(OH)_3(s)}$$

La première équation produit deux ions hydroxyde, la seconde en consomme trois. Il suffit donc de multiplier la première par trois et la seconde par deux. Le bilan cathodique est :

$$\boxed{2\,\mathrm{Gd^{3+}(aq)}+6\,\mathrm{H_2O(l)}+6e^-\longrightarrow2\,\mathrm{Gd(OH)_3(s)}+3\,\mathrm{H_2(g)}}$$

Le bilan contient toujours des électrons car on n'a pas ajouté la réaction anodique. **Par mole de solide déposé, il a fallu fournir trois moles d'électrons**, non pour réduire Gd, mais pour fabriquer les trois ions hydroxyde.

### Q20
> [!INDICATION]
> Dissocier la mesure d'une tension et le passage d'un courant. Quelle électrode peut servir de référence sans que son potentiel soit modifié par l'électrolyse ?

#### Solution

On plonge dans la solution aqueuse de $\mathrm{GdCl_3}$ à $0{,}01\,\mathrm{mol\,L^{-1}}$ un support conducteur à recouvrir et une contre-électrode inerte, par exemple de platine. On place la jonction d'une électrode de référence, par exemple Ag/AgCl, à proximité du support.

```text
                      POTENTIOSTAT
           travail       référence        contre-électrode
              |              |                   |
           support        Ag/AgCl                Pt
          (cathode)       jonction             (anode)
              |              :                   |
               bain aqueux de chlorure de Gd(III)
```

Le potentiostat compare le potentiel de l'électrode de travail à celui de la référence. Il ajuste le courant dans le circuit **travail–contre-électrode** pour maintenir $E_{\mathrm{travail}}-E_{\mathrm{réf}}$ à la valeur cathodique choisie. Le courant passant dans la référence est négligeable. Une jonction de référence proche de la cathode limite l'erreur de mesure due à la chute ohmique dans la solution.

> [!PIEGE]
> Imposer la tension entre seulement deux électrodes ne fixe pas, en général, le potentiel de la cathode : le potentiel de l'anode peut varier. Par ailleurs, l'essai à courant fixé de la Q22 correspond à un autre mode de commande ; il n'impose pas indépendamment courant et potentiel.

### Q21
> [!INDICATION]
> Comparer les potentiels d'équilibre des deux réductions possibles sur la même échelle, au pH de dépôt. Les potentiels standard pris isolément ne décrivent pas cet état du bain.

#### Solution

Pour $\mathrm{Gd^{3+}}+3e^-\rightleftharpoons\mathrm{Gd(s)}$, on applique la relation de Nernst à $298\,\mathrm K$. L'activité du solide pur vaut 1. Avec les potentiels exprimés en volts par rapport à l'électrode normale à hydrogène :

$$\begin{aligned}
E_{\mathrm{Gd^{3+}/Gd}}&=E^\circ_{\mathrm{Gd^{3+}/Gd}}+\frac{0{,}060}{3}\log_{10}a(\mathrm{Gd^{3+}})\\
&\simeq-2{,}40+0{,}020\log_{10}(10^{-2})\\
&=-2{,}44\,\mathrm V.
\end{aligned}$$

Pour le dégagement de dihydrogène sous $1\,\mathrm{bar}$, le potentiel d'équilibre est $E_{\mathrm{H^+/H_2}}=-0{,}060\,\mathrm V\times\mathrm{pH}$. Au pH de début de précipitation, il vaut environ $-0{,}43\,\mathrm V$.

En polarisant l'électrode vers les potentiels décroissants, on rencontre donc la réduction de l'eau **environ deux volts avant** celle de l'ion gadolinium. Une fois le solide présent, l'augmentation de $[\mathrm{OH^-}]$ diminue encore la concentration libre en $\mathrm{Gd^{3+}}$ par l'équilibre de solubilité ; elle ne rapproche pas le seuil métallique du potentiel de travail recherché. **On n'attend pas de dépôt concurrent de gadolinium métallique dans ce procédé aqueux.** Les potentiels calculés sont des potentiels d'équilibre, et non des mesures de surtension.

### Q22
> [!INDICATION]
> Partir de la charge passée par unité de surface pendant une durée donnée. Utiliser le bilan cathodique pour traduire cette charge en une masse maximale d'hydroxyde.

> [!INDICATION]
> La comparaison avec la figure se fait directement sur une pente. Mettre la prévision de Faraday dans les unités des deux axes avant de prendre le rapport.

#### Solution

Notons $S$ la surface de cathode, $j$ la densité de courant en valeur absolue et $\sigma=m/S$ la masse déposée par unité de surface. La charge par unité de surface vaut $jt$. À efficacité totale, chaque quantité $3F$ de charge fournit une mole de $\mathrm{Gd(OH)_3}$. On en déduit :

$$\sigma_{\mathrm{th}}(t)=\frac{Mj}{3F}\,t$$

La masse molaire à employer est **celle de l'hydroxyde** :

$$M=157{,}25+3(16+1)=208{,}25\,\mathrm{g\,mol^{-1}}$$

Avec $j=10^{-2}\,\mathrm{A\,cm^{-2}}$, la pente idéale est :

$$\begin{aligned}
s_{100}&=\frac{208{,}25\times10^{-2}}{3\times96500}\,\mathrm{g\,cm^{-2}\,s^{-1}}\\
&\simeq7{,}2\times10^{-6}\,\mathrm{g\,cm^{-2}\,s^{-1}}\\
&\simeq0{,}43\,\mathrm{mg\,cm^{-2}\,min^{-1}}.
\end{aligned}$$

Sur la figure 4, il faudrait prendre deux points suffisamment éloignés de la portion exploitée et lire $s_{\mathrm{exp}}=(\sigma_2-\sigma_1)/(t_2-t_1)$. Si tout le précipité est recueilli, l'efficacité faradique de formation de l'hydroxyde est le rapport entre la charge utile, $3F$ par mole de solide, et la charge passée. Ainsi :

$$\boxed{\eta=\frac{s_{\mathrm{exp}}}{s_{100}}}$$

On multiplie ce rapport par 100 pour l'exprimer en pourcentage. **La pente expérimentale est absente de l'extrait : seule la pente de comparaison peut être chiffrée.** Si le rendement est inférieur à 1, une partie de la base produite peut avoir été neutralisée ou transportée hors de la zone de précipitation. En revanche, le simple fait d'observer du dihydrogène n'explique pas un mauvais rendement : ce gaz fait partie du bilan cathodique même lorsque le rendement est de 100 %.

## Bilan

- **Spectrophotométrie :** faire le bilan de matière avant de sommer les absorbances. La cassure d'une courbe en fonction du rapport des réactifs donne une stœchiométrie ; la pente d'une droite $\log_{10}K'$ en fonction du pH donne une information différente, sur les protons.
- **Cristal et alliage :** distinguer le nombre de voisins, la population de la maille et le nombre d'atomes d'une unité de formule. Pour un refroidissement, suivre la composition globale verticalement, puis lire les compositions de phases horizontalement.
- **Thermodynamique :** choisir les états physiques avant de sommer les données. Une grande constante d'équilibre justifie un sens de réaction favorable, non une durée de réaction.
- **Électrochimie :** identifier l'espèce qui reçoit effectivement les électrons. Ici, relier une mole d'électrons à une mole d'ions hydroxyde est le raisonnement commun au mécanisme du dépôt et au calcul de son efficacité.
