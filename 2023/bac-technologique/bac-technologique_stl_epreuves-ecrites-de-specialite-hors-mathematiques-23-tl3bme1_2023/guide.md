# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 23-TL3BME1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · Claude Opus 5.5 Max standard

## Présentation du sujet

Épreuve de spécialité Biochimie-Biologie-Biotechnologies du baccalauréat technologique STL, session 2023 (23-TL3BME1, **durée 3 h**, calculatrice autorisée). Le fil conducteur est la mise au point d'un **procédé bio-industriel de production de L-valine** (acide aminé essentiel, additif alimentaire) par une souche de *Corynebacterium glutamicum* génétiquement modifiée, capable de surproduire cet acide aminé à partir de déchets végétaux.

**Découpage et notions mobilisées** — 17 questions, notées par compétences (C1 à C6, 20 points) :

- **Partie I, sous-partie 1 (Q1–Q7)** — génie génétique : lecture de cartes de plasmides, enzymes de restriction et ADN ligase, clonage, inactivation insertionnelle d'un gène, double sélection des recombinants (résistance à un antibiotique + criblage blanc/bleu au X-gal) ;
- **Partie I, sous-partie 2 (Q8–Q12)** — microbiologie quantitative : courbe de croissance en milieu non renouvelé, vitesse spécifique de croissance µexpo, temps de génération G, phases de croissance et cinétique de production d'un métabolite ;
- **Partie I, sous-partie 3 (Q13–Q16)** — bioénergétique : bilans de matière et d'énergie (ATP, coenzymes réduits) de deux voies cataboliques (glucose, xylose), rendement en ATP, puis tableau-bilan comparatif ;
- **Partie II (Q17)** — synthèse argumentée (C5) : transposer une démarche générale d'analyse des risques aux plantes GM.

**Difficulté et gestion du temps** : sujet accessible et guidé, qui récompense la lecture soignée des documents. Les questions C1/C3 (Q1, Q3, Q5, Q6, Q11, Q15) se répondent directement à partir des documents ; les deux seuls calculs (Q2, Q9, Q14) sont rapides. **À ne pas manquer** : Q1–Q2 (comparaison de cartes et soustraction), Q5–Q7 (logique de la double sélection), Q13–Q14 (bilans en suivant les flèches). Garder ≈ 30 min pour la synthèse Q17.

**Limite de la source** : le document 4 (courbes de croissance et cinétiques de production) est une image. Les valeurs de µexpo, de G et des productions de L-valine sont des lectures graphiques, signalées comme telles ; la revue détaille cette limite.

## Partie I — Questionnement scientifique et technologique

### 1. Construction et sélection de C. glutamicum GM

**Rappel de cours.** Un **plasmide** est une petite molécule d'ADN circulaire, réplicative de façon autonome (gène `ori`), que l'on utilise comme **vecteur** de clonage. Pour insérer un gène d'intérêt, on **coupe** le vecteur par une **enzyme de restriction** (qui reconnaît une séquence précise, le site de restriction) puis on **soude** l'insert par une **ADN ligase**. Pour ne retenir que les bonnes bactéries, on emploie des **gènes marqueurs** : un gène de résistance à un antibiotique (seules les bactéries transformées survivent) et un gène rapporteur comme `lacZ` (criblage blanc/bleu).

### Q1
> [!INDICATION]
> Comparer poste par poste les deux cartes du document 1 (en s'aidant de la légende) : ce qui figure sur les deux plasmides est commun, ce qui n'apparaît que sur pECKB a été ajouté.

#### Solution

D'après le document 1 et sa légende, les deux plasmides possèdent en commun quatre éléments : **l'origine de réplication `ori`, le gène de résistance à la kanamycine `KmR`, le gène `lacZ` (β-galactosidase) et le gène `rep`** (protéine initiatrice de la réplication).

Le plasmide recombiné pECKB possède trois gènes absents de pECKA, insérés au site BamHI : **`ilvC`, `ilvN` et `ilvB`**. Ces trois gènes forment l'insert.

> [!METHODE]
> Pour « comparer pour distinguer », faire deux colonnes : *présent dans les deux* (commun) et *présent seulement dans le recombiné* (insert). La légende donne le sens de chaque sigle, à ne pas deviner.

### Q2
> [!INDICATION]
> L'insert s'ajoute au vecteur ouvert sans en retirer de bases : comparer les tailles totales des deux plasmides, données en paires de bases dans le document 1.

#### Solution

Le plasmide recombiné pECKB est le plasmide pECKA auquel on a ajouté l'insert. La taille de l'insert est donc la différence des tailles :

$$\text{taille de l'insert} = 11\,100 - 5\,347$$

$$\boxed{\text{taille de l'insert} = 5\,753\ \text{pb}}$$

### Q3
> [!INDICATION]
> Le clonage se fait en deux temps (document 2) : ouvrir le vecteur, puis recoller insert et vecteur. Quelle famille d'enzyme coupe l'ADN à un site précis ? Quelle enzyme soude deux fragments d'ADN ?

#### Solution

**Enzyme 1 = enzyme de restriction (BamHI)** : elle ouvre le plasmide pECKA en le coupant au niveau de son site de restriction BamHI, générant des extrémités compatibles avec celles de l'insert.

**Enzyme 2 = ADN ligase** : elle soude l'insert et le plasmide ouvert en catalysant la formation des liaisons phosphodiester, ce qui referme le plasmide recombiné pECKB.

> [!PIEGE]
> Ne pas confondre les rôles : la restriction **coupe** (étape « Ouverture »), la ligase **recolle** (étape « Ligation »). L'ordre des étapes du document 2 lève l'ambiguïté.

### Q4
> [!INDICATION]
> Repérer, sur la carte, où se trouve le site BamHI par rapport au gène `lacZ`. Que devient un gène lorsqu'on insère une longue séquence en plein milieu de sa partie codante ?

#### Solution

Le site BamHI, utilisé pour ouvrir le plasmide et y ligaturer l'insert, est situé **à l'intérieur du gène `lacZ`** (document 1). En s'insérant là, les gènes `ilv` interrompent la séquence codante de `lacZ` : le gène est inactivé (inactivation insertionnelle) et ne code plus une β-galactosidase fonctionnelle.

> [!METHODE]
> Insérer une séquence au milieu d'un gène décale et interrompt sa lecture : la protéine correspondante n'est plus produite. C'est le principe exploité pour le criblage blanc/bleu.

### Q5
> [!INDICATION]
> Quel agent de sélection le milieu contient-il ? Quel gène confère la résistance correspondante, et les bactéries non transformées le possèdent-elles ?

#### Solution

Le milieu contient de la kanamycine. Les bactéries non transformées n'ont reçu aucun plasmide : elles ne possèdent pas le gène `KmR`. Or *C. glutamicum* est naturellement **sensible à la kanamycine** (document 2). Privées de résistance, **elles sont tuées par l'antibiotique et ne forment pas de colonies**. Seules les bactéries ayant reçu un plasmide (pECKA ou pECKB), porteur de `KmR`, croissent.

### Q6
> [!INDICATION]
> Relier la chaîne : gène `lacZ` → enzyme produite → réaction du document 3 → couleur du produit formé.

#### Solution

Un gène `lacZ` fonctionnel code une β-galactosidase active. D'après le document 3, cette enzyme hydrolyse le X-gal (incolore) en galactose (incolore) et en 5,5'-dibromo-4,4'-dichloro-indigo, composé de **coloration bleue**. Les bactéries à `lacZ` fonctionnel accumulent ce produit bleu : **leurs colonies sont bleues**.

### Q7
> [!INDICATION]
> La souche GM recherchée porte pECKB. Son gène `lacZ` est-il fonctionnel (revoir Q4) ? En déduire si ses colonies se colorent au X-gal.

#### Solution

Chez C. glutamicum GM (plasmide recombiné pECKB), le gène `lacZ` est inactivé (Q4) : la β-galactosidase n'est pas produite, le X-gal n'est pas hydrolysé et aucun composé bleu ne se forme. **Les colonies à sélectionner sont donc blanches (incolores)** — et, par ailleurs, résistantes à la kanamycine.

> [!METHODE]
> Logique de la double sélection : la kanamycine garde les transformées (pECKA **ou** pECKB) ; le X-gal trie ensuite parmi elles les recombinées. Colonie qui pousse **et** blanche = recombinée (pECKB). Colonie qui pousse mais bleue = pECKA non recombiné.

### 2. Suivi de croissance de C. glutamicum

**Rappel de cours.** En milieu non renouvelé (système fermé), la croissance d'une population bactérienne passe par quatre phases : **latence**, **exponentielle** (multiplication maximale, nombre de cellules qui double à intervalle constant), **stationnaire** puis **déclin**. On suit la biomasse par l'**atténuance** (ou absorbance) $D$ mesurée par turbidimétrie. En phase exponentielle, $\ln D$ croît **linéairement** avec le temps ; la pente est la **vitesse spécifique de croissance** µexpo. Le **temps de génération** $G$ (durée d'un doublement) s'en déduit par $G = \dfrac{\ln 2}{\mu_{\text{expo}}}$.

### Q8
> [!INDICATION]
> Sur quelle phase $\ln D$ est-il une fonction affine du temps ? Que représente alors la pente de la droite ? Les deux points de calcul doivent être pris sur ce segment droit.

#### Solution

Pendant la phase exponentielle, $\ln D$ varie linéairement avec le temps. La démarche :

- repérer, sur la courbe $\ln D = f(t)$ de C. glutamicum GM, le domaine où les points sont alignés (phase exponentielle) ;
- choisir deux points $(t_1,\ \ln D_1)$ et $(t_2,\ \ln D_2)$ de ce segment de droite, aussi éloignés que possible pour plus de précision ;
- calculer la pente, qui est µexpo : $\mu_{\text{expo}} = \dfrac{\ln D_2 - \ln D_1}{t_2 - t_1}$.

### Q9
> [!INDICATION]
> Appliquer la formule des données avec les deux points lus en Q8. Attention à l'unité : $t$ en heures donne µexpo en h⁻¹. Puis utiliser $G = \ln 2 / \mu_{\text{expo}}$.

#### Solution

Lecture graphique sur la phase exponentielle de la courbe GM (document 4), par exemple $t_1 = 5$ h, $\ln D_1 \approx 0{,}7$ et $t_2 = 10$ h, $\ln D_2 \approx 3{,}0$ :

$$\mu_{\text{expo}} = \frac{3{,}0 - 0{,}7}{10 - 5}$$

$$\boxed{\mu_{\text{expo}} \approx 0{,}46\ \text{h}^{-1}}$$

Temps de génération :

$$G = \frac{\ln 2}{\mu_{\text{expo}}} = \frac{0{,}693}{0{,}46}$$

$$\boxed{G \approx 1{,}5\ \text{h}}$$

> [!PIEGE]
> Les valeurs exactes dépendent des deux points lus sur une image : donner la méthode et un résultat cohérent, pas un chiffre faussement précis. Choisir des points bien sur la droite (ni dans la latence, ni dans le plateau).

### Q10
> [!INDICATION]
> Comparer le $G$ trouvé pour la souche GM à la valeur donnée pour la souche non modifiée (1,55 h ± 0,05 h). L'écart est-il significatif au regard de l'incertitude ?

#### Solution

Le temps de génération de la souche GM ($G \approx 1{,}5$ h) est **comparable** à celui de la souche non modifiée (1,55 h ± 0,05 h). **La modification génétique n'influe pas (ou très peu) sur la croissance** : la souche GM se multiplie aussi vite que la souche d'origine, et reste donc exploitable pour une production industrielle.

> [!METHODE]
> « En déduire si… influe » appelle une comparaison chiffrée explicite et une incertitude : on conclut à une différence seulement si les intervalles ne se recouvrent pas.

### Q11
> [!INDICATION]
> Superposer, sur le document 4, la courbe de croissance et la cinétique de production de L-valine. À quel moment de la croissance la production démarre-t-elle et devient-elle maximale ?

#### Solution

D'après le document 4, pour les deux souches, la L-valine est produite lorsque les bactéries se multiplient activement : la production a lieu **pendant la phase exponentielle de croissance** (le débit de production est maximal vers la fin de cette phase). La production de L-valine est donc associée à la croissance.

### Q12
> [!INDICATION]
> L'argument attendu est chiffré (C4) : comparer les productions de L-valine des deux souches, à croissance comparable (Q10). Citer des valeurs expérimentales et en faire le rapport.

#### Solution

À croissance comparable (Q10), la souche GM produit nettement plus de L-valine. Lecture graphique (document 4) : le débit de production maximal de la souche GM (≈ 30 g·L⁻¹·h⁻¹) est environ **six fois supérieur** à celui de la souche non modifiée (≈ 5 g·L⁻¹·h⁻¹).

La modification génétique multiplie donc la quantité de L-valine produite **sans ralentir la croissance** : elle présente un intérêt économique majeur pour les industriels, qui obtiennent beaucoup plus de produit pour une même durée et un même volume de culture.

> [!PIEGE]
> Un argument C4 sans valeurs expérimentales ne vaut presque rien : toujours rattacher l'affirmation (« plus de L-valine ») à des chiffres lus et à leur rapport.

### 3. Synthèse de L-valine et valorisation des déchets végétaux

**Rappel de cours.** La **dégradation d'un sucre en pyruvate** libère de l'énergie sous deux formes : de l'ATP par **phosphorylation liée au substrat** (directe) et des **coenzymes réduits** (NADH,H⁺) qui, réoxydés dans la chaîne respiratoire, fournissent de l'ATP par **phosphorylation oxydative**. Pour un bilan, on suit chaque flèche du schéma métabolique, on compte l'ATP consommé puis produit, les coenzymes réduits, et on vérifie la **conservation du carbone** (glucose 6C → 2 trioses 3C ; xylose 5C → un fragment 2C + un triose 3C).

### Q13
> [!INDICATION]
> Suivre chaque flèche du document 5, de haut en bas, pour chaque voie. Compter séparément : ATP consommés, ATP produits, NADH,H⁺ produits. Contrôler le nombre de carbones à chaque étape pour savoir combien de pyruvate on obtient.

#### Solution

**Voie B (glucose, 6C)** — deux ATP consommés en amont (glucose → glucose-6-P, puis fructose-6-P → fructose-1,6-diP), quatre ATP et deux NADH,H⁺ produits en aval (deux trioses) :

$$1\ \text{glucose} \longrightarrow 2\ \text{pyruvate} + 2\ \text{ATP} + 2\ (\text{NADH,H}^{+})$$

**Voie A (xylose, 5C)** — le xylulose-5-P (5C) est scindé par la phosphocétolase en acétyl-P (2C) et glycéraldéhyde-3-P (3C) ; seul le fragment 3C rejoint le pyruvate. Un ATP consommé (xylulose → xylulose-5-P), deux ATP et deux NADH,H⁺ produits :

$$1\ \text{xylose} \longrightarrow 1\ \text{pyruvate} + 1\ \text{acétyl-P} + 1\ \text{ATP} + 2\ (\text{NADH,H}^{+})$$

> [!PIEGE]
> Ne compter que l'ATP **net** : la voie A produit 2 ATP mais en consomme 1 en amont, soit un bilan net de 1 ATP. Oublier l'ATP consommé fausse la Q14.

### Q14
> [!INDICATION]
> Additionner deux contributions : l'ATP du bilan net de la voie A (Q13) et l'ATP issu de la réoxydation des NADH,H⁺ (3 ATP par NADH,H⁺).

#### Solution

Par mole de xylose (voie A), le bilan net est de 1 ATP (phosphorylation liée au substrat) et de 2 NADH,H⁺. Chaque NADH,H⁺ fournit 3 ATP :

$$n(\text{ATP}) = 1 + 2 \times 3$$

$$\boxed{n(\text{ATP}) = 7\ \text{mol d'ATP par mole de xylose}}$$

### Q15
> [!INDICATION]
> Que ne peut plus faire la souche GM en présence de xylose (réaction 1) ? Quel substrat lui reste-t-il alors ? Où ce substrat se trouve-t-il en abondance ?

#### Solution

En présence de xylose, la souche GM ne peut pas réaliser la réaction 1 (glucose → glucose-6-P, document 5) : elle **n'utilise que la voie A, celle du xylose**. Or les déchets végétaux (hémicellulose) sont riches en xylose. La souche GM dégrade donc ce xylose pour produire son énergie (ATP) et le pyruvate, précurseur de la L-valine.

Intérêt : la production n'exige plus de glucose — substrat coûteux et en concurrence avec les besoins alimentaires de la population — ; elle **valorise un déchet agricole abondant et bon marché**, s'inscrivant de plus dans une stratégie de dépollution.

> [!METHODE]
> Pour « montrer l'intérêt », croiser deux arguments : la contrainte métabolique (GM forcée d'utiliser le xylose) et l'avantage pratique (déchet abondant, gratuit, non alimentaire).

### 4. Bilan

### Q16
> [!INDICATION]
> Balayer les trois parties précédentes et dresser une ligne par caractéristique, en opposant systématiquement les deux souches (génétique, sélection, métabolisme, production).

#### Solution

| Caractéristique | C. glutamicum (non modifiée) | C. glutamicum GM |
|---|---|---|
| Plasmide | aucun / pECKA | pECKB recombiné (insert `ilvC`, `ilvN`, `ilvB`) |
| Gène `lacZ` | fonctionnel | inactivé (interrompu par l'insert) |
| β-galactosidase | produite | non produite |
| Couleur des colonies (milieu X-gal) | bleues | blanches |
| Résistance à la kanamycine | non (sauf si transformée) | oui (`KmR`) |
| Acides aminés issus du pyruvate | L-valine **et** L-isoleucine | L-valine surproduite |
| Production de L-valine | faible (≈ 5 g·L⁻¹·h⁻¹) | élevée (≈ 30 g·L⁻¹·h⁻¹) |
| Temps de génération G | 1,55 h ± 0,05 h | ≈ 1,5 h (comparable) |
| Réaction 1 (glucose → glucose-6-P) | réalisée | bloquée en présence de xylose |
| Substrat dégradé | glucose (voie B) et xylose (voie A) | xylose seul (voie A) |

> [!METHODE]
> Un tableau-bilan (C5) doit être lisible d'un coup d'œil : une colonne par souche, une ligne par critère, et des cases qui s'opposent terme à terme. On ne reprend que des caractéristiques effectivement établies dans le sujet.

## Partie II — Question de synthèse

**Rappel de cours.** Une **analyse des risques** se mène en deux temps : évaluer *a priori* les risques, puis mettre en place des mesures de prévention (document 6). L'évaluation observe une situation de travail et y repère un **danger** (propriété intrinsèque, source potentielle d'atteinte), une **situation exposante**, un **événement déclencheur**, et l'**atteinte** possible à la santé ou à l'environnement.

### Q17
> [!INDICATION]
> Réutiliser l'enchaînement du document 6 (danger → situation exposante → événement déclencheur → atteinte, puis prévention) comme plan, et l'illustrer à chaque étape avec les risques des plantes GM cités dans le même document (flux de gènes, insectes non cibles, résistances).

> [!INDICATION]
> La compétence évaluée est C5 (élaborer une synthèse) : organiser le texte en étapes claires, relier chaque risque à une mesure de prévention, et conclure. Ne pas simplement recopier le document : le transposer aux plantes GM.

#### Solution

*Une démarche d'analyse des risques appliquée aux plantes génétiquement modifiées.*

La prévention des risques liés aux plantes GM comporte deux temps (document 6) : une **analyse a priori des risques**, puis la **mise en place de mesures de prévention**. L'analyse consiste à observer la situation de culture et à y repérer les dangers, les cibles exposées et les modes d'exposition.

**Identifier les dangers** (propriétés intrinsèques de la plante GM). Le document 6 en cite trois : la dissémination incontrôlée des transgènes — une plante GM tolérante à un herbicide peut transmettre cette tolérance à des plantes sauvages apparentées ; la toxicité d'une protéine insecticide pour des insectes non cibles, pourtant utiles à l'équilibre écologique (prédateurs de parasites) ; l'apparition de résistances chez les insectes cibles en cas d'usage continu.

**Repérer les situations exposantes et les cibles.** La culture en plein champ, à proximité de variétés sauvages ou de milieux naturels, expose les plantes sauvages apparentées, les insectes non cibles et, plus largement, l'écosystème (biodiversité).

**Identifier les événements déclencheurs.** La pollinisation croisée avec les espèces sauvages, l'ingestion du pollen ou des tissus GM par des insectes non cibles, la pression de sélection exercée en continu par la protéine insecticide.

**Évaluer les atteintes possibles.** Perte de biodiversité, déséquilibre écologique (disparition d'insectes auxiliaires), perte d'efficacité de l'insecticide par apparition de résistances.

**Proposer des mesures de prévention.** Classer l'organisme GM selon son groupe de risque ; isoler les cultures (distances de sécurité, zones tampons) pour limiter le flux de gènes ; surveiller les populations sauvages et les insectes non cibles ; alterner les cultures pour retarder les résistances ; privilégier, quand c'est possible, une utilisation confinée.

Appliquée aux plantes GM, la démarche d'analyse des risques enchaîne donc : danger → situation exposante → événement déclencheur → atteinte à l'environnement, et débouche sur des mesures de confinement et de surveillance adaptées.

> [!JURY]
> Une synthèse de ce type est d'autant mieux valorisée qu'elle s'appuie explicitement sur les documents fournis (ici le document 6) et reste organisée et nuancée, plutôt que de juxtaposer des opinions générales sur les OGM.

## Bilan

**Méthodes à retenir** :

- **Génie génétique** : lire une carte de plasmide à l'aide de sa légende ; distinguer vecteur, insert et marqueurs ; enzyme de restriction = coupe à un site précis, ADN ligase = soude ; inactivation insertionnelle (insert dans `lacZ` → perte de la β-galactosidase) et double sélection (antibiotique + criblage blanc/bleu).
- **Microbiologie quantitative** : identifier la phase exponentielle sur $\ln D = f(t)$, en tirer µexpo (pente) puis $G = \ln 2 / \mu_{\text{expo}}$ ; comparer deux temps de génération avec leur incertitude ; situer la production d'un métabolite par rapport aux phases de croissance.
- **Bioénergétique** : établir un bilan en suivant les flèches (ATP net, NADH,H⁺, conservation du carbone) ; convertir les coenzymes réduits en ATP (ici 3 ATP par NADH,H⁺).
- **Synthèse argumentée** : transposer une démarche générale (analyse des risques) à un cas concret en s'appuyant sur les documents.

**Pré-requis à revoir** : vecteurs et clonage, enzymes de restriction et ligase, marqueurs de sélection ; courbe de croissance en milieu non renouvelé et grandeurs associées (µ, G) ; glycolyse et bilan énergétique, voie des pentoses/phosphocétolase ; réoxydation des coenzymes et phosphorylation oxydative.

**Questions classiques transposables** : Q2 (taille d'insert par différence de tailles de plasmides), Q4–Q7 (logique du criblage blanc/bleu), Q8–Q9 (exploitation d'une courbe de croissance), Q13–Q14 (bilan ATP d'une voie catabolique), Q17 (analyse de risques appliquée à une biotechnologie).

**Limites** : les valeurs de µexpo, de G et des productions de L-valine (Q9, Q10, Q12) sont des lectures du document 4 (image) ; la revue précise ces lectures et l'incertitude associée.
