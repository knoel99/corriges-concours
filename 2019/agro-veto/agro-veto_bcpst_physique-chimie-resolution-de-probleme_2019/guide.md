# Agro-Véto BCPST — Physique-chimie, résolution de problème 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction (tour 1) | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

*Quelques aspects de la chimie des nutriments dans les sols* · A–0319. Sur les 47 questions, 39 sont entièrement traitées et C3, C7, D3 sont partielles (structure ou raisonnement textuel). B6, B8, B9, C9 et C10 sont laissées ouvertes.

## A. Azote minéral

### A1 — Nombres d’oxydation

> [!INDICATION]
> Faire la somme des nombres d’oxydation en tenant compte de la charge de l’ion.

#### Solution

Avec O à −II et H à +I, N est à +V dans NO₃⁻, +III dans NO₂⁻, −III dans NH₄⁺ et dans NH₃.

### A2 — Lire les domaines du diagramme

> [!INDICATION]
> À potentiel élevé, quelle forme est la plus oxydée ? Que sépare une limite verticale ?

#### Solution

D correspond à NO₃⁻, C à NO₂⁻. Sur la partie réduite, A, en milieu plus acide, est NH₄⁺ et B, en milieu plus basique, est NH₃. Leur frontière verticale est à pH égal au pKa du couple.

### A3 — Aération du sol

> [!INDICATION]
> Suivre l’état d’oxydation de l’azote quand l’environnement devient plus oxydant.

#### Solution

L’apport de dioxygène favorise la nitrification de l’azote ammoniacal en nitrate, forme assimilée par de nombreuses plantes.

### A4 — Bilan thermodynamique à pH 7

> [!INDICATION]
> Équilibrer la demi-équation à six électrons et tenir compte du pKa de l’acide nitreux.

#### Solution

La nitritation s’écrit NH₄⁺ + 3/2 O₂ → NO₂⁻ + H₂O + 2 H⁺. La demi-équation de réduction est NO₂⁻ + 8 H⁺ + 6 e⁻ → NH₄⁺ + 2 H₂O. Le potentiel standard de ce couple est $0,86+(0,06/6)\times3,4=0,894$ V en utilisant la protonation du nitrite. À pH 7, pour activités égales des deux espèces azotées, son potentiel vaut $0,894-(8/6)\times0,06\times7=0,334$ V. Celui de O₂/H₂O à pression standard est $1,23-0,06\times7=0,81$ V. La différence positive de 0,48 V correspond à une énergie libre de réaction négative.

### A5 — Influence du pH

> [!INDICATION]
> Écrire les deux équilibres de protonation des formes de l’azote.

#### Solution

L’acidification déplace NO₂⁻ vers HNO₂. L’alcalinisation déplace NH₄⁺ vers NH₃. Le document indique que les deux formes moléculaires peuvent inhiber les microorganismes du sol, ce qui explique le ralentissement aux extrêmes.

### A6 — Phase initiale

> [!INDICATION]
> Une concentration presque constante impose-t-elle une absence totale de consommation ?

#### Solution

La population biologiquement active peut être initialement peu abondante ou en phase de latence. Sa faible activité globale explique une faible variation mesurable de la concentration. La courbe seule ne départage pas ces possibilités.

### A7 — Intermédiaire de réaction

> [!INDICATION]
> Comparer le devenir du nitrite à celui du nitrate.

#### Solution

La concentration de nitrite reste très faible pendant que l’ammonium diminue et le nitrate augmente. Le nitrite intermédiaire peut être formé puis consommé presque aussi vite, sans accumulation notable.

### A8 — Tester un ordre un

> [!INDICATION]
> Comparer les logarithmes à intervalles de temps égaux.

#### Solution

Aux jours 31, 34, 37 et 40, les concentrations sont 36, 20, 9 et 4 mg d’azote/L. Leurs logarithmes naturels rapportés à 1 mg/L valent 3,58, 3,00, 2,20 et 1,39. La décroissance est approximativement affine. L’ajustement des quatre points donne une pente d’environ −0,246 j⁻¹, compatible avec $\ln(C/C_0)=-kt$. La dispersion limite la précision.

![Figure 1 — Décroissance logarithmique de l’ammonium](figures/cinetique.svg)

### A9 — Constante apparente

> [!INDICATION]
> Prendre le taux de décroissance du logarithme avec son unité.

#### Solution

Les extrémités mesurées donnent $k=\ln(36/4)/(40-31)=0,244$ j⁻¹, soit $2,8\times10^{-6}$ s⁻¹. Le dosage en masse d’azote et le dosage molaire donnent la même pente.

## B. Dosage de l’azote organique

### B1 — Configuration du sélénium

> [!INDICATION]
> Partir du gaz noble précédent.

#### Solution

Pour Z = 34, la configuration fondamentale est [Ar] 3d¹⁰ 4s² 4p⁴. Les six électrons de la couche de nombre quantique principal 4 sont les électrons de valence.

### B2 — Structure et géométrie

> [!INDICATION]
> Compter les domaines électroniques autour de Se.

#### Solution

Une représentation neutre est O=Se=O avec un doublet libre sur Se et deux sur chaque O. Autour de Se, AX₂E décrit trois domaines électroniques. Les positions des atomes dessinent une molécule coudée.

### B3 — Carbonate et dégagement gazeux

> [!INDICATION]
> Additionner dissolution, protonations puis passages de l’acide carbonique au gaz.

#### Solution

CaCO₃(s) + 2 H₃O⁺(aq) → Ca²⁺(aq) + CO₂(g) + 3 H₂O(l). Avec les constantes de la dernière page, $K=10^{-8,3}\,10^{10,3}\,10^{6,4}/[(1,7\times10^{-3})(3,4\times10^{-2})]\simeq4,3\times10^{12}$. L’inverse de la constante d’hydratation relie H₂CO₃ à CO₂(aq), puis l’inverse de la dissolution donne CO₂(g).

### B4 — Hydrolyse d’un amide

> [!INDICATION]
> Repérer le carbone électrophile et le groupe qui quitte l’intermédiaire tétraédrique.

#### Solution

La protonation de l’oxygène de R–C(=O)–NH₂ polarise le carbonyle. Un doublet de l’eau attaque son carbone et la liaison π se déplace vers O. Des transferts de proton conduisent à un intermédiaire R–C(OH)₂–NH₃⁺. Un doublet de O reforme C=O et les électrons de C–N suivent N. Les échanges de protons conduisent à l’acide R–COOH et à NH₄⁺. Le sulfate est le contre-ion.

### B5 — État d’oxydation de l’azote amidé

> [!INDICATION]
> Attribuer les électrons d’une liaison au plus électronégatif des deux éléments.

#### Solution

Dans R–CONH₂, N est plus électronégatif que C et H. Il reçoit formellement les électrons des trois liaisons et conserve son doublet, d’où −III. Dans NH₄⁺, $x+4=+1$, d’où −III également. L’hydrolyse préserve donc son état d’oxydation.

### B7 — Domaines de phases

> [!INDICATION]
> Comparer chaque zone aux courbes de rosée et d’ébullition.

#### Solution

I contient une phase vapeur d’eau et d’ammoniac. II contient un liquide et une vapeur, tous deux mélanges des deux espèces et généralement de compositions distinctes. III correspond à une phase liquide eau–ammoniac. IV, courbe supérieure, est la courbe de rosée. V, courbe inférieure, est la courbe d’ébullition.

### B10 — Acidité de la solution borique

> [!INDICATION]
> Vérifier que l’acide est peu dissocié à la concentration indiquée.

#### Solution

La première dissociation, notée H₃BO₃ + H₂O ⇌ H₂BO₃⁻ + H₃O⁺ avec la convention du sujet, domine. $C=40/61,8=0,647$ mol/L. On obtient $[\mathrm H_3\mathrm O^+]\simeq\sqrt{10^{-9,3}C}=1,8\times10^{-5}$ mol/L, soit pH ≈ 4,75. La concentration calculée est petite devant C et grande devant 10⁻⁷ mol/L. À ce pH inférieur au pKa de NH₄⁺/NH₃, l’ammonium prédomine.

### B11 — Indicateurs colorés

> [!INDICATION]
> Les deux formes conjuguées de l’acide borique sont-elles initialement en quantités comparables ?

#### Solution

Au départ, pH ≈ 4,75 est très inférieur à pKa = 9,3. La base conjuguée est trop peu abondante pour constituer un tampon efficace. Les deux indicateurs sont dans leurs zones de virage, orange et vert, donnant une teinte mixte. L’ajout de base augmente le pH au-delà des zones de virage, d’où jaune et bleu, soit un mélange vert. À l’équivalence l’acide borique est régénéré et la teinte mixte initiale est approximativement retrouvée. La nuance dépend des proportions des colorants.

### B12 — Teneur en azote du sol

> [!INDICATION]
> Relier le nombre de protons titrants à l’azote, puis corriger le prélèvement.

#### Solution

L’aliquote contient $2C_aV_{eq}=2\times0,0050\times0,0105=1,05\times10^{-4}$ mol de N. Elle représente un dixième de l’échantillon. La masse totale de N vaut $10\times1,05\times10^{-4}\times14,0=0,0147$ g dans 2,0 g de sol, soit **0,74 g d’azote pour 100 g**.

## C. Alcool coniférylique

### C1 — Géométrie de l’alcène

> [!INDICATION]
> Comparer les substituants sur chacun des deux carbones selon CIP.

#### Solution

Sur chaque carbone éthylénique, le substituant carboné est prioritaire sur H. Le noyau aryle et CH₂OH sont de côtés opposés dans la figure 6. La configuration est E.

### C2 — Protection du catéchol

> [!INDICATION]
> Suivre le carbone carbonylé de la cyclohexanone dans le produit.

#### Solution

B est le cétal cyclique dans lequel les deux oxygènes voisins du noyau aromatique sont unis au même carbone du cyclohexane, ancien carbone du carbonyle. Le brome aromatique est conservé. Après protonation du carbonyle, le premier oxygène phénolique attaque ce carbone, donnant un hémicétal après transfert de proton. La protonation du OH issu du carbonyle permet le départ de l’eau. Le second oxygène phénolique ferme le cycle à cinq chaînons puis perd un proton. Dans la suite, Ar désigne ce noyau protégé au site qui portait Br.

### C3 — Composé organomagnésien

> [!INDICATION]
> Repérer l’unique liaison carbone–halogène de B.

#### Solution

La transformation formelle remplace Ar–Br par Ar–MgBr. La liaison carbone–magnésium est polarisée vers le carbone aromatique, qui peut jouer le rôle de nucléophile. Cette réponse porte sur la structure.

### C4 — Addition sur le méthanal

> [!INDICATION]
> Distinguer le carbone apporté par le méthanal du carbone initialement porteur du magnésium.

#### Solution

Le carbone nucléophile d’Ar–MgBr attaque le carbone de H₂C=O. Le doublet π va sur O. L’alcoolate Ar–CH₂O⁻ est ensuite protoné pour donner D = Ar–CH₂OH. Le cétal demeure présent à ce stade du schéma.

### C5 — Aldolisation croisée

> [!INDICATION]
> Identifier le donneur énolisable et l’électrophile.

#### Solution

E = Ar–CHO. L’arrachement d’un H en α de l’éthanal forme l’énolate, représenté par ⁻CH₂–CHO ↔ CH₂=CH–O⁻. Son carbone nucléophile attaque le carbone carbonylé de E. Les électrons π vont sur O. La protonation de l’alcoolate fournit F = Ar–CH(OH)–CH₂–CHO, un β-hydroxyaldéhyde.

### C6 — Déshydratation et déprotection

> [!INDICATION]
> Quelles fonctions le traitement acide chaud met-il en jeu dans F ?

#### Solution

La déshydratation du β-hydroxyaldéhyde crée la double liaison conjuguée avec CHO et avec le noyau. L’hydrolyse du cétal libère les deux OH phénoliques. G est donc le 3-(3,4-dihydroxyphényl)prop-2-énal, (HO)₂C₆H₃–CH=CH–CHO, de formule C₉H₈O₃.

### C7 — Sélectivité de la transformation G → H

> [!INDICATION]
> Comparer le dernier carbone de la chaîne dans G et H.

#### Solution

Il faut réduire sélectivement le carbonyle de l’aldéhyde en alcool primaire, en conservant C=C et les hydroxyles aromatiques. L’addition d’un hydrure sur le carbone carbonylé donne un alcoolate, puis la protonation forme H = (HO)₂C₆H₃–CH=CH–CH₂OH. Le traitement opératoire n’est pas détaillé.

### C8 — Acidité relative

> [!INDICATION]
> Où la charge peut-elle se délocaliser après le départ de chaque proton ?

#### Solution

Par acidité croissante, on trouve OH de CH₂OH, OH phénolique méta à la chaîne, puis OH phénolique para à la chaîne dans le raisonnement mésomère du sujet. L’alcoolate garde la charge essentiellement sur O. Pour chaque phénolate, les formes O⁻–Ar ↔ O=Ar(ortho⁻/para⁻) délocalisent la charge dans le cycle. Pour le phénolate para, une forme porte la charge sur le carbone ipso de la chaîne alcénylique, d’où une délocalisation supplémentaire sur celle-ci.

### C11 — Sous-produit et polarité

> [!INDICATION]
> Combien de groupes phénoliques peuvent au total devenir des éthers ?

#### Solution

Le sous-produit plus lourd est l’alcool 3,4-diméthoxycinnamylique. Un H phénolique supplémentaire est remplacé par CH₃, soit un gain net de 14 g/mol. La disparition d’un OH phénolique réduit les interactions donneuses de liaison hydrogène avec la silice polaire. Une adsorption différente permet de séparer les deux composés.

### C12 — Attribuer les signaux de RMN

> [!INDICATION]
> Croiser intégration, déplacement chimique et voisins porteurs de protons.

#### Solution

A, vers 6,8 ppm, regroupe les trois protons aromatiques. B, vers 6,5 ppm, est le proton de Ar–CH=, couplé principalement à l’autre proton vinylique. C, vers 6,2 ppm, appartient à =CH–CH₂OH, couplé au proton de B et aux deux protons du CH₂. Leurs intégrales sont chacune de 1 H. D, vers 4,3 ppm, correspond aux deux H de CH₂OH couplés au H vinylique voisin. E, singulet vers 3,8 ppm intégrant pour 3 H, correspond au méthoxy OCH₃. Les protons échangeables des OH ne font pas partie des attributions demandées.

### C13 — Constante de couplage

> [!INDICATION]
> Convertir une séparation en ppm en hertz à 300 MHz.

#### Solution

La séparation du doublet B est voisine de 0,05 ppm, ce qui donne $J\simeq0,05\times300=15$ Hz. La précision est limitée par la lecture du spectre. Cette valeur est dans l’intervalle trans 12–18 Hz et concorde avec l’alcène E.

## D. Biosynthèse de la lignine

### D1 — Stéréocentres du résinol

> [!INDICATION]
> Inspecter les carbones tétraédriques des deux cycles oxygénés.

#### Solution

Chaque unité fournit ses carbones α (porteur d’aryle) et β (l’un des deux carbones de jonction), soit quatre carbones asymétriques. Quatre centres indépendants autorisent au plus $2^4=16$ configurations. Les moitiés équivalentes par échange réduisent le nombre de configurations distinctes. Le rapport du jury retient comme attendu ce maximum justifié.

### D2 — Oxydation du monolignol

> [!INDICATION]
> Écrire une demi-équation en faisant apparaître l’électron.

#### Solution

Ar–OH → Ar–O• + H⁺ + e⁻. La perte d’un électron définit l’oxydation.

### D3 — Délocalisation du radical

> [!INDICATION]
> Suivre le déplacement d’un électron du doublet π à chaque étape.

#### Solution

Pour la forme en C5, la liaison entre l’oxygène phénolique et C4 devient C4=O. L’ancienne liaison π C4=C5 contribue un électron à cette liaison et laisse l’autre sur C5. En poursuivant la délocalisation du radical phénoxy par le cycle jusqu’en C1, puis le long de la chaîne, on obtient C4=O, C1=Cα et Cβ•–CH₂OH. Ces représentations conservent le squelette σ et la charge totale.

### D4 — Deux types de couplage

> [!INDICATION]
> Localiser la première liaison entre unités avant de refermer les cycles.

#### Solution

Pour le résinol, l’appariement des électrons célibataires des deux Cβ forme Cβ–Cβ′. Deux quinone-méthides sont ainsi formées. Chaque OH terminal en γ peut se lier au Cα électrophile de l’autre unité. Les transferts de protons et la réaromatisation ferment les deux cycles à cinq. Pour le phénylcoumarane, les électrons en β et en C5′ forment d’abord Cβ–C5′. L’oxygène phénolique voisin en C4′ se lie au Cα de la quinone-méthide. La fermeture à cinq et la réaromatisation donnent le motif observé.

### D5 — Formation de l’aryl éther

> [!INDICATION]
> Quelle liaison interunité et quel OH du produit ont des origines distinctes ?

#### Solution

Le couplage du radical en Cβ d’une unité avec l’oxygène phénoxy de l’autre crée la liaison Cβ–O–Ar. Il reste sur la première unité un intermédiaire quinone-méthide électrophile en Cα. L’addition de l’eau en Cα suivie d’un transfert de proton et de la réaromatisation fournit le OH benzylique du motif aryl éther.

### D6 — Lire les enchaînements du fragment

> [!INDICATION]
> Compter d’abord les couples de cycles à cinq du résinol, puis les cycles isolés du phénylcoumarane.

#### Solution

Le fragment intérieur de la figure 6 présente cinq motifs aryl éther ouverts correspondant au modèle de la figure 9, un résinol à deux cycles centraux en haut et un phénylcoumarane à gauche. Les raccords interrompus « Lignine » ne définissent pas de motif complet supplémentaire. Le rapport aryl éther/phénylcoumarane vaut environ 5, plus proche du rapport 50/10 de l’épicéa que de 60/6 pour le bouleau. La petite taille du fragment rend l’attribution indicative.

## E. Bioénergie

### E1 — Fractions massiques de carbone

> [!INDICATION]
> Calculer la contribution massique des atomes de carbone à chaque motif.

#### Solution

Pour C₁₀H₁₃O₄, $M=197$ g/mol et $C_{car}=120/197=0,609$. Pour C₆H₁₀O₅, $M=162$ g/mol et $C_{car}=72/162=0,444$. Cela représente environ 61 % et 44 %.

### E2 — Combustion complète des deux motifs

> [!INDICATION]
> Équilibrer C et H avant de compter les molécules O₂.

#### Solution

C₁₀H₁₃O₄(s) + 45/4 O₂(g) → 10 CO₂(g) + 13/2 H₂O(g). C₆H₁₀O₅(s) + 6 O₂(g) → 6 CO₂(g) + 5 H₂O(g).

### E3 — Enthalpie de formation

> [!INDICATION]
> Isoler l’enthalpie de formation du combustible dans la loi de Hess.

#### Solution

$\Delta_f H^\circ(\mathrm{cellulose})=6(-394)+5(-242)-(-2870)=-704$ kJ par mole de motif. L’oxygène gazeux est dans son état standard de référence.

### E4 — Comparer les énergies libérées

> [!INDICATION]
> Le pouvoir calorifique est rapporté à une masse, non à une mole.

#### Solution

En prenant −704 kJ/mol comme estimation pour la lignine, son enthalpie de combustion avec eau vapeur vaut $10(-394)+6,5(-242)+704=-4809$ kJ/mol. Les énergies massiques libérées sont alors environ 24,4 MJ/kg pour la lignine et 17,7 pour la cellulose. La différence des quantités de produits formés par kilogramme explique le classement. Les bilans écrits avec eau vapeur servent ici à comparer les ordres de grandeur. La condensation de l’eau intervient dans le PCS.

### E5 — Pouvoir calorifique du mélange

> [!INDICATION]
> Introduire les fractions massiques entre 0 et 1 dans la corrélation.

#### Solution

Avec les fractions non arrondies, $40,6C_{car}-0,31$ donne environ 24,42 MJ/kg pour la lignine et 17,73 pour la cellulose. Pour le bois sec, $0,35\times24,42+0,65\times17,73\simeq20,1$ MJ/kg.

### E6 — Effet de l’humidité

> [!INDICATION]
> Que contient un kilogramme de matériau de plus en plus humide ?

#### Solution

À masse totale fixée, l’eau remplace une partie du bois combustible. De plus, chauffer puis vaporiser cette eau mobilise de l’énergie. Ces deux effets contribuent à la diminution du pouvoir calorifique observé.

### E7 — Interpréter la pente

> [!INDICATION]
> Lire la diminution pour plusieurs dizaines de points de pourcentage puis la rapporter à une fraction d’eau.

#### Solution

Entre 0 et environ 65 % d’eau, la figure donne une chute d’environ 20 à 5 MJ/kg de bois humide. Cela représente $15/65\simeq0,23$ MJ/kg par point de pourcentage, soit environ 23 MJ/kg pour une variation unitaire de la fraction d’eau. La vaporisation seule demanderait environ 2,26 MJ/kg d’eau. Dans un kilogramme de mélange, un kilogramme d’eau qui remplace du bois sec fait aussi perdre près de 20 MJ d’énergie de combustion. La somme explique l’ordre de grandeur de la pente observée.
