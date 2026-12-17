# Bac technologique STL — Biochimie, biologie et biotechnologies (novembre) 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b3a2982cccbb98968d157e94d5ce737057fa18ce#diff-64798f8a79261b5a61b989c2b693c5f193d67b65ee2c64fdcdad70217c9836fe) |

## Présentation du sujet

Épreuve d'enseignement de spécialité de Sciences et technologies de laboratoire, spécialité Biochimie, biologie et biotechnologies (sujet 25-TL3BNC1, session 2025, durée 3 h, calculatrice autorisée). Le sujet, intitulé « Le microbiote intestinal du nourrisson », comporte deux parties et **19 questions**.

**Découpage et notions mobilisées :**

- **Partie I — Questionnement scientifique et technologique (2 h 30)** :
  - *1. Diversité microbienne du lait maternel (Q1–Q6)* : structure de l'ADN et principe de la PCR, lecture de la courbe d'activité d'une enzyme, qPCR et Ct, courbe d'étalonnage, lecture d'histogrammes d'abondance ;
  - *2. Effet des oligosaccharides HMO (Q7–Q12)* : hydrolyse enzymatique, devenir des monomères, lecture d'un graphique dose-réponse, interactions moléculaires ligand–récepteur et compétition ;
  - *3. Influence du lait maternel (Q13)* : synthèse intermédiaire de compétence C5 ;
  - *4. Croissance de Lactobacillus rhamnosus GG (Q14–Q18)* : milieu de culture, préculture, courbe de croissance, calcul de concentration et de volume ;
- **Partie II — Question de synthèse (30 min, Q19)** : exploitation des trois extraits du document 8 (Inserm, thèse de Juliette Delvoye, OMA) pour argumenter une position nuancée.

**Barème indicatif par compétence :** C1 (analyser) 4 points, C2 (calculer) 2 points, C3 (interpréter) 5 points, C4 (argumenter) 3 points, C5 (synthèse) 5 points, C6 (communiquer) 1 point.

**Difficulté et gestion du temps :** le sujet est long mais sans difficulté calculatoire : il repose surtout sur la **lecture rigoureuse des documents**. Les lectures graphiques (Q3, Q4) précèdent les calculs (Q14, Q17, Q18). Les questions d'interprétation (Q2, Q6, Q10) demandent de citer des valeurs lues. Les réponses aux questions d'argumentation (Q9, Q12, Q16) et de synthèse (Q13, Q19) doivent être rédigées en paragraphes organisés, avec les mots-clés attendus. Prévoir environ 2 h 30 pour la partie I (dont 10 à 15 min pour la synthèse Q13) et 30 min pour Q19, avec une relecture finale.

**Questions abordables à ne pas manquer :** Q1 (cours), Q3–Q4 (lectures graphiques), Q7 (tableau), Q14 (produit), Q17–Q18 (calculs directs), Q19 (documents explicites).

## Partie I — Questionnement scientifique et technologique

Cette partie enchaîne une étude de biologie moléculaire appliquée au lait maternel (Q1–Q6), une étude biochimique des oligosaccharides du lait (Q7–Q12), une synthèse intermédiaire (Q13), puis une étude microbiologique de croissance bactérienne (Q14–Q18). **Rappel de cours :** la PCR est une amplification *in vitro* d'un segment d'ADN en cycles successifs (dénaturation, hybridation, élongation) ; la qPCR suit cette amplification en temps réel par fluorescence et permet de quantifier l'ADN initial à partir du Ct ; une enzyme possède une température optimale d'activité ; l'hydrolyse d'un oligosaccharide libère ses monomères et consomme une molécule d'eau par liaison rompue ; l'adhésion bactérienne repose sur une reconnaissance spécifique entre adhésines et glycanes de surface.

**1. Diversité microbienne du lait maternel**

**1.1. Analyse quantitative d'échantillons par qPCR**

### Q1
> [!INDICATION]
> Relier chaque température à un événement moléculaire sur la double hélice d'ADN.

> [!INDICATION]
> À 95 °C, penser aux liaisons hydrogène entre bases complémentaires ; à 55 °C, à la complémentarité amorce–cible ; à 72 °C, au rôle de la polymérase.

#### Solution
Le document 1 présente un cycle de PCR en trois étapes, chacune imposée par une température.

**Étape 1 (95 °C) : dénaturation.** Les deux brins de la double hélice d'ADN se séparent par rupture des liaisons hydrogène qui relient les bases complémentaires (adénine–thymine, guanine–cytosine). Chaque brin peut alors servir de matrice.

**Étape 2 (55 °C) : hybridation (appariement).** Les deux amorces s'apparient par complémentarité des bases, chacune sur un brin différent, aux deux extrémités de la région à amplifier.

**Étape 3 (72 °C) : élongation.** La Taq polymérase synthétise, à partir de chaque amorce, le brin complémentaire en ajoutant les désoxyribonucléotides complémentaires du brin matrice (synthèse dans le sens 5'→3'). À la fin du cycle, chaque molécule d'ADN cible a été dupliquée.

> [!METHODE]
> Pour décrire une étape de PCR, toujours associer : la température, l'événement moléculaire (rupture ou formation de liaisons hydrogène, synthèse) et le rôle des acteurs (brins, amorces, polymérase). Les trois étapes se retiennent dans l'ordre « dénaturer – hybrider – élonger ».

> [!PIEGE]
> Ne pas confondre les liaisons hydrogène (entre bases, rompues à 95 °C) et les liaisons phosphodiester (squelette du brin, non rompues par la chaleur). La PCR sépare les brins, elle ne coupe pas l'ADN.

### Q2
> [!INDICATION]
> Lire le maximum de la courbe et le comparer à la température de l'étape 3.

> [!INDICATION]
> Observer comment varie l'activité de l'enzyme de part et d'autre de son optimum.

#### Solution
La courbe du document 1 donne l'activité de la Taq polymérase en fonction de la température. Elle est quasi nulle vers 30–40 °C, croît fortement de 50 à 65 °C, atteint son maximum (un peu au-dessus de 100 % sur le graphique) entre 70 et 75 °C, puis chute au-delà (≈ 80 % à 80 °C, ≈ 50 % à 85 °C). Le maximum de la courbe correspond à la température optimale de l'enzyme. L'étape 3 est donc conduite à 72 °C, proche de cet optimum (70–75 °C), pour que l'élongation soit la plus rapide possible.

> [!METHODE]
> « Expliquer un choix expérimental à partir d'une courbe » : localiser le point de fonctionnement sur la courbe (ici 72 °C), le comparer au maximum (optimum) et au comportement aux températures extrêmes.

> [!PIEGE]
> La thermorésistance de la Taq polymérase lui permet de rester fonctionnelle après la dénaturation de l'ADN. La courbe s'arrête vers 85 °C et ne donne aucune mesure à 95 °C.

### Q3
> [!INDICATION]
> Sur la figure 1, repérer la courbe de l'étalon à 10⁷ copies initiales et l'endroit où elle franchit le seuil de positivité.

> [!INDICATION]
> Le Ct se lit sur l'axe des abscisses, au premier cycle où la fluorescence dépasse le seuil.

#### Solution
Sur la figure 1 du document 2, l'intersection de la courbe de l'étalon à 10⁷ copies avec la droite du seuil de positivité se situe un peu avant la graduation 20 de l'axe des abscisses.

$$\boxed{\text{Ct} \approx 18\ \text{cycles}}$$

La figure 2 indique plutôt 16 à 17 cycles pour ce même étalon. Les deux graphiques concordent imparfaitement. On retient ici la lecture directe du seuil sur la figure 1, comme l'indique le document.

> [!METHODE]
> Le Ct est un **nombre de cycles**, pas une intensité : on lit toujours sur l'axe des abscisses de la figure 1, ou directement sur la courbe d'étalonnage de la figure 2.

> [!PIEGE]
> Ne pas confondre le Ct (cycle de franchissement du seuil) avec la valeur de fluorescence au plateau. Plus la quantité initiale est grande, plus le Ct est petit.

### Q4
> [!INDICATION]
> Utiliser la figure 2 : Ct en ordonnée, nombre de copies en abscisse, sur une échelle logarithmique.

> [!INDICATION]
> Placer Ct = 20 sur l'axe vertical, puis lire l'abscisse correspondante en interpolant entre deux points connus.

#### Solution
Sur la courbe d'étalonnage (figure 2), on place Ct = 20 sur l'axe des ordonnées et on lit l'abscisse correspondante. Elle se situe entre les points 10⁵ (Ct ≈ 24) et 10⁷ (Ct ≈ 16–17) : chaque décade de copies en plus fait perdre environ 4 cycles, si bien que Ct = 20 correspond au point intermédiaire, soit 10⁶ copies.

$$\boxed{N_0 \approx 10^6 \text{ copies d'ADN cible}}$$

> [!METHODE]
> Sur une échelle logarithmique, deux graduations successives correspondent ici à une multiplication par 10. À mi-chemin entre 10⁵ et 10⁷, on lit donc 10⁶.

> [!PIEGE]
> La droite est décroissante. À chaque multiplication par 10 du nombre initial de copies, le Ct diminue d'environ 4 cycles.

### Q5
> [!INDICATION]
> Comparer ce que l'on mesure à la fin de la réaction (PCR classique) et ce que l'on mesure pendant la réaction (qPCR).

#### Solution
La PCR quantitative en temps réel permet de **quantifier** l'ADN cible initial : le suivi continu de la fluorescence fournit le Ct, et la courbe d'étalonnage relie Ct à la quantité initiale de copies. La PCR en point final permet ici de détecter l'amplicon en fin de réaction, sans fournir de Ct. Sa lecture est essentiellement qualitative.

> [!METHODE]
> Pour justifier l'intérêt d'une technique, comparer ce que permettent de déterminer les mesures obtenues avec chacune des deux techniques.

**1.2. Utilisation de la qPCR pour mettre en évidence la diversité microbienne dans le lait maternel**

### Q6
> [!INDICATION]
> Comparer les barres blanches (10 jours) et noires (90 jours) groupe par groupe.

> [!INDICATION]
> Distinguer ce qui change en quantité (hauteur des barres) de ce qui change dans la liste des groupes détectés.

#### Solution
Le document 3 compare l'abondance (en milliers de copies d'ADN cible) de différents groupes bactériens dans le lait prélevé 10 jours et 90 jours après l'accouchement.

**Évolution quantitative.** De 10 à 90 jours, le nombre de copies d'ADN cible de *Streptococcus* passe d'environ 550 000 à 725 000. Celui de *Staphylococcus* passe d'environ 150 000 à 30 000, soit une division par cinq. Il diminue légèrement pour les Gemellaceae (18 000 à 15 000) et augmente pour *Veillonella* (1 000 à 6 000).

**Évolution qualitative.** On détecte quatre groupes à 10 jours et dix à 90 jours. Parmi les six groupes détectés uniquement dans le second échantillon figurent *Rothia* (environ 10 000 copies), *Acinetobacter*, *Granulicatella* et *Methylobacterium*.

La composition du microbiote du lait maternel évolue donc à la fois **qualitativement** (diversité des groupes détectés) et **quantitativement** (variation des abondances) au cours du temps.

> [!METHODE]
> Pour chaque échantillon, relever les groupes détectés (aspect qualitatif), puis comparer les hauteurs des barres pour les groupes communs (aspect quantitatif).

> [!PIEGE]
> L'axe vertical est gradué en **milliers** de copies. Une barre à 550 correspond à 550 000 copies. Oublier le facteur 10³ fausse tous les ordres de grandeur.

**2. Effet d'oligosaccharides sur le microbiote intestinal du nourrisson**

### Q7
> [!INDICATION]
> Croiser la colonne « glycosidases sécrétées par le tube digestif du nourrisson » avec les liaisons du HMO.

> [!INDICATION]
> Quelles liaisons les enzymes présentes dans la colonne « nourrisson » peuvent-elles hydrolyser ?

#### Solution
Parmi les dix glycosidases répertoriées dans le document 4, seule la lactase (β1-4 galactosidase, enzyme 9) est indiquée comme présente dans la colonne « nourrisson ». La liaison 9 correspond à celle qui unit le galactose au glucose. Les glycosidases sont spécifiques des liaisons qu'elles hydrolysent. Faute des autres enzymes, la plupart des liaisons du HMO restent intactes. Le HMO est donc peu dégradé par le système digestif du nourrisson.

> [!METHODE]
> Un tableau de présence/absence se lit en croisant les lignes (enzymes) et les colonnes (qui possède l'enzyme). Ici, la colonne « nourrisson » ne contient qu'un « + » : c'est l'argument central.

### Q8
> [!INDICATION]
> Compter les monomères de chaque type sur le schéma du document 4, en s'aidant de la légende des formes et couleurs.

> [!INDICATION]
> Une hydrolyse complète rompt toutes les liaisons glycosidiques ; chaque rupture consomme une molécule d'eau.

#### Solution
D'après la représentation schématique du document 4, le HMO est un oligosaccharide ramifié constitué de dix résidus osidiques : un glucose, trois galactoses, deux N-acétylglucosamines, deux fucoses et deux acides sialiques, reliés par neuf liaisons glycosidiques. Son hydrolyse complète par les glycosidases des bifidobactéries rompt toutes ces liaisons et consomme une molécule d'eau par liaison rompue :

$$\boxed{\text{HMO} + 9\,\mathrm{H_2O} \rightarrow 1\ \text{glucose} + 3\ \text{galactose} + 2\ \text{N-acétylglucosamine} + 2\ \text{fucose} + 2\ \text{acide sialique}}$$

> [!METHODE]
> Compter les monomères et les liaisons sur le schéma. Dans une structure ramifiée sans boucle comme celle du document 4, chaque résidu ajouté au premier forme une liaison. L'hydrolyse consomme une molécule d'eau par liaison rompue.

> [!PIEGE]
> Ne pas oublier l'eau : une hydrolyse n'est pas une simple dissociation. Une molécule de H₂O est consommée par liaison osidique rompue.

### Q9
> [!INDICATION]
> Suivre le devenir de chaque monomère indiqué dans la colonne de droite du tableau.

> [!INDICATION]
> Comparer les deux colonnes du tableau des glycosidases. Quel avantage les bifidobactéries peuvent-elles tirer des HMO qui arrivent dans l'intestin ?

#### Solution
Les HMO, peu dégradés par les enzymes du nourrisson (Q7), restent en grande partie disponibles dans le côlon. Le document 4 indique que la population de bifidobactéries étudiée possède les dix glycosidases répertoriées. Ces bactéries peuvent donc hydrolyser le HMO et utiliser les monomères libérés.

- **Glucose, galactose et fucose** : catabolisme énergétique et anabolisme — source de carbone et d'énergie pour la croissance bactérienne.
- **N-acétylglucosamine** : anabolisme du peptidoglycane — synthèse de la paroi bactérienne.
- **Acide sialique** : constituant des membranes cellulaires.

Les HMO constituent donc un **substrat sélectif** qui peut favoriser la multiplication des bifidobactéries dans le tube digestif du nourrisson. Cet avantage nutritionnel peut contribuer à leur forte abondance (près de 50 % des germes intestinaux).

> [!METHODE]
> Pour expliquer comment un substrat favorise une population, relier les enzymes dont elle dispose aux produits libérés et à leur utilisation par les cellules. Le tableau ne renseigne pas sur les enzymes des autres populations bactériennes.

> [!PIEGE]
> Distinguer les **prébiotiques**, tels les HMO qui favorisent certaines bactéries, des **probiotiques**, qui sont des microorganismes vivants.

### Q10
> [!INDICATION]
> Décrire l'évolution de la hauteur des barres quand la concentration en 2'FL augmente.

> [!INDICATION]
> Appuyer la description par des valeurs lues pour au moins trois concentrations.

#### Solution
Le graphique du document 5 donne la colonisation du tapis cellulaire par *Campylobacter jejuni* (en UFC·g⁻¹ ×10⁵) en fonction de la concentration en 2'FL. La colonisation diminue régulièrement quand la concentration augmente : environ 6,8×10⁵ UFC·g⁻¹ sans HMO, 4,6×10⁵ à 0,5 mg·mL⁻¹, 3,2×10⁵ à 1 mg·mL⁻¹, 1,3×10⁵ à 2 mg·mL⁻¹ et 0,6×10⁵ à 5 mg·mL⁻¹. La concentration en HMO a donc bien un effet : plus elle est élevée, plus la colonisation des cellules intestinales par la bactérie pathogène est faible.

> [!METHODE]
> « Montrer qu'un facteur a un effet » : décrire la tendance (monotone décroissante ici) puis l'illustrer par des valeurs lues. Comparer notamment chaque valeur à celle du témoin sans HMO.

### Q11
> [!INDICATION]
> Observer le schéma « Sans HMO » : qu'est-ce qui relie la bactérie à la cellule épithéliale ?

> [!INDICATION]
> Repérer ce que porte la protéine membranaire à la surface de la cellule intestinale.

#### Solution
En l'absence de HMO, les bactéries pathogènes adhèrent aux cellules épithéliales intestinales : des molécules de leur surface, appelées adhésines, reconnaissent spécifiquement les résidus osidiques des glycanes portés par les glycoprotéines membranaires de l'épithélium. Cette interaction ligand–récepteur, par complémentarité de forme, permet à la bactérie de se fixer puis de coloniser le tapis cellulaire.

> [!METHODE]
> Décrire une interaction moléculaire = nommer les deux partenaires (adhésine bactérienne, glycane membranaire), le type de liaison (reconnaissance spécifique, complémentarité) et sa conséquence (adhésion).

### Q12
> [!INDICATION]
> Comparer « Sans HMO » et « Avec HMO » : où se fixent les bactéries dans chaque cas ?

> [!INDICATION]
> Rechercher une même succession de symboles à l'extrémité du glycane membranaire et sur une branche du HMO.

#### Solution
Sur le schéma du document 5, le glycane de surface et une branche du HMO présentent le même motif terminal (rond bleu, rond jaune, carré bleu).

**Hypothèse.** Les adhésines des bactéries pathogènes pourraient reconnaître ce motif et se lier aux HMO libres, qui joueraient le rôle de **leurres**. La compétition entre les HMO et les glycanes membranaires pour les mêmes adhésines réduirait la fixation des bactéries aux cellules intestinales. Cette hypothèse concorde avec la Q10. La colonisation diminue et reste mesurable même à la plus forte concentration testée.

> [!METHODE]
> Pour justifier une hypothèse de compétition, identifier le motif commun aux deux molécules et préciser à quel partenaire elles pourraient toutes deux se lier.

> [!PIEGE]
> Le schéma suggère une diminution de l'**adhésion**. Il ne montre ni la destruction de *Campylobacter* ni la disparition complète de la colonisation.

**3. Influence du lait maternel sur le microbiote intestinal du nourrisson**

### Q13
> [!INDICATION]
> Reprendre les conclusions de Q6, Q9 et Q12 et les organiser en trois rôles complémentaires du lait.

> [!INDICATION]
> Distinguer ce que le lait apporte directement au nourrisson des deux effets des HMO étudiés dans les documents 4 et 5.

#### Solution
Trois arguments relient la composition du lait maternel au microbiote intestinal du nourrisson.

1. **Le lait maternel est lui-même un réservoir de microorganismes.** La qPCR met en évidence différents groupes bactériens dont la diversité et l'abondance évoluent avec le temps (document 3). Le lait peut ainsi apporter des microorganismes au nourrisson et contribuer à la mise en place de son microbiote.

2. **Le lait contient des HMO peu dégradés par le nourrisson** (document 4). Ces oligosaccharides restent en grande partie disponibles dans le côlon et servent de substrat sélectif aux bifidobactéries, capables de les hydrolyser et d'utiliser les monomères (glucose, galactose, fucose, N-acétylglucosamine, acide sialique) pour leur croissance. Ils favorisent ainsi la multiplication des bifidobactéries, qui représentent environ 50 % des germes intestinaux du nourrisson.

3. **Les HMO peuvent limiter la colonisation de l'épithélium par des bactéries pathogènes.** Dans le document 5, la colonisation par *Campylobacter jejuni* diminue quand la concentration en 2'FL augmente. Les HMO pourraient jouer le rôle de leurres pour les adhésines bactériennes.

En conclusion, la composition biochimique du lait maternel (HMO) et sa composition microbienne orientent la mise en place d'un microbiote intestinal riche en bifidobactéries et moins colonisé par les pathogènes.

> [!METHODE]
> Une synthèse C5 ne recopie pas les documents : elle **classe** les informations en fonctions (inoculation, nutrition sélective, protection) et termine par une phrase de conclusion qui répond à la question posée.

**4. Étude de la croissance d'un microorganisme identifié comme probiotique possible**

**4.1. Préculture de la souche**

### Q14
> [!INDICATION]
> Traduire « 10 % (volume/volume) pour un volume final de 200 µL » en un produit.

#### Solution
La préculture est réalisée à 10 % (volume/volume) pour un volume final de 200 µL (document 6 ; même proportion pour la culture en puits, document 7). Le volume d'inoculum vaut donc :

$$V = \frac{10}{100} \times 200\,\mu\mathrm{L}$$

$$\boxed{V = 20\,\mu\mathrm{L}}$$

> [!PIEGE]
> Le volume final est de 200 µL **dans le puits** : l'inoculum (20 µL) est compris dans ces 200 µL, il ne s'ajoute pas à eux. Les 180 µL restants sont du bouillon MRS stérile.

### Q15
> [!INDICATION]
> Confronter chaque exigence de la souche (ions, pH, oxygène, substrat) à la composition du bouillon MRS.

> [!INDICATION]
> Le milieu est-il ordinaire ou enrichi ? Que contiennent les peptones et l'extrait de levure ?

#### Solution
Les bactéries peuvent cultiver dans le bouillon MRS car ce milieu fournit tout ce qu'exige la souche.

- **Ions sulfate, magnésium et manganèse** : apportés par le sulfate de magnésium (0,20 g·L⁻¹) et le sulfate de manganèse (0,05 g·L⁻¹).
- **Caractère acidophile** : le pH du milieu (5,4 ± 0,2) est acide, ce qui convient à la souche.
- **Caractère aéro-anaérobie facultatif** : l'incubation en aérobiose à 37 °C est compatible.
- **Fermentation** du glucose (20 g·L⁻¹), substrat fermentescible que la souche peut utiliser.
- **« Ne cultivent pas en milieu ordinaire »** : le MRS est un milieu enrichi (peptones 20 g·L⁻¹, extrait de levure 5 g·L⁻¹) apportant acides aminés, vitamines et facteurs de croissance.

La température de 37 °C correspond à la température d'incubation physiologique.

> [!METHODE]
> Question « expliquer pourquoi la culture réussit » : reprendre point par point les exigences énoncées dans le texte introductif et montrer que chaque composant du milieu y répond. La réponse se construit par confrontation texte/milieu, sans connaissance extérieure.

**4.2. Culture de la souche**

### Q16
> [!INDICATION]
> Comparer les phases de croissance avec et sans préculture (document 7).

> [!INDICATION]
> Quand l'atténuance commence-t-elle à augmenter dans la culture suivie sur le graphique ? Comparer avec la durée de latence indiquée sous la courbe.

#### Solution
La préculture de 16 h dans le même milieu permet aux bactéries de s'y adapter (document 6). Sans préculture, le document 7 indique une phase de latence de 1,5 h. Avec préculture, l'atténuance augmente dès la première demi-heure, d'environ 0,11 à 0,18. Aucune phase de latence n'est perceptible sur la courbe. L'atténuance est déjà proche du plateau vers 4 h, alors que la phase stationnaire commence à 5 h sans préculture.

La préculture permet donc **un démarrage plus rapide de la croissance**. Ces données ne permettent pas de comparer les quantités finales de biomasse.

> [!METHODE]
> Relier l'adaptation au milieu à un indice mesurable sur la courbe, ici la hausse de l'atténuance dès le premier intervalle représenté.

> [!PIEGE]
> La courbe décrit la culture qui suit la préculture. Elle ne permet pas d'identifier la phase de croissance des bactéries à la fin des 16 h de préculture.

### Q17
> [!INDICATION]
> Lire D₅₉₀ à t = 2 h sur la courbe de croissance.

> [!INDICATION]
> Appliquer la donnée : 1 unité d'atténuance correspond à 10⁹ bactéries·mL⁻¹.

#### Solution
À t = 2 h sur la courbe du document 7, le point se situe entre les graduations 0,46 et 0,48, plus près de 0,48. On retient donc D₅₉₀ ≈ 0,48 à la graduation la plus proche. Une unité d'atténuance correspond à 1×10⁹ bactéries·mL⁻¹.

$$C_N(\text{bactéries}\,;\,\text{milieu}) \approx 0{,}48 \times 10^{9}\ \text{bactéries}\cdot\text{mL}^{-1}$$

$$\boxed{C_{N} \approx 4{,}8\times10^{8}\ \text{bactéries}\cdot\text{mL}^{-1}}$$

> [!METHODE]
> La proportionnalité donnée par l'énoncé se traduit par $C_N = D_{590}\times 10^9$ lorsque $C_N$ est exprimée en bactéries·mL⁻¹. Vérifier l'unité et l'ordre de grandeur du résultat.

> [!PIEGE]
> La mesure d'atténuance est optique : elle ne compte pas les bactéries, elle est **proportionnelle** à leur concentration (aux faibles valeurs). C'est la donnée du sujet qui permet la conversion.

### Q18
> [!INDICATION]
> Le nombre de bactéries d'un sachet vaut 10 milliards : l'écrire en écriture scientifique.

> [!INDICATION]
> Distinguer le volume total correspondant à la concentration de Q17 et le volume de milieu seul avant ajout de l'inoculum (Q14).

#### Solution
Pour un sachet, il faut N = 10 milliards = 1×10¹⁰ bactéries. La concentration de Q17 se rapporte au volume total de culture après 2 h, inoculum compris. On calcule donc ce volume par le rapport $V = N/C_N$.

$$V \approx \frac{1\times10^{10}}{4{,}8\times10^{8}}\ \text{mL} \approx 20{,}8\ \text{mL}$$

$$\boxed{V \approx 21\ \text{mL de culture}}$$

Si l'on entend par « milieu à ensemencer » le bouillon seul avant ajout de l'inoculum, il représente 90 % du volume total (Q14), soit $0{,}90 \times 20{,}8 \approx 19\ \text{mL}$.

> [!METHODE]
> Le quotient $N/C_N$ donne le volume de la suspension dont on connaît la concentration. Vérifier la cohérence des unités : bactéries divisées par bactéries·mL⁻¹ donnent des mL.

> [!PIEGE]
> « 10 milliards » s'écrit 10×10⁹ = 1×10¹⁰ et non 10⁹.

## Partie II — Question de synthèse

### Q19
> [!INDICATION]
> Relever dans le document 8 les éléments qui plaident pour l'utilisation des probiotiques et ceux qui en montrent les limites.

> [!INDICATION]
> Organiser la réponse en deux temps — pertinence, puis limites — et terminer par une position nuancée qui cible l'indication réellement soutenue par les données.

> [!INDICATION]
> Comparer les critères étudiés dans le document 8. Une modification du microbiote, la prévention de l'eczéma et celle de l'ensemble des allergies sont-elles équivalentes ?

#### Solution
La définition du document 8 pose les probiotiques comme des microorganismes vivants qui, ingérés en quantité adéquate, apportent un bénéfice à l'organisme. Plusieurs éléments plaident en faveur de leur utilisation préventive chez le nourrisson. Le microbiote intestinal peut moduler les réponses immunitaires et inflammatoires et influencer le développement de l'allergie. La partie I rapporte une corrélation entre l'absence de *Lactobacillus rhamnosus* GG et l'apparition de l'eczéma du nourrisson. Cette corrélation ne suffit pas à établir qu'une supplémentation en cette souche préviendrait l'eczéma. Les probiotiques peuvent aussi moduler les réponses immunitaires. Dans l'extrait du document 8, l'Organisation mondiale de l'allergie (OMA) conclut à un avantage probable de leur supplémentation dans la prévention spécifique de l'eczéma du nourrisson.

Cependant, les données du document 8 en montrent les limites. Dans l'étude citée par Juliette Delvoye, les différences de microbiote entre les nourrissons recevant un lait enrichi en bifidobactéries et ceux recevant un lait standard ne persistent que quelques semaines. La supplémentation étudiée ne compense donc pas durablement les différences de microbiote entre les enfants allaités et ceux qui reçoivent un lait artificiel.

De plus, les résultats rapportés par l'OMA ne démontrent pas de réduction du risque d'allergie en général. La prévalence des maladies allergiques passe d'environ 10 % en l'absence d'antécédent chez les parents, frères et sœurs à 20 à 30 % lorsqu'un apparenté au premier degré est allergique. Ces chiffres décrivent la fréquence des allergies selon les antécédents familiaux. Ils ne mesurent pas l'efficacité des probiotiques.

En conclusion, d'après le document 8, **un bénéfice préventif paraît probable pour l'eczéma du nourrisson**. Les données présentées ne permettent ni d'étendre ce bénéfice à toutes les allergies ni de conclure qu'un lait enrichi en bifidobactéries modifie durablement le microbiote.

> [!METHODE]
> Organiser la synthèse autour des arguments favorables et des limites. Relier chaque affirmation à un élément précis du dossier (étude, recommandation, définition) et préciser dans la conclusion l'indication pour laquelle un bénéfice paraît probable.

> [!PIEGE]
> Distinguer un bénéfice probable pour l'eczéma d'un effet démontré sur l'ensemble des allergies. Une corrélation entre la présence d'une souche et l'état de santé ne démontre pas un lien de causalité.

## Bilan

**Méthodes à retenir :**

- **PCR et qPCR** : les trois étapes (dénaturation 95 °C, hybridation 55 °C, élongation 72 °C) et leur signification moléculaire ; la température d'élongation correspond à l'optimum d'activité de la Taq polymérase. Le Ct diminue quand la quantité initiale augmente ; la courbe d'étalonnage Ct = f(log N₀) quantifie l'ADN (ici ≈ 4 cycles par décade : 10⁷ → Ct ≈ 18 sur la figure 1 ; Ct = 20 → 10⁶ copies).
- **Lecture de documents** : décrire une tendance puis l'illustrer par des valeurs (Q6, Q10) ; toujours vérifier les unités et les facteurs d'échelle (milliers de copies, ×10⁵ UFC·g⁻¹).
- **Hydrolyse enzymatique** : croiser un tableau présence/absence d'enzymes pour expliquer la résistance d'un substrat ; compter une molécule d'eau par liaison hydrolysée ; relier le devenir des monomères (énergie, peptidoglycane, membranes) au caractère sélectif du substrat (prébiotique).
- **Interactions moléculaires** : adhésine–glycane, reconnaissance spécifique ; le mécanisme du leurre soluble (compétition) pourrait expliquer la diminution de l'adhésion en présence de HMO.
- **Microbiologie** : un milieu de culture doit répondre aux exigences de la souche (ions, pH, oxygène, substrat, facteurs de croissance). Ici, la préculture raccourcit la latence observée. La relation $C_N = D_{590}\times 10^9$ donne la concentration en bactéries·mL⁻¹ et $V = N/C_N$ le volume total de culture en mL.
- **Question de synthèse** : classer les arguments du dossier en deux thèmes imposés par l'énoncé, citer les sources sans les paraphraser, conclure par une position nuancée et ciblée.

**Prérequis à revoir :** structure de l'ADN et complémentarité des bases ; principe de la PCR et rôle des amorces ; signification du Ct ; hydrolyse des osides ; adhésines et glycanes de surface ; composition d'un milieu de culture et phases de croissance ; conversions d'unités (milliers, milliards, UFC, unités d'atténuance).

**Questions classiques transposables :** lecture d'une courbe d'activité enzymatique (Q2), lecture du Ct et utilisation d'une courbe d'étalonnage (Q3–Q4), comparaison de deux échantillons sur histogramme (Q6), bilan d'hydrolyse (Q8), graphique dose-réponse (Q10), mécanisme de compétition/leurre (Q12), calcul d'inoculum et de volume à partir d'une concentration (Q14, Q17–Q18), synthèse « bénéfices/limites » d'une application thérapeutique (Q19).
