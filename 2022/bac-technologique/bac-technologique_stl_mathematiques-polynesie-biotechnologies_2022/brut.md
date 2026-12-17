# Bac technologique STL — Biochimie, Biologie et Biotechnologies — Polynésie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2a1f73d73a620836581e6f716651c987ee98d408#diff-25a58533fc6e842ed59fb73558d2cfbcbb2449be463ea2dcf548cceb427bc5e9) |

## Présentation du sujet

Épreuve de spécialité « Biochimie, Biologie et Biotechnologies » du baccalauréat technologique STL, session 2022, Polynésie (durée 3 h, calculatrice autorisée). Le sujet, « La ruminococcine C1 contre la résistance aux antibiotiques », étudie un peptide antimicrobien, RumC1, produit naturellement par *Ruminococcus gnavus*, puis produit par une souche d'*Escherichia coli* transformée, en vue d'une utilisation thérapeutique contre les infections du tube digestif.

Le sujet comporte **deux parties et 16 questions** :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q15, durée indicative 2 h 30) : conditions de culture des deux souches (Q1–Q3) ; transformation d'*E. coli* et sélection des clones recombinés (Q4–Q6) ; extraction, purification et quantification du peptide (Q7–Q10) ; détermination de l'activité antibactérienne (Q11–Q12) ; étude de la toxicité et de la stabilité digestive (Q13–Q15) ;
- **Partie II — Question de synthèse** (Q16, durée indicative 30 min) : intérêt d'une nouvelle réglementation sur l'usage des antibiotiques dans les élevages.

Le sujet propose des choix : compétence C1, deux questions parmi Q1\*, Q4\* et Q15\* ; compétence C3, trois questions parmi Q5\*\*, Q9\*\*, Q11\*\* et Q13\*\* ; compétence C4, trois questions parmi Q3\*\*\*, Q6\*\*\*, Q12\*\*\* et Q14\*\*\*. Les questions Q2, Q7, Q8, Q10 et Q16 sont obligatoires. Ce corrigé traite toutes les questions, de sorte qu'il couvre toutes les combinaisons possibles.

Notions mobilisées : croissance microbienne et milieux de culture, transformation bactérienne, enzymes de restriction, plasmides, sélection par résistance à un antibiotique, gène rapporteur GFP, dosage des protéines par la méthode du biuret, concentration minimale inhibitrice, spectre d'action, cytotoxicité, digestion et antibiorésistance.

## Partie I — Questionnement scientifique et technologique

**1. Vérification des conditions de culture de la souche productrice**

### Q1
#### Solution

D'après le document 1a, les deux souches sont cultivées à 37 °C dans des milieux complexes. Les conditions diffèrent sur les points suivants.

- **Milieu d'*E. coli*** — Bouillon LB : peptones trypticase-soja (10 g), extrait de levure (5 g), NaCl (10 g), eau qsp 1 L. La culture se fait en aérobiose et le milieu coûte 1,20 €/L.
- **Milieu de *R. gnavus*** — Bouillon Schaedler : peptones trypticase-soja (10 g), peptones de viande (5 g), extrait de levure (5 g), glucose (5 g), tampon Tris (0,75 g), cystéine (0,4 g), hémine (0,01 g), NaCl (1,7 g), eau qsp 1 L. La culture se fait en anaérobiose et le milieu coûte 4,90 €/L.

Le bouillon LB ne contient que trois constituants en plus de l'eau, tandis que le milieu Schaedler de *R. gnavus* est plus riche et supplémenté : glucose, tampon Tris pour limiter les variations de pH, cystéine (agent réducteur qui consomme l'oxygène), hémine (facteur de croissance). Dans les conditions du document, la culture de *R. gnavus* exige une atmosphère sans oxygène et un milieu réducteur, alors qu'*E. coli* se cultive facilement en aérobiose. Le milieu de *R. gnavus* coûte 4,90 €/L, soit environ quatre fois plus cher que le LB (1,20 €/L).

L'intérêt de produire RumC1 par *E. coli* est donc triple : la culture est plus simple (aérobiose, milieu ordinaire), le milieu est moins coûteux et la croissance est plus rapide (Q2). La masse de peptide obtenue sera comparée en Q9. *E. coli* est en outre un hôte de laboratoire bien connu, facile à transformer génétiquement, ce qui permet d'y introduire le gène *rumC1* et d'en contrôler l'expression.

### Q2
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

### Q3
#### Solution

Les trois critères de choix sont la facilité de culture, le coût minimum du milieu et la vitesse spécifique de croissance élevée.

- **Facilité de culture** : *E. coli* se cultive en aérobiose, dans un milieu LB simple ; la culture de *R. gnavus* nécessite ici un milieu réducteur supplémenté (cystéine, hémine, tampon), donc un dispositif de culture anaérobie plus contraignant.
- **Coût** : le milieu LB coûte 1,20 €/L contre 4,90 €/L pour le milieu Schaedler, soit un coût environ quatre fois plus faible pour *E. coli*.
- **Vitesse de croissance** : la vitesse spécifique de croissance d'*E. coli* en phase exponentielle (Q2) est d'environ 1,6 h⁻¹, soit 60 % de plus que celle de *R. gnavus* (1,0 h⁻¹).

Les trois critères sont donc en faveur d'*E. coli*. De plus, *E. coli* est un hôte bien caractérisé, facile à transformer par un plasmide recombinant, ce qui permet d'y produire le peptide RumC1 qu'il ne synthétise pas naturellement. Le choix d'*E. coli* pour la production de RumC1 est donc pleinement justifié.

**2. Transformation de la bactérie *E. coli***

### Q4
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

### Q5
#### Solution

Le plasmide pETM-40 porte le gène *kanR*, qui confère à la bactérie une résistance à la kanamycine.

Après transformation, les bactéries sont cultivées sur un milieu contenant de la kanamycine. Seules les bactéries ayant acquis le plasmide, et donc le gène *kanR*, peuvent s'y multiplier et former des colonies ; les bactéries non transformées, sensibles à la kanamycine, ne se développent pas. Ce milieu sélectionne donc les bactéries transformées.

Cette sélection repose sur la présence du plasmide, mais elle ne permet pas de distinguer les plasmides recombinés (portant l'insert *rumC1*) des plasmides non recombinés (refermés sans insert) : les deux confèrent la résistance à la kanamycine. C'est pourquoi une seconde étape de criblage est nécessaire (Q6).

### Q6
#### Solution

Le site SmaI utilisé pour le clonage se situe à l'intérieur du gène codant la GFP. Lorsque le gène *rumC1* est inséré à ce site, il interrompt la séquence codante de la GFP : la protéine GFP n'est plus produite sous forme fonctionnelle, et la colonie ne fluoresce pas. C'est le phénomène d'inactivation insertionnelle.

Dans le modèle du sujet, une colonie fluorescente possède un gène de la GFP intact. Son plasmide s'est refermé sans l'insert *rumC1*.

Les colonies résistantes à la kanamycine et **non fluorescentes** sont donc les candidates retenues pour la suite. L'absence de fluorescence indique que le gène de la GFP est interrompu, sans démontrer à elle seule que le peptide RumC1 est produit.

**3. Extraction, purification et quantification du peptide RumC1**

### Q7
#### Solution

La méthode du biuret repose sur la proportionnalité entre l'absorbance à 540 nm et la concentration en protéines. L'équation aux grandeurs du document 3 s'écrit :

$$\rho(\text{RumC1}) = \rho_{\text{étalon}} \times \frac{A_{\text{échantillon}}}{A_{\text{étalon}}}$$

Avec $\rho_{\text{étalon}} = 5{,}00\ \text{g}\cdot\text{L}^{-1}$, $A_{\text{étalon}} = 0{,}313$ et $A_{\text{échantillon}} = 0{,}387$ :

$$\frac{\rho(\text{RumC1})}{\text{g}\cdot\text{L}^{-1}} = 5{,}00 \times \frac{0{,}387}{0{,}313}$$

$$\boxed{\rho(\text{RumC1}) \approx 6{,}18\ \text{g}\cdot\text{L}^{-1}}$$

Cette valeur est inférieure à la limite de linéarité de la méthode (10 g/L). La relation de proportionnalité utilisée est donc applicable.

### Q8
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

### Q9
#### Solution

La souche *R. gnavus* cultivée dans des conditions identiques produit 10 mg de peptide RumC1, tandis que la stratégie par *E. coli* permet d'en obtenir environ 185 mg. Le rapport des masses vaut :

$$\frac{m_{\text{E. coli}}}{m_{\text{R. gnavus}}} \approx \frac{185}{10}$$

$$\boxed{\frac{m_{\text{E. coli}}}{m_{\text{R. gnavus}}} \approx 18{,}5}$$

Dans les conditions de l'essai, la masse obtenue avec *E. coli* représente **environ 18,5 fois celle obtenue avec *R. gnavus***. Ce résultat confirme l'intérêt du choix d'*E. coli*.

### Q10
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

**4. Vérification de l'effet antibactérien du peptide RumC1 sur différentes souches bactériennes**

### Q11
#### Solution

La concentration minimale inhibitrice (CMI) est la plus faible concentration d'agent antibactérien qui inhibe totalement la croissance visible après 24 à 48 h à 37 °C. Dans le tableau du document 4, la croissance est notée « + » et l'absence de croissance « − ». Pour chaque souche, on cherche la plus faible concentration pour laquelle la croissance est absente.

- *Clostridium difficile* (Gram +) — 6,25 µmol·L⁻¹.
- *Enterococcus faecalis* (Gram +) — 12,5 µmol·L⁻¹.
- *Staphylococcus aureus* (Gram +) — 25 µmol·L⁻¹.
- *Pseudomonas aeruginosa* (Gram −) — CMI supérieure à 100 µmol·L⁻¹ (non atteinte).
- *Salmonella enterica* (Gram −) — CMI supérieure à 100 µmol·L⁻¹ (non atteinte).

Pour *C. difficile*, la croissance est absente à 6,25 µmol·L⁻¹ et présente à 3,125 µmol·L⁻¹ : la CMI vaut 6,25 µmol·L⁻¹. Pour *E. faecalis*, elle vaut 12,5 µmol·L⁻¹ ; pour *S. aureus*, 25 µmol·L⁻¹. Pour *P. aeruginosa* et *S. enterica*, la croissance est présente à toutes les concentrations testées, y compris 100 µmol·L⁻¹ : la CMI n'est pas atteinte et dépasse 100 µmol·L⁻¹.

Une molécule est qualifiée d'antibactérienne vis-à-vis d'une souche si sa CMI est inférieure ou égale à 25 µmol·L⁻¹. RumC1 est donc actif sur *C. difficile*, *E. faecalis* et *S. aureus*, mais pas sur *P. aeruginosa* ni *S. enterica*.

### Q12
#### Solution

Les trois souches sensibles à RumC1 (*C. difficile*, *E. faecalis*, *S. aureus*) sont des bactéries à Gram positif. Les deux souches insensibles (*P. aeruginosa* et *S. enterica*) sont des bactéries à Gram négatif.

Un agent antibactérien à spectre large agit à la fois sur les bactéries Gram + et Gram −. Dans le document 4, seules les trois souches Gram + sont sensibles à RumC1.

**Sur les cinq souches testées, RumC1 présente donc un spectre d'action étroit.**

**5. Étude de l'utilisation possible in vivo du peptide RumC1 en thérapeutique**

### Q13
#### Solution

Le document 5 mesure la viabilité de cellules intestinales et gastriques en présence de concentrations croissantes de RumC1 ; la survie est considérée comme satisfaisante au-delà de 80 %.

Sans RumC1, la viabilité est de 100 % pour les deux types cellulaires. Sur toute la gamme testée, jusqu'à 200 µmol·L⁻¹, elle reste comprise entre environ 94 et 100 % pour les cellules intestinales et entre 85 et 100 % pour les cellules gastriques. Le minimum, environ 85 %, est observé pour les cellules gastriques à 3,1 µmol·L⁻¹.

À 25 µmol·L⁻¹, la plus élevée des trois CMI mesurées en Q11, on lit environ 94 % de viabilité pour les cellules intestinales et 87 % pour les cellules gastriques.

**La survie des deux types de cellules est satisfaisante à toutes les concentrations testées.** Ce résultat in vitro est encourageant, mais il ne démontre pas l'absence de toxicité chez le patient.

### Q14
#### Solution

Chaque expérience du document 6 reproduit les conditions physico-chimiques d'un compartiment du tube digestif.

- **Expérience 1** — La pepsine est sécrétée dans l'estomac. Le pH de 2,0 se situe dans l'intervalle gastrique de 1,5 à 2,0 indiqué dans le document 6a. L'expérience reproduit donc le milieu acide de l'estomac.
- **Expérience 2** — La pancréatine est un mélange d'enzymes sécrétées par le pancréas et libérées dans l'intestin grêle. Le pH de 7,3 appartient à l'intervalle de 7,2 à 7,5 indiqué pour l'intestin grêle. L'expérience reproduit donc ce milieu légèrement basique.

Dans les deux expériences, 37 °C correspond à la température corporelle. La même durée d'incubation de 2 h permet de comparer les activités résiduelles après un temps d'exposition identique. Le document ne précise pas les durées réelles de transit.

### Q15
#### Solution

Après 2 h d'incubation en présence de pepsine à pH 2,0 (expérience 1) comme en présence de pancréatine à pH 7,3 (expérience 2), l'activité antimicrobienne résiduelle du peptide RumC1 est de 100 %.

**RumC1 conserve donc toute son activité antimicrobienne dans chacun des deux milieux digestifs simulés.** Les deux expériences sont distinctes. Elles ne reproduisent pas le passage successif dans les deux milieux.

Ces résultats et la viabilité satisfaisante des cellules étudiées en Q13 justifient de poursuivre l'étude d'une administration orale pour traiter des infections digestives. L'activité dans le tube digestif et l'innocuité chez l'être humain restent à établir in vivo.

## Partie II — Question de synthèse

### Q16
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
