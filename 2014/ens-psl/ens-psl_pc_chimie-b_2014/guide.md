# ENS-PSL PC — Chimie B 2014 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure six heures, sans calculatrice. La première partie suit la synthèse stéréocontrôlée du trichodermatide A, depuis l’acide tartrique jusqu’aux trois oxydations du polycycle. La seconde partie étudie la diffusion couplée à la réaction chimique dans quatre situations largement indépendantes, dont un système oscillant et la propagation d’un front.

Commencer par repérer les quatre études indépendantes de la seconde partie. Ce repérage permet de revenir plus tard aux mécanismes organiques qui demandent de dessiner plusieurs intermédiaires.

| Zone | Notions mobilisées | Questions accessibles pour amorcer le travail |
| --- | --- | --- |
| 1.1 | Chiralité, acétalisation, réduction d’ester, organomagnésiens, RMN | Relier la symétrie à la rotation optique, identifier le rôle de la protection et attribuer les signaux. |
| 1.2 à 1.3 | Énolates, addition conjuguée, cétalisation, stéréosélectivité, oxydations | Écrire les bilans, repérer les centres électrophiles et suivre les atomes du polycycle. |
| 2.1 | Lois de Fick, symétrie sphérique, état quasi stationnaire | Calculer un gradient, distinguer flux et débit, exploiter les limites de la loi de vitesse. |
| 2.2 à 2.3 | Stœchiométrie, stabilité, front de concentration, micelles et modes de transport | Commencer par les bilans locaux et les questions expérimentales, puis reprendre les calculs de linéarisation et de transformation. |

Les questions de mécanisme demandent du temps pour établir les Lewis et suivre les charges. Dans la partie mathématique, les applications numériques se calculent à la main avec les constantes arrondies données. En cas de blocage, lire une indication puis reprendre le calcul ou le dessin avant d’ouvrir la solution.

## Partie 1 — Synthèse stéréocontrôlée du Trichodermatide A

Réunir sur le brouillon les numéros des atomes qui seront conservés du début à la fin du polycycle. Pour les questions étoilées, accompagner chaque mouvement de doublet de l’état des charges et des liaisons après l’acte.

## 1.1 — Transformation de l’acide tartrique en aldéhyde chiral

**Rappels de cours.** Une protection de diol par un acétal est une transformation réversible catalysée par un acide. Un organomagnésien est à la fois nucléophile et fortement basique, ce qui explique l’attention portée aux hydroxyles et à l’eau. En RMN, le déplacement, l’intégration et le couplage donnent trois renseignements distincts.

Dans les mécanismes, chaque paire de points représente un doublet non liant. Les lettres qui remplacent des fragments du squelette désignent des groupes spectateurs dont la connectivité reste inchangée. $\mathrm{Me}$ désigne le méthyle.

### Q1.1.1

> [!INDICATION]
> Placer les deux centres sur une même chaîne en projection de Fischer. Examiner ce qui arrive lorsqu’on échange les extrémités identiques.

> [!INDICATION]
> Pour chaque dessin, comparer la molécule à son image dans un miroir, puis relier ce test à la rotation optique.

#### Solution

Les carbones 2 et 3 sont chacun liés à quatre groupes différents. Les configurations $(2R,3R)$ et $(2S,3S)$ sont images l’une de l’autre dans un miroir et non superposables. Pures et observées dans les mêmes conditions, elles font tourner le plan de polarisation de la lumière d’angles opposés. Le signe de la rotation se mesure expérimentalement.

En projection de Fischer, chaîne verticale et groupes carboxyle aux extrémités, les deux $\mathrm{OH}$ du troisième stéréoisomère sont du même côté. Le miroir horizontal de cette projection échange les deux moitiés identiques. Les désignations $(2R,3S)$ et $(2S,3R)$ décrivent ainsi la même molécule. **Cette forme méso est achirale et optiquement inactive.**

> [!METHODE]
> En Fischer, les branches horizontales viennent vers le lecteur. Pour établir la chiralité d’une molécule à plusieurs centres, rechercher aussi une symétrie de l’ensemble du squelette.

> [!PIEGE]
> La présence de deux centres stéréogènes ne suffit pas à établir la chiralité. Le signe de la rotation dépasse ce que donnent les règles de priorité CIP.

### Q1.1.2

> [!INDICATION]
> Comparer l’aptitude à partir d’un groupe méthoxy neutre et de l’espèce issue de sa protonation.

#### Solution

**L’APTS est un catalyseur acide.** Il protonne un oxygène méthoxy du 2,2-diméthoxypropane et prépare le départ de méthanol. Le proton est régénéré en fin de cycle. Sans catalyse acide, le départ d’un ion méthanolate à partir de l’acétal neutre est très défavorable et la réaction est négligeable dans les conditions de l’expérience.

> [!METHODE]
> Repérer le proton au début et à la fin du mécanisme. Son retour dans le bilan est le critère qui établit ici la catalyse.

### Q1.1.3

> [!INDICATION]
> Repérer les deux liaisons au carbone central du 2,2-diméthoxypropane qui peuvent être remplacées par des liaisons aux oxygènes du tartrate.

> [!INDICATION]
> Après la première substitution, choisir la protonation qui active le groupe partant restant. Compter les atomes du cycle avant de tracer la deuxième attaque.

#### Solution

$$
\boxed{\mathbf{[2]}+\mathrm{Me_2C(OMe)_2}\rightleftharpoons\mathbf{[3]}+2\,\mathrm{MeOH}}
$$

**[3] est le 2,2-diméthyl-1,3-dioxolane-4,5-dicarboxylate de diméthyle**, de cycle $\mathrm{CMe_2}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{CH(CO_2Me)-CH(CO_2Me)}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}$ refermé sur $\mathrm{CMe_2}$. Les deux groupes $\mathrm{CO_2Me}$ sont trans, avec conservation de la géométrie des deux centres de [2]. Dans le groupe ester $\mathrm{CO_2Me}$, l’oxygène carbonylé et l’oxygène méthoxy portent chacun deux doublets.

1. Un doublet d’un oxygène méthoxy capte un proton. Le dérivé $\mathrm{Me_2C}(-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{Me})(-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}(\mathrm{H})-\mathrm{Me})$ perd $\mathrm{H}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{Me}$ par rupture de la liaison entre le carbone acétalique et l’oxygène protoné. L’ion obtenu est un oxocarbenium.

   $$
   \mathrm{Me_2C^{+}}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{Me}\longleftrightarrow\mathrm{Me_2C}=\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}-\mathrm{Me}
   $$

2. Un doublet de l’un des oxygènes d’alcool du tartrate attaque le carbone de cet ion. Dans la forme oxonium, le doublet $\pi$ de la liaison double retourne sur l’oxygène méthoxy. On obtient $\mathrm{Me_2C}(-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{Me})(-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}(\mathrm H)-\mathrm{R})$, où $\mathrm{R}$ est le fragment tartrique qui porte encore le second alcool. La déprotonation de cet oxonium donne l’acétal mixte neutre.
3. La protonation du méthoxy restant, suivie de la rupture de la liaison carbone–oxygène correspondante, libère une deuxième molécule de méthanol. Le cation $\mathrm{Me_2C^{+}}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm R$ est stabilisé par la forme $\mathrm{Me_2C}=\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}-\mathrm R$. Le second oxygène d’alcool du même tartrate attaque ce carbone, avec retour du doublet $\pi$ sur l’oxygène déjà lié. L’oxonium cyclique porte un motif $\mathrm{CMe_2}-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}(\mathrm H)-\mathrm{CH}$ sur la liaison nouvellement créée. Sa déprotonation restitue le catalyseur et donne [3].

> [!METHODE]
> Sur le brouillon, entourer l’atome commun aux deux méthoxy et suivre séparément chacun des deux oxygènes du diol. À la fin, vérifier que seuls les liens aux oxygènes ont changé et que les configurations du squelette sont préservées.

> [!PIEGE]
> Un oxygène déjà lié par trois liaisons simples porte une charge positive et un seul doublet. Vérifier cette charge après chaque attaque avant de passer à la déprotonation.

### Q1.1.4

> [!INDICATION]
> Écrire le rapport molaire imposé par le bilan, puis le comparer au rapport des quantités introduites.

#### Solution

L’équation requiert une mole de 2,2-diméthoxypropane par mole de [2]. Pour cet acétal, le nombre d’équivalents introduits vaut

$$
n_{\text{équiv}}=\frac{n(\text{2,2-diméthoxypropane})}{n(\mathbf{[2]})}
$$

$$
n_{\text{équiv}}=\frac{340}{112}
$$

$$
\boxed{n_{\text{équiv}}\simeq 3{,}0}
$$

Le 2,2-diméthoxypropane est en excès pour déplacer l’équilibre de transacétalisation vers [3]. L’APTS, introduit à environ $0{,}47\,\%$ molaire, est catalytique.

> [!METHODE]
> Le rendement d’une transformation réversible peut être modifié par le quotient réactionnel. Le catalyseur intervient dans les vitesses des deux sens et ne change pas la constante d’équilibre.

### Q1.1.5

> [!INDICATION]
> Suivre les hydroxyles du tartrate et les comparer aux hydroxyles qui apparaissent après réduction. Identifier lesquels doivent ensuite réagir.

#### Solution

**[2] → [3] protège les deux hydroxyles du tartrate par un acétonide cyclique.** La réduction des esters crée ensuite deux alcools primaires que l’on peut tosyler sélectivement. La protection empêche également les hydroxyles initiaux de protoner les organomagnésiens utilisés par la suite.

> [!METHODE]
> Dans une stratégie de protection, repérer ensemble l’étape de masquage, les transformations rendues sélectives et l’étape où le groupe protégé sera de nouveau nécessaire.

### Q1.1.6

> [!INDICATION]
> Identifier le dérivé d’acide présent dans [3] et comparer la gamme usuelle de fonctions réduites par les deux donneurs d’hydrure.

#### Solution

**On choisit $\mathrm{LiAlH_4}$.** Il réduit les deux esters méthyliques en alcools primaires. Dans les conditions usuelles, $\mathrm{NaBH_4}$ permet surtout de réduire les aldéhydes et les cétones et est insuffisamment réactif vis-à-vis de ces esters.

> [!METHODE]
> Un ester comporte un oxygène alkoxy dont le doublet contribue à la conjugaison avec le carbonyle. Ce caractère diminue l’électrophilie du carbone par rapport à celle d’un aldéhyde.

### Q1.1.7

> [!INDICATION]
> Traiter un groupe ester à la fois. Après l’attaque de l’hydrure, identifier le groupe qui part du carbone tétraédrique.

> [!INDICATION]
> Quand la liaison carbonyle s’est reformée, comparer la réactivité de l’intermédiaire à celle de l’ester initial.

#### Solution

Le mécanisme s’applique aux deux groupes $\mathrm{R-C}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{Me}$, où $\mathrm R$ désigne le reste du squelette. Les formes ci-dessous représentent les sites organiques, les oxygènes anioniques pouvant rester coordonnés à l’aluminium.

1. Le doublet d’une liaison $\mathrm{Al-H}$ est transféré au carbone carbonylé. Le doublet $\pi$ est déplacé sur l’oxygène, ce qui donne $\mathrm{R-CH}(-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}})(-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{Me})$.
2. Un doublet de l’oxygène anionique rétablit la liaison $\pi$. La liaison au méthoxy se rompt vers son oxygène, libérant le groupe méthanolate $\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}-\mathrm{Me}$ sous forme complexée. On passe par l’aldéhyde $\mathrm{R-CH}=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}$.
3. Un nouveau transfert d’hydrure à cet aldéhyde donne $\mathrm{R-CH_2}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}$ par déplacement du doublet $\pi$ vers l’oxygène. Lors du traitement aqueux final, la protonation des alcoolates libère $\mathrm{R-CH_2}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H$.

**Les deux groupes $\mathrm{CO_2Me}$ deviennent des $\mathrm{CH_2OH}$ dans [4], et l’acétonide reste en place.**

> [!METHODE]
> Prévoir deux transferts d’hydrure par fonction ester. Le traitement aqueux se place après ces transferts, lorsque sa fonction est de libérer les alcools à partir des espèces liées à l’aluminium.

> [!PIEGE]
> Dessiner une flèche depuis la liaison aluminium–hydrogène. L’hydrure libre est une représentation formelle du transfert.

### Q1.1.8

> [!INDICATION]
> Identifier le carbone du pentyle qui doit porter la liaison au magnésium. Déduire l’halogénure de départ et examiner les propriétés nécessaires du solvant.

> [!INDICATION]
> Une fois le montage lancé, expliquer comment maîtriser l’exothermie et quelles espèces doivent être exclues du milieu.

#### Solution

**On prépare le bromure de n-pentylmagnésium par insertion du magnésium dans le 1-bromopentane.**

$$
\mathrm{CH_3(CH_2)_4Br}+\mathrm{Mg}\longrightarrow\mathrm{CH_3(CH_2)_4MgBr}
$$

On utilise des copeaux de magnésium et un éther anhydre, par exemple l’éther diéthylique ou le THF. Le solvant donneur se coordonne au magnésium et solubilise l’organomagnésien. La verrerie sèche, équipée d’un réfrigérant, est maintenue sous atmosphère inerte sèche. Une petite fraction du bromure en solution amorce la réaction avec le magnésium, éventuellement activé. Une fois le démarrage constaté, on ajoute le reste progressivement sous agitation pour maîtriser l’exothermie puis on poursuit jusqu’à consommation du bromure.

Toute introduction d’eau, d’alcool ou d’un autre donneur de proton consommerait le réactif en formant du pentane. On écarte également le dioxygène et le dioxyde de carbone. La solution obtenue est utilisée sous atmosphère inerte.

> [!METHODE]
> Un protocole se rédige dans l’ordre de manipulation. Indiquer la charge initiale, l’addition du réactif lorsque l’amorçage est confirmé, puis la conservation ou l’emploi de l’organomagnésien.

### Q1.1.9

> [!INDICATION]
> Comparer la réactivité de [5] et de [6] vis-à-vis d’une nouvelle substitution. Quel substrat le nucléophile trouve-t-il surtout en solution ?

#### Solution

**L’excès de ditosylate favorise la monosubstitution.** La première substitution donne [6], qui possède encore un groupe tosylate susceptible de réagir. Les cinq équivalents de [5] par rapport au réactif de Grignard maintiennent une concentration élevée de [5] et réduisent la probabilité d’une seconde substitution sur [6]. Le rendement de $51\,\%$ correspond à environ $1{,}0\,\mathrm{mmol}$ de [6] pour $2\,\mathrm{mmol}$ de réactif limitant.

> [!METHODE]
> Le rendement et la sélectivité se discutent avec des dénominateurs différents. Ici, le rendement est rapporté au réactif de Grignard, tandis que la sélectivité concerne la répartition entre produits mono- et disubstitués.

### Q1.1.10

> [!INDICATION]
> Repartir de la définition expérimentale du pouvoir rotatoire spécifique et écrire les unités du numérateur et des deux facteurs du dénominateur.

#### Solution

**$D$ désigne la raie D du sodium** (longueur d’onde voisine de $589\,\mathrm{nm}$), **et l’exposant $20$ la température en degrés Celsius**. Le pouvoir rotatoire spécifique est défini par

$$
[\alpha]_{D}^{20}=\frac{\alpha_{\mathrm{mes}}}{\ell c}
$$

Avec $\ell$ en décimètres et la concentration massique $c$ en $\mathrm{g\,mL^{-1}}$, son unité est **$\mathrm{^{\circ}\,dm^{-1}\,mL\,g^{-1}}$**.

> [!METHODE]
> Indiquer ensemble la convention de longueur de cuve et celle de concentration. Un changement d’unité de concentration change la valeur numérique du pouvoir rotatoire spécifique.

### Q1.1.11

> [!INDICATION]
> Mettre côte à côte les deux conditions expérimentales et relever les paramètres qui diffèrent. Envisager ensuite les incertitudes de mesure.

#### Solution

**La température et la concentration diffèrent entre les deux mesures**, même si le solvant et la longueur d’onde sont identiques. Le pouvoir rotatoire spécifique peut dépendre de ces conditions. Les incertitudes sur l’angle et la concentration, ainsi qu’un éventuel écart de pureté chimique ou énantiomérique, peuvent aussi contribuer à la différence.

> [!PIEGE]
> La différence entre deux rotations mesurées sous des conditions distinctes ne permet pas, à elle seule, de calculer un excès énantiomérique.

### Q1.1.12

> [!INDICATION]
> Imaginer la substitution de chacun des deux méthyles par un groupe isotopiquement marqué. Comparer les espèces obtenues.

#### Solution

Les deux méthyles sont portés par le carbone acétalique. Remplacer l’un ou l’autre par un méthyle marqué donnerait deux diastéréoisomères, puisque [7] contient déjà des centres stéréogènes. **Les deux méthyles sont donc diastéréotopiques.** Chaque méthyle compte pour trois protons et donne un singulet en l’absence de couplage résolu, le carbone acétalique ne portant aucun hydrogène.

> [!METHODE]
> Le test de remplacement détermine si des groupes sont homotopiques, énantiotopiques ou diastéréotopiques. Dans un solvant achiral, des groupes diastéréotopiques peuvent avoir des déplacements chimiques différents.

### Q1.1.13

> [!INDICATION]
> Identifier l’espèce qui entre, le groupe qui sort et le carbone auquel les deux sont successivement liés.

#### Solution

L’iodure remplace le groupe tosylate sur le carbone primaire du substituant $\mathrm{-CH_2OTs}$.

$$
\boxed{\mathbf{[6]}+\mathrm{NaI}\longrightarrow\mathbf{[7]}+\mathrm{NaOTs}}
$$

**C’est une substitution nucléophile aliphatique, de type $\mathrm{S_N2}$.**

> [!METHODE]
> Pour vérifier l’équation moléculaire, traiter le cation sodium comme un spectateur qui accompagne successivement les deux anions.

### Q1.1.14

> [!INDICATION]
> Dessiner la liaison à rompre et l’orientation qui permet au doublet de l’iodure de l’attaquer. Comparer la solvatation d’un cation et d’un anion dans le DMF.

#### Solution

Dans [6], le site réactif est $\mathrm{R-CH_2}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})_2-\mathrm{Ar}$, avec $\mathrm{Ar}$ le groupe $p$-tolyle. Un doublet de $\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{I}\!:}}^{-}}$ attaque par l’arrière le carbone du $\mathrm{CH_2}$. Simultanément, le doublet de la liaison $\mathrm{C-O}$ se déplace sur l’oxygène. Il se forme $\mathrm{R-CH_2}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{I}}}}$ et l’ion tosylate. La charge de ce dernier se répartit par mésomérie entre les trois oxygènes du sulfonate.

$$
\mathrm{Ar-S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}^{(1)})(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}^{(2)})-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}^{(3)}
$$

$$
\mathrm{Ar-S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}^{(1)})(-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}^{(2)})=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}^{(3)}
$$

$$
\mathrm{Ar-S}(-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}^{(1)})(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}^{(2)})=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}^{(3)}
$$

**L’étape est concertée et bimoléculaire.** Elle implique une inversion géométrique au carbone attaqué, qui est ici un $\mathrm{CH_2}$, et conserve les centres stéréogènes du cycle. Le DMF, polaire aprotique, dissout le sel et solvate le cation sodium. L’anion iodure reste disponible pour l’attaque, car le solvant ne lui donne pas de liaison hydrogène.

> [!METHODE]
> Pour reconnaître une substitution concertée, suivre les deux flèches au cours du même acte. L’état de transition comporte la liaison entrante et la liaison sortante partiellement formées.

> [!PIEGE]
> L’inversion décrit la géométrie au site de substitution. Ici, l’absence de quatre substituants distincts sur ce carbone empêche d’y définir un descripteur de configuration.

### Q1.1.15

> [!INDICATION]
> Comparer la température d’ébullition du bromoéthène à celle du laboratoire, puis demander quelle température du réfrigérant permettrait réellement de le condenser.

#### Solution

À pression atmosphérique, le bromoéthène bout à $15{,}7\,^{\circ}\mathrm C$. À température ambiante, et davantage lors de l’amorçage exothermique, il peut s’échapper du montage. **Un réfrigérant alimenté par un fluide maintenu nettement au-dessous de $15{,}7\,^{\circ}\mathrm C$ permet de le condenser et de le renvoyer vers le milieu.** L’addition peut se faire en solution froide dans le THF anhydre, avec un montage sous gaz inerte et à pression contrôlée.

> [!METHODE]
> L’efficacité d’un montage à reflux dépend de la température du fluide de refroidissement face à la volatilité de l’espèce à récupérer. Pour l’amorçage, il faut aussi considérer la chaleur dégagée.

### Q1.1.16

> [!INDICATION]
> Diviser [8] en trois zones, acétonide, substituant insaturé et chaîne aliphatique. Attribuer d’abord les déplacements les plus grands.

> [!INDICATION]
> Utiliser les intégrations pour séparer le méthylène allylique, le premier méthylène de la chaîne saturée et les autres méthylènes.

#### Solution

Le dessin de [8] montre un acétonide portant une chaîne n-hexyle et un substituant allyle $\mathrm{-CH_2-CH{=}CH_2}$.

| $\delta$ (ppm) | Signal | Attribution |
| --- | --- | --- |
| 5,84 | m, 1 H | Proton du $\mathrm{CH}$ vinylique interne. |
| 5,10 | m, 2 H | Deux protons vinyliques terminaux du $\mathrm{{=}CH_2}$. |
| 3,64 | m, 2 H | Deux protons des carbones $\mathrm{CH-O}$ de l’acétonide. |
| 2,31 | m, 2 H | $\mathrm{CH_2}$ allylique entre l’acétonide et la double liaison. |
| 1,52 | m, 2 H | Premier $\mathrm{CH_2}$ de la chaîne hexyle, lié à un carbone oxygéné du cycle. |
| 1,37 | s, 6 H | Deux méthyles du carbone acétalique, de signaux superposés ou non résolus. |
| 1,28 | m, 8 H | Quatre autres $\mathrm{CH_2}$ de la chaîne hexyle. |
| 0,88 | t, 3 H | Méthyle terminal de la chaîne hexyle, couplé au $\mathrm{CH_2}$ voisin. |

> [!METHODE]
> Faire la somme des intégrations après l’attribution. Les protons d’un alcène terminal peuvent avoir des couplages différents, et un même multiplet expérimental peut contenir plusieurs signaux proches.

> [!PIEGE]
> Un singulet de six protons peut résulter de la coïncidence de deux singulets. L’égalité apparente des déplacements ne démontre pas une symétrie de la molécule.

### Q1.1.17

> [!INDICATION]
> Répartir les électrons de valence en respectant l’octet. Utiliser le nombre de domaines de l’atome central pour décider si les deux dipôles de liaison se compensent.

#### Solution

Les 18 électrons de valence donnent deux formes limites principales.

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}\longleftrightarrow\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}
$$

Les deux liaisons entre oxygènes sont équivalentes par mésomérie. Le doublet libre de l’oxygène central donne le type $\mathrm{AX_2E}$ et donc une molécule coudée. **Les deux dipôles de liaison ont une résultante non nulle sur la bissectrice**, de sorte que la symétrie est compatible avec un moment de $0{,}49\,\mathrm D$.

> [!METHODE]
> Lorsque les formes mésomères sont équivalentes, raisonner sur leur hybride. En VSEPR, une liaison double n’occupe qu’un domaine de répulsion.

### Q1.1.18

> [!INDICATION]
> Couper la double liaison de [8] sur le papier et donner une liaison à un oxygène à chacun des deux carbones. Examiner ensuite le rôle du traitement final sur les liaisons oxygène–oxygène.

#### Solution

Le carbone terminal du motif $\mathrm{-CH_2-CH{=}CH_2}$ donne **le méthanal $\mathrm{H_2C{=}O}$**. Le carbone vinylique interne donne l’aldéhyde [9]. Le diméthylsulfure réduit les intermédiaires peroxydiques, notamment l’ozonide, en composés carbonylés. Il est oxydé en diméthylsulfoxyde. Ce traitement réducteur permet d’isoler les aldéhydes sans poursuivre leur oxydation en acides.

> [!METHODE]
> En ozonolyse suivie d’un traitement réducteur, chaque carbone de l’alcène conserve ses substituants initiaux dans le composé carbonylé formé. Le carbone du réactif soufré n’entre dans aucun des deux aldéhydes.

### Q1.1.19

> [!INDICATION]
> Identifier le produit accessible par oxydation d’un aldéhyde et l’oxydant présent lors d’une conservation ordinaire.

#### Solution

**Les aldéhydes s’oxydent souvent à l’air en acides carboxyliques.** Les utiliser rapidement permet de limiter cette autoxydation.

> [!METHODE]
> Dans un raisonnement de synthèse, la stabilité de l’intermédiaire guide le choix de l’isoler longtemps ou de l’engager rapidement dans l’étape suivante.

## 1.2 — Formation du système pentacyclique

**Rappels de cours.** Écrire une forme de Lewis chargée localisée pour amorcer les flèches d’un énolate, puis vérifier que les autres formes limites sont accessibles. Pour reconnaître l’addition conjuguée et l’élimination, conserver des repères distincts sur le carbone de la dione et sur celui de l’aldéhyde.

Dans cette section, $\mathrm R$ désigne le fragment acétonide–$\mathrm{CH_2}$ de [9], de façon que l’aldéhyde s’écrive $\mathrm{R-CHO}$. On repère la séquence centrale de chaque dione par $C_a$, $C_b$, $C_c$, avec $C_b$ entre les deux carbonyles. Les trois autres carbones du cycle relient $C_a$ à $C_c$.

### Q1.2.1

> [!INDICATION]
> Compter dans [11] les fragments provenant de la cyclohexanedione. Comparer le nombre d’oxygènes dans le produit et dans les réactifs.

#### Solution

[11] porte deux fragments issus de la dione [10], liés à l’ancien carbone carbonylé de [9]. La première incorporation élimine une molécule d’eau. La seconde a lieu par addition conjuguée.

$$
\boxed{\mathbf{[9]}+2\,\mathbf{[10]}\longrightarrow\mathbf{[11]}+\mathrm{H_2O}}
$$

**La pipéridine est un catalyseur basique.** Elle engendre le nucléophile dérivé de [10] par déprotonation et intervient dans les transferts de protons.

> [!METHODE]
> Pour un bilan de condensation, suivre d’abord le squelette carboné. Le bilan en oxygène et hydrogène permet ensuite d’identifier la petite molécule éliminée.

### Q1.2.2

> [!INDICATION]
> Écrire les deux couples acide–base du sujet. Pour le transfert, soustraire le pKa du donneur de celui de l’acide formé.

#### Solution

En notant $\mathrm{Pip}$ la pipéridine, $\mathrm{DH}$ la dione [10] et $\mathrm{D^-}$ sa base conjuguée, on a

$$
\boxed{\mathrm{Pip}+\mathrm{DH}\rightleftharpoons\mathrm{PipH^+}+\mathrm{D^-}}
$$

$$
K=10^{pK_a(\mathrm{PipH^+})-pK_a(\mathrm{DH})}
$$

La différence de $pK_a$ vaut $5{,}9$ et rend la déprotonation très favorable d’après les données.

> [!METHODE]
> L’équilibre de transfert favorise les plus faibles acide et base. La différence des pKa traduit quantitativement ce déplacement dans le modèle de l’énoncé.

### Q1.2.3

> [!INDICATION]
> Repérer la liaison C–H dont la rupture laisse un doublet à proximité de deux liaisons carbonyle. Déplacer ce doublet dans les deux directions.

#### Solution

Le proton prélevé est porté par $C_b$, entre les deux carbonyles. **La charge de l’anion est délocalisée sur les deux oxygènes et sur $C_b$.**

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_a-\overset{\cdot\cdot}{\mathrm{CH}}{}_b^{-}-C_c=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}
$$

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}-C_a=\mathrm{CH}_b-C_c=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}
$$

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_a-\mathrm{CH}_b=C_c-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}
$$

Les formes oxygénées stabilisent particulièrement l’anion, car l’oxygène est plus électronégatif que le carbone.

> [!METHODE]
> Entre deux formes limites, seuls les électrons bougent. Pour passer d’un énol à une cétone, il faut en revanche transférer un proton en plus du déplacement des liaisons.

### Q1.2.4

> [!INDICATION]
> Employer une forme de la base conjuguée où le site attaquant porte un doublet carboné. Repérer l’atome qui reçoit le doublet de la liaison π de l’aldéhyde.

#### Solution

Dans la forme à charge carbonée de l’énolate, le doublet de $C_b$ attaque le carbone de $\mathrm{R-CH}=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}$. Le doublet $\pi$ du carbonyle se déplace vers l’oxygène. Le cycle de la dione retrouve deux carbonyles et porte en $C_b$ le fragment de l’aldéhyde. **[Int1] est l’alcoolate d’addition.**

$$
\boxed{\mathbf{[Int1]}:\;\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_a-\mathrm{CH}_b\big(-\mathrm{CH(R)}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}\big)-C_c=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}}
$$

> [!METHODE]
> Tracer d’abord la nouvelle liaison carbone–carbone. Vérifier ensuite que l’oxygène de l’aldéhyde, qui a reçu les électrons π, possède le nombre de doublets correspondant à sa charge.

### Q1.2.5

> [!INDICATION]
> Repartir de l’alcoolate, effectuer les deux transferts de protons donnés, puis localiser la charge sur l’atome adjacent au groupe partant.

> [!INDICATION]
> Vérifier lequel des événements, déprotonation ou départ du groupe hydroxy, est demandé à l’étape 4. Cela détermine la classification de l’élimination.

#### Solution

Après protonation de [Int1] sur l’oxygène puis déprotonation du carbone $C_b$, l’intermédiaire porte $\mathrm{-CH(R)}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{H}$ et présente les trois formes principales suivantes.

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_a-\mathord{\overset{\cdot\cdot}{\mathrm C}^{-}}_b\big(-\mathrm{CH(R)}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H\big)-C_c=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}
$$

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}-C_a=C_b\big(-\mathrm{CH(R)}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H\big)-C_c=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}
$$

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_a-C_b\big(-\mathrm{CH(R)}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H\big)=C_c-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}
$$

Le doublet sur $C_b$ forme la liaison $\pi$ exocyclique et la liaison de l’ancien carbone aldéhydique au groupe hydroxy se rompt vers l’oxygène. Le groupe partant est $\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}-\mathrm H$.

$$
\boxed{\mathbf{[Int2]}:\;\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_a-C_b\big(=\mathrm{CH(R)}\big)-C_c=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}}
$$

**C’est une élimination $\mathrm{E1cB}$**, par la base conjuguée formée avant le départ du groupe hydroxy.

> [!METHODE]
> Dans une crotonisation, la formation du système conjugué favorise la déshydratation. Le bilan global élimine de l’eau même si l’acte de rupture expulse un ion hydroxyde.

### Q1.2.6

> [!INDICATION]
> Pour chaque carbonyle de [Int2], repérer la double liaison à laquelle il est conjugué. Écrire une forme qui révèle la polarité de son carbone éloigné.

> [!INDICATION]
> Utiliser le produit [11] pour retrouver la liaison concernée par la seconde addition de la dione.

#### Solution

Les deux carbones carbonylés sont électrophiles. Le carbone vinylique exocyclique $\mathrm{CH(R)}$ l’est aussi, car il est en position $\beta$ des deux systèmes carbonylés conjugués. Une des formes qui le montrent est

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}-C_a=C_b\big(-\mathrm{CH(R)}^+\big)-C_c=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}
$$

La forme symétrique porte la charge négative sur l’autre oxygène. Le doublet carboné d’un deuxième énolate de [10] attaque ce carbone $\beta$. Le doublet $\pi$ exocyclique est déplacé vers une liaison $C_b-C_a$ et celui de $C_a=O$ vers l’oxygène. On obtient un nouvel énolate, qui possède en particulier ces deux formes.

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}-C_a=C_b\big(-\mathrm{CH(R)}-C_b'\mathrm{H}\big)-C_c=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}
$$

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_a-\mathord{\overset{\cdot\cdot}{\mathrm C}^{-}}_b\big(-\mathrm{CH(R)}-C_b'\mathrm{H}\big)-C_c=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}
$$

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_a-C_b\big(-\mathrm{CH(R)}-C_b'\mathrm{H}\big)=C_c-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}
$$

$C_b'$ est le carbone correspondant à $C_b$ de la deuxième dione, toujours entre ses deux carbonyles. **L’étape est une addition conjuguée de Michael.** La protonation et les équilibres céto-énoliques donnent ensuite le bis-énol [11].

> [!METHODE]
> Une addition conjuguée déplace deux liaisons π dans une même chaîne électronique. Dessiner l’énolate formé avant toute protonation permet de retrouver le groupe carbonyle final et de conserver toutes les valences.

### Q1.2.7

> [!INDICATION]
> Comparer les deux motifs hydroxy de [11] au pont oxygéné de [12a]. Établir séparément les bilans en oxygène et en hydrogène.

#### Solution

Les oxygènes des deux groupes hydroxyle de [11] donnent l’oxygène du cycle central et celui de l’eau éliminée.

$$
\boxed{\mathbf{[11]}\longrightarrow\mathbf{[12a]}+\mathrm{H_2O}}
$$

> [!METHODE]
> Dans une fermeture intramoléculaire, la disparition d’un oxygène doit être expliquée dans le bilan global même si aucun nouveau réactif carboné n’apparaît.

### Q1.2.8

> [!INDICATION]
> Inventorier les groupes à doublets disponibles dans [11]. Pour chaque énol, examiner aussi la protonation sur le système π.

#### Solution

Les sites oxygénés protonables sont **les deux oxygènes carbonylés, les deux oxygènes des hydroxyles énoliques et les deux oxygènes de l’acétonide**. Comme pour tout énol, une protonation sur la liaison $\pi$ est aussi possible, au carbone $C_b$, et conduit à la forme cétonique protonée de cet énol.

> [!METHODE]
> Pour énumérer les sites plausibles, séparer la protonation sur un hétéroatome et celle qui modifie la connectivité des liaisons π. La stabilité de leurs produits se discute ensuite.

### Q1.2.9

> [!INDICATION]
> Pour chaque protonation sur un oxygène, chercher jusqu’où la charge peut être déplacée sans déplacer le proton ni changer la connectivité des atomes.

#### Solution

**La protonation sur un oxygène carbonylé est favorisée par la conjugaison** avec le motif énol du même cycle. En choisissant $C_a$ pour le carbonyle et $C_c$ pour le carbone portant l’hydroxyle, la charge positive peut se répartir entre les deux oxygènes.

$$
\mathrm H-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}=C_a-C_b=C_c-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H
$$

$$
\mathrm H-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_a=C_b-C_c^+-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H
$$

$$
\mathrm H-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_a=C_b-C_c=\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}-\mathrm H
$$

L’autre bras donne une stabilisation de même nature. La protonation d’un oxygène de l’acétonide localise initialement la charge sur cet oxygène.

> [!METHODE]
> Dans une chaîne conjuguée, une protonation du carbonyle peut propager l’électrophilie au carbone β. La forme à cation carboné rend visible ce site pour l’étape suivante.

### Q1.2.10

> [!INDICATION]
> Repérer dans [12a] l’oxygène du nouveau cycle. Déterminer à quel bras il était déjà lié et à quel carbone l’autre liaison s’est formée.

> [!INDICATION]
> Utiliser une forme de [11] protoné qui rend électrophile l’extrémité conjuguée. Après la fermeture, prévoir un départ d’eau qui rétablit les liaisons multiples observées.

#### Solution

On choisit le bras protoné pour lequel l’extrémité conjuguée porte le motif $C_c=\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}-\mathrm H$ dans une forme limite de $\mathbf{[11]H^+}$. Les formes utiles de ce bras sont

$$
\mathrm{H}-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}=C_a-C_b=C_c-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{H}
$$

$$
\mathrm{H}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_a=C_b-C_c^+-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm{H}
$$

$$
\mathrm{H}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_a=C_b-C_c=\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}-\mathrm{H}
$$

1. Un doublet de l’oxygène énolique de l’autre bras attaque $C_c$. Le doublet $\pi$ de $C_c=O^+$ va sur cet oxygène terminal. Le cycle à six chaînons se ferme et son nouvel oxygène de liaison, $C_c'-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}(\mathrm H)-C_c$, est protoné. Le carbone $C_c$ porte encore $\mathrm{-OH}$.
2. Un transfert de proton relayé par le milieu neutralise l’oxygène du pont et convertit l’hydroxyle de $C_c$ en groupe $-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}(\mathrm H)_2$. La liaison $C_c-O$ de ce groupe se rompt vers l’oxygène et libère $\mathrm{H}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H$. Le cation formel $C_c^+-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_c'$ possède la forme limite $C_c=\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}-C_c'$.
3. Le doublet $\pi$ de $C_a=C_b$ forme $C_b=C_c$. En même temps, le doublet de l’oxygène de $\mathrm{H}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_a$ reforme le carbonyle protoné $\mathrm{H}-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}=C_a$. La déprotonation rend l’acide et achève **la cyclodéshydratation en [12a]**.

> [!METHODE]
> Pour contrôler le tracé du mécanisme, donner une identité provisoire à chacun des oxygènes des bras. Repérer celui qui reste dans la liaison de pont et celui qui part. Vérifier en dernier la régénération du proton.

> [!PIEGE]
> La conservation des deux carbonyles interdit de choisir un carbonyle comme oxygène du pont sans expliquer ensuite comment cette double liaison serait rétablie.

### Q1.2.11

> [!INDICATION]
> Localiser le carbone portant les deux méthyles dans [12a]. Déterminer quelles liaisons doivent être hydrolysées ou échangées pour libérer les deux hydroxyles.

#### Solution

**[12c] est le produit de déprotection de l’acétonide de [12a].** Le tricycle à deux cétones et à oxygène central est intact. Sur le carbone central $C_7$, le substituant devient

$$
\mathrm{-CH_2-CH(OH)-CH(OH)-(CH_2)_5-CH_3}
$$

Les carbones hydroxylés sont $C_{15}$ et $C_{16}$, respectivement. La méthanolyse coupe les deux liaisons à $\mathrm{CMe_2}$ et conserve la configuration de ces deux carbones.

> [!METHODE]
> Une déprotection libère ici les oxygènes de la chaîne latérale. Il est possible de la dessiner au propre en conservant l’ensemble du tricycle et en redéveloppant la seule chaîne modifiée.

### Q1.2.12

> [!INDICATION]
> Reconstituer les deux nouvelles liaisons entre un carbone carbonylé et les deux oxygènes du diol. Compter les cycles que formerait chaque première attaque.

> [!INDICATION]
> Après la première cyclisation, chercher quel oxygène doit être protoné pour transformer l’hémicétal en un intermédiaire électrophile.

#### Solution

On désigne par $O_{15}$ et $O_{16}$ les oxygènes du diol de [12c]. Le carbonyle qui se transforme dans [13] est celui de $C_{13}$.

1. La protonation transforme $C_{13}=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}$ en $C_{13}=\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}-\mathrm H$. Un doublet de $\mathrm{H}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_{15}$ attaque $C_{13}$ et la liaison $\pi$ va sur l’oxygène carbonylé. Le nouvel oxonium $C_{13}-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}(\mathrm H)-C_{15}$ se déprotone. **L’hémicétal cyclique** formé porte à la fois $C_{13}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H$ et $C_{13}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_{15}$. Le cycle suit $C_{13}$, $O_{15}$, $C_{15}$, $C_{14}$, $C_7$ et $C_8$.
2. On protonne l’hydroxyle de l’hémicétal, puis le doublet de sa liaison à $C_{13}$ emporte l’eau. L’oxocarbenium est stabilisé par l’oxygène $O_{15}$.

   $$
   C_{13}^{+}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_{15}\longleftrightarrow C_{13}=\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}-C_{15}
   $$

3. Le doublet de $\mathrm{H}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_{16}$ attaque $C_{13}$. Le doublet $\pi$ de la forme oxonium retourne vers $O_{15}$. Le nouvel oxonium $C_{13}-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}(\mathrm H)-C_{16}$ perd son proton. **Le cétal [13]** porte aussi le cycle à cinq chaînons $C_{13}$, $O_{15}$, $C_{15}$, $C_{16}$, $O_{16}$. L’autre cétone est conservée et le bilan libère une molécule d’eau.

> [!METHODE]
> Le mécanisme général de cétalisation se décompose en une addition suivie d’une substitution. Ici, les deux attaques sont intramoléculaires. Contrôler la composition de chaque cycle par son chemin fermé.

### Q1.2.13

> [!INDICATION]
> Sur les deux dessins, suivre le cycle à six chaînons qui contient un oxygène et comparer d’abord la configuration, puis la conformation.

> [!INDICATION]
> Pour juger l’argument thermodynamique, penser aux interactions éclipsées et aux contacts entre substituants dans les deux géométries.

#### Solution

[13] et [13b] ont les mêmes enchaînements d’atomes et conservent les configurations de $C_{15}$ et $C_{16}$ héritées du précurseur. Les configurations au niveau de la fermeture du polycycle diffèrent, comme le montre l’orientation du raccordement au niveau de $C_7$. **Ce sont des diastéréoisomères, de même constitution et non images miroir l’un de l’autre.**

Le cycle cétalique à six chaînons est représenté en chaise dans [13] et en bateau dans [13b]. Une chaise présente en général moins d’interactions éclipsées et de répulsions entre extrémités du cycle. Dans le système fusionné, la facilité d’adopter une chaise est donc un argument qualitatif en faveur de [13]. Un classement thermodynamique complet doit aussi tenir compte des conformations accessibles, des interactions dans le reste de la molécule et du milieu. Le rendement de formation seul ne démontre pas un équilibre.

> [!METHODE]
> Une description chaise ou bateau renseigne sur une conformation. Pour établir que deux dessins sont des diastéréoisomères, il faut en plus repérer un changement de configuration et la conservation d’au moins un autre centre.

### Q1.2.14

> [!INDICATION]
> Remonter le mécanisme de formation de [13] en milieu acide. À quel stade l’information de configuration au niveau du cétal est-elle perdue ?

#### Solution

**En milieu acide, la formation du cétal est réversible.** La protonation d’un oxygène du cétal permet une ouverture via un oxocarbenium et, en présence d’eau, le retour à la dione-diol [12c]. L’ancien carbone cétalique retrouve une géométrie plane et les deux bras du tricycle sont de nouveau de même constitution. La fermeture peut alors mener à l’un ou l’autre des diastéréoisomères. Une simple déformation chaise–bateau conserve les configurations.

> [!METHODE]
> Pour proposer une interconversion de configurations, chercher une étape réversible qui supprime la stéréogénicité d’un site, par planarisation ou par restitution de deux groupes identiques.

## 1.3 — Fonctionnalisations du polycycle – Obtention du Trichodermatide A

**Rappels de cours.** Les substrats conservent presque tout leur squelette. Relever à chaque transformation la liaison formée, la liaison rompue et la configuration éventuellement créée. Une explication de sélectivité cinétique mobilise l’accessibilité et la réactivité des sites dans l’acte concerné.

Les repères $C_i$ de cette section sont ceux du schéma numéroté du trichodermatide A en tête du sujet. Ils sont conservés pour les précurseurs.

### Q1.3.1

> [!INDICATION]
> Repérer les liaisons polarisées autour du carbonyle et du soufre. À partir de la formule brute de l’intermédiaire, chercher comment l’azote peut relier ces deux sites.

#### Solution

Les sites électrophiles sont **le carbone de la cétone et le soufre du chlorure de sulfonyle**. Leurs liaisons aux oxygènes sont polarisées et le soufre est aussi lié à un chlore partant. Le produit intermédiaire est **une N-sulfonylimine cyclique**. L’azote établit une double liaison avec l’ancien carbone de la cétone et une liaison simple avec le soufre. Le squelette du camphre relie déjà ces deux sites et ferme le cycle.

$$
\mathrm{C_{10}H_{15}ClO_3S}+\mathrm{NH_3}\longrightarrow\mathrm{C_{10}H_{15}NSO_2}+\mathrm{HCl}+\mathrm{H_2O}
$$

En présence d’ammoniac en excès, le chlorure d’hydrogène est piégé sous forme de chlorure d’ammonium.

> [!METHODE]
> Pour reconstruire un intermédiaire cyclique, poser d’abord les deux liaisons nouvelles et vérifier la valence de l’hétéroatome ajouté ainsi que les petites molécules laissées par le bilan.

### Q1.3.2

> [!INDICATION]
> Choisir successivement chaque centre électrophile comme premier site d’attaque de l’ammoniac. Réutiliser l’azote du premier adduit pour fermer le cycle.

> [!INDICATION]
> Pour chaque attaque, tracer séparément les transferts de protons qui préparent le départ du chlorure ou celui de l’eau.

#### Solution

On note $C_k$ le carbone initialement carbonylé et on abrège le squelette du camphre qui le relie au soufre. Les deux voies combinent **substitution au soufre, addition sur le carbonyle et élimination d’eau**, avec les transferts de protons associés.

**Voie par le sulfonamide.**

1. Le doublet de $\mathord{\overset{\cdot\cdot}{\mathrm{N}}}\mathrm H_3$ attaque le soufre de $\mathrm{S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})_2-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{Cl}}}}$. On peut décrire l’addition par le déplacement d’un doublet $\pi$ vers un oxygène, ce qui donne $\mathrm{S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})(-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}})(-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{Cl}}}})(-\mathrm{NH_3^+})$. L’oxygène reforme sa liaison double et $\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{Cl}\!:}}^{-}}$ part. La déprotonation de $\mathrm{-NH_3^+}$ forme le sulfonamide $\mathrm{S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})_2-\mathord{\overset{\cdot\cdot}{\mathrm{N}}}\mathrm H_2$.
2. Le doublet de cet azote attaque intramoléculairement $C_k=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}$ et le doublet $\pi$ va sur l’oxygène. Le zwitterion porte $C_k-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}$ et $C_k-\mathrm{NH_2^+}-\mathrm{S}$. Un transfert de proton conduit à la carbinolamine cyclique portant $C_k-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H$ et $C_k-\mathord{\overset{\cdot\cdot}{\mathrm{N}}}\mathrm H-\mathrm{S}$.
3. Le groupe hydroxyle protoné $C_k-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}(\mathrm H)_2$ part en eau pendant que le doublet de l’azote forme $C_k=\mathrm{N^+H}-\mathrm{S}$. La déprotonation donne $C_k=\mathord{\overset{\cdot\cdot}{\mathrm{N}}}-\mathrm{S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})_2$.

**Voie amorcée sur le carbonyle.**

1. Le doublet de $\mathord{\overset{\cdot\cdot}{\mathrm{N}}}\mathrm H_3$ attaque $C_k=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}$ et déplace le doublet $\pi$ sur l’oxygène. Le motif obtenu porte $C_k-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}$ et $C_k-\mathrm{NH_3^+}$. Un transfert de proton le convertit en carbinolamine, avec $C_k-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H$ et $C_k-\mathord{\overset{\cdot\cdot}{\mathrm{N}}}\mathrm H_2$.
2. Le doublet de l’azote de la carbinolamine attaque par voie intramoléculaire le soufre du motif $\mathrm S(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})_2-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{Cl}}}}$. Un doublet $\pi$ va sur un oxygène. Il reforme ensuite la liaison double avec départ de $\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{Cl}\!:}}^{-}}$. L’adduit cyclique $C_k-\mathrm{NH_2^+}-\mathrm S(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})_2$ perd un proton sur l’azote, ce qui donne le même $N$-sulfonylaminoalcool que dans la première voie.
3. Le groupe $C_k-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H$ est protoné. Le doublet de l’azote forme la liaison $\pi$ et le doublet de la liaison $C_k-O$ revient sur l’oxygène, qui part sous forme de $\mathrm H-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H$. L’iminium cyclique $C_k=\mathrm{N^+H}-\mathrm{S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})_2$ se déprotone en N-sulfonylimine.

> [!METHODE]
> Dans ces séquences, chaque attaque par un azote neutre lui donne momentanément quatre liaisons et une charge positive. Une déprotonation rétablit le doublet qui permet la réaction suivante. Que l’on commence par le carbone ou le soufre, suivre le même azote jusqu’au produit.

> [!PIEGE]
> Un mécanisme de condensation passe par un groupe hydroxyle protoné au moment du départ d’eau. Le groupe qui quitte le soufre lors de la substitution est le chlorure.

### Q1.3.3

> [!INDICATION]
> Compter les électrons de valence et placer une liaison oxygène–oxygène dans la branche qui porte l’hydrogène.

> [!INDICATION]
> Pour attribuer les nombres d’oxydation, partager également les électrons de la liaison entre les deux atomes identiques.

#### Solution

L’ion $\mathrm{HSO_5^-}$ est le **peroxymonosulfate**. Le soufre est lié à trois oxygènes terminaux et à une branche peroxyde.

$$
\boxed{\mathrm{S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})_2(-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}})-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H}
$$

Les trois oxygènes hors du groupe peroxyde échangent leur rôle par mésomérie. Le nombre d’oxydation du soufre est **$+\mathrm{VI}$**, celui des deux oxygènes de la liaison $\mathrm{O-O}$ est **$-\mathrm I$** et celui des trois autres oxygènes est **$-\mathrm{II}$**. Avec $+\mathrm I$ pour l’hydrogène, la somme vaut $-1$.

> [!METHODE]
> Dans le calcul des nombres d’oxydation, distinguer charge formelle et répartition conventionnelle des électrons. Une liaison entre deux oxygènes explique leur nombre d’oxydation différent de celui des oxygènes exclusivement liés à des atomes moins électronégatifs.

### Q1.3.4

> [!INDICATION]
> Observer la liaison qui devient un côté du cycle oxaziridine. Comparer ses deux faces en tenant compte du pont du camphre.

#### Solution

Le squelette bicyclique chiral et rigide de la sulfonylimine rend les deux faces de la liaison $\mathrm{C=N}$ diastéréotopiques. Le pont et ses substituants encombrent davantage une face. Le transfert d’oxygène est favorisé par la face la plus accessible. **L’autre produit possible est l’oxaziridine formée par addition sur la face opposée**, avec la même configuration du squelette camphré. Elle est diastéréoisomère du réactif de Davis.

> [!METHODE]
> Un même réactif peut approcher les deux faces d’une double liaison. Lorsque le substrat contient des centres de configuration fixée, ces approches ont en général des énergies et des produits stéréochimiques distincts.

### Q1.3.5

> [!INDICATION]
> Comparer [13] et [14] pour localiser le proton remplacé par OH. Chercher les liaisons π qui peuvent recueillir le doublet laissé par sa rupture.

> [!INDICATION]
> Pour une autre déprotonation, prolonger le système conjugué de la cétone au-delà de son carbone α.

#### Solution

Le proton arraché pour former [14] se trouve sur $C_2$, méthylène en $\alpha$ de la cétone $C_1$. **L’anion est l’énolate de la cétone**, stabilisé par délocalisation vers l’oxygène.

$$
\boxed{\mathrm{O}=C_1-C_2^-\mathrm H\longleftrightarrow\mathrm{O^-}-C_1=C_2\mathrm H}
$$

Le voisin $C_6$ du carbonyle est engagé dans la liaison $C_5=C_6$ et ne porte pas d’hydrogène. Une déprotonation en $C_4$, en $\gamma$ de l’énone $C_5=C_6-C_1=O$, donnerait un autre anion, un énolate vinylogue possédant la forme $\mathrm{O^-}-C_1=C_6-C_5=C_4\mathrm H$. Le proton bis-allylique en $C_7$ correspond également à un site de déprotonation formel, dont la base conjuguée serait stabilisée par les doubles liaisons voisines.

> [!METHODE]
> Une base forte encombrée peut privilégier un proton accessible. L’écriture des formes mésomères permet ensuite de distinguer les déprotonations raisonnables des simples carbanions localisés.

### Q1.3.6

> [!INDICATION]
> Écrire les formes limites de l’énolate et chercher quels atomes peuvent céder un doublet dans un acte de réaction.

#### Solution

Les formes limites de l’énolate identifient **l’oxygène de l’ancien carbonyle et le carbone $C_2$** comme sites nucléophiles. Dans la formation de [14], la nouvelle liaison $\mathrm{C-O}$ se forme en $C_2$.

> [!METHODE]
> Ambident décrit deux sites dans une même espèce. Pour retrouver le site réellement engagé, regarder à quel atome le nouveau groupe est lié dans le produit.

### Q1.3.7

> [!INDICATION]
> Le produit comporte une nouvelle liaison carbone–oxygène. Chercher comment rompre le triangle de l’oxaziridine tout en formant cette liaison.

> [!INDICATION]
> Sur l’intermédiaire ouvert, identifier le doublet qui peut reformer une imine et la liaison qui doit alors se rompre pour libérer le produit.

#### Solution

On emploie la forme carbonée de l’énolate, $\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_1-\mathord{\overset{\cdot\cdot}{\mathrm C}^{-}}_2\mathrm H$, en résonance avec $\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}-C_1=C_2\mathrm H$. On appelle $C_D$ le carbone du cycle oxaziridine, qui est lié à la fois à $\mathord{\overset{\cdot\cdot}{\mathrm{N}}}$ et à $\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}$. L’azote porte le groupe $\mathrm{-SO_2R'}$.

1. Le doublet carboné attaque l’oxygène de l’oxaziridine. La liaison $\mathrm{O-N}$ se rompt vers l’azote. L’oxygène transféré est alors le pont entre $C_2$ et $C_D$ dans l’intermédiaire $C_2-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-C_D-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{N}}}^{-}}-\mathrm{S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})_2-\mathrm{R'}$. La charge de l’azote se délocalise sur les oxygènes du sulfonyle, via une forme $C_D-\mathord{\overset{\cdot\cdot}{\mathrm{N}}}=\mathrm{S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})(-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}})-\mathrm{R'}$ et son équivalente sur l’autre oxygène.
2. Le doublet de l’azote anionique forme la liaison $\pi$ de $C_D=\mathord{\overset{\cdot\cdot}{\mathrm{N}}}-\mathrm{S}(=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}})_2-\mathrm{R'}$. La liaison $C_D-O$ se rompt vers l’oxygène transféré. L’autre fragment est l’alcoolate $\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_1-C_2(\mathrm H)-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{:\!\mathrm{O}}}^{-}}$.
3. Le traitement aqueux protonne cet alcoolate en $\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=C_1-C_2(\mathrm H)-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H$. Il donne **l’$\alpha$-hydroxycétone [14]**.

> [!METHODE]
> De la première attaque jusqu’au traitement aqueux, suivre séparément l’oxygène transféré et l’azote qui reste lié au groupe sulfonyle. Une fois une imine reformée, contrôler la valence du carbone de l’ancien triangle et celle de l’oxygène de l’alcoolate.

> [!PIEGE]
> La liaison à rompre lors de la première étape s’identifie avec la charge de l’intermédiaire et la possibilité de reformer une imine à l’étape suivante.

### Q1.3.8

> [!INDICATION]
> Établir une structure de Lewis avec les électrons du sélénium et des deux oxygènes. Compter les domaines du sélénium en incluant ses doublets libres.

#### Solution

Une structure de Lewis du monomère $\mathrm{SeO_2}$ est

$$
\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}=\mathord{\overset{\cdot\cdot}{\mathrm{Se}}}=\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}
$$

Chaque liaison multiple compte pour un domaine en VSEPR. Les deux domaines liants et le doublet non liant du sélénium donnent $\mathrm{AX_2E}$. **La molécule est coudée**, avec un angle voisin de $120^\circ$, inférieur à cette valeur dans le modèle usuel.

> [!METHODE]
> En VSEPR, séparer la disposition de tous les domaines électroniques et la géométrie définie par la position des atomes. Le doublet libre infléchit l’angle d’une géométrie coudée.

### Q1.3.9

> [!INDICATION]
> Pour chaque double liaison de [15], lister les carbones directement voisins qui possèdent au moins un hydrogène.

> [!INDICATION]
> Utiliser la numérotation du trichodermatide A en tête du sujet et éliminer de la liste les doublons.

#### Solution

[15] présente les alcènes $C_8=C_9$ et $C_5=C_6$. Les carbones allyliques porteurs d’hydrogène du premier sont $C_{10}$ et $C_7$. Ceux du second sont $C_4$ et $C_7$. L’autre voisin du premier alcène, $C_{13}$, est le carbone du cétal et ne porte aucun hydrogène. Pour le second alcène, $C_1$ est carbonylé et ne porte pas non plus d’hydrogène.

**Deux autres produits constitutionnels** sont possibles avec la transformation indiquée. Dans l’un, le $\mathrm{CH_2}$ de $C_4$ devient $\mathrm{CH(OH)}$. Dans l’autre, le $\mathrm{CH}$ de jonction $C_7$ devient $\mathrm{C(OH)}$. Dans les deux cas, les doubles liaisons et le reste de [15] sont conservés. L’oxydation en $C_{10}$ donne [16].

> [!METHODE]
> Un carbone peut être allylique par rapport à deux alcènes. Le décompte des produits constitutionnels doit alors le compter une fois, quitte à discuter ensuite les voies qui y mènent.

> [!PIEGE]
> L’hydrogène à substituer est sur un carbone voisin de la double liaison. Un carbone du cétal peut être voisin dans le dessin tout en étant dépourvu de liaison C–H.

### Q1.3.10

> [!INDICATION]
> Comparer l’effet du carbonyle sur chacun des deux alcènes et l’accès du réactif aux hydrogènes allyliques que vous avez repérés.

#### Solution

Le dioxyde de sélénium réagit comme électrophile avec l’alcène dans l’étape qui engage l’hydrogène allylique. **Le motif éther d’énol $C_8=C_9$ est plus riche en électrons** que $C_5=C_6$, conjugué à la cétone $C_1$. Ceci favorise les sites voisins de $C_8=C_9$ par rapport à $C_4$. Parmi eux, **le méthylène périphérique $C_{10}$ est plus accessible** que le méthine $C_7$, à la jonction du polycycle et près de la chaîne qui relie les cycles. L’approche du réactif et le transfert d’un hydrogène y sont plus faciles. Ces critères comparent les barrières d’activation, conformément à l’hypothèse de contrôle cinétique.

> [!METHODE]
> Pour une régiosélectivité sous contrôle cinétique, poser deux questions successives. Quelle double liaison peut mieux engager l’étape électrophile ? Parmi ses voisins, quel hydrogène est le plus accessible dans le polycycle ?

### Q1.3.11

> [!INDICATION]
> Repérer la double liaison consommée. Écrire les deux orientations possibles de protonation et examiner où un doublet d’oxygène peut stabiliser le cation.

#### Solution

On note $O_c$ l’oxygène du cycle central lié à $C_9$ et à $C_5$.

1. Le doublet $\pi$ de $C_8=C_9$ capte un proton de $\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}(\mathrm H)_3$ en $C_8$. La liaison oxygène–hydrogène rompue rend un doublet à l’oxygène de l’eau. L’oxocarbenium formé est stabilisé par le doublet de $O_c$.

   $$
   C_8\mathrm H-C_9^+-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}_c-C_5\longleftrightarrow C_8\mathrm H-C_9=\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}_c-C_5
   $$

2. Un doublet de $\mathrm{H}-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H$ attaque $C_9$. Dans la forme oxonium, le doublet $\pi$ retourne sur $O_c$. On obtient l’adduit portant $C_9-\mathord{\overset{\cdot\cdot}{\mathrm{O}}^{+}}(\mathrm H)_2$ et $C_9-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}_c-C_5$.
3. Une molécule d’eau prélève un proton de l’adduit. Le doublet de la liaison rompue revient sur l’oxygène. Le groupe $C_9-\mathord{\underset{\cdot\cdot}{\overset{\cdot\cdot}{\mathrm{O}}}}-\mathrm H$ de **l’hémicétal [17]** est formé et le catalyseur est régénéré.

> [!METHODE]
> Dans une hydratation acide, le carbone qui reçoit l’eau est celui de l’intermédiaire électrophile. Il faut suivre l’origine de l’oxygène ajouté, qui provient de l’eau, et conserver la liaison à l’oxygène de l’éther dans l’hémicétal proposé.

### Q1.3.12

> [!INDICATION]
> Distinguer le choix du carbone qui reçoit l’eau du choix de la face d’attaque. Examiner l’hydrogène introduit et les groupes déjà présents au-dessus et au-dessous du polycycle.

> [!INDICATION]
> Comparer les deux configurations possibles de l’hydroxyle nouvellement formé au groupe OH déjà présent sur le carbone voisin.

#### Solution

La liaison $C_8=C_9$ est celle de l’éther d’énol le plus riche en électrons. Sa protonation place la charge positive en $C_9$, où le doublet de l’oxygène voisin la stabilise. **Le proton est donc apporté à $C_8$ et l’oxygène de l’eau à $C_9$.**

Les deux faces du polycycle sont diastéréotopiques. Près de $C_8$, la face $\beta$ est encombrée par les connexions au cétal et à la chaîne portée par $C_7$. Une protonation par la face $\alpha$ est compatible avec l’hydrogène de $C_8$ représenté sur le trichodermatide A. Au second centre, **le groupe $C_9$–$\mathrm{OH}$ en $\beta$ est cis au groupe $C_{10}$–$\mathrm{OH}$**, ce qui permet une liaison hydrogène intramoléculaire et favorise cette configuration de l’hémicétal. Ces arguments expliquent la sélectivité attendue de la voie proposée, que l’expérience citée n’a pas validée.

> [!METHODE]
> Une sélectivité de face peut combiner les obstacles au cours de l’approche et la stabilisation d’un produit dans un équilibre ultérieur. Séparer ces deux arguments, car ils portent sur des étapes différentes.

### Q1.3.13

> [!INDICATION]
> Partir du carbone désigné dans le texte et tracer l’autre extrémité de la double liaison. Compléter sa valence après ouverture de la liaison π.

#### Solution

La liaison $C_8=C_9$ de [16] devient simple, avec **un hydrogène ajouté à $C_8$ et un électron célibataire sur $C_9$**. Le motif formé est le suivant, avec $O_c$ l’oxygène du cycle central.

$$
\mathrm{H}C_8-C_9^{\bullet}(-O_c)-C_{10}(\mathrm{OH})
$$

Ce radical en $\alpha$ d’un oxygène peut être stabilisé par interaction avec un doublet de celui-ci. Le bilan est une **addition radicalaire d’un atome d’hydrogène sur un alcène**.

> [!METHODE]
> Pour écrire un mécanisme radicalaire, chaque flèche à une pointe transporte un seul électron. Compter les électrons de la liaison π et celui de l’atome d’hydrogène avant et après l’addition.

### Q1.3.14

> [!INDICATION]
> Tenir compte de l’état fondamental du dioxygène. Après la création d’une liaison entre le carbone et un oxygène, localiser l’électron célibataire restant.

#### Solution

Le dioxygène dans son état fondamental est un triplet, avec deux électrons célibataires. Il capte le radical carboné par formation d’une liaison $C_9-O$. **L’adduit primaire est le radical peroxyle $C_9-\mathrm O-\mathrm O^\bullet$**, dont l’électron célibataire est sur l’oxygène terminal. Un transfert d’hydrogène conduit à l’hydroperoxyde $C_9-\mathrm O-\mathrm{OH}$. La réduction du motif peroxyde fournit ensuite l’alcool de [17].

> [!METHODE]
> Le motif peroxyle est l’intermédiaire de capture du dioxygène. L’hydroperoxyde peut se former ensuite par transfert d’hydrogène. Suivre la liaison oxygène–oxygène explique comment la réduction produit l’alcool.

### Q1.3.15

> [!INDICATION]
> Dessiner les deux liaisons carbone–oxygène sur la face β puis placer, entre les deux oxygènes, le donneur et l’accepteur de liaison hydrogène.

> [!INDICATION]
> Revenir au motif hémicétal et chercher quelle transformation réversible efface la configuration au carbone qui porte aussi l’oxygène du cycle.

#### Solution

Dans [17], $C_9$ porte le groupe $\mathrm{OH}$ et l’oxygène du cycle central. C’est le carbone de l’hémicétal. Les deux liaisons carbone–oxygène figurées verticalement ci-dessous sont orientées $\beta$, vers la même face du polycycle.

~~~text
                   O9—H ··· O10—H      face β
                     |       |
              Ocycle—C9 ——— C10
                     |
                     C8
~~~

Les pointillés indiquent une **liaison hydrogène intramoléculaire** possible, ici du proton de $O_9$ vers un doublet de $O_{10}$. La proximité des groupes hydroxyle cis stabilise l’épimère $C_9$–$\mathrm{OH}$ en $\beta$. Le caractère hémicétal de $C_9$ permet une ouverture réversible donnant un carbonyle plan, puis une refermeture qui permet d’ajuster la configuration de ce centre.

> [!METHODE]
> Dans un schéma de liaison hydrogène, tracer les pointillés entre le proton du groupe donneur et l’atome accepteur. L’oxygène de l’éther demeure lié à C9 dans la forme cyclique.

## Partie 2 — Quelques aspects de la réaction-diffusion en solution

Pour chaque modèle, distinguer le débit chimique local qui apparaît dans un terme source et le flux matériel à travers une surface. Les échelles et unités changent entre une sphère de capture, un volume homogène et un profil de concentrations dans l’espace.

## 2.1 — Réactions en solution : mécanisme de Lindemann-Hinshelwood

**Rappel de cours.** Une condition aux limites donne l’information manquante pour déterminer un profil stationnaire. En symétrie sphérique, le débit à travers une surface est le produit de sa surface par le flux radial. Le modèle ajoute ensuite à la capture la compétition entre les deux devenirs de l’intermédiaire.

### Q2.1.1

> [!INDICATION]
> Dériver le logarithme de la concentration, puis convertir la vitesse d’une molécule en flux de matière.

#### Solution

À température uniforme, le gradient du potentiel chimique vaut

$$
\nabla\mu_A=\frac{RT}{[A]}\nabla[A]
$$

Le flux molaire est le produit de la vitesse de déplacement par la concentration molaire. Avec la vitesse donnée dans l’énoncé, il vient

$$
\boxed{\vec J_A=-D\nabla[A]}
$$

> [!METHODE]
> Vérifier l’unité du flux. Un produit de la vitesse par une concentration en mol·m⁻³ s’exprime en mol·m⁻²·s⁻¹. Le signe garantit un flux vers les concentrations plus basses.

### Q2.1.2

> [!INDICATION]
> Insérer l’expression du flux dans la continuité. Identifier la propriété de D qui permet de le sortir de la divergence.

#### Solution

La continuité donne $\partial_t[A]=-\operatorname{div}\vec J_A$. Comme $D$ est spatialement constant, il sort de la divergence.

$$
\boxed{\partial_t[A]=D\Delta[A]}
$$

> [!METHODE]
> La première loi de Fick fournit un flux et la continuité transforme une divergence de flux en variation locale de concentration. Le même raisonnement sert avec un terme source chimique.

### Q2.1.3

> [!INDICATION]
> Lire sur la figure la forme de la tangente initiale puis celle de l’asymptote. À quelle grandeur faut-il les appliquer pour obtenir un ordre ?

#### Solution

La figure 1 donne $k_{\mathrm{obs}}$. La vitesse d’apparition de $P$ est le produit $k_{\mathrm{obs}}[A]$. Près de l’origine, la tangente indique $k_{\mathrm{obs}}\propto[A]$, soit **un ordre apparent 2**. À grande concentration, $k_{\mathrm{obs}}$ tend vers un plateau non nul, soit **un ordre apparent 1**.

> [!METHODE]
> L’ordre concerne la vitesse. Lorsque l’ordonnée représente un coefficient apparent dans une équation déjà factorisée, porter attention à la puissance supplémentaire du facteur restant.

### Q2.1.4

> [!INDICATION]
> Utiliser le laplacien sphérique et supprimer les dérivées angulaires par symétrie.

> [!INDICATION]
> En régime stationnaire, intégrer d’abord le produit de la dérivée radiale par la surface réduite de la sphère. Fixer chaque constante à l’aide d’une seule condition aux limites.

#### Solution

**i/** Le profil de l’espèce fictive $A'$ est radial. Pour $r>R^*$, en notant $c(r,t)=[A'](r,t)$, l’équation s’écrit

$$
\boxed{\partial_t c=\frac{D}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial c}{\partial r}\right)}
$$

**ii/** En régime stationnaire, $r^2c'(r)$ est constant. Après intégration, $c(r)=B+E/r$. La limite à l’infini donne $B=[A]$. La condition d’absorption totale $c(R^*)=0$ donne $E=-R^*[A]$.

$$
\boxed{[A'](r)=[A]\left(1-\frac{R^*}{r}\right)}
$$

> [!METHODE]
> La décroissance en inverse de la distance est caractéristique d’une source ou d’un puits sphérique stationnaire à trois dimensions. On peut contrôler le signe de la correction en comparant la surface absorbante à la solution loin du centre.

### Q2.1.5

> [!INDICATION]
> Dériver le profil en r, puis utiliser la normale orientée vers l’extérieur. Faire un bilan en nombre de particules à travers la sphère de capture.

#### Solution

**i/** Le gradient radial est sortant. Le flux diffusif à la surface est donc entrant.

$$
\boxed{\vec J^{\,\prime}(R^*)=-\frac{D[A]}{R^*}\,\vec u_r}
$$

**ii/** Chaque arrivée d’une molécule modélisée par $A'$ produit un $A^*$ sortant. Le bilan de surface impose

$$
\boxed{\vec J^{\,*}(R^*)=-\vec J^{\,\prime}(R^*)}
$$

**iii/** On intègre la composante normale sortante sur la sphère d’aire $4\pi(R^*)^2$.

$$
V_{A^*}=\iint_{r=R^*}\vec J^{\,*}\cdot\vec u_r\,\mathrm dS
$$

$$
\boxed{V_{A^*}=4\pi DR^*[A]}
$$

$V_{A^*}$ est une quantité de matière produite par unité de temps, pour un centre.

> [!METHODE]
> Distinguer le flux surfacique vectoriel et le débit scalaire en moles par seconde. Un flux entrant s’exprime avec un signe négatif sur la normale extérieure, puis se traduit par une production positive au contact.

### Q2.1.6

> [!INDICATION]
> Passer du débit d’un seul centre au débit volumique en comptant les centres dans un volume. Exprimer ensuite la distance entre leurs centres au contact.

#### Solution

**i/** En multipliant la production au voisinage d’un centre par le nombre de centres par unité de volume, $\mathcal N_A[A]$, le terme macroscopique prend la forme $k_{\mathrm{diff}}[A]^2$.

$$
\boxed{k_{\mathrm{diff}}=4\pi \mathcal N_A D R^*}
$$

**ii/** Au contact de deux sphères de même rayon $a$, $R^*$ vaut $2a$. Dans le modèle de l’énoncé, l’espèce $A'$ diffuse autour du centre choisi avec le coefficient de Stokes–Einstein $D=k_BT/(6\pi\eta a)$. Avec $\mathcal N_A k_B=R$, il vient

$$
\boxed{k_{\mathrm{diff}}=\frac{4RT}{3\eta}}
$$

À température fixée, la propriété du solvant qui intervient est sa viscosité.

> [!METHODE]
> Dans la convention de l’énoncé, une molécule sert de centre et A′ diffuse avec D. Le passage macroscopique donné fixe le comptage des rencontres à utiliser.

### Q2.1.7

> [!INDICATION]
> Faire l’application numérique en unités SI avant de convertir les mètres cubes en litres. Dans le produit obtenu, distinguer l’effet de la taille sur la capture et l’effet sur la mobilité.

#### Solution

**i/** En un système d’unités SI, $RT/\eta$ s’exprime en $\mathrm{m^3\,mol^{-1}\,s^{-1}}$.

$$
k_{\mathrm{diff}}=\frac{4\times 8\times 300}{3\times 10^{-3}}\ \mathrm{m^3\,mol^{-1}\,s^{-1}}
$$

$$
\boxed{k_{\mathrm{diff}}\simeq 3{,}2\times 10^{9}\ \mathrm{L\,mol^{-1}\,s^{-1}}}
$$

**ii/** Une augmentation du rayon accroît la distance de capture, donc le facteur $R^*$ dans le débit vers la sphère. Elle augmente également le frottement et diminue $D$ en proportion inverse. **Le produit $DR^*$ est indépendant de $a$** pour deux sphères identiques dans ce modèle.

> [!METHODE]
> Le débit vers la sphère combine une aire proportionnelle au carré du rayon et un gradient à sa surface inversement proportionnel à ce rayon. Examiner ce produit avant d’ajouter l’effet du frottement.

### Q2.1.8

> [!INDICATION]
> Repérer comment A* est formé et quelles sont ses deux voies de disparition. Demander si l’on peut lui attribuer une concentration et une durée de vie.

#### Solution

**$A^*$ est un intermédiaire réactionnel.** C’est une population de molécules activées, produite puis consommée avec une durée de vie finie. Une molécule activée peut revenir à $A$ ou donner $P$. Un état de transition caractérise le franchissement d’une barrière au cours d’un acte élémentaire et n’est pas traité comme une population cinétique qui s’accumule.

> [!METHODE]
> L’approximation d’un intermédiaire stationnaire exprime l’égalité de flux qui le produisent et le consomment. On peut l’utiliser pour un intermédiaire de faible concentration et de faible durée de vie.

### Q2.1.9

> [!INDICATION]
> À la concentration de référence, comparer la vitesse de conversion à la somme des vitesses de disparition pour une seule molécule excitée.

#### Solution

Le paramètre sans dimension $\kappa$ est le facteur de probabilité associé à l’évolution productive d’une molécule excitée à l’échelle d’une vibration. La probabilité effective de former $P$ avant la désexcitation dépend aussi de la concentration en $A$.

$$
p_P=\frac{\kappa}{\kappa+(1-\kappa)[A]/C_0}
$$

Pour $[A]=C_0$, cette probabilité vaut $\kappa$. **$\kappa=1$ annulerait la voie de désexcitation collisionnelle** et supprimerait le plateau expérimental de $k_{\mathrm{obs}}$. Le modèle de l’expérience requiert donc $0<\kappa<1$.

> [!METHODE]
> Pour deux actes concurrents sur une même population, la fraction qui suit une voie est son coefficient de vitesse effectif rapporté à leur somme. Le facteur de concentration doit être inclus pour la voie bimoléculaire.

### Q2.1.10

> [!INDICATION]
> Établir le bilan de production et de consommation de l’intermédiaire sous l’approximation stationnaire.

> [!INDICATION]
> Substituer la population excitée dans la vitesse productive et repérer le facteur commun aux deux coefficients de disparition.

#### Solution

**i/** Le bilan stationnaire de l’intermédiaire est

$$
0=k_{\mathrm{diff}}[A]^2-\nu\left(\kappa+(1-\kappa)\frac{[A]}{C_0}\right)[A^*]
$$

Le produit apparaît à la vitesse $\kappa\nu[A^*]$. En y injectant la population stationnaire, on obtient

$$
\frac{\mathrm d[P]}{\mathrm dt}=k_{\mathrm{obs}}([A])[A]
$$

$$
\boxed{k_{\mathrm{obs}}([A])=\frac{\kappa k_{\mathrm{diff}}[A]}{\kappa+(1-\kappa)[A]/C_0}}
$$

**ii/** Les deux voies de disparition de $A^*$ sont proportionnelles à $\nu$. Une augmentation de $\nu$ réduit sa population stationnaire dans la même proportion qu’elle accélère la production d’une molécule de $P$ à partir de $A^*$. La fréquence disparaît donc de $k_{\mathrm{obs}}$.

> [!METHODE]
> On peut retrouver la vitesse en multipliant le débit d’activation par la probabilité de former le produit au cours d’une activation. Cette lecture permet de vérifier la dépendance en concentration et la disparition de la fréquence de vibration.

> [!PIEGE]
> Stationnaire signifie que la dérivée de la concentration est nulle dans l’approximation. Une concentration positive est nécessaire pour assurer une production continue de P.

### Q2.1.11

> [!INDICATION]
> Dans le dénominateur, chercher quel terme domine pour chaque limite de concentration. Examiner ensuite la vitesse entière.

#### Solution

À faible concentration, $k_{\mathrm{obs}}\sim k_{\mathrm{diff}}[A]$, donc la vitesse est d’ordre 2. À forte concentration, le terme de désexcitation domine au dénominateur.

$$
\lim_{[A]\to\infty}k_{\mathrm{obs}}=\frac{\kappa}{1-\kappa}\,k_{\mathrm{diff}}C_0
$$

La vitesse devient d’ordre 1. Aux concentrations intermédiaires, l’ordre apparent dépend de $[A]$. **Le modèle rend compte de la montée initiale et du plateau de la figure 1** pour $0<\kappa<1$.

> [!METHODE]
> Pour un ordre apparent local, on peut dériver le logarithme de la vitesse par rapport au logarithme de la concentration. Cette pente varie lorsqu’un autre terme devient déterminant dans le dénominateur.

### Q2.1.12

> [!INDICATION]
> Inverser le coefficient puis séparer la fraction en deux termes. Pour leur interprétation, regarder lequel dépend du nombre de molécules disponibles pour une rencontre.

> [!INDICATION]
> Relier le second terme à la concurrence entre une activation productive et les retours vers A.

#### Solution

**i/** En inversant le résultat précédent, il vient

$$
\boxed{\frac{1}{k_{\mathrm{obs}}}=\frac{1}{k_{\mathrm{diff}}[A]}+\frac{1-\kappa}{\kappa k_{\mathrm{diff}}C_0}}
$$

**ii/** Le premier terme est le temps caractéristique d’activation par rencontre pour une molécule. Le second est le supplément dû aux activations sans produit, car il est égal au premier terme multiplié par le rapport entre la probabilité de désexcitation et celle de production, $(1-p_P)/p_P$.

- Quand $k_{\mathrm{diff}}\to 0$, les rencontres deviennent rares. À concentration fixée, les deux termes croissent et $k_{\mathrm{obs}}\to 0$.
- Quand $[A]\to\infty$ avec $\kappa<1$, le temps entre deux tentatives tend vers zéro, mais la part de désexcitations augmente. Le supplément demeure et fixe le plateau.
- Quand $\kappa\to 1$ à concentration finie, les activations sont toutes productives. Il reste le seul temps de rencontre $1/(k_{\mathrm{diff}}[A])$.

> [!METHODE]
> Une probabilité de réussite p entraîne en moyenne 1/p tentatives indépendantes. Dans le modèle stationnaire, ce raisonnement permet de décomposer le temps apparent en un temps par tentative et un supplément dû aux tentatives infructueuses.

## 2.2 — Système oscillant biomimétique

**Rappels de cours.** L’action de masse donne les vitesses d’après les réactifs de chaque acte. La stœchiométrie donne leur contribution signée aux bilans. Pour étudier un équilibre, commencer par les variations au premier ordre, puis utiliser les équations complètes pour une trajectoire de taille finie.

### Q2.2.1

> [!INDICATION]
> Écrire les trois débits élémentaires puis compter la variation nette d’ADP et d’ATP pour un acte de chaque type.

#### Solution

Le premier acte produit une molécule nette d’ADP. Le deuxième consomme une molécule d’ADP et produit une molécule nette d’ATP. Le troisième consomme une molécule d’ATP. Les lois d’action de masse donnent

$$
\boxed{\dot X=k_1AX-\beta XY}
$$

$$
\boxed{\dot Y=\beta XY-\gamma Y}
$$

> [!METHODE]
> Pour une réaction autocatalytique, la vitesse tient compte du produit déjà présent du côté des réactifs. La variation nette se calcule ensuite par différence des coefficients stœchiométriques.

> [!PIEGE]
> Lorsque deux molécules d’une espèce apparaissent et qu’une de la même espèce est consommée, le bilan par acte est un gain d’une unité.

### Q2.2.2

> [!INDICATION]
> Diviser chaque équation par sa population tant que celle-ci est positive. Examiner le signe des taux de croissance lorsque l’autre espèce est absente.

#### Solution

**i/** L’ADP joue le rôle de la proie.

$$
\dot X=X(\alpha-\beta Y)
$$

En l’absence de $Y$, $X$ croît exponentiellement puisque l’alimentation en $A$ maintient $\alpha>0$. La rencontre avec $Y$ fait perdre une molécule d’ADP.

**ii/** L’ATP joue le rôle du prédateur.

$$
\dot Y=Y(\beta X-\gamma)
$$

Sans $X$, $Y$ décroît exponentiellement. La croissance de $Y$ exige que la production par rencontre compense sa disparition, soit $X>\gamma/\beta$.

> [!METHODE]
> Les deux équations fournissent aussi les seuils qui organisent le portrait de phase. La concentration qui annule le taux de croissance d’une population est celle de l’autre population.

### Q2.2.3

> [!INDICATION]
> Chercher où les deux taux de croissance s’annulent simultanément, puis substituer les concentrations perturbées.

> [!INDICATION]
> Dans les produits, conserver seulement les termes d’ordre un. Utiliser la matrice ou dériver une équation pour éliminer l’autre inconnue.

#### Solution

**i/** Les deux facteurs $\alpha-\beta Y$ et $\beta X-\gamma$ s’annulent à l’équilibre positif

$$
\boxed{(X_{\mathrm{eq}},Y_{\mathrm{eq}})=\left(\frac{\gamma}{\beta},\frac{\alpha}{\beta}\right)}
$$

**ii/** À l’ordre un, $\dot x=-\beta X_{\mathrm{eq}}y$ et $\dot y=\beta Y_{\mathrm{eq}}x$. Les termes en $xy$ sont d’ordre deux. Ainsi,

$$
\boxed{\begin{pmatrix}\dot x\\ \dot y\end{pmatrix}=\begin{pmatrix}0&-\gamma\\ \alpha&0\end{pmatrix}\begin{pmatrix}x\\ y\end{pmatrix}}
$$

**iii/** En dérivant la première équation et en substituant la seconde, on trouve $\ddot x=-\alpha\gamma x$. De même, $\ddot y=-\alpha\gamma y$. Les deux perturbations oscillent à la pulsation

$$
\boxed{\omega=\sqrt{\alpha\gamma}}
$$

On peut également utiliser le polynôme caractéristique de la matrice.

$$
\det(Q-\lambda I)=\lambda^2+\alpha\gamma
$$

Les valeurs propres $\lambda_\pm=\pm\mathrm i\sqrt{\alpha\gamma}$ donnent des combinaisons réelles de sinus et de cosinus. L’amplitude demeure constante dans ce modèle au premier ordre.

> [!METHODE]
> L’absence de partie réelle des valeurs propres établit l’oscillation du système linéarisé. Pour une conclusion sur les trajectoires finies, il faut exploiter une propriété des équations non linéaires, comme dans la question suivante.

### Q2.2.4

> [!INDICATION]
> Tracer les deux droites sur lesquelles une composante de la vitesse s’annule. Lire les signes dans chacune des quatre régions déterminées par ces droites.

> [!INDICATION]
> Pour justifier que le parcours se referme, chercher une quantité constante en séparant les variables dans le quotient des deux équations.

#### Solution

Pour $X,Y>0$, les signes de $\dot X$ et $\dot Y$ résultent respectivement des positions par rapport aux droites $Y=Y_{\mathrm{eq}}$ et $X=X_{\mathrm{eq}}$.

| Position par rapport à l’équilibre | Signe de $\dot X$ | Signe de $\dot Y$ | Direction |
| --- | --- | --- | --- |
| En haut à droite | $-$ | $+$ | Haut et gauche. |
| En haut à gauche | $-$ | $-$ | Bas et gauche. |
| En bas à gauche | $+$ | $-$ | Bas et droite. |
| En bas à droite | $+$ | $+$ | Haut et droite. |

Les tangentes sont verticales sur $Y=Y_{\mathrm{eq}}$ et horizontales sur $X=X_{\mathrm{eq}}$, hors équilibre. À partir du point marqué en haut à droite, le parcours se fait **dans le sens antihoraire**.

~~~text
   Y
   ↑
   │          ╭────←────╮
   │        ╭─╯    ┆    ● (X₀,Y₀)
Yeq│········↓······⊙····↑······
   │        ╰─╮    ┆   ╭╯
   │          ╰────→───╯
   └───────────────┼────────────→ X
                  Xeq
~~~

La courbe est fermée, car la quantité suivante reste constante dans le quadrant positif.

$$
H=\beta(X-X_{\mathrm{eq}})+\beta(Y-Y_{\mathrm{eq}})-\gamma\ln\frac{X}{X_{\mathrm{eq}}}-\alpha\ln\frac{Y}{Y_{\mathrm{eq}}}
$$

En dérivant, les contributions $(\beta X-\gamma)(\alpha-\beta Y)$ et $(\beta Y-\alpha)(\beta X-\gamma)$ se compensent. Les niveaux entourent l’unique minimum de $H$ et sont bornés à distance des axes, car $H$ diverge aux bords du quadrant et à l’infini.

On peut retrouver l’invariant en égalant les deux termes séparés que donne le quotient $\dot Y/\dot X$. L’intégration évite d’avoir à résoudre $X(t)$ ou $Y(t)$. Les dérivées secondes de $H$ suivant $X$ et $Y$ sont strictement positives, et le terme croisé est nul. Ainsi les ensembles de sous-niveau sont convexes autour du minimum en plus d’être bornés.

> [!METHODE]
> Sur une isocline où la dérivée de X s’annule, le déplacement est vertical. À l’intersection des deux isoclines, les deux dérivées s’annulent. Ces informations aident à tracer la courbe à partir du point donné.

### Q2.2.5

> [!INDICATION]
> Partir du point initial sur la droite horizontale de l’équilibre. Lire l’ordre dans lequel les courbes atteignent leurs extrema pendant le tour.

> [!INDICATION]
> Pour obtenir les amplitudes au premier ordre, choisir la phase de X à l’origine et utiliser l’une des deux équations linéarisées pour en déduire Y.

#### Solution

Comme $Y(0)=Y_{\mathrm{eq}}$ et $X(0)>X_{\mathrm{eq}}$, $X$ commence à son maximum alors que $Y$ augmente. Au premier ordre, les perturbations sont

$$
X(t)=X_{\mathrm{eq}}+\delta X\cos(\omega t)
$$

$$
Y(t)=Y_{\mathrm{eq}}+\frac{\alpha}{\omega}\delta X\sin(\omega t)
$$

$$
\omega=\frac{2\pi}{T}
$$

Le rapport $\alpha/\omega$ vaut $\sqrt{Y_{\mathrm{eq}}/X_{\mathrm{eq}}}$. Pour $T=4\,\mathrm s$, l’amplitude de $Y$ vaut environ $0{,}14\,\mathrm{mol\,L^{-1}}$, et celle de $X$ est $0{,}20\,\mathrm{mol\,L^{-1}}$.

~~~text
Concentration (mol·L⁻¹)
2,2 │XXXXX                               XXXXX
2,1 │     XXXX                       XXXX
2,0 │         XXX                 XXX
1,9 │            XXXX         XXXX
1,8 │                XXXXXXXXX
1,7 │
1,6 │
1,5 │
1,4 │
1,3 │
1,2 │
1,1 │   YYYYYYYYYYYYYYY
1,0 │YYY               YYYYY               YYY
0,9 │                       YYYYYYYYYYYYYYY
0,8 │
    └┬─────────┬─────────┬─────────┬─────────┬──→ t (s)
     0         1         2         3         4
~~~

**Le pic d’ATP suit celui d’ADP d’environ un quart de période.** Quand l’ADP est abondant, il alimente la synthèse d’ATP. L’ATP accru consomme alors l’ADP, puis décline à mesure que l’ADP se raréfie. La reconstitution de l’ADP relance le cycle.

Les repères du tracé au premier ordre sont les suivants, avec les deux concentrations en $\mathrm{mol\,L^{-1}}$.

| $t$ (s) | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $X$ | 2,20 | 2,00 | 1,80 | 2,00 | 2,20 |
| $Y$ | 1,00 | 1,14 | 1,00 | 0,86 | 1,00 |

Pour une excursion importante, les courbes restent déphasées selon le sens de parcours mais leurs formes et la durée des quarts de tour peuvent changer.

> [!METHODE]
> Sur le tracé temporel, placer d’abord les moyennes et les extrema. Le passage de X par sa valeur d’équilibre coïncide avec un extremum de Y, et réciproquement. Les amplitudes peuvent différer même lorsque la période est commune.

### Q2.2.6

> [!INDICATION]
> Relire les hypothèses du modèle aux deux extrêmes de concentration. Penser à la fois aux faibles effectifs et à la disponibilité réelle des réactifs et enzymes.

#### Solution

Le modèle suppose des concentrations positives, une alimentation suffisante pour maintenir $A$ constant et des lois cinétiques valables sur tout le cycle. À très faible concentration, le petit nombre de molécules et les fluctuations peuvent mener à l’extinction d’une espèce. À forte concentration, l’alimentation devient limitée, les enzymes peuvent saturer et la composition du milieu change. **Ces contraintes bornent le domaine dans lequel les trajectoires fermées idéales peuvent être observées.**

> [!METHODE]
> Une trajectoire mathématique qui s’approche d’un axe conserve des variables positives. Au laboratoire, les populations sont discrètes. L’extinction d’une population qui jouait un rôle autocatalytique modifie la suite de l’expérience.

### Q2.2.7

> [!INDICATION]
> Passer de la formation volumique de cAMP à un débit total, puis l’associer à l’enthalpie libre molaire donnée.

> [!INDICATION]
> Pour le tracé, partir de la pente instantanée et suivre ses variations pendant deux périodes. Pour l’entropie, comparer l’état du système au début et à la fin.

#### Solution

**i/** L’avancement global est compté par le $\mathrm{cAMP}$ produit, à la vitesse volumique $\gamma Y$. Dans le volume constant $V_S$, le débit d’avancement est donc $V_S\gamma Y$. Avec l’enthalpie libre molaire standard constante de l’énoncé, l’intégration du débit d’enthalpie libre donne

$$
\boxed{G(t)=G(0)+\gamma\Delta_rG^\circ V_S\int_0^t Y(u)\,\mathrm du}
$$

**ii/** Pour le régime linéarisé précédent, notons $B=(\alpha/\omega)\delta X$ et $g=\gamma\Delta_rG^\circ V_S$. Avec $G(0)=0$, on obtient

$$
\boxed{G(t)=g\left(Y_{\mathrm{eq}}t+\frac{B}{\omega}(1-\cos\omega t)\right)}
$$

Pour un tracé normalisé par $gY_{\mathrm{eq}}$ si $g\ne0$, la courbe part de zéro, passe par les points $(4\,\mathrm s,4\,\mathrm s)$ et $(8\,\mathrm s,8\,\mathrm s)$ et reste un peu au-dessus de la droite de pente un. L’écart à cette droite est maximal à $2\,\mathrm s$ et $6\,\mathrm s$. La pente est la plus forte à $1\,\mathrm s$ et $5\,\mathrm s$, la plus faible à $3\,\mathrm s$ et $7\,\mathrm s$.

~~~text
 G/(g Yeq) (s)
 8 │                         ●
   │                      ╭──╯
 6 │                  ╭───╯
   │               ╭──╯
 4 │            ●──╯
   │         ╭──╯
 2 │     ╭───╯
   │  ╭──╯
 0 ●──╯
   └─────┬──────┬──────┬──────┬──→ t (s)
         2      4      6      8
~~~

$Y$ reste positif. Ainsi $G$ varie de façon monotone, dans le sens fixé par le signe de $\Delta_rG^\circ$, avec un même incrément signé par période.

$$
G(t+T)-G(t)=\gamma\Delta_rG^\circ V_S Y_{\mathrm{eq}}T
$$

Si $\Delta_rG^\circ=0$, le modèle donne $G(t)=0$. L’oscillation de composition est compatible avec une accumulation continue de $\mathrm{cAMP}$.

**iii/** Un cycle fermé dans l’espace des états thermodynamiques vérifie **$\Delta S_m=0$**, puisque l’entropie molaire est une fonction d’état. Sous l’hypothèse d’isolement, l’entropie totale ne peut que croître ou rester constante. Retrouver le même état exigerait une production d’entropie nulle pendant tout le cycle. Un cycle dissipatif réel nécessite des échanges avec le milieu, comme l’alimentation qui maintient $A$ constant dans le modèle.

Même en dehors de l’approximation sinusoïdale, pour une trajectoire positive de période $T$, on peut intégrer $\mathrm d(\ln X)/\mathrm dt=\alpha-\beta Y$ entre $t$ et $t+T$. Le logarithme reprend sa valeur initiale, ce qui impose

$$
\frac{1}{T}\int_t^{t+T}Y(u)\,\mathrm du=\frac{\alpha}{\beta}
$$

L’incrément d’enthalpie libre par période reste donc donné par la moyenne $Y_{\mathrm{eq}}$.

> [!METHODE]
> Toujours distinguer un stock cumulé de sa dérivée. Une sortie oscillante mais de signe constant produit une accumulation monotone. En thermodynamique, le retour à l’état initial fixe la variation nette d’une fonction d’état.

## 2.3 — Diffusions particulières

Les deux applications ont des conditions très différentes. Le front suit un profil qui se translate. La solution micellaire est étudiée par relaxation d’une petite perturbation autour d’un état homogène.

## Onde chimique : réaction et diffusion en milieu inhomogène

**Rappel de cours.** Une somme de concentrations conservée par la réaction peut encore évoluer par diffusion. Dès qu’elle est uniforme dans le modèle, la conservation permet de ramener le problème à une seule concentration.

### Q2.3.1

> [!INDICATION]
> Écrire le terme de source de chaque espèce avec son coefficient stœchiométrique net. Examiner la somme lorsque les coefficients de diffusion sont égaux.

#### Solution

**i/** Chaque acte élémentaire augmente la quantité d’ADP d’une unité et diminue celle d’AMP d’une unité. Les deux équations sont

$$
\boxed{\partial_t X-D\partial_x^2X=k_1AX}
$$

$$
\boxed{\partial_t A-D\partial_x^2A=-k_1AX}
$$

**ii/** La somme $\Sigma=X+A$ obéit à la diffusion pure, la réaction conservant cette somme localement.

$$
\boxed{\partial_t\Sigma=D\partial_x^2\Sigma}
$$

> [!METHODE]
> La réaction conserve le nombre total de molécules du couple AMP/ADP dans ce schéma. Comme elles ont le même coefficient de diffusion, leur flux total est celui du gradient de la somme des concentrations.

### Q2.3.2

> [!INDICATION]
> Exprimer le réactif AMP à l’aide de la quantité conservée et de l’ADP, puis remplacer sa concentration dans le terme source.

#### Solution

On élimine $A$ par conservation locale, en remplaçant $A$ par $\Sigma_0-X$.

$$
\boxed{\partial_t X=D\partial_x^2X+k_1X(\Sigma_0-X)}
$$

> [!METHODE]
> Le terme de croissance comporte un facteur autocatalytique et un facteur de disponibilité du précurseur. Comparer leurs zéros pour retrouver les compositions homogènes stationnaires entre lesquelles le front se déplace.

### Q2.3.3

> [!INDICATION]
> Donner un nom à la coordonnée du front et appliquer deux fois la dérivation en chaîne dans la direction spatiale.

> [!INDICATION]
> Après division par D, comparer terme à terme avec la forme demandée et vérifier que chaque terme a les dimensions d’une concentration divisée par une longueur au carré.

#### Solution

On introduit $z=x-vt$. On a $\partial_t X=-v h'(z)$ et $\partial_x^2X=h''(z)$. La substitution dans l’équation précédente, puis la division par $D$, donnent

$$
\boxed{h''+2\zeta h'+\Gamma^2 I(h)=0}
$$

$$
\zeta=\frac{v}{2D}
$$

$$
\Gamma^2=\frac{k_1\Sigma_0}{D}
$$

$$
I(h)=h\left(1-\frac{h}{\Sigma_0}\right)
$$

$\zeta$ et $\Gamma$ sont en $\mathrm{m^{-1}}$. $\Gamma^2$ est en $\mathrm{m^{-2}}$ et $I(h)$ a l’unité d’une concentration, par exemple $\mathrm{mol\,L^{-1}}$.

> [!METHODE]
> Le profil est stationnaire pour un observateur qui suit le front. Le signe du terme issu de la dérivée temporelle dépend du choix de x − vt, qui correspond ici au déplacement vers les x croissants.

### Q2.3.4

> [!INDICATION]
> À l’avant du front, développer le terme de réaction au premier ordre en h et essayer une exponentielle décroissante de la coordonnée mobile.

> [!INDICATION]
> Si l’exposant a une partie imaginaire, que devient le signe de la concentration physique loin devant le front ?

#### Solution

À l’avant du front, $z\to+\infty$ et $h\ll\Sigma_0$. Le terme $I(h)$ s’y assimile à $h$. En testant une décroissance $h\propto e^{-\lambda z}$, on obtient

$$
\lambda^2-2\zeta\lambda+\Gamma^2=0
$$

Des racines complexes donneraient une queue oscillante, qui changerait de signe et ne pourrait représenter une concentration. Pour un front progressant vers la droite, la décroissance positive exige donc $\zeta\ge\Gamma$. Le seuil correspond à une racine double.

$$
v^*=2D\Gamma
$$

$$
\boxed{v^*=2\sqrt{Dk_1\Sigma_0}}
$$

Avec $\zeta>\Gamma$, les deux racines $\lambda_\pm=\zeta\pm\sqrt{\zeta^2-\Gamma^2}$ sont positives. Les solutions de la linéarisation sont alors des combinaisons d’exponentielles décroissantes. Au seuil, la racine double $\Gamma$ admet aussi la solution $z e^{-\Gamma z}$. Ce calcul caractérise l’avant du front, dans le domaine où la linéarisation est justifiée.

> [!METHODE]
> Le seuil vient de la possibilité d’un bord de front décroissant et positif. Un profil oscillant autour de la concentration nulle prendrait nécessairement des valeurs négatives.

### Q2.3.5

> [!INDICATION]
> Comparer une distance quadratique moyenne en diffusion à la loi distance égale vitesse multipliée par temps d’un front en translation.

#### Solution

En diffusion unidimensionnelle, on estime le temps de parcours avec le déplacement quadratique moyen. Pour un front à la vitesse minimale, on rapporte la distance à sa vitesse.

$$
\tau_{\mathrm{diff}}=\frac{L^2}{2D}
$$

$$
\tau_{\mathrm{onde}}=\frac{L}{v^*}
$$

Pour $L=1\,\mathrm{\mu m}$, on trouve

$$
\boxed{\tau_{\mathrm{diff}}\simeq 2{,}5\times10^{-3}\,\mathrm{s}}
$$

$$
\boxed{\tau_{\mathrm{onde}}\simeq 1{,}0\times10^{-4}\,\mathrm{s}}
$$

Le temps de parcours par propagation est environ $25$ fois plus court sur cette distance. L’estimation d’ordre de grandeur $L^2/D$ donne la même conclusion. Le rapport des durées croît comme $L$, puisque la diffusion prend un temps proportionnel à $L^2$ et la propagation un temps proportionnel à $L$.

Avec la convention unidimensionnelle, le rapport des temps s’écrit

$$
\frac{\tau_{\mathrm{diff}}}{\tau_{\mathrm{onde}}}=\frac{v^* L}{2D}
$$

La valeur trouvée pour $1\,\mathrm{\mu m}$ est une borne inférieure du rapport pour les distances considérées et des fronts de vitesse au moins $v^*$.

> [!METHODE]
> Faire d’abord les conversions en mètres et en secondes. La comparaison change avec la distance, car la diffusion ralentit à grande échelle en termes de vitesse moyenne de parcours.

## Diffusion micellaire

**Rappels de cours.** La micellisation change la taille hydrodynamique et le nombre de porteurs ioniques. Pour le calcul du coefficient collectif, retrouver la conservation de la quantité totale de tensioactif dans les équations avant de les transformer.

### Q2.3.6

> [!INDICATION]
> À température et viscosité fixées, relier le frottement de dilution au rayon hydrodynamique d’un monomère puis d’un agrégat.

#### Solution

Une micelle agrège $p$ monomères et possède un rayon hydrodynamique plus grand. Son frottement est alors plus grand et son coefficient de diffusion plus petit par la relation de Stokes–Einstein, $D=k_BT/f$.

$$
\boxed{D_p<D_1}
$$

> [!METHODE]
> Comparer les coefficients à milieu identique. Le rayon hydrodynamique est celui déduit du freinage dans le liquide et inclut les effets de la solvatation.

### Q2.3.7

> [!INDICATION]
> Identifier les porteurs de charge libres avant l’agrégation. Pour chacun, examiner ce que l’agrégation change à sa mobilité et à sa disponibilité.

#### Solution

Le laurylsulfate est un tensioactif anionique. Sous forme micellaire, les têtes sulfatées se déplacent avec un agrégat plus fortement freiné qu’un ion monomère. En outre, une partie des contre-ions $\mathrm{Na^+}$ se trouve associée à la micelle et la charge effective de l’agrégat est inférieure à la somme des charges nominales des monomères. **La contribution supplémentaire à la conductivité par mole de tensioactif est donc plus faible dans le régime micellaire.** Une conductivité par mole d’agrégats dépendrait aussi de la charge de chacun.

> [!METHODE]
> Pour interpréter la conductimétrie, raisonner par quantité de tensioactif ajouté. L’agrégation change le nombre de particules porteuses ainsi que la mobilité et la charge transportée.

### Q2.3.8

> [!INDICATION]
> Choisir une grandeur mesurable qui dépend de la population des porteurs de charge. Suivre cette grandeur sur des solutions préparées de part et d’autre du seuil.

#### Solution

Préparer une série de solutions aqueuses de concentrations analytiques connues, encadrant la CMC. Mesurer la conductivité de chacune avec la même cellule et à température constante, après stabilisation. Tracer la conductivité en fonction de la concentration totale en tensioactif. **L’abscisse d’intersection des portions quasi linéaires de part et d’autre de la rupture de pente donne la CMC.** La pente est plus faible au-dessus du seuil pour ce tensioactif ionique.

> [!METHODE]
> Pour une mesure de pente, contrôler la température et garder la même cellule. Ajuster les branches sur plusieurs mesures de chaque côté évite d’identifier le seuil à un point isolé.

### Q2.3.9

> [!INDICATION]
> Comparer l’échelle de taille indiquée à celle de la lumière visible. Choisir un angle de mesure qui sépare le signal dû aux agrégats du faisceau incident.

#### Solution

À des tailles de quelques centaines de nanomètres, les agrégats diffusent la lumière visible de manière appréciable. On éclaire des solutions de concentrations croissantes avec le même faisceau laser et on relève l’intensité diffusée de côté, par exemple à $90^\circ$. **Une augmentation de l’intensité diffusée ou un changement de pente au voisinage de la CMC révèle la formation d’agrégats.** Le signal des solutions sous le seuil sert de référence.

> [!METHODE]
> Une mesure latérale favorise la détection de la lumière redistribuée par les agrégats. Garder le même trajet optique et la même géométrie de détection rend les signaux comparables d’un échantillon à l’autre.

### Q2.3.10

> [!INDICATION]
> Écrire chacun des deux débits de l’équilibre, puis déduire la variation de monomères par disparition d’une micelle.

#### Solution

La dissociation nette vaut $k_d[M_p]-k_f[M_1]^p$ par unité de volume et de temps. Une micelle disparaît et $p$ monomères se forment pour chaque dissociation.

$$
\boxed{\partial_t[M_p]-D_p\partial_x^2[M_p]=-k_d[M_p]+k_f[M_1]^p}
$$

$$
\boxed{\partial_t[M_1]-D_1\partial_x^2[M_1]=p k_d[M_p]-p k_f[M_1]^p}
$$

> [!METHODE]
> Une vérification rapide consiste à additionner l’équation des monomères et p fois celle des micelles. Les termes de réaction doivent alors s’annuler, quelle que soit la concentration locale.

### Q2.3.11

> [!INDICATION]
> Développer la puissance de la concentration monomère à l’ordre un et utiliser l’égalité des débits directs et inverses au point de référence.

#### Solution

À l’équilibre homogène, $k_d C_p=k_f C_1^p$. La linéarisation de la vitesse de formation des micelles repose sur le développement

$$
(C_1+\sigma_1)^p=C_1^p+p C_1^{p-1}\sigma_1+O(\sigma_1^2)
$$

En posant $k_f'=k_f p C_1^{p-1}$, on obtient

$$
\boxed{\partial_t\sigma_p-D_p\partial_x^2\sigma_p=-k_d\sigma_p+k_f'\sigma_1}
$$

$$
\boxed{\partial_t\sigma_1-D_1\partial_x^2\sigma_1=p k_d\sigma_p-p k_f'\sigma_1}
$$

> [!METHODE]
> Les termes constants se compensent parce que l’état de référence est stationnaire. Le produit associant p monomères apporte un coefficient différentiel qui dépend de la concentration de référence, tandis que la dissociation est déjà linéaire.

### Q2.3.12

> [!INDICATION]
> Appliquer Laplace en gardant dans chaque équation la valeur initiale. Appliquer Fourier à la dérivée seconde.

> [!INDICATION]
> Ranger les inconnues dans l’ordre demandé et vérifier les signes des coefficients non diagonaux avant de calculer le déterminant.

#### Solution

La transformation temporelle remplace $\partial_t\sigma_j$ par $s\overline{\sigma}_j-\sigma_j(x,0)$. La transformation spatiale remplace $\partial_x^2$ par $-q^2$. Dans l’ordre $(p,1)$, les équations prennent donc la forme

$$
M\begin{pmatrix}\widetilde{\sigma}_p(q,s)\\\widetilde{\sigma}_1(q,s)\end{pmatrix} =\begin{pmatrix}\widehat{\sigma}_p(q,0)\\\widehat{\sigma}_1(q,0)\end{pmatrix}
$$

$$
\boxed{M=\begin{pmatrix}s+D_pq^2+k_d&-k_f'\\-p k_d&s+D_1q^2+p k_f'\end{pmatrix}}
$$

$$
\boxed{\det M=(s+D_pq^2)(s+D_1q^2)+k_d(s+D_1q^2)+p k_f'(s+D_pq^2)}
$$

À $q=0$, le déterminant devient $s(s+k_d+p k_f')$. La racine $s=0$ correspond à la conservation du nombre total de monomères libres ou engagés. L’autre racine, négative, correspond à la relaxation de l’écart local à l’équilibre chimique.

> [!METHODE]
> La condition initiale apparaît au second membre. Le déterminant décrit le système homogène associé, dont les zéros révèlent les modes qui existent en l’absence de forçage.

### Q2.3.13

> [!INDICATION]
> Après la substitution proposée, classer les termes en puissances de q. Isoler le coefficient de plus bas degré non nul.

> [!INDICATION]
> Rapprocher le rapport des facteurs cinétiques de l’équilibre monomères–micelles, puis lire les poids de la moyenne obtenue.

#### Solution

Après substitution de $s=-q^2D_M$, le produit des deux parenthèses diffusives de $\det M$ est d’ordre $q^4$. Le coefficient d’ordre $q^2$ donne

$$
k_d(D_1-D_M)+p k_f'(D_p-D_M)=0
$$

À l’équilibre, $k_d/k_f=K_M^{p-1}$. On obtient donc

$$
\frac{p k_f'}{k_d}=p^2\Theta_0^{p-1}
$$

$$
\boxed{D_M=\frac{D_1+p^2\Theta_0^{p-1} D_p}{1+p^2\Theta_0^{p-1}}}
$$

Le coefficient du mode diffusif est une moyenne pondérée de $D_1$ et de $D_p$. Lorsque la réponse de la population micellaire à la perturbation devient forte, son poids augmente et $D_M$ se rapproche de $D_p$. Le facteur $p^2$ combine les $p$ monomères d’une micelle et le facteur $p$ provenant de la dérivée de $[M_1]^p$.

Dans cette limite, $\sigma_p\simeq (k_f'/k_d)\sigma_1$. La perturbation totale à diffuser est $\sigma_1+p\sigma_p$. Le flux total correspondant est la somme du flux monomère et de $p$ fois le flux micellaire. En substituant la relation d’équilibre dans ces deux expressions, on retrouve le même $D_M$.

> [!METHODE]
> À grande longueur d’onde, le mode conservé évolue lentement, et le rapport des perturbations est proche de celui imposé par l’équilibre chimique local. Cette lecture donne un contrôle indépendant du calcul matriciel.

### Q2.3.14

> [!INDICATION]
> Traiter sous le seuil le cas où seuls les monomères sont présents. Au-dessus, comparer la variation du poids micellaire à celle du coefficient moyen.

#### Solution

Sous la CMC, le modèle ne compte que la diffusion des monomères avec $D_M=D_1$. À l’apparition des micelles, la branche micellaire commence à

$$
D^*=\frac{D_1+p^2(C^*/K_M)^{p-1}D_p}{1+p^2(C^*/K_M)^{p-1}}
$$

Pour $p>1$ et $C_1>C^*$, le poids $p^2(C_1/K_M)^{p-1}$ croît. **La branche au-dessus de la CMC décroît de $D^*$ vers $D_p$**, avec $D_p<D^*<D_1$. Le raccord en saut représente la limite du modèle à seuil abrupt de l’énoncé.

~~~text
 DM
 ↑
 D1 ───────────○
 │             ┆
 D*            ●╮
 │             ┆╰──╮
 │             ┆   ╰───────
 Dp ···········┆····················
 └─────────────┼───────────────────→ C1
               C*
~~~

> [!METHODE]
> Identifier trois ordonnées avant de tracer, celle du plateau des monomères, la valeur à l’entrée dans le régime micellaire, puis l’asymptote à grand poids micellaire. La forme du raccord dépend de la représentation de l’apparition des agrégats.

### Q2.3.15

> [!INDICATION]
> Dans l’analogie avec les protons, distinguer le transport d’un objet et la transmission d’une perturbation entre objets proches.

> [!INDICATION]
> Pour l’interprétation mécanique, examiner les forces entre agrégats et comparer la force de rappel d’une fluctuation à son freinage par le fluide.

#### Solution

**i/** À forte concentration, des tensioactifs peuvent passer d’une micelle à sa voisine par échange de monomères ou réorganisation temporaire des agrégats. La perturbation de concentration progresse alors par relais, comme le défaut protonique se propage le long de liaisons hydrogène dans l’eau. Ce transport peut être plus rapide que le déplacement brownien d’une micelle entière.

**ii/** Une perturbation de concentration engendre un gradient de pression osmotique. Des micelles rapprochées se repoussent, notamment du fait des têtes chargées. La force qui tend à homogénéiser la suspension peut alors croître et augmenter la diffusion collective. Pour une concentration molaire micellaire $c$ et une friction $f$ par micelle, un modèle à mobilité constante donne

$$
D_{\mathrm{coll}}=\frac{1}{\mathcal N_A f}\frac{\partial\Pi}{\partial c}
$$

Une pente osmotique $\partial\Pi/\partial c$ croissante peut compenser l’augmentation du frottement. **Les échanges entre micelles et les interactions collectives offrent ainsi deux mécanismes compatibles avec la remontée de $D_M$.**

Le second modèle revient à écrire le flux molaire $\vec J=-c\,\nabla\mu/(\mathcal N_A f)$. À température fixée, la relation $\nabla\Pi=c\,\nabla\mu$ pour cette description en fonction de $c$ donne le coefficient annoncé. Dans la limite diluée $\Pi=RTc$, il se réduit à $k_BT/f$, ce qui vérifie les unités et le raccord à Stokes–Einstein.

> [!METHODE]
> Une mesure de diffusion collective suit la relaxation d’un excès de concentration. Le frottement s’oppose au déplacement, tandis que les interactions entre particules changent la force qui ramène le système vers l’état uniforme.

## Bilan

La synthèse repose sur la protection sélective d’un diol, la formation de liaisons carbone–carbone par les organomagnésiens et les énolates, puis la construction de cycles et l’oxydation de sites choisis. Les arguments stéréochimiques mobilisent la chiralité du précurseur, l’encombrement des faces et la réversibilité des cétals.

En solution, la diffusion règle la fréquence des rencontres. La cinétique peut ensuite imposer un plateau, entretenir des oscillations, produire un front à vitesse minimale ou modifier le coefficient de transport collectif. Les résultats suivent de la conservation des espèces, des conditions aux limites et de l’analyse des perturbations.

**À refaire sur d’autres sujets**

- Partir du produit organique pour identifier la liaison qu’un mécanisme doit créer. Vérifier les liaisons, les charges, les doublets et le retour du catalyseur.
- Préparer un tracé cinétique à l’aide de ses limites ou du signe des dérivées. Pour un cycle, poser les extrema et leur ordre avant de choisir une loi temporelle.
- Écrire le bilan portant sur une espèce et chercher ensuite une combinaison conservée. Cette combinaison sert à contrôler une équation de réaction-diffusion et à choisir la perturbation pertinente.
- Pour déterminer un seuil ou un coefficient effectif, isoler le terme dominant dans le régime demandé et vérifier son unité. Relier le résultat au phénomène mesuré, comme le temps de propagation ou la relaxation d’une fluctuation.
