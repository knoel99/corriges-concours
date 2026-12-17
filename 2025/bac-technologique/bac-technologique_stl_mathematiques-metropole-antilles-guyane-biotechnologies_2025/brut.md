# Bac technologique STL — Biochimie, Biologie et Biotechnologies — Métropole et Antilles-Guyane 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2099d907b5306332d6f91585ca255c5a6ee25fa5#diff-720c464132af1bae8a612a564ed089d99b720162e8af658235050a719565c58c) |

## Présentation du sujet

Épreuve d'enseignement de spécialité **Biochimie, Biologie et Biotechnologies** du baccalauréat technologique STL, session 2025 (sujet 25-TL3BME1, Métropole et Antilles-Guyane, durée 3 h, calculatrice autorisée). Le fil conducteur est la **bioproduction d'une enzyme dépolluante**, la **mercure-réductase**, qui transforme les ions mercure $\mathrm{Hg}^{2+}$ toxiques en mercure élément $\mathrm{Hg}^{0}$ moins toxique.

Le sujet comporte **17 questions** réparties en deux parties :

- **Partie I — Questionnement scientifique et technologique (Q1 à Q16)**, elle-même en trois temps : le **choix du modèle bactérien** de production (comparaison des types trophiques et des vitesses de croissance de *Cupriavidus metallidurans* et d'*Escherichia coli*, Q1–Q4) ; la **construction d'une souche recombinante** d'*E. coli* (clonage du gène *merA* dans le plasmide pET-28a, sites de restriction, ligation, transformation, sélection sur antibiotique et PCR sur colonie, Q5–Q9) ; la **purification et la caractérisation** de l'enzyme (chromatographie d'affinité, spectrophotométrie du NADPH, cinétique enzymatique, vitesse initiale et $v_{\max}$, Q10–Q15), puis un **diagramme opérationnel** de bilan (Q16) ;
- **Partie II — Question de synthèse (Q17)** : définition de la bioremédiation et argumentation en faveur d'une approche combinée de type métaremédiation (document 8).

Notions mobilisées : types trophiques, croissance bactérienne en milieu non renouvelé (phase exponentielle, taux de croissance, temps de génération), génie génétique (enzymes de restriction, extrémités cohésives, vecteur d'expression, gène de résistance, PCR, électrophorèse), chromatographie d'affinité, loi de Beer-Lambert, vitesse initiale et saturation de l'enzyme.

**Limite de la source** : plusieurs données sont lues sur des graphiques et des schémas (courbe de croissance du document 2, électrophorégramme du document 4, schéma de purification du document 5, cinétique du document 6, courbe $v_i = f(c)$ du document 7). Les valeurs numériques correspondantes sont des **lectures graphiques**, signalées comme telles ; la méthode, elle, est exacte. Les lectures ont été effectuées sur le PDF du sujet.

## Partie I — Questionnement scientifique et technologique

**1. Choix du modèle biologique en vue de la production de l'enzyme mercure-réductase**

### Q1
#### Solution
Une culture est révélée par un milieu **trouble** après incubation (présence de biomasse).

Dans le document 1, pour ***Cupriavidus metallidurans***, seul le **milieu C en anaérobiose** est trouble : la bactérie se développe avec les **nitrates comme source d'énergie**, le **$\mathrm{CO_2}$ comme source de carbone**, en **anaérobiose**, à **30 °C**. La source d'énergie est un composé chimique (chimio-) et la source de carbone est minérale (-autotrophe) :

$$\boxed{\textit{C. metallidurans}\text{ est chimioautotrophe}}$$

Pour ***E. coli***, seul le **milieu B** est trouble (en aérobiose comme en anaérobiose) : la bactérie se développe avec le **glucose comme source d'énergie et de carbone**, à **37 °C**, en aérobiose ou anaérobiose. La source d'énergie est un composé chimique (chimio-) et la source de carbone est organique (-hétérotrophe) :

$$\boxed{\textit{E. coli}\text{ est chimiohétérotrophe}}$$

### Q2
#### Solution
Sur le document 2, $\ln D$ croît de façon **linéaire** (croissance exponentielle de $D$) sur la portion rectiligne de la courbe, entre les phases de latence et stationnaire. On lit les bornes suivantes sur le graphique.

$$\boxed{t_{\text{début}} \approx 75\ \text{min} \qquad \text{à} \qquad t_{\text{fin}} \approx 135\ \text{min}}$$

De 60 à 75 min, $\ln D$ augmente d'environ $0{,}25$. De 75 à 135 min, il augmente régulièrement de $0{,}45$ toutes les 15 min. Après 135 min, la croissance ralentit.

### Q3
#### Solution
Le taux de croissance exponentiel se lit sur la pente de la partie rectiligne, avec deux points pris sur cette droite, $(t_1 = 75\ \text{min}\,;\ \ln D_1 = -0{,}45)$ et $(t_2 = 135\ \text{min}\,;\ \ln D_2 = 1{,}35)$ :

$$
\begin{aligned}
\mu_{\text{expo}} &= \frac{\ln D_2 - \ln D_1}{t_2 - t_1} \\
&\approx \frac{1{,}35 - (-0{,}45)}{135 - 75}\ \text{min}^{-1} \\
&= 0{,}030\ \text{min}^{-1}
\end{aligned}
$$

Le temps de génération est alors :

$$
\begin{aligned}
G &= \frac{\ln 2}{\mu_{\text{expo}}} \\
&\approx \frac{\ln 2}{0{,}030}\ \text{min} \\
&\approx 23{,}1\ \text{min}
\end{aligned}
$$

$$\boxed{G \approx 23\ \text{min}}$$

Pour *C. metallidurans*, le temps de génération vaut $(128 \pm 12)\ \text{h}$, soit $(7\,680 \pm 720)\ \text{min}$. En prenant la valeur centrale, on obtient

$$\frac{G_{\textit{C. metallidurans}}}{G_{\textit{E. coli}}} \approx \frac{7\,680}{23{,}1} \approx 3{,}3\times 10^{2}.$$

Le temps de génération d'*E. coli* est environ **330 fois plus court** : *E. coli* se divise beaucoup plus rapidement que *C. metallidurans*.

### Q4
#### Solution
Un modèle optimal de production doit être chimiohétérotrophe, à croissance rapide, à forte production de biomasse et à rendement élevé. Comparée à *C. metallidurans*, *E. coli* présente deux atouts décisifs :

- elle est **chimiohétérotrophe** (Q1) : sa culture est facilitée (le glucose fournit à la fois l'énergie et le carbone, et la croissance est possible avec ou sans dioxygène) ; *C. metallidurans*, chimioautotrophe et anaérobie dans les conditions testées, est bien plus contraignante à cultiver ;
- sa **croissance est très rapide** ($G \approx 23\ \text{min}$ contre $128\ \text{h}$, soit $\approx 330$ fois plus vite, Q3).

La croissance rapide d'*E. coli* favorise l'accumulation de biomasse. Les documents 1 et 2 ne permettent toutefois de comparer ni la biomasse finale ni le rendement de production de l'enzyme.

**La facilité de culture et la rapidité de croissance justifient le choix d'*E. coli*.** L'introduction du gène *merA* vise à lui faire produire la mercure-réductase.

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
    ┌───────────── EcoRI ──────────────┐
    └──────────── pET-28a ─────────────┘

(2) Plasmide recombinant, insert merA en sens DIRECT
    ┌─── EcoRI ──[ merA → ]── EcoRI ───┐
    └──────────── pET-28a ─────────────┘

(3) Plasmide recombinant, insert merA en sens INVERSE
    ┌─── EcoRI ──[ ← merA ]── EcoRI ───┐
    └──────────── pET-28a ─────────────┘
```

Comme les deux extrémités d'EcoRI sont identiques, rien n'impose l'orientation de l'insert ni n'empêche le vecteur de se refermer sans lui : d'où **au moins trois plasmides** (vecteur vide, recombinant sens, recombinant antisens).

*2.2. Transformation d'E. coli et sélection des bactéries recombinantes*

### Q7
#### Solution
*E. coli* est **naturellement sensible à la kanamycine**, tandis que le plasmide pET-28a porte le gène **$\mathrm{Kan^{R}}$ de résistance à la kanamycine** (document 3).

Sur le milieu supplémenté en kanamycine, les bactéries ayant **reçu le plasmide** peuvent se multiplier. Les bactéries non transformées, restées sensibles, ne forment pas de colonies.

**La kanamycine sélectionne donc les bactéries ayant reçu un plasmide**.

### Q8
#### Solution
La PCR sur colonie utilise les amorces *merA*-F et *merA*-R. Le document 4 indique que l'amplicon attendu mesure **741 pb**.

- **Piste 5 (témoin sans suspension bactérienne)**. Aucune bande n'est visible. Le témoin ne révèle donc aucune contamination détectable du mélange.
- **Pistes 1 et 3**. La bande proche du repère de 750 pb est compatible avec les 741 pb attendues. On en déduit la **présence du plasmide recombinant** dans les colonies 1 et 3.
- **Pistes 2 et 4**. Aucune bande n'est visible. Le plasmide recombinant est **présumé absent** des colonies 2 et 4, sous réserve que l'amplification ait bien fonctionné pour chacune.

Les deux amorces ciblent une région interne de *merA*. La présence de la bande ne renseigne donc ni sur l'orientation de l'insert ni sur la production de l'enzyme.

### Q9
#### Solution
La kanamycine sélectionne toute bactérie portant un plasmide $\mathrm{Kan^{R}}$, **recombinant ou non** (Q7). Or, à l'issue de la ligation, le **vecteur peut s'être refermé sans l'insert** (plasmide (1) de la Q6) : il conserve son gène $\mathrm{Kan^{R}}$ mais **ne contient pas *merA***.

Les bactéries ayant reçu ce **plasmide vide recircularisé** sont donc résistantes à la kanamycine (elles se développent sur le milieu sélectif), mais la PCR sur colonie, qui cible *merA*, **ne donne aucun amplicon de 741 pb** : aucune bande caractéristique n'apparaît sur l'électrophorégramme. Cela peut expliquer les résultats observés pour les colonies 2 et 4.

**3. Purification et caractérisation de l'enzyme produite par *E. coli***

### Q10
#### Solution
La chromatographie d'affinité repose sur la liaison **spécifique** entre la mercure-réductase et des **fragments d'anticorps immobilisés** dirigés contre elle. Le surnageant de lyse (mercure-réductase + protéines contaminantes) est déposé en haut de la colonne. Les trois étapes (document 5) :

- **Étape 1 — fixation (percolation du surnageant)** : la mercure-réductase se **lie spécifiquement** aux anticorps immobilisés ; les contaminants, sans affinité, traversent la colonne sans être retenus.
  *Fraction A recueillie : les protéines contaminantes (sans la mercure-réductase).*
- **Étape 2 — lavage** : un tampon rince la colonne et entraîne les contaminants restés **non spécifiquement** retenus, sans décrocher l'enzyme encore fixée aux anticorps.
  *Fraction B recueillie : les contaminants résiduels (toujours sans la mercure-réductase).*
- **Étape 3 — élution** : l'ajout d'un **compétiteur** (molécule entrant en compétition pour le site de l'anticorps) **déplace la mercure-réductase**, qui est décrochée et sort de la colonne.
  *La fraction C contient la mercure-réductase purifiée. Le document 5 ne représente que l'enzyme dans cette fraction.*

**À l'issue de l'étape 3, l'enzyme d'intérêt est obtenue purifiée, séparée des contaminants éliminés aux étapes 1 et 2.**

### Q11
#### Solution
Sur les spectres d'absorption (document 6), à **340 nm**, seul le **NADPH** absorbe ; le **NADP⁺ n'absorbe pas** à cette longueur d'onde. À **260 nm**, en revanche, **NADPH et NADP⁺ absorbent tous deux** fortement.

La réaction suivie consomme le NADPH et produit le NADP⁺. À 340 nm, la variation d'absorbance traduit donc **uniquement la disparition du NADPH**, ce qui permet de suivre spécifiquement la réaction. À 260 nm, l'absorbance cumulerait les contributions des deux formes, dont la somme varie peu : le suivi de la consommation du NADPH serait donc moins sensible et moins spécifique.

**On travaille à 340 nm car seul le NADPH y absorbe : la mesure y est spécifique de sa consommation.**

### Q12
#### Solution
La réaction catalysée est :

$$\mathrm{Hg}^{2+} + \mathrm{NADPH} \rightarrow \mathrm{Hg}^{0} + \mathrm{NADP}^{+} + \mathrm{H}^{+}$$

Le **NADPH est un réactif** : il est oxydé en NADP⁺ au cours de la réaction. Sa concentration **diminue** donc au cours du temps (courbe décroissante du document 6, de $0{,}25$ vers $0\ \mathrm{mmol}\cdot\mathrm{L}^{-1}$).

D'après la loi de Beer-Lambert, l'absorbance à 340 nm est proportionnelle à $c(\mathrm{NADPH})$ (seul absorbant, Q11) : puisque $c(\mathrm{NADPH})$ diminue, **l'absorbance à 340 nm diminue elle aussi** au cours du temps. Les deux grandeurs décroissent, en accord avec la consommation du NADPH par l'enzyme.

### Q13
#### Solution
Sur le graphique du document 6, les trois premières demi-minutes donnent des baisses presque égales de la concentration en NADPH, d'environ $0{,}055$, $0{,}055$ et $0{,}060\ \mathrm{mmol}\cdot\mathrm{L}^{-1}$. Entre 1,5 et 2 min, la concentration passe de $0{,}08$ à environ $0{,}05\ \mathrm{mmol}\cdot\mathrm{L}^{-1}$. La pente devient alors moins forte. La période initiale correspond à la première portion, pratiquement rectiligne.

$$\boxed{\Delta t_{\text{initiale}} \approx 1{,}5\ \text{min}}$$

### Q14
#### Solution
**Équation aux grandeurs** (document 6) :

$$v_i = \left| \frac{\Delta c}{\Delta t} \right|$$

**Équation aux unités** :

$$
\begin{aligned}
{[v_i]} &= \frac{\mathrm{mmol}\cdot\mathrm{L}^{-1}}{\mathrm{min}} \\
&= \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}
\end{aligned}
$$

**Équation aux valeurs numériques** : sur la période initiale (Q13), entre $(t_1 = 0\ \text{min}\,;\ c_1 \approx 0{,}25\ \mathrm{mmol}\cdot\mathrm{L}^{-1})$ et $(t_2 = 1{,}5\ \text{min}\,;\ c_2 \approx 0{,}08\ \mathrm{mmol}\cdot\mathrm{L}^{-1})$ :

$$
\begin{aligned}
v_i &\approx \left|\frac{0{,}08 - 0{,}25}{1{,}5 - 0}\right|\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1} \\
&= \frac{0{,}17}{1{,}5}\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}
\end{aligned}
$$

$$\boxed{v_i \approx 0{,}113\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}}$$

### Q15
#### Solution
Sur le document 7, la vitesse initiale $v_i$ croît avec $c(\mathrm{Hg}^{2+})$ puis atteint un **palier** : ce palier correspond à la vitesse initiale maximale $v_{\max}$ de l'enzyme (tous les sites actifs saturés). La lecture de l'ordonnée du palier donne :

$$\boxed{v_{\max} \approx 0{,}165\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}}$$

Comparaison avec l'enzyme extraite de *C. metallidurans* ($v_{\max} = 0{,}134\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}$, déterminée dans les mêmes conditions) :

$$0{,}165\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1} > 0{,}134\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}$$

La vitesse initiale maximale de l'extrait d'*E. coli* dépasse celle de l'extrait de *C. metallidurans* d'environ $23\,\%$, car $(0{,}165-0{,}134)/0{,}134 \approx 0{,}23$. **La mercure-réductase recombinante est fonctionnelle et la préparation recombinante est plus active dans les conditions de l'essai.**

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
   Vitesse initiale ≈ 0,113 mmol·L⁻¹·min⁻¹
   Vitesse initiale maximale ≈ 0,165 mmol·L⁻¹·min⁻¹
        │
        ▼
   MERCURE-RÉDUCTASE RECOMBINANTE FONCTIONNELLE ET FACILE À PRODUIRE
```

## Partie II — Question de synthèse

### Q17
#### Solution
**Définition.** La **bioremédiation** est l'utilisation d'organismes vivants — bactéries, champignons ou plantes — pour **dégrader, extraire, immobiliser ou transformer des polluants** afin de dépolluer un milieu contaminé (sol ou eau). Appliquée aux métaux lourds, elle vise à en diminuer la quantité ou la toxicité.

**Argumentation en faveur d'une approche combinée (métaremédiation).** Le document 8 présente plusieurs exemples de coopération entre organismes et de valorisation des métaux extraits.

La **phytoremédiation** et la **mycoremédiation assistées** associent des plantes, qui fixent ou extraient les métaux lourds par leurs racines et les accumulent dans leurs feuilles, et des **champignons mycorhiziens**, qui apportent aux plantes l'eau et les nutriments nécessaires à leur survie en terre contaminée. Cette association a permis d'approcher 50 % d'élimination de certains métaux en six mois. L'accumulation foliaire comporte cependant un **risque écologique** : les métaux stockés dans les feuilles peuvent repasser dans la chaîne alimentaire (faune herbivore, puis l'être humain).

La **valorisation** étudiée par C. Grison donne un intérêt à la récolte des feuilles chargées en métaux. Les récolter avant qu'elles ne soient consommées limite le transfert des métaux aux herbivores. Réduites en poudre, ces feuilles servent de catalyseurs pour la synthèse de molécules d'intérêt. Cette **éco-catalyse** transforme un polluant en ressource dans une logique d'économie circulaire. C'est un atout pour la durée du projet, alors que les méthodes conventionnelles coûtent souvent plusieurs millions d'euros.

La **métaremédiation** combine **plantes, champignons et bactéries**. Les plantes adaptées au milieu contaminé influencent le **microbiome de la rhizosphère**, la zone du sol proche des racines. Les champignons facilitent la nutrition des plantes qui extraient les métaux. Certaines bactéries peuvent aussi transformer ces métaux, comme l'illustre la réduction de $\mathrm{Hg}^{2+}$ en $\mathrm{Hg}^{0}$ étudiée en partie I. L'élément mercure est conservé. Pour les polluants constitués de molécules complexes, le document 8 suggère que l'action conjointe des trois partenaires peut accélérer leur dégradation.

**Conclusion.** La métaremédiation est prometteuse parce que les organismes se complètent et que leurs interactions peuvent renforcer la dépollution. **Il faut donc évaluer l'efficacité de l'association sur le site contaminé.** Dans le cas des métaux, cette approche peut se prolonger par la valorisation des feuilles récoltées.

## Bilan

- **Choix du modèle (Q1–Q4)** : *C. metallidurans* est chimioautotrophe (nitrates, $\mathrm{CO_2}$, anaérobiose, 30 °C) ; *E. coli* est chimiohétérotrophe (glucose, 37 °C). *E. coli* a un temps de génération $G \approx 23\ \text{min}$ contre $128\ \text{h}$ ($\approx 330$ fois plus rapide) : plus facile à cultiver, à croissance plus rapide → bonne candidate, à condition de la rendre recombinante.
- **Clonage (Q5–Q9)** : les sites EcoRI ajoutés aux bornes de *merA* (sans site EcoRI interne) donnent des extrémités cohésives compatibles avec pET-28a → insertion par ligation. La ligation peut produire au moins trois plasmides (vide, insert sens, insert antisens). La kanamycine sélectionne les bactéries ayant reçu un plasmide portant $\mathrm{Kan^{R}}$ ; la PCR sur colonie (amplicon 741 pb) distingue les recombinants : colonies 1 et 3 positives, 2 et 4 négatives (résultat compatible avec un vecteur vide).
- **Purification et caractérisation (Q10–Q15)** : chromatographie d'affinité (fixation spécifique, lavage, élution par compétiteur) → enzyme purifiée. Suivi à 340 nm car seul le NADPH y absorbe ; $c(\mathrm{NADPH})$ et absorbance diminuent (NADPH consommé). Période initiale $\approx 1{,}5\ \text{min}$ ; $v_i \approx 0{,}113\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}$ ; $v_{\max} \approx 0{,}165\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}$. Dans les conditions de l'essai, la préparation recombinante est plus active que la préparation native.
- **Synthèse (Q17)** : la bioremédiation emploie des êtres vivants pour dépolluer ; la métaremédiation combine plantes, champignons et bactéries pour associer leurs effets sur les polluants. Son efficacité dépend du milieu et des organismes associés.
- **Limites** : les valeurs tirées des documents 2, 4, 6 et 7 sont des lectures graphiques (temps de la phase exponentielle, $\mu$, $G$, nombre et position des bandes, période initiale, $v_i$, $v_{\max}$).
