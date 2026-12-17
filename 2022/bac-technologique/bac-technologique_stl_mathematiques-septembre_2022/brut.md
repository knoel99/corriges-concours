# Bac technologique STL — Biochimie, Biologie et Biotechnologies (septembre) 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dd294676c397d4efb885a26c4fe6a3665e647104#diff-c6eec81af9c69d2b6454e7a2858b40aebaa32f95ad7b3651d70e7153193d6643) |

## Présentation du sujet

Épreuve d'enseignement de spécialité du baccalauréat technologique, série Sciences et technologies de laboratoire (Biochimie, Biologie et Biotechnologies), session de remplacement de septembre 2022 (code 22-TL3BME3, 3 h, 13 pages, calculatrice autorisée). Le sujet, intitulé « Bactérie prédatrice : un bioagent antimicrobien », porte sur *Bdellovibrio bacteriovorus* et les BALOs (*Bdellovibrio And Like Organisms*) comme alternative aux antibiotiques.

Il comporte **18 questions** réparties en deux parties :

- **Partie I — Questionnement scientifique et technologique** (2 h 30) : la section 1 (Q1–Q10) caractérise le spectre de prédation par action directe (croissance bactérienne, atténuance, spectrophotométrie) puis l'immunogénicité des BALOs (technique ELISA) ; la section 2 (Q11–Q17) étudie l'action indirecte des molécules sécrétées (protéases) sur les biofilms ;
- **Partie 2 — Question de synthèse** (30 min) : argumenter en faveur et en défaveur de la phagothérapie (Q18).

Les questions relèvent des compétences C1 à C5. La compétence C6 évalue la communication écrite sur l'ensemble de la copie. Pour C1, C3 et C4, le candidat choisit une partie des questions (3 parmi 4, 4 parmi 5, 3 parmi 4). Les questions Q2, Q4, Q16 (C2), Q12 et Q18 (C5) sont obligatoires. Le présent corrigé traite les 18 questions.

## Partie I — Questionnement scientifique et technologique

## 1. Utilisation des BALOs par action directe à des fins thérapeutiques

### Q1
#### Solution
D'après le document 1, *B. bacteriovorus* se fixe sur sa proie et pénètre dans son périplasme. Il y croît en consommant les constituants de la proie, passe par une forme intermédiaire et se multiplie, puis provoque la **lyse cellulaire** qui libère les nouveaux prédateurs.

Un parasite est un organisme qui vit au contact d'un autre organisme (l'hôte), dont il tire sa subsistance et qu'il lèse. Ici, *B. bacteriovorus* vit **à l'intérieur** de la proie (cycle endobiotique), se nourrit **de ses constituants** et finit par la **détruire** : la relation est asymétrique au bénéfice exclusif du prédateur et létale pour l'hôte.

$$\boxed{\text{\textit{B. bacteriovorus} vit et se multiplie aux dépens d'une proie qu'il détruit : c'est un parasite.}}$$

Le sujet le rappelle : chez les microorganismes, la prédation par action directe est une forme de parasitisme.

### Q2
#### Solution
**Choix de la représentation semi-logarithmique.** En phase exponentielle, la croissance bactérienne suit une loi exponentielle : le nombre de cellules (donc l'atténuance, proportionnelle à la concentration cellulaire) double à chaque temps de génération. Sur une échelle **semi-logarithmique**, des doublements successifs correspondent à des écarts verticaux égaux. La phase exponentielle apparaît donc comme une **droite**, ce qui facilite son repérage et la comparaison des deux courbes.

**Temps de génération.** Sur la portion rectiligne de la courbe sans prédateur (document 2, points noirs), l'atténuance passe d'environ $0{,}20$ à $0{,}40$ entre $1{,}5$ h et $3{,}2$ h. Ce doublement correspond à une génération.

$$\boxed{t_g \approx (3{,}2-1{,}5)\,\mathrm{h} = 1{,}7\,\mathrm{h} \approx 100\,\mathrm{min}}$$

### Q3
#### Solution
Les deux courbes du document 2 sont presque superposées. À 10 h, l'atténuance atteint environ 0,81 sans prédateur et 0,86 avec prédateur. La présence de *B. bacteriovorus* n'entraîne donc aucune diminution visible de la croissance de *S. aureus*.

Le document 1 montre que le prédateur se développe dans le **périplasme** de sa proie. Chez les bactéries à Gram négatif, cet espace est compris entre deux membranes. *S. aureus*, à **Gram positif**, n'a pas de membrane externe et possède une paroi épaisse. Cette différence pourrait expliquer sa résistance.

**Dans les conditions du document 2, *S. aureus* résiste à la prédation directe par *B. bacteriovorus*.**

### Q4
#### Solution
**Équation aux grandeurs.** Pour *A. baumannii* (notée *A. baumanii* dans le sujet), le document 3 donne le coefficient de proportionnalité $k = 1{,}2\cdot 10^{9}\ \text{cellules}\cdot\text{mL}^{-1}$ pour une suspension homogène d'atténuance comprise entre 0,050 et 0,800. L'atténuance $D_{600}$ est sans unité.

$$c_N = D_{600}\,k$$

**Équation aux unités.**

$$\left[\text{cellules}\cdot\text{mL}^{-1}\right] = \left[\text{sans unité}\right] \times \left[\text{cellules}\cdot\text{mL}^{-1}\right]$$

**Équations aux valeurs numériques.** Contrôle, croissance sans prédateur :

$$c_N = 0{,}700 \times 1{,}2\cdot 10^{9} = 8{,}4\cdot 10^{8}\ \text{cellules}\cdot\text{mL}^{-1}$$

ce qui est cohérent avec la valeur du tableau. Croissance avec prédateur (atténuance mesurée $D_{600} = 0{,}124$, dans le domaine de validité de la donnée) :

$$c_N = 0{,}124 \times 1{,}2\cdot 10^{9} = 1{,}488\cdot 10^{8} \approx 1{,}5\cdot 10^{8}\ \text{cellules}\cdot\text{mL}^{-1}$$

**Facteur de diminution.**

$$f = \frac{c_{N,\text{sans prédateur}}}{c_{N,\text{avec prédateur}}}$$

$$\boxed{f = \frac{8{,}4\cdot 10^{8}}{1{,}488\cdot 10^{8}} \approx 5{,}6}$$

La concentration d'*A. baumannii* est diminuée d'un facteur d'environ 5,6 en présence de *B. bacteriovorus* : c'est le facteur de diminution maximal observé dans ce sujet.

### Q5
#### Solution
Les concentrations sont exprimées en $10^8$ cellules·mL⁻¹. Pour chaque souche, on divise la concentration sans prédateur par celle avec prédateur. Les facteurs $f$ sont arrondis au centième.

$$
\begin{array}{lccc}
\text{Souche à Gram négatif} & \text{Sans prédateur} & \text{Avec prédateur} & f\\
\hline
\textit{Salmonella enterica} & 4{,}4 & 2{,}2 & 2{,}00\\
\textit{Yersinia bercovieri} & 4{,}7 & 2{,}3 & 2{,}04\\
\textit{Yersinia enterocolitica} & 4{,}6 & 2{,}3 & 2{,}00\\
\textit{Yersinia pseudotuberculosis} & 6{,}9 & 3{,}4 & 2{,}03\\
\textit{Yersinia rohdei} & 5{,}2 & 2{,}2 & 2{,}36
\end{array}
$$

Pour chacune des cinq souches, la concentration sans prédateur vaut au moins le double de celle avec prédateur, avant arrondi des rapports. Le seuil de 2 du document 3 est donc atteint dans les cinq cas. L'effet de prédation est **moins marqué** que pour le contrôle sur *A. baumannii* (facteur 5,6 en Q4). Les facteurs vont de 2 à environ 2,4. Les concentrations finales restent non nulles et ne renseignent pas, à elles seules, sur la vitesse de division des bactéries.

### Q6
#### Solution
En croisant l'ensemble des expériences :

- toutes les bactéries **Gram négatif** testées (six souches : *A. baumannii* et les cinq du document 3c) subissent la prédation : concentration diminuée d'un facteur au moins égal à 2 ;
- chez *S. aureus*, seule bactérie à **Gram positif** étudiée, la croissance reste comparable avec et sans prédateur (document 2).

On peut supposer que les BALOs étudiées exercent leur prédation directe **préférentiellement sur les bactéries à Gram négatif**. Le développement dans le périplasme (document 1) et les différences d'enveloppe évoquées en Q3 rendent cette hypothèse plausible. Le seul exemple de *S. aureus* ne suffit pas à généraliser cette résistance à toutes les bactéries à Gram positif.

### Q7
#### Solution
Le vaccin contient de l'**anatoxine tétanique**, une toxine inactivée qui reste immunogène. Les plasmocytes issus des lymphocytes B spécifiques sécrètent des **anticorps antitétaniques**. Les rappels vaccinaux réactivent les lymphocytes B mémoire.

La vaccination antitétanique, obligatoire d'après l'énoncé, constitue **l'explication la plus probable** de la présence de ces anticorps dans les 25 sérums. Le document 4b donne une valeur de 51 µg·mL⁻¹, supérieure au seuil de 1 µg·mL⁻¹. Il ne détaille ni les concentrations individuelles ni les antécédents vaccinaux des donneurs. Le dosage des anticorps antitétaniques sert de **témoin positif** pour la détection d'anticorps humains par ELISA.

### Q8
#### Solution
Le sérum contient des anticorps anti-BALOs et, comme les 25 sérums de la Q7, des anticorps antitétaniques. **Les deux cupules portent donc un édifice complet** après les lavages.

```text
   Lysat de BALOs           Toxine tétanique
          (HRP)                     (HRP)
            │                         │
           ╱ ╲                       ╱ ╲
          ∩   ∩                     ∩   ∩
         │●                        │●
         │                         │
        ╱ ╲                       ╱ ╲
│      ∧   ∧      │       │      ⊓   ⊓      │
│      △   △      │       │      ▯   ▯      │
└─────────────────┘       └─────────────────┘
```

On reprend les symboles du document 4c. Le triangle représente un antigène des BALOs et le rectangle la toxine tétanique. Les deux bras de chaque Ig humaine reconnaissent l'antigène correspondant. L'anticorps anti-Ig humaines, qui porte l'enzyme HRP, se fixe sur la partie constante de l'Ig humaine (point noir).

**Dans les deux cupules**, la HRP retenue transforme le TMB. La coloration obtenue est mesurée à 450 nm.

### Q9
#### Solution
Les résultats du document 4b donnent, pour les 25 sérums :

- anticorps anti-BALOs : concentration **8 µg·mL⁻¹**, soit **au-dessus du seuil de positivité** de 1 µg·mL⁻¹ ;
- anticorps anti-tétaniques (témoin) : 51 µg·mL⁻¹, très au-dessus du seuil (vaccination obligatoire, Q7).

La concentration en anticorps anti-BALOs est huit fois supérieure au seuil. Elle reste inférieure à celle des anticorps antitétaniques (8 contre 51 µg·mL⁻¹). Cette comparaison porte sur les anticorps mesurés chez les sujets exposés. Les conditions d'exposition aux BALOs et de vaccination diffèrent, ce qui empêche de comparer directement le pouvoir immunogène des deux antigènes.

La présence d'anticorps spécifiques montre que les personnes exposées peuvent développer une réponse immunitaire humorale contre les BALOs. **Les BALOs sont donc immunogènes chez l'humain.** La réponse observée est moins marquée que la réponse antitétanique.

Des anticorps préexistants pourraient limiter l'action de BALOs administrées à des personnes déjà sensibilisées.

### Q10
#### Solution
En s'appuyant sur l'ensemble des résultats :

- **Atouts.** *B. bacteriovorus* exerce une prédation sur les six souches à Gram négatif testées (facteurs de diminution de 2 à 5,6). Ce mécanisme diffère de celui des antibiotiques, ce qui permet d'envisager un intérêt contre des souches résistantes. Le sujet ne précise pas la sensibilité aux antibiotiques des souches testées.
- **Limites.** *S. aureus* résiste à la prédation directe (Q3). Les anticorps anti-BALOs détectés en Q9 pourraient limiter l'action des BALOs chez les personnes déjà sensibilisées. Le dosage ne démontre toutefois pas leur neutralisation. Des études cliniques chez l'humain restent nécessaires.

Les BALOs pourraient donc constituer une **alternative partielle** aux antibiotiques pour certaines infections à bactéries à Gram négatif. La dégradation des biofilms par leurs sécrétions (document 5) relève d'une autre application possible, la désinfection du matériel médical.

## 2. Activité antibactérienne des BALOs par action indirecte

### Q11
#### Solution
Le document 5 compare la quantité de biofilm de *S. aureus* (mesurée par coloration au cristal violet, absorbance à 560 nm) après 24 h de contact avec :

- le **milieu standard**, qui sert de référence (100 % du biofilm témoin),
- le **surnageant** de culture de *B. bacteriovorus*, avec lequel il reste environ **12 %** de la quantité mesurée chez le témoin, soit une diminution d'environ **88 %**.

Le surnageant est dépourvu de bactéries. La diminution observée s'explique donc par une action indirecte des molécules sécrétées par *B. bacteriovorus*.

$$\boxed{\text{Les molécules sécrétées par \textit{B. bacteriovorus} dégradent le biofilm de \textit{S. aureus}.}}$$

### Q12
#### Solution
Comparaison des procédures opératoires des documents 2 et 5 :

- **Document 2.** La courbe d'atténuance à 600 nm suit pendant 10 h la croissance de *S. aureus* en suspension (forme planctonique). La croissance est comparable en présence de *B. bacteriovorus* vivant et dans la culture témoin sans prédateur.
- **Document 5.** La coloration au cristal violet, mesurée à 560 nm après 24 h, renseigne sur la quantité de biofilm préformé de *S. aureus* qui subsiste. Elle est fortement diminuée avec le surnageant sans bactéries par rapport au milieu standard.

Le document 2 ne met en évidence **aucune prédation directe** sur *S. aureus*. Le document 5 révèle une **action indirecte** des molécules sécrétées par *B. bacteriovorus* sur le biofilm de *S. aureus*. La baisse de la quantité de biofilm ne prouve pas que les bactéries qui le composent ont été tuées.

### Q13
#### Solution
La procédure repose sur deux témoins :

- **témoin positif — protéinase K** : enzyme de référence qui hydrolyse les protéines du lait. Une **zone claire** (disparition du trouble) est observée à son dépôt : la gélose au lait révèle bien l'activité protéasique quand elle est présente, et l'incubation (24 h à 37 °C) permet sa manifestation. Le système de détection fonctionne.
- **témoin négatif — extrait sans protéase** : **aucune zone claire** n'apparaît : le simple dépôt d'un extrait ou l'incubation ne suffisent pas à faire disparaître le trouble ; la disparition locale du trouble n'est donc pas un artefact.

Les deux témoins donnent le résultat attendu (zone claire avec la protéase de référence, absence de zone sans protéase). La procédure est donc **validée** : sur cette gélose, une zone claire au niveau d'un dépôt signe de manière fiable une **activité protéasique** de l'extrait déposé, et l'absence de zone indique qu'aucune activité n'est décelable dans les conditions du test.

### Q14
#### Solution
Sur la gélose au lait (document 6), l'activité protéasique se traduit par une **zone claire** (disparition locale du trouble) autour du dépôt :

- **fraction protéique 1** : une zone claire nette apparaît autour du dépôt → ses protéines **hydrolysent les protéines du lait** : la fraction 1 possède une **activité protéasique** ;
- **fraction protéique 2**. Une zone de disparition du trouble est également visible à gauche, comme pour le témoin positif et à la différence du témoin négatif à droite. La fraction 2 hydrolyse donc aussi les protéines du lait.

**Les deux fractions possèdent une activité protéasique sur les protéines du lait.**

### Q15
#### Solution
Les biofilms sont attachés aux surfaces par une **matrice polymérique extracellulaire** composée notamment de **protéines** et de glucides (introduction de la section 2.2). Or les deux fractions hydrolysent des protéines (activité protéasique, Q14 : dégradation des protéines du lait sur gélose).

**Hypothèse.** Les protéases des deux fractions pourraient hydrolyser les protéines de la matrice extracellulaire, fragiliser celle-ci et favoriser le détachement du biofilm. Cette hypothèse est compatible avec la diminution observée au document 5, qui porte sur le surnageant entier. L'effet de chaque fraction isolée sur le biofilm reste à vérifier.

### Q16
#### Solution
**Équation aux grandeurs** (donnée du document 7) :

$$v_i = \frac{\Delta A}{\Delta t} \times \frac{1}{\varepsilon_{\text{PNA à 405 nm}} \times l}$$

où $\Delta A / \Delta t$ est le coefficient directeur de la droite de régression $A = f(t)$ à 405 nm (en s⁻¹), $\varepsilon_{\text{PNA à 405 nm}} = 1100$ L·mol⁻¹·cm⁻¹ le coefficient d'extinction molaire du PNA et $l = 1$ cm la longueur de cuve.

**Équation aux unités.**

$$\left[\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}\right] = \left[\text{s}^{-1}\right] \times \frac{1}{\left[\text{L}\cdot\text{mol}^{-1}\cdot\text{cm}^{-1}\right] \times \left[\text{cm}\right]}$$

**Équation aux valeurs numériques.** La droite tracée sur la partie initiale de la courbe du document 7c a pour équation $y=0{,}0083x$. L'abscisse est le temps en secondes et l'ordonnée l'absorbance. La pente vaut donc $p_1=0{,}0083\ \mathrm{s}^{-1}$.

$$
\begin{aligned}
v_{i,1} &= \frac{0{,}0083}{1100 \times 1}\ \mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{s}^{-1}\\
        &\approx 7{,}545\cdot 10^{-6}\ \mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{s}^{-1}.
\end{aligned}
$$

$$\boxed{v_{i,1}\approx 7{,}5\cdot 10^{-6}\ \mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{s}^{-1}}$$

### Q17
#### Solution
Le document 6 montre que **les deux fractions** hydrolysent les protéines du lait. Pour les départager, on compare leurs vitesses initiales sur le même substrat, le L-BAPNA (document 7).

La vitesse de la fraction 2 vaut $3{,}24\cdot 10^{-6}$ mol·L⁻¹·s⁻¹. Avec la valeur non arrondie de la Q16, on obtient

$$\frac{v_{i,1}}{v_{i,2}} = \frac{0{,}0083/1100}{3{,}24\cdot 10^{-6}} \approx 2{,}3.$$

La fraction 1 hydrolyse donc le L-BAPNA environ **2,3 fois plus vite** que la fraction 2. Si cette différence se retrouve pour les protéines de la matrice (Q15), la fraction 1 devrait fragiliser davantage le biofilm.

**La fraction 1 est la candidate la plus prometteuse.** Les documents ne comparent pas directement l'effet des deux fractions sur le biofilm.

## Partie 2 — Question de synthèse

### Q18
#### Solution
D'après le document 8, l'argumentation peut s'organiser en deux volets.

**Arguments en faveur de la phagothérapie :**

- **Intérêt face à l'antibiorésistance** : face à l'augmentation des infections à bactéries multirésistantes, les phages — virus naturels des bactéries capables de les infecter et de s'y multiplier jusqu'à les tuer — offrent un mode d'action radicalement différent de celui des antibiotiques ; l'intérêt pour eux se renouvelle.
- **Rapidité** : une seule dose peut suffire à détruire une colonie de bactéries.
- **Innocuité et efficacité.** Le Sénat (2021) présente la disparition des phages avec leurs bactéries cibles comme un avantage théorique. La note de 2012 rapporte des résultats précliniques encourageants et trois essais contrôlés chez l'humain dans lesquels les traitements ont été jugés efficaces et sans danger. Ces résultats limités ne garantissent pas l'absence d'effets indésirables chez tous les patients.
- **Ciblage** : les phages ne s'attaquent qu'aux bactéries-cibles et ne modifient pas l'ensemble du microbiome du patient, contrairement aux antibiotiques à large spectre.

**Arguments en défaveur :**

- **Spécificité contraignante** : les phages sont très spécifiques de leur bactérie-cible ; il faut un diagnostic précis, un cocktail préparé à l'avance ou une approche « sur-mesure » qui prend plusieurs semaines pour isoler et préparer le phage actif contre la bactérie du patient.
- **Contraintes réglementaires.** D'après la note de 2012, les procédures européennes d'autorisation de mise sur le marché (AMM), longues et coûteuses, s'adaptaient mal aux préparations sur mesure et aux mises à jour régulières des cocktails de phages.
- **Obstacle économique.** La note de 2012 relève des difficultés de financement des essais liées au manque d'investissement des grands industriels pharmaceutiques.
- **Concurrence historique des antibiotiques** : plus faciles d'emploi, moins coûteux et à large spectre, les antibiotiques avaient supplanté les phages.

**Conclusion.** La phagothérapie représente une piste contre certaines infections résistantes aux antibiotiques. Sa spécificité peut préserver le microbiome, mais elle complique le choix du traitement. D'après le LEEM, le dossier d'AMM doit documenter la qualité de la fabrication, la sécurité préclinique et l'efficacité clinique. Il faut donc pouvoir garantir une fabrication reproductible malgré l'adaptation des préparations et poursuivre les essais pour préciser le rapport bénéfice-risque.

## Bilan

- **Prédation directe (Q1–Q6)** : *B. bacteriovorus* est un parasite endobiotique (périplasme de la proie, lyse) ; *S. aureus* (Gram +) lui résiste (croissance comparable) alors que toutes les Gram négatif testées sont prédatées : facteur de diminution d'environ 2 pour les cinq *Yersinia*/*Salmonella* et de **5,6 pour *A. baumannii*** en Q4. Ces résultats suggèrent une prédation préférentielle des bactéries à Gram négatif.
- **Immunogénicité (Q7–Q10)**. La vaccination explique vraisemblablement la présence d'anticorps antitétaniques dans les 25 sérums. Les deux cupules de Q8 sont positives. La concentration en anticorps anti-BALOs (8 µg·mL⁻¹) dépasse le seuil de 1 µg·mL⁻¹. Les BALOs sont immunogènes, ce qui pourrait limiter leur utilisation thérapeutique.
- **Action indirecte (Q11–Q17)**. La quantité de biofilm avec le surnageant est inférieure d'environ 88 % à celle du témoin. Les deux fractions hydrolysent les protéines du lait et pourraient dégrader celles de la matrice. La fraction 1 est la plus rapide sur le L-BAPNA ($v_{i,1}\approx 7{,}5\cdot10^{-6}$ mol·L⁻¹·s⁻¹). Son avantage sur le biofilm reste à confirmer.
- **Synthèse (Q18)**. Le ciblage des phages peut préserver le microbiome, mais il impose une bonne adéquation à la bactérie en cause. Les extraits soulignent aussi les difficultés réglementaires et financières.
