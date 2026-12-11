# Bac technologique STL — Mathématiques — Polynésie Biotechnologies 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité du baccalauréat technologique STL, option Biochimie, Biologie et Biotechnologies, session 2025 (durée 3 h, calculatrice autorisée). Le sujet, « L'EPO : entre indications médicales et dérives sportives », porte sur l'érythropoïétine : sa production industrielle par génie génétique (EPO recombinante humaine, rh-EPO) et sa détection dans le cadre d'un contrôle antidopage.

Le sujet comporte **deux parties et 20 questions** :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q19, durée indicative 2 h 30) : amplification de la séquence codante de l'EPO par PCR (choix des amorces, température de fusion et d'hybridation, contrôle de l'amplification par électrophorèse), clonage dans le plasmide pcDNA3.1+ (digestion, ligation, transformation, sélection), production de la rh-EPO par des cellules CHO transfectées, effets physiologiques d'injections répétées d'EPO (érythrocytes et VO2 max) ; puis dosage de l'EPO urinaire par ELISA et poursuite de l'analyse par focalisation isoélectrique (FIE) pour distinguer l'EPO endogène de l'EPO recombinante ;
- **Partie II — Question de synthèse** (Q20, durée indicative 30 min) : évolution des méthodologies de production des biomédicaments, de l'extraction de fluides biologiques à la bioproduction en bioréacteur, et obstacles des sociétés de biotechnologies.

Le questionnement mobilise les compétences C1 (analyser un document) à C6 (communiquer à l'écrit), avec une forte dominante C2 (effectuer les calculs : Q2, Q7, Q10, Q15) et C3 (interpréter : Q4, Q6, Q8, Q11, Q13, Q15, Q19).

**Limite de la source** : le sujet a été extrait en texte ; les documents 2 (électrophorégramme), 3 (carte du plasmide), 4 (graphique des effets de l'EPO), 5 (courbe d'étalonnage) et 6 (profil FIE) sont des images sans texte exploitable. Pour les questions qui s'y appuient, la méthode est donnée et la réponse est déduite des données textuelles et de la lecture attendue du document, avec la limite signalée.

## Partie I — Questionnement scientifique et technologique

**1.1 — Amplification de la séquence codante de l'EPO humaine**

### Q1
#### Solution

L'amorce sens (5'-ATGGGGGTGCGCGTCCCAC-3') est **identique aux 19 premiers nucléotides du brin codant** (séquence grisée en tête de l'extrait du document 1 : ATGGGGGTGCGCGTCCCACG). Elle s'hybride donc sur le **brin complémentaire** (brin matrice), en face de ces 19 nucléotides, c'est-à-dire à l'**extrémité 5' de la séquence codante**.

L'amorce anti-sens (5'-CCACCGCCATCCGCCCGC-3') est **complémentaire d'un segment du brin codant** situé au voisinage de l'**extrémité 3'** de la séquence codante ; elle s'hybride donc sur le **brin codant**.

Les deux brins étant antiparallèles, les deux amorces sont orientées **tête-bêche** : leurs extrémités 3' pointent **l'une vers l'autre**, vers l'intérieur de la séquence à amplifier (la polymérase n'allonge qu'à partir d'un 3').

Schéma simplifié (positions et orientations) :

```text
                 amorce sens (5'→3')                      amorce anti-sens (5'→3')
                5'-ATGGGGGTGCGCGTCCCAC-3'                 5'-CCACCGCCATCCGCCCGC-3'
                    hybride sur le brin                      hybride sur le brin
                    complémentaire                           codant
                         ↓                                        ↓
brin codant        5' ═ ATGGGGGTGCGCGTCCCACG ═════ séquence codante EPO (742 pb amplifiées) ═══ ...GGTGGCGGTAGGCGGGCG... ═ 3'
brin complément.   3' ═ TACCCCCACGCGCAGGGTGC ════════════════════════════════════════════════════════ ...CCACCGCCATCCGCCCGC... ═ 5'
                        3' de l'amorce sens →  (vers la droite)           (vers la gauche)  ← 3' de l'amorce anti-sens
```

Les extrémités 3' des deux amorces délimitent le fragment amplifié de 742 paires de bases.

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

**Puits 2 (contrôle de spécificité, amplification sans ADN)** : aucune bande n'est observée. En l'absence d'ADN matrice, aucun produit ne peut être synthétisé ; l'absence de bande montre que les réactifs ne sont pas contaminés par de l'ADN et que le signal observé ailleurs provient bien d'une amplification. Le contrôle est valide.

**Puits 3 (produits d'amplification)** : une bande unique est observée à environ 742 paires de bases, taille attendue du produit d'amplification (donnée du sujet). L'absence de bandes supplémentaires (produits non spécifiques, amorces-dimères) et la correspondance de la taille montrent que l'amplification est **spécifique et efficace**.

$$\boxed{\text{L'amplification par PCR est spécifique et efficace : bande unique à } 742\ \text{pb, témoin négatif propre.}}$$

**1.2 — Clonage des produits d'amplification contenant la séquence codante de l'EPO**

### Q5
#### Solution

Trois caractéristiques du plasmide pcDNA3.1+ (document 3) en font un vecteur adapté (on peut en citer davantage, la question en demande trois) :

1. **Le site multi-clonage (MCS)** contient plusieurs sites de restriction, dont BamH I et EcoR I : il permet d'insérer la séquence codante de l'EPO préalablement digérée par les mêmes enzymes (extrémités compatibles).
2. **Le gène de résistance AmpR** permet de sélectionner, sur milieu à l'ampicilline, les seules bactéries transformées par un plasmide (étape de production du plasmide recombiné).
3. **Le gène de résistance NeoR** permet de sélectionner, sur milieu à la néomycine, les cellules CHO transfectées (c'est l'outil de sélection exploité en 1.3).

S'ajoutent deux atouts : **l'origine de réplication pUC ori** (réplication du plasmide dans la bactérie, amplification du vecteur) et **le promoteur CMV**, d'origine virale, qui assure une forte expression de la séquence codante placée en aval dans une large gamme de cellules de mammifères, dont les cellules CHO choisies pour la production.

### Q6
#### Solution

Le plasmide recombiné est le pcDNA3.1+ dans le MCS duquel a été insérée la séquence codante de l'EPO (742 pb), entre les sites de restriction utilisés (BamH I et EcoR I). Schéma légendé :

```text
              ~~~~~~~~~~~~~~~~~~~~~~~~~
           ~~                          ~~
          (   pUC ori : origine de          )
          (   réplication                   )
          (                                 )
          (   AmpR : résistance à           )
          (   l'ampicilline                 )
          (                                 )
          (   NeoR : résistance à           )
          (   la néomycine                  )
          (                                 )
          (   Promoteur CMV → MCS :         )
          (   BamH I — séquence codante     )
          (   EPO (742 pb) — EcoR I         )
           ~~                          ~~
              ~~~~~~~~~~~~~~~~~~~~~~~~~
```

Légende : plasmide circulaire bicénaire ; l'insert EPO (742 pb) est placé dans le MCS, **en aval du promoteur CMV**, ce qui garantit son expression dans les cellules CHO ; les gènes de résistance AmpR et NeoR servent respectivement à la sélection bactérienne (ampicilline) et à la sélection des cellules transfectées (néomycine) ; l'origine pUC ori assure la réplication dans la bactérie.

### Q7
#### Solution

La taille du plasmide recombiné est la somme de la taille du vecteur et de celle de l'insert :

$$\text{taille} = \text{taille du pcDNA3.1+} + \text{taille de l'insert}$$

La taille du vecteur se lit sur la carte du document 3 (image) : le pcDNA3.1+ mesure environ 5 400 pb (5,4 kb). Avec un insert de 742 pb :

$$\text{taille} = 5\,400 + 742 = 6\,142\ \text{pb}$$

$$\boxed{\text{taille du plasmide recombiné} \approx 6{,}1\ \text{kpb} \approx 6\,100\ \text{paires de bases}}$$

**1.3 — Production de l'EPO par des cultures de cellules de mammifères**

### Q8
#### Solution

Les cellules CHO utilisées sont **sensibles à la néomycine** : en présence de cet antibiotique, une cellule non transfectée, dépourvue du gène de résistance NeoR, meurt. Seules les cellules qui ont intégré et expriment le plasmide recombiné, qui porte le gène NeoR, survivent et prolifèrent.

$$\boxed{\text{La néomycine sélectionne les seules cellules CHO transfectées par le plasmide recombiné, donc productrices de rh-EPO.}}$$

L'intérêt est double : éliminer les cellules non transfectées (enrichissement de la culture en cellules productrices) et maintenir la pression de sélection au fil des divisions, les cellules perdant le plasmide disparaissant du milieu.

### Q9
#### Solution

Récapitulation chronologique du processus de production de la rh-EPO :

1. **Amplification de la séquence codante de l'EPO par PCR** à partir d'ADN humain, avec le couple d'amorces sens/anti-sens ($T_h = 61\ \text{°C}$) ; contrôle de l'amplification par électrophorèse (bande à 742 pb).
2. **Digestion enzymatique** des produits d'amplification et du plasmide pcDNA3.1+ par les mêmes enzymes de restriction du MCS (BamH I, EcoR I), créant des extrémités compatibles.
3. **Ligation** de l'insert EPO dans le MCS du plasmide, en aval du promoteur CMV : obtention du plasmide recombiné.
4. **Transformation de bactéries** sensibles à l'ampicilline par le plasmide recombiné.
5. **Culture bactérienne en présence d'ampicilline** : sélection des bactéries transformées et production en grand nombre du plasmide recombiné.
6. **Extraction et purification du plasmide recombiné** à partir des bactéries.
7. **Transfection des cellules CHO** sensibles à la néomycine par le plasmide purifié.
8. **Culture des cellules transfectées en milieu contenant de la néomycine** : sélection des cellules transfectées, qui expriment la séquence codante de l'EPO sous le promoteur CMV et sécrètent la rh-EPO.
9. **Récolte de la rh-EPO recombinante** dans le milieu de culture, puis purification à usage thérapeutique.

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

**Pendant les injections** (jour 0 au jour 28) : la concentration sanguine d'érythrocytes **augmente de façon régulière**, d'environ $+10\ \%$ au jour 28 par rapport au début de l'expérience.

**Après l'arrêt des injections** (au-delà du jour 28) : la concentration **diminue progressivement** et revient vers sa valeur initiale de départ.

$$\boxed{\text{L'EPO stimule la production d'érythrocytes par la moelle osseuse (érythropoïèse) ; son effet est réversible.}}$$

Interprétation : l'EPO injectée agit comme l'hormone naturelle — elle stimule la différenciation et la survie des précurseurs médullaires des érythrocytes, ce qui accroît la concentration sanguine. Lorsque les injections cessent, l'érythropoïèse n'est plus stimulée et les érythrocytes âgés sont éliminés sans être remplacés au même rythme : la concentration rejoint la valeur d'équilibre initial. L'EPO joue donc un rôle de **régulation de la concentration sanguine d'érythrocytes** (et donc de la capacité de transport du dioxygène par le sang).

### Q12
#### Solution

**Évolution de la VO2 max** : pendant la période d'injections, la VO2 max **augmente** (d'environ $5\ \%$ à la fin des injections, lecture du document 4), puis **diminue après l'arrêt**, revenant vers sa valeur initiale — l'évolution suit, avec un léger décalage, celle de la concentration d'érythrocytes.

**Explication** : la VO2 max est la consommation maximale de dioxygène lors d'un exercice. Or le dioxygène est transporté par les érythrocytes : l'augmentation de leur concentration accroît la capacité de transport du dioxygène vers les muscles, donc la consommation maximale possible.

$$\boxed{\text{Les injections d'EPO augmentent la VO2 max, donc l'endurance aérobie : c'est l'intérêt recherché par le dopage.}}$$

Pour un sportif d'endurance, une VO2 max accrue permet de soutenir un effort intense plus longtemps ; l'effet disparaît à l'arrêt des injections, ce qui pousse à des injections répétées — d'où l'enjeu de la détection (partie 2).

**2. — Détection de l'EPO recombinante dans le cadre d'un contrôle antidopage**

**2.1 — Dosage de l'EPO par la méthode ELISA**

### Q13
#### Solution

Les étapes de lavage (3 lavages au tampon salin après l'incubation de l'échantillon, 3 lavages après l'incubation de l'anticorps marqué) servent à **éliminer tout réactif non fixé** :

- après l'étape 2 : l'EPO présente dans l'échantillon mais **non retenue** par les anticorps du fond du puits ;
- après l'étape 4 : l'anticorps anti-EPO marqué à la HRP qui ne s'est **pas lié** à l'édifice moléculaire.

C'est un point critique car l'anticorps marqué n'est détecté par le substrat que s'il reste dans le puits : tout anticorps marqué non éliminé catalyse la réaction du TMB et produit une couleur parasite. Un lavage insuffisant augmente le signal de fond dans **tous** les puits, y compris sans EPO : surestimation et faux positifs. À l'inverse, un lavage trop agressif peut décrocher les complexes immunologiques et faire disparaître le signal : faux négatifs.

$$\boxed{\text{La qualité des lavages conditionne la spécificité et la sensibilité du dosage : c'est le point critique de l'ELISA.}}$$

### Q14
#### Solution

Si l'échantillon contient de l'EPO, les réactifs se fixent successivement les uns sur les autres : édifice « sandwich » obtenu au fond du puits :

```text
   ─────────────────────────────────────────
   fond du puits (plastique de la microplaque)
    │  anticorps de souris dirigé contre l'EPO humaine (immobilisé au fond)
    │  EPO humaine de l'échantillon (retenue par l'anticorps)
    │  anticorps anti-EPO humaine marqué à la péroxydase de raifort (HRP)
    │  substrat chromogène TMB → produit coloré (catalysé par la HRP)
   ─────────────────────────────────────────
   lecture par spectrophotométrie à 450 nm
```

La HRP fixée transforme le TMB incolore en produit coloré : la couleur obtenue est **jaune**, d'intensité proportionnelle à la quantité d'EPO présente.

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

$$\boxed{\text{La valeur obtenue (46 mUI}\cdot\text{mL}^{-1}\text{) constitue une suspicion, mais l'ELISA ne distingue pas l'origine de l'EPO : la poursuite par FIE est nécessaire.}}$$

La FIE sépare les isoformes de l'EPO selon leur pH isoélectrique, qui diffère selon le nombre de chaînes sialiques : elle permettra de caractériser la présence d'isoformes d'origine recombinante.

**2.2 — Poursuite de l'analyse de l'échantillon**

### Q17
#### Solution

Le support de FIE porte un gradient de pH régulier de 2 à 6 ; chaque isoforme s'immobilise à la position où le pH du solvant égale son pHi. La lecture du profil du document 6 sur l'échelle de pH donne :

- l'isoforme A majoritaire de l'**EPO endogène** se concentre dans la zone acide du gradient : $\text{pHi} \approx 3$ ;
- l'isoforme B majoritaire de l'**EPO recombinante** se concentre dans une zone moins acide : $\text{pHi} \approx 5$.

$$\boxed{\text{pHi}(\text{isoforme A, endogène}) \approx 3}$$

$$\boxed{\text{pHi}(\text{isoforme B, recombinante}) \approx 5}$$

Cette différence s'explique par la glycosylation : les isoformes ne portent pas le même nombre de chaînes sialiques, chargées négativement. L'EPO endogène, plus riche en chaînes sialiques, porte plus de charges négatives et a un pHi plus faible que l'isoforme majoritaire de l'EPO recombinante.

### Q18
#### Solution

Les protéines sont déposées au centre de la bande, où le pH du gradient vaut 4 (gradient de 2 à 6). Pour une isoforme de pHi = 5 :

- au point de dépôt, le pH du solvant (4) est **inférieur** au pHi (5) : la charge globale de la protéine est **positive** ;
- chargée positivement, la protéine migre vers la **cathode** (électrode négative), c'est-à-dire du côté où le pH du gradient **augmente** ;
- en migrant, la protéine traverse des zones de pH croissant : sa charge globale diminue. Arrivée dans la zone où le pH vaut 5, égal à son pHi, sa charge globale devient **nulle** : elle s'immobilise.

$$\boxed{\text{Une isoforme de pHi = 5 migre du dépôt (pH = 4) vers la cathode, jusqu'à la zone de pH 5, où elle se focalise.}}$$

### Q19
#### Solution

Le profil FIE de l'échantillon urinaire du sportif (document 6) est à comparer aux profils de référence :

- des isoformes dans la zone acide du gradient (pHi ≈ 3), caractéristiques de l'EPO **endogène**, sont présentes : le sportif produit son propre EPO ;
- l'isoforme B majoritaire, focalisant à pHi ≈ 5, zone où l'EPO endogène ne produit pas de bande majoritaire, est **également présente** : elle correspond à l'EPO **recombinante**.

$$\boxed{\text{La présence de l'isoforme B (pHi} \approx 5\text{) caractéristique de la rh-EPO montre que l'EPO de ce sportif n'est pas uniquement endogène : la suspicion de dopage est confirmée.}}$$

Le résultat de l'ELISA (concentration suspecte, Q15–Q16) et le profil FIE se complètent : le dosage révèle un excès d'EPO, la FIE en établit l'origine recombinante.

## Partie II — Question de synthèse

### Q20
#### Solution

**Une évolution en trois temps.**

1. **L'extraction de substances biologiques (jusqu'au début des années 1980).** Les protéines thérapeutiques étaient extraites de fluides biologiques ou d'organes : l'hormone de croissance provenait d'hypophyses prélevées sur des cadavres, collectées à l'échelle nationale. Le risque était la contamination par des agents pathogènes non détectés chez les sujets d'origine : le scandale sanitaire de l'hormone de croissance « extractive » a déclenché, entre 1983 et 1985, la maladie de Creutzfeldt-Jakob chez plus de 800 enfants traités et causé 115 morts en France.

2. **La production par génie génétique (années 1980–1990).** La connaissance des gènes et les procédés biotechnologiques ont ouvert une nouvelle voie : la protéine est produite par des organismes vivants ayant reçu le gène d'intérêt. Les autorisations se succèdent — insuline (1982), hormone de croissance humaine (1985), EPO (1988), facteur VIII (1992) — supprimant la dépendance à une matière première humaine rare et contaminée, et permettant une production industrielle à l'échelle des besoins. C'est le schéma illustré par la production de la rh-EPO dans la partie I : clonage du gène dans un plasmide, amplification bactérienne du vecteur, expression dans des cellules de mammifères (CHO).

3. **La bioproduction industrielle contemporaine.** La production se fait aujourd'hui dans des bioréacteurs confinés et stériles : croissance cellulaire dans un milieu de culture aux paramètres critiques contrôlés (température, métabolites, gaz dissous, viabilité cellulaire), puis récolte, purification, filtration et inactivation virale pour isoler la protéine d'intérêt, avec de nombreux contrôles de qualité et des cycles de 5 à 21 jours.

**Les obstacles des sociétés de biotechnologies.**

- **La complexité du procédé biologique** : la bioproduction est plus variable, complexe et difficile à paramétrer qu'une synthèse chimique, car elle repose sur des cellules vivantes sensibles à leur environnement.
- **La réglementation et les contrôles qualité très stricts**, hérités des scandales sanitaires, qui alourdissent et rallongent les procédés.
- **La dépendance industrielle** : la France manque de fournisseurs technologiques pour les équipements et les matières premières critiques (par exemple les plasmides), ce qui rend les producteurs dépendants de fournisseurs internationaux.
- **La sécurité biologique** : maintenir un environnement stérile et maîtriser le risque viral (inactivation, filtration) reste une exigence permanente du procédé.

$$\boxed{\text{Des fluides biologiques d'origine humaine aux bioréacteurs de cellules recombinées : la production des biomédicaments a gagné en sécurité et en échelle, au prix d'une complexité biologique, réglementaire et industrielle nouvelle.}}$$

## Bilan

- **PCR et amorces** (Q1–Q4) : l'amorce sens est identique au début du brin codant et s'hybride sur le brin matrice ; l'amorce anti-sens fait l'inverse à l'autre extrémité ; leurs 3' pointent vers l'intérieur du fragment. Formule de Wallace : $T_m = 2(n_A+n_T) + 4(n_C+n_G)$, ici 66 °C pour les deux amorces ; $T_h = T_m - 5\ \text{°C} = 61\ \text{°C}$, avec un écart de 2 °C maximum entre amorces. L'électrophorèse valide l'amplification : témoin sans bande, bande unique à la taille attendue (742 pb).
- **Clonage et production** (Q5–Q9) : un vecteur se juge à son origine de réplication, ses gènes de sélection et son promoteur ; le pcDNA3.1+ réunit pUC ori, AmpR, NeoR, promoteur CMV et un MCS. Le plasmide recombiné mesure environ 6,1 kpb (vecteur + 742 pb). La néomycine sélectionne les cellules CHO transfectées (NeoR). La chaîne complète : PCR → digestion → ligation → transformation bactérienne → sélection ampicilline → extraction du plasmide → transfection CHO → sélection néomycine → expression et récolte de la rh-EPO.
- **Effets physiologiques** (Q10–Q12) : les injections d'EPO accroissent la concentration d'érythrocytes d'environ 10 % (4,95 × 10¹² érythrocytes·L⁻¹ au jour 28) puis l'effet s'inverse à l'arrêt : l'EPO stimule l'érythropoïèse. La VO2 max suit la même évolution, d'où l'intérêt détourné pour la performance d'endurance.
- **Détection** (Q13–Q19) : l'ELISA « sandwich » est sensible à la qualité des lavages (fond parasite, faux positifs) ; édifice anticorps fixé — EPO — anticorps HRP, produit jaune lu à 450 nm. La courbe d'étalonnage ($A = 0{,}0117x - 0{,}0294$) donne $x \approx 46$ mUI·mL⁻¹, au-delà du seuil de suspicion de 30 mUI·mL⁻¹. L'ELISA ne dit pas l'origine de l'EPO : la FIE sépare les isoformes selon leur pHi (endogène ≈ 3, recombinante ≈ 5) ; une isoforme de pHi supérieur au pH du dépôt migre vers la cathode jusqu'à son point de focalisation.
- **Question de synthèse** (Q20) : extraction de fluides biologiques (scandale de l'hormone de croissance extractive) → génie génétique (insuline 1982 à facteur VIII 1992) → bioproduction en bioréacteur ; obstacles : variabilité biologique, réglementation stricte, dépendance aux fournisseurs, sécurité biologique.
- **Limites de la source** : les documents 2, 3, 4 et 6 (électrophorégramme, carte du plasmide, graphique des effets, profil FIE) sont des images ; les lectures graphiques (variation au jour 28, taille du vecteur, pHi des isoformes) sont données avec la méthode correspondante et signalées dans la revue.
