# Bac technologique STL — Biochimie, Biologie et Biotechnologies — Métropole — Antilles-Guyane 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6a4b7baa669ebe9d8ba7f7bc8fe6c0aed23f6144#diff-88033f1c76494965526c7fb5e93f8c42ce36a1ab94245d07cc825f86706e6083) |

## Présentation du sujet

Épreuve d'enseignement de spécialité « Biochimie, Biologie et Biotechnologies » de la filière STL, session 2022 (**3 h, calculatrice autorisée**). Le sujet, construit autour de la **démarche d'identification d'un agent pathogène** responsable d'une méningite, suit le parcours réel d'un diagnostic en laboratoire : trois techniques de complexité croissante appliquées au même patient, puis une question de synthèse sur la politique vaccinale. C'est un sujet de **rédaction scientifique** plus que de calcul : l'argumentation et la synthèse (C4 et C5) représentent 8 points sur 20, les calculs (C2) 3 points.

**Découpage et notions mobilisées** — trois blocs, seize questions :

- **Dosage enzymatique du lactate dans le liquide céphalo-rachidien (LCR) (Q1–Q7)** : métabolisme énergétique des bactéries (respiration / fermentation, glycolyse), principe d'un dosage enzymatique couplé (enzyme principale, réaction auxiliaire, coenzyme indicateur NADH mesuré à 340 nm), contrôle de qualité d'un coffret de réactifs (gamme de validité, intervalle d'acceptabilité), calcul de concentration avec facteur de dilution ;
- **PCR du gène *lfb1* (Q8–Q11)** : cycle de PCR (dénaturation, hybridation, élongation) et rôle de la température, appariement des amorces sur les deux brins de l'ADN, lecture d'une séquence nucléotidique 5'→3', comptage du fragment amplifié, interprétation d'une électrophorèse en gel d'agarose (marqueur de taille, témoins positif et négatif, sens de migration) ;
- **Test microscopique d'agglutination (MAT) et synthèse (Q12–Q16)** : réaction anticorps–antigène, rôle des témoins d'un test immunologique, schéma moléculaire d'un agglutinat, logigramme de la démarche, argumentation sur une question de santé publique (obligation vaccinale).

**Gestion du choix** : le candidat traite **trois questions sur quatre** dans chacun des groupes C1 (Q1, Q3, Q8, Q12), C3 (Q4, Q11, Q13, Q14) et C4 (Q2, Q5, Q7, Q9). Les questions Q6, Q10, Q15 et Q16 sont obligatoires. Sur les treize questions à traiter, le sujet prévoit environ 2 h 30 pour les douze premières et 30 minutes pour la synthèse (Q16). Les questions de schéma (Q11, Q13) et le logigramme (Q15) se préparent au brouillon, puis se dessinent soigneusement sur la copie.

**Questions abordables à ne pas manquer** : Q6 (calcul guidé par la formule du fabricant), Q10 (comptage de positions), Q12 (rôle du témoin, une phrase de cours), et l'une au moins des questions descriptives Q1 ou Q3.

## Partie I — Questionnement scientifique et technologique

Cette partie enchaîne les trois techniques du diagnostic : dosage biochimique (Q1–Q7), biologie moléculaire (Q8–Q11), sérologie (Q12–Q15). **Rappel de cours** : les bactéries, contrairement aux virus, ont un métabolisme propre ; dans la voie anaérobie du document 1, la glycolyse (glucose → 2 pyruvates, 2 ATP) est relayée par la fermentation lactique (2 pyruvates → 2 lactates), qui régénère le NAD⁺. Le dosage proposé suit la formation d'un produit indicateur par son absorbance — ici le NADH, qui absorbe à 340 nm alors que le NAD⁺ n'absorbe pas.

**1. Dosage enzymatique du lactate**

### Q1
> [!INDICATION]
> Le document 1 présente deux voies métaboliques. Laquelle dépend d'un apport en dioxygène ?

> [!INDICATION]
> Relier « peu de dioxygène » à la branche du schéma qui n'en consomme pas, puis citer ce que devient le pyruvate.

#### Solution

Le LCR est un milieu pauvre en dioxygène. Le document 1 présente deux voies de production d'ATP à partir du glucose : la **respiration** (aérobiose : cycle de Krebs puis phosphorylations oxydatives, aboutissant à du CO₂ et de l'eau, avec consommation de dioxygène) et la **fermentation** (anaérobiose, sans O₂). La faible teneur du LCR en dioxygène limite la respiration aérobie et favorise la **fermentation** dans le modèle proposé. La glycolyse produit 2 pyruvates et 2 ATP, puis les 2 pyruvates sont réduits en 2 lactates, ce qui régénère le NAD⁺ consommé par la glycolyse et permet sa poursuite.

**Dans le modèle du document 1, la voie attendue dans le LCR est la fermentation lactique.**

> [!METHODE]
> Pour analyser un schéma métabolique, partir des conditions du milieu, choisir la voie adaptée et en donner le bilan. Toujours citer ce que le schéma montre (ici : 2 pyruvates → 2 lactates, régénération du NAD⁺).

### Q2
> [!INDICATION]
> Comparer le métabolisme d'une bactérie et celui d'un virus à partir du document 1. Lequel de ces agents peut produire lui-même du lactate ?

> [!INDICATION]
> Penser à la conséquence pratique : à quoi sert de connaître la nature de l'agent ? Relire le tableau « Éléments présents dans le LCR / Traitement » de la page 3.

#### Solution

Le document 1 souligne que, **contrairement aux virus, les bactéries disposent d'une activité métabolique propre**. Dans le LCR, milieu pauvre en dioxygène (Q1), une bactérie en fermentation libère du **lactate** : c'est un métabolite bactérien. Un virus, sans métabolisme propre, n'en produit pas.

Dans le cadre du sujet, une concentration en lactate supérieure à 3,20 mmol·L⁻¹ oriente vers une origine bactérienne. Une concentration faible fait plutôt envisager une origine virale. L'intérêt du dosage est double :

- **diagnostique** : distinguer rapidement l'origine bactérienne de l'origine virale, alors que les bactéries ou leurs métabolites ne sont pas toujours directement observables ;
- **thérapeutique** : orienter immédiatement le traitement — antibiothérapie si l'origine est bactérienne, antiviraux sinon — sans attendre une culture, dans une pathologie où la rapidité de prise en charge conditionne le pronostic.

> [!PIEGE]
> La seule présence de lactate ne prouve pas une infection bactérienne. Relier sa concentration au seuil donné dans le sujet et expliquer la différence de métabolisme entre bactérie et virus.

### Q3
> [!INDICATION]
> Le document 2 nomme une réaction « principale et indicatrice » (catalysée par la LDH) et une réaction auxiliaire (GPT) : écrire l'équation de la première en réaction équilibrée, coenzymes compris.

> [!INDICATION]
> Pour le sens d'évolution de l'absorbance : quelle espèce absorbe à 340 nm ? Est-elle produite ou consommée au cours du dosage ?

#### Solution

La réaction principale, catalysée par la lactate déshydrogénase, est l'**oxydation du lactate en pyruvate** par le coenzyme NAD⁺ :

$$\text{lactate} + \text{NAD}^{+} \xrightarrow{\text{LDH}} \text{pyruvate} + \text{NADH} + \text{H}^{+}$$

La réaction auxiliaire catalysée par la GPT (pyruvate + glutamate → alanine + 2-oxoglutarate) consomme le pyruvate au fur et à mesure de sa formation : elle déplace la réaction principale dans le sens direct et la rend **totale**, ce qui lie la quantité de NADH formée à la quantité de lactate initiale.

À 340 nm, le **NADH** absorbe la lumière, pas le NAD⁺ : au cours du dosage, le lactate est oxydé et le NADH s'accumule, donc l'absorbance mesurée à 340 nm **augmente** de la lecture A₁ (avant l'ajout de LDH) à la lecture A₂ (après incubation).

$$\boxed{\text{l'absorbance à 340 nm augmente, proportionnellement au lactate dosé}}$$

> [!METHODE]
> Pour analyser un dosage couplé, repérer l'espèce dosée et celle dont on mesure l'absorbance. Ici, la réaction principale est aussi la réaction indicatrice. La réaction auxiliaire consomme l'un des produits de la première.

### Q4
> [!INDICATION]
> Comparer la valeur mesurée sur l'étalon à l'intervalle d'acceptabilité du document 2. Quelle conséquence en tirer pour l'essai ?

#### Solution

La solution de contrôle contient du lactate à 1,2 mmol·L⁻¹ ; le dosage de cet étalon donne 0,92 mmol·L⁻¹. Le document 2 fixe les limites d'acceptabilité du contrôle à (0,86 – 1,47) mmol·L⁻¹, et :

$$0{,}86 \le 0{,}92 \le 1{,}47$$

La valeur mesurée appartient à l'intervalle d'acceptabilité : les résultats du contrôle sont **acceptables**, les réactifs du coffret sont **validés**, et les mesures de l'essai et du blanc peuvent être exploitées.

> [!METHODE]
> Conclure en deux temps. Indiquer si le résultat du contrôle est acceptable, puis préciser si les mesures de l'essai sont exploitables.

### Q5
> [!INDICATION]
> Comparer le seuil indiqué page 4 de l'énoncé à la limite supérieure de validité du dosage donnée dans le document 2.

> [!INDICATION]
> Effet d'une dilution au 1/10ᵉ sur la concentration mesurée : la diviser par 10. Où tombe alors la valeur attendue ?

#### Solution

Les limites de validité du dosage sont (0,30 – 2,22) mmol·L⁻¹ : au-delà ou en deçà, le résultat n'est pas exploitable. Une méningite bactérienne correspond à une concentration dans le LCR supérieure à 3,20 mmol·L⁻¹, **hors de cette gamme** : doser l'échantillon tel quel donnerait un résultat invalide.

En diluant l'échantillon au 1/10ᵉ, la concentration mesurée est divisée par 10 : une concentration attendue de 3,2 à 4 mmol·L⁻¹ donne une mesure de 0,32 à 0,4 mmol·L⁻¹, **dans la gamme de validité**. Le facteur de dilution $F_d = 10$, intégré à la formule du fabricant, restitue ensuite la concentration de l'échantillon d'origine.

**Après dilution au 1/10ᵉ, une concentration initiale de 3,20 mmol·L⁻¹ donne 0,32 mmol·L⁻¹.** La gamme de 0,30 à 2,22 mmol·L⁻¹ couvre alors des concentrations de 3,00 à 22,2 mmol·L⁻¹ dans le LCR initial.

> [!PIEGE]
> Ne pas confondre les deux intervalles du document 2 : (0,30 – 2,22) est la gamme de **validité du dosage** (concentrations mesurées exploitables), (0,86 – 1,47) l'intervalle d'**acceptabilité du contrôle** (validation des réactifs). Chacun a sa question : Q4 utilise le second, Q5 le premier.

### Q6
> [!INDICATION]
> La formule du fabricant donne tout : calculer d'abord ΔA à partir des quatre absorbances (essai moins blanc), puis appliquer la formule avec le facteur de dilution.

> [!INDICATION]
> La procédure impose une dilution préalable au 1/10ᵉ : quel est donc le facteur Fd ?

#### Solution

Écarts d'absorbance du blanc et de l'essai : $\Delta A_{\text{essai}} = 0{,}683 - 0{,}061 = 0{,}622$ et $\Delta A_{\text{blanc}} = 0{,}059 - 0{,}058 = 0{,}001$. D'où :

$$\Delta A = 0{,}622 - 0{,}001 = 0{,}621$$

La formule du document 2 s'écrit $c(\text{Lactate ; échantillon}) = 0{,}645 \times \Delta A \times F_d$, avec $F_d = 10$ (dilution préalable au 1/10ᵉ imposée par la procédure) :

$$c(\text{Lactate ; LCR}) = 0{,}645 \times 0{,}621 \times 10 \approx 4{,}0\ \text{mmol}\cdot\text{L}^{-1}$$

**La concentration en lactate du LCR du patient est d'environ 4,0 mmol·L⁻¹** (valeur mesurée 0,40 mmol·L⁻¹ sur l'échantillon dilué, restituée par le facteur 10).

> [!PIEGE]
> Oublier le facteur de dilution $F_d = 10$ donne 0,40 mmol·L⁻¹, valeur sous le seuil de 3,20 qui conduirait à la conclusion fausse d'une infection virale. Toute l'interprétation suivante dépend de ce facteur.

### Q7
> [!INDICATION]
> Une seule comparaison suffit : la concentration calculée en Q6 face au seuil de 3,20 mmol·L⁻¹, puis le tableau de la page 3 pour le traitement.

#### Solution

La concentration mesurée, environ 4,0 mmol·L⁻¹, dépasse le seuil de 3,20 mmol·L⁻¹. D'après le critère de l'énoncé, le médecin peut donc suspecter une **méningite bactérienne**.

D'après le tableau de l'énoncé, le traitement d'une infection bactérienne est l'**antibiothérapie**. Le médecin pourrait donc administrer des antibiotiques. La suite du sujet précise que le patient a notamment reçu de l'amoxicilline.

> [!METHODE]
> Question d'argumentation à deux étapes : critère chiffré (comparaison au seuil), conséquence (traitement). Toujours citer la valeur et le seuil, jamais seulement « la concentration est élevée ».

**2. Identification par PCR du genre bactérien responsable de l'infection**

Cette partie mobilise la lecture d'une séquence nucléotidique et le principe de la PCR. **Rappel de cours** : un cycle de PCR comporte trois étapes réglées par la température (dénaturation des deux brins, hybridation des amorces, élongation par l'ADN polymérase) et, dans le modèle idéal, double le nombre de copies de la séquence cible ; les amorces doivent s'hybrider sur des brins opposés, leurs extrémités 3' orientées l'une vers l'autre. L'ADN étant chargé négativement (groupements phosphate), il migre en électrophorèse de la cathode (–) vers l'anode (+), les fragments courts allant plus loin.

### Q8
> [!INDICATION]
> Dans le document 3a, suivre les deux brins d'ADN et les amorces d'un dessin au suivant. Quel changement observe-t-on en A, en B puis en C ?

> [!INDICATION]
> Relier les températures indiquées sur le schéma aux interactions entre les bases et à l'activité de l'enzyme.

#### Solution

Le document 3a montre trois étapes par cycle.

- **A — dénaturation** à 95 °C. La température élevée rompt les liaisons hydrogène entre bases appariées. Les deux brins de l'ADN matrice se séparent.
- **B — hybridation (annelage) des amorces** à 55 °C. La baisse de température permet aux amorces L1 et L2 de s'apparier, par complémentarité des bases, aux séquences qui encadrent le fragment à amplifier.
- **C — élongation (extension)** à 72 °C. Cette température favorise l'activité de l'ADN polymérase, qui synthétise le brin complémentaire en partant de chaque amorce.

Dans le modèle idéal du schéma, le nombre de copies de la séquence cible **double** à chaque cycle. Cette amplification exponentielle explique l'intérêt de la PCR pour un diagnostic précoce.

> [!PIEGE]
> La température diminue de A à B, puis remonte de B à C. Distinguer l'appariement des bases de l'activité de la polymérase.

### Q9
> [!INDICATION]
> Les deux propositions ont la même amorce L1. Comparer les deux propositions pour L2 en tenant compte du sens de lecture du document 3b.

> [!INDICATION]
> Pour amplifier un fragment, les deux amorces doivent être sur deux brins opposés, 3' face à 3' : une amorce identique à la séquence donnée s'hybride sur le brin complémentaire, une amorce complémentaire inverse s'hybride sur le brin donné lui-même.

#### Solution

La séquence du gène *lfb1* est donnée dans le sens 5' vers 3'. L'amorce L1 (5' CTCAGCGGCGAACG 3') se retrouve **à l'identique** dans cette séquence, en positions 53 à 66 : elle s'hybride sur le brin complémentaire de la séquence donnée, et sa polymérisation progresse vers les positions croissantes.

**Couple A** : l'amorce L2 (5' CGATGAAGGTCTTCGGA 3') se retrouve elle aussi à l'identique dans la séquence donnée, en positions 367 à 383. Les deux amorces du couple A ont donc la **même orientation** : elles s'hybrident sur le même brin (le complémentaire de la séquence donnée) et leurs extensions partent dans le même sens. Elles ne peuvent pas amplifier le fragment situé entre elles.

**Couple B** : l'amorce L2 (5' TCCGAAGACCTTCATCG 3') est le **complémentaire inverse** du segment 367–383 : elle s'hybride sur la séquence donnée elle-même et son extension progresse vers les positions décroissantes, face à l'extension de L1. Les deux amorces encadrent le fragment cible sur deux brins opposés, extrémités 3' orientées l'une vers l'autre : c'est la configuration requise pour l'amplification.

**Le couple B permet l'amplification du fragment étudié du gène *lfb1*.**

> [!METHODE]
> Pour deux amorces données, écrire pour chacune : position d'appariement, brin concerné, sens d'extension. La configuration amplificatrice est toujours « brins opposés, extensions face à face » — un dessin des deux brins avec flèches évite toute confusion d'orientation.

### Q10
> [!INDICATION]
> Repérer les deux bornes extérieures des zones soulignées sur la séquence numérotée. Comment compter les deux extrémités ?

#### Solution

Sur le brin numéroté du document 3b, les deux régions soulignées occupent les positions 53 à 66 et 367 à 383. On compte toutes les positions de la première borne (53) à la dernière (383), bornes comprises.

$$L = 383 - 53 + 1 = 331$$

Le fragment d'ADN amplifié mesure bien **331 paires de bases**, ce qu'il fallait montrer.

> [!PIEGE]
> Le « + 1 » : compter les bases de la position 53 à la position 383 inclut les deux bornes ; une soustraction seule (383 − 53 = 330) oublie la borne de départ. Vérifier la cohérence : 331 tombe entre 300 et 500 pb, ce qui permet de situer la bande attendue en Q11.

### Q11
> [!INDICATION]
> Trois puits à compléter : se demander, pour chacun, si la PCR a produit du fragment — le puits 3 a été réalisé sans ADN matrice.

> [!INDICATION]
> Repérer le côté des puits de dépôt sur le schéma. Quelle électrode attire l'ADN, chargé négativement ? Quels repères du marqueur encadrent la taille calculée en Q10 ?

#### Solution

Le témoin positif (puits 2) contient l'ADN d'une souche portant le gène recherché : la PCR produit le fragment de 331 pb. Le patient étant infecté par un leptospire, on attend le même fragment dans le produit de PCR issu de son LCR (puits 4). Le témoin négatif (puits 3), réalisé sans ADN matrice, ne produit aucun fragment : aucune bande. Le marqueur du puits 1 montre ses cinq bandes de référence.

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

> [!METHODE]
> Tout gel de PCR s'interprète témoins d'abord : le positif doit montrer la bande (la réaction marche), le négatif ne doit rien montrer (aucune contamination détectée). Ce n'est qu'après que la bande de l'échantillon prend son sens.

**3. Identification par test microscopique d'agglutination de la souche bactérienne responsable de l'infection**

**Rappel de cours** : un anticorps est une immunoglobuline en Y dont les deux branches portent les sites de liaison à l'antigène ; en se fixant sur les antigènes de surface de deux bactéries distinctes, il forme un **pont** qui relie les cellules en réseau — c'est l'agglutination, visible au microscope à fond noir. Un test immunologique sérieux comporte toujours des témoins : positif (la réaction doit se produire) et négatif (elle ne doit pas se produire).

### Q12
> [!INDICATION]
> Relire la ligne « Anticorps anti-Leptospira » du tableau de procédure : ce que contient ce puits, et ce que l'on attend donc de lui.

> [!INDICATION]
> Que vérifie ce témoin sur le fonctionnement du test, indépendamment du sérum du patient ?

#### Solution

Le puits du témoin d'efficacité contient 50 µL d'**anticorps anti-*Leptospira* reconnaissant tous les sérotypes** et 50 µL de suspension bactérienne. Ces anticorps, dirigés contre des antigènes communs au genre, doivent se fixer sur les leptospires quel que soit leur sérotype et former un grand agglutinat : un résultat **positif est attendu**.

Le témoin d'efficacité sert à **valider la technique et les réactifs**. L'agglutination observée montre que les bactéries peuvent être agglutinées par les anticorps de référence dans les conditions du test. Elle ne renseigne pas sur la viabilité des bactéries. Si ce témoin restait négatif, on ne pourrait pas interpréter un résultat négatif avec le sérum du patient.

### Q13
> [!INDICATION]
> Quel constituant du témoin peut relier deux cellules ? Repérer sur une molécule en Y les deux sites capables de se lier à un antigène.

> [!INDICATION]
> Distinguer dans la légende les leptospires, leurs antigènes de surface et les anticorps. Où placer les extrémités des bras du Y pour expliquer l'agglutination ?

#### Solution

Dans le puits du témoin d'efficacité, un anticorps anti-*Leptospira* peut fixer par ses deux branches les antigènes de surface de **deux bactéries différentes** et former un pont moléculaire ; la répétition de ces ponts relie les cellules en un réseau — l'agglutinat visible comme une grande masse blanche au microscope à fond noir.

```text
  ~~~~~●     ●~~~~~●     ●~~~~~   ← trois leptospires
       o     o     o     o
        \   /       \   /
         \ /         \ /
          │           │           ← deux anticorps anti-Leptospira

  ●  antigène de surface d'une bactérie
  o  site de liaison d'un anticorps à l'antigène
```

Sur la copie, dessiner deux à trois leptospires (bactéries hélicoïdes, en traits allongés ondulés), leurs antigènes de surface en petits points ou courts segments, et deux ou trois anticorps en Y posés en pont entre deux bactéries, avec les légendes « bactérie *Leptospira* », « antigène de surface » et « anticorps anti-*Leptospira* ».

> [!PIEGE]
> Ne pas dessiner l'anticorps « à plat sur une seule bactérie » : l'agglutination naît du **pont entre deux cellules**. Un anticorps fixé sur une bactérie seule ne relie rien.

### Q14
> [!INDICATION]
> Procéder en deux temps, comme le demande l'énoncé : d'abord les deux témoins (que doit-on y voir, et que prouve-t-on si c'est conforme ?), puis les quatre champs correspondant au sérum du patient.

> [!INDICATION]
> Comparer chaque champ aux deux témoins en appliquant le critère de positivité du document 5c. Quelques points blancs isolés suffisent-ils ?

#### Solution

**Analyse des témoins.** Le témoin de spécificité contient un sérum dépourvu d'anticorps anti-*Leptospira* : aucune agglutination n'y apparaît, ce qui confirme que les bactéries ne s'agrègent pas spontanément et qu'une agglutination observée traduit bien une réaction anticorps–antigène spécifique. Le témoin d'efficacité agglutine (Q12) : la technique et les suspensions sont valides. Les deux témoins étant conformes à l'attendu, les résultats de l'échantillon sont exploitables.

**Analyse de l'échantillon.** Dans le document 5c, le sérum du patient ne donne pas de grand agglutinat blanc avec *L. ballico*, *L. hebdomadis* ou *L. pomona*. Ces trois tests sont négatifs. Seul le champ correspondant à *L. salinem*, en bas à droite, montre un grand agglutinat blanc. Le sérum du patient contient donc des anticorps qui reconnaissent les antigènes de surface de cette souche.

**Parmi les quatre sérotypes testés, le sérotype le plus probable est *L. salinem*.**

> [!METHODE]
> Pour chaque témoin, comparer le résultat observé au résultat attendu. Une fois les témoins validés, distinguer ce que l'on voit avec chaque souche de la conclusion qu'on peut en tirer.

### Q15
> [!INDICATION]
> Partir des signes de méningite et enchaîner les trois techniques dans l'ordre de l'étude. À chaque embranchement, faire ressortir le résultat du patient.

> [!INDICATION]
> Chaque technique répond à une question précise : nature de l'agent (lactate), genre bactérien (PCR), sérotype (MAT). Faire apparaître ces trois niveaux, avec les issues négatives possibles.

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

La démarche progresse par niveaux de précision croissants : la nature de l'agent (biochimie), le genre bactérien (biologie moléculaire), le sérotype (sérologie). Le MAT précise le sérotype dans un cadre de recherche.

> [!METHODE]
> Distinguer les hypothèses envisagées du parcours du patient. Pour chaque étape, inscrire dans le logigramme le résultat obtenu et ce qu'il permet de conclure.

## Partie II — Question de synthèse

Cette question obligatoire évalue la compétence C5 : construire une argumentation organisée à partir du document 6. **Rappel de cours** : une obligation vaccinale se justifie par des considérations de santé publique — c'est la balance argumentaire que le communiqué de la HAS pose en modèle ; l'argumentation oppose ce qui fonde une obligation à ce que la leptospirose présente de particulier.

### Q16
> [!INDICATION]
> Partir du communiqué de la HAS : qu'est-ce qui fonde une obligation vaccinale ? Vérifier pour chacun de ces fondements s'il s'applique à la leptospirose.

> [!INDICATION]
> Regrouper les données du document 6 par thème. Qui est exposé ? Quels cas le vaccin pourrait-il prévenir ? De quels autres moyens de lutte dispose-t-on ?

#### Solution

Selon la Haute Autorité de santé (HAS), une obligation vaccinale doit répondre à des **considérations impérieuses de santé publique**. Il faut mettre en balance la liberté de choix et la protection de la santé, en tenant compte de la situation sanitaire, de la sûreté du vaccin et de l'efficacité attendue de la mesure. Pour la Covid-19, la HAS s'inquiétait notamment du risque que des soignants contaminent des personnes vulnérables.

**Une protection surtout individuelle.** D'après le document 6, la leptospirose se contracte le plus souvent par contact d'une muqueuse lésée avec un animal infecté ou une eau contaminée. Le document ne retient pas de transmission interhumaine. Vacciner les professionnels exposés vise donc surtout à les protéger eux-mêmes. Le bénéfice indirect pour leur entourage est limité.

**Des cas sporadiques et une exposition inégale.** Le document 6 indique une incidence annuelle de 0,5 à 1 cas pour 100 000 habitants en France. Dans certains territoires d'outre-mer, elle peut être jusqu'à 50 fois plus élevée qu'en métropole. La plupart des cas sont **sporadiques**. Les professions au contact d'animaux ou d'eaux contaminées et les loisirs nautiques exposent davantage au risque. Ces différences plaident pour une prévention ciblée.

**Une protection limitée à un sérogroupe.** D'après le document 6, le vaccin ne protège que contre le sérogroupe Icterohemorrhagiae, responsable d'environ **30 %** des cas en métropole. Les autres sérogroupes représentent donc environ 70 % des cas, ce qui limite le bénéfice attendu d'une obligation générale.

**Un schéma vaccinal lourd et des alternatives efficaces.** Le schéma comporte trois injections initiales puis des rappels tous les deux ans, ce qui le rend contraignant. Les équipements de protection individuelle réduisent le risque d'exposition. Le document 6 indique aussi qu'un **traitement antibiotique précoce** est efficace sur tous les sérogroupes, y compris dans les formes graves. Ces moyens de lutte réduisent l'intérêt d'une obligation générale.

**Dans les conditions décrites en 2022, le bénéfice collectif attendu ne justifie donc pas une obligation générale en France.** La vaccination est proposée en particulier aux professionnels exposés, comme les agents de propreté urbaine et les pompiers-plongeurs.

> [!METHODE]
> Pour chaque argument, citer une donnée du document et expliquer ce qu'elle implique pour la décision de rendre la vaccination obligatoire. Partir des critères de la HAS et conclure sur le cas de la leptospirose.

> [!PIEGE]
> Rester dans le dossier : tout argument doit venir du document 6 ou de l'énoncé. Surtout, ne pas réclamer d'obligation « par précaution » : la question demande d'expliquer pourquoi elle n'est **pas** obligatoire — le hors-sujet classique est de plaider le contraire.

## Bilan

**Méthodes à retenir** :

- **Métabolisme bactérien** (Q1–Q2) : condition d'oxygène → voie choisie (respiration / fermentation) → bilan ; une concentration élevée de lactate oriente vers une origine bactérienne — l'argument passe toujours par le métabolisme propre de la bactérie, absent du virus.
- **Dosage enzymatique** (Q3–Q7) : identifier enzyme principale, réaction auxiliaire et espèce indicatrice ; le sens de variation de l'absorbance suit le bilan de l'indicateur (ici NADH à 340 nm). Deux intervalles distincts du document : gamme de validité du dosage (0,30 – 2,22) et acceptabilité du contrôle (0,86 – 1,47). Calcul avec facteur de dilution : $c = 0{,}645 \times \Delta A \times F_d$, avec $F_d = 10$ — l'oubli du facteur inverse toute la conclusion.
- **PCR** (Q8–Q11) : trois étapes par cycle réglées par la température ; configuration amplificatrice = deux amorces sur des brins opposés, extensions face à face (ici le couple B). Taille du fragment = dernière position − première position + 1 ($383 - 53 + 1 = 331$ pb). Interprétation d'un gel témoins d'abord, puis échantillon ; l'ADN migre de la cathode (–) vers l'anode (+).
- **Tests immunologiques** (Q12–Q14) : témoin d'efficacité (doit agglutiner : technique valide), témoin de spécificité (ne doit pas agglutiner : l'agrégation exige des anticorps). L'agglutinat est un réseau de ponts anticorps entre bactéries. Ici, seule la souche *L. salinem* agglutine avec le sérum du patient.
- **Synthèse** (Q15–Q16) : logigramme avec questions fermées et issues négatives ; argumentation de santé publique en paragraphes thématiques appuyés sur les données du dossier.

**Prérequis à revoir** : voies métaboliques bactériennes (glycolyse, fermentation, respiration) et régénération du NAD⁺ ; principe des dosages enzymatiques couplés et de la spectrophotométrie (absorbance, espèce indicatrice) ; cycle de PCR et appariement des bases ; électrophorèse ; structure d'un anticorps et réaction d'agglutination ; critères d'une obligation vaccinale.

**Questions classiques transposables** : le contrôle qualité d'un coffret de réactifs (gamme de validité / acceptabilité) et le calcul avec facteur de dilution reviennent dans presque tous les sujets de dosage ; le choix d'un couple d'amorces et le comptage du fragment amplifié sont les questions PCR classiques ; le rôle des témoins d'un test immunologique se transpose à tout test ELISA ou sérologique ; la structure « cadres de l'action publique → application au cas » sert à toute question de synthèse sur la prévention.
