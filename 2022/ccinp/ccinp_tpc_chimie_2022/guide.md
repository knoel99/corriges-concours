# CCINP TPC — Chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b6f376ebdc4362cce283c3975d8c548ffeabcaec#diff-8a4bc50a555227878159fb64e302603586ea7d5c885974773c68429346ae40ce) |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière TPC, session 2022 (code TPC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **53 questions** (Q1–Q29 pour le problème 1, Q30–Q53 pour le problème 2), avec des données en fin de chaque problème.

**Découpage et notions mobilisées** :

- **Problème 1 — La radiochimie au service de la TEP** : partie I (Q1–Q7), le principe physique de la TEP (désintégration β+, propriétés du ¹¹C et du ¹⁸F) ; partie II (Q8–Q23), la synthèse de la [¹¹C]fotémustine, qui mobilise l'acido-basicité d'un C–H α d'un phosphonate, la chimie des imines (formation, hydrolyse, masquage d'amine), l'addition nucléophile sur un isocyanate, la théorie des OM appliquée à NO⁺ (diagramme corrélé, contrôle orbitalaire) et le contrôle analytique par CCM ; partie III (Q24–Q29), la synthèse du [¹⁸F]FDG, qui mobilise l'addition électrophile sur un glycal, la SN2 et la stéréochimie (anomères, descripteur CIP), la protection/déprotection d'alcools par des esters.
- **Problème 2 — Autour de l'imidazole** : partie I (Q30–Q39), solutions tampons et titrage pH-métrique de l'histidine, puis complexation des ions Ag⁺ (courbes de distribution, constantes de formation, dismutation, loi de van't Hoff, entropie de réaction) ; partie II (Q40–Q46), la catalyse de l'hydrolyse de l'acétate de 4-nitrophényle (loi de vitesse expérimentale, ordre apparent, spectrophotométrie et méthode de Guggenheim, AEQS) ; partie III (Q47–Q53), les solvants eutectiques profonds imidazole–APTS (diagramme binaire, liaison hydrogène, potentiels chimiques et loi de Henry).

**Difficulté et gestion du temps** : 4 h pour 53 questions, soit environ 4–5 minutes par question en moyenne. Les questions rapides et sûres sont les calculs numériques (Q1–Q4, Q30, Q37–Q39, Q51–Q53) et les questions de cours (Q5–Q7, Q31, Q48). Les questions de mécanisme (Q10, Q11, Q15, Q28, Q29) demandent de la rigueur mais suivent des schémas classiques. **Questions abordables à ne pas manquer** : Q1–Q7 (cours direct), Q30 (Henderson-Hasselbalch), Q35–Q39 (complexes, calculs guidés), Q40–Q43 (cinétique, formules), Q51–Q53 (potentiels chimiques et Henry).

**Lectures graphiques** : les valeurs tirées des figures 5, 6 et 9 (pKa, maximum de la courbe b, points du diagramme binaire) sont lues à la précision du tracé.

## Problème 1 — La radiochimie au service de la tomographie par émission de positons

## Partie I — Principe de la tomographie par émission de positons (TEP)

Cette partie est une partie de cours sur la radioactivité β+ : composition d'un noyau, isotopie, lois de désintégration et lien énergie–longueur d'onde. **Rappel de cours** : un nucléide est noté ᴬ_Z X ; il comporte Z protons, A − Z neutrons et Z électrons (atome neutre). Deux nucléides de même Z sont des isotopes. La désintégration β+ émet un positon e⁺ et un neutrino ν, avec conservation de A et de Z (le noyau fils a Z − 1). La loi de décroissance radioactive s'écrit N(t) = N₀ e^(−λt) avec λ = ln2/t₁/₂. Pour un photon, E = hc/λ.

### Q1
> [!INDICATION]
> Z du fluor est donné dans les données du problème 1 ; appliquer A = Z + N.

#### Solution
Z(F) = 9 : l'atome de fluor 18 comporte **9 protons**, **9 électrons** et A − Z = 18 − 9 = **9 neutrons**.

### Q2
> [!INDICATION]
> Le nucléide majoritaire d'un élément est celui de plus grande abondance naturelle ; comparer les nombres de neutrons.

#### Solution
Le nucléide le plus courant du carbone est le **carbone 12** (¹²C, ≈ 99 % d'abondance naturelle). Il diffère du carbone 11 par son nombre de neutrons (6 contre 5), à nombre de protons identique (Z = 6). Ce sont des **isotopes**.

### Q3
> [!INDICATION]
> Nommer le type de désintégration modélisé par une émission de e⁺ ; écrire la conservation de A et de Z pour identifier X et Y.

#### Solution
Équations (1) et (2) : **désintégrations β+**. Conservation de A et Z : pour (1), A(X) = 11, Z(X) = 6 − 1 = 5 → **X = ¹¹B** (bore) ; pour (2), A(Y) = 18, Z(Y) = 9 − 1 = 8 → **Y = ¹⁸O** (oxygène). X et Y sont les **nucléides fils**.

### Q4
> [!INDICATION]
> Relier énergie et longueur d'onde d'un photon par E = hc/λ.

#### Solution
E = hc/λ : à énergie plus grande correspond une longueur d'onde plus petite. La longueur d'onde du photon γ est donc **inférieure** à celle d'un photon infrarouge.

### Q5
> [!INDICATION]
> Définir t₁/₂ via la loi de décroissance ; réfléchir au déroulement pratique d'un examen TEP (synthèse, transport, injection, acquisition).

#### Solution
La **demi-vie** t₁/₂ est la durée au bout de laquelle la moitié des noyaux initialement présents se sont désintégrés (N(t) = N₀ e^(−λt), λ = ln2/t₁/₂). Une demi-vie plus longue (¹⁸F : 109,8 min > 20,4 min pour ¹¹C) laisse **plus de temps pour la synthèse du radiotraceur, son transport et l'examen**, avec une activité encore suffisante ; elle autorise une production loin du site d'injection (le ¹¹C impose une chimie très rapide sur place, près du cyclotron).

### Q6
> [!INDICATION]
> L'annihilation a lieu là où le positon rencontre un électron ; penser à la résolution de l'image.

#### Solution
Il vaut mieux un parcours moyen des positons **plus court** : l'annihilation a lieu plus près du site d'émission de la cible, la localisation est meilleure et la **résolution spatiale** de l'image est meilleure.

### Q7
> [!INDICATION]
> ¹¹C et ¹²C sont deux isotopes du même élément : comparer leurs structures électroniques.

#### Solution
Même Z = 6 → même structure électronique → **mêmes propriétés chimiques**. Remplacer un ¹²C par un ¹¹C ne modifie pas la chimie de la molécule : le radiotraceur se comporte comme l'analogue non marqué vis-à-vis de la cible.

> [!METHODE]
> Propriété fondamentale de l'isotopie : les isotopes d'un élément ont les mêmes propriétés chimiques (seules les propriétés nucléaires/massiques diffèrent légèrement).

## Partie II — Exemple de la synthèse d'un radiotraceur à base de ¹¹C : la [¹¹C]fotémustine

Cette partie enchaîne des questions de chimie organique autour d'un fil conducteur : l'alkylation au carbone 11 d'un phosphonate masqué sous forme d'imine. **Rappel de cours** : un C–H en α d'un groupe phosphonate P=O est acide (carbanion stabilisé par mésomérie) et peut être déprotonné par une base forte comme BuLi, à condition de travailler en solvant aprotique anhydre. Une imine R₂C=N–R′ s'hydrolyse en milieu acide en cétone/aldéhyde + amine (sous forme d'ammonium). Un isocyanate R–N=C=O possède un carbone électrophile (δ+) attaqué par les amines pour donner des urées. En CCM sur silice (polaire), les composés polaires sont plus retenus (Rf plus faible).

### Q8
> [!INDICATION]
> Le sel 3 (formule LiC₁₂H₁₇NO₃P) résulte de la déprotonation de 2 par BuLi ; ¹¹CH₃I alkyle le carbanion (SN2 sur I⁻). Écrire la formule de 4 en remplaçant le H du CH₂ de 3 par ¹¹CH₃.

#### Solution
3 = (EtO)₂P(=O)–CH⁻–N=CH–Ph Li⁺ ; l'alkylation par ¹¹CH₃I au carbone donne l'imine 4 :

$$\boxed{(EtO)_2P(=O)-CH(^{11}CH_3)-N=CH-C_6H_5}$$

### Q9
> [!INDICATION]
> BuLi est une base forte (couple BuH/Bu⁻) ; quel proton de 2 est le plus acide, et pourquoi le carbanion formé est-il stable ? Quels couples écrire ?

> [!INDICATION]
> Pourquoi « anhydre » : quel serait le proton acide d'un solvant protique (eau) vis-à-vis de Bu⁻ ?

#### Solution
2 → 3 est une **réaction acido-basique** : BuLi (base du couple BuH/Bu⁻, pKa(BuH) ≈ 50) déprotonne le CH₂ entre le phosphonate et l'imine ; le carbanion 3 est stabilisé par le P=O (mésomérie) et la C=N. Le THF anhydre est un solvant **aprotique** qui dissout BuLi et solvate Li⁺ sans proton acide : avec de l'eau, Bu⁻ + H₂O → BuH + HO⁻ détruirait instantanément la base.

> [!PIEGE]
> Ne pas oublier le « anhydre » : BuLi réagit violemment avec l'eau (et tout solvant protique).

### Q10
> [!INDICATION]
> Dans une addition nucléophile sur un carbonyle, qui est l'électrophile et qui est le nucléophile ? Quels sites (atome, doublet) sont impliqués ?

> [!INDICATION]
> En séquence 2, quel groupe doit partir pour former C=N, et quel rôle joue H⁺ sur ce groupe ?

#### Solution
Séquence 1 : la cétone R₁COR₂ est l'**électrophile** (site : carbone du C=O, δ+) ; l'amine primaire R₃NH₂ est le **nucléophile** (site : doublet non liant de N). Séquence 2 : H⁺ **protone le OH de l'hémiaminal**, qui devient un bon groupe partant (H₂O), permettant la déshydratation en imine C=N. H⁺, régénéré dans la dernière étape, est un **catalyseur**.

### Q11
> [!INDICATION]
> Mécanisme 1bis : l'alcool est un nucléophile médiocre ; quelle activation du carbonyle le milieu acide apporte-t-il ? L'amine, plus nucléophile, a-t-elle besoin de cette activation ? Que deviendrait-elle en milieu acide fort ?

#### Solution
**Mécanisme 1bis (catalyse acide)** : (1) protonation de l'oxygène du carbonyle, qui donne R₁R₂C=OH⁺ (activation électrophile du carbone) ; (2) addition nucléophile de ROH sur ce carbone ; (3) déprotonation, qui donne l'hémiacétal R₁R₂C(OH)(OR) et régénère H⁺ (étapes renversables). **Interprétation** : l'alcool, nucléophile médiocre, ne s'additionne efficacement que sur un carbonyle activé par protonation. L'amine est plus nucléophile (N moins électronégatif que O, doublet plus disponible) : elle s'additionne directement sur le carbonyle non activé, puis un transfert de proton donne l'hémiaminal. De plus, un milieu acide fort protonerait l'amine en ammonium, non nucléophile.

> [!METHODE]
> Carbonyle + alcool → hémiacétal par catalyse acide (protonation du C=O, addition, déprotonation) ; carbonyle + amine → addition directe de l'amine, puis déshydratation de l'hémiaminal catalysée par H⁺.

### Q12
> [!INDICATION]
> Comment déplacer un équilibre de condensation produisant de l'eau ? Penser à un montage qui élimine l'eau au fur et à mesure (azéotrope).

#### Solution
Montage de **Dean-Stark** : ballon chauffé contenant cétone + amine (léger excès) + APTS (catalyseur acide) dans le toluène ; une colonne de Dean-Stark piège l'eau azéotrope formée. Le déplacement de l'équilibre (Le Chatelier) assure un bon rendement en imine.

```text
         ┌─────────────┐
         │ réfrigérant │  (circulation d'eau)
         │    à eau    │
         └──────┬──────┘
 ┌──────────────┴──┐
 │ tube décanteur  ├──────────┐  bras latéral : montée des vapeurs,
 │ gradué :        │          │  retour du toluène par trop-plein
 │  toluène (haut) │     ┌────┴─────────┐
 │  eau (bas)      │     │    ballon    │  cétone + amine + APTS
 └────────┬────────┘     │              │  dans le toluène
       robinet           └──────────────┘
 (soutirage de l'eau)     chauffe-ballon
```

### Q13
> [!INDICATION]
> L'hydrolyse acide d'une imine R₂C=N–R′ fournit le carbonyle R₂C=O et l'amine R′NH₂ (protonée en ammonium). Identifier R′ dans 4.

> [!INDICATION]
> Pourquoi partir d'une imine et non de l'amine : que déprotonerait BuLi sur l'amine libre, et où conduirait l'alkylation ?

#### Solution
L'hydrolyse de 4, (EtO)₂P(=O)–CH(¹¹CH₃)–N=CH–Ph, libère **Ph–CHO (benzaldéhyde)**, sous-produit de la transformation 4 → 5. **Intérêt de l'imine** : elle masque l'amine (plus de N–H acide), donc BuLi déprotonne le CH₂ α du phosphonate et ¹¹CH₃I alkyle au **carbone** ; avec l'amine libre, l'alkylation aurait lieu sur l'azote. L'hydrolyse régénère ensuite l'ammonium 5.

### Q14
> [!INDICATION]
> Dans N=C=O (cumulène), quel atome porte la charge partielle positive (le carbone central, entouré de N et O électronégatifs) ?

#### Solution
Le **site électrophile de ClCH₂CH₂NCO est le carbone central du groupe isocyanate N=C=O** (δ+ entre N et O électronégatifs).

### Q15
> [!INDICATION]
> Mécanisme : attaque du doublet de N de R–NH₂ sur le C électrophile de NCO → adduit zwitterionique → transfert de proton. Quel produit (fonction) obtient-on ?

> [!INDICATION]
> Pourquoi faut-il partir de l'amine libre 6 et non de l'ammonium 5 (K₂CO₃) : le doublet de N de NH₃⁺ est-il disponible ?

#### Solution
Mécanisme : R–NH₂ attaque le carbone de l'isocyanate → R–NH₂⁺–C(O⁻)=N–CH₂CH₂Cl, puis transfert de proton → **urée** R–NH–C(=O)–NH–CH₂CH₂Cl (7). L'étape 5 → 6 (K₂CO₃) libère l'amine R–NH₂ : seul l'amine libre est nucléophile (le doublet de NH₃⁺ est engagé dans la liaison N–H).

### Q16
> [!INDICATION]
> NO⁺ a 10 électrons de valence : écrire les deux formes limites (liaison triple avec octets, liaison double avec sextet) et répartir la charge +.

> [!INDICATION]
> Déduire l'hybride (liaison d'ordre compris entre 2 et 3, charge délocalisée) et les atomes porteurs de charge + = sites électrophiles.

#### Solution
Formes limites : N≡O⁺ (triple liaison, octets, charge + sur O — **prépondérante**) et ⁺N=O (double liaison, charge + sur N). Hybride : liaison N–O d'ordre compris entre 2 et 3 (proche de 3), charge + délocalisée sur N et O. **Sites électrophiles : N et O.**

### Q17
> [!INDICATION]
> Quelles OA de valence chaque atome (N, O) apporte-t-il (2s + trois 2p) ? Combien d'OM obtient-on par LCAO de n OA ?

#### Solution
Chaque atome apporte **4 OA de valence** (2s, 2pₓ, 2p_y, 2p_z), soit 8 OA au total. Par LCAO, 8 OA → **8 OM** (autant d'OM que d'OA), ce qui correspond aux OM n° 1 à 8 du tableau 2.

### Q18
> [!INDICATION]
> Quelles 2p interagissent pour former des π (les 2p perpendiculaires à l'axe Oz) ? Schéma à deux niveaux : E(2p de O) < E(2p de N) ; où reporter −28,9 eV et −9,6 eV ?

#### Solution
Les π proviennent de 2pₓ(N)–2pₓ(O) et de 2p_y(N)–2p_y(O) : chaque couple donne une OM liante π et une antiliante π* (paires dégénérées). Comme O est plus électronégatif, E(2p O) < E(2p N) ; l'OM liante est plus proche de l'OA de O, l'antiliante plus proche de celle de N. Données : **π = OM 3 et 4 (−28,9 eV)** ; **π* = OM 6 et 7 (−9,6 eV)**.

### Q19
> [!INDICATION]
> Combien d'électrons de valence pour NO⁺ ? Les placer dans les OM par ordre croissant d'énergie (deux électrons par OM, principe de Pauli).

#### Solution
10 électrons de valence → configuration **(1)²(2)²(3)²(4)²(5)²**, soit (σ₂s)²(σ*₂s)²(π₂p)⁴(σ₂p)². HOMO = OM 5 (−26,1 eV), LUMO = OM 6–7 (π*, −9,6 eV). Ordre de liaison (8−2)/2 = 3.

### Q20
> [!INDICATION]
> Sous contrôle orbitalaire, le site électrophile est l'atome au plus grand coefficient dans la LUMO (π*) : sur quel atome le coefficient d'une OM antiliante est-il le plus grand ?

> [!INDICATION]
> Comparer avec le produit expérimental 1 (nitrosation de l'urée) : sur quel atome de NO⁺ l'attaque forme-t-elle la liaison N–N ?

#### Solution
Dans une OM antiliante π*, le plus grand coefficient est sur l'atome le **moins électronégatif** : le site électrophile de NO⁺ est **l'azote** (figure 2, cas d et e : lobes plus développés sur N). L'attaque du doublet de l'azote de l'urée 7 sur N de NO⁺ forme la liaison N–N du produit 1 (N-nitrosourée), conforme à l'expérience. **Conclusion** : la transformation est bien sous **contrôle orbitalaire**.

> [!METHODE]
> Contrôle orbitalaire (FMO) : le site électrophile d'une espèce est l'atome au plus grand coefficient de sa LUMO ; le site nucléophile, celui au plus grand coefficient de sa HOMO.

### Q21
> [!INDICATION]
> Rf = hauteur de la tache / hauteur du front ; à 10 cm du front, quelles hauteurs pour Rf = 0,70, 0,56, 0,45 ?

#### Solution
Plaque à l'échelle (10 cm entre ligne de dépôt et front) :

```text
          A       B       C       D
10 cm ─────────────────────────────────  front du solvant
 9 cm
 8 cm
 7 cm     ●                       ●      A et D : 7,0 cm
 6 cm                     ●              C : 5,6 cm
 5 cm
                  ●                      B : 4,5 cm
 4 cm
 3 cm
 2 cm
 1 cm
 0 cm ────x───────x───────x───────x────  ligne de dépôt
```

Chaque tache est à la verticale de son dépôt.

### Q22
> [!INDICATION]
> Sur silice (stationnaire polaire), quels composés sont les plus retenus ? Comparer la polarité de l'amine 6, de l'urée 7 et de la nitrosourée 1.

#### Solution
**Pas simplement.** Qualitativement, la silice retient d'autant plus que le composé est polaire (liaisons H) : l'ordre Rf croissant B < C < D traduit une polarité décroissante (amine 6 > urée 7 > fotémustine 1). Mais plusieurs groupes polaires interviennent et aucun critère simple ne prévoit rigoureusement l'ordre.

### Q23
> [!INDICATION]
> Comparer le dépôt A (produit) aux dépôts de référence B, C, D : même Rf que quelle référence ? Reste-t-il des réactifs/intermédiaires ?

#### Solution
Le dépôt A ne donne qu'une seule tache, au même Rf (0,70) que la référence D (fotémustine non marquée) : le produit est bien la [¹¹C]fotémustine ; aucune tache aux Rf 0,45 (6) ou 0,56 (7) → **synthèse complète, produit pur (CCM)**.

#### Compléments de cours — Partie II du problème 1 (imine, isocyanate, NO⁺, CCM)

**Acidité en α d'un phosphonate.** Un H porté par un carbone en α de P=O est acide : le carbanion formé est stabilisé par mésomérie (P⁺–O⁻). Les bases fortes usuelles (BuLi, LDA) le déprotonnent dans un solvant aprotique anhydre (THF, éther), qui solvate le cation Li⁺ sans détruire la base.

**Imine (base de Schiff).** Cétone/aldéhyde + amine primaire → hémiaminal (addition du doublet de N sur C=O) → imine C=N par déshydratation (catalysée par H⁺ : protonation de OH, départ d'eau). L'hydrolyse acide inverse redonne le carbonyle et l'amine (ammonium). L'imine sert de **masquage/protection de l'amine** : plus de N–H acide, ce qui permet des réactions au carbone (ici alkylation en α du phosphonate).

**Isocyanates.** R–N=C=O : le carbone central (δ+) est attaqué par les nucléophiles (amines, alcools) pour donner respectivement urées et carbamates (urethanes), par adduit zwitterionique puis transfert de proton.

**Ion nitrosonium NO⁺.** 10 électrons de valence ; formes limites N≡O⁺ (octets, prépondérante) et ⁺N=O ; liaison d'ordre compris entre 2 et 3. Diagramme d'OM corrélé : 8 OA (2s, 2p de N et O) → 8 OM ; configuration (σ₂s)²(σ*₂s)²(π₂p)⁴(σ₂p)² ; LUMO = π* dégénérée, dont le plus grand coefficient est sur N (moins électronégatif) → sous contrôle orbitalaire, l'électrophile attaque par **N**.

**CCM.** Rf = h_taché/h_front. Sur silice (polaire), les composés polaires (liaisons H donneurs/accepteurs) sont plus retenus (Rf faible). Dépôts de référence permettent d'identifier et de contrôler la pureté.

## Partie III — Exemple de la synthèse d'un radiotraceur à base de ¹⁸F : le [¹⁸F]FDG

Cette partie compare l'addition électrophile de Br₂ et de F₂ sur un glycal, puis la voie moderne (Hamacher, 1986) fondée sur une SN2 du fluorure ¹⁸F⁻ sur un triflate. **Rappel de cours** : addition électrophile de X₂ sur un alcène via l'ion halonium ponté (attaque anti, stéréospécifique) ; SN2 : attaque par la face opposée au groupe partant, inversion de Walden, stéréospécifique ; les esters acétate protègent les alcools et s'hydrolysent (saponification) ; descripteurs CIP (priorités par Z, règle du Fischer horizontal/vertical).

### Q24
> [!INDICATION]
> Br₂ sur un alcène : ion bromonium ponté puis attaque anti de Br⁻ → dibromure trans ; le pont peut-il se former sur les deux faces de 9 ? Sur le schéma 4, les deux F de 10 (puis de 10bis) sont-ils du même côté du cycle ou de part et d'autre ?

#### Solution
Br₂ s'additionne sur la double liaison C1=C2 de 9 : formation d'un **ion bromonium ponté**, puis ouverture par Br⁻ sur la face opposée (addition anti, stéréospécifique). Le pont peut se former au-dessus ou au-dessous du cycle (faces non équivalentes) : on obtient **deux dibromures trans, diastéréoisomères**. Dans 10 comme dans 10bis, les deux F sont au contraire **du même côté du cycle** (au-dessous dans 10, au-dessus dans 10bis) : l'addition de F₂ est **syn**, **ce mécanisme n'est pas suivi** (pas d'ion fluoronium ponté ouvert en anti).

> [!PIEGE]
> Obtenir deux produits ne prouve rien : l'addition anti en donnerait deux aussi. L'argument est la position relative des deux F (cis) dans 10 et 10bis.

### Q25
> [!INDICATION]
> Dans 8, quelle liaison est ondulée (stéréochimie non fixée) ? Quel carbone du cycle peut donc exister sous deux configurations ?

#### Solution
La liaison C1–OH de 8 est ondulée : les deux isomères obtenus sont les deux **anomères**, OH de C1 **axial** (α) ou **équatorial** (β) sur la chaise de la figure 3, les autres substituants restant équatoriaux.

| Carbone du cycle | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Substituant | OH | ¹⁸F | OH | OH | CH₂OH |
| Anomère α | axial (vers le bas) | équatorial | équatorial | équatorial | équatorial |
| Anomère β | équatorial | équatorial | équatorial | équatorial | équatorial |

**Lien** : **diastéréoisomères** (épimères en C1, appelés anomères). Les constituants 8 et 8bis, eux, sont épimères en C2.

### Q26
> [!INDICATION]
> Priorités CIP en C2 : comparer F, H, C1 et C3 (C1 lié à (O,O,H) ; C3 lié à (O,C,H)). En Fischer, le groupe 4 (H) est horizontal : inverser le sens lu.

#### Solution
C2 a la même configuration dans les deux anomères de 8 ; sur la forme ouverte en Fischer (gluco, F à droite) : priorités **1 = F**, **2 = C1** (lié à O,O,H), **3 = C3** (lié à O,C,H), **4 = H**. H en horizontal → on inverse le sens apparent : configuration **(2R)**. (8bis est (2S).)

$$\boxed{C2\ \text{de 8} : (2R)}$$

### Q27
> [!INDICATION]
> À quoi servent les groupes AcO (protection des OH, solubilité organique) et le groupe OTf en C2 (groupe partant pour une SN2 par F⁻) ?

#### Solution
Les étapes 11 → 12 visent : (1) **protéger** les autres OH sous forme d'acétates (non nucléophiles, solubilité organique) ; (2) transformer l'OH de C2 en **triflate OTf**, excellent groupe partant, pour permettre la SN2 par ¹⁸F⁻ en C2.

### Q28
> [!INDICATION]
> ¹⁸F⁻ attaque C2 en anti de la liaison C–OTf (SN2) : quelle stéréochimie (inversion de Walden) et quel produit unique ?

#### Solution
12 → 13 est une **SN2** : ¹⁸F⁻ attaque C2 par la face opposée au C–OTf, départ de CF₃SO₃⁻. Stéréospécifique (inversion de Walden) → **un seul stéréoisomère 13**, F en position équatoriale (configuration gluco).

> [!METHODE]
> SN2 = attaque arrière + inversion de configuration (Walden) ; bon groupe partant (triflate, tosylate, halogène) exigé.

### Q29
> [!INDICATION]
> Comment enlève-t-on des esters acétate (déprotection) ? Écrire le mécanisme d'hydrolyse d'un ester (attaque nucléophile sur C=O, intermédiaire tétraédrique, élimination).

#### Solution
13 → 8 : **saponification** des quatre acétates (C1, C3, C4, C6) par NaOH aqueux puis neutralisation, ou hydrolyse acide. Mécanisme, pour un ester R–O–CO–CH₃ : (1) addition de HO⁻ sur le carbone du C=O → intermédiaire tétraédrique R–O–C(O⁻)(OH)–CH₃ ; (2) élimination de l'alcoolate R–O⁻, qui donne CH₃COOH ; (3) réaction acido-basique quantitative → CH₃COO⁻ + R–OH. Les quatre AcO sont remplacés par des OH → [¹⁸F]FDG 8.

#### Compléments de cours — Partie III du problème 1 (addition électrophile, SN2, stéréochimie)

**Addition électrophile de X₂ sur un alcène.** Br₂ (et I₂) forment un ion halonium ponté ; attaque anti de X⁻ → addition anti, stéréospécifique (trans). F₂ est particulier : pas d'ion fluoronium ponté ; sur le glycal 9, l'addition est syn (les deux F du même côté du cycle).

**SN2.** Substitution nucléophile bimoléculaire, concertée : attaque par la face opposée au groupe partant, inversion de configuration (Walden). Bons groupes partants : I⁻, Br⁻, OTf⁻ (triflate), OTs⁻. La SN2 sur un triflate secondaire (ici C2 d'un sucre) donne le produit d'inversion avec un bon rendement.

**Protection des alcools.** Ester acétate (Ac₂O) : masque la fonction OH (plus nucléophile), solubilise en organique ; déprotection par hydrolyse basique (saponification : attaque nucléophile sur l'ester, élimination de l'alcoolate, puis réaction acide-base).

**Stéréochimie.** Deux stéréoisomères différant par la configuration d'un seul centre sont des **épimères** (cas particulier de diastéréoisomères). Descripteur CIP : priorités par numéro atomique (en cas d'ex aequo, on compare les atomes voisins) ; en Fischer, un groupe horizontal (vers l'observateur) inverse le sens de lecture.

## Problème 2 — Autour de l'imidazole

## Partie I — L'imidazole en solution aqueuse

Cette partie mêle acido-basicité (tampon, titrage d'un triacide, diagramme de prédominance) et chimie des complexes en solution (courbes de distribution, constantes de formation, thermodynamique). **Rappel de cours** : tampon = mélange acide/base conjugués, pH = pKa + log([base]/[acide]) (Henderson-Hasselbalch) ; à la demi-équivalence d'un titrage, pH = pKa. Complexes successifs : Ag⁺ + L ⇌ [AgL]⁺ (Kf₁), [AgL]⁺ + L ⇌ [AgL₂]⁺ (Kf₂) ; β₂ = Kf₁Kf₂. Dismutation 2[AgL]⁺ ⇌ Ag⁺ + [AgL₂]⁺ de constante K = Kf₂/Kf₁. van't Hoff : d ln K/dT = ΔrH°/(RT²). ΔrG° = −RT ln K = ΔrH° − TΔrS°.

### Q30
> [!INDICATION]
> Calculer les quantités de matière d'imidazole (M = 68,08) et de HCl (M = 36,46) ; HCl protonise totalement l'imidazole (pKa = 7,0). Appliquer Henderson-Hasselbalch au couple restant.

#### Solution
n(Im) = 3,404/68,08 = 5,00×10⁻² mol ; n(HCl) = 0,886/36,46 = 2,43×10⁻² mol. Après protonation : n(ImH⁺) = 2,43×10⁻² mol, n(Im) = 2,57×10⁻² mol.

$$pH = 7,0 + \log\frac{2,57\times10^{-2}}{2,43\times10^{-2}} = 7,0 + \log(1,058) \approx 7,02 \approx 7,0$$

La recette donne bien pH ≈ 7,0.

### Q31
> [!INDICATION]
> Combien d'équivalents de H⁺ sont ajoutés par rapport à l'histidine ? Quelle forme de l'histidine (parmi HisH₃²⁺, HisH₂⁺, HisH, His⁻) peut capter 2 H⁺ ?

#### Solution
1,5 mmol de H⁺ pour 0,75 mmol d'histidine = **2 équivalents** : l'histidine est convertie en sa forme la plus acide **HisH₃²⁺**. Les **trois acidités sont alors dosées successivement** par la soude sur une seule courbe.

### Q32
> [!INDICATION]
> Bilan : n(His) = 0,75 mmol, n(H⁺) = 1,5 mmol = 2 n(His) → forme initiale HisH₃²⁺. Quels sont les trois protons neutralisés successivement par NaOH 2 mol/L, et quels volumes équivalents (V_E = n/2) ?

#### Solution
Au départ, histidine sous forme **HisH₃²⁺** (acide assez fort, pKa = 1,8, en partie dissocié : pH initial voisin de 2). Titrage : HisH₃²⁺ → HisH₂⁺ → HisH → His⁻, avec trois zones tampon et trois sauts de pH aux volumes V₁ = 0,375 mL, V₂ = 0,750 mL, V₃ = 1,125 mL (n = 0,75 mmol, c(NaOH) = 2 mol/L).

### Q33
> [!INDICATION]
> À la demi-équivalence d'un saut, pH = pKa : lire les pH à V = (V₁+V₂)/2 et à V = (V₂+V₃)/2 sur la courbe.

#### Solution
Lecture sur la figure 5 : à V = (V₁+V₂)/2 ≈ 0,56 mL, **pKa₂ (HisH₂⁺/HisH) ≈ 6,2** ; à V = (V₂+V₃)/2 ≈ 0,94 mL, **pKa₃ (HisH/His⁻) ≈ 9,4**. Lecture à 0,2 unité près (valeurs tabulées à 25 °C : 6,0 et 9,2).

### Q34
> [!INDICATION]
> Tracer l'échelle de pH avec les trois pKa (1,8 ; ≈6,2 ; ≈9,4) et placer l'espèce dominante dans chaque intervalle.

#### Solution
Diagramme de prédominance : **HisH₃²⁺** (pH < 1,8) ; **HisH₂⁺** (1,8 < pH < 6,2) ; **HisH** (6,2 < pH < 9,4) ; **His⁻** (pH > 9,4).

### Q35
> [!INDICATION]
> Allure des fractions molaires en fonction de [L] : qui vaut 1 à [L] → 0 ? Qui tend vers 1 à [L] → ∞ ? Qui passe par un maximum entre les deux ?

#### Solution
**a = Ag⁺** (fraction 1 → 0), **b = [AgL]⁺** (cloche, espèce intermédiaire), **c = [AgL₂]⁺** (0 → 1).

### Q36
> [!INDICATION]
> La hauteur du maximum de la courbe b renseigne sur la stabilité de [AgL]⁺. Écrire la dismutation de [AgL]⁺ (réaction (0)).

#### Solution
Le maximum de b (≈ 0,16) reste très inférieur à 1 : [AgL]⁺ n'est jamais majoritaire, il est **peu stable** (le second ligand se fixe plus facilement que le premier) et tend à se dismuter. Réaction (0) :

$$2[AgL]^+ \rightleftharpoons Ag^+ + [AgL_2]^+$$

### Q37
> [!INDICATION]
> (0) = (2) − (1) : exprimer K(0) en fonction de Kf₁ et Kf₂, puis calculer exp(3,75 − 2,96).

#### Solution
K(0) = Kf₂/Kf₁ = exp(3,75 − 2,96) = exp(0,79) ≈ **2,2**. K(0) > 1 : la dismutation est favorisée — [AgL]⁺ est thermodynamiquement peu stable (mais K modérée → la courbe b garde un maximum réel).

**Remarque** : sur la figure 6, a et c se croisent vers log [L] ≈ −3,35, soit β₂ ≈ 10^6,7 ; les valeurs 2,96 et 3,75 sont donc vraisemblablement des logarithmes décimaux (K(0) vaudrait alors 10^0,79 ≈ 6,2, en accord avec le maximum de 0,16 de b). On conserve ici les données telles qu'elles sont écrites (ln).

### Q38
> [!INDICATION]
> (3) = (1) + (2) → β₂ = Kf₁Kf₂ à 298 K. Pour 293 K, appliquer van't Hoff avec ΔrH°(3) = ΔrH°₁ + ΔrH°₂.

#### Solution
β₂(298 K) = exp(2,96 + 3,75) = exp(6,71) ≈ **8,2×10²**. À 293 K, ΔrH°(3) = −66,3 kJ/mol :

$$\ln\frac{\beta_2(293)}{\beta_2(298)} = -\frac{\Delta_rH^\circ}{R}\left(\frac{1}{293,15}-\frac{1}{298,15}\right) = +0,456$$

β₂(293 K) = exp(7,17) ≈ **1,3×10³**. La complexation étant exothermique, β₂ augmente quand T diminue.

### Q39
> [!INDICATION]
> ΔrG° = −RT ln β₂ à 298 K ; puis ΔrS° = (ΔrH° − ΔrG°)/T. Commenter le signe (3 particules → 1 complexe).

#### Solution
ΔrG°(298 K) = −8,314 × 298,15 × 6,71 ≈ −16,6 kJ·mol⁻¹.

$$\Delta_rS^\circ = \frac{-66\,300 + 16\,600}{298,15} \approx -167\ \text{J·K}^{-1}\text{·mol}^{-1}$$

Signe **négatif** attendu : 3 particules libres → 1 complexe, perte d'entropie de translation.

#### Compléments de cours — Partie I du problème 2 (tampons, titrage, complexes)

**Solutions tampons.** Mélange d'un acide faible et de sa base conjuguée en quantités comparables : pH = pKa + log([base]/[acide]) (Henderson-Hasselbalch), pH peu sensible à la dilution et aux ajouts modérés d'acide/base. Ici, HCl transforme une partie de l'imidazole en imidazolium : le couple ImH⁺/Im (pKa = 7,0) fixe le pH ≈ 7,0.

**Titrage d'un polyacide.** Un triacide H₃A titré par une base forte présente trois sauts d'équivalence aux volumes V, 2V, 3V (V = n_acide/c_base) ; à chaque demi-équivalence, pH = pKa du couple concerné. L'ajout préalable d'acide fort sert à partir de la forme totalement protonée H₃A (espèce unique, soluble).

**Complexes successifs.** Fractions molaires en fonction de [L] : l'ion libre décroît de 1 à 0, le complexe final croît de 0 à 1, l'intermédiaire passe par un maximum d'autant plus haut que Kf₂ << Kf₁. Dismutation 2ML ⇌ M + ML₂ de constante Kf₂/Kf₁ (ici ≈ 2,2 > 1 : l'intermédiaire est peu stable). β₂ = Kf₁Kf₂ ; van't Hoff (ΔrH° < 0 → K diminue quand T augmente) ; ΔrS° < 0 (diminution du nombre de particules libres).

## Partie II — Utilisation de l'imidazole comme catalyseur

Cette partie est une étude de cinétique chimique : loi de vitesse expérimentale v = (k₀ + k_cat[Im])[ester], vérification de l'ordre 1 par spectrophotométrie (Beer-Lambert) et méthode de Guggenheim, puis justification mécanistique par l'AEQS. **Rappel de cours** : ordre apparent (réactif en excès = pseudo-ordre) ; Beer-Lambert A = εℓc ; pour un ordre 1, ln(c₀−x) est affine en t ; méthode de Guggenheim : mesures à intervalles Δt réguliers, log(A(t+Δt)−A(t)) affine en t de pente −k/ln10 ; AEQS : d[I]/dt ≈ 0 pour un intermédiaire réactif.

### Q40
> [!INDICATION]
> Faire le bilan de la séquence : réactifs consommés, produits formés, catalyseur régénéré. Quels sont R′ et R dans l'ester ?

#### Solution
Bilan (imidazole régénéré) :

$$\boxed{CH_3COO-C_6H_4NO_2 + H_2O \rightarrow CH_3COOH + HO-C_6H_4NO_2}$$

(hydrolyse de l'acétate de 4-nitrophényle).

### Q41
> [!INDICATION]
> Si [Im] >> [ester], [Im] est quasi constante : regrouper k₀ + k_cat[Im] dans une constante apparente k_obs.

#### Solution
[Im] en fort excès → [Im] ≈ constante → v = k_obs[R′COOR] avec **k_obs = k₀ + k_cat[Im]** : ordre **apparent 1** par rapport à l'ester (pseudo-premier ordre).

### Q42
> [!INDICATION]
> Beer-Lambert sur RO⁻ seul absorbant : A = εℓ[RO⁻]. Exprimer [RO⁻] via l'avancement volumique x, et A_f via c₀ (réaction totale).

#### Solution
A(t) = εℓ x(t) et A_f = εℓ c₀, donc :

$$\boxed{A(t) = A_f\,\frac{x(t)}{c_0}}$$

### Q43
> [!INDICATION]
> Ordre 1 : x(t) = c₀(1 − e^(−k_obs t)). Calculer A(t+Δt) − A(t), passer au log, et montrer l'affinité en t.

#### Solution
A(t) = A_f(1 − e^(−k_obs t)) ;

$$A(t+\Delta t)-A(t) = A_f(1-e^{-k_{obs}\Delta t})\,e^{-k_{obs}t}$$

$$\log\left(A(t+\Delta t)-A(t)\right) = \log\left[A_f(1-e^{-k_{obs}\Delta t})\right] - \frac{k_{obs}}{\ln 10}\,t$$

: fonction **affine de t**, de pente −k_obs/ln 10.

### Q44
> [!INDICATION]
> Des droites confirment l'ordre 1. Comment obtenir k_obs sur chaque courbe (pente × ln 10, en log₁₀) ?

#### Solution
Les tracés de la figure 8 sont des **droites** → ordre apparent 1 **vérifié**. k_obs = −ln(10) × pente (en log₁₀), ou −pente en ln, sur chaque courbe.

### Q45
> [!INDICATION]
> k_obs = k₀ + k_cat[Im] : tracer k_obs en fonction de [Im] (tableau 4) → droite de pente k_cat et d'origine k₀. Faire une régression linéaire sur les 5 points.

#### Solution
Régression linéaire de k_obs vs [Im] sur les 5 points du tableau 4 :

$$\boxed{k_{cat} \approx 1,3\times10^{-1}\ \text{L·mol}^{-1}\text{·s}^{-1}}$$

$$\boxed{k_0 \approx 4\times10^{-5}\ \text{s}^{-1}}$$

Cette ordonnée à l'origine, de l'ordre de la dispersion des points, est peu précise : la réaction non catalysée est négligeable.

### Q46
> [!INDICATION]
> AEQS sur le premier intermédiaire I₁ : ne pas oublier l'étape retour k₄ : d[I₁]/dt = k₁[ester][Im] − (k₂+k₃)[I₁] + k₄[I₂][RO⁻] ≈ 0, et v = k₃[I₁] − k₄[I₂][RO⁻]. Quel terme négliger ensuite ?

#### Solution
On note I₂ l'ion N-acétylimidazolium formé avec RO⁻ (étape k₃, retour k₄). L'AEQS sur I₁ donne [I₁] = (k₁[ester][Im] + k₄[I₂][RO⁻])/(k₂+k₃). Alors v = k₃[I₁] − k₄[I₂][RO⁻], soit :

$$v = \frac{k_1 k_3[ester][Im] - k_2 k_4[I_2][RO^-]}{k_2 + k_3}$$

En négligeant le terme k₂k₄[I₂][RO⁻] (retour de I₂ vers I₁) devant k₁k₃[ester][Im], il reste v = (k₁k₃/(k₂+k₃))[Im][ester], soit v = k_cat[Im][R′COOR] avec k_cat = k₁k₃/(k₂+k₃) : **loi expérimentale retrouvée**.

> [!METHODE]
> AEQS : un intermédiaire réactif a une concentration quasi nulle et quasi constante ; il permet d'éliminer [I] et d'exprimer v en fonction des réactifs.

#### Compléments de cours — Partie II du problème 2 (cinétique de la catalyse)

**Loi de vitesse et ordre apparent.** v = k[ester]^α[Im]^β ; si Im est en grand excès, [Im] ≈ constante et v = k_obs[ester]^α avec k_obs = k₀ + k_cat[Im] (terme non catalysé + terme catalysé). Le tracé de k_obs en fonction de [Im] est une droite (pente k_cat, origine k₀).

**Suivi spectrophotométrique.** Si un seul produit absorbe à la longueur d'onde choisie, A = εℓ[produit] = εℓx (Beer-Lambert) et A_f = εℓc₀. **Méthode de Guggenheim** (A_f inconnue) : pour un ordre 1, log(A(t+Δt) − A(t)) est affine en t de pente −k/ln10, avec des mesures espacées d'un Δt fixe.

**AEQS.** Pour un mécanisme en deux actes (formation de I avec k₁, retour k₂, consommation k₃), d[I]/dt ≈ 0 donne [I] = k₁/(k₂+k₃)[A][B] et v = k₃[I] = (k₁k₃/(k₂+k₃))[A][B], à condition de négliger le retour du produit vers I — on retrouve une loi du type v = k_cat[Im][ester].

## Partie III — Utilisation de l'imidazole dans les solvants eutectiques profonds

Cette partie relève de la thermodynamique des changements d'état (diagramme binaire, eutectique, composé défini) et des équilibres gaz–liquide (potentiels chimiques, loi de Henry). **Rappel de cours** : diagramme binaire isobare ; liquidus/solidus ; eutectique (invariant, liquide + 2 solides) ; composé défini à fusion congruente ; liaison hydrogène intermoléculaire (N–H···N) et conséquences sur les températures de changement d'état. Potentiel chimique d'un gaz parfait : μ = μ° + RT ln(p/p°) ; d'un soluté en fraction molaire (état standard de Henry) : μ = μ* + RT ln x ; à l'équilibre gaz–liquide, loi de Henry p = H·x, et Δ_solG° = RT ln(H/p°).

### Q47
> [!INDICATION]
> L'abscisse est la fraction molaire en APTS : à quelle abscisse se trouve l'imidazole pur ? Où le liquidus y coupe-t-il l'axe vertical ?

#### Solution
L'imidazole pur correspond à x(APTS) = 0 : le liquidus y coupe l'axe à la température de fusion de l'imidazole pur, **T_f ≈ 90 °C** (lecture graphique, un peu plus de 90 °C).

### Q48
> [!INDICATION]
> Comparer les structures de l'imidazole (N–H) et du N-méthylimidazole (N–CH₃) : quelle interaction intermoléculaire l'un peut-il former et pas l'autre ?

#### Solution
L'imidazole possède un N–H : **liaisons hydrogène intermoléculaires N–H···N** à l'état solide et liquide, réseau cohésif → T_f ≈ 90 °C et T_éb = 255–256 °C élevées. Le N-méthylimidazole n'a pas de N–H → pas de liaison H → cohésion faible : T_f = −6 °C, T_éb = 198 °C, nettement inférieures.

### Q49
> [!INDICATION]
> Sur un diagramme binaire avec composé défini : au-dessus du liquidus (domaine 1) = liquide ; entre liquidus et solidus = L + solide ; sous le solidus = solides. Que sont les points où le liquidus présente un minimum (eutectiques) et un maximum local (composé à fusion congruente) ?

#### Solution
Composé défini à x(APTS) = 0,5 (verticale passant par B) et deux eutectiques :

- **1** : liquide homogène ;
- **2** : liquide + imidazole solide ;
- **3** : liquide + composé défini solide ;
- **4** : imidazole solide + composé défini solide ;
- **5** : liquide + composé défini solide ;
- **6** : liquide + APTS solide ;
- **7** : composé défini solide + APTS solide.

Points **A** (x(APTS) ≈ 0,25 ; ≈ 10 °C) et **C** (x(APTS) ≈ 0,67 ; ≈ 46 °C) : **eutectiques** (liquide en équilibre avec deux solides) ; point **B** (x(APTS) = 0,5 ; ≈ 148 °C) : **fusion congruente du composé défini**.

### Q50
> [!INDICATION]
> Le SEP étudié est l'eutectique de plus basse température : le point le plus bas du liquidus. Que lire sur les deux axes ? Pourquoi un tel mélange est-il un bon solvant ?

#### Solution
L'eutectique de plus faible température de fusion est le point **A** : x(APTS) ≈ 0,25, donc **x(imidazole) ≈ 0,75**, et **T_fus ≈ 10 °C**. **Intérêt** : cette température est très inférieure aux T_f des constituants purs (≈ 90 °C pour l'imidazole, ≈ 105 °C pour l'APTS) et inférieure à la température ambiante → le mélange est **liquide à température ambiante**, donc utilisable comme solvant (préparation facile, stabilité thermique, faible pression de vapeur saturante).

### Q51
> [!INDICATION]
> Potentiel chimique d'un gaz parfait à la température T et à la pression partielle p_CO₂, avec p° = 1 bar.

#### Solution
$$\mu_{CO_2(g)}(T,p) = \mu^\circ_{CO_2(g)}(T) + RT\ln\frac{p_{CO_2}}{p^\circ}$$

avec $p^\circ = 1$ bar (pression standard).

### Q52
> [!INDICATION]
> Potentiel chimique d'un soluté en fraction molaire, avec l'état standard de Henry (état hypothétique x = 1 obéissant à Henry).

#### Solution
$$\mu_{CO_2(l)}(T,x) = \mu^{*}_{CO_2(l)}(T) + RT\ln x_{CO_2,l}$$

### Q53
> [!INDICATION]
> À l'équilibre, μ_g = μ_l et p_CO₂ = H·x : en déduire H = p°·exp((μ*−μ°)/RT), donc Δ_solG° = RT ln(H/p°). Application numérique à 303,15 K avec H = 1,6×10² bar.

#### Solution
μ_g = μ_l à l'équilibre → p_CO₂ = H x avec H = p° exp((μ*−μ°)/RT), d'où :

$$\Delta_{sol}G^\circ = \mu^{*}_{CO_2(l)}(T) - \mu^\circ_{CO_2(g)}(T) = RT\ln\frac{H}{p^\circ}$$

$$\Delta_{sol}G^\circ = 8,314 \times 303,15 \times \ln(160) \approx +1,28\times10^4\ \text{J·mol}^{-1}$$

$$\boxed{\Delta_{sol}G^\circ \approx +12,8\ \text{kJ·mol}^{-1}\ \text{à 303,15 K}}$$

#### Compléments de cours — Partie III du problème 2 (diagrammes binaires, Henry)

**Diagrammes binaires solide-liquide (isobares).** Liquidus (au-dessus : liquide seul) ; solidus (en dessous : solides seuls) ; entre les deux, coexistence L + solide. Un **eutectique** est un invariant (L + 2 solides) au minimum du liquidus. Un **composé défini** (mélange de composition fixe, ici imidazole–APTS) fond de façon congruente (maximum local du liquidus). Un mélange eutectique a une température de fusion très inférieure à celles des constituants purs → liquide à basse température : d'où les « solvants eutectiques profonds » (SEP), liquides ioniques « verts » (préparation facile, faible pression de vapeur, ininflammables).

**Liaison hydrogène.** L'imidazole (N–H···N) forme un réseau de liaisons H intermoléculaires à l'état condensé, d'où des températures de fusion/ébullition élevées ; le N-méthylimidazole (pas de N–H) n'en forme pas → températures bien plus basses (T_f = −6 °C).

**Équilibre gaz–liquide et loi de Henry.** μ_gaz parfait = μ°(T) + RT ln(p/p°) ; μ_soluté (fraction molaire, état standard de Henry) = μ*(T) + RT ln x. À l'équilibre, p = H x (loi de Henry) et Δ_solG° = RT ln(H/p°). Ici Δ_solG° > 0 à 303 K : la dissolution standard est défavorisée, mais à p_CO₂ ≈ 1 bar, x ≈ 1/160 ≈ 6×10⁻³ (absorption modérée, réversible — d'où l'intérêt du captage du CO₂).

## Bilan

**Méthodes à retenir** :

- **Radioactivité** : conservation de A et Z dans une désintégration β+ (Q3) ; E = hc/λ (Q4) ; λ = ln2/t₁/₂ (Q5) ; isotopie = mêmes propriétés chimiques (Q7).
- **Chimie organique mécanistique** : C–H acide en α de P=O déprotonné par BuLi en solvant aprotique anhydre (Q9) ; imine = masquage de l'amine permettant l'alkylation au carbone, hydrolyse → carbonyle + ammonium (Q8, Q13) ; addition nucléophile sur C=O (hémiaminal) puis déshydratation catalysée par H⁺ (Q10, Q11) ; Dean-Stark pour déplacer l'équilibre (Q12) ; isocyanate → urée (Q14, Q15) ; NO⁺ : 8 OA → 8 OM, LUMO π* à plus grand coefficient sur N → contrôle orbitalaire, attaque sur N (Q16–Q20) ; CCM : Rf et polarité (Q21–Q23).
- **Stéréochimie et substitutions** : addition de Br₂ via l'ion bromonium (anti) mais pas F₂ (addition syn) (Q24) ; anomères de 8, descripteur CIP en Fischer (Q25, Q26) ; protection acétate + triflate + SN2 de ¹⁸F⁻ (inversion de Walden) + saponification (Q27–Q29).
- **Acido-basicité et complexes** : Henderson-Hasselbalch (Q30) ; titrage d'un triacide, pKa aux demi-équivalences, diagramme de prédominance (Q31–Q34) ; courbes de distribution, dismutation K = Kf₂/Kf₁, β₂ = Kf₁Kf₂, van't Hoff, ΔrS° < 0 (Q35–Q39).
- **Cinétique** : ordre apparent et k_obs = k₀ + k_cat[Im] (Q41) ; Beer-Lambert A = εℓx (Q42) ; Guggenheim (Q43, Q44) ; k_cat ≈ 0,13 L·mol⁻¹·s⁻¹, k₀ ≈ 4×10⁻⁵ s⁻¹ (Q45) ; AEQS → v = (k₁k₃/(k₂+k₃))[Im][ester] (Q46).
- **Thermodynamique des phases et Henry** : diagramme binaire, eutectique, composé défini (Q47, Q49, Q50) ; liaison H de l'imidazole (Q48) ; μ = μ° + RT ln(p/p°) et μ = μ* + RT ln x ; Δ_solG° = RT ln(H/p°) ≈ +12,8 kJ/mol (Q51–Q53).

**Pré-requis à revoir** : lois de conservation en physique nucléaire, acides/bases (Henderson, titrages, diagrammes de prédominance), mécanismes réactionnels (addition nucléophile, SN2, addition électrophile), théorie des OM (diagrammes corrélés, contrôle orbitalaire), cinétique (ordres, AEQS, méthodes graphiques), thermodynamique (van't Hoff, potentiels chimiques, loi de Henry, diagrammes binaires).

**Questions classiques transposables** : Q3 (conservation A, Z), Q30 (tampon), Q33 (pKa au titrage), Q36–Q38 (dismutation de complexes, van't Hoff), Q43 (Guggenheim), Q46 (AEQS), Q53 (Henry et Δ_solG°).

**Lectures graphiques** : pKa de l'histidine (figure 5), maximum de la courbe b (figure 6), points A, B, C et températures de fusion (figure 9) sont lus à la précision du tracé.
