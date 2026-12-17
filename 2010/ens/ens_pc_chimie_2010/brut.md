# ENS PC — Chimie 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve commune aux ENS de Paris, Lyon et Cachan dure cinq heures, sans calculatrice. Elle comporte 80 questions réparties en deux parties indépendantes. La première construit des modèles de chaîne de polymère et exploite des mesures de pression osmotique du PMMA. La seconde suit la synthèse de la sténine en reliant les mécanismes organiques au contrôle de la configuration des produits.

## Partie I — Modélisation physico-chimique des polymères

## 1 — Description d'une chaîne de polymère en solution

### Q1.1

#### Solution

Une **pelote statistique** est une chaîne souple repliée en une succession irrégulière de segments. L'agitation thermique lui fait explorer un ensemble de conformations. En voici une, projetée dans le plan.

```text
     ╭──╮    ╭────╮
A ───╯  ╰────╯    ╰╮
      ╭──────╮     │
      ╰── B  ╰─────╯
```

### Q1.2

#### Solution

Dans un **bon solvant**, les contacts motif–solvant sont favorisés par rapport aux contacts entre motifs. La pelote est **gonflée** par rapport à la chaîne idéale. Le toluène à température ambiante est un bon solvant du polystyrène.

### Q1.3

#### Solution

Dans un **mauvais solvant**, les contacts entre motifs sont favorisés relativement aux contacts motif–solvant. La chaîne se contracte en un **globule**. C'est le cas du polystyrène dans le cyclohexane à une température inférieure à sa température $\theta$.

### Q1.4

#### Solution

Pour une même longueur de contour, la projection schématique montre une pelote étendue en bon solvant et un globule dense en mauvais solvant.

```text
Bon solvant                     Mauvais solvant
╭──╮          ╭─────╮              ╭╮╭╮╭╮
╯  ╰─╮   ╭────╯     ╰──            │╰╯╰╯│
     ╰───╯                         ╰╮╭╮╭╯
                                    ╰╯╰╯
```

## 2 — Géométrie d'une chaîne isolée en solution

## 2.1 — Modèle de Staudinger

### Q2.1.1

#### Solution

On aligne $N$ sphères tangentes de diamètre $a$.

```text
             axe de la chaîne
    ○○○○○○○○○○○○○○○○○○○○ →
```

Ce modèle représente la **chaîne complètement étirée**, par exemple sous une traction assez forte pour aligner les segments. Il donne l'ordre de grandeur de l'extension maximale.

### Q2.1.2

#### Solution

Dans le zigzag plan étiré, chaque liaison fait un angle de $30^\circ$ avec l'axe passant par les milieux des liaisons. Le pas axial par liaison vaut

$$a=l_1\cos 30^\circ$$

$$a\simeq 1\,\mathrm{\mathring{A}}$$

Les $10\,001$ carbones sont reliés par $10\,000$ liaisons.

$$L=10\,000\,a$$

$$\boxed{L\simeq 1\,\mu\mathrm m}$$

## 2.2 — Modèle de Kuhn

### Q2.2.1

#### Solution

Le vecteur $\vec a_i$ est isotrope, donc sa moyenne est nulle par symétrie entre deux directions opposées. Par linéarité, on obtient

$$\boxed{\langle\vec R\rangle=\vec 0}$$

### Q2.2.2

#### Solution

$$\langle R^2\rangle=\sum_i\langle|\vec a_i|^2\rangle+2\sum_{i<j}\langle\vec a_i\cdot\vec a_j\rangle$$

Les termes croisés s'annulent car les vecteurs sont indépendants et de moyenne nulle. Les $N$ termes diagonaux valent $a^2$.

$$\boxed{\langle R^2\rangle=Na^2}$$

### Q2.2.3

#### Solution

$$R_K=\sqrt N\,a$$

Avec $N=10\,000$ et le pas de Q2.1.2, il vient

$$\boxed{R_K\simeq 10\,\mathrm{nm}}$$

La racine de l'extension quadratique moyenne vaut un centième de la longueur axiale du bâton. Les contributions des segments se compensent en grande partie.

### Q2.2.4

#### Solution

L'analogue du gaz parfait est la chaîne de segments libres, à ceci près que les segments restent liés entre eux. Le modèle omet le volume exclu et les interactions à distance entre motifs. L'orientation de chaque segment est indépendante de celle des autres. Une chaîne réelle présente des contraintes locales de liaison et des interactions dont l'effet dépend notamment du solvant. Dans le modèle, deux motifs peuvent occuper le même emplacement.

### Q2.2.5

#### Solution

La chaîne est **idéale** parce que ses statistiques sont celles de segments indépendants dépourvus d'interactions effectives. En conditions $\theta$, les attractions et les répulsions effectives se compensent au premier ordre pour les contacts entre deux motifs. La taille varie alors comme $\sqrt N$ dans l'approximation idéale.

## 3 — Statistique d'une chaîne isolée en solution

## 3.1 — Modèle de marche aléatoire (ou chaîne fantôme) à une dimension

### Q3.1.1

#### Solution

Le total $N$ est la somme des effectifs et le déplacement algébrique $u$ est leur différence $N^+-N^-$.

$$\boxed{N^+=\frac{N+u}{2}}$$

$$\boxed{N^-=\frac{N-u}{2}}$$

### Q3.1.2

#### Solution

On choisit les $N^+$ positions des pas vers la droite parmi les $N$ positions. Chaque suite de pas a la probabilité $2^{-N}$. Pour $|u|\leq N$ et $u$ de la parité de $N$,

$$\boxed{P(N,u)=2^{-N}\binom{N}{(N+u)/2}}$$

La probabilité est nulle pour les autres valeurs de $u$.

### Q3.1.3

#### Solution

Les termes linéaires en $N$ et $N^\pm$ se compensent dans la formule de Stirling. Pour $N^+$ et $N^-$ grands,

$$\ln P(N,u)\simeq -\tfrac12\ln(2\pi)+\left(N+\tfrac12\right)\ln N-\left(N^++\tfrac12\right)\ln N^+-\left(N^-+\tfrac12\right)\ln N^- -N\ln 2$$

Avec $\varepsilon=u/N$, cette expression devient

$$\ln P(N,u)\simeq \tfrac12\ln\!\left(\frac{2}{\pi N}\right)-\frac N2\left[(1+\varepsilon)\ln(1+\varepsilon)+(1-\varepsilon)\ln(1-\varepsilon)\right]-\tfrac12\ln(1-\varepsilon^2)$$

### Q3.1.4

#### Solution

Dans le crochet de Q3.1.3, les contributions impaires s'annulent et le premier terme est $\varepsilon^2$. La correction issue de $\ln(1-\varepsilon^2)$ est d'ordre $\varepsilon^2$, à comparer au terme principal d'ordre $N\varepsilon^2$. Dans la région centrale, où $u$ est d'ordre $\sqrt N$, il vient sur les positions permises

$$\boxed{Q(N,x)\simeq \sqrt{\frac{2}{\pi N}}\exp\!\left(-\frac{x^2}{2Na^2}\right)}$$

Le paramètre de la gaussienne est $\lambda=1/(a\sqrt{2N})$.

## 3.2 — Extrapolation de la marche aléatoire à trois dimensions

### Q3.2.1

#### Solution

Dans le modèle proposé, $N/3$ pas sont alloués à l'axe $x$. En appliquant littéralement la prescription continue de l'énoncé, on obtient

$$df_{x,\text{énoncé}}^{[3D]}(N,x)=Q(N/3,x)\frac{dx}{a}$$

Or les abscisses accessibles pour un nombre de pas fixé sont espacées de $2a$. La densité normalisée issue de la probabilité discrète s'écrit donc

$$\boxed{df_x^{[3D]}(N,x)\simeq Q(N/3,x)\frac{dx}{2a}}$$

### Q3.2.2

#### Solution

L'exposant gaussien pour $N/3$ pas conduit à

$$\boxed{R_0=a\sqrt{\frac{2N}{3}}}$$

En tenant compte de la normalisation,

$$\boxed{df_x^{[3D]}(N,x)\simeq \frac{1}{\sqrt\pi\,R_0}\exp\!\left(-\frac{x^2}{R_0^2}\right)dx}$$

L'application directe du facteur $dx/a$ donnerait le préfacteur $2/\sqrt\pi$ devant la forme demandée et une masse totale de $2$.

### Q3.2.3

#### Solution

Dans l'approximation du sujet, après avoir fixé $N/3$ pas par axe, les déplacements algébriques selon les trois axes sont indépendants. On multiplie leurs densités normalisées.

$$\boxed{\Psi_{R_0}(x,y,z)=\frac{1}{\pi^{3/2}R_0^3}\exp\!\left(-\frac{x^2+y^2+z^2}{R_0^2}\right)}$$

La densité volumique est **isotrope** puisque sa dépendance spatiale passe par le carré de la distance à l'origine.

### Q3.2.4

#### Solution

On multiplie la densité volumique par le volume de la coquille sphérique comprise entre $r$ et $r+dr$.

$$\boxed{df_r(N,r)=\frac{4r^2}{\sqrt\pi\,R_0^3}\exp\!\left(-\frac{r^2}{R_0^2}\right)dr}$$

### Q3.2.5

#### Solution

En utilisant l'intégrale en $r^4$ fournie avec $\lambda=1/R_0$, on obtient

$$R^2=\frac{4}{\sqrt\pi\,R_0^3}\int_0^\infty r^4\exp\!\left(-\frac{r^2}{R_0^2}\right)dr$$

$$R^2=\frac{3R_0^2}{2}$$

$$\boxed{R^2=Na^2}$$

La position de la particule après $N$ pas représente le vecteur qui relie les extrémités du polymère fantôme. La racine de $R^2$ est donc le **rayon de Kuhn** $R_K$.

## 4 — Thermodynamique d'une chaîne de polymère en solution

## 4.1 — Entropie de la chaîne fantôme tridimensionnelle

### Q4.1.1

#### Solution

L'énoncé assimile $\Lambda_N$ à $2^N$. En substituant la densité normalisée de Q3.2.3 dans la formule de Boltzmann, on trouve

$$S(R)=S_0+\beta R^2$$

$$\boxed{S_0=k\left(N\ln 2-\tfrac32\ln\pi\right)}$$

$$\boxed{\beta=-\frac{3k}{2R_K^2}}$$

Dans le domaine $N\gg1$ de la gaussienne, $S_0$ est positif et croît approximativement comme $kN\ln 2$. L'écriture $S_0\simeq k(N-2{,}5)\ln 2$ rappelle que l'expression approchée ne peut pas servir au comptage pour quelques pas.

### Q4.1.2

#### Solution

Puisque $\beta<0$, **l'entropie décroît lorsque l'extension augmente**. Contraindre la chaîne à un vecteur d'extension de grande norme réduit le nombre de conformations compatibles.

### Q4.1.3

#### Solution

À température fixée, $dU=0$ pour cette déformation. L'identité donnée impose $F=-T\,dS/dR$ pour la force externe conjuguée à $R$.

$$\boxed{F=\frac{3kT}{R_K^2}\,R}$$

La force exercée par la chaîne est une force de rappel. L'analogie avec un ressort et l'origine entropique de la raideur expliquent l'expression **élastomère entropique**.

## 4.2 — Modèle de champ moyen

### Q4.2.1

#### Solution

Le rapport $U/(kT)$ est sans dimension. **$\nu$ a la dimension d'un volume** et représente un volume d'interaction effective entre deux motifs, analogue au covolume ou, par son rôle, au deuxième coefficient du viriel exprimé par particule.

À champ moyen, la densité des motifs est de l'ordre de $N/R^3$. Dans un volume $\nu$, chaque motif rencontre en moyenne un nombre de voisins d'ordre $\nu N/R^3$. La somme sur les $N$ motifs donne le facteur $N^2$. Le facteur de comptage des paires est absorbé dans la convention sur $\nu$.

### Q4.2.2

#### Solution

Sur un réseau cubique à occupation simple, on exclut pour un deuxième motif la cellule d'un motif déjà présent. Le volume élémentaire vaut $a^3$, d'où l'estimation

$$\boxed{\nu\sim a^3}$$

### Q4.2.3

#### Solution

À température imposée, on minimise l'énergie libre. La partie qui dépend de $R$ s'écrit

$$\frac{\mathcal F(R)-\mathcal F_0}{kT}=\frac{\nu N^2}{R^3}+\frac{3R^2}{2Na^2}$$

L'annulation de la dérivée donne

$$\frac{3\nu N^2}{R_F^4}=\frac{3R_F}{Na^2}$$

Pour $\nu>0$, les deux termes de l'énergie libre sont strictement convexes sur $R>0$. Le point stationnaire est le minimum.

$$\boxed{R_F=(\nu a^2)^{1/5}N^{3/5}}$$

Avec $\nu\sim a^3$, on a $R_F\sim aN^{3/5}$.

### Q4.2.4

#### Solution

L'exposant de Flory est $3/5=0{,}60$. Une modification du seul coefficient constant $\nu$ change le préfacteur. Pour corriger l'exposant, il faut dépasser l'approximation de **densité uniforme et de contacts indépendants**. On peut imposer l'auto-évitement dans une marche sur réseau, tenir compte des corrélations spatiales entre motifs et mesurer la loi d'échelle sur plusieurs longueurs de chaîne. La valeur $0{,}58$ donnée dans l'énoncé est l'exposant approché associé à cette description plus fine en dimension trois.

## 5 — Polymère en solution et qualité de solvatation

## 5.1 — Osmométrie différentielle

### Q5.1.1

#### Solution

On sépare le solvant pur et la solution de polymère par une **membrane semi-perméable**, qui laisse passer le solvant seul. Les compartiments sont à la même température. On augmente la pression du côté solution jusqu'à l'annulation du flux de solvant. La différence de pression ainsi mesurée est $\Pi$. On peut aussi mesurer la différence de hauteur à l'équilibre hydrostatique et en déduire la différence de pression au niveau de la membrane.

### Q5.1.2

#### Solution

À l'équilibre, le potentiel chimique du solvant est égal de part et d'autre. On note $p$ la pression côté solvant pur, $x_s=1-x_p$ la fraction molaire du solvant et $V_{m,s}^\ast$ son volume molaire, supposé constant sur l'intervalle de pression.

$$\mu_s^\ast(T,p)=\mu_s^\ast(T,p+\Pi)+RT\ln x_s$$

$$V_{m,s}^\ast\Pi=-RT\ln(1-x_p)$$

À faible $x_p$, $-\ln(1-x_p)\simeq x_p$ et $x_p/V_{m,s}^\ast\simeq n_p/V=c$.

$$\boxed{\Pi\simeq cRT}$$

### Q5.1.3

#### Solution

La pente de la courbe du sujet augmente avec $c$. **La loi de Van't Hoff ne décrit que la tangente à l'origine.** La fraction molaire de chaînes peut être très faible alors que leurs motifs occupent une part appréciable du volume. Les interactions effectives se manifestent par des corrections, dont le premier terme est quadratique en concentration.

## 5.2 — Solvatation du PMMA

### Q5.2.1

#### Solution

Le motif répété provient de l'ouverture de la liaison double du méthacrylate de méthyle. Le segment à trois motifs tête-à-queue, avec extrémités de chaîne génériques, est

$$\boxed{\mathrm{R{-}CH_2{-}C(CH_3)(CO_2Me){-}CH_2{-}C(CH_3)(CO_2Me){-}CH_2{-}C(CH_3)(CO_2Me){-}R'}}$$

Le groupe $\mathrm{CO_2Me}$ représente l'ester $\mathrm{C(=O)OCH_3}$. Les extrémités dépendent du mode d'amorçage et de terminaison.

### Q5.2.2

#### Solution

On peut réaliser une **polymérisation radicalaire** avec un amorceur tel que l'AIBN. Les radicaux s'additionnent à la double liaison du monomère, propagent la chaîne par additions successives, puis disparaissent par combinaison ou dismutation. Cette méthode tolère les fonctions ester et se met en œuvre avec un amorçage simple. L'oxygène inhibe la réaction et les terminaisons ou transferts rendent plus difficiles le contrôle de la masse molaire et de la tacticité.

Les chaînes amorcées et terminées à des instants différents subissent des nombres d'additions différents. En notant $\operatorname{Var}_n(M)$ la variance des masses molaires pondérée en nombre,

$$\boxed{I_P=1+\frac{\operatorname{Var}_n(M)}{\bar M_n^2}}$$

Toute distribution de longueurs de variance non nulle donne $I_P>1$.

### Q5.2.3

#### Solution

À dilution infinie, chaque chaîne contribue également à la pression osmotique. Si $c$ est la concentration massique, le rapport de la concentration molaire totale des chaînes à $c$ vaut

$$\frac{\sum_i n_i}{\sum_i n_i M_i}=\frac{1}{\bar M_n}$$

La masse obtenue est **$\bar M_n$**. Une mesure de **diffusion statique de la lumière** à dilution infinie donne accès à $\bar M_w$.

### Q5.2.4

#### Solution

$A_2$ est le **deuxième coefficient du viriel osmotique**. Il mesure le premier écart à l'idéalité dû aux interactions effectives entre deux chaînes dans ce solvant, à température fixée. Une valeur positive traduit une répulsion effective et caractérise un bon solvant dans ce modèle.

## 5.3 — Exploitation des résultats expérimentaux

### Q5.3.1

#### Solution

On prolonge les tendances linéaires du graphe jusqu'à $c=0$. L'ordonnée à l'origine est l'inverse de la masse molaire moyenne en nombre. Les deux séries donnent une ordonnée voisine de $8$ sur l'échelle graduée en $10^{-6}\,\mathrm{mol\,g^{-1}}$.

$$\frac{1}{\bar M_n}\simeq 8\times10^{-6}\,\mathrm{mol\,g^{-1}}$$

$$\boxed{\bar M_n\simeq 1{,}3\times10^{5}\,\mathrm{g\,mol^{-1}}}$$

### Q5.3.2

#### Solution

Les deux coefficients sont positifs. Celui de l'acétone est le plus élevé. **L'acétone est le meilleur solvant du PMMA** dans les conditions de l'étude, au sens du deuxième coefficient du viriel.

### Q5.3.3

#### Solution

Le PMMA porte des groupes ester polaires. L'acétone possède un dipôle permanent et peut établir des interactions dipôle–dipôle avec ces groupes. Le benzène, apolaire mais polarisable, interagit notamment par dispersion. **L'ordre observé est cohérent avec la meilleure affinité attendue de l'acétone** pour les fonctions polaires du PMMA.

## 5.4 — Effet de solvant

### Q5.4.1

#### Solution

Si $A_2<0$, les attractions effectives entre chaînes dominent. Le **mauvais solvant** favorise la contraction des chaînes, puis éventuellement la séparation de phases. L'eau est un exemple de non-solvant du PMMA. Pour mesurer un $A_2$ négatif en osmométrie, il faut toutefois conserver une solution diluée homogène. On peut rechercher des conditions juste du côté mauvais d'un point $\theta$, par variation de température ou de composition du solvant.

### Q5.4.2

#### Solution

La condition $A_2=0$ définit les **conditions $\theta$**. La contribution du second viriel s'annule et, dans cette approximation, la chaîne retrouve ses statistiques idéales.

## Partie II — Synthèse totale de la sténine

## 6 — Constitution des cycles A et B

### Q6.1

#### Solution

Le composé **3** est le (2E)-penta-2,4-diénoate de (3E)-hexa-3,5-dién-1-yle. Sa chaîne, lue depuis l'extrémité provenant du chlorure d'acyle, est **CH₂=CH–CH=CH–C(=O)–O–CH₂–CH₂–CH=CH–CH=CH₂**. Les deux doubles liaisons internes sont de géométrie $E$.

L'hydrure arrache le proton de l'alcool et forme l'alcoolate de sodium. Le gaz libéré est le **dihydrogène**. Le doublet de l'alcoolate attaque le carbone du carbonyle de **2** et la liaison $\pi$ se reporte sur l'oxygène. L'intermédiaire tétraédrique se referme avec départ de $\mathrm{Cl^-}$. Le précipité blanc est le **chlorure de sodium**.

### Q6.2

#### Solution

Repérons **3** par le chemin **C2=C1–C12=J–K(=O)–O–P–Q–C8=C9–C10=C11**, où $K$ désigne le carbone du carbonyle. La **cycloaddition intramoléculaire de Diels–Alder** engage le diène C8=C9–C10=C11 et la double liaison J=C12 conjuguée au carbonyle.

Dans **4**, les nouvelles liaisons sont C8–J et C11–C12. La double liaison du cycle à six chaînons est C9=C10. La double liaison C1=C2 subsiste. Le second cycle suit le chemin **J–K–O–P–Q–C8–J**. Pour **4′**, l'autre orientation du même couple diène–diénophile crée les liaisons **C8–C12 et C11–J**, avec la même double liaison résiduelle C9=C10.

La proximité des deux partenaires au sein d'une même molécule favorise la cycloaddition intramoléculaire. Elle explique l'absence de dimère détecté de formule $\mathrm{C_{22}H_{28}O_4}$, qui demanderait une cycloaddition entre deux molécules de **3**.

### Q6.3

#### Solution

Dans le modèle monomère de $\mathrm{Et_2AlCl}$, l'aluminium forme trois liaisons simples, deux avec des éthyles et une avec le chlore. Le chlore porte trois doublets libres, et l'aluminium, entouré de six électrons, a une orbitale vacante. Le doublet de l'oxygène carbonylé de **3** se coordonne à Al. L'adduit porte la liaison dative $\mathrm{O\to Al}$, avec les charges formelles $\mathrm{O^+}$ et $\mathrm{Al^-}$ si elle est représentée par un trait.

**Le chlorure de diéthylaluminium est un acide de Lewis.** La coordination renforce le caractère électrophile du diénophile conjugué au carbonyle et facilite la cycloaddition.

### Q6.4

#### Solution

**5** conserve le cycle à six carbones de **4**, ainsi que C9=C10 et C1=C2. L'ouverture de la lactone remplace J–K(=O)–O–P par le groupe hydrazide **J–C(=O)–NH–NH₂** et libère la chaîne **C8–Q–P–OH**.

Le carbonyle de la lactone est protoné. Un doublet de l'hydrazine attaque $K$ et fournit un intermédiaire tétraédrique. Des transferts de proton rendent l'oxygène endocyclique apte à partir. Le carbonyle se reforme avec rupture de la liaison $K$–O. La déprotonation donne l'hydrazide et régénère le catalyseur acide.

### Q6.5

#### Solution

On conserve la projection de la figure 3. Le cycle A suit C12–C11–C10–C9–C8–J–C12, avec C12–J vertical à droite. $J$ est le sommet non numéroté portant le carbamate. En regardant la figure, H en C12 est en arrière, H en $J$ est en avant et la chaîne –CH₂–CH₂–OAc en C8 est en arrière. $\mathrm{Ac}$ désigne l'acétyle.

| Centre | Priorités CIP décroissantes | Configuration |
| --- | --- | --- |
| C8 | $J$ (voisin de N), C9 (alcène), premier $\mathrm{CH_2}$ de la chaîne, H | **$R$** |
| C12 | $J$ (voisin de N), C1 (vinyle), C11, H | **$S$** |
| $J$ | N, C8, C12, H | **$S$** |

En $J$, C8 et C12 sont à égalité au premier rang de comparaison des branches carbonées. En prolongeant les branches insaturées, le vrai C10 de la branche C8–C9 est relié à C11, alors que le vrai C2 du vinyle est terminal. C8 est donc prioritaire sur C12. Dans le plan de la figure, les trois premières priorités tournent dans le sens antihoraire en C8 et C12, et dans le sens horaire en $J$. On inverse le sens lorsque H pointe vers l'observateur, en C8 et en $J$.

Dans les structures suivantes, les liaisons en coin de ces trois centres gardent la même orientation physique dans cette projection.

### Q6.6

#### Solution

Le borane est présent sous forme d'un **adduit de Lewis** $\mathrm{THF\to BH_3}$, coordonné par l'oxygène du THF. La double liaison terminale C1=C2 de **6** subit une **hydroboration**. La liaison $\pi$ donne vers l'orbitale vacante du bore tandis que la liaison $\mathrm{B{-}H}$ donne vers C1, dans une étape concertée à quatre centres. B se fixe sur C2 et H sur C1, en addition *syn*.

La première addition donne **7**, dont la chaîne portée par C12 est **–CH₂(C1)–CH₂(C2)–BH₂**. La double liaison C9=C10, le carbamate et la chaîne acétate restent présents. Des additions supplémentaires sur le bore peuvent donner des organoboranes plus substitués. Elles conservent la liaison C2–B dans chaque chaîne concernée.

### Q6.7

#### Solution

En milieu basique, l'hydroperoxyde $\mathrm{HOO^-}$ attaque le bore. Une chaîne alkyle migre du bore vers l'oxygène avec rétention au carbone migrant, puis l'hydrolyse libère l'alcool. Dans **8**, la chaîne attachée à C12 est **–CH₂(C1)–CH₂OH(C2)**. Le reste du squelette est inchangé.

Une hydratation acido-catalysée de la double liaison terminale peut donner le régioisomère de Markovnikov **8′**, portant **–CH(OH)(C1)–CH₃(C2)**. La protonation sur C2 favorise le carbocation secondaire en C1, que l'eau attaque avant déprotonation. Comme ce trajet crée un centre stéréogène en C1, les deux faces peuvent donner des diastéréoisomères.

### Q6.8

#### Solution

L'oxygène de l'alcool terminal de **8** attaque le soufre électrophile du chlorure de mésyle et le chlorure est expulsé. La triéthylamine capte le proton de l'oxygène et donne le chlorure de triéthylammonium. Il s'agit d'une **substitution nucléophile au soufre**, que l'on peut représenter par addition–élimination.

Dans **9**, la chaîne en C12 est **–CH₂(C1)–CH₂(C2)–O–S(=O)₂–CH₃**. La chaîne acétate en C8 et le carbamate lié à $J$ sont conservés.

### Q6.9

#### Solution

Sous l'action de la soude, l'azote du carbamate attaque C2 par substitution nucléophile intramoléculaire avec départ du mésylate. Le cycle B formé est **C12–C1–C2–N–J–C12**. N porte encore le groupe –C(=O)–OCH₃. La saponification de l'acétate démasque en parallèle la chaîne alcool.

- **10** garde C9=C10 et porte **C8–CH₂–CH₂OH**.
- **11** garde les mêmes cycles et porte **C8–CH₂–C(=O)OH**, issu de l'oxydation de l'alcool primaire par le réactif de Jones.

Le proton carboxylique de **11** rend compte du signal vers $12\ \mathrm{ppm}$.

## 7 — Étape clé : la réaction d’iodolactonisation

### Q7.1

#### Solution

Dans **12**, on repère la chaîne par HO₂C–CαH₂–CβH(CH₃)–CγH=CδH₂. Le doublet $\pi$ attaque l'iode électrophile du diiode polarisé et la liaison $\mathrm{I{-}I}$ se rompt vers l'autre iode. Le premier iode se fixe simultanément sur les deux carbones de l'alcène pour fermer le triangle **Cγ–I⁺–Cδ–Cγ**. L'autre iode part sous forme $\mathrm{I^-}$. La configuration $R$ en Cβ est conservée.

### Q7.2

#### Solution

L'oxygène carboxylique attaque Cγ à l'opposé du pont iodonium avec rupture de la liaison Cγ–I. Après transfert de proton, on obtient la **γ-lactone 13**, de cycle O–C(=O)–Cα–Cβ–Cγ–O, avec –CH₂I fixé sur Cγ et –CH₃ sur Cβ. Ces deux substituants sont **cis** dans **13**. L'ouverture de l'iodonium issu de l'autre face donne le diastéréoisomère **13′ trans**, avec inversion au seul nouveau centre Cγ. Ce centre est $S$ dans **13** et $R$ dans **13′** pour le membre de la paire d’énantiomères dessiné.

L'attaque intermoléculaire de $\mathrm{I^-}$ peut donner le composé non cyclique **HO₂C–CH₂–CH(CH₃)–CH(I)–CH₂I**. L'eau peut aussi ouvrir l'iodonium et fournir une iodhydrine, par exemple HO₂C–CH₂–CH(CH₃)–CH(OH)–CH₂I. La proximité du nucléophile carboxylique et la formation d'un cycle à cinq chaînons favorisent les lactones.

### Q7.3

#### Solution

On applique la même cyclisation à l'alcène C9=C10 de **11**. L'oxygène carboxylique se lie à C9, ce qui donne dans **14** la **γ-lactone** de cycle C8–CH₂–C(=O)–O–C9–C8. Le raccord entre ce cycle et A est cis. Dans la projection de la figure 3, **O en C9 est en arrière et I en C10 est en avant**. La fixation de l'oxygène et celle de l'iode se font *anti*. Les autres centres et le cycle B sont conservés.

### Q7.4

#### Solution

Le DBU déclenche une **élimination E2**. Dans la conformation où l'iode de C10 est axial, le proton axial voisin en C11 est antipériplanaire à la liaison C10–I. Le doublet de la base arrache ce proton, les électrons de C11–H forment la liaison $\pi$ et $\mathrm{I^-}$ part dans la même étape. H en C9 est sur la même face que I en C10 et ne peut satisfaire cette géométrie. **15 conserve la lactone de 14 et présente la double liaison C10=C11.**

À conditions comparables, l'élimination est favorisée par un meilleur groupe partant. Pour les halogénures usuels, l'iodure part plus facilement que le bromure, lui-même meilleur groupe partant que le chlorure. Le fluorure est un mauvais groupe partant en conditions ordinaires.

### Q7.5

#### Solution

La réduction de la lactone ouvre celle-ci et donne le **diol 16**. Le carbone du carbonyle devient le méthylène de l'alcool primaire dans **C8–CH₂–CH₂OH**. L'oxygène endocyclique fournit le **groupe OH en C9**, toujours orienté vers l'arrière. Le carbamate, le cycle B et C10=C11 sont conservés.

La bande large et intense à $3300\ \mathrm{cm^{-1}}$ est celle de l'élongation des **liaisons O–H**, élargie par les liaisons hydrogène.

### Q7.6

#### Solution

Le THF, éther aprotique donneur, solvate les espèces ioniques. L'absence d'eau évite la protonolyse de l'hydrure avec dégagement de dihydrogène.

Un premier hydrure attaque le carbonyle de la lactone. L'intermédiaire tétraédrique se referme en rompant la liaison entre le carbone acyle et l'oxygène lié à C9. L'aldéhyde ainsi formé est réduit par un second hydrure. L'hydrolyse des espèces aluminées et la protonation des deux alcoolates donnent **16**.

Le traitement à pH 4 suffit à libérer les alcools. En milieu très acide, une cyclodéshydratation du 1,4-diol peut former l'**éther cyclique 16′**, de cycle C8–CH₂–CH₂–O–C9–C8. Par exemple, l'alcool primaire protoné peut perdre l'eau lors de l'attaque intramoléculaire de l'oxygène en C9. La déprotonation de l'oxonium donne l'éther et régénère l'acide. Une déshydratation du groupe OH allylique peut aussi conduire au diène conjugué C8=C9–C10=C11.

### Q7.7

#### Solution

Le chlorosilane encombré protège préférentiellement l'alcool primaire. **17** porte **C8–CH₂–CH₂–O–Si(CH₃)₂–C(CH₃)₃**, tandis que l'OH en C9 reste libre en arrière. L'oxygène de l'alcool attaque le silicium, le chlorure quitte le silicium et la triéthylamine capte le proton de l'oxygène. Le bilan donne le sel chlorure de triéthylammonium.

Une silylation remplace un H de **16** par $\mathrm{SiC_6H_{15}}$, en accord avec $\mathrm{C_{18}H_{33}NO_4Si}$. Le signal large à $3{,}5\ \mathrm{ppm}$ intégrant pour un proton est celui de l'**OH résiduel**. Il disparaît après échange H/D avec $\mathrm{D_2O}$, car le deutérium ne donne pas de signal en RMN $^1\mathrm H$.

## 8 — Alkylation stéréochimiquement contrôlée : étude et application à la synthèse de la sténine

Dans **18** (schéma 3), les cycles A et B sont conservés. Le cycle C suit le trajet $\mathrm{C^{10}-O-C(=O)-C^{13}-C^{11}-C^{10}}$. On reprend l’orientation du schéma 3.

Les liaisons $\mathrm{C^{10}-O}$ et $\mathrm{C^{11}-C^{13}}$ sont orientées vers l’arrière, le groupe allyle de $\mathrm{C^9}$ vers l’avant et la chaîne $\mathrm{-CH_2CH_2OH}$ de $\mathrm{C^8}$ vers l’arrière.

L’azote du cycle B porte $\mathrm{-C(=O)OMe}$. L’hydrogène de $\mathrm{C^{12}}$ est à l’arrière et celui de l’autre sommet de jonction A/B à l’avant. On donne la stéréochimie pour un membre de la paire d’énantiomères.

### Q8.1

#### Solution

Le LDA est un amidure fort et encombré, suffisamment basique pour former l’énolate et peu nucléophile envers le carbonyle. **19 est le sel dilithié de l’alcoolate de la chaîne latérale et de l’énolate de la lactone en $\mathrm{C^{13}}$.** Dans le cycle C, ses formes mésomères sont les suivantes. Le segment $\mathrm{C^{11}-C^{10}}$ ferme le cycle. L’alcoolate latéral $\mathrm{-CH_2CH_2O^-}$ et les deux contre-ions $\mathrm{Li^+}$ sont communs aux deux écritures.

$$\mathrm{C^{10}-O-C({=}O)-}\overset{-}{\mathrm{C}^{13}}\mathrm{H-C^{11}}\ \leftrightarrow\ \mathrm{C^{10}-O-C(O^-){=}C^{13}H-C^{11}}$$

### Q8.2

#### Solution

Il faut **au moins deux équivalents de LDA** par mole de **18**. Un équivalent est consommé par l’alcool libre et un autre arrache un proton en $\mathrm{C^{13}}$, en alpha du carbonyle de la lactone.

### Q8.3

#### Solution

Le carbone $\mathrm{C^{13}}$ de l’énolate attaque par l’arrière le carbone de $\mathrm{CH_3I}$ et libère $\mathrm{I^-}$ selon une $\mathrm{S_N2}$. Le traitement aqueux reprotone l’alcoolate.

**20 a le squelette de 18 avec le motif $\mathrm{C^{13}H(CH_3)}$ à la place de $\mathrm{C^{13}H_2}$**, les autres centres gardant leur géométrie. Une attaque sur chacune des deux faces de l’énolate donne, pour l’énantiomère de départ dessiné, **deux diastéréoisomères épimères en $\mathrm{C^{13}}$**. Avec **18** racémique, ils correspondent à deux paires d’énantiomères.

### Q8.4

#### Solution

Le système conjugué de l’énolate modèle contient quatre électrons, ceux de la liaison $\pi$ et le doublet porté par l’oxygène dans la forme $\mathrm{O^-{-}CH{=}CH_2}$. La seule liaison étudiée dans l’iodure de méthyle, $\mathrm{C-I}$, fournit deux électrons. Le remplissage de la figure 5 est le suivant, par énergie décroissante.

| Énolate de l’éthanal (phases des lobes supérieurs O, C, C) | Iodure de méthyle |
| --- | --- |
| (3) $(+,-,+)$, vacante | |
| | (5) $\sigma^*_{\mathrm{C-I}}$ vacante |
| (2) $(+,0,-)$, deux électrons appariés | |
| | (4) $\sigma_{\mathrm{C-I}}$, deux électrons appariés |
| (1) $(+,+,+)$, deux électrons appariés | |

### Q8.5

#### Solution

Les couples (HO, BV) sont **(2, 3) pour l’énolate et (4, 5) pour l’iodure de méthyle**, dans le jeu d’orbitales fourni. L’écart énergétique HO–BV le plus faible est celui entre **(2) et (5)**. Le nucléophile en est le donneur, l’orbitale antiliante $\sigma^*_{\mathrm{C-I}}$ l’accepteur.

### Q8.6

#### Solution

Le lobe de (2) porté par le carbone terminal de l’énolate et le lobe externe de (5) porté par le carbone du méthyle se font face, en phase. L’axe $\mathrm{C_{\alpha}\cdots C_{Me}-I}$ est presque rectiligne et perpendiculaire au plan du système $\pi$. Le carbone du méthyle se trouve entre le carbone attaquant et l’iode. Cette géométrie d’**attaque arrière** donne un recouvrement axial et affaiblit la liaison $\mathrm{C-I}$.

```text
          │ plan de l’énolate
          │
  (−) ── Cα ── (+) ··· (+) ── CMe ── I
          │
```

Les signes désignent les phases des lobes opposés de la HO sur Cα et du lobe extérieur de la BV sur CMe.

### Q8.7

#### Solution

On vise de $\mathrm{C^{13}}$, devant, vers $\mathrm{C^{11}}$, derrière. En plaçant $\mathrm{C^{10}}$ à 12 h, la représentation de Newman de **19** se lit ainsi.

| Sommet | 12 h | 4 h | 6 h | 8 h |
| --- | --- | --- | --- | --- |
| $\mathrm{C^{13}}$ devant | Carbone de $\mathrm{C(O^-)}$ | | H | |
| $\mathrm{C^{11}}$ derrière | $\mathrm{C^{10}}$ | $R^{12}$ | | H |

```text
                 C acyle / C10
                        |
                        ⊙
                       /|\
                    H11 | R12
                       H13
```

Les deux liaisons à 12 h sont éclipsées dans l’hypothèse d’un cycle C plan. La direction des lobes de l’orbitale $p$ en $\mathrm{C^{13}}$ est l’horizontale. La liaison $\mathrm{C^{10}-R^9}$ est orientée du côté droit, comme $R^{12}$.

### Q8.8

#### Solution

Le méthyle peut approcher à 3 h, du côté de $R^{12}$ et $R^9$, ou à 9 h, du côté des hydrogènes de $\mathrm{C^{11}}$ et $\mathrm{C^{10}}$. Ces deux approches conservent l’alignement C13···CMe–I. La gauche est la face la moins encombrée. Dans la projection précédente, l’état de transition favorisé ajoute à 9 h l’alignement suivant, où le point de Newman représente $\mathrm{C^{13}}$ devant $\mathrm{C^{11}}$.

```text
             C de l’énolate / C10
                       |
   I ··· CH3 ···       ⊙
                      /|\
                  H11 H13 R12
```

La liaison $\mathrm{C^{13}-CH_3}$ se forme pendant que $\mathrm{CH_3-I}$ se rompt. Pour le squelette dessiné, l’ordre CIP en $\mathrm{C^{13}}$ est carbone du carbonyle lactonique, $\mathrm{C^{11}}$, méthyle puis hydrogène. L’approche à 9 h donne **$(13S)$-20**, avec le méthyle en coin plein dans la projection de la figure 1. L’approche à 3 h donnerait l’épimère $(13R)$.

### Q8.9

#### Solution

**Le modèle rend compte du sens de la diastéréosélectivité** pour l’énantiomère représenté. L’hypothèse de planéité du cycle C est simplificatrice. Un plissement du cycle modifierait l’orientation des groupes encombrants et l’accès aux faces de l’énolate. L’association du dilithium aux oxygènes et la solvatation dans le THF peuvent également influer sur les conformations.

## 9 — Fermeture du dernier cycle et aménagement fonctionnel

On conserve le squelette et les configurations de **20**. Sur la chaîne portée par C8, on note C7 le premier carbone et C6 celui de l'alcool primaire de **20**. Après la réaction avec **22**, C5 désigne le nouveau carbone vinylique et C4 celui du nouvel ester. Et désigne l'éthyle et Ph le phényle.

### Q9.1

#### Solution

L'oxydation de Swern transforme l'alcool primaire de **20** en aldéhyde. **21 porte donc le fragment C8–CH₂–CHO.** Le signal vers 10 ppm, d'intégration 1 H, correspond à l'hydrogène du groupe formyle. Il est lié à un carbone, ce qui explique l'absence d'échange avec $\mathrm{D_2O}$. Le singulet apparent est compatible avec un couplage vicinal trop faible pour être résolu.

### Q9.2

#### Solution

Le chlorochromate de pyridinium (PCC) en solvant organique anhydre permet de convertir l'alcool primaire en aldéhyde. Une oxydation plus poussée, par exemple avec un oxydant chromique en milieu aqueux, peut conduire à **21′**, qui porte le fragment **C8–CH₂–COOH**.

### Q9.3

#### Solution

On désigne par $R$ le reste de **21** lié au groupe formyle.

$$\mathrm{R{-}CHO}+\mathrm{H_2O}\rightleftharpoons\mathrm{R{-}CH(OH)_2}$$

Le diol géminé porte encore un hydrogène sur son carbone fonctionnel. L'oxydation d'un de ses groupes alcool donne **l'acide carboxylique 21′**. À mesure que le diol est consommé, l'équilibre d'hydratation le régénère.

### Q9.4

#### Solution

Le doublet du phosphore de $\mathrm{PPh_3}$ attaque le $\mathrm{CH_2}$ du chloroacétate d'éthyle par substitution nucléophile bimoléculaire. Le départ de $\mathrm{Cl^-}$ donne **22′**, le chlorure de phosphonium.

$$\boxed{\mathrm{[Ph_3P^+{-}CH_2{-}CO_2Et]Cl^-}}$$

Le LDA arrache un proton du $\mathrm{CH_2}$ situé entre le phosphonium et l'ester. Les électrons de C–H restent sur le carbone. On obtient **22**, un **ylure de phosphore** stabilisé par le groupe ester.

$$\boxed{\mathrm{Ph_3P^+{-}CH^-{-}CO_2Et}\leftrightarrow\mathrm{Ph_3P{=}CH{-}CO_2Et}}$$

### Q9.5

#### Solution

La **réaction de Wittig** remplace le groupe aldéhyde par le fragment alcène de chaîne **C8–CH₂–CH=CH–C(=O)OEt**, avec formation d'oxyde de triphénylphosphine. **23** et **23′** diffèrent par la géométrie de C6=C5 et sont des **diastéréoisomères $E/Z$**. L'ylure stabilisé favorise usuellement $E$, ce qui conduit à proposer $E$ pour le majoritaire **23** et $Z$ pour **23′**. L'attribution expérimentale repose sur le couplage vicinal des hydrogènes vinyliques, plus grand pour $E$ (trans) que pour $Z$ (cis). Les intégrations de signaux résolus donnent le rapport 4:1.

### Q9.6

#### Solution

Dans **24**, la chaîne portée par C8 devient **C8–CH₂–CH₂–CH₂–C(=O)OEt**. L'apport net de deux hydrogènes concorde avec $\mathrm{C_{22}H_{33}NO_6}$. Les trois hydrogènes vinyliques restants appartiennent au groupe allyle porté par C9. Le donneur d'hydrure effectue une **addition conjuguée 1,4** sur C6, en position $\beta$ de l'ester. Le déplacement des électrons $\pi$ jusqu'à l'oxygène donne un énolate. La protonation et le retour à la forme carbonylée donnent **24**.

Une addition directe **1,2** sur C4 donnerait, via l'intermédiaire tétraédrique et le départ d'éthanolate, l'aldéhyde insaturé **C8–CH₂–CH=CH–CHO**. Un second transfert d'hydrure sur cet aldéhyde suivi de protonation donnerait **24′**, l'alcool allylique **C8–CH₂–CH=CH–CH₂OH**. Cette voie conserve la géométrie de la liaison C6=C5 du réactif considéré.

### Q9.7

#### Solution

Le CuBr forme avec le Red-Al une espèce hydrurante à cuivre(I). Ce donneur d'hydrure plus mou favorise **l'attaque conjuguée en position $\beta$** de l'ester insaturé.

### Q9.8

#### Solution

**Le remplacement direct par $\mathrm{LiAlH_4}$ compromettrait la chimiosélectivité recherchée.** Le tétrahydruroaluminate de lithium favorise l'attaque directe des carbonyles, avec réduction possible de l'ester en alcool et ouverture réductrice de la lactone. La sélectivité du système Red-Al/CuBr est déterminante ici.

### Q9.9

#### Solution

Selon le schéma 4, le groupe $\mathrm{N{-}C(=O)OCH_3}$ de **24** devient **N–H**. **25** est l'amine secondaire libre. Elle conserve la chaîne C8–CH₂–CH₂–CH₂–C(=O)OEt, le groupe allyle sur C9 et le reste du squelette de **24**.

### Q9.10

#### Solution

**26** est le **lactame à sept chaînons** obtenu en reliant l'azote de **25** au carbone carbonylé C4 de l'ester. Le cycle D suit **N–J–C8–C7–C6–C5–C4–N** et C4 reste carbonylé. L'azote attaque l'ester par son doublet. Des transferts de protons dans l'intermédiaire tétraédrique permettent le départ d'éthanol lors de la reformation de C=O. Il s'agit d'une aminolyse intramoléculaire. Des traces d'acide activent le carbonyle et facilitent le départ du groupe éthoxy sous forme d'éthanol. À acidité élevée, l'amine est protonée en ammonium et perd sa nucléophilie.

## 10 — Fin de la synthèse

### Q10.1

#### Solution

Le tétraoxyde d'osmium forme un ester osmate cyclique par addition **syn** sur l'alcène terminal porté par C9. Après hydrolyse, **26′** porte **C9–CH₂–CH(OH)–CH₂OH**. Le carbone du groupe $\mathrm{CH(OH)}$ devient stéréogène. La face d'addition privilégiée éventuelle est indéterminée avec les données fournies. Les deux épimères envisageables ont le même produit de coupure.

### Q10.2

#### Solution

Le periodate forme un ester cyclique avec les deux hydroxyles, puis la liaison entre les deux carbones hydroxylés se rompt et les deux carbonyles se forment. **27** est **l'aldéhyde de fragment C9–CH₂–CHO**, avec libération de méthanal. L'ensemble A–B–C–D et ses configurations restent ceux de **26**. Le signal annoncé vers 12 ppm est atypique pour cet aldéhyde aliphatique, attendu vers 9 à 10 ppm. La coupure du diol et la transformation de **27** en thioacétal sont cohérentes avec le groupe aldéhyde.

Le periodate réoxyde les espèces d'osmium(VI) en osmium(VIII), ce qui régénère $\mathrm{OsO_4}$. Il est aussi consommé par la coupure du diol. L'osmium est catalytique et le periodate doit être apporté en quantité stœchiométrique suffisante pour les deux fonctions d'oxydant, d'où l'excès employé.

### Q10.3

#### Solution

Une **ozonolyse de 26 suivie d'un traitement réducteur**, par exemple au sulfure de diméthyle, coupe l'alcène terminal et donne l'aldéhyde **27** et le méthanal.

### Q10.4

#### Solution

**28** est le **thioacétal cyclique** de l'aldéhyde de **27**. Son cycle 1,3-dithiolane suit **Cf–S–CH₂–CH₂–S–Cf**. Le carbone Cf, ancien carbone du formyle, porte encore H et le fragment C9–CH₂–.

L'acide protonne l'oxygène de l'aldéhyde. Un soufre du dithiol attaque le carbone carbonylé, puis un transfert de proton donne l'hémithioacétal. La protonation de son OH suivie du départ d'eau donne un intermédiaire électrophile stabilisé par le soufre. Le second groupe SH attaque intramoléculairement ce carbone. Une déprotonation donne **28** et régénère le catalyseur acide.

### Q10.5

#### Solution

Les précurseurs de la cycloaddition initiale sont achiraux et ses deux voies images l'une de l'autre sont équiprobables. **Un seul diastéréoisomère relatif peut donc être présent sous forme de deux énantiomères en quantités égales.** Les transformations ultérieures, en l'absence d'étape énantiosélective ou de dédoublement signalé, conduisent à la **sténine racémique**. Les pouvoirs rotatoires opposés des deux énantiomères se compensent, de sorte que **l'échantillon n'a pas d'activité optique nette**.

### Q10.6

#### Solution

On multiplie les rendements des étapes ou des séquences de la voie de synthèse. En regroupant les facteurs jusqu'à **11**, de **11** à **20**, puis de **20** à la sténine, on obtient

$$\eta_{1\text{ à }11}=0{,}85\times0{,}67\times0{,}87\times0{,}94^3\times0{,}83$$

$$\eta_{11\text{ à }20}=0{,}91\times1\times0{,}99\times0{,}65\times0{,}87$$

$$\eta_{20\text{ à la sténine}}=0{,}91\times0{,}85^2\times0{,}94\times0{,}91\times0{,}75$$

$$\eta_{\mathrm{total}}=\eta_{1\text{ à }11}\,\eta_{11\text{ à }20}\,\eta_{20\text{ à la sténine}}$$

$$\boxed{\eta_{\mathrm{total}}\simeq 7{,}3\,\%}$$

Le rendement global est faible par cumul des pertes sur une longue séquence linéaire. L'iodolactonisation modèle **12 → 13** est extérieure à cette séquence.

## Bilan

La chaîne idéale a une extension quadratique $\langle R^2
angle=Na^2$. Le champ moyen de Flory donne une taille proportionnelle à $N^{3/5}$ en bon solvant. L'osmométrie fournit une masse molaire moyenne en nombre d'environ $1{,}3\times10^5\,\mathrm{g\,mol^{-1}}$ et classe l'acétone devant le benzène comme solvant du PMMA.

La cycloaddition, l'iodolactonisation, l'alkylation de l'énolate et l'aminolyse construisent ou aménagent le squelette de la sténine. La synthèse donne le racémate avec un rendement global d'environ $7{,}3\,\%$.
