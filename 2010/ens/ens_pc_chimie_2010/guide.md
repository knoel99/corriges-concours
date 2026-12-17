# ENS PC — Chimie 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve commune aux ENS de Paris, Lyon et Cachan dure cinq heures, sans calculatrice. Les 80 questions sont réparties entre deux parties indépendantes. L'énoncé demande des réponses concises, avec la numérotation d'origine.

- **Chimie générale (Q1.1 à Q5.4.2)**. On passe de la géométrie d'une chaîne à une loi statistique d'extension, puis à une description thermodynamique et à la mesure de la masse molaire d'un polymère. Les passages délicats sont le préfacteur de la gaussienne et le lien entre la forme d'une courbe d'osmométrie et l'affinité pour le solvant.
- **Chimie organique (Q6.1 à Q10.6)**. La synthèse de la sténine mobilise la Diels–Alder, les substitutions, l'iodolactonisation, l'alkylation d'un énolate et les oxydations d'alcènes. Le suivi des centres stéréogènes et des groupes protecteurs est aussi important que l'identification des réactifs.

Réservez du temps aux projections et aux mécanismes. En cas de blocage sur une sous-partie, reprenez à un résultat fourni par l'énoncé, par exemple le terme de Flory ou le schéma du composé 18. Les démonstrations de Kuhn et de Van't Hoff, puis les questions de spectroscopie organique, offrent de bons points de reprise. Essayez chaque question avant d'ouvrir son indication.

## Partie I — Modélisation physico-chimique des polymères

Trois grandeurs apparaissent successivement. Le bâton a une longueur de contour projetée, le modèle de Kuhn fournit une distance quadratique entre extrémités et l'osmométrie compte des chaînes en solution. Repérez à chaque étape la grandeur mesurée et la convention de concentration.

## 1 — Description d'une chaîne de polymère en solution

### Q1.1

> [!INDICATION]
> Imaginez ce que deviennent les segments d'une longue chaîne souple quand l'agitation thermique leur permet de tourner.

#### Solution

Une **pelote statistique** est une chaîne souple repliée en une succession irrégulière de segments. L'agitation thermique lui fait explorer un ensemble de conformations. En voici une, projetée dans le plan.

```text
     ╭──╮    ╭────╮
A ───╯  ╰────╯    ╰╮
      ╭──────╮     │
      ╰── B  ╰─────╯
```

### Q1.2

> [!INDICATION]
> Comparez le coût de mettre un motif au contact du liquide à celui de le mettre au contact d'autres motifs.

#### Solution

Dans un **bon solvant**, les contacts motif–solvant sont favorisés par rapport aux contacts entre motifs. La pelote est **gonflée** par rapport à la chaîne idéale. Le toluène à température ambiante est un bon solvant du polystyrène.

### Q1.3

> [!INDICATION]
> Cherchez un couple pour lequel la qualité du solvant varie avec la température.

#### Solution

Dans un **mauvais solvant**, les contacts entre motifs sont favorisés relativement aux contacts motif–solvant. La chaîne se contracte en un **globule**. C'est le cas du polystyrène dans le cyclohexane à une température inférieure à sa température $\theta$.

### Q1.4

> [!INDICATION]
> Gardez la même longueur de chaîne sur les deux croquis. Faites varier l'étendue occupée et la densité des replis.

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

> [!INDICATION]
> Disposez les centres des sphères sur l'axe. Dans quelle situation physique les segments auraient-ils tous la même direction ?

#### Solution

On aligne $N$ sphères tangentes de diamètre $a$.

```text
             axe de la chaîne
    ○○○○○○○○○○○○○○○○○○○○ →
```

Ce modèle représente la **chaîne complètement étirée**, par exemple sous une traction assez forte pour aligner les segments. Il donne l'ordre de grandeur de l'extension maximale.

### Q2.1.2

> [!INDICATION]
> Tracez deux liaisons successives en zigzag et la droite des milieux. Comptez les intervalles entre carbones.

#### Solution

Dans le zigzag plan étiré, chaque liaison fait un angle de $30^\circ$ avec l'axe passant par les milieux des liaisons. Le pas axial par liaison vaut

$$a=l_1\cos 30^\circ$$

$$a\simeq 1\,\mathrm{\mathring{A}}$$

Les $10\,001$ carbones sont reliés par $10\,000$ liaisons.

$$L=10\,000\,a$$

$$\boxed{L\simeq 1\,\mu\mathrm m}$$

## 2.2 — Modèle de Kuhn

Pour un vecteur aléatoire isotrope, une inversion de direction ne change pas la loi. Deux vecteurs indépendants vérifient $\langle\vec X\cdot\vec Y
angle=\langle\vec X
angle\cdot\langle\vec Y
angle$. Vous pouvez retrouver ce résultat en projetant sur les axes et en factorisant chaque moyenne de produit.

### Q2.2.1

> [!INDICATION]
> Associez à toute orientation de segment l'orientation opposée, puis prenez la moyenne de la somme des vecteurs.

#### Solution

Le vecteur $\vec a_i$ est isotrope, donc sa moyenne est nulle par symétrie entre deux directions opposées. Par linéarité, on obtient

$$\boxed{\langle\vec R\rangle=\vec 0}$$

### Q2.2.2

> [!INDICATION]
> Développez le carré de la norme en produits scalaires. Quand peut-on factoriser la moyenne d'un produit ?

> [!PIEGE]
> Le carré d'une moyenne et la moyenne du carré répondent à deux calculs différents. Une distribution de vecteurs centrée peut avoir une dispersion importante.

#### Solution

$$\langle R^2\rangle=\sum_i\langle|\vec a_i|^2\rangle+2\sum_{i<j}\langle\vec a_i\cdot\vec a_j\rangle$$

Les termes croisés s'annulent car les vecteurs sont indépendants et de moyenne nulle. Les $N$ termes diagonaux valent $a^2$.

$$\boxed{\langle R^2\rangle=Na^2}$$

### Q2.2.3

> [!INDICATION]
> Prenez la racine du résultat précédent puis comparez cette distance au bâton de Staudinger, en gardant le même pas.

#### Solution

$$R_K=\sqrt N\,a$$

Avec $N=10\,000$ et le pas de Q2.1.2, il vient

$$\boxed{R_K\simeq 10\,\mathrm{nm}}$$

La racine de l'extension quadratique moyenne vaut un centième de la longueur axiale du bâton. Les contributions des segments se compensent en grande partie.

### Q2.2.4

> [!INDICATION]
> Identifiez ce que signifie « parfait » pour les particules d'un gaz. Pensez au cas de deux motifs éloignés le long de la chaîne qui se retrouvent voisins dans l'espace.

#### Solution

L'analogue du gaz parfait est la chaîne de segments libres, à ceci près que les segments restent liés entre eux. Le modèle omet le volume exclu et les interactions à distance entre motifs. L'orientation de chaque segment est indépendante de celle des autres. Une chaîne réelle présente des contraintes locales de liaison et des interactions dont l'effet dépend notamment du solvant. Dans le modèle, deux motifs peuvent occuper le même emplacement.

### Q2.2.5

> [!INDICATION]
> Distinguez les liaisons qui assurent la continuité de la chaîne des interactions qui modifient sa conformation.

#### Solution

La chaîne est **idéale** parce que ses statistiques sont celles de segments indépendants dépourvus d'interactions effectives. En conditions $\theta$, les attractions et les répulsions effectives se compensent au premier ordre pour les contacts entre deux motifs. La taille varie alors comme $\sqrt N$ dans l'approximation idéale.

## 3 — Statistique d'une chaîne isolée en solution

## 3.1 — Modèle de marche aléatoire (ou chaîne fantôme) à une dimension

Une probabilité binomiale se construit en distinguant la probabilité d'une suite particulière et le nombre de suites qui conduisent au même résultat. Dans l'approximation de Stirling, les termes d'ordre $N$ contrôlent surtout la forme de la distribution et les termes logarithmiques en contrôlent le préfacteur.

### Q3.1.1

> [!INDICATION]
> Écrivez séparément ce que l'on compte comme nombre total de pas et comme déplacement algébrique.

#### Solution

Le total $N$ est la somme des effectifs et le déplacement algébrique $u$ est leur différence $N^+-N^-$.

$$\boxed{N^+=\frac{N+u}{2}}$$

$$\boxed{N^-=\frac{N-u}{2}}$$

### Q3.1.2

> [!INDICATION]
> Comptez les suites de pas équiprobables qui terminent au point fixé. Demandez-vous quels déplacements sont accessibles quand le nombre de pas est pair.

#### Solution

On choisit les $N^+$ positions des pas vers la droite parmi les $N$ positions. Chaque suite de pas a la probabilité $2^{-N}$. Pour $|u|\leq N$ et $u$ de la parité de $N$,

$$\boxed{P(N,u)=2^{-N}\binom{N}{(N+u)/2}}$$

La probabilité est nulle pour les autres valeurs de $u$.

### Q3.1.3

> [!INDICATION]
> Prenez le logarithme de l'expression binomiale avant d'appliquer Stirling aux trois factorielles.

> [!INDICATION]
> Mettez en facteur une même échelle de grandeur dans les deux effectifs. Conservez les demi-logarithmes, car ils fixent le préfacteur de la gaussienne.

#### Solution

Les termes linéaires en $N$ et $N^\pm$ se compensent dans la formule de Stirling. Pour $N^+$ et $N^-$ grands,

$$\ln P(N,u)\simeq -\tfrac12\ln(2\pi)+\left(N+\tfrac12\right)\ln N-\left(N^++\tfrac12\right)\ln N^+-\left(N^-+\tfrac12\right)\ln N^- -N\ln 2$$

Avec $\varepsilon=u/N$, cette expression devient

$$\ln P(N,u)\simeq \tfrac12\ln\!\left(\frac{2}{\pi N}\right)-\frac N2\left[(1+\varepsilon)\ln(1+\varepsilon)+(1-\varepsilon)\ln(1-\varepsilon)\right]-\tfrac12\ln(1-\varepsilon^2)$$

### Q3.1.4

> [!INDICATION]
> Développez chaque logarithme à l'ordre deux. La symétrie entre les déplacements opposés renseigne sur les termes qui se simplifient.

> [!METHODE]
> Pour les déplacements de taille typique $\sqrt N$, le terme $N\varepsilon^2$ reste d'ordre un. Le terme suivant de la partie paire est d'ordre $N\varepsilon^4$ et tend vers zéro à cette échelle. Ce bilan explique le domaine où l'approximation gaussienne est précise.

#### Solution

Dans le crochet de Q3.1.3, les contributions impaires s'annulent et le premier terme est $\varepsilon^2$. La correction issue de $\ln(1-\varepsilon^2)$ est d'ordre $\varepsilon^2$, à comparer au terme principal d'ordre $N\varepsilon^2$. Dans la région centrale, où $u$ est d'ordre $\sqrt N$, il vient sur les positions permises

$$\boxed{Q(N,x)\simeq \sqrt{\frac{2}{\pi N}}\exp\!\left(-\frac{x^2}{2Na^2}\right)}$$

Le paramètre de la gaussienne est $\lambda=1/(a\sqrt{2N})$.

## 3.2 — Extrapolation de la marche aléatoire à trois dimensions

Une probabilité discrète est sans dimension. Une densité selon $x$ a pour unité l'inverse d'une longueur et s'intègre à un. Dans le passage à la limite, la somme sur les valeurs accessibles devient une somme de Riemann dont le pas est la distance entre deux valeurs effectivement possibles.

### Q3.2.1

> [!INDICATION]
> Pour la marginale sur un axe, adaptez le nombre de pas à cet axe. Repérez ensuite l'écart entre deux abscisses accessibles à nombre de pas fixé.

#### Solution

Dans le modèle proposé, $N/3$ pas sont alloués à l'axe $x$. En appliquant littéralement la prescription continue de l'énoncé, on obtient

$$df_{x,\mathrm{énoncé}}^{[3D]}(N,x)=Q(N/3,x)\frac{dx}{a}$$

Or les abscisses accessibles pour un nombre de pas fixé sont espacées de $2a$. La densité normalisée issue de la probabilité discrète s'écrit donc

$$\boxed{df_x^{[3D]}(N,x)\simeq Q(N/3,x)\frac{dx}{2a}}$$

### Q3.2.2

> [!INDICATION]
> Identifiez le coefficient de $x^2$ dans l'exposant. Contrôlez le facteur constant en imposant une intégrale égale à un.

> [!PIEGE]
> Une suite de $N/3$ pas fixée en nombre change de position finale par sauts de $2a$ si l'on remplace un pas gauche par un pas droit. Intégrer la masse approchée avec le pas $a$ surcompte les positions d'un facteur deux.

#### Solution

L'exposant gaussien pour $N/3$ pas conduit à

$$\boxed{R_0=a\sqrt{\frac{2N}{3}}}$$

En tenant compte de la normalisation,

$$\boxed{df_x^{[3D]}(N,x)\simeq \frac{1}{\sqrt\pi\,R_0}\exp\!\left(-\frac{x^2}{R_0^2}\right)dx}$$

L'application directe du facteur $dx/a$ donnerait le préfacteur $2/\sqrt\pi$ devant la forme demandée et une masse totale de $2$.

### Q3.2.3

> [!INDICATION]
> Pour appartenir au petit parallélépipède, quelles trois conditions doivent être remplies simultanément ? Regroupez les exposants.

#### Solution

Dans l'approximation du sujet, après avoir fixé $N/3$ pas par axe, les déplacements algébriques selon les trois axes sont indépendants. On multiplie leurs densités normalisées.

$$\boxed{\Psi_{R_0}(x,y,z)=\frac{1}{\pi^{3/2}R_0^3}\exp\!\left(-\frac{x^2+y^2+z^2}{R_0^2}\right)}$$

La densité volumique est **isotrope** puisque sa dépendance spatiale passe par le carré de la distance à l'origine.

### Q3.2.4

> [!INDICATION]
> Tous les points situés à la même distance ont la même densité volumique. Intégrez-la sur une coquille de faible épaisseur.

#### Solution

On multiplie la densité volumique par le volume de la coquille sphérique comprise entre $r$ et $r+dr$.

$$\boxed{df_r(N,r)=\frac{4r^2}{\sqrt\pi\,R_0^3}\exp\!\left(-\frac{r^2}{R_0^2}\right)dr}$$

### Q3.2.5

> [!INDICATION]
> Repérez la puissance totale de $r$ sous l'intégrale, en tenant compte de la géométrie sphérique. Comparez la distance étudiée à celle de Q2.2.2.

> [!METHODE]
> On peut contrôler le résultat sans intégrale radiale. La gaussienne d'un axe a une variance $R_0^2/2$. La somme des trois variances reproduit l'extension quadratique calculée en une seule étape dans le modèle de Kuhn.

#### Solution

En utilisant l'intégrale en $r^4$ fournie avec $\lambda=1/R_0$, on obtient

$$R^2=\frac{4}{\sqrt\pi\,R_0^3}\int_0^\infty r^4\exp\!\left(-\frac{r^2}{R_0^2}\right)dr$$

$$R^2=\frac{3R_0^2}{2}$$

$$\boxed{R^2=Na^2}$$

La position de la particule après $N$ pas représente le vecteur qui relie les extrémités du polymère fantôme. La racine de $R^2$ est donc le **rayon de Kuhn** $R_K$.

## 4 — Thermodynamique d'une chaîne de polymère en solution

## 4.1 — Entropie de la chaîne fantôme tridimensionnelle

La relation de Boltzmann relie une entropie au logarithme d'un nombre de configurations. Ici, ce nombre compte les configurations à **vecteur d'extension fixé**. La densité radiale répond à une autre question, où la direction de ce vecteur est libre.

### Q4.1.1

> [!INDICATION]
> Insérez la densité par unité de volume dans la formule donnée pour la multiplicité des conformations. Le logarithme transforme chaque facteur en un terme additif.

#### Solution

L'énoncé assimile $\Lambda_N$ à $2^N$. En substituant la densité normalisée de Q3.2.3 dans la formule de Boltzmann, on trouve

$$S(R)=S_0+\beta R^2$$

$$\boxed{S_0=k\left(N\ln 2-\tfrac32\ln\pi\right)}$$

$$\boxed{\beta=-\frac{3k}{2R_K^2}}$$

Dans le domaine $N\gg1$ de la gaussienne, $S_0$ est positif et croît approximativement comme $kN\ln 2$. L'écriture $S_0\simeq k(N-2{,}5)\ln 2$ rappelle que l'expression approchée ne peut pas servir au comptage pour quelques pas.

### Q4.1.2

> [!INDICATION]
> Reliez le signe du coefficient quadratique au nombre de marches qui aboutissent à un vecteur d'extension fixé.

#### Solution

Puisque $\beta<0$, **l'entropie décroît lorsque l'extension augmente**. Contraindre la chaîne à un vecteur d'extension de grande norme réduit le nombre de conformations compatibles.

### Q4.1.3

> [!INDICATION]
> Dans l'identité thermodynamique donnée, quel terme disparaît pour un étirement isotherme de la chaîne fantôme ? Déduisez le signe de la force appliquée.

#### Solution

À température fixée, $dU=0$ pour cette déformation. L'identité donnée impose $F=-T\,dS/dR$ pour la force externe conjuguée à $R$.

$$\boxed{F=\frac{3kT}{R_K^2}\,R}$$

La force exercée par la chaîne est une force de rappel. L'analogie avec un ressort et l'origine entropique de la raideur expliquent l'expression **élastomère entropique**.

## 4.2 — Modèle de champ moyen

À température imposée, l'équilibre d'un système décrit par son extension se cherche par minimisation de $U-TS$ par rapport à cette extension. L'élasticité entropique pénalise les grandes extensions et le terme de répulsion de champ moyen pénalise les faibles extensions.

### Q4.2.1

> [!INDICATION]
> Divisez l'énergie par l'échelle thermique et raisonnez sur le nombre de paires de motifs qui se rencontrent dans le volume de la pelote.

#### Solution

Le rapport $U/(kT)$ est sans dimension. **$\nu$ a la dimension d'un volume** et représente un volume d'interaction effective entre deux motifs, analogue au covolume ou, par son rôle, au deuxième coefficient du viriel exprimé par particule.

À champ moyen, la densité des motifs est de l'ordre de $N/R^3$. Dans un volume $\nu$, chaque motif rencontre en moyenne un nombre de voisins d'ordre $\nu N/R^3$. La somme sur les $N$ motifs donne le facteur $N^2$. Le facteur de comptage des paires est absorbé dans la convention sur $\nu$.

### Q4.2.2

> [!INDICATION]
> Quelle place un seul motif rend-il inaccessible à un deuxième motif sur ce réseau ? Le modèle doit donner un ordre de grandeur.

#### Solution

Sur un réseau cubique à occupation simple, on exclut pour un deuxième motif la cellule d'un motif déjà présent. Le volume élémentaire vaut $a^3$, d'où l'estimation

$$\boxed{\nu\sim a^3}$$

### Q4.2.3

> [!INDICATION]
> Écrivez le potentiel à minimiser à température fixée et faites apparaître ses termes qui dépendent de la taille.

> [!INDICATION]
> Calculez la dérivée par rapport à l'extension et comparez le sens de variation des deux contributions.

> [!METHODE]
> La condition stationnaire équilibre les deux dérivées. Le terme de répulsion varie comme $R^{-3}$ avant dérivation et le terme entropique comme $R^2$. C'est l'écart de cinq entre ces puissances qui conduit à la racine cinquième.

#### Solution

À température imposée, on minimise l'énergie libre. La partie qui dépend de $R$ s'écrit

$$\frac{\mathcal F(R)-\mathcal F_0}{kT}=\frac{\nu N^2}{R^3}+\frac{3R^2}{2Na^2}$$

L'annulation de la dérivée donne

$$\frac{3\nu N^2}{R_F^4}=\frac{3R_F}{Na^2}$$

Pour $\nu>0$, les deux termes de l'énergie libre sont strictement convexes sur $R>0$. Le point stationnaire est le minimum.

$$\boxed{R_F=(\nu a^2)^{1/5}N^{3/5}}$$

Avec $\nu\sim a^3$, on a $R_F\sim aN^{3/5}$.

### Q4.2.4

> [!INDICATION]
> Distinguez le facteur multiplicatif et l'exposant de la loi d'échelle. Repérez l'hypothèse qui permet de remplacer le comptage des contacts par un produit de densités.

#### Solution

L'exposant de Flory est $3/5=0{,}60$. Une modification du seul coefficient constant $\nu$ change le préfacteur. Pour corriger l'exposant, il faut dépasser l'approximation de **densité uniforme et de contacts indépendants**. On peut imposer l'auto-évitement dans une marche sur réseau, tenir compte des corrélations spatiales entre motifs et mesurer la loi d'échelle sur plusieurs longueurs de chaîne. La valeur $0{,}58$ donnée dans l'énoncé est l'exposant approché associé à cette description plus fine en dimension trois.

## 5 — Polymère en solution et qualité de solvatation

## 5.1 — Osmométrie différentielle

La membrane impose l'équilibre chimique du solvant. Pour un solvant pur, à température fixée, l'augmentation de potentiel lors d'une petite hausse de pression est le produit du volume molaire et de la hausse de pression. Dans un mélange idéal, la contribution de la composition est le terme $RT\ln x_s$.

### Q5.1.1

> [!INDICATION]
> Précisez l'espèce capable de franchir la membrane et la grandeur que vous pouvez faire varier pour annuler son flux.

#### Solution

On sépare le solvant pur et la solution de polymère par une **membrane semi-perméable**, qui laisse passer le solvant seul. Les compartiments sont à la même température. On augmente la pression du côté solution jusqu'à l'annulation du flux de solvant. La différence de pression ainsi mesurée est $\Pi$. On peut aussi mesurer la différence de hauteur à l'équilibre hydrostatique et en déduire la différence de pression au niveau de la membrane.

### Q5.1.2

> [!INDICATION]
> Écrivez la condition d'équilibre pour l'espèce qui traverse. Pour passer d'une différence de pression à une différence de potentiel chimique, utilisez le volume molaire.

#### Solution

À l'équilibre, le potentiel chimique du solvant est égal de part et d'autre. On note $p$ la pression côté solvant pur, $x_s=1-x_p$ la fraction molaire du solvant et $V_{m,s}^\ast$ son volume molaire, supposé constant sur l'intervalle de pression.

$$\mu_s^\ast(T,p)=\mu_s^\ast(T,p+\Pi)+RT\ln x_s$$

$$V_{m,s}^\ast\Pi=-RT\ln(1-x_p)$$

À faible $x_p$, $-\ln(1-x_p)\simeq x_p$ et $x_p/V_{m,s}^\ast\simeq n_p/V=c$.

$$\boxed{\Pi\simeq cRT}$$

### Q5.1.3

> [!INDICATION]
> Comparez la forme attendue à température fixée et l'évolution de la pente sur le dessin.

#### Solution

La pente de la courbe du sujet augmente avec $c$. **La loi de Van't Hoff ne décrit que la tangente à l'origine.** La fraction molaire de chaînes peut être très faible alors que leurs motifs occupent une part appréciable du volume. Les interactions effectives se manifestent par des corrections, dont le premier terme est quadratique en concentration.

## 5.2 — Solvatation du PMMA

La concentration de l'expérience est désormais **massique**. Les propriétés colligatives comptent les particules dissoutes, et chaque macromolécule compte comme une seule particule malgré ses nombreux motifs.

### Q5.2.1

> [!INDICATION]
> Repérez les deux carbones de la liaison multiple qui serviront de squelette. Reportez sur chacun ses substituants.

#### Solution

Le motif répété provient de l'ouverture de la liaison double du méthacrylate de méthyle. Le segment à trois motifs tête-à-queue, avec extrémités de chaîne génériques, est

$$\boxed{\mathrm{R{-}CH_2{-}C(CH_3)(CO_2Me){-}CH_2{-}C(CH_3)(CO_2Me){-}CH_2{-}C(CH_3)(CO_2Me){-}R'}}$$

Le groupe $\mathrm{CO_2Me}$ représente l'ester $\mathrm{C(=O)OCH_3}$. Les extrémités dépendent du mode d'amorçage et de terminaison.

### Q5.2.2

> [!INDICATION]
> Vérifiez que votre mécanisme permet d'additionner plusieurs méthacrylates sans modifier leur ester. Comparez ensuite des chaînes qui n'ont pas vécu le même temps.

> [!METHODE]
> Posez $p_i=n_i/\sum_j n_j$. Le produit $\bar M_n\bar M_w$ est alors le second moment $\sum_i p_iM_i^2$. Soustraire le carré du premier moment fait apparaître une variance et donne immédiatement la condition d'égalité.

#### Solution

On peut réaliser une **polymérisation radicalaire** avec un amorceur tel que l'AIBN. Les radicaux s'additionnent à la double liaison du monomère, propagent la chaîne par additions successives, puis disparaissent par combinaison ou dismutation. Cette méthode tolère les fonctions ester et se met en œuvre avec un amorçage simple. L'oxygène inhibe la réaction et les terminaisons ou transferts rendent plus difficiles le contrôle de la masse molaire et de la tacticité.

Les chaînes amorcées et terminées à des instants différents subissent des nombres d'additions différents. En notant $\operatorname{Var}_n(M)$ la variance des masses molaires pondérée en nombre,

$$\boxed{I_P=1+\frac{\operatorname{Var}_n(M)}{\bar M_n^2}}$$

Toute distribution de longueurs de variance non nulle donne $I_P>1$.

### Q5.2.3

> [!INDICATION]
> Imaginez deux chaînes de masses molaires très différentes en solution infiniment diluée. Quel poids statistique donne la loi de Van't Hoff à chacune ?

#### Solution

À dilution infinie, chaque chaîne contribue également à la pression osmotique. Si $c$ est la concentration massique, le rapport de la concentration molaire totale des chaînes à $c$ vaut

$$\frac{\sum_i n_i}{\sum_i n_i M_i}=\frac{1}{\bar M_n}$$

La masse obtenue est **$\bar M_n$**. Une mesure de **diffusion statique de la lumière** à dilution infinie donne accès à $\bar M_w$.

### Q5.2.4

> [!INDICATION]
> Multipliez la relation de l'énoncé par la concentration. À quel ordre apparaît l'écart à la loi limite ?

#### Solution

$A_2$ est le **deuxième coefficient du viriel osmotique**. Il mesure le premier écart à l'idéalité dû aux interactions effectives entre deux chaînes dans ce solvant, à température fixée. Une valeur positive traduit une répulsion effective et caractérise un bon solvant dans ce modèle.

## 5.3 — Exploitation des résultats expérimentaux

### Q5.3.1

> [!INDICATION]
> Repérez ce que mesure la pente, puis ce que mesure l'ordonnée à l'origine. Lisez soigneusement le facteur d'échelle vertical.

> [!METHODE]
> Sur le graphe du PDF, la droite du benzène passe près de $(5\,;\,8{,}9)$ et $(30\,;\,14{,}6)$ en unités graphiques. La pente est voisine de $0{,}23$ et l'ordonnée à l'origine vaut environ $7{,}8$. L'acétone conduit à une ordonnée à l'origine comparable par extrapolation. La petite différence de lecture est compatible avec une même masse molaire pour les deux dissolutions.

#### Solution

On prolonge les tendances linéaires du graphe jusqu'à $c=0$. L'ordonnée à l'origine est l'inverse de la masse molaire moyenne en nombre. Les deux séries donnent une ordonnée voisine de $8$ sur l'échelle graduée en $10^{-6}\,\mathrm{mol\,g^{-1}}$.

$$\frac{1}{\bar M_n}\simeq 8\times10^{-6}\,\mathrm{mol\,g^{-1}}$$

$$\boxed{\bar M_n\simeq 1{,}3\times10^{5}\,\mathrm{g\,mol^{-1}}}$$

### Q5.3.2

> [!INDICATION]
> Comparez les deux coefficients à température fixée et reliez leur signe et leur grandeur à la qualité du solvant.

#### Solution

Les deux coefficients sont positifs. Celui de l'acétone est le plus élevé. **L'acétone est le meilleur solvant du PMMA** dans les conditions de l'étude, au sens du deuxième coefficient du viriel.

### Q5.3.3

> [!INDICATION]
> Repérez le groupement polaire du polymère. Comparez les interactions intermoléculaires possibles pour chacun des deux solvants.

> [!PIEGE]
> L'acétone et les groupes ester du PMMA sont accepteurs de liaison hydrogène et ne portent pas de donneur O–H ou N–H. Le raisonnement qualitatif repose ici sur les dipôles, et le classement est confirmé par les valeurs de $A_2$.

#### Solution

Le PMMA porte des groupes ester polaires. L'acétone possède un dipôle permanent et peut établir des interactions dipôle–dipôle avec ces groupes. Le benzène, apolaire mais polarisable, interagit notamment par dispersion. **L'ordre observé est cohérent avec la meilleure affinité attendue de l'acétone** pour les fonctions polaires du PMMA.

## 5.4 — Effet de solvant

### Q5.4.1

> [!INDICATION]
> Pensez à ce qui arrive à la solution quand les contacts entre chaînes deviennent favorables. Dans quelle zone peut-on encore faire une mesure osmotique ?

#### Solution

Si $A_2<0$, les attractions effectives entre chaînes dominent. Le **mauvais solvant** favorise la contraction des chaînes, puis éventuellement la séparation de phases. L'eau est un exemple de non-solvant du PMMA. Pour mesurer un $A_2$ négatif en osmométrie, il faut toutefois conserver une solution diluée homogène. On peut rechercher des conditions juste du côté mauvais d'un point $\theta$, par variation de température ou de composition du solvant.

### Q5.4.2

> [!INDICATION]
> Reliez l'annulation du premier terme non idéal aux statistiques de la chaîne introduites dans la question de Kuhn.

#### Solution

La condition $A_2=0$ définit les **conditions $\theta$**. La contribution du second viriel s'annule et, dans cette approximation, la chaîne retrouve ses statistiques idéales.

## Partie II — Synthèse totale de la sténine

Suivez d'abord le squelette carboné à travers les fermetures de cycle, puis les groupes protecteurs. Les cycles de la cible servent de repères même quand un cycle temporaire est ouvert. Les orientations de face se rapportent au membre de la paire d'énantiomères figuré dans l'énoncé. Pour toute nouvelle réaction, vérifiez quelles liaisons changent et quels centres stéréogènes sont conservés.

## 6 — Constitution des cycles A et B

Les deux premiers cycles proviennent d'une cycloaddition puis d'une substitution intramoléculaire. Les structures sont données par leurs chemins de liaisons. La projection et les faces des substituants sont précisées à la Q6.5.

### Q6.1

> [!INDICATION]
> Écrire d'abord la réaction entre l'hydrure et le proton de l'alcool. Chercher ensuite la liaison qui se forme quand l'alcoolate rencontre le chlorure d'acyle.

#### Solution

Le composé **3** est le (2E)-penta-2,4-diénoate de (3E)-hexa-3,5-dién-1-yle. Sa chaîne, lue depuis l'extrémité provenant du chlorure d'acyle, est **CH₂=CH–CH=CH–C(=O)–O–CH₂–CH₂–CH=CH–CH=CH₂**. Les deux doubles liaisons internes sont de géométrie $E$.

L'hydrure arrache le proton de l'alcool et forme l'alcoolate de sodium. Le gaz libéré est le **dihydrogène**. Le doublet de l'alcoolate attaque le carbone du carbonyle de **2** et la liaison $\pi$ se reporte sur l'oxygène. L'intermédiaire tétraédrique se referme avec départ de $\mathrm{Cl^-}$. Le précipité blanc est le **chlorure de sodium**.

> [!METHODE]
> Dans une substitution nucléophile d'acyle, l'attaque du nucléophile fait provisoirement perdre au carbone du carbonyle sa géométrie trigonale. Le retour de la liaison $\mathrm{C{=}O}$ accompagne le départ du groupe partant. Ici, les deux observations expérimentales identifient les sous-produits de deux réactions différentes.

### Q6.2

> [!INDICATION]
> Suivre les atomes de l'alcool et ceux du chlorure d'acyle jusque dans l'ester. Repérer le diène du fragment alcool et la double liaison activée par le carbonyle dans le fragment acyle.

#### Solution

Repérons **3** par le chemin **C2=C1–C12=J–K(=O)–O–P–Q–C8=C9–C10=C11**, où $K$ désigne le carbone du carbonyle. La **cycloaddition intramoléculaire de Diels–Alder** engage le diène C8=C9–C10=C11 et la double liaison J=C12 conjuguée au carbonyle.

Dans **4**, les nouvelles liaisons sont C8–J et C11–C12. La double liaison du cycle à six chaînons est C9=C10. La double liaison C1=C2 subsiste. Le second cycle suit le chemin **J–K–O–P–Q–C8–J**. Pour **4′**, l'autre orientation du même couple diène–diénophile crée les liaisons **C8–C12 et C11–J**, avec la même double liaison résiduelle C9=C10.

La proximité des deux partenaires au sein d'une même molécule favorise la cycloaddition intramoléculaire. Elle explique l'absence de dimère détecté de formule $\mathrm{C_{22}H_{28}O_4}$, qui demanderait une cycloaddition entre deux molécules de **3**.

> [!METHODE]
> Une Diels–Alder conserve les atomes des deux partenaires. Les deux liaisons simples nouvelles relient chacune une extrémité du diène à une extrémité du diénophile, et la double liaison nouvelle unit les deux carbones centraux du diène. Pour construire **4′**, apparier ces quatre extrémités dans l'autre sens, puis conserver toute la chaîne qui les reliait déjà.

### Q6.3

> [!INDICATION]
> Compter les électrons de valence autour d'Al. Chercher dans l'ester un site dont la coordination rendra la double liaison conjuguée plus réactive.

#### Solution

Dans le modèle monomère de $\mathrm{Et_2AlCl}$, l'aluminium forme trois liaisons simples, deux avec des éthyles et une avec le chlore. Le chlore porte trois doublets libres, et l'aluminium, entouré de six électrons, a une orbitale vacante. Le doublet de l'oxygène carbonylé de **3** se coordonne à Al. L'adduit porte la liaison dative $\mathrm{O\to Al}$, avec les charges formelles $\mathrm{O^+}$ et $\mathrm{Al^-}$ si elle est représentée par un trait.

**Le chlorure de diéthylaluminium est un acide de Lewis.** La coordination renforce le caractère électrophile du diénophile conjugué au carbonyle et facilite la cycloaddition.

> [!METHODE]
> L'acide de Lewis accepte un doublet. En termes d'orbitales frontières, la coordination au carbonyle abaisse l'énergie de la plus basse vacante du système conjugué. Le diène peut ainsi interagir plus efficacement avec le diénophile.

### Q6.4

> [!INDICATION]
> Appliquer le schéma 1 à un ester dont la partie alcool est reliée à la partie acyle. Suivre séparément les deux oxygènes de la lactone.

#### Solution

**5** conserve le cycle à six carbones de **4**, ainsi que C9=C10 et C1=C2. L'ouverture de la lactone remplace J–K(=O)–O–P par le groupe hydrazide **J–C(=O)–NH–NH₂** et libère la chaîne **C8–Q–P–OH**.

Le carbonyle de la lactone est protoné. Un doublet de l'hydrazine attaque $K$ et fournit un intermédiaire tétraédrique. Des transferts de proton rendent l'oxygène endocyclique apte à partir. Le carbonyle se reforme avec rupture de la liaison $K$–O. La déprotonation donne l'hydrazide et régénère le catalyseur acide.

> [!METHODE]
> Au moment de l'ouverture, repérer quelle liaison part du carbone du carbonyle. La rupture de $K$–O ouvre la lactone. L'oxygène qui portait la liaison à $P$ reste sur la chaîne et devient celui de l'alcool. L'oxygène initial du carbonyle reprend sa double liaison.

### Q6.5

> [!INDICATION]
> Comparer les atomes directement liés, puis les listes d'atomes du rang suivant. Traiter une double liaison à l'aide des duplications de la convention CIP.

#### Solution

On conserve la projection de la figure 3. Le cycle A suit C12–C11–C10–C9–C8–J–C12, avec C12–J vertical à droite. $J$ est le sommet non numéroté portant le carbamate. En regardant la figure, H en C12 est en arrière, H en $J$ est en avant et la chaîne –CH₂–CH₂–OAc en C8 est en arrière. $\mathrm{Ac}$ désigne l'acétyle.

| Centre | Priorités CIP décroissantes | Configuration |
| --- | --- | --- |
| C8 | $J$ (voisin de N), C9 (alcène), premier $\mathrm{CH_2}$ de la chaîne, H | **$R$** |
| C12 | $J$ (voisin de N), C1 (vinyle), C11, H | **$S$** |
| $J$ | N, C8, C12, H | **$S$** |

En $J$, C8 et C12 sont à égalité au premier rang de comparaison des branches carbonées. En prolongeant les branches insaturées, le vrai C10 de la branche C8–C9 est relié à C11, alors que le vrai C2 du vinyle est terminal. C8 est donc prioritaire sur C12. Dans le plan de la figure, les trois premières priorités tournent dans le sens antihoraire en C8 et C12, et dans le sens horaire en $J$. On inverse le sens lorsque H pointe vers l'observateur, en C8 et en $J$.

Dans les structures suivantes, les liaisons en coin de ces trois centres gardent la même orientation physique dans cette projection.

> [!METHODE]
> Une branche –CH=CH₂ commence par une liste C, C, H au carbone vinylique, alors qu'une branche –CH₂– commence par C, H, H dans ce cas. Au centre $J$, les deux branches commencent chacune par une branche vinylique et une branche méthylène. Il faut donc prolonger la comparaison jusque de l'autre côté de la double liaison. Le descripteur CIP peut changer à la suite d'une modification du squelette même si les liaisons se trouvent toujours sur les mêmes faces.

### Q6.6

> [!INDICATION]
> Repérer la double liaison la moins encombrée. Dans l'état de transition concerté, placer le bore et l'hydrogène du même côté de cette liaison.

#### Solution

Le borane est présent sous forme d'un **adduit de Lewis** $\mathrm{THF\to BH_3}$, coordonné par l'oxygène du THF. La double liaison terminale C1=C2 de **6** subit une **hydroboration**. La liaison $\pi$ donne vers l'orbitale vacante du bore tandis que la liaison $\mathrm{B{-}H}$ donne vers C1, dans une étape concertée à quatre centres. B se fixe sur C2 et H sur C1, en addition *syn*.

La première addition donne **7**, dont la chaîne portée par C12 est **–CH₂(C1)–CH₂(C2)–BH₂**. La double liaison C9=C10, le carbamate et la chaîne acétate restent présents. Des additions supplémentaires sur le bore peuvent donner des organoboranes plus substitués. Elles conservent la liaison C2–B dans chaque chaîne concernée.

> [!METHODE]
> Le bore est électrophile et se fixe préférentiellement au carbone terminal, moins encombré. Les deux carbones touchés deviennent des méthylènes. Le choix d'une face à cette étape ne crée donc pas de centre stéréogène sur cette chaîne latérale.

### Q6.7

> [!INDICATION]
> Suivre le carbone lié au bore jusqu'au produit oxydé. Pour l'hydratation acide, comparer les deux carbocations issus de la protonation de la double liaison terminale.

#### Solution

En milieu basique, l'hydroperoxyde $\mathrm{HOO^-}$ attaque le bore. Une chaîne alkyle migre du bore vers l'oxygène avec rétention au carbone migrant, puis l'hydrolyse libère l'alcool. Dans **8**, la chaîne attachée à C12 est **–CH₂(C1)–CH₂OH(C2)**. Le reste du squelette est inchangé.

Une hydratation acido-catalysée de la double liaison terminale peut donner le régioisomère de Markovnikov **8′**, portant **–CH(OH)(C1)–CH₃(C2)**. La protonation sur C2 favorise le carbocation secondaire en C1, que l'eau attaque avant déprotonation. Comme ce trajet crée un centre stéréogène en C1, les deux faces peuvent donner des diastéréoisomères.

> [!METHODE]
> Il est commode de marquer C1 et C2 avant les deux transformations. Les conditions d'oxydation remplacent le lien au bore, et l'hydratation acide place le groupe hydroxyle sur le carbone qui a porté la charge positive. Ce suivi est indépendant de l'orientation de la chaîne sur le dessin.

### Q6.8

> [!INDICATION]
> Localiser le centre électrophile dans le chlorure de mésyle. Suivre le proton de l'alcool et le groupe partant.

#### Solution

L'oxygène de l'alcool terminal de **8** attaque le soufre électrophile du chlorure de mésyle et le chlorure est expulsé. La triéthylamine capte le proton de l'oxygène et donne le chlorure de triéthylammonium. Il s'agit d'une **substitution nucléophile au soufre**, que l'on peut représenter par addition–élimination.

Dans **9**, la chaîne en C12 est **–CH₂(C1)–CH₂(C2)–O–S(=O)₂–CH₃**. La chaîne acétate en C8 et le carbamate lié à $J$ sont conservés.

> [!METHODE]
> La mésylation transforme le groupe hydroxyle en un groupe partant pour l'étape suivante. Elle s'effectue sur le soufre du réactif. Le carbone de l'alcool conserve sa liaison à l'oxygène au cours de cette étape.

### Q6.9

> [!INDICATION]
> Faire réagir le nucléophile azoté avec le carbone portant le bon groupe partant. Identifier séparément l'effet de la soude sur l'acétate puis du réactif de Jones sur le groupe libéré.

#### Solution

Sous l'action de la soude, l'azote du carbamate attaque C2 par substitution nucléophile intramoléculaire avec départ du mésylate. Le cycle B formé est **C12–C1–C2–N–J–C12**. N porte encore le groupe –C(=O)–OCH₃. La saponification de l'acétate démasque en parallèle la chaîne alcool.

- **10** garde C9=C10 et porte **C8–CH₂–CH₂OH**.
- **11** garde les mêmes cycles et porte **C8–CH₂–C(=O)OH**, issu de l'oxydation de l'alcool primaire par le réactif de Jones.

Le proton carboxylique de **11** rend compte du signal vers $12\ \mathrm{ppm}$.

> [!METHODE]
> Compter les atomes entre N et C2 sur le squelette permet de vérifier que l'attaque ferme bien un cycle à cinq chaînons. Le groupe méthoxycarbonyle sur N subsiste. L'autre protection, un ester ordinaire porté par la chaîne en C8, se saponifie. L'oxydation ultérieure fournit un acide carboxylique dont le proton est labile et très déblindé.

## 7 — Étape clé : la réaction d’iodolactonisation

L'iodolactonisation ferme provisoirement une lactone. L'ouverture du pont iodonium détermine la position de l'iode et, par conséquent, la géométrie de l'élimination suivante.

### Q7.1

> [!INDICATION]
> Traiter le diiode comme un électrophile polarisable. Se demander comment le même atome d'iode peut se lier aux deux carbones de la double liaison.

#### Solution

Dans **12**, on repère la chaîne par HO₂C–CαH₂–CβH(CH₃)–CγH=CδH₂. Le doublet $\pi$ attaque l'iode électrophile du diiode polarisé et la liaison $\mathrm{I{-}I}$ se rompt vers l'autre iode. Le premier iode se fixe simultanément sur les deux carbones de l'alcène pour fermer le triangle **Cγ–I⁺–Cδ–Cγ**. L'autre iode part sous forme $\mathrm{I^-}$. La configuration $R$ en Cβ est conservée.

> [!METHODE]
> Le pont iodonium protège une face des deux carbones. Un nucléophile ouvre ensuite le triangle par la face opposée. C'est l'origine de la relation *anti* lors de l'addition.

### Q7.2

> [!INDICATION]
> Comparer une ouverture par le groupe carboxylique de la même molécule et une ouverture par un nucléophile du milieu.

> [!INDICATION]
> Compter les atomes du cycle pour chaque site d'attaque. Distinguer la position de l'iode et le rapport cis/trans entre les deux substituants du cycle.

#### Solution

L'oxygène carboxylique attaque Cγ à l'opposé du pont iodonium avec rupture de la liaison Cγ–I. Après transfert de proton, on obtient la **γ-lactone 13**, de cycle O–C(=O)–Cα–Cβ–Cγ–O, avec –CH₂I fixé sur Cγ et –CH₃ sur Cβ. Ces deux substituants sont **cis** dans **13**. L'ouverture de l'iodonium issu de l'autre face donne le diastéréoisomère **13′ trans**, avec inversion au seul nouveau centre Cγ. Ce centre est $S$ dans **13** et $R$ dans **13′** pour le membre de la paire d’énantiomères dessiné.

L'attaque intermoléculaire de $\mathrm{I^-}$ peut donner le composé non cyclique **HO₂C–CH₂–CH(CH₃)–CH(I)–CH₂I**. L'eau peut aussi ouvrir l'iodonium et fournir une iodhydrine, par exemple HO₂C–CH₂–CH(CH₃)–CH(OH)–CH₂I. La proximité du nucléophile carboxylique et la formation d'un cycle à cinq chaînons favorisent les lactones.

> [!PIEGE]
> Le caractère *anti* décrit l'approche de l'oxygène par rapport à l'iode du pont. Le caractère *cis* de **13** compare le méthyle préexistant et le groupe iodométhyle dans le produit cyclisé. Les deux qualificatifs s'appliquent à des couples différents.

### Q7.3

> [!INDICATION]
> Transposer l'iodolactonisation de **12** à la chaîne acide portée par C8. À partir de C8, compter le nombre d'atomes jusqu'à chacun des deux carbones de l'iodonium.

#### Solution

On applique la même cyclisation à l'alcène C9=C10 de **11**. L'oxygène carboxylique se lie à C9, ce qui donne dans **14** la **γ-lactone** de cycle C8–CH₂–C(=O)–O–C9–C8. Le raccord entre ce cycle et A est cis. Dans la projection de la figure 3, **O en C9 est en arrière et I en C10 est en avant**. La fixation de l'oxygène et celle de l'iode se font *anti*. Les autres centres et le cycle B sont conservés.

> [!METHODE]
> La chaîne acide sort à l'arrière de C8 dans la projection commune. Pour figurer la fusion cis de la γ-lactone, dessiner également en arrière sa liaison à C9. La règle d'ouverture de l'iodonium fixe alors la face du substituant en C10.

### Q7.4

> [!INDICATION]
> Dessiner une chaise où la liaison C10–I est axiale. Examiner les deux carbones voisins et chercher un hydrogène axial de sens opposé.

#### Solution

Le DBU déclenche une **élimination E2**. Dans la conformation où l'iode de C10 est axial, le proton axial voisin en C11 est antipériplanaire à la liaison C10–I. Le doublet de la base arrache ce proton, les électrons de C11–H forment la liaison $\pi$ et $\mathrm{I^-}$ part dans la même étape. H en C9 est sur la même face que I en C10 et ne peut satisfaire cette géométrie. **15 conserve la lactone de 14 et présente la double liaison C10=C11.**

À conditions comparables, l'élimination est favorisée par un meilleur groupe partant. Pour les halogénures usuels, l'iodure part plus facilement que le bromure, lui-même meilleur groupe partant que le chlorure. Le fluorure est un mauvais groupe partant en conditions ordinaires.

> [!METHODE]
> L'exigence antipériplanaire de l'E2 devient trans-diaxiale dans une chaise de cyclohexane. Comparer les deux hydrogènes possibles sur le dessin plan à l'aide de leurs faces avant de chercher une conformation. La comparaison des halogénures suppose une géométrie et des conditions analogues.

### Q7.5

> [!INDICATION]
> Suivre le carbone du carbonyle et l'oxygène endocyclique de la lactone. Rechercher la liaison dont la vibration est attendue dans la zone de $3300\ \mathrm{cm^{-1}}$.

#### Solution

La réduction de la lactone ouvre celle-ci et donne le **diol 16**. Le carbone du carbonyle devient le méthylène de l'alcool primaire dans **C8–CH₂–CH₂OH**. L'oxygène endocyclique fournit le **groupe OH en C9**, toujours orienté vers l'arrière. Le carbamate, le cycle B et C10=C11 sont conservés.

La bande large et intense à $3300\ \mathrm{cm^{-1}}$ est celle de l'élongation des **liaisons O–H**, élargie par les liaisons hydrogène.

> [!METHODE]
> Étiqueter les oxygènes de la lactone avant la réduction permet de placer les hydroxyles. Après ouverture, l'un est porté par un carbone du cycle A et l'autre se trouve à l'extrémité de la chaîne issue de l'acide. Le spectre IR confirme la présence d'hydroxyles. Leur position découle du mécanisme.

### Q7.6

> [!INDICATION]
> Se demander ce que ferait l'eau au donneur d'hydrure avant la réaction. Pour l'ouverture, examiner le devenir d'un intermédiaire tétraédrique d'ester.

> [!INDICATION]
> Repérer la relation entre les deux groupes hydroxyle et ce que change la protonation d'un alcool pour son aptitude à partir.

#### Solution

Le THF, éther aprotique donneur, solvate les espèces ioniques. L'absence d'eau évite la protonolyse de l'hydrure avec dégagement de dihydrogène.

Un premier hydrure attaque le carbonyle de la lactone. L'intermédiaire tétraédrique se referme en rompant la liaison entre le carbone acyle et l'oxygène lié à C9. L'aldéhyde ainsi formé est réduit par un second hydrure. L'hydrolyse des espèces aluminées et la protonation des deux alcoolates donnent **16**.

Le traitement à pH 4 suffit à libérer les alcools. En milieu très acide, une cyclodéshydratation du 1,4-diol peut former l'**éther cyclique 16′**, de cycle C8–CH₂–CH₂–O–C9–C8. Par exemple, l'alcool primaire protoné peut perdre l'eau lors de l'attaque intramoléculaire de l'oxygène en C9. La déprotonation de l'oxonium donne l'éther et régénère l'acide. Une déshydratation du groupe OH allylique peut aussi conduire au diène conjugué C8=C9–C10=C11.

> [!METHODE]
> Une lactone est un ester cyclique. Deux additions d'hydrure sont nécessaires pour transformer son carbonyle en alcool primaire. L'hydrolyse finale a alors pour rôle de rompre les liaisons à l'aluminium et de libérer les hydroxyles. Une acidité plus poussée peut réactiver les alcools comme substrats de substitution ou d'élimination.

### Q7.7

> [!INDICATION]
> Comparer l'accessibilité des deux oxygènes. Identifier ensuite le proton que l'eau lourde peut échanger.

#### Solution

Le chlorosilane encombré protège préférentiellement l'alcool primaire. **17** porte **C8–CH₂–CH₂–O–Si(CH₃)₂–C(CH₃)₃**, tandis que l'OH en C9 reste libre en arrière. L'oxygène de l'alcool attaque le silicium, le chlorure quitte le silicium et la triéthylamine capte le proton de l'oxygène. Le bilan donne le sel chlorure de triéthylammonium.

Une silylation remplace un H de **16** par $\mathrm{SiC_6H_{15}}$, en accord avec $\mathrm{C_{18}H_{33}NO_4Si}$. Le signal large à $3{,}5\ \mathrm{ppm}$ intégrant pour un proton est celui de l'**OH résiduel**. Il disparaît après échange H/D avec $\mathrm{D_2O}$, car le deutérium ne donne pas de signal en RMN $^1\mathrm H$.

> [!METHODE]
> La formule brute est un contrôle du nombre de groupes silylés. La RMN confirme qu'un OH subsiste et l'encombrement du réactif désigne le site protégé. L'oxygène de l'alcool secondaire reste disponible pour la suite de la synthèse.

## 8 — Alkylation stéréochimiquement contrôlée : étude et application à la synthèse de la sténine

Le cycle C est déjà fermé. Il reste à créer un centre stéréogène sur cette lactone en utilisant un énolate. La constitution du produit se lit sur le mécanisme. Pour sa stéréochimie, suivre successivement le recouvrement d’orbitales dans un modèle simple et l’encombrement des deux faces du composé réel.

Dans **18** (schéma 3), les cycles A et B sont conservés. Le cycle C suit le trajet $\mathrm{C^{10}-O-C(=O)-C^{13}-C^{11}-C^{10}}$. On reprend l’orientation du schéma 3.

Les liaisons $\mathrm{C^{10}-O}$ et $\mathrm{C^{11}-C^{13}}$ sont orientées vers l’arrière, le groupe allyle de $\mathrm{C^9}$ vers l’avant et la chaîne $\mathrm{-CH_2CH_2OH}$ de $\mathrm{C^8}$ vers l’arrière.

L’azote du cycle B porte $\mathrm{-C(=O)OMe}$. L’hydrogène de $\mathrm{C^{12}}$ est à l’arrière et celui de l’autre sommet de jonction A/B à l’avant. On donne la stéréochimie pour un membre de la paire d’énantiomères.

### Q8.1

> [!INDICATION]
> Repérer les hydrogènes susceptibles d’être arrachés par une base forte. Chercher ensuite le couple de formes mésomères qui fait intervenir le carbonyle de la lactone.

> [!INDICATION]
> Pour déplacer la charge du carbone vers l’oxygène dans l’énolate, utiliser le doublet laissé par la rupture de la liaison C–H.

#### Solution

Le LDA, $\mathrm{LiN(iPr)_2}$, est un amidure fort. Les deux groupes isopropyle rendent l’azote peu accessible, ce qui favorise le transfert de proton sur l’attaque du carbonyle. La chaîne latérale fournit un alcoolate, tandis que l’arrachement d’un proton du carbone $\mathrm{C^{13}}$, en alpha du carbonyle de la lactone, forme l’énolate. **19 est un sel dilithié.**

Le segment $\mathrm{C^{11}-C^{10}}$ ferme le cycle C. L’alcoolate latéral $\mathrm{-CH_2CH_2O^-}$ et deux contre-ions $\mathrm{Li^+}$ complètent les deux écritures ci-dessous.

$$\mathrm{C^{10}-O-C({=}O)-}\overset{-}{\mathrm{C}^{13}}\mathrm{H-C^{11}}\ \leftrightarrow\ \mathrm{C^{10}-O-C(O^-){=}C^{13}H-C^{11}}$$

La seconde forme se déduit de la première en faisant participer le doublet de $\mathrm{C^{13}}$ à une liaison $\pi$ avec le carbone acyle et en déplaçant le doublet $\pi$ du carbonyle vers l’oxygène. Elle met en évidence un carbone $\mathrm{C^{13}}$ trigonal et les deux faces du système $\pi$.

### Q8.2

> [!INDICATION]
> Compter les transferts de protons avant l’ajout de l’iodure de méthyle. Le LDA se transforme en son acide conjugué après chaque transfert.

#### Solution

Il faut **au moins deux équivalents de LDA**. Une mole de **18** a une mole de groupes OH libres qui consomment une mole de base en donnant l’alcoolate. Il faut une seconde mole de base pour arracher un proton de $\mathrm{C^{13}}$ et former l’énolate. Chaque amidure protoné donne une molécule de diisopropylamine.

> [!PIEGE]
> Un alcool libre change le bilan d’équivalents, même si le groupe OH est rétabli au traitement aqueux.

### Q8.3

> [!INDICATION]
> Repérer les sites nucléophiles du dianion, puis examiner les deux faces du site qui peut fournir un nouveau centre stéréogène. Utiliser l’alcool retrouvé après traitement comme autre indice.

#### Solution

Le carbone nucléophile de l’énolate est $\mathrm{C^{13}}$. Son doublet attaque le carbone du méthyle par l’arrière et les électrons de la liaison $\mathrm{C-I}$ partent avec $\mathrm{I^-}$. La protonation de l’alcoolate au traitement aqueux rétablit l’alcool primaire de la chaîne latérale. L’alkylation sur l’oxygène de cet alcoolate aurait donné un éther méthylique. **20 a le squelette de 18 avec $\mathrm{C^{13}H(CH_3)}$ à la place de $\mathrm{C^{13}H_2}$**, les autres centres gardant leur géométrie.

Les substituants de $\mathrm{C^{13}}$ sont différents après l’alkylation. Pour l’énantiomère de départ dessiné, chacune des faces de l’énolate donne une configuration de ce nouveau centre. Les deux produits sont **des diastéréoisomères, épimères en $\mathrm{C^{13}}$**, parce que tous les autres centres ont la même configuration dans les deux produits. Avec le mélange racémique **18**, chacun de ces produits est accompagné de son énantiomère.

### Q8.4

> [!INDICATION]
> Pour l’énolate, dénombrer les électrons dans les trois orbitales $p$ conjuguées. Pour l’iodure de méthyle, isoler le système de la liaison considéré dans la figure.

#### Solution

Dans l’écriture $\mathrm{O^-{-}CH{=}CH_2}$, les deux électrons de la liaison $\pi$ s’ajoutent aux deux électrons du doublet de l’oxygène situé dans l’orbitale $p$ conjuguée. Les quatre électrons occupent par paires les niveaux (1) et (2). L’orbitale (3), plus haute en énergie, reste vide. Du côté de $\mathrm{CH_3I}$, le diagramme reprend la liaison $\mathrm{C-I}$ seule. Les deux électrons qui lui appartiennent occupent (4), l’orbitale liante. Le niveau (5) est antiliant et vacant. Le tableau restitue la figure 5 en rangeant les niveaux par énergie décroissante.

| Énolate de l’éthanal (phases des lobes supérieurs O, C, C) | Iodure de méthyle |
| --- | --- |
| (3) $(+,-,+)$, vacante | |
| | (5) $\sigma^*_{\mathrm{C-I}}$ vacante |
| (2) $(+,0,-)$, deux électrons appariés | |
| | (4) $\sigma_{\mathrm{C-I}}$, deux électrons appariés |
| (1) $(+,+,+)$, deux électrons appariés | |

### Q8.5

> [!INDICATION]
> Identifier les bornes du remplissage chez chaque réactif. Comparer les deux écarts d’énergie entre une orbitale pleine de l’un et une orbitale vide de l’autre.

#### Solution

Pour l’énolate, la HO est **(2)** et la BV est **(3)**. Pour la liaison $\mathrm{C-I}$ décrite dans la figure, la HO est **(4)** et la BV est **(5)**. Dans le modèle des orbitales frontières, l’interaction entre une orbitale occupée et une orbitale vacante est d’autant plus stabilisante que leur écart d’énergie est petit et que leur recouvrement est grand. Ici l’écart (2)–(5) est plus petit que l’écart (4)–(3). L’interaction principale est donc **le don de la HO (2) de l’énolate dans la BV (5) de l’iodure**, comme attendu pour une réaction entre nucléophile et électrophile.

### Q8.6

> [!INDICATION]
> Repérer le lobe de l’orbitale donneuse porté par le carbone nucléophile et chercher de quel côté de l’iodure de méthyle se trouve le lobe accepteur accessible.

#### Solution

Dans (2), le lobe donneur au carbone terminal est au-dessus ou au-dessous du plan de l’énolate puisque c’est un lobe de type $p$. Dans (5), le lobe qui se trouve du côté du carbone méthylique pointe à l’opposé de l’iode. On oriente l’axe $\mathrm{C_{\alpha}\cdots C_{Me}-I}$ suivant le lobe donneur, perpendiculairement au plan du système $\pi$, et on fait se recouvrir les lobes qui se font face avec la même phase. **Le méthyle est entre le nucléophile et l’iode**, comme dans l’attaque arrière d’une $\mathrm{S_N2}$. Un recouvrement latéral ou une approche du côté de l’iode serait défavorable à la formation de la nouvelle liaison C–C.

```text
          │ plan de l’énolate
          │
  (−) ── Cα ── (+) ··· (+) ── CMe ── I
          │
```

Les signes désignent les phases des lobes opposés de la HO sur Cα et du lobe extérieur de la BV sur CMe.

### Q8.7

> [!INDICATION]
> Placer d’abord les liaisons qui restent dans le plan du cycle C. Regarder ensuite de quel côté de ce plan passent les prolongements du cycle A.

#### Solution

On place le regard de $\mathrm{C^{13}}$ vers $\mathrm{C^{11}}$. L’atome de devant est trigonal. L’atome de derrière est tétraédrique. On part du schéma 3 et de la figure 6, puis on tourne la projection de manière à mettre $\mathrm{C^{10}}$ à 12 h.

Le cycle C supposé plan fait alors apparaître deux liaisons éclipsées à 12 h, celle de $\mathrm{C^{11}}$ vers $\mathrm{C^{10}}$ et celle de $\mathrm{C^{13}}$ vers le carbone portant $\mathrm{O^-}$.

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

La liaison $\mathrm{C^{10}-R^9}$ est orientée du même côté du plan de C que $\mathrm{C^{11}-R^{12}}$, à droite dans cette vue. Les deux lobes du système $\pi$ dessinés sur $\mathrm{C^{13}}$ pointent de part et d’autre de la verticale, vers 3 h et 9 h.

### Q8.8

> [!INDICATION]
> Conserver la direction d’attaque de Q8.6 sur les deux faces de l’énolate. Comparer les groupes qui se trouvent près de chacune des trajectoires.

> [!INDICATION]
> Une fois le côté d’approche choisi, placer le méthyle dans cette direction. Appliquer les règles CIP en gardant l’ordre des autres liaisons du Newman.

#### Solution

L’approche à droite, vers 3 h, amène le méthyle de l’iodure près de $R^{12}$ et de $R^9$, qui sont les deux prolongements du squelette carboné. L’approche à gauche, vers 9 h, croise surtout les hydrogènes en $\mathrm{C^{11}}$ et $\mathrm{C^{10}}$. **L’approche par la gauche est favorisée** dans ce modèle d’encombrement. Le même Newman donne l’état de transition suivant. Le trait pointillé entre le méthyle et le point de Newman figure la liaison en cours de formation sur $\mathrm{C^{13}}$. L’autre trait pointillé représente la liaison en cours de rupture avec I.

```text
             C de l’énolate / C10
                       |
   I ··· CH3 ···       ⊙
                      /|\
                  H11 H13 R12
```

Parmi les trois carbones voisins du nouveau centre, le carbone acyle a la priorité grâce aux oxygènes et à la duplication de l’oxygène du carbonyle. Vient ensuite $\mathrm{C^{11}}$, relié à d’autres carbones, puis le méthyle qui ne porte que des hydrogènes. L’hydrogène de $\mathrm{C^{13}}$ vient en dernier. Avec cet ordre, l’approche à 9 h conduit au **centre $(13S)$** sur l’énantiomère dessiné, le méthyle étant en coin plein dans la projection de la figure 1. L’approche à 3 h conduirait à l’épimère $(13R)$. La figure 1 permet de retrouver la géométrie du produit observé, la suite de la synthèse ne transformant aucune liaison de ce centre.

> [!METHODE]
> Pour attribuer un produit d’addition sur une face, dessiner d’abord les deux géométries de l’état de transition, puis attribuer le centre sur les produits tétraédriques.

### Q8.9

> [!INDICATION]
> Comparer le produit prédit à la géométrie de la lactone dans la sténine de la figure 1. Relever les approximations qui fixent l’orientation des substituants dans la projection.

#### Solution

**Le modèle donne le diastéréoisomère observé** pour l’énantiomère dessiné. Il explique qualitativement une préférence de face. Pour en prévoir l’ampleur, il faudrait comparer les deux barrières d’activation. La principale hypothèse géométrique à réexaminer est la planéité du cycle C, dont seule une partie doit être plane pour assurer la conjugaison de l’énolate. Un plissement peut rapprocher un groupe d’une face ou l’en écarter. La coordination des ions lithium à plusieurs oxygènes, la solvatation et l’agrégation peuvent modifier les conformations accessibles.

## 9 — Fermeture du dernier cycle et aménagement fonctionnel

On conserve le squelette et les configurations de **20**. Sur la chaîne portée par C8, on note C7 le premier carbone et C6 celui de l'alcool primaire de **20**. Après la réaction avec **22**, C5 désigne le nouveau carbone vinylique et C4 celui du nouvel ester. Et désigne l'éthyle et Ph le phényle. Pour suivre cette partie, compter les carbones de la chaîne attachée à C8 et laisser provisoirement de côté le reste de la molécule.

**Rappels de cours.** Une oxydation ménagée de l'alcool primaire mène à un aldéhyde. Une oléfination introduit une liaison C=C à la place de C=O. Une amine et un ester portés par la même molécule peuvent réagir par substitution nucléophile d'acyle lorsque la chaîne permet une cyclisation.

### Q9.1

> [!INDICATION]
> Localiser l'alcool susceptible d'être oxydé. Distinguer les protons liés à un hétéroatome et les protons liés au carbone avec le test à l'eau lourde.

#### Solution

L'oxydation de Swern transforme l'alcool primaire de **20** en aldéhyde. **21 porte donc le fragment C8–CH₂–CHO.** Le signal vers 10 ppm, d'intégration 1 H, correspond à l'hydrogène du groupe formyle. Il est lié à un carbone, ce qui explique l'absence d'échange avec $\mathrm{D_2O}$. Le singulet apparent est compatible avec un couplage vicinal trop faible pour être résolu.

Le carbone terminal de la chaîne reste C6. Le bilan local enlève un hydrogène à C6 et un à l'oxygène de l'alcool. Il convertit C–O en C=O sans changer le compte des carbones.

> [!METHODE]
> Un signal d'un proton carboné très déblindé et persistant après échange au D₂O est un bon indice d'aldéhyde. L'intégration et la réaction subie par le précurseur confortent l'attribution.

### Q9.2

> [!INDICATION]
> Chercher un oxydant usuel des alcools utilisable sans eau, puis comparer avec le comportement d'un oxydant fort en solution aqueuse.

#### Solution

Le chlorochromate de pyridinium (PCC) en solvant organique anhydre permet de convertir l'alcool primaire en aldéhyde. Une oxydation plus poussée, par exemple avec un oxydant chromique en milieu aqueux, peut conduire à **21′**, qui porte le fragment **C8–CH₂–COOH**.

> [!PIEGE]
> Un excellent réactif pour préparer un acide à partir d'un alcool primaire peut être un mauvais choix pour isoler l'aldéhyde intermédiaire. Le contrôle du milieu est aussi important que le choix de l'oxydant.

### Q9.3

> [!INDICATION]
> Ajouter formellement les éléments de l'eau sur la liaison C=O. Examiner ensuite l'état d'oxydation accessible pour le carbone central.

#### Solution

On désigne par $R$ le reste de **21** lié au groupe formyle.

$$\mathrm{R{-}CHO}+\mathrm{H_2O}\rightleftharpoons\mathrm{R{-}CH(OH)_2}$$

Le diol géminé porte encore un hydrogène sur son carbone fonctionnel. L'oxydation d'un de ses groupes alcool donne **l'acide carboxylique 21′**. À mesure que le diol est consommé, l'équilibre d'hydratation le régénère.

Le diol géminé comporte deux groupes OH sur un seul carbone. En oxydant une liaison C–H et l'un des OH, on obtient un carbonyle et l'autre OH reste lié au carbone, d'où le motif carboxylique.

### Q9.4

> [!INDICATION]
> Repérer d'abord le doublet donneur de la phosphine et le carbone du chloroacétate qui porte le groupe partant.

> [!INDICATION]
> Dans le cation obtenu, chercher le proton dont l'arrachement place le doublet sur le carbone le mieux stabilisé.

#### Solution

Le doublet du phosphore de $\mathrm{PPh_3}$ attaque le $\mathrm{CH_2}$ du chloroacétate d'éthyle par substitution nucléophile bimoléculaire. Le départ de $\mathrm{Cl^-}$ donne **22′**, le chlorure de phosphonium.

$$\boxed{\mathrm{[Ph_3P^+{-}CH_2{-}CO_2Et]Cl^-}}$$

Le LDA arrache un proton du $\mathrm{CH_2}$ situé entre le phosphonium et l'ester. Les électrons de C–H restent sur le carbone. On obtient **22**, un **ylure de phosphore** stabilisé par le groupe ester.

$$\boxed{\mathrm{Ph_3P^+{-}CH^-{-}CO_2Et}\leftrightarrow\mathrm{Ph_3P{=}CH{-}CO_2Et}}$$

Le groupe ester stabilise aussi le carbanion par délocalisation du doublet vers son carbonyle.

> [!METHODE]
> Pour écrire les flèches, placer le départ du chlorure lors de la substitution. Lors de la déprotonation, faire revenir le doublet de la liaison C–H vers le carbone.

### Q9.5

> [!INDICATION]
> Conserver le carbone du carbonyle et le carbone nucléophile de l'ylure dans le produit organique.

> [!INDICATION]
> Pour identifier les deux géométries par RMN, repérer les hydrogènes portés par les deux carbones de la nouvelle liaison.

#### Solution

La **réaction de Wittig** remplace le groupe aldéhyde par le fragment alcène de chaîne **C8–CH₂–CH=CH–C(=O)OEt**, avec formation d'oxyde de triphénylphosphine. **23** et **23′** diffèrent par la géométrie de C6=C5 et sont des **diastéréoisomères $E/Z$**. L'ylure stabilisé favorise usuellement $E$, ce qui conduit à proposer $E$ pour le majoritaire **23** et $Z$ pour **23′**. L'attribution expérimentale repose sur le couplage vicinal des hydrogènes vinyliques, plus grand pour $E$ (trans) que pour $Z$ (cis). Les intégrations de signaux résolus donnent le rapport 4:1.

Le carbone C6 de 21 devient l'un des carbones de la double liaison et le carbone nucléophile de 22 devient C5. L'oxygène du carbonyle de 21 est retrouvé dans l'oxyde de triphénylphosphine après fragmentation de l'oxaphosphétane.

> [!PIEGE]
> Le rapport 4:1 renseigne sur les proportions. L'identification de chaque spectre comme $E$ ou $Z$ demande un indice de structure, ici la comparaison des constantes de couplage.

### Q9.6

> [!INDICATION]
> Comparer les nombres d'hydrogènes vinyliques portés par chacun des deux alcènes avant réduction.

> [!INDICATION]
> Sur le système conjugué, suivre les électrons pour les deux sites d'attaque possibles de l'hydrure. Examiner le devenir de l'intermédiaire si l'attaque a lieu sur un ester.

#### Solution

Dans **24**, la chaîne portée par C8 devient **C8–CH₂–CH₂–CH₂–C(=O)OEt**. L'apport net de deux hydrogènes concorde avec $\mathrm{C_{22}H_{33}NO_6}$. Les trois hydrogènes vinyliques restants appartiennent au groupe allyle porté par C9. Le donneur d'hydrure effectue une **addition conjuguée 1,4** sur C6, en position $\beta$ de l'ester. Le déplacement des électrons $\pi$ jusqu'à l'oxygène donne un énolate. La protonation et le retour à la forme carbonylée donnent **24**.

Une addition directe **1,2** sur C4 donnerait, via l'intermédiaire tétraédrique et le départ d'éthanolate, l'aldéhyde insaturé **C8–CH₂–CH=CH–CHO**. Un second transfert d'hydrure sur cet aldéhyde suivi de protonation donnerait **24′**, l'alcool allylique **C8–CH₂–CH=CH–CH₂OH**. Cette voie conserve la géométrie de la liaison C6=C5 du réactif considéré.

Pour la voie 1,4, numéroter le système conjugué en partant de l'oxygène du carbonyle. Le quatrième atome est le carbone $\beta$, C6. Après l'attaque sur C6, la nouvelle liaison C=C de l'énolate se situe entre C4 et C5. La protonation nette à C5 rend les deux anciens carbones vinyliques tétraédriques et chacun porte deux H. Les deux géométries initiales convergent vers le même produit.

> [!METHODE]
> Dans une addition sur un ester, regarder si l'intermédiaire tétraédrique porte un groupe alkoxy partant. Son effondrement régénère un carbonyle, qui peut à son tour être réduit.

### Q9.7

> [!INDICATION]
> Relier la présence du cuivre au site d'attaque d'un donneur d'hydrure sur un système carbonylé conjugué.

#### Solution

Le CuBr forme avec le Red-Al une espèce hydrurante à cuivre(I). Ce donneur d'hydrure plus mou favorise **l'attaque conjuguée en position $\beta$** de l'ester insaturé.

La formulation exacte de l'espèce cuivrée ne découle pas des observations. Le rôle de CuBr s'infère de la préférence de ce système pour le carbone $\beta$ de l'ester conjugué par rapport au carbone du carbonyle.

### Q9.8

> [!INDICATION]
> Faire l'inventaire des carbonyles réductibles de 23 et 23′. Quel degré de sélectivité faut-il pour récupérer le squelette exigé par l'étape suivante ?

#### Solution

**Le remplacement direct par $\mathrm{LiAlH_4}$ compromettrait la chimiosélectivité recherchée.** Le tétrahydruroaluminate de lithium favorise l'attaque directe des carbonyles, avec réduction possible de l'ester en alcool et ouverture réductrice de la lactone. La sélectivité du système Red-Al/CuBr est déterminante ici.

Le test le plus simple consiste à examiner ce que deviendrait l'ester éthylique s'il était réduit. Un alcool terminal ne libérerait pas d'éthanol lors de la fermeture du cycle D et ne fournirait pas son carbonyle. L'expérience donnée établit la sélectivité de la combinaison Red-Al/CuBr à basse température.

### Q9.9

> [!INDICATION]
> Comparer les substituants de l'azote de 24 à ceux de l'exemple proposé dans le schéma 4.

#### Solution

Selon le schéma 4, le groupe $\mathrm{N{-}C(=O)OCH_3}$ de **24** devient **N–H**. **25** est l'amine secondaire libre. Elle conserve la chaîne C8–CH₂–CH₂–CH₂–C(=O)OEt, le groupe allyle sur C9 et le reste du squelette de **24**.

Les deux liaisons de l'azote aux carbones du cycle B subsistent. L'azote retrouve un doublet apte à former la liaison nécessaire au cycle D.

### Q9.10

> [!INDICATION]
> Identifier le nucléophile libéré à l'étape précédente et le groupe carbonylé dont le fragment alcoxy correspond à l'éthanol observé.

> [!INDICATION]
> Compter les chaînons du cycle ainsi accessible. Examiner l'état de protonation du nucléophile quand l'acidité augmente.

#### Solution

**26** est le **lactame à sept chaînons** obtenu en reliant l'azote de **25** au carbone carbonylé C4 de l'ester. Le cycle D suit **N–J–C8–C7–C6–C5–C4–N** et C4 reste carbonylé. L'azote attaque l'ester par son doublet. Des transferts de protons dans l'intermédiaire tétraédrique permettent le départ d'éthanol lors de la reformation de C=O. Il s'agit d'une aminolyse intramoléculaire. Des traces d'acide activent le carbonyle et facilitent le départ du groupe éthoxy sous forme d'éthanol. À acidité élevée, l'amine est protonée en ammonium et perd sa nucléophilie.

Dans le mécanisme catalysé, le doublet de l'amine forme N–C4 pendant que les électrons $\pi$ du carbonyle se déplacent sur O. Après les transferts de proton, le doublet d'O reforme C=O et la liaison C4–OEt se rompt. La perte finale d'un proton rend le lactame neutre et restitue le catalyseur.

> [!METHODE]
> Pour vérifier la taille d'un cycle issu d'une substitution intramoléculaire, compter les atomes le long du chemin préexistant entre le nucléophile et le carbone électrophile, extrémités comprises.

## 10 — Fin de la synthèse

Le groupe allyle porté par C9 est transformé en groupe aldéhyde, puis piégé sous forme de thioacétal. Pour suivre les atomes, repérer le carbone terminal du groupe allyle et le carbone vinylique attaché au reste de la chaîne.

**Rappels de cours.** Une dihydroxylation syn forme deux liaisons C–O du même côté du plan de l'alcène. Le periodate convertit un diol vicinal en deux groupes carbonyle. En milieu acide, un dithiol se condense avec un aldéhyde sur le même principe qu'un diol.

### Q10.1

> [!INDICATION]
> Repérer la double liaison encore présente, puis placer un groupe hydroxyle sur chacun de ses carbones en respectant la géométrie d'addition.

#### Solution

Le tétraoxyde d'osmium forme un ester osmate cyclique par addition **syn** sur l'alcène terminal porté par C9. Après hydrolyse, **26′** porte **C9–CH₂–CH(OH)–CH₂OH**. Le carbone du groupe $\mathrm{CH(OH)}$ devient stéréogène. La face d'addition privilégiée éventuelle est indéterminée avec les données fournies. Les deux épimères envisageables ont le même produit de coupure.

L'osmium et les deux oxygènes s'ajoutent de manière concertée pour donner l'ester osmate. Sur cet alcène terminal, l'un des carbones porteurs de OH reste un CH₂ et l'autre acquiert quatre substituants différents. La relation syn décrit la géométrie de l'addition. La configuration absolue du nouveau carbone dépend de la face attaquée.

### Q10.2

> [!INDICATION]
> Pour chaque carbone du diol, dresser la liste des groupes qui lui restent attachés après coupure.

> [!INDICATION]
> Distinguer les deux rôles du periodate. Confronter le produit attendu à la réaction au dithiol qui suit et à la donnée RMN.

#### Solution

Le periodate forme un ester cyclique avec les deux hydroxyles, puis la liaison entre les deux carbones hydroxylés se rompt et les deux carbonyles se forment. **27** est **l'aldéhyde de fragment C9–CH₂–CHO**, avec libération de méthanal. L'ensemble A–B–C–D et ses configurations restent ceux de **26**. Le signal annoncé vers 12 ppm est atypique pour cet aldéhyde aliphatique, attendu vers 9 à 10 ppm. La coupure du diol et la transformation de **27** en thioacétal sont cohérentes avec le groupe aldéhyde.

Le periodate réoxyde les espèces d'osmium(VI) en osmium(VIII), ce qui régénère $\mathrm{OsO_4}$. Il est aussi consommé par la coupure du diol. L'osmium est catalytique et le periodate doit être apporté en quantité stœchiométrique suffisante pour les deux fonctions d'oxydant, d'où l'excès employé.

Le carbone terminal de la double liaison initiale a deux hydrogènes. Après rupture, ils sont tous deux retrouvés dans le méthanal. Le carbone vinylique intérieur a un substituant carboné et un hydrogène. Il devient le carbone du groupe formyle de 27.

> [!PIEGE]
> Pris isolément, un signal vers 12 ppm ferait envisager un proton acide. Ici, l'identifier à un COOH rendrait incohérente la condensation avec l'éthan-1,2-dithiol. Le bilan des transformations conduit à l'aldéhyde malgré la donnée spectrale atypique.

### Q10.3

> [!INDICATION]
> Choisir une autre réaction qui rompt directement la double liaison. Adapter le traitement final au degré d'oxydation recherché.

#### Solution

Une **ozonolyse de 26 suivie d'un traitement réducteur**, par exemple au sulfure de diméthyle, coupe l'alcène terminal et donne l'aldéhyde **27** et le méthanal.

Le traitement réducteur de l'ozonide arrête la transformation au stade des deux carbonyles. Dans une ozonolyse à traitement oxydant, l'extrémité formyle du produit pourrait être convertie en acide carboxylique.

### Q10.4

> [!INDICATION]
> Transposer l'acétalisation par un diol en remplaçant les deux oxygènes nucléophiles par les soufres.

> [!INDICATION]
> Après l'attaque du premier soufre, activer le groupe qui peut partir sous forme d'eau, puis suivre la fermeture intramoléculaire.

#### Solution

**28** est le **thioacétal cyclique** de l'aldéhyde de **27**. Son cycle 1,3-dithiolane suit **Cf–S–CH₂–CH₂–S–Cf**. Le carbone Cf, ancien carbone du formyle, porte encore H et le fragment C9–CH₂–.

L'acide protonne l'oxygène de l'aldéhyde. Un soufre du dithiol attaque le carbone carbonylé, puis un transfert de proton donne l'hémithioacétal. La protonation de son OH suivie du départ d'eau donne un intermédiaire électrophile stabilisé par le soufre. Le second groupe SH attaque intramoléculairement ce carbone. Une déprotonation donne **28** et régénère le catalyseur acide.

Le premier soufre reste lié à Cf après la déshydratation. Il peut stabiliser le centre électrophile par don de doublet. Le second soufre se trouve sur la même chaîne, ce qui permet la fermeture en cinq chaînons. Le second groupe C–S du produit remplace donc le C–O de l'hémithioacétal.

### Q10.5

> [!INDICATION]
> Revenir à la toute première étape créant des centres stéréogènes. Vérifier si un des deux parcours images l'un de l'autre peut être favorisé.

#### Solution

Les précurseurs de la cycloaddition initiale sont achiraux et ses deux voies images l'une de l'autre sont équiprobables. **Un seul diastéréoisomère relatif peut donc être présent sous forme de deux énantiomères en quantités égales.** Les transformations ultérieures, en l'absence d'étape énantiosélective ou de dédoublement signalé, conduisent à la **sténine racémique**. Les pouvoirs rotatoires opposés des deux énantiomères se compensent, de sorte que **l'échantillon n'a pas d'activité optique nette**.

> [!PIEGE]
> La pureté diastéréoisomérique mesurée par RMN dans un solvant achiral est compatible avec un racémate. C'est l'excès énantiomérique qui commande ici l'activité optique de l'échantillon.

### Q10.6

> [!INDICATION]
> Suivre seulement la suite de composés qui part de 1 et aboutit à la sténine. Lorsqu'un rendement couvre une séquence d'étapes, compter un seul facteur.

#### Solution

On multiplie les rendements des étapes ou des séquences de la voie de synthèse. En regroupant les facteurs jusqu'à **11**, de **11** à **20**, puis de **20** à la sténine, on obtient

$$\eta_{1\text{ à }11}=0{,}85\times0{,}67\times0{,}87\times0{,}94^3\times0{,}83$$

$$\eta_{11\text{ à }20}=0{,}91\times1\times0{,}99\times0{,}65\times0{,}87$$

$$\eta_{20\text{ à la sténine}}=0{,}91\times0{,}85^2\times0{,}94\times0{,}91\times0{,}75$$

$$\eta_{\mathrm{total}}=\eta_{1\text{ à }11}\,\eta_{11\text{ à }20}\,\eta_{20\text{ à la sténine}}$$

$$\boxed{\eta_{\mathrm{total}}\simeq 7{,}3\,\%}$$

Le rendement global est faible par cumul des pertes sur une longue séquence linéaire. L'iodolactonisation modèle **12 → 13** est extérieure à cette séquence.

Le rendement de **15 → 16** vaut 1 et le rendement du couple **20 → 23/23′** s'emploie pour le mélange entier, puisque les deux constituants mènent à **24**. Le rapport 4:1 n'introduit donc aucun facteur. La baisse du rendement est particulièrement sensible aux transformations **3 → 4** (67 %) et **17 → 18** (65 %).

## Bilan

- **Passer d'une chaîne au modèle statistique.** Comparer les échelles $Na$ et $a\sqrt N$, puis distinguer une masse de probabilité sur le réseau et une densité continue. Savoir retrouver le moment du carré de la distance par addition des variances ou par intégration radiale.
- **Relier taille et thermodynamique.** Passer du nombre de conformations à l'entropie, puis écrire le potentiel à minimiser. Dans le modèle de Flory, les puissances de la taille dans les deux contributions donnent le comportement d'échelle. Revoir Q4.1.3 et Q4.2.3 pour transposer cette méthode.
- **Exploiter une mesure colligative.** Égaler les potentiels du solvant de part et d'autre d'une membrane, établir la loi à dilution infinie, puis lire la pente et l'ordonnée à l'origine quand la concentration est massique. Q5.1.2 et Q5.3.1 font travailler ces deux étapes.
- **Suivre la formation d'un cycle.** Marquer l'atome nucléophile et l'atome électrophile, compter les chaînons sur le chemin préexistant et vérifier la géométrie d'approche. Q7.3, Q7.4 et Q9.10 illustrent respectivement l'attaque anti, l'élimination anti et l'aminolyse d'un ester.
- **Interpréter la stéréochimie et les spectres avec le mécanisme.** Q8.7 et Q8.8 relient une projection de Newman à la sélection d'une face. Q9.5 utilise les constantes de couplage et Q10.2 confronte une donnée RMN au devenir des atomes. Le rendement global est le produit des rendements de séquences.
