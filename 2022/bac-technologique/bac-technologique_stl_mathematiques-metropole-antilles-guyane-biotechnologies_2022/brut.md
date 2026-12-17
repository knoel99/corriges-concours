# Bac technologique STL — Biochimie, Biologie et Biotechnologies — Métropole — Antilles-Guyane 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6a4b7baa669ebe9d8ba7f7bc8fe6c0aed23f6144#diff-16420e7f1f978d070d4a863f4fbfec06bf170770ac5851c8086e27bb736187c2) |

## Présentation du sujet

Épreuve d'enseignement de spécialité « Biochimie, Biologie et Biotechnologies » de la filière Sciences et technologies de laboratoire (STL), session 2022 (3 h, calculatrice autorisée). Le sujet, centré sur la **démarche d'identification d'un agent pathogène** responsable d'une méningite, enchaîne trois techniques de laboratoire autour du cas d'un patient : le dosage enzymatique du lactate dans le liquide céphalo-rachidien (LCR) pour distinguer une infection virale d'une infection bactérienne, la PCR du gène de virulence *lfb1* pour identifier le genre bactérien (*Leptospira*), puis le test microscopique d'agglutination (MAT) pour déterminer le sérotype ; une question de synthèse porte sur la politique vaccinale contre la leptospirose.

**Structure particulière** : les questions Q1 à Q16 évaluent les compétences C1 à C5. La compétence C6 porte sur la communication écrite dans l'ensemble de la copie. Pour C1, C3 et C4, le candidat **choisit trois questions parmi quatre** (Q1*, Q3*, Q8*, Q12* pour C1 ; Q4**, Q11**, Q13**, Q14** pour C3 ; Q2***, Q5***, Q7***, Q9*** pour C4), tandis que les questions Q6 et Q10 (C2), puis Q15 et Q16 (C5), sont **obligatoires**. Le corrigé traite les seize questions, dans la numérotation exacte du sujet, un candidat n'en traitant que treize.

## Partie I — Questionnement scientifique et technologique

**1. Dosage enzymatique du lactate**

### Q1
#### Solution

Le LCR est un milieu normalement stérile et pauvre en dioxygène. D'après le document 1, les bactéries produisent leur ATP à partir du glucose selon deux voies principales : la **respiration**, qui exige la présence de dioxygène (aérobiose, cycle de Krebs et phosphorylations oxydatives aboutissant à du CO₂ et de l'eau), et la **fermentation**, qui se déroule en anaérobiose et aboutit à deux lactates.

La faible teneur du LCR en dioxygène limite la respiration aérobie. Dans la voie fermentaire, la glycolyse (glucose → 2 pyruvates, bilan 2 ATP) est suivie de la réduction des 2 pyruvates en 2 lactates, qui régénère le NAD⁺ nécessaire à la poursuite de la glycolyse.

**Dans le modèle du document 1, la voie attendue dans le LCR est la fermentation lactique.**

### Q2
#### Solution

Le document 1 rappelle que, **contrairement aux virus, les bactéries possèdent une activité métabolique propre** et produisent de l'énergie à partir du glucose. Dans le modèle retenu en Q1, une bactérie en fermentation lactique libère du **lactate**, qui est donc un métabolite bactérien ; un virus, dépourvu de métabolisme, n'en produit pas.

Dans le cadre du sujet, une concentration en lactate supérieure à 3,20 mmol·L⁻¹ oriente vers une origine bactérienne. Une concentration faible fait plutôt envisager une origine virale. Ce **test rapide** aide à choisir sans attendre une culture entre les deux types de traitement du tableau de la page 3, antibiothérapie en cas d'origine bactérienne ou antiviraux en cas d'origine virale.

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

**Après dilution au 1/10ᵉ, une concentration initiale de 3,20 mmol·L⁻¹ donne 0,32 mmol·L⁻¹.** La gamme de 0,30 à 2,22 mmol·L⁻¹ couvre alors des concentrations de 3,00 à 22,2 mmol·L⁻¹ dans le LCR initial.

### Q6
#### Solution

D'après le document 2, on calcule d'abord les écarts d'absorbance du blanc et de l'essai : $\Delta A_{\text{essai}} = 0{,}683 - 0{,}061 = 0{,}622$ et $\Delta A_{\text{blanc}} = 0{,}059 - 0{,}058 = 0{,}001$. D'où :

$$\Delta A = 0{,}622 - 0{,}001 = 0{,}621$$

La formule du fabricant s'écrit $c(\text{Lactate ; échantillon}) = 0{,}645 \times \Delta A \times F_d$, avec $F_d = 10$ (dilution préalable au 1/10ᵉ) :

$$c(\text{Lactate ; LCR}) = 0{,}645 \times 0{,}621 \times 10 \approx 4{,}0\ \text{mmol}\cdot\text{L}^{-1}$$

**La concentration en lactate du LCR du patient est d'environ 4,0 mmol·L⁻¹.**

### Q7
#### Solution

La concentration mesurée, environ 4,0 mmol·L⁻¹, dépasse le seuil de 3,20 mmol·L⁻¹. D'après le critère de l'énoncé, le médecin peut donc suspecter une **méningite bactérienne**.

D'après le tableau de la page 3, le médecin pourrait donc proposer une **antibiothérapie**. Ce résultat est cohérent avec la suite du sujet : le patient, ne répondant pas au traitement de première intention, sera traité à l'amoxicilline contre une leptospirose.

**Traitement adapté : une antibiothérapie.**

**2. Identification par PCR du genre bactérien responsable de l'infection**

### Q8
#### Solution

Le document 3a montre trois étapes par cycle.

- **A — dénaturation** à 95 °C. La température élevée rompt les liaisons hydrogène entre les bases appariées. Les deux brins de l'ADN matrice se séparent.
- **B — hybridation (ou annelage) des amorces** à 55 °C. La baisse de température permet aux amorces L1 et L2 de s'apparier, par complémentarité des bases, aux séquences qui encadrent le fragment à amplifier.
- **C — élongation (ou extension)** à 72 °C. Cette température favorise l'activité de l'ADN polymérase, qui synthétise le brin complémentaire en partant de chaque amorce.

Dans le modèle idéal du schéma, le nombre de copies de la séquence cible double à chaque cycle.

### Q9
#### Solution

La séquence du gène *lfb1* est donnée dans le sens 5' vers 3'. L'amorce L1 (5' CTCAGCGGCGAACG 3') se retrouve à l'identique dans cette séquence, en positions 53 à 66 : elle s'hybride donc sur le brin complémentaire de la séquence donnée. La polymérisation part de l'extrémité 3' de chaque amorce : pour amplifier le fragment situé entre les deux amorces, celles-ci doivent s'hybrider sur **deux brins opposés**, leurs extrémités 3' orientées l'une vers l'autre.

**Couple A** : l'amorce L2 (5' CGATGAAGGTCTTCGGA 3') est aussi identique à un segment de la séquence donnée, en positions 367 à 383. Les deux amorces du couple A sont donc de même orientation : elles s'hybrident sur le même brin et leurs extensions partent dans le même sens. **Ce couple ne permet pas d'amplifier le fragment cible.**

**Couple B** : l'amorce L2 (5' TCCGAAGACCTTCATCG 3') est le complémentaire inverse du segment 367–383 de la séquence donnée : elle s'hybride sur la séquence donnée elle-même et son extension progresse vers les positions décroissantes, face à l'extension de L1. Les deux amorces encadrent la séquence à amplifier sur deux brins opposés.

**C'est le couple B qui permet l'amplification du fragment étudié du gène *lfb1*.**

### Q10
#### Solution

Sur le brin numéroté du document 3b, les deux régions soulignées occupent les positions 53 à 66 et 367 à 383. On compte toutes les positions de la première borne (53) à la dernière (383), bornes comprises.

$$L = 383 - 53 + 1 = 331$$

Le fragment d'ADN amplifié mesure bien **331 paires de bases**, ce qu'il fallait montrer.

### Q11
#### Solution

Après PCR, on attend une bande unique de 331 pb dans les pistes du témoin positif (puits 2) et de l'échantillon du patient (puits 4), puisque la souche témoin et le LCR du patient contiennent l'ADN recherché. Le témoin négatif (puits 3), réalisé sans ADN matrice, ne produit aucun fragment : aucune bande. Le marqueur (puits 1) montre ses cinq bandes de référence.

```text
cathode (–)       Puits 1    Puits 2    Puits 3    Puits 4
   │               ▬▬▬        ▬▬▬        ▬▬▬        ▬▬▬
   │      700 pb   ━━━
   │
   │      500 pb   ━━━
   │
   │
   │      331 pb              ━━━                   ━━━
   │      300 pb   ━━━
   │
   │      200 pb   ━━━
   │
   ▼      100 pb   ━━━
anode (+)

↓ sens de migration de l'ADN chargé négativement
▬▬▬ puits de dépôt     ━━━ bande d'ADN
```

Les bandes attendues dans les pistes 2 et 4 se trouvent entre les repères de 300 et 500 pb, plus près de 300 pb. Le témoin négatif ne révèle aucune contamination détectable. Le profil attendu pour le patient est donc compatible avec la présence de **bactéries du genre *Leptospira*** dans le LCR.

**3. Identification par test microscopique d'agglutination de la souche bactérienne responsable de l'infection**

### Q12
#### Solution

D'après le document 5, le puits du témoin d'efficacité contient 50 µL d'**anticorps anti-*Leptospira* reconnaissant tous les sérotypes** et 50 µL de suspension bactérienne. Ces anticorps, dirigés contre des antigènes communs au genre, doivent se fixer à la surface des leptospires quelle que soit la souche et former un grand agglutinat : un résultat **positif est attendu**.

Le témoin d'efficacité sert à **valider la technique et les réactifs**. L'agglutination observée montre que les bactéries peuvent être agglutinées par les anticorps de référence dans les conditions du test. Elle ne renseigne pas sur la viabilité des bactéries. Si ce témoin restait négatif, on ne pourrait pas interpréter un résultat négatif avec le sérum du patient.

### Q13
#### Solution

Dans le puits du témoin d'efficacité, les anticorps anti-*Leptospira* relient les bactéries entre elles : une immunoglobuline en forme de Y peut fixer par ses deux branches les antigènes de surface de deux bactéries différentes et former un **pont moléculaire**. L'ensemble forme un réseau de cellules bactériennes reliées par de nombreux anticorps, visible comme un grand agglutinat blanc au microscope à fond noir.

```text
  ~~~~~●     ●~~~~~●     ●~~~~~   ← trois leptospires
       o     o     o     o
        \   /       \   /
         \ /         \ /
          │           │           ← deux anticorps anti-Leptospira

  ●  antigène de surface d'une bactérie
  o  site de liaison d'un anticorps à l'antigène
```

### Q14
#### Solution

**Analyse des témoins.** Le témoin de spécificité contient un sérum sans anticorps anti-*Leptospira* : aucune agglutination n'y apparaît, ce qui confirme que les bactéries ne s'agrègent pas spontanément et que le résultat du test traduit bien une réaction anticorps–antigène. Le témoin d'efficacité agglutine (Q12) : la technique fonctionne. Les deux témoins étant conformes, les résultats de l'échantillon sont exploitables.

**Analyse de l'échantillon.** Dans le document 5c, le sérum du patient ne donne pas de grand agglutinat blanc avec *L. ballico*, *L. hebdomadis* ou *L. pomona*. Ces trois tests sont négatifs. Seul le champ correspondant à *L. salinem*, en bas à droite, montre un grand agglutinat blanc. Le sérum du patient contient donc des anticorps qui reconnaissent les antigènes de surface de cette souche.

**Parmi les quatre sérotypes testés, le sérotype le plus probable est *L. salinem*.**

### Q15
#### Solution

Logigramme de la démarche d'identification :

```text
Signes de méningite
   ↓
1. Dosage du lactate dans le LCR
   Contrôle accepté (0,92 mmol·L⁻¹)
   Concentration supérieure à 3,20 mmol·L⁻¹ ?
   ├─ Non → origine virale à envisager
   └─ Oui chez le patient (≈ 4,0 mmol·L⁻¹)
      ↓
   Origine bactérienne probable → antibiothérapie
   Échec du premier traitement, suspicion de leptospirose
   ↓
2. PCR du gène lfb1 sur le LCR et électrophorèse
   Témoin positif à 331 pb, témoin négatif sans bande
   Bande à 331 pb pour le patient ?
   ├─ Non → ADN cible non détecté
   └─ Oui chez le patient → genre Leptospira identifié
      ↓
3. MAT avec le sérum du patient
   Témoin de spécificité négatif, témoin d'efficacité positif
   ├─ L. ballico, L. hebdomadis, L. pomona → tests négatifs
   └─ L. salinem → grand agglutinat blanc
      ↓
   Sérotype probable de la souche en cause → L. salinem
```

La démarche progresse par niveaux de précision croissants : nature de l'agent (dosage biochimique), genre bactérien (biologie moléculaire), sérotype (sérologie).

## Partie II — Question de synthèse

### Q16
#### Solution

Selon la Haute Autorité de santé (HAS), une obligation vaccinale doit répondre à des **considérations impérieuses de santé publique**. Il faut mettre en balance la liberté de choix et la protection de la santé, en tenant compte de la situation sanitaire, de la sûreté du vaccin et de l'efficacité attendue de la mesure. Pour la Covid-19, la HAS s'inquiétait notamment du risque que des soignants contaminent des personnes vulnérables.

**Une protection surtout individuelle.** D'après le document 6, la leptospirose se contracte le plus souvent par contact d'une muqueuse lésée avec un animal infecté ou une eau contaminée. Le document ne retient pas de transmission interhumaine. Vacciner les professionnels exposés vise donc surtout à les protéger eux-mêmes. Le bénéfice indirect pour leur entourage est limité.

**Des cas sporadiques et une exposition inégale.** Le document 6 indique une incidence annuelle de 0,5 à 1 cas pour 100 000 habitants en France. Dans certains territoires d'outre-mer, elle peut être jusqu'à 50 fois plus élevée qu'en métropole. La plupart des cas sont **sporadiques**. Les professions au contact d'animaux ou d'eaux contaminées et les loisirs nautiques exposent davantage au risque. Ces différences plaident pour une prévention ciblée.

**Une protection limitée à un sérogroupe.** D'après le document 6, le vaccin ne protège que contre le sérogroupe Icterohemorrhagiae, responsable d'environ **30 %** des cas en métropole. Les autres sérogroupes représentent donc environ 70 % des cas, ce qui limite le bénéfice attendu d'une obligation générale.

**Un schéma vaccinal lourd et des alternatives efficaces.** Le schéma comporte trois injections initiales puis des rappels tous les deux ans, ce qui le rend contraignant. Les équipements de protection individuelle réduisent le risque d'exposition. Le document 6 indique aussi qu'un **traitement antibiotique précoce** est efficace sur tous les sérogroupes, y compris dans les formes graves. Ces moyens de lutte réduisent l'intérêt d'une obligation générale.

**Dans les conditions décrites en 2022, le bénéfice collectif attendu ne justifie donc pas une obligation générale en France.** La vaccination est proposée en particulier aux professionnels exposés, comme les agents de propreté urbaine et les pompiers-plongeurs.

## Bilan

- **Dosage enzymatique du lactate (Q1–Q7)** : dans le modèle du document 1, la fermentation lactique produit du lactate. Une concentration supérieure à 3,20 mmol·L⁻¹ dans le LCR oriente vers une origine bactérienne. La réaction LDH produit du NADH, dont l'absorbance à 340 nm augmente. Contrôle à 0,92 mmol·L⁻¹ dans l'intervalle d'acceptabilité (0,86 – 1,47) : réactifs validés. La dilution au 1/10ᵉ ramène les concentrations attendues dans la gamme de validité (0,30 – 2,22) mmol·L⁻¹. Calcul avec $F_d = 10$ : environ 4,0 mmol·L⁻¹, d'où une antibiothérapie.
- **PCR du gène *lfb1* (Q8–Q11)** : trois étapes par cycle (dénaturation, hybridation, élongation) réglées par la température ; les deux amorces doivent s'hybrider sur des brins opposés, face à face (couple B). Fragment amplifié de $383 - 53 + 1 = 331$ pb ; électrophorèse : bandes à 331 pb pour le témoin positif et le patient, rien pour le témoin négatif ; migration de la cathode (–) vers l'anode (+).
- **MAT et synthèse (Q12–Q16)** : le témoin d'efficacité (anticorps anti-genre) doit agglutiner, le témoin de spécificité (sérum sans anticorps anti-*Leptospira*) doit rester négatif. Seule la souche *L. salinem* agglutine avec le sérum du patient. Le logigramme récapitule les trois niveaux d'identification. La vaccination contre la leptospirose n'est pas obligatoire : faible bénéfice indirect, risque inégalement réparti, vaccin efficace sur un seul sérogroupe (30 % des cas), schéma lourd, alternatives (antibiothérapie précoce, protection individuelle).
