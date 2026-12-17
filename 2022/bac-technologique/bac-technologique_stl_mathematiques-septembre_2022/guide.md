# Bac technologique STL — Biochimie, Biologie et Biotechnologies (septembre) 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dd294676c397d4efb885a26c4fe6a3665e647104#diff-4a480a3834ea15e1e560d9feaca1f264e88df82fc5d93487f4fb2cf579d3af85) |

## Présentation du sujet

Épreuve d'enseignement de spécialité du baccalauréat technologique, série **Sciences et technologies de laboratoire** (Biochimie, Biologie et Biotechnologies), **session de remplacement de septembre 2022** (code 22-TL3BME3, durée **3 h**, 13 pages, calculatrice avec mode examen actif ou sans mémoire autorisée). Le sujet, « Bactérie prédatrice : un bioagent antimicrobien », s'organise autour de *Bdellovibrio bacteriovorus* et des BALOs comme alternative aux antibiotiques.

**Découpage et notions mobilisées** — deux parties, **18 questions** :

- **Partie I — Questionnement scientifique et technologique** (durée indicative 2 h 30) :
  - section 1 « Utilisation des BALOs par action directe à des fins thérapeutiques » (Q1–Q10) : parasitisme et cycle de prédation (Q1, Q3, Q6), croissance bactérienne et représentation semi-logarithmique (Q2), spectrophotométrie et calcul de concentrations à partir des atténuances (Q4, Q5), immunité humorale, vaccination et technique ELISA (Q7–Q9), synthèse sur l'alternative aux antibiotiques (Q10) ;
  - section 2 « Activité antibactérienne des BALOs par action indirecte » (Q11–Q17) : biofilms et coloration au cristal violet (Q11), comparaison de protocoles (Q12), témoins expérimentaux et gélose au lait (Q13, Q14), enzymes et hydrolyse (Q15), vitesse initiale enzymatique par méthode au L-BAPNA (Q16), choix argumenté d'une fraction (Q17) ;
- **Partie 2 — Question de synthèse** (30 min) : argumenter en faveur et en défaveur de la phagothérapie (Q18) à partir du document 8.

**Structure d'évaluation** : chaque question est rattachée à l'une des compétences C1 à C5 (analyser un document, calculer, interpréter, argumenter, rédiger une synthèse). C6 évalue la communication écrite sur l'ensemble de la copie. Pour C1, C3 et C4, un choix est proposé : **3 questions parmi 4** (Q1, Q11, Q14, Q17), **4 parmi 5** (Q5, Q8, Q9, Q13, Q15), **3 parmi 4** (Q3, Q6, Q7, Q10). Q2, Q4, Q16 (C2), Q12, Q18 (C5) sont obligatoires.

**Difficulté et gestion du temps** : 2 h 30 pour la partie I, 30 min pour la synthèse. Les questions Q4 et Q16 demandent de distinguer les grandeurs, les unités et les valeurs numériques. Les questions Q5, Q7 et Q13 mobilisent respectivement les rapports de concentrations, la vaccination et le rôle des témoins. Les questions de réflexion (Q6, Q10, Q18) valorisent une argumentation structurée qui **croise plusieurs documents** — c'est là que se joue la valeur de la copie. Attention à Q18 : « en faveur **et** en défaveur » impose deux volets équilibrés puis une position nuancée.

## Partie I — Questionnement scientifique et technologique

## 1. Utilisation des BALOs par action directe à des fins thérapeutiques

Cette section part du cycle de prédation (Q1), teste expérimentalement le spectre d'action sur une Gram positive puis six Gram négatives (Q2–Q6), puis étudie l'immunogénicité des BALOs en dosant par ELISA les anticorps anti-BALOs dans des sérums humains (Q7–Q10).

**Rappel de cours — croissance bactérienne et parasitisme.** Une courbe de croissance bactérienne en milieu liquide peut présenter une phase de latence (adaptation), une phase **exponentielle** (la population double à chaque temps de génération $t_g$ : $N(t) = N_0\,2^{t/t_g}$), puis une phase stationnaire. Une phase de déclin peut suivre. L'**atténuance** $D$ (ex « densité optique ») mesurée au spectrophotomètre (ici 600 nm) est proportionnelle à la concentration cellulaire tant que la suspension est homogène et peu concentrée. Un **parasite** vit au contact d'un hôte dont il tire sa subsistance et qu'il lèse ; la **prédation par action directe** des microorganismes en est une forme : le prédateur consomme sa proie. Les bactéries Gram négatif possèdent un **périplasme** entre membrane interne et membrane externe ; les Gram positif ont une paroi épaisse de peptidoglycane et pas de membrane externe.

**Rappel de cours — immunité humorale et ELISA.** Un **antigène** porte des épitopes reconnus par les **paratopes** des anticorps (immunoglobulines) produits par les plasmocytes issus de l'activation des lymphocytes B. La **vaccination** par un antigène immunogène (l'anatoxine tétanique) induit des lymphocytes B mémoire et des plasmocytes à longue vie. Ces derniers sécrètent durablement des anticorps. La technique **ELISA indirecte** du document 4 fixe un antigène au fond d'une cupule ; on dépose le sérum : si les anticorps spécifiques s'y trouvent, ils se fixent sur l'antigène ; on ajoute un **anticorps révélateur** anti-immunoglobulines humaines **conjugué à une enzyme** (HRP) ; après lavage, seul l'édifice antigène–anticorps–révélateur reste fixé ; le substrat (TMB) est transformé en produit coloré : l'absorbance à 450 nm mesure alors la quantité d'anticorps du sérum dirigés contre l'antigène.

### Q1
> [!INDICATION]
> Reprendre la définition d'un parasite : un organisme qui vit aux dépens d'un hôte, qu'il lèse, et chercher dans le cycle du document 1 les trois éléments qui la vérifient.

> [!INDICATION]
> Suivre les flèches du cycle : où s'installe *B. bacteriovorus* ? De quoi se nourrit-il ? Que devient la proie à la fin ?

#### Solution
D'après le document 1, *B. bacteriovorus* se fixe sur sa proie et pénètre dans son **périplasme**. Il y croît en consommant les constituants de la proie, passe par une forme intermédiaire et se multiplie, puis la **lyse** de la cellule libère les nouveaux prédateurs, prêts à attaquer d'autres proies.

Le cycle illustre ici trois aspects de la relation entre le parasite et son hôte.

- il vit **à l'intérieur** d'un autre organisme (le cycle est dit endobiotique) ;
- il tire sa **subsistance** des constituants de la proie (croissance et multiplication à ses dépens) ;
- il **lèse** son hôte jusqu'à le détruire (lyse cellulaire).

$$\boxed{\text{\textit{B. bacteriovorus} vit et se multiplie aux dépens d'une proie qu'il détruit : c'est un parasite.}}$$

Le sujet le confirme : chez les microorganismes, la prédation par action directe est une forme de parasitisme.

> [!METHODE]
> Pour « montrer que X est un Y » à partir d'un document : énoncer d'abord la définition de Y, puis pointer, critère par critère, les éléments du document qui la satisfont — ne jamais conclure avant d'avoir tout justifié.

### Q2
> [!INDICATION]
> Que fait la population bactérienne pendant la phase exponentielle ? Quelle est l'allure de $N(t)$, et quelle allure prend cette courbe quand on reporte $\log N$ en fonction du temps ?

> [!INDICATION]
> Lister ce que la courbe doit permettre de voir : des valeurs très différentes (petites au début, grandes à la fin) et une comparaison entre deux conditions sur le même graphique.

#### Solution
**Argumentation pour la représentation semi-logarithmique.** En phase exponentielle, la croissance suit $N(t) = N_0\,2^{t/t_g}$ : la population **double** à chaque temps de génération.

- Une échelle linéaire donne une courbe exponentielle et laisse moins de place aux petites valeurs.
- Avec une échelle **logarithmique** en ordonnée, des doublements successifs correspondent à des écarts verticaux égaux. Si l'on utilise le logarithme népérien, on obtient $\ln N(t)=\ln N_0+(t/t_g)\ln 2$.
- L'atténuance $D$ étant assimilée à une grandeur proportionnelle à la concentration cellulaire, on repère la phase exponentielle par une **portion rectiligne**. On peut alors comparer les pentes des deux courbes.

**Estimation du temps de génération.** Sur la portion rectiligne de la courbe sans prédateur (document 2, points noirs), l'atténuance passe d'environ $0{,}20$ à $0{,}40$ entre $1{,}5$ h et $3{,}2$ h. Ce doublement correspond à une génération.

$$\boxed{t_g \approx (3{,}2-1{,}5)\,\mathrm{h} = 1{,}7\,\mathrm{h} \approx 100\,\mathrm{min}}$$

> [!PIEGE]
> La pente dépend de la base du logarithme. Elle vaut $\ln 2/t_g$ si l'on trace $\ln D$ en fonction du temps. La lecture d'un doublement donne directement $t_g$, quelle que soit la base. Éviter la phase de latence et le plateau.

> [!METHODE]
> Pour justifier une estimation graphique, indiquer les deux ordonnées choisies et les temps correspondants. Le temps se lit sur l'axe horizontal.

### Q3
> [!INDICATION]
> Comparer l'allure des deux courbes du document 2 et leurs niveaux en fin de suivi. Observe-t-on une diminution de l'atténuance en présence du prédateur ?

> [!INDICATION]
> Relier ce résultat à la structure du cycle du document 1 : de quel espace le prédateur a-t-il besoin chez sa proie ? *S. aureus* est Gram positif : possède-t-il cet espace ?

#### Solution
Les deux courbes du document 2 sont presque superposées. À 10 h, l'atténuance atteint environ 0,81 sans prédateur et 0,86 avec prédateur. La présence de *B. bacteriovorus* n'entraîne donc aucune diminution visible de la croissance de *S. aureus*.

Le document 1 montre que le prédateur se développe dans le **périplasme** de sa proie. Chez les bactéries à Gram négatif, cet espace est compris entre deux membranes. *S. aureus*, à **Gram positif**, n'a pas de membrane externe et possède une paroi épaisse. Cette différence pourrait expliquer sa résistance.

**Dans les conditions du document 2, *S. aureus* résiste à la prédation directe par *B. bacteriovorus*.**

> [!METHODE]
> Le seuil du facteur 2 est défini pour l'expérience du document 3. Dans le document 2, la comparaison des deux courbes suffit. La structure de l'enveloppe fournit une explication possible.

### Q4
> [!INDICATION]
> Quelle relation le document 3 donne-t-il entre atténuance et concentration ? Vérifier d'abord qu'elle s'applique (domaine de validité), puis écrire l'équation aux grandeurs avant tout calcul.

> [!INDICATION]
> Le facteur de diminution est un rapport de deux concentrations : laquelle en numérateur, laquelle en dénominateur ?

#### Solution
**Équation aux grandeurs.** Pour *A. baumannii* (notée *A. baumanii* dans le sujet), le document 3 donne le coefficient de proportionnalité $k = 1{,}2\cdot 10^{9}\ \text{cellules}\cdot\text{mL}^{-1}$ pour une suspension homogène d'atténuance comprise entre 0,050 et 0,800. L'atténuance $D_{600}$ est sans unité.

$$c_N = D_{600}\,k$$

**Équation aux unités.**

$$\left[\text{cellules}\cdot\text{mL}^{-1}\right] = \left[\text{sans unité}\right] \times \left[\text{cellules}\cdot\text{mL}^{-1}\right]$$

**Vérification du domaine de validité.** Les deux atténuances mesurées (0,700 et 0,124) sont comprises entre 0,050 et 0,800 : la relation s'applique aux deux.

**Équation aux valeurs numériques.** Sans prédateur (contrôle de cohérence avec le tableau) :

$$c_N = 0{,}700 \times 1{,}2\cdot 10^{9} = 8{,}4\cdot 10^{8}\ \text{cellules}\cdot\text{mL}^{-1}$$

Avec prédateur :

$$c_N = 0{,}124 \times 1{,}2\cdot 10^{9} = 1{,}488\cdot 10^{8} \approx 1{,}5\cdot 10^{8}\ \text{cellules}\cdot\text{mL}^{-1}$$

**Facteur de diminution maximal.**

$$f = \frac{c_{N,\text{sans prédateur}}}{c_{N,\text{avec prédateur}}}$$

$$\boxed{f = \frac{8{,}4\cdot 10^{8}}{1{,}488\cdot 10^{8}} \approx 5{,}6}$$

La concentration d'*A. baumannii* est divisée par environ 5,6 en présence de *B. bacteriovorus* : prédation manifeste (bien au-delà du facteur 2 requis).

> [!PIEGE]
> Le « facteur de diminution » est un rapport (concentration témoin ÷ concentration avec prédateur), pas une différence ; et ne pas oublier de vérifier le domaine de validité de la relation atténuance–concentration avant de l'appliquer.

### Q5
> [!INDICATION]
> Pour chaque souche, former le même rapport qu'en Q4 et le comparer au seuil donné par le document 3.

> [!INDICATION]
> Un tableau (souche, concentrations, rapport) met la réponse en forme ; conclure sur l'effet du prédateur et son intensité, en comparant au contrôle de prédation sur *A. baumannii*.

#### Solution
Les concentrations sont exprimées en $10^8$ cellules·mL⁻¹. Pour chaque souche, on divise la concentration sans prédateur par celle avec prédateur. Les facteurs $f$ sont arrondis au centième.

$$
\begin{array}{lccc}
\text{Souche à Gram négatif} & \text{Sans prédateur} & \text{Avec prédateur} & f\\
\hline
\textit{Salmonella enterica} & 4{,}4 & 2{,}2 & 2{,}00\\
\textit{Yersinia bercovieri} & 4{,}7 & 2{,}3 & 2{,}04\\
\textit{Yersinia enterocolitica} & 4{,}6 & 2{,}3 & 2{,}00\\
\textit{Yersinia pseudotuberculosis} & 6{,}9 & 3{,}4 & 2{,}03\\
\textit{Yersinia rohdei} & 5{,}2 & 2{,}2 & 2{,}36
\end{array}
$$

**Analyse.** Pour chacune des cinq souches, la concentration sans prédateur vaut au moins le double de celle avec prédateur, avant arrondi des rapports. Le seuil de 2 du document 3 est donc atteint dans les cinq cas. On constate donc un **effet de prédation sur les cinq souches à Gram négatif testées**.

L'effet de prédation est **moins marqué** que pour le contrôle sur *A. baumannii* (facteur 5,6 en Q4). Les facteurs vont de 2 à environ 2,4. Les concentrations finales restent non nulles et ne renseignent pas, à elles seules, sur la vitesse de division des bactéries.

> [!METHODE]
> « Analyser les résultats » = décrire (le tableau des rapports), comparer (au seuil et au contrôle), puis interpréter (effet réel mais limité). Trois temps, jamais un seul.

### Q6
> [!INDICATION]
> Mettre côte à côte les deux catégories de bactéries testées dans le sujet : que subissent les Gram négatif ? que subit le Gram positif ?

> [!INDICATION]
> Formuler l'hypothèse en une phrase testable sur le spectre d'action, et l'appuyer par le mécanisme du document 1 (lieu d'invasion chez la proie).

#### Solution
Bilan des expériences :

- **Gram négatif** (six souches : *A. baumannii* et les cinq du document 3c) : concentration diminuée d'un facteur au moins égal à 2 (de 2 à 5,6) → prédation effective partout ;
- **Gram positif** (*S. aureus*, document 2) : pas de diminution visible de la croissance en présence du prédateur → résistance.

On peut supposer que les BALOs étudiées exercent leur prédation directe **préférentiellement sur les bactéries à Gram négatif**. Le développement dans le périplasme (document 1) et les différences d'enveloppe évoquées en Q3 rendent cette hypothèse plausible. Le seul exemple de *S. aureus* ne suffit pas à généraliser cette résistance à toutes les bactéries à Gram positif.

> [!METHODE]
> Distinguer les souches effectivement testées de la catégorie à laquelle on propose d'étendre le résultat. Une différence de structure peut rendre une hypothèse plausible sans la démontrer.

### Q7
> [!INDICATION]
> Le texte du sujet dit deux choses de la toxine tétanique : immunogène, et utilisée pour une vaccination obligatoire. Qu'implique une vaccination réussie, des années plus tard, sur le contenu du sérum ?

#### Solution
La vaccination antitétanique utilise l'**anatoxine** (toxine tétanique inactivée, immunogène conservant ses épitopes). La vaccination induit une réponse humorale : activation des lymphocytes B spécifiques, différenciation en plasmocytes sécréteurs d'anticorps et en **lymphocytes B mémoire**. Les rappels vaccinaux réactivent cette mémoire. Les plasmocytes à longue vie peuvent ainsi maintenir des **anticorps antitétaniques circulants** pendant des années.

La vaccination antitétanique, obligatoire d'après l'énoncé, constitue **l'explication la plus probable** de la présence de ces anticorps dans les 25 sérums. Le document 4b donne une valeur de 51 µg·mL⁻¹, supérieure au seuil de 1 µg·mL⁻¹. Il ne détaille ni les concentrations individuelles ni les antécédents vaccinaux des donneurs.

Ce dosage sert en outre de **témoin positif** de la technique ELISA : il valide, sur les mêmes sérums, la capacité de la méthode à détecter des anticorps.

### Q8
> [!INDICATION]
> Reprendre les étapes de la procédure ELISA du document 4 dans l'ordre : que reste-t-il fixé au fond de chaque cupule à la fin (après les lavages) si le sérum contient — ou ne contient pas — l'anticorps correspondant à l'antigène de la cupule ?

> [!INDICATION]
> Retrouver en Q7 le second type d'anticorps présent dans le sérum. Quel symbole du document 4c représente le site reconnu par l'anticorps révélateur commun aux deux cupules ?

#### Solution
Rappel du principe : l'antigène est fixé au fond de la cupule (étape 1) ; le sérum dilué est ajouté (étape 2) : seuls les anticorps **spécifiques de l'antigène** s'y fixent (paratope–épitope) ; l'anticorps révélateur **anti-immunoglobulines humaines conjugué à la HRP** est ensuite ajouté : il se fixe sur la partie constante (Fc) de tout anticorps humain retenu ; les lavages éliminent tout ce qui n'est pas fixé ; le TMB (substrat) révèle l'enzyme fixée.

Le sérum contient des anticorps anti-BALOs et, comme les 25 sérums de la Q7, des anticorps antitétaniques. **Les deux cupules portent donc un édifice complet** après les lavages.

```text
   Lysat de BALOs           Toxine tétanique
          (HRP)                     (HRP)
            │                         │
           ╱ ╲                       ╱ ╲
          ∩   ∩                     ∩   ∩
         │●                        │●
         │                         │
        ╱ ╲                       ╱ ╲
│      ∧   ∧      │       │      ⊓   ⊓      │
│      △   △      │       │      ▯   ▯      │
└─────────────────┘       └─────────────────┘
```

On reprend les symboles du document 4c. Le triangle représente un antigène des BALOs et le rectangle la toxine tétanique. Les deux bras de chaque Ig humaine reconnaissent l'antigène correspondant. L'anticorps anti-Ig humaines, qui porte l'enzyme HRP, se fixe sur la partie constante de l'Ig humaine (point noir).

- **Cupule « lysat de BALOs »**. L'Ig humaine anti-BALOs présente des sites de liaison complémentaires des antigènes triangulaires.
- **Cupule « toxine tétanique »**. L'Ig humaine antitétanique présente des sites complémentaires des antigènes rectangulaires.

Dans chaque cupule, la HRP reste liée à l'édifice par l'anticorps révélateur. Elle transforme le TMB et donne une **coloration dans les deux cupules**, lue à 450 nm.

> [!PIEGE]
> L'anticorps révélateur ne reconnaît **pas** l'antigène : il reconnaît les anticorps humains. Sans anticorps humain fixé, il part au lavage, même si l'antigène reste au fond.

### Q9
> [!INDICATION]
> Comparer la concentration mesurée en anticorps anti-BALOs au seuil de positivité, puis à celle du témoin anti-tétanique.

> [!INDICATION]
> Que révèle la présence d'anticorps spécifiques dans les sérums des personnes exposées aux BALOs ?

#### Solution
Résultats du document 4b (25 sérums humains) :

- anticorps anti-BALOs : **8 µg·mL⁻¹**, au-dessus du **seuil de positivité** de 1 µg·mL⁻¹ ;
- anticorps anti-tétaniques : 51 µg·mL⁻¹ (Q7 : vaccination obligatoire, très au-dessus du seuil).

**Analyse.** La concentration en anticorps anti-BALOs est huit fois supérieure au seuil. Elle reste inférieure à celle des anticorps antitétaniques (8 contre 51 µg·mL⁻¹). Cette comparaison porte sur les anticorps mesurés chez les sujets exposés. Les conditions d'exposition aux BALOs et de vaccination diffèrent, ce qui empêche de comparer directement le pouvoir immunogène des deux antigènes.

La présence d'anticorps spécifiques montre que les personnes exposées peuvent développer une réponse immunitaire humorale contre les BALOs. **Les BALOs sont donc immunogènes chez l'humain.** La réponse observée est moins marquée que la réponse antitétanique.

Conséquence : pour l'usage thérapeutique envisagé, des anticorps préexistants pourraient **neutraliser** des BALOs administrées par voie systémique — c'est un argument contre l'action directe par injection chez l'humain.

> [!METHODE]
> Le seuil permet de conclure à la présence d'anticorps spécifiques. Le témoin situe l'intensité de la réponse mesurée. L'ELISA ne mesure pas la capacité de ces anticorps à neutraliser les BALOs.

### Q10
> [!INDICATION]
> Faire l'inventaire des acquis : efficacité sur quelles bactéries (Q4–Q5), inefficacité sur lesquelles (Q3), risque immunologique (Q9) ? La synthèse doit croiser toutes les questions de la section.

> [!INDICATION]
> Distinguer l'hypothèse d'un traitement par prédation directe de l'application des sécrétions à la désinfection du matériel (section 2).

#### Solution
Croisement des résultats de la section 1 :

- **Efficacité observée.** *B. bacteriovorus* exerce une prédation sur les six souches à Gram négatif testées (facteurs de diminution de 2 à 5,6). Ce mécanisme diffère de celui des antibiotiques, ce qui permet d'envisager un intérêt contre des souches résistantes. Le sujet ne précise pas la sensibilité aux antibiotiques des souches testées.
- **Limites.** *S. aureus* résiste à la prédation directe (Q3). Les anticorps anti-BALOs détectés en Q9 pourraient limiter l'action des BALOs chez les personnes déjà sensibilisées. Le dosage ne démontre toutefois pas leur neutralisation. Des études cliniques chez l'humain restent nécessaires.

Les BALOs pourraient donc constituer une **alternative partielle** aux antibiotiques pour certaines infections à bactéries à Gram négatif.

L'action indirecte des molécules sécrétées sur les biofilms, étudiée en section 2, ouvre une piste distincte pour la **désinfection du matériel médical**.

> [!PIEGE]
> La résistance observée chez *S. aureus*, la réponse immunitaire et l'absence de résultats cliniques dans le dossier limitent la portée de la conclusion.

## 2. Activité antibactérienne des BALOs par action indirecte

Cette section transfère la question : au lieu de la bactérie vivante, on teste ses **molécules sécrétées** contre les **biofilms** de *S. aureus* (Q11–Q12), on recherche une activité protéasique dans deux fractions du surnageant (Q13–Q14), on formule l'hypothèse d'action sur la matrice du biofilm (Q15), puis on mesure l'activité par cinétique enzymatique (Q16–Q17).

**Rappel de cours — biofilms et enzymes.** Un **biofilm** est une communauté de microorganismes adhérant à une surface au sein d'une **matrice polymérique extracellulaire** faite notamment de protéines et de glucides ; il protège les bactéries des attaques antimicrobiennes (source d'infections nosocomiales sur le matériel médical). La **coloration au cristal violet** mesure la quantité de biofilm : l'intensité de la coloration (absorbance à 560 nm) lui est proportionnelle. Une **protéase** hydrolyse les liaisons peptidiques des protéines ; sur une **gélose au lait** (protéines en suspension → gélose trouble), l'hydrolyse locale des protéines se traduit par une **zone claire** (disparition du trouble) autour du dépôt. Un **témoin positif** (protéinase K, enzyme de référence) vérifie que le test révèle une activité présente ; un **témoin négatif** (extrait sans protéase) vérifie que le trouble persiste en l'absence de protéase. Enfin, la **vitesse initiale** d'une réaction enzymatique se mesure en début de réaction (conditions où le substrat est en large excès et le produit négligeable) : avec un substrat chromogène comme le L-BAPNA, dont l'hydrolyse libère du PNA jaune suivi à 405 nm, la loi de Beer-Lambert $A = \varepsilon\,l\,c$ relie la pente $\Delta A/\Delta t$ à la vitesse $v_i = \frac{\Delta A}{\Delta t}\,\frac{1}{\varepsilon\,l}$.

### Q11
> [!INDICATION]
> Repérer ce qui distingue les deux conditions du document 5 : que contient le surnageant que ne contient pas le milieu standard ?

> [!INDICATION]
> L'axe des ordonnées mesure la quantité de biofilm (en %) : comparer les deux barres et conclure sur l'effet des molécules sécrétées.

#### Solution
Procédure du document 5 : sur un biofilm de *S. aureus* **préformé**, on fait agir 24 h soit un milieu standard, soit le **surnageant** d'une culture de *B. bacteriovorus* qui contient les **molécules sécrétées** par le prédateur et aucune bactérie. Le biofilm restant est coloré au cristal violet et mesuré à 560 nm : plus la coloration est intense, plus la quantité de biofilm est grande.

La barre du milieu standard fixe la référence à **100 %**. Celle du surnageant est un peu au-dessus de la mi-hauteur entre 0 et 20 %, soit environ **12 %**. La diminution par rapport au témoin vaut donc environ **88 %**. Le surnageant est dépourvu de bactéries. La diminution observée s'explique donc par une action indirecte des molécules sécrétées par *B. bacteriovorus*.

$$\boxed{\text{Les molécules sécrétées par \textit{B. bacteriovorus} dégradent le biofilm de \textit{S. aureus}.}}$$

> [!PIEGE]
> Le surnageant ne contient **pas** de bactérie prédatrice : l'effet observé n'est pas de la prédation — c'est le point de bascule vers l'« action indirecte ».

### Q12
> [!INDICATION]
> Pour chaque document, repérer l'agent étudié, le témoin, la forme sous laquelle se trouve *S. aureus*, la grandeur mesurée et le résultat.

> [!INDICATION]
> La question demande de « préciser l'action de *B. bacteriovorus* sur *S. aureus* » : croiser les deux résultats en une phrase qui oppose action directe et action indirecte.

#### Solution
- **Document 2.** La courbe d'atténuance à 600 nm suit pendant 10 h la croissance de *S. aureus* en suspension (forme planctonique). La croissance est comparable en présence de *B. bacteriovorus* vivant et dans la culture témoin sans prédateur.
- **Document 5.** La coloration au cristal violet, mesurée à 560 nm après 24 h, renseigne sur la quantité de biofilm préformé de *S. aureus* qui subsiste. Elle est fortement diminuée avec le surnageant sans bactéries par rapport au milieu standard.

Le document 2 ne met en évidence **aucune prédation directe** sur *S. aureus*. Le document 5 révèle une **action indirecte** des molécules sécrétées par *B. bacteriovorus* sur le biofilm de *S. aureus*. La baisse de la quantité de biofilm ne prouve pas que les bactéries qui le composent ont été tuées.

> [!METHODE]
> Comparer chaque résultat à son propre témoin, puis préciser ce que mesure chaque expérience. La croissance en suspension et la quantité de biofilm sont deux grandeurs différentes.

### Q13
> [!INDICATION]
> Rappeler le rôle de chaque type de témoin : que doit montrer le témoin positif ? que doit montrer le témoin négatif ? Que se passe-t-il si l'un des deux ne donne pas le résultat attendu ?

#### Solution
Deux témoins encadrent la mesure :

- **témoin positif — protéinase K** (enzyme de référence hydrolysant les protéines du lait) : une **zone claire** apparaît à son dépôt. Le résultat attendu est bien obtenu → la gélose au lait révèle correctement une activité protéasique présente (la disparition du trouble se produit quand il faut), et l'incubation (24 h à 37 °C) laisse le temps à l'enzyme d'agir ;
- **témoin négatif — extrait sans protéase** : **aucune zone claire** n'apparaît. Résultat attendu également → le dépôt d'un extrait, à lui seul, ne fait pas disparaître le trouble (pas d'artefact de diffusion, de dilution ou d'incubation).

Les deux témoins donnent le résultat attendu, dans les mêmes conditions opératoires que les fractions testées : la procédure est **validée**. Sur cette gélose, une zone claire au niveau d'un dépôt signe donc de manière fiable une **activité protéasique** de l'extrait — et son absence signe l'absence d'activité décelable.

> [!METHODE]
> Ici, le témoin positif vérifie que le test peut révéler une protéase. Le témoin négatif permet de vérifier que le dépôt seul ne provoque pas l'éclaircissement.

### Q14
> [!INDICATION]
> Sur la gélose au lait, traduire chaque dépôt en conclusion : que signifie une zone claire ? que signifie son absence ?

> [!INDICATION]
> Repérer le fond sombre visible par transparence sous la protéinase K. Comparer chacun des deux dépôts aux deux témoins, sans confondre les pointillés bleus et les limites des zones de disparition du trouble.

#### Solution
La gélose au lait est trouble (protéines en suspension) ; l'hydrolyse locale des protéines par une protéase se traduit par une **disparition du trouble** (zone claire) autour du dépôt (procédure validée par les témoins, Q13).

- **fraction protéique 1** : une zone claire **nette** entoure le dépôt → la fraction 1 **hydrolyse les protéines du lait** : elle possède une **activité protéasique** ;
- **fraction protéique 2**. Une zone de disparition du trouble est également visible à gauche, comme pour le témoin positif et à la différence du témoin négatif à droite. La fraction 2 hydrolyse donc aussi les protéines du lait.

**Les deux fractions possèdent une activité protéasique sur les protéines du lait.**

Sur la photographie, les zones transparentes paraissent sombres sur le fond de la boîte. Ce test qualitatif ne suffit pas pour classer les fractions par vitesse d'hydrolyse.

### Q15
> [!INDICATION]
> De quoi est faite la matrice qui attache les biofilms aux surfaces (introduction de la section 2.2) ? Quel type d'activité vient d'être mis en évidence dans chacune des deux fractions ?

#### Solution
Les biofilms adhèrent aux surfaces par une **matrice polymérique extracellulaire** composée notamment de **protéines** et de glucides (introduction de 2.2). Les deux fractions contiennent des **protéases** actives (Q14 : hydrolyse des protéines du lait), et le surnageant complet dégrade le biofilm de *S. aureus* (Q11, document 5).

**Hypothèse.** Les protéases des deux fractions pourraient hydrolyser les protéines de la matrice extracellulaire, fragiliser celle-ci et favoriser le détachement du biofilm. Cette hypothèse est compatible avec la diminution observée au document 5, qui porte sur le surnageant entier. L'effet de chaque fraction isolée sur le biofilm reste à vérifier.

> [!PIEGE]
> Le document 6 porte sur les protéines du lait. Le lien entre leur hydrolyse et celle des protéines de la matrice est une hypothèse. Le document 5 ne permet pas d'attribuer à une protéase unique tout l'effet du surnageant.

### Q16
> [!INDICATION]
> L'équation aux grandeurs est donnée par le document 7 : la reprendre telle quelle, puis écrire l'équation aux unités et vérifier qu'elle aboutit bien à mol·L⁻¹·s⁻¹.

> [!INDICATION]
> Il ne reste qu'à injecter les valeurs : $\varepsilon = 1100$ L·mol⁻¹·cm⁻¹, $l = 1$ cm, et la pente $\Delta A/\Delta t$ de la **droite de régression de la fraction 1** lue sur le document 7c. Vérifier la cohérence avec la donnée $v_{i,2} = 3{,}24\cdot 10^{-6}$ mol·L⁻¹·s⁻¹ : quelle pente lui correspond ?

#### Solution
**Équation aux grandeurs** (document 7) :

$$v_i = \frac{\Delta A}{\Delta t} \times \frac{1}{\varepsilon_{\text{PNA à 405 nm}} \times l}$$

où $\Delta A/\Delta t$ est le **coefficient directeur** de la droite de régression $A = f(t)$ tracée sur la partie initiale, rectiligne, de la courbe d'absorbance à 405 nm, $\varepsilon_{\text{PNA à 405 nm}}$ le coefficient d'extinction molaire du PNA (produit coloré de la réaction, loi de Beer–Lambert $A = \varepsilon\,l\,c$) et $l$ la longueur de cuve.

**Équation aux unités.**

$$\left[\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}\right] = \left[\text{s}^{-1}\right] \times \frac{1}{\left[\text{L}\cdot\text{mol}^{-1}\cdot\text{cm}^{-1}\right]\times\left[\text{cm}\right]}$$

La vitesse volumique de réaction $v_i$ s'exprime donc en mol·L⁻¹·s⁻¹.

**Équation aux valeurs numériques.** La droite tracée sur la partie initiale de la courbe du document 7c a pour équation $y=0{,}0083x$. L'abscisse est le temps en secondes et l'ordonnée l'absorbance. La pente vaut donc $p_1=0{,}0083\ \mathrm{s}^{-1}$.

Avec $\varepsilon_{\text{PNA à 405 nm}} = 1100$ L·mol⁻¹·cm⁻¹ et $l = 1$ cm, on obtient

$$
\begin{aligned}
v_{i,1} &= \frac{0{,}0083}{1100 \times 1}\ \mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{s}^{-1}\\
        &\approx 7{,}545\cdot 10^{-6}\ \mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{s}^{-1}.
\end{aligned}
$$

$$\boxed{v_{i,1}\approx 7{,}5\cdot 10^{-6}\ \mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{s}^{-1}}$$

Contrôle de cohérence avec la donnée du document : pour la fraction 2, $v_{i,2} = 3{,}24\cdot 10^{-6}$ mol·L⁻¹·s⁻¹ correspond à la pente

$$p_2 = v_{i,2} \times \varepsilon \times l = 3{,}24\cdot 10^{-6} \times 1100 \approx 3{,}6\cdot 10^{-3}\ \text{s}^{-1}$$

On retrouve bien $p_1>p_2$. Comme la longueur de cuve et le coefficient d'extinction molaire sont identiques, on a aussi $v_{i,1}>v_{i,2}$.

> [!PIEGE]
> Trois erreurs classiques : confondre $\varepsilon$ du PNA avec celui du L-BAPNA (le produit coloré est le **PNA**) ; oublier la longueur de cuve ($l = 1$ cm, certes neutre ici, mais à écrire) ; lire la pente sur des points isolés au lieu de la **droite de régression**.

### Q17
> [!INDICATION]
> Que montre le test qualitatif du document 6 ? Quelle grandeur du document 7 permet de comparer les deux fractions sur un même substrat ?

> [!INDICATION]
> Relier le critère final à l'objectif : contre quoi doivent agir les fractions ? (relire l'introduction de la section 2.2 sur la composition des biofilms.)

#### Solution
Le document 6 montre que **les deux fractions** hydrolysent les protéines du lait. Pour les départager, on compare leurs vitesses initiales sur le même substrat, le L-BAPNA (document 7).

La vitesse de la fraction 2 vaut $3{,}24\cdot 10^{-6}$ mol·L⁻¹·s⁻¹. Avec la valeur non arrondie de la Q16, on obtient

$$\frac{v_{i,1}}{v_{i,2}} = \frac{0{,}0083/1100}{3{,}24\cdot 10^{-6}} \approx 2{,}3.$$

La fraction 1 hydrolyse donc le L-BAPNA environ **2,3 fois plus vite** que la fraction 2. Si cette différence se retrouve pour les protéines de la matrice (Q15), la fraction 1 devrait fragiliser davantage le biofilm.

**La fraction 1 est la candidate la plus prometteuse.** Les documents ne comparent pas directement l'effet des deux fractions sur le biofilm.

> [!METHODE]
> Pour justifier le choix, préciser le critère qui départage les fractions et l'hypothèse nécessaire pour passer du substrat testé à la matrice du biofilm.

## Partie 2 — Question de synthèse

**Rappel de méthode** : une argumentation « en faveur et en défaveur » se construit en trois temps — (1) les arguments pour, sourcés dans le document 8 ; (2) les arguments contre, sourcés aussi ; (3) une position nuancée qui pèse les uns contre les autres. Chaque argument doit être **exactement rattaché** à ce que dit le document (note du Sénat : avantages théoriques ; note d'analyse de 2012 : essais cliniques et obstacles ; communication du LEEM : les trois volets présentés du dossier d'AMM).

### Q18
> [!INDICATION]
> Faire l'inventaire des trois extraits du document 8 : la note du Sénat (quels avantages ? quel passé des phages ?), la note d'analyse de 2012 (que disent les essais cliniques ? quels obstacles ?), la communication du LEEM (qu'exige une AMM ?).

> [!INDICATION]
> Organiser les arguments en deux colonnes (pour / contre) avant de rédiger, puis chercher ce qui permet de les départager (cadre réglementaire, spécificité, financement).

#### Solution
**Arguments en faveur de la phagothérapie :**

- **une réponse à la résistance** : face à l'augmentation des infections à bactéries multirésistantes, l'intérêt pour les phages — virus naturels des bactéries capables de les infecter, s'y multiplier et les tuer — se renouvelle ; leur mode d'action est sans commune mesure avec celui des antibiotiques ;
- **un traitement rapide** : une seule dose peut suffire à détruire une colonie de bactéries ;
- **un avantage théorique** selon la note du Sénat de 2021. La disparition des phages après celle des bactéries cibles pourrait limiter les effets indésirables.
- **une thérapie ciblée**. En s'attaquant spécifiquement aux bactéries cibles, les phages pourraient mieux préserver le reste du microbiome que des antibiotiques à large spectre.
- **des données encourageantes**. La note d'analyse de 2012 rapporte des résultats précliniques favorables et trois essais contrôlés chez l'humain dans lesquels les traitements ont été jugés efficaces et sans danger. Cela encourage la poursuite des essais sans garantir l'absence d'effets indésirables chez tous les patients.

**Arguments en défaveur :**

- **une spécificité contraignante** : les phages sont très spécifiques de leur bactérie-cible ; il faut soit des cocktails préparés à l'avance, soit une approche « sur-mesure » qui exige **plusieurs semaines** pour isoler et préparer le phage actif contre la bactérie du patient — un délai qui peut être trop long en cas d'urgence ;
- **Contraintes réglementaires.** D'après la note de 2012, les procédures européennes d'autorisation de mise sur le marché (AMM), longues et coûteuses, s'adaptaient mal aux préparations sur mesure et aux mises à jour régulières des cocktails de phages.
- **un obstacle de financement**. La note de 2012 souligne le manque d'investissement des grands industriels pharmaceutiques, qui freine le développement des essais.
- **le poids des antibiotiques** : plus faciles d'emploi, moins coûteux et à large spectre, ils avaient supplanté les phages.

**Conclusion.** La phagothérapie représente une piste contre certaines infections résistantes aux antibiotiques. Sa spécificité peut préserver le microbiome, mais elle complique le choix du traitement. D'après le LEEM, le dossier d'AMM doit documenter la qualité de la fabrication, la sécurité préclinique et l'efficacité clinique. Il faut donc pouvoir garantir une fabrication reproductible malgré l'adaptation des préparations et poursuivre les essais pour préciser le rapport bénéfice-risque.

> [!METHODE]
> Relier chaque argument à l'extrait qui le justifie. Montrer comment une même propriété, la spécificité des phages, présente à la fois un avantage et une limite.

## Bilan

**Méthodes à retenir** :

- Analyser un document expérimental : décrire (valeurs), comparer (au seuil, au témoin, au contrôle), interpréter (mécanisme) — jamais l'un sans les autres (Q3, Q5, Q9, Q11).
- Calculs guidés par une équation : écrire l'**équation aux grandeurs**, puis l'**équation aux unités** (vérifier l'homogénéité), puis l'**équation aux valeurs numériques** — et vérifier le domaine de validité des données (Q4 : atténuance entre 0,050 et 0,800 ; Q16 : loi de Beer–Lambert sur le PNA).
- Croissance microbienne : l'échelle semi-logarithmique linéarise la phase exponentielle ($N(t) = N_0\,2^{t/t_g}$), le temps de génération se lit par doublement de l'atténuance (Q2).
- Distinguer le rôle des témoins sur la gélose au lait (Q13) et celui de la référence antitétanique dans le dosage immunologique (Q7–Q9). Pour le dosage, comparer d'abord la valeur au seuil de positivité.
- Argumentation scientifique : croiser plusieurs documents pour formuler une hypothèse (Q6, Q10, Q15), exposer critères et démarche pour un choix (Q17), peser le pour et le contre et nuancer la conclusion (Q18).

**Pré-requis à revoir** : structures des bactéries Gram + / Gram − (paroi, périplasme, membrane externe) ; phases de croissance bactérienne et atténuance ; parasitisme et cycles de prédation ; réponse humorale, vaccination, principe et schéma ELISA ; biofilms et matrice extracellulaire ; activité protéasique, gélose au lait, vitesse initiale enzymatique et loi de Beer–Lambert ; antibiotiques, résistance et AMM.

**Questions classiques transposables** : justifier une échelle semi-log et lire un temps de génération (toute courbe de croissance) ; convertir une atténuance en concentration (tout suivi de culture au spectrophotomètre) ; schématiser un édifice ELISA (tout dosage immunologique) ; valider un protocole par ses témoins (toute détection d'activité enzymatique) ; calculer une vitesse initiale $v_i = \frac{\Delta A}{\Delta t}\frac{1}{\varepsilon l}$ (toute cinétique sur substrat chromogène) ; argumenter pour/contre une thérapie à partir d'un dossier documentaire.
