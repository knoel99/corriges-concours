# CCINP TPC — Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0d3280ea2fc660a1a1ab66770cd4d7c02a52c154#diff-461c44c6ba3355c9b24c7bae0f8f38fbfc6762d0a8af7f57594ede225e28f748) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2023 (épreuve TPC3C, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants** et **55 questions** :

- **Problème 1 — Synthèse de l'épothilone A (Q1 à Q31)** : chimie organique. Stéréochimie et spectroscopies (Q1–Q4, Q13), synthèse du fragment I thiazolé (Q5–Q16 : réduction, oxydation contrôlée, sel de phosphonium, organomagnésien allylique, dérivatisation de Mosher, pouvoir rotatoire), fragment II par coupure oxydante (Q17–Q19), fragment III par hydrazone chirale de Corey–Enders et greffage sur résine (Q20–Q27), assemblage final (Q28–Q31) ;
- **Problème 2 — Le cyanure de potassium (Q32 à Q55)** : cristallographie et dissolution (Q32–Q33), orbitales moléculaires (Q34–Q35), solutions tampons (Q36–Q38), diagramme E–pH et cinétique (Q39–Q48 : titrage par Ag⁺, ordre 1, loi d'Arrhenius), procédé de cyanuration de l'or (Q49–Q55 : adsorption, Van't Hoff, électrolyse).

**Difficulté et gestion du temps** : 4 h pour 55 questions, soit environ 4 minutes par question en moyenne. Le problème 2 est très calculatoire et largement déductible du texte (Q33, Q37, Q38, Q40, Q45, Q46, Q48, Q55 rapportent vite des points) ; le problème 1 est plus proche de la culture de mécanismes (Q1–Q4, Q9, Q13, Q16, Q19, Q24 sont abordables rapidement). **Questions abordables à ne pas laisser passer** : Q1–Q4 (stéréochimie), Q7, Q9, Q13, Q16, Q17, Q19, Q24, Q32, Q33, Q36, Q38, Q40, Q45, Q46, Q49, Q51, Q55. Ne pas rester bloqué sur une question de mécanisme appuyée sur un schéma : passer à la suivante.

## Problème 1 — Synthèse de l'épothilone A

#### Rappel de cours — stéréochimie et spectroscopies (Partie I)

**Règles CIP** : on classe les quatre substituants d'un carbone asymétrique par numéro atomique décroissant du premier atome ; en cas d'égalité, on progresse vers l'extérieur (une double liaison compte double). Le descripteur est R si 1 → 2 → 3 tourne dans le sens horaire (4e substituant en arrière), S sinon. Pour une double liaison C=C, on compare les deux substituants de chaque carbone : E si les prioritaires sont de part et d'autre, Z sinon. **Stéréoisomères de configuration.** Compter deux possibilités par centre R/S et par double liaison présentant une isomérie E/Z. Vérifier leur indépendance et les éventuelles symétries. **IR** : C=O aldéhyde conjugué ≈ 1 660–1 705 cm⁻¹ (fort), C=C conjugué ≈ 1 620–1 650 cm⁻¹ (faible). **RMN ¹H** : CHO ≈ 9,1–10,3 ppm (singulet pour 7) ; C=C–H ≈ 4,6–7,0 ppm ; ³J trans = 12–18 Hz, ³J cis = 5–12 Hz.

## Partie I — L'épothilone A

### Q1
> [!INDICATION]
> Lire la structure de la figure 2 et repérer chaque groupe fonctionnel entouré : chercher les hétéroatomes (O, N, S) et les insaturations.

> [!INDICATION]
> Pour chaque groupe C=O, examiner les deux autres atomes liés à son carbone. Repérer aussi la taille du petit cycle oxygéné.

#### Solution
Dans l'ordre des numéros de la figure 2, on reconnaît les familles suivantes.

1. **Époxyde** (éther cyclique à trois atomes, entre C12 et C13).
2. **Alcool secondaire** (–OH entouré en C7).
3. **Cétone** (carbonyle en C5).
4. **Ester** (lactone macrocyclique, C1 et O16).
5. **Alcène** (double liaison C=C de la chaîne latérale).

### Q2
> [!INDICATION]
> Appliquer les règles CIP au carbone 7 : classer –OH, –H et les deux carbones voisins C6 et C8.

> [!INDICATION]
> Pour départager C6 et C8, examiner ce qui est lié à chacun (C6 est du côté de la cétone C5=O ; une double liaison C=O compte (O,O,C)).

#### Solution
L'oxygène de –OH est prioritaire et H vient en dernier. En excluant C7, C6 et C8 sont chacun liés à deux carbones et un hydrogène. Pour départager ces deux branches, on compare C5, lié à (O, O, C) en comptant deux fois l'oxygène du carbonyle, à C9, lié à (C, H, H). Les deux méthyles sont équivalents à ce rang.

$$\mathrm{OH} > \mathrm{C6} > \mathrm{C8} > \mathrm{H}$$

Avec H en arrière (figure 2), la séquence 1 → 2 → 3 tourne dans le sens trigonométrique.

$$\boxed{\text{descripteur du C7 : } S}$$

> [!METHODE]
> CIP : en cas d'égalité sur le premier atome, on « dédouble » les liaisons multiples et on compare les atomes suivants ; jamais de comparaison au-delà du premier point de différence.

### Q3
> [!INDICATION]
> Repérer les deux carbones de l'alcène latéral et rétablir l'hydrogène implicite.

> [!INDICATION]
> Classer les substituants à chaque extrémité de la double liaison, puis comparer les positions des deux groupes prioritaires.

#### Solution
Sur le carbone supérieur de l'alcène latéral de la figure 2, le groupe thiazolyle est prioritaire sur H. Sur le carbone inférieur, C15, lié à (O, C, H), est prioritaire sur le méthyle, lié à (H, H, H). Les deux groupes prioritaires se trouvent de part et d'autre de la double liaison.

$$\boxed{\text{descripteur : } E}$$

### Q4
> [!INDICATION]
> Compter les carbones asymétriques sur la structure de la figure 2 (carbone tétraédrique avec 4 substituants distincts).

> [!INDICATION]
> En plus des centres asymétriques, chercher un autre élément stéréogène. Vérifier si une symétrie peut rendre deux configurations identiques.

#### Solution
**a.** Les **7 carbones asymétriques** sont C3, C6, C7, C8, C12, C13 et C15. C4 porte deux méthyles identiques.

**b.** Chacun de ces sept centres admet deux configurations. La double liaison latérale admet indépendamment les configurations E et Z. Aucune symétrie du squelette ne rend deux de ces combinaisons identiques. Il y a donc

$$\boxed{2^7 \times 2 = 256\ \text{stéréoisomères de configuration}}$$

> [!PIEGE]
> La figure montre un seul stéréoisomère. Pour les dénombrer tous, il faut aussi faire varier le descripteur attribué en Q3.

#### Compléments de cours — stéréochimie et spectroscopies

**Règles CIP.** Pour classer les substituants d'un carbone asymétrique, on compare les atomes directement liés par numéro atomique décroissant ; en cas d'égalité, on avance d'un rang (les liaisons multiples sont « dédoublées » : C=O équivaut à C lié à (O,O)). Le descripteur est **R** si, le 4e substituant placé en arrière, la séquence 1 → 2 → 3 tourne dans le sens horaire, **S** sinon (Q2). Pour une double liaison C=C, on applique CIP de chaque côté : **E** si les deux substituants prioritaires sont de part et d'autre, **Z** sinon (Q3). Pour $n$ éléments stéréogènes indépendants à deux configurations chacun, on obtient $2^n$ possibilités avant prise en compte des symétries (Q4).

**Spectroscopie IR (tables du sujet).** O–H alcool : 3 200 – 3 650 cm⁻¹ (large, intense) ; C=O aldéhyde : 1 720 – 1 740 cm⁻¹ ; C=O aldéhyde conjugué : 1 660 – 1 705 cm⁻¹ (intense) ; C=C alcène : 1 645 – 1 675 cm⁻¹ (faible) ; C=C conjugué : 1 620 – 1 650 cm⁻¹ (faible) (Q7).

**RMN ¹H (tables du sujet).** O–H : 1,0 – 6,0 ppm ; –CH–O– : 3,5 – 4,8 ppm ; C=C–H : 4,6 – 7,0 ppm ; CHO : 9,1 – 10,3 ppm. Constantes de couplage des protons éthyléniques : ³J trans = 12 – 18 Hz, ³J cis = 5 – 12 Hz, ²J géminé très faible (Q13).

## Partie II — Synthèse du fragment I

**Rappel de cours** : réduction d'un ester par LiAlH₄ (excès) → alcool primaire ; oxydation ménagée d'un alcool primaire → aldéhyde — l'aldéhyde peut être sur-oxydé en acide, d'où l'intérêt d'un oxydant « contrôlé ». Triphénylphosphine : nucléophile (doublet non liant sur P, VSEPR AX₃E₁, pyramide trigonale) qui attaque les halogénures (SN2) pour donner des sels de phosphonium [R–PPh₃]⁺X⁻. Organomagnésien allylique : apporte un groupe allyle sur le carbone du carbonyle, donnant un alcool homoallylique (vinyle terminal). Dérivatisation de Mosher : les deux énantiomères d'un alcool réagissent avec le même chlorure d'acyle chiral (MTPA-Cl) pour donner deux esters diastéréoisomères, quantifiables en RMN.

### Q5
> [!INDICATION]
> La transformation 1 → 2 réduit un ester ; penser au réducteur fort classique des esters (Q6 montrera que 2 est réoxydé ensuite).

#### Solution
Réactif : **LiAlH₄** dans l'éther anhydre, puis hydrolyse → alcool primaire 2, le (2-méthyl-1,3-thiazol-4-yl)méthanol.

### Q6
> [!INDICATION]
> Comparer les niveaux d'oxydation successifs du carbone portant le groupe –OH dans 2. À quel stade faut-il arrêter la réaction ?

#### Solution
La transformation 2 → 3 est l'**oxydation d'un alcool primaire en aldéhyde**. Elle doit être **contrôlée** car l'aldéhyde 3 est lui-même oxydable. Une oxydation plus poussée donnerait l'**acide carboxylique** correspondant.

### Q7
> [!INDICATION]
> Croiser les intensités avec les intervalles de la table IR. Tenir compte de la conjugaison avec le cycle.

#### Solution
- **1 675 cm⁻¹, forte** : $\nu(\mathrm{C{=}O})$ de l'aldéhyde conjugué au thiazole (1 660 – 1 705 cm⁻¹, intense) ;
- **1 624 cm⁻¹, faible** : $\nu(\mathrm{C{=}C})$ conjuguée du cycle thiazole (1 620 – 1 650 cm⁻¹, faible).

### Q8
> [!INDICATION]
> Repérer les liaisons polarisées de 4 à l'aide des électronégativités. Distinguer les sites susceptibles de subir une addition ou une substitution.

#### Solution
Dans le 2-chloropropanal $\mathrm{CH_3{-}CH(Cl){-}CHO}$ (4), **deux carbones sont électrophiles**. Les électronégativités de O (3,44) et de Cl (3,16) dépassent celle de C (2,55). Le carbone du carbonyle et celui qui porte Cl portent donc chacun une charge partielle positive. C'est le second qui subit la substitution nucléophile du schéma 2.

### Q9
> [!INDICATION]
> Combien d'électrons de valence reste-t-il sur P une fois les trois liaisons P–C formées ?

> [!INDICATION]
> Pour la géométrie VSEPR, distinguer la disposition de tous les doublets de celle des seuls atomes.

#### Solution
**a.** En notant Ph un phényle, le schéma de Lewis s'écrit

$$\mathrm{Ph{-}\overset{\cdot\,\cdot}{P}(Ph){-}Ph}$$

Le phosphore central porte trois liaisons simples P–C et **un doublet non liant**. Son octet est complet et sa charge formelle est nulle.

**b.** AX₃E₁ donne une **pyramide trigonale** (angles légèrement inférieurs à 109,5°).

**c.** Le doublet non liant disponible sur P, peu électronégatif et polarisable, peut former une liaison avec un carbone électrophile. La phosphine est donc **nucléophile**.

### Q10
> [!INDICATION]
> PPh₃ attaque l'halogénure 4 par SN2 : quel groupe part, et quelle est la structure du sel obtenu ?

#### Solution
$$\boxed{\mathrm{[CH_3{-}CH(P^{+}Ph_3){-}CHO]\,Cl^-}}$$

Le phosphore remplace Cl sur le carbone voisin du carbonyle. Il porte désormais quatre liaisons et une charge positive.

### Q11
> [!INDICATION]
> Comparer 7 et le fragment I du schéma 2. Quelle chaîne s'est ajoutée au carbone de l'aldéhyde ?

#### Solution
$$\boxed{\mathrm{CH_2{=}CH{-}CH_2{-}MgX}}$$

C'est un halogénure d'allylmagnésium, par exemple le bromure (X = Br). La chaîne –CH₂–CH=CH₂ correspond aux trois carbones supplémentaires du fragment I.

### Q12
> [!INDICATION]
> Repérer le pôle nucléophile de la liaison C–Mg, puis suivre le doublet π du carbonyle lors de l'addition. Quelle espèce est protonée à l'hydrolyse ?

> [!INDICATION]
> Les deux faces du carbonyle sont-elles équivalentes dans les conditions du schéma 2 ?

#### Solution
**Mécanisme.** On écrit 7 sous la forme R–CHO. Dans le modèle de l'addition nucléophile 1,2, le doublet de la liaison C–Mg forme une liaison avec le carbone du carbonyle et le doublet π de C=O se reporte sur O. L'hydrolyse protone ensuite l'alcoolate.

$$\mathrm{R{-}CHO \xrightarrow{8} R{-}CH(O^-){-}CH_2{-}CH{=}CH_2 \xrightarrow{H_2O} R{-}CH(OH){-}CH_2{-}CH{=}CH_2}$$

**Activité optique.** Les réactifs 7 et 8 et le milieu sont achiraux. Les deux faces du carbonyle plan sont donc attaquées avec la même probabilité. Les deux énantiomères de l'alcool homoallylique se forment en proportions égales et leurs rotations se compensent. Le mélange **racémique est optiquement inactif** ($\alpha = 0$).

> [!PIEGE]
> La présence d'un centre asymétrique dans le produit ne suffit pas pour conclure à l'activité optique du mélange. Il faut connaître les proportions des énantiomères.

### Q13
> [!INDICATION]
> Utiliser les déplacements chimiques puis distinguer les deux protons du méthylène terminal grâce aux constantes de couplage avec leur voisin vinylique.

#### Solution
On reprend les indices de la figure 3. La liaison entre le carbone portant $\mathrm{H^i}$ et celui portant $\mathrm{H^j}$ et $\mathrm{H^k}$ est la double liaison terminale des schémas 2 et 3, mal représentée sur la figure 3.

- **9,57 ppm** correspond à $\mathrm{H^e}$ de l'aldéhyde 7 (9,1–10,3 ppm). Le carbone voisin ne porte aucun hydrogène, d'où le singulet.
- **5,58–5,79 ppm** correspond à $\mathrm{H^i}$ du fragment I. Ce proton éthylénique est couplé aux deux protons du CH₂ terminal et à $\mathrm{H^g}$ et $\mathrm{H^h}$ du CH₂ voisin, d'où le multiplet.
- **5,02 ppm** correspond à $\mathrm{H^j}$, **trans** à $\mathrm{H^i}$ (17,1 Hz dans l'intervalle 12–18 Hz).
- **4,97 ppm** correspond à $\mathrm{H^k}$, **cis** à $\mathrm{H^i}$ (10,3 Hz dans l'intervalle 5–12 Hz).

Les trois derniers signaux se situent dans la zone éthylénique (4,6–7,0 ppm). Le couplage géminé entre les deux protons terminaux est négligeable, d'où les deux doublets. Les deux énantiomères donnent les mêmes signaux dans le solvant achiral. Les intégrales du singulet de 7 et du multiplet du produit, correspondant chacune à un proton, permettent de suivre la conversion par le rapport $I_i/(I_i+I_{e,7})$.

### Q14
> [!INDICATION]
> Identifier l'oxygène du fragment I qui se lie au groupe acyle. Quels centres stéréogènes sont conservés et quel est le rôle de la pyridine ?

#### Solution
On note Th le groupe 2-méthylthiazol-4-yle. L'**ester de Mosher 10a** a pour structure

$$\boxed{\mathrm{Th{-}CH{=}C(CH_3){-}CH[O{-}CO{-}C(OMe)(CF_3)Ph]{-}CH_2{-}CH{=}CH_2}}$$

La double liaison conjuguée reste E. Les deux centres stéréogènes gardent les dispositions spatiales du schéma 3. Sur le fragment I, la liaison au carbone vinylique substitué reste en avant et H en arrière. Sur la partie issue de 9, OMe reste en avant et CF₃ en arrière.

On écrit le fragment I R–OH et 9 A–COCl. Le doublet de l'oxygène alcoolique attaque le carbone du carbonyle dont le doublet π se reporte sur l'oxygène. On obtient l'intermédiaire tétraédrique $\mathrm{A{-}C(O^-)(Cl){-}O^+(H)R}$. Le carbonyle se reforme avec départ de Cl⁻. La pyridine déprotone l'ester protoné, ce qui donne 10a et du chlorure de pyridinium.

### Q15
> [!INDICATION]
> 10a et 10b proviennent d'énantiomères + d'un auxiliaire chiral identique : quelle relation d'isomérie ?

> [!INDICATION]
> Pourquoi la RMN ¹H permet-elle de les quantifier (réaction quantitative avec 9) ?

#### Solution
$$\boxed{10a \text{ et } 10b \text{ : diastéréoisomères}}$$

Seul le centre provenant de l'alcool est inversé, celui de 9 est commun aux deux esters. La réaction étant quantitative, les proportions de 10a et 10b sont celles des énantiomères de départ. Les deux diastéréoisomères peuvent donner des signaux RMN ¹H distincts. Il suffit de comparer les intégrales de deux signaux résolus représentant le même nombre de protons.

### Q16
> [!INDICATION]
> Le pouvoir rotatoire d'un mélange d'énantiomères est proportionnel à l'excès énantiomérique : calculer e.e. = 0,985 − 0,015, puis [α] du mélange (α = [α]·l·c) et diviser.

#### Solution
L'excès énantiomérique vaut $0{,}985-0{,}015=0{,}970$. D'après la loi de Biot, les contributions des deux énantiomères sont de signes opposés et s'ajoutent. Le pouvoir rotatoire spécifique du mélange vaut donc 0,970 fois celui du fragment I pur. Avec $l = 1$ dm et $c = 1{,}0$ g·mL⁻¹, on obtient

$$[\alpha]_{D}^{22}(\text{mélange}) = \frac{-20{,}2}{1\times 1{,}0} = -20{,}2\ {}^\circ\mathrm{\cdot mL\cdot g^{-1}\cdot dm^{-1}}$$

$$\boxed{[\alpha]_{D}^{22}(\text{fragment I}) = \frac{-20{,}2}{0{,}970} \approx -20{,}8\ {}^\circ\mathrm{\cdot mL\cdot g^{-1}\cdot dm^{-1}}}$$

#### Compléments de cours — réductions, oxydations, réactifs organométalliques, Mosher

**Réduction des esters.** LiAlH₄ en excès réduit les esters jusqu'à l'alcool primaire après hydrolyse (Q5). **Oxydation ménagée des alcools.** Pour passer d'un alcool primaire à un aldéhyde, il faut éviter l'oxydation ultérieure de l'aldéhyde en acide carboxylique (Q6).

**Sels de phosphonium et Wittig.** PPh₃ (nucléophile, AX₃E₁, pyramide trigonale) attaque un halogénure par SN2 → sel de phosphonium [R–PPh₃]⁺X⁻ (Q9–Q10) ; dans le schéma 2, le proton du carbone entre le phosphonium et le carbonyle est assez acide pour être arraché par Et₃N, ce qui donne l'ylure 6. **Organomagnésiens.** L'allylmagnésien s'additionne sur 7 et fournit après hydrolyse un alcool homoallylique, racémique dans ces conditions achirales (Q11–Q12). **Dérivatisation de Mosher.** Un alcool énantiomériquement enrichi + MTPA-Cl (chlorure d'acyle chiral, pyridine) → esters diastéréoisomères (Q14–Q15), quantifiables par intégration de leurs signaux RMN distincts. **Pouvoir rotatoire.** $\alpha = [\alpha]\,l\,c$ ; pour un mélange d'énantiomères, $\alpha$ est proportionnel à l'excès énantiomérique e.e. = |x₁ − x₂|, d'où $[\alpha]$ de l'énantiomère majoritaire = $[\alpha]_{\text{mélange}}$/e.e. (Q16).

## Partie III — Synthèse du fragment II

**Rappel de cours** : chimiosélectivité — un réactif nucléophile attaque préférentiellement le carbonyle le plus électrophile (aldéhyde > cétone, à encombrement égal). Lors de la coupure oxydante du schéma 4, les deux carbones de l'alcène deviennent des carbones de groupes carbonyle.

### Q17
> [!INDICATION]
> 11 contient deux carbonyles (aldéhyde et cétone) : lequel est le plus électrophile (effets électroniques et stériques) ?

#### Solution
L'**aldéhyde** est plus électrophile que la cétone (un seul alkyle donneur, moins encombré, δ+ plus fort) : l'allylborane s'additionne chimiosélectivement sur CHO → 12 (alcool homoallylique, cétone intacte).

### Q18
> [!INDICATION]
> Suivre le groupe –OH de 12 jusqu'au fragment II. Quelles transformations ultérieures pourraient le faire réagir ?

#### Solution
La silylation **protège l'alcool secondaire** de 12 sous forme d'éther de silyle (–O–SiMe₂tBu, noté –OTBS). On évite ainsi son oxydation lors des étapes suivantes et sa déprotonation par la base en Q28.

### Q19
> [!INDICATION]
> Repérer où se retrouvent les deux carbones de la double liaison terminale de 14. Équilibrer la demi-équation avec H₂O, H⁺ et des électrons.

#### Solution
Dans le schéma 4, la rupture de la liaison entre les deux carbones de l'alcène terminal donne l'aldéhyde R–CHO (15) et le méthanal HCHO (16).

$$\mathrm{R{-}CH{=}CH_2 + 2\,H_2O \rightarrow R{-}CHO + HCHO + 4\,H^+ + 4\,e^-}$$

Chacun des deux carbones augmente son nombre d'oxydation de deux unités. La libération de quatre électrons justifie le terme **coupure oxydante**.

#### Compléments de cours — chimiosélectivité, coupure oxydante, protection

**Chimiosélectivité carbonyle.** Un nucléophile (organomagnésien, allylborane) attaque préférentiellement le carbonyle le plus électrophile : aldéhyde > cétone (un seul groupe alkyle donneur, encombrement moindre, δ+ plus fort) — d'où l'addition sélective sur l'aldéhyde du β-cétoaldéhyde (Q17). **Coupure oxydante.** La transformation de C=C en deux groupes carbonyle correspond à une perte totale de quatre électrons (Q19). **Protection d'un alcool.** L'éther de silyle protège l'alcool pendant les oxydations du schéma 4. On peut le cliver par les ions fluorure en présence d'eau (document 2).

## Partie IV — Synthèse du fragment III

**Rappel de cours** : méthode de Corey–Enders — hydrazone chirale (SAMP) d'un carbonyle, déprotonation par LDA, alkylation de l'azaénolate E puis ozonolyse régénérant le carbonyle. NaBH₄ réduit un aldéhyde en alcool primaire. En CCM sur silice, l'alcool est plus retenu que l'aldéhyde (liaisons hydrogène). Protections orthogonales : éther de benzyle (coupé par H₂/métal) et éther de silyle (coupé par F⁻/H₂O).

### Q20
> [!INDICATION]
> Distinguer, au carbone α de 17, le groupe déjà présent dans l'aldéhyde et celui qu'apporte l'électrophile. Dans le document 1, lequel des deux groupes $\mathrm{R^1}$ et $\mathrm{R^3}$ pointe vers l'observateur ?

#### Solution
Il faut associer **A, E et C**. On note Bn le benzyle et R le groupe $\mathrm{{-}(CH_2)_4{-}OBn}$. On écrit la SAMP **E** sous la forme $\mathrm{H_2N{-}N^*}$, où $\mathrm{N^*}$ représente l'azote du cycle avec le reste de l'auxiliaire chiral.

1. À 60 °C, le propanal **A** se condense avec **E** en éliminant de l'eau. L'hydrazone est $\mathrm{CH_3{-}CH_2{-}CH{=}N{-}N^*}$.
2. Le diisopropylamidure de lithium (LDA) arrache un proton en α dans le THF à 0 °C. On obtient l'azaénolate $(E)\text{-}\mathrm{CH_3{-}CH{=}CH{-}N^-{-}N^*}$ associé à Li⁺.
3. Entre −100 et 0 °C, le carbone α de l'azaénolate attaque le carbone lié à l'iode dans **C** (I–R) par substitution nucléophile. On obtient l'hydrazone alkylée $\mathrm{CH_3{-}CH(R){-}CH{=}N{-}N^*}$.
4. L'ozonolyse (O₃ dans CH₂Cl₂ à −78 °C) régénère la SAMP et l'aldéhyde **17**, $\mathrm{OHC{-}CH(CH_3){-}(CH_2)_4{-}OBn}$.

Dans le document 1, on a $\mathrm{R^2=H}$, $\mathrm{R^1=Me}$ et $\mathrm{R^3=R}$. Dans les deux hydrazones, la chaîne carbonée et l'auxiliaire sont de part et d'autre de la liaison C=N. Sur le dessin de l'hydrazone alkylée, la chaîne R vient vers l'observateur. En tournant autour de la liaison entre le carbone α et le carbone du groupe CHO, on place R dans le plan à droite et Me en arrière, comme sur le schéma 5. Le choix B et D intervertirait les rôles de Me et R et donnerait la configuration opposée.

### Q21
> [!INDICATION]
> Suivre le doublet de la liaison B–H puis celui de la liaison π du carbonyle. Combien d'hydrogènes le carbone réduit porte-t-il dans 18 ?

#### Solution
Dans le modèle du transfert d'hydrure, le doublet d'une liaison B–H de BH₄⁻ forme une liaison C–H avec le carbone de l'**aldéhyde** 17. Le doublet π du carbonyle se reporte sur O. L'alcoolate capte ensuite un proton du méthanol.

$$\mathrm{R'{-}CHO \xrightarrow{BH_4^-} R'{-}CH_2O^- \xrightarrow{MeOH} R'{-}CH_2OH}$$

On obtient l'**alcool primaire 18**. Le carbone réduit porte deux H, donc aucun centre asymétrique n'est créé. La configuration du carbone voisin est conservée.

### Q22
> [!INDICATION]
> Repérer la hauteur du témoin pur, puis comparer la rétention de l'aldéhyde et de l'alcool sur la silice polaire.

#### Solution
La **tache haute** ($R_f \approx 0{,}55$) correspond à l'aldéhyde **17**, seul composé du dépôt 1. La **tache basse** ($R_f \approx 0{,}24$) correspond à l'alcool **18**. Son groupe –OH forme des liaisons hydrogène avec la silice polaire, qui le retient davantage dans l'éluant hexane/éther (3:2).

Le dépôt 2 superpose le témoin 17 et le prélèvement. La tache haute y reste donc visible à tous les instants. Dans le dépôt 3, qui ne contient que le prélèvement, la tache haute s'atténue tandis que la tache basse s'intensifie.

### Q23
> [!INDICATION]
> Comparer le dépôt 3 aux quatre instants. À partir de quand n'observe-t-on plus d'évolution notable ?

#### Solution
À 10 min, la tache de 17 est encore nette dans le dépôt 3. À 15 min, il n'en reste qu'un point infime, identique à celui observé à 20 min (figure 5). La transformation peut donc être considérée comme **pratiquement totale dès 15 min**, dans la limite de détection de la CCM.

### Q24
> [!INDICATION]
> Document 2 : quelles conditions coupent un éther de benzyle, lesquelles un éther de silyle ? Si l'on débenzylait d'abord, combien d'alcools libres aurait-on avant la silylation ?

#### Solution
Ordre : **d'abord silylation** de l'OH libre de 18 (TBSCl/imidazole), **puis débenzylation** (H₂, Pd/C) → 19. Justification : protections **orthogonales** (H₂/métal ne coupe pas le silyle ; F⁻ ne coupe pas le benzyle), et la silylation après débenzylation serait non sélective (deux OH libres).

#### Compléments de cours — Corey–Enders, réduction, CCM, protections orthogonales

**Hydrazones chirales de Corey–Enders (document 1).** L'auxiliaire chiral contrôle la face de l'azaénolate qui réagit. Il faut choisir l'électrophile en tenant compte de la configuration visée (Q20). **Réduction par NaBH₄.** La réduction de –CHO en –CH₂OH conserve le centre asymétrique voisin (Q21). **CCM.** Sur silice, l'alcool migre moins que l'aldéhyde. Les deux composés portent le même groupe benzyle et absorbent à 254 nm. Les taches apparaissent sombres sur le fond fluorescent (Q22–Q23). **Protections orthogonales (document 2).** Éther de benzyle : coupé par H₂/métal de transition. Éther de silyle : coupé par F⁻/H₂O. Chaque déprotection laisse l'autre intacte, mais l'ordre compte pour la sélectivité (Q24).

### Q25
> [!INDICATION]
> Repérer les deux fonctions identiques de 21. Comparer les pKa des couples ROH/RO⁻ et H₂/H⁻ et tenir compte de la quantité de NaH.

#### Solution
Le butane-1,4-diol 21 est symétrique. Avec un équivalent de NaH, l'ion hydrure prélève le proton de l'un des deux groupes –OH. L'acide formé, H₂ (pKa 35), est beaucoup plus faible que l'alcool (pKa 16 à 18).

$$\mathrm{HO{-}(CH_2)_4{-}OH + NaH \longrightarrow HO{-}(CH_2)_4{-}O^-\,Na^+ + H_2(g)}$$

**[22]** est le **monoalcoolate de sodium** et le gaz dégagé est le **dihydrogène**.

### Q26
> [!INDICATION]
> Repérer le carbone lié au chlore sur le support et le doublet nucléophile de [22]. S'inspirer de la formation d'un éther de benzyle dans le document 2.

#### Solution
On note P le support de polystyrène. Le doublet de l'oxygène chargé négativement de [22] attaque le carbone du groupe P–CH₂–Cl, à l'opposé du chlore. Simultanément, le doublet de la liaison C–Cl part sur Cl. Cette **substitution nucléophile bimoléculaire** forme un éther.

$$\mathrm{P{-}CH_2Cl + {}^-O{-}(CH_2)_4{-}OH \longrightarrow P{-}CH_2{-}O{-}(CH_2)_4{-}OH + Cl^-}$$

Après hydrolyse, **23** porte un groupe –OH libre à l'extrémité de la chaîne. La résine reste intacte.

### Q27
> [!INDICATION]
> Comparer les groupes partants HO⁻ et tosylate. Sur quel atome l'ion iodure peut-il ensuite attaquer ?

#### Solution
Le départ de HO⁻, base forte, est défavorable. TsCl transforme l'alcool de 23 en **tosylate** $\mathrm{P{-}CH_2{-}O{-}(CH_2)_4{-}OTs}$. La triéthylamine capte le proton libéré. L'ion tosylate est un bon groupe partant car sa charge est délocalisée sur les oxygènes.

L'ion iodure de NaI attaque alors le carbone primaire portant –OTs par un mécanisme $\mathrm{S_N2}$. On obtient **24**, $\mathrm{P{-}CH_2{-}O{-}(CH_2)_4{-}I}$, toujours fixé à la résine.

## Partie V — Accès à l'épothilone A

**Rappel de cours.** Avant une aldolisation, repérer les sites susceptibles de réagir avec la base. Pour la suite, comparer les groupes caractéristiques présents de part et d'autre de chaque flèche et suivre l'origine des atomes de la nouvelle liaison.

### Q28
> [!INDICATION]
> Identifier le fragment traité par le LDA. Quel proton est le plus acide ? Lequel des deux carbones en α de la cétone porte des hydrogènes ?

#### Solution
Le **fragment II** contient un acide carboxylique (pKa de 3 à 5) et une cétone. Le premier équivalent de LDA forme le carboxylate. Le second arrache un proton du CH₂ du groupe éthyle, en α de la cétone (pKa voisin de 22). De l'autre côté, le carbone quaternaire ne porte aucun H. Ces deux déprotonations sont favorables car le pKa de l'acide conjugué du LDA, la diisopropylamine, vaut 36.

L'énolate **[25]** est donc un dianion associé à deux ions lithium. La configuration du carbone portant –OTBS est conservée.

$$\boxed{\mathrm{CH_3{-}CH{=}C(O^-){-}C(CH_3)_2{-}CH(OTBS){-}CH_2{-}CO_2^-}\quad+\quad 2\,\mathrm{Li^+}}$$

### Q29
> [!INDICATION]
> Écrire la forme mésomère carbonée de l'énolate [25]. Repérer l'électrophile du fragment III et les deux sites à protoner lors de l'hydrolyse acide.

#### Solution
On écrit le fragment III R–CHO et on note A le groupe $\mathrm{{-}C(CH_3)_2{-}CH(OTBS){-}CH_2{-}CO_2^-}$. La forme mésomère $\mathrm{CH_3{-}CH^-{-}C({=}O){-}A}$ de [25] fait apparaître le carbone nucléophile.

Lors de l'**aldolisation croisée**, son doublet attaque le carbone du groupe –CHO du fragment III. Le doublet π de C=O se déplace sur O. On obtient l'alcoolate $\mathrm{R{-}CH(O^-){-}CH(CH_3){-}C({=}O){-}A}$. L'hydrolyse acide protone l'alcoolate et le carboxylate, donnant la β-hydroxycétone **26**.

$$\mathrm{R{-}CH(OH){-}CH(CH_3){-}C({=}O){-}C(CH_3)_2{-}CH(OTBS){-}CH_2{-}CO_2H}$$

### Q30
> [!INDICATION]
> Retrouver dans 27 les deux partenaires de la nouvelle liaison C–O. D'où vient l'oxygène lié au carbone du fragment I ?

> [!INDICATION]
> Écrire le quotient de réaction de l'estérification. Sur quelles quantités peut-on agir pour déplacer l'équilibre ?

#### Solution
**a.** Le groupe carboxyle de 26 (R–COOH) réagit avec le groupe alcool du **fragment I** (R′–OH). L'alcool encombré de 26 reste intact. On peut proposer une **estérification intermoléculaire** sous catalyse acide douce, compatible avec l'éther de silyle.

1. La protonation de l'oxygène du carbonyle rend son carbone plus électrophile.
2. L'oxygène de R′–OH attaque ce carbone et les électrons π se reportent sur O. L'intermédiaire est $\mathrm{R{-}C(OH)_2{-}O^+(H)R'}$.
3. Des transferts de proton donnent $\mathrm{R{-}C(OH)(OH_2^+){-}OR'}$. Le carbonyle se reforme avec départ d'eau.
4. La déprotonation de l'ester protoné régénère le catalyseur et donne **27**, $\mathrm{R{-}C({=}O){-}OR'}$.

**b.** Cette estérification est réversible. Un **excès de fragment I** ou l'**élimination de l'eau** au fur et à mesure de sa formation, par exemple sur tamis moléculaire, déplace l'équilibre vers 27.

### Q31
> [!INDICATION]
> Comparer C12 et C13 dans les deux structures du schéma 8. Quel type de réactif transfère un atome d'oxygène à un alcène ?

#### Solution
On peut utiliser un **peroxyacide**, par exemple l'**acide méta-chloroperbenzoïque** (mCPBA). La transformation recherchée est l'**époxydation de la liaison C12=C13** du macrocycle de 28. Le peroxyacide transfère un atome d'oxygène à l'alcène pour former le cycle à trois atomes. La double liaison latérale conjuguée au thiazole doit être préservée.

> [!METHODE]
> Pour identifier une transformation sur un polyène, comparer chaque double liaison du substrat à la liaison correspondante du produit.

#### Compléments de cours — synthèse sur résine, aldolisation, estérification et époxydation

**Support solide.** La formation d'un éther fixe le diol à la résine par une extrémité. L'autre reste accessible pour la suite (Q25–Q27). **Acidité et LDA.** Le premier équivalent neutralise l'acide carboxylique. Le second permet l'énolisation de la cétone (Q28). **Aldolisation.** Le carbone nucléophile de l'énolate réagit avec le carbone de l'aldéhyde du fragment III (Q29). **Estérification.** Le catalyseur accélère la réaction sans changer sa constante d'équilibre. Retirer l'eau favorise la formation de l'ester (Q30). **Époxydation.** Un peroxyacide transforme une double liaison en cycle oxygéné à trois atomes (Q31).

## Problème 2 — Le cyanure de potassium

#### Rappel de cours — cristallographie, solutions, thermochimie (Partie I)

**Maille CFC (type NaCl)** : anions aux nœuds d'un réseau CFC + cations dans tous les sites octaédriques (centre + milieux d'arêtes) ; Z = 4. **Produit de solubilité** : $K_s = (s/c^\circ)^2$ pour un sel 1:1 dans le modèle idéal sans réaction secondaire ni ion commun. **Tampon** : couple acide/base conjugué, pH = pKa + log([A⁻]/[HA]), capacité maximale à pH = pKa. **Diagramme E–pH** : à la frontière entre deux espèces dissoutes, leurs concentrations sont égales ; droite de Nernst $E = E^{\circ} + \frac{0{,}06}{n}\log(\dots)$. **Cinétique** : loi de vitesse $v = kC^a$, lois intégrées (ordre 1 : $\ln C = \ln C_0 - kt$), Arrhenius $\ln k = \ln A - E_a/(RT)$.

## Partie I — Structure et synthèse du cyanure de potassium

### Q32
> [!INDICATION]
> Représenter les trois plans parallèles à une face aux cotes 0, 1/2 et 1 en unités du paramètre de maille. Quelle fraction de chaque ion appartient à la maille ?

#### Solution
**Maille de type NaCl.** Coupes parallèles à une face, en coordonnées réduites. La ligne et la colonne centrales correspondent à la coordonnée 1/2.

```text
   z = 0          z = 1/2          z = 1
  A──B──A         B──A──B         A──B──A
  │  │  │         │  │  │         │  │  │
  B──A──B         A──B──A         B──A──B
  │  │  │         │  │  │         │  │  │
  A──B──A         B──A──B         A──B──A

  A = CN⁻         B = K⁺
```

- Les ions CN⁻ occupent les huit sommets et les six centres des faces, soit $8\times 1/8+6\times 1/2=4$ anions par maille.
- Les ions K⁺ occupent les douze milieux des arêtes et le centre du cube, soit $12\times 1/4+1=4$ cations par maille.

La maille contient 4 motifs : stœchiométrie **KCN** (Z = 4).

### Q33
> [!INDICATION]
> Écrire l'équilibre de dissolution et exprimer le produit de solubilité en fonction de la solubilité molaire. Vérifier le signe de pKs.

> [!INDICATION]
> Pour b : CN⁻ est la base conjuguée de HCN (pKa ≈ 9,2) ; écrire CN⁻ + H₂O ⇌ HCN + HO⁻ et conclure sur le déplacement de l'équilibre de dissolution.

#### Solution
**a.** KCN(s) ⇌ K⁺(aq) + CN⁻(aq). En négligeant la basicité de CN⁻, les deux concentrations valent $s$. Dans le modèle idéal, $K_s=(s/c^\circ)^2$ avec $c^\circ=1\ \mathrm{mol\cdot L^{-1}}$.

$$K_s=10^{-pK_s}=10^{2{,}08}$$

$$\boxed{s=c^\circ\sqrt{K_s}\approx 11\ \mathrm{mol\cdot L^{-1}}}$$

Cela correspond à environ 714 g·L⁻¹. KCN est **très soluble**, comme l'indique l'énoncé. À cette concentration, l'assimilation des activités aux concentrations réduites est une approximation grossière.

**b.** La réaction CN⁻ + H₂O ⇌ HCN + HO⁻ diminue la concentration en CN⁻ libre à quantité dissoute donnée. Pour rétablir le produit de solubilité, davantage de solide se dissout. **La basicité augmente donc la solubilité** à modèle d'activités inchangé.

### Q34
> [!INDICATION]
> Distinguer O.M. σ (densité sur l'axe C–N) et π (plan nodal contenant l'axe) ; liant = pas de nœud entre C et N, antiliant = nœud entre C et N. Relier chaque surface de la figure 7 aux niveaux ϕ1–ϕ8 de la figure 6.

#### Solution
Les orbitales σ ont une symétrie de révolution autour de C–N (axe z). Les orbitales π ont un plan nodal contenant cet axe. Un nœud supplémentaire entre les noyaux caractérise les combinaisons antiliantes. Les surfaces a et f font apparaître les lobes suivant x. Dans d et b, les lobes suivant y se superposent partiellement en projection.

| Surface (figure 7) | Niveau (figure 6) | Type | Caractère |
|---|---|---|---|
| a | $\phi_6$ | $\pi_x^*$ | antiliant |
| b | $\phi_4$ | $\pi_y$ | liant |
| c | $\phi_1$ | $\sigma$ | liant |
| d | $\phi_7$ | $\pi_y^*$ | antiliant |
| e | $\phi_8$ | $\sigma^*$ | antiliant |
| f | $\phi_3$ | $\pi_x$ | liant |

La surface c entoure les deux noyaux sans nœud intermédiaire. Dans e, les lobes axiaux qui se font face sont de signes opposés. Les niveaux $\phi_3,\phi_4$ d'une part, $\phi_6,\phi_7$ d'autre part, sont dégénérés. La numérotation peut être permutée au sein de chaque paire.

### Q35
> [!INDICATION]
> Retrouver les configurations électroniques de valence des deux atomes. Tenir compte de la charge de l'ion avant de remplir les niveaux de la figure 6.

#### Solution
Le carbone apporte 4 électrons de valence, l'azote 5 et la charge négative 1, soit 10 au total. Par ordre d'énergie croissante, on place deux électrons de spins opposés dans chacune des cinq orbitales les plus basses de la figure 6.

$$(\phi_1)^2\,(\phi_2)^2\,(\phi_3)^2\,(\phi_4)^2\,(\phi_5)^2$$

8 électrons liants, 2 antiliants → ordre de liaison $(8-2)/2 = 3$ ; ion **diamagnétique** (tous les électrons sont appariés).

### Q36
> [!INDICATION]
> Quelles sont les propriétés caractéristiques d'un tampon (variation de pH, dilution) ? De quoi est-il constitué ? Où est la capacité maximale ?

#### Solution
Solution dont le **pH varie peu** par ajout modéré d'acide/base ou dilution ; constituée d'un **couple acide/base conjugué** en concentrations voisines ; zone efficace pH ≈ pKa ± 1 ; capacité maximale à pH = pKa.

### Q37
> [!INDICATION]
> Choisir le couple dont le pKa est le plus proche du pH recherché, puis calculer le rapport base/acide. Préciser les espèces prises en compte dans la concentration totale avant de calculer les masses.

#### Solution
Couple **HPO₄²⁻/PO₄³⁻** (pKa₃ = 12,3, le plus proche) :

$$\frac{[\mathrm{PO_4^{3-}}]}{[\mathrm{HPO_4^{2-}}]} = 10^{12{,}0-12{,}3} = 10^{-0{,}3} \approx 0{,}50$$

**Convention usuelle du tampon.** On prend pour concentration totale celle des espèces phosphatées. À ce pH, les deux formes plus protonées sont négligeables (pKa₂ = 7,2). En posant $r=10^{-0{,}3}$, on obtient, en mol·L⁻¹,

$$a=[\mathrm{HPO_4^{2-}}]=\frac{1{,}0}{1+r}\approx 0{,}666$$

$$b=[\mathrm{PO_4^{3-}}]=ra\approx 0{,}334$$

En assimilant les concentrations introduites aux concentrations d'équilibre, on trouve pour 1,0 L de tampon environ **95 g de Na₂HPO₄** et **55 g de Na₃PO₄** (masses molaires respectives 142 et 164 g·mol⁻¹).

Pour affiner ce calcul dans le modèle idéal, on tient compte de l'hydrolyse de PO₄³⁻ en HPO₄²⁻ et HO⁻. À pH 12,0, $h=[\mathrm{HO^-}]=0{,}010\ \mathrm{mol\cdot L^{-1}}$. Il faut donc introduire les deux sels aux concentrations respectives $a-h$ et $b+h$, soit **93,2 g et 56,4 g** pour 1,0 L.

**Si l'on compte tous les ions dissous**, l'électroneutralité donne $[\mathrm{Na^+}]=2a+3b+h$. La somme des concentrations devient alors

$$1{,}0=(3+4r)a+2h$$

On obtient $a\simeq 0{,}196$ et $b\simeq 0{,}098$ en mol·L⁻¹. Les mêmes bilans donnent dans cette convention **26,4 g de Na₂HPO₄ et 17,7 g de Na₃PO₄**.

**Protocole.** Peser les deux sels anhydres pour la convention retenue, les dissoudre dans environ 800 mL d'eau distillée et transvaser quantitativement dans une fiole jaugée de 1,0 L. Y ajouter les eaux de rinçage, compléter au trait et homogénéiser. Vérifier le pH au pH-mètre étalonné, car les activités peuvent s'écarter des concentrations réduites.

### Q38
> [!INDICATION]
> Calculer M(KCN) avec la table des masses molaires (K 39,1 ; C 12,0 ; N 14,0), puis n pour 1,00 kg, puis $V_a = n/C_a$ (réaction quantitative 1:1).

#### Solution
La masse molaire de KCN est $M = 65{,}1$ g·mol⁻¹. La stœchiométrie est de un pour un, donc la quantité d'acide requise vaut celle du sel.

$$n(\mathrm{KCN}) = \frac{1000}{65{,}1} \approx 15{,}4\ \mathrm{mol}$$

$$\boxed{V_a = \frac{15{,}4}{1{,}75} \approx 8{,}8\ \mathrm{L}}$$

### Q39
> [!INDICATION]
> Repérer les frontières verticales de la figure 8. Que devient la relation entre pH et pKa lorsque les concentrations des deux formes sont égales ?

#### Solution
Aux frontières verticales, les concentrations des deux formes conjuguées sont égales, donc pH = pKa. On lit sur la figure 8 **pKa ≈ 3,7 pour HOCN/OCN⁻** et **pKa ≈ 9,2 pour HCN/CN⁻**.

### Q40
> [!INDICATION]
> À pH = 12,0, écrire le rapport [CN⁻]/[HCN] avec la loi de Henderson–Hasselbalch (pKa ≈ 9,2) et conclure sur le caractère quantitatif.

#### Solution
$$\frac{[\mathrm{CN^-}]}{[\mathrm{HCN}]} = 10^{12{,}0-9{,}2} = 10^{2{,}8} \approx 6{,}3\times10^{2} \gg 1$$

Plus de 99,8 % de HCN est en CN⁻ → transformation **quantitative** à pH 12,0.

### Q41
> [!INDICATION]
> Écrire la demi-équation puis la relation de Nernst. À quel pH peut-on lire un point du segment séparant directement les deux anions ?

#### Solution
Le couple CNO⁻/CN⁻ correspond à la demi-équation CNO⁻ + 2 H⁺ + 2 e⁻ ⇌ CN⁻ + H₂O. À la frontière, les deux anions ont des concentrations égales. La relation de Nernst se réduit donc, en volts, à

$$E = E^{\circ} - 0{,}06\,\mathrm{pH}$$

Sur le segment séparant les deux anions, on lit $E \simeq -0{,}72\ \mathrm{V}$ à pH 10. Il faut extrapoler ce segment jusqu'à pH 0, car à ce pH les espèces prédominantes sont protonées.

$$\boxed{E^\circ(\mathrm{CNO^-}/\mathrm{CN^-}) \simeq (-0{,}72+0{,}06\times 10)\ \mathrm{V} = -0{,}12\ \mathrm{V}}$$

### Q42
> [!INDICATION]
> En milieu basique désaéré, comparer sur la figure 8 la position de la droite de l'eau (H₂O/H₂, pointillés) et celle de la frontière CNO⁻/CN⁻ : qui oxyde qui ?

> [!INDICATION]
> Écrire les deux demi-équations (oxydation de CN⁻ en milieu basique ; réduction de l'eau) puis la constante d'équilibre à partir de la f.e.m. (2 e⁻, 0,06 V).

#### Solution
**a.** En milieu basique désaéré, on compare la frontière CNO⁻/CN⁻ à celle du couple H₂O/H₂. À pH 10, cette dernière se situe à −0,60 V, au-dessus de la première (−0,72 V). Les deux droites sont parallèles. Les domaines de stabilité de l'eau et de CN⁻ sont donc disjoints dans cette zone et **l'eau peut oxyder CN⁻** même en l'absence de dioxygène.

**b.** En milieu basique, les demi-équations sont

$$\mathrm{CN^- + 2\,HO^- \rightarrow CNO^- + H_2O + 2\,e^-}$$

$$\mathrm{2\,H_2O + 2\,e^- \rightarrow H_2 + 2\,HO^-}$$

$$\boxed{\mathrm{CN^- + H_2O \rightarrow CNO^- + H_2}}$$

Le pH disparaît du bilan. Pour la réaction écrite, la différence des potentiels standard vaut $0-(-0{,}12)=+0{,}12\ \mathrm{V}$ (Q41). Avec deux électrons échangés, on obtient à 298 K

$$\log_{10} K^\circ \simeq \frac{2\times 0{,}12}{0{,}06}=4$$

$$\boxed{K^\circ \simeq 10^4}$$

La lecture graphique ne permet de donner qu'un ordre de grandeur.

**Conclusion** : très favorable thermodynamiquement (K° ≫ 1) mais **lente** cinétiquement.

### Q43
> [!INDICATION]
> Comment conserver la composition du prélèvement entre l'instant choisi et le titrage ? Quel ion de l'électrode de référence pourrait aussi réagir avec le titrant ?

#### Solution
Le prélèvement doit représenter le milieu à l'instant choisi. On maintient le milieu réactionnel homogène, thermostaté et à l'abri de l'air. On effectue rapidement le prélèvement, puis une **trempe** par refroidissement immédiat pour ralentir la réaction de Q42 pendant le titrage. Une dilution éventuelle du prélèvement ne change pas la quantité de matière à titrer si l'on dose la totalité.

On maintient le milieu basique et désaéré. On isole l'électrode au calomel saturé par une allonge contenant un électrolyte inerte, par exemple du nitrate de potassium. Cela évite l'apport d'ions chlorure susceptibles de précipiter avec Ag⁺ et de perturber le titrage.

### Q44
> [!INDICATION]
> Quelle grandeur doit rester constante pour que les variations de la tension mesurée traduisent uniquement celles du potentiel de l'électrode d'argent ?

#### Solution
L'ECS est l'**électrode de référence** : potentiel **fixe et reproductible** (≈ +0,24 V/ESH) ; elle ferme le circuit et sert de référence de potentiel pour l'électrode d'argent indicatrice, sans être polarisée (voltmètre à haute impédance, courant nul).

### Q45
> [!INDICATION]
> Identifier le complexe formé en excès de ligand. Pour la seconde réaction, combiner sa dissociation et la précipitation du sel d'argent en tenant compte des coefficients stœchiométriques.

#### Solution
$$\mathrm{Ag^+ + 2\,CN^- \rightarrow [Ag(CN)_2]^-}$$

$$K_1 = \beta_2 = 10^{21{,}1}$$

$$\mathrm{[Ag(CN)_2]^- + Ag^+ \rightarrow 2\,AgCN_{(s)}}$$

On additionne la dissociation d'un ion complexe (constante $1/\beta_2$) et deux fois la précipitation d'AgCN (constante $1/K_s$ pour la formation d'une mole). On obtient

$$K_2=\frac{1}{\beta_2 K_s^2}$$

$$\boxed{K_2=10^{2\times 15{,}8-21{,}1}=10^{10{,}5}}$$

$K_1, K_2 \gg 1$ : réactions **quantitatives**, titrage possible avec saut de potentiel net (début de la précipitation d'AgCN au point anguleux).

### Q46
> [!INDICATION]
> Quelle réaction vient de s'achever au point anguleux ? Utiliser ses coefficients stœchiométriques, puis composer les incertitudes relatives sur la concentration du titrant et les deux volumes.

#### Solution
**a.** Au point anguleux, la complexation est achevée et la précipitation commence. D'après la première réaction de Q45, **un ion Ag⁺ complexe deux ions CN⁻**. Pour le prélèvement de volume $V'$, on a donc

$$C(t_i)=\frac{2C_{\mathrm{Ag}}V_{\text{éq}}}{V'}$$

$$C(t_i)=2\times 1{,}0\times 10^{-2}\times \frac{4{,}81}{10{,}0}=9{,}62\times10^{-3}\ \mathrm{mol\cdot L^{-1}}$$

Le facteur 2 est exact. Pour les trois grandeurs indépendantes, on divise chaque tolérance par $\sqrt{3}$ avant de composer les incertitudes relatives.

$$\frac{u(C)}{C}=\frac{1}{\sqrt{3}}\sqrt{0{,}01^2+\left(\frac{0{,}01}{4{,}81}\right)^2+\left(\frac{0{,}02}{10{,}0}\right)^2}\simeq 6{,}01\times10^{-3}$$

L'incertitude-type est donc $u(C)\simeq 5{,}8\times10^{-5}\ \mathrm{mol\cdot L^{-1}}$.

$$\boxed{C(t_i)=(9{,}62\pm 0{,}06)\times10^{-3}\ \mathrm{mol\cdot L^{-1}}}$$

**b.** L'ordonnée de la figure 10 est le logarithme de la valeur numérique de la concentration en mol·L⁻¹. On trouve $\ln(0{,}00962)\simeq -4{,}644$, ce qui correspond, compte tenu de l'incertitude, au **dernier point**, d'abscisse **$t_i\simeq 48\ \mathrm{h}$**.

> [!PIEGE]
> La stœchiométrie globale de précipitation d'AgCN donnerait un rapport 1 pour 1. Le volume mesuré ici correspond à la fin de la complexation, avant cette précipitation.

### Q47
> [!INDICATION]
> Quelle loi intégrée prévoit une droite lorsque l'on porte le logarithme de la concentration en fonction du temps ? Vérifier le signe et l'unité de la pente.

#### Solution
Les points de la figure 10 sont sensiblement alignés compte tenu des barres d'incertitude. Pour un **ordre $a=1$**, la loi $-\mathrm{d}C/\mathrm{d}t=k_1 C$ donne par séparation des variables et intégration

$$\ln C(t)=\ln C_0-k_1 t$$

La régression imprimée sur la figure 10 est $\ln C(t)=-0{,}0008\,t-4{,}6046$, avec $t$ en heures et $C$ en mol·L⁻¹. L'ordonnée à l'origine est proche de $\ln(10^{-2})\simeq -4{,}6052$, ce qui conforte l'hypothèse. La pente est l'opposé de la constante de vitesse.

$$\boxed{k_1(50\,{}^\circ\mathrm{C})\simeq 8\times10^{-4}\ \mathrm{h^{-1}}}$$

### Q48
> [!INDICATION]
> Compléter la ligne à 50 °C à l'aide de Q47. Quelle représentation de la loi d'Arrhenius permet de déduire l'énergie d'activation de la pente d'une droite ?

#### Solution
La loi d'Arrhenius $k_1=A\exp[-E_a/(RT)]$ conduit à

$$\ln k_1=\ln A-\frac{E_a}{R}\frac{1}{T}$$

On complète le tableau 1 par la valeur de Q47. Avec $T=\theta+273$ et $k_1$ exprimée en h⁻¹, les valeurs à porter en ordonnée sont les suivantes.

| $T$ (K) | 323 | 345 | 354 | 368 |
|---|---:|---:|---:|---:|
| $\ln k_1$ | −7,131 | −4,576 | −3,990 | −2,538 |

La régression linéaire de $\ln k_1$ en fonction de $1/T$ donne une pente $p\simeq -1{,}199\times 10^4\ \mathrm{K}$. On en déduit

$$\boxed{E_a=-Rp\simeq 9{,}96\times 10^4\ \mathrm{J\cdot mol^{-1}}\simeq 100\ \mathrm{kJ\cdot mol^{-1}}}$$

#### Compléments de cours — cristallographie, solutions aqueuses, E–pH, cinétique

**Maille CFC (type NaCl).** Anions aux nœuds d'un CFC (8 sommets × 1/8 + 6 faces × 1/2 = 4) ; cations dans tous les sites octaédriques (1 centre + 12 arêtes × 1/4 = 4) → Z = 4, stœchiométrie 1:1 (Q32). **Dissolution.** $K_s=(s/c^\circ)^2$ pour un sel 1:1 dans le modèle idéal, sans ion commun ni réaction secondaire ; un pKs négatif signifie $K_s > 1$ (très soluble) (Q33). Une base conjuguée (CN⁻, pKa HCN ≈ 9,2) réagit avec l'eau et déplace l'équilibre de dissolution : la solubilité augmente dans ce modèle (Q33). **Tampons.** pH = pKa + log([A⁻]/[HA]) ; on choisit le couple de pKa le plus proche du pH visé et on fixe les masses des deux solides conjugués (Q36–Q37). **Diagramme E–pH.** Frontière verticale acide-base à pH = pKa ; droite de Nernst pour un couple redox (pente –0,06 V/pH pour 2 H⁺/2 e⁻) (Q39–Q41). Une réaction avec l'eau est possible si la droite de l'eau est au-dessus de celle du couple (Q42). **Cinétique.** Lois intégrées : ordre 1 → ln C linéaire en t (pente –k) (Q47) ; Arrhenius : $\ln k=\ln A-E_a/(RT)$, pente de $\ln k$ en fonction de $1/T$ égale à $-E_a/R$ (Q48). **Incertitudes.** u = a/√3 pour une précision a ; composition par les formules du sujet pour un produit/quotient (Q46).

## Partie II — Extraction de l'or par cyanuration

**Rappel de cours** : nombres d'oxydation (Au 0 → +I ; O₂ 0 → –II). Interactions de Van der Waals : London (toujours) et Debye (dipôle permanent–dipôle induit), quelques kJ·mol⁻¹. Van't Hoff : $d\ln K/dT = \Delta_rH^{\circ}/(RT^2)$ (K décroît avec T si exothermique). Électrolyse : $U=E_{\rm anode}-E_{\rm cathode}$ hors chute ohmique, surpotentiels ; Nernst à pH 14 ; quantité d'électricité Q = nF, rendement faradique.

**II.1 — Cyanuration de l'or**

### Q49
> [!INDICATION]
> Calculer le n.o. de Au dans Au(s) puis dans Au(CN)₂⁻, et celui de O dans O₂ puis dans H₂O/HO⁻ : qui est oxydé, qui est réduit ?

#### Solution
Au : 0 → **+I** (oxydé) → **réducteur** ; O₂ : 0 → **–II** (réduit) → **oxydant**. (C +II et N –III inchangés dans CN⁻.)

**II.2 — Adsorption par le charbon actif**

### Q50
> [!INDICATION]
> Le graphite est polarisable. Distinguer l'effet du dipôle supposé permanent du complexe de celui des fluctuations instantanées de la distribution électronique.

#### Solution
Interactions de **London** (dipôle instantané–induit) et de **Debye** (dipôle permanent–induit) entre le complexe Au(CN)₂⁻ (assimilé à un dipôle permanent selon l'énoncé) et le carbone polarisable :

$$\boxed{E \sim \text{quelques kJ·mol}^{-1}\ \text{à quelques dizaines de kJ·mol}^{-1}}$$

(adsorption exothermique, $\Delta_{ads}H^{\circ} < 0$).

### Q51
> [!INDICATION]
> Quel est le signe de la dérivée de $\ln K$ par rapport à la température pour une adsorption exothermique ?

#### Solution
$\dfrac{d\ln K}{dT} = \dfrac{\Delta_{ads}H^{\circ}}{RT^2} < 0$ → **K diminue quand T augmente**. Refroidissement → K plus grand → adsorption favorisée ; eau chaude → K plus petit → désorption, le complexe passe dans le filtrat chaud.

**II.3 — Électrolyse permettant d'obtenir l'or métallique**

### Q52
> [!INDICATION]
> Une électrode reçoit les électrons du générateur et l'autre lui en cède. Identifier chacune à partir des réactions possibles dans le filtrat basique.

#### Solution
```text
                Générateur (1,7 V, 20 mA)
          ┌────── (+)           (−) ───────┐
       e⁻ ↑                                ↓ e⁻
          │                                │
     Anode (+)                       Cathode (−)
       plomb                         laine d'acier
    │     │                                │     │
    │~~~~~│~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~│~~~~~│
    │     │     Filtrat basique, pH 14     │     │
    └────────────────────────────────────────────┘
```

Les électrons vont de l'anode à la borne positive et de la borne négative à la cathode. Dans la solution, les ions transportent le courant.

**À l'anode**, l'oxydation de l'eau en milieu basique libère du dioxygène.

$$\mathrm{4\,HO^- \longrightarrow O_2 + 2\,H_2O + 4\,e^-}$$

**À la cathode**, le complexe d'or et l'eau peuvent être réduits.

$$\mathrm{[Au(CN)_2]^- + e^- \longrightarrow Au(s) + 2\,CN^-}$$

$$\mathrm{2\,H_2O + 2\,e^- \longrightarrow H_2 + 2\,HO^-}$$

Si du dioxygène dissous atteint la cathode, il peut aussi y être réduit selon la réaction inverse de celle de l'anode. On néglige cette éventuelle contribution dans le tracé du dépôt d'or.

### Q53
> [!INDICATION]
> Calculer les potentiels d'équilibre à pH 14, puis leur ajouter les surpotentiels avec leur signe. Comparer la tension appliquée aux deux écarts de potentiel possibles avec l'anode de plomb.

#### Solution
On prend des pressions de gaz standard et, faute de concentrations, des activités unitaires pour le complexe et CN⁻. On estime ainsi le potentiel de dépôt de l'or à −0,60 V. Pour l'eau, la correction de pH vaut $-0{,}06\times14=-0{,}84$ V. En ajoutant les surpotentiels fournis, on obtient les seuils suivants.

| Réaction | Potentiel d'équilibre (V) | Surpotentiel (V) | Seuil (V) |
|---|---:|---:|---:|
| Formation de H₂ sur acier | −0,84 | −0,40 | −1,24 |
| Dépôt de Au sur acier | −0,60 | 0 | −0,60 |
| Formation de O₂ sur plomb | +0,39 | +0,60 | +0,99 |
| Formation de O₂ sur acier | +0,39 | +1,00 | +1,39 |

Sur ce tracé qualitatif, les courants d'oxydation sont positifs. La réduction du complexe d'or présente un palier de diffusion.

```text
                             i
                             ↑             O₂ (Pb)   O₂ (acier)
                             │                ╱         ╱
                             │               ╱         ╱
                             │             _╱        _╱
 ──────┬────────────┬────────┼────────────┬─────────┬──────→ E (V)
      ╱            ╱         │          +0,99     +1,39
     ╱   _________╱ Au       │
    ╱ H₂                     │
    −1,24         −0,60      0
```

Le **dépôt d'or à la cathode** et le **dégagement de dioxygène à l'anode de plomb** sont possibles dès que la tension atteint approximativement

$$U_{\min} = [0{,}99-(-0{,}60)]\ \mathrm{V}=1{,}59\ \mathrm{V}$$

Le dégagement de H₂ demanderait environ $0{,}99-(-1{,}24)=2{,}23$ V. La tension de **1,7 V** permet donc le dépôt sélectif dans ce modèle et laisse environ 0,11 V pour la chute ohmique et la polarisation supplémentaire à courant non nul.

### Q54
> [!INDICATION]
> Relier la surface de la cathode à la densité de courant. Quelle tension faudrait-il pour le dépôt d'or avec une anode en acier ?

#### Solution
La **laine d'acier** offre une plus grande surface développée qu'une plaque de même encombrement. À intensité égale, elle diminue la densité de courant et la polarisation. Elle augmente aussi la valeur absolue du courant limite de diffusion du complexe.

Le surpotentiel de dégagement de O₂ est plus faible sur le **plomb** (+0,6 V) que sur l'acier (+1,0 V). Une anode d'acier porterait le seuil estimé à $1{,}39-(-0{,}60)=1{,}99$ V, au-delà de la tension disponible.

### Q55
> [!INDICATION]
> Combien de moles d'électrons faut-il par mole d'or ? Relier la charge utile à la fraction du courant qui sert au dépôt.

#### Solution
D'après Q52, la réduction du complexe demande un électron par atome d'or déposé. La quantité d'or visée est

$$n(\mathrm{Au}) = \frac{1{,}0}{197{,}0} = 5{,}08\times10^{-3}\ \mathrm{mol}$$

$$Q = nF = 5{,}08\times10^{-3}\times9{,}65\times10^{4} \approx 4{,}9\times10^{2}\ \mathrm{C}$$

Le rendement faradique vérifie $Q=0{,}90\,It$, où $Q$ désigne la charge utile.

$$t = \frac{Q}{0{,}90\times0{,}020} \approx 2{,}7\times10^{4}\ \mathrm{s}$$

$$\boxed{t \approx 7{,}6\ \mathrm{h}\ \text{(environ 7 h 34 min)}}$$

#### Compléments de cours — oxydoréduction, adsorption, électrolyse

**Oxydoréduction.** Le n.o. de Au passe de 0 à +I dans Au(CN)₂⁻ (Au = réducteur) ; celui de O de 0 à –II (O₂ = oxydant) (Q49). **Interactions intermoléculaires.** London (dipôle instantané–induit, toujours) et Debye (dipôle permanent–induit) entre le complexe Au(CN)₂⁻ supposé polaire et le graphite polarisable : quelques kJ·mol⁻¹ (Q50). **Van't Hoff.** $d\ln K/dT = \Delta_rH^{\circ}/(RT^2)$ : adsorption exothermique → K diminue quand T croît, d'où refroidissement (adsorption) puis eau chaude (désorption) (Q51). **Électrolyse.** À pH 14 : E(H₂O/H₂) = –0,84 V, E(O₂/H₂O) = +0,39 V ; avec les surtensions (O₂ sur Pb +0,6 V, sur acier +1,0 V ; H₂ sur acier –0,4 V), la réduction de Au(CN)₂⁻ (–0,60 V) a lieu à la cathode et le dégagement de O₂ (+1,0 V) à l'anode de plomb ; $U_{\min}$ ≈ 1,6 V (Q52–Q54). **Loi de Faraday.** Q = n(e⁻)F ; avec un rendement faradique η, t = nF/(ηI) (Q55).

## Bilan

**Méthodes à retenir** :

- **Stéréochimie** : règles CIP (dédoubler les doubles liaisons pour le classement), R/S (sens 1→2→3, 4e en arrière), E/Z (côtés des prioritaires), dénombrement des configurations des centres asymétriques et de la double liaison en tenant compte des symétries (Q1–Q4) ;
- **Spectroscopies** : IR (C=O conjugué fort ≈ 1 675 cm⁻¹, C=C conjugué faible ≈ 1 624 cm⁻¹), RMN ¹H (CHO ≈ 9,6 ppm ; vinyle terminal avec ³J trans ≈ 17 Hz, cis ≈ 10 Hz) (Q7, Q13) ;
- **Chimie organique de synthèse** : réduction LiAlH₄, oxydation ménagée, SN2 de PPh₃ → phosphonium, addition d'allylmagnésien (mélange racémique en Q12), Mosher (diastéréoisomères quantifiables en RMN), pouvoir rotatoire et e.e. (Q5–Q16) ; chimiosélectivité aldéhyde > cétone, coupure oxydante, protections orthogonales silyle/benzyle, CCM (polarité, Rf), Corey–Enders (SAMP/LDA/ozonolyse) (Q17–Q24) ; greffage par formation d’un éther, tosylation puis substitution, deux équivalents de LDA pour former le carboxylate et l’énolate, aldolisation, estérification, époxydation (Q25–Q31) ;
- **Chimie générale** : maille CFC (Z = 4), $s = c^\circ\sqrt{K_s}$ dans le modèle idéal sans hydrolyse, la basicité de CN⁻ augmente la solubilité, tampon (Henderson–Hasselbalch, pKa le plus proche), E–pH (pH = pKa à la frontière acide-base, E = E° − 0,06 pH pour CNO⁻/CN⁻, réaction lente CN⁻ + H₂O → CNO⁻ + H₂ avec K° ≈ 10⁴), titrage Ag⁺ (β₂, $K_2 = 1/(\beta_2 K_s^2)$, deux CN⁻ par Ag⁺ à l'équivalence), incertitudes (u = a/√3, composition), ordre 1 (ln C linéaire), Arrhenius (pente de ln k en fonction de 1/T, Ea ≈ 100 kJ/mol) (Q32–Q48) ;
- **Procédé de l'or** : O₂ oxydant / Au réducteur, Van der Waals (London/Debye) et Van't Hoff (adsorption exothermique : froid adsorbe, chaud désorbe), électrolyse (dépôt d'Au à la cathode, O₂ au plomb, $U_{\min}$ ≈ 1,6 V < 1,7 V, rendement faradique 90 %, t ≈ 7,6 h pour 1 g) (Q49–Q55).

**Pré-requis à revoir** : règles CIP et stéréoisomérie ; spectroscopies IR/RMN (tables de déplacements) ; mécanismes d'addition nucléophile sur les carbonyles et de SN2 ; protections de fonctions ; méthode E–pH (Nernst, frontières) ; cinétique formelle (ordres, Arrhenius, incertitudes) ; électrochimie (surtensions, électrolyse, rendement faradique).

**Questions classiques transposables** : Q2–Q4 (CIP, dénombrement), Q13 (attribution RMN), Q16 (e.e. et [α]), Q19 (coupure oxydante), Q24 (orthogonalité des protections), Q33 (pKs négatif, solubilité), Q37 (protocole de tampon), Q42 (réaction redox avec l'eau, K°), Q45 (β₂ et Ks combinés), Q46 (incertitudes composées), Q48 (Arrhenius graphique), Q51 (Van't Hoff), Q55 (loi de Faraday et rendement).

