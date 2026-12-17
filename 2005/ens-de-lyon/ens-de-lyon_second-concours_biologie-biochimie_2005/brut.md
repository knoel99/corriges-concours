# ENS de Lyon Second concours — Biologie-biochimie 2005 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve commune aux ENS Ulm et Lyon dure trois heures, avec calculatrice autorisée dans les conditions indiquées sur la couverture. Les deux problèmes sont indépendants. Le premier (5 points) étudie la génétique d’une surdité congénitale et le rôle d’une myosine dans l’oreille interne. Le second (15 points) porte sur la reconnaissance d’un ARN par une protéine et distingue deux parties traitables indépendamment. Les réponses aux applications d’ingénierie du VIH-1 sont données au niveau des principes généraux.

## Problème 1

### Q1
#### Solution

Dans la figure 1, les couples 1–2 et 5–6 sont formés de parents entendants. Ils ont respectivement un fils malentendant (11) et une fille malentendante (16). Avec une pénétrance complète, ce résultat est compatible avec un allèle récessif transmis par chacun des parents et exclut un modèle dominant simple. La fille 16 a un père entendant (6), ce qui écarte aussi le modèle récessif simple lié à l’X.

En notant $a$ l’allèle pathogène, les malentendants sont $aa$ et les parents entendants d’un enfant $aa$ sont $Aa$. Les unions 11–12, 15–16 et 27–28 donnent uniquement des enfants malentendants, comme attendu pour des parents tous deux $aa$. **Le modèle le plus simple est celui d’une surdité monogénique autosomique récessive dans cette famille.** L’arbre seul laisse ouverte la possibilité de modèles plus complexes. Une semi-dominance donnerait un phénotype intermédiaire chez les hétérozygotes. Dans l’arbre, les porteurs obligatoires sont classés entendants.

### Q2
#### Solution

Les observations mondiales posées par le sujet s’expliquent par une **hétérogénéité de locus**. Deux personnes malentendantes peuvent porter des mutations récessives affectant deux gènes différents. Par exemple, des parents $aaBB$ et $AAbb$ ont des enfants $AaBb$ qui reçoivent un allèle fonctionnel pour chacun des deux gènes et entendent. Des causes acquises peuvent aussi expliquer certains cas parentaux dans la population générale.

À Bengkala, une mutation fondatrice commune est compatible avec la transmission familiale et l’endogamie. Des unions entre porteurs apparentés augmentent la probabilité de recevoir deux copies du même allèle ancestral. **Étudier cette population enrichit l’échantillon en cas dus au même locus et facilite sa cartographie.**

### Q3
#### Solution

On génotype des marqueurs polymorphes répartis sur les chromosomes chez les personnes malentendantes et leurs apparentés entendants, puis on reconstitue les haplotypes transmis dans les familles. Une région liée au phénotype présente moins de recombinaisons avec le locus causal qu’attendu pour une transmission indépendante. Si les cas portent deux copies héritées d’un ancêtre commun, on recherche en particulier **un segment homozygote partagé**, compatible avec la ségrégation chez les apparentés.

Des marqueurs plus denses et les recombinaisons informatives délimitent ensuite la région candidate. Une analyse par famille permet d’examiner l’hypothèse de plusieurs loci lorsque les observations de transmission diffèrent entre familles.

### Q4
#### Solution

**L’orthologue humain de Shaker2 est un candidat** à cause de la synténie des régions et de la similitude des phénotypes auditifs humain et murin.

Avec une densité génique uniforme, on estime le nombre de gènes du chromosome 17 à partir de sa part du génome.

$$N_{17}=0{,}03\times 40\,000$$

$$N_{17}\approx 1\,200$$

Sa longueur physique moyenne estimée vaut

$$L_{17}=0{,}03\times 3{,}2\times10^9\,\mathrm{pb}$$

$$L_{17}\approx 96\times10^6\,\mathrm{pb}$$

Avec la conversion moyenne donnée, l’intervalle de 12 cM correspond à environ $12\times10^6\,\mathrm{pb}$. En supposant aussi une densité uniforme le long du chromosome, on obtient

$$N_{\mathrm{intervalle}}\approx N_{17}\frac{L_{\mathrm{intervalle}}}{L_{17}}$$

$$\boxed{N_{\mathrm{intervalle}}\approx 150\ \text{gènes}}$$

Il s’agit d’un ordre de grandeur. La densité génique et le rapport entre distances génétique et physique varient localement, particulièrement près d’un centromère. **La synténie et le phénotype murin justifient de tester ce candidat en priorité.** La causalité reste à établir.

### Q5
#### Solution

On utilise la séquence du clone murin de Shaker2 pour repérer son orthologue humain, par comparaison de séquences ou par criblage d’une banque humaine avec une sonde issue d’une région conservée. On vérifie la conservation de la séquence codante et la localisation de l’orthologue dans l’intervalle lié à la surdité sur le chromosome 17.

On compare la séquence du gène chez les malentendants, leurs apparentés et des témoins entendants de la même population. Le modèle fondateur prédit **un variant candidat homozygote chez les atteints et hétérozygote chez leurs parents entendants**. La rareté de ce variant chez les témoins, l’absence d’homozygotes entendants dans l’échantillon sous l’hypothèse de pénétrance complète et une altération fonctionnelle cohérente renforcent l’attribution causale. La restauration d’un phénotype cellulaire par l’allèle fonctionnel aiderait à distinguer un variant causal d’un variant voisin simplement transmis avec lui.

### Q6
#### Solution

Les microvillosités décrites sont des stéréocils, dont l’axe contient des faisceaux d’actine. La myosine XVa pourrait transporter des protéines vers leur pointe, où se trouvent les extrémités barbées des filaments. Elle pourrait aussi participer au maintien du complexe apical et à la croissance des stéréocils, dont l’organisation est nécessaire à la mécanotransduction.

Sur des cellules ciliées de même type et de même stade, on compare un témoin, un mutant Shaker2 et un mutant complémenté avec une myosine XVa fonctionnelle. On suit la distribution d’une protéine normalement enrichie à la pointe et l’organisation des faisceaux d’actine. Un suivi du cargo permet de comparer les déplacements dirigés, et un dosage du cargo total contrôle son abondance. **Un défaut d’acheminement apical précédant les anomalies morphologiques, puis corrigé par complémentation, appuierait le rôle de moteur.** Une arrivée normale suivie d’une perte d’enrichissement à la pointe appuierait un rôle dans la rétention ou la stabilité du complexe apical.

## Problème 2

## Partie 1 — Analyse de la structure secondaire de la région RRE de l’ARNm primaire de HIV-1

### Q1
#### Solution

La **structure primaire** est la séquence des ribonucléotides, lue de 5′ en 3′. Les nucléotides successifs sont reliés par des liaisons phosphodiester 3′–5′. La **structure secondaire** décrit la disposition des appariements dans l’ARN, avec les tiges et les régions non appariées telles que les boucles. Le repliement global dans l’espace relève de la structure tertiaire.

### Q2
#### Solution

Le cycle à six sommets est N1–C2–N3–C4–C5–C6–N1. Chez les purines, il est fusionné au cycle C4–C5–N7–C8–N9–C4. Le C1′ du ribose est lié au N9 de la purine et au N1 de la pyrimidine. L’adénine porte un groupe amino en C6. L’uracile a deux carbonyles en C2 et C4. La guanine porte un carbonyle en C6 et un groupe amino en C2. La cytosine porte un carbonyle en C2 et un groupe amino en C4. Les liaisons hydrogène du bord Watson-Crick sont figurées par des pointillés.

```text
A (N9–C1′ du ribose)         U (N1–C1′ du ribose)
                 N6–H ··· O4
                   N1 ··· H–N3

G (N9–C1′ du ribose)         C (N1–C1′ du ribose)
                   O6 ··· H–N4
                 N1–H ··· N3
                 N2–H ··· O2
```

La paire **A–U comporte deux liaisons hydrogène** et la paire **G–C en comporte trois**. Dans une tige d’ARN, les deux segments appariés sont antiparallèles.

### Q3
#### Solution

Une substitution sur un côté d’une tige peut rompre la complémentarité avec le côté opposé. Une seconde substitution compatible peut restaurer un appariement et le repliement associé. La récupération de la fonction constitue alors un argument pour le rôle structural de cette interaction.

Dans le modèle probabiliste de l’énoncé, avec des événements indépendants de probabilité $p=0{,}65$ de conserver l’identité d’une base, la probabilité de conserver une séquence de 66 positions est

$$P_{\mathrm{identité}}=p^{66}$$

$$\boxed{P_{\mathrm{identité}}\approx 4{,}49\times10^{-13}}$$

Pour conserver l’identité des deux bases d’une paire donnée, il faut conserver chacune des deux positions.

$$P_{\mathrm{paire}}=p^2$$

$$\boxed{P_{\mathrm{paire}}=0{,}4225}$$

Le maintien d’un appariement avec d’autres bases est un événement plus large. Avec les trois substitutions équiprobables et en comptant seulement les couples Watson-Crick, il aurait une probabilité de $0{,}4525$ pour une paire initialement canonique.

### Q4
#### Solution

On modélise 29 tirages indépendants issus de la distribution initiale, avant enrichissement. À une position donnée, $p_0=0{,}65$ désigne la probabilité de la base de référence, et $p_1$, $p_2$ et $p_3$ celles des trois autres bases. Une délétion ne compte pas comme une base. Les quatre choix d’une base identique sont mutuellement exclusifs.

$$q=p_0^{29}+p_1^{29}+p_2^{29}+p_3^{29}$$

La somme des termes de substitution est au plus $0{,}30^{29}$, donc

$$\boxed{q\approx 3{,}75\times10^{-6}}$$

Pour neuf positions fixées et indépendantes, la probabilité est le produit des neuf probabilités de concordance. À la précision considérée, elles ont toutes la même valeur $q$.

$$P_9\approx q^9$$

$$\boxed{P_9\approx 1{,}48\times10^{-49}}$$

Cet ordre de grandeur indique **un fort enrichissement en bases conservées** par rapport au modèle sans sélection, même en tenant compte du repérage des neuf colonnes après l’alignement. L’enrichissement est concentré dans deux zones, qui recouvrent partiellement les régions d’appariement proposées. Le résultat renseigne sur les contraintes de reconnaissance. Il laisse ouvertes la géométrie des appariements et la part respective des contacts directs et du repliement.

### Q5
#### Solution

Un modèle de tige boucle se construit en recherchant des appariements antiparallèles compatibles avec les covariations. Dans l’exemple générique ci-dessous, deux substitutions simultanées conservent la complémentarité du couple représenté par les indices $i$ et $j$.

```text
             i                         i
    5′ … —  A — …             5′ … —  U — …
            ⋮                         ⋮
    3′ … —  U — …             3′ … —  A — …
             j                         j
```

On recherche ensuite les paires voisines compatibles avec une tige emboîtée, et on représente les positions restantes par des boucles ou des renflements. **Les substitutions compensatoires étayent une paire candidate.** Des bases invariables renseignent sur une contrainte, même quand leur partenaire reste indéterminé.

### Q6
#### Solution

Dans une série de fragments comparés au domaine de référence, **le plus court des fragments testés dont l’activité est proche de la référence délimite un support suffisant pour la liaison dans cet essai**. Une activité conservée malgré une boucle différente indique une tolérance à la séquence de cette boucle. La liaison faible d’une autre forme du fragment est compatible avec un repliement local moins favorable.

Les comparaisons portent sur la fixation dans les conditions de la table. La longueur minimale absolue, les bases indispensables prises individuellement et les fonctions cellulaires restent à établir.

### Q7
#### Solution

Une baisse d’activité pour chacune de deux perturbations isolées, suivie d’une restauration lorsque les deux sont combinées, est une **compensation fonctionnelle**. Associée à la covariation, elle appuie un modèle dans lequel les positions contribuent conjointement à la conformation reconnue. Une interaction directe, y compris non canonique, et un effet transmis par le repliement voisin sont deux explications possibles. L’activité mesurée laisse indéterminée la géométrie atomique de l’interaction.

## Partie 2 — Analyse de la structure de la protéine Rev

### Q8
#### Solution

Pour une liaison simple entre un ARN $A$ et une protéine $P$, la constante de dissociation à l’équilibre s’écrit

$$K_d=\frac{[A]_{\mathrm{libre}}[P]_{\mathrm{libre}}}{[AP]}$$

Elle s’exprime en unités de concentration. Plus $K_d$ est petite, plus l’affinité est forte. La fraction d’ARN lié vaut

$$f_{\mathrm{lié}}=\frac{[P]_{\mathrm{libre}}}{K_d+[P]_{\mathrm{libre}}}$$

Dans un gel de retard de migration, les intensités des bandes de l’ARN libre et de l’ARN complexé, corrigées du fond, permettent d’estimer cette fraction.

$$f_{\mathrm{lié}}=\frac{I_{\mathrm{complexe}}}{I_{\mathrm{libre}}+I_{\mathrm{complexe}}}$$

On ajuste la courbe de saturation, ou l’on lit la concentration **libre** de protéine au point où les deux bandes ont la même intensité. Cette concentration vaut $K_d$ pour une liaison à un site. La concentration ajoutée l’approche lorsque la sonde est en quantité suffisamment faible.

La figure 6B montre que **la répression augmente lorsque la constante de dissociation diminue**. Cette tendance concorde avec une répression qui dépend de la reconnaissance de l’ARN. Elle est également cohérente avec les contraintes de structure et d’identité des bases mises en évidence dans la première partie. La droite approximative sur des axes logarithmiques décrit une corrélation empirique dans cet essai.

### Q9
#### Solution

Un défaut de répression peut résulter d’une quantité insuffisante de protéine fonctionnelle, par exemple en cas de mauvaise accumulation, de dégradation ou de mauvais repliement. Il peut également venir d’une diminution de la reconnaissance de l’ARN, par altération d’un contact ou de la conformation de la région qui lie l’ARN. **La baisse du signal du rapporteur est compatible avec ces différents mécanismes.** Une mesure indépendante de la quantité de protéine soluble et une mesure directe de liaison aideraient à les départager.

### Q10
#### Solution

Une répression améliorée sur un ARN modifié, à quantité de protéine comparable, est compatible avec une **compensation fonctionnelle**. Le profil de répression sur l’ARN de référence aide à interpréter cette compensation. Une amélioration générale suggère un effet plus large sur la capacité de liaison ou de répression. Une amélioration principalement observée sur les cibles modifiées suggère un changement de préférence entre cibles. Des changements indirects de conformation ou de présentation des surfaces de contact peuvent produire ces effets. Le signal du rapporteur mesure la répression, et l’affinité ainsi que les contacts directs demandent des observations indépendantes.

### Q11
#### Solution

**Une hélice α idéale compte environ 3,6 résidus par tour.** Deux résidus successifs sont donc décalés d’environ $100^\circ$ autour de l’axe. Les positions $i$ et $i+4$ sont approximativement sur la même face, avec un décalage d’environ $40^\circ$. Une projection en roue permet de raisonner sur la face portant les contacts connus et sur la position relative d’autres résidus. L’orientation exacte des chaînes latérales dans un complexe dépend aussi de leur conformation.

La chaîne latérale de l’arginine porte un groupement guanidinium positif au pH physiologique. Elle peut interagir avec les phosphates négatifs de l’ARN et former des liaisons hydrogène avec des phosphates ou des bases. **Une face riche en arginines est compatible avec une interface de liaison à l’ARN.**

### Q12
#### Solution

Le taux de répression est le rapport entre les activités du rapporteur en l’absence et en présence du ligand. Une valeur voisine de 1 correspond à une faible répression. Une baisse sur le témoin à un site peut traduire une perte de liaison résiduelle ou un effet général sur la disponibilité de la protéine fonctionnelle.

Un faible signal comparable sur ce témoin permet de concentrer l’analyse sur la baisse supplémentaire observée dans la condition où deux occupations sont possibles. **Un défaut de coopération entre les deux occupations est compatible avec ce profil.** Comme le témoin seul est proche du niveau de fond, la conservation de la première liaison reste à vérifier indépendamment.

### Q13
#### Solution

La bande la plus mobile correspond à l’ARN libre. Sous le modèle de recrutement successif, **les espèces 1 à 6 correspondent à un même ARN associé respectivement à une, deux, trois, quatre, cinq et six molécules de protéine**. La série des retards rend compte d’occupations croissantes.

Dans la première classe, l’espèce 1 prédomine. Le premier ligand peut se fixer et la formation de complexes plus occupés est fortement limitée. Dans la seconde classe, l’espèce 2 prédomine. Le recrutement d’un deuxième ligand est conservé et l’accumulation des complexes supérieurs est limitée. Cette lecture repose sur les bandes dominantes et sur la plage étudiée.

### Q14
#### Solution

Les chaînes latérales aliphatiques citées sont hydrophobes. Leur conservation est compatible avec une sélection purificatrice préservant des contacts entre protéines ou la stabilité du repliement. La conservation seule laisse ces deux rôles possibles.

**Un modèle d’assemblage comporte un ancrage initial sur l’ARN, une étape de recrutement du deuxième ligand et une extension jusqu’à six ligands.** La première classe de profils indique une limitation dès le deuxième recrutement. La seconde indique une limitation de l’extension au-delà de deux ligands. Les étapes successives peuvent dépendre de contacts protéine–protéine distincts et de contacts additionnels avec l’ARN. Plusieurs géométries d’assemblage restent compatibles avec la distribution des espèces.

## Bilan

L’étude de Bengkala relie la ségrégation familiale, la cartographie, la recherche d’un orthologue et une mise à l’épreuve fonctionnelle. Le second problème mobilise la conservation de séquence, la compensation, l’équilibre de liaison et les occupations successives d’un ARN. Une conclusion expérimentale précise ce que mesure le témoin et ce qui reste à vérifier par une observation indépendante.
