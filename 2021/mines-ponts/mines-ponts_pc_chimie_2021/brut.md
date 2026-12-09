# Mines-Ponts PC — Chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve dure 4 heures, sans calculatrice. Les Q1 à Q31 comparent deux synthèses du zoapatanol ; les Q32 à Q65 étudient le zinc, depuis les équilibres en solution jusqu'à la formation d'une couche de ZnO sur silicium. Certaines liaisons des formules topologiques et plusieurs tracés de figures ne figurent pas dans l'extraction. Les résultats de calcul sont distingués ci-dessous des lectures graphiques qui resteraient à faire.

## Le zoapatanol — Questions préliminaires

### Q1
#### Solution

En C2′, l'ordre de priorité CIP décroissant est **O1′, C3′, carbone de la chaîne latérale, méthyle**. En effet, après l'oxygène directement lié, les trois carbones sont départagés par les listes $(\mathrm O,\mathrm C,\mathrm H)$, $(\mathrm C,\mathrm H,\mathrm H)$ et $(\mathrm H,\mathrm H,\mathrm H)$.

En C3′, l'ordre est **OH, C2′, C4′, H** : C2′ présente la liste $(\mathrm O,\mathrm C,\mathrm C)$, contre $(\mathrm C,\mathrm H,\mathrm H)$ pour C4′. Le groupe de rang 4 placé derrière, le sens horaire de $1\to2\to3$ donne $R$, le sens antihoraire $S$. **Les liaisons en perspective nécessaires pour choisir les deux lettres ne sont pas visibles dans l'extrait** ; le signe $(+)$ ne les détermine pas.

### Q2
#### Solution

| $\delta$ (ppm) | Attribution | Multiplicité |
|---|---|---|
| 5,30 et 5,47 | Les deux CH vinyliques, H3 de la chaîne prényle et H1″ de la double liaison exocyclique | Chacun a pour voisins deux H de méthylène : triplet apparent. |
| 4,20 | Les deux H de C2″, dans $\mathrm{{=}CH-CH_2OH}$ | Doublet dû à H1″ ; déblindage par O. |
| 3,16 | Les deux H de C4, dans $\mathrm{{=}CH-CH_2-C(O)}$ | Doublet dû à H3 ; méthylène allylique en $\alpha$ d'une cétone. |
| 1,73 et 1,63 | Les deux méthyles portés par C2, en C1 et C1‴ | Deux singulets : pas de H sur le carbone adjacent ; les deux méthyles ne sont pas équivalents. |

L'attribution usuelle est **5,30 à H3 et 5,47 à H1″**. Les seuls $J$ fournis, tous égaux à 7,0 Hz pour les doublets et triplets, ne prouvent pas cet appariement ; ils ne départagent pas non plus les deux méthyles.

## Synthèse de R. Chen (1980)

### Q3
#### Solution

On peut employer **l'hydroperoxyde de tert-butyle en présence de $\mathrm{VO(acac)_2}$**. La coordination de l'alcool allylique au vanadium dirige le transfert d'oxygène sur la double liaison voisine ; le diène plus éloigné est conservé. Chaque carbone de la liaison époxydée gagne une liaison C–O sans perdre de liaison à H : son nombre d'oxydation augmente d'une unité. C'est donc une **oxydation à deux électrons** du substrat.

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

Une **bromation d'Appel** ($\mathrm{PPh_3,CBr_4}$ en solvant aprotique) remplace le OH primaire de **14** par Br, sans nécessiter d'acide fort. On obtient **2**, avec formation de $\mathrm{OPPh_3}$ et de $\mathrm{CHBr_3}$. Une élimination concurrente sur l'alcool activé peut redonner **l'alcène terminal 11** ; elle est défavorisée pour ce substrat primaire. Un traitement par HBr risquerait en outre de cliver l'éther de THP.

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

Dans $E(R,\mathrm{OH},\mathrm{OH})$, représentant **17**, $R$ est la chaîne apportée par **16**. L'OH du groupe $\mathrm{C(CH_2OH)=}$ peut attaquer $b$ au lieu de $a$. Le cycle contient alors **six** atomes ; l'oxygène initial de l'époxyde reste sur $a$. Après acétylation, **19** est décrit par la séquence cyclique suivante, le dernier $\mathrm{CH_2}$ étant relié au premier O :

$$\mathrm{O-CH\big(C(Me)(OAc)CH_2R\big)-CH_2-CH_2-C(=CH-CH_2OAc)-CH_2}$$

Les régioisomères **18 et 19** peuvent être séparés par **chromatographie préparative sur silice**, après choix de l'éluant par CCM.

### Q16
#### Solution

Employer une **oxydation de Jones en milieu aqueux acide**, par exemple $\mathrm{CrO_3/H_2SO_4}$ dans l'acétone aqueuse. Le THP est hydrolysé et le $\mathrm{CH_2OH}$ primaire libéré est oxydé jusqu'à $\mathrm{CO_2H}$. On contrôle la durée du traitement pour conserver les acétates de **21**.

### Q17
#### Solution

Un premier équivalent de $\mathrm{R'Li}$ déprotone l'acide de **21**. Un second s'additionne au carboxylate, donnant un intermédiaire $\mathrm{C(OLi)_2R'}$ dont l'hydrolyse fournit la **cétone**. Les deux esters acétiques sont aussi attaqués : la substitution d'acyle libère les alcoolates du zoapatanol, et les cétones issues des fragments acétyle peuvent encore consommer de l'organolithien. **L'excès sert donc tant à l'acido-basicité qu'aux réactions sur les trois dérivés carboxyliques.**

## Synthèse de J. Cossy (2005)

### Q18
#### Solution

**24 est $\mathrm{TBSO-(CH_2)_3-CHO}$**. La bande intense à $1730\ \mathrm{cm^{-1}}$ convient au carbonyle d'un aldéhyde aliphatique. Le proton à 9,78 ppm identifie CHO ; le petit triplet (${}^3J=1{,}8$ Hz) provient du $\mathrm{CH_2}$ adjacent. Une oxydation ménagée du monoéther de **22**, par exemple **PCC en milieu anhydre**, convient comme réactif **23**.

### Q19
#### Solution

Posons $\mathrm{U=TBSO-(CH_2)_3}$. Le carbone vinylique portant I doit aussi porter Me. On peut proposer **l'ylure $\mathrm{Ph_3P=C(I)Me}$**. Le bilan de l'**oléfination de Wittig** est :

$$\mathrm{U-CHO+Ph_3P=C(I)Me\longrightarrow U-CH=C(I)Me+Ph_3P{=}O}$$

Le bilan de constitution ne préjuge pas à lui seul de la proportion des isomères géométriques.

### Q20
#### Solution

Pour **27** écrit $\mathrm{R^1-CH_2-CO_2H}$, **28 est le dianion $\mathrm{R^1-CH^--CO_2^-}$, avec deux $\mathrm{Li^+}$**. La seconde charge est délocalisée : une autre forme est $\mathrm{R^1-CH=C(O^-)O^-}$. Le premier équivalent de LDA arrache le proton carboxylique ; le second arrache un proton en $\alpha$. Le trait carboné identifiant $\mathrm{R^1}$ dans **27** manque dans l'extraction.

### Q21
#### Solution

Il faut **un halogénure $\mathrm{R^2X}$ alkylant le carbone $\alpha$ de 28 par substitution nucléophile**, puis une hydrolyse. L'acide recherché porte les groupes méthyle et allyle en $\alpha$ :

$$\mathrm{HO_2C-CH(Me)-CH_2-CH=CH_2}$$

Si **27** est l'acide pent-4-énoïque, **29 est par exemple $\mathrm{CH_3I}$**. Si le groupe déjà présent dans **27** est Me (acide propanoïque), le réactif correspondant est **$\mathrm{CH_2=CH-CH_2Br}$**. Ces deux rétrosynthèses ne s'appliquent pas au même **27** : c'est le squelette de départ du schéma 6 qui les départage.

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

**1 : addition oxydante** de l'iodure vinylique à Pd(0). **3 : élimination réductrice** formant la liaison C–C et régénérant Pd(0). L'étape intermédiaire est la transmétallation de B vers Pd.

### Q27
#### Solution

Une **dihydroxylation par $\mathrm{OsO_4}$ catalytique**, avec un cooxydant tel que la N-méthylmorpholine N-oxyde (NMO), puis traitement aqueux, convient. L'ester osmiate cyclique formé sur une même face de **34** donne le **diol syn 36**.

### Q28
#### Solution

La benzylation a lieu préférentiellement sur **l'alcool secondaire, en C3′**, moins encombré et légèrement plus acide que l'alcool tertiaire en C2′. NaH donne un alcoolate avec dégagement de $\mathrm{H_2}$ ; l'alcoolate attaque le carbone benzylique de BnBr par $\mathrm{S_N2}$. L'emploi d'un seul équivalent de chaque réactif limite la dibenzylation.

### Q29
#### Solution

C6′ porte un **hémiacétal cyclique** : il est lié à OH et à l'oxygène du cycle. La forme ouverte porte un aldéhyde en C6′ et récupère le OH de C2′. Avec $\mathrm{V=TBDPSO-CH_2-CH(Me)-(CH_2)_3-}$, elle s'écrit :

$$\mathrm{V-C(Me)(OH)-CH(OBn)-(CH_2)_2-CHO}$$

### Q30
#### Solution

**39 est $\mathrm{Ph_3P=CH_2}$** : la réaction de Wittig remplace le CHO de la forme ouverte par $\mathrm{CH=CH_2}$. On prépare le réactif par $\mathrm{S_N2}$ de $\mathrm{PPh_3}$ sur MeBr, donnant $[\mathrm{Ph_3PCH_3}]^+\mathrm{Br^-}$, puis par déprotonation du sel de phosphonium avec une base forte telle que le butyllithium.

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

**(a) $\mathrm{Zn^{2+}}$ ; (b) $\mathrm{ZnOH^+}$ ; (c) $\mathrm{Zn(OH)_2(aq)}$ ; (d) $\mathrm{Zn(OH)_3^-}$ ; (e) $\mathrm{Zn(OH)_4^{2-}}$.** En effet, les fractions sont proportionnelles aux $\beta_n x^n$, avec $x=a(\mathrm{OH^-})$ et $\beta_0=1$. Les grands $n$ sont favorisés aux pH élevés ; le terme $n=2$ donne une bosse plus basse et non un domaine de solide.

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

Pour $[\mathrm{Zn}]_T/c^0=10^{-2}$, les frontières sont les intersections de la courbe de solubilité avec $y=-2$. Côté acide, $K_s/x^2\simeq10^{-2}$ donne $h\simeq6{,}75$. Côté basique, $K_s\beta_4 x^2\simeq10^{-2}$ donne $h\simeq13{,}5$. Avec la somme complète, les limites sont voisines de **6,8 et 13,5**.

**A : $\mathrm{Zn^{2+}(aq)}$ ; B : $\mathrm{Zn(OH)_2(s)}$ ; C : $\mathrm{Zn(OH)_4^{2-}(aq)}$.** En B, la solubilité est inférieure à la concentration analytique imposée.

### Q39
#### Solution

La relation de Nernst est $E=-0{,}76+0{,}030\log_{10}a(\mathrm{Zn^{2+}})$ à $25\,^\circ\mathrm C$. En volts par rapport à l'ESH :

| Frontière | Activité de $\mathrm{Zn^{2+}}$ utilisée | $E$ (V) |
|---|---|---|
| A–D | $10^{-2}$ | **$-0{,}82$** |
| B–D | $K_s/x^2$ | **$-0{,}415-0{,}060h$** |
| C–D | $10^{-2}/(\beta_4x^4)$ | **$0{,}395-0{,}120h$** |

Les première et dernière expressions utilisent l'approximation de l'espèce dissoute prédominante.

### Q40
#### Solution

Ce sont les **limites thermodynamiques de stabilité rédox de l'eau**, pour les gaz à la pression standard :

- **$\mathrm d_1$**, limite supérieure : $\mathrm{O_2+4H^++4e^-\rightleftharpoons2H_2O}$, soit $E=1{,}23-0{,}060h$ ;
- **$\mathrm d_2$**, limite inférieure : $\mathrm{2H^++2e^-\rightleftharpoons H_2}$, soit $E=-0{,}060h$.

### I.3. Électrodépôt de ZnO

### Q41
#### Solution

Il faut se placer **localement dans B**, donc entre les deux pH de précipitation et au-dessus de B–D, mais **sous $\mathrm d_1$** pour réduire le dioxygène. Choisir un potentiel au-dessus de $\mathrm d_2$ évite thermodynamiquement la formation de dihydrogène. Le pH à considérer pour la précipitation est celui au contact du substrat.

### Q42
#### Solution

La réduction électrochimique **produit les ions $\mathrm{OH^-}$ à l'endroit du dépôt** : le produit de solubilité peut être dépassé près du substrat sans précipitation dans tout le bain. Un ajout de base favoriserait un précipité en volume ; la voie électrochimique permet en outre de régler la quantité de film par la charge échangée.

### Q43
#### Solution

Deux électrons correspondent à un Zn déposé. À rendement faradique unité, la pente masse/charge est $M/(2F)$. Les deux hypothèses donnent :

| Film | Pente attendue ($\mathrm{mg\,C^{-1}}$, ou $\mathrm{\mu g\,mC^{-1}}$) |
|---|---:|
| $\mathrm{ZnO}$ | $81{,}41\times10^3/(2F)=0{,}422$ |
| $\mathrm{Zn(OH)_2}$ | $99{,}4\times10^3/(2F)=0{,}515$ |

**Une pente voisine de 0,42 plutôt que de 0,52 caractérise ZnO dans ce modèle.** Le tracé de la figure 4 étant absent, on ne peut pas citer de pente mesurée.

### Q44
#### Solution

Pour un film compact de ZnO à rendement unité, avec $\sigma_Q=Q/S$ pris en valeur absolue :

$$e=\frac{M_{\mathrm{ZnO}}\sigma_Q}{2F\rho}$$

À $\sigma_Q=0{,}600\ \mathrm{C\,cm^{-2}}$, la masse surfacique vaut $2{,}53\times10^{-4}\ \mathrm{g\,cm^{-2}}$. L'épaisseur estimée est **$4{,}5\times10^{-5}\ \mathrm{cm}$, soit $0{,}45\ \mathrm{\mu m}$**.

### Q45
#### Solution

Le bilan est $\mathrm{Zn^{2+}+\tfrac12 O_2+2e^-\longrightarrow ZnO(s)}$. Pour le dépôt seul, avec une densité de courant cathodique $j<0$ :

$$\boxed{\frac{1}{S}\frac{\mathrm dm_{\mathrm{ZnO}}}{\mathrm dt}=\frac{M_{\mathrm{ZnO}}}{2F}|j|}$$

### Q46
#### Solution

Le critère à chercher après 500 s est **un plateau de $|j|$**, équivalent à une **masse surfacique affine en temps**. Il caractérise une vitesse constante, donc un **régime apparent d'ordre zéro** dans les conditions du bain ; il ne détermine pas un ordre partiel vis-à-vis de $\mathrm{O_2}$ à concentration fixée. Le tracé manque pour vérifier le plateau. Les vitesses stationnaires à plusieurs températures donnent une **énergie d'activation apparente** par la pente $-E_a/R$ de $\ln v$ en fonction de $1/T$.

## II. Le complexe hydroxo du zinc

### Q47
#### Solution

La $1s$ de H a la symétrie $\sigma$ autour de $Oz$. Elle peut interagir par symétrie avec **$2s$ et $2p_z$ de O**, non avec $2p_x,2p_y$ de symétrie $\pi$. L'interaction principale est avec **$2p_z$**, à 2,2 eV de $1s(\mathrm H)$, contre 18,7 eV pour $2s(\mathrm O)$.

### Q48
#### Solution

Diagramme qualitatif de valence, du haut vers le bas :

| Niveau moléculaire | Position par rapport aux OA |
|---|---|
| $\sigma^\ast$ antiliante | Au-dessus de $1s(\mathrm H)$, située à $-13{,}6$ eV |
| $\pi_x,\pi_y$ non liantes | Dégénérées, à l'énergie des $2p(\mathrm O)$, $-15{,}8$ eV |
| $\sigma$ liante de O–H | Sous les $2p(\mathrm O)$, mais au-dessus de $2s(\mathrm O)$ |
| $\sigma_s$ essentiellement non liante | Au voisinage de $2s(\mathrm O)$, à $-32{,}3$ eV |

Il y a **cinq OM de valence** pour cinq OA.

### Q49
#### Solution

$\sigma_s$ est presque purement $2s(\mathrm O)$. La liante $\sigma$ combine $2p_z(\mathrm O)$ et $1s(\mathrm H)$ en recouvrement constructif, avec **poids majoritaire sur O**, dont l'OA est la plus basse. L'antiliante $\sigma^\ast$ les combine en opposition dans la zone internucléaire, avec **poids majoritaire sur H**. Les deux $\pi$ sont respectivement $2p_x(\mathrm O)$ et $2p_y(\mathrm O)$, sans contribution de H. Une faible participation de $2s(\mathrm O)$ aux autres niveaux $\sigma$ est permise.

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

Dans A, le sous-réseau cfc compte $8/8+6/2=4$ ions ; les sites octaédriques comptent $1+12/4=4$ ions de l'autre signe. Dans la maille hexagonale élémentaire de la wurtzite B, il y a deux ions par sous-réseau (deux positions par maille primitive). Donc **A : 4 Zn et 4 O ; B : 2 Zn et 2 O**.

À rayons ioniques donnés, la compacité $\mathcal C$ est proportionnelle au nombre de motifs ZnO par volume de maille :

$$\boxed{\frac{\mathcal C_A}{\mathcal C_B}=\frac{4V_B}{2V_A}\simeq1{,}21}$$

### Q57
#### Solution

Le volume par motif est de $0{,}0196\ \mathrm{nm^3}$ dans A contre $0{,}0238\ \mathrm{nm^3}$ dans B. À température fixée, **A correspond au domaine de haute pression et B au domaine de basse pression** : la pression favorise le plus petit volume molaire. La position des numéros (1) et (2) n'est pas transmise.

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

Le composé intermédiaire attendu est **l'orthosilicate de zinc $\mathrm{Zn_2SiO_4}$**, soit $2\,\mathrm{ZnO}\cdot\mathrm{SiO_2}$. Sa verticale de composé défini doit se trouver à la fraction molaire d'oxydes $x_{\mathrm{SiO_2}}=1/3$, ou $x_{\mathrm{ZnO}}=2/3$. Sa température de fusion se lit au sommet de liquidus correspondant à sa fusion congruente. **L'ordonnée de ce sommet n'est pas fournie** ; les températures de fusion des deux oxydes purs ne permettent pas de la calculer.

### Q61
#### Solution

Les deux températures de recuit sont inférieures à 1700 K, intervalle où l'énoncé n'indique aucun changement des phases d'équilibre. Une explication est **cinétique** : la diffusion à travers l'interface et la germination du silicate sont trop lentes à $600\,^\circ\mathrm C$ pour donner des cristaux détectables durant le recuit.

### Q62
#### Solution

Dans le diagramme, un domaine monophasé liquide est un **bain fondu contenant les deux composants ZnO et $\mathrm{SiO_2}$**. Sous une branche du liquidus, le liquide coexiste avec le solide de la branche : ZnO, $\mathrm{Zn_2SiO_4}$ ou $\mathrm{SiO_2}$. Sous les eutectiques, les couples solides sont **ZnO + silicate** côté riche en ZnO et **silicate + $\mathrm{SiO_2}$** côté riche en silice. Si un domaine est dans une lacune de miscibilité liquide, il contient **deux liquides** de compositions distinctes. Les positions de (1), (2) et (3) manquent : leur affectation exige de situer chaque numéro par rapport aux frontières.

### Q63
#### Solution

Les deux minima du liquidus encadrant le composé à fusion congruente sont des **points eutectiques**. L'un correspond à $\mathrm{L\rightleftharpoons ZnO+C}$, l'autre à $\mathrm{L\rightleftharpoons C+SiO_2}$, avec $\mathrm{C=Zn_2SiO_4}$. C'est le critère d'identification de « Point 1 » et « Point 2 » s'ils repèrent ces minima ; ne pas confondre avec le **maximum de fusion congruente** du composé. Les flèches des repères ne sont pas visibles.

### Q64
#### Solution

Soit $x$ la fraction molaire de $\mathrm{SiO_2}$ sur la base des deux oxydes, et $x_0$ l'abscisse du mélange. L'horizontale de A1 donne les compositions $x_\alpha<x_\beta$ aux extrémités du segment biphasé. Les proportions, sur cette même base, sont :

$$\boxed{f_\alpha=\frac{x_\beta-x_0}{x_\beta-x_\alpha}}$$

$$\boxed{f_\beta=\frac{x_0-x_\alpha}{x_\beta-x_\alpha}}$$

Si A1 est dans le domaine tout solide, les abscisses sont $0$ et $1/3$ du côté ZnO, $1/3$ et $1$ du côté silice. En moles de **formules chimiques** pour une mole initiale d'oxydes, cela donne respectivement $(n_C,n_{\mathrm{ZnO}})=(x_0,1-3x_0)$ ou $(n_C,n_{\mathrm{SiO_2}})=((1-x_0)/2,(3x_0-1)/2)$. **Sans la position de A1, on ne peut choisir le segment ni chiffrer les proportions.**

### Q65
#### Solution

On suit la verticale $x=x_0$ en chauffant. Pour le trajet usuel d'un mélange non eutectique depuis les deux solides jusqu'au liquide :

| Étape | Courbe $T(t)$ à puissance de chauffage constante |
|---|---|
| Deux solides | Montée jusqu'à l'isotherme eutectique |
| Deux solides et liquide | Palier de fusion eutectique, jusqu'à disparition du premier solide |
| Solide restant et liquide | Reprise de la montée ; fusion progressive |
| Franchissement du liquidus | Rupture de pente puis chauffage du liquide seul, sans deuxième palier |

À la composition eutectique exacte, la fusion est entièrement isotherme. À la composition du composé pur, le palier est celui de sa fusion congruente. **On ne conserve que les portions entre A1 et A2** ; leurs coordonnées et les températures des accidents ne figurent pas dans l'extraction.

## Bilan

Dans la synthèse de Chen, le choix du carbone attaqué sur un même époxyde distingue le cycle à sept chaînons du sous-produit à six. Chez Cossy, le couplage construit d'abord la chaîne, la dihydroxylation en fixe la stéréochimie relative et la métathèse ferme le cycle. Pour le zinc, une même variable, l'activité de $\mathrm{OH^-}$, explique le minimum de solubilité et les changements de pente du diagramme potentiel-pH. Le dépôt se chiffre ensuite indépendamment par le bilan de **deux électrons par ZnO**.
