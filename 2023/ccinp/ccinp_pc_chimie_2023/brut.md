# CCINP PC — Chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2e3ae39111d44f8a5dda193fa035aaca151d0e5c#diff-93c34857e1797bb8f4c5e838634173318b42a2b5caa7eaceea214df4acbe4a5a) |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2023 (épreuve PC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, chacun avec ses données en fin d'énoncé, et **50 questions** au total :

- **Problème 1 — Synthèse de l'épothilone A (Q1 à Q25)** : chimie organique de synthèse (stéréochimie, descripteurs R/S et E/Z, mécanismes réactionnels, RMN ¹H et IR, dérivatisation de Mosher, méthode SAMP de Corey–Enders, groupes protecteurs, CCM, synthèse supportée sur résine). Les espèces sont désignées par des numéros (1 à 28) définis sur les figures et schémas.
- **Problème 2 — Le cyanure de potassium (Q26 à Q50)** : cristallochimie (maille CFC), dissolution, thermochimie des solutions aqueuses (tampons, pKₐ, diagramme E–pH), cinétique chimique (loi de vitesse, énergie d'activation), et procédé industriel d'extraction de l'or par cyanuration (adsorption, électrolyse).

## Problème 1 — Synthèse de l'épothilone A

## Partie I — L'épothilone A

### Q1
#### Solution
Sur la structure de l'épothilone A (figure 2), les cinq familles fonctionnelles entourées sont :

1. **Époxyde** (pont oxygéné entre C12 et C13).
2. **Alcool secondaire** (OH en C7).
3. **Cétone** (carbonyle en C5).
4. **Ester cyclique** (lactone, entre C1 et O16).
5. **Alcène** (double liaison C=C hors du macrocycle).

### Q2
#### Solution
Au carbone 7, les règles de Cahn–Ingold–Prelog placent OH en premier et H en dernier (O > C > H). C6 et C8 présentent tous deux la liste (C, C, H). Au rang suivant, C5 donne (O, O, C), en comptant deux fois l'oxygène du carbonyle, tandis que C9 donne (C, H, H). Le chemin par C6 est donc prioritaire sur celui par C8. Avec H à l'arrière, le parcours OH → C6 → C8 est antihoraire.

$$\boxed{\text{le carbone 7 de l'épothilone A naturelle est } S}$$

### Q3
#### Solution
Sur chaque carbone de la double liaison hors cycle, les priorités CIP sont :

- côté macrocycle, C15, lié à (O, C, H), prime sur le carbone du méthyle, lié à (H, H, H) ;
- sur l'autre carbone, le carbone du thiazole prime sur H.

Ces deux groupes prioritaires sont de part et d'autre de la double liaison.

$$\boxed{\text{la double liaison est de descripteur } E}$$

### Q4
#### Solution
Éléments stéréogènes de l'épothilone A :

- **7 atomes de carbone asymétriques** : C3 et C7 (porteurs des OH), C6 et C8 (porteurs des méthyles), C12 et C13 (carbones de l'époxyde), C15 (porteur de la chaîne thiazole) ;
- **1 double liaison stéréogène** (configuration E, Q3).

La molécule ne possédant aucun élément de symétrie interne (pas de forme méso), le nombre de stéréoisomères de configuration est :

$$\boxed{2^{7+1} = 256}$$

## Partie II — Synthèse du fragment I

### Q5
#### Solution
La transformation 1 → 2 (ester → alcool primaire) est une **réduction** : on propose l'hydrure de lithium et d'aluminium :

$$\mathrm{LiAlH_4 \ (THF), \ \text{puis hydrolyse}}$$

La transformation 2 → 3 exige une **oxydation contrôlée** car l'aldéhyde 3 issu de l'alcool primaire peut à son tour être oxydé en acide carboxylique.

### Q6
#### Solution
La bande de forte intensité à 1 695 cm⁻¹, dans la plage 1 660 – 1 705 cm⁻¹ du tableau de données, est la vibration d'élongation du **carbonyle d'aldéhyde conjugué** (conjugaison avec le noyau thiazole, qui abaisse la fréquence par rapport à l'aldéhyde non conjugué, 1 720 – 1 740 cm⁻¹) :

$$\boxed{\tilde{\nu}(\mathrm{C=O}) \text{ de l'aldéhyde conjugué de } 3}$$

### Q7
#### Solution
Le schéma 2 donne **4 = CH₃–CH(Cl)–CHO**. Comme O et Cl sont plus électronégatifs que C, les liaisons C=O et C–Cl sont polarisées. Le **carbone du carbonyle** et le **carbone porteur de Cl** sont donc tous deux électrophiles.

VSEPR de l'atome de phosphore de Ph₃P : doublet non liant + 3 liaisons → **AX₃E₁**, géométrie moléculaire **pyramide trigonale** (environnement tétraédrique, angles voisins de 109°28′, légèrement inférieurs).

Le **doublet non liant** de P lui confère son caractère nucléophile. Il attaque le carbone porteur de Cl par substitution nucléophile bimoléculaire (SN2) et donne le sel de phosphonium **5**.

### Q8
#### Solution
L'organomagnésien 8 est le **bromure d'allylmagnésium** :

$$\mathrm{CH_2=CH-CH_2-MgBr}$$

On note 7 sous la forme R–CHO. Le doublet de la liaison C–Mg se déplace vers le carbone du carbonyle et le doublet π de C=O vers O. L'alcoolate issu de cette addition nucléophile est associé à $\mathrm{MgBr^+}$. Il est protoné lors de l'hydrolyse.

$$
\mathrm{R{-}CH(O^-){-}CH_2{-}CH{=}CH_2}
+\mathrm{H_2O}\longrightarrow
\mathrm{R{-}CH(OH){-}CH_2{-}CH{=}CH_2 + HO^-}
$$

Les réactifs 7 et 8 étant achiraux, les deux faces du carbonyle sont équiprobables en milieu achiral. Le produit est formé en mélange **racémique** (fragment I + son énantiomère en proportions égales) : ce mélange est **optiquement inactif** (pouvoir rotatoire nul, compensation des pouvoirs rotatoires opposés).

### Q9
#### Solution
Attributions (tableau de données RMN) :

- Le singulet à **9,57 ppm** est dû à $\mathrm{H}^e$ de l'aldéhyde 7 (9,1–10,3 ppm). Le carbone voisin ne porte aucun H. Ce signal disparaît.
- Le multiplet à **5,79–5,87 ppm** correspond à $\mathrm{H}^i$ du fragment I. Ce proton éthylénique est couplé aux deux H du CH₂ terminal et à $\mathrm{H}^g$ et $\mathrm{H}^h$.
- Le doublet à **5,02 ppm** est celui de $\mathrm{H}^j$, en position trans par rapport à $\mathrm{H}^i$ (17,1 Hz dans l'intervalle 12–18 Hz).
- Le doublet à **4,97 ppm** est celui de $\mathrm{H}^k$, en position cis par rapport à $\mathrm{H}^i$ (10,3 Hz dans l'intervalle 5–12 Hz).

Ces trois derniers signaux apparaissent dans le domaine éthylénique (4,6–7,0 ppm). Le couplage géminal entre les deux H terminaux est trop petit pour être résolu. Les deux énantiomères ont le même spectre dans CDCl₃. Les aires $A_e$ du singulet de 7 et $A_i$ du multiplet du produit comptent chacune pour un proton. La fraction de 7 transformée vaut donc $A_i/(A_e+A_i)$.

### Q10
#### Solution
L'espèce 10a est l'**ester de Mosher** formé entre l'alcool du fragment I (R–OH) et le chlorure d'acide chiral 9 (chlorure de l'acide α-méthoxy-α-trifluorométhylphénylacétique, MTPA-Cl).

En notant Th le groupe 2-méthylthiazol-4-yle et $\mathrm{R'=C(OCH_3)(CF_3)Ph}$ le groupe chiral de 9, on obtient

$$\mathrm{CH_2{=}CH{-}CH_2{-}CH(OCOR'){-}C(CH_3){=}CH{-}Th}.$$

La double liaison voisine de Th reste $E$. Les deux centres asymétriques conservent leur disposition du schéma 3. Au centre du fragment I, H est à l'arrière comme sur la figure 3. Au centre issu de 9, avec le carbonyle à gauche et Ph à droite, OMe est à l'avant et CF₃ à l'arrière.

Le doublet de l'oxygène de ROH attaque le carbone du carbonyle de 9 et les électrons π se déplacent sur O. L'intermédiaire $\mathrm{R'{-}C(O^-)(Cl){-}O^+(H){-}R}$ reforme C=O en expulsant Cl⁻. La pyridine déprotone alors l'ester protoné et donne **10a**.

### Q11
#### Solution
Le chlorure d'acide 9 étant **chiral et énantiomériquement pur**, la réaction avec le fragment I et avec son énantiomère conduit à deux esters **diastéréoisomères** (10a et 10b), et non énantiomères :

$$\boxed{10a \text{ et } 10b \text{ sont diastéréoisomères}}$$

Les diastéréoisomères ont des propriétés physiques différentes, notamment des **déplacements chimiques RMN ¹H différents** : la réaction étant quantitative et 1:1, les rapports du mélange énantiomérique initial se retrouvent dans les rapports des deux diastéréoisomères, mesurables par intégration de signaux distincts (ex. OCH₃ du motif MTPA, protons vinyliques ou méthyles du fragment).

### Q12
#### Solution
Excès énantiomérique du mélange : ee = 98,5 % – 1,5 % = 97,0 % = 0,970. Pouvoir rotatoire spécifique du mélange, $[\alpha]_{\text{mélange}} = \alpha/(l\,c)$ :

$$\boxed{[\alpha]_{\text{mélange}} = -20{,}2\ °\cdot\mathrm{mL\cdot g^{-1}\cdot dm^{-1}}}$$

Les énantiomères ayant des pouvoirs rotatoires spécifiques opposés, la loi de Biot donne $[\alpha]_{\text{mélange}} = 0{,}970\,[\alpha]_D^{22}(\text{fragment I})$.

$$\boxed{[\alpha]_D^{22}(\text{fragment I}) = \frac{-20{,}2}{0{,}970} \approx -20{,}8\ °\cdot\mathrm{mL\cdot g^{-1}\cdot dm^{-1}}}$$

## Partie III — Synthèse du fragment II

### Q13
#### Solution
Dans 11, la cétone porte deux groupes carbonés donneurs par effet inductif, alors que l'aldéhyde porte un groupe carboné et un H. Le carbone de l'**aldéhyde** est ainsi plus électrophile et moins encombré. L'allylborane, assimilé à un organomagnésien, s'y additionne préférentiellement. L'hydrolyse fournit l'alcool **homoallylique** 12, de motif –CH(OH)–CH₂–CH=CH₂.

$$\boxed{\text{chimiosélectivité : addition sur l'aldéhyde, la cétone est épargnée}}$$

### Q14
#### Solution
La différence de réactivité vient du **groupe partant** de la substitution nucléophile sur le silicium : –OSO₂CF₃ (triflate) pour 13a contre –Cl pour 13b. D'après les pKₐ donnés, CF₃SO₃H (pKₐ = –14,7) est un acide beaucoup plus fort que HCl (pKₐ = –5,9) : l'ion CF₃SO₃⁻ est donc une base beaucoup plus faible que Cl⁻. La délocalisation de sa charge sur les trois oxygènes et l'effet inductif attracteur de CF₃ stabilisent le triflate, meilleur groupe partant que le chlorure.

$$\boxed{\text{la silylation est beaucoup plus rapide avec le triflate 13a qu'avec le chlorure 13b}}\!$$

### Q15
#### Solution
Dans le schéma 4, la double liaison de 14 est terminale. Pour le carbone, chaque liaison C–H compte pour −1, une liaison C–C pour 0 et une double liaison C=O pour +2.

- Le carbone de –CH= passe de −1 à +1 dans le groupe –CHO de 15.
- Le carbone de =CH₂ passe de −2 à 0 dans le méthanal H₂C=O (16).

Les deux nombres d'oxydation augmentent, ce qui justifie le terme **coupure oxydante**.

$$\boxed{\Delta n.o. = +2 \text{ pour chacun des deux atomes de carbone}}$$

## Partie IV — Synthèse du fragment III

### Q16
#### Solution
On choisit le propanal **A**, l'auxiliaire chiral **E** (SAMP, noté $\mathrm{H_2N{-}N^*}$, où $\mathrm{N^*}$ représente le reste cyclique) et l'iodure **C**, noté $\mathrm{I{-}L}$ avec $\mathrm{L=(CH_2)_4{-}O{-}CH_2Ph}$.

Dans le document 1, cela revient à prendre $R^1=\mathrm{Me}$, $R^2=\mathrm{H}$ et $R^3=\mathrm{L}$.

1. La condensation de **A** avec **E** à 60 °C donne l'hydrazone $\mathrm{CH_3{-}CH_2{-}CH{=}N{-}N^*}$.
2. Le diisopropylamidure de lithium (LDA) dans le THF à 0 °C donne l'azaénolate $(E)$ de formule $\mathrm{CH_3{-}CH{=}CH{-}N^{-}{-}N^*}$, associé à $\mathrm{Li^+}$.
3. Le piégeage par **C** de −100 à 0 °C donne l'hydrazone alkylée $\mathrm{CH_3{-}CH(L){-}CH{=}N{-}N^*}$, avec L vers l'avant à la place de $R^3$ sur le dessin du document 1.
4. L'ozonolyse dans CH₂Cl₂ à −78 °C régénère la SAMP et donne **17**, $\mathrm{OHC{-}CH(CH_3){-}(CH_2)_4{-}O{-}CH_2Ph}$.

Au carbone asymétrique de 17, l'ordre des priorités est CHO > L > Me > H. Dans le dessin du document 1, H est à l'arrière et le parcours CHO → L → Me est antihoraire. On obtient donc la configuration **S** du schéma 5, où Me est à l'arrière et H à l'avant. Partir de B et alkyler par D intervertirait L et Me et donnerait l'autre énantiomère.

### Q17
#### Solution
Il s'agit d'une **réduction de l'aldéhyde en alcool primaire** par NaBH₄ dans le méthanol à 0 °C. On note $\mathrm{R=CH(CH_3){-}(CH_2)_4{-}O{-}CH_2Ph}$ le groupe dont la configuration est conservée.

Le doublet d'une liaison B–H de $\mathrm{BH_4^-}$ se déplace vers le carbone du carbonyle de 17, tandis que le doublet π de C=O se reporte sur O. Dans le modèle du transfert d'hydrure, on obtient l'alcoolate $\mathrm{R{-}CH_2O^-}$. Il prélève un proton du méthanol.

$$\mathrm{R{-}CH_2O^- + CH_3OH \longrightarrow R{-}CH_2OH + CH_3O^-}$$

L'alcool $\mathrm{R{-}CH_2OH}$ est **18**.

### Q18
#### Solution
Sur silice (phase stationnaire polaire), ce sont les composés les plus polaires qui sont le plus retenus (liaisons hydrogène avec les silanols) et migrent le moins :

- La **tache haute** ($R_f \simeq 0{,}55$) correspond à **17**, comme le montre le témoin du dépôt 1.
- La **tache basse** ($R_f \simeq 0{,}25$) correspond à **18**. Son groupe OH forme des liaisons hydrogène avec les silanols de la silice et renforce sa rétention.

Le dépôt 2 contient du témoin 17 ajouté au prélèvement. Il présente donc les deux taches même en fin de réaction. Dans le **dépôt 3**, le seul constitué du prélèvement sans ajout, la tache de 17 est réduite à une trace dès **15 min** et n'évolue plus à 20 min. La transformation peut être considérée comme pratiquement totale vers 15 min, dans la limite de détection de la CCM.

### Q19
#### Solution
L'espèce 19 est obtenue par **silylation puis débenzylation** de 18. Ordre justifié par l'**orthogonalité** des deux protections (document 2) :

- la silylation (ex. TBSCl/imidazole) se fait sélectivement sur l'alcool **libre** de 18, l'autre OH étant masqué sous forme d'éther de benzyle (inerte vis-à-vis de la silylation) ;
- la débenzylation par hydrogénolyse (H₂, métal de transition) libère alors l'autre alcool **sans toucher à l'éther de silyle** (H₂/Pd coupe l'éther de benzyle, pas l'éther de silyle ; réciproquement F⁻ coupe le silyle, pas le benzyle).

Si l'on débenzylait d'abord, on obtiendrait un diol et la silylation ne serait plus sélective : l'ordre choisi assure la sélectivité vers 19.

### Q20
#### Solution
Le composé 21 est le butane-1,4-diol. Avec un équivalent de NaH, un seul des deux groupes OH équivalents est déprotoné. L'hydrure capte un proton et forme du **dihydrogène**.

$$\mathrm{HO{-}(CH_2)_4{-}OH + NaH \longrightarrow HO{-}(CH_2)_4{-}O^-\,Na^+ + H_2(g)}$$

L'intermédiaire **[22]** est donc le monoalcoolate de sodium $\mathrm{HO{-}(CH_2)_4{-}O^-\,Na^+}$.

### Q21
#### Solution
En notant P la résine, le dérivé chloré du schéma 6 s'écrit $\mathrm{P{-}CH_2Cl}$. L'oxygène chargé de [22] attaque le carbone du groupe –CH₂Cl du côté opposé à Cl. Simultanément, le doublet de la liaison C–Cl se déplace sur Cl. Cette **substitution nucléophile bimoléculaire** forme un éther (synthèse de Williamson).

$$\mathrm{P{-}CH_2Cl + {}^-O{-}(CH_2)_4{-}OH \longrightarrow P{-}CH_2{-}O{-}(CH_2)_4{-}OH + Cl^-}$$

Après traitement aqueux, **23** est l'éther $\mathrm{P{-}CH_2{-}O{-}(CH_2)_4{-}OH}$, qui porte encore un alcool primaire libre.

### Q22
#### Solution
Le groupe OH terminal de 23 est un mauvais groupe partant. On l'active sans rompre la liaison à la résine P.

1. Le chlorure de tosyle (TsCl) en présence de pyridine transforme 23 en tosylate $\mathrm{P{-}CH_2{-}O{-}(CH_2)_4{-}O{-}SO_2{-}C_6H_4{-}CH_3}$ (méthyle en para).
2. Avec NaI dans l'acétone, I⁻ attaque par SN2 le carbone primaire portant le groupe OTs. Le départ de l'ion tosylate donne l'iodure **24**, toujours fixé à la résine.

$$\boxed{\mathrm{P{-}CH_2{-}O{-}(CH_2)_4{-}I}}$$

## Partie V — Accès à l'épothilone A

### Q23
#### Solution
Le fragment II porte un acide carboxylique et une cétone. Son alcool est protégé. On note $\mathrm{TBS=SiMe_2\mathit{t}Bu}$. À −78 °C dans le THF, les **deux équivalents de LDA** agissent successivement.

1. Le premier déprotone –CO₂H (pKₐ de 3 à 5) en –CO₂⁻.
2. Le second arrache un proton du CH₂ du groupe éthyle en α de la cétone (pKₐ voisin de 22). De l'autre côté, le carbone quaternaire ne porte aucun H. Ces deux déprotonations sont favorables puisque le pKₐ de la diisopropylamine, acide conjugué de la base, vaut 36.

On obtient le **dianion carboxylate–énolate [25]**, la disposition du groupe OTBS restant celle du fragment II.

$$\boxed{\mathrm{CH_3{-}CH{=}C(O^-){-}C(CH_3)_2{-}CH(OTBS){-}CH_2{-}CO_2^-}\,,\ 2\,\mathrm{Li^+}}$$

Le fragment III est un aldéhyde, noté R–CHO. Lors de l'**aldolisation croisée dirigée**, un doublet de l'oxygène chargé de l'énolate reforme le carbonyle de la cétone. Les électrons π de l'énolate forment la liaison entre son carbone α et le carbone de R–CHO, tandis que les électrons π de l'aldéhyde passent sur son oxygène. On obtient

$$\mathrm{R{-}CH(O^-){-}CH(CH_3){-}C(=O){-}C(CH_3)_2{-}CH(OTBS){-}CH_2{-}CO_2^-}.$$

L'hydrolyse acide protone l'alcoolate et le carboxylate. Le produit **26** porte donc un groupe –CH(OH)– en position β de la cétone et un groupe –CO₂H terminal.

### Q24
#### Solution
Le groupe **carboxyle de 26** réagit avec l'**alcool du fragment I**. Le groupe OH encombré de 26 reste libre. On peut activer le carboxyle en chlorure d'acyle, par exemple avec SOCl₂, puis faire réagir ce dérivé en milieu anhydre avec un léger excès du fragment I en présence de pyridine.

$$\mathrm{R{-}COCl + HO{-}R' \longrightarrow R{-}COO{-}R' + HCl}$$

La forte réactivité du chlorure d'acyle et le piégeage de HCl par la pyridine favorisent une conversion quasi totale en ester **27**. Le milieu anhydre limite l'hydrolyse concurrente du chlorure d'acyle.

### Q25
#### Solution
Pour époxyder la double liaison **C12=C13 du macrocycle** de 28, on peut employer un **peracide**, par exemple l'acide méta-chloroperbenzoïque (mCPBA) en milieu tamponné.

$$\boxed{\text{réactif : un peracide (mCPBA)}}$$

Le sous-produit C₂₆H₃₉NO₇S contient un oxygène de plus que l'épothilone A, sans changement du nombre d'hydrogènes. Le composé 28 possède aussi une double liaison C=C sur la chaîne latérale. Son époxydation en plus de celle du macrocycle conduit au **diépoxyde de 28**, sous-produit attendu.

## Problème 2 — Le cyanure de potassium

## Partie I — Structure et synthèse du cyanure de potassium

### Q26
#### Solution
La maille de côté $a$ est représentée par trois coupes horizontales à superposer. Sur chaque ligne et chaque colonne, les positions successives sont espacées de $a/2$.

```text
  z = 0       z = a/2       z = a
  A B A        B A B        A B A
  B A B        A B A        B A B
  A B A        B A B        A B A

  A = CN⁻      B = K⁺
```

Maille conventionnelle (cubique à faces centrées) : les anions CN⁻ occupent les **8 sommets** (1/8 chacun) et les **6 centres des faces** (1/2 chacun) ; les cations K⁺ occupent **tous les sites octaédriques** : le **centre** de la maille (1) et les **12 milieux d'arêtes** (1/4 chacun). Bilan :

- nombre de CN⁻ : $8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4$ ;
- nombre de K⁺ : $1 + 12 \times \frac{1}{4} = 4$.

$$\boxed{Z = 4 \text{ motifs KCN par maille : la stœchiométrie du cristal est bien KCN}}$$

### Q27
#### Solution
Dissolution : KCN(s) = K⁺(aq) + CN⁻(aq), de constante $K_s = 10^{-pK_s} = 10^{2{,}08} \approx 1{,}2\cdot 10^{2}$. En négligeant la basicité de CN⁻, on a autant de K⁺ que de CN⁻. Dans le modèle idéal, $K_s=(s/c^\circ)^2$ avec $c^\circ=1\ \mathrm{mol\cdot L^{-1}}$. Compte tenu de la forte concentration obtenue, ce calcul fournit un ordre de grandeur.

$$\boxed{s = c^\circ 10^{1{,}04} \approx 11\ \mathrm{mol\cdot L^{-1}}}$$

soit environ $11 \times 65{,}1 \approx 7\cdot 10^{2}$ g·L⁻¹ : la solubilité est très supérieure à 1 mol·L⁻¹, ce qui justifie quantitativement le caractère « très soluble dans l'eau » de KCN.

### Q28
#### Solution
L'axe internucléaire est $Oz$. Les orbitales σ sont de révolution autour de cet axe. Les orbitales π ont un plan nodal qui le contient. Un recouvrement en phase entre les deux atomes est liant. Un changement de signe entre les lobes qui se font face indique un recouvrement antiliant.

$$
\begin{array}{c|c|c|c}
\text{Surface} & \text{Niveau} & \text{Type} & \text{Caractère}\\ \hline
c & \varphi_1 & \sigma & \text{liant}\\
f & \varphi_3 & \pi_x & \text{liant}\\
b & \varphi_4 & \pi_y & \text{liant}\\
a & \varphi_6 & \pi_x^* & \text{antiliant}\\
d & \varphi_7 & \pi_y^* & \text{antiliant}\\
e & \varphi_8 & \sigma^* & \text{antiliant}
\end{array}
$$

Les indices sont interchangeables au sein de chacune des paires dégénérées (3, 4) et (6, 7). La figure 8 identifie déjà les deux autres orbitales σ, $\varphi_2$ antiliante et $\varphi_5$ liante.

### Q29
#### Solution
Le carbone apporte quatre électrons de valence et l'azote cinq. Avec l'électron supplémentaire de l'anion, on remplit donc les cinq orbitales de valence les plus basses avec dix électrons.

$$\boxed{(\phi_1)^2(\phi_2)^2(\phi_3)^2(\phi_4)^2(\phi_5)^2}$$

Les huit électrons liants et les deux électrons antiliants donnent un indice de liaison $(8-2)/2=3$. Les contributions de $\varphi_1$ et $\varphi_2$ se compensent. Il reste une liaison σ et deux liaisons π.

Le schéma de Lewis $[{:}\mathrm{C}{\equiv}\mathrm{N}{:}]^-$ donne lui aussi une **liaison triple**, avec un doublet non liant sur chaque atome. La charge formelle du carbone vaut $4-(2+3)=-1$, celle de l'azote est nulle. L'orbitale occupée la plus haute $\varphi_5$ est liante et sa seule forme ne permet pas d'attribuer la charge réelle aux atomes. Les deux premières orbitales vacantes sont les orbitales $\pi^*$ dégénérées.

### Q30
#### Solution
Une solution tampon est un mélange d'un **acide faible et de sa base conjuguée en proportions comparables** ; son pH, voisin du pKₐ du couple (pH ≈ pKₐ ± 1), **varie très peu** lors d'un ajout modéré d'acide ou de base, et lors d'une dilution modérée.

### Q31
#### Solution
À pH = 12,0, le couple tampon adapté est HPO₄²⁻/PO₄³⁻ (pKₐ₃ = 12,3, le plus proche ; le couple H₂PO₄⁻/HPO₄²⁻, pKₐ₂ = 7,2, est hors de la zone tampon). Henderson–Hasselbalch, avec $r = [\mathrm{PO_4^{3-}}]/[\mathrm{HPO_4^{2-}}]$ :

$$r = 10^{12{,}0-12{,}3} \approx 0{,}501$$

Avec une concentration totale de 1,0 mol·L⁻¹ : $[\mathrm{PO_4^{3-}}] = 0{,}334$ mol·L⁻¹ et $[\mathrm{HPO_4^{2-}}] = 0{,}666$ mol·L⁻¹. On assimile les activités aux concentrations rapportées à la concentration standard. En première approximation, on néglige la quantité de phosphate hydrolysé devant les quantités introduites, car la concentration en HO⁻ à pH 12,0 est de 0,010 mol·L⁻¹ pour 1,0 mol·L⁻¹ de phosphates.

Masses pour 1,0 L (M(Na₃PO₄) = 164,0 g·mol⁻¹ ; M(Na₂HPO₄) = 142,0 g·mol⁻¹) :

$$\boxed{m(\mathrm{Na_3PO_4}) = \frac{r}{1+r}\times 164{,}0\ \mathrm{g} \approx 54{,}8\ \mathrm{g}}$$

$$\boxed{m(\mathrm{Na_2HPO_4}) = \frac{1}{1+r}\times 142{,}0\ \mathrm{g} \approx 94{,}6\ \mathrm{g}}$$

Peser ces masses de sels anhydres, les dissoudre dans environ 800 mL d'eau distillée, puis transvaser quantitativement dans une fiole jaugée de 1,0 L. Compléter au trait avec de l'eau distillée, homogénéiser et vérifier le pH au pH-mètre. Les deux formes sont en proportions comparables, ce qui assure l'effet tampon.

### Q32
#### Solution
Quantité de KCN visée : $n \approx 15{,}4$ mol (M(KCN) = 39,1 + 12,0 + 14,0 = 65,1 g·mol⁻¹, $n = 1000/65{,}1$). La réaction HCN + HO⁻ = H₂O + CN⁻ étant quantitative et de stœchiométrie 1:1, $n(\mathrm{HCN}) = 15{,}4$ mol. Volume de la solution à $C_a = 1{,}75$ mol·L⁻¹ :

$$\boxed{V_a = \frac{1\,000}{65{,}1\times 1{,}75}\ \mathrm{L}\approx 8{,}78\ \mathrm{L}}$$

### Q33
#### Solution
Sur un diagramme E–pH, une frontière **acido-basique** (aucun électron échangé) est une **droite verticale** ; à la frontière, les concentrations des deux espèces sont égales (convention de tracé), donc la verticale est tracée à **pH = pKₐ**. Lecture sur la figure 9 :

$$\boxed{pK_a(\mathrm{HOCN/CNO^-}) \approx 3{,}7}$$

$$\boxed{pK_a(\mathrm{HCN/CN^-}) \approx 9{,}2}$$

### Q34
#### Solution
Réaction de synthèse : HCN + HO⁻ = H₂O + CN⁻, de constante $K^\circ = K_a(\mathrm{HCN})/K_e$ :

$$K^\circ = 10^{14-9{,}2} \approx 6{,}3\cdot10^{4}$$

À pH = 12,0, la relation entre le pH et le pKₐ donne directement

$$\frac{[\mathrm{CN^-}]}{[\mathrm{HCN}]}=10^{12{,}0-9{,}2}\approx 6{,}3\cdot 10^2$$

La fraction transformée vaut donc environ $631/(1+631)$, soit 99,84 %. La transformation est **quantitative** au pH retenu.

### Q35
#### Solution
Dans la zone basique où CN⁻ prédomine sur HCN, la frontière CNO⁻/CN⁻ se trouve sous la droite de réduction de l'eau. Les domaines de stabilité de **CN⁻ et de l'eau sont disjoints**. L'eau peut donc oxyder CN⁻ en CNO⁻ en se réduisant en H₂. Les demi-équations s'écrivent

$$
\begin{aligned}
\mathrm{CN^- + 2\,HO^-} &\longrightarrow \mathrm{CNO^- + H_2O + 2\,e^-}\\
\mathrm{2\,H_2O + 2\,e^-} &\longrightarrow \mathrm{H_2 + 2\,HO^-}.
\end{aligned}
$$

$$\boxed{\mathrm{CN^-(aq) + H_2O(l) = CNO^-(aq) + H_2(g)}}$$

À pH 14, on lit environ −0,84 V pour H₂O/H₂ et −0,98 V pour CNO⁻/CN⁻. À la frontière, les deux anions ont la même concentration. Pour H₂ à la pression standard, le quotient de la réaction globale vaut donc 1. L'écart de potentiel lu à ce même pH donne directement la constante à 298 K.

$$
\begin{aligned}
\Delta E &\simeq -0{,}84-(-0{,}98)=+0{,}14\ \mathrm{V},\\
\log_{10} K^\circ &=\frac{2\,\Delta E}{0{,}06\ \mathrm{V}}\simeq 4{,}7.
\end{aligned}
$$

$$\boxed{K^\circ \simeq 5\cdot 10^4}$$

La précision de la figure ne permet de donner qu'un ordre de grandeur. La transformation est **thermodynamiquement favorisée**. Sa lenteur est d'origine cinétique.

### Q36
#### Solution
On réalise une **trempe thermique** en refroidissant rapidement le prélèvement dans un bain d'eau glacée. On le titre aussitôt pour limiter la consommation de CN⁻ entre le prélèvement et la mesure.

### Q37
#### Solution
On ajoute la solution d'AgNO₃ à la burette dans le prélèvement sous agitation magnétique. Un millivoltmètre à haute impédance mesure, à courant quasi nul, la différence $E_{\mathrm{Ag}}-E_{\text{réf}}$ entre un **fil d'argent** et une **électrode de référence** de potentiel constant. On peut utiliser une électrode au calomel saturée reliée au bécher par un pont de nitrate de potassium pour éviter l'apport de chlorures, qui précipiteraient avec Ag⁺.

À 298 K, la relation de Nernst donne

$$E_{\mathrm{Ag}}=E^\circ(\mathrm{Ag^+/Ag})+0{,}06\ \mathrm{V}\,\log_{10}\!\left(\frac{[\mathrm{Ag^+}]}{c^\circ}\right).$$

Avant l'équivalence, la précipitation d'AgCN maintient la concentration en Ag⁺ libre très faible. L'apparition d'un excès d'Ag⁺ provoque un **saut de potentiel** qui repère l'équivalence.

### Q38
#### Solution
Dans le modèle de l'énoncé, le titrage repose sur la précipitation du cyanure d'argent.

$$\mathrm{Ag^+(aq) + CN^-(aq) = AgCN(s)}$$

$$K^\circ = \frac{1}{K_s(\mathrm{AgCN})} \approx 6\cdot 10^{15} \gg 10^{4}$$

**Commentaire** : constante très largement supérieure à 10⁴, la réaction est quantitative ; le titrage est possible et le saut de potentiel à l'équivalence sera net.

### Q39
#### Solution
À l'équivalence, la stœchiométrie 1:1 donne $C(t)V'=C_{\mathrm{Ag}}V_{\text{Ag,éq}}$. On trouve

$$C(t) = \frac{C_{\mathrm{Ag}}\,V_{\text{Ag,éq}}}{V'} \approx 9{,}62\cdot 10^{-3}\ \mathrm{mol\cdot L^{-1}}$$

$$\ln C(t) = \ln(9{,}62\cdot 10^{-3}) \approx -4{,}644$$

L'unique point voisin est le **dernier point expérimental** de la figure 10, à **48 h**. Son ordonnée graphique est d'environ −4,646, légèrement différente de celle déduite du titrage. Inverser la droite de régression aux coefficients arrondis donnerait 49 h, qui ne correspond à aucun prélèvement représenté.

### Q40
#### Solution
On peut suivre le titrage par **conductimétrie**. Le volume versé $V$ est comparable au volume initial $V_0$ dans le bécher, qui comprend l'eau éventuellement ajoutée lors de la trempe. Pour éliminer l'effet de dilution, on trace

$$\sigma_{\mathrm{corr}}(V)=\sigma(V)\frac{V_0+V}{V_0}.$$

La contribution des ions spectateurs devient constante. D'après la loi de Kohlrausch, les pentes sont proportionnelles aux variations suivantes de conductivité molaire ionique, exprimées en mS·m²·mol⁻¹.

- Avant l'équivalence, chaque ion Ag⁺ précipite un ion CN⁻, remplacé en solution par NO₃⁻. La différence $7{,}1-7{,}8=-0{,}7$ donne une faible décroissance.
- Après l'équivalence, Ag⁺ et NO₃⁻ s'accumulent. La somme $6{,}2+7{,}1=13{,}3$ donne une croissance marquée.

L'intersection des deux portions de droite donne le volume équivalent. On en déduit $C(t)=C_{\mathrm{Ag}}V_{\text{Ag,éq}}/V'$ avec le volume du prélèvement initial.

### Q41
#### Solution
En posant $C=[\mathrm{CN^-}]$, la loi proposée donne

$$\frac{\mathrm{d}\ln C}{\mathrm{d}t}=-k_1 C^{a-1}.$$

La pente de $\ln C$ en fonction du temps est constante aux incertitudes près, alors que $C$ varie. Les mesures sont donc compatibles avec **a = 1**.

L'intégration donne $\ln C(t)=\ln C_0-k_1t$. Pour $t$ en heures, la droite imprimée $\ln C=-0{,}0008\,t-4{,}6046$ donne $k_1\simeq 8\cdot 10^{-4}\ \mathrm{h^{-1}}$ à un chiffre significatif. L'ordonnée à l'origine correspond bien à $C_0\simeq 1{,}00\cdot10^{-2}\ \mathrm{mol\cdot L^{-1}}$.

Pour estimer l'**incertitude-type**, on relève les centres des barres de la figure 10.

$$
\begin{array}{c|rrrrr}
t\ (\mathrm{h}) &0&1&2&4&6\\
\ln C &-4{,}604&-4{,}606&-4{,}607&-4{,}608&-4{,}610\\ \hline
t\ (\mathrm{h}) &9&20&30&48&\\
\ln C &-4{,}612&-4{,}621&-4{,}629&-4{,}646&
\end{array}
$$

La régression sur ces neuf points donne une pente proche de $-8{,}46\cdot10^{-4}\ \mathrm{h^{-1}}$. L'énoncé ne précise pas le niveau de confiance des barres. On suppose que leurs demi-longueurs représentent des incertitudes-types indépendantes, soit environ 1,2 h sur $t$ et 0,0014 sur $\ln C$.

On simule 50 000 séries en tirant chaque coordonnée selon une loi normale centrée sur sa valeur lue et d'écart-type égal à l'incertitude retenue. Pour chaque série on ajuste une droite. L'écart-type des pentes donne $u(k_1)\simeq 3{,}7\cdot10^{-5}\ \mathrm{h^{-1}}$. Sous ces hypothèses, on obtient l'estimation graphique

$$\boxed{k_1(50\,{}^\circ\mathrm{C})\simeq (8{,}5\pm0{,}4)\cdot10^{-4}\ \mathrm{h^{-1}}}$$

### Q42
#### Solution
Loi d'Arrhenius : $\ln k_1 = \ln A - \frac{E_a}{R}\cdot\frac{1}{T}$. Coordonnées (T = θ + 273) :

$$
\begin{array}{c|c|c|c}
\theta\ ({}^\circ\mathrm{C}) & T\ (\mathrm{K}) & 10^3/T\ (\mathrm{K^{-1}}) & \ln k_1\\ \hline
72 & 345 & 2{,}899 & -4{,}48 \\
81 & 354 & 2{,}825 & -3{,}99 \\
95 & 368 & 2{,}717 & -2{,}54
\end{array}
$$

Régression linéaire de ln k₁ en fonction de 1/T : pente = –Eₐ/R ≈ –1,094·10⁴ K, d'où :

$$\boxed{E_a \approx 1{,}094\cdot 10^{4} \times 8{,}31\ \mathrm{J\cdot mol^{-1}} \approx 91\ \mathrm{kJ\cdot mol^{-1}}}$$

## Partie II — Extraction de l'or par cyanuration

### II.1 — Cyanuration de l'or

### Q43
#### Solution
Dans le complexe $[\mathrm{Au(CN)_2}]^-$, avec CN⁻ de charge –1 : $x + 2\times(-1) = -1$, donc :

$$\boxed{\text{nombre d'oxydation de l'or : } +\mathrm{I}}$$

### Q44
#### Solution
C'est une **réaction d'oxydoréduction** : l'or métallique Au(0) est oxydé en Au(I) (complexé), tandis que le dioxygène dissous O₂(0) est réduit en O(–II) (HO⁻). Les nombres d'oxydation de l'or et de l'oxygène changent au cours de la dissolution.

### II.2 — Adsorption par le charbon actif

### Q45
#### Solution
L'adsorption est exothermique. La relation de Van't Hoff donne

$$\frac{\mathrm{d}\ln K}{\mathrm{d}T}=\frac{\Delta_{\mathrm{ads}}H^\circ}{RT^2}<0.$$

La constante d'adsorption est donc **plus grande à 0 °C qu'à 80 °C**. Le refroidissement favorise la fixation du complexe sur le charbon, qui est récupéré par filtration. L'eau chaude favorise la désorption du complexe, que l'on retrouve dans le second filtrat.

### II.3 — Électrolyse permettant d'obtenir l'or métallique

### Q46
#### Solution
Schéma du dispositif :

```text
           Générateur (1,7 V, 20 mA)
       ┌── (+)                    (−) ──┐
    e⁻ ↑                                ↓ e⁻
       │                                │
  ┌────│────────────────────────────────│────┐
  │  Pb (+)                     acier (−)    │
  │  anode                       cathode     │
  │          filtrat à pH 14                 │
  │       ← anions         cations →         │
  └──────────────────────────────────────────┘
```

Dans les fils, les électrons vont de l'anode de plomb à la borne positive et de la borne négative à la cathode en laine d'acier. Dans le filtrat, les ions assurent le passage du courant.

### Q47
#### Solution
**Cathode (laine d'acier, réductions possibles)** :

$$\mathrm{[Au(CN)_2]^- + e^- = Au(s) + 2\,CN^-}$$

$$\mathrm{2\,H_2O + 2\,e^- = H_2(g) + 2\,HO^-}$$

**Anode (plomb, oxydation possible)** :

$$\mathrm{4\,HO^- = O_2(g) + 2\,H_2O + 4\,e^-}$$

Les autres espèces sont supposées électropassives d'après les données. Si du dioxygène dissous parvient à la cathode, il peut aussi y être réduit selon $\mathrm{O_2+2\,H_2O+4\,e^-\longrightarrow 4\,HO^-}$. On néglige ce courant parasite dans l'estimation suivante.

### Q48
#### Solution
À 298 K, en prenant les gaz à la pression standard, les deux potentiels d'équilibre de l'eau diminuent de $0{,}06\times14=0{,}84$ V. Pour le couple de l'or, aucun proton n'intervient. Faute de concentrations, on néglige la correction d'activité liée au complexe et à CN⁻. On estime ainsi les potentiels des branches en tenant compte des surpotentiels fournis.

- Sur l'acier, **le dépôt d'or** commence vers −0,60 V (couple rapide). Le dégagement de H₂ ne devient sensible que vers $-0{,}84-0{,}40=-1{,}24$ V.
- Sur le plomb, le potentiel d'équilibre du couple O₂/H₂O vaut $1{,}23-0{,}84=0{,}39$ V. Le **dégagement de dioxygène** devient sensible vers $0{,}39+0{,}60=0{,}99$ V.

Allure des courbes de courant partiel, en négligeant le dioxygène dissous et sans échelle de courant.

```text
    i
    ↑                                           ╱ O₂ (Pb)
    │                                          ╱
  0 ┼──────────┬──────────────┬───────────────┴────→ E (V)
    │         ╱ −1,24        ╱ −0,60        +0,99
    │        ╱              ╱
    │       ╱      ────────╯  Au (acier)
    │      ╱ H₂ (acier)
```

L'écart de potentiel à franchir pour déposer l'or est donc

$$U_{\min}\simeq 0{,}99-(-0{,}60)=1{,}59\ \mathrm{V}.$$

Les **1,7 V** appliqués laissent environ 0,11 V pour la chute ohmique et la polarisation supplémentaire à 20 mA. Il faudrait environ $0{,}99-(-1{,}24)=2{,}23$ V pour un dégagement notable de H₂ dans ce modèle.

### Q49
#### Solution
À intensité donnée, la **laine d'acier** offre une surface active supérieure à celle d'une plaque. La densité de courant est donc plus faible, ce qui limite l'appauvrissement local en complexe et favorise le dépôt d'or.

Le surpotentiel de dégagement de dioxygène est plus faible sur le **plomb** que sur l'acier (+0,6 V contre +1,0 V). Avec une anode d'acier, la tension requise serait de l'ordre de $1{,}39-(-0{,}60)=1{,}99$ V, supérieure à la tension disponible.

### Q50
#### Solution
Quantité d'or visée : $n(\mathrm{Au}) \approx 5{,}08\cdot 10^{-3}$ mol ($n = 1{,}0/197{,}0$). La réduction Au(I) + e⁻ → Au consomme 1 électron par atome d'or ; avec un rendement de 90 %, la charge nécessaire est :

$$Q = \frac{n\,F}{0{,}90} \approx 5{,}44\cdot 10^{2}\ \mathrm{C}$$

Durée à I = 20 mA = 2,0·10⁻² A :

$$\boxed{t = \frac{Q}{I} \approx 2{,}7\cdot 10^{4}\ \mathrm{s} \approx 7{,}6\ \mathrm{h}}$$

## Bilan

- **Problème 1 (chimie organique)** : stéréochimie (CIP R/S et E/Z, dénombrement : 2ⁿ avec 7 C* + 1 liaison stéréogène → 256 stéréoisomères), spectroscopies (IR : $\tilde{\nu}(\mathrm{C{=}O})$ aldéhyde conjugué ≈ 1 695 cm⁻¹ ; RMN ¹H : CHO ≈ 9,57 ppm, protons éthyléniques 4,6 – 7,0 ppm avec ³J trans/cis), mécanismes (addition nucléophile sur carbonyle, SN2, époxydation), groupes protecteurs orthogonaux (silyle/benzyle), CCM (polarité, Rf), Corey–Enders (SAMP), dérivatisation de Mosher (diastéréoisomères), pouvoir rotatoire et excès énantiomérique ([α] = –20,8 °·mL·g⁻¹·dm⁻¹).
- **Problème 2 (chimie des solutions et électrochimie)** : maille CFC (Z = 4, stœchiométrie KCN) ; solubilité $s=c^\circ\sqrt{K_s}$ ≈ 11 mol·L⁻¹ ; modèle des OM de CN⁻ (liaison triple, (ϕ₁)²(ϕ₂)²(π)⁴(σ)²) ; tampon phosphate pH 12,0 (54,8 g Na₃PO₄ + 94,6 g Na₂HPO₄ pour 1 L) ; Vₐ ≈ 8,78 L ; pKₐ lus sur le diagramme E–pH (≈ 3,7 et 9,2) ; $K^\circ=10^{4{,}8}$ pour HCN + HO⁻ ; oxydation lente de CN⁻ par l'eau (K° ≈ 5·10⁴) ; titrage de CN⁻ par Ag⁺ ($K^\circ = 10^{15{,}8}$, dernier point à 48 h) ; cinétique d'ordre 1, k₁ ≈ (8,5 ± 0,4)·10⁻⁴ h⁻¹ à 50 °C, Eₐ ≈ 91 kJ·mol⁻¹ ; cyanuration de l'or (Au(I), oxydoréduction par O₂), adsorption exothermique (Van't Hoff), électrolyse à pH 14 (U ≈ 1,6 V avec les surpotentiels, 1,7 V appliquée ; dépôt d'or à la cathode d'acier, O₂ au plomb), durée ≈ 7,6 h pour 1,0 g d'or à 90 %.
