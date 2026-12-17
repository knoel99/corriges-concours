# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 23-TL3BME1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0eb47da399010a214777fc99256cec509abec0ea#diff-738336588ab824e65595c4210add7703dd03af9ed144edf24422fa7117f0d183) |

## Présentation du sujet

Épreuve de spécialité Biochimie-Biologie-Biotechnologies du baccalauréat technologique STL, session 2023 (23-TL3BME1, **durée 3 h**, calculatrice autorisée). Le fil conducteur est la mise au point d'un **procédé bio-industriel de production de L-valine** (acide aminé essentiel, additif alimentaire) par une souche de *Corynebacterium glutamicum* génétiquement modifiée, capable de surproduire cet acide aminé à partir de déchets végétaux.

**Découpage et notions mobilisées** — 17 questions, notées par compétences (C1 à C6, 20 points) :

- **Partie I, sous-partie 1 (Q1–Q7)** — génie génétique : lecture de cartes de plasmides, enzymes de restriction et ADN ligase, clonage, inactivation insertionnelle d'un gène, sélection des bactéries transformées et criblage blanc/bleu au X-gal ;
- **Partie I, sous-partie 2 (Q8–Q12)** — microbiologie quantitative : courbe de croissance en milieu non renouvelé, vitesse spécifique de croissance µexpo, temps de génération G, phases de croissance et cinétique de production d'un métabolite ;
- **Partie I, sous-parties 3 et 4 (Q13–Q16)** — bioénergétique : bilans de matière et d'énergie (ATP, coenzymes réduits) de deux voies cataboliques (glucose, xylose), rendement en ATP, puis tableau-bilan comparatif ;
- **Partie II (Q17)** — synthèse argumentée (C5) : transposer une démarche générale d'analyse des risques aux plantes GM.

**Difficulté et gestion du temps** : sujet accessible et guidé, qui récompense la lecture soignée des documents. Les documents permettent de répondre directement à plusieurs questions de compétences C1 et C3 (Q1, Q3, Q5, Q6, Q11, Q15). Les trois calculs de compétence C2 (Q2, Q9, Q14) sont rapides. **À ne pas manquer** : Q1–Q2 (comparaison de cartes et soustraction), Q5–Q7 (sélection et criblage), Q13–Q14 (bilans en suivant les flèches). Garder ≈ 30 min pour la synthèse Q17.

**Lecture du document 4.** Les vitesses de production sont lues sur l'axe de droite. La vitesse spécifique de croissance et le temps de génération de la souche GM sont calculés à partir des valeurs de $\ln D$ lues sur l'axe de gauche.

## Partie I — Questionnement scientifique et technologique

### 1. Construction et sélection de C. glutamicum GM

**Rappel de cours.** Un **plasmide** est une petite molécule d'ADN généralement circulaire, utilisée ici comme **vecteur** de clonage. Sa réplication autonome débute à l'origine de réplication `ori`. Pour insérer un gène d'intérêt, on **coupe** le vecteur par une **enzyme de restriction** (qui reconnaît une séquence précise, le site de restriction) puis on **soude** l'insert par une **ADN ligase**. Pour ne retenir que les bonnes bactéries, on emploie des **gènes marqueurs** : un gène de résistance à un antibiotique (ici, seules les bactéries transformées peuvent se multiplier en présence de cet antibiotique) et un gène rapporteur comme `lacZ` (criblage blanc/bleu).

### Q1
> [!INDICATION]
> Comparer poste par poste les deux cartes du document 1 (en s'aidant de la légende) : ce qui figure sur les deux plasmides est commun, ce qui n'apparaît que sur pECKB a été ajouté.

#### Solution

D'après le document 1, les deux cartes portent les gènes **`KmR`** (résistance à la kanamycine), **`rep`** (protéine initiatrice de la réplication) et **`lacZ`** (β-galactosidase). La séquence de `lacZ` est interrompue dans pECKB. Les deux plasmides ont aussi en commun `ori`, leur origine de réplication.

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
> Repérer les deux étapes qui précèdent la transformation dans le document 2. Quelle famille d'enzymes coupe l'ADN à un site précis ? Quelle enzyme soude deux fragments d'ADN ?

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
> Une insertion dans une séquence codante peut faire perdre son activité à la protéine. Le décalage du cadre de lecture n'est pas systématique.

### Q5
> [!INDICATION]
> Quel agent de sélection le milieu contient-il ? Quel gène confère la résistance correspondante, et les bactéries non transformées le possèdent-elles ?

#### Solution

Le milieu contient de la kanamycine. Les bactéries non transformées n'ont reçu aucun plasmide : elles ne possèdent pas le gène `KmR`. Or *C. glutamicum* est naturellement **sensible à la kanamycine** (document 2). La kanamycine inhibe leur croissance. **Elles ne forment donc pas de colonies.** Seules les bactéries ayant reçu un plasmide (pECKA ou pECKB), porteur de `KmR`, croissent.

### Q6
> [!INDICATION]
> Relier la chaîne : gène `lacZ` → enzyme produite → réaction du document 3 → couleur du produit formé.

#### Solution

Un gène `lacZ` fonctionnel code une β-galactosidase active. Cette enzyme hydrolyse le X-gal incolore et libère du galactose et un précurseur du **pigment bleu** représenté dans le document 3. L'oxydation de ce précurseur conduit au 5,5'-dibromo-4,4'-dichloro-indigo. Les bactéries à `lacZ` fonctionnel accumulent ce produit bleu : **leurs colonies sont bleues**.

### Q7
> [!INDICATION]
> La souche GM recherchée porte pECKB. Son gène `lacZ` est-il fonctionnel (revoir Q4) ? En déduire si ses colonies se colorent au X-gal.

#### Solution

Chez C. glutamicum GM (plasmide recombiné pECKB), le gène `lacZ` est inactivé (Q4) : aucune β-galactosidase active n'est produite, le X-gal n'est pas hydrolysé et aucun composé bleu ne se forme. **Les colonies à sélectionner sont donc blanches** — et, par ailleurs, résistantes à la kanamycine.

> [!METHODE]
> Sur le même milieu, la kanamycine assure la sélection des bactéries transformées et la couleur révèle l'activité de la β-galactosidase (criblage). Colonie qui pousse **et** blanche = recombinée (pECKB). Colonie qui pousse mais bleue = pECKA non recombiné.

### 2. Suivi de croissance de C. glutamicum

**Rappel de cours.** En milieu non renouvelé (système fermé), la croissance d'une population bactérienne passe par quatre phases : **latence**, **exponentielle** (multiplication maximale, nombre de cellules qui double à intervalle constant), **stationnaire** puis **déclin**. On suit la biomasse par l'**atténuance** $D$ mesurée par turbidimétrie à 560 nm. Elle tient compte de la diffusion de la lumière par les cellules. En phase exponentielle, $\ln D$ croît **linéairement** avec le temps ; la pente est la **vitesse spécifique de croissance** µexpo. Le **temps de génération** $G$ (durée d'un doublement) s'en déduit par $G = \dfrac{\ln 2}{\mu_{\text{expo}}}$.

### Q8
> [!INDICATION]
> Sur quelle portion de la courbe $\ln D$ augmente-t-il à un rythme constant ? Que représente alors la pente de la droite ? Les deux points de calcul doivent être pris sur ce segment droit.

#### Solution

Pendant la phase exponentielle, $\ln D$ varie linéairement avec le temps. La démarche :

- repérer, sur la courbe $\ln D = f(t)$ de C. glutamicum GM, la portion rectiligne croissante, entre 6 h et 10 h environ (losanges, axe de gauche du document 4) ;
- choisir deux points $(t_1,\ \ln D_1)$ et $(t_2,\ \ln D_2)$ de ce segment de droite, aussi éloignés que possible pour plus de précision ;
- calculer la pente, qui est µexpo : $\mu_{\text{expo}} = \dfrac{\ln D_2 - \ln D_1}{t_2 - t_1}$.

### Q9
> [!INDICATION]
> Appliquer la formule des données avec deux points du segment repéré en Q8. Attention à l'unité : $t$ en heures donne µexpo en h⁻¹. Puis utiliser $G = \ln 2 / \mu_{\text{expo}}$.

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

> [!PIEGE]
> Les graduations de droite correspondent à la production de L-valine. Pour calculer la pente de la courbe de croissance, lire les deux ordonnées à gauche, sur la portion rectiligne croissante. Le résultat reste une estimation graphique.

### Q10
> [!INDICATION]
> Comparer le $G$ trouvé pour la souche GM à la valeur donnée pour la souche non modifiée (1,55 h ± 0,05 h). Où se situe la valeur estimée par rapport à cet intervalle ?

#### Solution

Pour la souche non modifiée, 1,55 h ± 0,05 h correspond à un intervalle de 1,50 à 1,60 h. Le temps de génération estimé pour la souche GM (1,73 h) dépasse la borne supérieure. Le doublement de la population prend donc plus de temps. **La modification génétique semble ralentir légèrement la croissance** dans les conditions étudiées.

> [!METHODE]
> L'énoncé donne une incertitude pour la seule souche non modifiée. Comparer l'estimation graphique aux bornes de l'intervalle fourni, puis traduire l'écart en termes de vitesse de multiplication.

### Q11
> [!INDICATION]
> Superposer, sur le document 4, la courbe de croissance et la cinétique de production de L-valine. À quel moment de la croissance la production démarre-t-elle et devient-elle maximale ?

#### Solution

Dans le document 4, les vitesses de production de L-valine sont maximales entre 8 et 9 h pour la souche GM et vers 8 h pour la souche non modifiée. À ces instants, $\ln D$ augmente de façon presque linéaire. Les vitesses de production deviennent ensuite très faibles à l'approche du plateau de croissance. Pour les deux souches, la production a donc lieu **principalement pendant la phase exponentielle de croissance**.

### Q12
> [!INDICATION]
> L'argument attendu est chiffré (C4) : comparer les vitesses de production de L-valine des deux souches au même instant, puis tenir compte de la Q10. Citer des valeurs expérimentales et en faire le rapport.

#### Solution

À 8 h, on lit sur les axes de droite du document 4 une vitesse de production de L-valine d'environ **31 g·L⁻¹·h⁻¹** pour la souche GM et **2,4 g·L⁻¹·h⁻¹** pour la souche non modifiée. Le second point se situe juste sous la première ligne horizontale, qui correspond à 2,5 g·L⁻¹·h⁻¹.

$$
\frac{v_{\text{GM}}}{v_{\text{non GM}}} \approx \frac{31}{2{,}4} \approx 13.
$$

À cet instant, la vitesse de production de la souche GM vaut donc **environ 13 fois celle de la souche non modifiée**. Le gain de productivité par litre de culture présente un intérêt industriel malgré le léger ralentissement de la croissance (Q10).

> [!PIEGE]
> L'unité g·L⁻¹·h⁻¹ indique une vitesse de production. Le rapport des vitesses à un instant donné ne donne pas le rapport des quantités totales produites sur toute la durée de la culture.

### 3. Synthèse de L-valine et valorisation des déchets végétaux

**Rappel de cours.** La **dégradation d'un sucre en pyruvate** libère de l'énergie sous deux formes : de l'ATP par **phosphorylation liée au substrat** (directe) et des **coenzymes réduits** (NADH,H⁺) qui, réoxydés dans la chaîne respiratoire, fournissent de l'ATP par **phosphorylation oxydative**. Pour un bilan, on suit chaque flèche du schéma métabolique, on compte l'ATP consommé puis produit, les coenzymes réduits, et on vérifie la **conservation du carbone** (glucose 6C → 2 trioses 3C ; xylose 5C → un fragment 2C + un triose 3C).

### Q13
> [!INDICATION]
> Suivre chaque flèche du document 5, de haut en bas, pour chaque voie. Compter séparément : ATP consommés, ATP produits, NADH,H⁺ produits. Contrôler le nombre de carbones à chaque étape pour savoir combien de moles de pyruvate on obtient.

#### Solution

**Voie B (glucose, 6C)** — deux ATP consommés en amont (glucose → glucose-6-P, puis fructose-6-P → fructose-1,6-diP), quatre ATP et deux NADH,H⁺ produits en aval (deux trioses).

La dégradation de 1 mol de glucose consomme au bilan 2 mol d'ADP et 2 mol de NAD⁺ et fournit **2 mol de pyruvate, 2 mol d'ATP et 2 mol de NADH,H⁺**.

**Voie A (xylose, 5C)** — le xylulose-5-P (5C) est scindé en acétyl-P (2C) et glycéraldéhyde-3-P (3C). Seul le fragment à 3 carbones rejoint le pyruvate. Un ATP est consommé (xylulose → xylulose-5-P) et deux sont produits. Le document 5 indique deux réductions du NAD⁺, l'une au passage du xylitol au xylulose, l'autre à partir du glycéraldéhyde-3-P.

La dégradation de 1 mol de xylose consomme au bilan 1 mol d'ADP et 2 mol de NAD⁺ et fournit **1 mol de pyruvate, 1 mol d'acétyl-P, 1 mol d'ATP et 2 mol de NADH,H⁺**. On compte uniquement les échanges de coenzymes indiqués sur le schéma simplifié.

Le schéma montre l'entrée d'un phosphate inorganique $P_i$ lors de la scission du xylulose-5-P. Il laisse implicite l'apport d'un $P_i$ par glycéraldéhyde-3-P pour former le 1,3-bisphosphoglycérate. La voie B consomme donc deux phosphates pour ses deux trioses, et la voie A en consomme un pour la scission et un pour son unique triose.

> [!PIEGE]
> Ne compter que l'ATP **net** : la voie A produit 2 ATP mais en consomme 1 en amont, soit un bilan net de 1 ATP. Oublier l'ATP consommé fausse la Q14.

### Q14
> [!INDICATION]
> Additionner deux contributions : l'ATP du bilan net de la voie A (Q13) et l'ATP issu de la réoxydation des NADH,H⁺ (3 ATP par NADH,H⁺).

#### Solution

Pour une mole de xylose, la voie A fournit directement 1 mol d'ATP net et 2 mol de NADH,H⁺ (Q13). D'après l'équivalence donnée, chaque mole de NADH,H⁺ fournit 3 mol d'ATP.

$$
\begin{aligned}
n(\text{ATP}) &= (1 + 2 \times 3)\,\text{mol} \\
&= \boxed{7\ \text{mol}}.
\end{aligned}
$$

### Q15
> [!INDICATION]
> Que ne peut plus faire la souche GM en présence de xylose (réaction 1) ? Quel substrat lui reste-t-il alors ? Où ce substrat se trouve-t-il en abondance ?

#### Solution

En présence de xylose, la souche GM ne peut pas réaliser la réaction 1 (glucose → glucose-6-P, document 5) : elle **n'utilise que la voie A, celle du xylose**. Or les déchets végétaux (hémicellulose) sont riches en xylose. La souche GM dégrade donc ce xylose pour produire son énergie (ATP) et le pyruvate, précurseur de la L-valine.

La souche GM **valorise ainsi un déchet agricole** tout en économisant le glucose, substrat coûteux dont l'utilisation industrielle entre en concurrence avec les besoins alimentaires de la population. Cette valorisation contribue à la dépollution.

> [!METHODE]
> Pour « montrer l'intérêt », croiser deux arguments : la contrainte métabolique (GM forcée d'utiliser le xylose) et l'avantage pratique (valorisation de déchets et économie de glucose).

### 4. Bilan

### Q16
> [!INDICATION]
> Balayer les trois parties précédentes et dresser une ligne par caractéristique, en opposant systématiquement les deux souches (génétique, sélection, métabolisme, production).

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

> [!METHODE]
> Un tableau-bilan (C5) doit être lisible d'un coup d'œil : une colonne par souche, une ligne par critère, et des cases qui s'opposent terme à terme. On ne reprend que des caractéristiques effectivement établies dans le sujet.

## Partie II — Question de synthèse

**Rappel de cours.** La **prévention des risques** se mène en deux temps : évaluer *a priori* les risques, puis mettre en place des mesures de prévention (document 6). L'analyse d'une situation de travail permet de repérer un **danger** (propriété intrinsèque, source potentielle d'atteinte), une **situation exposante**, un **événement déclencheur**, et l'**atteinte** possible à la santé ou à l'environnement.

### Q17
> [!INDICATION]
> Réutiliser l'enchaînement du document 6 (danger → situation exposante → événement déclencheur → atteinte, puis prévention) comme plan, et l'illustrer à chaque étape avec les risques des plantes GM cités dans le même document (flux de gènes, insectes non cibles, résistances).

> [!INDICATION]
> La compétence évaluée est C5 (élaborer une synthèse) : organiser le texte en étapes claires, relier chaque risque à une mesure de prévention, et conclure. Ne pas simplement recopier le document : le transposer aux plantes GM.

#### Solution

*Une démarche d'analyse des risques appliquée aux plantes génétiquement modifiées.*

La prévention des risques liés aux plantes GM comporte deux temps (document 6) : une **analyse a priori des risques**, puis la **mise en place de mesures de prévention**. L'analyse consiste à observer la situation de culture et à y repérer les dangers, les cibles exposées et les modes d'exposition.

**Identifier les dangers.** On recherche les propriétés de la plante GM pouvant causer un dommage. Le document 6 évoque notamment la capacité de transmettre une tolérance à un herbicide par croisement et la production d'une protéine insecticide susceptible d'affecter aussi des espèces non cibles.

**Repérer les situations exposantes et les cibles.** En plein champ, des plantes sauvages apparentées peuvent fleurir à proximité de la culture GM au même moment. Les insectes non cibles peuvent se nourrir sur les plantes GM. Une culture continue expose les insectes cibles à la protéine insecticide sur plusieurs générations.

**Identifier les événements déclencheurs.** Une pollinisation croisée peut permettre la transmission du transgène à la descendance des plantes sauvages. Des insectes non cibles peuvent ingérer la protéine insecticide. Chez les insectes cibles, l'exposition répétée favorise la survie et la reproduction des individus résistants.

**Évaluer les atteintes possibles.** Pour chaque scénario, on estime la probabilité de survenue et la gravité du dommage. La dissémination de la tolérance à l'herbicide peut rendre certaines plantes sauvages plus difficiles à maîtriser. La disparition d'insectes auxiliaires, notamment de prédateurs de parasites, peut déséquilibrer l'écosystème. Si les insectes cibles résistants deviennent plus fréquents, l'insecticide perd de son efficacité.

**Proposer des mesures de prévention.** L'isolement des cultures peut limiter le flux de gènes. La surveillance des plantes sauvages et des insectes non cibles permet de repérer des effets indésirables. L'alternance avec des cultures ne produisant pas la protéine insecticide réduit la pression de sélection. Pour les essais en milieu confiné, les mesures de confinement sont adaptées au groupe de risque de l'OGM (document 6).

Appliquée aux plantes GM, la démarche d'analyse des risques enchaîne donc : danger → situation exposante → événement déclencheur → atteinte à l'environnement, et débouche sur des mesures de confinement et de surveillance adaptées.

> [!METHODE]
> Pour chaque exemple du document 6, relier la propriété de la plante à une exposition, à un dommage possible puis à une mesure qui limite ce risque.

## Bilan

**Méthodes à retenir** :

- **Génie génétique** : lire une carte de plasmide à l'aide de sa légende ; distinguer vecteur, insert et marqueurs ; enzyme de restriction = coupe à un site précis, ADN ligase = soude ; inactivation insertionnelle (insert dans `lacZ` → perte d'activité de la β-galactosidase), sélection par l'antibiotique et criblage blanc/bleu.
- **Microbiologie quantitative** : identifier la phase exponentielle sur $\ln D = f(t)$, en tirer µexpo (pente) puis $G = \ln 2 / \mu_{\text{expo}}$ ; comparer les temps de génération en tenant compte de la précision des données ; situer la production d'un métabolite par rapport aux phases de croissance.
- **Bioénergétique** : établir un bilan en suivant les flèches (ATP net, NADH,H⁺, conservation du carbone) ; calculer la quantité d'ATP fournie par la réoxydation des coenzymes réduits (ici 3 ATP par NADH,H⁺).
- **Synthèse argumentée** : transposer une démarche générale (analyse des risques) à un cas concret en s'appuyant sur les documents.

**Pré-requis à revoir** : vecteurs et clonage, enzymes de restriction et ligase, marqueurs de sélection ; courbe de croissance en milieu non renouvelé et grandeurs associées (µ, G) ; glycolyse et bilan énergétique, lecture d'un schéma métabolique ; réoxydation des coenzymes et phosphorylation oxydative.

**Questions classiques transposables** : Q2 (taille d'insert par différence de tailles de plasmides), Q4–Q7 (logique du criblage blanc/bleu), Q8–Q9 (exploitation d'une courbe de croissance), Q13–Q14 (bilan ATP d'une voie catabolique), Q17 (analyse de risques appliquée à une biotechnologie).

**Limites** — Les valeurs calculées à partir du document 4 dépendent de la précision des lectures graphiques. Seul le temps de génération de la souche non modifiée est fourni avec une incertitude chiffrée.
