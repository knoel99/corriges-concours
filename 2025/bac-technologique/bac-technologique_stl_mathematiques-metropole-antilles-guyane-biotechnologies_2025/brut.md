# Bac technologique STL — Mathématiques — Métropole — Antilles-Guyane Biotechnologies 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · Claude Opus 5.5 Max standard

## Présentation du sujet

Épreuve d'enseignement de spécialité **Biochimie, Biologie et Biotechnologies** du baccalauréat technologique STL, session 2025 (sujet 25-TL3BME1, Métropole et Antilles-Guyane, durée 3 h, calculatrice autorisée). Le fil conducteur est la **bioproduction d'une enzyme dépolluante**, la **mercure-réductase**, qui transforme les ions mercure $\mathrm{Hg}^{2+}$ toxiques en mercure élément $\mathrm{Hg}^{0}$ moins toxique.

Le sujet comporte **17 questions** réparties en deux parties :

- **Partie I — Questionnement scientifique et technologique (Q1 à Q16)**, elle-même en trois temps : le **choix du modèle bactérien** de production (comparaison des types trophiques et des vitesses de croissance de *Cupriavidus metallidurans* et d'*Escherichia coli*, Q1–Q4) ; la **construction d'une souche recombinante** d'*E. coli* (clonage du gène *merA* dans le plasmide pET-28a, sites de restriction, ligation, transformation, sélection sur antibiotique et PCR sur colonie, Q5–Q9) ; la **purification et la caractérisation** de l'enzyme (chromatographie d'affinité, spectrophotométrie du NADPH, cinétique enzymatique, vitesse initiale et $v_{\max}$, Q10–Q15), puis un **diagramme opérationnel** de bilan (Q16) ;
- **Partie II — Question de synthèse (Q17)** : définition de la bioremédiation et argumentation en faveur d'une approche combinée de type métaremédiation (document 8).

Notions mobilisées : types trophiques, croissance bactérienne en milieu non renouvelé (phase exponentielle, taux de croissance, temps de génération), génie génétique (enzymes de restriction, extrémités cohésives, vecteur d'expression, gène de résistance, PCR, électrophorèse), chromatographie d'affinité, loi de Beer-Lambert, cinétique enzymatique de Michaelis-Menten.

**Limite de la source** : plusieurs données sont lues sur des graphiques et des schémas (courbe de croissance du document 2, électrophorégramme du document 4, schéma de purification du document 5, cinétique du document 6, courbe $v_i = f(c)$ du document 7). Les valeurs numériques correspondantes sont des **lectures graphiques**, signalées comme telles ; la méthode, elle, est exacte. Les lectures ont été effectuées sur le PDF du sujet.

## Partie I — Questionnement scientifique et technologique

**1. Choix du modèle biologique en vue de la production de l'enzyme mercure-réductase**

### Q1
#### Solution
Une culture est révélée par un milieu **trouble** après incubation (présence de biomasse).

Pour ***Cupriavidus metallidurans***, seul le **milieu C en anaérobiose** est trouble : la bactérie se développe avec les **nitrates comme source d'énergie**, le **$\mathrm{CO_2}$ comme source de carbone**, en **anaérobiose**, à **30 °C**. La source d'énergie est un composé chimique (chimio-) et la source de carbone est minérale (-autotrophe) :

$$\boxed{\text{*C. metallidurans* est chimioautotrophe}}$$

Pour ***E. coli***, seul le **milieu B** est trouble (en aérobiose comme en anaérobiose) : la bactérie se développe avec le **glucose comme source d'énergie et de carbone**, à **37 °C**, en aérobiose ou anaérobiose. La source d'énergie est un composé chimique (chimio-) et la source de carbone est organique (-hétérotrophe) :

$$\boxed{\text{*E. coli* est chimiohétérotrophe}}$$

### Q2
#### Solution
Sur le document 2, $\ln D$ croît de façon **linéaire** (croissance exponentielle de $D$) sur la portion rectiligne de la courbe, entre les phases de latence et stationnaire. Cette portion s'étend d'environ :

$$\boxed{t_{\text{début}} \approx 60\ \text{min} \qquad \text{à} \qquad t_{\text{fin}} \approx 135\ \text{min}}$$

(Avant 60 min, $\ln D$ reste quasi constant : phase de latence ; après 135 min, la pente diminue puis s'annule : ralentissement puis phase stationnaire.)

### Q3
#### Solution
Le taux de croissance exponentiel se lit sur la pente de la partie rectiligne, avec deux points pris sur cette droite, $(t_1 = 75\ \text{min}\,;\ \ln D_1 = -0{,}45)$ et $(t_2 = 135\ \text{min}\,;\ \ln D_2 = 1{,}35)$ :

$$\mu_{\text{expo}} = \frac{\ln D_2 - \ln D_1}{t_2 - t_1} = \frac{1{,}35 - (-0{,}45)}{135 - 75} = 0{,}030\ \text{min}^{-1}$$

Le temps de génération est alors :

$$G = \frac{\ln 2}{\mu_{\text{expo}}} = \frac{0{,}693}{0{,}030} \approx 23\ \text{min}$$

$$\boxed{G \approx 23\ \text{min}}$$

Comparaison avec *C. metallidurans*, dont $G = 128 \pm 12\ \text{h} = 7680\ \text{min}$ :

$$\frac{G_{\text{*C. metallidurans*}}}{G_{\text{*E. coli*}}} = \frac{7680}{23} \approx 3{,}3\times 10^{2}$$

Le temps de génération d'*E. coli* est environ **330 fois plus court** : *E. coli* se divise beaucoup plus rapidement que *C. metallidurans*.

### Q4
#### Solution
Un modèle optimal de production doit être chimiohétérotrophe, à croissance rapide, à forte production de biomasse et à rendement élevé. Comparée à *C. metallidurans*, *E. coli* présente trois atouts décisifs :

- elle est **chimiohétérotrophe** (Q1) : sa culture est facilitée (une seule source organique, le glucose, sert d'énergie et de carbone ; pas besoin de nitrates ni de $\mathrm{CO_2}$, croissance possible en aérobiose) ; *C. metallidurans*, chimioautotrophe et anaérobie dans les conditions testées, est bien plus contraignante à cultiver ;
- sa **croissance est très rapide** ($G \approx 23\ \text{min}$ contre $128\ \text{h}$, soit $\approx 330$ fois plus vite, Q3) ;
- cette croissance rapide permet une **production de biomasse importante** en peu de temps.

*E. coli* satisfait donc les critères de facilité de culture, de rapidité et de biomasse. Elle ne produit toutefois pas naturellement la mercure-réductase : il faut la rendre **recombinante** en lui introduisant le gène *merA* pour obtenir un rendement de production élevé de l'enzyme. **Le choix d'*E. coli* comme souche à modifier est donc justifié.**

**2. Mise au point d'une souche recombinante d'*E. coli* productrice de mercure-réductase**

*2.1. Construction du plasmide recombinant*

### Q5
#### Solution
L'enzyme de restriction EcoRI reconnaît et coupe la séquence palindromique GAATTC en produisant des **extrémités cohésives** (bouts collants) complémentaires. Le plasmide pET-28a possède **un site EcoRI unique** dans son site de clonage multiple (document 3), et le gène *merA* **ne contient pas de site EcoRI interne**.

En ajoutant par PCR un site EcoRI **de part et d'autre** de *merA* :

- la digestion de l'amplicon par EcoRI génère deux **extrémités cohésives** aux bornes du gène, **sans couper à l'intérieur** du gène (aucun site interne) ;
- ces extrémités sont **complémentaires** de celles produites par EcoRI sur le plasmide ouvert ;
- lors de la ligation, les extrémités cohésives du gène et du plasmide s'**apparient**, puis la ligase soude les brins.

**L'ajout des deux sites EcoRI rend donc l'amplicon insérable dans le site EcoRI de pET-28a, condition nécessaire à l'obtention du plasmide recombinant.**

### Q6
#### Solution
Après digestion par EcoRI, le plasmide linéarisé et l'amplicon portent tous deux, à leurs deux extrémités, la **même** extrémité cohésive EcoRI. Toutes ces extrémités étant compatibles entre elles, la ligation peut recombiner les fragments de plusieurs façons. On obtient au moins trois plasmides circulaires différents :

```text
(1) Plasmide refermé sur lui-même, SANS insert
    [pET-28a] ---EcoRI~EcoRI--- (religation des deux extrémités du vecteur)

(2) Plasmide recombinant, insert merA en sens DIRECT
    [pET-28a]--EcoRI-->[ merA ]-->EcoRI--[pET-28a]

(3) Plasmide recombinant, insert merA en sens INVERSE
    [pET-28a]--EcoRI-->[ Arem ]-->EcoRI--[pET-28a]
    (le gène est inséré à l'envers)
```

Comme les deux extrémités d'EcoRI sont identiques, rien n'impose l'orientation de l'insert ni n'empêche le vecteur de se refermer sans lui : d'où **au moins trois plasmides** (vecteur vide, recombinant sens, recombinant antisens).

*2.2. Transformation d'E. coli et sélection des bactéries recombinantes*

### Q7
#### Solution
*E. coli* est **naturellement sensible à la kanamycine**, tandis que le plasmide pET-28a porte le gène **$\mathrm{Kan^{R}}$ de résistance à la kanamycine** (document 3).

Sur un milieu supplémenté en kanamycine, seules survivent et cultivent les bactéries ayant **intégré un plasmide** (qui leur confère la résistance $\mathrm{Kan^{R}}$) ; les bactéries non transformées, restées sensibles, sont éliminées.

**La kanamycine sélectionne donc les bactéries ayant reçu un plasmide**, ce qui élimine d'emblée toutes les cellules non transformées.

### Q8
#### Solution
La PCR sur colonie utilise les amorces *merA*-F et *merA*-R : elle produit un **amplicon de 741 pb uniquement si le gène *merA* est présent**, c'est-à-dire si la colonie contient le **plasmide recombinant**. Après électrophorèse, une bande à 741 pb signe sa présence.

Lecture de l'électrophorégramme (document 4) :

| Dépôt | Bande à ≈ 741 pb ? | Conclusion |
|---|---|---|
| Colonie 1 | oui | plasmide recombinant **présent** |
| Colonie 2 | non | plasmide recombinant **absent** |
| Colonie 3 | oui | plasmide recombinant **présent** |
| Colonie 4 | non | plasmide recombinant **absent** |
| 5 (contrôle) | non | pas de contamination (témoin négatif valide) |

**Les colonies 1 et 3 contiennent le plasmide recombinant ; les colonies 2 et 4 ne le contiennent pas.** L'absence de bande dans le contrôle valide l'expérience.

### Q9
#### Solution
La kanamycine sélectionne toute bactérie portant un plasmide $\mathrm{Kan^{R}}$, **recombinant ou non** (Q7). Or, à l'issue de la ligation, le **vecteur peut s'être refermé sans l'insert** (plasmide (1) de la Q6) : il conserve son gène $\mathrm{Kan^{R}}$ mais **ne contient pas *merA***.

Les bactéries ayant reçu ce **plasmide vide recircularisé** sont donc résistantes à la kanamycine (elles cultivent sur le milieu sélectif), mais la PCR sur colonie, qui cible *merA*, **ne donne aucun amplicon de 741 pb** : aucune bande caractéristique n'apparaît sur l'électrophorégramme (cas des colonies 2 et 4).

**3. Purification et caractérisation de l'enzyme produite par *E. coli***

### Q10
#### Solution
La chromatographie d'affinité repose sur la liaison **spécifique** entre la mercure-réductase et des **fragments d'anticorps immobilisés** dirigés contre elle. Le surnageant de lyse (mercure-réductase + protéines contaminantes) est déposé en haut de la colonne. Les trois étapes (document 5) :

- **Étape 1 — fixation (percolation du surnageant)** : la mercure-réductase se **lie spécifiquement** aux anticorps immobilisés ; les contaminants, sans affinité, traversent la colonne sans être retenus.
  *Fraction A recueillie : les protéines contaminantes (sans la mercure-réductase).*
- **Étape 2 — lavage** : un tampon rince la colonne et entraîne les contaminants restés **non spécifiquement** retenus, sans décrocher l'enzyme encore fixée aux anticorps.
  *Fraction B recueillie : les contaminants résiduels (toujours sans la mercure-réductase).*
- **Étape 3 — élution** : l'ajout d'un **compétiteur** (molécule entrant en compétition pour le site de l'anticorps) **déplace la mercure-réductase**, qui est décrochée et sort de la colonne.
  *Fraction C recueillie : la mercure-réductase purifiée (accompagnée du compétiteur).*

**À l'issue de l'étape 3, l'enzyme d'intérêt est obtenue purifiée, séparée des contaminants éliminés aux étapes 1 et 2.**

### Q11
#### Solution
Sur les spectres d'absorption (document 6), à **340 nm**, seul le **NADPH** absorbe ; le **NADP⁺ n'absorbe pas** à cette longueur d'onde. À **260 nm**, en revanche, **NADPH et NADP⁺ absorbent tous deux** fortement.

La réaction suivie consomme le NADPH et produit le NADP⁺. À 340 nm, la variation d'absorbance traduit donc **uniquement la disparition du NADPH**, ce qui permet de suivre spécifiquement la réaction. À 260 nm, l'absorbance cumulerait les contributions des deux formes, dont la somme varie peu : le signal ne renseignerait pas sur la consommation du NADPH.

**On travaille à 340 nm car seul le NADPH y absorbe : la mesure y est spécifique de sa consommation.**

### Q12
#### Solution
La réaction catalysée est :

$$\mathrm{Hg}^{2+} + \mathrm{NADPH} \rightarrow \mathrm{Hg}^{0} + \mathrm{NADP}^{+} + \mathrm{H}^{+}$$

Le **NADPH est un réactif** : il est oxydé en NADP⁺ au cours de la réaction. Sa concentration **diminue** donc au cours du temps (courbe décroissante du document 6, de $0{,}25$ vers $0\ \text{mmol·L}^{-1}$).

D'après la loi de Beer-Lambert, l'absorbance à 340 nm est proportionnelle à $c(\mathrm{NADPH})$ (seul absorbant, Q11) : puisque $c(\mathrm{NADPH})$ diminue, **l'absorbance à 340 nm diminue elle aussi** au cours du temps. Les deux grandeurs décroissent, en accord avec la consommation du NADPH par l'enzyme.

### Q13
#### Solution
La **période initiale** est la portion de début de cinétique où $c(\mathrm{NADPH})$ décroît de façon **linéaire** (vitesse maximale, substrat non limitant). Sur le document 6, cette portion rectiligne s'étend du début de la réaction jusqu'à son infléchissement, soit une durée d'environ :

$$\boxed{\Delta t_{\text{initiale}} \approx 2\ \text{min}}$$

(Au-delà de 2 min, la courbe s'infléchit : la vitesse diminue.)

### Q14
#### Solution
**Équation aux grandeurs** (document 6) :

$$v_i = \left| \frac{\Delta c}{\Delta t} \right|$$

**Équation aux unités** :

$$[v_i] = \frac{\mathrm{mmol·L}^{-1}}{\mathrm{min}} = \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}$$

**Équation aux valeurs numériques** : sur la période initiale (Q13), entre $(t_1 = 0\ \text{min}\,;\ c_1 = 0{,}25\ \text{mmol·L}^{-1})$ et $(t_2 = 2\ \text{min}\,;\ c_2 = 0{,}08\ \text{mmol·L}^{-1})$ :

$$v_i = \left| \frac{0{,}08 - 0{,}25}{2 - 0} \right| = \frac{0{,}17}{2}$$

$$\boxed{v_i \approx 0{,}085\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}}$$

### Q15
#### Solution
Sur le document 7, la vitesse initiale $v_i$ croît avec $c(\mathrm{Hg}^{2+})$ puis atteint un **palier** : ce palier correspond à la vitesse maximale $v_{\max}$ de l'enzyme (tous les sites actifs saturés). La lecture de l'ordonnée du palier donne :

$$\boxed{v_{\max} \approx 0{,}165\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}}$$

Comparaison avec l'enzyme extraite de *C. metallidurans* ($v_{\max} = 0{,}134\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}$, déterminée dans les mêmes conditions) :

$$0{,}165\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1} > 0{,}134\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}$$

La $v_{\max}$ de la mercure-réductase recombinante produite par *E. coli* est **au moins égale, et même légèrement supérieure**, à celle de l'enzyme native de *C. metallidurans*. **L'enzyme produite par *E. coli* recombinante est donc pleinement fonctionnelle et aussi efficace que l'enzyme d'origine** : la stratégie de bioproduction est validée.

**BILAN**

### Q16
#### Solution
Diagramme opérationnel de la démarche d'obtention d'une mercure-réductase recombinante fonctionnelle :

```text
 ÉTAPE 1 — CHOIX DU MODÈLE
   Comparer C. metallidurans et E. coli (type trophique, croissance)
        │  E. coli : chimiohétérotrophe, G ≈ 23 min
        ▼
 ÉTAPE 2 — CONSTRUCTION DU PLASMIDE RECOMBINANT
   Amplifier merA par PCR avec sites EcoRI de part et d'autre
        │
   Digérer pET-28a et l'amplicon par EcoRI
        │
   Liguer (ligase) → plasmide recombinant (pET-28a + merA)
        ▼
 ÉTAPE 3 — TRANSFORMATION ET SÉLECTION
   Transformer E. coli (choc thermique)
        │
   Sélectionner sur milieu + kanamycine (KanR)
        │
   Vérifier par PCR sur colonie + électrophorèse → colonies recombinantes (1, 3)
        ▼
 ÉTAPE 4 — PRODUCTION
   Cultiver les bactéries recombinantes → production de mercure-réductase
        ▼
 ÉTAPE 5 — PURIFICATION
   Lyse + centrifugation → surnageant
        │
   Chromatographie d'affinité (immunochromatographie) → enzyme purifiée
        ▼
 ÉTAPE 6 — CARACTÉRISATION
   Mesurer l'activité : vi ≈ 0,085 ; vmax ≈ 0,165 mmol·L⁻¹·min⁻¹
        │
        ▼
   MERCURE-RÉDUCTASE RECOMBINANTE FONCTIONNELLE ET FACILE À PRODUIRE
```

## Partie II — Question de synthèse

### Q17
#### Solution
**Définition.** La **bioremédiation** est l'utilisation d'organismes vivants — bactéries, champignons ou plantes — pour **dégrader, extraire, immobiliser ou transformer des polluants** afin de dépolluer un milieu contaminé (sol ou eau). Appliquée aux métaux lourds, elle vise à en diminuer la quantité ou la toxicité, comme la mercure-réductase qui transforme $\mathrm{Hg}^{2+}$ en $\mathrm{Hg}^{0}$ moins toxique.

**Argumentation en faveur d'une approche combinée (métaremédiation).** Le document 8 présente trois stratégies dont les atouts se complètent, mais dont chacune, prise seule, montre des limites.

La **phytoremédiation** et la **mycoremédiation assistées** associent des plantes, qui fixent ou extraient les métaux lourds par leurs racines et les accumulent dans leurs feuilles, et des **champignons mycorhiziens**, qui apportent aux plantes l'eau et les nutriments nécessaires à leur survie en terre contaminée. Cette association a permis d'approcher 50 % d'élimination de certains métaux en six mois. Mais la phytoremédiation seule a un **risque écologique** : les métaux stockés dans les feuilles peuvent repasser dans la chaîne alimentaire (faune herbivore, puis l'être humain).

La **valorisation** (travaux de C. Grison) lève en partie cette limite : les feuilles chargées en métaux sont transformées en catalyseurs par **éco-catalyse**, utilisés pour synthétiser des molécules d'intérêt. Les polluants deviennent une ressource (économie circulaire), ce qui rend la dépollution durable, à l'inverse des méthodes mécaniques et chimiques, très coûteuses (plusieurs millions d'euros) et non durables.

La **métaremédiation** pousse cette logique en combinant **plantes, champignons et bactéries**. Les plantes adaptées aux milieux contaminés modifient profondément le **microbiome de la rhizosphère** ; l'action conjointe des trois types d'organismes entraîne une **dégradation plus rapide et plus efficace** des molécules complexes. Chaque partenaire apporte une fonction : les plantes extraient et concentrent les métaux, les champignons soutiennent les plantes et étendent le réseau racinaire, les bactéries (telle une souche productrice de mercure-réductase) transforment chimiquement les polluants.

**Conclusion.** Parce qu'elle fait travailler ensemble des organismes complémentaires au niveau de l'écosystème entier — comme la dépollution a réellement lieu dans la nature — la métaremédiation **cumule les avantages de chaque approche tout en compensant leurs limites** (lenteur, risque de transfert des métaux, coût). Elle constitue ainsi une stratégie de dépollution des métaux lourds à la fois **plus efficace, plus durable et économiquement valorisable** qu'une approche isolée.

## Bilan

- **Choix du modèle (Q1–Q4)** : *C. metallidurans* est chimioautotrophe (nitrates, $\mathrm{CO_2}$, anaérobiose, 30 °C) ; *E. coli* est chimiohétérotrophe (glucose, 37 °C). *E. coli* a un temps de génération $G \approx 23\ \text{min}$ contre $128\ \text{h}$ ($\approx 330$ fois plus rapide) : plus facile à cultiver, plus rapide, plus productive en biomasse → bonne candidate, à condition de la rendre recombinante.
- **Clonage (Q5–Q9)** : les sites EcoRI ajoutés aux bornes de *merA* (absent de site interne) donnent des extrémités cohésives compatibles avec pET-28a → insertion par ligation. La ligation produit au moins trois plasmides (vide, insert sens, insert antisens). La kanamycine ($\mathrm{Kan^{R}}$) sélectionne les bactéries ayant reçu un plasmide ; la PCR sur colonie (amplicon 741 pb) distingue les recombinants : colonies 1 et 3 positives, 2 et 4 négatives (vecteur vide).
- **Purification et caractérisation (Q10–Q15)** : chromatographie d'affinité (fixation spécifique, lavage, élution par compétiteur) → enzyme purifiée. Suivi à 340 nm car seul le NADPH y absorbe ; $c(\mathrm{NADPH})$ et absorbance diminuent (NADPH consommé). Période initiale $\approx 2\ \text{min}$ ; $v_i \approx 0{,}085\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}$ ; $v_{\max} \approx 0{,}165\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1} > 0{,}134$ → enzyme recombinante aussi efficace que la native.
- **Synthèse (Q17)** : la bioremédiation emploie des êtres vivants pour dépolluer ; la métaremédiation combine plantes, champignons et bactéries pour une dépollution des métaux lourds plus rapide, durable et valorisable.
- **Limites** : les valeurs tirées des documents 2, 4, 6 et 7 sont des lectures graphiques (temps de la phase exponentielle, $\mu$, $G$, nombre et position des bandes, période initiale, $v_i$, $v_{\max}$) ; la revue détaille ces lectures.
