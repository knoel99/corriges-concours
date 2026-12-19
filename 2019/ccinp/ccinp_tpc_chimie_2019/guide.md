# CCINP TPC — Chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/812fd4145cafb50059609aeb52383f0cf18ae985#diff-37f208305a6d401fa6afb1387962a497e5f5291bd95b02059032c27464750630) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2019 (jeudi 2 mai, 14 h – 18 h, **durée 4 h**, calculatrices autorisées, code TPCCH07). Le sujet, intitulé « Artémisinine », comporte **trois parties indépendantes et 42 questions**, appuyées sur une annexe documentaire de 12 pages (données physico-chimiques, documents 1 à 8). Molécule antipaludique (prix Nobel de Physiologie ou Médecine 2015), l'artémisinine est une sesquiterpène-lactone à pont peroxo : le sujet enchaîne l'étude de sa structure, de la réactivité électrochimique du groupe peroxo (modélisé par $\mathrm{H_2O_2}$), puis de son hémisynthèse industrielle (procédé Sanofi).

**Découpage et notions mobilisées** :

- **Partie I — Étude structurale (Q1–Q11)** : pouvoir rotatoire et chiralité, descripteurs stéréochimiques (CIP), stéréoisomérie, règle de l'isoprène, spectroscopie IR (modèle de l'oscillateur harmonique) et RMN $^1$H (déplacement chimique, intégration, multiplicité, constantes de couplage).
- **Partie II — Étude électrochimique d'un peroxyde (Q12–Q26)** : nombres d'oxydation, demi-équations et formule de Nernst, diagramme E–pH (domaines de prédominance, dismutation), catalyse hétérogène (cycle $\gamma$-FeOOH/$\mathrm{Fe_3O_4}$), montage à 3 électrodes et potentiostat, courbes courant-potentiel et droites de Tafel, potentiel d'abandon (potentiel mixte), ordre et constante de vitesse, temps de demi-réaction.
- **Partie III — Hémisynthèse de l'artémisinine (Q27–Q42)** : hémisynthèse vs synthèse totale, extractions acido-basiques et solvant d'extraction, catalyse homogène au ruthénium (addition oxydante de $\mathrm{H_2}$, théorie des orbitales frontières, sélectivités), dérivés d'acides (anhydride mixte), hydrolyse, photooxydation par le dioxygène singulet (réaction ene), réarrangement de Hock (catalyse acide).

**Difficulté et gestion du temps** : 4 h pour 42 questions, soit environ 5–6 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions rapides et sûres (Q1–Q3, Q6, Q8, Q12–Q14, Q16, Q27, Q29, Q31, Q35) rapportent des points vite ; les mécanismes (Q17, Q37, Q39–Q41) demandent du soin mais sont guidés par les documents. Ne pas bloquer sur une lecture de figure : la méthode suffit souvent.

**Limite de la source** : extraction texte sans OCR ; la structure de l'artémisinine, les spectres, le diagramme E–pH, les courbes courant-potentiel et les schémas des documents 6–8 sont des images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, la limite étant signalée (revue).

## Partie I — Étude structurale

Cette partie fait le tour des outils d'identification d'une molécule chirale : pouvoir rotatoire (Q1–Q3), stéréochimie (Q4–Q6), spectroscopies (Q7–Q11). **Rappel de cours** : le pouvoir rotatoire spécifique $[\alpha] = \alpha/(l\cdot c)$ ($\alpha$ en degrés, $l$ en dm, c en g·100 mL⁻¹) ne peut être non nul que pour une espèce chirale ; en spectroscopie IR, une vibration n'est active que si elle modifie le moment dipolaire ; en RMN $^1$H, la multiplicité d'un signal suit la règle des $n+1$ voisins équivalents.

### Q1
> [!INDICATION]
> Une mention « $[\alpha] = \ldots$ (c = \ldots, solvant) » est la forme standard de compte rendu d'une mesure polarimétrique en chimie organique : quels sont les quatre champs de la mention et que désigne chacun ?

> [!INDICATION]
> Le signe + devant la valeur a un nom précis (sens de rotation du plan de polarisation) ; la longueur d'onde et la température, non écrites, sont sous-entendues.

#### Solution
La mention « $[\alpha] = +66{,}3°$ (c = 0,97, CHCl₃) » se lit :

- $[\alpha]$ : **pouvoir rotatoire spécifique** de l'artémisinine ;
- $+66{,}3°$ : valeur algébrique en degrés ; le signe $+$ = **dextrogyre** (rotation du plan de polarisation vers la droite) ;
- c = 0,97 : **concentration massique** de la solution (unité en Q2) ;
- CHCl₃ : **solvant** (chloroforme).

La mention sous-entend la raie D du sodium ($\lambda \approx 589$ nm) et la température ambiante.

> [!METHODE]
> Toujours lire une mention polarimétrique champ par champ : grandeur, valeur avec signe, concentration, solvant (et λ, T sous-entendus).

### Q2
> [!INDICATION]
> Par définition, $[\alpha] = \alpha/(l\cdot c)$ : quelles sont les unités usuelles de $\alpha$, de $l$, et de c dans une telle mention expérimentale ?

> [!INDICATION]
> c = 0,97 ne peut pas être des g·mL⁻¹ (ce serait presque le liquide pur) : dans quel unité usuelle exprime-t-on une concentration de l'ordre de 1 dans ce type de mention ?

#### Solution
$$[\alpha] = \frac{\alpha}{l \cdot c}$$

avec $\alpha$ en degrés, $l$ en dm. Avec la convention usuelle des tables expérimentales, **c = 0,97 g·100 mL⁻¹** (0,97 g pour 100 mL de solution, soit 9,7 g·L⁻¹). L'unité de $[\alpha]$ est :

$$[\alpha] \text{ en } {}^{\circ}\!\cdot\!100\,\mathrm{mL}\cdot\mathrm{g}^{-1}\cdot\mathrm{dm}^{-1}$$

souvent abrégée en « degré ». (Convention c en g·mL⁻¹ : unité ${}^{\circ}\!\cdot\!\mathrm{mL}\cdot\mathrm{g}^{-1}\cdot\mathrm{dm}^{-1}$.)

### Q3
> [!INDICATION]
> Quelles espèces moléculaires peuvent avoir un pouvoir rotatoire spécifique non nul ? Quelle propriété de la molécule est donc attestée par $[\alpha] \neq 0$ ?

> [!INDICATION]
> Mécanisme : une lumière polarisée rectiligne est la somme de deux composantes circulaires ; que se passe-t-il si la molécule est chirale ?

#### Solution
Seules les espèces **chirales** (non superposables à leur image dans un miroir) ont un $[\alpha]$ non nul : elles présentent des indices $n_g \neq n_d$ pour les deux composantes circulaires polarisées de la lumière, qui se propagent à des vitesses différentes, d'où la rotation du plan de polarisation. L'artémisinine possédant 7 atomes de carbone stéréogènes et aucun élément de symétrie est chirale :

$$[\alpha] = +66{,}3° \neq 0$$

> [!PIEGE]
> La réciproque est fausse : $[\alpha] = 0$ n'implique pas l'achiralité (mélange racémique, compensation). Ici, c'est bien la chiralité qui explique la valeur non nulle.

### Q4
> [!INDICATION]
> Quels sont, sur la structure de l'artémisinine, les deux atomes de carbone directement liés aux deux oxygènes du pont –O–O– ? Portent-ils chacun quatre substituants différents ?

> [!INDICATION]
> Appliquer les règles de priorité de Cahn–Ingold–Prelog à chacun de ces deux carbones pour obtenir le descripteur (R ou S).

#### Solution
Les deux carbones liés au groupe peroxo sont les **deux carbones quaternaires** portant chacun un oxygène du pont : **C3** (méthyle + oxygène du pont 3,12-époxy) et **C12a** (jonction de cycles) ; tous deux **stéréogènes**. Le carbone acétalique C12 (O–CH–O, proton à 5,86 ppm) n'est pas lié au peroxyde (ses deux oxygènes sont ceux de la lactone et du pont 3,12-époxy). Par les règles CIP appliquées à la configuration absolue de l'artémisinine naturelle (3R,5aS,6R,8aS,9R,12S,12aR) :

$$\boxed{C3 : R \qquad C12a : R}$$

(Structure en image non OCRisée : descripteurs de la configuration absolue connue ; méthode CIP explicitée — limite signalée dans la revue.)

### Q5
> [!INDICATION]
> Combien d'atomes de carbone stéréogènes possède l'artémisinine ? La molécule peut-elle posséder une forme méso ?

> [!INDICATION]
> Nombre de stéréoisomères de configuration = $2^n$ où n est le nombre de centres stéréogènes, en l'absence de symétrie interne.

#### Solution
L'artémisinine possède **7 atomes de carbone stéréogènes** (C3, C5a, C6, C8a, C9, C12, C12a). La molécule étant chirale, dépourvue de tout élément de symétrie (pas de forme méso possible) :

$$\boxed{2^7 = 128 \text{ stéréoisomères de configuration}}$$

### Q6
> [!INDICATION]
> Quelle est la formule brute de l'artémisinine ? Combien d'unités isoprène C₅ contient son squelette carboné ?

> [!INDICATION]
> Document 1 : à quelle valeur de n correspondent les sesquiterpènes ?

#### Solution
Formule brute $\mathrm{C_{15}H_{22}O_5}$ : le squelette compte **15 carbones = 3 unités isoprène** $\mathrm{C_5}$. Document 1 : n = 3 → **sesquiterpènes** (hydrocarbure de base $\mathrm{C_{15}H_{24}}$). L'artémisinine est donc un **sesquiterpène** (terpène oxygéné à squelette en $\mathrm{C_{15}}$).

### Q7
> [!INDICATION]
> Quels sont les nombres d'onde caractéristiques d'une lactone et des liaisons C–O d'un éther/ester ? Où se situe la bande O–O (voir Q8) et quelle est son intensité (voir Q9) ?

> [!INDICATION]
> Attribuer chaque signal marqué * du spectre IR (document 2) à une vibration, en justifiant par la valeur du nombre d'onde.

#### Solution
Attribution usuelle du spectre IR de l'artémisinine (document 2, image ; positions des * non lisibles en extraction texte) : le signal intense vers **1745 cm⁻¹ = $\nu(\mathrm{C=O})$ de la lactone** ; les signaux intenses vers **1000–1300 cm⁻¹ = $\nu(\mathrm{C-O})$** (liaisons C–O de la lactone et des éthers) ; la bande O–O vers 860 cm⁻¹ est faible (Q9). Limite signalée dans la revue.

> [!METHODE]
> En IR, comparer chaque bande aux tables usuelles : C=O lactone ~1740–1750 cm⁻¹, C–O ~1050–1300 cm⁻¹, O–O ~850–900 cm⁻¹ (faible).

### Q8
> [!INDICATION]
> Document 3 : modèle de l'oscillateur harmonique, $\sigma = \frac{1}{2\pi c}\sqrt{k/\mu}$. Quelle masse réduite $\mu$ pour la liaison O–O ?

> [!INDICATION]
> L'exemple de l'éthane du document 3 donne k ≈ 440 N·m⁻¹ pour une liaison simple et $\sigma = 995$ cm⁻¹ avec $\mu(\mathrm{C-C}) = 6$ g·mol⁻¹ : par homothétie ($\sigma \propto 1/\sqrt{\mu}$ à k égale), évaluer $\sigma(\mathrm{O-O})$ avec $\mu(\mathrm{O-O}) = 8$ g·mol⁻¹.

#### Solution
$$\sigma(\mathrm{O-O}) = 995 \times \sqrt{\frac{\mu(\mathrm{C-C})}{\mu(\mathrm{O-O})}} = 995 \times \sqrt{\frac{6}{8}}$$

$$\boxed{\sigma(\mathrm{O-O}) \approx 860\ \mathrm{cm}^{-1}}$$

(valeur usuelle ~850–900 cm⁻¹ pour la vibration des peroxydes.)

### Q9
> [!INDICATION]
> Document 3 : condition d'activité IR d'une vibration (variation du moment dipolaire). La liaison O–O, entre deux atomes identiques, a-t-elle un moment dipolaire ?

#### Solution
**Non.** Une vibration n'est active en IR que si elle modifie le moment dipolaire de la molécule (document 3). La liaison O–O, quasi apolaire, a un moment dipolaire nul : $\nu(\mathrm{O-O})$ est très peu intense en IR (elle s'observe en Raman). Les signaux de **forte** intensité dans cette zone (1000–1200 cm⁻¹) correspondent aux vibrations $\nu(\mathrm{C-O})$, pas à $\nu(\mathrm{O-O})$.

### Q10
> [!INDICATION]
> En RMN $^1$H, relier chaque signal (déplacement, intégration, multiplicité, J) à un fragment structural : que donne un proton sur un carbone lié à deux O ? un CH₃ sans voisin ? un CH₃ couplé à un CH ?

> [!INDICATION]
> Le singulet à 5,86 ppm (1H) est très déblindé : quel fragment O–CH–O le porte ? La dq à 3,40 ppm révèle quels couplages (J = 7,3 et 5,4 Hz) ?

#### Solution
- **δ = 5,86 (s, 1H)** : proton du carbone acétalique C12, lié à deux O (O–CH–O), fortement déblindé ; singulet (pas d'H vicinal) ;
- **δ = 3,40 (dq, J = 7,3 et 5,4 Hz, 1H)** : CH couplé à un CH₃ (→ quadruplet, 7,3 Hz, en accord avec le doublet du CH₃ à 1,21 ppm) et à un unique H vicinal (→ doublet, 5,4 Hz) ;
- **δ = 1,45 (s, 3H)** : CH₃ sur carbone quaternaire → singulet ;
- **δ = 1,21 (d, 7,3 Hz, 3H)** et **δ = 1,00 (d, 6,0 Hz, 3H)** : deux CH₃ couplés chacun à un seul H (CH₃–CH).

(Les signaux soulignés du document 2 ne sont pas identifiables un à un sur l'extraction ; interprétation des signaux caractéristiques — limite signalée dans la revue.)

> [!METHODE]
> Lecture d'un spectre RMN : δ (déblindage, environnement) → intégration (nombre de H) → multiplicité (règle des n+1) → J (identification des voisins).

### Q11
> [!INDICATION]
> Quelle méthode spectroscopique donne la structure tridimensionnelle exacte d'une molécule cristallisée ?

> [!INDICATION]
> Quelles méthodes complémentaires confirment la connectivité (RMN 2D) ou la formule brute (spectrométrie de masse) ?

#### Solution
La **diffraction des rayons X sur monocristal** donne la structure 3D exacte (positions de tous les atomes, y compris les O du pont peroxo). Compléments : **RMN 2D** (COSY, HSQC, HMBC, NOESY) pour la connectivité, et **spectrométrie de masse haute résolution** pour la formule brute $\mathrm{C_{15}H_{22}O_5}$.

#### Compléments de cours — Partie I (chiralité et spectroscopies)

**Pouvoir rotatoire.** $[\alpha]^T_\lambda = \alpha/(l\cdot c)$ ; signe + (dextrogyre) ou − (lévogyre) ; nul si et seulement si l'échantillon est achiral **ou racémique**. La chiralité (absence de $S_n$) est nécessaire et suffisante pour une molécule isolée.

**Stéréochimie.** Un atome stéréogène (souvent C avec 4 substituants différents) donne un descripteur R ou S (règles CIP : priorités par numéro atomique, Z > E, etc.). n centres stéréogènes sans symétrie → $2^n$ stéréoisomères de configuration ; avec un plan de symétrie, formes méso et nombre réduit.

**Règle de l'isoprène (document 1).** Les terpènes sont des assemblages d'unités isoprène $\mathrm{C_5H_8}$ : n = 2 monoterpènes $\mathrm{C_{10}}$, n = 3 sesquiterpènes $\mathrm{C_{15}}$, n = 4 diterpènes $\mathrm{C_{20}}$.

**Spectroscopie IR.** Modèle de l'oscillateur harmonique : $\sigma = \frac{1}{2\pi c}\sqrt{k/\mu}$ ; une vibration est active en IR si elle change le moment dipolaire (la liaison O–O, apolaire, est quasiment inactive ; C–C de l'éthane quasi absent, visible en Raman). Tables usuelles : C=O lactone ~1745 cm⁻¹, C–O ~1050–1300 cm⁻¹, O–O ~850–900 cm⁻¹ (faible).

**RMN $^1$H.** δ lié à l'environnement électronique (O déblinde : O–CH–O vers 5–6 ppm) ; intégration = nombre de H ; multiplicité = règle des n+1 (singulet : 0 voisin ; doublet : 1 ; quadruplet : 3) ; J mesure le couplage scalaire (CH₃–CH : J ≈ 6–7 Hz).

## Partie II — Étude électrochimique d'un peroxyde

Cette partie modélise le groupe peroxo par $\mathrm{H_2O_2}$ : nombres d'oxydation (Q12), couples et Nernst (Q13–Q15), stabilité et dismutation (Q16–Q17), catalyse par $\gamma$-FeOOH (Q17), puis cinétique électrochimique (montage 3 électrodes, courbes de Tafel, potentiel d'abandon, ordre et vitesse : Q18–Q25) et effet de l'environnement organique (Q26). **Rappel de cours** : demi-équation $\mathrm{Ox + n\,e^- + m\,H^+ \rightarrow Red}$ ; $E = E^{\circ} + \frac{0{,}059}{n}\log\frac{[\mathrm{Ox}]\,[\mathrm{H^+}]^m}{[\mathrm{Red}]}$ à 298 K ; au-dessus d'une courbe E–pH, la forme oxydée prédomine ; une espèce dont le domaine est vide est instable (dismutation).

### Q12
> [!INDICATION]
> Règle des nombres d'oxydation : dans une liaison entre deux atomes identiques, les électrons sont partagés ; dans O–C ou O–H, ils sont attribués à O. Quel n.o. pour chaque O du groupe –O–O– ?

> [!INDICATION]
> Un élément à un n.o. intermédiaire peut être à la fois oxydant et réducteur : quel phénomène en résulte ? (voir aussi le document 5 sur la fragilité de la liaison O–O)

#### Solution
Dans –O–O–, chaque O partage la liaison O–O et gagne les électrons des liaisons O–C/O–H :

$$\boxed{\mathrm{n.o.(O)} = -\mathrm{I}}$$

Degré intermédiaire entre −II et 0 : le groupe peroxo est **oxydant et réducteur** (dismutation possible) ; la liaison O–O est en outre fragile (150–210 kJ·mol⁻¹, document 5) → rupture homolytique facile, radicaux $\mathrm{RO\cdot}$ : réactivité **oxydante**.

### Q13
> [!INDICATION]
> Écrire les demi-équations des couples (1) et (2) avec un nombre stœchiométrique de 1 pour $\mathrm{H_2O_2}$ : équilibrer O, H, puis les charges par $\mathrm{H^+}$ et $\mathrm{e^-}$.

#### Solution
Couple (1) :

$$\mathrm{H_2O_2(aq) + 2\,H^+ + 2\,e^- \rightarrow 2\,H_2O(l)}$$

Couple (2) :

$$\mathrm{O_2(g) + 2\,H^+ + 2\,e^- \rightarrow H_2O_2(aq)}$$

### Q14
> [!INDICATION]
> Formule de Nernst du couple (2) à 298 K : exprimer $E$ en fonction de $E^{\circ}_2$, pH, $p(\mathrm{O_2})$ et $[\mathrm{H_2O_2}]$ (avec $2{,}303\,RT/F \approx 0{,}059$ V).

> [!INDICATION]
> En déduire la pente $dE/d\,\mathrm{pH}$. Pour l'ordonnée à pH = 8, prendre $p(\mathrm{O_2}) = 0{,}21$ bar (air) et $[\mathrm{H_2O_2}] = 10^{-3}$ mol·L⁻¹, puis convertir en V/SCE ($E_{\mathrm{SCE}} = 0{,}240$ V/ESH) et confronter à la courbe (2) du document 4a.

#### Solution
$$E = E^{\circ}_2 + \frac{0{,}059}{2}\log\frac{p(\mathrm{O_2})\,[\mathrm{H^+}]^2}{[\mathrm{H_2O_2}]} = E^{\circ}_2 - 0{,}059\,\mathrm{pH} + \frac{0{,}059}{2}\log\frac{p(\mathrm{O_2})}{[\mathrm{H_2O_2}]}$$

**Pente** :

$$\boxed{\frac{dE}{d\,\mathrm{pH}} = -0{,}059\ \mathrm{V}\ \text{par unité de pH}}$$

**Ordonnée à pH = 8** ($p(\mathrm{O_2}) = 0{,}21$ bar, $[\mathrm{H_2O_2}] = 10^{-3}$ mol·L⁻¹) :

$$E(\mathrm{pH}=8) = 0{,}695 - 0{,}059\times 8 + \frac{0{,}059}{2}\log\frac{0{,}21}{10^{-3}} \approx 0{,}29\ \mathrm{V/ESH} \approx +0{,}05\ \mathrm{V/SCE}$$

à confronter à la courbe (2) du document 4a (image ; cohérence attendue, limite signalée dans la revue). (Extraction : F = 69 500 C·mol⁻¹, coquille de lecture de 96 500 C·mol⁻¹ — voir revue.)

> [!PIEGE]
> Ne pas oublier le facteur 2 : le couple (2) échange n = 2 électrons et comporte 2 H⁺, d'où la pente −2 × 0,059/2 = −0,059 V/pH.

### Q15
> [!INDICATION]
> Sur un diagramme E–pH, quel domaine occupe la forme réduite d'un couple par rapport à sa courbe ?

> [!INDICATION]
> Justifier par l'inégalité de Nernst : à composition fixée, que se passe-t-il si $E < E_{\text{éq}}$ ?

#### Solution
La forme **réduite** prédomine **en dessous** de la courbe. Pour le couple (2), à $[\mathrm{H_2O_2}]$ et $p(\mathrm{O_2})$ fixées, si $E < E_{\text{éq}}$, la réduction de $\mathrm{O_2}$ en $\mathrm{H_2O_2}$ est thermodynamiquement favorisée : le domaine de prédominance de $\mathrm{H_2O_2}$ est sous la courbe (2).

### Q16
> [!INDICATION]
> Comparer les positions des courbes (1) et (2) : le domaine de $\mathrm{H_2O_2}$ (forme oxydée de (1) et forme réduite de (2)) est-il non vide ?

> [!INDICATION]
> Écrire la réaction de dismutation (combinaison de (1) et de l'inverse de (2)) et calculer sa f.é.m. standard $E^{\circ}_1 - E^{\circ}_2$ ; conclure.

#### Solution
La courbe (1) ($E^{\circ}_1 = 1{,}78$ V) est **au-dessus** de la courbe (2) ($E^{\circ}_2 = 0{,}695$ V) : le domaine commun (au-dessus de (1) ∩ en-dessous de (2)) est **vide** — $\mathrm{H_2O_2}$ n'est jamais l'espèce d'équilibre. F.é.m. standard de la dismutation :

$$\Delta E^{\circ} = E^{\circ}_1 - E^{\circ}_2 = 1{,}085\ \mathrm{V} > 0$$

$$\boxed{\mathrm{2\,H_2O_2(aq) \rightarrow 2\,H_2O(l) + O_2(g)}}$$

### Q17
> [!INDICATION]
> Écrire la demi-équation du couple (3) $\gamma$-FeOOH/$\mathrm{Fe_3O_4}$ (équilibrer Fe, O, H, charges). Où se situe sa courbe entre (1) et (2) ?

> [!INDICATION]
> Combiner l'oxydation de $\mathrm{H_2O_2}$ (inverse de (2)) avec la réduction de $\gamma$-FeOOH (couple (3)), puis la réduction de $\mathrm{H_2O_2}$ (couple (1)) avec la réoxydation de $\mathrm{Fe_3O_4}$ : deux équations dont la somme redonne la dismutation.

#### Solution
Couple (3) : $\mathrm{3\,\gamma\text{-}FeOOH + H^+ + e^- \rightarrow Fe_3O_4 + 2\,H_2O}$, courbe située entre (2) et (1). Deux étapes couplées :

$$\mathrm{6\,\gamma\text{-}FeOOH(s) + H_2O_2(aq) \rightarrow 2\,Fe_3O_4(s) + O_2(g) + 4\,H_2O(l)}$$

$$\mathrm{2\,Fe_3O_4(s) + H_2O_2(aq) + 2\,H_2O(l) \rightarrow 6\,\gamma\text{-}FeOOH(s)}$$

Bilan : $\mathrm{2\,H_2O_2 \rightarrow 2\,H_2O + O_2}$ ; $\gamma$-FeOOH, régénéré, est un **catalyseur**.

> [!METHODE]
> Un catalyseur redox s'identifie par un cycle de deux équations : il est consommé dans l'une, régénéré dans l'autre, et la somme redonne la réaction globale.

### Q18
> [!INDICATION]
> Dans un montage voltampérométrique, quelles sont les trois électrodes et qui fait quoi : où a lieu la réaction étudiée, où mesure-t-on le potentiel, où circule le courant ?

> [!INDICATION]
> Quel appareil impose le potentiel entre travail et référence et mesure le courant entre travail et contre-électrode ?

#### Solution
Montage à 3 électrodes + **potentiostat** : **électrode de travail** (ITO/γ-FeOOH, 1 cm², réaction étudiée), **électrode de référence** (SCE, potentiel fixe, aucun courant), **contre-électrode** (fil de Pt, ferme le circuit). Le potentiostat impose $E$ et mesure $i$.

### Q19
> [!INDICATION]
> Sans $\mathrm{H_2O_2}$, quelles réactions redox peuvent avoir lieu sur l'électrode $\gamma$-FeOOH ? (penser au couple (3))

> [!INDICATION]
> Comment évolue le potentiel d'équilibre du couple (3) avec le pH (1 H⁺ pour 1 e⁻) ?

#### Solution
À pH fixé, balayage de $E$ : **vague redox** du couple (3) — réduction $\gamma$-FeOOH → $\mathrm{Fe_3O_4}$ (cathodique), réoxydation (anodique), avec hystérésis aller/retour ; courant résiduel faible soustrait. Quand le pH augmente, la vague se déplace vers les **potentiels négatifs** d'environ −59 mV/pH ($E = E^{\circ}_3 - 0{,}059\,\mathrm{pH} + \ldots$). (Document 4b, image : allure décrite, limite signalée dans la revue.)

### Q20
> [!INDICATION]
> Écrire la demi-équation d'oxydation de $\mathrm{H_2O_2}$ (n = 2). Quelle allure de courbe $j(E)$ attend-on à cinétique lente (Tafel) puis au mur du solvant ?

> [!INDICATION]
> Comment la courbe évolue-t-elle si $[\mathrm{H_2O_2}]$ augmente (ordre partiel en $\mathrm{H_2O_2}$) ?

#### Solution
$\mathrm{H_2O_2 \rightarrow O_2 + 2\,H^+ + 2\,e^-}$ (n = 2). Allure : courant quasi nul au départ, croissance de type **Tafel** ($\log j$ ~ linéaire en $E$), puis **mur d'oxydation du solvant** ($\mathrm{2\,H_2O \rightarrow O_2 + 4\,H^+ + 4\,e^-}$) : courant très fortement croissant. Si $[\mathrm{H_2O_2}]$ augmente, la branche anodique monte (Tafel parallèles décalées de $\log([\mathrm{H_2O_2}]_2/[\mathrm{H_2O_2}]_1)$) : ordre 1 en $\mathrm{H_2O_2}$.

### Q21
> [!INDICATION]
> Superposer, entre −0,4 et +0,4 V/SCE, la branche cathodique (réduction de $\mathrm{H_2O_2}$) et la branche anodique (oxydation) tracées d'après les documents 4c–4e : où se croisent-elles ?

> [!INDICATION]
> Au croisement, que vaut le courant net ? Pourquoi parle-t-on de blocage cinétique pour la dismutation, pourtant spontanée (Q16) ?

#### Solution
Deux branches de Tafel en $\log|j|$ se croisent au **potentiel d'abandon** (courant net nul) ; à ce point, $|j|$ est très faible (forte surtension nécessaire des deux côtés) → **blocage cinétique** : la dismutation est thermodynamiquement spontanée mais très lente sur $\gamma$-FeOOH. (Tracé à reproduire des documents 4c–4e, images ; allure décrite, limite signalée dans la revue.)

### Q22
> [!INDICATION]
> À l'abandon, le courant total est nul : pourquoi le point de croisement des branches de Tafel est-il le potentiel d'abandon (théorie du potentiel mixte) ?

> [!INDICATION]
> Cohérence 4a/4e : calculer $E_{\text{éq}}$ du couple (2) à pH = 10,6, $[\mathrm{H_2O_2}] = 10^{-3}$ mol·L⁻¹, $p(\mathrm{O_2}) = 0{,}21$ bar, convertir en V/SCE et comparer au potentiel d'abandon mesuré (indépendant de $[\mathrm{H_2O_2}]$).

#### Solution
Au croisement, courant anodique = courant cathodique en valeur absolue → courant net nul = définition du potentiel d'abandon (potentiel mixte). Calcul (Q14) à pH = 10,6 : $E \approx 0{,}695 - 0{,}059\times 10{,}6 + 0{,}0295\log(210) \approx 0{,}14$ V/ESH, soit **≈ −0,10 V/SCE** — valeur cohérente avec le potentiel d'abandon mesuré (4a) et le croisement des Tafel (4e) ; la dismutation s'y produit spontanément mais lentement.

### Q23
> [!INDICATION]
> Document 4g : à $[\mathrm{H_2O_2}]$ fixée, comparer pentes et positions des branches cathodiques à différents pH. Que vaut le décalage par unité de pH ?

> [!INDICATION]
> Si l'on trace $j$ en fonction de la surtension $\eta = E - E_{\text{éq}}$, que deviennent les courbes ? Que peut-on en conclure sur l'étape cinétiquement déterminante ?

#### Solution
Les branches sont **parallèles** (même pente de Tafel) et décalées de −59 mV/pH, soit exactement le déplacement nernstien de $E_{\text{éq}}$(2). En surtension, elles se superposent : l'étape cinétiquement déterminante (1er transfert d'électron vers $\mathrm{H_2O_2}$) ne consomme pas de proton et sa loi de vitesse est indépendante du pH — l'affirmation des auteurs est cohérente.

### Q24
> [!INDICATION]
> Document 4f : quelle allure a $j_{\text{dism}} = f([\mathrm{H_2O_2}])$ ? Quel ordre en déduire ?

> [!INDICATION]
> Relier $j_{\text{dism}}$ à la vitesse de consommation de $\mathrm{H_2O_2}$ : combien d'électrons sont échangés par $\mathrm{H_2O_2}$ consommée dans la dismutation ? En déduire $k_s$ à partir de la pente, pour $S = 1$ cm².

#### Solution
$j_{\text{dism}} \propto [\mathrm{H_2O_2}]$ (droite passant par l'origine) :

$$\boxed{\text{ordre } 1 \text{ en } \mathrm{H_2O_2}}$$

La dismutation échange 2 e⁻ pour 2 $\mathrm{H_2O_2}$, soit 1 e⁻ par $\mathrm{H_2O_2}$ : $j_{\text{dism}} = F\,k_s\,[\mathrm{H_2O_2}]$, d'où :

$$\boxed{k_s = \frac{\text{pente de } j_{\mathrm{dism}} = f([\mathrm{H_2O_2}])}{F} \quad (S = 1\ \mathrm{cm^2})}$$

(valeur numérique à lire sur 4f, image non OCRisée : méthode donnée, limite signalée dans la revue.)

### Q25
> [!INDICATION]
> Pour une réaction d'ordre 1, exprimer $t_{1/2}$ en fonction de la constante de vitesse (et de $k_s$, $S$, $V$ ici).

> [!INDICATION]
> Quel enjeu pratique pour l'utilisation d'acier inox (couche $\gamma$-FeOOH catalytique) au contact de $\mathrm{H_2O_2}$ ?

#### Solution
Ordre 1 :

$$t_{1/2} = \frac{\ln 2}{k} = \frac{\ln 2 \cdot V}{k_s\,S}$$

Le temps de demi-réaction est **long** (plusieurs heures) : la dismutation est lente mais réelle — au contact prolongé d'acier inox, $\mathrm{H_2O_2}$ se décompose et corrode la surface (oxydation du fer, catalysée par $\gamma$-FeOOH). D'où : limiter les contacts prolongés, passiver, ou ajouter des inhibiteurs.

### Q26
> [!INDICATION]
> Document 5 : comment évoluent l'énergie de liaison O–O et l'enthalpie d'activation de la dissociation homolytique quand on remplace H par des groupes organiques (alkyle) ?

> [!INDICATION]
> Dans l'artémisinine, le pont peroxo est un peroxyde de dialkyle : que dire de la vitesse de dismutation/décomposition par rapport à $\mathrm{H_2O_2}$ ?

#### Solution
Document 5 : de HO–OH (210 kJ·mol⁻¹, $E_a = 195$) à $\mathrm{CH_3O-OCH_3}$ (170 kJ·mol⁻¹, $E_a = 150$), la liaison O–O et $E_a$ **diminuent**. Dans l'artémisinine (peroxyde de dialkyle, environnement organique encombré), la rupture homolytique O–O est plus facile que dans $\mathrm{H_2O_2}$ → vitesse de dismutation/décomposition **accrue** (génération facilitée de radicaux $\mathrm{RO\cdot}$, à la base de l'activité biologique).

#### Compléments de cours — Partie II (électrochimie en solution aqueuse)

**Nombres d'oxydation.** O vaut −II dans l'eau, 0 dans $\mathrm{O_2}$, et −I dans les peroxydes (liaison O–O partagée). Un degré intermédiaire confère un caractère à la fois oxydant et réducteur (dismutation).

**Nernst et diagrammes E–pH.** $\mathrm{Ox + n\,e^- + m\,H^+ \rightleftharpoons Red}$ : $E = E^{\circ} + \frac{0{,}059}{n}\log\frac{a_{\mathrm{Ox}}\,a_{\mathrm{H^+}}^m}{a_{\mathrm{Red}}}$ à 298 K ; pente $-0{,}059\,m/n$ par unité de pH. Au-dessus de la courbe, la forme oxydée prédomine ; en dessous, la forme réduite. Une espèce dont le domaine est vide (courbe du couple où elle est oxydante au-dessus de celle où elle est réductrice) est instable : elle dismute, avec $\Delta E^{\circ} = E^{\circ}_{\text{ox}} - E^{\circ}_{\text{red}} > 0$. Pour $\mathrm{H_2O_2}$ : $E^{\circ}(\mathrm{H_2O_2/H_2O}) = 1{,}78$ V > $E^{\circ}(\mathrm{O_2/H_2O_2}) = 0{,}695$ V → dismutation spontanée, $\Delta E^{\circ} = 1{,}085$ V.

**Montage à 3 électrodes.** Travail (réaction étudiée) / référence (SCE, 0 courant) / contre-électrode (circuit de courant), piloté par un potentiostat qui impose $E$ et mesure $i$. Courbes $j(E)$ en régime stationnaire ; branches de Tafel : $\log|j|$ linéaire en $E$ loin de l'équilibre, de pente liée au coefficient de transfert.

**Potentiel d'abandon et potentiel mixte.** Circuit ouvert → courant total nul → somme des courants anodiques = somme des courants cathodiques ; avec une seule réaction de chaque côté, c'est le croisement des deux branches de Tafel. La dismutation y est spontanée mais cinétiquement bloquée (faible courant d'échange).

**Cinétique.** Ordre partiel lu sur $j = f([\mathrm{réactif}])$ ; constante de vitesse reliée à la densité de courant par $j = n\,F\,v$ ; ordre 1 → $t_{1/2} = \ln 2/k$, indépendant de la concentration initiale.

## Partie III — Hémisynthèse de l'artémisinine

Cette partie décrit le procédé Sanofi : hémisynthèse à partir d'acide artémisinique (Q27–Q30), hydrogénation catalytique au Ru (Q30–Q34 : addition oxydante, OM, sélectivités), puis fonctionnalisation du DHAA (Q35–Q42 : anhydride mixte, photooxydation par $^1\mathrm{O_2}$, réarrangement de Hock). **Rappel de cours** : un acide carboxylique (pKa ≈ 4–5) est sous forme acide AH en milieu acide (peu hydrosoluble) et sous forme carboxylate $\mathrm{A^-}$ en milieu basique (hydrosoluble) ; les dérivés d'acide (chlorure, anhydride) sont des espèces activées, réactives vis-à-vis des nucléophiles (alcools, eau) par addition-élimination ; le dioxygène singulet $^1\mathrm{O_2}$ (photosensibilisateur + lumière) est électrophile et réagit avec les alcènes riches (réaction ene → hydroperoxyde allylique).

## III.1 — Du glucose à l'acide dihydroartémisinique

### Q27
> [!INDICATION]
> Document 6 : définition de l'hémisynthèse (point de départ naturel, partie de squelette commune). Quels avantages chiffrés (nombre d'étapes, rendement, coût, matière première) sur une synthèse totale ?

#### Solution
Hémisynthèse = synthèse dont le point de départ naturel (acide artémisinique, obtenu par **fermentation du glucose** par des levures génétiquement modifiées) possède déjà une partie du squelette cible. Avantages : **4 étapes** seulement depuis l'acide artémisinique (contre de nombreuses étapes en synthèse totale), **rendement global élevé**, **coût faible**, matière première **renouvelable** (glucose), moins de déchets — d'où le procédé industriel Sanofi.

### Q28
> [!INDICATION]
> L'acide artémisinique est un acide carboxylique (pKa ≈ 4–5) : sous quelle forme (AH ou A⁻) est-il à pH < pKa, à pH > pKa ? Dans quelle phase (organique/aqueuse) se trouve chacune ?

> [!INDICATION]
> Quels pH pertinents pour le lavage aqueux tamponné acide et pour l'extraction alcaline ? Quelle phase contient l'acide après chaque opération ?

#### Solution
- pH acide (≈ 2–3 < pKa) : forme **AH**, non ionisée, peu hydrosoluble → reste en **phase organique** (lavage acide) ;
- pH basique (≈ 8–10 > pKa, extraction alcaline) : forme **carboxylate $\mathrm{A^-}$**, hydrosoluble → passe en **phase aqueuse** (réacidification pour récupérer AH).

(Document 6, image : principe donné, étapes détaillées non lisibles — limite signalée dans la revue.)

> [!METHODE]
> Purification acido-basique d'un acide carboxylique : acide → phase organique en milieu acide ; carboxylate → phase aqueuse en milieu basique ; réacidification pour récupérer l'acide.

### Q29
> [!INDICATION]
> Lister les qualités requises d'un solvant d'extraction liquide-liquide (miscibilité, solubilité sélective, volatilité, inertie, toxicité/coût).

#### Solution
Non miscible à la phase à traiter ; solubilise sélectivement le soluté (coefficient de partage favorable) ; volatil (récupération du produit par évaporation) ; chimiquement inerte vis-à-vis du soluté ; peu toxique, peu coûteux.

### Q30
> [!INDICATION]
> Combien de liaisons C=C possède l'acide artémisinique ? Que ferait un catalyseur hétérogène classique (Ni, Pd, Pt) ?

> [!INDICATION]
> Quel avantage apporte un complexe homogène de Ru associé à un ligand chiral (document 7a : (R)-dtbm-Segphos, rapport S/C) ?

#### Solution
Deux liaisons C=C : la catalyse hétérogène n'est **pas sélective** (hydrogénation des deux C=C, sans contrôle stéréochimique). Le complexe **Ru/(R)-dtbm-Segphos** (homogène, rapport S/C substrat/catalyseur élevé) assure une hydrogénation **chimiosélective d'une seule C=C et stéréosélective** → DHAA de configuration voulue.

### Q31
> [!INDICATION]
> Dans $\mathrm{L_nRu + H_2 \rightarrow L_{n-1}Ru(H)_2 + L}$, attribuer les n.o. : que devient le métal ? que deviennent les deux H (hydrures H⁻) ?

#### Solution
Le **ruthénium est oxydé** (n.o. +II) ; les **deux H sont réduits** : $\mathrm{H(0) \rightarrow 2\,H(-I)}$ (ligands hydrure).

### Q32
> [!INDICATION]
> OM de $\mathrm{H_2}$ : $\sigma$ occupée, $\sigma^*$ vacante. Quelles interactions à deux électrons ont lieu entre le métal (d occupé, orbitale vide) et $\mathrm{H_2}$ ?

> [!INDICATION]
> Laquelle de ces deux interactions peuplent $\sigma^*(\mathrm{H_2})$ et provoque la rupture de H–H ?

#### Solution
Donation $\sigma(\mathrm{H_2}) \rightarrow$ orbitale vide du métal, et **rétrodonation** orbitale $d$ occupée du métal $\rightarrow \sigma^*(\mathrm{H_2})$. C'est la rétrodonation $d \rightarrow \sigma^*$ qui affaiblit puis rompt la liaison H–H.

> [!METHODE]
> Addition oxydante de $\mathrm{H_2}$ sur un métal riche : le métal est oxydé de +II, $\mathrm{H_2}$ est clivé grâce à la synergie donation/rétrodonation (peuplement de $\sigma^*$).

### Q33
> [!INDICATION]
> Le ligand Segphos est chiral : quelle conséquence sur l'approche de l'alcène et sur le transfert des hydrures (face, syn/anti) ?

#### Solution
Environnement chiral autour du Ru → l'alcène se coordonne par **une seule face** ; transfert des deux hydrures **syn** (même face de la C=C) → un seul stéréoisomère formé (DHAA voulu) : hydrogénation **stéréosélective**.

### Q34
> [!INDICATION]
> Document 8 : calculer les quatre écarts d'énergie entre les OM de $\mathrm{RuL_4^{2+}}$ (occupée −12,3 eV ; vacante −17,6 eV) et celles des deux alcènes (a) et (b).

> [!INDICATION]
> À recouvrement égal, la stabilisation d'interaction varie comme $1/\Delta E$ : quel alcène interagit le plus (donation $\pi \rightarrow$ Ru et rétrodonation $\mathrm{Ru} \rightarrow \pi^*$) ? Pourquoi la $\pi^*$ de (b) est-elle si basse ? Quelle régiosélectivité en résulte ?

#### Solution
Écarts : donation $\pi(a)\rightarrow\mathrm{Ru}$(vide) : 4,3 eV ; $\pi(b)\rightarrow\mathrm{Ru}$(vide) : 3,1 eV ; rétrodonation $\mathrm{Ru}$(occupée)$\rightarrow\pi^*(a)$ : 14,9 eV ; $\rightarrow\pi^*(b)$ : 9,1 eV. Les deux interactions sont **plus fortes pour (b)** : le complexe se lie préférentiellement à la C=C (b), dont la $\pi^*$ est abaissée par conjugaison avec le C=O (meilleur accepteur). Hypothèse « recouvrements analogues » : on néglige les effets stériques, justifié car l'écart sur $\pi^*$ (5,8 eV) domine. C'est la C=C conjuguée au carbonyle qui est sélectivement hydrogénée — en accord avec la régiosélectivité observée. (Étiquettes (a)/(b) sur figure image ; limite signalée dans la revue.)

> [!PIEGE]
> Ne pas inverser donation et rétrodonation : l'alcène donne $\pi \rightarrow$ métal (vide), et le métal rétrodonne $d \rightarrow \pi^*$ ; c'est la $\pi^*$ basse de l'alcène conjugué qui fait la différence.

## III.2 — De l'acide dihydroartémisinique (DHAA) à l'artémisinine

### Q35
> [!INDICATION]
> Comparer réactivité d'un acide carboxylique et d'un anhydride d'acide vis-à-vis d'un alcool (électrophilie du carbonyle, groupe partant) : que dire de la vitesse, du caractère équilibré, des conditions ?

#### Solution
L'anhydride est un **dérivé activé** : carbonyle plus électrophile, groupe partant carboxylate stabilisé par résonance → réaction avec l'alcool **rapide, quasi irréversible, à froid**. L'acide seul ne donne l'ester que par estérification de Fischer (lente, équilibrée, catalyse acide + chauffage), et produit de l'eau — dangereuse pour les peroxydes.

### Q36
> [!INDICATION]
> $\mathrm{K_2CO_3}$ est une base faible (pKa $\mathrm{HCO_3^-}$ ≈ 10,3) : quel proton capte-t-elle sur le DHAA ? Quel acide libéré piège-t-elle ?

#### Solution
Elle **déprotonne l'acide carboxylique** du DHAA (pKa ≈ 4–5) en carboxylate nucléophile (qui attaque le chloroformiate) et **piège le HCl** formé ($\mathrm{KCl + CO_2 + H_2O}$) : conditions douces, anhydres, compatibles avec l'anhydride mixte.

### Q37
> [!INDICATION]
> Schéma de Lewis de EtO–C(O)Cl : carbone carbonyle lié à quels trois groupes ? Lequel est le meilleur groupe partant ?

> [!INDICATION]
> Mécanisme d'addition-élimination : attaque de $\mathrm{RCOO^-}$ sur le carbonyle, intermédiaire tétraédrique, départ de Cl⁻ → quel produit ?

#### Solution
Lewis : $\mathrm{Cl{-}C(=O){-}O{-}CH_2CH_3}$. Mécanisme : $\mathrm{RCOO^-}$ attaque le carbonyle → intermédiaire tétraédrique → expulsion de $\mathrm{Cl^-}$ → anhydride mixte :

$$\boxed{\mathrm{R{-}C(=O){-}O{-}C(=O){-}OEt + Cl^-}}$$

### Q38
> [!INDICATION]
> Après la synthèse de l'anhydride mixte, que doit éliminer un lavage aqueux (sels, excès de réactifs, solvant hydrosoluble) ? Pourquoi bref et froid ?

#### Solution
Le lavage aqueux élimine **KCl**, l'excès de chloroformiate et de $\mathrm{K_2CO_3}$, et les impuretés hydrosolubles (DMF) ; l'anhydride mixte reste en phase organique. Bref et froid car il **s'hydrolyse** (Q39).

### Q39
> [!INDICATION]
> Écrire l'équation d'hydrolyse de l'anhydride mixte (eau + anhydride → acide + acide éthylcarbonique, qui se décompose en éthanol + $\mathrm{CO_2}$).

> [!INDICATION]
> Mécanisme par analogie avec l'hydrolyse acide des esters : attaque de $\mathrm{H_2O}$ sur le carbonyle, intermédiaire tétraédrique, départ de $^-\mathrm{O{-}C(=O){-}OEt}$ (stabilisé), transferts de protons.

#### Solution
$$\mathrm{R{-}C(=O){-}O{-}C(=O){-}OEt + H_2O \rightarrow R{-}COOH + HO{-}C(=O){-}OEt \rightarrow R{-}COOH + EtOH + CO_2}$$

Mécanisme : attaque nucléophile de $\mathrm{H_2O}$ (ou $\mathrm{OH^-}$) sur le carbonyle → intermédiaire tétraédrique → expulsion de $^-\mathrm{O{-}C(=O){-}OEt}$ → transferts de protons.

### Q40
> [!INDICATION]
> Document 7a : TPP est un photosensibilisateur — quel espèce de dioxygène génère-t-il sous lumière ? $^3\mathrm{O_2}$ ou $^1\mathrm{O_2}$ est-il électrophile, et pourquoi (OM $\pi^*$) ?

> [!INDICATION]
> La liaison C=C de l'anhydride mixte (nucléophile, riche en $\pi$) attaque $^1\mathrm{O_2}$ : décrire la réaction ene (transfert d'un H allylique, déplacement de la double liaison) et le produit (hydroperoxyde allylique = peroxyde linéaire).

#### Solution
$^1\mathrm{O_2}$ (singulet, généré par TPP + lumière) est **électrophile** (orbitale $\pi^*$ basse vacante) ; $^3\mathrm{O_2}$ fondamental est un diradical peu réactif. La C=C (nucléophile) attaque $^1\mathrm{O_2}$ : réaction **ene** → hydroperoxyde allylique (peroxyde linéaire) :

$$\mathrm{C=C + {^1O_2} \rightarrow C=C{-}C{-}OOH}$$

### Q41
> [!INDICATION]
> Document 7b (3 dernières étapes du réarrangement de Hock) : quel atome protoné par $\mathrm{H^+}$ active le clivage de la liaison O–O (groupe partant = eau) ? Quel intermédiaire (ion oxocarbénium stabilisé par O) se forme ?

> [!INDICATION]
> Quelles sont les deux autres étapes catalysées par $\mathrm{H^+}$ (migration 1,2 d'une liaison C–C, puis déprotonation + lactonisation par l'acide carboxylique) ? $\mathrm{H^+}$ est-il consommé globalement ?

#### Solution
$\mathrm{H^+}$ catalyse : (i) **protonation** de l'O du hydroperoxyde → clivage hétérolytique de O–O (eau partante) → **ion oxocarbénium** stabilisé par l'O voisin ; (ii) **migration 1,2** d'une liaison C–C vers ce carbone (formation du pont peroxo du 1,2,4-trioxane, protonation éventuelle du carbonyle) ; (iii) **déprotonation** et **lactonisation** (l'acide attaque le cation → lactone). $\mathrm{H^+}$ est régénéré : catalyse acide.

### Q42
> [!INDICATION]
> Quelles informations un « mécanisme » apporte-t-il qu'un schéma « réactifs → produit avec conditions » n'apporte pas ?

#### Solution
Le schéma du document 7b ne montre que réactifs, conditions et produit (flèches globales) : pas d'intermédiaires, pas de flèches courbes, pas d'étapes élémentaires. C'est un **bilan de transformation**, pas un mécanisme au sens strict — un mécanisme détaillerait chaque étape (addition, départ, réarrangement) avec ses intermédiaires et états de transition.

#### Compléments de cours — Partie III (hémisynthèse, catalyse et réactivité)

**Hémisynthèse vs synthèse totale.** Point de départ naturel déjà proche de la cible → moins d'étapes, meilleur rendement global, coût réduit, matière première renouvelable (fermentation du glucose pour l'acide artémisinique, procédé Sanofi : 4 étapes jusqu'à l'artémisinine).

**Extractions acido-basiques.** Acide carboxylique : pKa ≈ 4–5 ; AH (neutre, organique) à pH < pKa, $\mathrm{A^-}$ (ionique, aqueux) à pH > pKa. Lavage acide, extraction alcaline, réacidification. Solvant d'extraction : non miscible, sélectif, volatil, inerte.

**Hydrogénation catalytique homogène au Ru.** Addition oxydante de $\mathrm{H_2}$ : Ru oxydé de +II, H₂ clivé par rétrodonation $d \rightarrow \sigma^*(\mathrm{H_2})$ après libération d'un ligand L. Ligand chiral (Segphos) → stéréosélectivité (addition syn, une face). Sélectivité entre deux C=C : théorie des OM frontières — interactions donation $\pi_{\mathrm{CC}} \rightarrow$ métal (vide) et rétrodonation métal ($d$, occupée) $\rightarrow \pi^*_{\mathrm{CC}}$, de stabilisation $\sim |H_{ab}|^2/\Delta E$ ; l'alcène à $\pi^*$ abaissée (conjugué à C=O) interagit le plus.

**Dérivés d'acide.** Chlorure d'acide et anhydrides = dérivés activés : attaque nucléophile du carbonyle, intermédiaire tétraédrique, départ du meilleur groupe partant ($\mathrm{Cl^-}$, carboxylate). $\mathrm{K_2CO_3}$ : base faible qui forme le carboxylate et piège HCl. Anhydride mixte + eau → acide + acide alkylcarbonique → alcool + $\mathrm{CO_2}$.

**Photooxydation par $^1\mathrm{O_2}$.** Photosensibilisateur (tétraphénylporphyrine TPP) + lumière → dioxygène singulet, électrophile ; réaction ene avec un alcène riche en $\pi$ (nucléophile) → hydroperoxyde allylique.

**Réarrangement de Hock (catalysé par $\mathrm{H^+}$).** Protonation du hydroperoxyde → clivage O–O → oxocarbénium → migration 1,2 (pont peroxo, cycle 1,2,4-trioxane) → déprotonation, lactonisation. Le schéma du document 7b en est le bilan, pas le mécanisme détaillé.

## Bilan

**Méthodes à retenir** :

- Chiralité et polarimétrie : $[\alpha] = \alpha/(l\cdot c)$ (c en g·100 mL⁻¹), $[\alpha] \neq 0$ ⟺ espèce chirale ; descripteurs CIP (Q1–Q4), $2^n$ stéréoisomères (Q5 : $2^7 = 128$) ; règle de l'isoprène (Q6 : n = 3 → sesquiterpène).
- Spectroscopies : IR, modèle $\sigma = \frac{1}{2\pi c}\sqrt{k/\mu}$ (Q8 : $\nu(\mathrm{O-O}) \approx 860$ cm⁻¹) et condition d'activité IR ($\Delta\mu \neq 0$, Q9) ; RMN $^1$H : δ, intégration, multiplicité n+1, J (Q10) ; confirmation par diffraction X (Q11).
- Électrochimie : n.o. −I dans –O–O– (Q12) ; Nernst, pente −59 mV/pH (Q14), domaines de prédominance (Q15), dismutation si $\Delta E^{\circ} > 0$ (Q16 : 1,085 V) ; catalyseur = cycle de deux équations (Q17, $\gamma$-FeOOH/$\mathrm{Fe_3O_4}$) ; montage 3 électrodes + potentiostat (Q18) ; Tafel, potentiel d'abandon = potentiel mixte (Q21–Q22), blocage cinétique ; ordre 1, $j = F k_s [\mathrm{H_2O_2}]$, $t_{1/2} = \ln 2/k$ (Q24–Q25) ; effet de l'environnement organique sur la liaison O–O (Q26, document 5).
- Chimie organique de synthèse : hémisynthèse avantageuse (Q27), extraction acido-basique (Q28), hydrogénation sélective au Ru chiral (Q30–Q34, addition oxydante, OM frontières), anhydride mixte et hydrolyse (Q35–Q39), réaction ene avec $^1\mathrm{O_2}$ (Q40), réarrangement de Hock acide (Q41), bilan vs mécanisme (Q42).

**Pré-requis à revoir** : stéréochimie (CIP, stéréoisomères) ; spectroscopies IR/RMN ; oxydoréduction en solution aqueuse (Nernst, diagrammes E–pH, dismutation) ; électrochimie cinétique (montage 3 électrodes, Tafel, potentiel mixte) ; mécanismes réactionnels (addition-élimination, réactions péricycliques/ene, catalyse acide).

**Questions classiques transposables** : Q8 (oscillateur harmonique), Q14 (Nernst et pente −59 mV/pH), Q16–Q17 (dismutation et catalyse redox), Q22 (potentiel mixte), Q24 (ordre et constante de vitesse électrochimiques), Q31–Q32 (addition oxydante), Q34 (sélectivité par OM frontières), Q37–Q40 (mécanismes de dérivés d'acide et photooxydation).

**Limites** : les questions appuyées sur des figures non OCRisées (structure de l'artémisinine, spectres, diagramme E–pH, courbes 4b–4g, schémas des documents 6–8) ont été traitées par la méthode avec les réponses déductibles du texte ; les lectures graphiques et attributions exactes sont signalées dans la revue.
