# Centrale-Supélec PC — Chimie 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le sujet demande comment une molécule simple, puis une cavité portant un ion métallique, peuvent reproduire une fonction enzymatique. Dans la **partie I** (Q1–Q28), il faut suivre les protons : celui du sucre, ceux des catalyseurs, puis celui de la pipéridine. La polarimétrie et la spectrophotométrie transforment des concentrations en signaux mesurables. Dans la **partie II** (Q29–Q53), il faut suivre les sites de coordination : leur construction, leur occupation par le solvant ou le substrat, puis leur blocage par le produit. Les principaux outils sont la réactivité organique, la RMN, l’action des masses et le bilan enthalpique.

**Gestion des 4 h.** Un partage possible est de consacrer environ 2 h à la première partie, 1 h 45 à la seconde et 15 min aux vérifications. Q6, Q23 et Q44 méritent un calcul au brouillon. À l’inverse, les questions sur les extractions, la recristallisation, la stœchiométrie et les $\mathrm pK_a$ sont assez indépendantes pour être traitées sans attendre d’avoir résolu tout un mécanisme.

Plusieurs courbes et la séquence de synthèse de la figure B ont disparu du texte extrait. Pour ces questions, le guide indique **la grandeur qu’il faudrait lire et la conclusion qu’autoriserait cette lecture**. Une valeur prédite à partir d’un modèle n’est pas présentée comme un point expérimental.

## Partie I — Étude d’un catalyseur bifonctionnel

Le fil conducteur est l’ouverture réversible d’un hémiacétal. En faisant varier le catalyseur plutôt que le substrat, on peut distinguer l’action séparée d’un acide et d’une base de leur action concertée.

### I.A — Étude cinétique de la mutarotation du glucose, avec ou sans catalyse

**I.A.1) Hémiacétalisation du D-glucose**

### Q1
> [!INDICATION]
> Numéroter le glucose à partir de l’aldéhyde. Chercher quel OH peut atteindre le carbonyle en fermant un cycle à six atomes.

> [!INDICATION]
> Faire apparaître séparément activation du carbonyle, formation de la liaison et régénération de l’acide.

#### Solution

Le carbone aldéhydique est C1. Le trajet C1–C2–C3–C4–C5–O5 contient déjà six atomes : c’est donc l’oxygène de l’alcool en C5 qui doit se lier à C1.

1. Un doublet de l’oxygène carbonylé capte H de $\mathrm{H_3O^+}$. Il se forme $\mathrm{C1=OH^+}$ et de l’eau ; C1 est plus électrophile.
2. Un doublet de O5 attaque C1. Simultanément le doublet $\pi$ de C1=O revient sur l’oxygène : cet oxygène devient celui d’un OH neutre. Le nouveau cycle porte la charge positive sur O5, qui possède trois liaisons.
3. Une molécule d’eau arrache le proton de O5. On obtient l’hémiacétal neutre et $\mathrm{H_3O^+}$ est régénéré.

> [!PIEGE]
> Les deux oxygènes du motif hémiacétalique n’ont pas la même origine. Marquer O5 avant de tracer les flèches évite de mettre l’ancien oxygène carbonylé dans le cycle.

### Q2
> [!INDICATION]
> Fixer l’orientation de la projection de Haworth avant de placer les substituants. Ne pas attribuer arbitrairement une configuration au centre que l’addition vient de créer.

#### Solution

Plaçons O5 en haut à droite et C1 à droite :

```text
          C5────O5
         /        \
        C4         C1
         \        /
          C3────C2
```

Dans cette convention, les OH du D-glucose qui seraient à droite dans la projection de Fischer sont dirigés vers le bas dans Haworth. La suite droite–gauche–droite aux carbones 2, 3 et 4 donne donc **bas–haut–bas**. Le $\mathrm{CH_2OH}$ porté par C5 est vers le haut. Les H correspondants sont de l’autre côté. En C1, le produit possède un H et un OH : on place ce dernier sur une liaison ondulée si l’on ne choisit pas l’anomère.

### Q3
> [!INDICATION]
> Passer de Haworth à une chaise sans changer les faces haut et bas. Placer d’abord les liaisons axiales, qui alternent le long du cycle.

#### Solution

Prenons la chaise ${}^{4}C_1$. La liaison axiale en C1 est dirigée vers le bas, celle de C2 vers le haut, et ainsi de suite. Pour un D-glucopyrannose, $\alpha$ signifie que le OH en C1 est de face opposée au $\mathrm{CH_2OH}$ de C5 ; $\beta$ signifie qu’ils sont de même face. Les deux représentations en chaise sont donc entièrement spécifiées par ce tableau :

| Centre et groupe | Chaise $\alpha$ | Chaise $\beta$ |
|---|---|---|
| C1–OH | axial, bas | équatorial, haut |
| C2–OH | équatorial, bas | équatorial, bas |
| C3–OH | équatorial, haut | équatorial, haut |
| C4–OH | équatorial, bas | équatorial, bas |
| C5–$\mathrm{CH_2OH}$ | équatorial, haut | équatorial, haut |

Compléter chaque carbone par H sur l’autre liaison disponible.

> [!PIEGE]
> Un retournement de chaise échange axial et équatorial, mais conserve haut et bas. Il ne transforme donc pas l’anomère $\alpha$ en anomère $\beta$.

### Q4
> [!INDICATION]
> Comparer les deux chaises en comptant les substituants axiaux autres que H.

#### Solution

Dans la chaise $\beta$ de Q3, tous les groupes OH et le groupe $\mathrm{CH_2OH}$ sont équatoriaux. Dans la chaise $\alpha$, le OH anomérique axial subit des interactions 1,3-diaxiales, en particulier avec des hydrogènes axiaux de la même face. **La chaise tout équatoriale est le $\beta$-D-glucopyrannose**, forme la plus stable dans les conditions étudiées.

**I.A.2) Équilibre entre les deux stéréoisomères cycliques du D-glucose**

### Q5
> [!INDICATION]
> Écrire la rotation du mélange comme la somme des rotations des deux solutés. La rotation finale n’est pas elle-même un pouvoir rotatoire spécifique.

#### Solution

La loi de Biot s’écrit $\theta=\ell\sum_j[\alpha]_j c_{m,j}$ avec des concentrations massiques dans les unités des pouvoirs rotatoires fournis. Diviser la rotation finale par le trajet optique et par la concentration massique totale donne :

$$[\alpha]_{\rm mél}=\frac{10{,}5}{2\times0{,}1}=52{,}5\ \mathrm{deg\,cm^3\,g^{-1}\,dm^{-1}}.$$

Cette valeur est comprise entre 18,7 et 112. Si $x_\alpha$ est la fraction de l’anomère $\alpha$, on a $52{,}5=112x_\alpha+18{,}7(1-x_\alpha)$. On trouve $x_\alpha\simeq0{,}362$ et $x_\beta\simeq0{,}638$. Les masses molaires étant égales, ces fractions conviennent aussi pour les quantités de matière. Avec l’approximation des activités idéales,

$$\boxed{K^\circ_{\alpha\to\beta}=\frac{x_\beta}{x_\alpha}\simeq1{,}76}$$

Le résultat supérieur à 1 retrouve la prédominance, mais non l’exclusivité, de la forme $\beta$.

**I.A.3) Étude cinétique de la mutarotation du glucose**

### Q6
> [!INDICATION]
> Éliminer une concentration à l’aide du bilan de matière. Chercher quelle grandeur décroît exponentiellement vers zéro.

> [!INDICATION]
> La pente d’une droite fournit une combinaison des deux constantes. Pour les séparer sans imposer le résultat de Q5, exploiter le plateau de cette nouvelle expérience.

#### Solution

Notons $a$ et $b$ les concentrations molaires des anomères $\alpha$ et $\beta$. Avec $a+b=c_{\rm tot}$, les deux actes élémentaires donnent

$$\frac{\mathrm da}{\mathrm dt}=-k_1a+k_{-1}(c_{\rm tot}-a).$$

À l’équilibre, le membre de droite est nul. En retranchant l’équation à l’équilibre de l’équation à la date $t$, on obtient une décroissance exponentielle de $a-a_\infty$ de constante $\lambda=k_1+k_{-1}$. Comme l’angle est affine en $a$, la même loi vaut pour $\theta-\theta_\infty$.

Dans cette cuve, la concentration a changé depuis Q5. La rotation initiale calculée est $2\times0{,}182\times112=40{,}77^\circ$. La rotation finale lue à 3600 s est environ $19{,}0^\circ$. On construit

$$Y(t)=\ln\frac{40{,}77-19{,}0}{\theta(t)-19{,}0}.$$

Par exemple, $Y(520\ \mathrm s)\simeq1{,}36$ et $Y(1020\ \mathrm s)\simeq2{,}67$. L’ensemble des points avant le plateau donne une pente voisine de $2{,}6\times10^{-3}\ \mathrm{s^{-1}}$.

Pour le $\beta$ pur, on calculerait $2\times0{,}182\times18{,}7=6{,}81^\circ$. L’équilibre cinétique impose $k_1a_\infty=k_{-1}b_\infty$. Par interpolation entre les deux rotations pures :

$$r=\frac{b_\infty}{a_\infty}=\frac{40{,}77-19{,}0}{19{,}0-6{,}81}\simeq1{,}79.$$

$$\boxed{k_1=\frac{r\lambda}{1+r}\simeq1{,}67\times10^{-3}\ \mathrm{s^{-1}}}$$

$$\boxed{k_{-1}=\frac{\lambda}{1+r}\simeq9{,}3\times10^{-4}\ \mathrm{s^{-1}}}$$

La différence entre les rapports 1,79 et 1,76 est faible : utiliser directement le pouvoir spécifique de Q5 prédirait un plateau à $19{,}11^\circ$ au lieu de $19{,}0^\circ$.

> [!METHODE]
> Pour une relaxation réversible du premier ordre, la position du plateau et la rapidité d’approche ne renseignent pas sur la même combinaison des constantes. Ne pas inclure le plateau lui-même dans le logarithme.

**I.A.4) Catalyse acido-basique de la mutarotation du glucose**

### Q7
> [!INDICATION]
> Examiner ce qui resterait de la loi si l’on pouvait supprimer l’une des voies catalytiques.

#### Solution

À concentration donnée en glucose, la transformation peut passer par des voies parallèles. La partie $k_0$ regroupe les voies insensibles aux concentrations en oxonium et hydroxyde, en particulier une éventuelle contribution de l’eau. La partie $k_h[\mathrm{H_3O^+}]$ est la catalyse acide spécifique ; la partie $k_w[\mathrm{HO^-}]$ est la catalyse basique spécifique. Elles augmentent la vitesse d’approche de l’équilibre. La dimension de chaque terme doit être celle d’une fréquence : $k_0$ est en $\mathrm{s^{-1}}$, et $k_h,k_w$ en $\mathrm{L\,mol^{-1}\,s^{-1}}$.

### Q8
> [!INDICATION]
> Les concentrations en oxonium et en hydroxyde ne varient pas indépendamment. Remplacer l’une par une expression faisant intervenir le produit ionique de l’eau.

#### Solution

Avec $h=[\mathrm{H_3O^+}]/c^\circ$, on a $[\mathrm{HO^-}]/c^\circ=K_e/h$ en solution idéale. La partie variable de $k$ est donc $c^\circ(k_hh+k_wK_e/h)$. Sa dérivée en $h$ est $c^\circ(k_h-k_wK_e/h^2)$, négative avant son unique zéro, positive après. Puisque le pH et $h$ sont en correspondance monotone, il s’agit aussi d’un minimum en fonction du pH.

$$h_{\min}=\sqrt{\frac{k_wK_e}{k_h}}.$$

$$\boxed{\mathrm{pH}_{\min}=\frac{\mathrm pK_e+\log_{10}(k_h/k_w)}{2}}$$

Au minimum, $k_h[\mathrm{H_3O^+}]=k_w[\mathrm{HO^-}]$. On peut vérifier en remplaçant $h$ que $k_{\min}=k_0+2c^\circ\sqrt{k_hk_wK_e}$. Du côté acide, la voie oxonium l’emporte ; du côté basique, la voie hydroxyde l’emporte.

> [!PIEGE]
> L’égalité porte sur les contributions à la vitesse, pas nécessairement sur les concentrations des deux ions. Le minimum n’est donc pas forcément à pH 7.

### I.B — Propriétés acido-basiques et forme tautomère de la 2-hydroxypyridine

### Q9
> [!INDICATION]
> Faire deux comparaisons distinctes : HP comme base vis-à-vis de la pyridine, puis HP comme acide vis-à-vis du phénol.

#### Solution

Pour la base, $K_b(\mathrm{HP})=K_b(\text{pyridine})/10^4$. Puisque $K_aK_b=K_e$ pour un couple conjugué, l’acide conjugué de HP est **plus** acide que le pyridinium de quatre unités de $\mathrm pK_a$. La première frontière est donc 1,3. Pour HP donneur de proton, c’est $K_a$ qui est divisé par $10^2$ : la seconde frontière est $9{,}9+2=11{,}9$.

```text
                             pH croissant
        cation          1,3       neutre        11,9       anion
     H₂P⁺ (N–H⁺, OH)     |     HP (1a ou 1b)      |     P⁻ (N/O)
```

À gauche, on peut écrire l’ion 2-hydroxypyridinium, et à droite l’ion pyridin-2-olate comportant le motif $\mathrm{N=C-O^-}$. Entre les deux, l’espèce n’a pas de charge globale ; en eau le lactame est la forme neutre majoritaire d’après les données de tautomérie. Le passage lactime–lactame n’ajoute pas une frontière de protonation au diagramme.

### Q10
> [!INDICATION]
> Former une fonction amide sans changer ni la formule brute ni le cycle à six atomes.

#### Solution

On déplace le H du OH de C2 sur l’azote du cycle. En même temps, C2–O devient C2=O et N=C2 devient N–C2. Dans une écriture localisée, le tour du cycle est **NH–C(=O)–CH=CH–CH=CH**, avec fermeture du dernier carbone sur NH. La fonction $\mathrm{-NH-C(=O)-}$ fait de 1b un lactame, la 2-pyridone.

> [!PIEGE]
> Les formes tautomères diffèrent par la position d’un noyau H. Ce ne sont pas deux formules mésomères d’une seule espèce.

### Q11
> [!INDICATION]
> Choisir deux formules de Kekulé qui ont autant de liaisons communes que possible. Dans la différence des bilans d’atomisation, ne garder que les liaisons modifiées.

#### Solution

Du côté lactime, le fragment est $\mathrm{N=C-O-H}$ ; du côté lactame, il devient $\mathrm{H-N-C=O}$. Le reste du cycle peut se représenter à l’identique. Pour la réaction gazeuse, on additionne les énergies nécessaires pour dissocier les liaisons initiales et on retranche les énergies rendues en formant les finales :

$$\Delta_{\rm r}H^\circ\simeq(615+351+464)-(390+293+730)\ \mathrm{kJ\,mol^{-1}}.$$

On trouve **$+17\ \mathrm{kJ\,mol^{-1}}$**. C’est une estimation par des valeurs moyennes ; elle ne décrit pas exactement la délocalisation électronique des deux cycles.

Le sens 1a vers 1b est endothermique dans ce modèle. Le résultat va dans le sens d’une préférence enthalpique pour 1a, mais ce n’est pas une démonstration de sa prédominance à température fixée. L’expérience donne $K^\circ=0{,}40$, soit $\Delta_{\rm r}G^\circ=-RT\ln(0{,}40)>0$. Il faudrait connaître aussi $\Delta_{\rm r}S^\circ$ pour arriver à cette conclusion à partir de l’enthalpie.

### Q12
> [!INDICATION]
> Pourquoi avoir méthylé tantôt O, tantôt N dans les deux références ? Comparer les signatures électroniques, puis tenir compte des concentrations différentes des solutions.

#### Solution

Avec O méthylé, 4 ne peut plus transférer le H de OH vers N : sa structure électronique modélise 1a. Avec N méthylé, 5 modélise 1b. Les maxima à 274 et 281 nm sont donnés pour 4, et ne doivent pas être attribués d’emblée à une solution de lactame pur.

On ramène d’abord les spectres des références à des coefficients $\varepsilon_j(\lambda)=A_j(\lambda)/(\ell c_j)$. Pour $x_b=[1b]/([1a]+[1b])$, l’additivité de Beer-Lambert conduit à

$$\frac{A_1(\lambda,T)}{\ell c_1}\simeq\varepsilon_4(\lambda)+x_b(T)\big[\varepsilon_5(\lambda)-\varepsilon_4(\lambda)\big].$$

À une longueur d’onde où les deux coefficients diffèrent nettement, on en tire $x_b$, puis $K(T)=x_b/(1-x_b)$. Si la solution présente les signatures distinctives des deux références, les deux tautomères coexistent. Une évolution du spectre normalisé vers celui de 5 à plus haute température traduirait une augmentation de la fraction de lactame ; une évolution vers 4, une augmentation de la fraction de lactime. Ce raisonnement suppose des coefficients de référence peu variables sur l’intervalle thermique.

**Limite :** le texte ne donne pas les courbes de 1 et 5. Les constantes dans l’eau et dans le cyclohexane indiquent une forte sensibilité au solvant, mais ne déterminent ni la fraction ni son évolution thermique dans le chloroforme.

### I.C — Activité catalytique bifonctionnelle de la 2-hydroxypyridine

### Q13
> [!INDICATION]
> Lors de l’ouverture, quel oxygène doit perdre H pour devenir carbonyle, et quel oxygène doit gagner H pour devenir alcool ?

#### Solution

L’oxygène du OH de C1 doit former la double liaison C=O : enlever son proton facilite cette transformation. Le doublet non liant de la pyridine lui permet de recevoir ce proton ; c’est une catalyse basique générale. Inversement l’oxygène du cycle, O5, doit se détacher de C1 en donnant C5–OH. Le phénol peut lui céder un proton ; c’est une catalyse acide générale. Il ne s’agit pas ici d’attribuer un pH aqueux à la solution dans le benzène.

### Q14
> [!INDICATION]
> Placer la lactime entre les deux oxygènes du sucre. Chercher à effectuer l’ouverture sans laisser ni alcoolate libre ni oxonium isolé.

> [!INDICATION]
> Pour achever la mutarotation, il faut aussi repartir de l’aldéhyde et expliquer comment le catalyseur retrouve son état initial.

#### Solution

La disposition utile comporte deux contacts : $\mathrm{O1-H\cdots N}$ et $\mathrm{O5\cdots H-O_{HP}}$. Pendant l’ouverture, les événements suivants sont couplés :

| Site | Transformation |
|---|---|
| OH anomérique | perd H au profit de N ; O1 forme $\mathrm{C1=O1}$ |
| O5 du cycle | perd sa liaison à C1 et reçoit H du catalyseur |
| Lactime | remplace $\mathrm{N=C-OH}$ par $\mathrm{NH-C=O}$ |

Le produit ouvert est l’aldéhyde portant un alcool en C5, et le catalyseur se retrouve sous forme lactame. Lors de la fermeture, l’oxygène carbonylé du lactame peut capter le H de C5–OH pendant que son NH donne H à l’oxygène aldéhydique. O5 se lie de nouveau à C1. L’aldéhyde ayant un carbone trigonal, une fermeture sur l’autre face donne l’autre anomère. **L’ensemble du cycle catalytique régénère la lactime sans exiger d’intermédiaire dipolaire de haute énergie.**

### Q15
> [!INDICATION]
> Comparer d’abord le mélange à la somme des effets individuels en ne comptant qu’une fois la vitesse de fond. Faire ensuite deux comparaisons distinctes avec HP : à effet voisin et à concentration voisine.

#### Solution

Travaillons directement sur la ligne $10^6k$ du tableau. Le passage de 1,3 à 1,7 attribue au phénol une contribution de 0,4 ; la pyridine en apporte 4,8. La pyridine seule accélère donc davantage que le phénol seul dans cet essai. Si les deux apports s’ajoutaient sans coopération, on attendrait

$$10^6 k_{\rm add}=1{,}7+6{,}1-1{,}3=6{,}5$$

pour $k$ exprimé en $\mathrm{s^{-1}}$. La mesure est 131 : environ **20 fois l’additif** et **100 fois le témoin sans catalyseur**. Il existe une voie beaucoup plus rapide lorsque les deux fonctions sont présentes ensemble.

Une concentration en HP de $0{,}99\ \mathrm{mmol\,L^{-1}}$ suffit pour obtenir 143, alors que le mélange demandait $100\ \mathrm{mmol\,L^{-1}}$ de chaque partenaire pour atteindre 131. À concentrations voisines en chaque type de site, le rapport vaut $3000/131\simeq23$ en faveur de HP. Réunir les sites sur un même squelette évite d’avoir à amener deux molécules indépendantes dans la bonne disposition auprès du sucre.

Les données ne donnent pas pour autant un ordre un en HP : entre les deux essais avec HP, la concentration est multipliée par 100 et l’incrément de $k$ au-dessus du fond seulement par environ 21. Le tableau ne permet pas de choisir une cause précise de cette non-proportionnalité.

### I.D — Méthylation de la 2-hydroxypyridine

**I.D.1) Alkylation des ions énolate**

### Q16
> [!INDICATION]
> Arracher un proton en $\alpha$ de l’acétone, puis délocaliser le doublet ainsi obtenu dans le système carbonylé.

#### Solution

Une première écriture est $\mathrm{CH_3-C(=O)-CH_2^-}$. En formant la liaison double entre les deux carbones et en reportant le doublet $\pi$ du carbonyle sur O, on obtient $\mathrm{CH_3-C(O^-)=CH_2}$. Ce sont deux formes limites du **même anion**. Un électrophile peut y nouer une liaison au carbone terminal en $\alpha$ ou à l’oxygène : c’est le sens d’« ambident ».

### Q17
> [!INDICATION]
> Ne pas confondre la densité électronique totale avec le coefficient d’une orbitale frontière. Lequel des deux critères intervient dans l’hypothèse demandée ?

#### Solution

L’énolate donne un doublet : son orbitale frontière pertinente est la plus haute occupée, et non la plus basse vacante. Pour cet énolate, le lobe donneur est plus développé sur le carbone en $\alpha$ que sur O. À recouvrement favorable avec l’orbitale de l’électrophile, c’est donc la liaison carbone–méthyle qui se forme préférentiellement : **PC est $\mathrm{CH_3COCH_2CH_3}$**.

En revanche, une forte part de la charge négative totale est portée par O, atome plus électronégatif. Si l’interaction électrostatique domine, l’électrophile attaque ce site et forme **l’éther d’énol PO, $\mathrm{CH_2=C(OCH_3)CH_3}$**. On n’a pas à supposer que deux populations distinctes d’énolates réagissent chacune de son côté.

**I.D.2) Synthèse de la 2-méthoxypyridine**

### Q18
> [!INDICATION]
> Distinguer le site à méthyler, la source de méthyle, la base et le milieu. Pour un liquide pur, passer de son volume à sa masse avant de compter les moles.

#### Solution

Le soluté HP fournit le squelette pyridinique. Le carbonate permet la formation de l’espèce déprotonée nucléophile ; l’argent est également utile car le départ d’iodure peut s’accompagner de précipitation de AgI. Le $\mathrm pK_s$ élevé fourni signale la très faible solubilité de ce sel en eau. Il ne faut pas utiliser les $\mathrm pK_a$ aqueux comme des constantes quantitatives dans l’hexane. Celui-ci joue le rôle de milieu organique aprotique, non celui d’un réactif.

L’iodométhane est l’agent méthylant : le nucléophile attaque son carbone et l’iodure part. Sa masse molaire vaut $M(\mathrm{CH_3I})\simeq141{,}94\ \mathrm{g\,mol^{-1}}$. Sa densité correspond à une masse volumique d’environ $2{,}28\ \mathrm{g\,mL^{-1}}$. D’où

$$n=\frac{2{,}0\times2{,}28}{141{,}94}\ \mathrm{mol}\simeq3{,}2\times10^{-2}\ \mathrm{mol}.$$

**Environ 32 mmol sont offertes pour 2,1 mmol nécessaires : le méthylant est en large excès.**

### Q19
> [!INDICATION]
> Repérer le changement d’échelle entre les deux opérations : d’abord séparer des phases, puis retirer l’humidité d’une phase déjà séparée.

#### Solution

Après ajout d’eau, on met en contact la phase aqueuse avec du dichlorométhane. Le produit organique neutre se partage en faveur de la phase organique, tandis que les espèces ioniques hydrosolubles restent de préférence dans l’eau. On sépare et on recommence avec du solvant frais pour récupérer une partie de ce qui restait dans l’eau. Les extraits organiques sont réunis.

Ces extraits ne sont pas parfaitement secs. $\mathrm{MgSO_4}$ anhydre fixe l’eau résiduelle en s’hydratant. Il est ensuite éliminé par filtration ; ce n’est qu’après ce séchage que l’on évapore le solvant pour isoler le produit.

### Q20
> [!INDICATION]
> Déterminer la quantité théorique à partir du réactif limitant, non à partir de la quantité d’agent méthylant versée.

#### Solution

Un squelette HP peut donner au plus une molécule de 2-méthoxypyridine. Le maximum est donc $2{,}1\ \mathrm{mmol}$ et la quantité isolée $0{,}40\ \mathrm{mmol}$. Le rendement vaut **$0{,}40/2{,}1\simeq19\,\%$**. On récupère moins d’un cinquième du maximum du produit recherché.

> [!PIEGE]
> Ce n’est pas la preuve que 81 % de N-méthylpyridone se sont formés. Il faudrait aussi doser le substrat restant, les sous-produits et connaître les pertes de traitement.

**I.D.3) Obtention de la N-méthylpyridone**

### Q21
> [!INDICATION]
> Repartir du couple lactame/lactime. Après action de la base, écrire la forme limite qui montre le doublet nécessaire à la nouvelle liaison N–C.

#### Solution

Le NH de la forme pyridone peut être déprotoné par la potasse. Le même anion s’obtient par déprotonation du OH de la lactime ; ses deux écritures utiles sont $\mathrm{-N^--C(=O)-}$ et $\mathrm{-N=C(O^-)-}$. Dans la voie observée, le doublet de N attaque un groupe $\mathrm{CH_3}$ de $\mathrm{CH_3O-SO_2-OCH_3}$. La liaison entre ce méthyle et O se rompt vers O, libérant l’ion méthylsulfate. On conserve le carbonyle et on forme $\mathrm{-N(CH_3)-C(=O)-}$.

C’est une **substitution nucléophile sur un méthyle**, et non une attaque sur le soufre. La solvatation par l’alcool peut diminuer la disponibilité nucléophile de O par rapport à N. La N-alkylation majoritaire est donnée expérimentalement ; la seule abondance du lactame neutre ne suffirait pas à en déduire une proportion de produits.

### I.E — Étude cinétique d’une substitution nucléophile catalysée par la 2-hydroxypyridine

### Q22
> [!INDICATION]
> Arrêter le mécanisme juste après l’addition, avant tout départ. Numéroter le cycle à partir du carbone portant le nitrile pour retrouver les sites ortho et para du carbone attaqué.

#### Solution

La pipéridine est une amine secondaire. Son doublet se lie au carbone C2 porteur de F. L’azote a alors quatre liaisons, notamment N–H et la nouvelle liaison N–C2 : il est positif. C2 possède encore C–F et devient tétraédrique. Le cycle n’est plus aromatique et porte une charge négative. Une écriture du fragment cyclique part de C1 chargé négativement, avec des doubles liaisons C3=C4 et C5=C6. Le déplacement de ces doubles liaisons place aussi la charge sur C3 ou C5.

L’intérêt des substituants apparaît en poursuivant deux de ces écritures :

- en C1 : $\mathrm{C_1^--C{\equiv}N}\longleftrightarrow\mathrm{C_1=C=N^-}$ ;
- en C5 : $\mathrm{C_5^--N^+(=O)O^-}\longleftrightarrow\mathrm{C_5=N^+(O^-)_{2}}$.

La charge peut ainsi atteindre des hétéroatomes électronégatifs. L’effet attracteur des groupes **cyano ortho** et **nitro para** stabilise l’adduit $\sigma$, globalement neutre mais à charges séparées. Le départ de F et la perte du proton de l’azote concernent la suite du mécanisme.

### Q23
> [!INDICATION]
> Dresser pour IR un bilan de flux. Il y a plusieurs voies de disparition, mais les deux figures ont une étape de formation en commun.

> [!INDICATION]
> Pour la vitesse du produit, sélectionner seulement les flux de sortie qui donnent effectivement 6.

#### Solution

Notons $I=[\mathrm{IR}]$. La formation de IR se fait à la vitesse $k_1[\mathbf 3][\mathrm{Pip}]$. Il peut revenir aux réactifs ou donner le produit par deux voies, dont une bimoléculaire avec HP. D’où

$$\frac{\mathrm dI}{\mathrm dt}=k_1[\mathbf 3][\mathrm{Pip}]-k_{-1}I-k_2 I-k_3[\mathrm{HP}]I.$$

Après une courte installation du régime cinétique, on suppose IR assez réactif pour que sa concentration varie lentement devant les flux qui l’alimentent et le consomment. Son bilan est alors pratiquement nul. En négligeant les réactions inverses à partir de 6,

$$\frac{\mathrm d[\mathbf 6]}{\mathrm dt}=(k_2+k_3[\mathrm{HP}])I.$$

On en déduit

$$\boxed{v=k_{\rm app}[\mathbf 3][\mathrm{Pip}]}$$

avec

$$\boxed{k_{\rm app}=k_1\frac{k_2+k_3[\mathrm{HP}]}{k_{-1}+k_2+k_3[\mathrm{HP}]}}.$$

Pour parler d’une constante dans chaque essai, on prend $[\mathrm{HP}]$ libre pratiquement constant. La fraction qui multiplie $k_1$ est la proportion des sorties de IR allant au produit. Elle est sans dimension et comprise entre zéro et un.

### Q24
> [!INDICATION]
> Un catalyseur de la seconde étape peut-il accélérer la production si presque tous les intermédiaires formés deviennent déjà des produits ?

#### Solution

Posons $b=k_2+k_3[\mathrm{HP}]$ et $r=k_{-1}/b$. L’expression précédente devient $k_1/(1+r)$.

- **$r\gg1$ :** beaucoup d’additions sont suivies d’un retour. Alors $k_{\rm app}\simeq k_1(k_2+k_3[\mathrm{HP}])/k_{-1}$. Faciliter l’élimination détourne une partie de ces retours vers 6. L’accélération devient importante si $k_3[\mathrm{HP}]$ n’est pas petit devant $k_2$.
- **$r\ll1$ :** une addition aboutit presque toujours au produit. La vitesse est voisine de celle de l’addition, $k_1[\mathbf 3][\mathrm{Pip}]$. Accélérer encore la sortie de IR ne change guère la vitesse globale.

Il faut distinguer **inefficacité dès le témoin** et **saturation à forte concentration en HP**. Dans le second cas, HP a pu accélérer la réaction par rapport au témoin, même si une dose supplémentaire ne donne plus de gain mesurable.

### Q25
> [!INDICATION]
> Chercher un rapport qui élimine la constante de formation de IR. Préciser dans quel régime le graphe demandé est une droite.

#### Solution

Si le retour est beaucoup plus rapide que les éliminations dans le domaine étudié, on a une droite d’ordonnée à l’origine $a=k_1k_2/k_{-1}$ et de pente $m=k_1k_3/k_{-1}$. Ainsi

$$\boxed{\frac{k_3}{k_2}=\frac{m}{a}}.$$

Ce rapport est en $\mathrm{L\,mol^{-1}}$ : c’est son produit par $[\mathrm{HP}]$ qui compare les deux voies d’élimination à la concentration choisie.

Pour des mesures couvrant aussi la saturation, le tracé brut de Q23 est courbe. On peut l’ajuster directement, ou repérer le plateau $k_1$ puis transformer la loi :

$$\frac{k_{\rm app}}{k_1-k_{\rm app}}=\frac{k_2}{k_{-1}}+\frac{k_3}{k_{-1}}[\mathrm{HP}].$$

Le quotient pente sur ordonnée à l’origine de cette nouvelle droite fournit $k_3/k_2$ sans supposer le prééquilibre. Une série de mesures toutes confondues avec le plateau est en revanche peu informative.

### Q26
> [!INDICATION]
> Relier $A'(0)$ à la vitesse initiale. Pour éliminer le coefficient d’extinction, écrire aussi Beer-Lambert en fin de réaction.

#### Solution

La cuve ne contient initialement pas de produit. À 370 nm, après correction du blanc, $A=\varepsilon\ell[\mathbf 6]$. Si le substrat limitant 3 réagit complètement suivant la stœchiométrie 1:1, sa concentration initiale dans le mélange fixe $A_{\rm fin}=\varepsilon\ell[\mathbf 3]_i$.

Les deux prises d’essai apportent environ 18 molécules de Pip pour une de 3. Au début, on peut en tout cas utiliser les deux concentrations initiales dans la vitesse. Après le transitoire microscopique négligé à Q23, la tangente initiale vérifie

$$A'(0)=\varepsilon\ell k_{\rm app}[\mathbf 3]_i[\mathrm{Pip}]_i.$$

On obtient bien

$$\boxed{A(t)\simeq A_{\rm fin} k_{\rm app}[\mathrm{Pip}]_i t}.$$

Autre vérification : en traitant Pip en excès comme constante sur tout le suivi, l’intégration donne $A/A_{\rm fin}=1-\exp(-k_{\rm app}[\mathrm{Pip}]_i t)$. Le premier terme du développement est celui demandé.

> [!PIEGE]
> L’énoncé emploie aussi $[\mathrm{Pip}]_0$ pour la solution avant mélange. Les concentrations cinétiques sont celles **dans la cuve**. Pour 2 mL au total, elles valent $2{,}4\times10^{-3}\ \mathrm{mol\,L^{-1}}$ pour Pip et $1{,}335\times10^{-4}\ \mathrm{mol\,L^{-1}}$ pour 3. Utiliser le volume réel si HP est apporté dans un volume significatif.

### Q27
> [!INDICATION]
> Distinguer trois niveaux : une tangente à l’origine, une loi sur toute une courbe et une variation indépendante des concentrations initiales.

#### Solution

On doit examiner si les premières mesures sont compatibles avec une droite partant de zéro. Pour chaque teneur en HP, la pente $s$ doit donner le même $k_{\rm app}=s/(A_{\rm fin}[\mathrm{Pip}]_i)$ que l’ajustement temporel en pseudo-premier ordre, si l’approximation d’excès est utilisée. On peut ensuite confronter la dépendance en HP à la loi de Q23.

Une partie initiale linéaire est une **vérification de compatibilité**, pas une identification unique : toute courbe régulière de vitesse initiale non nulle possède une tangente. À concentrations initiales de 3 et de Pip fixées, on ne mesure pas séparément leurs ordres par la seule comparaison de ces tangentes. Pour cela il faudrait, par exemple, répéter des mesures initiales en faisant varier tour à tour chaque réactif à HP fixé.

Les courbes proprement dites ne figurent pas dans l’extraction. On ne peut donc ni affirmer leur linéarité observée sur tel intervalle ni chiffrer leur accord avec le modèle.

### Q28
> [!INDICATION]
> Utiliser le témoin sans catalyseur. Une pente d’absorbance n’est comparable à une constante cinétique qu’après prise en compte de la dilution et de l’absorbance finale.

#### Solution

Pour $C=[\mathrm{HP}]$, calculons $u(C)=s(C)/(A_{\rm fin}[\mathrm{Pip}]_i)$. C’est précisément $k_{\rm app}(C)$. Si $u(C)>u(0)$ au-delà de la dispersion expérimentale, HP accélère la substitution. Si toute la série vérifie le régime affine de Q25, le **facteur d’accélération** a la forme

$$\frac{u(C)}{u(0)}\simeq1+\frac{k_3}{k_2}C.$$

Une pente importante de ce rapport en fonction de $C$ signifierait une efficacité élevée. Des valeurs pratiquement constantes ne montreraient pas d’accélération dans le domaine étudié, que l’élimination catalysée soit lente ou que l’addition limite déjà la réaction. Sans la figure 10, on ne peut choisir expérimentalement entre ces comportements. L’efficacité établie sur le sucre à Q15 ne constitue pas une mesure pour cet autre substrat.

## Partie II — Hydratation de l’acétonitrile catalysée par un complexe du zinc

Le ligand est une cavité portant quatre bras imidazole. Pour ne pas se perdre dans sa structure, on peut traiter un seul motif lors des réactions organiques, puis revenir à la molécule entière pour les intégrations RMN, les rendements et la stœchiométrie.

### II.A — Synthèse du ligand $\mathrm{Rim_4}$

**II.A.1) Passage de 2 à 3**

### Q29
> [!INDICATION]
> Compléter les octets et vérifier la somme des charges formelles. Examiner ensuite si les trois oxygènes sont réellement distincts.

#### Solution

L’ion carbonate a 24 électrons de valence. On place C au centre, avec deux liaisons simples vers deux $\mathrm{O^-}$ et une liaison double vers un O neutre. L’oxygène neutre porte deux doublets libres, chaque $\mathrm{O^-}$ en porte trois. La charge totale est bien $-2$.

Trois formules limites équivalentes s’obtiennent en permutant le rôle des oxygènes. Dans l’ion réel, les trois liaisons sont équivalentes, d’ordre moyen $4/3$ dans ce modèle. D’après les longueurs de référence :

$$\boxed{123\ \mathrm{pm}<d(\mathrm{C-O})<143\ \mathrm{pm}}.$$

Le carbone possède trois directions de liaison et aucun doublet libre ; la géométrie trigonale plane à trois directions équivalentes impose **$120^\circ$** pour chaque angle O–C–O.

> [!PIEGE]
> La délocalisation justifie un encadrement. Elle ne fournit pas une loi d’interpolation linéaire exacte des longueurs en fonction de l’ordre de liaison.

### Q30
> [!INDICATION]
> Isoler deux OH voisins et un seul bromochlorométhane. Qui apporte le carbone du pont ? Quels sont successivement les deux groupes partants ?

#### Solution

Pour chaque pont, les deux oxygènes viennent du cavitand et le $\mathrm{CH_2}$ vient de $\mathrm{BrCH_2Cl}$. Notons Ar et Ar′ les deux portions du même squelette. On peut décrire les quatre réactions ainsi :

1. **Acide-base :** $\mathrm{ArOH+CO_3^{2-}\rightleftharpoons ArO^-+HCO_3^-}$. Pour le phénol modèle, la constante est de l’ordre de $10^{10{,}3-9{,}9}$, suffisante pour disposer de phénolate, qui sera consommé.
2. **Première Williamson :** $\mathrm{ArO^-+BrCH_2Cl\longrightarrow ArOCH_2Cl+Br^-}$. L’attaque a lieu par $\mathrm{S_N2}$ sur le méthylène ; bromure est meilleur groupe partant que chlorure.
3. **Acide-base sur le voisin :** $\mathrm{Ar'OH+CO_3^{2-}\rightleftharpoons Ar'O^-+HCO_3^-}$.
4. **Fermeture :** le doublet de $\mathrm{Ar'O^-}$ attaque le $\mathrm{CH_2Cl}$ déjà fixé, la liaison C–Cl se rompt, et l’on obtient $\mathrm{Ar'O-CH_2-OAr}$ et $\mathrm{Cl^-}$. Cette $\mathrm{S_N2}$ est intramoléculaire.

Chaque substitution utilise un oxygène déprotoné ; la seconde bénéficie du rapprochement géométrique des deux fonctions. Les déprotonations étant réversibles, la troisième ligne n’implique pas que le second OH ne puisse jamais être déprotoné avant la première substitution. L’opération installe au total quatre ponts.

**II.A.2) Passage de 3 à 4**

### Q31
> [!INDICATION]
> Comparer la polarité du carbone dans un halogénure et dans un organolithien. Examiner aussi ce que deviennent les protons acides et l’halogénure de butyle formé.

#### Solution

La transformation signalée par l’énoncé est un échange de l’halogène avec Li. Écrite sur une des positions aryles bromées à fonctionnaliser, elle donne $\mathrm{ArBr}+n\mathrm{BuLi}\longrightarrow\mathrm{ArLi}+n\mathrm{BuBr}$. L’échange est à répéter sur les sites du cavitand. La polarisation $\mathrm{C^{\delta-}-Li^{\delta+}}$ permet maintenant **au squelette aryle d’attaquer un électrophile** et d’introduire le carbone d’un futur bras alcool. Les liaisons éthers construites auparavant n’ont pas l’acidité des OH phénoliques : un OH encore libre consommerait d’abord l’organolithien par réaction acido-basique.

Deux comparaisons de réactivité importent pour une telle stratégie. D’abord, l’échange doit précéder le piégeage : le butyllithium est lui-même nucléophile et pourrait consommer l’électrophile si on les mettait d’emblée ensemble. Ensuite, le $n$-bromobutane coproduit est un halogénure primaire ; une substitution par un organolithien peut donner un **produit de couplage parasite**. Une autre compétition dépend de l’électrophile : par exemple, avec un chloroformiate, l’attaque suivie du départ de chlorure forme un ester $\mathrm{ArCO_2R}$ ; cet ester, moins électrophile que le chloroformiate, reste néanmoins attaquable par un organolithien en excès.

L’identité du piège et la formule de 4 se trouvaient sur la figure B. Le principe d’inversion de polarité et les compétitions ci-dessus sont explicables ; l’exemple du chloroformiate n’est pas une identification de ce qui est dessiné sur la figure absente.

**II.A.3) Passage de 4 à 5**

### Q32
> [!INDICATION]
> Raisonner à rebours depuis $\mathrm{ArCH_2OH}$. Le réactif à choisir n’est pas le même selon que le carbone de cet alcool est déjà présent ou doit encore être introduit.

#### Solution

Il faut former quatre alcools primaires, sans supprimer les ponts éthers. Voici les conditions correspondant aux différents précurseurs pertinents ; c’est la structure de 4 qui permettrait de sélectionner la ligne.

| Fonction de départ par bras | Opération menant à $\mathrm{ArCH_2OH}$ |
|---|---|
| $\mathrm{ArCHO}$ | Réduire par $\mathrm{NaBH_4}$ en solvant alcoolique, puis effectuer le traitement aqueux. |
| $\mathrm{ArCO_2R}$ ou $\mathrm{ArCO_2H}$ | Réduire par $\mathrm{LiAlH_4}$ en quantité adaptée, dans l’éther ou le THF **sec** ; après la réduction, hydrolyser de façon contrôlée pour libérer l’alcool. |
| $\mathrm{ArLi}$, si 4 désigne le composé métallé | Faire l’addition sur le méthanal en milieu éthéré anhydre ; protoner ensuite $\mathrm{ArCH_2O^-}$ au traitement aqueux. |

Dans chaque cas on adapte la quantité de réactif aux **quatre** fonctions. Une réduction ne peut pas, à elle seule, allonger le squelette d’un carbone ; inversement un aldéhyde porte déjà le carbone voulu. L’extrait nomme le tétra(alcool) 5, mais ne donne pas la fonction de 4.

> [!PIEGE]
> Avec un organolithien ou $\mathrm{LiAlH_4}$, le traitement aqueux est une étape finale distincte. L’eau présente dès le départ consommerait le réactif.

**II.A.4) Passage de 5 au ligand $\mathrm{Rim_4}$**

### Q33
> [!INDICATION]
> Identifier la réaction entre l’alcoolate et le chlorure primaire. Relier ensuite les propriétés du solvant aux deux partenaires ioniques.

#### Solution

Le DMF, $\mathrm{HCON(CH_3)_2}$, est un solvant polaire capable de solvater les cations, notamment $\mathrm{Na^+}$, par son oxygène. Il est aprotique : aucun O–H ou N–H n’y solvate fortement l’alcoolate par don de liaison hydrogène. La nucléophilie de l’alcoolate reste donc favorable à une attaque sur $\mathrm{-CH_2Cl}$.

Dans la première étape, $\mathrm{NaH}$ transforme les quatre alcools en alcoolates avec dégagement de dihydrogène. Dans la seconde, leur $\mathrm{S_N2}$ sur le dérivé chloré forme les liaisons éthers vers les imidazoles. Employer du DMF **anhydre** est cohérent avec les deux étapes : l’eau consommerait l’hydrure et détruirait une partie des anions préparés.

### Q34
> [!INDICATION]
> Identifier dans quelle phase doit se trouver le produit à chaud, puis à froid, et ce qui doit arriver aux impuretés.

#### Solution

L’objectif est une **augmentation de pureté**, même au prix d’une légère perte de matière. Le mélange éthanol/eau est choisi pour que le produit soit nettement plus soluble à chaud qu’à froid. On emploie peu de solvant chaud afin de dissoudre la prise d’essai sans garder trop de produit en solution à la fin. Les impuretés insolubles à chaud peuvent être filtrées à chaud.

Lors du refroidissement, le produit cristallise tandis que les impuretés suffisamment solubles restent dans les eaux mères. On filtre les cristaux, les rince avec un peu de solvant froid pour déplacer les eaux mères adhérentes, puis on sèche. Évaporer à sec l’ensemble du mélange ne réaliserait pas cette séparation.

### Q35
> [!INDICATION]
> Partir d’une mole de squelette 1 et suivre la fraction de cette mole qui franchit chaque étape.

#### Solution

À la fin de $1\to2$, il reste $\eta_{12}$ mole de squelettes par mole engagée ; à la fin de $2\to3$, il en reste $\eta_{12}\eta_{23}$. La même composition des rendements donne

$$\boxed{\eta_{1\to L}=\eta_{12}\eta_{23}\eta_{34}\eta_{45}\eta_{5L}}.$$

Le protocole ne chiffre ici que $\eta_{5L}=0{,}64$. Les 420 mg sont une prise de **5** et non de **1**. Le rapport entre 389 mg de ligand et 420 mg de 5 n’est donc ni un rapport molaire ni le rendement de synthèse totale. Faute des rendements portés sur la figure B, on sait seulement que le rendement total ne dépasse pas 64 %. On ne prend pas la puissance quatrième de 0,64 : la valeur annoncée porte déjà sur la molécule entière.

### Q36
> [!INDICATION]
> Croiser la zone de déplacement chimique, l’intégration totale des trois signaux et le nombre de répétitions du motif du cavitand.

#### Solution

Les trois signaux voisins de 7 ppm sont dans la zone des $\mathrm{C_{ar}-H}$. Ensemble ils comptent $4+4+4=12$ H. Chacune des quatre parois aromatiques du résorcinarène porte encore un seul H : cela fournit une famille de 4 H. Chaque bras 1-méthylimidazole substitué en position 2 conserve un H en position 4 et un H en position 5, soit deux autres familles de 4 H. Sur la figure A, il faut donc **marquer le CH aryle de chaque paroi et les deux CH de chaque imidazole**. Il n’est pas demandé de décider quelle famille résonne à 7,03 ppm plutôt qu’à 6,93 ou 6,89 ppm.

### Q37
> [!INDICATION]
> Pour le doublet, regarder la nature du couplage indiquée en exposant : le partenaire est-il sur le même carbone ou sur le carbone voisin ?

#### Solution

Le singulet de 12 H à 3,62 ppm correspond aux quatre $\mathrm{N-CH_3}$ équivalents. Les trois H d’un même méthyle sont équivalents et ne se dédoublent pas mutuellement. Il n’y a pas de proton vicinal donnant un couplage résolu à travers l’azote : on observe un singulet.

Le doublet de 4 H à 5,57 ppm correspond à **un H de chacun des quatre ponts $\mathrm{O-CH_2-O}$**. Un pont a un proton dirigé d’un côté de la cavité et un autre dans un environnement différent. Ils ne sont donc pas équivalents et chacun couple avec l’autre par deux liaisons H–C–H. Le partenaire attendu doit aussi être un doublet de 4 H avec la même constante : c’est précisément celui à 4,16 ppm. La valeur commune $|{}^2J|=7{,}2\ \mathrm{Hz}$ et les intégrations vérifient l’attribution.

### II.B — Synthèses de complexes $[\mathrm{Rim_4ZnS}](\mathrm{ClO_4})_2$

**II.B.1) Synthèse du complexe à ligand éthanol**

### Q38
> [!INDICATION]
> Écrire un bilan avec le réactif pesé, y compris son eau de cristallisation, et le sel neutre qui précipite.

#### Solution

Notons $L$ le ligand $\mathrm{Rim_4}$. Il est neutre, tout comme l’éthanol. La charge $+2$ du complexe est donc celle de $\mathrm{Zn^{2+}}$, et il faut deux perchlorates pour obtenir le sel :

$$L+\mathrm{Zn(ClO_4)_2\cdot6H_2O}+\mathrm{EtOH}\longrightarrow[L\mathrm{Zn(EtOH)}](\mathrm{ClO_4})_2\mathrm{(s)}+6\,\mathrm{H_2O}.$$

Un éthanol est consommé comme ligand même s’il est aussi le solvant. Les six eaux apportées par l’hydrate ne figurent pas dans la formule du précipité et sont rendues au milieu.

### Q39
> [!INDICATION]
> Suivre la molécule d’éthanol portée par le solide lorsque l’on change de solvant pour enregistrer le spectre.

#### Solution

Le solide contient un ligand EtOH par zinc. Lors de la dissolution dans $\mathrm{CD_3CN}$, une molécule de ce solvant, présent en grand excès, occupe sa place. L’éthanol ainsi déplacé n’est ni consommé ni éliminé : il reste **libre en solution**. Ses protons éthyliques sont bien visibles en RMN du proton. La mention « EtOH free » est donc attendue même pour un solide de départ pur et correctement séché.

### Q40
> [!INDICATION]
> Distinguer la preuve d’un échange de ligand de la preuve d’une inclusion. Quel effet les parois aromatiques auraient-elles sur un proton situé dans la cavité ?

#### Solution

Une position endo place le groupe de l’invité dans la cavité aromatique ; en position exo il est tourné vers le milieu extérieur. Un proton situé dans la zone de blindage des parois peut avoir un déplacement chimique bien plus faible que celui du même groupe libre. Un signal de méthyle d’acétonitrile lié nettement déplacé vers les champs forts serait ainsi un argument pour **$G_{\rm endo}$**. Il faut une attribution de signal : un pic quelconque aux champs forts ne suffit pas.

Il existe une difficulté supplémentaire : le solvant indiqué est $\mathrm{CD_3CN}$. La molécule entièrement deutérée ne donne pas de signal méthyle en RMN $^1$H. L’argument peut porter sur de l’acétonitrile résiduellement protoné, ou l’on peut comparer les déplacements et les équivalences des **protons du cavitand** aux deux géométries proposées. Les seuls pics identifiés dans le texte sont ceux d’EtOH libre, qui prouvent son déplacement et non le côté où se place son remplaçant. Sans les figures 13–14 lisibles, l’attribution effective n’est pas vérifiable.

**II.B.2) Étude de la formation du complexe par titrage calorimétrique isotherme**

**a) Principe du titrage calorimétrique isotherme**

### Q41
> [!INDICATION]
> Contrôler les dimensions : l’ordonnée d’un pic est une puissance ; le point cherché est une énergie. Que mesure l’injection dans la cellule ne contenant que de l’eau ?

#### Solution

Pour l’injection $i$, repérer la ligne de base et intégrer la différence de puissance entre le début de la réponse et le retour à cette base. L’intégrale de watts sur des secondes donne des joules. Faire cette opération d’une part sur la trace en présence d’éther-couronne, d’autre part sur le blanc à l’eau. La seconde aire représente la contribution de dilution de la solution concentrée en sel.

**On retranche les deux aires algébriques correspondant à la même injection**, avec une convention de signe commune pour la puissance de compensation. On reporte le module de la chaleur corrigée, puisque le graphe de droite utilise les valeurs absolues. Le décalage vertical du blanc annoncé dans la légende n’a pas de signification énergétique.

### Q42
> [!INDICATION]
> Vérifier l’indice du ligand dans le complexe et la charge totale des réactifs.

#### Solution

L’éther-couronne $L$ est neutre. Un ion baryum(II) s’associe avec un ligand, sans réaction d’oxydoréduction :

$$\boxed{\mathrm{Ba^{2+}_{(aq)}}+L_{\rm(aq)}\rightleftharpoons\mathrm{BaL^{2+}_{(aq)}}}.$$

Les ions chlorure apportés avec la solution titrante sont spectateurs dans ce bilan.

### Q43
> [!INDICATION]
> L’injection $i$ ne forme pas tout le complexe présent après l’injection : une partie était déjà présente.

#### Solution

À pression constante, après soustraction des effets de dilution, le transfert thermique algébrique du système réactionnel est l’enthalpie de transformation. En assimilant l’enthalpie molaire de réaction à la valeur standard à cette température, $Q_i=\Delta_{\rm r}H^\circ\Delta\xi_i$. Le coefficient stœchiométrique du complexe est $+1$ ; comme les réactifs introduits ne contiennent pas de complexe,

$$\Delta\xi_i=n_{\mathrm{BaL^{2+}},i}-n_{\mathrm{BaL^{2+}},i-1}.$$

Ainsi

$$\boxed{Q_i^{\rm calc}=\Delta_{\rm r}H^\circ\big(n_{\mathrm{BaL^{2+}},i}-n_{\mathrm{BaL^{2+}},i-1}\big)}.$$

Pour une complexation exothermique formant du complexe, cette quantité est négative. Le graphe en module présente une valeur positive : il faut appliquer la même convention aux chaleurs calculées et mesurées.

### Q44
> [!INDICATION]
> Écrire les quantités totales de ligand et de métal après $i$ injections. Enlever la quantité complexée pour obtenir les deux quantités libres.

> [!INDICATION]
> Insérer ces quantités dans l’action des masses avant de développer. Si $K^\circ$ est sans dimension, conserver la concentration standard.

#### Solution

Introduisons les notations $a=n_{L,0}$, $b_i=i\,n_{\mathrm{Ba^{2+}},\mathrm{inj}}$ et $x=n_{\mathrm{BaL^{2+}},i}$. C’est **le baryum** qui est injecté à chaque fois ; la quantité totale de ligand reste $a$. Après remise à l’équilibre, il y a $x$ moles de complexe, $a-x$ moles de ligand libre et $b_i-x$ moles de baryum libre.

En assimilant chaque activité à $[j]/c^\circ$ et en divisant chaque quantité par **le volume présent $V_i$**, on a

$$K^\circ=\frac{c^\circ V_i x}{(a-x)(b_i-x)}.$$

Le produit $(a-x)(b_i-x)$ contient le terme positif $x^2$. En regroupant :

$$x^2-\left(a+b_i+\frac{c^\circ V_i}{K^\circ}\right)x+ab_i=0.$$

Donc **$A=-(a+b_i+c^\circ V_i/K^\circ)$ et $B=ab_i$**. Les termes $A$ et $B$ ont respectivement les dimensions d’une quantité et d’une quantité au carré. Des deux racines, seule la plus petite respecte $0\le x\le\min(a,b_i)$. Ces racines physiques successives, combinées à Q43, permettent de comparer un couple de paramètres $(K^\circ,\Delta_{\rm r}H^\circ)$ à toute la série de chaleurs.

### Q45
> [!INDICATION]
> Transformer l’axe « nombre d’injections » en « moles de baryum apportées par mole de ligand initial ».

#### Solution

La quantité dans la cellule avant titrage vaut $0{,}020\times10{,}0\times10^{-3}=2{,}0\times10^{-4}\ \mathrm{mol}$, soit $200\ \mathrm{\mu mol}$. Une injection contient $1{,}0\times65{,}6\times10^{-6}\ \mathrm{mol}$ de baryum. Le nombre d’équivalents de baryum à l’injection $i$ est donc $i\times65{,}6/200$.

À la troisième injection, le rapport vaut 0,984 ; à la quatrième, il vaut 1,31. La proportion exactement 1:1 se situerait à **3,05 injections**. On doit donc chercher une transition autour de trois injections, l’injection chevauchant l’équivalence n’ayant déjà plus la même chaleur de complexation qu’une injection en fort excès de ligand. Une inflexion dans cette zone est compatible avec $\mathrm{BaL^{2+}}$. Les quantités sont fournies, mais l’abscisse de l’inflexion de la figure 17 n’est pas reproduite : ce dernier contrôle ne peut pas être fait visuellement ici.

**b) Application au complexe de l’acétonitrile**

### Q46
> [!INDICATION]
> Refaire la conversion en équivalents avec les nouvelles concentrations et les nouveaux volumes. Ne pas compter les quatre imidazoles comme quatre molécules de cavitand.

#### Solution

Les $1{,}0\ \mathrm{mL}$ de solution titrée contiennent $50\ \mathrm{\mu mol}$ de molécules $\mathrm{Rim_4}$. Un volume de $8\ \mathrm{\mu L}$ de solution à $0{,}5\ \mathrm{mol\,L^{-1}}$ apporte $4\ \mathrm{\mu mol}$ de zinc. Chaque injection représente donc $4/50=0{,}08$ équivalent. Le rapport un zinc pour un ligand correspond à **$1/0{,}08=12{,}5$ injections**, soit une transition vers les injections 12–13.

C’est la comparaison de ce nombre avec l’inflexion mesurée, et non le fait d’avoir réalisé trente injections, qui validerait la stœchiométrie. La figure 18 n’étant pas lisible, la conclusion expérimentale reste conditionnelle. Même avec la figure, cette vérification porte sur Zn:cavitand ; l’acétonitrile est le solvant et non le réactif titré.

### Q47
> [!INDICATION]
> Calculer d’abord l’énergie libre standard à partir de la constante. Mettre enthalpie et énergie libre dans les mêmes unités avant de diviser par $T$.

#### Solution

À 298 K, avec le logarithme népérien :

$$\Delta_{\rm r}G^\circ=-RT\ln(7\times10^5)\simeq-33{,}3\ \mathrm{kJ\,mol^{-1}}.$$

La relation $\Delta_{\rm r}G^\circ=\Delta_{\rm r}H^\circ-T\Delta_{\rm r}S^\circ$ donne alors

$$\boxed{\Delta_{\rm r}S^\circ=\frac{(-69+33{,}3)\times10^3}{298}\simeq-120\ \mathrm{J\,mol^{-1}\,K^{-1}}}.$$

L’assemblage du métal et du cavitand restreint leurs mouvements relatifs et peut aussi restreindre les conformations des bras. Une entropie standard négative est donc plausible. Son effet, défavorable, représente environ $+36\ \mathrm{kJ\,mol^{-1}}$ dans $\Delta_{\rm r}G^\circ$ ; il est plus que compensé par l’enthalpie négative de complexation. Ce bilan porte sur toute la transformation en solution, solvatation comprise.

### II.C — Activité catalytique du complexe $[\mathrm{Rim_4ZnS}]^{2+}$

**II.C.1) Propriétés acidobasiques du complexe**

### Q48
> [!INDICATION]
> Identifier lequel des deux doublets azotés intervient déjà dans le sextet aromatique et lequel peut recevoir un proton sans détruire ce sextet.

#### Solution

L’imidazole contient un azote de type pyrrole, déjà porteur d’un H, et un azote de type pyridine, engagé dans une double liaison sur une formule de Kekulé. Le doublet du premier participe au système aromatique. Celui du second est dans le plan du cycle et disponible pour former N–H.

Le cation a donc pour séquence cyclique **NH–CH=N⁺(H)–CH=CH**, le dernier CH étant relié au premier N. Les deux azotes ont chacun un H. On peut déplacer les électrons $\pi$ pour écrire la charge positive sur l’autre N sans déplacer de noyau : cette délocalisation stabilise l’imidazolium et conserve l’aromaticité.

### Q49
> [!INDICATION]
> Écrire la réaction dans le sens où l’amide donne H. Le $\mathrm pK_a$ qui apparaît avec un signe positif dans l’exposant appartient à l’acide produit.

#### Solution

Pour une réaction $\mathrm{AH+B\rightleftharpoons A^-+BH^+}$, diviser la constante d’acidité de AH par celle de $\mathrm{BH^+}$ donne la constante de transfert. Dans ce problème, $\mathrm{AH=CH_3CONH_2}$ et B est l’imidazole :

$$K^\circ=\frac{K_a(\mathrm{CH_3CONH_2})}{K_a(\mathrm{ImH^+})}.$$

$$\boxed{K^\circ=10^{-25{,}5+6{,}4}\simeq7{,}9\times10^{-20}}.$$

La réaction est très défavorisée : l’imidazole libre ne déprotone pratiquement pas l’éthanamide en DMSO. Il n’y a pas contradiction avec la réaction quasi quantitative mentionnée ensuite. Elle concerne un **complexe métallique**, avec des stabilisations par coordination, et dans **un autre solvant**. On ne peut pas lui appliquer le quotient calculé pour deux solutés libres dans le DMSO.

**II.C.2) Étude cinétique de l’hydratation de l’acétonitrile**

### Q50
> [!INDICATION]
> Faire la liste des cinq atomes donneurs autour de Zn après chaque substitution. Un bras qui se décroche reste attaché au squelette organique.

#### Solution

Notons $L^{(j)}$ **un seul cavitand** dont $j$ imidazoles donnent leur doublet au métal. Partant de A, remplacer uniquement l’eau par le nitrile lié par N. On obtient

$$B=[L^{(4)}\mathrm{Zn(N{\equiv}C-CH_3)}]^{2+}.$$

Puis, sans enlever le nitrile, remplacer l’un des quatre donneurs imidazole par une molécule d’eau :

$$C=[L^{(3)}\mathrm{Zn(OH_2)(N{\equiv}C-CH_3)}]^{2+}.$$

À porter sur le schéma : dans B, quatre traits Zn–N(imidazole) et un trait Zn–N(nitrile) ; dans C, trois de ces premiers traits, un trait Zn–N(nitrile) et un trait Zn–O(eau). Le quatrième imidazole reste pendant près du métal et son azote n’est pas protoné à ce stade. Tous les ligands indiqués sont neutres ; les deux charges $+2$ sont cohérentes.

### Q51
> [!INDICATION]
> Dans C, repérer un acide rendu plus fort par coordination et une base qui vient de retrouver son doublet.

> [!INDICATION]
> Suivre l’oxygène de l’eau jusqu’à la nouvelle liaison C–O. Pour vérifier la proposition, compter donneurs, protons et charges après l’addition.

#### Solution

L’eau liée à Zn(II) est polarisée par cet acide de Lewis. Le bras imidazole décroché présente un doublet basique suffisamment proche pour capter un de ses protons. Une flèche part de N vers H, une autre de la liaison O–H vers O : on produit un **hydroxo lié au zinc** et un **imidazolium pendant**.

Parallèlement, la liaison du zinc au N du nitrile augmente l’électrophilie de son carbone. Un doublet de l’oxygène hydroxo attaque ce carbone ; une des liaisons $\pi$ du nitrile se déplace sur N. L’adduit direct comporte donc le fragment $\mathrm{CH_3C(OH)=N^-}$. Dans une représentation de D respectant la pentacoordination, O et N de ce fragment restent tous deux liés au zinc ; ils s’ajoutent aux trois imidazoles encore coordonnés.

Pour passer à l’écriture amidate $\mathrm{CH_3C(=O)NH^-}$, il faut transférer le H de O vers N et réorganiser la liaison double : **ce changement est prototropique**, ce n’est pas une simple flèche de mésomérie. Dans ces écritures, le fragment issu du nitrile et de l’hydroxo porte une charge négative, le bras $\mathrm{ImH^+}$ porte une charge positive et le métal reste Zn(II). Le mécanisme réunit ainsi trois rôles : activation de l’électrophile, activation du nucléophile et rapprochement des deux réactifs.

### Q52
> [!INDICATION]
> La molécule échangée à l’étape suivante est l’éthanamide. Vérifier que sa formule contient bien les deux hydrogènes qu’apportait l’eau et que le quatrième bras peut se relier au métal.

#### Solution

Le fragment amidate doit recevoir un proton pour donner l’éthanamide neutre. Le bras imidazolium constitué à Q51 dispose précisément de ce proton. Une fois le transfert et la réorganisation achevés, le bras redevient un imidazole donneur et un des deux contacts du fragment avec le zinc est perdu. On retrouve **quatre N imidazole coordonnés et un éthanamide monodentate**.

En représentant l’amide neutre par son mode usuel de coordination via O, le trait à dessiner aboutit à l’oxygène carbonylé :

$$\boxed{E=[L^{(4)}\mathrm{Zn(O{=}C(CH_3)NH_2)}]^{2+}}.$$

L’oxygène carbonylé provient de l’eau et l’azote amidique du nitrile. Remplacer le cinquième ligand par $\mathrm{H_2O}$ restitue A ; le remplacer par $\mathrm{CH_3CN}$ restitue B. Cette fermeture du cycle vérifie qu’aucun proton ni bras imidazole n’a disparu dans le bilan.

### Q53
> [!INDICATION]
> Distinguer le premier passage sur un site vide de produit des tours suivants sur un site déjà chargé. Les deux ordonnées de la figure 19 comptent-elles la même chose ?

#### Solution

Au départ, le zinc porte principalement des ligands du milieu et les sites ne sont pas encore bloqués par l’éthanamide. Le passage par B et C permet une première hydratation, suivie de la formation de E. Le réservoir d’**amide coordonné** se remplit donc rapidement. Une fois E formé, un site ne peut pas porter en plus un deuxième produit : le plafond stœchiométrique de ce réservoir est la concentration en zinc, soit environ $3\ \mathrm{mmol\,L^{-1}}$. Cette limite dépend peu de la proportion d’eau tant que les réactifs restent disponibles.

Pour hydrater une autre molécule, il faut échanger l’amide déjà fixé contre l’eau ou le nitrile. La forte affinité pour le produit, indiquée également par sa réaction avec le complexe, favorise l’accumulation de E. Un échange peu favorable ou lent rend compte de la seconde phase. L’amide **total**, somme de l’amide libre et de l’amide coordonné, peut alors continuer à croître par renouvellement des sites, alors même que la quantité coordonnée varie peu.

> [!METHODE]
> Un premier remplissage rapide suivi d’une production lente suggère de comparer la quantité du produit fixé au nombre de sites. Cette observation est compatible avec une libération limitante ; sans mesures supplémentaires, elle ne détermine pas toutes les constantes élémentaires.

## Bilan

Trois démarches se transposent à d’autres sujets :

- **Étalonner le signal avant d’en tirer une vitesse.** En polarimétrie, les rotations des anomères purs situent le plateau. En spectrophotométrie, $A_{\rm fin}$ permet d’éliminer $\varepsilon\ell$. En calorimétrie, l’intégration et le blanc transforment une puissance en chaleur de réaction.
- **Distinguer somme, rapport et compétition.** La relaxation donne $k_1+k_{-1}$ et l’équilibre donne leur rapport. Pour la substitution, l’efficacité d’une voie de sortie dépend de sa compétition avec le retour de l’intermédiaire, pas seulement de la présence d’un catalyseur.
- **Compter avant de conclure.** Les H et les charges contrôlent un mécanisme ; les équivalents injectés contrôlent une stœchiométrie ; le nombre d’atomes donneurs contrôle un cycle de coordination. Aucun de ces bilans ne remplace une lecture de courbe manquante, mais chacun précise ce que cette courbe doit permettre de tester.
