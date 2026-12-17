# Bac technologique STL — Biochimie, Biologie et Biotechnologies — Métropole et Antilles-Guyane 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2099d907b5306332d6f91585ca255c5a6ee25fa5#diff-17d38f16133eb45ffa02b2ce45783de63e2e38606ce88c72c1f60c27b43eaa84) |

## Présentation du sujet

Épreuve d'enseignement de spécialité **Biochimie, Biologie et Biotechnologies** du baccalauréat technologique STL, session 2025 (25-TL3BME1, durée 3 h, calculatrice autorisée). Le sujet suit une **démarche de bioproduction d'enzyme** : faire fabriquer, par une bactérie facile à cultiver, la **mercure-réductase**, enzyme qui réduit les ions $\mathrm{Hg}^{2+}$ toxiques en mercure $\mathrm{Hg}^{0}$ moins toxique, pour dépolluer l'environnement.

**Découpage (17 questions)** :

- **Partie I (Q1–Q16)** en trois temps — *choix du modèle bactérien* (types trophiques, croissance d'*E. coli* vs *Cupriavidus metallidurans*, Q1–Q4) ; *construction d'une souche recombinante* (clonage de *merA* dans pET-28a, restriction, ligation, transformation, sélection, PCR, Q5–Q9) ; *purification et caractérisation* (chromatographie d'affinité, spectrophotométrie, cinétique enzymatique, Q10–Q15) — puis un *diagramme opérationnel* de bilan (Q16) ;
- **Partie II (Q17)** : définition de la bioremédiation et argumentation en faveur de la métaremédiation.

**Compétences évaluées** et leur poids (page de garde) : C1 analyser un document (2 pts), C2 effectuer des calculs (2 pts), C3 interpréter des données (5 pts), C4 argumenter un choix technique (5 pts), C5 élaborer une synthèse (5 pts), C6 communiquer à l'écrit (1 pt). Beaucoup de points se jouent donc sur **l'argumentation** (Q4, Q5, Q7, Q11, Q12) et la **synthèse** (Q16, Q17), pas seulement sur le calcul.

**Difficulté et gestion du temps** : sujet de difficulté modérée, très guidé par les documents. Les deux calculs demandés en Q3 et Q14 sont rapides une fois les points bien repérés sur les courbes. Les questions d'argumentation demandent d'**exploiter explicitement les données** des documents (chiffres, courbes), pas de réciter le cours. Réserver environ 2 h 30 à la partie I et 30 min à la synthèse Q17.

**Questions à ne pas laisser passer** : Q1 (lecture directe du tableau), Q3 et Q14 (calculs courts), Q7 et Q9 (logique de la sélection), Q11–Q12 (spectre et sens d'évolution), Q15 (comparaison de deux $v_{\max}$).

**Limite de la source** : les données chiffrées proviennent de graphiques et de schémas (documents 2, 4, 5, 6, 7) lus sur le PDF ; elles sont signalées comme **lectures graphiques**. La méthode reste exacte.

## Partie I — Questionnement scientifique et technologique

Cette partie suit toute la chaîne de la bioproduction. **Rappels de cours.** *Types trophiques* : on les nomme en croisant la **source d'énergie** (lumière → *photo-* ; composé chimique → *chimio-*) et la **source de carbone** (minérale, $\mathrm{CO_2}$ → *-autotrophe* ; organique → *-hétérotrophe*). *Croissance bactérienne en milieu non renouvelé* : phases de latence, exponentielle (ou de croissance), stationnaire et de déclin ; en phase exponentielle, $\ln D$ croît linéairement avec le temps.

**1. Choix du modèle biologique**

### Q1
> [!INDICATION]
> Un milieu **trouble** après incubation signale une croissance (biomasse formée) ; un milieu **limpide** signale l'absence de croissance. Repérer, pour chaque bactérie, les conditions dans lesquelles le milieu devient trouble.

> [!INDICATION]
> Lire alors, dans ce milieu, la source d'énergie et la source de carbone, puis les croiser avec le tableau des types trophiques (document 1, bas de page).

#### Solution
Pour ***C. metallidurans***, seul le **milieu C en anaérobiose** est trouble : source d'énergie = **nitrates** (composé chimique → chimio-), source de carbone = **$\mathrm{CO_2}$** (minérale → -autotrophe), à **30 °C en anaérobiose**.

$$\boxed{\textit{C. metallidurans}\text{ : chimioautotrophe}}$$

Pour ***E. coli***, seul le **milieu B** est trouble (aérobiose et anaérobiose) : source d'énergie et de carbone = **glucose** (chimique et organique), à **37 °C**.

$$\boxed{\textit{E. coli}\text{ : chimiohétérotrophe}}$$

> [!METHODE]
> Pour nommer un type trophique, répondre à deux questions dans l'ordre : « d'où vient l'énergie ? » (lumière/chimie) puis « d'où vient le carbone ? » (minéral/organique). Les deux réponses se combinent en un seul mot.

### Q2
> [!INDICATION]
> La phase exponentielle est la portion où $\ln D$ varie **linéairement** avec le temps (droite). Comparer les hausses de $\ln D$ sur des intervalles successifs de 15 min dans le document 2.

#### Solution
Sur le document 2, on repère la partie rectiligne croissante de la courbe $\ln D = f(t)$.

$$\boxed{t_{\text{début}} \approx 75\ \text{min} \qquad \text{à} \qquad t_{\text{fin}} \approx 135\ \text{min}}$$

De 60 à 75 min, $\ln D$ augmente d'environ $0{,}25$. De 75 à 135 min, il augmente régulièrement de $0{,}45$ toutes les 15 min. Après 135 min, la croissance ralentit.

> [!PIEGE]
> C'est bien $\ln D$ (et non $D$) qui est linéaire en phase exponentielle : la droite sur le graphe **est** le critère de la phase exponentielle. Ne pas chercher une portion « droite » sur une courbe de $D$ brute.

### Q3
> [!INDICATION]
> Le taux de croissance $\mu_{\text{expo}}$ est la **pente** de la droite de la phase exponentielle : choisir deux points bien séparés *sur cette droite* et appliquer la formule du document 2.

> [!INDICATION]
> Le temps de génération en découle par $G = \dfrac{\ln 2}{\mu_{\text{expo}}}$. Pour comparer à *C. metallidurans*, tout convertir dans la même unité (min ou h).

#### Solution
Avec deux points de la partie rectiligne, $(t_1 = 75\ \text{min}\,;\ \ln D_1 = -0{,}45)$ et $(t_2 = 135\ \text{min}\,;\ \ln D_2 = 1{,}35)$ :

$$
\begin{aligned}
\mu_{\text{expo}} &= \frac{\ln D_2 - \ln D_1}{t_2 - t_1} \\
&\approx \frac{1{,}35 - (-0{,}45)}{135 - 75}\ \text{min}^{-1} \\
&= 0{,}030\ \text{min}^{-1}
\end{aligned}
$$

$$
\begin{aligned}
G &= \frac{\ln 2}{\mu_{\text{expo}}} \\
&\approx \frac{\ln 2}{0{,}030}\ \text{min} \\
&\approx 23{,}1\ \text{min}
\end{aligned}
$$

Pour *C. metallidurans*, le temps de génération vaut $(128 \pm 12)\ \text{h}$, soit $(7\,680 \pm 720)\ \text{min}$. En prenant la valeur centrale, on obtient

$$\frac{G_{\textit{C. metallidurans}}}{G_{\textit{E. coli}}} \approx \frac{7\,680}{23{,}1} \approx 3{,}3\times 10^{2}.$$

$$\boxed{G_{\textit{E. coli}} \approx 23\ \text{min}}$$

Le temps de génération d'*E. coli* est donc environ **330 fois plus court** que celui de *C. metallidurans*.

> [!METHODE]
> Temps de génération = temps pour que la population double. La relation $G = \ln 2 / \mu$ vient de $D(t) = D_0\,\mathrm{e}^{\mu t}$ : doubler $D$ demande $\mu\,G = \ln 2$.

> [!PIEGE]
> Erreur d'unité classique : comparer 23 **min** à 128 **h** sans conversion. Toujours harmoniser les unités avant de conclure.

### Q4
> [!INDICATION]
> Reprendre les quatre critères d'un « modèle optimal » donnés par l'énoncé et confronter *E. coli* à chacun, en s'appuyant sur les résultats des Q1 et Q3 (type trophique, temps de génération).

#### Solution
Les critères sont : chimiohétérotrophe (culture facile), croissance rapide, biomasse importante, rendement élevé. *E. coli* :

- est **chimiohétérotrophe** (Q1) : culture facilitée (glucose seul comme source de carbone et d'énergie, croissance possible avec ou sans dioxygène) ; *C. metallidurans*, chimioautotrophe et anaérobie dans les conditions testées, est bien plus contraignante ;
- a une **croissance très rapide** ($G \approx 23\ \text{min}$ contre 128 h, Q3).

La croissance rapide d'*E. coli* favorise l'accumulation de biomasse. Les documents 1 et 2 ne permettent toutefois de comparer ni la biomasse finale ni le rendement de production de l'enzyme.

**La facilité de culture et la rapidité de croissance justifient le choix d'*E. coli*.** L'introduction du gène *merA* vise à lui faire produire la mercure-réductase.

> [!METHODE]
> Dans une question « argumenter un choix » (C4), chaque argument doit **s'appuyer sur une donnée** du sujet (le $G$ calculé, le type trophique lu) : une affirmation générale non reliée aux documents ne vaut pas argument.

**2. Mise au point d'une souche recombinante d'*E. coli***

**Rappels de cours.** Les **enzymes de restriction** du document 3 reconnaissent chacune une **séquence palindromique** précise. EcoRI coupe GAATTC et laisse des **extrémités cohésives** (« bouts collants »). Un **vecteur d'expression** (plasmide) porte une origine de réplication, un **gène de sélection** (ici $\mathrm{Kan^{R}}$) et un **site de clonage multiple**. La **ligase** soude des extrémités appariées. La **transformation** fait entrer un plasmide dans une bactérie ; on sélectionne ensuite les transformées sur **antibiotique**.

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
> Après digestion par EcoRI, le plasmide et l'insert ont-ils des extrémités identiques ou différentes à leurs deux bouts ? Qu'est-ce que cela autorise lors de la ligation ?

#### Solution
Les deux extrémités du plasmide linéarisé et celles de l'amplicon sont **toutes des extrémités cohésives EcoRI identiques** : elles peuvent s'apparier entre elles de plusieurs manières. On obtient au moins trois plasmides :

```text
(1) Plasmide refermé SANS insert
    ┌───────────── EcoRI ──────────────┐
    └──────────── pET-28a ─────────────┘

(2) Plasmide recombinant, insert merA en sens DIRECT
    ┌─── EcoRI ──[ merA → ]── EcoRI ───┐
    └──────────── pET-28a ─────────────┘

(3) Plasmide recombinant, insert merA en sens INVERSE
    ┌─── EcoRI ──[ ← merA ]── EcoRI ───┐
    └──────────── pET-28a ─────────────┘
```

Comme les extrémités sont identiques, rien n'oriente l'insert ni n'empêche le vecteur de se refermer sur lui-même : **au moins trois plasmides** (vide, recombinant sens, recombinant antisens).

> [!METHODE]
> Sur le schéma, chaque boucle représente un seul plasmide. Garder le vecteur dans la même position et comparer le sens des flèches qui indiquent l'orientation de *merA*.

*2.2. Transformation d'E. coli et sélection*

### Q7
> [!INDICATION]
> Quel gène porte le plasmide (document 3) ? *E. coli* est-elle naturellement sensible ou résistante à la kanamycine (énoncé) ? Qui survit sur un milieu contenant cet antibiotique ?

#### Solution
*E. coli* est **naturellement sensible** à la kanamycine, et pET-28a porte le gène **$\mathrm{Kan^{R}}$** de résistance. Sur le milieu supplémenté en kanamycine, les bactéries ayant **reçu le plasmide** peuvent se multiplier. Les bactéries non transformées, restées sensibles, ne forment pas de colonies.

$$\boxed{\text{La kanamycine sélectionne les bactéries ayant reçu un plasmide.}}$$

> [!PIEGE]
> Attention : la kanamycine sélectionne celles qui ont **un** plasmide ($\mathrm{Kan^{R}}$), **pas** spécifiquement le plasmide **recombinant**. Cette nuance est la clé des Q8 et Q9.

### Q8
> [!INDICATION]
> Les amorces ciblent *merA* : une bande à 741 pb n'apparaît que si *merA* est présent (plasmide recombinant). Lire, piste par piste, la présence ou l'absence de bande à ~741 pb sur l'électrophorégramme (document 4).

#### Solution
Un amplicon de **741 pb** est attendu si la colonie contient *merA* (document 4).

- **Piste 5 (témoin sans suspension bactérienne)**. Aucune bande n'est visible. Le témoin ne révèle donc aucune contamination détectable du mélange.
- **Pistes 1 et 3**. La bande proche du repère de 750 pb est compatible avec les 741 pb attendues. On en déduit la **présence du plasmide recombinant** dans les colonies 1 et 3.
- **Pistes 2 et 4**. Aucune bande n'est visible. Le plasmide recombinant est **présumé absent** des colonies 2 et 4, sous réserve que l'amplification ait bien fonctionné pour chacune.

Les deux amorces ciblent une région interne de *merA*. La présence de la bande ne renseigne donc ni sur l'orientation de l'insert ni sur la production de l'enzyme.

> [!METHODE]
> Le témoin négatif renseigne sur une éventuelle contamination du mélange. À lui seul, il ne garantit pas que l'amplification a fonctionné dans chaque échantillon.

### Q9
> [!INDICATION]
> Rapprocher les Q6 et Q7. La résistance à la kanamycine et la bande attendue sur le gel dépendent-elles du même gène ?

#### Solution
La kanamycine sélectionne toute bactérie portant un plasmide $\mathrm{Kan^{R}}$, **recombinant ou non** (Q7). Or le vecteur a pu se **refermer sans l'insert** (plasmide vide de la Q6) : il garde $\mathrm{Kan^{R}}$ mais ne contient pas *merA*.

Les bactéries ayant reçu ce **plasmide vide** sont donc résistantes (elles se développent sur kanamycine), mais la PCR, qui cible *merA*, **ne donne aucun amplicon de 741 pb** : pas de bande caractéristique. Cela peut expliquer les résultats observés pour les colonies 2 et 4.

> [!PIEGE]
> L'absence de bande ne suffit pas à identifier le plasmide. Le vecteur refermé sans insert de la Q6 fournit une explication compatible avec les deux observations.

**3. Purification et caractérisation de l'enzyme**

**Rappels de cours.** La **chromatographie d'affinité** sépare les molécules grâce à une liaison **spécifique** entre la molécule à purifier et un **ligand immobilisé** (ici un anticorps → immunochromatographie). La **loi de Beer-Lambert** relie l'absorbance à la concentration : $A = \varepsilon\,\ell\,c$ (absorbance proportionnelle à la concentration de l'espèce absorbante). En **cinétique enzymatique**, la **vitesse initiale** $v_i$ se mesure sur la pente du début de courbe ; quand on augmente la concentration en substrat, $v_i$ tend vers un palier, la **vitesse maximale** $v_{\max}$ (saturation des sites actifs).

### Q10
> [!INDICATION]
> Identifier le ligand immobilisé (un anticorps anti-mercure-réductase). À chaque étape, demander : qui reste fixé sur la colonne, qui part dans la fraction recueillie ?

> [!INDICATION]
> Suivre les symboles de la légende du document 5. Quel symbole apparaît à l'étape 3 dans la colonne et lesquels retrouve-t-on dans les fractions A, B et C ?

#### Solution
Le ligand immobilisé est un **fragment d'anticorps** dirigé contre la mercure-réductase. Le surnageant de lyse (enzyme + contaminants) est déposé en haut de la colonne.

- **Étape 1 — fixation** : la mercure-réductase se **lie spécifiquement** aux anticorps ; les contaminants traversent sans se fixer.
  *Fraction A : les contaminants (sans l'enzyme).*
- **Étape 2 — lavage** : un tampon entraîne les contaminants restés non spécifiquement retenus, sans décrocher l'enzyme.
  *Fraction B : les contaminants résiduels (sans l'enzyme).*
- **Étape 3 — élution** : l'ajout d'un **compétiteur** déplace la mercure-réductase de l'anticorps.
  *La fraction C contient la mercure-réductase purifiée. Le document 5 ne représente que l'enzyme dans cette fraction.*

$$\boxed{\text{L'enzyme purifiée est recueillie à l'étape 3 ; les contaminants sont éliminés aux étapes 1 et 2.}}$$

> [!METHODE]
> Dans le document 5, on retrouve trois étapes. Il faut **fixer** la cible (les contaminants partent) → **laver** (les derniers contaminants partent) → **éluer** (la cible part, purifiée). Les fractions recueillies aux deux premières étapes contiennent les indésirables, la dernière contient le produit voulu.

### Q11
> [!INDICATION]
> Comparer, sur le spectre du document 6, l'absorbance du NADPH et celle du NADP⁺ à 340 nm, puis à 260 nm. À quelle longueur d'onde les deux formes se distinguent-elles ?

#### Solution
Sur le spectre, à **340 nm** seul le **NADPH** absorbe (NADP⁺ ≈ 0) ; à **260 nm**, **les deux** formes absorbent fortement.

La réaction consomme le NADPH et produit le NADP⁺. À 340 nm, la variation d'absorbance ne dépend donc **que du NADPH** : le suivi y est **spécifique**. À 260 nm, l'absorbance mélangerait les deux formes (somme peu variable) et le suivi du NADPH serait moins sensible et moins spécifique.

$$\boxed{\text{À 340 nm, seul le NADPH absorbe, ce qui permet de suivre sa disparition.}}$$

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
> La « période initiale » est le début de la courbe, là où $c(\mathrm{NADPH})$ décroît de façon **linéaire** (vitesse pratiquement constante). Lire jusqu'où la courbe du document 6 reste rectiligne.

#### Solution
Sur le graphique du document 6, les trois premières demi-minutes donnent des baisses presque égales de la concentration en NADPH, d'environ $0{,}055$, $0{,}055$ et $0{,}060\ \mathrm{mmol}\cdot\mathrm{L}^{-1}$. Entre 1,5 et 2 min, la concentration passe de $0{,}08$ à environ $0{,}05\ \mathrm{mmol}\cdot\mathrm{L}^{-1}$. La pente devient alors moins forte. La période initiale correspond à la première portion, pratiquement rectiligne.

$$\boxed{\Delta t_{\text{initiale}} \approx 1{,}5\ \text{min}}$$

> [!METHODE]
> La vitesse initiale $v_i$ se déduit de la pente au début d'un essai. La vitesse initiale **maximale** correspond au palier obtenu quand on fait varier la concentration en substrat (Q15).

### Q14
> [!INDICATION]
> Écrire successivement l'équation **aux grandeurs** (donnée au document 6), **aux unités** (remplacer chaque grandeur par son unité), puis **aux valeurs numériques** (lire $\Delta c$ et $\Delta t$ sur la période initiale de la Q13).

#### Solution
**Aux grandeurs** :

$$v_i = \left| \frac{\Delta c}{\Delta t} \right|$$

**Aux unités** :

$$
\begin{aligned}
{[v_i]} &= \frac{\mathrm{mmol}\cdot\mathrm{L}^{-1}}{\mathrm{min}} \\
&= \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}
\end{aligned}
$$

**Aux valeurs numériques**, entre $(0\ \text{min}\,;\ 0{,}25\ \mathrm{mmol}\cdot\mathrm{L}^{-1})$ et $(1{,}5\ \text{min}\,;\ 0{,}08\ \mathrm{mmol}\cdot\mathrm{L}^{-1})$ :

$$
\begin{aligned}
v_i &\approx \left|\frac{0{,}08 - 0{,}25}{1{,}5 - 0}\right|\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1} \\
&= \frac{0{,}17}{1{,}5}\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}
\end{aligned}
$$

$$\boxed{v_i \approx 0{,}113\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}}$$

> [!PIEGE]
> La valeur absolue est indispensable : $\Delta c$ est négatif (la concentration diminue), mais une vitesse s'exprime par un nombre **positif**.

### Q15
> [!INDICATION]
> Sur le document 7, $v_i$ augmente puis plafonne : que représente ce palier ? Lire son ordonnée, puis comparer à la valeur donnée pour *C. metallidurans*.

#### Solution
Le palier de la courbe $v_i = f(c(\mathrm{Hg}^{2+}))$ correspond à la **vitesse initiale maximale** $v_{\max}$ (sites actifs saturés) :

$$\boxed{v_{\max} \approx 0{,}165\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}}$$

Comparaison avec l'enzyme de *C. metallidurans* ($v_{\max} = 0{,}134\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}$) :

$$0{,}165\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1} > 0{,}134\ \mathrm{mmol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}$$

La vitesse initiale maximale de l'extrait d'*E. coli* dépasse celle de l'extrait de *C. metallidurans* d'environ $23\,\%$, car $(0{,}165-0{,}134)/0{,}134 \approx 0{,}23$. **La mercure-réductase recombinante est fonctionnelle et la préparation recombinante est plus active dans les conditions de l'essai.**

> [!METHODE]
> La comparaison porte sur les deux préparations testées. Sans connaître la quantité d'enzyme dans chaque essai, on ne peut pas conclure qu'une molécule d'enzyme est intrinsèquement plus efficace que l'autre.

**BILAN**

### Q16
> [!INDICATION]
> Un diagramme opérationnel enchaîne les **étapes** de la démarche par des flèches, dans l'ordre chronologique. Reprendre les grandes étapes des parties 1 à 3. Pour chaque étape, indiquer ce qu'elle permet d'obtenir.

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
   Vitesse initiale ≈ 0,113 mmol·L⁻¹·min⁻¹
   Vitesse initiale maximale ≈ 0,165 mmol·L⁻¹·min⁻¹
        ▼
   MERCURE-RÉDUCTASE RECOMBINANTE FONCTIONNELLE ET FACILE À PRODUIRE
```

> [!METHODE]
> Pour un diagramme opérationnel (C5), une étape = une action, reliée à la suivante par une flèche. Rester synthétique : les grandes étapes et leur enchaînement logique, sans redétailler chaque manipulation.

## Partie II — Question de synthèse

Cette partie demande une **synthèse argumentée** (C5) fondée sur le document 8. L'exemple du mercure étudié en partie I peut illustrer le rôle des bactéries. **Rappel de méthode** : définir d'abord le terme central (bioremédiation), puis construire l'argumentation en reliant les rôles des organismes décrits dans le document. Mobiliser les données chiffrées et les exemples du texte, sans recopier.

### Q17
> [!INDICATION]
> Commencer par une **définition** de la bioremédiation. Quels organismes interviennent dans les exemples du document 8 et comment l'action des uns peut-elle favoriser celle des autres ?

> [!INDICATION]
> Points à faire dialoguer : le rôle respectif des plantes, des champignons et des bactéries ; le devenir des métaux accumulés dans les feuilles ; l'intérêt de la valorisation (éco-catalyse, économie circulaire) ; l'idée que la remédiation doit s'évaluer « au niveau d'un ensemble d'organismes ».

#### Solution
**Définition.** La **bioremédiation** est l'emploi d'organismes vivants (bactéries, champignons, plantes) pour **dégrader, extraire, immobiliser ou transformer des polluants** et dépolluer un sol ou une eau contaminés.

**Argumentation.** Le document 8 présente trois stratégies complémentaires.

La **phytoremédiation et la mycoremédiation assistées** associent des plantes, qui fixent et extraient les métaux lourds puis les accumulent dans leurs feuilles, à des **champignons mycorhiziens** qui apportent aux plantes eau et nutriments pour survivre en terre hostile. Résultat : près de **50 % d'élimination** de certains métaux en six mois. L'accumulation foliaire comporte cependant un **risque écologique** : les métaux stockés dans les feuilles peuvent repasser dans la chaîne alimentaire (faune herbivore, puis l'être humain).

La **valorisation** étudiée par C. Grison donne un intérêt à la récolte des feuilles chargées en métaux. Les récolter avant qu'elles ne soient consommées limite le transfert des métaux aux herbivores. Réduites en poudre, ces feuilles servent de catalyseurs pour la synthèse de molécules d'intérêt. Cette **éco-catalyse** transforme un polluant en ressource dans une logique d'économie circulaire. C'est un atout pour la durée du projet, alors que les méthodes conventionnelles coûtent souvent plusieurs millions d'euros.

La **métaremédiation** combine **plantes, champignons et bactéries**. Les plantes adaptées au milieu contaminé influencent le **microbiome de la rhizosphère**, la zone du sol proche des racines. Les champignons facilitent la nutrition des plantes qui extraient les métaux. Certaines bactéries peuvent aussi transformer ces métaux, comme l'illustre la réduction de $\mathrm{Hg}^{2+}$ en $\mathrm{Hg}^{0}$ étudiée en partie I. L'élément mercure est conservé. Pour les polluants constitués de molécules complexes, le document 8 suggère que l'action conjointe des trois partenaires peut accélérer leur dégradation.

**Conclusion.** La métaremédiation est prometteuse parce que les organismes se complètent et que leurs interactions peuvent renforcer la dépollution. **Il faut donc évaluer l'efficacité de l'association sur le site contaminé.** Dans le cas des métaux, cette approche peut se prolonger par la valorisation des feuilles récoltées.

> [!METHODE]
> Structure d'une bonne synthèse (C5) : définir le terme clé → confronter les documents (ici les trois approches) en pesant atouts **et** limites → conclure par une prise de position justifiée. Chaque idée doit s'appuyer sur une donnée du texte (chiffre, exemple, auteur).

> [!PIEGE]
> Ne pas se contenter de **juxtaposer** les trois approches (les résumer l'une après l'autre) : la question demande d'**argumenter en faveur de la combinaison**. Le fil directeur est « pourquoi associer plutôt qu'isoler ».

## Bilan

**Méthodes à retenir** :

- **Types trophiques** : croiser source d'énergie (lumière/chimie) et source de carbone (minérale/organique) ; lire une croissance par le trouble du milieu (Q1).
- **Croissance bactérienne** : la phase exponentielle est la **droite** de $\ln D = f(t)$ ; $\mu$ est sa pente ; temps de génération $G = \ln 2/\mu$ ; harmoniser les unités avant comparaison (Q2–Q3).
- **Génie génétique** : extrémités cohésives d'une enzyme de restriction, clonage dans un vecteur, gène de sélection ($\mathrm{Kan^{R}}$), transformation, PCR sur colonie et électrophorèse (amplicon ciblé) ; distinguer « sélectionner un plasmide » et « sélectionner le recombinant » (Q5–Q9).
- **Purification** : logique fixer → laver → éluer d'une chromatographie d'affinité (Q10).
- **Spectrophotométrie et cinétique** : choix de $\lambda$ selon l'espèce qui absorbe, Beer-Lambert, vitesse initiale sur la portion linéaire, $v_{\max}$ au palier (Q11–Q15).

**Prérequis à revoir** : nomenclature des types trophiques ; courbe de croissance en milieu non renouvelé et calcul du temps de génération ; enzymes de restriction et clonage ; principe de la PCR et lecture d'un gel ; chromatographie d'affinité ; loi de Beer-Lambert ; vitesse initiale et saturation de l'enzyme.

**Questions classiques transposables** : lecture d'un type trophique dans un tableau de cultures (Q1) ; temps de génération à partir d'une courbe $\ln D = f(t)$ (Q3) ; rôle d'un gène de résistance dans une sélection (Q7) ; distinction vecteur vide / recombinant (Q9) ; choix d'une longueur d'onde de travail (Q11) ; détermination d'une $v_i$ et d'une $v_{\max}$ (Q14–Q15).

**Limites** : les valeurs tirées des documents 2, 4, 6 et 7 sont des lectures graphiques (bornes de la phase exponentielle, $\mu$, $G$, bandes du gel, période initiale, $v_i$, $v_{\max}$) ; elles sont données à titre indicatif.
