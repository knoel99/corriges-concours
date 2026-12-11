# Bac technologique STL — Mathématiques — Métropole — Antilles-Guyane Biotechnologies 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · Claude Opus 5.5 Max standard

## Présentation du sujet

Épreuve d'enseignement de spécialité **Biochimie, Biologie et Biotechnologies** du baccalauréat technologique STL, session 2025 (25-TL3BME1, durée 3 h, calculatrice autorisée). Le sujet suit une **démarche de bioproduction d'enzyme** : faire fabriquer, par une bactérie facile à cultiver, la **mercure-réductase**, enzyme qui réduit les ions $\mathrm{Hg}^{2+}$ toxiques en mercure $\mathrm{Hg}^{0}$ moins toxique, pour dépolluer l'environnement.

**Découpage (17 questions)** :

- **Partie I (Q1–Q16)** en trois temps — *choix du modèle bactérien* (types trophiques, croissance d'*E. coli* vs *Cupriavidus metallidurans*, Q1–Q4) ; *construction d'une souche recombinante* (clonage de *merA* dans pET-28a, restriction, ligation, transformation, sélection, PCR, Q5–Q9) ; *purification et caractérisation* (chromatographie d'affinité, spectrophotométrie, cinétique enzymatique, Q10–Q15) — puis un *diagramme opérationnel* de bilan (Q16) ;
- **Partie II (Q17)** : définition de la bioremédiation et argumentation en faveur de la métaremédiation.

**Compétences évaluées** et leur poids (page de garde) : C1 analyser un document (2 pts), C2 effectuer des calculs (2 pts), C3 interpréter des données (5 pts), C4 argumenter un choix technique (5 pts), C5 élaborer une synthèse (5 pts), C6 communiquer à l'écrit (1 pt). Beaucoup de points se jouent donc sur **l'argumentation** (Q4, Q5, Q7, Q11, Q12) et la **synthèse** (Q16, Q17), pas seulement sur le calcul.

**Difficulté et gestion du temps** : sujet de difficulté modérée, très guidé par les documents. Les deux seuls calculs (Q3 : temps de génération ; Q14 : vitesse initiale) sont rapides et rapportent des points sûrs — ne pas les manquer. Les questions d'argumentation demandent d'**exploiter explicitement les données** des documents (chiffres, courbes), pas de réciter le cours. Réserver environ 2 h 30 à la partie I et 30 min à la synthèse Q17.

**Questions à ne pas laisser passer** : Q1 (lecture directe du tableau), Q3 et Q14 (calculs courts), Q7 et Q9 (logique de la sélection), Q11–Q12 (spectre et sens d'évolution), Q15 (comparaison de deux $v_{\max}$).

**Limite de la source** : les données chiffrées proviennent de graphiques et de schémas (documents 2, 4, 5, 6, 7) lus sur le PDF ; elles sont signalées comme **lectures graphiques**. La méthode reste exacte ; la revue détaille les incertitudes de lecture.

## Partie I — Questionnement scientifique et technologique

Cette partie suit toute la chaîne de la bioproduction. **Rappels de cours.** *Types trophiques* : on les nomme en croisant la **source d'énergie** (lumière → *photo-* ; composé chimique → *chimio-*) et la **source de carbone** (minérale, $\mathrm{CO_2}$ → *-autotrophe* ; organique → *-hétérotrophe*). *Croissance bactérienne en milieu non renouvelé* : phases de latence, exponentielle (ou de croissance), stationnaire et de déclin ; en phase exponentielle, $\ln D$ croît linéairement avec le temps.

**1. Choix du modèle biologique**

### Q1
> [!INDICATION]
> Un milieu **trouble** après incubation signale une croissance (biomasse formée) ; un milieu **limpide** signale l'absence de croissance. Repérer, pour chaque bactérie, le(s) seul(s) milieu/condition troubles.

> [!INDICATION]
> Lire alors, dans ce milieu, la source d'énergie et la source de carbone, puis les croiser avec le tableau des types trophiques (document 1, bas de page).

#### Solution
Pour ***C. metallidurans***, seul le **milieu C en anaérobiose** est trouble : source d'énergie = **nitrates** (composé chimique → chimio-), source de carbone = **$\mathrm{CO_2}$** (minérale → -autotrophe), à **30 °C en anaérobiose**.

$$\boxed{\text{*C. metallidurans* : chimioautotrophe}}$$

Pour ***E. coli***, seul le **milieu B** est trouble (aérobiose et anaérobiose) : source d'énergie et de carbone = **glucose** (chimique et organique), à **37 °C**.

$$\boxed{\text{*E. coli* : chimiohétérotrophe}}$$

> [!METHODE]
> Pour nommer un type trophique, répondre à deux questions dans l'ordre : « d'où vient l'énergie ? » (lumière/chimie) puis « d'où vient le carbone ? » (minéral/organique). Les deux réponses se combinent en un seul mot.

### Q2
> [!INDICATION]
> La phase exponentielle est la portion où $\ln D$ varie **linéairement** avec le temps (droite). Repérer où la courbe du document 2 cesse d'être plate (fin de latence) et où elle cesse d'être rectiligne (début du ralentissement).

#### Solution
La partie rectiligne de $\ln D = f(t)$ s'étend d'environ :

$$\boxed{t_{\text{début}} \approx 60\ \text{min} \qquad \text{à} \qquad t_{\text{fin}} \approx 135\ \text{min}}$$

Avant 60 min, $\ln D$ est quasi constant (latence) ; après 135 min, la pente diminue (ralentissement) puis s'annule (phase stationnaire).

> [!PIEGE]
> C'est bien $\ln D$ (et non $D$) qui est linéaire en phase exponentielle : la droite sur le graphe **est** le critère de la phase exponentielle. Ne pas chercher une portion « droite » sur une courbe de $D$ brute.

### Q3
> [!INDICATION]
> Le taux de croissance $\mu_{\text{expo}}$ est la **pente** de la droite de la phase exponentielle : choisir deux points bien séparés *sur cette droite* et appliquer la formule du document 2.

> [!INDICATION]
> Le temps de génération en découle par $G = \dfrac{\ln 2}{\mu_{\text{expo}}}$. Pour comparer à *C. metallidurans*, tout convertir dans la même unité (min ou h).

#### Solution
Avec deux points de la partie rectiligne, $(t_1 = 75\ \text{min}\,;\ \ln D_1 = -0{,}45)$ et $(t_2 = 135\ \text{min}\,;\ \ln D_2 = 1{,}35)$ :

$$\mu_{\text{expo}} = \frac{\ln D_2 - \ln D_1}{t_2 - t_1} = \frac{1{,}35 - (-0{,}45)}{135 - 75} = 0{,}030\ \text{min}^{-1}$$

$$G = \frac{\ln 2}{\mu_{\text{expo}}} = \frac{0{,}693}{0{,}030} \approx 23\ \text{min}$$

Comparaison avec *C. metallidurans* ($G = 128\ \text{h} = 7680\ \text{min}$) :

$$\frac{7680}{23} \approx 3{,}3\times 10^{2}$$

$$\boxed{G_{\text{*E. coli*}} \approx 23\ \text{min, soit} \approx 330 \text{ fois plus court que celui de *C. metallidurans*}}$$

> [!METHODE]
> Temps de génération = temps pour que la population double. La relation $G = \ln 2 / \mu$ vient de $D(t) = D_0\,\mathrm{e}^{\mu t}$ : doubler $D$ demande $\mu\,G = \ln 2$.

> [!PIEGE]
> Erreur d'unité classique : comparer 23 **min** à 128 **h** sans conversion. Toujours harmoniser les unités avant de conclure.

### Q4
> [!INDICATION]
> Reprendre les quatre critères d'un « modèle optimal » donnés par l'énoncé et confronter *E. coli* à chacun, en s'appuyant sur les résultats des Q1 et Q3 (type trophique, temps de génération).

#### Solution
Les critères sont : chimiohétérotrophe (culture facile), croissance rapide, biomasse importante, rendement élevé. *E. coli* :

- est **chimiohétérotrophe** (Q1) : culture facilitée (glucose seul comme source de carbone et d'énergie, croissance en aérobiose, pas de $\mathrm{CO_2}$ ni de nitrates) ; *C. metallidurans*, chimioautotrophe et anaérobie, est bien plus contraignante ;
- a une **croissance très rapide** ($G \approx 23\ \text{min}$ contre 128 h, Q3) ;
- produit donc une **biomasse importante** en peu de temps.

Trois critères sur quatre sont déjà remplis. *E. coli* ne produisant pas naturellement la mercure-réductase, il reste à lui introduire le gène *merA* pour obtenir un **rendement de production élevé** : d'où l'étape suivante de construction d'une souche recombinante.

$$\boxed{\text{*E. coli* est le meilleur modèle à modifier pour produire industriellement l'enzyme.}}$$

> [!JURY]
> Dans une question « argumenter un choix » (C4), chaque argument doit **s'appuyer sur une donnée** du sujet (le $G$ calculé, le type trophique lu) : une affirmation générale non reliée aux documents ne vaut pas argument.

**2. Mise au point d'une souche recombinante d'*E. coli***

**Rappels de cours.** Une **enzyme de restriction** coupe l'ADN à une **séquence palindromique** précise ; EcoRI coupe GAATTC et laisse des **extrémités cohésives** (simple-brin complémentaires, « bouts collants »). Un **vecteur d'expression** (plasmide) porte une origine de réplication, un **gène de sélection** (ici $\mathrm{Kan^{R}}$) et un **site de clonage multiple**. La **ligase** soude des extrémités appariées. La **transformation** fait entrer un plasmide dans une bactérie ; on sélectionne ensuite les transformées sur **antibiotique**.

*2.1. Construction du plasmide recombinant*

### Q5
> [!INDICATION]
> Qu'est-ce qu'EcoRI produit comme type d'extrémités ? Le gène *merA* contient-il un site EcoRI interne (document 3) ? Le plasmide en possède-t-il un ?

> [!INDICATION]
> Relier « mêmes extrémités cohésives de part et d'autre du gène » et « site EcoRI du plasmide » : pourquoi est-ce la condition pour insérer le gène ?

#### Solution
EcoRI coupe GAATTC en laissant des **extrémités cohésives**. Le plasmide pET-28a a **un site EcoRI** dans son site de clonage multiple, et *merA* **n'a pas de site EcoRI interne** (document 3).

Ajouter un site EcoRI **de part et d'autre** de *merA* permet, après digestion, d'obtenir un amplicon aux **extrémités cohésives compatibles** avec celles du plasmide ouvert par EcoRI, **sans couper à l'intérieur du gène**. Lors de la ligation, ces extrémités s'apparient et la ligase soude : **le gène peut être inséré dans pET-28a**.

> [!PIEGE]
> Si *merA* contenait un site EcoRI interne, la digestion le couperait en morceaux : d'où l'insistance de l'énoncé sur le fait que *merA* ne contient **pas** ce site. C'est une donnée à réutiliser, pas un détail.

### Q6
> [!INDICATION]
> Après digestion par EcoRI, le plasmide et l'insert ont-ils des extrémités identiques ou différentes à leurs deux bouts ? Qu'est-ce que cela autorise lors de la ligation (le vecteur peut-il se refermer seul ? l'insert peut-il entrer dans les deux sens ?).

#### Solution
Les deux extrémités du plasmide linéarisé et celles de l'amplicon sont **toutes des extrémités cohésives EcoRI identiques** : elles peuvent s'apparier entre elles de plusieurs manières. On obtient au moins trois plasmides :

```text
(1) Plasmide refermé SANS insert
    [pET-28a] --EcoRI~EcoRI-- (les deux extrémités du vecteur se religuent)

(2) Plasmide recombinant, insert merA en sens DIRECT
    [pET-28a]--EcoRI-->[ merA ]-->EcoRI--[pET-28a]

(3) Plasmide recombinant, insert merA en sens INVERSE
    [pET-28a]--EcoRI-->[ Arem ]-->EcoRI--[pET-28a]
```

Comme les extrémités sont identiques, rien n'oriente l'insert ni n'empêche le vecteur de se refermer sur lui-même : **au moins trois plasmides** (vide, recombinant sens, recombinant antisens).

> [!METHODE]
> Digérer vecteur et insert par **une seule** enzyme donne des extrémités identiques partout : pratique, mais cela autorise la religation du vecteur et l'insertion dans les deux sens. Utiliser **deux** enzymes différentes aux deux bornes (clonage orienté) éviterait ces produits parasites — ce n'est pas le choix ici.

*2.2. Transformation d'E. coli et sélection*

### Q7
> [!INDICATION]
> Quel gène porte le plasmide (document 3) ? *E. coli* est-elle naturellement sensible ou résistante à la kanamycine (énoncé) ? Qui survit sur un milieu contenant cet antibiotique ?

#### Solution
*E. coli* est **naturellement sensible** à la kanamycine, et pET-28a porte le gène **$\mathrm{Kan^{R}}$** de résistance. Sur un milieu supplémenté en kanamycine, seules **les bactéries ayant intégré un plasmide** (donc $\mathrm{Kan^{R}}$) survivent et cultivent ; les non-transformées sont éliminées.

$$\boxed{\text{La kanamycine sélectionne les bactéries ayant reçu un plasmide.}}$$

> [!PIEGE]
> Attention : la kanamycine sélectionne celles qui ont **un** plasmide ($\mathrm{Kan^{R}}$), **pas** spécifiquement le plasmide **recombinant**. Cette nuance est la clé des Q8 et Q9.

### Q8
> [!INDICATION]
> Les amorces ciblent *merA* : une bande à 741 pb n'apparaît que si *merA* est présent (plasmide recombinant). Lire, piste par piste, la présence ou l'absence de bande à ~741 pb sur l'électrophorégramme (document 4).

#### Solution
Un amplicon de **741 pb** n'est produit que si la colonie contient *merA* (plasmide recombinant). Lecture du gel :

| Dépôt | Bande ≈ 741 pb ? | Conclusion |
|---|---|---|
| Colonie 1 | oui | recombinant **présent** |
| Colonie 2 | non | recombinant **absent** |
| Colonie 3 | oui | recombinant **présent** |
| Colonie 4 | non | recombinant **absent** |
| 5 (contrôle) | non | témoin négatif valide |

$$\boxed{\text{Colonies 1 et 3 : plasmide recombinant présent ; colonies 2 et 4 : absent.}}$$

L'absence de bande dans le contrôle (sans ADN) confirme l'absence de contamination.

> [!METHODE]
> Un **contrôle négatif** sans matrice doit rester **vierge** : s'il présentait une bande, toute l'expérience serait invalidée (contamination). Toujours vérifier le témoin avant d'interpréter les pistes.

### Q9
> [!INDICATION]
> Rapprocher la Q7 (la kanamycine sélectionne tout plasmide $\mathrm{Kan^{R}}$) et la Q6 (le vecteur peut se refermer **sans** insert). Que contient une bactérie résistante mais sans *merA* ?

#### Solution
La kanamycine sélectionne toute bactérie portant un plasmide $\mathrm{Kan^{R}}$, **recombinant ou non** (Q7). Or le vecteur a pu se **refermer sans l'insert** (plasmide vide de la Q6) : il garde $\mathrm{Kan^{R}}$ mais ne contient pas *merA*.

Les bactéries ayant reçu ce **plasmide vide** sont donc résistantes (elles cultivent sur kanamycine), mais la PCR, qui cible *merA*, **ne donne aucun amplicon de 741 pb** : pas de bande caractéristique (cas des colonies 2 et 4).

> [!PIEGE]
> Ne pas répondre « ce sont des contaminants » ou « des mutants » : ce sont des bactéries **bien transformées**, mais par le **vecteur refermé sans insert**. La réponse réutilise directement la Q6.

**3. Purification et caractérisation de l'enzyme**

**Rappels de cours.** La **chromatographie d'affinité** sépare les molécules grâce à une liaison **spécifique** entre la molécule à purifier et un **ligand immobilisé** (ici un anticorps → immunochromatographie). La **loi de Beer-Lambert** relie l'absorbance à la concentration : $A = \varepsilon\,\ell\,c$ (absorbance proportionnelle à la concentration de l'espèce absorbante). En **cinétique enzymatique**, la **vitesse initiale** $v_i$ se mesure sur la pente du début de courbe ; quand on augmente la concentration en substrat, $v_i$ tend vers un palier, la **vitesse maximale** $v_{\max}$ (saturation des sites actifs).

### Q10
> [!INDICATION]
> Identifier le ligand immobilisé (un anticorps anti-mercure-réductase). À chaque étape, demander : qui reste fixé sur la colonne, qui part dans la fraction recueillie ?

> [!INDICATION]
> Suivre les trois étapes du document 5 : passage du surnageant (fixation), lavage, puis élution par un compétiteur. Préciser la composition de chaque fraction.

#### Solution
Le ligand immobilisé est un **fragment d'anticorps** dirigé contre la mercure-réductase. Le surnageant de lyse (enzyme + contaminants) est déposé en haut de la colonne.

- **Étape 1 — fixation** : la mercure-réductase se **lie spécifiquement** aux anticorps ; les contaminants traversent sans se fixer.
  *Fraction A : les contaminants (sans l'enzyme).*
- **Étape 2 — lavage** : un tampon entraîne les contaminants restés non spécifiquement retenus, sans décrocher l'enzyme.
  *Fraction B : les contaminants résiduels (sans l'enzyme).*
- **Étape 3 — élution** : l'ajout d'un **compétiteur** déplace la mercure-réductase de l'anticorps.
  *Fraction C : la mercure-réductase purifiée (avec le compétiteur).*

$$\boxed{\text{L'enzyme purifiée est recueillie à l'étape 3 ; les contaminants sont éliminés aux étapes 1 et 2.}}$$

> [!METHODE]
> Logique universelle d'une chromatographie d'affinité : **fixer** la cible (les contaminants partent) → **laver** (les derniers contaminants partent) → **éluer** (la cible part, purifiée). Les fractions recueillies aux deux premières étapes contiennent les indésirables, la dernière contient le produit voulu.

### Q11
> [!INDICATION]
> Comparer, sur le spectre du document 6, l'absorbance du NADPH et celle du NADP⁺ à 340 nm, puis à 260 nm. À quelle longueur d'onde les deux formes se distinguent-elles ?

#### Solution
Sur le spectre, à **340 nm** seul le **NADPH** absorbe (NADP⁺ ≈ 0) ; à **260 nm**, **les deux** formes absorbent fortement.

La réaction consomme le NADPH et produit le NADP⁺. À 340 nm, la variation d'absorbance ne dépend donc **que du NADPH** : le suivi y est **spécifique**. À 260 nm, l'absorbance mélangerait les deux formes (somme peu variable) et ne renseignerait pas sur la consommation du NADPH.

$$\boxed{\text{340 nm : seul le NADPH y absorbe → suivi spécifique de sa disparition.}}$$

### Q12
> [!INDICATION]
> Dans l'équation de la réaction, le NADPH est-il consommé ou produit ? En déduire le sens de variation de $c(\mathrm{NADPH})$, puis, via Beer-Lambert et la Q11, celui de l'absorbance.

#### Solution
La réaction est :

$$\mathrm{Hg}^{2+} + \mathrm{NADPH} \rightarrow \mathrm{Hg}^{0} + \mathrm{NADP}^{+} + \mathrm{H}^{+}$$

Le NADPH est un **réactif** : il est oxydé en NADP⁺, donc $c(\mathrm{NADPH})$ **diminue** au cours du temps (courbe décroissante du document 6).

D'après Beer-Lambert, l'absorbance à 340 nm est proportionnelle à $c(\mathrm{NADPH})$ (seul absorbant, Q11) : elle **diminue** donc elle aussi.

$$\boxed{c(\mathrm{NADPH}) \text{ et l'absorbance à 340 nm décroissent toutes deux au cours du temps.}}$$

> [!PIEGE]
> Bien distinguer NADPH (forme réduite, absorbe à 340 nm) et NADP⁺ (forme oxydée, n'absorbe pas). Confondre les deux inverse tout le raisonnement.

### Q13
> [!INDICATION]
> La « période initiale » est le début de la courbe, là où $c(\mathrm{NADPH})$ décroît de façon **linéaire** (vitesse constante, maximale). Lire jusqu'où la courbe du document 6 reste rectiligne.

#### Solution
La portion rectiligne de début de cinétique s'étend du temps 0 jusqu'à l'infléchissement de la courbe, soit :

$$\boxed{\Delta t_{\text{initiale}} \approx 2\ \text{min}}$$

> [!METHODE]
> On mesure toujours une vitesse **initiale** sur la portion où la courbe est droite : au-delà, la pente diminue (substrat consommé) et la vitesse n'est plus représentative de l'activité maximale.

### Q14
> [!INDICATION]
> Écrire successivement l'équation **aux grandeurs** (donnée au document 6), **aux unités** (remplacer chaque grandeur par son unité), puis **aux valeurs numériques** (lire $\Delta c$ et $\Delta t$ sur la période initiale de la Q13).

#### Solution
**Aux grandeurs** :

$$v_i = \left| \frac{\Delta c}{\Delta t} \right|$$

**Aux unités** :

$$[v_i] = \frac{\mathrm{mmol·L}^{-1}}{\mathrm{min}} = \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}$$

**Aux valeurs numériques**, entre $(0\ \text{min}\,;\ 0{,}25\ \mathrm{mmol·L}^{-1})$ et $(2\ \text{min}\,;\ 0{,}08\ \mathrm{mmol·L}^{-1})$ :

$$v_i = \left| \frac{0{,}08 - 0{,}25}{2 - 0} \right| = \frac{0{,}17}{2}$$

$$\boxed{v_i \approx 0{,}085\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}}$$

> [!PIEGE]
> La valeur absolue est indispensable : $\Delta c$ est négatif (la concentration diminue), mais une vitesse s'exprime par un nombre **positif**.

### Q15
> [!INDICATION]
> Sur le document 7, $v_i$ augmente puis plafonne : que représente ce palier ? Lire son ordonnée, puis comparer à la valeur donnée pour *C. metallidurans*.

#### Solution
Le palier de la courbe $v_i = f(c(\mathrm{Hg}^{2+}))$ correspond à la **vitesse maximale** $v_{\max}$ (sites actifs saturés) :

$$\boxed{v_{\max} \approx 0{,}165\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}}$$

Comparaison avec l'enzyme de *C. metallidurans* ($v_{\max} = 0{,}134\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}$) :

$$0{,}165\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1} > 0{,}134\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}$$

La $v_{\max}$ de l'enzyme recombinante d'*E. coli* est **au moins égale, voire légèrement supérieure** : l'enzyme produite par *E. coli* est **pleinement fonctionnelle et aussi efficace** que l'enzyme native. La bioproduction est validée.

> [!JURY]
> La conclusion attendue (C3) n'est pas seulement « $v_{\max}$ vaut 0,165 » : il faut **comparer** explicitement les deux valeurs et en tirer que l'enzyme recombinante n'a rien perdu de son efficacité — c'est le but de toute la démarche.

**BILAN**

### Q16
> [!INDICATION]
> Un diagramme opérationnel enchaîne les **étapes** de la démarche par des flèches, dans l'ordre chronologique. Reprendre les grandes étapes des parties 1 à 3 : choix du modèle → construction du plasmide → transformation/sélection → production → purification → caractérisation.

#### Solution
```text
 ÉTAPE 1 — CHOIX DU MODÈLE
   Comparer C. metallidurans et E. coli (type trophique, croissance)
        │  → E. coli : chimiohétérotrophe, G ≈ 23 min
        ▼
 ÉTAPE 2 — CONSTRUCTION DU PLASMIDE RECOMBINANT
   Amplifier merA par PCR avec sites EcoRI aux deux bornes
        │  Digérer pET-28a et l'amplicon par EcoRI
        │  Liguer → plasmide recombinant (pET-28a + merA)
        ▼
 ÉTAPE 3 — TRANSFORMATION ET SÉLECTION
   Transformer E. coli (choc thermique)
        │  Sélectionner sur milieu + kanamycine (KanR)
        │  Vérifier par PCR sur colonie + électrophorèse → colonies 1 et 3
        ▼
 ÉTAPE 4 — PRODUCTION
   Cultiver les bactéries recombinantes → mercure-réductase
        ▼
 ÉTAPE 5 — PURIFICATION
   Lyse + centrifugation → surnageant
        │  Chromatographie d'affinité → enzyme purifiée
        ▼
 ÉTAPE 6 — CARACTÉRISATION
   Mesurer l'activité : vi ≈ 0,085 ; vmax ≈ 0,165 mmol·L⁻¹·min⁻¹
        ▼
   MERCURE-RÉDUCTASE RECOMBINANTE FONCTIONNELLE ET FACILE À PRODUIRE
```

> [!METHODE]
> Pour un diagramme opérationnel (C5), une étape = une action, reliée à la suivante par une flèche. Rester synthétique : les grandes étapes et leur enchaînement logique, sans redétailler chaque manipulation.

## Partie II — Question de synthèse

Cette partie demande une **synthèse argumentée** (C5) à partir du seul document 8. **Rappel de méthode** : définir d'abord le terme central (bioremédiation), puis construire l'argumentation en confrontant les trois stratégies du document, pour justifier la combinaison (métaremédiation). Mobiliser les données chiffrées et les exemples du texte, sans recopier.

### Q17
> [!INDICATION]
> Commencer par une **définition** de la bioremédiation (des êtres vivants pour dépolluer). Puis montrer, document 8 à l'appui, que chaque approche isolée (phyto-/mycoremédiation, valorisation) a des atouts **et** des limites, et que leur **combinaison** (plantes + champignons + bactéries) les dépasse.

> [!INDICATION]
> Points à faire dialoguer : le rôle respectif des plantes, des champignons et des bactéries ; le risque écologique de la phytoremédiation seule ; l'intérêt de la valorisation (éco-catalyse, économie circulaire) ; l'idée que la remédiation doit s'évaluer « au niveau d'un ensemble d'organismes ».

#### Solution
**Définition.** La **bioremédiation** est l'emploi d'organismes vivants (bactéries, champignons, plantes) pour **dégrader, extraire, immobiliser ou transformer des polluants** et dépolluer un sol ou une eau contaminés — comme la mercure-réductase qui transforme $\mathrm{Hg}^{2+}$ en $\mathrm{Hg}^{0}$ moins toxique.

**Argumentation.** Le document 8 présente trois stratégies complémentaires.

La **phytoremédiation et la mycoremédiation assistées** associent des plantes, qui fixent et extraient les métaux lourds puis les accumulent dans leurs feuilles, à des **champignons mycorhiziens** qui apportent aux plantes eau et nutriments pour survivre en terre hostile. Résultat : près de **50 % d'élimination** de certains métaux en six mois. Mais la phytoremédiation seule comporte un **risque écologique** : les métaux stockés dans les feuilles peuvent repasser dans la chaîne alimentaire (faune herbivore, puis l'être humain).

La **valorisation** (travaux de C. Grison) répond en partie à cette limite : les feuilles chargées en métaux sont transformées en catalyseurs par **éco-catalyse**, réutilisés pour synthétiser des molécules d'intérêt. Le polluant devient une ressource (**économie circulaire**), ce qui rend la dépollution **durable**, contrairement aux méthodes mécaniques et chimiques, très coûteuses (plusieurs millions d'euros) et non durables.

La **métaremédiation** combine enfin **plantes, champignons et bactéries**. Les plantes adaptées aux milieux contaminés remodèlent le **microbiome de la rhizosphère** ; l'action conjointe des trois types d'organismes assure une **dégradation plus rapide et efficace** des molécules complexes. Chacun joue un rôle : les plantes extraient et concentrent, les champignons soutiennent et étendent le réseau racinaire, les bactéries (telle une souche productrice de mercure-réductase) transforment chimiquement les polluants.

**Conclusion.** En faisant coopérer des organismes complémentaires à l'échelle de l'écosystème entier — comme la dépollution se produit réellement dans la nature —, la métaremédiation **cumule les avantages de chaque approche tout en compensant leurs limites** (lenteur, transfert des métaux, coût). Elle offre ainsi une dépollution des métaux lourds à la fois **plus efficace, plus durable et économiquement valorisable** qu'une approche isolée.

> [!METHODE]
> Structure d'une bonne synthèse (C5) : définir le terme clé → confronter les documents (ici les trois approches) en pesant atouts **et** limites → conclure par une prise de position justifiée. Chaque idée doit s'appuyer sur une donnée du texte (chiffre, exemple, auteur).

> [!PIEGE]
> Ne pas se contenter de **juxtaposer** les trois approches (les résumer l'une après l'autre) : la question demande d'**argumenter en faveur de la combinaison**. Le fil directeur est « pourquoi associer plutôt qu'isoler ».

## Bilan

**Méthodes à retenir** :

- **Types trophiques** : croiser source d'énergie (lumière/chimie) et source de carbone (minérale/organique) ; lire une croissance par le trouble du milieu (Q1).
- **Croissance bactérienne** : la phase exponentielle est la **droite** de $\ln D = f(t)$ ; $\mu = $ pente ; temps de génération $G = \ln 2/\mu$ ; harmoniser les unités avant comparaison (Q2–Q3).
- **Génie génétique** : extrémités cohésives d'une enzyme de restriction, clonage dans un vecteur, gène de sélection ($\mathrm{Kan^{R}}$), transformation, PCR sur colonie et électrophorèse (amplicon ciblé) ; distinguer « sélectionner un plasmide » et « sélectionner le recombinant » (Q5–Q9).
- **Purification** : logique fixer → laver → éluer d'une chromatographie d'affinité (Q10).
- **Spectrophotométrie et cinétique** : choix de $\lambda$ selon l'espèce qui absorbe, Beer-Lambert, vitesse initiale sur la portion linéaire, $v_{\max}$ au palier (Q11–Q15).

**Prérequis à revoir** : nomenclature des types trophiques ; courbe de croissance en milieu non renouvelé et calcul du temps de génération ; enzymes de restriction et clonage ; principe de la PCR et lecture d'un gel ; chromatographie d'affinité ; loi de Beer-Lambert ; cinétique enzymatique de Michaelis-Menten.

**Questions classiques transposables** : lecture d'un type trophique dans un tableau de cultures (Q1) ; temps de génération à partir d'une courbe $\ln D = f(t)$ (Q3) ; rôle d'un gène de résistance dans une sélection (Q7) ; distinction vecteur vide / recombinant (Q9) ; choix d'une longueur d'onde de travail (Q11) ; détermination d'une $v_i$ et d'une $v_{\max}$ (Q14–Q15).

**Limites** : les valeurs tirées des documents 2, 4, 6 et 7 sont des lectures graphiques (bornes de la phase exponentielle, $\mu$, $G$, bandes du gel, période initiale, $v_i$, $v_{\max}$) ; elles sont données à titre indicatif et la revue en précise les incertitudes.
