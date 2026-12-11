# Bac technologique STL — Mathématiques — Métropole — Antilles-Guyane Biotechnologies 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité « Biochimie, Biologie et Biotechnologies » de la filière Sciences et technologies de laboratoire (STL), session 2022 (3 h, calculatrice autorisée). Le sujet, centré sur la **démarche d'identification d'un agent pathogène** responsable d'une méningite, enchaîne trois techniques de laboratoire autour du cas d'un patient : le dosage enzymatique du lactate dans le liquide céphalo-rachidien (LCR) pour distinguer une infection virale d'une infection bactérienne, la PCR du gène de virulence *lfb1* pour identifier le genre bactérien (*Leptospira*), puis le test microscopique d'agglutination (MAT) pour déterminer le sérotype ; une question de synthèse porte sur la politique vaccinale contre la leptospirose.

**Structure particulière** : les seize questions Q1 à Q16 sont réparties sur six compétences. Pour trois d'entre elles, le candidat **choisit trois questions parmi quatre** (Q1*, Q3*, Q8*, Q12* pour C1 ; Q4**, Q11**, Q13**, Q14** pour C3 ; Q2***, Q5***, Q7***, Q9*** pour C4), tandis que les questions Q6 et Q10 (C2), puis Q15 et Q16 (C5), sont **obligatoires**. Le corrigé traite les seize questions, dans la numérotation exacte du sujet, un candidat n'en traitant que treize.

**Limite de la source** : le sujet a été extrait en texte ; les schémas du document 1 (métabolisme énergétique, transcrit dans l'énoncé), du document 3a (principe de la PCR), du document 4b (électrophorégramme à compléter) et du document 5c (champs microscopiques des résultats du MAT) sont des images. Les questions correspondantes (Q8, Q11, Q13, Q14) sont traitées par la méthode et par une description en texte, avec la limite signalée au fil du corrigé.

## Partie I — Questionnement scientifique et technologique

**1. Dosage enzymatique du lactate**

### Q1
#### Solution

Le LCR est un milieu normalement stérile et pauvre en dioxygène. D'après le document 1, les bactéries produisent leur ATP à partir du glucose selon deux voies principales : la **respiration**, qui exige la présence de dioxygène (aérobiose, cycle de Krebs et phosphorylations oxydatives aboutissant à du CO₂ et de l'eau), et la **fermentation**, qui se déroule en anaérobiose et aboutit à deux lactates.

Le manque de dioxygène dans le LCR rend la respiration impossible : des bactéries localisées dans le LCR utilisent donc la voie **de la fermentation** : la glycolyse (glucose → 2 pyruvates, bilan 2 ATP) est suivie de la réduction des 2 pyruvates en 2 lactates, qui régénère le NAD⁺ nécessaire à la poursuite de la glycolyse.

**Les bactéries du LCR réalisent la fermentation lactique.**

### Q2
#### Solution

Le document 1 rappelle que, **contrairement aux virus, les bactéries possèdent une activité métabolique propre** et produisent de l'énergie à partir du glucose. En conditions anaérobies comme dans le LCR (Q1), une bactérie en fermentation libère du **lactate**, qui est donc un métabolite bactérien ; un virus, dépourvu de métabolisme, n'en produit pas.

La concentration en lactate du LCR reflète ainsi la présence de bactéries : une concentration supérieure à 3,20 mmol·L⁻¹ signe une infection bactérienne, une concentration inférieure oriente vers une infection virale. Le dosage du lactate est un **test rapide** qui permet de trancher entre les deux origines et donc d'orienter immédiatement le traitement — antibiothérapie en cas d'origine bactérienne, antiviraux sinon — sans attendre les résultats d'une culture, plus longue, alors que la méningite exige un traitement urgent.

### Q3
#### Solution

D'après le document 2, la réaction principale, catalysée par la lactate déshydrogénase (LDH), est l'**oxydation du lactate en pyruvate** par le coenzyme NAD⁺ :

$$\text{lactate} + \text{NAD}^{+} \xrightarrow{\text{LDH}} \text{pyruvate} + \text{NADH} + \text{H}^{+}$$

La réaction auxiliaire catalysée par la GPT (pyruvate + glutamate → alanine + 2-oxoglutarate) consomme le pyruvate au fur et à mesure de sa formation et rend ainsi la réaction principale totale.

C'est la **formation de NADH** qui fait évoluer l'absorbance : à 340 nm, le NADH absorbe la lumière alors que le NAD⁺ n'absorbe pas. Au cours du dosage, le lactate de l'échantillon est oxydé et le NADH s'accumule ; l'absorbance mesurée à 340 nm **augmente** donc de la lecture A₁ à la lecture A₂.

**L'absorbance à 340 nm augmente avec la quantité de lactate.**

### Q4
#### Solution

La solution de contrôle contient du lactate à 1,2 mmol·L⁻¹ ; le dosage effectué sur cet étalon donne une concentration mesurée de 0,92 mmol·L⁻¹. Le document 2 fixe les limites d'acceptabilité du contrôle à (0,86 – 1,47) mmol·L⁻¹.

Or :

$$0{,}86 \le 0{,}92 \le 1{,}47$$

La valeur mesurée appartient à l'intervalle d'acceptabilité : les résultats obtenus pour la solution de contrôle sont donc **acceptables**. Les réactifs du coffret sont **validés** et les mesures de l'essai peuvent être exploitées.

### Q5
#### Solution

Le document 2 fixe les limites de validité du dosage à (0,30 – 2,22) mmol·L⁻¹ : une mesure n'est exploitable que dans cette gamme. Or une méningite bactérienne correspond à une concentration en lactate dans le LCR supérieure à 3,20 mmol·L⁻¹, valeur **hors de la gamme de validité** : doser l'échantillon tel quel donnerait un résultat invalide.

En réalisant une dilution au 1/10ᵉ, la concentration mesurée est divisée par 10 : une concentration suspectée de quelques mmol·L⁻¹ (par exemple 3,2 à 4 mmol·L⁻¹) donne une mesure dans la gamme (0,32 à 0,4 mmol·L⁻¹). La formule de calcul intègre ce facteur de dilution, $F_d = 10$, qui restitue la concentration de l'échantillon d'origine.

**La dilution au 1/10ᵉ ramène la concentration attendue, supérieure à 3,20 mmol·L⁻¹, dans la gamme de validité (0,30 – 2,22) mmol·L⁻¹ du dosage.**

### Q6
#### Solution

D'après le document 2, on calcule d'abord les écarts d'absorbance du blanc et de l'essai : $\Delta A_{\text{essai}} = 0{,}683 - 0{,}061 = 0{,}622$ et $\Delta A_{\text{blanc}} = 0{,}059 - 0{,}058 = 0{,}001$. D'où :

$$\Delta A = 0{,}622 - 0{,}001 = 0{,}621$$

La formule du fabricant s'écrit $c(\text{Lactate ; échantillon}) = 0{,}645 \times \Delta A \times F_d$, avec $F_d = 10$ (dilution préalable au 1/10ᵉ) :

$$c(\text{Lactate ; LCR}) = 0{,}645 \times 0{,}621 \times 10 \approx 4{,}0\ \text{mmol}\cdot\text{L}^{-1}$$

**La concentration en lactate du LCR du patient est d'environ 4,0 mmol·L⁻¹.**

### Q7
#### Solution

La concentration mesurée, environ 4,0 mmol·L⁻¹, est supérieure au seuil de 3,20 mmol·L⁻¹ caractérisant une méningite bactérienne : l'agent pathogène est une **bactérie**, l'infection n'est pas virale.

Le médecin administrera donc une **antibiothérapie** (antibiotiques), et non des antiviraux. Ce résultat est cohérent avec la suite du sujet : le patient, ne répondant pas au traitement de première intention, sera traité à l'amoxicilline contre une leptospirose.

**Traitement adapté : une antibiothérapie.**

**2. Identification par PCR du genre bactérien responsable de l'infection**

### Q8
#### Solution

*(Limite signalée : le schéma du document 3a est une image non exploitable en texte ; l'analyse ci-dessous suit le principe standard de la PCR que ce schéma illustre, avec le rôle de la température à chaque étape.)*

Les trois étapes A, B et C d'un cycle de PCR, répété de nombreuses fois, sont :

- **A — dénaturation** (environ 90 à 95 °C) : la température élevée rompt les liaisons hydrogène entre les bases appariées ; les deux brins de l'ADN matrice se séparent ;
- **B — hybridation (ou annelage) des amorces** (environ 50 à 65 °C) : la température abaissée permet aux amorces L1 et L2 de s'apparier, par complémentarité des bases, aux séquences qui encadrent le fragment à amplifier ;
- **C — élongation (ou extension)** (environ 70 à 75 °C) : température optimale de l'ADN polymérase (Taq), qui synthétise le brin complémentaire en partant de chaque amorce.

À chaque cycle, la quantité de fragment cible double : la température commande la succession des trois étapes en permettant ou en empêchant les appariements.

### Q9
#### Solution

La séquence du gène *lfb1* est donnée dans le sens 5' vers 3'. L'amorce L1 (5' CTCAGCGGCGAACG 3') se retrouve à l'identique dans cette séquence, en positions 53 à 66 : elle s'hybride donc sur le brin complémentaire de la séquence donnée. La polymérisation part de l'extrémité 3' de chaque amorce : pour amplifier le fragment situé entre les deux amorces, celles-ci doivent s'hybrider sur **deux brins opposés**, leurs extrémités 3' orientées l'une vers l'autre.

**Couple A** : l'amorce L2 (5' CGATGAAGGTCTTCGGA 3') est aussi identique à un segment de la séquence donnée, en positions 367 à 383. Les deux amorces du couple A sont donc de même orientation : elles s'hybrident sur le même brin et leurs extensions partent dans le même sens. **Ce couple ne permet pas d'amplifier le fragment cible.**

**Couple B** : l'amorce L2 (5' TCCGAAGACCTTCATCG 3') est le complémentaire inverse du segment 367–383 de la séquence donnée : elle s'hybride sur la séquence donnée elle-même et son extension progresse vers les positions décroissantes, face à l'extension de L1. Les deux amorces encadrent la séquence à amplifier sur deux brins opposés.

**C'est le couple B qui permet l'amplification du gène de virulence *lfb1*.**

### Q10
#### Solution

L'amorce L1 occupe les positions 53 à 66 de la séquence donnée ; l'amorce L2 du couple B correspond aux positions 367 à 383 (brin opposé). Le fragment amplifié s'étend de la première base de L1 à la dernière base de L2, bornes comprises :

$$L = 383 - 53 + 1 = 331$$

Le fragment d'ADN amplifié mesure bien **331 paires de bases**, ce qu'il fallait montrer.

### Q11
#### Solution

*(Limite signalée : le document 4b est un schéma à compléter sur l'énoncé ; l'électrophorégramme attendu est décrit ci-dessous en texte.)*

Le témoin positif (puits 2) et le LCR du patient (puits 4) contiennent le fragment amplifié de 331 pb : une bande unique apparaît, située entre les marqueurs de 300 et 500 pb. Le témoin négatif (puits 3), réalisé sans ADN matrice, ne produit aucun fragment : aucune bande. Le marqueur (puits 1) montre ses cinq bandes de référence.

```text
              Puits 1    Puits 2    Puits 3    Puits 4
               dépôt      dépôt      dépôt      dépôt
cathode (–)      │          │          │          │
   700 pb      ━━━          │          │          │
   500 pb      ━━━          │          │          │
   331 pb       │          ━━━         │         ━━━
   300 pb      ━━━          │          │          │
   200 pb      ━━━          │          │          │
   100 pb      ━━━          │          │          │
anode (+)       ▼          ▼          ▼          ▼

sens de migration : de la cathode (–), côté dépôts,
vers l'anode (+) ; l'ADN, chargé négativement,
migre vers l'électrode positive.
```

La bande à 331 pb dans le puits 4 confirme la présence du gène *lfb1* dans le LCR : **le patient est infecté par une bactérie du genre *Leptospira***, le témoin négatif écartant toute contamination des réactifs.

**3. Identification par test microscopique d'agglutination de la souche bactérienne responsable de l'infection**

### Q12
#### Solution

D'après le document 5, le puits du témoin d'efficacité contient 50 µL d'**anticorps anti-*Leptospira* reconnaissant tous les sérotypes** et 50 µL de suspension bactérienne. Ces anticorps, dirigés contre des antigènes communs au genre, doivent se fixer à la surface des leptospires quelle que soit la souche et former un grand agglutinat : un résultat **positif est attendu**.

Son rôle est de **valider la technique et les réactifs** : si l'agglutination apparaît, les suspensions bactériennes sont viables et agglutinables et l'observation au microscope à fond noir fonctionne. Sans cette garantie, un résultat négatif de l'échantillon ne serait pas interprétable (s'agirait-il de l'absence d'anticorps du patient ou d'une défaillance du test ?).

### Q13
#### Solution

Dans le puits du témoin d'efficacité, les anticorps anti-*Leptospira* relient les bactéries entre elles : chaque immunoglobuline, en forme de Y, fixe par ses deux branches les antigènes de surface de deux bactéries différentes et forme un **pont moléculaire**. L'ensemble forme un réseau de cellules bactériennes reliées par de nombreux anticorps, visible comme un grand agglutinat blanc au microscope à fond noir.

```text
   bactérie ~~~~~        bactérie ~~~~~
   antigènes ══╤══       antigènes ══╤══
               │  anticorps (Y)      │
   bactérie ~~~╪~~~       bactérie ~~~╪~~~
               │                    │
   L'anticorps fait pont entre les antigènes de
   surface de deux bactéries ; la répétition de ces
   ponts forme le réseau de l'agglutinat.
```

Schéma à reproduire sur l'énoncé : deux à trois corps bactériens allongés (les leptospires sont des bactéries hélicoïdes), dont les antigènes de surface sont reliés par des anticorps en Y dessinés en pont, avec légendes « antigène de surface », « anticorps anti-*Leptospira* (site de liaison) » et « bactérie *Leptospira* ».

### Q14
#### Solution

**Analyse des témoins.** Le témoin de spécificité contient un sérum sans anticorps anti-*Leptospira* : aucune agglutination n'y apparaît, ce qui confirme que les bactéries ne s'agrègent pas spontanément et que le résultat du test traduit bien une réaction anticorps–antigène. Le témoin d'efficacité agglutine (Q12) : la technique fonctionne. Les deux témoins étant conformes, les résultats de l'échantillon sont exploitables.

**Analyse de l'échantillon.** Les anticorps du patient ne reconnaissent que les antigènes du sérotype qui a provoqué l'infection : seule la suspension bactérienne de ce sérotype forme un grand agglutinat blanc ; les trois autres souches restent dispersées.

*(Limite signalée : le document 5c présente les champs observés sous forme d'images, non exploitables en texte ; le sérotype ne peut donc pas être lu ici sans inventer.)*

**Conclusion, sous forme attendue** : le sérotype de la souche incriminée est celui dont le puits de la rangée « échantillon » présente le grand agglutinat blanc ; les autres puits de la rangée restent négatifs, conformément aux témoins.

### Q15
#### Solution

Logigramme de la démarche d'identification :

```text
     Patient admis aux urgences : symptômes de méningite
                            │
   1. Dosage enzymatique du lactate dans le LCR
                            │
     c(Lactate) > 3,20 mmol·L⁻¹ ?
        │ non                   │ oui
  infection virale      infection bactérienne
  → antiviraux                  │
                 2. PCR du gène lfb1 (amorces L1/L2)
                                │
        bande à 331 pb sur le gel d'agarose ?
             │ non              │ oui
       pas de leptospire   bactérie du genre Leptospira
        → reprendre le           │
          diagnostic    3. MAT : sérum du patient ×
                        souches de différents sérotypes
                                │
                  agglutination avec une seule souche
                                │
                      sérotype identifié
                      → traitement adapté et
                        mesures de prévention
```

La démarche progresse par niveaux de précision croissants : nature de l'agent (dosage biochimique), genre bactérien (biologie moléculaire), sérotype (sérologie).

## Partie II — Question de synthèse

### Q16
#### Solution

Rendre un vaccin obligatoire suppose, d'après l'argumentaire de l'HAS présenté dans le document 6, des **considérations impérieuses de santé publique** : une dynamique épidémique défavorable, un risque pour les personnes vulnérables et une insuffisance de la couverture vaccinale des professionnels au contact de ces personnes. Plusieurs arguments expliquent que la leptospirose ne remplisse pas ces conditions en France.

**Pas de transmission inter-humaine.** Le document 6 précise que la leptospirose se contracte par contact d'une muqueuse lésée avec un animal infecté ou une eau contaminée, et qu'il n'y a **pas de transmission inter-humaine**, contrairement aux méningites à méningocoques. Un professionnel vacciné ne protège donc pas de tierces personnes : il n'existe pas de risque de contamination des personnes vulnérables par les professionnels de santé, qui fonde l'obligation vis-à-vis du Sars-CoV-2. Faute de chaîne de transmission humaine, aucune dynamique épidémique ne peut être enrayée par une obligation vaccinale.

**Une incidence faible et des cas sporadiques.** Avec une incidence annuelle de 0,5 à 1 cas pour 100 000 habitants en métropole et des cas majoritairement **sporadiques**, la leptospirose ne constitue pas une menace diffuse à l'ensemble de la population : les personnes exposées sont identifiables (professions au contact d'eaux ou d'animaux, loisirs nautiques), ce qui permet une vaccination **ciblée** sur les professions à risque plutôt qu'une obligation générale.

**Une efficacité vaccinale partielle.** Le vaccin n'est efficace que contre le sérogroupe Icterohemorrhagiae, responsable d'environ **30 %** des cas depuis une dizaine d'années en métropole : il ne protégerait pas des deux tiers restants, ce qui affaiblit le bénéfice attendu d'une mesure obligatoire, critère central de la balance de l'HAS.

**Un schéma vaccinal lourd et des alternatives efficaces.** Le schéma impose trois injections initiales puis des rappels tous les deux ans, contraignant pour une population large. Surtout, un **traitement antibiotique précoce** (amoxicilline, large spectre) est efficace sur tous les sérogroupes et sur les formes graves, et des **mesures de prévention** simples — équipements de protection individuelle pour les professions exposées — diminuent le risque d'exposition. Ces alternatives réduisent l'intérêt d'une obligation.

**En France, la vaccination contre la leptospirose reste donc proposée aux seules professions à risque : l'absence de transmission inter-humaine, la faible incidence, l'efficacité partielle du vaccin et l'existence d'un traitement précoce efficace écartent les considérations impérieuses de santé publique qui justifient une obligation vaccinale.**

## Bilan

- **Dosage enzymatique du lactate (Q1–Q7)** : la fermentation est la voie métabolique des bactéries en anaérobiose ; le lactate, métabolite bactérien, distingue une infection bactérienne (c > 3,20 mmol·L⁻¹) d'une infection virale. La réaction LDH produit du NADH, dont l'absorbance à 340 nm augmente. Contrôle à 0,92 mmol·L⁻¹ dans l'intervalle d'acceptabilité (0,86 – 1,47) : réactifs validés. La dilution au 1/10ᵉ ramène les concentrations attendues dans la gamme de validité (0,30 – 2,22) mmol·L⁻¹. Calcul avec $F_d = 10$ : environ 4,0 mmol·L⁻¹, d'où une antibiothérapie.
- **PCR du gène *lfb1* (Q8–Q11)** : trois étapes par cycle (dénaturation, hybridation, élongation) réglées par la température ; les deux amorces doivent s'hybrider sur des brins opposés, face à face (couple B). Fragment amplifié de $383 - 53 + 1 = 331$ pb ; électrophorèse : bandes à 331 pb pour le témoin positif et le patient, rien pour le témoin négatif ; migration de la cathode (–) vers l'anode (+).
- **MAT et synthèse (Q12–Q16)** : le témoin d'efficacité (anticorps anti-genre) doit agglutiner, le témoin de spécificité (sérum sans anticorps) non ; le sérotype incriminé est celui que le sérum du patient agglutine. Le logigramme récapitule les trois niveaux d'identification. La vaccination contre la leptospirose n'est pas obligatoire : pas de transmission inter-humaine, faible incidence, vaccin efficace sur un seul sérogroupe (30 % des cas), schéma lourd, alternatives (antibiothérapie précoce, protection individuelle).
- **Limites** : Q8 (schéma PCR du document 3a), Q11 (électrophorégramme), Q13 (schéma moléculaire) et Q14 (champs microscopiques du document 5c) s'appuient sur des images non exploitables en texte ; les réponses y sont données par la méthode et par description, sans invention de résultat.
