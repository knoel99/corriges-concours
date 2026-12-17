# Centrale-Supélec PC — Chimie 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve de biomimétisme (4 h, calculatrice autorisée) comporte deux parties indépendantes. La première étudie la catalyse acido-basique par la 2-hydroxypyridine : mutarotation, tautomérie, méthylation et substitution nucléophile aromatique. La seconde relie la synthèse d’un ligand à la structure, à la thermodynamique de formation et à l’activité d’un complexe du zinc. Pour les graphiques absents de l’extraction, on distingue la prédiction calculable de sa vérification expérimentale.

## Partie I — Étude d’un catalyseur bifonctionnel

### I.A — Étude cinétique de la mutarotation du glucose, avec ou sans catalyse

**I.A.1) Hémiacétalisation du D-glucose**

### Q1
#### Solution

L’oxygène de l’aldéhyde en C1 capte un proton de $\mathrm{H_3O^+}$. Un doublet de l’oxygène du groupe OH de C5 attaque alors C1 ; les électrons $\pi$ de la liaison carbonyle se déplacent sur son oxygène. Il se forme une liaison C1–O5 et un oxonium cyclique, O5 portant encore H. L’eau déprotone O5 et régénère $\mathrm{H_3O^+}$. **L’ancien oxygène carbonylé porte le OH hémiacétalique ; O5 est l’oxygène du cycle.**

### Q2
#### Solution

Projection de Haworth, les liaisons verticales aux substituants étant précisées sous le schéma :

```text
          C5────O5
         /        \
        C4         C1
         \        /
          C3────C2
```

Le substituant $\mathrm{CH_2OH}$ de C5 est **en haut**. Les OH de C2, C3 et C4 sont respectivement **en bas, en haut et en bas**. En C1, une liaison ondulée au OH représente les deux configurations possibles. À chaque centre, H est sur la face opposée au substituant indiqué.

### Q3
#### Solution

Les deux chaises sont décrites dans le même conformère ${}^{4}C_1$ ; chaque case place le substituant autre que H.

| Anomère | C1 : OH | C2 : OH | C3 : OH | C4 : OH | C5 : $\mathrm{CH_2OH}$ |
|---|---|---|---|---|---|
| $\alpha$-D | axial bas | équatorial bas | équatorial haut | équatorial bas | équatorial haut |
| $\beta$-D | équatorial haut | équatorial bas | équatorial haut | équatorial bas | équatorial haut |

### Q4
#### Solution

**La forme $\beta$ est la chaise dont tous les substituants autres que H sont équatoriaux.** La forme $\alpha$ présente en plus des interactions 1,3-diaxiales dues au OH anomérique axial.

**I.A.2) Équilibre entre les deux stéréoisomères cycliques du D-glucose**

### Q5
#### Solution

La loi de Biot est additive. Les deux anomères ayant la même masse molaire, leurs fractions massiques sont leurs fractions molaires. Le pouvoir rotatoire spécifique du mélange à l’équilibre est $10{,}5/(2\times0{,}1)=52{,}5$ dans les unités du sujet. D’où

$$x_\alpha=\frac{52{,}5-18{,}7}{112-18{,}7}=0{,}362.$$

En assimilant le rapport des activités au rapport des concentrations :

$$\boxed{K^\circ_{\alpha\to\beta}=\frac{1-x_\alpha}{x_\alpha}\simeq1{,}76}$$

**I.A.3) Étude cinétique de la mutarotation du glucose**

### Q6
#### Solution

La conservation du glucose donne $\mathrm d[\alpha]/\mathrm dt=-(k_1+k_{-1})[\alpha]+k_{-1}c_{\rm tot}$, où les concentrations sont molaires. L’angle $\theta$ étant affine en $[\alpha]$,

$$\theta(t)-\theta_\infty=(\theta_0-\theta_\infty)\exp[-(k_1+k_{-1})t].$$

Pour cette série, $\theta_0=40{,}77^\circ$ par la loi de Biot, et $\theta_\infty\simeq19{,}0^\circ$ d’après le dernier point. La pente du tracé de $\ln[(\theta_0-\theta_\infty)/(\theta(t)-\theta_\infty)]$ en fonction de $t$, hors plateau, vaut environ $2{,}6\times10^{-3}\ \mathrm{s^{-1}}$.

L’angle du $\beta$ pur à cette concentration serait $\theta_\beta^*=6{,}81^\circ$. Le plateau donne indépendamment le rapport $k_1/k_{-1}=(\theta_0-\theta_\infty)/(\theta_\infty-\theta_\beta^*)\simeq1{,}79$. En partageant la somme selon ce rapport :

$$\boxed{k_1\simeq1{,}67\times10^{-3}\ \mathrm{s^{-1}}}$$

$$\boxed{k_{-1}\simeq9{,}3\times10^{-4}\ \mathrm{s^{-1}}}$$

**Le rapport est compatible avec 1,76**, compte tenu de la précision du plateau.

**I.A.4) Catalyse acido-basique de la mutarotation du glucose**

### Q7
#### Solution

$k_0$ représente la contribution indépendante du pH, qui peut inclure l’action du solvant. $k_h[\mathrm{H_3O^+}]$ et $k_w[\mathrm{HO^-}]$ représentent les contributions de catalyse acide et basique, respectivement. Les voies agissant en parallèle, leurs vitesses s’ajoutent. $k_h$ et $k_w$ s’expriment en $\mathrm{L\,mol^{-1}\,s^{-1}}$.

### Q8
#### Solution

Posons $h=10^{-\mathrm{pH}}$ et $c^\circ=1\ \mathrm{mol\,L^{-1}}$. En solution assimilée à une solution idéale,

$$k=k_0+c^\circ\left(k_hh+\frac{k_wK_e}{h}\right).$$

La dérivée en $h$ s’annule pour $h^2=k_wK_e/k_h$ ; la dérivée seconde est positive. Ainsi,

$$\boxed{\mathrm{pH}_{\min}=\frac{1}{2}\left(\mathrm pK_e+\log_{10}\frac{k_h}{k_w}\right)}$$

**Au minimum, les deux contributions catalytiques sont égales.** En s’en écartant, on accélère la réaction soit par les ions oxonium, soit par les ions hydroxyde.

### I.B — Propriétés acido-basiques et forme tautomère de la 2-hydroxypyridine

### Q9
#### Solution

Une basicité divisée par $10^4$ abaisse de 4 le $\mathrm pK_a$ de l’acide conjugué : $5{,}3-4=1{,}3$. Une acidité divisée par $10^2$ élève le $\mathrm pK_a$ de HP : $9{,}9+2=11{,}9$.

```text
pH croissant          1,3                       11,9
        H₂P⁺           |            HP            |           P⁻
```

$\mathrm{H_2P^+}$ est la 2-hydroxypyridine protonée sur N ; HP est l’ensemble neutre lactime/lactame ; $\mathrm{P^-}$ est l’anion pyridin-2-olate, à charge délocalisée sur O et N. À chaque frontière, les deux formes voisines sont en quantités égales dans l’approximation idéale.

### Q10
#### Solution

**1b est la pyridin-2(1H)-one.** Sa structure est le cycle de séquence $\mathrm{NH-C(=O)-CH=CH-CH=CH}$, le dernier CH étant relié à NH. Par rapport à 1a, le H du OH est sur N et la liaison $\mathrm{N=C(OH)}$ est devenue $\mathrm{NH-C(=O)}$.

### Q11
#### Solution

Par un cycle d’atomisation, en utilisant les enthalpies moyennes de dissociation et en supprimant les liaisons communes :

$$\Delta_{\rm r}H^\circ\simeq D(\mathrm{C=N})+D(\mathrm{C-O})+D(\mathrm{O-H})-D(\mathrm{C-N})-D(\mathrm{C=O})-D(\mathrm{N-H}).$$

$$\boxed{\Delta_{\rm r}H^\circ\simeq(615+351+464)-(293+730+390)=+17\ \mathrm{kJ\,mol^{-1}}}$$

L’estimation est enthalpiquement favorable à 1a. **Elle ne suffit pas à prévoir la prédominance** : c’est $\Delta_{\rm r}G^\circ$, et non $\Delta_{\rm r}H^\circ$, qui fixe $K^\circ$. Le rapport gazeux mesuré donne $K^\circ_{1a\to1b}=1/2{,}5=0{,}40$.

### Q12
#### Solution

4 bloque la structure lactime et 5 la structure lactame. Notons $x_b$ la fraction de lactame. À chaque longueur d’onde, avec les modèles de référence :

$$\frac{A_1}{\ell c_1}\simeq(1-x_b)\varepsilon_4+x_b\varepsilon_5.$$

Les bandes de 4, notamment vers 274 et 281 nm, signalent la lactime ; une bande caractéristique de 5 signale le lactame. **Comparer les spectres ramenés à la même concentration** permet d’estimer $x_b$, puis $K=x_b/(1-x_b)$. Le renforcement relatif des bandes de 5 quand $T$ augmente signalerait un déplacement vers 1b ; leur affaiblissement, le déplacement inverse. Les courbes de la figure 4 manquent : ni ce sens de variation ni une proportion mesurée dans le chloroforme ne sont lisibles.

### I.C — Activité catalytique bifonctionnelle de la 2-hydroxypyridine

### Q13
#### Solution

**Le phénol est un acide de Brønsted** : il peut céder un proton à l’oxygène cyclique lors de l’ouverture de l’hémiacétal. **La pyridine est une base de Brønsted** : son doublet azoté permet de capter le proton du OH anomérique. Cela facilite la reformation de l’aldéhyde.

### Q14
#### Solution

Dans la forme lactime, orienter N vers le H du OH anomérique et O–H vers l’oxygène cyclique O5. Dans la même étape :

- N accepte le proton du OH anomérique, dont l’oxygène forme $\mathrm{C1=O}$ ;
- la liaison C1–O5 se rompt et O5 reçoit le proton du OH de HP ;
- le motif $\mathrm{N=C-OH}$ du catalyseur devient $\mathrm{NH-C=O}$.

On obtient **l’aldéhyde ouvert portant C5–OH et la forme lactame**, sans intermédiaire à charges séparées. La fermeture par l’autre face de l’aldéhyde, avec les transferts inverses assistés par le lactame, donne l’autre anomère et régénère la lactime.

### Q15
#### Solution

En unités de $10^{-6}\ \mathrm{s^{-1}}$, le fond vaut 1,3. À $0{,}1\ \mathrm{mol\,L^{-1}}$, les incréments valent 0,4 pour le phénol et 4,8 pour la pyridine. Des actions indépendantes donneraient $1{,}3+0{,}4+4{,}8=6{,}5$ ; le mélange donne **131, soit environ 20 fois plus que la prévision additive**. Il y a coopération acide-base.

HP à $0{,}00099\ \mathrm{mol\,L^{-1}}$ donne déjà 143, comparable à 131 avec environ cent fois moins de molécules de HP que de chacune des espèces du mélange. À $0{,}099\ \mathrm{mol\,L^{-1}}$, HP donne 3000, **environ 23 fois la valeur du mélange**. La proximité des deux sites facilite le double transfert concerté. Multiplier $[\mathrm{HP}]$ par 100 ne multiplie $k$ que par 21 environ : les deux mesures ne décrivent pas une contribution simplement proportionnelle à $[\mathrm{HP}]$ sur tout l’intervalle.

### I.D — Méthylation de la 2-hydroxypyridine

**I.D.1) Alkylation des ions énolate**

### Q16
#### Solution

$$\mathrm{CH_3-C(=O)-CH_2^-}\ \longleftrightarrow\ \mathrm{CH_3-C(O^-)=CH_2}.$$

Les deux sites nucléophiles sont **le carbone en $\alpha$ du carbonyle et l’oxygène**. Les deux méthyles de l’acétone de départ sont équivalents.

### Q17
#### Solution

La HO de l’énolate, orbitale donneuse, présente un coefficient de plus grand module sur le carbone en $\alpha$ que sur O. Sous contrôle orbitalaire, l’interaction avec l’orbitale acceptrice du méthylant favorise donc **PC, la butan-2-one**. Sous contrôle de charge, O, plus électronégatif et porteur d’une forte densité négative, peut réagir préférentiellement : on obtient **PO, $\mathrm{CH_2=C(OCH_3)CH_3}$**.

**I.D.2) Synthèse de la 2-méthoxypyridine**

### Q18
#### Solution

HP est le substrat à méthyler. Le carbonate d’argent apporte une base permettant la déprotonation de HP ; l’argent piège l’iodure en AgI très peu soluble. L’hexane est le solvant aprotique peu polaire. $\mathrm{CH_3I}$ est l’électrophile donneur de méthyle.

$$n(\mathrm{CH_3I})=\frac{\rho V}{M}=\frac{2{,}28\times2{,}0}{141{,}94}\ \mathrm{mol}\simeq32\ \mathrm{mmol}.$$

Pour $2{,}1\ \mathrm{mmol}$ de HP monométhylée, cela représente **environ 15 équivalents**.

### Q19
#### Solution

Les trois extractions au dichlorométhane transfèrent le produit organique neutre dans les phases organiques, que l’on réunit. Le sulfate de magnésium anhydre fixe les **traces d’eau dissoutes** dans cet extrait. On filtre le desséchant avant d’évaporer le solvant.

### Q20
#### Solution

$$\boxed{\eta=\frac{n(\text{2-méthoxypyridine isolée})}{n_0(\mathrm{HP})}=\frac{0{,}40}{2{,}1}\simeq19\,\%}$$

Le rendement isolé est faible. Il ne permet pas de départager conversion incomplète, formation d’un autre produit et pertes à l’isolement.

**I.D.3) Obtention de la N-méthylpyridone**

### Q21
#### Solution

La potasse déprotone HP ; la déprotonation du NH de la pyridone donne la forme limite $\mathrm{-N^--C(=O)-}$ de l’anion ambident. L’azote attaque par $\mathrm{S_N2}$ un carbone méthylique du sulfate de diméthyle, avec départ de $\mathrm{CH_3OSO_3^-}$. Le produit est **la N-méthylpyridin-2-one**. La solvatation de l’oxygène anionique par l’alcool peut contribuer à favoriser l’attaque par N.

### I.E — Étude cinétique d’une substitution nucléophile catalysée par la 2-hydroxypyridine

### Q22
#### Solution

IR est **l’adduit $\sigma$ zwitterionique**. Le carbone C2, devenu tétraédrique, porte à la fois F et l’azote de la pipéridine. Cet azote conserve H et porte une charge $+1$. La charge négative du cycle désaromatisé se répartit sur C1 et C3 (ortho de C2) et C5 (para). Deux prolongements de la délocalisation sont :

$$\mathrm{C_1^--C{\equiv}N}\ \longleftrightarrow\ \mathrm{C_1=C=N^-},$$

$$\mathrm{C_5^--N^+(=O)O^-}\ \longleftrightarrow\ \mathrm{C_5=N^+(O^-)_{2}}.$$

Les groupes cyano et nitro, attracteurs par effets inductif et mésomère, stabilisent ainsi l’adduit d’addition.

### Q23
#### Solution

Il n’y a qu’une étape commune de formation de IR. Après le transitoire, l’approximation d’état quasi stationnaire donne

$$0\simeq k_1[\mathbf 3][\mathrm{Pip}]-(k_{-1}+k_2+k_3[\mathrm{HP}])[\mathrm{IR}].$$

Les deux éliminations sont prises irréversibles ; leurs vitesses s’ajoutent. Avec $v=(k_2+k_3[\mathrm{HP}])[\mathrm{IR}]$ :

$$\boxed{v=k_{\rm app}[\mathbf 3][\mathrm{Pip}]}$$

$$\boxed{k_{\rm app}=k_1\frac{k_2+k_3[\mathrm{HP}]}{k_{-1}+k_2+k_3[\mathrm{HP}]}}$$

Pour une expérience, on suppose la concentration en catalyseur libre pratiquement constante.

### Q24
#### Solution

Posons $b=k_2+k_3[\mathrm{HP}]$. Alors $k_{\rm app}=k_1/(1+k_{-1}/b)$.

- Si $k_{-1}\gg b$, $k_{\rm app}\simeq k_1 b/k_{-1}$. HP accélère sensiblement la réaction dès que $k_3[\mathrm{HP}]$ est comparable ou supérieur à $k_2$.
- Si $k_{-1}\ll b$, **$k_{\rm app}\simeq k_1$**. Presque tout IR formé aboutit déjà au produit ; ajouter davantage de HP a peu d’effet. Si $k_{-1}\ll k_2$ dès le départ, même l’introduction de HP est inefficace.

### Q25
#### Solution

Dans le premier régime de Q24, le tracé est affine :

$$k_{\rm app}\simeq\frac{k_1k_2}{k_{-1}}+\frac{k_1k_3}{k_{-1}}[\mathrm{HP}].$$

**Pente divisée par ordonnée à l’origine : $k_3/k_2$**, en $\mathrm{L\,mol^{-1}}$. Hors de cette approximation, si le plateau $k_1$ est déterminé, on trace plutôt

$$\frac{k_{\rm app}}{k_1-k_{\rm app}}=\frac{k_2+k_3[\mathrm{HP}]}{k_{-1}},$$

qui fournit le même rapport par pente sur ordonnée à l’origine.

### Q26
#### Solution

Seul 6 absorbe : $A=\varepsilon\ell[\mathbf 6]$. Pour une transformation complète du substrat limitant, $A_{\rm fin}=\varepsilon\ell[\mathbf 3]_i$, où $i$ désigne le mélange à l’instant initial. Par Q23, $A'(0)=\varepsilon\ell k_{\rm app}[\mathbf 3]_i[\mathrm{Pip}]_i$. Ainsi, dans le régime initial de mesure,

$$\boxed{A(t)\simeq k_{\rm app}[\mathrm{Pip}]_i A_{\rm fin}t}$$

Le $[\mathrm{Pip}]_0$ de la formule demandée doit être la concentration **après mélange** : $2{,}4\times10^{-3}\ \mathrm{mol\,L^{-1}}$ pour un volume total de 2 mL, et non la concentration de la solution mère. Corriger ce volume si l’ajout de HP n’est pas négligeable.

### Q27
#### Solution

Les débuts des courbes doivent être rectilignes, d’ordonnée à l’origine nulle après correction du blanc. Leurs pentes divisées par $A_{\rm fin}[\mathrm{Pip}]_i$ doivent varier avec $[\mathrm{HP}]$ suivant Q23. **Une linéarité initiale seule ne valide pas les ordres partiels** : les concentrations initiales de 3 et de Pip ne sont pas variées indépendamment. Les traces de la figure 10 ne sont pas restituées, ce qui empêche la confrontation graphique effective.

### Q28
#### Solution

En notant $s(C)$ la pente initiale pour $C=[\mathrm{HP}]$, on compare les $k_{\rm app}(C)=s(C)/(A_{\rm fin}[\mathrm{Pip}]_i)$ au témoin. Une augmentation démontre une accélération. Dans le régime affine de prééquilibre de Q25,

$$\frac{k_3}{k_2}\simeq\frac{k_{\rm app}(C)/k_{\rm app}(0)-1}{C}.$$

Des pentes normalisées inchangées ne montreraient pas de catalyse dans les conditions testées. **Sans les pentes ou points de la figure 10, l’efficacité expérimentale dans cette substitution ne peut être établie** à partir du seul protocole.

## Partie II — Hydratation de l’acétonitrile catalysée par un complexe du zinc

### II.A — Synthèse du ligand $\mathrm{Rim_4}$

**II.A.1) Passage de 2 à 3**

### Q29
#### Solution

Une formule de Lewis est $\mathrm{^{-}O-C(=O)-O^{-}}$. Chacun des O simplement liés possède trois doublets non liants, O doublement lié en possède deux. Les trois positions de la liaison double donnent trois formes limites équivalentes. Les trois liaisons réelles ont donc même longueur, intermédiaire entre celles des liaisons simple et double. Le carbone est de type $\mathrm{AX_3}$, plan trigonal :

$$\boxed{123\ \mathrm{pm}<d(\mathrm{C-O})<143\ \mathrm{pm}}$$

$$\boxed{\widehat{\mathrm{OCO}}=120^\circ}$$

### Q30
#### Solution

Pour deux sites phénoliques voisins $\mathrm{ArOH}$ et $\mathrm{Ar'OH}$ du cavitand, une séquence conduisant à un pont est :

$$\begin{aligned}
\mathrm{ArOH}+\mathrm{CO_3^{2-}}&\rightleftharpoons\mathrm{ArO^-}+\mathrm{HCO_3^-},\\
\mathrm{ArO^-}+\mathrm{BrCH_2Cl}&\longrightarrow\mathrm{ArOCH_2Cl}+\mathrm{Br^-},\\
\mathrm{Ar'OH}+\mathrm{CO_3^{2-}}&\rightleftharpoons\mathrm{Ar'O^-}+\mathrm{HCO_3^-},\\
\{\mathrm{Ar'O^-\,;\,ArOCH_2Cl}\}&\longrightarrow\mathrm{Ar'OCH_2OAr}+\mathrm{Cl^-}.
\end{aligned}$$

Les déprotonations rendent les oxygènes nucléophiles ($\mathrm pK_a$ du phénol modèle : 9,9, contre 10,3 pour $\mathrm{HCO_3^-}$). Les substitutions sont des $\mathrm{S_N2}$ ; $\mathrm{Br^-}$ part préférentiellement avant $\mathrm{Cl^-}$, puis la fermeture est intramoléculaire. Ce bilan se répète pour **quatre ponts méthylènedioxy**. L’ordre relatif des équilibres rapides de déprotonation n’est pas imposé.

**II.A.2) Passage de 3 à 4**

### Q31
#### Solution

La stratégie indiquée est l’**échange halogène–lithium** aux sites à fonctionnaliser, soit, pour un site bromé :

$$\mathrm{ArBr}+n\mathrm{BuLi}\longrightarrow\mathrm{ArLi}+n\mathrm{BuBr}.$$

On transforme un carbone lié à l’halogène en carbone **nucléophile**, à piéger ensuite par un électrophile. L’aryllithien est très basique : eau et fonctions phénoliques libres le protoneraient. Les ponts éthers n’ont plus de proton phénolique. Une réaction parasite possible est le couplage de l’organolithien avec le bromure de butyle formé. Si le piège est un dérivé acylant, il faut aussi considérer l’attaque du produit carbonylé par l’organolithien résiduel. La structure de 4 et les réactifs portés sur la flèche de la figure B ne sont pas lisibles : le piège effectivement utilisé n’est pas identifiable.

**II.A.3) Passage de 4 à 5**

### Q32
#### Solution

La cible est le tétra(alcool) à bras $\mathrm{ArCH_2OH}$. **Le choix du réactif dépend de 4**, absent de la figure B extraite. Si 4 porte quatre formyles, une réduction par $\mathrm{NaBH_4}$ en milieu alcoolique, suivie d’un traitement aqueux, donne 5. Si 4 porte quatre esters ou acides carboxyliques, on peut employer $\mathrm{LiAlH_4}$ en quantité suffisante dans l’éther ou le THF anhydre, puis effectuer l’hydrolyse contrôlée des alcoolates. Si l’on part directement du tétra(aryllithien), le piège donnant les alcools primaires est le méthanal en milieu éthéré anhydre, suivi de protonation. Ces propositions ne constituent pas une lecture de la flèche manquante.

**II.A.4) Passage de 5 au ligand $\mathrm{Rim_4}$**

### Q33
#### Solution

Le DMF est **polaire aprotique** : il solvate les cations et ne donne pas de liaison hydrogène forte aux anions comme le ferait un alcool. Il favorise ainsi la $\mathrm{S_N2}$ des alcoolates de 5 sur les groupes chlorométhyle. Le caractère anhydre évite de consommer $\mathrm{NaH}$ par l’eau et de reprotoner les alcoolates.

### Q34
#### Solution

La recristallisation **purifie** le solide. On le dissout dans un minimum de mélange éthanol/eau chaud ; on élimine si nécessaire les insolubles à chaud. Au refroidissement, la solubilité du produit diminue et il cristallise, les impuretés solubles restant dans les eaux mères. On filtre, lave à froid et sèche les cristaux.

### Q35
#### Solution

Pour des rendements en fractions et un squelette conservé de 1 jusqu’au ligand :

$$\boxed{\eta_{\rm totale}=\eta_{12}\eta_{23}\eta_{34}\eta_{45}\times0{,}64}$$

Les rendements intermédiaires de la figure B manquent. **La valeur globale ne peut pas être chiffrée ; 64 % est une borne supérieure**, non le rendement depuis 1.

### Q36
#### Solution

Ce sont **les quatre H aromatiques des parois résorcinarène** (un par noyau) et **les huit H des imidazoles** (H en positions 4 et 5 de chacun des quatre cycles). Cela donne trois familles de quatre H, sans attribution individuelle aux trois déplacements chimiques.

### Q37
#### Solution

À **3,62 ppm**, les quatre $\mathrm{N-CH_3}$ équivalents donnent un singulet de 12 H, sans couplage proton-proton voisin résolu. À **5,57 ppm**, on observe un des deux H de chaque pont $\mathrm{O-CH_2-O}$. Les deux H d’un pont sont non équivalents dans la cavité rigide et se couplent entre eux : doublet de 4 H, $|{}^2J|=7{,}2\ \mathrm{Hz}$. Le partenaire est le doublet à 4,16 ppm.

### II.B — Synthèses de complexes $[\mathrm{Rim_4ZnS}](\mathrm{ClO_4})_2$

**II.B.1) Synthèse du complexe à ligand éthanol**

### Q38
#### Solution

En notant $L=\mathrm{Rim_4}$, le bilan avec le sel hydraté est

$$\boxed{L+\mathrm{Zn(ClO_4)_2\cdot6H_2O}+\mathrm{EtOH}\longrightarrow[L\mathrm{Zn(EtOH)}](\mathrm{ClO_4})_2\mathrm{(s)}+6\,\mathrm{H_2O}}$$

### Q39
#### Solution

Le $\mathrm{CD_3CN}$, solvant en grand excès, remplace l’éthanol coordonné. **L’éthanol libéré, non deutéré, reste en solution** et donne les signaux « EtOH free ».

### Q40
#### Solution

Une molécule invitée **endo**, logée entre les parois aromatiques, peut subir un fort blindage par les courants de cycle, contrairement à un invité **exo**. Un signal attribuable au méthyle d’acétonitrile résiduellement protoné, très déplacé vers les faibles $\delta$ par rapport au solvant libre, appuierait $G_{\rm endo}$. $\mathrm{CD_3CN}$ intégralement deutéré n’a pas de signal en RMN du proton ; on peut aussi examiner les signaux et équivalences des bras du ligand. La figure 14 et les dessins de la figure 13 ne sont pas lisibles : **les seuls signaux d’EtOH libre ne tranchent pas la position**.

**II.B.2) Étude de la formation du complexe par titrage calorimétrique isotherme**

**a) Principe du titrage calorimétrique isotherme**

### Q41
#### Solution

Pour chaque injection, on retranche la ligne de base puis on intègre la puissance sur toute la durée du pic. On retranche l’intégrale correspondante de l’expérience de dilution dans l’eau, après correction de sa propre ligne de base. **L’aire corrigée, en joules, donne le transfert thermique de complexation** ; c’est sa valeur absolue qui est portée à droite.

### Q42
#### Solution

Pour $L=$ éther 18-couronne-6 :

$$\boxed{\mathrm{Ba^{2+}_{(aq)}}+L_{\rm(aq)}\rightleftharpoons\mathrm{BaL^{2+}_{(aq)}}}$$

### Q43
#### Solution

À pression constante et après correction de dilution, le transfert thermique algébrique pour le système est la variation d’enthalpie de réaction. L’accroissement de l’avancement est celui de la quantité de complexe :

$$\boxed{Q_i^{\rm calc}=(n_{\mathrm{BaL^{2+}},i}-n_{\mathrm{BaL^{2+}},i-1})\,\Delta_{\rm r}H^\circ}$$

Pour comparer au graphe en valeur absolue, on prend le module de cette expression.

### Q44
#### Solution

Posons $a=n_{L,0}$, $b_i=i\,n_{\mathrm{Ba^{2+}},\mathrm{inj}}$ et $x=n_{\mathrm{BaL^{2+}},i}$. Les quantités libres sont $a-x$ et $b_i-x$. En solution idéale :

$$K^\circ=\frac{c^\circ V_i x}{(a-x)(b_i-x)}.$$

En développant, $x^2+Ax+B=0$, avec

$$\boxed{A=-\left(a+b_i+\frac{c^\circ V_i}{K^\circ}\right)}$$

$$\boxed{B=ab_i}$$

On retient la petite racine, comprise entre zéro et $\min(a,b_i)$.

### Q45
#### Solution

On a $n_{L,0}=0{,}020\times0{,}0100=2{,}0\times10^{-4}\ \mathrm{mol}$ et $n_{\mathrm{Ba^{2+}},\mathrm{inj}}=65{,}6\ \mathrm{\mu mol}$. Pour une stœchiométrie 1:1,

$$\boxed{i_{\rm st}=\frac{n_{L,0}}{n_{\mathrm{Ba^{2+}},\mathrm{inj}}}\simeq3{,}05}$$

La troisième injection a apporté 0,984 équivalent. **La chute du signal autour de trois injections**, entre les injections riches en complexation et celles d’excès, est le critère de vérification. Le point d’inflexion expérimental n’est pas lisible dans l’extrait.

**b) Application au complexe de l’acétonitrile**

### Q46
#### Solution

Le titré contient $0{,}05\times0{,}0010=5{,}0\times10^{-5}\ \mathrm{mol}$ de ligand. Chaque injection apporte $0{,}5\times8\times10^{-6}=4{,}0\times10^{-6}\ \mathrm{mol}$ de zinc. Pour un Zn par cavitand :

$$\boxed{i_{\rm st}=50/4=12{,}5}$$

**Une transition vers la douzième ou la treizième injection validerait le rapport 1:1** entre métal et cavitand. La légende seule de la figure 18 ne fournit pas sa position mesurée. Le titrage du métal ne dénombre pas les molécules de solvant coordonnées.

### Q47
#### Solution

Avec $\Delta_{\rm r}G^\circ=-RT\ln K^\circ$ :

$$\Delta_{\rm r}S^\circ=\frac{\Delta_{\rm r}H^\circ+RT\ln K^\circ}{T}.$$

$$\boxed{\Delta_{\rm r}S^\circ\simeq\frac{-69000+8{,}31\times298\ln(7\times10^5)}{298}\simeq-1{,}2\times10^2\ \mathrm{J\,mol^{-1}\,K^{-1}}}$$

L’association et l’organisation du ligand sont compatibles avec cette perte d’entropie. **La complexation est favorisée par l’enthalpie** ; à 298 K, $\Delta_{\rm r}G^\circ\simeq-33\ \mathrm{kJ\,mol^{-1}}$.

### II.C — Activité catalytique du complexe $[\mathrm{Rim_4ZnS}]^{2+}$

**II.C.1) Propriétés acidobasiques du complexe**

### Q48
#### Solution

Le proton se fixe sur **l’azote pyridinique**, dont le doublet dans le plan est disponible, et non sur l’azote pyrrolique dont le doublet participe au sextet aromatique. Une formule cyclique de l’imidazolium suit la séquence $\mathrm{NH-CH=N^+(H)-CH=CH}$, refermée sur le premier N. Les deux azotes portent alors chacun H et la charge positive est délocalisée.

### Q49
#### Solution

Dans le DMSO, pour $\mathrm{CH_3CONH_2}+\mathrm{Im}\rightleftharpoons\mathrm{CH_3CONH^-}+\mathrm{ImH^+}$ :

$$\boxed{K^\circ=10^{\mathrm pK_a(\mathrm{ImH^+})-\mathrm pK_a(\mathrm{CH_3CONH_2})}=10^{6{,}4-25{,}5}\simeq8\times10^{-20}}$$

**La déprotonation de l’amide par l’imidazole libre est négligeable.** Ce calcul n’est pas une constante de réaction du complexe de zinc dans l’acétonitrile.

**II.C.2) Étude cinétique de l’hydratation de l’acétonitrile**

### Q50
#### Solution

Notons $L^{(j)}$ le cavitand dont $j$ bras imidazole sont liés au zinc.

- **B** : $[L^{(4)}\mathrm{Zn(N{\equiv}C-CH_3)}]^{2+}$, avec liaison Zn–N du nitrile à la place de Zn–OH₂.
- **C** : $[L^{(3)}\mathrm{Zn(OH_2)(N{\equiv}C-CH_3)}]^{2+}$ ; un bras imidazole pendant a été remplacé sur le métal par l’eau.

Dans chaque cas, le zinc possède cinq atomes donneurs.

### Q51
#### Solution

Le N basique du bras libre capte un proton de l’eau coordonnée ; on obtient $\mathrm{Zn-OH}$ et un bras $\mathrm{ImH^+}$. L’oxygène hydroxo attaque le carbone du nitrile coordonné ; un doublet $\pi$ de $\mathrm{C{\equiv}N}$ se déplace sur N. **Il se forme la liaison C–O de l’amide futur.**

Une représentation pentacoordinée de l’adduit D conserve les liaisons au zinc de N et O du fragment $\mathrm{CH_3C(OH)=N^-}$, en plus des trois imidazoles. Un transfert prototropique O vers N conduit à l’écriture amidate $\mathrm{CH_3C(=O)NH^-}$. La charge de l’anion est compensée par celle du bras protoné ; le zinc reste au degré $+\mathrm{II}$.

### Q52
#### Solution

Le proton du bras imidazolium revient au fragment issu du nitrile ; après réorganisation des liaisons, ce fragment est **l’éthanamide neutre** et le quatrième imidazole se recoordine. Pour l’amide lié par son oxygène carbonylé, on représente :

$$\boxed{E=[L^{(4)}\mathrm{Zn(O{=}C(CH_3)NH_2)}]^{2+}}$$

L’amide est monodentate : sa substitution par l’eau ou par l’acétonitrile redonne A ou B.

### Q53
#### Solution

Au début, les sites ne sont pas occupés par le produit : un premier passage par B, C et D remplit rapidement le réservoir d’amide coordonné E. Ce réservoir ne peut dépasser **un amide par zinc**, soit environ $3\times10^{-3}\ \mathrm{mol\,L^{-1}}$. Ensuite, un nouveau tour exige la libération de l’amide, fortement retenu, et son remplacement par un ligand du milieu. L’accumulation de E et cet échange rendent compte du ralentissement. **L’amide coordonné peut être presque stationnaire alors que l’amide total continue d’augmenter.**

## Bilan

La mutarotation sépare deux informations : le plateau polarimétrique fixe le rapport des constantes de vitesse, la relaxation en fixe la somme. HP agit par deux transferts de proton couplés ; son effet sur une substitution dépend toutefois de la compétition entre retour et élimination de l’intermédiaire. Dans le complexe du zinc, activation du nitrile, production d’un nucléophile et rétention du produit expliquent à la fois l’hydratation et sa limitation cinétique.
