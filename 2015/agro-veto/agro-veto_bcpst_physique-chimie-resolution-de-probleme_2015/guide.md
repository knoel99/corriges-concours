# Agro-Véto BCPST — Physique-chimie, résolution de problème 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Écrit de trois heures consacré au dioxyde de carbone. 42 questions repérées. Les 40 réponses intégrales comprennent les lectures spectroscopiques, les calculs et les schémas. D1 est limitée à l’analyse du danger et D3 aux étapes fonctionnelles de la réaction.

## A — Le dioxyde de carbone et les infrarouges

### A1 · Structure et géométrie

> [!INDICATION]
> Compter les domaines électroniques autour de C. En VSEPR, une double liaison occupe une seule direction.

Les 16 électrons de valence se répartissent en deux liaisons doubles et deux doublets non liants sur chacun des deux oxygènes. Le carbone n’a pas de doublet libre. La formule $\mathrm{O=C=O}$ satisfait les trois octets sans charge formelle. L’environnement $\mathrm{AX_2E_0}$ du carbone est linéaire, avec un angle de $180^\circ$.

### A2 · Moments dipolaires

O est plus électronégatif que C, d’où les charges partielles $\mathrm{O^{\delta-}}$ et $\mathrm{C^{\delta+}}$. Avec la convention du moment dipolaire électrique retenue par le jury, chaque vecteur de liaison va de O vers C. Les deux vecteurs ont la même norme, $2{,}30\ \mathrm{D}$, et des sens opposés. Leur somme est nulle.

### A3 · Modes actifs

En élongation symétrique (mode 1), les deux dipôles changent ensemble et s’annulent à chaque instant. Lors des flexions dans les plans $xz$ et $yz$ (modes 2 et 3), les liaisons ne sont plus alignées et le dipôle résultant varie transversalement. Dans l’élongation antisymétrique (mode 4), une liaison se raccourcit pendant que l’autre s’allonge. Leurs dipôles ont alors des normes différentes et la résultante axiale varie. Les modes actifs sont donc **2, 3 et 4**.

### A4 · Nombre de bandes

Les deux flexions se déduisent l’une de l’autre par rotation autour de l’axe moléculaire. Leurs fréquences sont égales et leurs absorptions se superposent. Une bande correspond à cette paire de modes dégénérés, l’autre à l’élongation antisymétrique.

## B — Stockage dans les océans

### B1 · Équilibre avec l’atmosphère

> [!INDICATION]
> Pour chaque constante, écrire des activités sans dimension. Distinguer l’activité du gaz et celle du soluté.

Posons $q=P_{\mathrm{CO_2}}/P^\circ$, avec $P^\circ=1\ \mathrm{bar}$ et $C^\circ=1\ \mathrm{mol\,L^{-1}}$. La solution idéale et le gaz parfait donnent $K_1^\circ=([\mathrm{CO_2(aq)}]/C^\circ)/q$. À 298 K, la figure 2 donne $K_1^\circ=3{,}39\times10^{-2}$, donc

$$
[\mathrm{CO_2(aq)}]=C^\circ K_1^\circ q=1{,}36\times10^{-5}\ \mathrm{mol\,L^{-1}}.
$$

### B2 · Température

La constante diminue lorsque la température monte. Chauffer favorise le dégazage, donc la dissolution est exothermique, $\Delta_r H_1^\circ<0$. À pression égale, les eaux froides des hautes latitudes dissolvent davantage de gaz. Un réchauffement réduit cette capacité.

### B3 · Enthalpie de dissolution

La relation de Van ’t Hoff donne $\mathrm d\ln K_1^\circ/\mathrm d(1/T)=-\Delta_r H_1^\circ/R$. La pente de la régression fournie est $2627\ \mathrm K$. D’où $\Delta_r H_1^\circ=-2627\,R=-21{,}8\ \mathrm{kJ\,mol^{-1}}$. Cette échelle est celle d’interactions intermoléculaires. La dissolution réorganise le réseau de l’eau et établit des interactions entre le soluté polarisable et le solvant polaire, notamment de dispersion et dipôle–dipôle induit. Cette étape conserve les liaisons covalentes du gaz.

### B4 · Pression

À température constante $K_1^\circ$ est fixé. Une augmentation de la **pression partielle** du dioxyde de carbone augmente proportionnellement sa concentration moléculaire dissoute à l’équilibre, selon B1.

### B5 · Constante d’acidité apparente

Les réactions (2) et (3) s’additionnent et leur intermédiaire $\mathrm{H_2CO_3}$ disparaît. On multiplie donc les constantes, $K_4^\circ=K_2^\circ K_3^\circ=(1{,}70\times10^{-3})(2{,}34\times10^{-4})=3{,}98\times10^{-7}$.

### B6 · Diagramme de prédominance

Les frontières entre deux formes voisines correspondent à l’égalité de leurs concentrations, soit $\mathrm{pH}=\mathrm pK_{a}$. On obtient $\mathrm pK_4=6{,}40$ et $\mathrm pK_5=10{,}30$.

| Intervalle de pH | $(-\infty,6{,}40)$ | $(6{,}40,10{,}30)$ | $(10{,}30,+\infty)$ |
|---|---|---|---|
| Forme prédominante | $\mathrm{CO_2(aq)}$ | $\mathrm{HCO_3^-}$ | $\mathrm{CO_3^{2-}}$ |

### B7 · pH des eaux de surface

La dissolution alimente la réaction (4), qui forme des ions oxonium. Toutes choses égales par ailleurs, leur activité augmente et le pH diminue. Une eau initialement basique peut ainsi s’acidifier tout en restant basique.

### B8 · Espèce minoritaire

L’eau pure mise en présence de dioxyde de carbone devient acide, donc $\mathrm{pH}<7$. Le rapport $[\mathrm{CO_3^{2-}}]/[\mathrm{HCO_3^-}]=10^{\mathrm{pH}-10{,}30}$ est inférieur à $5{,}1\times10^{-4}$. Aussi $[\mathrm{CO_3^{2-}}]/[\mathrm{CO_2(aq)}]=10^{2\mathrm{pH}-6{,}40-10{,}30}<2{,}0\times10^{-3}$. Le carbonate est minoritaire devant les deux autres espèces.

### B9 · pH en eau pure à pression imposée

> [!INDICATION]
> Le réservoir gazeux fixe la concentration moléculaire dissoute. Écrire ensuite l’électroneutralité de l’eau et vérifier les termes négligés.

Posons $h=[\mathrm{H_3O^+}]/C^\circ$. L’électroneutralité s’écrit $[\mathrm{H_3O^+}]=[\mathrm{HCO_3^-}]+2[\mathrm{CO_3^{2-}}]+[\mathrm{OH^-}]$. Si les deux derniers termes sont négligeables, $[\mathrm{HCO_3^-}]/C^\circ\simeq h$. La constante (4) et B1 donnent

$$
h^2\simeq K_4^\circ K_1^\circ q,\qquad
\mathrm{pH}\simeq-\tfrac12\log_{10}(K_4^\circ K_1^\circ P_{\mathrm{CO_2}}/P^\circ).
$$

À 400 ppm, $h=2{,}32\times10^{-6}$ et $\mathrm{pH}=5{,}63$. Le rapport $[\mathrm{OH^-}]/[\mathrm{H_3O^+}]=K_e/h^2$ vaut $1{,}9\times10^{-3}$, et $[\mathrm{CO_3^{2-}}]/[\mathrm{HCO_3^-}]=K_5^\circ/h$ vaut $2{,}2\times10^{-5}$. Les approximations sont vérifiées pour cette pression.

### B10 · Carbone inorganique total

Les lois d’équilibre donnent successivement $[\mathrm{HCO_3^-}]=[\mathrm{CO_2(aq)}]K_4^\circ/h$ et $[\mathrm{CO_3^{2-}}]=[\mathrm{HCO_3^-}]K_5^\circ/h$. Leur somme avec le gaz dissous vaut

$$
C_t=C^\circ K_1^\circ q\left(1+\frac{K_4^\circ}{h}+
                       \frac{K_4^\circ K_5^\circ}{h^2}\right).
$$

À pression fixée, loin des frontières, les termes en $1$, $10^{\mathrm{pH}}$ et $10^{2\mathrm{pH}}$ dominent successivement. Le graphe de $\log_{10}(C_t/C^\circ)$ présente donc, à pH croissant, un plateau à $-4{,}87$ pour 400 ppm, puis deux asymptotes de pentes 1 et 2. Les raccordements sont continus près de 6,40 et 10,30.

### B11 · Capacité de stockage

À pression fixée, le domaine le plus basique étudié correspond au stockage total le plus élevé, notamment sous forme de carbonate. L’abaissement du pH des eaux de surface réduit cette capacité.

### B12 · Rétroactions

Une hausse de la pression atmosphérique du gaz augmente directement sa dissolution. Cette absorption soustrait du dioxyde de carbone à l’atmosphère et tend à limiter la perturbation. Deux effets limitent ce puits : l’acidification déplace la répartition des espèces dissoutes et diminue $C_t$ à pression fixée, tandis que le réchauffement associé à l’effet de serre diminue $K_1^\circ$. La baisse d’efficacité du puits favorise à son tour le maintien de carbone dans l’atmosphère.

## C — Électrolyse et pile à combustible

### C1 · Configuration du carbone

Pour $Z=6$, l’état fondamental est $1s^2 2s^2 2p^2$. Le carbone a quatre électrons de valence. L’attribution formelle de ces quatre électrons aux partenaires plus électronégatifs conduit à $+\mathrm{IV}$. En lui attribuant les électrons qui complètent son octet, on atteint $-\mathrm{IV}$.

### C2 · Nombres d’oxydation

Avec H à $+\mathrm I$ et O à $-\mathrm{II}$, la somme des nombres d’oxydation est la charge de l’espèce. Ainsi, par ordre croissant pour le carbone,

$$
\mathrm{CH_4}\ (-\mathrm{IV})<\mathrm{CH_3OH}\ (-\mathrm{II})<
\mathrm{HCHO}\ (0)<\{\mathrm{HCOOH},\mathrm{HCOO^-}\}\ (+\mathrm{II})<
\mathrm{CO_2}\ (+\mathrm{IV}).
$$

### C3 · Domaines du diagramme

A correspond à la forme la plus oxydée, $\mathrm{CO_2(g)}$. Aux potentiels inférieurs, B est la forme acide $\mathrm{HCOOH}$ et C la forme basique $\mathrm{HCOO^-}$. La frontière verticale B/C est acido-basique.

### C4 · Un équilibre défavorable à l’acide méthanoïque

À pH 2, le domaine de l’acide méthanoïque est sous la frontière $\mathrm{H^+/H_2}$. Il peut donc s’oxyder en réduisant les protons. En additionnant $\mathrm{HCOOH\to CO_2+2H^++2e^-}$ et $\mathrm{2H^++2e^-\to H_2}$, on obtient $\mathrm{HCOOH(aq)\to CO_2(g)+H_2(g)}$. Une barrière d’activation élevée rend cette décomposition trop lente à température ambiante. Chauffer augmente sa vitesse.

### C5 · Cellule électrocatalytique

À la cathode, $\mathrm{CO_2+2H^++2e^-\to HCOOH}$. À l’anode, $\mathrm{2H_2O\to O_2+4H^++4e^-}$. En multipliant la première demi-équation par deux puis en additionnant, il vient $\mathrm{2CO_2+2H_2O\to 2HCOOH+O_2}$.

### C6 · Pile à acide méthanoïque

L’oxydation de l’acide à l’anode négative libère les électrons. Ils traversent le circuit extérieur vers la cathode positive, où le dioxygène est réduit. Les protons traversent le séparateur, de l’anode vers la cathode.

![Circulation des électrons et des protons dans la pile en décharge.](figures/pile.svg)

### C7 · Constante de la réaction de pile

Pour une mole d’acide, $\mathrm{HCOOH(aq)+\tfrac12 O_2(g)\to CO_2(g)+H_2O(l)}$. Deux électrons sont échangés. La tension standard est $E^\circ=1{,}23-(-0{,}20)=1{,}43\ \mathrm V$. Avec $\Delta_rG^\circ=-2FE^\circ=-RT\ln K^\circ$,

$$
\log_{10}K^\circ=\frac{2E^\circ}{(RT/F)\ln 10}\simeq47{,}7.
$$

Avec l’arrondi de l’énoncé, $K^\circ\simeq5\times10^{47}$. L’équilibre favorise très fortement les produits. Doubler tous les coefficients stœchiométriques conduit au carré de cette constante.

### C8 · Stockage d’énergie

L’électrolyse convertit une production électrique disponible à un instant donné en énergie chimique stockable et transportable. La pile restitue une partie de cette énergie là et quand elle est demandée. Les pertes dans les deux conversions rendent le rendement aller-retour inférieur à un.

## D — Le polycarbonate de bisphénol A

### D1 · Risque lié à l’hydrolyse

Le phosgène est extrêmement toxique. Le bilan de l’hydrolyse est $\mathrm{COCl_2(g)+H_2O(g)\to CO_2(g)+2HCl(g)}$. Deux moles gazeuses peuvent en fournir trois très rapidement. En volume fermé, cette augmentation de la quantité de gaz expose à une surpression et à une rupture, avec libération de substances toxiques et corrosives. La protection des personnes exige la détection des fuites et des dispositions de confinement et d’intervention propres à une installation spécialisée. Cette réponse porte sur l’analyse du danger.

### D2 · Acidité du bisphénol

L’ion phénolate délocalise sa charge négative de l’oxygène vers les carbones ortho et para du cycle aromatique. La charge de l’éthanolate reste essentiellement localisée sur O. Le phénol est donc plus acide, avec un $\mathrm pK_a$ voisin de 10, contre environ 16 pour l’éthanol. Pour le transfert $\mathrm{ArOH+OH^-\rightleftharpoons ArO^-+H_2O}$, la différence de $\mathrm pK_a$ avec l’eau (voisin de 14 dans la convention aqueuse usuelle) favorise la déprotonation. Les deux groupes phénol du bisphénol peuvent ainsi donner le dianion.

### D3 · Nature de la transformation

Le bisphénolate fournit le site nucléophile. Le carbone du groupement carbonyle est électrophile. La transformation est une addition sur le carbonyle avec formation d’un intermédiaire tétraédrique, puis une élimination rétablissant la double liaison et libérant un ion chlorure. Le premier fragment lié au bisphénolate porte encore un substituant susceptible de partir. Cette réponse caractérise les étapes du mécanisme à l’échelle des fonctions chimiques.

### D4 · Liaison formée et bifonctionnalité

Notons $B$ le squelette du bisphénol entre les deux oxygènes. L’intermédiaire étudié en D3 porte un groupe terminal de type chloroformiate. Dans l’écriture ionique, sa condensation avec un deuxième dianion s’écrit

$$
\mathrm{{}^{-}O{-}B{-}O{-}C(O)Cl + {}^{-}O{-}B{-}O^{-}}
\ \longrightarrow\
\mathrm{{}^{-}O{-}B{-}O{-}C(O){-}O{-}B{-}O^{-}+Cl^-}.
$$

Ici $\mathrm{C(O)}$ désigne le carbone du carbonyle $\mathrm{C{=}O}$. Un carbonate relie les deux unités et il reste deux extrémités réactives. Pour poursuivre une chaîne linéaire par ce principe, chaque molécule de diol doit apporter deux fonctions alcool ou phénol. Un monoalcool termine la chaîne.

### D5 · Attribution du spectre RMN du proton

La symétrie rend les deux groupes méthyle équivalents, de même que les deux cycles aromatiques. **Sur chaque cycle** para-disubstitué, il existe deux paires de protons équivalents. Les valeurs sont lues approximativement sur la figure 6a.

| Protons du bisphénol A | Intégration | Multiplicité attendue | $\delta$ (ppm) |
|---|---:|---|---:|
| Deux méthyles sur le carbone central sans H voisin | 6 H | Singulet | 1,55 |
| Aromatiques en ortho de OH, sur les deux cycles | 4 H | Doublet apparent, couplage ortho | 6,65 |
| Autres protons aromatiques, sur les deux cycles | 4 H | Doublet apparent, couplage ortho | 7,0 |
| Deux OH phénoliques échangeables | 2 H | Singulet, largeur variable | 9,1 |

### D6 · Suivi spectroscopique

En RMN du proton, l’intégrale du signal OH libre à 9,1 ppm diminue relativement à celle des méthyles. Les OH ne se retrouvent qu’aux extrémités éventuelles du polymère. La substitution de l’oxygène phénolique peut aussi déplacer les doublets aromatiques. En IR, la large bande OH vers $3200$–$3670\ \mathrm{cm^{-1}}$ du bisphénol s’atténue et une bande forte de carbonyle de carbonate apparaît vers $1770\ \mathrm{cm^{-1}}$.

## E — Copolymérisation du dioxyde de carbone avec l’oxirane

### E1 · Ligand et pH

> [!INDICATION]
> Sur la figure 7, conserver le pont entre les deux azotes et les substituants aromatiques. Enlever le métal, puis rétablir les deux groupes phénol.

La structure condensée du ligand libre est $\mathrm{Ar{-}CH{=}N{-}CH_2{-}CH_2{-}N{=}CH{-}Ar}$. Chaque $\mathrm{Ar}$ est le groupe 2-hydroxy-3,5-di-tert-butylphényle de la figure 7, numéroté à partir du carbone qui porte $\mathrm{CH{=}N}$. La forme libre est $\mathrm{H_2L}$, un diacide faible. À pH élevé, les deux oxygènes phénolate de $\mathrm{L^{2-}}$ et les deux azotes iminiques assurent la coordination. En milieu acide, la protonation des phénolates diminue l’affinité pour le métal. La formation de $\mathrm{H_2L}$ déplace l’équilibre vers la dissociation du complexe.

### E2 · Chrome et acide de Lewis

Pour le complexe neutre, $x+(-2)+(-1)=0$, donc $x=+\mathrm{III}$. Le chrome neutre a pour configuration $[\mathrm{Ar}]\,3d^5 4s^1$. En retirant d’abord l’électron $4s$, puis deux électrons $3d$, on obtient $\mathrm{Cr^{3+}}$ de configuration $[\mathrm{Ar}]\,3d^3$. Le centre métallique peut accepter un doublet donneur de l’oxygène d’un ligand et coordonner l’époxyde. Il agit en acide de Lewis.

### E3 · Transformation de l’éthylène

L’époxydation est un transfert d’un atome d’oxygène sur la double liaison, les deux liaisons C–O se formant pour donner le cycle à trois sommets. Une méthode chimique est l’époxydation par un peracide, suivant le bilan théorique $\mathrm{C_2H_4+RCO_3H\to C_2H_4O+RCO_2H}$.

### E4 · Action de l’organomagnésien

Le groupe méthyle a un caractère nucléophile dans la liaison C–Mg, et O peut se coordonner au magnésium. Le doublet de la liaison C–Mg se dirige vers un des deux carbones équivalents du cycle, en attaque arrière, et la liaison entre ce carbone et O fournit un doublet à O. Le cycle s’ouvre. Le produit **avant hydrolyse** est l’alcoolate de propyle $\mathrm{CH_3CH_2CH_2O{-}MgBr}$.

### E5 · Insertion de dioxyde de carbone

Posons $Q=\mathrm{CH_2CH_2X}$. Dans $\mathrm{LM{-}OQ}$, l’oxygène à caractère alcoolate attaque le carbone de $\mathrm{CO_2}$. Un doublet $\pi$ de C=O migre vers l’oxygène terminal, qui se lie au métal tandis que la liaison initiale métal–OQ est remplacée. Le carbone de $\mathrm{CO_2}$ s’est ainsi inséré dans la liaison métal–oxygène. Le produit est $\mathrm{LM{-}O{-}C(=O){-}OQ}$.

### E6 · Transfert au composé protique

Dans $\mathrm{LM{-}O{-}CH_2CH_2R}$, l’oxygène alcoolate est basique. Il capte le proton de $\mathrm{R'OH}$. Le doublet de la liaison rompue O–H revient sur l’oxygène de $\mathrm{R'O}$, qui prend la place du premier alcoolate au métal. Le bilan de transfert est

$$
\mathrm{LM{-}O{-}CH_2CH_2R+R'OH\longrightarrow HO{-}CH_2CH_2R+LM{-}OR'} .
$$

### E7 · Longueur de chaîne et activité

Aucune unité déjà incorporée ne disparaît. La chaîne libérée a donc la même longueur qu’avant le transfert, mais sa croissance s’arrête. Le nouvel alcoolate métallique reste actif et peut amorcer une autre chaîne. Des transferts fréquents abaissent ainsi la longueur moyenne atteinte.

## F — Procédé Asahi Kasei

### F1 · Méthanolyse du carbonate cyclique

> [!INDICATION]
> Suivre d’abord l’ouverture du cycle par un premier méthanol, puis la libération de l’éthylène glycol par un deuxième. Le catalyseur de Lewis active le carbonyle à chaque étape.

Le doublet de l’oxygène du carbonyle se coordonne à l’acide de Lewis. Le doublet du méthanol, nucléophile neutre, attaque le carbone ainsi activé, tandis que le doublet $\pi$ de C=O passe sur O. Dans l’intermédiaire tétraédrique, le méthanol lié est initialement un oxonium. Un transfert de proton, éventuellement relayé par le solvant, protonne l’un des oxygènes du cycle. L’oxygène de l’ancien carbonyle reforme C=O pendant que la liaison entre le carbone acyle et l’oxygène protoné du cycle se rompt vers cet oxygène. La chaîne ouverte est $\mathrm{HOCH_2CH_2O{-}C(=O){-}OMe}$.

Le carbonyle de cet intermédiaire coordonne à son tour le catalyseur. Un second méthanol s’additionne selon le même déplacement de doublets. Le transfert de son proton vers l’oxygène du groupe hydroxyéthoxy rend possible la reformation de C=O avec libération de $\mathrm{HOCH_2CH_2OH}$. Après décoordination, on obtient $\mathrm{MeO{-}C(=O){-}OMe}$ et le catalyseur est régénéré. Le bilan consomme deux méthanols par carbonate cyclique.

### F2 · Protection d’une cétone

Avec la propanone et l’éthylène glycol, l’acétalisation donne le 2,2-diméthyl-1,3-dioxolane et de l’eau. Les deux oxygènes du glycol se fixent au même carbone, celui qui portait le carbonyle et les deux méthyles.

1. Un acide protone O du carbonyle de la propanone. Le doublet d’un OH du glycol attaque le carbone, le doublet $\pi$ va sur O. La déprotonation de l’oxonium produit l’hémicétal $\mathrm{(CH_3)_2C(OH)(OCH_2CH_2OH)}$.
2. La protonation du OH issu du carbonyle puis le départ d’eau produisent un ion oxocarbénium stabilisé par l’oxygène adjacent.
3. Le second OH du glycol attaque ce même carbone de manière intramoléculaire. Le cycle à cinq sommets se ferme. La perte d’un proton donne l’acétal neutre et régénère l’acide.

La protection est favorisée en catalyse acide en déplaçant l’équilibre par retrait de l’eau formée ou par excès de diol. Une hydrolyse en milieu aqueux acide avec excès d’eau inverse les étapes et restitue la cétone et le glycol.

### F3 · Diagramme binaire isobare

À 1 atm, le DMC bout à $90\,^\circ\mathrm C$ et le DPC à $306\,^\circ\mathrm C$. Sur un axe de fraction molaire **en DPC**, la courbe de bulle est en bas, la courbe de rosée en haut. En dessous du fuseau le mélange est liquide, au-dessus il est vapeur. Dans le fuseau, une horizontale donne la composition des deux phases en équilibre, $y_\mathrm{DPC}$ du côté vapeur et $x_\mathrm{DPC}$ du côté liquide. L’allure est schématique entre les deux températures imposées.

![Équilibre liquide–vapeur DMC–DPC à une atmosphère.](figures/fuseau.svg)

### F4 · Distillation de la colonne II

À la température d’un palier de coexistence, le diagramme donne $y_\mathrm{DPC}<x_\mathrm{DPC}$. La vapeur est enrichie en DMC, le plus volatil. La condensation de cette vapeur puis la vaporisation partielle du condensat enrichissent encore la vapeur en DMC. La répétition de ces échanges sur les étages dirige ainsi le DMC vers la tête de colonne et concentre le DPC dans le liquide de fond.

### F5 · Empreinte du procédé

Le procédé utilise du dioxyde de carbone comme source d’un carbone du carbonate. Il remplace la voie au phosgène et au solvant chloré, ce qui réduit les dangers associés et les rejets aqueux halogénés et salins. Les intermédiaires méthanol et phénol sont recyclés. L’éthylène glycol obtenu pur est valorisable comme coproduit, et le polycarbonate échappe aux contaminants halogénés. Ces points concernent la prévention des déchets et des risques, la valorisation de la matière et le recyclage. Un bilan environnemental quantitatif devrait aussi comptabiliser l’énergie des colonnes et l’origine des autres réactifs.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_sujet_15_0.pdf) · [Rapport du jury, pages 2 à 7](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_2015_physique_chimie_def_1.pdf)
