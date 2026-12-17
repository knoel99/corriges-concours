# Mines-Ponts PC — Chimie 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f9aefe5ffd41bb06e917e7aeed714aba9ecc5c49#diff-81fe3699dab472b22cbfd625ed9fa388b14ea2b4a92e532629fd9544139be738) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PC, session 2018 (4 h, calculatrice et tout dispositif électronique interdits, énoncé de 19 pages, données en fin d'énoncé). **Deux parties indépendantes, 56 questions** au total.

- **Partie I — Synthèse du fragment C1–C13 du Leucascandrolide A (Q1–Q27)** : chimie organique « de synthèse ». Stéréochimie (éléments stéréogènes, descripteurs CIP, rétrosynthèse), analyse conformationnelle de spirocétals (effet anomère contre effets stériques), stratégie de protection/déprotection des alcools (Bn, PMB, TBS, DDQ), réactivité des énolates (pyrone lithiée, aldol), formation et ouverture de spirocétals, cuprates et addition 1,4, réductions stéréosélectives, spectroscopie (RMN 1H, IR).
- **Partie II — L'iodure d'argent AgI (Q28–Q56)** : chimie minérale, électrochimie et thermodynamique. Diagrammes E–pH (Ag, I), précipitation et dosage potentiométrique des halogénures, structures cristallines γ et α de AgI et conduction superionique, relation de Clapeyron, stratégies de stabilisation de la phase α, pile à électrolyte solide Ag3SI.

**Difficulté et gestion du temps** : 4 h pour 56 questions (≈ 4 min/question en moyenne) ; les deux parties sont indépendantes, on peut les aborder dans l'ordre, ou commencer par la partie dont les outils sont les plus familiers (la partie II enchaîne des calculs guidés très rentables). Questions « rapportant vite » : Q28, Q33–Q37 (formules directes), Q39, Q42, Q45, Q47–Q51 (calculs guidés), Q5–Q6 (conformations, valeurs fournies), Q27 (lecture de spectres). Questions plus longues : mécanismes (Q7, Q8, Q10, Q15, Q25, Q26), Q16, Q23, Q29, Q32. **Questions abordables à ne pas laisser passer** : Q1–Q3, Q5, Q8, Q13–Q14, Q28, Q31, Q33–Q38, Q42–Q44, Q47, Q50–Q51.

**Limite de la source** : extraction textuelle sans OCR ; figures et schémas (figures 1–8, schémas 1–4, diagrammes E–pH, tables) en images illisibles. Pour ces questions, la méthode est donnée et la réponse déductible du texte ; les limites sont signalées et reprises dans la revue.

## Partie I — Synthèse du fragment C1–C13 du Leucascandrolide A

Cette partie enchaîne : stéréochimie de la cible (Q1–Q3), analyse conformationnelle de modèles spiro (Q4–Q6), protections d'alcools (Q7), réactivité de la pyrone (Q8–Q10), puis la séquence de synthèse proprement dite (Q11–Q24) et la préparation de la pyrone de départ (Q25–Q27). **Rappels de cours** : un centre stéréogène est un atome portant quatre substituants différents (règles de Cahn–Ingold–Prelog : priorité au Z le plus élevé, ex-aequo on passe au rang suivant) ; une double liaison C=C dont chaque carbone porte deux substituants différents est stéréogène (E/Z) ; l'effet anomère stabilise un doublet libre de l'oxygène d'un acétal en position antipériplanaire d'une liaison C–O (valeur ≈ −5,9 kJ/mol ici), tandis que les interactions gauche (IPG 1,7, IBG 3,8 kJ/mol) et 1,3-diaxiales déstabilisent.

### Q1
> [!INDICATION]
> Utiliser la nomenclature IUPAC donnée dans l'énoncé : compter les atomes de carbone du squelette portant H et un substituant, et repérer les doubles liaisons C=C exocycliques.

> [!INDICATION]
> Le squelette tricyclique comporte des ponts oxygénés (12,19,20-trioxa) : les têtes de pont C1, C5, C9, C15 portent chacune un H et deux chemins différents.

#### Solution
Les centres stéréogènes sont les CH du squelette portant un substituant ou en tête de pont : C1 (lié à O19, C2, C18), C3 (OMe), C5, C7 (O-ester), C9, C13 (chaîne alcényle), C15, C18 (Me) :

$$\boxed{\text{8 centres stéréogènes : C1, C3, C5, C7, C9, C13, C15, C18}}$$

Les trois doubles liaisons C=C exocycliques (pent-2-énoate, 4-méthylpent-1-én-1-yle en C13, propén-1-yle de l'oxazole), (une E, deux Z sur le dessin) sont stéréogènes :

$$\boxed{\text{3 doubles liaisons stéréogènes, comptées comme 3 « axes »}}$$

> [!METHODE]
> Pour dénombrer les éléments stéréogènes d'une molécule complexe, partir de la nomenclature (positions des hétéroatomes et des substituants) plutôt que du dessin.

### Q2
> [!INDICATION]
> Au carbone C7, classer les quatre substituants (O de l'ester, C6, C8, H) par les règles CIP ; en cas d'égalité, comparer les atomes au rang suivant (penser au carbonyle C11 derrière C10).

> [!INDICATION]
> Une fois H (priorité 4) placé vers l'arrière sur la représentation 3D de la figure 1, lire le sens 1 → 2 → 3.

#### Solution
Priorités : 1 = O (ester), puis C8 vs C6 : C8 → C9 (O, C, H) et C6 → C5 (O, C, H), ex-aequo ; au rang suivant C10 → C11 = C=O (O, O, O) bat C4 → C3 (O, C, H), donc 2 = C8, 3 = C6, 4 = H. Lecture sur la figure 1 (H en arrière), 1 → 2 → 3 horaire :

$$\boxed{C7\ \text{est } R}$$

> [!PIEGE]
> Ne pas oublier le carbonyle C11 au bout de la branche C8–C9–C10 : c'est lui qui départage C8 et C6. Le descripteur final dépend de l'orientation 3D de la figure 1 (image) ; la méthode et les priorités, elles, sont déduites de la nomenclature.

### Q3
> [!INDICATION]
> Sur le schéma 1, repérer ce qui change entre 1 et 2, entre 2 et 3, entre 4 et 5+6 : une fonction disparaît, une liaison C–C est rompue, etc.

#### Solution
- **A** : déconnexion de la **liaison ester C1–O** (ouverture de la macrolactone → seco-acide 2, CO2H en C1 et OH libre en C17) **et de l'ester en C5** (départ de la chaîne latérale, OH libre en C5).
- **B** : déconnexion de la **liaison C–C entre C13 et C14** et de la **liaison O–C15** du cycle nord (OH libre en C11 dans 3) (assemblage du fragment C1–C13 = 3 et de la chaîne C14–C20 par addition d'un organométallique sur un aldéhyde en C13).
- **D** : déconnexion de la **liaison C8–C9** (carbone du méthyle de la pyrone – carbone de l'aldéhyde) et de la **liaison C7–O** du spirocétal (oxygène porté par C11) ; la liaison C8–C9 est créée par addition de l'énolate de 5 sur 6 (rétro-aldol).

> [!METHODE]
> En rétrosynthèse, nommer la synthon de chaque déconnexion (ici : hydrolyse d'ester, couplage C–C par addition organométallique, rétro-aldol).

### Q4
> [!INDICATION]
> Signe des contributions : une interaction stérique (gauche, 1,3-diaxiale) coûte de l'énergie ; l'effet anomère (doublet libre de O antipériplanaire à une liaison C–O) en gagne.

> [!INDICATION]
> Pour Ib, identifier sur le schéma 2 combien d'oxygènes et combien de CH2 sont axiaux par rapport à l'autre cycle.

#### Solution
Effets stériques (IPG, IBG, 1,3-diaxiales) : **déstabilisants** (+). Effet anomère : **stabilisant** (−). Pour Ib : un O axial par rapport à l'autre cycle (2 IPG + 1 effet anomère, doublet antipériplanaire à la liaison C–O axiale de l'autre cycle) et un CH2 axial (2 IBG) — représentés en pointillés (liaisons C–O) et grisé (doublets) sur le schéma 2.

### Q5
> [!INDICATION]
> Sommer pour Ib : 1 effet anomère, les 2 IPG de l'O axial et les 2 IBG du CH2 axial.

> [!INDICATION]
> Comparer aux totaux du tableau 1 pour Ia (−5,0) et Ic (+15,2) ; le conformère majoritaire est le plus bas en énergie.

#### Solution
$$E_{\mathrm{Ib}} = -5{,}9 + 2\times 1{,}7 + 2\times 3{,}8 = +5{,}1\ \mathrm{kJ\cdot mol^{-1}}$$

$$\boxed{E_{\mathrm{Ia}} = -5{,}0\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{E_{\mathrm{Ib}} = +5{,}1\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{E_{\mathrm{Ic}} = +15{,}2\ \mathrm{kJ\cdot mol^{-1}}}$$

Donc $E_{\mathrm{Ia}} < E_{\mathrm{Ib}} < E_{\mathrm{Ic}}$ ; majoritaire : **Ia**.

> [!METHODE]
> Classement conformationnel = somme algébrique de contributions chiffrées ; l'effet anomère (−5,9) vaut presque deux IBG (2×3,8) : deux effets anomères (Ia) battent largement deux CH2 axiaux (Ic).

### Q6
> [!INDICATION]
> Pour II, refaire le même décompte pour IIa–IId en ajoutant les interactions 1,3-diaxiales des CH3 axiaux (valeurs 16,7 et 10,0 kJ/mol indiquées sur le schéma 3).

> [!INDICATION]
> Descripteurs différents (2R, 8S) : la molécule n'a pas d'axe C2. Le conformère à double effet anomère peut-il avoir ses deux CH3 équatoriaux ?

#### Solution
Avec (2R, 8S), la conformation à double effet anomère (type Ia) a un méthyle équatorial et un méthyle **axial**, en 1,3-diaxiale avec l'oxygène axial : −5,0 + 10,0 = +5,0 kJ/mol au minimum (+3,8 par IBG du méthyle axial). La conformation de type Ib à **deux méthyles équatoriaux** vaut +5,1 kJ/mol sans pénalité. Les deux autres dépassent 30 kJ/mol (5,1 + 16,7 + 10,0 ; 15,2 + 16,7).

$$\boxed{\text{Majoritaire : la conformation à deux CH}_3\text{ équatoriaux (un effet anomère), } \approx +5{,}1\ \mathrm{kJ\cdot mol^{-1}}}$$

La conformation à double effet anomère en est très proche (+5,0 sans IBG, +8,8 avec une IBG) et coexiste, d'où le pluriel de l'énoncé. La lettre (IIa–IId) se lit sur le schéma 3.

> [!PIEGE]
> Ne pas oublier les interactions 1,3-diaxiales du méthyle axial : c'est souvent elles qui décident entre deux conformères de spirocétal substitué. L'affectation des lettres IIa–IId dépend de la lecture du schéma 3 (image).

### Q7
> [!INDICATION]
> Bn et PMB sont des éthers d'alcool benzylique : protection de type Williamson (alcoolate + halogénure). Quels réactifs pour déprotoner R1OH et quel halogénure pour PMB ?

> [!INDICATION]
> Pour la silylation, utiliser l'indication du document 1 : Si peut porter 5 liaisons → écrire l'intermédiaire pentacoordonné.

#### Solution
Protection par **formation d'éther benzylique** (Williamson). Mécanisme PMB : NaH (1 éq.) dans THF/DMF déprotonne R1OH → R1O− Na+ ; SN2 sur PMB–Cl (chlorure de p-méthoxybenzyle) → R1OPMB + NaCl.

Silylation : ROH + ClSiR'3 en présence d'Et3N/imidazole ; l'oxygène de l'alcool attaque Si (écriture allégée en RO− : la base B, trop faible pour former l'alcoolate, capte le proton) :

$$\mathrm{RO^- + Cl{-}SiR'_3 \rightarrow [RO{-}SiR'_3{-}Cl]^- \rightarrow ROSiR'_3 + Cl^-}$$

L'intermédiaire pentacoordonné du silicium perd Cl− ; coproduit : sel d'ammonium Et3NH+Cl− ou d'imidazolium.

> [!METHODE]
> L moteur de la silylation est la très forte liaison Si–O formée ; la déprotection se fait par F− (TBAF, liaison Si–F encore plus forte) — retenir ce couple.

### Q8
> [!INDICATION]
> Quels protons de 5 sont les plus acides ? Penser conjugaison : quel H+ arraché donne un carbanion conjugué avec le C=O de la pyrone ?

> [!INDICATION]
> LiN(SiMe3)2 est une base forte non nucléophile : elle arrache un proton ; écrire les formes mésomères de l'énolate obtenu.

#### Solution
Les protons acides sont les **3 H du CH3 en C2** : l'énolate formé est un dienolate conjugué avec C2=C3 et C4=O (charge délocalisée sur C et O). Les H vinyliques ne sont pas acides.

$$\mathrm{CH_3{-}C_2{=}C_3{-}C_4{=}O \xrightarrow{\mathrm{N(SiMe_3)_2^-}} \ ^{-}CH_2{-}C_2{=}C_3{-}C_4{=}O \leftrightarrow CH_2{=}C_2{-}C_3{=}C_4{-}O^-}$$

Coproduit : HN(SiMe3)2.

> [!PIEGE]
> Ne pas confondre protons acides (CH3 en α vinylogue du C=O, pKa ≈ 11) et protons vinyliques (C(sp2)–H, non acides).

### Q9
> [!INDICATION]
> BuLi est nucléophile : sur quels sites électrophiles de la pyrone le butyle peut-il s'additionner (1,2 sur C=O, 1,4 sur la C=C conjuguée) ?

#### Solution
Outre la déprotonation, BuLi s'additionne : addition 1,2 de Bu− sur le **carbonyle C4=O** → après hydrolyse, carbinol (4-butyl-2-méthyl-4H-pyran-4-ol) ; addition conjuguée 1,4 possible (butyle en C6, puis 2-butyl-6-méthyl-2,3-dihydro-4H-pyran-4-one après hydrolyse).

> [!METHODE]
> Retenir la dualité de BuLi (basique + nucléophile) vs LiHMDS (basique seule, encombrée) : c'est pourquoi on choisit LiHMDS pour former proprement l'énolate de 5.

### Q10
> [!INDICATION]
> C'est une réaction aldol : l'énolate de Q8 attaque quel carbone de l'aldéhyde 6 ? Quel sort de l'alcoolate (hydrolyse acide) ?

> [!INDICATION]
> L'aldéhyde 6 est-il chiral ? Si oui, attaque des deux faces du carbonyle = énantiomères ou diastéréoisomères ?

> [!INDICATION]
> Pour la structure topologique : la liaison C–C créée relie le CH2 de l'énolate au carbone de l'aldéhyde, qui porte désormais OH et la chaîne R de 6.

#### Solution
L'énolate (CH2− en C2) attaque le carbone du carbonyle de 6 (addition 1,2) ; l'alcoolate est protoné à l'hydrolyse (H3O+) → alcool 7, liaison C–C créée entre le CH2 de l'énolate et le carbone aldéhyde. Structure topologique : 2-[CH2–CH(OH)–R]–4H-pyran-4-one avec R = chaîne de 6.

6 étant chiral, les deux attaques de face donnent des **diastéréoisomères** (mélange équimolaire) :

$$\boxed{\text{7 = mélange équimolaire de deux diastéréoisomères}}$$

### Q11
> [!INDICATION]
> D'après le document 1, TBSCl + imidazole transforme un alcool en éther silylé ; quel sel coproduit (imidazole protoné) ?

> [!INDICATION]
> Pourquoi 18 h ? Penser encombrement du TBS et de l'alcool secondaire, et lenteur de l'intermédiaire pentacoordonné du Si.

#### Solution
8 = éther **TBS** de l'alcool R de 7 (isomère de descripteur R conservé) :

$$\mathrm{ROH + TBSCl \xrightarrow{imidazole} ROTBS\ (8) + [ImH]^+Cl^-}$$

Sel coproduit : chlorure d'imidazolium. Les 18 h traduisent la lenteur de la silylation d'un alcool secondaire encombré par le gros TBSCl via l'intermédiaire pentacoordonné du Si (rendement 90 %).

### Q12
> [!INDICATION]
> DDQ est une quinone oxydante (2 e−, 2 H+ → hydroquinone) : écrire le bilan redox avec l'éther PMB (qui devient aldéhyde) ; quel intermédiaire (oxocarbénium, puis hémiacétal avec l'eau) ?

> [!INDICATION]
> L'hydrolyse de l'hémiacétal libère quel alcool (9) et quel aldéhyde (PMB–CHO) ? Stéréochimie : une liaison d'un centre stéréogène est-elle rompue ?

#### Solution
Bilan :

$$\mathrm{R{-}O{-}CH_2{-}Ar + DDQ + H_2O \rightarrow R{-}OH + Ar{-}CHO + DDQH_2}$$

(Ar = C6H4–OMe ; DDQH2 = 2,3-dichloro-5,6-dicyanohydroquinone). Mécanisme : oxydation du CH2 benzylique en oxocarbénium Ar–CH(+)–O–R, attaque de H2O → hémiacétal Ar–CH(OH)–O–R, hydrolyse → R–OH + Ar–CHO. 9 = alcool libre (autres groupes OBn, OTBS intacts), configurations des centres stéréogènes conservées (aucune de leurs liaisons n'est rompue).

### Q13
> [!INDICATION]
> Qui cède des électrons, qui en capte ? DDQ → hydroquinone : oxydant ou réducteur ?

> [!INDICATION]
> Pourquoi éviter H2/Pd ici : quelles autres fonctions de la molécule seraient touchées ?

#### Solution
**DDQ = oxydant** (2 e− + 2 H+ → DDQH2) ; **l'éther PMB = réducteur** (carbone benzylique riche en électrons). La DDQ est chimiosélective : conditions douces (pH 7, diphasique), elle n'attaque que le PMB et laisse les C=C, les éthers Bn et le TBS intacts — alors que l'hydrogénation catalytique risquerait de réduire les doubles liaisons.

### Q14
> [!INDICATION]
> Comparer la valence du carbone spirannique dans 9 et dans 10 : combien de liaisons C–O ?

> [!INDICATION]
> Rappel de cours : comment obtient-on un acétal à partir d'un carbonyle (réactifs, catalyseur, élimination d'eau) ?

#### Solution
Dans 10, le carbone spirannique est lié à **deux oxygènes** (un par cycle) : la fonction créée est un **acétal (cétal)**. Cas général : cétone/aldéhyde + 2 ROH (ou diol), catalyse acide (APTS, TsOH, BF3·OEt2), élimination d'eau (Dean-Stark).

### Q15
> [!INDICATION]
> Lister les sites basiques du cycle pyrone de 9 (O du cycle, O du C=O, C3, C5) ; lequel donne l'ion le plus stabilisé (penser aromaticité du pyrilium, 6 électrons π) ?

> [!INDICATION]
> Mécanisme : après protonation, quel carbone du cycle est électrophile, et quel nucléophile intramoléculaire (l'OH libre de 9, issu de la déprotection PMB de Q12) l'attaque pour former le spirocycle ?

> [!INDICATION]
> Ne pas oublier la tautomérie finale énol → cétone qui conduit à la spiroénone (aucune perte d'eau : 10 est un isomère de 9).

#### Solution
Sites : O1 (cycle), O4 (C=O), C3, C5. Le plus probable : **O4 (carbonyle)**, qui donne l'ion 4-hydroxypyrilium aromatique (6 π). Mécanisme : protonation sur O4 → pyrilium ; l'OH libre de 9 attaque C2 (électrophile, voisin de O1+) → liaison C–O et second cycle partageant C2 ; déprotonation puis tautomérie énol → cétone (pas de perte d'eau) → spiroénone 10 (acétal en C2, cf. Q14).

### Q16
> [!INDICATION]
> Taux de conversion 50 % + 4 jours en milieu acide = équilibre atteint : contrôle cinétique ou thermodynamique ? Le produit majoritaire est-il le plus stable ?

> [!INDICATION]
> 10' = quel épimère ? Pourquoi minoritaire : utiliser les résultats conformationnels (Q4–Q6) : effet anomère et pénalités 1,3-diaxiales (16,7 / 10,0 kJ/mol).

#### Solution
Conversion de 50 % après 4 jours : équilibre (acétalisation réversible en milieu acide) → **contrôle thermodynamique** ; 10 est le produit le plus stable. 10' est l'épimère au carbone spirannique ; il est minoritaire car sa conformation perd un effet anomère et/ou subit des interactions 1,3-diaxiales (cf. schéma 3 : 16,7 et 10,0 kJ/mol), contrairement à 10 qui adopte la conformation à double effet anomère.

> [!METHODE]
> Un taux de conversion strictement inférieur à 100 % après un temps long en conditions réversibles est le signature d'un contrôle thermodynamique.

### Q17
> [!INDICATION]
> Puisque la réaction est un équilibre, comment déplacer la conversion : séparer 10, puis recycler le reste en milieu acide ?

#### Solution
**Ré-équilibrer** : remettre le mélange (9 résiduel + 10') dans CF3COOH/benzène pendant plusieurs jours → 10' se reconvertit en 10, après séparation de 10 (chromatographie) ; pas d'eau à éliminer, la réaction est une isomérisation.

### Q18
> [!INDICATION]
> CuI transforme le magnésien en cuprate : quel type d'addition sur l'énone (1,2 ou 1,4) ? Sur quelle face (encombrement du OTBS) ?

> [!INDICATION]
> Après l'addition 1,4, que devient l'énolate à l'hydrolyse ?

#### Solution
Le cuprate vinylique attaque la spiroénone 10 en **addition 1,4** : le vinyle se fixe sur le carbone β de l'énone, par la face la moins encombrée (opposée au OTBS) ; l'énolate est protoné à l'hydrolyse (cétone restituée). 11 = produit de 1,4-addition. Cram (figure 2) : attaque anti du OTBS, vinyle en position équatoriale au nouveau centre.

### Q19
> [!INDICATION]
> Lire la figure 3 : où est le plus gros coefficient de la LUMO (π* de l'énone) ? Où est la charge partielle la plus positive ?

> [!INDICATION]
> Cuprate = nucléophile mou (contrôle orbitalaire) ; magnésien seul = nucléophile dur (contrôle de charges, attaque du C=O).

#### Solution
LUMO = π* de l'énone, plus gros coefficient sur le **carbone β**, alors que la charge la plus positive est sur le carbone du carbonyle (+0,645 contre +0,291 pour le Cβ) : attaque sur le Cβ, **addition 1,4 sous contrôle orbitalaire** (le cuprate, mou, suit la LUMO). Sans CuI, le magnésien (dur, contrôle de charges) attaquerait le carbone du carbonyle → addition 1,2 (alcool).

> [!PIEGE]
> Ne pas confondre contrôle de charges (attaque du site le plus δ+) et contrôle orbitalaire (attaque du site au plus gros coefficient de la LUMO) ; ici ils désignent deux sites différents (C=O pour les charges, Cβ pour la LUMO).

### Q20
> [!INDICATION]
> Par analogie avec LiAlH4, H− attaque la cétone ; le L-Sélectride est très encombré : attaque axiale ou équatoriale ? (conformation chaise, schéma 3)

> [!INDICATION]
> L'alcool obtenu (OH axial) est-il l'alcool le plus stable, ou le produit cinétique ?

#### Solution
L'hydrure encombré attaque par la face la moins encombrée (attaque équatoriale) → **12 = alcool à OH axial, obtenu seul** (sélectivité cinétique). Ce n'est pas l'alcool le plus stable (l'épimère à OH équatorial serait plus stable) : 12 est le produit cinétique.

### Q21
> [!INDICATION]
> 13 : KH déprotonne l'OH de 12, puis quel halogénure en SN2 (BnBr) ? 14 : TBAF apporte F− qui attaque quel atome (Si) ?

#### Solution
13 : alcoolate (KH, THF) + BnBr → éther benzylique (SN2, configuration conservée, 98 %). 14 : TBAF dans THF, F− attaque Si (liaison Si–F très forte) → déprotection sélective du TBS → alcool libre 14 (les Bn sont stables). Cram : mêmes configurations ; OH → OBn (13) puis OTBS → OH (14).

> [!METHODE]
> Orthogonalité des protections : Bn/PMB (stables aux acides/bases, retirés par DDQ ou hydrogénolyse) et TBS (retiré sélectivement par F−) permettent des déprotections ciblées.

### Q22
> [!INDICATION]
> Comparer 14 (OH libre en C9) et 4 (schéma 1 : OSi(i-Pr)3 en C9) : quelle protection du document 1, avec quels réactifs et quel solvant ?

#### Solution
**Silylation** de l'OH libre de 14 (le spirocétal existe depuis 10) : (i-Pr)3SiCl, imidazole (ou Et3N), CH2Cl2 ou DMF anhydre, température ambiante (document 1). 4 = noyau **1,7-dioxaspiro[5.5]undécane** substitué (2 OBn, 1 OTIPS, 1 Me, 1 vinyle).

### Q23
> [!INDICATION]
> Rôles : AlCl3 chélate deux oxygènes (lesquels : OBn en C13 et O en C11 ?) et active quelle liaison (C–O anomère → oxocarbénium) ? Et3SiH apporte quoi (H−) ?

> [!INDICATION]
> Pourquoi l'hydrure attaque-t-il en axial (conformation imposée par la chélation) ? Pourquoi le produit est-il cis-2,6-disubstitué ?

> [!INDICATION]
> Nommer la nature de la réaction (ouverture réductrice d'acétal) et le produit minoritaire (attaque équatoriale → trans).

#### Solution
AlCl3 (acide de Lewis) se chélate sur l'OBn en C13 et l'O en C11 → rupture sélective de la liaison C(anomère)–O → **cation oxocarbénium** (AlCl4−). Et3SiH fournit H−, qui attaque en **axial** (conformation chélatée) → THP **cis-2,6-disubstitué** 3, isomère unique (73 %). Réaction : **ouverture réductrice d'acétal**. Minoritaire : l'épimère d'attaque équatoriale (trans-2,6).

> [!METHODE]
> Réduction ionique d'acétal = acide de Lewis (formation de l'oxocarbénium) + hydrosilane (donneur d'H−) ; la stéréochimie vient de la face d'attaque de H− (axiale si conformation contrainte/chélatée).

### Q24
> [!INDICATION]
> Dans 3, C1 et C2 forment le groupe vinyle : comment passer d'un alcène terminal à un alcool primaire, puis à un acide carboxylique ?

#### Solution
1. hydroboration du vinyle (C1=C2) par BH3/THF puis H2O2, NaOH → alcool primaire en C1 (anti-Markovnikov), l'OH libre en C11 étant protégé au préalable ; 2. oxydation par CrO3/H2SO4 (Jones) → **CO2H en C1**.

### Q25
> [!INDICATION]
> 17 contient un cycle à six chaînons formé de quatre atomes de 16' (O=C–C=C) et des deux carbones du butoxyéthène : à quelle cycloaddition du cours cela s'apparente-t-il ?

#### Solution
La cyclisation 16' + butoxyéthène → 17 s'apparente à une **réaction de Diels–Alder** (hétéro-Diels–Alder [4+2]) : hétérodiène O=C–C=C de 16' (C=O de l'acide, C=C du cétène), diénophile = éther d'énol. Étapes : 16 → (85 °C) → 16' + propanone ; le CH2 de l'éther d'énol se lie au carbone central du cétène (futur C=O du cycle), l'oxygène de l'acide au carbone porteur de OBu ; tautomérie vers l'énol chélaté → 17.

> [!PIEGE]
> Le cycle formé a six chaînons : ce n'est pas la [2+2] cétène + alcène (cyclobutanone). 16' ne perd pas CO2 à ce stade : le groupe CO2H est conservé dans 17.

### Q26
> [!INDICATION]
> Milieu acide (APTS) + eau : hydrolyse de l'acétal (départ de n-BuOH), ouverture en β-céto-acide, décarboxylation, puis cyclisation-déshydratation vers la pyrone. Quel gaz se dégage ?

#### Solution
Mécanisme en plusieurs étapes : protonation de l'OBu, départ de n-BuOH (oxocarbénium), addition d'eau → hémiacétal qui s'ouvre en aldéhyde + β-céto-acide ; décarboxylation (CO2) → 1,3,5-tricarbonylé CH3CO–CH2–CO–CH2–CHO ; cyclisation de l'énol sur l'aldéhyde puis déshydratation → pyrone 5. Sous-produits : **n-BuOH** et **CO2** (décarboxylation, gaz).

### Q27
> [!INDICATION]
> Associer chaque signal RMN à un proton de la 2-méthyl-4H-pyran-4-one (CH3 en C2 avec couplage allylique 4J ; H3 ; H5/H6 couplés en 3J = 6 Hz, H6 voisin de O plus déblindé). IR : 3007, 1667, 1615 cm−1 → quelles vibrations ?

#### Solution
RMN : 2,27 (3 H, d, J = 1,75 Hz) = CH3–C2 (4J allylique avec H3) ; 6,15 (1 H, d, J = 1,75) = H3 ; 6,27 et 7,68 (d, J = 6 Hz) = H5 et H6 (3J vicinale), H6 (voisin de O) à 7,68. IR : 3007 = ν(=C–H) ; 1667 (F) = ν(C=O) de pyrone (conjugué, abaissé) ; 1615 = ν(C=C). La structure de 5 est confirmée.

> [!METHODE]
> Lecture de spectre : déplacement chimique (entourage), multiplicité (couplages J), intensité (nombre de H) ; IR : apparier chaque bande à une vibration de valence du tableau d'ondes.

#### Compléments de cours — Partie I

**Stéréochimie.** Centre stéréogène = atome à 4 substituants différents ; descripteurs CIP (priorités par Z, puis rang suivant). Double liaison C=C E/Z = élément stéréogène. En rétrosynthèse, on déconnecte les liaisons formées par des réactions connues (hydrolyse d'ester, couplage C–C, aldol…).

**Analyse conformationnelle des spirocétals.** Chaise majoritaire ; substituant axial = pénalités (IPG 1,7, IBG 3,8, 1,3-diaxiale CH3 jusqu'à ~16,7 kJ/mol ici) ; effet anomère (doublet de O antipériplanaire à C–O, −5,9 kJ/mol) favorise l'O axial dans les acétals. Le conformère gagnant maximise les effets anomères (Q5 : Ia), sauf si un méthyle axial le pénalise (Q6).

**Protection des alcools.** Éthers benzyliques (Williamson : alcoolate + BnBr/PMBCl ; déprotection DDQ ou H2/Pd), éthers silylés (TBSCl/imidazole via Si pentacoordonné ; déprotection sélective par F−/TBAF grâce à la liaison Si–F). Orthogonalité = déprotections ciblées.

**Énolates et aldol.** Base forte non nucléophile (LiHMDS) pour déprotoner sans s'additionner (Q8–Q9). Aldol : énolate + aldéhyde → β-hydroxycarbonylé ; si l'aldéhyde est chiral, les deux produits sont des diastéréoisomères (Q10).

**Acétals.** Formation acido-catalysée (2 ROH + carbonyle, élimination d'eau) ; hydrolyse acide réversible → contrôle thermodynamique possible (Q16). Ouverture réductrice par acide de Lewis + hydrosilane (Q23), stéréochimie = face d'attaque de H−.

**Cuprates.** RCu (R = vinyl) = nucléophiles mous → addition 1,4 sur les énones (contrôle orbitalaire, LUMO π* au Cβ) ; RMgX seuls → addition 1,2 (Q18–Q19).

**Spectroscopie.** RMN 1H : δ, multiplicité (J), intégration ; couplages allyliques (4J ≈ 1–2 Hz, ici 1,75 Hz entre CH3 et H3) et vicinaux (3J ≈ 6–8 Hz, ici 6 Hz entre H5 et H6). IR : ν(C–H) =C–H ≈ 3000 cm−1 (3007), ν(C=O) conjugué ≈ 1665–1685 (1667, abaissement de 20 à 30 cm−1 par conjugaison), ν(C=C) ≈ 1615.

**Hydrures et sélectivité.** LiAlH4 (petit) attaque plutôt en axial une cyclohexanone (→ OH équatorial) ; les hydrures encombrés (L-Sélectride) attaquent en équatorial (→ OH axial) : produit cinétique stérique, pas forcément le conformère le plus stable (Q20). La stéréosélectivité peut aussi venir d'un contrôle par chélation (Q23) ou d'un substrat contraint (spirocétal, schéma 3).

## Partie II — L'iodure d'argent AgI

Cette partie enchaîne : structure électronique (Q28), diagrammes E–pH (Q29–Q31), précipitation et dosage des I− (Q32–Q38), structures cristallines γ et α (Q39–Q41), thermodynamique de la transition γ→α et stabilisation de α (Q42–Q49), puis la pile Ag/Ag3SI/I2 (Q50–Q56). **Rappels de cours** : loi de Nernst à 298 K, E = E° + (0,06/n) log Q ; produit de solubilité Ks et pKs ; précipitation compétitive (le moins soluble précipite d'abord) ; diagramme E–pH (frontières E = f(pH), pente −0,06×(aH+/ne−)) ; relation de Clapeyron dP/dT = ΔS/ΔV = ΔH/(TΔV) ; énergie de surface d'une sphère E = 4πσr².

### Q28
> [!INDICATION]
> Écrire la configuration de Ag (Z = 47) puis retirer l'électron le plus externe.

#### Solution
Ag : [Kr] 4d10 5s1 ; Ag+ = [Kr] 4d10 :

$$\boxed{\mathrm{Ag^+}\ :\ [\mathrm{Kr}]\,4d^{10}\ \text{(couches pleines, pas de couche partiellement remplie)}}$$

### Q29
> [!INDICATION]
> Combiner les couples donnés (pondérer par le nombre d'électrons échangés) pour obtenir E°(Ag2O3/Ag+) ; écrire les deux droites E(pH) passant par A (Ag+/Ag2O3 à [Ag+] = 10−2 mol/L, et Ag2O3/AgO).

> [!INDICATION]
> Résoudre l'intersection des deux droites ; vérifier la cohérence avec la troisième droite (AgO/Ag+), qui doit passer par le même point.

> [!INDICATION]
> Attention aux pentes : −0,06×(coefficient de H+/nombre d'électrons) = −0,09 pour Ag+/Ag2O3 (6 H+, 4 e−) et −0,06 pour Ag2O3/AgO (2 H+, 2 e−).

#### Solution
E°(Ag2O3/Ag+) = (2×1,57 + 2×1,77)/4 = 1,67 V. Droites : Ag+/Ag2O3 : E = 1,73 − 0,09 pH ; Ag2O3/AgO : E = 1,57 − 0,06 pH. Intersection :

$$\boxed{\mathrm{pH}_A \approx 5{,}3}$$

$$\boxed{E_A \approx 1{,}25\ \mathrm{V}}$$

(vérifié : AgO/Ag+ donne E = 1,89 − 0,12 pH, qui passe par le même point).

> [!METHODE]
> Point triple d'un diagramme E–pH = intersection de deux frontières ; les trois droites y sont concourantes (cohérence à vérifier). Pente d'une frontière = −0,06 × (coeff. H+/ne−).

### Q30
> [!INDICATION]
> Classer les espèces de l'iode par pouvoir oxydant (E°(I2/I−) = 0,62 V ; I3− formé avec I− ; HIO3/IO3− couples les plus oxydants ; dismutation de I2 en milieu basique).

#### Solution
Par E croissant : 1 = **HIO3**, 2 = **IO3−**, 3 = **I2**, 4 = **I3−** (I2 + I− ⇌ I3−, K ≈ 700), 5 = **I−**. Justifications : E°(I2/I−) = 0,62 V ; en milieu basique 3 I2 + 6 OH− → IO3− + 5 I− + 3 H2O ; HIO3 est la forme acide la plus oxydante. (Numérotation lue sur la figure 4, image — limite signalée.)

### Q31
> [!INDICATION]
> Compter les électrons de valence ; pour I3−, placer la charge −1 sur l'iode central (10 électrons, hypervalent), géométrie linéaire.

#### Solution
IO3− : I central, 1 I=O, 2 I–O−, 1 doublet sur I (pyramide trigonale). I3− : [I–I–I]− linéaire, 3 doublets sur chaque I terminal, charge −1 sur l'I central.

### Q32
> [!INDICATION]
> AgI est très insoluble (pKs 16,1) : la précipitation de I− déplace quelle dismutation de I2 (espèces du diagramme : IO3−, I−) ? Ag+ est en excès : penser aussi à pKs(AgIO3) = 7,5. Écrire le bilan.

> [!INDICATION]
> Constante : lire la frontière IO3−/I2 à pH 3 (≈ 0,97 V), la comparer à E°(I2/I−) = 0,62 V (5 e− échangés), puis ajouter les pKs.

#### Solution
Observation : décoloration, précipités de AgI (jaune) et AgIO3 (blanc). Dismutation 3 I2 + 3 H2O ⇌ IO3− + 5 I− + 6 H+ déplacée par Ag+ + I− → AgI(s) et Ag+ + IO3− → AgIO3(s) ; bilan : 3 I2 + 6 Ag+ + 3 H2O → 5 AgI(s) + AgIO3(s) + 6 H+. À pH 3 : frontière IO3−/I2 ≈ 0,97 V, E°(I2/I−) = 0,62 V, 5 e− : log K1 = 5×(0,62 − 0,97)/0,06 ≈ −29 ; log K = −29 + 5×16,1 + 7,5 :

$$\boxed{K \approx 10^{59}\ \text{à pH 3}}$$

### Q33
> [!INDICATION]
> En présence de AgI(s), [Ag+] = Ks/[I−] est minuscule : calculer E(Ag+/Ag) effectif et comparer à E(I2/I−) = 0,62 V. Seuil de précipitation [Ag+] = Ks/[I−] : atteint dès la première goutte ?

#### Solution
E(Ag+/Ag) effectif ≈ 0,80 + 0,06 log(10−16,1/10−2) ≈ −0,05 V < 0,62 V : pas d'oxydation de I−. Seuil 10−14,1 mol/L atteint dès la première goutte (0,05 mL). Fin de précipitation :

$$\boxed{x_1 = a = 10^{-2}\ \mathrm{mol\cdot L^{-1}}}$$

### Q34
> [!INDICATION]
> Avant x1 : tout Ag+ ajouté précipite, [I−] = a−x, [Ag+] = Ks/[I−]. Après x1 : bilan argent x = c + [I−].

#### Solution
Pour $x < x_1$ :

$$c = \frac{K_s}{a - x}$$

Pour $x > x_1$ :

$$c = x - a$$

### Q35
> [!INDICATION]
> Quelle électrode indicatrice répond à [Ag+] (couple Ag+/Ag) ? Associer à une électrode de référence (ECS) et un millivoltmètre.

#### Solution
Électrode d'**argent métallique** (fil d'Ag) + ECS + millivoltmètre haute impédance ; E = 0,80 + 0,06 log[Ag+].

### Q36
> [!INDICATION]
> Tracer E = 0,80 + 0,06 log c avec c de Q34 : allure avant/après x1, saut à l'équivalence. Que repère le saut ?

#### Solution
Courbe en S croissante : lente avant x1 (log de Ks/(a−x)), **saut brutal à x = x1**, lente après (log de x−a). Le saut repère x1 = a → dosage des I−.

### Q37
> [!INDICATION]
> Calculer [Ag+] puis E pour x = 0, 0,99x1, x1, 1,01x1 (a = 10−2) : [Ag+] = Ks/(a−x), √Ks, x−a.

#### Solution
$$E(x=0) = -0{,}05\ \mathrm{V}$$

$$E(0{,}99x_1) = 0{,}07\ \mathrm{V}$$

$$E(x_1) = 0{,}32\ \mathrm{V}$$

$$E(1{,}01x_1) = 0{,}56\ \mathrm{V}$$

$$\boxed{\text{saut} \approx 0{,}49\ \mathrm{V}\ \text{entre } \pm 1\,\%\ :\ \text{dosage très sensible}}$$

> [!METHODE]
> Dosage par précipitation = suivi potentiométrique de [Ag+] ; la sensibilité vient du saut de log[Ag+] à l'équivalence (Ks très petit).

### Q38
> [!INDICATION]
> Comparer pKs(AgI) = 16,1 et pKs(AgBr) = 12,3 : lequel précipite d'abord, et que vaut [I−] quand AgBr commence à précipiter ?

#### Solution
AgI précipite d'abord. Quand [Ag+] atteint Ks(AgBr)/[Br−] = 10−10,3 mol/L, [I−] = Ks(AgI)/[Ag+] = 10−5,8 mol/L (99,98 % précipité) → **deux sauts distincts** : dosage séparé I−/Br− possible (ΔpKs ≈ 3,8 suffisant).

### Q39
> [!INDICATION]
> Zinc-blende = 4 AgI/maille CFC : calculer a par a³ = 4M/(ρNA), puis d(Ag–I) = a√3/4 (site tétraédrique).

> [!INDICATION]
> Comparer d aux sommes des rayons ioniques (100+216) et covalents (145+139) : caractère de la liaison ?

#### Solution
$$a = 650\ \mathrm{pm}$$

$$d_{\mathrm{Ag-I}} = \frac{a\sqrt{3}}{4} = 282\ \mathrm{pm}$$

282 pm ≈ r(Ag)+r(I) = 284 pm (covalent) << 316 pm (ionique) :

$$\boxed{\text{liaison Ag–I à fort caractère covalent dans } \gamma\text{-AgI}}$$

### Q40
> [!INDICATION]
> Phase α : I− en cubique centré (a = 504 pm) ; dans un modèle de sphères dures, quels ions sont tangents, et suivant quelle direction ? Comparer a√3/2 à 2 r(I−).

#### Solution
I− plus proches voisins à a√3/2 = 436 pm ≈ 2 r(I−) = 432 pm : les anions sont tangents suivant la diagonale du cube, à 1 % près.

$$\boxed{\text{modèle ionique valide pour } \alpha\text{-AgI}}$$

### Q41
> [!INDICATION]
> Dessiner la maille cubique centrée des I− et marquer un site tétraédrique (1/2,1/4,0) ; d(Ag–I) = a√5/4. Combien de sites pour 2 Ag+ ? Barrière entre sites ?

#### Solution
12 sites tétraédriques par maille pour 2 Ag+ ; d moyenne Ag–I = a√5/4 = 282 pm < r(Ag+) + r(I−) = 316 pm (site trop petit pour Ag+, qui n'y est pas retenu). Sites nombreux, équivalents, proches, Ag+ polarisable → barrière faible, sous-réseau Ag+ quasi liquide :

$$\boxed{\text{oui, cela explique la forte mobilité des Ag}^+\ (\sigma \approx 1\ \Omega^{-1}\mathrm{cm}^{-1})}$$

> [!METHODE]
> Conducteur superionique = sous-réseau d'ions mobiles désordonnés sur de nombreux sites équivalents de basse énergie (ici les sites tétraédriques du réseau BCC des I−).

### Q42
> [!INDICATION]
> Vm,γ = M/ρ. Pour α : 2 I− par maille BCC (a = 504 pm) donc 2 AgI/maille → Vm,α = NA a³/2.

#### Solution
$$V_{m,\gamma} = \frac{0{,}235}{5710} = 4{,}12\times 10^{-5}\ \mathrm{m^3\cdot mol^{-1}}$$

$$V_{m,\alpha} = \frac{6{,}0\times 10^{23}\times(504\times 10^{-12})^3}{2} = 3{,}84\times 10^{-5}\ \mathrm{m^3\cdot mol^{-1}}$$

(α plus dense : ΔV = −2,8×10−6 m³/mol.)

### Q43
> [!INDICATION]
> À l'équilibre, μγ = μα ; écrire dμ = Vm dP − Sm dT pour chaque phase le long de la courbe d'équilibre.

#### Solution
$$\boxed{V_{m,\gamma}\,dP - S_{m,\gamma}\,dT = V_{m,\alpha}\,dP - S_{m,\alpha}\,dT}$$

### Q44
> [!INDICATION]
> À l'équilibre ΔG = ΔH − TΔS = 0 → ΔS = ΔH/T ; relier ΔS aux entropies molaires de Q43.

#### Solution
$$\boxed{S_{m,\alpha} - S_{m,\gamma} = \frac{\Delta H_{\gamma\to\alpha}}{T}}$$

### Q45
> [!INDICATION]
> Clapeyron : dP/dT = ΔH/(TΔV) avec ΔH = 6,7 kJ/mol à T = 420 K et ΔV = Vm,α − Vm,γ de Q42. Intégrer de (420 K, 1 atm) à 298 K.

> [!INDICATION]
> Signe : ΔV < 0 (α plus dense) et ΔH > 0 → dP/dT < 0 → pour amener la transition à 298 K, il faut augmenter la pression. Approximations : ΔH et ΔV constants.

#### Solution
ΔH et ΔV constants : P − P° = (ΔH/ΔV) ln(T/T0) avec 420/298 ≈ √2, donc ln(T/T0) ≈ −0,35 (courbe fournie) ; P − P° = 6700/(−2,8×10−6) × (−0,35) :

$$\boxed{P \approx 8\times 10^{8}\ \mathrm{Pa} \approx 8\ \mathrm{kbar}}$$

(approximations : ΔH, ΔV constants).

> [!METHODE]
> Signe à surveiller : ΔV < 0 et ΔH > 0 → dP/dT < 0 → il faut augmenter P pour stabiliser la phase de haute température (α) à plus basse température.

### Q46
> [!INDICATION]
> La recristallisation α→γ est un processus de nucléation-croissance : que bloque le refroidissement rapide dans une matrice vitreuse (viscosité, diffusion) ?

#### Solution
Dans la matrice vitreuse, la matrice rigide s'oppose à l'augmentation de volume qu'exige α → γ (+7 %, Q42) : la nucléation et la croissance de γ sont **cinétiquement bloquées**, la phase α métastable est piégée.

### Q47
> [!INDICATION]
> Aire d'une sphère : 4πr² ; coût = σA.

#### Solution
$$\boxed{E_{surf} = 4\pi\sigma r^2}$$

### Q48
> [!INDICATION]
> n mol forment N sphères de rayon r : n Vm = N(4/3)πr³ ; énergie totale N·4πr²σ, ramenée à la mole.

#### Solution
$$\boxed{\Delta_f G^\circ(\varphi, r) = \Delta_f G^\circ(\varphi, \infty) + \frac{3\sigma V_m}{r}}$$

> [!PIEGE]
> Le terme de surface varie en 1/r (surface/volume) : il ne devient significatif que pour les petits cristaux — c'est l'origine de la stabilisation nanométrique.

### Q49
> [!INDICATION]
> Écrire ΔG(r) = [ΔfG°α(∞) − ΔfG°γ(∞)] + 3σαVm,α/rα − 3σγVm,γ/rγ, puis introduire Vm,γ = Vm,α(1+ε) (énoncé) et la conservation de la matière de chaque nanocristal, rγ = rα(1+ε)^(1/3), et isoler la condition sur σ.

#### Solution
$$\Delta G(r) = [\Delta_f G^\circ_\alpha(\infty) - \Delta_f G^\circ_\gamma(\infty)] + \frac{3\sigma_\alpha V_{m,\alpha}}{r_\alpha} - \frac{3\sigma_\gamma V_{m,\gamma}}{r_\gamma}$$

Condition de déplacement vers les basses températures : terme de surface négatif, σα Vm,α/rα < σγ Vm,γ/rγ, avec Vm,γ = Vm,α(1+ε) et rγ = rα(1+ε)^(1/3) :

$$\boxed{\sigma_\alpha < \sigma_\gamma\,(1+\varepsilon)^{2/3}}$$

(ici $\varepsilon \approx 0{,}07$ d'après Q42)

### Q50
> [!INDICATION]
> Anode = Ag(s) (oxydation en Ag+), cathode = I2(g) (réduction en I−) ; l'électrolyte Ag3SI conduit quels porteurs ? Sens de migration des e− (circuit extérieur) et des Ag+ (électrolyte).

#### Solution
Schéma : Ag(s) | Ag3SI | I2(g)/C. Anode (−) : Ag → Ag+ + e− ; cathode (+) : ½I2 + e− → I−. e− dans le circuit extérieur (anode → cathode), Ag+ migrant dans l'électrolyte (anode → cathode). Bilan : Ag + ½I2 → AgI.

### Q51
> [!INDICATION]
> E = −ΔG°/(nF) avec ΔrG du bilan ; attention, I2(g) est en équilibre avec I2(s) (rappel de l'énoncé) : quel potentiel chimique lui attribuer ? n = 1.

#### Solution
I2(g) est en équilibre avec I2(s) : son potentiel chimique est celui du solide (ΔfG° = 0), d'où ΔrG = −66,2 kJ/mol (et non −75,7 kJ/mol, valeur pour I2(g) sous 1 bar) :

$$\boxed{E_{\mathrm{vide}} = \frac{66\,200}{96\,500} \approx 0{,}69\ \mathrm{V}}$$

### Q52
> [!INDICATION]
> Pour distinguer conduction ionique et électronique : quelles électrodes bloquent les ions (métalliques/carbone) ? Que mesure-t-on sous tension continue (courant permanent = électronique, transitoire seul = ionique) ?

#### Solution
Pastille de Ag3SI entre deux électrodes bloquantes (C ou Au) sous tension continue : si le courant permanent est nul (seul un transitoire de polarisation), la conduction est purement ionique (Ag+) et la conductivité électronique est négligeable.

### Q53
> [!INDICATION]
> Figure 8 : potentiel de chaque électrode (référence Ag) en fonction de la densité de courant = courbes de polarisation (surtensions). Laquelle des deux électrodes s'écarte le plus de sa valeur à courant nul, et pourquoi (contact solide/solide) ?

#### Solution
Phénomène mesuré : **polarisation (surtension) des électrodes** en fonction de la densité de courant. Cathode : potentiel ≈ 0,68 V presque constant (système rapide, grande surface graphite–iode). Anode : potentiel nul à faible courant puis forte montée (≈ 0,3 V vers 700 μA/cm²) : transfert limité à l'interface solide/solide Ag–électrolyte (mauvais contact, aggravé par la consommation d'argent), que l'amalgame Ag–Hg améliore.

### Q54
> [!INDICATION]
> À la cathode, la réaction produit AgI : couche d'épaisseur e ∝ charge passée ∝ t (à courant fixé) ; résistance R = e/(σS) → chute ohmique R·i linéaire en t.

#### Solution
Couche de AgI à la cathode (Ag+ + ½I2 + e− → AgI), mauvais conducteur ionique : e ∝ t donc R = e/(σS) croît linéairement, la chute ohmique R·i aussi → chute de tension prévue linéaire avec le temps.

### Q55
> [!INDICATION]
> Le diagramme Ag3SI–AgI indique une solution solide jusqu'à 8 % de AgI : où va le AgI formé, et quelle structure (et conductivité) est conservée ?

#### Solution
Le AgI formé se **dissout dans Ag3SI** (solution solide jusqu'à 8 %, structure de type α conservée, bonne conductivité ionique) → pas de couche résistive → chute de tension expérimentale beaucoup plus faible que prévu.

### Q56
> [!INDICATION]
> Pour chaque stratégie (pression ~8 kbar ; matrice vitreuse ; nanoparticules ; solutions solides), peser efficacité/praticité/conductivité/stabilité.

#### Solution
- **Pression** : efficace mais ≈ 8 kbar → appareillage lourd, effet réversible à la décompression.
- **Matrice vitreuse** : simple, piégeage cinétique, mais faible fraction d'α, conductivité réduite, métastable à la chauffe.
- **Nanoparticules** : stabilisent α si r assez petit (condition Q49), mais très petites tailles, conductivité diminuée, risque de coalescence.
- **Solutions solides (Ag3SI)** : structure α stable à l'ambiante, bonne conductivité ionique conservée, mise en œuvre facile → meilleur compromis pour les piles ; conductivité < α pur, conduction électronique à surveiller.

#### Compléments de cours — Partie II

**Diagrammes E–pH.** Frontière entre deux espèces : E = E° − (0,06/n) log Q, pente −0,06×(aH+/ne−) ; point triple = concours de trois frontières. Dismutation/disproportionation selon les pentes.

**Précipitation et dosage.** Ks = [Ag+][I−] à saturation ; en présence du solide, [Ag+] = Ks/[I−]. Électrode d'Ag : E = E°(Ag+/Ag) + 0,06 log[Ag+]. Saut de potentiel à l'équivalence d'autant plus marqué que Ks est petit ; dosage différencié si ΔpKs suffisant (ici 3,8).

**Structures cristallines.** Zinc-blende : CFC d'anions, cations dans la moitié des sites tétraédriques, d = a√3/4, 4 motifs/maille. Cubique centré : 2 nœuds/maille, sites tétraédriques en (1/2,1/4,0), d = a√5/4. Comparer d mesurée aux sommes de rayons ioniques/covalents pour juger du caractère de la liaison. Conducteur superionique : cations désordonnés sur de nombreux sites équivalents.

**Thermodynamique des phases.** Clapeyron : dP/dT = ΔS/ΔV = ΔH/(TΔV). Énergie de surface d'une sphère : 4πσr², soit 3σVm/r par mole → terme en 1/r qui stabilise les petites particules (nanocristaux).

**Piles à électrolyte solide.** Bilan Ag + ½I2 → AgI, E = −ΔG°/(nF) (ici 0,69 V). Conduction ionique (Ag+) vérifiée par électrodes bloquantes (courant permanent nul). Couche de produit peu conductrice (AgI) à la cathode = résistance croissante linéaire en t à courant fixé ; les solutions solides (Ag3SI–AgI, 8 %) évitent cette couche. Côté anode, l'amalgame Ag–Hg améliore le comportement de l'interface.

**Notation et constantes utilisées.** Constante de Nernst à 298 K : (RT/F) ln 10 = 0,06 V ; Ks = 10^−pKs ; à l'équivalence d'une précipitation, [Ag+] = [I−] = √Ks ; E d'une électrode d'argent = E°(Ag+/Ag) + 0,06 log[Ag+] ; en présence de AgI(s), le couple effectif I2/AgI vaut E°(I2/I−) + 0,06 pKs.

## Bilan

**Méthodes à retenir** :

- Stéréochimie : dénombrement des centres/C=C à partir de la nomenclature ; CIP (O > branche menant au C=O) ; rétrosynthèse par déconnexions nommées (ester, C–C, aldol) (Q1–Q3).
- Conformations de spirocétals : bilan chiffré effet anomère (−5,9) vs IPG/IBG/1,3-diaxiales ; Ia majoritaire pour I ; pour II, conformation à deux CH3 équatoriaux (Q4–Q6).
- Protections orthogonales d'alcools (Bn/PMB, TBS) et déprotections (DDQ chimiosélective, TBAF) ; énolate de pyrone par LiHMDS, aldol → diastéréoisomères (Q7–Q10).
- Mécanismes : silylation via Si pentacoordonné (Q7, Q11), oxydation DDQ de l'éther PMB (Q12–Q13), spiroacétalisation acido-catalysée, contrôle thermodynamique (Q14–Q17), cuprate en 1,4 contrôle orbitalaire (Q18–Q19), hydrure encombré = attaque de la face peu encombrée, produit cinétique (Q20), ouverture réductrice d'acétal AlCl3/Et3SiH attaque axiale (Q23), hétéro-Diels–Alder cétène acylé + éther d'énol puis hydrolyse-décarboxylation → pyrone (Q25–Q26), lecture RMN/IR (Q27).
- AgI : point triple E–pH (combinaison de couples, Q29) ; dosage argentimétrique (E = 0,80 + 0,06 log[Ag+], saut ≈ 0,5 V, Q33–Q37), dosage différencié I−/Br− (Q38) ; d(Ag–I) = a√3/4 (γ) et a√5/4 (α) ≈ 282 pm → liaison covalente, modèle ionique valide en α (I− tangents), superionique (Q39–Q41) ; Clapeyron → ≈ 8 kbar (Q42–Q45) ; piégeage cinétique en matrice vitreuse (Q46) ; terme de surface 3σVm/r et condition σα < σγ(1+ε)^(2/3) (Q47–Q49) ; pile Ag/Ag3SI/I2, E = 0,69 V, électrodes bloquantes, couche de AgI cathodique évitée par la solution solide Ag3SI–AgI (Q50–Q56).

**Pré-requis à revoir** : règles CIP et rétrosynthèse ; effet anomère et conformations chaise ; mécanismes de protection/déprotection des alcools ; réactivité des énolates et cuprates ; diagrammes E–pH et Nernst ; précipitation (Ks) et dosages potentiométriques ; structures cristallines (zinc-blende, cubique centré) ; Clapeyron et énergies de surface ; piles à électrolyte solide.

**Questions classiques transposables** : Q2 (CIP), Q5–Q6 (conformères), Q29 (point triple E–pH), Q32 (bilan + constante), Q37 (saut de potentiel), Q39–Q41 (distances réticulaires, caractère de liaison), Q45 (Clapeyron + pression), Q48–Q49 (effet nanométrique), Q51 (f.e.m. de pile).

**Grandeurs numériques de référence du sujet** (à vérifier dans vos calculs) : 8 centres + 3 C=C (Q1) ; E(Ib) = +5,1 kJ/mol, Ia majoritaire (Q5) ; conformation à deux CH3 équatoriaux majoritaire (Q6) ; A = (pH 5,3 ; E 1,25 V) (Q29) ; K ≈ 10^59 à pH 3 (Q32) ; x1 = a = 10−2 mol/L (Q33) ; E = −0,05 / 0,07 / 0,32 / 0,56 V en x = 0 / 0,99x1 / x1 / 1,01x1 (Q37) ; a(γ) = 650 pm, d = 282 pm, covalent (Q39) ; d(α) = 282 pm, 12 sites tétraédriques/maille (Q40–Q41) ; Vm,γ = 4,12×10−5, Vm,α = 3,84×10−5 m³/mol (Q42) ; P ≈ 8×10^8 Pa ≈ 8 kbar (Q45) ; ΔfG°(r) = ΔfG°(∞) + 3σVm/r (Q48) ; E(pile) = 0,69 V (Q51).

**Limites** : questions appuyées sur des images non OCRisées (figure 1 3D, schémas 1–4, figures 2–3, diagrammes E–pH figure 4, figures 5–8, table IR) traitées par la méthode et les réponses déductibles du texte ; lectures 3D/graphiques signalées (Q2, Q6, Q18–Q19, Q30, Q32, Q53) et détaillées dans la revue.
