# CCINP TPC — Chimie 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière TPC, session 2016 (jeudi 5 mai, 14 h – 18 h, 4 h, calculatrices autorisées). Sujet intitulé « Synthèse du Discodermolide » : 16 pages, 9 documents, **4 parties indépendantes et 43 questions**, autour de la synthèse totale d'un antitumoral d'origine marine.

**Découpage et notions mobilisées** :

- **Partie 1 — Synthèse de Hung et al. (Q1.1–Q1.10)** : chimie organique mécanistique — oxydation d'alcool, réaction de Wittig, base forte non nucléophile (KHMDS), cyclisation intramoléculaire et orbitales frontalières, réduction par LiAlH₄ (modélisé par H⁻), C-alkylation (SN2) et ses problèmes de sélectivité, couplage C–C au palladium (Negishi) ;
- **Partie 2 — Chimie verte (Q2.1–Q2.3)** : les douze principes de 1998 appliqués à un schéma de synthèse réel ; rendement global d'une synthèse multi-étapes ;
- **Partie 3 — Synthèse de Smith et al. (Q3.1–Q3.9)** : nomenclature IUPAC et stéréochimie (CIP, pouvoir rotatoire), groupe protecteur PMB, aldolisation du propanal (équation, mécanisme, stéréoisomérie) et aldolisation au bore (état de transition de Zimmerman–Traxler) ;
- **Partie 4 — Le palladium (Q4.1.1–Q4.2.11)** : hydrométallurgie (flottation, lixiviation acide, eau régale, complexation, produit de solubilité, réduction, maille CFC) puis chimie de coordination et organométallique (addition oxydante, loi de vitesse, modèle d'OM de PdL₂ linéaire, orbitales frontalières).

**Difficulté et gestion du temps** : 4 h pour 43 questions (~5–6 min/question en moyenne) ; les parties sont indépendantes, ne pas rester bloqué. Questions rapides à ne pas manquer : Q1.4, Q3.1–Q3.3, Q3.6, Q4.1.4–Q4.1.8, Q4.1.10, Q4.2.1, Q4.2.4–Q4.2.6. Les calculs (Q4.1.5, Q4.1.7, Q4.1.10) rapportent beaucoup de points.

**Limite de la source** : extraction texte sans OCR — schémas de synthèse (documents 1, 2, 4), orbitales (document 6), diagramme E–pH (document 8), mécanismes cinétiques (document 9) et figures 1–2 sont des images sans texte. Pour les questions qui s'y appuient : méthode donnée, réponse déductible du texte, limite signalée (voir la revue).

## Partie 1 — Synthèse de Hung et al.

Cette partie enchaîne la construction du composé 2 à partir de 5 : oxydation, Wittig (Q1.1), cyclisation par KHMDS (Q1.3–Q1.6), réduction finale par LiAlH₄ (Q1.7), puis discussion du couplage des synthons 3 et 4b (Q1.8–Q1.10). **Rappel de cours** : la réaction de Wittig transforme un aldéhyde/cétone en alcène par action d'un ylure de phosphonium $\mathrm{Ph_3P{=}CHR}$, avec départ d'oxyde de triphénylphosphine ; un ylure « stabilisé » (conjugué à un ester) conduit majoritairement à l'alcène (E). Une base non nucléophile (KHMDS, LDA) sert à former un énolate sans attaquer les fonctions ester présentes.

### Q1.1
> [!INDICATION]
> L'oxydation de 5 donne un aldéhyde R–CHO ; la réaction de Wittig fait intervenir un ylure de phosphonium. Lequel ? Repérer la fonction $\mathrm{CO_2Me}$ dans l'intermédiaire de la Q1.3.

> [!INDICATION]
> Écrire l'équation générale aldéhyde + ylure → alcène + $\mathrm{O{=}PPh_3}$, avec l'ylure $\mathrm{Ph_3P{=}CH{-}CO_2Me}$.

#### Solution
L'oxydation de 5 (alcool primaire) en aldéhyde (par exemple au periodinane de Dess-Martin, doc 5) conduit à $\mathrm{R{-}CHO}$. La réaction de Wittig envisagée fait intervenir l'ylure stabilisé (carbométhoxyméthylène)triphénylphosphorane (la présence de $\mathrm{CO_2Me}$ dans l'intermédiaire de la Q1.3 le confirme) :

$$\boxed{\mathrm{R{-}CHO \ + \ Ph_3P{=}CH{-}CO_2Me \ \longrightarrow \ R{-}CH{=}CH{-}CO_2Me \ + \ O{=}PPh_3}}$$

Le composé 7 est l'ester α,β-insaturé $\mathrm{R{-}CH{=}CH{-}CO_2Me}$ (ylure stabilisé → alcène (E) majoritaire). La structure exacte de R figure sur le document 1 (image non OCRisée).

### Q1.2
> [!INDICATION]
> Quelles fonctions reconnaissez-vous dans l'intermédiaire ionique de la Q1.3 (CO2Me, O dans le cycle, O–TBS) ? Le produit 8, obtenu par protonation, les conserve.

#### Solution
D'après l'intermédiaire de la Q1.3 et le schéma du document 1, le composé 8 porte une fonction **ester** ($\mathrm{-CO_2Me}$), une fonction **éther** (liaison $\mathrm{C{-}O{-}C}$ de l'oxacycle formé lors de la cyclisation) et une fonction **éther silylé** ($\mathrm{-O{-}TBS}$). La liste complète se lit sur le document 1 (image non OCRisée).

### Q1.3
> [!INDICATION]
> Quel proton le KHMDS arrache-t-il (doc 5 : base forte, pKa ≈ 26, non nucléophile) ? Quel nucléophile forme-t-on alors, et sur quel site électrophile de 7 attaque-t-il intramoléculairement ?

> [!INDICATION]
> L'intermédiaire représenté porte la charge négative sur un oxygène, conjugué à l'ester : c'est l'énolate formé après l'addition. Que manque-t-il pour obtenir 8 ?

#### Solution
Le KHMDS arrache le proton en α de l'ester de 7 → **énolate**. Celui-ci attaque intramoléculairement le carbone électrophile de la fonction conjuguée de 7 (addition intramoléculaire de type Michael) : il se forme l'intermédiaire cyclique représenté, où la charge négative est portée par un oxygène (énolate conjugué au $\mathrm{CO_2Me}$). La **protonation** de cet intermédiaire conduit à 8. (Connectivité exacte sur les documents 1–2, images.)

> [!METHODE]
> Cyclisation par déprotonation α d'un ester : penser « énolate + attaque intramoléculaire », puis protonation de l'alcoolate formé.

### Q1.4
> [!INDICATION]
> Comparer le comportement de $\mathrm{OH^-}$ (nucléophile) et celui de KHMDS (base non nucléophile, doc 5) vis-à-vis de la fonction ester de 7.

#### Solution
La potasse apporterait des ions $\mathrm{OH^-}$ **nucléophiles** : attaque du carbone de l'ester → saponification (carboxylate), la fonction ester serait détruite. Le KHMDS (pKa ≈ 26 > pKa ≈ 25 des H en α d'un ester) déprotonne, mais son encombrement stérique (deux $\mathrm{-SiMe_3}$) l'empêche d'attaquer l'ester : déprotonation « propre ».

### Q1.5
> [!INDICATION]
> Document 6 : sur quelle extrémité de la BV (π*) de l'ester α,β-insaturé le plus grand coefficient est-il porté ? C'est le site attaqué par le nucléophile.

#### Solution
La BV (π*) de l'ester α,β-insaturé porte son **plus grand coefficient sur le carbone β** (doc 6) : l'énolate attaque préférentiellement ce Cβ, la nouvelle liaison C–C se forme en β → régiosélectivité de la cyclisation conduisant à 8.

### Q1.6
> [!INDICATION]
> La transformation 8 → 9 est sur le document 2 (image non OCRisée ici) : la méthode consiste à y lire les réactifs et à comparer les fonctions de 8 et de 9.

#### Solution
La transformation 8 → 9 est schématisée dans le document 2 (image non OCRisée dans la source texte) : sa nature exacte n'est pas déductible du texte seul. Méthode : lire les réactifs de l'étape et comparer les groupes fonctionnels de 8 et de 9 (oxydation, réduction, protection/déprotection ou couplage). Limite signalée dans la revue.

### Q1.7
> [!INDICATION]
> Polarisez la liaison Al–H avec les électronégativités données (χAl = 1,5 ; χH = 2,1) : quel atome porte la charge partielle négative ?

> [!INDICATION]
> Mécanisme de la réduction d'un ester par $\mathrm{H^-}$ : attaque sur le carbonyle → intermédiaire tétraédrique → départ de l'alcoolate → aldéhyde → seconde attaque de $\mathrm{H^-}$ → alcoolate → hydrolyse.

#### Solution
$\chi_\mathrm{H} = 2{,}1 > \chi_\mathrm{Al} = 1{,}5$ → liaison $\mathrm{Al^{\delta+}{-}H^{\delta-}}$ : $\mathrm{LiAlH_4}$ se comporte comme un donneur d'**hydrure** $\mathrm{H^-}$. Mécanisme de la réduction de l'ester de 10 en alcool primaire 2 : attaque de $\mathrm{H^-}$ sur le carbonyle → intermédiaire tétraédrique alcoolate → départ du méthanolate → **aldéhyde** → seconde attaque de $\mathrm{H^-}$ → alcoolate → hydrolyse → alcool primaire :

$$\boxed{\mathrm{R{-}CO_2Me \ \xrightarrow{\ LiAlH_4 \ puis \ H_3O^+} \ R{-}CH_2OH \ \ (=\ 2)}}$$

### Q1.8
> [!INDICATION]
> C-alkylation = substitution nucléophile entre un carbanion/énolate (synthon 3 déprotoné) et un halogénure (synthon 4b–X). Écrire la SN2 : attaque du Cδ+ porteur de X, départ de X⁻.

#### Solution
$$\mathrm{3^{-} \ + \ 4b{-}X \ \longrightarrow \ 3{-}4b \ + \ X^{-}}$$

Mécanisme SN2 : attaque du nucléophile sur le carbone porteur de X ; à l'état de transition la liaison C–C se forme pendant que C–X se rompt (2 électrons emportés par X) ; départ de $\mathrm{X^-}$ (inversion si le carbone est stéréogène).

### Q1.9
> [!INDICATION]
> Document 6 : la BV d'un carbocation conjugué est délocalisée sur tout le système π. Si l'intermédiaire est un tel carbocation, sur combien de sites le nucléophile peut-il attaquer ?

#### Solution
La BV du carbocation conjugué (doc 6) est délocalisée sur les deux extrémités du système π (coefficients non nuls des deux côtés, ex. $\mathrm{CH_2^+}$) : attaque possible sur l'une ou l'autre → **mélange de régioisomères** (et de stéréoisomères) : la C-alkylation par cette voie manque de sélectivité.

### Q1.10
> [!INDICATION]
> L'énoncé cite plus loin le couplage de Negishi (utilisé par Smith et al.) : un organozincique + un halogénure, catalysé au Pd(0). Quel substituant X sur le synthon 3 ?

#### Solution
Couplage de **Negishi** : synthon 3 sous forme d'organozincique ($\mathrm{X = ZnHal}$, ex. $\mathrm{-ZnCl}$) et 4b halogéné ($\mathrm{-I}$), catalyse au $\mathrm{Pd^0}$ :

$$\boxed{\mathrm{3{-}ZnCl \ + \ 4b{-}I \ \xrightarrow{\ Pd^0L_n} \ 3{-}4b \ + \ ZnClI}}$$

(Alternative : Suzuki, $\mathrm{X = B(OH)_2}$.) Si une insaturation ou un reste métallique subsiste sur C15/C16, on l'élimine par **hydrogénation catalytique** (ou protodémétallation acide).

> [!METHODE]
> Pour former une liaison C–C proprement, préférer un couplage organométallique catalysé (Negishi, Suzuki, Stille) à une SN2 sur halogénure, source de régio-/stéréoisomères.

#### Compléments de cours — Partie 1 (Wittig, énolates, hydrure, couplages)

**Réaction de Wittig.** $\mathrm{R{-}CHO + Ph_3P{=}CHR' \to R{-}CH{=}CHR' + O{=}PPh_3}$. L'ylure non stabilisé donne l'alcène (Z), l'ylure stabilisé (conjugué à un ester, comme $\mathrm{Ph_3P{=}CHCO_2Me}$) donne l'alcène (E). Mécanisme : addition nucléophile de l'ylure sur le carbonyle → oxaphosphetane → élimination de $\mathrm{O{=}PPh_3}$.

**Énolates et bases non nucléophiles.** KHMDS (pKa ≈ 26) et LDA déprotonent en α d'un ester (pKa ≈ 25) sans l'attaquer, contrairement à $\mathrm{OH^-}$ (saponification) ou $\mathrm{RO^-}$ (transestérification). L'énolate attaque ensuite les sites électrophiles : carbonyle (aldol) ou carbone β d'un accepteur de Michael (doc 6 : plus grand coefficient de la BV sur le Cβ).

**LiAlH₄ comme H⁻.** Liaison Al–H polarisée vers H (χAl = 1,5 < χH = 2,1) : $\mathrm{LiAlH_4}$ réduit les esters (via l'aldéhyde) et les acides en alcools primaires, les cétones/aldéhydes en alcools secondaires. Ne réduit pas les alcènes isolés.

**Couplages C–C au palladium.** Negishi : $\mathrm{R{-}ZnX + R'{-}X' \xrightarrow{Pd^0} R{-}R'}$. Cycle catalytique : addition oxydante de R'–X sur $\mathrm{Pd^0}$, transmétallation par R–ZnX, élimination réductrice.

## Partie 2 — Synthèse organique et chimie verte

Cette partie confronte le schéma de synthèse de 2 à partir de 5 (document 2) aux **douze principes de la chimie verte** énoncés en 1998 (document 3). **Rappel de cours** : les principes clés ici sont le n° 1 (prévention des déchets), le n° 2 (économie d'atomes et d'étapes), le n° 8 (limiter les groupes protecteurs) et le n° 9 (préférer la catalyse aux réactifs stœchiométriques).

### Q2.1
> [!INDICATION]
> Quels réactifs du schéma (doc 2 et doc 5) sont des groupes protecteurs ou des réactifs stœchiométriques non catalytiques ? Relier chacun au principe 1, 2, 8 ou 9 du document 3.

#### Solution
Étapes non conformes : protection/déprotection au **TBS** (principe 8) ; oxydation stœchiométrique au **periodinane de Dess-Martin** (principes 1 et 9) ; réduction stœchiométrique par **LiAlH₄** (principe 9) ; couplage par **DCC/HOBT** (sous-produit urée, principes 1 et 2) ; base stœchiométrique **KHMDS** (principe 9) ; nombreuses purifications (principe 2). (Détail étape par étape sur le document 2, image.)

### Q2.2
> [!INDICATION]
> Le rendement global d'une suite d'étapes est le produit des rendements individuels. Pourquoi chute-t-il vite quand le nombre d'étapes augmente ?

#### Solution
(Énoncé lu « de 2 à partir de 5 ».) $$\boxed{R_{\text{global}} = \prod_i R_i}$$ Les rendements individuels sont sur le document 2 (image non OCRisée) : valeur non calculable du texte seul — méthode donnée, limite signalée. Commentaire : 20 étapes à 90 % → $0{,}9^{20} \approx 12\ \%$, d'où déchets et purifications (principe 2 non respecté) ; contexte : 39 étapes et 17 purifications pour le discodermolide.

### Q2.3
> [!INDICATION]
> Que coûtent les étapes de séparation de stéréoisomères (solvants, énergie, déchets) au regard des principes 1, 2 et 6 ? Et à quelle condition une réaction stéréosélective reste-t-elle « verte » (principe 9) ?

#### Solution
**Oui, globalement en accord** : éviter les séparations de stéréoisomères économise solvants, silice, énergie et déchets (principes 1, 2, 6) et améliore l'incorporation des atomes (principe 2). Limite : seulement si le contrôle stéréochimique n'utilise pas un auxiliaire/réactif chiral stœchiométrique (principe 9), à juger au cas par cas.

## Partie 3 — Synthèse de Smith et al.

Cette partie part de l'« ester de Roche » et enchaîne protection PMB, puis deux études d'aldolisation : celle du propanal (mécanisme, stéréochimie) et celle de 12 → 15/16 au bore. **Rappel de cours** : règles de CIP (priorités des substituants, H = priorité 4) ; pouvoir rotatoire, signe (+) = dextrorotatoire ; aldolisation = addition d'un énolate sur un carbonyle, suivie d'une protonation ; la déshydratation (crotonisation) est favorisée à chaud ; l'énolate de bore réagit via un état de transition cyclique en chaise (Zimmerman–Traxler).

### Q3.1
> [!INDICATION]
> La Q3.2 parle d'un carbone asymétrique : le nom anglais de l'énoncé omet une partie. Lequel substituant manque pour que C2 soit stéréogène ?

#### Solution
Avec un méthyle en C2 (ester de Roche, $\mathrm{HOCH_2{-}CH(CH_3){-}CO_2Me}$), nom IUPAC français :

$$\boxed{\text{3-hydroxy-2-méthylpropanoate de méthyle}}$$

### Q3.2
> [!INDICATION]
> Ranger les quatre substituants de C2 selon les priorités CIP (comparer les atomes liés au premier carbone de chaque substituant).

> [!INDICATION]
> Le (+)-ester de Roche est de configuration (R) : avec H en arrière, 1 → 2 → 3 est horaire.

#### Solution
Priorités : 1 = $\mathrm{-CO_2Me}$ (C lié à O, O, O) ; 2 = $\mathrm{-CH_2OH}$ (O, H, H) ; 3 = $\mathrm{-CH_3}$ (H, H, H) ; 4 = H. Configuration absolue du (+)-ester de Roche :

$$\boxed{(R)}$$

### Q3.3
> [!INDICATION]
> Que signifie physiquement le signe (+) ? Penser au polarimètre : que fait la molécule sur le plan de polarisation de la lumière ?

#### Solution
(+) = **dextrorotatoire** : la molécule fait tourner le plan de polarisation vers la **droite** (sens horaire) d'un angle $\alpha = [\alpha]_D\,l\,c > 0$ (raie D du Na). Polarimètre : lampe Na → polariseur → tube (solution) → analyseur tourné vers la droite de α pour rétablir l'extinction.

### Q3.4
> [!INDICATION]
> PMB = p-méthoxybenzyle : pourquoi protéger l'alcool dès la première étape, et pourquoi le groupement OMe facilite-t-il la déprotection sélective ?

#### Solution
L'éther de PMB protège l'alcool de façon **orthogonale** : stable en milieu basique/nucléophile (l'ester est préservé), clivable sélectivement en acide doux (ou DDQ) car $\mathrm{-OMe}$ stabilise l'oxocarbenium p-méthoxybenzylique formé à la coupure.

### Q3.5
> [!INDICATION]
> La transformation 11 → 12 est sur le document 4 (image non OCRisée ici) : comparer les fonctions de 11 et de 12 pour reconnaître oxydation, réduction, protection ou couplage.

#### Solution
Nature de 11 → 12 non déductible du texte seul (document 4, image). Méthode : lire les réactifs et comparer les groupes fonctionnels de 11 et de 12. Limite signalée dans la revue.

### Q3.6
> [!INDICATION]
> Écrire l'équation de l'aldolisation : deux molécules de propanal, base catalytique, produit β-hydroxy-aldéhyde. Pourquoi le chauffage est-il exclu (penser équilibre + conjugaison) ?

#### Solution
$$\boxed{2\,\mathrm{CH_3CH_2CHO \ \xrightarrow{\ OH^-} \ CH_3CH_2CH(OH)CH(CH_3)CHO}}$$

Ne pas chauffer : à chaud, la **crotonisation** (déshydratation) domine, donnant le pent-2-énal conjugué, plus stable :

$$\mathrm{CH_3CH_2CH(OH)CH(CH_3)CHO \ \xrightarrow{\ \Delta\ } \ CH_3CH_2CH{=}CHCHO \ + \ H_2O}$$

### Q3.7
> [!INDICATION]
> Trois étapes : déprotonation en α (énolate), addition nucléophile de l'énolate sur le carbonyle d'une seconde molécule, protonation par l'eau (la base est régénérée).

#### Solution
1. $$\mathrm{CH_3CH_2CHO \ + \ OH^- \ \rightleftharpoons \ CH_3CH^{-}CHO \ + \ H_2O}$$
2. $$\mathrm{CH_3CH^{-}CHO \ + \ CH_3CH_2CHO \ \longrightarrow \ CH_3CH_2CH(O^{-})CH(CH_3)CHO}$$
3. protonation par $\mathrm{H_2O}$ → aldol + $\mathrm{OH^-}$ régénéré (catalyse).

### Q3.8
> [!INDICATION]
> Combien de centres stéréogènes dans le produit ? Combien de stéréoisomères au total, et quelles relations (énantiomères/diastéréoisomères) ? En conditions achirales, quelles proportions ?

#### Solution
Deux centres stéréogènes (C2 : $\mathrm{CH_3}$/H ; C3 : OH/H) → **4 stéréoisomères** : (2R,3R), (2S,3S) [énantiomères, couple **syn**] et (2R,3S), (2S,3R) [énantiomères, couple **anti**] ; syn et anti sont diastéréoisomères. Réaction **non stéréosélective** : chaque couple racémique 50/50 ; syn/anti fixé par les énergies des états de transition. Représentations de Fischer :

```
      CHO                 CHO
       |                   |
  CH3–C–H   (2R,3R)   H–C–CH3    (2S,3S)     couple syn
       |                   |
  H–C–OH              HO–C–H
       |                   |
      C2H5                C2H5

      CHO                 CHO
       |                   |
  CH3–C–H   (2R,3S)   H–C–CH3    (2S,3R)     couple anti
       |                   |
  HO–C–H              H–C–OH
       |                   |
      C2H5                C2H5
```

> [!PIEGE]
> Ne pas oublier que chaque diastéréoisomère est obtenu sous forme de **racémique** en l'absence de contrôle chiral : 4 stéréoisomères, pas 2.

### Q3.9
> [!INDICATION]
> Le bore (acide de Lewis) forme un énolate de bore de géométrie définie (Z ou E). Penser à l'état de transition cyclique en chaise à 6 centres (Zimmerman–Traxler) : que deviennent les substituants, et que détermine la géométrie de l'énolate ?

#### Solution
L'énolate de bore réagit via un **état de transition chaise à 6 centres** (Zimmerman–Traxler) où les substituants sont en position équatoriale : la géométrie de l'énolate (Z → syn, E → anti) fixe la configuration relative → **un seul diastéréoisomère majoritaire** (16 plutôt que 15).

#### Compléments de cours — Partie 3 (stéréochimie, aldolisation)

**Configuration absolue (CIP).** Priorités selon le premier atome différent (O > C > H…), H = 4 ; H en arrière, 1→2→3 horaire = (R). Le signe (+) ne donne pas la configuration : il mesure la rotation du plan de polarisation (dextrorotatoire).

**Aldolisation.** Équilibre catalysé par une base ; produit = β-hydroxy-carbonylé ; chauffage → crotonisation (énal conjugué). Stéréochimie : 2 centres créés → 4 stéréoisomères (2 couples d'énantiomères syn/anti) sans contrôle chiral. Avec un énolate de bore (ou de titane) de géométrie définie et un ET chaise (Zimmerman–Traxler), un seul diastéréoisomère domine.

**Groupes protecteurs d'alcools.** PMB (p-méthoxybenzyle) : éther stable en milieu basique, clivé en acide doux/DDQ via l'oxocarbenium stabilisé par OMe — orthogonal aux esters et éthers silylés (TBS, clivé par F⁻ ou acide).

## Partie 4 — Le palladium

Deux volets : **4.1** l'obtention du métal (flottation, lixiviation acide, eau régale, précipitation sélective, réduction, structure CFC) —昼 chimie des solutions (complexation, Ksp, E–pH) et cristallographie ; **4.2** le palladium en catalyse de couplage C–C — cinétique (lois de vitesse) et structure électronique (modèle d'OM). **Rappel de cours** : flottation = séparation physico-chimique par hydrophobie ; $E = E^\circ + \frac{0{,}06}{n}\log Q$ (à 25 °C, 0,06 V par décade) ; $\log K^\circ = nE^\circ_{\text{pile}}/0{,}06$ ; $K_{sp}$ d'un sel $\mathrm{A_2B}$ : $K_{sp} = 4s^3$ ; CFC : $Z = 4$, contact selon la diagonale de face ($4r = a\sqrt{2}$), $\rho = ZM/(N_A a^3)$ ; addition oxydante : $\mathrm{Pd^0 + R{-}X \to R{-}Pd^{II}(X)}$ ; modèle d'OM : interaction = recouvrement non nul (symétrie) entre orbitales de mêmes symétrie.

### Q4.1.1
> [!INDICATION]
> Doc 7 : l'amylxanthate se fixe par quel atome sur les ions métalliques de surface ? Quelle partie de la molécule (chaîne amyle) se retrouve alors à l'extérieur, et quel effet sur la mouillabilité ?

#### Solution
Fixation par $\mathrm{S^-}$ sur les $\mathrm{M^{n+}}$ de surface (complexation de type thiolate) ; la chaîne amyle $\mathrm{C_5H_{11}}$, non polaire, est tournée vers l'extérieur → surface **hydrophobe** → accrochage aux bulles d'air et flottation.

### Q4.1.2
> [!INDICATION]
> Doc 7 : quels groupes de la carboxyméthylcellulose interagissent avec l'eau (R = CH2CO2H) ? Quel rôle joue ce polymère sur la gangue ?

#### Solution
Les groupes $\mathrm{-CH_2CO_2H / -CH_2CO_2^-}$, ionisés et hydratés (liaisons H), rendent la gangue adsorbée **hydrophile** : elle reste mouillée dans l'eau, pendant que le minerai hydrophobe flotte.

### Q4.1.3
> [!INDICATION]
> Sur un diagramme E–pH, à pH acide, quels métaux ont un domaine d'ion soluble (Cu2+, Ni2+) et lesquels restent métalliques (métaux nobles, E° élevés) ? Conclure sur la séparation.

#### Solution
À pH acide, Cu et Ni passent en solution ($\mathrm{Cu^{2+}}$, $\mathrm{Ni^{2+}}$ ; oxydation facilitée par $\mathrm{O_2}$, $E^\circ = 1{,}23$ V) ; Pt, Pd, Au (ex. $E^\circ(\mathrm{Au^{3+}/Au}) = 1{,}50$ V) restent métalliques (immunité). Le solide résiduel = Pt, Pd, Au ; l'or y est métallique.

### Q4.1.4
> [!INDICATION]
> Avec Cl⁻ en forte concentration et log β4 = 30, quelle est la forme réelle de l'or(III) ? Exprimer E°(AuCl4⁻/Au) à partir de E°(Au3+/Au) et de β4 (n = 3 électrons).

#### Solution
$\mathrm{Au^{3+}}$ est complexé en $\mathrm{AuCl_4^-}$ ($[\mathrm{Au^{3+}}]$ négligeable) ; le couple pertinent est $\mathrm{AuCl_4^-/Au}$ :

$$E^\circ(\mathrm{AuCl_4^-/Au}) = E^\circ(\mathrm{Au^{3+}/Au}) - \frac{0{,}06}{3}\log\beta_4 = 1{,}50 - 0{,}60$$

$$\boxed{E^\circ(\mathrm{AuCl_4^-/Au}) = 0{,}90\ \mathrm{V}}$$

### Q4.1.5
> [!INDICATION]
> Quelle espèce de l'eau régale a un E° supérieur à 0,90 V ? (tableau : NO3⁻/NO2 à 1,80 V). Écrire les deux demi-équations, le bilan, puis log K° = nE°pile/0,06 avec n = 3.

#### Solution
Oxydant : $\mathrm{NO_3^-}$ ($E^\circ(\mathrm{NO_3^-/NO_2}) = 1{,}80$ V). Demi-équations :

$$\mathrm{Au \ + \ 4\,Cl^- \ \longrightarrow \ AuCl_4^- \ + \ 3\,e^- \qquad (0{,}90\ \mathrm{V})}$$

$$\mathrm{NO_3^- \ + \ 2\,H^+ \ + \ e^- \ \longrightarrow \ NO_2 \ + \ H_2O \qquad (1{,}80\ \mathrm{V})}$$

Bilan :

$$\boxed{\mathrm{Au \ + \ 4\,Cl^- \ + \ 3\,NO_3^- \ + \ 6\,H^+ \ \longrightarrow \ AuCl_4^- \ + \ 3\,NO_2 \ + \ 3\,H_2O}}$$

$E^\circ_{\text{pile}} = 1{,}80 - 0{,}90 = 0{,}90$ V, $n = 3$ :

$$\boxed{\log K^\circ = \frac{3 \times 0{,}90}{0{,}06} = 45 \quad\Rightarrow\quad K^\circ = 10^{45}}$$

### Q4.1.6
> [!INDICATION]
> Doc 7 : sous quelle forme précipite le platine avec NH4Cl ? (Q4.1.7 donne la formule du précipité.)

#### Solution
Sous forme de Pt(IV) : l'ion **hexachloroplatinate(IV)** $$\boxed{[\mathrm{PtCl_6}]^{2-}}$$ (précipitation de $(\mathrm{NH_4})_2\mathrm{PtCl_6}$).

### Q4.1.7
> [!INDICATION]
> Ksp d'un sel A2B : dissolution → 2 A⁺ + B²⁻, donc Ksp = (2s)²·s = 4s³. Calculer s avec la masse molaire (443,78 g/mol), puis [NH4+] pour [PtCl6²⁻] = 10⁻³ mol/L, puis la masse de NH4Cl (M = 53,45 g/mol) dans 1 L.

#### Solution
$s = 4{,}99/443{,}78 = 1{,}12\times10^{-2}\ \mathrm{mol\cdot L^{-1}}$ ;

$$\boxed{K_{sp} = 4s^3 = 4\,(1{,}12\times10^{-2})^3 = 5{,}7\times10^{-6}}$$

99 % de 0,1 mol/L précipités → $[\mathrm{PtCl_6^{2-}}]_{eq} = 10^{-3}$ mol/L :

$$[\mathrm{NH_4^+}] = \sqrt{\frac{5{,}7\times10^{-6}}{10^{-3}}} = 7{,}5\times10^{-2}\ \mathrm{mol\cdot L^{-1}}$$

$$m = 7{,}5\times10^{-2}\times 53{,}45\ \mathrm{g} \approx \boxed{4{,}0\ \mathrm{g\ de\ NH_4Cl\ par\ litre}}$$

> [!PIEGE]
> Ne pas oublier le coefficient 4 dans $K_{sp} = 4s^3$ (deux $\mathrm{NH_4^+}$ par unité de formule), et que 99 % précipités laisse 1 % en solution.

### Q4.1.8
> [!INDICATION]
> En milieu acide, l'hydrazine est N2H5+ (couple N2/N2H5+, E° = −0,23 V). Équilibrer : N2H5+ → N2 + 5H+ + 4e⁻, et Pd2+ + 2e⁻ → Pd.

#### Solution
$$\boxed{2\,\mathrm{Pd^{2+}} \ + \ \mathrm{N_2H_5^+} \ \longrightarrow \ 2\,\mathrm{Pd_{(s)}} \ + \ \mathrm{N_2} \ + \ 5\,\mathrm{H^+}}$$

### Q4.1.9
> [!INDICATION]
> CFC : où sont les atomes (sommets + centres de faces) ? Combien par maille (Z = 4) ?

#### Solution
Maille cubique à faces centrées : atomes aux 8 sommets et aux 6 centres de faces, $Z = 4$ :

```
        ●───────────●
       ╱│          ╱│
      ●───────────● │
      │ │         │ ●
      │ ●─────────│─●
      │╱          │╱
      ●───────────●
```

### Q4.1.10
> [!INDICATION]
> $\rho = ZM/(N_A a^3)$ avec Z = 4 → a ; puis en CFC le contact a lieu sur la diagonale de face : 4r = a√2.

#### Solution
$$a^3 = \frac{4 \times 106{,}42\times10^{-3}}{6{,}022\times10^{23}\times 12{,}02\times10^{3}} = 5{,}88\times10^{-29}\ \mathrm{m^3}$$

$$\boxed{a = 3{,}89\times10^{-10}\ \mathrm{m} = 389\ \mathrm{pm}}$$

$$\boxed{r = \frac{a\sqrt{2}}{4} = 1{,}38\times10^{-10}\ \mathrm{m} \approx 138\ \mathrm{pm}}$$

### Q4.2.1
> [!INDICATION]
> Addition oxydante : R–X s'additionne sur le Pd(0), qui passe à +II. Combien de ligands L restent sur le produit si l'on part de PdL3 ?

#### Solution
$$\boxed{\mathrm{Pd^0L_3 \ + \ Ph{-}I \ \longrightarrow \ Ph{-}Pd^{II}(I)L_2 \ + \ L}}$$

### Q4.2.2
> [!INDICATION]
> Mécanisme A depuis PdL3 : quel pré-équilibre rapide (dissociation de L, constante K), quelle étape lente (addition sur PdL2, constante k) ? Appliquer l'approximation de l'état quasi stationnaire / du pré-équilibre.

#### Solution
Pré-équilibre rapide : $\mathrm{PdL_3 \rightleftharpoons PdL_2 + L}$ ($K$) ; étape déterminante : $\mathrm{PdL_2 + ArX \xrightarrow{k} Ar{-}Pd^{II}(X)L_2}$. D'où :

$$\boxed{v = k\,K\,\frac{[\mathrm{PdL_3}]\,[\mathrm{ArX}]}{[\mathrm{L}]}}$$

(ordres 1, 1, −1)

### Q4.2.3
> [!INDICATION]
> Comparer les ordres mesurés (1 en PdL3, 1 en ArX, −1 en L à forte [L], 0 en L à faible [L]) aux lois déduites des mécanismes : lequel donne l'ordre −1 ? Que signifie l'ordre 0 à faible [L] ?

#### Solution
L'ordre **−1 en L** est la signature du mécanisme A (dissociation préalable de L, Q4.2.2) : opérationnel à forte $[\mathrm{L}]$. L'ordre **0 en L** à faible $[\mathrm{L}]$ indique l'addition **directe sur $\mathrm{PdL_3}$**. Mécanisme le plus probable : **A (via $\mathrm{PdL_2}$) en excès de ligand**, voie directe sur $\mathrm{PdL_3}$ à faible $[\mathrm{L}]$. (Lois de B et C sur le document 9, image.)

### Q4.2.4
> [!INDICATION]
> [Kr] 4d10 → Z = 46. Bloc ? Période (couche externe n = 5) ? Groupe = électrons (n−1)d + ns = 10 ?

#### Solution
$$\boxed{\mathrm{Pd\ :\ bloc\ d,\ période\ 5,\ groupe\ 10}}$$
(dernier électron en 4d → bloc d ; couche externe n = 5 → période 5 ; 10 électrons de valence → groupe 10, colonne Ni–Pd–Pt.)

### Q4.2.5
> [!INDICATION]
> Quelle règle de remplissage prédirait 5s² 4d⁸ ? Proposer un énoncé de l'exception (stabilité de la sous-couche d saturée).

#### Solution
La règle de **Klechkowski** n'est pas respectée (on observe $4d^{10}5s^0$ au lieu de $5s^2 4d^8$). Exception proposée : « une sous-couche $d$ saturée (d¹⁰) a une stabilité particulière et peut se remplir avant la sous-couche $s$ suivante » (Pd, Pt, Ag, Au…).

### Q4.2.6
> [!INDICATION]
> σ-donneur = donation du doublet du ligand vers une orbitale vide du métal. π-accepteur = rétro-donation d'une orbitale d pleine du métal vers une orbitale antiliante vide du ligand (lesquelles pour une phosphine ?).

#### Solution
σ-donneur : donation $\mathrm{L \to M}$ (doublet de P → orbitale vide du Pd). π-accepteur : rétro-donation $\mathrm{M \to L}$ depuis une orbitale $d$ pleine du métal vers les orbitales $\sigma^*(\mathrm{P{-}C})$ vides de la phosphine.

### Q4.2.7
> [!INDICATION]
> Symétrie : 4dxz possède un plan nodal contenant l'axe z (symétrie π) ; les orbitales σ des ligands sont symétriques autour de l'axe. Que vaut l'intégrale de recouvrement ?

#### Solution
$\langle 4d_{xz}|\varphi\rangle = 0$ par symétrie (π vs σ) → **pas d'interaction** entre les orbitales du fragment $\mathrm{L_2}$ et $4d_{xz}$.

### Q4.2.8
> [!INDICATION]
> Quelles orbitales du Pd n'interagissent avec aucune orbitale σ de L2 ? Restent-elles à quelle énergie ?

#### Solution
Les quatre orbitales $d$ autres que $d_{z^2}$ ($d_{xy}$, $d_{x^2-y^2}$, $d_{xz}$, $d_{yz}$) restent **non liantes**, toutes à l'énergie $E(d)$ : $\psi_3$–$\psi_6$ sont **dégénérées**.

### Q4.2.9
> [!INDICATION]
> ψ7 = combinaison de 4dz2 (a1g) et de φ1 (combinaison symétrique des doublets des deux L). Signe de λ pour une combinaison liante ? Schéma : lobes selon ±z.

#### Solution
$$\psi_7 = N\,(4d_{z^2} + \lambda\,\varphi_1) \qquad (\lambda > 0)$$

combinaison **liante σ** le long de l'axe z (lobes de même signe entre Pd et chaque L) ; partenaire antiliant $\psi_8 = N(4d_{z^2} - \lambda\varphi_1)$.

### Q4.2.10
> [!INDICATION]
> Lors de l'addition oxydante, le complexe cède des électrons : quelle orbitale du complexe (approximation des orbitales frontalières) les fournit ? Identifier la HO sur le diagramme.

#### Solution
La **HO** du complexe fournit les électrons à R et X ; ici la HO est $$\boxed{\psi_7 \ \text{(caractère majoritaire } 4d_{z^2}\text{)}}$$

### Q4.2.11
> [!INDICATION]
> Figure 2 : R–X arrive dans le plan équatorial (xOy). Avec quelle orbitale d du Pd le recouvrement est-il maximal ? Cette orbitale est-elle la HO ?

> [!INDICATION]
> Doc 6 : la BV du chlorométhane est σ*(C–Cl), plus grand lobe sur C. Dans quelle orientation le recouvrement avec dxy est-il maximal ?

#### Solution
R–X interagit surtout avec **$d_{xy}$** (plan équatorial), qui n'est **pas** la HO ($\psi_7$, selon z) : l'approximation des orbitales frontalières **n'est pas valable au sens strict**. L'interaction préférentielle selon la figure 2 vient du recouvrement : $\sigma^*(\mathrm{C{-}Cl})$ (doc 6), de plus grand lobe sur le carbone, recouvre maximal avec $d_{xy}$ dans cette orientation.

#### Compléments de cours — Partie 4 (hydrométallurgie, chimie des solutions, OM, cinétique)

**Flottation et lixiviation.** Flottation = séparation par hydrophobie (xanthate sur le minerai, CMC sur la gangue) ; lixiviation acide = dissolution sélective des métaux peu nobles (domaines d'ions solubles à bas pH sur le diagramme E–pH), les métaux nobles restant solides.

**Complexation et potentiels.** En présence de Cl⁻, le couple pertinent pour l'or est $\mathrm{AuCl_4^-/Au}$ : $E^\circ = E^\circ(\mathrm{Au^{3+}/Au}) - \frac{0{,}06}{3}\log\beta_4$. Eau régale : $\mathrm{NO_3^-}$ oxyde l'or (et Pt, Pd) ; $K^\circ = 10^{nE^\circ_{\text{pile}}/0{,}06}$.

**Produit de solubilité.** Sel $\mathrm{A_2B}$ de solubilité $s$ : $K_{sp} = 4s^3$. Précipitation sélective : ajuster $[\mathrm{NH_4^+}]$ pour que $[\mathrm{NH_4^+}]^2[\mathrm{PtCl_6^{2-}}] = K_{sp}$ avec la concentration résiduelle visée.

**Maille CFC.** $Z = 4$ ; $\rho = ZM/(N_A a^3)$ ; contact sur la diagonale de face : $4r = a\sqrt{2}$.

**Addition oxydante et lois de vitesse.** $\mathrm{Pd^0L_n + R{-}X \to R{-}Pd^{II}(X)L_{n-1}}$ (le Pd passe de 0 à +II). Mécanisme dissociatif : $\mathrm{PdL_3 \rightleftharpoons PdL_2 + L}$ puis addition lente sur $\mathrm{PdL_2}$ → $v = kK[\mathrm{PdL_3}][\mathrm{ArX}]/[\mathrm{L}]$ (ordre −1 en L, observé à forte $[\mathrm{L}]$) ; à faible $[\mathrm{L}]$, addition directe sur $\mathrm{PdL_3}$ (ordre 0).

**Modèle d'OM de PdL₂ linéaire (d¹⁰).** Axe z = axe Pd–L. Seule $d_{z^2}$ (a1g) interagit avec φ1 (σ liante ψ7 / antiliante ψ8) ; $d_{xz}$, $d_{yz}$ (symétrie π) et $d_{xy}$, $d_{x^2-y^2}$ restent non liantes (ψ3–ψ6 dégénérées). HO = ψ7. L'approche de R–X dans le plan équatorial met en jeu $d_{xy}$ + $\sigma^*_{\mathrm{C-X}}$ (recouvrement), pas la HO.

## Bilan

**Méthodes à retenir** :

- Chimie organique mécanistique : Wittig (ylure stabilisé → alcène E) ; base non nucléophile (KHMDS) pour former un énolate sans toucher à l'ester ; régiosélectivité d'une addition de Michael = attaque sur le carbone portant le plus grand coefficient de la BV (doc 6) ; LiAlH₄ = donneur de H⁻ (polarité Al–H) ; SN2 pour la C-alkylation, couplage de Negishi (R–ZnCl + R'–I, Pd⁰) pour une liaison C–C propre (Q1.1–Q1.10).
- Chimie verte : principes 1, 2, 8, 9 ; rendement global = produit des rendements ; stéréosélectivité = économie de séparations (Q2.1–Q2.3).
- Stéréochimie : CIP, (R) de l'ester de Roche (+), dextrorotatoire ; aldolisation (équilibre, crotonisation à chaud, 4 stéréoisomères sans contrôle), Zimmerman–Traxler avec un énolate de bore (Q3.1–Q3.9).
- Hydrométallurgie et chimie des solutions : flottation (hydrophobie/hydrophilie), lixiviation acide (E–pH), complexation ($E^\circ(\mathrm{AuCl_4^-/Au}) = 0{,}90$ V), $K^\circ = 10^{45}$ pour la dissolution de l'or par l'eau régale, $K_{sp} = 4s^3$, précipitation de 99 % avec ≈ 4,0 g de $\mathrm{NH_4Cl}$/L, réduction par $\mathrm{N_2H_5^+}$, CFC ($a = 389$ pm, $r = 138$ pm) (Q4.1.1–Q4.1.10).
- Organométallique et OM : addition oxydante $\mathrm{PdL_3 + PhI \to Ph{-}Pd(II)(I)L_2 + L}$ ; loi $v = kK[\mathrm{PdL_3}][\mathrm{ArX}]/[\mathrm{L}]$ (ordre −1 en L à forte $[\mathrm{L}]$, 0 à faible $[\mathrm{L}]$) ; Pd : période 5, groupe 10, exception à Klechkowski ($4d^{10}$) ; ligands σ-donneurs/π-accepteurs ; OM de $\mathrm{PdL_2}$ : $d_{xz}$ non couplée (symétrie), ψ3–ψ6 non liantes, HO = ψ7, interaction R–X via $d_{xy}$ + $\sigma^*_{\mathrm{C-X}}$ (Q4.2.1–Q4.2.11).

**Pré-requis à revoir** : réaction de Wittig et énolates, règles CIP et pouvoir rotatoire, équilibres acido-basiques et redox ($E = E^\circ + 0{,}06/n \log Q$, $\log K^\circ$), produits de solubilité, structures cristallines (CFC), lois de vitesse et pré-équilibre, construction des OM par symétrie.

**Questions classiques transposables** : Q1.4 (choix d'une base non nucléophile), Q1.7 (mécanisme LiAlH₄), Q3.7–Q3.8 (aldolisation : mécanisme et stéréoisomérie), Q3.9 (Zimmerman–Traxler), Q4.1.5 (constante d'équilibre d'une réaction redox), Q4.1.7 (Ksp et précipitation fractionnée), Q4.1.10 (maille CFC), Q4.2.2–Q4.2.3 (loi de vitesse et mécanisme), Q4.2.7–Q4.2.11 (OM par symétrie).

**Limites** : questions appuyées sur des documents images non OCRisés (documents 1, 2, 4, 6, 8, 9, figures 1 et 2) traitées par la méthode, avec les réponses déductibles du texte ; les limites sont détaillées dans la revue.
