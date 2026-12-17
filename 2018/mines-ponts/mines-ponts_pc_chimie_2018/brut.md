# Mines-Ponts PC — Chimie 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f9aefe5ffd41bb06e917e7aeed714aba9ecc5c49#diff-c9b87e622f74b0cdc26ba326d7e0d54b9f06f7e6996d8d2f965be46d28c355af) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PC, session 2018 (durée 4 h, calculatrice et tout dispositif électronique interdits, énoncé de 19 pages, données en fin d'énoncé : constantes, masses molaires, rayons, produits de solubilité, données thermodynamiques, potentiels standard, table IR). L'épreuve comporte **deux parties indépendantes et 56 questions** :

- **Partie I — Synthèse du fragment C1–C13 du Leucascandrolide A (Q1–Q27)** : chimie organique. Stéréochimie (centres stéréogènes, règles CIP, rétrosynthèse), analyse conformationnelle des 1,7-dioxaspiro[5.5]undécanes (effets stériques vs effet anomère), protections/déprotections des alcools (éthers benzyliques Bn/PMB, éthers silylés TBS, DDQ), énolates et réaction aldol, mécanismes réactionnels (acétalisation, spirocyclisation, addition conjuguée de cuprate, réduction par les hydrures), spectroscopie RMN 1H et IR.
- **Partie II — L'iodure d'argent AgI (Q28–Q56)** : chimie minérale, électrochimie et thermodynamique. Configuration électronique, diagrammes E–pH de l'argent et de l'iode, précipitation et dosage argentimétrique des iodures (Nernst, pKs), structures cristallines γ (zinc-blende) et α (superionique), volumes molaires, relation de Clapeyron et stabilisation de la phase α (pression, matrice vitreuse, nanoparticules, solutions solides), pile Ag/Ag3SI/I2.

**Limite de la source** : le sujet disponible est une extraction textuelle sans OCR ; les figures et schémas (figures 1 à 8, schémas 1 à 4, diagrammes E–pH, tables) sont des images illisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; les limites sont signalées et reprises dans la revue.

## Partie I — Synthèse du fragment C1–C13 du Leucascandrolide A

### Q1
#### Solution
D'après la nomenclature IUPAC de 1 (squelette 12,19,20-trioxatricyclo[13.3.1.1^5,9]icosane, substituants en 3, 7, 13, 18), les atomes de carbone portant un hydrogène et quatre substituants différents sont C1 (tête de pont liée à O19, à C2 et à C18), C3 (OMe), C5, C7, C9, C13, C15 et C18 :

$$\boxed{\text{8 centres stéréogènes : C1, C3, C5, C7, C9, C13, C15, C18}}$$

Les doubles liaisons C=C exocycliques, (E pour le 4-méthylpent-1-ényle, Z sur le dessin pour les deux autres : pent-2-énoate, 4-méthylpent-1-én-1-yle en C13, propén-1-yle de la chaîne oxazole), sont stéréogènes :

$$\boxed{\text{3 doubles liaisons stéréogènes — comptées comme 3 « axes » stéréogènes}}$$

### Q2
#### Solution
Au carbone C7, les quatre substituants sont : l'oxygène de la liaison ester, C8, C6 et H. Règles CIP : l'oxygène est prioritaire (Z = 8) : 1 = O. Entre C8 et C6 : C8 mène à C9 (lié à O20, C10, H) et C6 à C5 (lié à O20, C4, H) ; au rang suivant, C10 mène à C11 = C=O (O, O, O) tandis que C4 mène à C3 (O, C, H) : C11 l'emporte, donc 2 = C8 et 3 = C6. Enfin 4 = H.

Sur la représentation dans l'espace de la figure 1, H étant orienté vers l'arrière, la lecture 1 → 2 → 3 est horaire :

$$\boxed{\text{C7 est de descripteur } R}$$

(la méthode CIP et les priorités 1 = O, 2 = C8, 3 = C6, 4 = H sont entièrement déduites de la nomenclature ; le sens de lecture dépend de l'orientation 3D de la figure 1).

### Q3
#### Solution
- **A (1 → 2)** : déconnexion de la **liaison ester C1–O** (ouverture de la macrolactone) **et de la liaison ester O–C(=O) en C5** (départ de la chaîne latérale oxazole, OH libre en C5 dans 2) : 2 est le seco-acide (CO2H en C1, OH libre), obtenu par hydrolyse/saponification de la lactone.
- **B (2 → 3)** : déconnexion de la **liaison C–C entre C13 et C14** et de la **liaison O–C15** du tétrahydropyrane nord (l'oxygène porté par C11 est un OH libre dans 3) : assemblage du fragment C1–C13 (3) et de la chaîne C14–C20 par addition d'un organométallique (dérivé de la chaîne nord) sur un carbonyle en C13 (aldéhyde).
- **D (4 → 5 + 6)** : déconnexion de la **liaison C8–C9** (carbone du méthyle de la pyrone – carbone de l'aldéhyde) et de la **liaison C7–O** du spirocétal (oxygène porté par C11) ; la liaison C8–C9 est créée par addition de l'énolate de la pyrone 5 sur l'aldéhyde 6 (rétro-addition aldol).

### Q4
#### Solution
Les effets stériques (interactions propyléther gauche IPG, butane gauche IBG, interactions 1,3-diaxiales) sont **déstabilisants** (contributions positives). Les effets stéréoélectroniques (effet anomère : recouvrement d'un doublet libre de O avec une liaison C–O antipériplanaire) sont **stabilisants** (contributions négatives).

Pour la conformation Ib (schéma 2) : un atome d'oxygène est en position axiale par rapport à l'autre cycle (2 IPG + 1 effet anomère) et un groupe CH2 est en position axiale (2 IBG). Schéma : un O axial avec ses deux doublets dont l'un est antipériplanaire à la liaison C–O axiale de l'autre cycle (pointillés/grisé sur le schéma 2), et un CH2 axial en interaction butane gauche avec les H axiaux du cycle opposé.

### Q5
#### Solution
Pour Ib : un effet anomère et les interactions stériques d'un O axial (2 IPG) et d'un CH2 axial (2 IBG) :

$$E_{\mathrm{Ib}} = -5{,}9 + 2\times 1{,}7 + 2\times 3{,}8$$

$$\boxed{E_{\mathrm{Ib}} = +5{,}1\ \mathrm{kJ\cdot mol^{-1}}}$$

Classement par énergie croissante (tableau 1) :

$$\boxed{E_{\mathrm{Ia}} = -5{,}0\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{E_{\mathrm{Ib}} = +5{,}1\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{E_{\mathrm{Ic}} = +15{,}2\ \mathrm{kJ\cdot mol^{-1}}}$$

Donc $E_{\mathrm{Ia}} < E_{\mathrm{Ib}} < E_{\mathrm{Ic}}$.

La conformation majoritairement adoptée par I est **Ia** (deux effets anomères, −11,8 kJ/mol, qui compensent les 6,8 kJ/mol d'IPG).

### Q6
#### Solution
Pour II = (2R,8S)-2,8-diméthyl-1,7-dioxaspiro[5.5]undécane, on fait pour chacune des quatre conformations IIa–IId (schéma 3) la somme : effets anomères (−5,9 kJ/mol chacun), IPG/IBG, et interactions 1,3-diaxiales des CH3 axiaux (valeurs indiquées sur le schéma 3 : 16,7 et 10,0 kJ/mol). Les descripteurs étant différents (2R, 8S), la molécule n'a pas d'axe C2 : dans la conformation à **double effet anomère** (type Ia), un méthyle est équatorial et l'autre **axial**, en interaction 1,3-diaxiale avec l'oxygène axial (10,0) : −5,0 + 10,0 = +5,0 kJ/mol au minimum (+3,8 par IBG du méthyle axial). La conformation de type Ib où **les deux méthyles sont équatoriaux** (un seul effet anomère) vaut +5,1 kJ/mol, sans pénalité. Les deux autres (type Ib à deux méthyles axiaux : 5,1 + 16,7 + 10,0 ; type Ic à un méthyle axial : 15,2 + 16,7) dépassent 30 kJ/mol.

$$\boxed{\text{Majoritaire : la conformation à deux CH}_3\text{ équatoriaux (un effet anomère), } \approx +5{,}1\ \mathrm{kJ\cdot mol^{-1}}}$$

La conformation à double effet anomère et un méthyle axial en est très proche (+5,0 sans IBG, +8,8 avec une IBG) : elle coexiste, d'où le pluriel de l'énoncé. La lettre (IIa–IId) de chaque conformation se lit sur le schéma 3.

### Q7
#### Solution
Les groupes Bn et PMB ont été introduits par **protection de l'alcool sous forme d'éther benzylique** (réaction de Williamson). Mécanisme pour R1OPMB : déprotonation de R1OH par NaH (1 éq.) dans THF ou DMF → alcoolate R1O− Na+ ; substitution nucléophile SN2 de l'alcoolate sur le chlorure de p-méthoxybenzyle PMB–Cl → R1OPMB + NaCl.

Mécanisme de la silylation (document 1) : en présence d'Et3N ou d'imidazole, l'oxygène de l'alcool (écrit RO− pour alléger : la base B, trop faible pour former l'alcoolate, capte le proton au cours de l'étape) attaque l'atome de silicium de ClSiR'3, qui peut porter 5 liaisons :

$$\mathrm{RO^- + Cl{-}SiR'_3 \rightarrow [RO{-}SiR'_3{-}Cl]^- \rightarrow ROSiR'_3 + Cl^-}$$

l'intermédiaire pentacoordonné perd Cl−, ce qui déplace la réaction ; il se forme le sel d'ammonium (Et3NH+Cl−) ou d'imidazolium.

### Q8
#### Solution
Les protons acides de la 2-méthyl-4H-pyran-4-one 5 sont les **trois protons du méthyle en C2** : l'arrachement d'un H+ donne un énolate stabilisé par conjugaison étendue avec la double liaison C2=C3 et le carbonyle C4=O (dienolate, charge délocalisée sur C et sur O). Les protons vinyliques (H3, H5, H6) ne sont pas acides (liaisons C(sp2)–H).

Mécanisme avec LiN(SiMe3)2 (LiHMDS, base forte encombrée non nucléophile) dans le THF à −78 °C :

$$\mathrm{CH_3{-}C_2{=}C_3{-}C_4{=}O \xrightarrow{\mathrm{N(SiMe_3)_2^-}} \ ^{-}CH_2{-}C_2{=}C_3{-}C_4{=}O \leftrightarrow CH_2{=}C_2{-}C_3{=}C_4{-}O^-}$$

L'énolate de lithium formé est mésomère (formes céto et énolate, cette dernière avec la charge sur l'oxygène du carbonyle) ; HN(SiMe3)2 est le coproduit.

### Q9
#### Solution
BuLi est nucléophile (pas seulement basique) : outre la déprotonation, le groupe butyle s'additionne sur la pyrone. Produits parasites possibles : addition 1,2 de Bu− sur le **carbonyle C4=O** → après hydrolyse, carbinol (4-butyl-2-méthyl-4H-pyran-4-ol) ; et addition conjuguée 1,4 (butyle en C6, énolate puis cétone 2-butyl-6-méthyl-2,3-dihydro-4H-pyran-4-one après hydrolyse).

### Q10
#### Solution
Mécanisme : l'énolate de lithium de 5 (Q8), nucléophile sur son carbone CH2−, attaque le carbone électrophile du carbonyle de l'aldéhyde 6 (addition 1,2) ; l'alcoolate formé est protoné à l'hydrolyse acide (H3O+) → alcool secondaire 7, avec création de la liaison C–C entre le CH2 de l'énolate et le carbone de l'aldéhyde.

Structure topologique de 7 : 2-[CH2–CH(OH)–R]–4H-pyran-4-one, où R est la chaîne carbonée de 6 (portant les groupes protecteurs OBn et OPMB).

L'aldéhyde 6 étant chiral, l'attaque des deux faces de son carbonyle donne deux composés qui ne sont pas images l'un de l'autre dans un miroir :

$$\boxed{\text{les deux alcools 7 sont des diastéréoisomères (mélange équimolaire)}}$$

### Q11
#### Solution
8 est l'**éther silylé TBS** de l'alcool de 7 conservé pour la suite (descripteur R au centre créé) :

$$\mathrm{ROH + TBSCl \xrightarrow{imidazole,\ solvant\ aprotique\ polaire} ROTBS\ (8) + [ImH]^+Cl^-}$$

Le sel formé simultanément est le **chlorure d'imidazolium** (imidazole protoné par le HCl libéré).

La durée de 18 h s'explique par la lenteur de la silylation d'un alcool secondaire encombré par le TBSCl (groupe très encombré) catalysée par l'imidazole (nucléophile faible) : la formation de l'intermédiaire pentacoordonné du silicium est difficile stériquement, d'où un temps long pour atteindre 90 % de rendement.

### Q12
#### Solution
Équation d'oxydo-réduction (la DDQ capte 2 e− et 2 H+) :

$$\mathrm{R{-}O{-}CH_2{-}Ar + DDQ + H_2O \rightarrow R{-}OH + Ar{-}CHO + DDQH_2}$$

avec Ar = C6H4–OMe (p-méthoxybenzaldéhyde comme coproduit) et DDQH2 = 2,3-dichloro-5,6-dicyanohydroquinone. Mécanisme : oxydation du carbone benzylique en cation oxocarbénium Ar–CH(+)–O–R, attaque de l'eau → **hémiacétal** Ar–CH(OH)–O–R, puis hydrolyse de cet hémiacétal → R–OH + Ar–CHO.

9 est donc le composé déprotégé (OH libre à la place de l'éther PMB), les autres groupes (OBn, OTBS) intacts ; stéréochimie : c'est la liaison O–CH2Ar qui est coupée, aucune liaison d'un centre stéréogène n'est rompue ; les configurations sont donc conservées (dont le centre R portant OTBS).

### Q13
#### Solution
La **DDQ est l'oxydant** (quinone qui passe à l'hydroquinone DDQH2 en captant 2 e− + 2 H+) ; l'**éther benzylique PMB de 8 est le réducteur** (son carbone benzylique, riche en électrons grâce au OMe, est oxydé).

On préfère la DDQ à une hydrogénation catalytique (H2/Pd) car elle est **chimiosélective** : conditions douces (milieu diphasique H2O–CH2Cl2 tamponné à pH 7), elle n'attaque que l'éther PMB (le plus riche en électrons) et laisse intacts les doubles liaisons C=C, les éthers Bn et le groupe TBS, que l'hydrogénation risquerait de réduire.

### Q14
#### Solution
Au niveau du carbone spirannique de 10, la fonction nouvellement créée est une fonction **acétal** (cétal) : le carbone spirannique est désormais lié à deux atomes d'oxygène (un par cycle).

Dans le cas général, on obtient un acétal à partir d'une cétone ou d'un aldéhyde par réaction avec **deux équivalents d'alcool (ou un diol)** en milieu **acide** (APTS, acide p-toluenesulfonique, BF3·OEt2…), avec élimination d'eau (montage Dean-Stark).

### Q15
#### Solution
Sites de protonation possibles du cycle pyrone de 9 : l'oxygène du cycle (O1), l'oxygène du carbonyle (C4=O), et les carbones C3 et C5 des doubles liaisons. Le plus probable est **l'oxygène du carbonyle C4=O** : la protonation donne l'ion 4-hydroxypyrilium, aromatique (6 électrons π), donc très stabilisé.

Mécanisme plausible vers 10 : protonation sur O4 → ion pyrilium ; l'alcool libre de 9 (issu de la déprotection PMB, Q12) attaque par son oxygène le carbone C2 du pyrilium (carbone électrophile adjacent de O1+) → formation de la liaison C–O et du second cycle partageant C2 ; après déprotonation de l'oxonium puis tautomérie de l'énol en cétone (aucune molécule d'eau n'est éliminée : 10 est un isomère de 9), on obtient la spiroénone 10 (carbone spirannique = C2, porteur de la fonction acétal, cf. Q14).

### Q16
#### Solution
Le taux de conversion de 50 % après 4 jours en milieu acide fort (acide trifluoroéthanoïque, pKa = 0,3) indique un **équilibre** (formation réversible de l'acétal) : la réaction est sous **contrôle thermodynamique**, et 10 est le produit le plus stable (thermodynamique).

10' est l'**épimère de 10 au carbone spirannique** (autre diastéréoisomère de la spirocyclisation). Il est minoritaire parce que sa conformation est défavorable : perte d'un effet anomère et/ou interactions 1,3-diaxiales (cf. analyse conformationnelle de la première partie ; pénalités de 16,7 et 10,0 kJ/mol lues sur le schéma 3), alors que 10 adopte la conformation à double effet anomère (analogue à Ia/IIa).

### Q17
#### Solution
Protocole simple : **ré-équilibrer** — remettre le mélange (9 résiduel + 10') dans les mêmes conditions (CF3COOH, benzène, plusieurs jours) : l'équilibre étant déplacé vers 10, la quantité de 10 augmente à chaque cycle. Concrètement : séparer 10 (chromatographie), puis recycler 9 et 10' récupérés ; la réaction étant une isomérisation, il n'y a pas d'eau à éliminer.

### Q18
#### Solution
Le bromure de vinylmagnésium + CuI forme un **cuprate vinylique**, qui attaque la spiroénone 10 en **addition conjuguée 1,4** sur l'énone : le groupe vinyle se fixe sur le carbone β de l'énone, par la face la moins encombrée (opposée au volumineux groupe silyloxy OTBS) ; l'énolate formé est protoné à l'hydrolyse, la cétone est restituée. 11 = produit de 1,4-addition du vinyl sur 10.

Représentation de Cram (figure 2) : attaque du cuprate anti par rapport au OTBS ; le nouveau stéréocentre en β porte le vinyle en position la moins encombrée (équatorial), l'hydrogène résultant de la protonation de l'énolate étant du côté opposé.

### Q19
#### Solution
La figure 3 donne, pour le modèle de 10, les charges partielles et la plus basse orbitale vacante (LUMO = π* de l'énone) : le plus gros coefficient de la LUMO est sur le **carbone β de l'énone**, alors que la charge partielle la plus positive est sur le carbone du carbonyle (+0,645, contre +0,291 pour le carbone β). L'attaque observée sur le carbone β suit donc l'orbitale et non les charges :

$$\boxed{\text{addition conjuguée 1,4, sous contrôle orbitalaire (cuprate = nucléophile mou, guidé par la LUMO)}}$$

En l'absence de sel de cuivre, le magnésien (nucléophile dur, contrôle de charges) attaquerait le carbone de la fonction carbonyle (addition 1,2) → alcool (addition directe sur C=O).

### Q20
#### Solution
Par analogie avec LiAlH4, le L-Sélectride Li[CH(CH3)CH2CH3]3BH apporte H− sur la cétone de 11. Le L-Sélectride étant très encombré, l'hydrure attaque par la **face la moins encombrée** du carbonyle (attaque équatoriale sur la conformation chaise, cf. schéma 3) → alcool 12 obtenu seul (sélectivité cinétique stérique), avec le OH en position axiale.

12 ne correspond pas à l'alcool le plus stable : l'épimère à OH équatorial serait thermodynamiquement plus stable ; 12 est le **produit cinétique** de l'attaque de l'hydrure encombré.

### Q21
#### Solution
- **13** : benzylation de l'alcool de 12 : KH dans le THF déprotonne l'OH → alcoolate ; SN2 sur BnBr (bromure de benzyle) → éther benzylique 13 (configuration conservée). Rendement 98 %.
- **14** : déprotection sélective du silylé par le fluorure de tétra-n-butylammonium (TBAF) dans le THF : F− attaque le silicium (liaison Si–F très forte) → alcool libre 14 ; les éthers benzyliques (Bn) sont stables dans ces conditions.

Représentations de Cram de 13 et 14 : même squelette et mêmes configurations ; en 13 le OH de 12 est remplacé par OBn, en 14 le OTBS est remplacé par OH.

### Q22
#### Solution
Le spirocétal existe déjà dans 14 (il est formé dès 10) ; 4 n'en diffère que par le groupe OSi(i-Pr)3 en C9 à la place du OH libre : il s'agit d'une **silylation** (document 1). Conditions : chlorure de triisopropylsilyle (i-Pr)3SiCl, imidazole (ou Et3N), dans CH2Cl2 (ou DMF) anhydre, à température ambiante.

Structure topologique de 4 : noyau **1,7-dioxaspiro[5.5]undécane** (deux cycles à six chaînons partageant le carbone spirannique, chacun portant un oxygène adjacent au spiro), substitué par deux groupes OBn, un groupe OSi(i-Pr)3 (TIPS), un méthyle et un groupe vinyle.

### Q23
#### Solution
Rôles des réactifs : **AlCl3** est un acide de Lewis qui se chélate sur les deux oxygènes (l'oxygène du benzyle en C13 et l'oxygène en C11), ce qui polarise et active sélectivement la liaison entre l'oxygène en C11 et le **carbone anomère** (spirannique) ; la rupture de cette liaison C–O libère un **cation oxocarbénium** (contre-ion AlCl4−). **Et3SiH** est la source d'hydrure : H− attaque le cation oxocarbénium par **approche axiale** (imposée par la conformation chélatée), ce qui donne le tétrahydropyrane **cis-2,6-disubstitué** 3, seul isomère détectable (73 %).

Nature de la réaction : **ouverture réductrice d'un acétal** (réduction ionique du cation oxocarbénium par un hydrosilane, en milieu acide de Lewis).

Produit minoritaire possible : l'épimère obtenu par attaque **équatoriale** de l'hydrure (THP trans-2,6-disubstitué).

### Q24
#### Solution
Série de transformations pour introduire CO2H en position 1 du THP 3 :
1. dans 3, C1 et C2 sont les carbones du groupe vinyle : hydroboration de l'alcène terminal (BH3 dans le THF), puis hydrolyse oxydante (H2O2, NaOH) → alcool primaire en C1 (régiosélectivité anti-Markovnikov) ; l'alcool secondaire libre en C11 est à protéger au préalable ;
2. oxydation de l'alcool primaire en acide carboxylique par un oxydant fort en milieu aqueux acide (CrO3/H2SO4, réactif de Jones, dans la propanone) → CO2H en C1.

### Q25
#### Solution
La cyclisation de 16' avec le butoxyéthène forme le cycle à six chaînons de 17 : elle s'apparente à une **réaction de Diels–Alder** (hétéro-Diels–Alder, cycloaddition [4+2]) entre l'hétérodiène O=C–C=C de 16' (C=O du groupe acide et C=C du cétène) et l'éther d'énol CH2=CH–O–n-Bu, diénophile riche en électrons.

Étapes : à 85 °C, 16 perd une molécule de propanone (rétro-[4+2]) et libère le **cétène 16'** ; le CH2 nucléophile de l'éther d'énol se lie au carbone central (électrophile) du cétène, qui devient le C=O cétonique du cycle, et l'oxygène du groupe acide se lie au carbone porteur de OBu ; une tautomérie donne la forme énol (chélatée) du groupe acétyle : 17.

### Q26
#### Solution
Mécanisme acido-catalysé (APTS) de 17 → 5 dans THF/H2O au reflux, en plusieurs étapes : protonation de l'oxygène de l'OBu et départ de n-BuOH (ion oxocarbénium), addition d'eau → hémiacétal, qui s'ouvre en aldéhyde et acide carboxylique (β-céto-acide) ; décarboxylation de ce β-céto-acide (CO2) → composé 1,3,5-tricarbonylé CH3CO–CH2–CO–CH2–CHO ; cyclisation (l'OH de l'énol du groupe acétyle attaque l'aldéhyde protoné → hémiacétal cyclique) puis déshydratation → **pyrone 5** (2-méthyl-4H-pyran-4-one).

Sous-produits : le **n-BuOH** et un produit gazeux, le **CO2** (décarboxylation de l'intermédiaire β-céto-acide).

### Q27
#### Solution
RMN 1H (CDCl3, 250 MHz) : 2,27 ppm (3 H, d, J = 1,75 Hz) = CH3 en C2, couplage allylique 4J avec H3 ; 6,15 ppm (1 H, d, J = 1,75 Hz) = H3 ; 6,27 ppm (1 H, d, J = 6 Hz) et 7,68 ppm (1 H, d, J = 6 Hz) = H5 et H6, couplés en vicinal (3J = 6 Hz), H6 (voisin de l'oxygène du cycle) étant le plus déblindé. Tous les pics sont des doublets, conforme à la structure.

IR : 3007 cm−1 (moyenne) = ν(C–H) des =C–H ; 1667 cm−1 (forte) = ν(C=O) de la pyrone, abaissée par conjugaison (une cétone conjuguée classique sort vers 1685–1715 cm−1, abaissement de 20 à 30 cm−1 par conjugaison) ; 1615 cm−1 (moyenne) = ν(C=C) du cycle.

$$\boxed{\text{Les données RMN et IR confirment la structure de la 2-méthyl-4H-pyran-4-one 5}}$$

## Partie II — L'iodure d'argent AgI

### Q28
#### Solution
Ag (Z = 47) : configuration [Kr] 4d10 5s1. L'ion Ag+ perd l'électron 5s :

$$\boxed{\mathrm{Ag^+}\ :\ [\mathrm{Kr}]\,4d^{10}}$$

Toutes les couches sont alors pleines : il n'y a pas de couche partiellement remplie.

### Q29
#### Solution
Le point A est à l'intersection de la droite frontière Ag+/Ag2O3(s) et de la droite frontière Ag2O3(s)/AgO(s). On combine les couples donnés : Ag2O3 + 6 H+ + 4 e− = 2 Ag+ + 3 H2O, d'où

$$E^\circ(\mathrm{Ag_2O_3/Ag^+}) = \frac{2\times 1{,}57 + 2\times 1{,}77}{4} = 1{,}67\ \mathrm{V}$$

Droite Ag+/Ag2O3 à [Ag+] = 10−2 mol/L :

$$E = 1{,}67 - \frac{0{,}06}{4}\log\frac{[\mathrm{Ag^+}]^2}{[\mathrm{H^+}]^6} = 1{,}73 - 0{,}09\,\mathrm{pH}$$

Droite Ag2O3/AgO (Ag2O3 + 2 H+ + 2 e− = 2 AgO + H2O) :

$$E = 1{,}57 - 0{,}06\,\mathrm{pH}$$

Intersection : 1,73 − 0,09 pH = 1,57 − 0,06 pH, soit pH = 5,3 et E = 1,25 V (la droite AgO/Ag+, E = 1,89 − 0,12 pH, passe aussi par ce point, cohérence) :

$$\boxed{\mathrm{pH}_A \approx 5{,}3}$$

$$\boxed{E_A \approx 1{,}25\ \mathrm{V}}$$

### Q30
#### Solution
En parcourant le diagramme E–pH de l'iode de haut en bas (E décroissant) : domaine 1 = **HIO3** (forme acide, E le plus élevé), 2 = **IO3−** (pH basique, E élevé), 3 = **I2**, 4 = **I3−** (formé par I2 + I− ⇌ I3−, K ≈ 700, domaine accolé à I2), 5 = **I−** (le plus réducteur). Justifications : E°(I2(aq)/I−) = 0,62 V fixe la frontière I2/I− ; en milieu basique, I2 se dismute (3 I2 + 6 OH− → IO3− + 5 I− + 3 H2O) ; HIO3/IO3− est le couple le plus oxydant (frontière avec H2O/O2).

### Q31
#### Solution
Lewis de IO3− : iode central avec une double liaison I=O, deux liaisons simples I–O− et un doublet non liant sur I (géométrie pyramidale trigonale) ; charge formelle globale −1.

Lewis de I3− : [I–I–I]− linéaire, trois doublets sur chaque iode terminal, deux liaisons et trois doublets sur l'iode central qui porte la charge −1 (10 électrons, hypervalent).

### Q32
#### Solution
Observation : décoloration de la solution de I2 et apparition de précipités (AgI jaune, AgIO3 blanc). Réactions impliquées (espèces du diagramme E–pH) : dismutation 3 I2 + 3 H2O ⇌ IO3− + 5 I− + 6 H+, déplacée par les précipitations Ag+ + I− → AgI(s) (10^16,1) et, Ag+ étant en excès, Ag+ + IO3− → AgIO3(s) (10^7,5). Réaction bilan :

$$\mathrm{3\,I_2(aq) + 6\,Ag^+ + 3\,H_2O \rightarrow 5\,AgI_{(s)} + AgIO_{3(s)} + 6\,H^+}$$

Constante à pH 3 : la frontière IO3−/I2 (5 e−, pente −0,072 V par unité de pH) se lit à ≈ 0,97 V à pH 3 sur le diagramme, et E°(I2/I−) = 0,62 V ; la dismutation échange 5 e− : log K1 = 5×(0,62 − 0,97)/0,06 ≈ −29. Avec les deux précipitations : log K = −29 + 5×16,1 + 7,5 ≈ 59 :

$$\boxed{K \approx 10^{59}\ \text{à pH 3}\ \text{(réaction quantitative)}}$$

### Q33
#### Solution
Pas de réaction redox concurrente : en présence de AgI(s), [Ag+] = Ks/[I−] reste très faible, donc E(Ag+/Ag) = 0,80 + 0,06 log[Ag+] = 0,80 + 0,06 log(Ks/[I−]) ≈ −0,05 V pour [I−] = 10−2 mol/L, très inférieur à E°(I2/I−) = 0,62 V : I− n'est pas oxydé par Ag+ tant que AgI précipite.

La précipitation commence dès la première goutte : le seuil est [Ag+] = Ks/[I−] = 10−16,1/10−2 = 10−14,1 mol/L, atteint dès qu'une goutte (0,05 mL) d'une solution même diluée de AgNO3 est versée. En fin de précipitation, x1 = a :

$$\boxed{x_1 = a = 10^{-2}\ \mathrm{mol\cdot L^{-1}}}$$

### Q34
#### Solution
Pour x < x1, tout l'argent ajouté précipite : [I−] = a − x et

Pour $x < x_1$ :

$$c = \frac{K_s}{a - x}$$

Pour $x > x_1$, tout I− est consommé ; le bilan argent $x = c + [\mathrm{I^-}]$ avec $[\mathrm{I^-}] = K_s/c$ négligeable devant $c$ donne :

$$c = x - a$$

### Q35
#### Solution
Montage potentiométrique : une **électrode d'argent métallique** (fil d'Ag), indicatrice du couple Ag+/Ag, et une électrode de référence (ECS, calomel saturé), plongées dans la solution d'iodure ; la différence de potentiel est lue sur un millivoltmètre à haute impédance. Le potentiel de l'électrode d'argent vaut E = E°(Ag+/Ag) + 0,06 log[Ag+].

### Q36
#### Solution
Signal E = f(x) : avant l'équivalence, E = 0,80 + 0,06 log(Ks/(a−x)) augmente lentement (logarithmiquement) quand x approche x1 ; à x = x1, **saut de potentiel brutal** ([Ag+] passe de Ks/(a−x) à x−a) ; après l'équivalence, E = 0,80 + 0,06 log(x−a) augmente lentement. Courbe en S croissante. Le saut repère x1 = a, ce qui permet de doser les ions I− (volume équivalent).

### Q37
#### Solution
Pour a = 10−2 mol/L : [Ag+] = Ks/(a−x) avant x1, √Ks à x1, x−a après.

$$E(x=0) = 0{,}80 + 0{,}06\log(10^{-14{,}1}) = -0{,}05\ \mathrm{V}$$

$$E(0{,}99x_1) = 0{,}80 + 0{,}06\log(10^{-12{,}1}) = 0{,}07\ \mathrm{V}$$

$$E(x_1) = 0{,}80 + 0{,}06\log(10^{-8{,}05}) = 0{,}32\ \mathrm{V}$$

$$E(1{,}01x_1) = 0{,}80 + 0{,}06\log(10^{-4}) = 0{,}56\ \mathrm{V}$$

Entre 0,99 x1 et 1,01 x1, le potentiel varie de ≈ 0,49 V :

$$\boxed{\text{le saut à l'équivalence est d'environ 0,5 V entre } \pm 1\,\%\ :\ \text{le dosage est très sensible}}$$

### Q38
#### Solution
Oui, en principe : AgI (pKs = 16,1) est beaucoup moins soluble que AgBr (pKs = 12,3), donc AgI précipite d'abord. Quand [Ag+] atteint le seuil de précipitation de AgBr, soit Ks(AgBr)/[Br−] = 10−10,3 mol/L pour [Br−] = 10−2 mol/L, il reste [I−] = Ks(AgI)/[Ag+] = 10−5,8 mol/L, c'est-à-dire que 99,98 % des I− sont déjà précipités. Les deux précipitations donnent **deux sauts de potentiel distincts** (ΔpKs ≈ 3,8 suffisant) : le dosage séparé I−/Br− est possible par argentimétrie avec détection potentiométrique.

### Q39
#### Solution
Phase γ (zinc-blende) : 4 motifs AgI par maille cubique à faces centrées. Paramètre de maille à partir de la masse volumique :

$$a = \left(\frac{4M}{\rho N_A}\right)^{1/3} = \left(\frac{4\times 0{,}235}{5710\times 6{,}0\times 10^{23}}\right)^{1/3} = 6{,}50\times 10^{-10}\ \mathrm{m} = 650\ \mathrm{pm}$$

Distance Ag–I (moitié de la diagonale du petit cube, Ag en site tétraédrique) :

$$d_{\mathrm{Ag-I}} = \frac{a\sqrt{3}}{4} = 282\ \mathrm{pm}$$

Comparaison : r(Ag+) + r(I−) = 100 + 216 = 316 pm ; r(Ag) + r(I) = 145 + 139 = 284 pm. La distance mesurée est très inférieure à la somme des rayons ioniques et voisine de la somme des rayons covalents :

$$\boxed{\text{la liaison Ag–I dans la phase } \gamma \text{ a un fort caractère covalent}}$$

### Q40
#### Solution
Phase α : les I− forment un réseau cubique centré de paramètre a = 504 pm. Dans le modèle ionique (sphères dures de rayon ionique), les I− plus proches voisins, distants de a√3/2 (demi-diagonale du cube), doivent être tangents : a√3/2 = 436 pm, à comparer à 2 r(I−) = 432 pm (soit r = a√3/4 = 218 pm pour 216 pm tabulé). L'accord est à 1 % près.

$$\boxed{\text{le modèle ionique est valide pour la phase } \alpha\ (\text{ions I}^-\text{ tangents suivant la diagonale du cube})}$$

### Q41
#### Solution
Schéma : maille cubique centrée (I− aux 8 sommets et au centre), avec un site tétraédrique interstitiel marqué en position (1/2, 1/4, 0) et ses équivalents (12 sites tétraédriques par maille pour 2 Ag+). Distance moyenne Ag–I si Ag+ occupe les sites tétraédriques :

$$d_{\mathrm{Ag-I}} = \frac{a\sqrt{5}}{4} = \frac{504\times 2{,}236}{4} = 282\ \mathrm{pm}$$

Cette distance est inférieure à r(Ag+) + r(I−) = 316 pm : le site (282 − 216 = 66 pm) est trop petit pour Ag+ (100 pm), qui n'y est pas retenu dans un puits profond ; de plus les sites tétraédriques sont nombreux, équivalents et peu espacés, avec une barrière énergétique faible (Ag+ très polarisable) → le sous-réseau des Ag+ est quasi liquide :

$$\boxed{\text{oui, ce résultat explique la forte mobilité des Ag}^+\text{ et la conductivité } \approx 1\ \Omega^{-1}\mathrm{cm}^{-1}}$$

### Q42
#### Solution
Phase γ (4 AgI par maille, masse volumique donnée) :

$$V_{m,\gamma} = \frac{M}{\rho} = \frac{0{,}235}{5710} = 4{,}12\times 10^{-5}\ \mathrm{m^3\cdot mol^{-1}}$$

Phase α (2 I− par maille cubique centrée, donc 2 AgI par maille, a = 504 pm) :

$$V_{m,\alpha} = \frac{N_A a^3}{2} = \frac{6{,}0\times 10^{23}\times (504\times 10^{-12})^3}{2} = 3{,}84\times 10^{-5}\ \mathrm{m^3\cdot mol^{-1}}$$

La phase α est donc plus dense que γ : ΔV = Vm,α − Vm,γ = −2,8×10−6 m³/mol.

### Q43
#### Solution
À l'équilibre entre les deux phases, les potentiels chimiques sont égaux : μγ(P,T) = μα(P,T). Pour un déplacement élémentaire le long de la courbe d'équilibre, dμ = Vm dP − Sm dT s'applique à chaque phase, d'où :

$$\boxed{V_{m,\gamma}\,dP - S_{m,\gamma}\,dT = V_{m,\alpha}\,dP - S_{m,\alpha}\,dT}$$

### Q44
#### Solution
À l'équilibre, ΔG = ΔH − TΔS = 0 pour la transformation γ → α, donc ΔS = ΔH/T. D'après Q43, dP/dT = (Sm,α − Sm,γ)/(Vm,α − Vm,γ) = ΔS/ΔV, d'où :

$$\boxed{S_{m,\alpha} - S_{m,\gamma} = \frac{\Delta H_{\gamma\to\alpha}}{T}}$$

### Q45
#### Solution
Clapeyron : dP/dT = ΔH/(TΔV). À P = 1 atm et θ = 147 °C (T = 420 K), Q = ΔH(γ→α) = 6,7 kJ/mol (absorbée) et ΔV = −2,8×10−6 m³/mol :

$$\frac{dP}{dT} = \frac{\Delta H}{T\,\Delta V} < 0 \quad\Rightarrow\quad P - P^\circ = \frac{\Delta H}{\Delta V}\ln\frac{T}{T_0}$$

Pour stabiliser α à T = 298 K (T0 = 420 K ; 420/298 ≈ √2, donc ln(T/T0) ≈ −0,35 d'après la courbe fournie) :

$$P - P^\circ = \frac{6700}{-2{,}8\times 10^{-6}}\times(-0{,}35) \approx 8\times 10^{8}\ \mathrm{Pa}$$

$$\boxed{P \approx 8\times 10^{8}\ \mathrm{Pa} \approx 8\ \mathrm{kbar}\ (\approx 8000\ \mathrm{bar})}$$

Approximations : ΔH et ΔV supposés indépendants de T et de P sur l'intervalle.

### Q46
#### Solution
La recristallisation α → γ est un processus de **nucléation + croissance** qui exige un réarrangement du réseau des I− et une réorganisation des Ag+. Dans une matrice vitreuse refroidie brutalement, la matrice rigide s'oppose à l'augmentation de volume qu'exige α → γ (Vm,γ > Vm,α de 7 %, Q42) et à la réorganisation des I− : la transformation est **cinétiquement bloquée**, la phase α métastable est piégée.

### Q47
#### Solution
Pour une particule sphérique de rayon r, d'aire A = 4πr² :

$$\boxed{E_{surf} = 4\pi\sigma r^2}$$

### Q48
#### Solution
Pour n mol de AgI formant N particules de rayon r : n Vm = N (4/3)πr³, et l'énergie de surface totale vaut N·4πr²σ, soit par mole :

$$E_{surf,m} = \frac{N\,4\pi r^2\sigma}{n} = \frac{3\sigma V_m}{r}$$

D'où, en ajoutant ce terme à l'enthalpie libre molaire du cristal infini (tables) :

$$\boxed{\Delta_f G^\circ(\varphi, r) = \Delta_f G^\circ(\varphi, \infty) + \frac{3\sigma V_m}{r}}$$

### Q49
#### Solution
Différence d'enthalpie libre molaire entre nanocristaux de phase α et de phase γ (chaque nanocristal conservant sa quantité de matière : $r_\gamma^3/r_\alpha^3 = V_{m,\gamma}/V_{m,\alpha}$) :

$$\Delta G(r) = \left[\Delta_f G^\circ_\alpha(\infty) - \Delta_f G^\circ_\gamma(\infty)\right] + \frac{3\sigma_\alpha V_{m,\alpha}}{r_\alpha} - \frac{3\sigma_\gamma V_{m,\gamma}}{r_\gamma}$$

Avec Vm,γ = Vm,α(1+ε) (énoncé), donc rγ = rα(1+ε)^(1/3), le changement de phase est déplacé vers les basses températures si le terme de surface est négatif (α favorisée), soit σα Vm,α/rα < σγ Vm,γ/rγ :

$$\boxed{\sigma_\alpha < \sigma_\gamma\,(1+\varepsilon)^{2/3}}$$

(ici $\varepsilon \approx 0{,}07$ d'après Q42)

### Q50
#### Solution
Schéma de la pile en fonctionnement :

```
   e- ──────────────────────────────►
   Ag(s) │ Ag3SI (solide, conducteur Ag+) │ I2(g) sur carbone
   anode (-)                              cathode (+)
   Ag+ ───────────────────────────────► (migration dans l'électrolyte)
```

Demi-équations : anode (−) : Ag(s) → Ag+ + e− ; cathode (+) : ½I2(g) + e− → I−. Les électrons circulent dans le circuit extérieur (anode → cathode), les ions Ag+ migrent dans l'électrolyte solide de l'anode vers la cathode, où ils forment AgI avec les I− produits. Bilan : Ag(s) + ½I2(g) → AgI(s).

### Q51
#### Solution
Pour le bilan Ag(s) + ½I2(g) → AgI(s), n = 1 et :

$$\Delta_r G = \Delta_f G^\circ(\mathrm{AgI}) - \tfrac{1}{2}\mu(\mathrm{I_2(g)}) = -66{,}2 - 0 = -66{,}2\ \mathrm{kJ\cdot mol^{-1}}$$

car la vapeur de diiode est en équilibre avec I2(s) (rappel de l'énoncé) : son potentiel chimique est celui du solide (ΔfG° = 0), et non celui du gaz sous 1 bar (qui donnerait −75,7 kJ/mol, soit 0,78 V).

$$\boxed{E_{\mathrm{vide}} = \frac{-\Delta_r G}{nF} = \frac{66\,200}{96\,500} \approx 0{,}69\ \mathrm{V}}$$

### Q52
#### Solution
On serre une pastille de Ag3SI entre deux **électrodes bloquantes** (carbone ou or) et on applique une tension continue : un électrolyte purement ionique (conduction par Ag+) ne laisse passer qu'un courant transitoire de polarisation des électrodes, tandis qu'une conduction électronique donnerait un courant permanent. Si le courant permanent est nul (seul un transitoire est observé), la conductivité électronique de Ag3SI est négligeable devant sa conductivité ionique.

### Q53
#### Solution
La figure 8 donne le potentiel de chaque électrode (par rapport à une référence d'argent) en fonction de la **densité de courant** débitée : ce sont des courbes de polarisation, qui mesurent les **surtensions** des électrodes. À la **cathode**, le potentiel reste voisin de 0,68 V (la tension à vide de Q51) jusqu'à quelques centaines de μA/cm² et ne fléchit que légèrement ensuite : la réduction de I2 sur le mélange graphite–iode (grande surface, I2 gazeux accessible) est rapide. À l'**anode**, le potentiel, nul à faible courant, croît fortement au-delà de quelques centaines de μA/cm² (≈ 0,3 V vers 700 μA/cm²) : l'oxydation Ag → Ag+ à l'interface solide/solide plaque d'argent–électrolyte est limitante (faible aire de contact réelle, qui se dégrade quand l'argent est consommé) ; l'amalgame Ag–Hg améliore ce contact.

### Q54
#### Solution
À la cathode, la décharge produit AgI : Ag+ + ½I2 + e− → AgI. AgI étant un bien moins bon conducteur ionique que Ag3SI, il se forme à la cathode une couche de AgI dont l'épaisseur e croît linéairement avec le temps à densité de courant fixée (charge passée ∝ t) ; la résistance ajoutée R = e/(σ·S) croît donc linéairement, et la chute ohmique R·i fait chuter la tension de pile linéairement avec le temps, comme le prévoient les auteurs.

### Q55
#### Solution
Le diagramme de phase Ag3SI–AgI montre une **solution solide jusqu'à 8 % de AgI** dans Ag3SI : le AgI formé à la cathode se dissout dans l'électrolyte Ag3SI (solution solide de structure α conservée, encore bon conducteur ionique) au lieu de constituer une couche résistive séparée. La résistance à la cathode reste donc faible et la chute de tension expérimentale est beaucoup plus faible que prévu.

### Q56
#### Solution
- **Pression** : stabilise efficacement α à l'ambiante, mais il faut ≈ 8 kbar → appareillage lourd et coûteux, peu transportable ; la stabilisation cesse dès que la pression est relâchée.
- **Matrice vitreuse** : simple et efficace (piégeage cinétique), mais ne concerne que de petits cristaux dispersés (faible fraction volumique d'α), conductivité globale réduite, phase métastable (recristallisation si l'on chauffe).
- **Nanoparticules** : stabilisent α à l'ambiante si r est assez petit (condition de Q49 sur σ et ε) ; mais tailles très petites difficiles à manipuler, conductivité diminuée, risque d'agglomération/coalescence (retour à γ) à la chauffe.
- **Solutions solides** (type Ag3SI) : structure de type α stable à température ambiante avec une bonne conductivité ionique (un peu inférieure à celle de α pur), mise en œuvre aisée → **meilleur compromis pour les électrolytes solides de piles** ; inconvénients : conductivité ionique < α pur et nécessité de vérifier que la conductivité électronique reste très faible.

## Bilan

- **Partie I (chimie organique)** : dénombrement des éléments stéréogènes à partir de la nomenclature (8 centres + 3 C=C stéréogènes) ; règles CIP au C7 (O > C8 > C6 > H) ; rétrosynthèse (déconnexion ester, liaison C–C d'assemblage, rétro-aldol) ; analyse conformationnelle des spiro[5.5] (effet anomère −5,9 kJ/mol stabilisant vs IPG 1,7 et IBG 3,8 kJ/mol déstabilisants ; Ia majoritaire pour I, conformation à deux CH3 équatoriaux pour II) ; protections d'alcools (Williamson Bn/PMB, silylation via Si pentacoordonné, déprotections TBAF et DDQ chimiosélective) ; énolate de pyrone (LiHMDS) et aldol (diastéréoisomères car aldéhyde chiral) ; acétalisation acido-catalysée (contrôle thermodynamique, épimère majoritaire = double effet anomère) ; cuprate vinylique en 1,4 (contrôle orbitalaire, LUMO sur le Cβ) ; réduction stéréosélective par les hydrures encombrés (produit cinétique) ; spectroscopie RMN/IR de la pyrone.
- **Partie II (AgI)** : E°(Ag2O3/Ag+) par combinaison de couples (1,67 V), point triple A = (5,3 ; 1,25 V) ; diagramme E–pH de l'iode (I−/I2/I3−/HIO3/IO3−) ; précipitation AgI (pKs 16,1) et dosage argentimétrique (E = 0,80 + 0,06 log[Ag+], saut de ≈ 0,5 V à l'équivalence) ; dosage différencié I−/Br− (ΔpKs) ; structures zinc-blende (d = a√3/4 = 282 pm) et cubique centrée (site tétraédrique, d = a√5/4 = 282 pm) → liaison covalente, modèle ionique valide en α (I− tangents), mobilité des Ag+ ; Vm,γ = 4,12×10−5 et Vm,α = 3,84×10−5 m³/mol ; Clapeyron (dP/dT = ΔH/(TΔV)) → ≈ 8 kbar pour stabiliser α à 298 K ; énergie de surface des nanoparticules (ΔfG°(r) = ΔfG°(∞) + 3σVm/r) et condition σα < σγ(1+ε)^(2/3) ; pile Ag/Ag3SI/I2 (E = 0,69 V), électrodes bloquantes pour tester la conduction ionique, couche de AgI à la cathode et solution solide Ag3SI–AgI (8 %).
- **Limites** : les questions appuyées sur des images non OCRisées (figures 1–8, schémas 1–4, diagrammes E–pH, tables IR) ont été traitées par la méthode et les réponses déductibles du texte ; les lectures graphiques ou 3D (descripteur de C7, conformères du schéma 3, charges/LUMO de la figure 3, numérotation des domaines E–pH, figure 8) sont signalées dans la revue.
