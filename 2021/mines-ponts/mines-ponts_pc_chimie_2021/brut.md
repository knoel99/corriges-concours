# Mines-Ponts PC — Chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e605e0be1a84e9622df7c57711f51f702158a16a#diff-a1279fe4340f0ee8e650373f43cd67c1d6d5cebbc303b25f3adcf624ba57c8de) |

## Présentation du sujet

L'épreuve dure 4 heures, sans calculatrice. Les Q1 à Q31 comparent deux synthèses du zoapatanol. Les Q32 à Q65 étudient le zinc, depuis les équilibres en solution jusqu'à la formation d'une couche de ZnO sur silicium.

## Le zoapatanol — Questions préliminaires

### Q1
#### Solution

En C2′, l'ordre de priorité CIP décroissant est **O1′, C3′, carbone de la chaîne latérale, méthyle**. En effet, après l'oxygène directement lié, les trois carbones sont départagés par les listes $(\mathrm O,\mathrm C,\mathrm H)$, $(\mathrm C,\mathrm H,\mathrm H)$ et $(\mathrm H,\mathrm H,\mathrm H)$.

En C3′, l'ordre est **OH, C2′, C4′, H** : C2′ présente la liste $(\mathrm O,\mathrm C,\mathrm C)$, contre $(\mathrm C,\mathrm H,\mathrm H)$ pour C4′.

En C2′, le méthyle est représenté en arrière du plan. Le parcours $1\to2\to3$ est antihoraire, donc **C2′ est $S$**. En C3′, la liaison hachurée place OH derrière le plan et H pointe vers l'observateur. Le parcours $1\to2\to3$ est antihoraire sur le dessin. On inverse la lecture, donc **C3′ est $R$**.

### Q2
#### Solution

- **5,30 et 5,47 ppm.** Les deux CH vinyliques, H3 de la chaîne prényle et H1″ de la double liaison exocyclique, donnent chacun un triplet apparent par couplage avec deux H de méthylène.
- **4,20 ppm.** Les deux H de C2″ dans $\mathrm{{=}CH-CH_2OH}$ sont déblindés par O et donnent un doublet par couplage avec H1″.
- **3,16 ppm.** Les deux H de C4 dans $\mathrm{{=}CH-CH_2-C(=O)}$ donnent un doublet par couplage avec H3. Ce méthylène est allylique et en $\alpha$ d'une cétone.
- **1,73 et 1,63 ppm.** Les méthyles non équivalents C1 et C1‴ donnent deux singulets, le carbone C2 qui les porte ne comportant pas d'hydrogène.

L'attribution usuelle est **5,30 à H3 et 5,47 à H1″**. Les seuls $J$ fournis, tous égaux à 7,0 Hz pour les doublets et triplets, ne prouvent pas cet appariement ; ils ne départagent pas non plus les deux méthyles.

## Synthèse de R. Chen (1980)

### Q3
#### Solution

On peut employer **un peracide, par exemple l'acide méta-chloroperbenzoïque (m-CPBA)**. La double liaison proche de OH est trisubstituée. Plus riche en électrons que les doubles liaisons di- et monosubstituées du diène, elle réagit préférentiellement avec l'oxygène électrophile du peracide. Chaque carbone de la liaison époxydée gagne une liaison C–O sans perdre de liaison à H : son nombre d'oxydation augmente d'une unité. C'est donc une **oxydation à deux électrons** du substrat.

### Q4
#### Solution

Écrivons le diène de **5** sous la forme $\mathrm{CH_2=C(R)-CH=CH_2}$. Une liaison $\pi$ polarise puis rompt Br–Br : il se forme un bromonium et $\mathrm{Br^-}$. L'ouverture du pont du côté conjugué correspond à l'électrophile allylique suivant :

$$\mathrm{BrCH_2-C^+(R)-CH=CH_2\ \longleftrightarrow\ BrCH_2-C(R)=CH-CH_2^+}$$

La capture du bromure à l'autre extrémité donne **$\mathrm{BrCH_2-C(R)=CH-CH_2Br}$**, produit d'addition 1,4. Un excès de dibrome pourrait s'additionner à la double liaison conservée.

### Q5
#### Solution

Pour préciser les structures, notons $E(X,Y,Z)$ le squelette suivant, **avec un oxygène époxydique pontant les carbones $a$ et $b$** :

$$\mathrm{X-CH_2-C_a(Me)-CH_b-(CH_2)_2-C(CH_2Y)=CH-CH_2Z}$$

Le dibromure **6** est $E(\mathrm{OH,Br,Br})$. L'ion éthanoate substitue chacun des deux bromures allyliques primaires par son oxygène. **7 est $E(\mathrm{OH,OAc,OAc})$**, avec $\mathrm{OAc=O-C(O)CH_3}$.

### Q6
#### Solution

**8 est $E(\mathrm{OTs,OAc,OAc})$**, avec $\mathrm{OTs=O-SO_2-C_6H_4-CH_3}$ (*para*). Le doublet de l'oxygène alcoolique attaque le soufre électrophile de TsCl ; substitution au soufre avec départ de $\mathrm{Cl^-}$ et déprotonation par $\mathrm{Et_3N}$ donnent le sulfonate et $\mathrm{Et_3NH^+Cl^-}$. La liaison entre le carbone primaire et l'oxygène est conservée à cette étape. On transforme ainsi OH, mauvais groupe partant, en **tosylate**, bon groupe partant pour le futur couplage.

### Q7
#### Solution

Il s'agit d'une **déacétylation par substitution nucléophile d'acyle**. En milieu aqueux basique, $\mathrm{HO^-}$ attaque le carbone carbonylé d'un acétate. L'intermédiaire tétraédrique se referme avec départ de l'alcoolate du squelette ; transfert de proton et formation d'éthanoate donnent l'alcool. La méthanolyse par $\mathrm{MeO^-}$, suivie d'un transfert de proton, est également possible dans ce milieu. Les deux acétates réagissent : **1 est $E(\mathrm{OTs,OH,OH})$**.

### Q8
#### Solution

Mg s'insère dans C–Br. Dans le modèle ionique de la liaison C–Mg, le fragment crotylique se comporte comme un nucléophile allylique délocalisé :

$$\mathrm{CH_3-CH=CH-CH_2^-\ \longleftrightarrow\ CH_3-CH^--CH=CH_2}$$

La formation de la liaison avec le carbone électrophile du méthanal par l'extrémité substituée fournit $\mathrm{CH_2=CH-CH(Me)-CH_2OMgBr}$. L'hydrolyse protonne l'alcoolate : **10 est $\mathrm{CH_2=CH-CH(Me)-CH_2OH}$**.

### Q9
#### Solution

Le DHP est un éther d'énol. La double liaison capte un proton de l'APTS sur le carbone **non adjacent** à l'oxygène : il se forme sur le carbone adjacent un ion oxocarbénium stabilisé par mésomérie avec O. L'oxygène de **10** attaque ce carbone ; déprotonation de l'oxonium et régénération de l'acide donnent **l'acétal 11, R–O–THP**. La protonation inverse ne bénéficie pas de la même stabilisation.

### Q10
#### Solution

**12 : $\mathrm{BH_3\cdot THF}$ ; 13 : $\mathrm{H_2O_2}$ en milieu $\mathrm{NaOH}$ aqueux.** L'hydroboration place préférentiellement B sur le carbone terminal le moins encombré. Son remplacement par OH lors de l'oxydation donne **$\mathrm{THPO-CH_2-CH(Me)-CH_2-CH_2OH}$**, alcool primaire **14**.

### Q11
#### Solution

On transforme le OH primaire de **14** en tosylate avec **TsCl et $\mathrm{Et_3N}$**, puis on effectue une **substitution $\mathrm{S_N2}$ par $\mathrm{Br^-}$**, par exemple avec $\mathrm{LiBr}$ dans l'acétone. On obtient **2**. Une élimination concurrente sur le tosylate peut redonner **l'alcène terminal 11**. Elle est défavorisée pour ce substrat primaire. Un traitement par HBr risquerait en outre de cliver l'éther de THP.

### Q12
#### Solution

**16 est $\mathrm{THPO-CH_2-CH(Me)-CH_2-CH_2MgBr}$**. On effectue l'insertion de Mg dans C–Br dans l'éther diéthylique anhydre, sur verrerie sèche, sous gaz inerte. L'éther coordonne Mg ; l'eau ou un alcool protonneraient le réactif, et $\mathrm{O_2}$ ou $\mathrm{CO_2}$ pourraient le consommer. L'addition progressive du bromure au magnésium permet de maîtriser l'échauffement.

### Q13
#### Solution

Les deux fonctions OH de **1** protonnent chacune un équivalent de **16**, donnant l'hydrocarbure correspondant. Il faut encore un équivalent pour former la liaison C–C à la place de C–OTs. Il faut donc **au moins trois équivalents de 16 par équivalent de 1**, en accord avec le rapport $1/0{,}3$. On pourrait protéger les deux OH par des groupes stables au magnésien, ou les convertir préalablement en alcoolates avec une autre base.

### Q14
#### Solution

L'acide **active l'époxyde par protonation** de son oxygène. Un OH de **17** attaque alors intramoléculairement un carbone du cycle à trois ; l'ouverture, puis la déprotonation, donnent l'éther cyclique et régénèrent l'acide. D'après les données, **$pK_A(\mathrm{CF_3CO_2H})=-0{,}8<4{,}8=pK_A(\mathrm{CH_3CO_2H})$** : le groupe $\mathrm{CF_3}$ stabilise le carboxylate par effet inductif attracteur.

### Q15
#### Solution

Dans $E(R,\mathrm{OH},\mathrm{OH})$, représentant **17**, $R$ est la chaîne apportée par **16**. L'OH du groupe $\mathrm{C(CH_2OH)=}$ peut attaquer $b$ au lieu de $a$. Le cycle contient alors **six** atomes et l'oxygène initial de l'époxyde reste sur $a$.

Après acétylation, **19** est décrit par la séquence cyclique suivante. Le dernier $\mathrm{CH_2}$ est relié au premier O.

$$\mathrm{O-CH\big(C(Me)(OAc)CH_2R\big)-CH_2-CH_2-C(=CH-CH_2OAc)-CH_2}$$

Les régioisomères **18 et 19** peuvent être séparés par **chromatographie préparative sur silice**, après choix de l'éluant par CCM.

### Q16
#### Solution

Employer une **oxydation de Jones en milieu aqueux acide**, par exemple $\mathrm{CrO_3/H_2SO_4}$ dans l'acétone aqueuse. Le THP est hydrolysé et le $\mathrm{CH_2OH}$ primaire libéré est oxydé jusqu'à $\mathrm{CO_2H}$. On contrôle la durée du traitement pour conserver les acétates de **21**.

### Q17
#### Solution

Un premier équivalent de $\mathrm{R'Li}$ déprotone l'acide de **21**. Un second s'additionne au carboxylate, donnant un intermédiaire $\mathrm{C(OLi)_2R'}$ dont l'hydrolyse fournit la **cétone**. Chacun des deux esters acétiques consomme deux équivalents supplémentaires. Le premier libère l'alcoolate du squelette et la cétone $\mathrm{MeCOR'}$ par substitution d'acyle. Le second s'additionne à cette cétone. **Le bilan explique la consommation de six équivalents d'organolithien.**

## Synthèse de J. Cossy (2005)

### Q18
#### Solution

**24 est $\mathrm{TBSO-(CH_2)_3-CHO}$**. La bande intense à $1730\ \mathrm{cm^{-1}}$ convient au carbonyle d'un aldéhyde aliphatique. Le proton à 9,78 ppm identifie CHO ; le petit triplet (${}^3J=1{,}8$ Hz) provient du $\mathrm{CH_2}$ adjacent. Une oxydation ménagée du monoéther de **22**, par exemple **PCC en milieu anhydre**, convient comme réactif **23**.

### Q19
#### Solution

Posons $\mathrm{U=TBSO-(CH_2)_3}$. Le carbone vinylique portant I doit aussi porter Me. On peut proposer **l'ylure $\mathrm{Ph_3P=C(I)Me}$**. Le bilan de l'**oléfination de Wittig** est :

$$\mathrm{U-CHO+Ph_3P=C(I)Me\longrightarrow U-CH=C(I)Me+Ph_3P{=}O}$$

L'iodure **26** obtenu avec cet ylure est de configuration **$Z$**. Sur le schéma 5, I et $\mathrm U$, prioritaires sur chacun des carbones vinyliques, sont du même côté de la double liaison.

### Q20
#### Solution

**27** est l'acide propanoïque, $\mathrm{CH_3-CH_2-CO_2H}$. Le premier équivalent de LDA arrache le proton carboxylique, puis le second arrache un proton en $\alpha$. **28** est le dianion $\mathrm{CH_3-CH^--CO_2^-}$ avec **deux contre-ions $\mathrm{Li^+}$**. Une autre forme mésomère est $\mathrm{CH_3-CH=C(O^-)O^-}$.

### Q21
#### Solution

**29 est un halogénure d'allyle, par exemple le bromure d'allyle $\mathrm{CH_2=CH-CH_2Br}$.** Le carbone $\alpha$ de **28** forme une liaison avec le carbone porteur du brome par substitution nucléophile. L'hydrolyse finale restitue le groupe carboxylique et donne l'acide **30**.

$$\mathrm{HO_2C-CH(Me)-CH_2-CH=CH_2}$$

### Q22
#### Solution

$\mathrm{LiAlH_4}$ réduit le groupe carboxyle en alcool primaire sans réduire la double liaison isolée. Après hydrolyse, **31 est $\mathrm{HOCH_2-CH(Me)-CH_2-CH=CH_2}$**.

### Q23
#### Solution

Le OH attaque le silicium de TBDPSCl et $\mathrm{Et_3N}$ fixe l'équivalent de HCl. **32 est $\mathrm{TBDPSO-CH_2-CH(Me)-CH_2-CH=CH_2}$**, où $\mathrm{TBDPS=Si(tBu)Ph_2}$.

### Q24
#### Solution

Le 9-BBN apporte H au carbone interne et B au carbone terminal. **33 est $\mathrm{TBDPSO-CH_2-CH(Me)-(CH_2)_3-BBN}$**, la liaison terminale C–B étant conservée pour le couplage.

### Q25
#### Solution

**A : Pd(0) ; B : Pd(II) ; C : Pd(II).** Les phosphines sont neutres. Dans B, le vinyle et l'iodure comptent chacun pour $-1$ ; dans C, l'alkyle remplace l'iodure et compte également pour $-1$.

### Q26
#### Solution

**1 : addition oxydante** de l'iodure vinylique à Pd(0). **3 : élimination réductrice** formant la liaison C–C et régénérant Pd(0). La transmétallation intermédiaire transfère le groupe alkyle du bore au palladium.

### Q27
#### Solution

Une **dihydroxylation par $\mathrm{OsO_4}$ catalytique**, avec un cooxydant tel que la N-méthylmorpholine N-oxyde (NMO), puis traitement aqueux, convient. L'ester osmiate cyclique formé sur une même face de **34** donne le **diol syn 36**.

### Q28
#### Solution

La benzylation a lieu préférentiellement sur **l'alcool secondaire, en C3′**, moins encombré et légèrement plus acide que l'alcool tertiaire en C2′. NaH forme d'abord un alcoolate avec dégagement de $\mathrm{H_2}$. L'alcoolate attaque ensuite par l'arrière le carbone benzylique primaire de BnBr et expulse simultanément le bromure, selon un mécanisme $\mathrm{S_N2}$. L'emploi d'un seul équivalent de chaque réactif limite la dibenzylation.

### Q29
#### Solution

C6′ porte un **hémiacétal cyclique** : il est lié à OH et à l'oxygène du cycle. La forme ouverte porte un aldéhyde en C6′ et récupère le OH de C2′. Avec $\mathrm{V=TBDPSO-CH_2-CH(Me)-(CH_2)_3-}$, elle s'écrit :

$$\mathrm{V-C(Me)(OH)-CH(OBn)-(CH_2)_2-CHO}$$

La géométrie des centres C2′ et C3′ est conservée lors de l'ouverture.

### Q30
#### Solution

**39 est $\mathrm{Ph_3P=CH_2}$**. La réaction de Wittig remplace le CHO de la forme ouverte par $\mathrm{CH=CH_2}$ et libère $\mathrm{Ph_3P=O}$. On prépare l'ylure par $\mathrm{S_N2}$ de la triphénylphosphine sur le bromométhane, puis par déprotonation du sel de phosphonium au butyllithium.

$$\mathrm{PPh_3+CH_3Br\longrightarrow [Ph_3PCH_3]^+Br^-}$$

$$\mathrm{[Ph_3PCH_3]^+Br^-+C_4H_9Li\longrightarrow Ph_3P{=}CH_2+C_4H_{10}+LiBr}$$

### Q31
#### Solution

Un **catalyseur de Grubbs**, par exemple de deuxième génération, permet une **métathèse de fermeture de cycle** entre les deux doubles liaisons de **41**. Il se forme l'éther cyclique insaturé à sept chaînons **43**, avec libération d'éthène.

## Le zinc : de l'ion en solution au matériau — I. Chimie du zinc en milieu aqueux

### I.1. Espèces en solution aqueuse

### Q32
#### Solution

Notons $Z_n=[\mathrm{Zn(OH)}_n]^{2-n}$ et $Z_0=\mathrm{Zn^{2+}}$. La constante globale de formation est sans dimension :

$$\boxed{\beta_n=\frac{a(Z_n)}{a(Z_0)a(\mathrm{OH^-})^n}}$$

En solution diluée, $a_i\simeq[i]/c^0$, d'où $\displaystyle\beta_n\simeq\frac{[Z_n](c^0)^n}{[Z_0][\mathrm{OH^-}]^n}$.

### Q33
#### Solution

Les fractions sont proportionnelles aux $\beta_n x^n$, avec $x=a(\mathrm{OH^-})$ et $\beta_0=1$. Les espèces portant davantage de ligands hydroxo sont favorisées aux pH élevés. La courbe (c), de faible maximum, est celle du complexe neutre dissous.

- **(a)** $\mathrm{Zn^{2+}}$
- **(b)** $\mathrm{ZnOH^+}$
- **(c)** $\mathrm{Zn(OH)_2(aq)}$
- **(d)** $\mathrm{Zn(OH)_3^-}$
- **(e)** $\mathrm{Zn(OH)_4^{2-}}$

### Q34
#### Solution

À saturation, $a(Z_0)=K_s/x^2$, et $x=K_e10^{\mathrm{pH}}$. En sommant le zinc sous **toutes ses formes dissoutes**, on trouve :

$$\boxed{\frac{[\mathrm{Zn}]_T}{c^0}=K_s\left(x^{-2}+\beta_1x^{-1}+\beta_2+\beta_3x+\beta_4x^2\right)}$$

### Q35
#### Solution

L'hydroxyde est **amphotère**. À bas pH, la consommation de $\mathrm{OH^-}$ facilite la dissolution en $\mathrm{Zn^{2+}}$. À haut pH, la formation d'hydroxocomplexes anioniques facilite également la dissolution. Entre les deux, la solubilité passe par un minimum.

### Q36
#### Solution

Posons $h=\mathrm{pH}$ et $y=\log_{10}([\mathrm{Zn}]_T/c^0)$. De part et d'autre du minimum, les branches associées à $\mathrm{ZnOH^+}$ et $\mathrm{Zn(OH)_3^-}$ ont pour approximations respectives :

$$y_-(h)=\log_{10}(K_s\beta_1/x)=3{,}7-h$$

$$y_+(h)=\log_{10}(K_s\beta_3x)=h-16{,}2$$

Le terme de $\mathrm{Zn(OH)_2(aq)}$ est constant. En négligeant les termes en $x^{\pm2}$ à cet endroit, la dérivée de la solubilité s'annule pour $\beta_1/x=\beta_3x$. C'est l'intersection des deux droites :

$$\boxed{h_{\min}\simeq9{,}95\simeq10}$$

### I.2. Diagramme potentiel-pH du zinc

### Q37
#### Solution

**D correspond à $\mathrm{Zn(s)}$** : aux plus bas potentiels prédomine la forme réduite, le zinc de nombre d'oxydation zéro.

### Q38
#### Solution

Sur la figure 2, l'horizontale $y=-2$ coupe la courbe de solubilité vers **$\mathrm{pH}_{AB}=6{,}8$ et $\mathrm{pH}_{BC}=13{,}4$ à $13{,}5$**.

La figure 1 donne l'ion $\mathrm{Zn^{2+}(aq)}$ dominant à la première frontière et l'ion $\mathrm{Zn(OH)_4^{2-}(aq)}$ dominant à la seconde. Ce sont les formes prédominantes en **A** et en **C**, respectivement. Entre les deux frontières, la solubilité est inférieure à $10^{-2}\ \mathrm{mol\,L^{-1}}$ et **$\mathrm{Zn(OH)_2(s)}$** précipite en **B**.

### Q39
#### Solution

La relation de Nernst est $E/\mathrm V=-0{,}76+0{,}030\log_{10}a(\mathrm{Zn^{2+}})$ à $25\,^\circ\mathrm C$, par rapport à l'ESH.

- **A–D.** $a(\mathrm{Zn^{2+}})\simeq10^{-2}$, donc **$E=-0{,}82\ \mathrm V$**.
- **B–D.** $a(\mathrm{Zn^{2+}})=K_s/x^2$, donc **$E=(-0{,}415-0{,}060h)\ \mathrm V$**.
- **C–D.** $a(\mathrm{Zn^{2+}})\simeq10^{-2}/(\beta_4x^4)$, donc **$E=(0{,}395-0{,}120h)\ \mathrm V$**.

Les première et dernière expressions utilisent l'approximation de l'espèce dissoute prédominante.

### Q40
#### Solution

Les droites délimitent le **domaine thermodynamique de stabilité rédox de l'eau**, pour les gaz à la pression standard.

- À la limite supérieure **$\mathrm d_1$**, $\mathrm{O_2+4H_3O^++4e^-\rightleftharpoons6H_2O}$ donne $E=(1{,}23-0{,}060h)\ \mathrm V$.
- À la limite inférieure **$\mathrm d_2$**, $\mathrm{2H_3O^++2e^-\rightleftharpoons H_2+2H_2O}$ donne $E=-0{,}060h\ \mathrm V$.

### I.3. Électrodépôt de ZnO

### Q41
#### Solution

Il faut se placer **localement dans B**, donc entre les deux pH de précipitation et au-dessus de B–D, mais **sous $\mathrm d_1$** pour réduire le dioxygène. Choisir un potentiel au-dessus de $\mathrm d_2$ évite thermodynamiquement la formation de dihydrogène. La réduction élève le pH au contact du substrat. Loin de l'électrode, le bain peut rester dans les conditions du domaine A, où $\mathrm{Zn^{2+}(aq)}$ prédomine.

### Q42
#### Solution

La réduction électrochimique **produit les ions $\mathrm{OH^-}$ à l'endroit du dépôt** : le produit de solubilité peut être dépassé près du substrat sans précipitation dans tout le bain. Un ajout de base favoriserait un précipité en volume ; la voie électrochimique permet en outre de régler la quantité de film par la charge échangée.

### Q43
#### Solution

Deux électrons correspondent à un Zn déposé. À rendement faradique unité, la pente masse/charge est $M/(2F)$. Les deux hypothèses donnent :

- $\mathrm{ZnO}$ donne $81{,}41\times10^3/(2F)=0{,}422\ \mathrm{mg\,C^{-1}}$.
- $\mathrm{Zn(OH)_2}$ donne $99{,}4\times10^3/(2F)=0{,}515\ \mathrm{mg\,C^{-1}}$.

La figure 4 indique une pente de **$0{,}39\ \mathrm{mg\,C^{-1}}$** pour la partie quasi linéaire du tracé. Elle diffère d'environ $8\,\%$ de la valeur prévue pour ZnO et de $24\,\%$ de celle prévue pour $\mathrm{Zn(OH)_2}$. Pour un rendement faradique proche de l'unité, la comparaison identifie le dépôt final à **ZnO**.

### Q44
#### Solution

À $600\ \mathrm{mC\,cm^{-2}}$, on lit sur la figure 4 une masse surfacique $m/S\simeq260\ \mu\mathrm{g\,cm^{-2}}$. Pour un film compact de masse volumique $\rho=5{,}6\ \mathrm{g\,cm^{-3}}$ :

$$\boxed{e=\frac{m/S}{\rho}\simeq\frac{2{,}60\times10^{-4}}{5{,}6}\ \mathrm{cm}\simeq0{,}46\ \mu\mathrm m}$$

### Q45
#### Solution

Le bilan est $\mathrm{Zn^{2+}+\tfrac12 O_2+2e^-\longrightarrow ZnO(s)}$. Pour le dépôt seul, avec une densité de courant cathodique $j<0$ :

$$\boxed{\frac{1}{S}\frac{\mathrm dm_{\mathrm{ZnO}}}{\mathrm dt}=\frac{M_{\mathrm{ZnO}}}{2F}|j|}$$

### Q46
#### Solution

Après 500 s, la figure 5a montre des densités de courant à peu près stationnaires et, sur la figure 5b, la masse surfacique croît presque linéairement. Cela caractérise une vitesse pratiquement constante, donc un **régime apparent d'ordre zéro** dans les conditions du bain. La concentration en $\mathrm{O_2}$ étant fixée, son ordre partiel n'est pas déterminé. Les vitesses stationnaires à plusieurs températures donnent une **énergie d'activation apparente** par la pente $-E_a/R$ de $\ln v$ en fonction de $1/T$.

## II. Le complexe hydroxo du zinc

### Q47
#### Solution

La $1s$ de H a la symétrie $\sigma$ autour de l'axe internucléaire. Les orbitales **$2s$ et $2p_z$ de O** ont la même symétrie.

Le recouvrement est nul avec $2p_x$ et $2p_y$, de symétrie $\pi$.

L'interaction principale est avec **$2p_z$**, à 2,2 eV de $1s(\mathrm H)$, contre 18,7 eV pour $2s(\mathrm O)$.

### Q48
#### Solution

Diagramme qualitatif des cinq OM de valence indiquant aussi les occupations établies à la Q50.

~~~text
E
^
| OA de O              OM de OH-                       OA de H
|                      -- sigma* (vide)
|                                                      -- 1s (-13,6 eV)
| -- 2p (-15,8 eV)     -- pi_x (2 e-)  -- pi_y (2 e-)
|                      -- sigma (2 e-)
|
| -- 2s (-32,3 eV)     -- sigma_s (2 e-)
~~~

Les niveaux $\pi_x$ et $\pi_y$ sont non liants et dégénérés. Le niveau $\sigma_s$, essentiellement non liant, reste au voisinage de $2s(\mathrm O)$.

### Q49
#### Solution

$\sigma_s$ est presque purement $2s(\mathrm O)$. Les deux $\pi$ sont respectivement $2p_x(\mathrm O)$ et $2p_y(\mathrm O)$, sans contribution de H.

La liante $\sigma$ combine $2p_z(\mathrm O)$ et $1s(\mathrm H)$ en recouvrement constructif, avec **poids majoritaire sur O**, dont l'OA est la plus basse. L'antiliante $\sigma^\ast$ les combine en opposition dans la zone internucléaire, avec **poids majoritaire sur H**. Une faible participation de $2s(\mathrm O)$ à ces deux OM est permise.

### Q50
#### Solution

Il y a $6+1+1=8$ électrons de valence. Le remplissage par énergie croissante, à deux électrons au plus par OM, donne **$\sigma_s^2\,\sigma^2\,\pi_x^2\,\pi_y^2\,(\sigma^\ast)^0$**. L'ordre de liaison O–H est un.

### Q51
#### Solution

Pour $Z=30$, le remplissage après le cœur argon donne **$\mathrm{Zn}:[Ar]\,3d^{10}4s^2$**. À l'ionisation, les deux électrons externes $4s$ partent les premiers : **$\mathrm{Zn^{2+}}:[Ar]\,3d^{10}$**.

### Q52
#### Solution

Quatre liaisons Zn–O et pas de doublet central stéréochimiquement actif dans ce modèle donnent le type **$\mathrm{AX_4}$, tétraédrique**, avec des angles O–Zn–O voisins de $109{,}5^\circ$. Les électrons de la sous-couche $3d^{10}$ fermée ne sont pas cinq domaines libres à ajouter au décompte VSEPR.

## III. L'oxyde de zinc : un matériau technologique

### III.1. Les variétés cristallines de ZnO

### Q53
#### Solution

**A est du type NaCl**, de réseau de Bravais **cubique à faces centrées**. Un sous-réseau ionique est cfc, l'autre en occupe tous les sites octaédriques.

### Q54
#### Solution

Les plus proches voisins Zn–O sont en contact à une distance $a/2$, le long d'une arête. Sans utiliser le volume :

$$\boxed{a=2(r_{\mathrm{Zn^{2+}}}+r_{\mathrm{O^{2-}}})=0{,}428\ \mathrm{nm}}$$

La maille est cubique, d'angles droits.

### Q55
#### Solution

**Les deux coordinences sont octaédriques, 6:6** : six oxygènes autour de chaque Zn et six zincs autour de chaque O, dans les directions des trois axes du cube et de leurs opposés.

### Q56
#### Solution

Dans A, le sous-réseau cfc compte $8/8+6/2=4$ ions. Les sites octaédriques comptent $1+12/4=4$ ions de l'autre signe. Dans la maille B de la figure 6, les deux O sont à l'intérieur. Un Zn est intérieur et les deux Zn situés sur les faces basales opposées comptent chacun pour moitié. Donc **A contient 4 Zn et 4 O, B contient 2 Zn et 2 O**.

À rayons ioniques donnés, la compacité $\mathcal C$ est proportionnelle au nombre de motifs ZnO par volume de maille :

$$\boxed{\frac{\mathcal C_A}{\mathcal C_B}=\frac{4V_B}{2V_A}\simeq1{,}21}$$

### Q57
#### Solution

Avec $Z$ motifs par maille, $\rho=ZM_{\mathrm{ZnO}}/(N_A V)$ donne $\rho_A\simeq6{,}9\ \mathrm{g\,cm^{-3}}$ et $\rho_B\simeq5{,}7\ \mathrm{g\,cm^{-3}}$. A est plus dense et possède le plus petit volume molaire. À température fixée, $\mathrm dG_m=V_m\,\mathrm dp$ : une hausse de pression favorise donc A. Sur la figure 7, **(1) correspond à A, à haute pression, et (2) correspond à B, à basse pression**.

### III.2. Réalisation d'une jonction ZnO sur silicium

### Q58
#### Solution

Le silicium peut capter l'oxygène de ZnO à l'interface :

$$\boxed{\mathrm{Si+2ZnO\longrightarrow SiO_2+2Zn}}$$

L'oxydation de Si en Si(IV) s'accompagne de la réduction de deux Zn(II).

### Q59
#### Solution

Pour la réaction écrite, les tables donnent :

$$\Delta_rH^0=-900-2(-340)=-220\ \mathrm{kJ\,mol^{-1}}$$

$$\Delta_rS^0=117+2(86)-48-2(103)=35\ \mathrm{J\,K^{-1}\,mol^{-1}}$$

À $600\,^\circ\mathrm C$, soit 873 K :

$$\boxed{\Delta_rG^0=\Delta_rH^0-T\Delta_rS^0\simeq-251\ \mathrm{kJ\,mol^{-1}}}$$

Pour les phases condensées pures, le quotient de réaction vaut un. **La transformation est thermodynamiquement possible**, sans que sa vitesse soit fixée par ce calcul.

### Q60
#### Solution

La verticale de C est à $x_{\mathrm{ZnO}}\simeq2/3$ sur la figure 9b. Le rapport molaire $\mathrm{ZnO}/\mathrm{SiO_2}$ vaut deux, d'où **l'orthosilicate de zinc $\mathrm{Zn_2SiO_4}$**, soit $2\,\mathrm{ZnO}\cdot\mathrm{SiO_2}$. Le sommet du liquidus à cette composition donne une **température de fusion congruente d'environ $1790\ \mathrm K$**.

### Q61
#### Solution

Les deux températures de recuit sont inférieures à 1700 K, intervalle où l'énoncé n'indique aucun changement des phases d'équilibre. Une explication est **cinétique** : la diffusion à travers l'interface et la germination du silicate sont trop lentes à $600\,^\circ\mathrm C$ pour donner des cristaux détectables durant le recuit.

### Q62
#### Solution

- **(1)** contient un liquide homogène constitué de ZnO et de $\mathrm{SiO_2}$.
- **(2)** contient un liquide constitué de ZnO et de $\mathrm{SiO_2}$, en équilibre avec du ZnO solide.
- **(3)** contient deux solides, ZnO et $\mathrm{Zn_2SiO_4}$.

### Q63
#### Solution

Les deux minima repérés sur la figure 9b sont des **points eutectiques**. Au **Point 1** (environ $1727\ \mathrm K$), le liquide coexiste avec $\mathrm{SiO_2(s)}$ et $\mathrm{Zn_2SiO_4(s)}$. Au **Point 2** (environ $1770\ \mathrm K$), il coexiste avec $\mathrm{Zn_2SiO_4(s)}$ et $\mathrm{ZnO(s)}$.

### Q64
#### Solution

Au point A1, la composition globale est $x_0=0{,}60$ en ZnO et l'horizontale rejoint les deux solides $\mathrm{SiO_2}$ ($x_{\mathrm{ZnO}}=0$) et C ($x_{\mathrm{ZnO}}=2/3$). On applique la règle des moments sur la base des moles d'oxydes constitutifs.

$$f_C=\frac{0{,}60-0}{2/3-0}=0{,}90$$

La silice représente le reste, soit $f_{\mathrm{SiO_2}}=0{,}10$.

En moles de formules chimiques, une mole d'oxydes initiale contient $0{,}60\ \mathrm{mol}$ de ZnO et $0{,}40\ \mathrm{mol}$ de $\mathrm{SiO_2}$.

Tout le ZnO forme $0{,}30\ \mathrm{mol}$ de $\mathrm{Zn_2SiO_4}$ en consommant $0{,}30\ \mathrm{mol}$ de silice. Il reste $0{,}10\ \mathrm{mol}$ de silice. Sur cette base, on obtient **75 % de C et 25 % de $\mathrm{SiO_2}$**.

### Q65
#### Solution

On suit la verticale $x_{\mathrm{ZnO}}=0{,}60$ de A1 à A2. Le schéma donne l'allure à puissance de chauffage constante.

~~~text
T (K)
     ^
1820 |                                  o A2
     |                                 /
     |                                /
1765 |                               o  liquidus
     |                         _____/
1727 |        o---------------o         palier eutectique
     |       /
1710 |      o A1
     +----------------------------------------> temps
~~~

À pression fixée, la variance vaut $v=3-\varphi$ pour les deux constituants indépendants et $\varphi$ phases.

- Les deux solides se réchauffent d'abord ($v=1$).
- Au palier eutectique, les solides C et $\mathrm{SiO_2}$ coexistent avec le liquide ($v=0$). La silice solide est la première à disparaître, car $x_0$ est entre la composition de l'eutectique et celle de C.
- Le liquide et le solide C se réchauffent pendant la fusion progressive de C ($v=1$). À environ $1765\ \mathrm K$, le dernier cristal fond et la pente change.
- Le liquide seul ($v=2$, avec $x_0$ imposé) chauffe jusqu'à A2.

## Bilan

Dans la synthèse de Chen, le choix du carbone attaqué sur un même époxyde distingue le cycle à sept chaînons du sous-produit à six. Chez Cossy, le couplage construit d'abord la chaîne, la dihydroxylation en fixe la stéréochimie relative et la métathèse ferme le cycle. Pour le zinc, une même variable, l'activité de $\mathrm{OH^-}$, explique le minimum de solubilité et les changements de pente du diagramme potentiel-pH. Le dépôt se chiffre ensuite indépendamment par le bilan de **deux électrons par ZnO**.
