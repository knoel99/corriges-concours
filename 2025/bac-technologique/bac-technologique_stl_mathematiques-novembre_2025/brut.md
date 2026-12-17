# Bac technologique STL — Biochimie, biologie et biotechnologies (novembre) 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b3a2982cccbb98968d157e94d5ce737057fa18ce#diff-db9be0bf7a5e50b1538790d967885cc001099d3450fb57018b89804abe98067f) |

## Présentation du sujet

Épreuve d'enseignement de spécialité de Sciences et technologies de laboratoire, spécialité Biochimie, biologie et biotechnologies (sujet 25-TL3BNC1, session 2025, durée 3 h, calculatrice autorisée). Le sujet, intitulé « Le microbiote intestinal du nourrisson », comporte deux parties et **19 questions** :

- **Partie I — Questionnement scientifique et technologique** (2 h 30), en quatre blocs : diversité microbienne du lait maternel étudiée par PCR et qPCR (Q1–Q6), effet des oligosaccharides HMO sur le microbiote intestinal (Q7–Q12), synthèse intermédiaire sur le lien lait maternel–microbiote (Q13), croissance de *Lactobacillus rhamnosus* GG (Q14–Q18) ;
- **Partie II — Question de synthèse** (30 min) : pertinence et limites de l'utilisation des probiotiques chez le nourrisson (Q19).

Les compétences évaluées sont réparties ainsi : C1 analyser un document (4 points), C2 effectuer les calculs (2 points), C3 interpréter des données (5 points), C4 argumenter un choix technique (3 points), C5 élaborer une synthèse (5 points), C6 communiquer à l'écrit (1 point). Le sujet mobilise la structure de l'ADN et la PCR, la lecture de courbes et d'histogrammes, l'hydrolyse enzymatique, les interactions moléculaires ligand–récepteur, la microbiologie (milieu de culture, courbe de croissance) et le calcul de concentrations et de volumes.

## Partie I — Questionnement scientifique et technologique

**1. Diversité microbienne du lait maternel**

**1.1. Analyse quantitative d'échantillons par qPCR**

### Q1
#### Solution
Le document 1 présente un cycle de PCR en trois étapes, chacune imposée par une température.

**Étape 1 (95 °C) : dénaturation.** Les deux brins de la double hélice d'ADN se séparent par rupture des liaisons hydrogène qui relient les bases complémentaires (adénine–thymine, guanine–cytosine). Chaque brin peut alors servir de matrice.

**Étape 2 (55 °C) : hybridation (appariement).** Les deux amorces s'apparient par complémentarité des bases, chacune sur un brin différent, aux deux extrémités de la région à amplifier.

**Étape 3 (72 °C) : élongation.** La Taq polymérase synthétise, à partir de chaque amorce, le brin complémentaire en ajoutant les désoxyribonucléotides complémentaires du brin matrice (synthèse dans le sens 5'→3'). À la fin du cycle, chaque molécule d'ADN cible a été dupliquée.

### Q2
#### Solution
La courbe du document 1 donne l'activité de la Taq polymérase en fonction de la température. Elle est quasi nulle vers 30–40 °C, croît fortement de 50 à 65 °C, atteint son maximum (un peu au-dessus de 100 % sur le graphique) entre 70 et 75 °C, puis chute au-delà (≈ 80 % à 80 °C, ≈ 50 % à 85 °C). Le maximum de la courbe correspond à la température optimale de l'enzyme. L'étape 3 est donc conduite à 72 °C, proche de cet optimum (70–75 °C), pour que l'élongation soit la plus rapide possible.

### Q3
#### Solution
Sur la figure 1 du document 2, l'intersection de la courbe de l'étalon à 10⁷ copies avec la droite du seuil de positivité se situe un peu avant la graduation 20 de l'axe des abscisses.

$$\boxed{\text{Ct} \approx 18\ \text{cycles}}$$

La figure 2 indique plutôt 16 à 17 cycles pour ce même étalon. Les deux graphiques concordent imparfaitement. On retient ici la lecture directe du seuil sur la figure 1, comme l'indique le document.

### Q4
#### Solution
Sur la courbe d'étalonnage (figure 2), on place Ct = 20 sur l'axe des ordonnées et on lit l'abscisse correspondante. Elle se situe entre les points 10⁵ (Ct ≈ 24) et 10⁷ (Ct ≈ 16–17) : chaque décade de copies en plus fait perdre environ 4 cycles, si bien que Ct = 20 correspond au point intermédiaire, soit 10⁶ copies.

$$\boxed{N_0 \approx 10^6 \text{ copies d'ADN cible}}$$

### Q5
#### Solution
La PCR quantitative en temps réel permet de **quantifier** l'ADN cible initial : le suivi continu de la fluorescence fournit le Ct, et la courbe d'étalonnage relie Ct à la quantité initiale de copies. La PCR en point final permet ici de détecter l'amplicon en fin de réaction, sans fournir de Ct. Sa lecture est essentiellement qualitative.

**1.2. Utilisation de la qPCR pour mettre en évidence la diversité microbienne dans le lait maternel**

### Q6
#### Solution
Le document 3 compare l'abondance (en milliers de copies d'ADN cible) de différents groupes bactériens dans le lait prélevé 10 jours et 90 jours après l'accouchement.

**Évolution quantitative.** De 10 à 90 jours, le nombre de copies d'ADN cible de *Streptococcus* passe d'environ 550 000 à 725 000. Celui de *Staphylococcus* passe d'environ 150 000 à 30 000, soit une division par cinq. Il diminue légèrement pour les Gemellaceae (18 000 à 15 000) et augmente pour *Veillonella* (1 000 à 6 000).

**Évolution qualitative.** On détecte quatre groupes à 10 jours et dix à 90 jours. Parmi les six groupes détectés uniquement dans le second échantillon figurent *Rothia* (environ 10 000 copies), *Acinetobacter*, *Granulicatella* et *Methylobacterium*.

La composition du microbiote du lait maternel évolue donc à la fois **qualitativement** (diversité des groupes détectés) et **quantitativement** (variation des abondances) au cours du temps.

**2. Effet d'oligosaccharides sur le microbiote intestinal du nourrisson**

### Q7
#### Solution
Parmi les dix glycosidases répertoriées dans le document 4, seule la lactase (β1-4 galactosidase, enzyme 9) est indiquée comme présente dans la colonne « nourrisson ». La liaison 9 correspond à celle qui unit le galactose au glucose. Les glycosidases sont spécifiques des liaisons qu'elles hydrolysent. Faute des autres enzymes, la plupart des liaisons du HMO restent intactes. Le HMO est donc peu dégradé par le système digestif du nourrisson.

### Q8
#### Solution
D'après la représentation schématique du document 4, le HMO est un oligosaccharide ramifié constitué de dix résidus osidiques : un glucose, trois galactoses, deux N-acétylglucosamines, deux fucoses et deux acides sialiques, reliés par neuf liaisons glycosidiques. Son hydrolyse complète par les glycosidases des bifidobactéries rompt toutes ces liaisons et consomme une molécule d'eau par liaison rompue :

$$\boxed{\text{HMO} + 9\,\mathrm{H_2O} \rightarrow 1\ \text{glucose} + 3\ \text{galactose} + 2\ \text{N-acétylglucosamine} + 2\ \text{fucose} + 2\ \text{acide sialique}}$$

### Q9
#### Solution
Les HMO, peu dégradés par les enzymes du nourrisson (Q7), restent en grande partie disponibles dans le côlon. Le document 4 indique que la population de bifidobactéries étudiée possède les dix glycosidases répertoriées. Ces bactéries peuvent donc hydrolyser le HMO et utiliser les monomères libérés.

- **Glucose, galactose et fucose** : catabolisme énergétique et anabolisme — source de carbone et d'énergie pour la croissance bactérienne.
- **N-acétylglucosamine** : anabolisme du peptidoglycane — synthèse de la paroi bactérienne.
- **Acide sialique** : constituant des membranes cellulaires.

Les HMO constituent donc un **substrat sélectif** qui peut favoriser la multiplication des bifidobactéries dans le tube digestif du nourrisson. Cet avantage nutritionnel peut contribuer à leur forte abondance (près de 50 % des germes intestinaux).

### Q10
#### Solution
Le graphique du document 5 donne la colonisation du tapis cellulaire par *Campylobacter jejuni* (en UFC·g⁻¹ ×10⁵) en fonction de la concentration en 2'FL. La colonisation diminue régulièrement quand la concentration augmente : environ 6,8×10⁵ UFC·g⁻¹ sans HMO, 4,6×10⁵ à 0,5 mg·mL⁻¹, 3,2×10⁵ à 1 mg·mL⁻¹, 1,3×10⁵ à 2 mg·mL⁻¹ et 0,6×10⁵ à 5 mg·mL⁻¹. La concentration en HMO a donc bien un effet : plus elle est élevée, plus la colonisation des cellules intestinales par la bactérie pathogène est faible.

### Q11
#### Solution
En l'absence de HMO, les bactéries pathogènes adhèrent aux cellules épithéliales intestinales : des molécules de leur surface, appelées adhésines, reconnaissent spécifiquement les résidus osidiques des glycanes portés par les glycoprotéines membranaires de l'épithélium. Cette interaction ligand–récepteur, par complémentarité de forme, permet à la bactérie de se fixer puis de coloniser le tapis cellulaire.

### Q12
#### Solution
Sur le schéma du document 5, le glycane de surface et une branche du HMO présentent le même motif terminal (rond bleu, rond jaune, carré bleu).

**Hypothèse.** Les adhésines des bactéries pathogènes pourraient reconnaître ce motif et se lier aux HMO libres, qui joueraient le rôle de **leurres**. La compétition entre les HMO et les glycanes membranaires pour les mêmes adhésines réduirait la fixation des bactéries aux cellules intestinales. Cette hypothèse concorde avec la Q10. La colonisation diminue et reste mesurable même à la plus forte concentration testée.

**3. Influence du lait maternel sur le microbiote intestinal du nourrisson**

### Q13
#### Solution
Trois arguments relient la composition du lait maternel au microbiote intestinal du nourrisson.

1. **Le lait maternel est lui-même un réservoir de microorganismes.** La qPCR met en évidence différents groupes bactériens dont la diversité et l'abondance évoluent avec le temps (document 3). Le lait peut ainsi apporter des microorganismes au nourrisson et contribuer à la mise en place de son microbiote.

2. **Le lait contient des HMO peu dégradés par le nourrisson** (document 4). Ces oligosaccharides restent en grande partie disponibles dans le côlon et servent de substrat sélectif aux bifidobactéries, capables de les hydrolyser et d'utiliser les monomères (glucose, galactose, fucose, N-acétylglucosamine, acide sialique) pour leur croissance. Ils favorisent ainsi la multiplication des bifidobactéries, qui représentent environ 50 % des germes intestinaux du nourrisson.

3. **Les HMO peuvent limiter la colonisation de l'épithélium par des bactéries pathogènes.** Dans le document 5, la colonisation par *Campylobacter jejuni* diminue quand la concentration en 2'FL augmente. Les HMO pourraient jouer le rôle de leurres pour les adhésines bactériennes.

En conclusion, la composition biochimique du lait maternel (HMO) et sa composition microbienne orientent la mise en place d'un microbiote intestinal riche en bifidobactéries et moins colonisé par les pathogènes.

**4. Étude de la croissance d'un microorganisme identifié comme probiotique possible**

**4.1. Préculture de la souche**

### Q14
#### Solution
La préculture est réalisée à 10 % (volume/volume) pour un volume final de 200 µL (document 6 ; même proportion pour la culture en puits, document 7). Le volume d'inoculum vaut donc :

$$V = \frac{10}{100} \times 200\,\mu\mathrm{L}$$

$$\boxed{V = 20\,\mu\mathrm{L}}$$

### Q15
#### Solution
Les bactéries peuvent cultiver dans le bouillon MRS car ce milieu fournit tout ce qu'exige la souche.

- **Ions sulfate, magnésium et manganèse** : apportés par le sulfate de magnésium (0,20 g·L⁻¹) et le sulfate de manganèse (0,05 g·L⁻¹).
- **Caractère acidophile** : le pH du milieu (5,4 ± 0,2) est acide, ce qui convient à la souche.
- **Caractère aéro-anaérobie facultatif** : l'incubation en aérobiose à 37 °C est compatible.
- **Fermentation** du glucose (20 g·L⁻¹), substrat fermentescible que la souche peut utiliser.
- **« Ne cultivent pas en milieu ordinaire »** : le MRS est un milieu enrichi (peptones 20 g·L⁻¹, extrait de levure 5 g·L⁻¹) apportant acides aminés, vitamines et facteurs de croissance.

La température de 37 °C correspond à la température d'incubation physiologique.

**4.2. Culture de la souche**

### Q16
#### Solution
La préculture de 16 h dans le même milieu permet aux bactéries de s'y adapter (document 6). Sans préculture, le document 7 indique une phase de latence de 1,5 h. Avec préculture, l'atténuance augmente dès la première demi-heure, d'environ 0,11 à 0,18. Aucune phase de latence n'est perceptible sur la courbe. L'atténuance est déjà proche du plateau vers 4 h, alors que la phase stationnaire commence à 5 h sans préculture.

La préculture permet donc **un démarrage plus rapide de la croissance**. Ces données ne permettent pas de comparer les quantités finales de biomasse.

### Q17
#### Solution
À t = 2 h sur la courbe du document 7, le point se situe entre les graduations 0,46 et 0,48, plus près de 0,48. On retient donc D₅₉₀ ≈ 0,48 à la graduation la plus proche. Une unité d'atténuance correspond à 1×10⁹ bactéries·mL⁻¹.

$$C_N(\text{bactéries}\,;\,\text{milieu}) \approx 0{,}48 \times 10^{9}\ \text{bactéries}\cdot\text{mL}^{-1}$$

$$\boxed{C_{N} \approx 4{,}8\times10^{8}\ \text{bactéries}\cdot\text{mL}^{-1}}$$

### Q18
#### Solution
Pour un sachet, il faut N = 10 milliards = 1×10¹⁰ bactéries. La concentration de Q17 se rapporte au volume total de culture après 2 h, inoculum compris. On calcule donc ce volume par le rapport $V = N/C_N$.

$$V \approx \frac{1\times10^{10}}{4{,}8\times10^{8}}\ \text{mL} \approx 20{,}8\ \text{mL}$$

$$\boxed{V \approx 21\ \text{mL de culture}}$$

Si l'on entend par « milieu à ensemencer » le bouillon seul avant ajout de l'inoculum, il représente 90 % du volume total (Q14), soit $0{,}90 \times 20{,}8 \approx 19\ \text{mL}$.

## Partie II — Question de synthèse

### Q19
#### Solution
La définition du document 8 pose les probiotiques comme des microorganismes vivants qui, ingérés en quantité adéquate, apportent un bénéfice à l'organisme. Plusieurs éléments plaident en faveur de leur utilisation préventive chez le nourrisson. Le microbiote intestinal peut moduler les réponses immunitaires et inflammatoires et influencer le développement de l'allergie. La partie I rapporte une corrélation entre l'absence de *Lactobacillus rhamnosus* GG et l'apparition de l'eczéma du nourrisson. Cette corrélation ne suffit pas à établir qu'une supplémentation en cette souche préviendrait l'eczéma. Les probiotiques peuvent aussi moduler les réponses immunitaires. Dans l'extrait du document 8, l'Organisation mondiale de l'allergie (OMA) conclut à un avantage probable de leur supplémentation dans la prévention spécifique de l'eczéma du nourrisson.

Cependant, les données du document 8 en montrent les limites. Dans l'étude citée par Juliette Delvoye, les différences de microbiote entre les nourrissons recevant un lait enrichi en bifidobactéries et ceux recevant un lait standard ne persistent que quelques semaines. La supplémentation étudiée ne compense donc pas durablement les différences de microbiote entre les enfants allaités et ceux qui reçoivent un lait artificiel.

De plus, les résultats rapportés par l'OMA ne démontrent pas de réduction du risque d'allergie en général. La prévalence des maladies allergiques passe d'environ 10 % en l'absence d'antécédent chez les parents, frères et sœurs à 20 à 30 % lorsqu'un apparenté au premier degré est allergique. Ces chiffres décrivent la fréquence des allergies selon les antécédents familiaux. Ils ne mesurent pas l'efficacité des probiotiques.

En conclusion, d'après le document 8, **un bénéfice préventif paraît probable pour l'eczéma du nourrisson**. Les données présentées ne permettent ni d'étendre ce bénéfice à toutes les allergies ni de conclure qu'un lait enrichi en bifidobactéries modifie durablement le microbiote.

## Bilan

- **PCR** : trois étapes — dénaturation à 95 °C (rupture des liaisons hydrogène), hybridation des amorces à 55 °C, élongation à 72 °C ; 72 °C correspond à l'optimum d'activité de la Taq polymérase (maximum de la courbe entre 70 et 75 °C).
- **qPCR** : le Ct est d'autant plus petit que la quantité initiale d'ADN est grande ; la courbe d'étalonnage Ct = f(log N₀) permet de quantifier l'ADN cible. Sur ce sujet, environ 4 cycles par décade : 10⁷ copies → Ct ≈ 18 sur la figure 1 ; Ct = 20 → 10⁶ copies.
- **Lait maternel** : microbiote divers qui évolue entre 10 et 90 jours (*Streptococcus* augmente, *Staphylococcus* diminue, davantage de groupes sont détectés).
- **HMO** peu dégradés par les enzymes du nourrisson. Les bifidobactéries peuvent les hydrolyser et utiliser leurs monomères comme sources d'énergie ou de constituants cellulaires. Les HMO pourraient aussi concurrencer les glycanes de surface pour la fixation aux adhésines des pathogènes.
- **Culture** : le bouillon MRS fournit ions (Mg, Mn, sulfate), glucose, peptones et un pH acide. La préculture raccourcit la latence observée. D₅₉₀ × 10⁹ donne le nombre de bactéries par mL. Le rapport $V = N/C_N$ donne le volume total de culture.
- **Probiotiques** d'après le document 8 — bénéfice probable en prévention de l'eczéma, sans preuve pour l'ensemble des allergies. L'effet du lait enrichi en bifidobactéries sur le microbiote n'a pas persisté dans l'étude citée.
