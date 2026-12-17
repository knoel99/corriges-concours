# Agro-Véto BCPST — Physique-chimie, analyse de documents scientifiques 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction (tour 1) | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

*Une sonde fluorescente pour les ions magnésium* · BCPST 2020. Sur les 44 questions, 38 sont entièrement traitées et quatre sont partielles (A9, B7, B10, B22). A6 et B8 sont hors couverture. La contradiction de légende de la figure 2 est explicitée en B21.

## A — Magnésium et chimie organique

### A1 — Configuration électronique

> [!INDICATION]
> Répartir douze électrons en commençant par les orbitales de plus basse énergie.

#### Solution

Pour l’atome neutre dans l’état fondamental, la configuration est $1s^2\,2s^2\,2p^6\,3s^2$, soit $[\mathrm{Ne}]3s^2$.

### A2 — Position et ion usuel

> [!INDICATION]
> Distinguer le nombre quantique de la couche externe du nombre d’électrons de valence.

#### Solution

La couche externe a $n=3$. Le magnésium occupe la troisième période et, avec deux électrons $s$ de valence, le groupe 2 des alcalino-terreux. Leur perte forme l’ion stable $\mathrm{Mg^{2+}}$, de configuration néon. Le métal a le nombre d’oxydation zéro et ses composés usuels le nombre +II.

### A3 — Glycérophosphates

> [!INDICATION]
> Utiliser la symétrie du glycérol et les deux acidités du phosphate.

#### Solution

À pH physiologique, supérieur à $pK_{a2}=6,2$, le monoester phosphorique est principalement sous forme dianionique. La substitution d’un alcool terminal donne $\mathrm{(O^-)_{2}P(=O)-O-CH_2-CH(OH)-CH_2OH}$, le glycérol-1-phosphate (deux énantiomères). La substitution de l’alcool central donne $\mathrm{HOCH_2-CH[O-P(=O)(O^-)_{2}]-CH_2OH}$, le glycérol-2-phosphate. Le document parle de glycérophosphate.

### A4 — Chiralité du produit terminal

> [!INDICATION]
> Comparer les atomes liés aux deux branches qui commencent par un méthylène.

#### Solution

Le dérivé substitué au centre possède deux bras $\mathrm{CH_2OH}$ identiques. Le dérivé terminal possède quatre substituants différents sur C2 et deux images spéculaires non superposables. Les priorités CIP sont OH, puis $\mathrm{CH_2OPO_3^{2-}}$, puis $\mathrm{CH_2OH}$, puis H. Une projection de Fischer du $(R)$ porte le bras phosphorylé en haut, $\mathrm{CH_2OH}$ en bas, OH à droite et H à gauche. Les liaisons horizontales viennent vers l’observateur.

### A5 — Production industrielle

> [!INDICATION]
> Relever les deux familles de procédés du document 1.

#### Solution

Le document cite l’électrolyse d’un sel fondu et la réduction thermique d’un composé du magnésium.

### A7 — Signe de l’enthalpie de réaction

> [!INDICATION]
> Appliquer la loi de Hess aux espèces et aux coefficients de l’équation.

#### Solution

Dans l’approximation d’Ellingham, $\Delta_r H^\circ$ est approchée par une constante dans l’intervalle étudié. Avec la réaction de l’énoncé, $\Delta_rH^\circ=2(147,1)-2307,1-2(-1236,5)-(-73,89)\simeq+534\ \mathrm{kJ\,mol^{-1}}$. La réaction absorbe de la chaleur : un apport compense cette absorption pour maintenir une température constante.

### A8 — Température, pression et quotient réactionnel

> [!INDICATION]
> Repérer quels constituants interviennent effectivement dans le quotient.

#### Solution

Le tableau donne $\Delta_rS^\circ\simeq+279\ \mathrm{J\,K^{-1}\,mol^{-1}}$, ce qui traduit notamment l’apparition d’un produit gazeux. Une hausse de température rend $\Delta_rG^\circ=\Delta_rH^\circ-T\Delta_rS^\circ$ moins positive et augmente $K$. Les phases condensées pures ayant une activité unité, $Q=(p_{Mg}/p^\circ)^2$. Diminuer la pression partielle du produit gazeux abaisse donc $Q$. L’évolution directe est favorisée lorsque $Q<K$.

### A9 — Rôle du magnésium dans le schéma 1

> [!INDICATION]
> Identifier le type de liaison carbone–métal créé.

#### Solution

Le métal intervient dans la chimie de Grignard. L’intermédiaire organomagnésien rend le carbone nucléophile et permet la création d’une nouvelle liaison carbone–carbone. La conduite expérimentale de l’étape n’est pas détaillée.

### A10 — Rapports frontaux en CCM

> [!INDICATION]
> Relier le déplacement à l’affinité pour la silice.

#### Solution

Le nouveau composé migre moins loin ($R_f=0,4$ contre 0,8). Son groupement carbonyle augmente ses interactions polaires avec la phase fixe. L’apparition d’une tache différente appuie une transformation. Ce seul rapport frontal ne permet ni d’identifier l’halogène conservé ni d’affirmer que la transformation est quantitative.

### A11 — Identité du produit A

> [!INDICATION]
> Croiser la température de fusion avec la bande du domaine d’empreinte.

#### Solution

La fusion à 48 °C se situe dans l’intervalle 45–50 °C du 4-chlorobenzaldéhyde. La bande à $1080\ \mathrm{cm^{-1}}$ appartient à l’intervalle de la liaison carbone aromatique–chlore donné en annexe. Ainsi A est $p\text{-}\mathrm{ClC_6H_4CHO}$. Les deux candidats possèdent un proton aldéhydique et deux paires de protons aromatiques équivalents, avec des multiplicités analogues. Sans spectres de référence, les petits écarts de déplacement chimique ne suffisent pas à les départager ici.

### A12 — Addition aldolique

> [!INDICATION]
> Localiser le carbone énolisable et l’électrophile.

#### Solution

La déprotonation en position alpha de la propanone forme un énolate, représenté par $\mathrm{CH_3COCH_2^-\leftrightarrow CH_3C(O^-)=CH_2}$. Le carbone nucléophile attaque le carbone du carbonyle aldéhydique et les électrons de la liaison $\pi$ vont sur O. La protonation donne $\mathrm{CH_3COCH_2CH(OH)C_6H_4Cl}$ (Cl en para), hydroxycétone B formée en mélange racémique en milieu achiral. L’auto-aldolisation de la propanone peut donner $\mathrm{CH_3COCH_2C(OH)(CH_3)_2}$. La déshydratation des aldols peut fournir les énones correspondantes, notamment $\mathrm{CH_3COCH{=}CHC_6H_4Cl}$.

### A13 — Rôle du dérivé de la proline

> [!INDICATION]
> Examiner si les deux faces de l’aldéhyde réagissent dans le même environnement.

#### Solution

P est chiral. La catalyse asymétrique rend diastéréoisomères les états de transition menant aux deux configurations de B. Des énergies d’activation différentes permettent d’obtenir préférentiellement $(4R)$-B.

### A14 — Cofacteur et couple rédox

> [!INDICATION]
> Suivre les équivalents réducteurs jusqu’à la cétone.

#### Solution

Le magnésium joue le rôle de cofacteur enzymatique suggéré par le document. Le couple $\mathrm{NAD^+/NADH}$ sert de transporteur d’équivalents réducteurs. L’oxydation du propan-2-ol en propanone réduit le NAD⁺ en NADH, lequel participe à la réduction de la cétone et régénère le NAD⁺. Le propan-2-ol est le réducteur consommé globalement.

### A15 — Stéréosélectivité et stéréospécificité

> [!INDICATION]
> Comparer deux substrats ne différant que par la configuration du centre initial.

#### Solution

C est le $(1R,3S)$-1-(4-chlorophényl)butane-1,3-diol, de chaîne $p\text{-}\mathrm{ClC_6H_4-CH(OH)-CH_2-CH(OH)-CH_3}$. Au C1, les priorités sont OH, aryle, $\mathrm{CH_2}$, H. Au C3, elles sont OH, le bras $\mathrm{CH_2CH(OH)Ar}$, méthyle, H. Pour tester la stéréospécificité, comparer les profils de produits issus séparément de $(4R)$-B et de $(4S)$-B et la configuration relative créée dans chaque cas. Une préférence pour un produit à partir d’un seul substrat démontre uniquement une stéréosélectivité.

## B — Structure de la sonde

### B1 — Configuration de la base de Schiff

> [!INDICATION]
> Comparer les groupes de plus haute priorité de part et d’autre de C=N.

#### Solution

Sur le C iminé, le groupe aromatique prime sur H. Sur N, le substituant azoté prime sur le doublet libre. Ces deux substituants de priorité supérieure sont de côtés opposés dans le document 3 : la double liaison est de configuration $E$.

### B2 — Sites donneurs du ligand

> [!INDICATION]
> Chercher dans le voisinage de l’imine un deuxième hétéroatome susceptible de porter une charge.

#### Solution

Les sites proposés pour la chélation sont l’azote iminé, dont le doublet est donneur, et l’oxygène du groupe phénolique voisin, sous forme phénolate après déprotonation. Leur proximité permet à un même ligand de se lier deux fois à $\mathrm{Mg^{2+}}$.

### B3 — Fonction principale du composé 1

> [!INDICATION]
> Identifier le motif comportant deux carbonyles et un oxygène pontant.

#### Solution

Il s’agit d’un anhydride d’acide carboxylique cyclique. L’eau hydrolyse cette fonction en diacide, ce qui explique sa sensibilité à l’humidité.

### B4 — Précurseur de l’anhydride

> [!INDICATION]
> Ouvrir formellement la liaison acyle–oxygène et restituer les deux groupes acides.

#### Solution

Le précurseur est l’acide 4-bromonaphtalène-1,8-dicarboxylique. Il porte deux groupes $\mathrm{-COOH}$ aux deux positions péri reliées par l’anhydride de 1 et le brome à la position inchangée. La perte nette d’une molécule d’eau explique le passage du diacide à l’anhydride.

### B5 — Première addition–élimination

> [!INDICATION]
> Suivre les doublets lors de la formation puis de la disparition de l’intermédiaire tétraédrique.

#### Solution

Écrivons $\mathrm{ArCOCl}$ pour l’un des carbonyles de D, l’autre restant inchangé. Le doublet de $\mathrm{BuNH_2}$ attaque le carbone du carbonyle et les électrons $\pi$ vont sur O. L’intermédiaire est $\mathrm{ArC(O^-)(Cl)(NH_2^+Bu)}$. Le doublet de O reforme C=O et les électrons de la liaison C–Cl partent sur Cl. La pyridine capte un proton de l’azote pour donner l’amide $\mathrm{ArCONHBu}$ et l’ion pyridinium. Un transfert de proton avant l’élimination représente une autre écriture du même bilan.

### B6 — Aromaticité du noyau

> [!INDICATION]
> Tester la conjugaison, la géométrie et le nombre d’électrons.

#### Solution

Les dix carbones $sp^2$ du naphtalène forment un système cyclique plan conjugué. Leurs orbitales p se recouvrent et les cinq liaisons doubles fournissent dix électrons $\pi$, soit $4n+2$ avec $n=2$. Le système satisfait au critère de Hückel.

### B7 — Substitution sur le noyau aromatique

> [!INDICATION]
> Faire le bilan du nombre de liaisons au carbone qui porte initialement le brome.

#### Solution

Le doublet de l’oxygène du méthanolate crée une liaison avec le carbone portant Br. Ce carbone devient tétraédrique et porte à la fois Br et OMe. Le déplacement des liaisons $\pi$ place la charge négative sur plusieurs carbones du noyau, dont des positions permettant sa délocalisation sur les oxygènes des carbonyles de l’imide. La reformation de la liaison $\pi$ au carbone attaqué s’accompagne de la rupture C–Br vers Br, restituant l’aromaticité. Les formules individuelles de mésomérie ne sont pas dessinées.

### B9 — Rôle de l’acide dans la réaction de Duff

> [!INDICATION]
> Comparer les espèces présentes au début et à la fin du mécanisme.

#### Solution

L’acide trifluoroacétique est un catalyseur acide de Brønsted. Il protonne des intermédiaires et facilite les transferts de proton, puis est régénéré. Il n’apparaît donc pas dans le bilan net.

### B10 — Hydrolyse finale de l’iminium

> [!INDICATION]
> Suivre l’oxygène de l’eau jusqu’au carbonyle de l’aldéhyde.

#### Solution

En notant Ar le groupe 2-hydroxyphényle et $\mathrm{NR_2}$ l’azote du squelette polyaminé, l’addition de l’eau à l’iminium donne Int1, $\mathrm{ArCH(OH_2^+)NR_2}$. Un transfert de proton de l’oxonium vers l’amine donne Int2, $\mathrm{ArCH(OH)N^+HR_2}$. Le doublet de O reforme le carbonyle tandis que la liaison C–N cède ses électrons à N. La perte d’un proton par l’oxygène restitue l’aldéhyde et l’acide du milieu. Ces formules isolent les liaisons modifiées et les charges. Le squelette complet et les flèches sur les intermédiaires ne sont pas reproduits.

### B11 — Position de la nouvelle liaison

> [!INDICATION]
> Identifier le premier stade où le carbone aromatique concerné se lie au fragment entrant.

#### Solution

L’étape c du schéma 4 crée la liaison C–C sur le carbone ortho du phénol. Le groupe hydroxyle active les positions ortho et para par mésomérie. Une interaction de type liaison hydrogène entre le OH et un atome d’azote du réactif peut rapprocher et orienter celui-ci vers l’ortho. C’est la position de la formylation que décrit le schéma.

### B12 — Attribution des signaux du butyle

> [!INDICATION]
> Partir du méthylène porté par l’azote et terminer au méthyle terminal.

#### Solution

Le $\mathrm{NCH_2}$ est le plus déblindé, à 4,20 ppm (triplet, 2 H, méthylène voisin). Les deux $\mathrm{CH_2}$ internes apparaissent en multiplets de 2 H vers 1,72 et 1,46 ppm, dans cet ordre en s’éloignant de N. Le $\mathrm{CH_3}$ terminal est le triplet de 3 H à 1,00 ppm. Les neuf protons restants observés entre 7,50 et 8,82 ppm sont compatibles avec les protons aromatiques et le $\mathrm{CH{=}N}$. Les échanges rendent les protons OH et NH peu fiables dans ce spectre.

## B — Mesures spectroscopiques et sélectivité

### B13 — Sensibilité de l’absorbance

> [!INDICATION]
> Comparer les amplitudes de variation plutôt que la seule position du maximum.

#### Solution

Les spectres d’absorption des différentes solutions se recouvrent largement et leur maximum se déplace peu. La variation d’absorbance pour la gamme étudiée est faible, donnant une sensibilité médiocre au magnésium. Le signal de fluorescence varie bien davantage dans les mêmes conditions.

### B14 — Longueur d’onde d’excitation

> [!INDICATION]
> Examiner l’absorption du complexe, puis la longueur d’onde à laquelle sera lu le signal.

#### Solution

À 397 nm, le complexe absorbe fortement près de son maximum et l’absorbance y augmente avec l’ajout de magnésium. Le nombre de molécules excitées est ainsi favorable. Cette excitation est bien séparée du maximum d’émission à 523 nm, ce qui permet de recueillir la fluorescence verte à une autre longueur d’onde.

### B15 — Lecture d’une concentration inconnue

> [!INDICATION]
> Utiliser la droite dans le sens inverse de l’étalonnage.

#### Solution

Dans des conditions identiques aux étalons, on lit la fluorescence maximale à 523 nm après excitation à 397 nm. L’équation du document 4 donne $c_{Mg}=(I_{\max}-146,8)/2395$ en $\mathrm{\mu mol\,L^{-1}}$. La mesure doit relever du domaine linéaire et toute dilution de l’échantillon est reportée à la fin.

![Figure 1 — Lecture de la concentration et de la composition](figures/lectures.svg)

### B16 — Choix des ions interférents

> [!INDICATION]
> Distinguer compétition chimique et abondance dans le milieu visé.

#### Solution

Le document inclut les alcalino-terreux chimiquement proches du magnésium, notamment le calcium, des ions abondants en milieu biologique comme sodium et potassium et des métaux à diverses charges et affinités pour des ligands N,O. Cette série recherche les faux signaux et l’inhibition de fluorescence. L’aluminium ou le plomb illustrent aussi des interférences éventuelles hors des seuls constituants physiologiques majoritaires.

### B17 — Autres réponses positives

> [!INDICATION]
> Comparer le signal de chaque ion seul au blanc.

#### Solution

Le calcium et le baryum augmentent nettement la fluorescence du ligand, avec un effet inférieur à celui du magnésium. Ces deux ions alcalino-terreux portent la même charge +2 et peuvent se coordonner aux mêmes types de sites oxygénés.

### B18 — Inhibition de la fluorescence

> [!INDICATION]
> Comparer les grandes barres du second histogramme au signal du magnésium seul.

#### Solution

Les signaux les plus abaissés restent voisins de 2 600 unités contre un peu plus de 3 000 pour Mg seul. Les diminutions les plus nettes concernent notamment $\mathrm{Cu^{2+}}$ et $\mathrm{Co^{2+}}$, deux cations métalliques de transition divalents. La baisse réduit la concentration apparente déduite d’un étalonnage sans interférent.

## B — Stœchiométrie par la méthode de Job

### B19 — Bilans de la méthode de Job

> [!INDICATION]
> Raisonner en quantité de matière avant de diviser par le volume final.

#### Solution

Avec $V=V_L+V_M$, $x=V_L/V$ et $\mathrm{M}+n\mathrm L\rightleftharpoons\mathrm{ML}_n$, le tableau en moles est le suivant.

| État | M | L | Complexe |
| --- | --- | --- | --- |
| Initial | $(1-x)c_0 V$ | $xc_0 V$ | $0$ |
| Variation | $-\xi$ | $-n\xi$ | $+\xi$ |
| Équilibre | $(1-x)c_0V-\xi$ | $xc_0V-n\xi$ | $\xi$ |

Posons $c_C=\xi/V$. La division de la dernière ligne par $V$ donne $c_M=(1-x)c_0-c_C$ et $c_L=xc_0-nc_C$.

### B20 — Dérivée de la concentration en complexe

> [!INDICATION]
> Traiter les deux concentrations libres comme des fonctions de la composition du mélange.

#### Solution

Pour des solutions diluées, $\beta_n=(c_C/c^\circ)/[(c_M/c^\circ)(c_L/c^\circ)^n]$. À température fixée, $c_C=\beta_n c_M c_L^n/(c^\circ)^n$. En dérivant le produit, $c_C'=\beta_n c_L^{n-1}[c_Lc_M'+nc_Mc_L']/(c^\circ)^n$, où les primes désignent les dérivées par rapport à $x$. C’est la relation III.

### B21 — Stœchiométrie au maximum

> [!INDICATION]
> Vérifier à quelle espèce correspond la fraction utilisée dans le document 6.

#### Solution

Au maximum $c_C'=0$, les bilans donnent $c_M'=-c_0$ et $c_L'=c_0$. Il suit de la relation III que $c_L=nc_M$. En reportant les bilans, $xc_0-nc_C=n[(1-x)c_0-c_C]$, soit $n=x/(1-x)$. Avec $x\simeq0,66$ pris comme fraction de **ligand** au sens du document 6, $n\simeq2$, donc $\mathrm{MgL_2}$. La légende de la figure 2 annonce cependant une fraction de magnésium. Sa lecture littérale inverse le rapport. La définition du document 6, la neutralité demandée en B22 et la charge du phénolate motivent le choix retenu.

### B22 — Neutralité et chélation

> [!INDICATION]
> Compter les charges de chaque ligand avant de fixer leur nombre autour du métal.

#### Solution

Le modèle contient un Mg²⁺ entre deux exemplaires de la sonde, chacun déprotoné sur son OH phénolique et donc porteur d’une charge −1. Chaque ligand fournit son O phénolate et le N de son imine. Le motif central est $\mathrm{(N,O^-)L\!\to\! Mg^{2+}\!\leftarrow\!L(O^-,N)}$, avec deux liaisons de coordination par ligand. La charge totale est nulle. Le motif donne la connectivité de coordination sans reproduire la formule topologique complète des deux ligands.

### B23 — Estimation de la constante de formation

> [!INDICATION]
> Retrouver les trois concentrations intervenant dans la loi d’action de masse.

#### Solution

Pour un mélange de Job de $c_0$ et $x$ connus, convertir d’abord l’intensité corrigée du blanc en concentration de complexe par un facteur de réponse déterminé avec les étalons. Si le ligand en excès des étalons complexe quantitativement le magnésium, la concentration analytique en métal y donne celle du complexe. Dans le mélange, calculer ensuite $c_M=(1-x)c_0-c_C$ et $c_L=xc_0-2c_C$. En déduire $\beta_2=(c^\circ)^2 c_C/(c_Mc_L^2)$ et confronter les résultats obtenus pour plusieurs mélanges, en évitant les concentrations libres trop proches de zéro.

## C — Incertitudes et applications

### C1 — Origine des incertitudes de détection

> [!INDICATION]
> Distinguer une répétabilité mesurée d’une incertitude sur le modèle d’étalonnage.

#### Solution

L’écart-type sur des répétitions du blanc représente une évaluation de type A. Les volumes, la concentration des étalons, la calibration instrumentale et la pente de la régression ajoutent d’autres composantes. Il faut prendre en compte leurs incertitudes-types, propager les incertitudes jusqu’au signal ou à la concentration et tenir compte d’éventuelles corrélations. Le seuil ne se réduit alors plus aux seules fluctuations mesurées du blanc divisées par une pente supposée exacte.

### C2 — Limite de détection

> [!INDICATION]
> Respecter l’unité portée par la pente de la droite.

#### Solution

$c_{LD}=3\times40/2395\simeq0,050\ \mathrm{\mu mol\,L^{-1}}=5,0\times10^{-8}\ \mathrm{mol\,L^{-1}}$. Le document 1 place environ 1 % d’une mole dans les liquides extracellulaires, soit environ $10^{-2}$ mol pour un volume de l’ordre de dizaines de litres : la concentration totale correspondante est de l’ordre du millimolaire et dépasse largement le seuil. Cela rend la sensibilité plausible. La fraction libre effectivement accessible à la sonde et les effets de matrice doivent encore être distingués.

### C3 — Solvant de la sonde

> [!INDICATION]
> Examiner les parties aromatiques du ligand au regard du milieu aqueux cellulaire.

#### Solution

Les surfaces aromatiques étendues rendent la sonde peu soluble dans l’eau. Le DMSO facilite sa mise en solution et son introduction dans le milieu aqueux. Sa présence peut cependant perturber les membranes et la viabilité cellulaire, ce qui impose de distinguer ses effets de ceux du ligand dans l’interprétation.

### C4 — Interprétation des images confocales

> [!INDICATION]
> Comparer le canal vert avec le fond clair pour les deux lignes du document 7.

#### Solution

Avec la sonde seule, les cellules sont visibles en fond clair et le canal vert présente peu de signal. Après addition de magnésium, le signal vert se superpose aux cellules. Les images montrent donc une réponse à la présence de magnésium dans ce contexte cellulaire. Sans étalonnage intracellulaire ni contrôle de localisation plus fin, l’image ne fournit pas directement une concentration absolue.

### C5 — Fluorescence de la sonde à cuivre libre

> [!INDICATION]
> Chercher quelles interactions peuvent rigidifier les liaisons imines avant la complexation.

#### Solution

Les groupes phénoliques voisins des imines peuvent former des liaisons hydrogène intramoléculaires O–H···N. Ces interactions, renforcées par le squelette conjugué, restreignent l’isomérisation autour de C=N. La désactivation non radiative est alors limitée et la forme libre peut émettre un photon de fluorescence.

### C6 — Choisir le sens de variation du signal

> [!INDICATION]
> Distinguer l’absence de l’analyte de l’absence de sonde fonctionnelle.

#### Solution

Avec une sonde qui s’allume, un signal sur fond sombre indique la présence de l’analyte. Un autre ion fluorescent peut simuler ce signal et un inhibiteur peut masquer la présence de l’analyte. Avec une sonde qui s’éteint, l’état initial lumineux permet de vérifier que la sonde est fonctionnelle. Une extinction due au photoblanchiment, à la perte de sonde ou à un interférent peut toutefois simuler la présence du métal. À l’inverse, une fluorescence de fond peut empêcher de voir l’extinction. Le choix dépend donc du fond, des témoins et du type d’erreur le plus gênant pour la mesure.
