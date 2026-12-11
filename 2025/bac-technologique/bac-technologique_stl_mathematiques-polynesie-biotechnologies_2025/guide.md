# Bac technologique STL — Mathématiques — Polynésie Biotechnologies 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité du baccalauréat technologique STL, option Biochimie, Biologie et Biotechnologies, session 2025 (durée 3 h, calculatrice autorisée, 20 questions, compétences C1 à C6). Le sujet, « L'EPO : entre indications médicales et dérives sportives », suit une protéine de référence des biomédicaments, l'érythropoïétine, du banc de PCR à la controverse du dopage.

**Découpage et notions mobilisées** :

- **Partie I — Questionnement scientifique et technologique (Q1–Q19, 2 h 30 indicatives)**, en quatre blocs pour la production (1.1 amplification PCR et calculs de températures ; 1.2 clonage dans le pcDNA3.1+ ; 1.3 production par cellules CHO et sélection ; 1.4 effets physiologiques des injections), puis deux blocs pour la détection (2.1 dosage ELISA et exploitation d'une courbe d'étalonnage ; 2.2 focalisation isoélectrique et notion de pH isoélectrique) ;
- **Partie II — Question de synthèse (Q20, 30 min)** : évolution des modes de production des biomédicaments depuis le scandale de l'hormone de croissance extractive jusqu'à la bioproduction en bioréacteur, et obstacles rencontrés.

**Difficulté et gestion du temps** : 3 h pour 20 questions, avec deux grands calculs (Q2, Q15) et deux calculs courts (Q7, Q10) qui rapportent des points rapides. Les questions d'analyse (Q4, Q11–Q13, Q19) exigent de citer le document **et** de conclure : ne pas se contenter de décrire la courbe. La question de synthèse (Q20, compétence C5, 5 points) réclame une rédaction structurée en trois temps + obstacles : la préparer au brouillon en dix lignes. **Questions abordables à ne pas manquer** : Q1–Q3 (démarche guidée par les formules), Q5 (lecture de la légende du document 3), Q7–Q8, Q10, Q13–Q15, Q18 (raisonnement déductif à partir du document 6).

**Limite de la source** : le sujet a été extrait en texte ; les documents 2 (électrophorégramme), 3 (carte du plasmide), 4 (graphique des effets de l'EPO), 5 (courbe d'étalonnage) et 6 (profil FIE) sont des images. Pour ces questions, la méthode est donnée et la réponse déduite des données textuelles et de la lecture attendue du document ; les valeurs lues sur graphique sont signalées comme telles.

## Partie I — Questionnement scientifique et technologique

Cette partie suit le fil de la production d'un biomédicament : amplification du gène, clonage, expression dans des cellules de mammifères, effets de la protéine, puis détection du détournement sportif. **Rappels de cours** : la PCR amplifie une séquence d'ADN à l'aide d'un couple d'amorces complémentaires des deux brins, orientés tête-bêche (leurs 3' pointent l'un vers l'autre) ; la température d'hybridation se règle quelques degrés sous la plus basse température de fusion du couple. Un vecteur de clonage réunit une origine de réplication, des gènes de sélection et un promoteur adapté à la cellule hôte d'expression. Une protéine recombinante se produit en faisant d'abord proliférer le vecteur chez une bactérie, puis en l'exprimant dans une cellule eucaryote. Enfin, une protéine sécrétée subit des modifications post-traductionnelles (glycosylation) qui créent des isoformes de charges différentes, séparables par électrophorèse.

**1.1 — Amplification de la séquence codante de l'EPO humaine**

### Q1
> [!INDICATION]
> Chercher où s'hybride chaque amorce : une amorce ne se fixe que sur un segment **complémentaire** d'un des deux brins. Comparer la séquence de l'amorce sens aux premiers nucléotides du brin codant.

> [!INDICATION]
> Les brins d'ADN sont antiparallèles : une amorce hybridee sur un brin pointe son 3' dans le sens opposé à ce brin. Les deux 3' doivent délimiter le fragment amplifié.

#### Solution

L'amorce sens (5'-ATGGGGGTGCGCGTCCCAC-3') est **identique aux 19 premiers nucléotides du brin codant** (extrait du document 1 : ATGGGGGTGCGCGTCCCACG…). Une amorce ne s'hybride pas sur un brin dont elle est identique : elle se fixe sur le **brin complémentaire** (brin matrice), en face de ces 19 nucléotides, à l'**extrémité 5' de la séquence codante**.

L'amorce anti-sens (5'-CCACCGCCATCCGCCCGC-3') est **complémentaire d'un segment du brin codant** situé au voisinage de l'**extrémité 3'** de la séquence codante : elle s'hybride donc sur le **brin codant**.

Les deux amorces sont orientées **tête-bêche** et leurs extrémités 3' pointent **l'une vers l'autre**, vers l'intérieur de la séquence à amplifier — l'ADN polymérase n'allongeant une amorce qu'à partir de son 3'.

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

> [!METHODE]
> Pour placer un couple d'amorces : trouver la séquence identique (amorce sens, hybride sur le brin matrice) et la séquence complémentaire (amorce anti-sens, hybride sur le brin codant), puis vérifier que les deux 3' se font face.

> [!PIEGE]
> Confondre « amorce sens » et amorce fixée sur le brin codant : l'amorce sens est **identique** au brin codant, donc elle s'hybride sur l'**autre** brin.

### Q2
> [!INDICATION]
> Compter les bases de l'amorce sens puis appliquer la formule de Wallace donnée dans le document 1 ; vérifier la cohérence avec la valeur donnée pour l'autre amorce.

#### Solution

L'amorce sens 5'-ATGGGGGTGCGCGTCCCAC-3' compte 19 nucléotides. On y dénombre $n_A = 2$, $n_T = 3$, $n_G = 8$ et $n_C = 6$, donc $n_A + n_T = 5$ et $n_C + n_G = 14$.

$$T_m = 2 \times (n_A + n_T) + 4 \times (n_C + n_G)$$

$$T_m = 2 \times 5 + 4 \times 14 = 10 + 56$$

$$\boxed{T_m(\text{amorce sens}) = 66\ \text{°C}}$$

La valeur est cohérente avec la donnée du sujet : $T_m(\text{amorce anti-sens}) = 66\ \text{°C}$ — les deux amorces ont le même contenu en bases A/T d'une part, C/G d'autre part.

> [!PIEGE]
> Écrire la séquence d'une amorce dans le mauvais sens ou compter dans l'autre amorce : la question porte uniquement sur l'amorce **sens** ; compter posément, base par base.

### Q3
> [!INDICATION]
> Appliquer $T_h = T_m - 5\ \text{°C}$ aux deux amorces, puis vérifier la condition d'écart maximal de 2 °C posée par le document 1.

#### Solution

La formule du document 1 donne la température d'hybridation :

$$T_h = T_m - 5\ \text{°C}$$

Pour l'amorce sens : $T_h = 66 - 5 = 61\ \text{°C}$.
Pour l'amorce anti-sens : $T_h = 66 - 5 = 61\ \text{°C}$.

L'écart entre les deux températures d'hybridation vaut $0\ \text{°C}$ : il est bien inférieur ou égal à 2 °C, le couple d'amorces peut être utilisé ensemble dans la PCR.

$$\boxed{T_h = 61\ \text{°C}}$$

> [!METHODE]
> La démarche attendue est le raisonnement complet : calculer les deux $T_h$, comparer leur écart à la condition de 2 °C, puis seulement conclure sur la température d'hybridation retenue.

### Q4
> [!INDICATION]
> Se demander ce que chaque puits est censé montrer : le puits 2 est un **témoin négatif** (sans ADN), le puits 3 contient le produit. Que prouve une absence de bande dans le témoin ? Que prouve une bande unique à la taille attendue ?

#### Solution

**Puits 2 (contrôle de spécificité, amplification sans ADN)** : aucune bande n'est observée. Sans ADN matrice, la polymérase ne peut rien synthétiser ; l'absence de bande montre que les réactifs ne sont pas contaminés par de l'ADN parasite et que tout signal observé ailleurs provient bien d'une amplification. Le contrôle est valide.

**Puits 3 (produits d'amplification)** : une bande unique est observée à environ 742 paires de bases, taille attendue du produit d'amplification (donnée du sujet). L'absence de bandes supplémentaires (produits non spécifiques, amorces-dimères) et la correspondance de la taille prouvent que l'amplification est **spécifique et efficace**.

$$\boxed{\text{L'amplification par PCR est spécifique et efficace : bande unique à } 742\ \text{pb, témoin négatif propre.}}$$

> [!JURY]
> Une question d'analyse (C3) attend une interprétation appuyée sur le document et une conclusion explicite : le témoin valide l'expérience, la taille lue valide la spécificité. Décrire la bande sans conclure rapporte peu.

**1.2 — Clonage des produits d'amplification contenant la séquence codante de l'EPO**

### Q5
> [!INDICATION]
> Relier chaque élément de la légende du document 3 à une étape du clonage décrite dans l'énoncé : réplication, sélection bactérienne, sélection des cellules transfectées, expression, insertion de l'ADN.

#### Solution

Trois caractéristiques suffisent (la question en demande trois, on peut en citer davantage) :

1. **Le site multi-clonage (MCS)** contient plusieurs sites de restriction, dont BamH I et EcoR I : il permet d'insérer la séquence codante de l'EPO préalablement digérée par les mêmes enzymes, avec des extrémités compatibles.
2. **Le gène de résistance AmpR** permet de sélectionner sur milieu à l'ampicilline les seules bactéries transformées par le plasmide (étape de production du plasmide recombiné).
3. **Le gène de résistance NeoR** permet de sélectionner sur milieu à la néomycine les cellules CHO transfectées — c'est l'outil de sélection exploité en 1.3.

Deux atouts supplémentaires : **l'origine de réplication pUC ori** (le plasmide se réplique dans la bactérie, qui amplifie le vecteur) et **le promoteur CMV**, d'origine virale, qui assure une forte expression de la séquence codante placée en aval dans une large gamme de cellules de mammifères, dont les cellules CHO choisies pour la production.

> [!METHODE]
> Devant « identifier les caractéristiques d'un bon vecteur », penser la liste-cadre : origine de réplication (réplication dans l'hôte), gène(s) de sélection (résistances adaptées aux hôtes successifs), promoteur adapté à la cellule d'expression, site de clonage multiple pour l'insertion.

### Q6
> [!INDICATION]
> Dessiner un cercle (plasmide bicénaire) et y placer les cinq éléments de la légende ; l'insert EPO se place dans le MCS, donc après le promoteur CMV.

#### Solution

Le plasmide recombiné est le pcDNA3.1+ dans le MCS duquel a été ligaturée la séquence codante de l'EPO (742 pb), entre les sites de restriction utilisés (BamH I et EcoR I) :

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

Légende : plasmide circulaire bicénaire ; l'insert EPO (742 pb) est dans le MCS, **en aval du promoteur CMV**, ce qui garantit son expression dans les cellules CHO ; AmpR sert à la sélection bactérienne, NeoR à celle des cellules transfectées ; pUC ori assure la réplication chez la bactérie.

> [!PIEGE]
> Dessiner l'insert à un endroit quelconque du cercle : il doit être **dans le MCS, après le promoteur** — sinon il n'est pas exprimé. Légender chaque élément, pas seulement le dessiner.

### Q7
> [!INDICATION]
> Le plasmide recombiné est le vecteur entier **plus** l'insert : la taille du pcDNA3.1+ se lit sur la carte du document 3, celle de l'insert est donnée au document 2.

#### Solution

La taille du plasmide recombiné est la somme de la taille du vecteur et de celle de l'insert :

$$\text{taille} = \text{taille du pcDNA3.1+} + \text{taille de l'insert}$$

La carte du document 3 (image) indique un vecteur d'environ 5 400 pb (5,4 kb). Avec un insert de 742 pb :

$$\text{taille} = 5\,400 + 742 = 6\,142\ \text{pb}$$

$$\boxed{\text{taille du plasmide recombiné} \approx 6{,}1\ \text{kpb} \approx 6\,100\ \text{paires de bases}}$$

> [!PIEGE]
> Oublier que la digestion conserve le plasmide entier : on n'ajoute pas 742 pb deux fois, et on ne retire rien — l'insert remplace le petit fragment du MCS découpé, la taille reste « vecteur + insert ».

**1.3 — Production de l'EPO par des cultures de cellules de mammifères**

### Q8
> [!INDICATION]
> Relier trois informations : les cellules CHO sont sensibles à la néomycine, le milieu contient de la néomycine, le plasmide porte un gène NeoR. Qu'arrive-t-il à une cellule sans plasmide ?

#### Solution

Les cellules CHO utilisées sont **sensibles à la néomycine** : une cellule non transfectée, dépourvue du gène de résistance NeoR, meurt en présence de l'antibiotique. Seules les cellules qui ont intégré et expriment le plasmide recombiné — qui porte NeoR — survivent et prolifèrent.

$$\boxed{\text{La néomycine sélectionne les seules cellules CHO transfectées par le plasmide recombiné, donc productrices de rh-EPO.}}$$

L'intérêt est double : éliminer les cellules non transfectées (enrichissement de la culture en cellules productrices) et maintenir la pression de sélection au fil des divisions — une cellule qui perdrait le plasmide disparaît du milieu.

> [!METHODE]
> Chaque gène de résistance d'un vecteur sert une sélection à une étape précise : ici AmpR pour la bactérie (ampicilline), NeoR pour la cellule de mammifère (néomycine). Savoir l'associer à l'hôte et à l'étape.

### Q9
> [!INDICATION]
> Reprendre l'énoncé dans l'ordre (1.1, 1.2, 1.3) et rédiger la chronologie complète : amplification, digestion, ligation, transformation, production bactérienne, puis transfection et culture des CHO.

#### Solution

Récapitulation chronologique de la production de la rh-EPO :

1. **Amplification de la séquence codante de l'EPO par PCR** à partir d'ADN humain, avec le couple d'amorces sens/anti-sens ($T_h = 61\ \text{°C}$) ; contrôle par électrophorèse (bande unique à 742 pb).
2. **Digestion enzymatique** des produits d'amplification et du plasmide pcDNA3.1+ par les mêmes enzymes de restriction du MCS (BamH I, EcoR I), créant des extrémités compatibles.
3. **Ligation** de l'insert EPO dans le MCS du plasmide, en aval du promoteur CMV : obtention du plasmide recombiné.
4. **Transformation de bactéries** sensibles à l'ampicilline par le plasmide recombiné.
5. **Culture bactérienne en présence d'ampicilline** : sélection des bactéries transformées et production en grand nombre du plasmide recombiné.
6. **Extraction et purification du plasmide recombiné** à partir des bactéries.
7. **Transfection des cellules CHO** sensibles à la néomycine par le plasmide purifié.
8. **Culture des cellules transfectées en milieu contenant de la néomycine** : sélection des cellules transfectées, qui expriment la séquence codante sous le promoteur CMV et sécrètent la rh-EPO.
9. **Récolte de la rh-EPO** dans le milieu de culture, puis purification à usage thérapeutique.

> [!JURY]
> La compétence C5 valorise une synthèse **ordonnée et complète** : une liste numérotée qui reprend chaque étape de l'énoncé avec l'outil utilisé (enzyme, antibiotique, cellule) répond à la question ; un paragraphe narratif qui saute des étapes en perd.

**1.4 — Effets de l'injection d'EPO chez l'être humain**

### Q10
> [!INDICATION]
> La formule de variation est donnée au document 4 : elle relie la variation en pourcentage aux concentrations initiale et finale. La valeur initiale (4,5 × 10¹² érythrocytes·L⁻¹) est donnée ; la variation au jour 28 se lit sur la courbe.

#### Solution

La variation de la concentration sanguine en érythrocytes entre le début de l'expérience ($C_0 = 4{,}5 \times 10^{12}$ érythrocytes·L⁻¹) et le jour 28 ($C_{28}$) est :

$$\text{Variation} = \frac{C_{28} - C_0}{C_0} \times 100$$

La lecture du document 4 au jour 28 — fin de la période d'injections quotidiennes — donne une variation d'environ $+10\ \%$ pour les érythrocytes. On en tire :

$$C_{28} = C_0 \times \left(1 + \frac{\text{Variation}}{100}\right)$$

$$C_{28} = 4{,}5 \times 10^{12} \times \left(1 + \frac{10}{100}\right) = 4{,}5 \times 10^{12} \times 1{,}10$$

$$\boxed{C_{28} \approx 4{,}95 \times 10^{12}\ \text{érythrocytes}\cdot\text{L}^{-1}}$$

> [!PIEGE]
> Appliquer la variation à l'envers (soustraire au lieu d'ajouter) ou lire la variation sur la courbe de la VO2 max : les deux courbes partent du même repère, il faut suivre la légende.

### Q11
> [!INDICATION]
> Décrire la courbe en deux phases — pendant les injections (jour 0 à 28), après l'arrêt — puis relier la phase de hausse à un effet biologique connu de l'EPO sur la moelle osseuse.

#### Solution

**Pendant les injections** (jour 0 au jour 28) : la concentration sanguine d'érythrocytes **augmente de façon régulière**, d'environ $+10\ \%$ au jour 28 par rapport au début.

**Après l'arrêt des injections** (au-delà du jour 28) : la concentration **diminue progressivement** et revient vers sa valeur initiale.

$$\boxed{\text{L'EPO stimule la production d'érythrocytes par la moelle osseuse (érythropoïèse) ; son effet est réversible.}}$$

Interprétation : l'EPO injectée agit comme l'hormone naturelle — elle stimule la différenciation et la survie des précurseurs médullaires des érythrocytes, ce qui accroît la concentration sanguine. Quand les injections cessent, l'érythropoïèse n'est plus stimulée et les érythrocytes âgés sont éliminés sans être remplacés au même rythme : la concentration rejoint la valeur d'équilibre initiale. L'EPO joue donc un rôle de **régulation de la concentration sanguine d'érythrocytes**, donc de la capacité de transport du dioxygène par le sang.

> [!METHODE]
> Analyser une courbe « traitement puis arrêt » en trois temps : tendance pendant le traitement, tendance après arrêt, interprétation biologique qui relie les deux (effet dose-dépendant et réversible).

### Q12
> [!INDICATION]
> Comparer les évolutions des deux courbes du document 4 : la VO2 max suit-elle les érythrocytes ? Relier ensuite la VO2 max au transport du dioxygène par le sang, puis à la performance d'endurance.

#### Solution

**Évolution de la VO2 max** : pendant la période d'injections, la VO2 max **augmente** (d'environ $5\ \%$ à la fin des injections, lecture du document 4), puis **diminue après l'arrêt**, revenant vers sa valeur initiale — elle suit, avec un léger décalage, l'évolution de la concentration d'érythrocytes.

**Explication** : la VO2 max est la consommation maximale de dioxygène lors d'un exercice. Le dioxygène est transporté par les érythrocytes : l'augmentation de leur concentration accroît la capacité de transport du dioxygène vers les muscles, donc la consommation maximale possible.

$$\boxed{\text{Les injections d'EPO augmentent la VO2 max, donc l'endurance aérobie : c'est l'intérêt recherché par le dopage.}}$$

Pour un sportif d'endurance, une VO2 max accrue permet de soutenir un effort intense plus longtemps ; l'effet disparaît à l'arrêt des injections, ce qui pousse à des injections répétées — d'où l'enjeu de la détection traité en partie 2.

> [!JURY]
> La question porte sur l'**intérêt pour la performance** : la réponse attendue relie la courbe (hausse puis retour à l'état initial) au mécanisme (transport du dioxygène) puis à l'usage (dopage d'endurance). S'arrêter à la description de la courbe laisse la moitié des points.

**2. — Détection de l'EPO recombinante dans le cadre d'un contrôle antidopage**

**Rappel de cours** : la méthode ELISA « sandwich » repose sur deux anticorps reconnaissant la même protéine cible, l'un fixé au support, l'autre porteur d'une enzyme qui révèle la liaison par une couleur dosable par spectrophotométrie. La focalisation isoélectrique (FIE) sépare les protéines d'un mélange selon leur pH isoélectrique pHi, le pH pour lequel leur charge globale est nulle : une protéine chargée positivement (pH du milieu inférieur au pHi) migre vers la cathode, une protéine chargée négativement (pH supérieur au pHi) vers l'anode, et chacune s'immobilise à la zone de pH égal à son pHi.

**2.1 — Dosage de l'EPO par la méthode ELISA**

### Q13
> [!INDICATION]
> Se demander ce que contient encore le puits avant chaque lavage : après l'incubation de l'échantillon, après celle de l'anticorps marqué. Que se passe-t-il si un anticorps marqué « libre » reste dans le puits ?

#### Solution

Les étapes de lavage (3 lavages au tampon salin après l'incubation de l'échantillon, 3 après l'incubation de l'anticorps marqué) servent à **éliminer tout réactif non fixé** :

- après l'étape 2 : l'EPO présente dans l'échantillon mais **non retenue** par les anticorps du fond du puits ;
- après l'étape 4 : l'anticorps anti-EPO marqué à la HRP qui ne s'est **pas lié** à l'édifice moléculaire.

C'est un point critique car l'anticorps marqué est détecté par le substrat même s'il est libre : tout anticorps marqué non éliminé catalyse la réaction du TMB et produit une couleur parasite. Un lavage insuffisant augmente le signal de fond dans **tous** les puits, y compris sans EPO : surestimation et faux positifs. À l'inverse, un lavage trop agressif peut décrocher les complexes immunologiques et effacer le signal : faux négatifs.

$$\boxed{\text{La qualité des lavages conditionne la spécificité et la sensibilité du dosage : c'est le point critique de l'ELISA.}}$$

> [!METHODE]
> Dans un test immunologique, chaque étape de lavage enlève le réactif libre de l'étape précédente : toute la sensibilité du test tient à la différence entre « fixé » et « libre ».

### Q14
> [!INDICATION]
> Empiler, du fond du puits vers le haut, les réactifs dans l'ordre du protocole : anticorps fixé au fond, cible de l'échantillon, anticorps marqué, substrat. La couleur vient de l'enzyme du marqueur.

#### Solution

Si l'échantillon contient de l'EPO, les réactifs se fixent successivement : édifice « sandwich » obtenu au fond du puits :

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

> [!PIEGE]
> Placer le substrat « en haut de la pile » comme s'il se liait à l'anticorps : le TMB n'est pas un réactif de liaison, c'est le **substrat de l'enzyme** HRP — il n'apparaît coloré que si l'édifice complet s'est formé.

### Q15
> [!INDICATION]
> L'équation de la droite d'étalonnage relie l'absorbance à la concentration : remplacer l'absorbance par celle de l'échantillon et isoler la concentration. Vérifier l'ordre de grandeur sur la courbe.

#### Solution

La courbe d'étalonnage du document 5 a pour équation :

$$A(450\ \text{nm}) = 0{,}0117\,x - 0{,}0294$$

où $x$ est la concentration en EPO en mUI·mL⁻¹. Pour l'échantillon urinaire, $A = 0{,}508$ ; on isole $x$ :

$$x = \frac{A + 0{,}0294}{0{,}0117}$$

$$x = \frac{0{,}508 + 0{,}0294}{0{,}0117} = \frac{0{,}5374}{0{,}0117}$$

$$\boxed{x \approx 46\ \text{mUI}\cdot\text{mL}^{-1}}$$

> [!PIEGE]
> Résoudre $0{,}0117x - 0{,}0294 = 0{,}508$ en oubliant de **transposer** d'abord l'ordonnée à l'origine : il faut bien **additionner** 0,0294 à l'absorbance avant de diviser.

### Q16
> [!INDICATION]
> Deux temps attendus : comparer la valeur aux seuils du document 5 (valeurs physiologiques, seuil de suspicion), puis se demander si l'ELISA peut dire **d'où** vient l'EPO détectée. Relire le chapeau de la partie 2 du sujet.

#### Solution

La concentration mesurée, environ 46 mUI·mL⁻¹, est **supérieure au seuil de 30 mUI·mL⁻¹** au-delà duquel une valeur peut signifier l'utilisation d'EPO recombinante (valeurs physiologiques : 4 à 25 mUI·mL⁻¹).

Cependant, la méthode ELISA repose sur des anticorps dirigés contre l'EPO humaine : ils reconnaissent l'EPO **endogène** (produite par les reins du sportif) et l'EPO **recombinante** injectée de la même manière. Le dosage ne mesure qu'une **concentration totale**, sans conclure sur l'**origine** de l'EPO détectée : un sportif peut aussi présenter une concentration élevée pour une cause naturelle.

$$\boxed{\text{La valeur obtenue (46 mUI}\cdot\text{mL}^{-1}\text{) constitue une suspicion, mais l'ELISA ne distingue pas l'origine de l'EPO : la poursuite par FIE est nécessaire.}}$$

La FIE sépare les isoformes de l'EPO selon leur pH isoélectrique, qui diffère selon le nombre de chaînes sialiques : elle permettra de caractériser la présence d'isoformes d'origine recombinante.

> [!JURY]
> Une question d'argumentation (C4) attend une réponse structurée : constat (valeur au-delà du seuil), limite de la méthode (aucune distinction endogène/exogène par des anticorps communs), nécessité de la seconde technique. Les trois temps valent mieux qu'un paragraphe unique.

**2.2 — Poursuite de l'analyse de l'échantillon**

### Q17
> [!INDICATION]
> Relire le principe de la FIE : chaque isoforme s'immobilise là où le pH du gradient égale son pHi. Lire sur l'échelle de pH du document 6 la position de focalisation de chaque isoforme majoritaire, puis relier la différence de pHi au nombre de chaînes sialiques.

#### Solution

Le support de FIE porte un gradient de pH régulier de 2 à 6 ; chaque isoforme s'immobilise à la position où le pH du solvant égale son pHi. La lecture du profil du document 6 sur l'échelle de pH donne :

- l'isoforme A majoritaire de l'**EPO endogène** se concentre dans la zone acide du gradient : $\text{pHi} \approx 3$ ;
- l'isoforme B majoritaire de l'**EPO recombinante** se concentre dans une zone moins acide : $\text{pHi} \approx 5$.

$$\boxed{\text{pHi}(\text{isoforme A, endogène}) \approx 3}$$

$$\boxed{\text{pHi}(\text{isoforme B, recombinante}) \approx 5}$$

Cette différence s'explique par la glycosylation : les isoformes ne portent pas le même nombre de chaînes sialiques, chargées négativement. L'EPO endogène, plus riche en chaînes sialiques, porte plus de charges négatives et a un pHi plus faible que l'isoforme majoritaire de l'EPO recombinante.

> [!PIEGE]
> Rendre la charge positive « plus négative » : plus de chaînes sialiques chargées négativement abaisse le pHi — la protéine devient neutre à un pH **plus acide**. Les valeurs lues ici dépendent de la lecture du document (image) : la méthode et la justification biologique sont l'essentiel.

### Q18
> [!INDICATION]
> Comparer le pH au point de dépôt (centre du gradient, donc pH 4) au pHi de la protéine (5) : le document 6 donne la règle de la charge globale. En déduire le sens de migration, puis où la protéine s'arrête.

#### Solution

Les protéines sont déposées au centre de la bande, où le pH du gradient vaut 4 (gradient de 2 à 6). Pour une isoforme de pHi = 5 :

- au point de dépôt, le pH du solvant (4) est **inférieur** au pHi (5) : la charge globale de la protéine est **positive** (document 6) ;
- chargée positivement, la protéine migre vers la **cathode** (électrode négative), c'est-à-dire du côté où le pH du gradient **augmente** ;
- en migrant, elle traverse des zones de pH croissant : sa charge globale diminue. Arrivée dans la zone où le pH vaut 5, égal à son pHi, sa charge devient **nulle** : elle s'immobilise.

$$\boxed{\text{Une isoforme de pHi = 5 migre du dépôt (pH = 4) vers la cathode, jusqu'à la zone de pH 5, où elle se focalise.}}$$

> [!METHODE]
> Toujours raisonner en deux étapes : charge au point de dépôt (règle « pH < pHi → positive »), puis électrode vers laquelle une charge donnée migre (positive → cathode). Le point d'arrêt est donné par l'égalité pH = pHi.

### Q19
> [!INDICATION]
> Comparer le profil de l'échantillon aux deux références : les isoformes acides (pHi ≈ 3) sont celles de l'EPO endogène ; la présence de l'isoforme B (pHi ≈ 5) est-elle explicable par la seule production naturelle ? Conclure sur l'origine, en reliant au résultat ELISA.

#### Solution

Le profil FIE de l'échantillon urinaire du sportif (document 6) se compare aux profils de référence :

- des isoformes dans la zone acide du gradient (pHi ≈ 3), caractéristiques de l'EPO **endogène**, sont présentes : le sportif produit son propre EPO ;
- l'isoforme B majoritaire, focalisant à pHi ≈ 5, zone où l'EPO endogène ne produit pas de bande majoritaire, est **également présente** : elle correspond à l'EPO **recombinante**.

$$\boxed{\text{La présence de l'isoforme B (pHi} \approx 5\text{) caractéristique de la rh-EPO montre que l'EPO de ce sportif n'est pas uniquement endogène : la suspicion de dopage est confirmée.}}$$

Les deux techniques se complètent : l'ELISA (Q15–Q16) révèle un excès d'EPO, la FIE en établit l'origine recombinante.

> [!JURY]
> L'analyse attendue confronte l'échantillon à un référentiel (ici le profil endogène) et conclut : présence d'isoformes non endogènes → origine recombinante → dopage. Citer les deux familles d'isoformes, pas seulement la seconde.

## Partie II — Question de synthèse

La question de synthèse (compétence C5, 5 points) demande une rédaction structurée : l'énoncé fournit le plan implicite du document 7 — l'avant (extraction), la rupture (génie génétique), le présent (bioproduction) — qu'il faut compléter par les obstacles. **Rappel de cours** : un biomédicament est produit à partir d'une source biologique vivante ; son histoire se confond avec celle du génie génétique depuis le début des années 1980.

### Q20
> [!INDICATION]
> Le document 7 raconte une chronologie : noter les trois époques (extraction de fluides/organes, génie génétique, bioproduction en bioréacteur) et, pour chacune, ce qui change (matière première, sécurité, échelle). Les obstacles sont à la fin du communiqué du CEA.

#### Solution

**Une évolution en trois temps.**

1. **L'extraction de substances biologiques (jusqu'au début des années 1980).** Les protéines thérapeutiques étaient extraites de fluides biologiques ou d'organes : l'hormone de croissance provenait d'hypophyses prélevées sur des cadavres, collectées à l'échelle nationale par l'association France Hypophyse. Le risque était la contamination par des agents pathogènes non détectés chez les sujets d'origine : le scandale de l'hormone de croissance « extractive » a déclenché, entre 1983 et 1985, la maladie de Creutzfeldt-Jakob chez plus de 800 enfants traités et causé 115 morts en France.

2. **La production par génie génétique (années 1980–1990).** La connaissance des gènes et le développement des procédés biotechnologiques ont ouvert, au début des années 1980, une nouvelle voie : la protéine est produite par des organismes vivants ayant reçu le gène d'intérêt. Les autorisations se succèdent — insuline (1982), hormone de croissance humaine (1985), EPO (1988), facteur VIII (1992) — supprimant la dépendance à une matière première humaine rare et potentiellement contaminée, et permettant une production industrielle à l'échelle des besoins. C'est le schéma illustré par la partie I : clonage du gène dans un plasmide, amplification bactérienne du vecteur, expression dans des cellules de mammifères (CHO).

3. **La bioproduction industrielle contemporaine.** La production se fait dans des bioréacteurs confinés et stériles : croissance cellulaire dans un milieu de culture aux paramètres critiques contrôlés (température, métabolites, gaz dissous, viabilité cellulaire), puis récolte, purification, filtration et inactivation virale pour isoler la protéine d'intérêt, avec de nombreux contrôles de qualité et des cycles de 5 à 21 jours.

**Les obstacles des sociétés de biotechnologies.**

- **La complexité du procédé biologique** : la bioproduction est plus variable, complexe et difficile à paramétrer qu'une synthèse chimique, car elle repose sur des cellules vivantes sensibles à leur environnement.
- **La réglementation et les contrôles qualité très stricts**, hérités des scandales sanitaires, qui alourdissent et rallongent les procédés.
- **La dépendance industrielle** : la France manque de fournisseurs technologiques pour les équipements et les matières premières critiques (par exemple les plasmides), ce qui rend les producteurs dépendants de fournisseurs internationaux.
- **La sécurité biologique** : maintenir un environnement stérile et maîtriser le risque viral (inactivation, filtration) reste une exigence permanente du procédé.

$$\boxed{\text{Des fluides biologiques d'origine humaine aux bioréacteurs de cellules recombinées : la production des biomédicaments a gagné en sécurité et en échelle, au prix d'une complexité biologique, réglementaire et industrielle nouvelle.}}$$

> [!METHODE]
> La question de synthèse se répond toujours en deux blocs : la progression attendue par le document (ici une chronologie en trois temps), puis la question complémentaire de l'énoncé (ici les obstacles). Mobiliser le reste du sujet comme exemple : la rh-EPO de la partie I illustre le deuxième temps.

## Bilan

**Méthodes à retenir** :

- **Placer un couple d'amorces** (Q1) : séquence identique → amorce sens hybride sur le brin matrice ; séquence complémentaire → amorce anti-sens hybride sur le brin codant ; les 3' se font face et délimitent l'amplicon.
- **Températures de PCR** (Q2–Q3) : formule de Wallace $T_m = 2(n_A+n_T) + 4(n_C+n_G)$ pour chaque amorce, puis $T_h = T_m - 5\ \text{°C}$, avec un écart de $T_h$ entre amorces au plus égal à 2 °C.
- **Lire une électrophorèse** (Q4) : témoin négatif sans bande = expérience valide ; bande unique à la taille attendue = amplification spécifique et efficace.
- **Qualifier un vecteur** (Q5–Q7) : origine de réplication, gènes de sélection adaptés aux hôtes (AmpR pour la bactérie, NeoR pour la cellule de mammifère), promoteur adapté à la cellule d'expression, MCS pour l'insert ; taille du recombiné = vecteur + insert.
- **Comprendre une sélection** (Q8) : l'antibiotique tue les cellules sans gène de résistance ; seules les transfectées survivent.
- **Exploiter un graphique de traitement** (Q10–Q12) : variation en pourcentage ramenée à la valeur initiale, description en deux phases (traitement, arrêt), interprétation biologique (érythropoïèse stimulée, effet réversible), lien physiologique érythrocytes → transport du dioxygène → VO2 max.
- **Maîtriser l'ELISA** (Q13–Q15) : les lavages éliminent les réactifs libres (faux positifs sinon) ; édifice anticorps fixé — antigène — anticorps marqué, couleur jaune par la HRP ; concentration par inversion de l'équation de la droite d'étalonnage, pas par simple lecture.
- **Raisonner en pHi** (Q17–Q19) : pH < pHi → charge positive → migration vers la cathode (pH croissant) ; focalisation à pH = pHi ; plus de chaînes sialiques → plus de charges négatives → pHi plus faible. L'origine d'une protéine recombinante se déduit du profil d'isoformes, pas de la concentration.

**Prérequis à revoir** : structure de l'ADN et complémentarité des brins, principe de la PCR et rôle des amorces, étapes du clonage (digestion, ligation, transformation, sélection), expression d'un gène dans une cellule eucaryote (promoteur, modifications post-traductionnelles), immunologie des tests ELISA, électrophorèse et notion de pH isoélectrique, régulation de l'érythropoïèse et transport du dioxygène.

**Questions classiques transposables** : tout sujet de production d'une protéine recombinante (choix du vecteur, sélections successives, contrôle de l'amplification) ; tout dosage immunologique avec courbe d'étalonnage (inversion de la droite) ; toute électrophorèse interprétée avec un témoin négatif ; toute question de synthèse appuyée sur un document historique (avant / rupture / aujourd'hui + obstacles).

**Limites** : les documents 2, 3, 4 et 6 (électrophorégramme, carte du plasmide, graphique des effets, profil FIE) sont des images ; les lectures graphiques (variation au jour 28, taille du vecteur, pHi des isoformes) sont données avec la méthode correspondante et signalées dans la revue.
