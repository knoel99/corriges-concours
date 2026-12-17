# Bac technologique STL — Biochimie, Biologie et Biotechnologies — Polynésie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2a1f73d73a620836581e6f716651c987ee98d408#diff-4615f19a81afec91b97524b7812a2dcf5cb57be0599214c41e3875c68dcb3f2e) |

## Présentation du sujet

Épreuve de spécialité « Biochimie, Biologie et Biotechnologies » du baccalauréat technologique STL, session 2022, Polynésie (durée 3 h, calculatrice autorisée). Le sujet, « La ruminococcine C1 contre la résistance aux antibiotiques », suit la production d'un peptide antimicrobien, RumC1, naturellement produit par *Ruminococcus gnavus*, puis produit par une souche d'*Escherichia coli* transformée, et évalue son intérêt thérapeutique contre les infections du tube digestif.

Le sujet comporte **deux parties et 16 questions** :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q15, durée indicative 2 h 30) : conditions de culture des deux souches (Q1–Q3) ; transformation d'*E. coli* et sélection des clones recombinés (Q4–Q6) ; extraction, purification et quantification du peptide (Q7–Q10) ; détermination de l'activité antibactérienne (Q11–Q12) ; étude de la toxicité et de la stabilité digestive (Q13–Q15) ;
- **Partie II — Question de synthèse** (Q16, durée indicative 30 min) : intérêt d'une nouvelle réglementation sur l'usage des antibiotiques dans les élevages.

**Choix laissés au candidat.** Le sujet propose des choix pour trois compétences : C1, deux questions parmi Q1\*, Q4\* et Q15\* ; C3, trois questions parmi Q5\*\*, Q9\*\*, Q11\*\* et Q13\*\* ; C4, trois questions parmi Q3\*\*\*, Q6\*\*\*, Q12\*\*\* et Q14\*\*\*. Les questions Q2, Q7, Q8, Q10 et Q16 sont obligatoires. Ce corrigé traite toutes les questions : chaque candidat y trouve les questions de son choix, et le corrigé reste utile pour réviser l'ensemble des notions abordées.

**Notions mobilisées** : croissance microbienne, milieux de culture, aérobiose et anaérobiose ; transformation bactérienne, plasmides, enzymes de restriction, ligation, sélection par résistance à un antibiotique, gène rapporteur GFP et inactivation insertionnelle ; dosage des protéines par la méthode du biuret ; concentration minimale inhibitrice, spectre d'action, coloration de Gram ; cytotoxicité ; digestion et enzymes digestives ; antibiorésistance et approche « une seule santé ».

**Difficulté et gestion du temps.** En 3 h, le candidat traite 13 des 16 questions (5 obligatoires et 8 au choix), dont la synthèse de 30 min. Pour les calculs (Q2, Q7, Q8, Q9), réserver du temps à la vérification des unités. Les questions d'argumentation (Q3, Q6, Q12, Q14) demandent une réponse structurée. Avant de commencer, repérer les questions obligatoires et faire ses choix pour chaque compétence. Pour la synthèse (Q16), préparer au brouillon un plan en reliant chaque argument aux données du document 7.

## Partie I — Questionnement scientifique et technologique

**Rappels de cours — croissance et culture des bactéries.** Une population bactérienne cultivée en milieu non renouvelé traverse généralement quatre phases : la phase de latence, où les bactéries s'adaptent au milieu et où leur nombre varie peu ; la phase exponentielle, où la division est régulière et la concentration en bactéries suit $N(t) = N_0 e^{\mu t}$ ; la phase stationnaire, où le nombre de bactéries viables se stabilise ; la phase de déclin, où le nombre de bactéries viables diminue. La vitesse spécifique de croissance $\mu$ s'exprime en h⁻¹ ; le temps de doublement vaut $t_d = \ln 2 / \mu$.

Un milieu de culture apporte une source de carbone, une source d'azote, des sels et, éventuellement, des facteurs de croissance. Un milieu complexe contient des extraits biologiques (peptones, extrait de levure) dont la composition exacte n'est pas connue ; un milieu synthétique est défini composé par composé. Les bactéries aérobies strictes exigent de l'oxygène ; les bactéries anaérobies strictes ne peuvent se multiplier qu'en l'absence d'oxygène et demandent souvent un milieu réducteur (cystéine, thioglycolate) et une atmosphère contrôlée. Un tampon limite les variations de pH liées au métabolisme.

**Rappels de cours — transformation et clonage.** La transformation est l'acquisition par une bactérie d'ADN exogène, ici un plasmide. Le plasmide du document 2 est une molécule d'ADN circulaire capable de se répliquer dans la bactérie. Il porte une origine de réplication (Ori), un marqueur de sélection, un promoteur et un gène rapporteur. Les enzymes de restriction coupent l'ADN au niveau de séquences spécifiques. La ligase relie les extrémités compatibles. Le marqueur de sélection et le gène codant la protéine fluorescente GFP apportent deux informations différentes (Q5 et Q6).

**1. Vérification des conditions de culture de la souche productrice**

### Q1
> [!INDICATION]
> Comparer point par point les deux milieux (composition, richesse, coût) et les paramètres d'incubation (atmosphère, température).

> [!INDICATION]
> Quelles différences entre les deux milieux peuvent expliquer l'écart de prix ? Quelle contrainte supplémentaire impose l'une des deux atmosphères ?

#### Solution

D'après le document 1a, les deux souches sont cultivées à 37 °C dans des milieux complexes. Les conditions diffèrent sur les points suivants.

- **Milieu d'*E. coli*** — Bouillon LB : peptones trypticase-soja (10 g), extrait de levure (5 g), NaCl (10 g), eau qsp 1 L. La culture se fait en aérobiose et le milieu coûte 1,20 €/L.
- **Milieu de *R. gnavus*** — Bouillon Schaedler : peptones trypticase-soja (10 g), peptones de viande (5 g), extrait de levure (5 g), glucose (5 g), tampon Tris (0,75 g), cystéine (0,4 g), hémine (0,01 g), NaCl (1,7 g), eau qsp 1 L. La culture se fait en anaérobiose et le milieu coûte 4,90 €/L.

Le bouillon LB ne contient que trois constituants en plus de l'eau, tandis que le milieu Schaedler de *R. gnavus* est plus riche et supplémenté : glucose, tampon Tris pour limiter les variations de pH, cystéine (agent réducteur qui consomme l'oxygène), hémine (facteur de croissance). Dans les conditions du document, la culture de *R. gnavus* exige une atmosphère sans oxygène et un milieu réducteur, alors qu'*E. coli* se cultive facilement en aérobiose. Le milieu de *R. gnavus* coûte 4,90 €/L, soit environ quatre fois plus cher que le LB (1,20 €/L).

L'intérêt de produire RumC1 par *E. coli* est donc triple : la culture est plus simple (aérobiose, milieu ordinaire), le milieu est moins coûteux et la croissance est plus rapide (Q2). La masse de peptide obtenue sera comparée en Q9. *E. coli* est en outre un hôte de laboratoire bien connu, facile à transformer génétiquement, ce qui permet d'y introduire le gène *rumC1* et d'en contrôler l'expression.

> [!METHODE]
> Pour comparer deux procédés, dresser un tableau critère par critère, puis conclure explicitement sur les critères imposés par l'énoncé.

> [!PIEGE]
> Ne pas se contenter de décrire les milieux : la question demande une comparaison et l'intérêt du choix d'*E. coli*, il faut donc conclure.

### Q2
> [!INDICATION]
> En phase exponentielle, la concentration en bactéries suit $N = N_0 e^{\mu t}$. Quelle transformation mathématique donne une droite ?

> [!INDICATION]
> Sur la courbe de $\ln N$ en fonction du temps, choisir deux points de la partie rectiligne croissante et calculer le rapport de la variation de $\ln N$ sur la variation de $t$.

#### Solution

Soit $t_0$ un instant de la phase exponentielle et $N_0 = N(t_0)$. Au cours de cette phase, la concentration en bactéries suit la loi

$$N(t) = N_0 e^{\mu_{\text{expo}}(t-t_0)}$$

En prenant le logarithme népérien des deux membres :

$$\ln N(t) = \ln N_0 + \mu_{\text{expo}}(t-t_0)$$

La courbe du document 1b représente $\ln N$ en fonction du temps : sa portion rectiligne croissante (phase exponentielle) a pour coefficient directeur $\mu_{\text{expo}}$. On choisit deux points $M_1(t_1, \ln N_1)$ et $M_2(t_2, \ln N_2)$ de cette portion. On applique la formule du document 1b.

$$\mu_{\text{expo}} = \frac{\ln N_2 - \ln N_1}{t_2 - t_1}$$

Sur la portion presque rectiligne entre 5 h et 10 h, on lit $\ln N_1 \approx 4$ et $\ln N_2 \approx 12$. On obtient

$$\mu_{\text{expo}} \approx \frac{12-4}{10-5}\ \text{h}^{-1}$$

$$\boxed{\mu_{\text{expo}} \approx 1{,}6\ \text{h}^{-1}}$$

Le temps de doublement $t_d = \ln 2 / \mu_{\text{expo}}$ vaut donc environ 0,43 h, soit 26 min.

> [!METHODE]
> Pour déterminer une vitesse spécifique de croissance, toujours passer par $\ln N$ : la pente de la partie rectiligne croissante est $\mu_{\text{expo}}$, alors que la courbe $N(t)$ est exponentielle et difficile à lire directement.

> [!PIEGE]
> Ne pas prendre la phase stationnaire : la pente de $\ln N$ y est nulle, ce qui donnerait $\mu = 0$. Vérifier aussi que les deux points choisis appartiennent bien à la phase exponentielle.

### Q3
> [!INDICATION]
> Reprendre les trois critères du sujet (facilité de culture, coût, vitesse de croissance) et confronter les deux souches à chacun.

> [!INDICATION]
> Utiliser la valeur trouvée en Q2 pour chiffrer l'écart entre les deux vitesses spécifiques.

#### Solution

Les trois critères de choix sont la facilité de culture, le coût minimum du milieu et la vitesse spécifique de croissance élevée.

- **Facilité de culture** : *E. coli* se cultive en aérobiose, dans un milieu LB simple ; la culture de *R. gnavus* nécessite ici un milieu réducteur supplémenté (cystéine, hémine, tampon), donc un dispositif de culture anaérobie plus contraignant.
- **Coût** : le milieu LB coûte 1,20 €/L contre 4,90 €/L pour le milieu Schaedler, soit un coût environ quatre fois plus faible pour *E. coli*.
- **Vitesse de croissance** : la vitesse spécifique de croissance d'*E. coli* en phase exponentielle (Q2) est d'environ 1,6 h⁻¹, soit 60 % de plus que celle de *R. gnavus* (1,0 h⁻¹).

Les trois critères sont donc en faveur d'*E. coli*. De plus, *E. coli* est un hôte bien caractérisé, facile à transformer par un plasmide recombinant, ce qui permet d'y produire le peptide RumC1 qu'il ne synthétise pas naturellement. Le choix d'*E. coli* pour la production de RumC1 est donc pleinement justifié.

> [!METHODE]
> Un choix technologique se justifie en reprenant explicitement les critères du cahier des charges, puis en concluant : ici, *E. coli* l'emporte sur les trois critères.

**2. Transformation de la bactérie *E. coli***

### Q4
> [!INDICATION]
> Repérer sur la carte du plasmide pETM-40 le site SmaI, le promoteur P, le gène *kanR* et l'origine Ori. L'insert amplifié porte un site SmaI à chaque extrémité.

> [!INDICATION]
> Sur quelle partie de la carte se trouve le site SmaI ? Représenter les deux parties du gène concerné de part et d'autre de l'insert en conservant la forme circulaire du plasmide.

#### Solution

Le gène *rumC1* est amplifié avec un site SmaI à chaque extrémité, puis digéré par SmaI ; le plasmide pETM-40 est digéré par la même enzyme. La ligation insère le gène *rumC1* au site SmaI du plasmide, à l'intérieur du gène codant la GFP. Le plasmide recombiné comporte donc :

- le gène *rumC1* inséré au site SmaI, encadré par les deux sites SmaI reconstitués ;
- le gène de la GFP interrompu par l'insert (GFP non fonctionnelle) ;
- le gène *kanR*, conférant la résistance à la kanamycine ;
- l'origine de réplication Ori ;
- le promoteur P, situé en amont du gène de la GFP interrompu.

Schéma simplifié du plasmide circulaire recombiné d'après le document 2. Les deux parties du gène de la GFP sont notées 5′ et 3′.

```text
┌── P → ──[GFP 5′ (ClaI)]──SmaI──[rumC1]──SmaI──[GFP 3′]──┐
│                    pETM-40 recombiné                    │
└──[← Ori]────────────────────────────────XbaI──[kanR →]──┘
```

Les sites ClaI et XbaI conservent leur position relative. Les deux extrémités issues de la coupure par SmaI étant identiques, l'insert peut se trouver dans deux sens. La carte seule ne prouve donc pas la production de RumC1.

> [!PIEGE]
> Une carte simplifiée indique la position de l'insert. Sa présence ne garantit pas que le gène s'exprime sous le contrôle de P.

> [!METHODE]
> Sur une carte simplifiée, conserver l'ordre des repères du document et distinguer clairement l'insert du reste du plasmide.

### Q5
> [!INDICATION]
> Le gène *kanR* est porté par le plasmide. Que devient une bactérie sans plasmide sur un milieu contenant de la kanamycine ?

> [!INDICATION]
> Comparer les marqueurs du plasmide initial et du plasmide représenté en Q4. Que peut-on en déduire sur la portée de la sélection ?

#### Solution

Le plasmide pETM-40 porte le gène *kanR*, qui confère à la bactérie une résistance à la kanamycine.

Après transformation, les bactéries sont cultivées sur un milieu contenant de la kanamycine. Seules les bactéries ayant acquis le plasmide, et donc le gène *kanR*, peuvent s'y multiplier et former des colonies ; les bactéries non transformées, sensibles à la kanamycine, ne se développent pas. Ce milieu sélectionne donc les bactéries transformées.

Cette sélection repose sur la présence du plasmide, mais elle ne permet pas de distinguer les plasmides recombinés (portant l'insert *rumC1*) des plasmides non recombinés (refermés sans insert) : les deux confèrent la résistance à la kanamycine. C'est pourquoi une seconde étape de criblage est nécessaire (Q6).

> [!METHODE]
> Un gène de résistance est un marqueur de sélection : il permet de ne faire pousser que les bactéries qui ont acquis le plasmide.

> [!PIEGE]
> Ne pas conclure que la kanamycine sélectionne les bactéries produisant RumC1 : elle sélectionne seulement la présence du plasmide, recombiné ou non.

### Q6
> [!INDICATION]
> Où se situe le site SmaI par rapport au gène GFP ? Que devient la fluorescence si un insert interrompt ce gène ?

> [!INDICATION]
> Pour chacun des deux types de colonies, relier la fluorescence observée à l'état du gène de la GFP.

#### Solution

Le site SmaI utilisé pour le clonage se situe à l'intérieur du gène codant la GFP. Lorsque le gène *rumC1* est inséré à ce site, il interrompt la séquence codante de la GFP : la protéine GFP n'est plus produite sous forme fonctionnelle, et la colonie ne fluoresce pas. C'est le phénomène d'inactivation insertionnelle.

Dans le modèle du sujet, une colonie fluorescente possède un gène de la GFP intact. Son plasmide s'est refermé sans l'insert *rumC1*.

Les colonies résistantes à la kanamycine et **non fluorescentes** sont donc les candidates retenues pour la suite. L'absence de fluorescence indique que le gène de la GFP est interrompu, sans démontrer à elle seule que le peptide RumC1 est produit.

> [!METHODE]
> L'inactivation insertionnelle d'un gène rapporteur est un criblage : elle distingue les plasmides recombinés des plasmides refermés sans insert.

> [!PIEGE]
> La résistance à la kanamycine ne suffit pas à distinguer les recombinants : un plasmide vide confère aussi la résistance. Il faut le criblage par fluorescence.

**3. Extraction, purification et quantification du peptide RumC1**

### Q7
> [!INDICATION]
> Appliquer l'équation aux grandeurs du document 3 : la concentration de l'échantillon est proportionnelle à son absorbance, le facteur de proportionnalité étant donné par l'étalon.

> [!INDICATION]
> Vérifier ensuite que la concentration trouvée reste dans le domaine de linéarité de la méthode.

#### Solution

La méthode du biuret repose sur la proportionnalité entre l'absorbance à 540 nm et la concentration en protéines. L'équation aux grandeurs du document 3 s'écrit :

$$\rho(\text{RumC1}) = \rho_{\text{étalon}} \times \frac{A_{\text{échantillon}}}{A_{\text{étalon}}}$$

Avec $\rho_{\text{étalon}} = 5{,}00\ \text{g}\cdot\text{L}^{-1}$, $A_{\text{étalon}} = 0{,}313$ et $A_{\text{échantillon}} = 0{,}387$ :

$$\frac{\rho(\text{RumC1})}{\text{g}\cdot\text{L}^{-1}} = 5{,}00 \times \frac{0{,}387}{0{,}313}$$

$$\boxed{\rho(\text{RumC1}) \approx 6{,}18\ \text{g}\cdot\text{L}^{-1}}$$

Cette valeur est inférieure à la limite de linéarité de la méthode (10 g/L). La relation de proportionnalité utilisée est donc applicable.

> [!METHODE]
> Dans un dosage par étalonnage, on écrit la proportionnalité entre la grandeur mesurée (absorbance) et la grandeur cherchée (concentration), puis on isole la grandeur cherchée.

> [!PIEGE]
> Vérifier la limite de linéarité (10 g/L) : au-delà, la proportionnalité n'est plus assurée.

### Q8
> [!INDICATION]
> La concentration en masse est une masse par unité de volume. Convertir le volume de la fraction en litres avant de multiplier.

#### Solution

La concentration en masse est la masse de peptide par unité de volume :

$$m = \rho(\text{RumC1}) \times V$$

Le volume de la fraction purifiée est $V = 30\ \text{mL}$, soit $0{,}030\ \text{L}$ :

$$
\begin{aligned}
m &\approx 6{,}18\ \text{g}\cdot\text{L}^{-1} \times 0{,}030\ \text{L}\\
  &\approx 0{,}185\ \text{g}
\end{aligned}
$$

$$\boxed{m \approx 185\ \text{mg}}$$

La fraction purifiée contient donc environ 185 mg de peptide RumC1.

> [!PIEGE]
> Avec une concentration en g/L, exprimer le volume en litres pour obtenir une masse en grammes. Convertir ensuite les grammes en milligrammes.

### Q9
> [!INDICATION]
> Comparer les masses obtenues dans les mêmes conditions expérimentales et exprimer le rapport, pas seulement la différence.

#### Solution

La souche *R. gnavus* cultivée dans des conditions identiques produit 10 mg de peptide RumC1, tandis que la stratégie par *E. coli* permet d'en obtenir environ 185 mg. Le rapport des masses vaut :

$$\frac{m_{\text{E. coli}}}{m_{\text{R. gnavus}}} \approx \frac{185}{10}$$

$$\boxed{\frac{m_{\text{E. coli}}}{m_{\text{R. gnavus}}} \approx 18{,}5}$$

Dans les conditions de l'essai, la masse obtenue avec *E. coli* représente **environ 18,5 fois celle obtenue avec *R. gnavus***. Ce résultat confirme l'intérêt du choix d'*E. coli*.

> [!METHODE]
> Le rapport des deux masses indique par quel facteur la quantité obtenue a été multipliée. Pour calculer un rendement de purification, il faudrait connaître la masse de peptide avant purification.

### Q10
> [!INDICATION]
> Repérer dans la question le point de départ imposé et le résultat final à faire figurer dans le logigramme.

> [!INDICATION]
> Pour chaque étape, distinguer l'opération réalisée et ce qu'elle permet d'obtenir.

#### Solution

Logigramme à partir des bactéries transformées

```text
[bactéries E. coli transformées]
          │
          │ sélection sur milieu à la kanamycine
          ▼
[clones résistants à la kanamycine]
          │
          │ criblage : colonies non fluorescentes
          ▼
[clone recombinant retenu]
          │
          │ culture en milieu LB, 37 °C, aérobiose
          ▼
[biomasse bactérienne]
          │
          │ extraction du peptide
          ▼
[fraction peptidique brute]
          │
          │ purification
          ▼
[fraction purifiée de RumC1 (30 mL)]
          │
          │ dosage par la méthode du biuret
          ▼
[quantification : ρ ≈ 6,18 g/L, m ≈ 185 mg]
```

> [!METHODE]
> Un logigramme se lit de haut en bas : chaque flèche porte l'opération réalisée, chaque cadre le produit obtenu. Il doit permettre de retrouver l'enchaînement sans le texte.

**4. Vérification de l'effet antibactérien du peptide RumC1 sur différentes souches bactériennes**

### Q11
> [!INDICATION]
> Dans le document 4, les concentrations décroissent de gauche à droite. Repérer les signes qui correspondent à une absence de croissance.

> [!INDICATION]
> En lisant de gauche à droite, quelle est la dernière colonne portant le signe « − » ? Que peut-on conclure si toute la ligne comporte des « + » ?

#### Solution

La concentration minimale inhibitrice (CMI) est la plus faible concentration d'agent antibactérien qui inhibe totalement la croissance visible après 24 à 48 h à 37 °C. Dans le tableau du document 4, la croissance est notée « + » et l'absence de croissance « − ». Pour chaque souche, on cherche la plus faible concentration pour laquelle la croissance est absente.

- *Clostridium difficile* (Gram +) — 6,25 µmol·L⁻¹.
- *Enterococcus faecalis* (Gram +) — 12,5 µmol·L⁻¹.
- *Staphylococcus aureus* (Gram +) — 25 µmol·L⁻¹.
- *Pseudomonas aeruginosa* (Gram −) — CMI supérieure à 100 µmol·L⁻¹ (non atteinte).
- *Salmonella enterica* (Gram −) — CMI supérieure à 100 µmol·L⁻¹ (non atteinte).

Pour *C. difficile*, la croissance est absente à 6,25 µmol·L⁻¹ et présente à 3,125 µmol·L⁻¹ : la CMI vaut 6,25 µmol·L⁻¹. Pour *E. faecalis*, elle vaut 12,5 µmol·L⁻¹ ; pour *S. aureus*, 25 µmol·L⁻¹. Pour *P. aeruginosa* et *S. enterica*, la croissance est présente à toutes les concentrations testées, y compris 100 µmol·L⁻¹ : la CMI n'est pas atteinte et dépasse 100 µmol·L⁻¹.

Une molécule est qualifiée d'antibactérienne vis-à-vis d'une souche si sa CMI est inférieure ou égale à 25 µmol·L⁻¹. RumC1 est donc actif sur *C. difficile*, *E. faecalis* et *S. aureus*, mais pas sur *P. aeruginosa* ni *S. enterica*.

> [!METHODE]
> À la CMI, la croissance est absente. Elle redevient visible à la concentration testée immédiatement inférieure. Si la CMI dépasse la gamme étudiée, donner une borne.

### Q12
> [!INDICATION]
> Comparer les souches sensibles et insensibles du point de vue de leur coloration de Gram.

> [!INDICATION]
> Relier la définition du spectre large (Gram + et Gram −) à la liste des souches effectivement inhibées.

#### Solution

Les trois souches sensibles à RumC1 (*C. difficile*, *E. faecalis*, *S. aureus*) sont des bactéries à Gram positif. Les deux souches insensibles (*P. aeruginosa* et *S. enterica*) sont des bactéries à Gram négatif.

Un agent antibactérien à spectre large agit à la fois sur les bactéries Gram + et Gram −. Dans le document 4, seules les trois souches Gram + sont sensibles à RumC1.

**Sur les cinq souches testées, RumC1 présente donc un spectre d'action étroit.**

> [!METHODE]
> Appliquer le critère donné dans le sujet en croisant les CMI et le type de Gram des souches testées. Le résultat ne peut pas être généralisé à toutes les espèces bactériennes.

**5. Étude de l'utilisation possible in vivo du peptide RumC1 en thérapeutique**

### Q13
> [!INDICATION]
> Pour chaque couleur de l'histogramme, repérer la plus petite barre et comparer sa hauteur au seuil de viabilité de 80 %.

> [!INDICATION]
> Examiner toute la gamme du document 5, puis situer les CMI de Q11 dans cette gamme. À quelle échelle la viabilité a-t-elle été étudiée ?

#### Solution

Le document 5 mesure la viabilité de cellules intestinales et gastriques en présence de concentrations croissantes de RumC1 ; la survie est considérée comme satisfaisante au-delà de 80 %.

Sans RumC1, la viabilité est de 100 % pour les deux types cellulaires. Sur toute la gamme testée, jusqu'à 200 µmol·L⁻¹, elle reste comprise entre environ 94 et 100 % pour les cellules intestinales et entre 85 et 100 % pour les cellules gastriques. Le minimum, environ 85 %, est observé pour les cellules gastriques à 3,1 µmol·L⁻¹.

À 25 µmol·L⁻¹, la plus élevée des trois CMI mesurées en Q11, on lit environ 94 % de viabilité pour les cellules intestinales et 87 % pour les cellules gastriques.

**La survie des deux types de cellules est satisfaisante à toutes les concentrations testées.** Ce résultat in vitro est encourageant, mais il ne démontre pas l'absence de toxicité chez le patient.

> [!PIEGE]
> Une CMI mesure l'effet sur une souche bactérienne. Elle ne fixe aucune dose thérapeutique pour l'être humain.

### Q14
> [!INDICATION]
> Dans quel organe chaque enzyme agit-elle ? Pour la pancréatine, distinguer l'organe qui produit les enzymes du compartiment où elles sont libérées.

> [!INDICATION]
> Comparer les pH des deux expériences aux intervalles du schéma. Repérer les paramètres communs aux deux essais.

#### Solution

Chaque expérience du document 6 reproduit les conditions physico-chimiques d'un compartiment du tube digestif.

- **Expérience 1** — La pepsine est sécrétée dans l'estomac. Le pH de 2,0 se situe dans l'intervalle gastrique de 1,5 à 2,0 indiqué dans le document 6a. L'expérience reproduit donc le milieu acide de l'estomac.
- **Expérience 2** — La pancréatine est un mélange d'enzymes sécrétées par le pancréas et libérées dans l'intestin grêle. Le pH de 7,3 appartient à l'intervalle de 7,2 à 7,5 indiqué pour l'intestin grêle. L'expérience reproduit donc ce milieu légèrement basique.

Dans les deux expériences, 37 °C correspond à la température corporelle. La même durée d'incubation de 2 h permet de comparer les activités résiduelles après un temps d'exposition identique. Le document ne précise pas les durées réelles de transit.

> [!METHODE]
> Distinguer les paramètres qui reproduisent le milieu étudié de ceux qui servent à comparer les expériences à durée égale.

### Q15
> [!INDICATION]
> Comparer l'activité antimicrobienne résiduelle après chaque traitement. Qu'est-ce que cela implique pour une administration orale ?

> [!INDICATION]
> Distinguer la résistance au passage digestif de l'absence de toxicité : ce sont les deux conditions posées en introduction de la partie 5.

#### Solution

Après 2 h d'incubation en présence de pepsine à pH 2,0 (expérience 1) comme en présence de pancréatine à pH 7,3 (expérience 2), l'activité antimicrobienne résiduelle du peptide RumC1 est de 100 %.

**RumC1 conserve donc toute son activité antimicrobienne dans chacun des deux milieux digestifs simulés.** Les deux expériences sont distinctes. Elles ne reproduisent pas le passage successif dans les deux milieux.

Ces résultats et la viabilité satisfaisante des cellules étudiées en Q13 justifient de poursuivre l'étude d'une administration orale pour traiter des infections digestives. L'activité dans le tube digestif et l'innocuité chez l'être humain restent à établir in vivo.

> [!METHODE]
> Une activité résiduelle de 100 % indique qu'aucune perte d'activité n'a été mesurée dans les conditions de l'essai.

> [!PIEGE]
> Les essais portent sur l'activité du peptide et la viabilité de cellules en culture. Ils ne démontrent pas l'efficacité d'un traitement chez un patient.

**Compléments de cours — Partie I**

**Croissance et cinétique.** En phase exponentielle, la vitesse **spécifique** de croissance est constante et maximale dans les conditions étudiées. La loi $N = N_0 e^{\mu t}$ s'écrit aussi $\ln N = \ln N_0 + \mu t$ : sur un graphe semi-logarithmique, la phase exponentielle est une droite. Le temps de doublement $t_d = \ln 2 / \mu$ est l'indicateur le plus parlant pour comparer deux souches : plus $\mu$ est grand, plus $t_d$ est court. Un milieu plus riche ne garantit pas une croissance plus rapide si la souche est fastidieuse ou anaérobie.

**Milieux et atmosphères.** Le bouillon LB associe des peptones (source de carbone, d'azote et d'acides aminés), de l'extrait de levure (vitamines et facteurs de croissance) et du chlorure de sodium (pression osmotique). Le bouillon Schaedler ajoute du glucose (source de carbone fermentescible), un tampon Tris (stabilité du pH), de la cystéine (agent réducteur qui élimine l'oxygène) et de l'hémine (facteur de croissance pour les bactéries exigeantes). Ces conditions de culture indiquent l'absence d'oxygène. Elles ne suffisent pas à établir que la bactérie est anaérobie stricte.

**Transformation et sélection.** La transformation consiste à faire pénétrer un plasmide dans une bactérie compétente. Le plasmide recombinant est construit in vitro par digestion et ligation. La sélection sur kanamycine ne retient que les bactéries porteuses du plasmide ; le criblage par la GFP distingue ensuite les recombinants. L'inactivation insertionnelle est un principe général : un gène rapporteur interrompu par l'insert perd sa fonction, ce qui se traduit par un changement de phénotype observable (ici, l'absence de fluorescence).

**Dosage des protéines.** La méthode du biuret repose sur la formation, en milieu alcalin, d'un complexe violet entre les ions cuivre(II) et les liaisons peptidiques. L'absorbance à 540 nm est proportionnelle à la concentration en protéines dans le domaine de linéarité (ici, jusqu'à 10 g/L). Le blanc réactif permet de faire la tare ; l'étalon donne le facteur de réponse. L'équation aux grandeurs s'écrit $\rho_{\text{échantillon}} = \rho_{\text{étalon}} \times A_{\text{échantillon}} / A_{\text{étalon}}$.

**CMI et spectre.** La CMI se détermine en milieu liquide, en microplaque, par dilutions successives : on cherche la plus faible concentration pour laquelle aucune croissance visible n'apparaît après 24 à 48 h. Une CMI basse traduit une forte activité. Dans cet exercice, on compare les types de Gram des souches sensibles pour caractériser le spectre d'action. La coloration de Gram distingue les bactéries à paroi épaisse (Gram +, colorées en violet) des bactéries à membrane externe (Gram −, colorées en rose).

**Toxicité et digestion.** Un test de viabilité cellulaire mesure la proportion de cellules vivantes en présence de concentrations croissantes d'une molécule ; le seuil de 80 % est ici la limite de survie satisfaisante. Le document 6 évalue séparément l'activité du peptide après exposition aux conditions de l'estomac (pH acide, pepsine) et de l'intestin grêle (pH légèrement basique, pancréatine). Une mesure d'activité ne renseigne pas directement sur l'intégrité de la molécule.

## Partie II — Question de synthèse

**Rappels de cours — antibiorésistance et réglementation.** L'antibiorésistance est la capacité d'une bactérie à se multiplier en présence d'une concentration d'antibiotique qui inhibe les bactéries sensibles. Elle peut être naturelle ou acquise. L'usage d'un antibiotique favorise les bactéries qui lui résistent. En élevage, l'usage d'antibiotiques comme facteurs de croissance ou pour compenser de mauvaises pratiques exerce une pression de sélection. Les bactéries résistantes et leurs gènes peuvent passer à l'homme par l'alimentation, le contact direct ou l'environnement. L'approche « une seule santé » relie santé animale, santé humaine et santé environnementale. Le plan national Écoantibio vise à réduire l'exposition des animaux aux antibiotiques. La réglementation européenne prévoit aussi d'encadrer les importations et de réserver certains antimicrobiens à la médecine humaine.

### Q16
> [!INDICATION]
> Relever les usages visés par la réglementation. Pourquoi une exposition excessive des animaux aux antibiotiques pose-t-elle aussi un problème de santé humaine ?

> [!INDICATION]
> Pour chaque mesure européenne, chercher dans les autres ressources du document 7 un risque qu'elle permet de limiter ou un bénéfice attendu.

> [!INDICATION]
> Comparer les dates des mesures et celles des résultats chiffrés. Quelle grandeur a réellement été mesurée dans le cadre du plan Écoantibio ?

#### Solution

L'antibiorésistance est un phénomène mondial en constante augmentation : l'OMS alerte sur le risque de 10 millions de décès par an à l'horizon 2050. L'usage excessif des antibiotiques, notamment en élevage, accélère l'apparition de bactéries résistantes. Une nouvelle réglementation européenne sur le recours aux antibiotiques dans les élevages vise à limiter ce phénomène. En quoi cette réglementation est-elle un levier utile pour réduire l'antibiorésistance ?

**I. La réglementation agit sur les causes de l'antibiorésistance en élevage**

Le document 7 rappelle que l'usage excessif des antibiotiques en élevage accélère l'apparition de résistances. La nouvelle législation européenne limite fortement le recours aux antibiotiques dans les élevages : les médicaments vétérinaires ne doivent plus servir à améliorer la performance ou à compenser le non-respect des bonnes pratiques d'élevage. Lors d'un traitement, les bactéries sensibles sont éliminées ou leur croissance est freinée. Les bactéries résistantes sont alors avantagées et leur proportion peut augmenter. Éviter les usages injustifiés réduit cette pression de sélection et contribue à préserver l'efficacité des traitements chez les animaux. Le plan Écoantibio illustre cette logique : il vise à maintenir la baisse de l'exposition des animaux aux antibiotiques, et les résultats montrent une diminution de 10,9 % de l'exposition globale entre 2018 et 2019.

**II. Elle vise à réduire le risque de transmission des bactéries résistantes à l'homme**

Le document du ministère de l'Agriculture souligne que l'antibiorésistance est un problème commun à l'être humain et à l'animal : la résistance peut se propager dans l'environnement, être transmise à d'autres bactéries et être à l'origine de résistances croisées. Le risque pour la santé humaine existe par voie de contamination alimentaire ou par contact direct avec des animaux contaminés. La nouvelle réglementation européenne vise précisément à exclure les bactéries résistantes de l'alimentation humaine et impose que les denrées alimentaires importées respectent les normes de l'UE, notamment l'interdiction d'utiliser des antibiotiques pour favoriser la croissance des animaux. Ces mesures peuvent réduire le risque de contamination du consommateur sans l'éliminer. La réglementation s'inscrit ainsi dans une approche « une seule santé », qui relie santé animale, santé humaine et environnement.

**III. Elle préserve les antibiotiques critiques pour la médecine humaine**

Le document de l'ANSES rappelle que certains antibiotiques, dits critiques, sont particulièrement importants en médecine humaine : ils constituent une alternative, parfois la seule, aux antibiotiques auxquels les bactéries sont devenues résistantes. La nouvelle législation confie à la Commission européenne le pouvoir de sélectionner les antimicrobiens qui devront être réservés aux traitements humains. Réserver certaines molécules à l'usage humain limite la sélection, chez l'animal, de bactéries résistantes à ces molécules. Le bilan du plan Écoantibio montre qu'une forte réduction de l'exposition des animaux aux antibiotiques critiques est possible. Cette exposition a diminué de 86,0 % pour les fluoroquinolones et de 94,1 % pour les céphalosporines de dernières générations par rapport à 2013.

**Conclusion**

La nouvelle réglementation sur l'usage des antibiotiques dans les élevages est un levier essentiel contre l'antibiorésistance : elle interdit notamment l'usage des antibiotiques comme facteurs de croissance et vise à réduire le risque de transmission de bactéries résistantes à l'homme tout en préservant les traitements critiques. Les baisses d'exposition rapportées par l'ANSES en 2020 précèdent l'application de la réglementation européenne, prévue fin 2021 ou début 2022 d'après le document 7. Elles ne mesurent donc ni l'effet de cette réglementation ni l'évolution de la fréquence des résistances. La réglementation doit toutefois être complétée par la surveillance, la formation des éleveurs et des prescripteurs, la recherche d'alternatives aux antibiotiques — comme les peptides antimicrobiens tels que RumC1 — et une coordination internationale, car l'antibiorésistance ne connaît pas les frontières.

> [!METHODE]
> Une question de synthèse se construit comme une mini-dissertation : introduction qui pose le problème, deux ou trois parties argumentées, conclusion qui répond. Chaque argument doit s'appuyer sur un document précis, sans paraphrase inutile.

> [!PIEGE]
> Ne pas juxtaposer les documents : la synthèse exige de les confronter et de les organiser au service d'une démonstration. Éviter aussi l'avis personnel non étayé.

**Compléments de cours — Partie II**

**Mécanismes de l'antibiorésistance.** Une bactérie peut devenir résistante par mutation ou par acquisition de gènes de résistance provenant d'autres bactéries. On parle de résistance croisée quand un même mécanisme rend une bactérie résistante à plusieurs antibiotiques. L'usage excessif des antibiotiques favorise la sélection de bactéries résistantes.

**De l'élevage à l'homme.** Les animaux d'élevage peuvent héberger des bactéries résistantes, y compris des bactéries commensales ou pathogènes. Ces bactéries et leurs gènes de résistance peuvent contaminer les aliments lors de la découpe ou de la préparation, ou passer à l'homme par contact direct avec les animaux. Les résidus d'antibiotiques dans l'environnement peuvent également favoriser la sélection de bactéries résistantes. D'où l'importance de réduire l'usage en amont et d'encadrer les importations.

**Réglementation et plans nationaux.** La réglementation européenne présentée dans le document 7 interdit l'usage des antibiotiques vétérinaires pour améliorer les performances ou compenser de mauvaises pratiques, permet de réserver certains antimicrobiens à la médecine humaine et impose aux denrées importées de respecter les normes de l'UE. Le plan Écoantibio, mis en place par le ministère de l'Agriculture, vise à réduire l'exposition des animaux aux antibiotiques, en particulier aux antibiotiques critiques. Les résultats publiés par l'ANSES montrent une baisse de 10,9 % de l'exposition globale entre 2018 et 2019, et des baisses de 86,0 % (fluoroquinolones) et 94,1 % (céphalosporines de dernières générations) par rapport à 2013.

**Une seule santé et alternatives.** L'approche « une seule santé » reconnaît que la santé humaine, la santé animale et la santé environnementale sont interdépendantes : lutter contre l'antibiorésistance suppose d'agir simultanément sur les usages humains et vétérinaires, la surveillance, l'hygiène et la prévention. Les alternatives aux antibiotiques classiques — peptides antimicrobiens comme RumC1, bactériocines, vaccins, probiotiques — font partie des pistes pour réduire la pression de sélection.

## Bilan

**Méthodes à retenir**

- **Comparer deux procédés** : dresser un tableau critère par critère (milieu, atmosphère, température, coût, vitesse de croissance) et conclure sur les critères imposés (Q1, Q3).
- **Déterminer une vitesse spécifique de croissance** : en phase exponentielle, $\ln N = \ln N_0 + \mu t$ ; µ est la pente de la partie rectiligne croissante de la courbe $\ln N = f(t)$ (Q2).
- **Clonage** : amplification avec des sites de restriction, digestion par la même enzyme, ligation, transformation, sélection par un gène de résistance, criblage par inactivation insertionnelle d'un gène rapporteur (Q4–Q6).
- **Dosage colorimétrique** : appliquer l'équation aux grandeurs du biuret, vérifier la limite de linéarité, puis multiplier la concentration en masse par le volume pour obtenir la masse de peptide (Q7–Q8).
- **Comparer deux productions** : comparer les masses obtenues dans les mêmes conditions et exprimer le rapport (Q9).
- **Déterminer une CMI** : chercher la plus faible concentration inhibant totalement la croissance visible ; en déduire le spectre d'action à partir de la coloration de Gram (Q11–Q12).
- **Interpréter un test de cytotoxicité** : comparer la viabilité au seuil de 80 % sur toute la gamme testée (Q13).
- **Justifier un protocole** : relier l'enzyme, le pH et la température au milieu étudié et expliquer l'intérêt d'une durée commune (Q14).
- **Question de synthèse** : organiser la réponse en parties argumentées, chaque argument appuyé sur un document précis (Q16).

**Résultats numériques**

$\mu_{\text{expo}} \approx 1{,}6\ \text{h}^{-1}$ pour *E. coli*.

$\rho(\text{RumC1}) \approx 6{,}18\ \text{g}\cdot\text{L}^{-1}$ ; $m \approx 185\ \text{mg}$ ; rapport *E. coli*/*R. gnavus* $\approx 18{,}5$.

CMI en µmol·L⁻¹ — 6,25 (*C. difficile*), 12,5 (*E. faecalis*), 25 (*S. aureus*), supérieure à 100 (*P. aeruginosa*, *S. enterica*).

**Prérequis à revoir**

Croissance bactérienne et milieux de culture ; transformation génétique et plasmides ; enzymes de restriction et ligation ; sélection et criblage ; dosage des protéines ; CMI et spectre d'action ; coloration de Gram ; physiologie de la digestion ; antibiorésistance et approche « une seule santé ».

**Questions classiques transposables**

Q2 (pente de la phase exponentielle), Q4–Q6 (clonage, sélection, criblage), Q7–Q9 (dosage et comparaison des masses), Q11–Q12 (CMI et spectre), Q14–Q15 (justification d'un protocole et interprétation), Q16 (synthèse documentaire).
