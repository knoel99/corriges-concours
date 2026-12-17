# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 23-TL3BME1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0eb47da399010a214777fc99256cec509abec0ea#diff-0ddfa355567dff2bbe1044027a194125a214e0f46ef4663750161dc8d7eac249) |

## Présentation du sujet

Épreuve de spécialité Biochimie-Biologie-Biotechnologies du baccalauréat technologique STL, session 2023 (23-TL3BME1, durée 3 h, calculatrice autorisée). Le sujet, « Valorisation de déchets agricoles par un microorganisme génétiquement modifié », suit la mise au point d'un procédé bio-industriel de production de **L-valine** par une souche de *Corynebacterium glutamicum* génétiquement modifiée (notée C. glutamicum GM).

Dix-sept questions, notées par compétences (C1 analyser 4 pts, C2 calculer 2 pts, C3 interpréter 5 pts, C4 argumenter 3 pts, C5 synthèse 5 pts, C6 communication 1 pt), réparties en deux parties :

- **Partie I (Q1–Q16)** — construction de la souche GM par génie génétique (plasmide recombiné, clonage, enzymes de restriction et ligase), sélection des clones recombinés (résistance à la kanamycine et criblage blanc/bleu au X-gal), suivi de croissance par turbidimétrie (vitesse spécifique µexpo, temps de génération G) et de la production de L-valine, puis métabolisme comparé des voies de dégradation du glucose et du xylose ;
- **Partie II (Q17)** — question de synthèse sur la démarche d'analyse des risques des plantes génétiquement modifiées.

**Lecture du document 4.** Les vitesses de production sont lues sur l'axe de droite. La vitesse spécifique de croissance et le temps de génération de la souche GM sont calculés à partir des valeurs de $\ln D$ lues sur l'axe de gauche.

## Partie I — Questionnement scientifique et technologique

### 1. Construction et sélection de C. glutamicum GM

### Q1
#### Solution

D'après le document 1, les deux cartes portent les gènes **`KmR`** (résistance à la kanamycine), **`rep`** (protéine initiatrice de la réplication) et **`lacZ`** (β-galactosidase). La séquence de `lacZ` est interrompue dans pECKB. Les deux plasmides ont aussi en commun `ori`, leur origine de réplication.

Le plasmide recombiné pECKB possède trois gènes absents de pECKA, insérés au site BamHI : **`ilvC`, `ilvN` et `ilvB`**. Ces trois gènes constituent l'insert.

### Q2
#### Solution

L'insert est ajouté au plasmide pECKA ouvert pour donner pECKB : sa taille est la différence des tailles des deux plasmides.

$$\text{taille de l'insert} = 11\,100 - 5\,347$$

$$\boxed{\text{taille de l'insert} = 5\,753\ \text{pb}}$$

### Q3
#### Solution

Document 2.

**Enzyme 1 = enzyme de restriction (BamHI)** : elle ouvre le plasmide pECKA en le coupant au niveau de son site de restriction BamHI, générant des extrémités compatibles avec celles de l'insert.

**Enzyme 2 = ADN ligase** : elle soude l'insert et le plasmide ouvert en catalysant la formation des liaisons phosphodiester, refermant le plasmide recombiné pECKB.

### Q4
#### Solution

Le site BamHI, utilisé pour ouvrir le plasmide et y ligaturer l'insert, est situé **à l'intérieur du gène `lacZ`** (document 1). L'insertion des gènes `ilv` interrompt donc la séquence codante de `lacZ` : le gène est inactivé (inactivation insertionnelle) et ne code plus une β-galactosidase fonctionnelle.

### Q5
#### Solution

Le milieu de culture contient de la kanamycine. Les bactéries non transformées n'ont reçu aucun plasmide, donc ne possèdent pas le gène `KmR` : or *C. glutamicum* est naturellement sensible à la kanamycine (document 2). La kanamycine inhibe leur croissance. **Elles ne forment donc pas de colonies.** Seules les bactéries ayant reçu un plasmide (pECKA ou pECKB), porteur de `KmR`, peuvent croître.

### Q6
#### Solution

Un gène `lacZ` fonctionnel code une β-galactosidase active. Cette enzyme hydrolyse le X-gal incolore et libère du galactose et un précurseur du **pigment bleu** représenté dans le document 3. L'oxydation de ce précurseur conduit au 5,5'-dibromo-4,4'-dichloro-indigo. Les bactéries à `lacZ` fonctionnel accumulent ce produit bleu : **leurs colonies sont bleues**.

### Q7
#### Solution

Chez C. glutamicum GM (plasmide recombiné pECKB), le gène `lacZ` est inactivé (Q4) : aucune β-galactosidase active n'est produite, le X-gal n'est pas hydrolysé, aucun composé bleu ne se forme. **Les colonies à sélectionner sont donc blanches** — tout en étant résistantes à la kanamycine.

### 2. Suivi de croissance de C. glutamicum

### Q8
#### Solution

Pendant la phase exponentielle, $\ln D$ varie linéairement avec le temps. La démarche :

- repérer, sur la courbe $\ln D = f(t)$ de C. glutamicum GM, la portion rectiligne croissante, entre 6 h et 10 h environ (losanges, axe de gauche du document 4) ;
- choisir deux points $(t_1,\ \ln D_1)$ et $(t_2,\ \ln D_2)$ de ce segment de droite ;
- calculer la pente de la droite, qui est µexpo : $\mu_{\text{expo}} = \dfrac{\ln D_2 - \ln D_1}{t_2 - t_1}$.

### Q9
#### Solution

Sur la courbe GM du document 4, on lit $\ln D_1 \approx 1{,}1$ à 6 h et $\ln D_2 \approx 2{,}7$ à 10 h.

$$
\begin{aligned}
\mu_{\text{expo}} &\approx \frac{2{,}7 - 1{,}1}{(10 - 6)\,\text{h}} \\
&\approx \boxed{0{,}40\ \text{h}^{-1}}.
\end{aligned}
$$

On en déduit le temps de génération.

$$
\begin{aligned}
G &= \frac{\ln 2}{\mu_{\text{expo}}} \\
&\approx \frac{0{,}693}{0{,}40}\,\text{h} \\
&\approx \boxed{1{,}73\ \text{h}}.
\end{aligned}
$$

### Q10
#### Solution

Pour la souche non modifiée, 1,55 h ± 0,05 h correspond à un intervalle de 1,50 à 1,60 h. Le temps de génération estimé pour la souche GM (1,73 h) dépasse la borne supérieure. Le doublement de la population prend donc plus de temps. **La modification génétique semble ralentir légèrement la croissance** dans les conditions étudiées.

### Q11
#### Solution

Dans le document 4, les vitesses de production de L-valine sont maximales entre 8 et 9 h pour la souche GM et vers 8 h pour la souche non modifiée. À ces instants, $\ln D$ augmente de façon presque linéaire. Les vitesses de production deviennent ensuite très faibles à l'approche du plateau de croissance. Pour les deux souches, la production a donc lieu **principalement pendant la phase exponentielle de croissance**.

### Q12
#### Solution

À 8 h, on lit sur les axes de droite du document 4 une vitesse de production de L-valine d'environ **31 g·L⁻¹·h⁻¹** pour la souche GM et **2,4 g·L⁻¹·h⁻¹** pour la souche non modifiée. Le second point se situe juste sous la première ligne horizontale, qui correspond à 2,5 g·L⁻¹·h⁻¹.

$$
\frac{v_{\text{GM}}}{v_{\text{non GM}}} \approx \frac{31}{2{,}4} \approx 13.
$$

À cet instant, la vitesse de production de la souche GM vaut donc **environ 13 fois celle de la souche non modifiée**. Le gain de productivité par litre de culture présente un intérêt industriel malgré le léger ralentissement de la croissance (Q10).

### 3. Synthèse de L-valine et valorisation des déchets végétaux

### Q13
#### Solution

Document 5. On suit chaque voie du substrat jusqu'au pyruvate en comptant l'ATP et les coenzymes échangés, et en contrôlant le nombre d'atomes de carbone.

**Voie B (glucose, 6C)** — deux ATP consommés en amont (glucose → glucose-6-P, puis fructose-6-P → fructose-1,6-diP), quatre ATP et deux NADH,H⁺ produits en aval (deux trioses).

La dégradation de 1 mol de glucose consomme au bilan 2 mol d'ADP et 2 mol de NAD⁺ et fournit **2 mol de pyruvate, 2 mol d'ATP et 2 mol de NADH,H⁺**.

**Voie A (xylose, 5C)** — le xylulose-5-P (5C) est scindé en acétyl-P (2C) et glycéraldéhyde-3-P (3C). Seul le fragment à 3 carbones rejoint le pyruvate. Un ATP est consommé (xylulose → xylulose-5-P) et deux sont produits. Le document 5 indique deux réductions du NAD⁺, l'une au passage du xylitol au xylulose, l'autre à partir du glycéraldéhyde-3-P.

La dégradation de 1 mol de xylose consomme au bilan 1 mol d'ADP et 2 mol de NAD⁺ et fournit **1 mol de pyruvate, 1 mol d'acétyl-P, 1 mol d'ATP et 2 mol de NADH,H⁺**. On compte uniquement les échanges de coenzymes indiqués sur le schéma simplifié.

Le schéma montre l'entrée d'un phosphate inorganique $P_i$ lors de la scission du xylulose-5-P. Il laisse implicite l'apport d'un $P_i$ par glycéraldéhyde-3-P pour former le 1,3-bisphosphoglycérate. La voie B consomme donc deux phosphates pour ses deux trioses, et la voie A en consomme un pour la scission et un pour son unique triose.

### Q14
#### Solution

Pour une mole de xylose, la voie A fournit directement 1 mol d'ATP net et 2 mol de NADH,H⁺ (Q13). D'après l'équivalence donnée, chaque mole de NADH,H⁺ fournit 3 mol d'ATP.

$$
\begin{aligned}
n(\text{ATP}) &= (1 + 2 \times 3)\,\text{mol} \\
&= \boxed{7\ \text{mol}}.
\end{aligned}
$$

### Q15
#### Solution

En présence de xylose, la souche GM ne peut pas réaliser la réaction 1 (glucose → glucose-6-P, document 5) : elle **n'utilise que la voie A, celle du xylose**. Or les déchets végétaux (hémicellulose) sont riches en xylose. La souche GM dégrade donc ce xylose pour produire son énergie (ATP) et le pyruvate, précurseur de la L-valine.

La souche GM **valorise ainsi un déchet agricole** tout en économisant le glucose, substrat coûteux dont l'utilisation industrielle entre en concurrence avec les besoins alimentaires de la population. Cette valorisation contribue à la dépollution.

### 4. Bilan

### Q16
#### Solution

$$
\begin{array}{l|c|c}
\textbf{Caractéristique} & \textbf{Souche non modifiée} & \textbf{Souche GM} \\
\hline
\text{Plasmide du document 1} & \text{aucun des deux} & \text{pECKB recombiné} \\
\text{Insert } \mathit{ilvC},\,\mathit{ilvN},\,\mathit{ilvB} & \text{absent} & \text{présent} \\
\text{Gène } \mathit{lacZ} \text{ plasmidique} & \text{absent} & \text{interrompu} \\
\text{Activité } \beta\text{-galactosidase} & \text{absente} & \text{absente} \\
\text{Kanamycine} & \text{sensible} & \text{résistante } (\mathrm{Km}^{\mathrm{R}}) \\
\text{Colonies (kanamycine et X-gal)} & \text{aucune} & \text{blanches} \\
\hline
G\ (\mathrm{h}) & 1{,}55 \pm 0{,}05 & \approx 1{,}73 \\
\mu_{\text{expo}}\ (\mathrm{h}^{-1}) & \ln 2 / 1{,}55 \approx 0{,}45 & \approx 0{,}40 \\
\text{Acides aminés issus du pyruvate} & \text{L-valine et L-isoleucine} & \text{L-valine surproduite} \\
\text{Phase de production principale} & \text{exponentielle} & \text{exponentielle} \\
v_{\text{L-valine}}\text{ à 8 h } (\mathrm{g\,L^{-1}\,h^{-1}}) & \approx 2{,}4 & \approx 31 \\
\hline
\text{Voies en présence de xylose} & \text{A (xylose) et B (glucose)} & \text{A (xylose) seule} \\
\text{Réaction 1 en présence de xylose} & \text{possible} & \text{bloquée} \\
\text{ATP par mole de xylose (Q14)} & 7\ \mathrm{mol} & 7\ \mathrm{mol}
\end{array}
$$

Dans le document 2, la bactérie porteuse de pECKA est déjà transformée. C'est elle qui donne les colonies bleues (Q6). La souche d'origine, sensible à la kanamycine, ne forme aucune colonie sur le milieu sélectif.

## Partie II — Question de synthèse

### Q17
#### Solution

*Une démarche d'analyse des risques appliquée aux plantes génétiquement modifiées.*

La prévention des risques liés aux plantes GM comporte deux temps (document 6) : une **analyse a priori des risques**, puis la **mise en place de mesures de prévention**. L'analyse consiste à observer la situation de culture et à y repérer les dangers, les cibles exposées et les modes d'exposition.

**Identifier les dangers.** On recherche les propriétés de la plante GM pouvant causer un dommage. Le document 6 évoque notamment la capacité de transmettre une tolérance à un herbicide par croisement et la production d'une protéine insecticide susceptible d'affecter aussi des espèces non cibles.

**Repérer les situations exposantes et les cibles.** En plein champ, des plantes sauvages apparentées peuvent fleurir à proximité de la culture GM au même moment. Les insectes non cibles peuvent se nourrir sur les plantes GM. Une culture continue expose les insectes cibles à la protéine insecticide sur plusieurs générations.

**Identifier les événements déclencheurs.** Une pollinisation croisée peut permettre la transmission du transgène à la descendance des plantes sauvages. Des insectes non cibles peuvent ingérer la protéine insecticide. Chez les insectes cibles, l'exposition répétée favorise la survie et la reproduction des individus résistants.

**Évaluer les atteintes possibles.** Pour chaque scénario, on estime la probabilité de survenue et la gravité du dommage. La dissémination de la tolérance à l'herbicide peut rendre certaines plantes sauvages plus difficiles à maîtriser. La disparition d'insectes auxiliaires, notamment de prédateurs de parasites, peut déséquilibrer l'écosystème. Si les insectes cibles résistants deviennent plus fréquents, l'insecticide perd de son efficacité.

**Proposer des mesures de prévention.** L'isolement des cultures peut limiter le flux de gènes. La surveillance des plantes sauvages et des insectes non cibles permet de repérer des effets indésirables. L'alternance avec des cultures ne produisant pas la protéine insecticide réduit la pression de sélection. Pour les essais en milieu confiné, les mesures de confinement sont adaptées au groupe de risque de l'OGM (document 6).

Appliquée aux plantes GM, la démarche d'analyse des risques enchaîne donc : danger → situation exposante → événement déclencheur → atteinte à l'environnement, et débouche sur des mesures de confinement et de surveillance adaptées.

## Bilan

- **Génie génétique (Q1–Q7)** : le plasmide recombiné pECKB porte l'insert `ilvC`/`ilvN`/`ilvB` au site BamHI, situé dans `lacZ`. La kanamycine inhibe la croissance des bactéries non transformées. Parmi les transformées, le criblage au X-gal distingue les recombinées (colonies blanches) des non-recombinées (bleues).
- **Croissance et production (Q8–Q12)** : µexpo est la pente de $\ln D = f(t)$ en phase exponentielle, et $G = \ln 2 / \mu_{\text{expo}}$. La souche GM a un temps de génération un peu plus long (environ 1,73 h contre 1,55 h). À 8 h, sa vitesse de production de L-valine est environ 13 fois celle de la souche non modifiée.
- **Métabolisme (Q13–Q15)** — La voie B fournit par mole de glucose 2 mol de pyruvate, 2 mol d'ATP net et 2 mol de NADH,H⁺. La voie A fournit par mole de xylose 1 mol de pyruvate, 1 mol d'acétyl-P, 1 mol d'ATP net et 2 mol de NADH,H⁺, soit 7 mol d'ATP après réoxydation des coenzymes. En présence de xylose, la souche GM utilise uniquement la voie A.
- **Analyse des risques (Q17)** : danger → situation exposante → événement déclencheur → atteinte, puis mesures de prévention (confinement, distances d'isolement, surveillance).
- **Limites** — Les valeurs calculées à partir du document 4 dépendent de la précision des lectures graphiques. Seul le temps de génération de la souche non modifiée est fourni avec une incertitude chiffrée.
