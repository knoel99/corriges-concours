# Bac technologique STL — Biochimie, biologie et biotechnologies — Polynésie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0ad780b5c51415c6bba32f3d7b8b3b18b1142997#diff-2f9d6abb7e35214b858920871a28a262ed92e6fdaf42447db8c385a2f7fd5f31) |

## Présentation du sujet

Épreuve de spécialité « Biochimie, biologie et biotechnologies » du baccalauréat technologique STL, session 2025 (durée 3 h, calculatrice autorisée, 20 questions, compétences C1 à C6). Le sujet, « L'EPO : entre indications médicales et dérives sportives », suit une protéine de référence des biomédicaments, l'érythropoïétine, du banc de PCR à la controverse du dopage.

**Découpage et notions mobilisées** :

- **Partie I — Questionnement scientifique et technologique (Q1–Q19, 2 h 30 indicatives)**, en quatre blocs pour la production (1.1 amplification PCR et calculs de températures ; 1.2 clonage dans le pcDNA3.1+ ; 1.3 production par cellules CHO et sélection ; 1.4 effets physiologiques des injections), puis deux blocs pour la détection (2.1 dosage ELISA et exploitation d'une courbe d'étalonnage ; 2.2 focalisation isoélectrique et notion de pH isoélectrique) ;
- **Partie II — Question de synthèse (Q20, 30 min)** : évolution des modes de production des biomédicaments depuis le scandale de l'hormone de croissance extractive jusqu'à la bioproduction en bioréacteur, et obstacles rencontrés.

**Difficulté et gestion du temps** : 3 h pour 20 questions, avec deux grands calculs (Q2, Q15) et deux calculs courts (Q7, Q10) qui rapportent des points rapides. Les questions d'analyse (Q4, Q11–Q13, Q19) exigent de citer le document **et** de conclure : ne pas se contenter de décrire la courbe. La Q20 mobilise, comme la Q9, la compétence C5 (5 points au total). Préparer au brouillon un plan qui distingue les évolutions et les obstacles. **Questions abordables à ne pas manquer** : Q1–Q3 (démarche guidée par les formules), Q5 (lecture de la légende du document 3), Q7–Q8, Q10, Q13–Q15, Q18 (raisonnement déductif à partir du document 6).

## Partie I — Questionnement scientifique et technologique

Cette partie suit le fil de la production d'un biomédicament : amplification du gène, clonage, expression dans des cellules de mammifères, effets de la protéine, puis détection du détournement sportif. **Rappels de cours** : la PCR amplifie une séquence d'ADN à l'aide d'un couple d'amorces complémentaires des deux brins, orientés tête-bêche (leurs 3' pointent l'un vers l'autre) ; la température d'hybridation se règle quelques degrés sous la plus basse température de fusion du couple. Dans le cas de la rh-EPO, le plasmide sert au clonage chez la bactérie et à l'expression du gène dans des cellules de mammifères. Les modifications de l'EPO après sa synthèse créent des isoformes de charges différentes, séparables par électrophorèse.

**1. — Production d'EPO recombinante et utilisation thérapeutique**

**1.1 — Amplification de la séquence codante de l'EPO humaine**

### Q1
> [!INDICATION]
> Chercher où s'hybride chaque amorce : une amorce ne se fixe que sur un segment **complémentaire** d'un des deux brins. Comparer la séquence de l'amorce sens aux premiers nucléotides du brin codant.

> [!INDICATION]
> Repérer le sens de lecture de chaque brin. Comment placer une amorce pour qu'elle soit antiparallèle au brin auquel elle s'hybride ?

#### Solution

L'amorce sens (5'-ATGGGGGTGCGCGTCCCAC-3') est **identique aux 19 premiers nucléotides du brin codant** (document 1). Elle se fixe donc sur le **brin complémentaire** (brin matrice), en face de ces 19 nucléotides, à l'**extrémité 5' de la séquence codante**.

L'amorce anti-sens (5'-CCACCGCCATCCGCCCGC-3') est **complémentaire d'un segment du brin codant** situé au voisinage de l'**extrémité 3'** du fragment à amplifier : elle s'hybride donc sur le **brin codant**.

Les deux amorces sont orientées **tête-bêche** et leurs extrémités 3' pointent **l'une vers l'autre**, vers l'intérieur de la séquence à amplifier — l'ADN polymérase n'allongeant une amorce qu'à partir de son 3'.

Schéma simplifié (positions et orientations) :

```text
Brin codant          5' ───────────────────────────── 3'
Amorce anti-sens                            3' ←───── 5'

Amorce sens          5' ─────→ 3'
Brin complémentaire  3' ───────────────────────────── 5'
```

Les extrémités **5'** des amorces marquent les limites du fragment amplifié de 742 paires de bases, amorces comprises.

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

La valeur est cohérente avec la donnée du sujet : $T_m(\text{amorce anti-sens}) = 66\ \text{°C}$. Les compositions diffèrent pourtant, avec 5 bases A ou T et 14 bases C ou G pour l'amorce sens, contre 3 et 15 pour l'amorce anti-sens.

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
> Quel résultat attend-on dans le témoin sans ADN du puits 2 ? Comparer ensuite la position des bandes du puits 3 au marqueur de taille du puits 1.

#### Solution

Le **puits 2**, témoin négatif sans ADN, ne présente aucune bande. On ne détecte donc pas de contamination par de l'ADN amplifiable. Le contrôle est valide.

Dans le **puits 3** (produits d'amplification), on observe une seule bande nette, légèrement en dessous du repère de 750 pb du puits 1 (document 2). Sa position est compatible avec les 742 pb attendues.

**L'amplification est efficace et paraît spécifique à la résolution du gel.** La taille seule ne permet pas d'identifier la séquence avec certitude.

> [!METHODE]
> Distinguer ce que montre le marqueur de taille de ce que vérifie le témoin négatif, puis conclure sur l'efficacité de l'amplification.

**1.2 — Clonage des produits d'amplification contenant la séquence codante de l'EPO**

### Q5
> [!INDICATION]
> Relier chaque élément de la légende du document 3 à une étape du clonage décrite dans l'énoncé : réplication, sélection bactérienne, sélection des cellules transfectées, expression, insertion de l'ADN.

#### Solution

Trois caractéristiques du plasmide pcDNA3.1+ (document 3) facilitent le clonage dans les bactéries.

1. **Le site multi-clonage (MCS)** contient plusieurs sites de restriction, dont BamH I et EcoR I : il permet d'insérer la séquence codante de l'EPO préalablement digérée par les mêmes enzymes, avec des extrémités compatibles.
2. **Le gène de résistance AmpR** permet de sélectionner sur milieu à l'ampicilline les seules bactéries transformées par le plasmide (étape de production du plasmide recombiné).
3. **L'origine de réplication pUC ori** permet au plasmide de se répliquer dans la bactérie.

Pour l'étape suivante, **NeoR** sert à la sélection des cellules CHO transfectées et le **promoteur CMV** permet une forte expression du gène situé en aval dans ces cellules.

> [!METHODE]
> Devant « identifier les caractéristiques d'un bon vecteur », penser la liste-cadre : origine de réplication (réplication dans l'hôte), gène(s) de sélection (résistances adaptées aux hôtes successifs), promoteur adapté à la cellule d'expression, site de clonage multiple pour l'insertion.

### Q6
> [!INDICATION]
> Reprendre la disposition des éléments sur la carte du document 3. Quelle région du plasmide a changé lors du clonage ?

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

Le plasmide est circulaire et son ADN est bicaténaire. L'insert EPO (742 pb) est dans le MCS, **en aval du promoteur CMV**, ce qui permet son expression dans les cellules CHO. AmpR sert à la sélection bactérienne, NeoR à celle des cellules transfectées. pUC ori assure la réplication chez la bactérie.

> [!PIEGE]
> Le MCS doit rester repérable sur la carte après insertion. Vérifier en particulier sa position par rapport au promoteur CMV.

### Q7
> [!INDICATION]
> La taille du pcDNA3.1+ se lit sur la carte du document 3, celle de l'insert est donnée au document 2. Exprimer les deux longueurs dans la même unité.

#### Solution

La longueur des fragments retirés lors de la digestion n'est pas précisée. En la négligeant, on obtient l'estimation suivante.

$$\text{taille} \approx \text{taille du pcDNA3.1+} + \text{taille de l'insert}$$

La carte du document 3 indique un vecteur d'environ 5 400 pb (5,4 kb). Avec un insert de 742 pb :

$$\text{taille} \approx 5\,400 + 742 = 6\,142\ \text{pb}$$

$$\boxed{\text{taille du plasmide recombiné} \approx 6{,}1\ \text{kpb} \approx 6\,100\ \text{paires de bases}}$$

> [!PIEGE]
> Le fragment de 742 pb ne se compte qu'une fois. La somme donne une valeur approchée, car une partie du MCS peut avoir été retirée.

**1.3 — Production de l'EPO par des cultures de cellules de mammifères**

### Q8
> [!INDICATION]
> Relier trois informations : les cellules CHO sont sensibles à la néomycine, le milieu contient de la néomycine, le plasmide porte un gène NeoR. Qu'arrive-t-il à une cellule sans plasmide ?

#### Solution

Les cellules CHO utilisées sont **sensibles à la néomycine** : une cellule non transfectée, dépourvue du gène de résistance NeoR, meurt en présence de l'antibiotique. Les cellules transfectées qui expriment le gène NeoR du plasmide résistent à cet antibiotique.

**La néomycine sélectionne les cellules CHO qui expriment NeoR.**

Cette sélection enrichit la culture en cellules porteuses du plasmide. La résistance à elle seule ne prouve ni l'intégration du plasmide dans le génome ni la production effective de rh-EPO.

> [!METHODE]
> Chaque gène de résistance d'un vecteur sert une sélection à une étape précise : ici AmpR pour la bactérie (ampicilline), NeoR pour la cellule de mammifère (néomycine). Savoir l'associer à l'hôte et à l'étape.

### Q9
> [!INDICATION]
> Suivre le plan des sections 1.1 à 1.3. Pour chaque étape, déterminer ce qui est obtenu et à quoi cela sert dans l'étape suivante.

#### Solution

Récapitulation chronologique de la production de la rh-EPO :

1. **Amplification de la séquence codante de l'EPO par PCR** avec le couple d'amorces sens/anti-sens ($T_h = 61\ \text{°C}$) ; contrôle par électrophorèse (bande compatible avec les 742 pb attendues).
2. **Choix du plasmide pcDNA3.1+** (Q5) et **digestion enzymatique** du plasmide et des produits d'amplification par les mêmes enzymes de restriction du MCS.
3. **Ligation** de l'insert EPO dans le MCS du plasmide, en aval du promoteur CMV : obtention du plasmide recombiné.
4. **Transformation de bactéries** sensibles à l'ampicilline par le plasmide recombiné.
5. **Culture bactérienne en présence d'ampicilline** : sélection des bactéries transformées et production en grand nombre du plasmide recombiné.
6. **Extraction et purification du plasmide recombiné** à partir des bactéries.
7. **Transfection des cellules CHO** sensibles à la néomycine par le plasmide purifié.
8. **Culture des cellules CHO en présence de néomycine** pour sélectionner les cellules résistantes. Les cellules qui expriment le gène de l'EPO sécrètent la rh-EPO.
9. **Récolte de la rh-EPO** dans le milieu de culture, puis purification à usage thérapeutique.

> [!METHODE]
> Dans la synthèse, distinguer ce que produisent les bactéries de ce que produisent les cellules CHO.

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

**Pendant les injections**, la concentration sanguine d'érythrocytes augmente rapidement jusqu'à environ $+8\ \%$ à J15, puis plus lentement jusqu'à $+10\ \%$ à J28 (document 4).

**Après l'arrêt des injections**, la concentration diminue progressivement. À J50, elle reste supérieure de $6\ \%$ à sa valeur initiale.

**Ces observations indiquent que l'EPO stimule la production d'érythrocytes par la moelle osseuse (érythropoïèse).**

Interprétation : l'EPO injectée agit comme l'hormone naturelle — elle stimule la différenciation et la survie des précurseurs médullaires des érythrocytes, ce qui accroît la concentration sanguine. Après l'arrêt des injections, cette stimulation supplémentaire s'atténue. L'EPO joue donc un rôle de **régulation de la concentration sanguine d'érythrocytes**, donc de la capacité de transport du dioxygène par le sang.

> [!METHODE]
> Comparer les valeurs à la fin du traitement et à la fin du suivi à la valeur initiale. Une diminution de l'écart ne suffit pas à établir un retour complet à la valeur initiale.

### Q12
> [!INDICATION]
> Comparer les évolutions des deux courbes du document 4 : la VO2 max suit-elle les érythrocytes ? Relier ensuite la VO2 max au transport du dioxygène par le sang, puis à la performance d'endurance.

#### Solution

Sur la courbe à cercles blancs du document 4, la VO2 max augmente de $5\ \%$ entre J0 et J28. Elle **continue d'augmenter après l'arrêt des injections**, jusqu'à un maximum observé de $+7{,}5\ \%$ à J42. Elle diminue ensuite, mais reste à environ $+5{,}5\ \%$ à J50. Son maximum est donc décalé par rapport à celui des érythrocytes, atteint à J28.

**Explication** : la VO2 max est la consommation maximale de dioxygène lors d'un exercice. Le dioxygène est transporté par les érythrocytes : l'augmentation de leur concentration accroît la capacité de transport du dioxygène vers les muscles, donc la consommation maximale possible.

**Une VO2 max plus élevée peut permettre de soutenir un effort intense plus longtemps.** C'est l'avantage recherché dans les sports d'endurance. Le document 4 mesure la VO2 max et ne donne pas de résultat d'épreuve sportive.

> [!METHODE]
> Repérer séparément le jour d'arrêt des injections et le maximum de chaque courbe. Relier ensuite la consommation de dioxygène à son transport par le sang et à l'endurance.

**2. — Détection de l'EPO recombinante dans le cadre d'un contrôle antidopage**

**Rappel de cours** : la méthode ELISA « sandwich » repose sur deux anticorps reconnaissant la même protéine cible, l'un fixé au support, l'autre porteur d'une enzyme qui révèle la liaison par une couleur dosable par spectrophotométrie. La focalisation isoélectrique (FIE) sépare les protéines d'un mélange selon leur pH isoélectrique pHi, le pH pour lequel leur charge globale est nulle : une protéine chargée positivement (pH du milieu inférieur au pHi) migre vers la cathode, une protéine chargée négativement (pH supérieur au pHi) vers l'anode, et chacune s'immobilise à la zone de pH égal à son pHi.

**2.1 — Dosage de l'EPO par la méthode ELISA**

### Q13
> [!INDICATION]
> Se demander ce que contient encore le puits avant chaque lavage : après l'incubation de l'échantillon, après celle de l'anticorps marqué. Que se passe-t-il si un anticorps marqué « libre » reste dans le puits ?

#### Solution

Les étapes de lavage (3 lavages au tampon salin après l'incubation de l'échantillon, 3 après l'incubation de l'anticorps marqué) servent à **éliminer tout réactif non fixé** :

- à l'étape 2, les lavages éliminent notamment l'EPO **non retenue** par les anticorps du fond du puits ;
- à l'étape 4, ils éliminent l'anticorps anti-EPO marqué à la HRP qui ne s'est **pas lié** à l'édifice moléculaire.

La HRP transforme le TMB même si l'anticorps qui la porte est resté libre dans le puits. Si le lavage est insuffisant, la HRP portée par les anticorps non fixés produit une couleur parasite. Le signal de fond peut alors entraîner une surestimation de la concentration, voire un faux positif dans un puits sans EPO. À l'inverse, un lavage trop agressif peut décrocher les complexes immunologiques et effacer le signal, d'où un risque de faux négatif.

**La qualité des lavages conditionne la spécificité et la sensibilité du dosage ELISA.**

> [!METHODE]
> Pour chaque lavage, identifier ce qui doit rester fixé au fond du puits et ce qui doit être éliminé. Relier ensuite la quantité d'enzyme restante à la coloration.

### Q14
> [!INDICATION]
> Distinguer les molécules qui restent fixées au fond du puits après les lavages de celles qui interviennent dans la révélation de la couleur.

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

> [!PIEGE]
> Le TMB est le **substrat de l'enzyme** HRP. Ni le TMB ni le produit coloré en solution ne font partie du « sandwich » fixé au fond du puits.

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

**La valeur obtenue (46 mUI·mL⁻¹) justifie une suspicion. La FIE est nécessaire pour rechercher l'origine de l'EPO.**

La FIE sépare les isoformes de l'EPO selon leur pH isoélectrique, qui diffère selon le nombre de chaînes sialiques : elle permettra de caractériser la présence d'isoformes d'origine recombinante.

> [!METHODE]
> Pour argumenter le choix d'une seconde technique, partir du résultat obtenu, préciser la limite de la première méthode et indiquer quelle information manque encore.

**2.2 — Poursuite de l'analyse de l'échantillon**

### Q17
> [!INDICATION]
> Relire le principe de la FIE : chaque isoforme s'immobilise là où le pH du gradient égale son pHi. Lire sur l'échelle de pH du document 6 la position de focalisation de chaque isoforme majoritaire, puis relier la différence de pHi au nombre de chaînes sialiques.

#### Solution

Le support de FIE porte un gradient de pH régulier de 2 à 6 ; chaque isoforme s'immobilise à la position où le pH du solvant égale son pHi. La lecture du profil du document 6 sur l'échelle de pH donne :

- La flèche A (EPO **endogène**) est à mi-chemin entre pH 3 et pH 4.
- La flèche B (EPO **recombinante**) est entre pH 4 et pH 5, aux deux tiers environ de cet intervalle en partant de la ligne de dépôt.

$$\boxed{\text{pHi}(A) \approx 3{,}5}$$

$$\boxed{\text{pHi}(B) \approx 4{,}7}$$

Les chaînes sialiques portent des charges négatives. Le pHi plus faible de l'isoforme A est compatible avec un plus grand nombre de ces chaînes que sur l'isoforme B.

> [!PIEGE]
> Lire le niveau de la pointe de chaque flèche sur l'échelle de pH. Arrondir à l'entier ferait perdre la distinction entre plusieurs bandes voisines.

### Q18
> [!INDICATION]
> Comparer le pH au point de dépôt (centre du gradient, donc pH 4) au pHi de la protéine (5) : le document 6 donne la règle de la charge globale. En déduire le sens de migration, puis où la protéine s'arrête.

#### Solution

Les protéines sont déposées au centre de la bande, où le pH du gradient vaut 4 (gradient de 2 à 6). Pour une isoforme de pHi = 5 :

- au point de dépôt, le pH du solvant (4) est **inférieur** au pHi (5) : la charge globale de la protéine est **positive** (document 6) ;
- chargée positivement, la protéine migre vers la **cathode** (électrode négative), c'est-à-dire du côté où le pH du gradient **augmente** ;
- en migrant, elle traverse des zones de pH croissant : sa charge globale diminue. Arrivée dans la zone où le pH vaut 5, égal à son pHi, sa charge devient **nulle** : elle s'immobilise.

**Une isoforme de pHi = 5 migre du dépôt (pH = 4) vers la cathode, jusqu'à la zone de pH 5, où elle se focalise.**

> [!METHODE]
> Toujours raisonner en deux étapes : charge au point de dépôt (règle « pH < pHi → positive »), puis électrode vers laquelle une charge donnée migre (positive → cathode). Le point d'arrêt est donné par l'égalité pH = pHi.

### Q19
> [!INDICATION]
> Prendre la ligne de dépôt comme repère. De quel côté se trouvent les bandes les plus intenses de chaque piste ? Comparer la répartition de ces bandes dans l'échantillon à celle des deux références.

#### Solution

Le profil FIE de l'échantillon urinaire du sportif (document 6) se compare aux profils de référence :

- Les trois bandes les plus intenses de l'échantillon se situent **au-dessus de la ligne de dépôt** (pH 4), autour de pH 5. L'une est à la hauteur de B (pHi voisin de 4,7). Cette répartition est proche de celle de l'EPO recombinante.
- Sous la ligne de dépôt, on ne retrouve pas les bandes intenses du témoin endogène, en particulier celle de l'isoforme A vers pH 3,5.

**Le profil de l'EPO détectée chez ce sportif indique une origine recombinante.** L'ELISA avait révélé une concentration élevée (Q15–Q16). La comparaison des profils de FIE précise l'origine de l'EPO.

> [!METHODE]
> Comparer les positions et les intensités de plusieurs bandes. Certaines isoformes des deux références se trouvent à des hauteurs voisines, si bien qu'une seule bande ne suffit pas à les distinguer.

## Partie II — Question de synthèse

La question de synthèse mobilise la compétence C5, comme la Q9. Le document 7 suggère un plan chronologique qui va de l'extraction à la bioproduction en passant par le génie génétique. La consigne demande aussi d'exposer les obstacles rencontrés par les entreprises. Un **biomédicament** est produit à partir d'une source biologique vivante.

### Q20
> [!INDICATION]
> Pour chaque mode de production décrit dans le document 7, identifier la source de la protéine et le risque à maîtriser. Repérer aussi les contraintes que rencontrent les entreprises françaises dans le dernier extrait.

#### Solution

**Une évolution en trois temps.**

1. **L'extraction de substances biologiques.** Les protéines thérapeutiques étaient extraites de fluides biologiques ou d'organes : l'hormone de croissance provenait d'hypophyses prélevées sur des cadavres, collectées à l'échelle nationale par l'association France Hypophyse. Des hypophyses contaminées ont transmis, par l'intermédiaire de l'hormone extraite, le prion responsable de la maladie de Creutzfeldt-Jakob. Des enfants traités dans les années 1980 ont développé la maladie plusieurs années plus tard.

2. **La production par génie génétique (années 1980–1990).** La connaissance des gènes et le développement des procédés biotechnologiques ont ouvert, au début des années 1980, une nouvelle voie : la protéine est produite par des organismes vivants ayant reçu le gène d'intérêt. Les autorisations se succèdent — insuline (1982), hormone de croissance humaine (1985), EPO (1988), facteur VIII (1992) — ce qui facilite la production à grande échelle. Pour l'hormone de croissance, cette méthode évite le recours à des hypophyses humaines potentiellement contaminées. La partie I illustre ce procédé pour la rh-EPO avec le clonage du gène dans un plasmide, l'amplification bactérienne du vecteur et l'expression dans des cellules de mammifères (CHO).

3. **La bioproduction industrielle contemporaine.** La production se fait dans des bioréacteurs confinés et stériles : croissance cellulaire dans un milieu de culture aux paramètres critiques contrôlés (température, métabolites, gaz dissous, viabilité cellulaire), puis récolte, purification, filtration et inactivation virale pour isoler la protéine d'intérêt, avec de nombreux contrôles de qualité et des cycles de 5 à 21 jours.

**Les obstacles des sociétés de biotechnologies.**

- **La complexité du procédé biologique** : la bioproduction est plus variable, complexe et difficile à paramétrer qu'une synthèse chimique, car elle repose sur des cellules vivantes sensibles à leur environnement.
- **La réglementation et les contrôles qualité très stricts** imposent de nombreuses vérifications tout au long de la production.
- **La dépendance industrielle** : la France manque de fournisseurs technologiques pour les équipements et les matières premières critiques (par exemple les plasmides), ce qui rend les producteurs dépendants de fournisseurs internationaux.
- **La sécurité biologique** : maintenir un environnement stérile et maîtriser le risque viral (inactivation, filtration) reste une exigence permanente du procédé.

**Le passage de l'extraction à la production en bioréacteur a amélioré la sécurité et permis de produire à plus grande échelle. Il impose de maîtriser la variabilité du vivant et de sécuriser les approvisionnements.**

> [!METHODE]
> Vérifier que le plan répond aux deux demandes de la Q20. Illustrer l'évolution des techniques par un exemple tiré du sujet, comme la rh-EPO étudiée en partie I.

## Bilan

**Méthodes à retenir** :

- **Placer un couple d'amorces** (Q1) : séquence identique → amorce sens hybride sur le brin matrice ; séquence complémentaire → amorce anti-sens hybride sur le brin codant ; les 3' se font face et les 5' délimitent l'amplicon.
- **Températures de PCR** (Q2–Q3) : formule de Wallace $T_m = 2(n_A+n_T) + 4(n_C+n_G)$ pour chaque amorce, puis $T_h = T_m - 5\ \text{°C}$, avec un écart de $T_h$ entre amorces au plus égal à 2 °C.
- **Lire une électrophorèse** (Q4) en vérifiant le témoin négatif et en comparant la position de la bande à celles du marqueur de taille. Distinguer la taille observée de la taille théorique.
- **Qualifier un vecteur** (Q5–Q7) : origine de réplication, gènes de sélection adaptés aux hôtes (AmpR pour la bactérie, NeoR pour la cellule de mammifère), promoteur adapté à la cellule d'expression, MCS pour l'insert ; taille du recombiné ≈ vecteur + insert.
- **Comprendre une sélection** (Q8) : l'antibiotique tue les cellules sans gène de résistance ; les cellules sélectionnées expriment le marqueur de résistance.
- **Exploiter un graphique de traitement** (Q10–Q12) : variation en pourcentage ramenée à la valeur initiale, description en deux phases (traitement, arrêt), interprétation biologique (érythropoïèse stimulée, décalage entre les deux maxima), lien physiologique érythrocytes → transport du dioxygène → VO2 max.
- **Maîtriser l'ELISA** (Q13–Q15) : les lavages éliminent les réactifs libres (risque de faux positifs sinon) ; édifice anticorps fixé — antigène — anticorps marqué, couleur jaune par la HRP ; concentration par inversion de l'équation de la droite d'étalonnage, pas par simple lecture.
- **Raisonner en pHi** (Q17–Q19) : pH < pHi → charge positive → migration vers la cathode (pH croissant) ; focalisation à pH = pHi ; plus de chaînes sialiques → plus de charges négatives → pHi plus faible. Ici, la comparaison des profils d'isoformes renseigne sur l'origine de l'EPO.

**Prérequis à revoir** : structure de l'ADN et complémentarité des brins, principe de la PCR et rôle des amorces, étapes du clonage (digestion, ligation, transformation, sélection), expression d'un gène dans une cellule eucaryote (promoteur, modifications post-traductionnelles), immunologie des tests ELISA, électrophorèse et notion de pH isoélectrique, régulation de l'érythropoïèse et transport du dioxygène.

**Questions classiques transposables** : tout sujet de production d'une protéine recombinante (choix du vecteur, sélections successives, contrôle de l'amplification) ; tout dosage immunologique avec courbe d'étalonnage (inversion de la droite) ; toute électrophorèse interprétée avec un témoin négatif ; toute question de synthèse appuyée sur un document historique (avant / rupture / aujourd'hui + obstacles).
