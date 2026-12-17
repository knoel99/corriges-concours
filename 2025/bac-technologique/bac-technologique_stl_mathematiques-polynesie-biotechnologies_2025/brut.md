# Bac technologique STL — Biochimie, biologie et biotechnologies — Polynésie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0ad780b5c51415c6bba32f3d7b8b3b18b1142997#diff-95a06ccd1e29ffe5d2521bdb48602df9da3b7b146a2e50560f919356dfad55d2) |

## Présentation du sujet

Épreuve de spécialité « Biochimie, biologie et biotechnologies » du baccalauréat technologique STL, session 2025 (durée 3 h, calculatrice autorisée). Le sujet, « L'EPO : entre indications médicales et dérives sportives », porte sur l'érythropoïétine : sa production industrielle par génie génétique (EPO recombinante humaine, rh-EPO) et sa détection dans le cadre d'un contrôle antidopage.

Le sujet comporte **deux parties et 20 questions** :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q19, durée indicative 2 h 30) : amplification de la séquence codante de l'EPO par PCR (position des amorces, température de fusion et d'hybridation, contrôle de l'amplification par électrophorèse), clonage dans le plasmide pcDNA3.1+ (digestion, ligation, transformation, sélection), production de la rh-EPO par des cellules CHO transfectées, effets physiologiques d'injections répétées d'EPO (érythrocytes et VO2 max) ; puis dosage de l'EPO urinaire par ELISA et poursuite de l'analyse par focalisation isoélectrique (FIE) pour distinguer l'EPO endogène de l'EPO recombinante ;
- **Partie II — Question de synthèse** (Q20, durée indicative 30 min) : évolution des méthodologies de production des biomédicaments, de l'extraction de fluides biologiques à la bioproduction en bioréacteur, et obstacles des sociétés de biotechnologies.

Le questionnement mobilise les compétences C1 à C6. Les calculs (C2) concernent les Q2, Q7, Q10 et Q15. L'interprétation des données (C3, Q4, Q6, Q8, Q11, Q13 et Q19) et la synthèse (C5, Q9 et Q20) comptent chacune pour 5 points.

## Partie I — Questionnement scientifique et technologique

**1. — Production d'EPO recombinante et utilisation thérapeutique**

**1.1 — Amplification de la séquence codante de l'EPO humaine**

### Q1
#### Solution

L'amorce sens (5'-ATGGGGGTGCGCGTCCCAC-3') est **identique aux 19 premiers nucléotides du brin codant** (document 1). Elle s'hybride donc sur le **brin complémentaire** (brin matrice), en face de ces 19 nucléotides, c'est-à-dire à l'**extrémité 5' de la séquence codante**.

L'amorce anti-sens (5'-CCACCGCCATCCGCCCGC-3') est **complémentaire d'un segment du brin codant** situé au voisinage de l'**extrémité 3'** du fragment à amplifier ; elle s'hybride donc sur le **brin codant**.

Les deux brins étant antiparallèles, les deux amorces sont orientées **tête-bêche** : leurs extrémités 3' pointent **l'une vers l'autre**, vers l'intérieur de la séquence à amplifier (la polymérase n'allonge qu'à partir d'un 3').

Schéma simplifié (positions et orientations) :

```text
Brin codant          5' ───────────────────────────── 3'
Amorce anti-sens                            3' ←───── 5'

Amorce sens          5' ─────→ 3'
Brin complémentaire  3' ───────────────────────────── 5'
```

Les extrémités **5'** des amorces marquent les limites du fragment amplifié de 742 paires de bases, amorces comprises.

### Q2
#### Solution

La formule de Wallace s'applique à l'amorce sens 5'-ATGGGGGTGCGCGTCCCAC-3' (19 nucléotides). On dénombre :

- $n_A = 2$, $n_T = 3$, donc $n_A + n_T = 5$ ;
- $n_G = 8$, $n_C = 6$, donc $n_C + n_G = 14$.

$$T_m = 2 \times (n_A + n_T) + 4 \times (n_C + n_G)$$

$$T_m = 2 \times 5 + 4 \times 14 = 10 + 56$$

$$\boxed{T_m(\text{amorce sens}) = 66\ \text{°C}}$$

Cette valeur est cohérente avec la donnée du sujet : $T_m(\text{amorce anti-sens}) = 66\ \text{°C}$.

### Q3
#### Solution

La température d'hybridation se déduit de la température de fusion par la formule donnée :

$$T_h = T_m - 5\ \text{°C}$$

Pour l'amorce sens : $T_h = 66 - 5 = 61\ \text{°C}$.
Pour l'amorce anti-sens : $T_h = 66 - 5 = 61\ \text{°C}$.

L'écart entre les deux températures d'hybridation vaut $0\ \text{°C}$, inférieur ou égal à la condition de $2\ \text{°C}$ : le couple d'amorces est utilisable ensemble.

$$\boxed{T_h = 61\ \text{°C}}$$

### Q4
#### Solution

Le **puits 2**, témoin négatif sans ADN, ne présente aucune bande. On ne détecte donc pas de contamination par de l'ADN amplifiable. Le contrôle est valide.

Dans le **puits 3** (produits d'amplification), on observe une seule bande nette, légèrement en dessous du repère de 750 pb du puits 1 (document 2). Sa position est compatible avec les 742 pb attendues.

**L'amplification est efficace et paraît spécifique à la résolution du gel.** La taille seule ne permet pas d'identifier la séquence avec certitude.

**1.2 — Clonage des produits d'amplification contenant la séquence codante de l'EPO**

### Q5
#### Solution

Trois caractéristiques du plasmide pcDNA3.1+ (document 3) facilitent le clonage dans les bactéries.

1. **Le site multi-clonage (MCS)** contient plusieurs sites de restriction, dont BamH I et EcoR I : il permet d'insérer la séquence codante de l'EPO préalablement digérée par les mêmes enzymes (extrémités compatibles).
2. **Le gène de résistance AmpR** permet de sélectionner, sur milieu à l'ampicilline, les seules bactéries transformées par un plasmide (étape de production du plasmide recombiné).
3. **L'origine de réplication pUC ori** permet au plasmide de se répliquer dans la bactérie.

Pour l'étape suivante, **NeoR** sert à la sélection des cellules CHO transfectées et le **promoteur CMV** permet une forte expression du gène situé en aval dans ces cellules.

### Q6
#### Solution

Le plasmide recombiné est le pcDNA3.1+ dont le site de multiclonage (MCS) contient désormais le fragment de 742 pb portant la séquence codante de l'EPO. Le document 3 cite BamH I et EcoR I à titre d'exemples, sans préciser quels sites ont été utilisés.

```text
                       Promoteur CMV
                   ╭──────────→──────────╮
          AmpR ────┤                     ├──── MCS avec insert EPO
                   │      pcDNA3.1+      │     (742 pb)
       pUC ori ────┤      recombiné      │
                   ╰──────────┬──────────╯
                             NeoR
```

Le plasmide est circulaire et son ADN est bicaténaire. L'insert EPO (742 pb) est placé dans le MCS, **en aval du promoteur CMV**, ce qui permet son expression dans les cellules CHO. Les gènes de résistance AmpR et NeoR servent respectivement à la sélection bactérienne (ampicilline) et à la sélection des cellules transfectées (néomycine). L'origine pUC ori assure la réplication dans la bactérie.

### Q7
#### Solution

La longueur des fragments retirés lors de la digestion n'est pas précisée. En la négligeant, on obtient l'estimation suivante.

$$\text{taille} \approx \text{taille du pcDNA3.1+} + \text{taille de l'insert}$$

La taille du vecteur se lit sur la carte du document 3 : le pcDNA3.1+ mesure environ 5 400 pb (5,4 kb). Avec un insert de 742 pb :

$$\text{taille} \approx 5\,400 + 742 = 6\,142\ \text{pb}$$

$$\boxed{\text{taille du plasmide recombiné} \approx 6{,}1\ \text{kpb} \approx 6\,100\ \text{paires de bases}}$$

**1.3 — Production de l'EPO par des cultures de cellules de mammifères**

### Q8
#### Solution

Les cellules CHO utilisées sont **sensibles à la néomycine** : en présence de cet antibiotique, une cellule non transfectée, dépourvue du gène de résistance NeoR, meurt. Les cellules transfectées qui expriment le gène NeoR du plasmide résistent à cet antibiotique.

**La néomycine sélectionne les cellules CHO qui expriment NeoR.**

Cette sélection enrichit la culture en cellules porteuses du plasmide. La résistance à elle seule ne prouve ni l'intégration du plasmide dans le génome ni la production effective de rh-EPO.

### Q9
#### Solution

Récapitulation chronologique du processus de production de la rh-EPO :

1. **Amplification de la séquence codante de l'EPO par PCR** avec le couple d'amorces sens/anti-sens ($T_h = 61\ \text{°C}$) ; contrôle de l'amplification par électrophorèse (bande compatible avec les 742 pb attendues).
2. **Choix du plasmide pcDNA3.1+** (Q5) et **digestion enzymatique** du plasmide et des produits d'amplification par les mêmes enzymes de restriction du MCS.
3. **Ligation** de l'insert EPO dans le MCS du plasmide, en aval du promoteur CMV : obtention du plasmide recombiné.
4. **Transformation de bactéries** sensibles à l'ampicilline par le plasmide recombiné.
5. **Culture bactérienne en présence d'ampicilline** : sélection des bactéries transformées et production en grand nombre du plasmide recombiné.
6. **Extraction et purification du plasmide recombiné** à partir des bactéries.
7. **Transfection des cellules CHO** sensibles à la néomycine par le plasmide purifié.
8. **Culture des cellules CHO en présence de néomycine** pour sélectionner les cellules résistantes. Les cellules qui expriment le gène de l'EPO sécrètent la rh-EPO.
9. **Récolte de la rh-EPO** dans le milieu de culture, puis purification à usage thérapeutique.

**1.4 — Effets de l'injection d'EPO chez l'être humain**

### Q10
#### Solution

La variation de la concentration sanguine en érythrocytes entre le début de l'expérience ($C_0 = 4{,}5 \times 10^{12}$ érythrocytes·L⁻¹) et le jour 28 ($C_{28}$) est :

$$\text{Variation} = \frac{C_{28} - C_0}{C_0} \times 100$$

La lecture du document 4 au jour 28, fin de la période d'injections quotidiennes, donne une variation d'environ $+10\ \%$ pour les érythrocytes. On en tire :

$$C_{28} = C_0 \times \left(1 + \frac{\text{Variation}}{100}\right)$$

$$C_{28} = 4{,}5 \times 10^{12} \times \left(1 + \frac{10}{100}\right) = 4{,}5 \times 10^{12} \times 1{,}10$$

$$\boxed{C_{28} \approx 4{,}95 \times 10^{12}\ \text{érythrocytes}\cdot\text{L}^{-1}}$$

### Q11
#### Solution

**Pendant les injections**, la concentration sanguine d'érythrocytes augmente rapidement jusqu'à environ $+8\ \%$ à J15, puis plus lentement jusqu'à $+10\ \%$ à J28 (document 4).

**Après l'arrêt des injections**, la concentration diminue progressivement. À J50, elle reste supérieure de $6\ \%$ à sa valeur initiale.

**Ces observations indiquent que l'EPO stimule la production d'érythrocytes par la moelle osseuse (érythropoïèse).**

Interprétation : l'EPO injectée agit comme l'hormone naturelle — elle stimule la différenciation et la survie des précurseurs médullaires des érythrocytes, ce qui accroît la concentration sanguine. Après l'arrêt des injections, cette stimulation supplémentaire s'atténue. L'EPO joue donc un rôle de **régulation de la concentration sanguine d'érythrocytes** (et donc de la capacité de transport du dioxygène par le sang).

### Q12
#### Solution

Sur la courbe à cercles blancs du document 4, la VO2 max augmente de $5\ \%$ entre J0 et J28. Elle **continue d'augmenter après l'arrêt des injections**, jusqu'à un maximum observé de $+7{,}5\ \%$ à J42. Elle diminue ensuite, mais reste à environ $+5{,}5\ \%$ à J50. Son maximum est donc décalé par rapport à celui des érythrocytes, atteint à J28.

**Explication** : la VO2 max est la consommation maximale de dioxygène lors d'un exercice. Or le dioxygène est transporté par les érythrocytes : l'augmentation de leur concentration accroît la capacité de transport du dioxygène vers les muscles, donc la consommation maximale possible.

**Une VO2 max plus élevée peut permettre de soutenir un effort intense plus longtemps.** C'est l'avantage recherché dans les sports d'endurance. Le document 4 mesure la VO2 max et ne donne pas de résultat d'épreuve sportive.

**2. — Détection de l'EPO recombinante dans le cadre d'un contrôle antidopage**

**2.1 — Dosage de l'EPO par la méthode ELISA**

### Q13
#### Solution

Les étapes de lavage (3 lavages au tampon salin après l'incubation de l'échantillon, 3 lavages après l'incubation de l'anticorps marqué) servent à **éliminer tout réactif non fixé** :

- à l'étape 2, les lavages éliminent notamment l'EPO **non retenue** par les anticorps du fond du puits ;
- à l'étape 4, ils éliminent l'anticorps anti-EPO marqué à la HRP qui ne s'est **pas lié** à l'édifice moléculaire.

La HRP transforme le TMB même si l'anticorps qui la porte est resté libre dans le puits. Si le lavage est insuffisant, la HRP portée par les anticorps non fixés produit une couleur parasite. Le signal de fond peut alors entraîner une surestimation de la concentration, voire un faux positif dans un puits sans EPO. À l'inverse, un lavage trop agressif peut décrocher les complexes immunologiques et faire disparaître le signal, d'où un risque de faux négatif.

**La qualité des lavages conditionne la spécificité et la sensibilité du dosage ELISA.**

### Q14
#### Solution

Lorsque l'échantillon contient de l'EPO, deux anticorps la reconnaissent et forment avec elle un « sandwich » fixé au fond du puits.

```text
Anticorps de souris anti-EPO couplé à la peroxydase (HRP)
     │
     EPO humaine de l'échantillon
     │
Anticorps de souris anti-EPO immobilisé (capture)
══════════════════════════════════════════ Fond du puits
```

La HRP transforme le TMB incolore. Après l'arrêt de la réaction, la **solution est jaune**. Son absorbance à 450 nm augmente avec la concentration en EPO dans la gamme d'étalonnage.

$$\boxed{\text{Anticorps fixé — EPO — anticorps marqué HRP ; couleur jaune (lecture à 450 nm).}}$$

### Q15
#### Solution

La courbe d'étalonnage du document 5 a pour équation :

$$A(450\ \text{nm}) = 0{,}0117\,x - 0{,}0294$$

où $x$ est la concentration en EPO en mUI·mL⁻¹. Pour l'échantillon urinaire, $A = 0{,}508$ ; on isole $x$ :

$$x = \frac{A + 0{,}0294}{0{,}0117}$$

$$x = \frac{0{,}508 + 0{,}0294}{0{,}0117} = \frac{0{,}5374}{0{,}0117}$$

$$\boxed{x \approx 46\ \text{mUI}\cdot\text{mL}^{-1}}$$

### Q16
#### Solution

La concentration mesurée, environ 46 mUI·mL⁻¹, est **supérieure au seuil de 30 mUI·mL⁻¹** au-delà duquel une valeur peut signifier l'utilisation d'EPO recombinante (données du document 5 ; les valeurs physiologiques vont de 4 à 25 mUI·mL⁻¹).

Cependant, la méthode ELISA repose sur des anticorps dirigés contre l'EPO humaine : ils reconnaissent l'EPO **endogène** (produite par les reins du sportif) et l'EPO **recombinante** injectée de la même manière. Le dosage ne mesure qu'une **concentration totale**, sans permettre de conclure sur l'**origine** de l'EPO détectée : un sportif peut aussi présenter une concentration élevée pour une cause naturelle.

**La valeur obtenue (46 mUI·mL⁻¹) justifie une suspicion. La FIE est nécessaire pour rechercher l'origine de l'EPO.**

La FIE sépare les isoformes de l'EPO selon leur pH isoélectrique, qui diffère selon le nombre de chaînes sialiques : elle permettra de caractériser la présence d'isoformes d'origine recombinante.

**2.2 — Poursuite de l'analyse de l'échantillon**

### Q17
#### Solution

Le support de FIE porte un gradient de pH régulier de 2 à 6 ; chaque isoforme s'immobilise à la position où le pH du solvant égale son pHi. La lecture du profil du document 6 sur l'échelle de pH donne :

- La flèche A (EPO **endogène**) est à mi-chemin entre pH 3 et pH 4.
- La flèche B (EPO **recombinante**) est entre pH 4 et pH 5, aux deux tiers environ de cet intervalle en partant de la ligne de dépôt.

$$\boxed{\text{pHi}(A) \approx 3{,}5}$$

$$\boxed{\text{pHi}(B) \approx 4{,}7}$$

Les chaînes sialiques portent des charges négatives. Le pHi plus faible de l'isoforme A est compatible avec un plus grand nombre de ces chaînes que sur l'isoforme B.

### Q18
#### Solution

Les protéines sont déposées au centre de la bande, où le pH du gradient vaut 4 (gradient de 2 à 6). Pour une isoforme de pHi = 5 :

- au point de dépôt, le pH du solvant (4) est **inférieur** au pHi (5) : la charge globale de la protéine est **positive** ;
- chargée positivement, la protéine migre vers la **cathode** (électrode négative), c'est-à-dire du côté où le pH du gradient **augmente** ;
- en migrant, la protéine traverse des zones de pH croissant : sa charge globale diminue. Arrivée dans la zone où le pH vaut 5, égal à son pHi, sa charge globale devient **nulle** : elle s'immobilise.

**Une isoforme de pHi = 5 migre du dépôt (pH = 4) vers la cathode, jusqu'à la zone de pH 5, où elle se focalise.**

### Q19
#### Solution

Le profil FIE de l'échantillon urinaire du sportif (document 6) est à comparer aux profils de référence :

- Les trois bandes les plus intenses de l'échantillon se situent **au-dessus de la ligne de dépôt** (pH 4), autour de pH 5. L'une est à la hauteur de B (pHi voisin de 4,7). Cette répartition est proche de celle de l'EPO recombinante.
- Sous la ligne de dépôt, on ne retrouve pas les bandes intenses du témoin endogène, en particulier celle de l'isoforme A vers pH 3,5.

**Le profil de l'EPO détectée chez ce sportif indique une origine recombinante.** L'ELISA avait révélé une concentration élevée (Q15–Q16). La comparaison des profils de FIE précise l'origine de l'EPO.

## Partie II — Question de synthèse

### Q20
#### Solution

**Une évolution en trois temps.**

1. **L'extraction de substances biologiques.** Les protéines thérapeutiques étaient extraites de fluides biologiques ou d'organes : l'hormone de croissance provenait d'hypophyses prélevées sur des cadavres, collectées à l'échelle nationale. Des hypophyses contaminées ont transmis, par l'intermédiaire de l'hormone extraite, le prion responsable de la maladie de Creutzfeldt-Jakob. Des enfants traités dans les années 1980 ont développé la maladie plusieurs années plus tard.

2. **La production par génie génétique (années 1980–1990).** La connaissance des gènes et les procédés biotechnologiques ont ouvert une nouvelle voie : la protéine est produite par des organismes vivants ayant reçu le gène d'intérêt. Les autorisations se succèdent — insuline (1982), hormone de croissance humaine (1985), EPO (1988), facteur VIII (1992) — ce qui facilite la production à grande échelle. Pour l'hormone de croissance, cette méthode évite le recours à des hypophyses humaines potentiellement contaminées. La partie I illustre ce procédé pour la rh-EPO avec le clonage du gène dans un plasmide, l'amplification bactérienne du vecteur et l'expression dans des cellules de mammifères (CHO).

3. **La bioproduction industrielle contemporaine.** La production se fait aujourd'hui dans des bioréacteurs confinés et stériles : croissance cellulaire dans un milieu de culture aux paramètres critiques contrôlés (température, métabolites, gaz dissous, viabilité cellulaire), puis récolte, purification, filtration et inactivation virale pour isoler la protéine d'intérêt, avec de nombreux contrôles de qualité et des cycles de 5 à 21 jours.

**Les obstacles des sociétés de biotechnologies.**

- **La complexité du procédé biologique** : la bioproduction est plus variable, complexe et difficile à paramétrer qu'une synthèse chimique, car elle repose sur des cellules vivantes sensibles à leur environnement.
- **La réglementation et les contrôles qualité très stricts** imposent de nombreuses vérifications tout au long de la production.
- **La dépendance industrielle** : la France manque de fournisseurs technologiques pour les équipements et les matières premières critiques (par exemple les plasmides), ce qui rend les producteurs dépendants de fournisseurs internationaux.
- **La sécurité biologique** : maintenir un environnement stérile et maîtriser le risque viral (inactivation, filtration) reste une exigence permanente du procédé.

**Le passage de l'extraction à la production en bioréacteur a amélioré la sécurité et permis de produire à plus grande échelle. Il impose de maîtriser la variabilité du vivant et de sécuriser les approvisionnements.**

## Bilan

- **PCR et amorces** (Q1–Q4) : l'amorce sens est identique au début du brin codant et s'hybride sur le brin matrice ; l'amorce anti-sens fait l'inverse à l'autre extrémité ; leurs 3' pointent vers l'intérieur du fragment. Formule de Wallace : $T_m = 2(n_A+n_T) + 4(n_C+n_G)$, ici 66 °C pour les deux amorces ; $T_h = T_m - 5\ \text{°C} = 61\ \text{°C}$, avec un écart de 2 °C maximum entre amorces. L'électrophorèse valide l'amplification : témoin sans bande, bande unique proche de 750 pb, compatible avec les 742 pb attendues.
- **Clonage et production** (Q5–Q9) : un vecteur se juge à son origine de réplication, ses gènes de sélection et son promoteur ; le pcDNA3.1+ réunit pUC ori, AmpR, NeoR, promoteur CMV et un MCS. Le plasmide recombiné mesure environ 6,1 kpb (vecteur + 742 pb). La néomycine sélectionne les cellules CHO qui expriment NeoR. La chaîne complète : PCR → digestion → ligation → transformation bactérienne → sélection ampicilline → extraction du plasmide → transfection CHO → sélection néomycine → expression et récolte de la rh-EPO.
- **Effets physiologiques** (Q10–Q12). L'EPO stimule l'érythropoïèse. La concentration d'érythrocytes culmine à J28 (+10 %, soit 4,95 × 10¹² érythrocytes·L⁻¹) et la VO2 max à J42 (+7,5 %). Les deux valeurs restent supérieures à celles du départ à J50.
- **Détection** (Q13–Q19) : l'ELISA « sandwich » est sensible à la qualité des lavages (fond parasite, faux positifs) ; édifice anticorps fixé — EPO — anticorps HRP, produit jaune lu à 450 nm. La courbe d'étalonnage ($A = 0{,}0117x - 0{,}0294$) donne $x \approx 46$ mUI·mL⁻¹, au-delà du seuil de suspicion de 30 mUI·mL⁻¹. L'ELISA ne dit pas l'origine de l'EPO : la FIE sépare les isoformes selon leur pHi (A ≈ 3,5 et B ≈ 4,7) ; une isoforme de pHi supérieur au pH du dépôt migre vers la cathode jusqu'à son point de focalisation. Le profil de l'échantillon correspond à celui de l'EPO recombinante.
- **Question de synthèse** (Q20) : extraction de fluides biologiques (scandale de l'hormone de croissance extractive) → génie génétique (insuline 1982 à facteur VIII 1992) → bioproduction en bioréacteur ; obstacles : variabilité biologique, réglementation stricte, dépendance aux fournisseurs, sécurité biologique.
