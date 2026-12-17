# CCINP PC — Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2e3ae39111d44f8a5dda193fa035aaca151d0e5c#diff-47e4b78351bd2eb32f923cb0f3ceac8be149664ff344bc72e85ed6e3a88f35f2) |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2023 (épreuve PC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, chacun avec ses données en fin d'énoncé, et **50 questions** au total.

**Découpage et notions mobilisées** :

- **Problème 1 — Synthèse de l'épothilone A (Q1–Q25)** : chimie organique de synthèse. Partie I : stéréochimie (règles CIP, descripteurs R/S et E/Z, dénombrement des stéréoisomères). Parties II–V : mécanismes réactionnels (réduction, oxydation, addition nucléophile, SN2, Wittig, aldolisation, ozonolyse, époxydation), spectroscopies (IR, RMN ¹H : déplacements, couplages ²J/³J), dérivatisation de Mosher, méthode SAMP de Corey–Enders, groupes protecteurs orthogonaux (silyle/benzyle), CCM, synthèse supportée sur résine, pouvoir rotatoire et excès énantiomérique.
- **Problème 2 — Le cyanure de potassium (Q26–Q50)** : cristallochimie (maille CFC, stœchiométrie), dissolution (produit de solubilité), chimie des solutions (solutions tampons, pKₐ, diagramme E–pH, constantes d'équilibre), cinétique (loi de vitesse, ordre, énergie d'activation, Arrhenius), et procédé industriel d'extraction de l'or (oxydoréduction, adsorption, Van't Hoff, électrolyse : courbes i–E, surpotentiels, bilan de matière).

**Difficulté et gestion du temps** : 4 h pour 50 questions (≈ 4–5 min par question en moyenne). Le problème 2 est largement calculatoire et autonome : beaucoup de points rapides en Q26–Q27, Q31–Q34, Q38–Q42, Q43–Q45, Q50. Dans le problème 1, ne pas bloquer sur les mécanismes lourds (Q10, Q16, Q21, Q23) : les gagner point par point. Questions abordables à ne pas manquer : Q2–Q4 (stéréochimie), Q6, Q9 (spectroscopies avec les tableaux de données), Q12 (pouvoir rotatoire), Q26–Q27, Q30–Q34, Q38–Q42, Q43–Q45, Q48, Q50.

## Problème 1 — Synthèse de l'épothilone A

## Partie I — L'épothilone A

**Rappel de cours** : descripteurs stéréochimiques — règles de Cahn–Ingold–Prelog (priorités fondées sur Z, exploration sphère par sphère ; H dernier ; H à l'arrière, sens 1→2→3 horaire = R, antihoraire = S) ; descripteur E/Z d'une double liaison (priorités CIP de part et d'autre, groupes prioritaires du même côté = Z, opposés = E) ; un stéréoisomère de configuration correspond à chaque arrangement de n éléments stéréogènes indépendants : 2ⁿ (sauf forme méso).

### Q1
> [!INDICATION]
> Suivre les cinq flèches de la figure 2. Pour chaque groupe entouré, examiner les atomes voisins et la multiplicité des liaisons.

> [!INDICATION]
> Pour distinguer les deux groupes carbonylés, regarder quels atomes sont directement liés au carbone de chaque C=O.

#### Solution
Les cinq familles fonctionnelles entourées sur la figure 2 sont :

1. **Époxyde** (pont oxygéné entre C12 et C13).
2. **Alcool secondaire** (OH en C7).
3. **Cétone** (carbonyle en C5).
4. **Ester cyclique** (lactone, entre C1 et O16).
5. **Alcène** (double liaison C=C hors du macrocycle).

> [!METHODE]
> Pour nommer des familles fonctionnelles sur une structure complexe : lister les hétéroatomes et leurs environnements (O dans C=O, C–O–C, C–O–H, époxyde ; N/S dans un cycle aromatique), puis les insaturations.

### Q2
> [!INDICATION]
> Appliquer les règles CIP au carbone 7 : classer les quatre substituants (le OH, le H, et les deux chemins du cycle) par Z puis sphère par sphère.

> [!INDICATION]
> Placer le H (priorité 4) à l'arrière et lire le sens 1 → 2 → 3.

#### Solution
Au carbone 7, les règles de Cahn–Ingold–Prelog placent OH en premier et H en dernier (O > C > H). C6 et C8 présentent tous deux la liste (C, C, H). Au rang suivant, C5 donne (O, O, C), en comptant deux fois l'oxygène du carbonyle, tandis que C9 donne (C, H, H). Le chemin par C6 est donc prioritaire sur celui par C8. Avec H à l'arrière, le parcours OH → C6 → C8 est antihoraire.

$$\boxed{\text{carbone 7 de l'épothilone A naturelle : } S}$$

> [!PIEGE]
> Ne pas oublier que la priorité se lit sur les atomes directement liés d'abord (O > C > H), pas sur la taille du groupe.

### Q3
> [!INDICATION]
> Distinguer les substituants des deux carbones de la double liaison. Compléter les valences avec les hydrogènes implicites avant d'appliquer les règles CIP.

> [!INDICATION]
> Comparer les positions des deux groupes prioritaires : même côté = Z, côtés opposés = E.

#### Solution
Côté macrocycle, C15 est lié à (O, C, H) et prime sur le méthyle (H, H, H). À l'autre extrémité, le carbone du thiazole prime sur l'hydrogène implicite. Les deux groupes prioritaires se trouvent de côtés opposés.

$$\boxed{\text{descripteur } E}$$

### Q4
> [!INDICATION]
> Lister tous les éléments stéréogènes : compter les atomes de carbone asymétriques (quatre substituants différents) puis les doubles liaisons stéréogènes.

> [!INDICATION]
> Pour chaque élément stéréogène, compter les configurations possibles. Une symétrie interne peut-elle rendre deux combinaisons identiques ?

#### Solution
Éléments stéréogènes : **7 carbones asymétriques** (C3 et C7 des OH, C6 et C8 des méthyles, C12–C13 de l'époxyde, C15 de la chaîne thiazole) et **1 double liaison stéréogène** (E). Pas de symétrie interne, donc pas de forme méso :

$$\boxed{2^{7+1} = 256 \text{ stéréoisomères de configuration}}$$

> [!METHODE]
> Compter les éléments stéréogènes indépendants puis vérifier si une symétrie du squelette rend certaines des configurations équivalentes.

## Partie II — Synthèse du fragment I

**Rappel de cours** : réduction d'un ester par LiAlH₄ puis hydrolyse → alcool primaire ; oxydation ménagée d'un alcool primaire → aldéhyde, à contrôler pour éviter l'acide carboxylique. IR : $\tilde{\nu}(\mathrm{C{=}O})$ aldéhyde 1 720–1 740 cm⁻¹, abaissé à 1 660–1 705 cm⁻¹ par conjugaison. RMN ¹H : δ(CHO) = 9,1–10,3 ; protons éthyléniques 4,6–7,0 ; ³J trans = 12–18 Hz, ³J cis = 5–12 Hz, ²J gem < 3 Hz. Triphénylphosphine : P AX₃E₁ (pyramide trigonale), doublet non liant nucléophile → sel de phosphonium avec R–X. Organomagnésien allylique : addition nucléophile sur C=O puis hydrolyse → alcool ; création d'un seul centre asymétrique en milieu achiral à partir de réactifs achiraux → mélange racémique (optiquement inactif).

### Q5
> [!INDICATION]
> 1 est un ester (éthoxycarbonyle) : 2 est obtenu par réduction complète ; quel hydrure réduit les esters en alcool primaire ?

> [!INDICATION]
> Pour 2 → 3, que risque de devenir l'aldéhyde si l'oxydation se poursuit ?

> [!INDICATION]
> Le spectre IR de 3 (bande forte à 1 695 cm⁻¹, question suivante) oriente vers quelle fonction pour 3 ?

#### Solution
1 → 2 : réduction par **LiAlH₄** (THF) puis hydrolyse → alcool primaire 2. L'oxydation de 2 doit être **contrôlée** pour s'arrêter à l'aldéhyde 3, qui pourrait à son tour s'oxyder en acide carboxylique.

### Q6
> [!INDICATION]
> Comparer la position et l'intensité de la bande au tableau IR. Quel effet la conjugaison avec le thiazole peut-elle avoir ?

#### Solution
Bande de la vibration d'élongation $\tilde{\nu}(\mathrm{C{=}O})$ de l'**aldéhyde conjugué** au noyau thiazole de 3 (plage 1 660 – 1 705 cm⁻¹, forte) :

$$\boxed{\tilde{\nu}(\mathrm{C=O}) \text{ aldéhyde conjugué de } 3 \approx 1\,695\ \mathrm{cm^{-1}}}$$

### Q7
> [!INDICATION]
> Partir de la structure de 4 avant l'action de Ph₃P. Repérer les liaisons polarisées à l'aide des électronégativités.

> [!INDICATION]
> VSEPR de P dans Ph₃P : compter liaisons et doublets. Pourquoi le doublet non liant rend-il P nucléophile ?

#### Solution
Le schéma 2 donne **4 = CH₃–CH(Cl)–CHO**. Comme O et Cl sont plus électronégatifs que C, les liaisons C=O et C–Cl sont polarisées. Le **carbone du carbonyle** et le **carbone porteur de Cl** sont donc tous deux électrophiles.

Dans Ph₃P, le phosphore porte trois liaisons et un doublet non liant. Il est de type **AX₃E₁**, en **pyramide trigonale**. Son doublet lui permet d'attaquer le carbone porteur de Cl par SN2 pour donner le phosphonium **5**.

### Q8
> [!INDICATION]
> Comparer les squelettes de 7 et du fragment I. Quel groupe carboné faut-il apporter au carbone de l'aldéhyde ?

> [!INDICATION]
> Mécanisme classique d'un organomagnésien sur un aldéhyde. Les réactifs sont-ils chiraux ? Que vaut le pouvoir rotatoire d'un racémique ?

#### Solution
On peut choisir le **bromure d'allylmagnésium** $\mathrm{CH_2{=}CH{-}CH_2MgBr}$ pour 8.

On note 7 sous la forme R–CHO. Le doublet de la liaison C–Mg se déplace vers le carbone du carbonyle et le doublet π de C=O vers O. L'alcoolate issu de cette addition nucléophile est associé à $\mathrm{MgBr^+}$. Il est protoné lors de l'hydrolyse.

$$
\mathrm{R{-}CH(O^-){-}CH_2{-}CH{=}CH_2}
+\mathrm{H_2O}\longrightarrow
\mathrm{R{-}CH(OH){-}CH_2{-}CH{=}CH_2 + HO^-}
$$

Les réactifs et le milieu sont achiraux. Les deux faces du carbonyle plan de 7 sont donc attaquées avec la même probabilité. Les deux énantiomères de l'alcool homoallylique se forment en quantités égales. Le mélange **racémique** est **optiquement inactif** par compensation.

> [!PIEGE]
> « Optiquement inactif » ne veut pas dire « achiral » : chaque molécule est chirale, mais le mélange racémique a un pouvoir rotatoire nul.

### Q9
> [!INDICATION]
> Comparer les déplacements chimiques avec le tableau de données, puis repérer sur la figure 3 les protons du groupe qui disparaît et ceux du groupe introduit.

> [!INDICATION]
> Comparer les deux constantes de couplage aux plages des couplages cis et trans. Pourquoi le couplage géminal ne dédouble-t-il pas les signaux ?

#### Solution
- Le singulet à **9,57 ppm** est dû à $\mathrm{H}^e$ de l'aldéhyde 7 (9,1–10,3 ppm). Le carbone voisin ne porte aucun H. Ce signal disparaît.
- Le multiplet à **5,79–5,87 ppm** correspond à $\mathrm{H}^i$ du fragment I. Ce proton éthylénique est couplé aux deux H du CH₂ terminal et à $\mathrm{H}^g$ et $\mathrm{H}^h$.
- Le doublet à **5,02 ppm** est celui de $\mathrm{H}^j$, en position trans par rapport à $\mathrm{H}^i$ (17,1 Hz dans l'intervalle 12–18 Hz).
- Le doublet à **4,97 ppm** est celui de $\mathrm{H}^k$, en position cis par rapport à $\mathrm{H}^i$ (10,3 Hz dans l'intervalle 5–12 Hz).

Ces trois derniers signaux apparaissent dans le domaine éthylénique (4,6–7,0 ppm). Le couplage géminal entre les deux H terminaux est trop petit pour être résolu. Les deux énantiomères ont le même spectre dans CDCl₃. Les aires $A_e$ du singulet de 7 et $A_i$ du multiplet du produit comptent chacune pour un proton. La fraction de 7 transformée vaut donc $A_i/(A_e+A_i)$.

### Q10
> [!INDICATION]
> Repérer le groupe partant de 9 et le nucléophile du fragment I. Les liaisons aux deux centres stéréogènes sont-elles modifiées ?

#### Solution
L'alcool ROH est ici le fragment I. **10a** est son ester de Mosher.

En notant Th le groupe 2-méthylthiazol-4-yle et $\mathrm{R'=C(OCH_3)(CF_3)Ph}$ le groupe chiral de 9, on obtient

$$\mathrm{CH_2{=}CH{-}CH_2{-}CH(OCOR'){-}C(CH_3){=}CH{-}Th}.$$

La double liaison voisine de Th reste $E$. Les deux centres asymétriques conservent leur disposition du schéma 3. Au centre du fragment I, H est à l'arrière comme sur la figure 3. Au centre issu de 9, avec le carbonyle à gauche et Ph à droite, OMe est à l'avant et CF₃ à l'arrière.

Le doublet de l'oxygène de ROH attaque le carbone du carbonyle de 9 et les électrons π se déplacent sur O. L'intermédiaire $\mathrm{R'{-}C(O^-)(Cl){-}O^+(H){-}R}$ reforme C=O en expulsant Cl⁻. La pyridine déprotone alors l'ester protoné et donne **10a**.

### Q11
> [!INDICATION]
> 9 est chiral et énantiopur : que deviennent deux énantiomères après réaction avec une même molécule chirale énantiopure ?

> [!INDICATION]
> Quelles différences entre les spectres des deux dérivés permettraient de les doser ? Quelle conséquence a le caractère quantitatif de la réaction ?

#### Solution
10a et 10b ont la même configuration au centre issu de 9 et des configurations opposées au centre issu de l’alcool. Ce sont des **diastéréoisomères**. Propriétés physiques différentes → signaux RMN distincts ; la réaction quantitative 1:1 conserve les rapports : l'intégration de signaux distincts (OCH₃ du MTPA, protons du fragment) donne les proportions du mélange énantiomérique initial.

> [!METHODE]
> Dérivatisation chirale = convertir un mélange d'énantiomères en mélange de diastéréoisomères, séparables/quantifiables par des méthodes physiques classiques (RMN, CCM, HPLC).

### Q12
> [!INDICATION]
> Rappeler la définition du pouvoir rotatoire spécifique [α] = α/(l·c) et celle de l'excès énantiomérique ee = (majoritaire – minoritaire)/total.

> [!INDICATION]
> Additionner les angles de rotation des deux énantiomères en tenant compte des signes opposés de leurs pouvoirs rotatoires spécifiques.

#### Solution
L'excès énantiomérique est $ee = 0{,}985 - 0{,}015 = 0{,}970$. D'après la loi de Biot, $\alpha = l\,c\,ee\,[\alpha]_D^{22}(\text{fragment I})$. En divisant l'angle de −0,202° par la longueur de 1,00 dm et la concentration totale de 0,0100 g·mL⁻¹, on obtient pour le mélange $[\alpha]_{\text{mélange}} = -20{,}2\,{}^\circ\!\cdot\mathrm{mL\cdot g^{-1}\cdot dm^{-1}}$.

$$\boxed{[\alpha]_D^{22}(\text{fragment I}) = \frac{-20{,}2}{0{,}970} \approx -20{,}8\ °\cdot\mathrm{mL\cdot g^{-1}\cdot dm^{-1}}}$$

> [!PIEGE]
> Ne pas diviser par la fraction massique du majoritaire (0,985) mais par l'excès énantiomérique (0,970) : la fraction d'énantiomère "utile" est (0,985 – 0,015).

## Partie III — Synthèse du fragment II

**Rappel de cours** : pour comparer les deux carbonyles, examiner à la fois l'encombrement et l'effet inductif des substituants. Pour la silylation, comparer les groupes partants à partir des acidités de leurs acides conjugués. Une coupure de double liaison se caractérise par un bilan des nombres d'oxydation.

### Q13
> [!INDICATION]
> 11 est un β-cétoaldéhyde : comparer l'électrophilie des deux carbonyles (encombrement, effet inductif).

#### Solution
Dans 11, la cétone porte deux groupes carbonés donneurs par effet inductif, alors que l'aldéhyde porte un groupe carboné et un H. Le carbone de l'**aldéhyde** est ainsi plus électrophile et moins encombré. L'allylborane, assimilé à un organomagnésien, s'y additionne préférentiellement. L'hydrolyse fournit l'alcool **homoallylique** 12, de motif –CH(OH)–CH₂–CH=CH₂. La cétone reste intacte.

### Q14
> [!INDICATION]
> 13a = TBS–OTf, 13b = TBS–Cl. Comparer les groupes partants –OSO₂CF₃ et –Cl via les pKₐ donnés (CF₃SO₃H : –14,7 ; HCl : –5,9).

> [!INDICATION]
> Rappel : plus l'acide conjugué du groupe partant est fort (pKₐ faible), plus le groupe partant est bon.

#### Solution
CF₃SO₃H (pKₐ = –14,7) est bien plus fort que HCl (–5,9) : CF₃SO₃⁻ est une base beaucoup plus faible que Cl⁻ (charge délocalisée sur SO₃, effet –I de CF₃), donc **meilleur groupe partant** → substitution sur le silicium beaucoup plus rapide avec 13a :

$$\boxed{\text{silylation plus rapide avec le triflate 13a}}$$

### Q15
> [!INDICATION]
> Suivre séparément les deux carbones de la double liaison de 14 jusque dans 15 et 16. Combien d'hydrogènes porte chacun d'eux ?

> [!INDICATION]
> Rappel : dans un composé organique, C–H compte –1, C–C compte 0, C=O compte +2 pour le carbone.

#### Solution
Dans le schéma 4, la double liaison de 14 est terminale. Pour le carbone, chaque liaison C–H compte pour −1, une liaison C–C pour 0 et une double liaison C=O pour +2.

- Le carbone de –CH= passe de −1 à +1 dans le groupe –CHO de 15.
- Le carbone de =CH₂ passe de −2 à 0 dans le méthanal H₂C=O (16).

Les deux nombres d'oxydation augmentent, ce qui justifie le terme **coupure oxydante**.

$$\boxed{\Delta n.o. = +2 \text{ par carbone, transformation oxydante}}$$

## Partie IV — Synthèse du fragment III

**Rappel de cours** : méthode SAMP de Corey–Enders (hydrazone chirale → LDA → azaénolate E → alkylation → ozonolyse régénérant le carbonyle) ; réduction d’un aldéhyde par NaBH₄ (transfert d’hydrure puis protonation) ; CCM sur SiO₂ (les composés polaires migrent moins, Rf faible) ; protections orthogonales (éther de benzyle clivé par H₂/Pd, éther de silyle clivé par F⁻).

### Q16
> [!INDICATION]
> Le document 1 décrit la séquence complète : condensation avec la SAMP, déprotonation par LDA, alkylation par R³X, ozonolyse. Quels composés A–E jouent le rôle de l'aldéhyde et de l'halogénure ?

> [!INDICATION]
> Deux couples aldéhyde–iodure donnent le bon squelette. Comparer les places de R¹ et de R³ dans le document 1 à celles des substituants dans le schéma 5.

#### Solution
On choisit le propanal **A**, l'auxiliaire chiral **E** (SAMP, noté $\mathrm{H_2N{-}N^*}$, où $\mathrm{N^*}$ représente le reste cyclique) et l'iodure **C**, noté $\mathrm{I{-}L}$ avec $\mathrm{L=(CH_2)_4{-}O{-}CH_2Ph}$.

Dans le document 1, cela revient à prendre $R^1=\mathrm{Me}$, $R^2=\mathrm{H}$ et $R^3=\mathrm{L}$.

1. La condensation de **A** avec **E** à 60 °C donne l'hydrazone $\mathrm{CH_3{-}CH_2{-}CH{=}N{-}N^*}$.
2. Le diisopropylamidure de lithium (LDA) dans le THF à 0 °C donne l'azaénolate $(E)$ de formule $\mathrm{CH_3{-}CH{=}CH{-}N^{-}{-}N^*}$, associé à $\mathrm{Li^+}$.
3. Le piégeage par **C** de −100 à 0 °C donne l'hydrazone alkylée $\mathrm{CH_3{-}CH(L){-}CH{=}N{-}N^*}$, avec L vers l'avant à la place de $R^3$ sur le dessin du document 1.
4. L'ozonolyse dans CH₂Cl₂ à −78 °C régénère la SAMP et donne **17**, $\mathrm{OHC{-}CH(CH_3){-}(CH_2)_4{-}O{-}CH_2Ph}$.

Au carbone asymétrique de 17, l'ordre des priorités est CHO > L > Me > H. Dans le dessin du document 1, H est à l'arrière et le parcours CHO → L → Me est antihoraire. On obtient donc la configuration **S** du schéma 5, où Me est à l'arrière et H à l'avant. Partir de B et alkyler par D intervertirait L et Me et donnerait l'autre énantiomère.

### Q17
> [!INDICATION]
> Comparer les fonctions de 17 et 18. Quel fragment de l'ion tétrahydroborate peut s'additionner au carbonyle et quel rôle peut ensuite jouer le méthanol ?

#### Solution
Il s'agit d'une **réduction de l'aldéhyde en alcool primaire** par NaBH₄ dans le méthanol à 0 °C. On note $\mathrm{R=CH(CH_3){-}(CH_2)_4{-}O{-}CH_2Ph}$ le groupe dont la configuration est conservée.

Le doublet d'une liaison B–H de $\mathrm{BH_4^-}$ se déplace vers le carbone du carbonyle de 17, tandis que le doublet π de C=O se reporte sur O. Dans le modèle du transfert d'hydrure, on obtient l'alcoolate $\mathrm{R{-}CH_2O^-}$. Il prélève un proton du méthanol.

$$\mathrm{R{-}CH_2O^- + CH_3OH \longrightarrow R{-}CH_2OH + CH_3O^-}$$

L'alcool $\mathrm{R{-}CH_2OH}$ est **18**.

### Q18
> [!INDICATION]
> Sur SiO₂ polaire, quel composé migre le moins : l'aldéhyde 17 ou l'alcool 18 ? Penser aux liaisons hydrogène avec les silanols.

> [!INDICATION]
> Quelle piste renseigne sur la quantité de réactif restant sans apport du témoin ? Comparer les deux dernières plaques.

#### Solution
- La **tache haute** ($R_f \simeq 0{,}55$) correspond à **17**, comme le montre le témoin du dépôt 1.
- La **tache basse** ($R_f \simeq 0{,}25$) correspond à **18**. Son groupe OH forme des liaisons hydrogène avec les silanols de la silice et renforce sa rétention.

Le dépôt 2 contient du témoin 17 ajouté au prélèvement. Il présente donc les deux taches même en fin de réaction. Dans le **dépôt 3**, le seul constitué du prélèvement sans ajout, la tache de 17 est réduite à une trace dès **15 min** et n'évolue plus à 20 min. La transformation peut être considérée comme pratiquement totale vers 15 min, dans la limite de détection de la CCM.

### Q19
> [!INDICATION]
> Document 2 : les deux protections sont orthogonales (H₂/Pd coupe Bn pas Si ; F⁻ coupe Si pas Bn). Sur quel alcool la silylation est-elle sélective ?

> [!INDICATION]
> Si l'on débenzylait d'abord, que deviendrait la sélectivité de la silylation ?

#### Solution
Silylation d'abord sur l'OH libre (l'autre étant sous forme d'éther de benzyle, inerte), puis débenzylation (H₂/Pd) libérant l'autre OH sans toucher au silyle : l'orthogonalité rend l'ordre compatible, et la sélectivité impose cet ordre (débenzylation d'abord → diol → silylation non sélective).

### Q20
> [!INDICATION]
> Combien de fonctions alcool 21 possède-t-il ? Tenir compte du nombre d'équivalents de NaH et identifier l'acide conjugué de l'ion hydrure.

#### Solution
Le composé 21 est le butane-1,4-diol. Avec un équivalent de NaH, un seul des deux groupes OH équivalents est déprotoné. L'hydrure capte un proton et forme du **dihydrogène**.

$$\mathrm{HO{-}(CH_2)_4{-}OH + NaH \longrightarrow HO{-}(CH_2)_4{-}O^-\,Na^+ + H_2(g)}$$

L'intermédiaire **[22]** est donc le monoalcoolate de sodium $\mathrm{HO{-}(CH_2)_4{-}O^-\,Na^+}$.

### Q21
> [!INDICATION]
> Repérer le carbone directement lié au chlore sur le schéma 6. Quelle partie de [22] est nucléophile ?

> [!INDICATION]
> Suivre la liaison au support et le devenir de chacun des deux atomes d'oxygène du diol de départ.

#### Solution
En notant P la résine, le dérivé chloré du schéma 6 s'écrit $\mathrm{P{-}CH_2Cl}$. L'oxygène chargé de [22] attaque le carbone du groupe –CH₂Cl du côté opposé à Cl. Simultanément, le doublet de la liaison C–Cl se déplace sur Cl. Cette **substitution nucléophile bimoléculaire** forme un éther (synthèse de Williamson).

$$\mathrm{P{-}CH_2Cl + {}^-O{-}(CH_2)_4{-}OH \longrightarrow P{-}CH_2{-}O{-}(CH_2)_4{-}OH + Cl^-}$$

Après traitement aqueux, **23** est l'éther $\mathrm{P{-}CH_2{-}O{-}(CH_2)_4{-}OH}$, qui porte encore un alcool primaire libre.

### Q22
> [!INDICATION]
> Comparer l'extrémité libre de 23 à celle de 24. Pourquoi une substitution directe par I⁻ serait-elle difficile ?

> [!INDICATION]
> Chercher comment convertir l'alcool en un dérivé porteur d'un bon groupe partant. Vérifier que l'éther lié au support reste intact.

#### Solution
Le groupe OH terminal de 23 est un mauvais groupe partant. On l'active sans rompre la liaison à la résine P.

1. Le chlorure de tosyle (TsCl) en présence de pyridine transforme 23 en tosylate $\mathrm{P{-}CH_2{-}O{-}(CH_2)_4{-}O{-}SO_2{-}C_6H_4{-}CH_3}$ (méthyle en para).
2. Avec NaI dans l'acétone, I⁻ attaque par SN2 le carbone primaire portant le groupe OTs. Le départ de l'ion tosylate donne l'iodure **24**, toujours fixé à la résine.

$$\boxed{\mathrm{P{-}CH_2{-}O{-}(CH_2)_4{-}I}}$$

## Partie V — Accès à l'épothilone A

**Rappel de cours** : une base forte peut former un énolate si elle est en quantité suffisante pour déprotoner d'abord les fonctions plus acides. Un énolate peut s'additionner à un carbonyle. Pour former un ester, identifier l'origine des deux parties du motif –COO– et choisir une méthode d'activation compatible avec les autres fonctions.

### Q23
> [!INDICATION]
> Repérer les protons acides du fragment II à l'aide des pKₐ. De quel côté de la cétone peut-on former l'énolate ?

> [!INDICATION]
> Retrouver dans 26 la liaison formée entre les fragments II et III. Quelle fonction du fragment III fournit le nouvel alcool ?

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
> [!INDICATION]
> Suivre dans 27 l'oxygène de l'alcool du fragment I et le carbonyle de l'acide de 26. Comment augmenter la réactivité du groupe carboxyle ?

#### Solution
Le groupe **carboxyle de 26** réagit avec l'**alcool du fragment I**. Le groupe OH encombré de 26 reste libre. On peut activer le carboxyle en chlorure d'acyle, par exemple avec SOCl₂, puis faire réagir ce dérivé en milieu anhydre avec un léger excès du fragment I en présence de pyridine.

$$\mathrm{R{-}COCl + HO{-}R' \longrightarrow R{-}COO{-}R' + HCl}$$

La forte réactivité du chlorure d'acyle et le piégeage de HCl par la pyridine favorisent une conversion quasi totale en ester **27**. Le milieu anhydre limite l'hydrolyse concurrente du chlorure d'acyle.

### Q25
> [!INDICATION]
> Comparer le cycle de 28 à celui de l'épothilone A. Quel réactif permet de former directement le cycle à trois chaînons ?

> [!INDICATION]
> Comparer les formules brutes. Quel autre site de 28 pourrait subir la même transformation ?

#### Solution
Un **peracide** tel que le mCPBA époxyde la double liaison C12=C13 du macrocycle de 28 pour donner l'épothilone A.

Le sous-produit C₂₆H₃₉NO₇S contient un oxygène de plus que l'épothilone A, sans changement du nombre d'hydrogènes. Le composé 28 possède aussi une double liaison C=C sur la chaîne latérale. Son époxydation en plus de celle du macrocycle conduit au **diépoxyde de 28**, sous-produit attendu.

## Problème 2 — Le cyanure de potassium

## Partie I — Structure et synthèse du cyanure de potassium

**Rappel de cours** : maille CFC (8 sommets × 1/8 + 6 faces × 1/2 = 4 motifs ; sites octaédriques = centre + 12 milieux d'arêtes × 1/4 = 4) ; dissolution et produit de solubilité (sel 1:1 en solution idéale) ; modèle des OM d'une diatomique à 10 électrons de valence (CN⁻, comme N₂) ; solution tampon (acide faible + base conjuguée, pH ≈ pKₐ ± 1, Henderson–Hasselbalch) ; diagramme E–pH (frontière acido-basique verticale à pH = pKₐ ; domaine de stabilité de l'eau entre les deux droites pointillées) ; cinétique (loi de vitesse, ordre, intégration, Arrhenius).

### Q26
> [!INDICATION]
> CN⁻ en CFC, K⁺ dans tous les sites octaédriques : compter les motifs par maille (sommets, faces, centre, arêtes).

#### Solution
La maille de côté $a$ est représentée par trois coupes horizontales à superposer. Sur chaque ligne et chaque colonne, les positions successives sont espacées de $a/2$.

```text
  z = 0       z = a/2       z = a
  A B A        B A B        A B A
  B A B        A B A        B A B
  A B A        B A B        A B A

  A = CN⁻      B = K⁺
```

Les anions occupent les sommets et les centres des faces. Les cations occupent les milieux des arêtes et le centre du cube.

CN⁻ : $8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4$ ; K⁺ : $1 + 12 \times \frac{1}{4} = 4$.

$$\boxed{Z = 4\ \text{KCN par maille : stœchiométrie KCN vérifiée}}$$

### Q27
> [!INDICATION]
> Écrire la dissolution KCN(s) = K⁺ + CN⁻ et exprimer $K_s$ avec $pK_s = -2{,}08$. En négligeant la basicité de CN⁻, quelle relation lie la solubilité $s$ à $K_s$ ?

#### Solution
Chaque mole de KCN dissoute fournit une mole de chaque ion. En négligeant la basicité de CN⁻ et en supposant la solution idéale, $K_s=(s/c^\circ)^2=10^{2{,}08}$, où $c^\circ=1\ \mathrm{mol\cdot L^{-1}}$. On obtient un ordre de grandeur.

$$\boxed{s = c^\circ 10^{1{,}04} \approx 11\ \mathrm{mol\cdot L^{-1}}}$$

(soit environ 7·10² g·L⁻¹ avec M(KCN) = 65,1 g·mol⁻¹). Solubilité très supérieure à 1 mol·L⁻¹ : KCN est bien « très soluble dans l'eau ».

### Q28
> [!INDICATION]
> Repérer l'axe C–N et les plans nodaux sur la figure 8. Comparer les couleurs des lobes qui se font face, puis utiliser les dégénérescences de la figure 7.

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

> [!METHODE]
> Pour b et d, les lobes orientés selon l'axe de profondeur se superposent en projection. Les comparer respectivement à f et à a, vues de côté.

### Q29
> [!INDICATION]
> Remplir les 10 électrons sur les niveaux de Q28 ; calculer l'indice de liaison (liants – antiliants)/2.

> [!INDICATION]
> Pour le schéma de Lewis, compléter l'octet de chacun des deux atomes. Calculer les charges formelles par comptage des électrons attribués à chaque atome.

#### Solution
Le carbone apporte 4 électrons de valence, l'azote 5 et la charge négative un électron de plus. Les 10 électrons remplissent les cinq niveaux de plus basse énergie.

$$\boxed{(\phi_1)^2(\phi_2)^2(\phi_3)^2(\phi_4)^2(\phi_5)^2}$$

Les huit électrons liants et les deux électrons antiliants donnent un indice de liaison $(8-2)/2=3$. Les contributions de $\varphi_1$ et $\varphi_2$ se compensent. Il reste une liaison σ et deux liaisons π.

Le schéma de Lewis $[{:}\mathrm{C}{\equiv}\mathrm{N}{:}]^-$ donne lui aussi une **liaison triple**, avec un doublet non liant sur chaque atome. La charge formelle du carbone vaut $4-(2+3)=-1$, celle de l'azote est nulle. L'orbitale occupée la plus haute $\varphi_5$ est liante et sa seule forme ne permet pas d'attribuer la charge réelle aux atomes. Les deux premières orbitales vacantes sont les orbitales $\pi^*$ dégénérées.

### Q30
> [!INDICATION]
> Quelles sont les deux espèces d'un tampon acide-base, et pourquoi le pH résiste-t-il aux ajouts d'acide/base et à la dilution ?

#### Solution
Mélange **acide faible + base conjuguée en proportions comparables** ; pH ≈ pKₐ ± 1 ; le pH varie très peu lors d'ajouts modérés d'acide/base ou d'une dilution modérée.

### Q31
> [!INDICATION]
> À pH = 12,0, quel couple phosphoré a un pKₐ proche (7,2 ou 12,3) ? Appliquer Henderson–Hasselbalch avec la concentration totale 1,0 mol·L⁻¹.

> [!INDICATION]
> Retrouver les masses des solides Na₃PO₄ et Na₂HPO₄ à partir des concentrations et des masses molaires ; décrire le protocole (dissolution, fiole jaugée 1,0 L).

#### Solution
Le pKₐ du couple HPO₄²⁻/PO₄³⁻ est 12,3, le plus proche du pH visé. La relation de Henderson–Hasselbalch donne

$$r=\frac{[\mathrm{PO_4^{3-}}]}{[\mathrm{HPO_4^{2-}}]}=10^{12{,}0-12{,}3}\approx 0{,}501.$$

La somme des deux concentrations vaut 1,0 mol·L⁻¹, les formes plus protonées étant négligeables. On en déduit 0,334 mol·L⁻¹ de PO₄³⁻ et 0,666 mol·L⁻¹ de HPO₄²⁻. On assimile les activités aux concentrations rapportées à la concentration standard. En première approximation, on néglige la quantité de phosphate hydrolysé devant les quantités introduites, car la concentration en HO⁻ à pH 12,0 est de 0,010 mol·L⁻¹ pour 1,0 mol·L⁻¹ de phosphates.

Pour 1,0 L, il faut au total 1,0 mol de sels. En utilisant les masses molaires des sels anhydres, on obtient

$$\boxed{m(\mathrm{Na_3PO_4}) = \frac{r}{1+r}\times 164{,}0\ \mathrm{g} \approx 54{,}8\ \mathrm{g}}$$

$$\boxed{m(\mathrm{Na_2HPO_4}) = \frac{1}{1+r}\times 142{,}0\ \mathrm{g} \approx 94{,}6\ \mathrm{g}}$$

Peser ces masses de sels anhydres, les dissoudre dans environ 800 mL d'eau distillée, puis transvaser quantitativement dans une fiole jaugée de 1,0 L. Compléter au trait avec de l'eau distillée, homogénéiser et vérifier le pH au pH-mètre. Les deux formes sont en proportions comparables, ce qui assure l'effet tampon.

> [!METHODE]
> On peut contrôler l'approximation en tenant compte de l'hydrolyse $\mathrm{PO_4^{3-}+H_2O\rightleftharpoons HPO_4^{2-}+HO^-}$. Pour 0,010 mol de HO⁻ formée, la quantité de PO₄³⁻ diminue d'autant et celle de HPO₄²⁻ augmente d'autant. Avec les masses proposées, le pH estimé devient $12{,}3+\log_{10}(0{,}324/0{,}676)\simeq11{,}98$, soit 12,0 à la précision demandée.

> [!PIEGE]
> Le pKₐ de 7,2 est celui du couple H₂PO₄⁻/HPO₄²⁻. À pH 12,0, le rapport des concentrations de ces deux ions vaut seulement $10^{7{,}2-12{,}0}$.

### Q32
> [!INDICATION]
> Écrire le bilan de matière de HCN + HO⁻ = H₂O + CN⁻ (quantitative, 1:1) pour 1,00 kg de KCN : calculer n(KCN) avec M = 65,1 g·mol⁻¹, puis Vₐ = n/Cₐ.

#### Solution
La réaction consomme une mole de HCN par mole de KCN formée. La masse molaire de KCN vaut 65,1 g·mol⁻¹. Il faut donc $n(\mathrm{HCN})=1\,000/65{,}1\simeq 15{,}4\ \mathrm{mol}$. On divise cette quantité, sans arrondi intermédiaire, par la concentration $C_a$.

$$\boxed{V_a = \frac{1\,000}{65{,}1\times 1{,}75}\ \mathrm{L}\approx 8{,}78\ \mathrm{L}}$$

### Q33
> [!INDICATION]
> Sur un diagramme E–pH, une frontière sans échange d'électrons (acido-basique) est verticale : à quelle condition de concentrations, et à quel pH ?

#### Solution
Frontière verticale à pH = pKₐ (égalité des concentrations à la frontière, convention de tracé). Lecture figure 9 :

$$\boxed{pK_a(\mathrm{HOCN/CNO^-}) \approx 3{,}7}$$

$$\boxed{pK_a(\mathrm{HCN/CN^-}) \approx 9{,}2}$$

### Q34
> [!INDICATION]
> Exprimer la constante de HCN + HO⁻ = H₂O + CN⁻ à partir de Kₐ(HCN) et Kₑ. Que vaut [HO⁻] à pH 12, et le rapport [CN⁻]/[HCN] à l'équilibre ?

#### Solution
La constante de la réaction vaut $K^\circ=K_a/K_e\simeq 6{,}3\cdot 10^4$. À pH 12,0, on a $[\mathrm{HO^-}]=10^{-2}\ \mathrm{mol\cdot L^{-1}}$. Le rapport des concentrations vaut donc $K^\circ[\mathrm{HO^-}]/c^\circ$, soit

$$\frac{[\mathrm{CN^-}]}{[\mathrm{HCN}]}=10^{12{,}0-9{,}2}\approx 6{,}3\cdot 10^2$$

La fraction transformée vaut environ $631/(1+631)$, soit 99,84 %. La réaction est **quantitative**.

### Q35
> [!INDICATION]
> En milieu désaéré, comparer à un même pH la frontière du couple CNO⁻/CN⁻ et la limite inférieure du domaine de stabilité de l'eau.

> [!INDICATION]
> Écrire les deux demi-équations en milieu basique. Que vaut le quotient de réaction à la frontière entre anions pour une pression standard du gaz ?

#### Solution
Dans la zone basique où CN⁻ prédomine sur HCN, la frontière CNO⁻/CN⁻ se trouve sous la droite de réduction de l'eau. Les domaines de stabilité de **CN⁻ et de l'eau sont disjoints**. L'eau peut donc oxyder CN⁻ en CNO⁻ en se réduisant en H₂. Les demi-équations s'écrivent

$$
\begin{aligned}
\mathrm{CN^- + 2\,HO^-} &\longrightarrow \mathrm{CNO^- + H_2O + 2\,e^-}\\
\mathrm{2\,H_2O + 2\,e^-} &\longrightarrow \mathrm{H_2 + 2\,HO^-}.
\end{aligned}
$$

$$\boxed{\mathrm{CN^- + H_2O = CNO^- + H_2(g)}}$$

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
> [!INDICATION]
> Comment ralentir la réaction dès le prélèvement pour conserver la quantité de CN⁻ à doser ?

#### Solution
On réalise une **trempe thermique** en refroidissant brutalement l'échantillon dans un bain d'eau glacée. Le titrage rapide du prélèvement refroidi permet de doser la quantité de CN⁻ présente à l'instant choisi.

### Q37
> [!INDICATION]
> Quelles électrodes permettent de suivre l'activité des ions Ag⁺ par une mesure de tension ? Quels ions faut-il éviter d'introduire avec la référence ?

#### Solution
On ajoute la solution d'AgNO₃ à la burette dans le prélèvement sous agitation magnétique. Un millivoltmètre à haute impédance mesure, à courant quasi nul, la différence $E_{\mathrm{Ag}}-E_{\text{réf}}$ entre un **fil d'argent** et une **électrode de référence** de potentiel constant. On peut utiliser une électrode au calomel saturée reliée au bécher par un pont de nitrate de potassium pour éviter l'apport de chlorures, qui précipiteraient avec Ag⁺.

À 298 K, la relation de Nernst donne

$$E_{\mathrm{Ag}}=E^\circ(\mathrm{Ag^+/Ag})+0{,}06\ \mathrm{V}\,\log_{10}\!\left(\frac{[\mathrm{Ag^+}]}{c^\circ}\right).$$

Avant l'équivalence, la précipitation d'AgCN maintient la concentration en Ag⁺ libre très faible. L'apparition d'un excès d'Ag⁺ provoque un **saut de potentiel** qui repère l'équivalence.

### Q38
> [!INDICATION]
> Quel solide peut se former d'après les produits de solubilité fournis ? Comparer le sens de la réaction de titrage à celui de la dissolution.

#### Solution
Dans le modèle de l'énoncé, le titrage repose sur la précipitation du cyanure d'argent.

$$\mathrm{Ag^+ + CN^- = AgCN(s)}$$

$$K^\circ = \frac{1}{K_s} \approx 6\cdot 10^{15} \gg 10^{4}$$

Réaction quantitative : titrage possible, saut de potentiel net.

### Q39
> [!INDICATION]
> Utiliser la stœchiométrie à l'équivalence pour calculer la concentration puis son logarithme. Chercher le point expérimental voisin sur la figure 10.

#### Solution
À l'équivalence, la stœchiométrie 1:1 donne $C(t)V'=C_{\mathrm{Ag}}V_{\text{Ag,éq}}$. On trouve

$$C(t) = \frac{C_{\mathrm{Ag}}\,V_{\text{Ag,éq}}}{V'} \approx 9{,}62\cdot 10^{-3}\ \mathrm{mol\cdot L^{-1}}$$

$$\ln C(t) = \ln(9{,}62\cdot 10^{-3}) \approx -4{,}644$$

L'unique point voisin est le **dernier point expérimental** de la figure 10, à **48 h**. Son ordonnée graphique est d'environ −4,646, légèrement différente de celle déduite du titrage. Inverser la droite de régression aux coefficients arrondis donnerait 49 h, qui ne correspond à aucun prélèvement représenté.

### Q40
> [!INDICATION]
> Quelle grandeur mesurable dépend des conductivités molaires ioniques fournies ? Suivre les ions présents avant et après l'équivalence en tenant compte de la dilution.

#### Solution
On peut suivre le titrage par **conductimétrie**. Le volume versé $V$ est comparable au volume initial $V_0$ dans le bécher, qui comprend l'eau éventuellement ajoutée lors de la trempe. Pour éliminer l'effet de dilution, on trace

$$\sigma_{\mathrm{corr}}(V)=\sigma(V)\frac{V_0+V}{V_0}.$$

La contribution des ions spectateurs devient constante. D'après la loi de Kohlrausch, les pentes sont proportionnelles aux variations suivantes de conductivité molaire ionique, exprimées en mS·m²·mol⁻¹.

- Avant l'équivalence, chaque ion Ag⁺ précipite un ion CN⁻, remplacé en solution par NO₃⁻. La différence $7{,}1-7{,}8=-0{,}7$ donne une faible décroissance.
- Après l'équivalence, Ag⁺ et NO₃⁻ s'accumulent. La somme $6{,}2+7{,}1=13{,}3$ donne une croissance marquée.

L'intersection des deux portions de droite donne le volume équivalent. On en déduit $C(t)=C_{\mathrm{Ag}}V_{\text{Ag,éq}}/V'$ avec le volume du prélèvement initial.

### Q41
> [!INDICATION]
> Exprimer la dérivée de $\ln C$ en fonction de $C$ et de l'ordre $a$. Dans quel cas est-elle constante ?

> [!INDICATION]
> Distinguer le pas des graduations et la demi-longueur des barres d'erreur. Comment simuler plusieurs séries de mesures pour évaluer la dispersion de la pente ?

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
> [!INDICATION]
> Loi d'Arrhenius : ln k₁ = ln A – Eₐ/(RT). Tracer ln k₁ en fonction de 1/T (T = θ + 273) avec les 3 points du tableau 1 ; la pente vaut –Eₐ/R.

#### Solution
Avec les trois températures absolues 345, 354 et 368 K, les couples $(10^3/T,\ln k_1)$ sont approximativement (2,899 ; −4,48), (2,825 ; −3,99) et (2,717 ; −2,54). La régression de $\ln k_1$ en fonction de $1/T$ sur les valeurs non arrondies donne une pente $-E_a/R\simeq -1{,}094\cdot10^4\ \mathrm{K}$.

$$\boxed{E_a \approx 1{,}094\cdot 10^{4} \times 8{,}31\ \mathrm{J\cdot mol^{-1}} \approx 91\ \mathrm{kJ\cdot mol^{-1}}}$$

## Partie II — Extraction de l'or par cyanuration

**Rappel de cours** : la somme du nombre d'oxydation de l'or et des charges des ligands donne la charge du complexe. En électrolyse, l'oxydation se produit à l'anode et la réduction à la cathode. Pour déterminer la tension à appliquer, tenir compte du pH, des surpotentiels et de la chute ohmique. La charge transférée vaut $Q=It=n_{\text{électrons}}F$.

### II.1 — Cyanuration de l'or

### Q43
> [!INDICATION]
> Comment relier le nombre d'oxydation de l'or aux charges des deux ligands et à la charge du complexe ?

#### Solution
Les deux ligands cyanure portent chacun une charge −1. Pour le nombre d'oxydation $x$ de l'or, on a $x+2(-1)=-1$.

$$\boxed{\text{n.o. de l'or dans } [\mathrm{Au(CN)_2}]^- : +\mathrm{I}}$$

### Q44
> [!INDICATION]
> Quels éléments changent de nombre d'oxydation dans 4 Au + 8 CN⁻ + O₂ + 2 H₂O = 4 [Au(CN)₂]⁻ + 4 HO⁻ ?

#### Solution
**Oxydoréduction** : Au(0) → Au(I) (oxydé) ; O₂(0) → O(–II) dans HO⁻ (réduit). L'oxygène dissous est l'oxydant.

### II.2 — Adsorption par le charbon actif

### Q45
> [!INDICATION]
> L'adsorption est exothermique. Quel signe la relation de Van't Hoff donne-t-elle à la dérivée de $\ln K$ par rapport à la température ?

> [!INDICATION]
> Pour chaque filtration, repérer la phase dont on souhaite récupérer le complexe.

#### Solution
L'adsorption est exothermique. La relation de Van't Hoff donne

$$\frac{\mathrm{d}\ln K}{\mathrm{d}T}=\frac{\Delta_{\mathrm{ads}}H^\circ}{RT^2}<0.$$

La constante d'adsorption est donc **plus grande à 0 °C qu'à 80 °C**. Le refroidissement favorise la fixation du complexe sur le charbon, qui est récupéré par filtration. L'eau chaude favorise la désorption du complexe, que l'on retrouve dans le second filtrat.

### II.3 — Électrolyse permettant d'obtenir l'or métallique

### Q46
> [!INDICATION]
> À quelle borne relier l'électrode où les ions complexes reçoivent des électrons ? Distinguer les porteurs de charge dans les fils et dans le filtrat.

#### Solution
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
> [!INDICATION]
> Dresser la liste des espèces électroactives d'après les données. Équilibrer les demi-équations en milieu basique.

#### Solution
Cathode : $\mathrm{[Au(CN)_2]^- + e^- = Au + 2\,CN^-}$ et $\mathrm{2\,H_2O + 2\,e^- = H_2 + 2\,HO^-}$. Anode : $\mathrm{4\,HO^- = O_2 + 2\,H_2O + 4\,e^-}$.

Si du dioxygène dissous parvient à la cathode, il peut aussi y être réduit selon $\mathrm{O_2+2\,H_2O+4\,e^-\longrightarrow 4\,HO^-}$. On néglige ce courant parasite dans l'estimation suivante.

### Q48
> [!INDICATION]
> Corriger les potentiels d'équilibre des deux couples de l'eau à pH 14. Ajouter les surpotentiels avec leur signe et repérer sur le tracé la première réduction et la première oxydation accessibles.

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

> [!METHODE]
> Pour estimer la tension de fonctionnement, lire les potentiels correspondant à des courants opposés de même valeur absolue, puis ajouter la chute ohmique à $E_{\mathrm{anode}}-E_{\mathrm{cathode}}$.

### Q49
> [!INDICATION]
> Comparer surface développée (laine vs plaque) et densité de courant ; comparer les surpotentiels O₂ sur Pb (+0,6 V) et sur acier (+1,0 V).

#### Solution
À intensité donnée, la **laine d'acier** offre une surface active supérieure à celle d'une plaque. La densité de courant est donc plus faible, ce qui limite l'appauvrissement local en complexe et favorise le dépôt d'or.

Le surpotentiel de dégagement de dioxygène est plus faible sur le **plomb** que sur l'acier (+0,6 V contre +1,0 V). Avec une anode d'acier, la tension requise serait de l'ordre de $1{,}39-(-0{,}60)=1{,}99$ V, supérieure à la tension disponible.

### Q50
> [!INDICATION]
> Combien d'électrons faut-il pour réduire un ion complexe ? Relier la charge utile au temps de passage du courant en tenant compte du rendement.

#### Solution
La réduction de l'or(I) en or métallique nécessite un électron par atome d'or. Avec un rendement de 90 %, on a donc $0{,}90\,It=n(\mathrm{Au})F$. Pour $I=20\ \mathrm{mA}$, on calcule successivement

$n = \frac{1{,}0}{197{,}0} \approx 5{,}08\cdot 10^{-3}$ mol ; $Q = \frac{nF}{0{,}90} \approx 5{,}44\cdot 10^{2}$ C ; $t = Q/I$ :

$$\boxed{t \approx 2{,}7\cdot 10^{4}\ \mathrm{s} \ \text{(soit environ } 7{,}6\ \mathrm{h})}$$

> [!PIEGE]
> Le rendement de 90 % figure **au dénominateur** dans la charge à fournir. Seule la fraction $0{,}90\,Q$ de la charge totale sert au dépôt d'or, à raison d'un électron par atome.

## Bilan

**Méthodes à retenir** :

- Stéréochimie : règles CIP (R/S, E/Z), dénombrement 2ⁿ des stéréoisomères de configuration, méso seulement avec symétrie interne (Q1–Q4).
- Chimie organique de synthèse : réduction ester → alcool (LiAlH₄), oxydation contrôlée → aldéhyde ; addition nucléophile d'organométalliques (mélange racémique dans les conditions de la Q8) ; SN2 (halogénures, sulfonates, iodure) ; aldolisation ; coupure oxydante (+2 par carbone en Q15) et ozonolyse de l’hydrazone (Q16) ; époxydation (peracide) ; groupes protecteurs orthogonaux ; CCM (polarité/Rf) ; Corey–Enders (SAMP) ; Mosher (diastéréoisomères) ; pouvoir rotatoire et ee ([α] = α/(l·c·ee)) (Q5–Q25).
- Spectroscopies : IR (ν(C=O) selon conjugaison), RMN ¹H (δ caractéristiques, ³J trans/cis des alcènes) avec les tableaux de données (Q6, Q9).
- Chimie des solutions (Q26–Q35). Maille CFC (Z = 4), solubilité d'un sel idéal 1:1, orbitales moléculaires de CN⁻ (liaison triple), tampon et diagramme E–pH. Deux espèces aux domaines disjoints sont thermodynamiquement incompatibles.
- Cinétique : loi de vitesse, ordre (affinité de ln C), Arrhenius (pente de ln k vs 1/T = –Eₐ/R) ; trempe, titrage (K° ≫ 10⁴), conductimétrie (Q36–Q42).
- Électrochimie et procédé (Q43–Q50). Nombre d'oxydation dans un complexe, oxydoréduction, effet de la température sur une adsorption exothermique et lecture des courbes courant–potentiel. Pour le dépôt de l'or, la charge utile vaut $\eta It=n(\mathrm{Au})F$.

**Pré-requis à revoir** : règles CIP et stéréochimie ; mécanismes réactionnels de base (SN2, addition nucléophile, aldol) ; spectroscopies IR/RMN ; cristallochimie (maille CFC) ; acide-base et tampons ; diagrammes E–pH ; cinétique formelle et Arrhenius ; électrochimie (Nernst, surpotentiels, électrolyse).

**Questions classiques transposables** : Q2–Q4 (stéréochimie), Q9 (RMN alcène), Q12 (pouvoir rotatoire/ee), Q27 (solubilité), Q31 (tampon), Q33–Q35 (pKₐ et E–pH), Q38–Q41 (titrage, ordre, k₁), Q42 (Eₐ), Q45 (Van't Hoff), Q48–Q50 (électrolyse, bilan).

#### Compléments de cours — Problème 1 (chimie organique de synthèse)

**Stéréochimie.** Règles de Cahn–Ingold–Prelog : on classe les quatre substituants d'un carbone asymétrique par numéro atomique Z décroissant (à égalité, on explore la sphère suivante, atome par atome, jusqu'à la première différence) ; le groupe de priorité 4 (souvent H) étant placé à l'arrière, le sens 1 → 2 → 3 horaire donne R, antihoraire S. Pour une double liaison, on applique CIP de chaque côté ; groupes prioritaires du même côté = Z, opposés = E. Le nombre de stéréoisomères de configuration vaut 2ⁿ (n = éléments stéréogènes indépendants), réduit par les formes méso éventuelles (symétrie interne).

**Mécanismes usuels.** Addition nucléophile d'un organomagnésien (ou d'un allylborane) sur un aldéhyde : transfert du groupe carboné nucléophile sur le carbone du carbonyle, alcoolate tétraédrique, protonation lors de l'hydrolyse → alcool. SN2 : attaque nucléophile en anti du groupe partant (halogène, sulfonate), inversion de configuration au carbone. Aldolisation : énolate formé par une base forte (LDA), attaque d'un aldéhyde, protonation → β-hydroxycarbonylé. Coupure oxydante d'une C=C en deux carbonylés, chaque carbone de la double liaison voyant son n.o. augmenter de +2. Époxydation d'un alcène par un peracide.

**Spectroscopies (avec les tableaux de données du sujet).** IR : $\tilde{\nu}(\mathrm{C{=}O})$ ≈ 1 720–1 740 cm⁻¹ (aldéhyde), abaissé à 1 660–1 705 cm⁻¹ par conjugaison. RMN ¹H : δ(CHO) = 9,1–10,3 ; C=C–H = 4,6–7,0 ; C=C–CH = 1,6–2,3 ; –CH–O– = 3,5–4,8 ; couplages des protons éthyléniques : ³J trans = 12–18 Hz, ³J cis = 5–12 Hz, ²J gem < 3 Hz.

**Chimie analytique et stéréochimie préparative.** Dérivatisation de Mosher : un réactif chiral énantiopur transforme un mélange d'énantiomères en diastéréoisomères, quantifiables par RMN (déplacements chimiques différents). Pouvoir rotatoire : [α] = α/(l·c) (l en dm, c en g·mL⁻¹) ; pour un mélange, $\alpha=ee\,l\,c\,[\alpha]_{\text{pur}}$ avec ee = (fraction majoritaire – fraction minoritaire).

**Groupes protecteurs et chromatographie.** Éther de benzyle (clivé par H₂/Pd) et éther de silyle (clivé par F⁻) sont orthogonaux : on choisit l'ordre des déprotections pour ne garder qu'un alcool libre à chaque étape. CCM sur SiO₂ : les composés polaires (liaisons H avec les silanols) ont un Rf faible ; les composés UV-actifs sont révélés à la lampe UV.

#### Compléments de cours — Problème 2 (chimie des solutions, cinétique, électrochimie)

**Cristallochimie et dissolution.** Maille CFC : 4 motifs par maille (8 sommets × 1/8 + 6 faces × 1/2) ; les sites octaédriques (centre + 12 arêtes × 1/4) forment aussi 4 sites par maille. Dissolution d'un sel 1:1 : $K_s=(s/c^\circ)^2$ en solution idéale, en négligeant les réactions acido-basiques des ions (ici la basicité de CN⁻).

**Orbitales moléculaires de CN⁻.** Comme N₂, CN⁻ possède 10 électrons de valence (4 + 5 + 1). Les huit électrons liants et deux antiliants donnent un indice de liaison de 3, en accord avec le schéma de Lewis $[{:}\mathrm{C}{\equiv}\mathrm{N}{:}]^-$.

**Solutions tampons.** pH = pKₐ + log([base]/[acide]) (Henderson–Hasselbalch) ; zone d'efficacité pKₐ ± 1 ; un tampon résiste aux ajouts modérés d'acide/base et aux dilutions modérées. Préparation à partir des solides NaH₂PO₄/Na₂HPO₄/Na₃PO₄ en visant le couple de pKₐ le plus proche du pH désiré.

**Diagrammes E–pH.** À la frontière verticale entre deux formes conjuguées en concentrations égales, pH = pKₐ. Si la réduction consomme $m$ protons et $n$ électrons, la pente de la frontière redox vaut $-0{,}06\,m/n$ volt par unité de pH à 298 K. Une espèce dont le domaine est disjoint de celui de l'eau peut réagir avec elle. Pour une réaction d'oxydoréduction, $\log_{10}K^\circ=n\Delta E^\circ/(0{,}06\ \mathrm V)$ avec le potentiel standard de l'oxydant moins celui du réducteur.

**Cinétique formelle.** $v=-\mathrm{d}C/\mathrm{d}t=k_1 C^a$ ; si a = 1, ln C = ln C₀ – k₁t (droite de pente –k₁, ordonnée à l'origine donnant C₀). Loi d'Arrhenius : ln k = ln A – Eₐ/(RT), donc la pente de ln k en fonction de 1/T vaut –Eₐ/R. Suivi d'une réaction lente : prélèvements, trempe (refroidissement brutal), titrage (réaction de titrage de constante K° ≫ 10⁴, repérée par potentiométrie ou conductimétrie).

**Électrolyse.** À 298 K sous pression standard des gaz, les potentiels des deux couples de l'eau varient de −0,06 V par unité de pH. Pour d'autres couples, le coefficient dépend de la stœchiométrie de la demi-équation. Repérer les branches de réduction et d'oxydation en incluant les surpotentiels. À intensité imposée, la tension appliquée vaut $U=E_{\mathrm{anode}}-E_{\mathrm{cathode}}+RI$, où $R$ est la résistance de l'électrolyte. Le rendement en courant est la fraction de la charge $It$ consommée par la réaction recherchée.
