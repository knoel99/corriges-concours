# CCINP TPC — Chimie 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/812fd4145cafb50059609aeb52383f0cf18ae985#diff-faad1a5761d5d9f15c1c0104060e49c33137564926f5f6e0e70c6f1882f35e5d) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2019 (jeudi 2 mai, 14 h – 18 h, durée 4 h, calculatrices autorisées, code TPCCH07). Le sujet, intitulé « Artémisinine », comporte **trois parties indépendantes et 42 questions**, appuyées sur une annexe documentaire de 12 pages (données physico-chimiques, documents 1 à 8 : terpènes, spectres IR et RMN, diagramme E–pH et courbes courant-potentiel de $\mathrm{H_2O_2}$ sur $\gamma$-FeOOH, schémas du procédé Sanofi, orbitales moléculaires).

- **Partie I — Étude structurale (Q1–Q11)** : pouvoir rotatoire, stéréochimie (descripteurs CIP, dénombrement des stéréoisomères), caractère sesquiterpénique, spectroscopie IR (modèle de l'oscillateur harmonique) et RMN $^1$H.
- **Partie II — Étude électrochimique d'un peroxyde (Q12–Q26)** : nombres d'oxydation du groupe peroxo, couples $\mathrm{H_2O_2/H_2O}$ et $\mathrm{O_2/H_2O_2}$, diagramme E–pH, dismutation de $\mathrm{H_2O_2}$ catalysée par $\gamma$-FeOOH, montage à 3 électrodes, courbes de Tafel, potentiel d'abandon, ordre et constante de vitesse de la dismutation.
- **Partie III — Hémisynthèse de l'artémisinine (Q27–Q42)** : procédé Sanofi (fermentation du glucose, purification de l'acide artémisinique), hydrogénation catalytique homogène au ruthénium (addition oxydante de $\mathrm{H_2}$, sélectivité), formation de l'anhydride mixte, photooxydation par $\mathrm{O_2}$ singulet et réarrangement de Hock.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; la structure de l'artémisinine, les spectres, le diagramme E–pH, les courbes courant-potentiel et les schémas réactionnels des documents 6–8 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

## Partie I — Étude structurale

### Q1
#### Solution
La mention « $[\alpha] = +66{,}3°$ (c = 0,97, CHCl₃) » se lit :

- $[\alpha]$ : **pouvoir rotatoire spécifique** de l'artémisinine, grandeur caractéristique de l'espèce dissoute ;
- $+66{,}3°$ : valeur algébrique en degrés ; le signe $+$ signifie **dextrogyre** (le plan de polarisation tourne vers la droite) ;
- c = 0,97 : **concentration massique** de la solution mesurée (unité précisée en Q2) ;
- CHCl₃ : **solvant** utilisé, le chloroforme.

La mention sous-entend en outre la raie D du sodium ($\lambda \approx 589$ nm) et la température ambiante.

### Q2
#### Solution
Par définition :

$$[\alpha] = \frac{\alpha}{l \cdot c}$$

avec $\alpha$ la rotation mesurée (en degrés), $l$ le trajet optique dans la solution (en dm) et $c$ la concentration massique. Avec la convention usuelle des tables expérimentales, **c = 0,97 g·100 mL⁻¹** (0,97 g de soluté pour 100 mL de solution, soit 9,7 g·L⁻¹). L'unité de $[\alpha]$ est alors :

$$[\alpha] \text{ en } {}^{\circ}\!\cdot\!100\,\mathrm{mL}\cdot\mathrm{g}^{-1}\cdot\mathrm{dm}^{-1}$$

souvent abrégée en « degré ». (Avec la convention c en g·mL⁻¹, l'unité serait ${}^{\circ}\!\cdot\!\mathrm{mL}\cdot\mathrm{g}^{-1}\cdot\mathrm{dm}^{-1}$.)

### Q3
#### Solution
Un pouvoir rotatoire spécifique non nul caractérise une espèce **chirale** : la molécule, non superposable à son image dans un miroir (l'artémisinine possède 7 atomes de carbone stéréogènes et aucun élément de symétrie), interagit différemment avec les deux composantes circulaires polarisées, gauche et droite, de la lumière polarisée rectiligne ($n_g \neq n_d$), d'où la rotation du plan de polarisation. Ici, la chiralité de la molécule explique que :

$$[\alpha] = +66{,}3° \neq 0$$

### Q4
#### Solution
Les deux atomes de carbone liés au groupe peroxo –O–O– sont les **deux carbones quaternaires** qui portent chacun un des oxygènes du pont : **C3** (porte un méthyle et l'oxygène du pont 3,12-époxy) et **C12a** (carbone de jonction de cycles). Tous deux portent quatre substituants différents : ce sont des **atomes stéréogènes**. Le carbone acétalique C12 (O–CH–O, proton à 5,86 ppm) n'est, lui, pas lié au peroxyde : ses deux oxygènes sont celui de la lactone et celui du pont 3,12-époxy. Par les règles de priorité de Cahn–Ingold–Prelog appliquées à la configuration absolue de l'artémisinine naturelle (3R,5aS,6R,8aS,9R,12S,12aR) :

$$\boxed{C3 : R \qquad C12a : R}$$

(La structure étant une image non OCRisée, les descripteurs sont ceux de la configuration absolue connue de la molécule ; la justification attendue est l'application des règles CIP — limite signalée dans la revue.)

### Q5
#### Solution
L'artémisinine possède **7 atomes de carbone stéréogènes** (C3, C5a, C6, C8a, C9, C12, C12a). La molécule étant chirale et dépourvue de tout élément de symétrie (aucune forme méso n'est possible) :

$$\boxed{2^7 = 128 \text{ stéréoisomères de configuration}}$$

### Q6
#### Solution
L'artémisinine a pour formule brute $\mathrm{C_{15}H_{22}O_5}$ : son squelette compte **15 atomes de carbone = 3 unités isoprène $\mathrm{C_5}$**. D'après le document 1 (n = 3 → sesquiterpènes, hydrocarbure de base $\mathrm{C_{15}H_{24}}$), c'est un **sesquiterpène** : un terpène oxygéné dérivé d'un squelette carboné en $\mathrm{C_{15}}$.

### Q7
#### Solution
Méthode : repérer les nombres d'onde des signaux marqués * sur le spectre (document 2, image) et les comparer aux valeurs caractéristiques usuelles : $\nu(\mathrm{C=O})$ de lactone ≈ 1740–1750 cm⁻¹ (bande forte), $\nu(\mathrm{C-O})$ ≈ 1050–1300 cm⁻¹ (bandes fortes), $\nu(\mathrm{O-O})$ ≈ 860 cm⁻¹ (faible, voir Q8–Q9). Attribution usuelle du spectre de l'artémisinine : le signal intense vers **1745 cm⁻¹ = $\nu(\mathrm{C=O})$ de la lactone** ; les signaux intenses vers **1000–1300 cm⁻¹ = $\nu(\mathrm{C-O})$**. Les positions exactes des signaux * n'étant pas lisibles sur l'extraction texte, cette attribution est donnée à titre usuel — limite signalée dans la revue.

### Q8
#### Solution
Document 3 : modèle de l'oscillateur harmonique, $\sigma = \frac{1}{2\pi c}\sqrt{\frac{k}{\mu}}$ avec $\mu = \frac{m_1 m_2}{m_1+m_2}$. Pour une liaison simple, on reprend la raideur évaluée dans l'exemple de l'éthane du document ($k \approx 440$ N·m⁻¹). Pour O–O : $\mu = m_\mathrm{O}/2 = 8$ g·mol⁻¹ (contre 6 g·mol⁻¹ pour C–C), donc à $k$ égale, par homothétie depuis l'exemple de l'éthane (995 cm⁻¹, $\mu = 6$ g·mol⁻¹) :

$$\sigma(\mathrm{O-O}) = 995 \times \sqrt{\frac{6}{8}}$$

$$\boxed{\sigma(\mathrm{O-O}) \approx 860\ \mathrm{cm}^{-1}}$$

(valeur usuelle de la vibration $\nu(\mathrm{O-O})$ des peroxydes, ~850–900 cm⁻¹.)

### Q9
#### Solution
**Non.** D'après le document 3, une vibration n'apparaît en IR que si elle modifie le moment dipolaire de la molécule. La liaison O–O, formée de deux atomes identiques, a un moment dipolaire nul : sa vibration d'élongation est très peu intense en IR (elle s'observe plutôt en Raman). Les signaux de forte intensité observés dans cette zone de nombres d'onde (vers 1000–1200 cm⁻¹) correspondent donc aux vibrations $\nu(\mathrm{C-O})$, et non à la vibration d'élongation O–O.

### Q10
#### Solution
Les signaux caractéristiques du spectre RMN $^1$H (document 2 ; les signaux soulignés ne sont pas identifiables un à un sur l'extraction texte) s'interprètent ainsi :

- **δ = 5,86 (s, 1H)** : proton porté par le carbone acétalique C12, lié à deux oxygènes (O–CH–O), donc fortement déblindé ; **singulet** car aucun hydrogène vicinal (voisins : un CH₃ et un carbone quaternaire) ;
- **δ = 3,40 (dq, J = 7,3 Hz et 5,4 Hz, 1H)** : proton CH couplé à un groupe CH₃ (→ quadruplet, J = 7,3 Hz, en accord avec le doublet du CH₃ à 1,21 ppm) et à un unique H vicinal (→ doublet, J = 5,4 Hz) ;
- **δ = 1,45 (s, 3H)** : CH₃ porté par un carbone quaternaire (aucun H voisin) → singulet ;
- **δ = 1,21 (d, J = 7,3 Hz, 3H)** et **δ = 1,00 (d, J = 6,0 Hz, 3H)** : deux CH₃ couplés chacun à un seul H (fragments CH₃–CH), cohérents avec le dq à 3,40 ppm et les multiplets de la zone 1,0–2,1 ppm.

### Q11
#### Solution
La **diffraction des rayons X sur monocristal** (structure tridimensionnelle exacte : positions de tous les atomes, y compris les deux O du pont peroxo). On peut aussi confirmer la structure par **RMN bidimensionnelle** (COSY, HSQC, HMBC, NOESY) ou par **spectrométrie de masse haute résolution** (formule brute $\mathrm{C_{15}H_{22}O_5}$).

## Partie II — Étude électrochimique d'un peroxyde

### Q12
#### Solution
Dans le groupe peroxo –O–O–, chaque oxygène est lié à un atome moins électronégatif (C ou H) et à l'autre O ; la liaison O–O, entre deux atomes identiques, est partagée :

$$\boxed{\mathrm{n.o.(O)} = -\mathrm{I} \text{ pour chacun des deux atomes O du groupe peroxo}}$$

Le degré −I est intermédiaire entre −II (eau, $\mathrm{O^{2-}}$) et 0 ($\mathrm{O_2}$) : le groupe peroxo est à la fois **oxydant et réducteur** (il peut dismuter). De plus, la liaison O–O est fragile (énergie de liaison ≈ 150–210 kJ·mol⁻¹, document 5) : sa rupture homolytique, qui engendre des radicaux $\mathrm{RO\cdot}$, est facile → réactivité **oxydante** caractéristique.

### Q13
#### Solution
Couple (1) $\mathrm{H_2O_2/H_2O}$ :

$$\mathrm{H_2O_2(aq) + 2\,H^+ + 2\,e^- \rightarrow 2\,H_2O(l)}$$

Couple (2) $\mathrm{O_2/H_2O_2}$ :

$$\mathrm{O_2(g) + 2\,H^+ + 2\,e^- \rightarrow H_2O_2(aq)}$$

### Q14
#### Solution
Formule de Nernst pour le couple (2), à 298 K ($2{,}303\,RT/F \approx 0{,}059$ V) :

$$E = E^{\circ}_2 + \frac{0{,}059}{2}\log\frac{p(\mathrm{O_2})\,[\mathrm{H^+}]^2}{[\mathrm{H_2O_2}]}$$

$$E = E^{\circ}_2 - 0{,}059\,\mathrm{pH} + \frac{0{,}059}{2}\log\frac{p(\mathrm{O_2})}{[\mathrm{H_2O_2}]}$$

**Pente** :

$$\boxed{\frac{dE}{d\,\mathrm{pH}} = -0{,}059\ \mathrm{V}\ \text{par unité de pH}}$$

(≈ −59 mV/pH), identique à celle de la courbe (2) du document 4a.

**Ordonnée à pH = 8** (avec $p(\mathrm{O_2}) = 0{,}21$ bar, air, et $[\mathrm{H_2O_2}] = 10^{-3}$ mol·L⁻¹) :

$$E(\mathrm{pH}=8) = 0{,}695 - 0{,}059\times 8 + \frac{0{,}059}{2}\log\frac{0{,}21}{10^{-3}} \approx 0{,}29\ \mathrm{V/ESH}$$

soit environ **+0,05 V/SCE** ($E_{\mathrm{SCE}} = 0{,}240$ V/ESH), à confronter à la courbe (2) du document 4a à pH = 8 — cohérence attendue (tracé sur image non OCRisée ; limite signalée dans la revue). (L'extraction indique F = 69 500 C·mol⁻¹ : coquille de lecture de 96 500 C·mol⁻¹, voir la revue.)

### Q15
#### Solution
Pour le couple (2), la courbe $E_{\text{éq}}(\mathrm{pH})$ sépare le domaine de $\mathrm{O_2}$ (au-dessus) de celui de $\mathrm{H_2O_2}$ (en-dessous) : à $[\mathrm{H_2O_2}]$ et $p(\mathrm{O_2})$ fixées, si $E < E_{\text{éq}}$, l'inégalité de Nernst impose que la forme **réduite** $\mathrm{H_2O_2}$ prédomine (la réduction de $\mathrm{O_2}$ est thermodynamiquement favorisée). Le domaine de prédominance de $\mathrm{H_2O_2}$ est donc situé sous la courbe (2).

### Q16
#### Solution
La courbe (1) ($E^{\circ}_1 = 1{,}78$ V) est **au-dessus** de la courbe (2) ($E^{\circ}_2 = 0{,}695$ V) : le domaine où $\mathrm{H_2O_2}$ serait simultanément la forme oxydée de (1) (au-dessus de (1)) et la forme réduite de (2) (en-dessous de (2)) est **vide** — $\mathrm{H_2O_2}$ n'est jamais l'espèce d'équilibre en solution aqueuse : il se dismute. La réaction de dismutation a une f.é.m. standard :

$$\Delta E^{\circ} = E^{\circ}_1 - E^{\circ}_2 = 1{,}78 - 0{,}695 = 1{,}085\ \mathrm{V} > 0$$

elle est donc spontanée :

$$\boxed{\mathrm{2\,H_2O_2(aq) \rightarrow 2\,H_2O(l) + O_2(g)}}$$

### Q17
#### Solution
Couple (3) : $\mathrm{3\,\gamma\text{-}FeOOH(s) + H^+ + e^- \rightarrow Fe_3O_4(s) + 2\,H_2O(l)}$, dont la courbe se situe entre (2) et (1) sur le diagramme E–pH. Deux étapes couplées rendent compte du rôle catalytique :

- oxydation de $\mathrm{H_2O_2}$ et réduction de Fe(III) :

$$\mathrm{6\,\gamma\text{-}FeOOH(s) + H_2O_2(aq) \rightarrow 2\,Fe_3O_4(s) + O_2(g) + 4\,H_2O(l)}$$

- réduction de $\mathrm{H_2O_2}$ et réoxydation de $\mathrm{Fe_3O_4}$ :

$$\mathrm{2\,Fe_3O_4(s) + H_2O_2(aq) + 2\,H_2O(l) \rightarrow 6\,\gamma\text{-}FeOOH(s)}$$

Bilan : $\mathrm{2\,H_2O_2 \rightarrow 2\,H_2O + O_2}$. $\gamma$-FeOOH, consommé puis régénéré, est un **catalyseur** de la dismutation.

### Q18
#### Solution
Montage à 3 électrodes piloté par un **potentiostat** :

- **électrode de travail** : ITO recouvert de $\gamma$-FeOOH (surface 1 cm²) — c'est là que se produit la réaction étudiée ;
- **électrode de référence** : électrode au calomel saturée (SCE), de potentiel fixe et stable ; aucun courant ne la traverse, elle sert de référence pour mesurer et imposer le potentiel de l'électrode de travail ;
- **contre-électrode** (fil de platine) : elle ferme le circuit ; le courant circule entre elle et l'électrode de travail.

Le potentiostat impose $E(\text{travail vs SCE})$ et mesure le courant $i$.

### Q19
#### Solution
En l'absence de $\mathrm{H_2O_2}$ (document 4b), les courbes $j(E)$ de l'électrode $\gamma$-FeOOH traduisent le couple (3) : à pH fixé, en balayant $E$, on observe une **vague redox** — courant cathodique (réduction $\gamma$-FeOOH → $\mathrm{Fe_3O_4}$) puis courant anodique (réoxydation) à potentiels plus élevés, avec une hystérésis entre balayages aller et retour (régime quasi stationnaire) ; le courant résiduel (entre 0 et $-7\cdot10^{-8}$ A·cm⁻²) est soustrait. En fonction du pH, la vague se **déplace vers les potentiels négatifs**, d'environ −59 mV par unité de pH (le couple (3) consomme 1 H⁺ pour 1 e⁻ : $E = E^{\circ}_3 - 0{,}059\,\mathrm{pH} + \ldots$). (Allure détaillée à lire sur le document 4b, image ; limite signalée dans la revue.)

### Q20
#### Solution
Allure de $j(E)$ pour l'oxydation de $\mathrm{H_2O_2}$ ($\mathrm{H_2O_2 \rightarrow O_2 + 2\,H^+ + 2\,e^-}$, n = 2) : à partir du potentiel d'abandon, le courant est d'abord quasi nul (cinétique lente), puis croît selon une branche de type **Tafel** ($\log j$ quasi linéaire en $E$) ; à potentiel suffisamment élevé, on atteint le **mur d'oxydation du solvant** ($\mathrm{2\,H_2O \rightarrow O_2 + 4\,H^+ + 4\,e^-}$) : le courant croît alors très fortement. Si $[\mathrm{H_2O_2}]$ augmente, la branche anodique est déplacée vers le haut (branches de Tafel parallèles, écart = $\log([\mathrm{H_2O_2}]_2/[\mathrm{H_2O_2}]_1)$ à $E$ fixé), ce qui traduit un **ordre 1** en $\mathrm{H_2O_2}$.

### Q21
#### Solution
À pH = 10,6 et $[\mathrm{H_2O_2}] = 1{,}0\cdot10^{-3}$ mol·L⁻¹, entre −0,4 V et +0,4 V/SCE : deux branches de Tafel en $\log|j|$ — une branche **cathodique** (réduction de $\mathrm{H_2O_2}$), décroissante avec $E$, et une branche **anodique** (oxydation), croissante — qui se **croisent au potentiel d'abandon** (courant net nul). On parle de **blocage cinétique** pour la dismutation car, au point de croisement, les deux densités de courant sont très faibles (forte surtension nécessaire de part et d'autre, loin des murs du solvant) : la dismutation, bien que thermodynamiquement spontanée (Q16), est très lente sur $\gamma$-FeOOH. (Tracé à reproduire à partir des documents 4c–4e, images ; allure décrite, limite signalée dans la revue.)

### Q22
#### Solution
À l'abandon (circuit ouvert), le courant total est nul : la somme des courants anodiques égale la somme des courants cathodiques. Avec une seule réaction d'oxydation et une seule de réduction, c'est exactement le **point de croisement des deux branches de Tafel** (théorie du potentiel mixte) : c'est le **potentiel d'abandon**. Cohérence documents 4a/4e : le potentiel d'abandon mesuré (4a, indépendant de $[\mathrm{H_2O_2}]$) doit égaler le croisement des droites de Tafel extrapolées (4e) pour pH = 10,6 et $[\mathrm{H_2O_2}] = 10^{-3}$ mol·L⁻¹, soit environ −0,10 V/SCE d'après le calcul de Nernst de Q14 ($E \approx 0{,}14$ V/ESH à pH 10,6, donc $0{,}14 - 0{,}24 = -0{,}10$ V/SCE). C'est à ce potentiel que se produit spontanément, mais lentement, la dismutation de $\mathrm{H_2O_2}$.

### Q23
#### Solution
Document 4g : à $[\mathrm{H_2O_2}]$ fixée, les branches de Tafel cathodiques à différents pH sont **parallèles** (même pente de Tafel) et simplement **décalées** d'environ −59 mV par unité de pH — exactement le déplacement nernstien du potentiel d'équilibre du couple (2). En traçant $j$ en fonction de la surtension $\eta = E - E_{\text{éq}}$, les courbes se superposent : l'étape cinétiquement déterminante (transfert du premier électron vers $\mathrm{H_2O_2}$) ne fait intervenir aucun proton, et sa loi de vitesse ne dépend pas du pH. L'affirmation des auteurs est donc cohérente avec les données : le pH ne fait que déplacer le potentiel d'équilibre, pas la cinétique.

### Q24
#### Solution
Document 4f : $j_{\text{dism}}$ est **proportionnel à** $[\mathrm{H_2O_2}]$ (droite passant par l'origine) :

$$\boxed{\text{ordre } 1 \text{ par rapport à } \mathrm{H_2O_2}}$$

La dismutation $\mathrm{2\,H_2O_2 \rightarrow 2\,H_2O + O_2}$ échange globalement 2 e⁻ pour 2 $\mathrm{H_2O_2}$ consommées, soit 1 e⁻ par $\mathrm{H_2O_2}$ : $j_{\text{dism}} = F\,k_s\,[\mathrm{H_2O_2}]$, d'où, pour une surface d'électrode $S = 1$ cm² :

$$\boxed{k_s = \frac{\text{pente de } j_{\mathrm{dism}} = f([\mathrm{H_2O_2}])}{F}}$$

(valeur numérique à lire sur le document 4f, image non OCRisée : méthode donnée, pente non lisible — limite signalée dans la revue.)

### Q25
#### Solution
Réaction d'ordre 1 :

$$t_{1/2} = \frac{\ln 2}{k} = \frac{\ln 2 \cdot V}{k_s\,S}$$

(valeur numérique liée à la pente du document 4f). Commentaire : le temps de demi-réaction est **long** (plusieurs heures) — la dismutation est lente à température ambiante, mais non nulle : au contact prolongé d'un acier inox, dont la couche superficielle de $\gamma$-FeOOH catalyse la réaction, $\mathrm{H_2O_2}$ se décompose lentement et oxyde la surface (corrosion). Il faut donc limiter les contacts prolongés $\mathrm{H_2O_2}$/acier inox, passiver la surface ou utiliser des inhibiteurs.

### Q26
#### Solution
Document 5 : en passant de HO–OH ($E_a = 195$ kJ·mol⁻¹, liaison 210 kJ·mol⁻¹) à des peroxydes organiques comme $\mathrm{CH_3O-OCH_3}$ ($E_a = 150$ kJ·mol⁻¹, liaison 170 kJ·mol⁻¹), l'énergie de la liaison O–O et l'enthalpie d'activation de la dissociation homolytique **diminuent**. Dans l'artémisinine, le pont peroxo est un peroxyde de dialkyle, dans un environnement organique encombré : la liaison O–O y est plus faible et sa rupture homolytique (→ radicaux alcoxyle $\mathrm{RO\cdot}$) plus facile que dans $\mathrm{H_2O_2}$. La vitesse de dismutation/décomposition du groupe peroxo est donc **accrue** par rapport à $\mathrm{H_2O_2}$ — ce qui fonde l'activité biologique de la molécule, par génération de radicaux.

## Partie III — Hémisynthèse de l'artémisinine

## III.1 — Du glucose à l'acide dihydroartémisinique

### Q27
#### Solution
D'après le document 6, l'hémisynthèse part d'une molécule produite dans la nature (l'acide artémisinique) qui comporte déjà une partie du squelette de la molécule cible. Avantages sur une synthèse totale : **peu d'étapes** (4 étapes depuis l'acide artémisinique, contre de nombreuses étapes en synthèse totale), donc **rendement global élevé**, **coût faible** et production industrielle (Sanofi) à partir de **glucose** (matière première renouvelable, fermentation par des levures génétiquement modifiées), avec moins de déchets et moins de réactifs coûteux.

### Q28
#### Solution
L'acide artémisinique est un **acide carboxylique** (pKa ≈ 4–5). Lors des étapes de purification (document 6) :

- à **pH acide (≈ 2–3 < pKa)** (lavage aqueux tamponné acide) : il est sous forme acide AH, non ionisée, peu hydrosoluble → il reste dans la **phase organique** (les impuretés ionisées ou basiques passent en phase aqueuse) ;
- à **pH basique (≈ 8–10 > pKa)** (extraction alcaline) : il est déprotoné en carboxylate $\mathrm{A^-}$, hydrosoluble → il passe dans la **phase aqueuse** (une réacidification permet ensuite de récupérer l'acide AH).

L'acide artémisinique se trouve donc **dans la phase organique** après lavage acide, et **dans la phase aqueuse** après extraction alcaline. (Détail des étapes du document 6, image ; principe donné, limite signalée dans la revue.)

### Q29
#### Solution
Un bon solvant d'extraction doit être : **non miscible** avec le solvant de la phase à traiter (deux phases bien séparées) ; **bien solubiliser le soluté visé** tout en laissant les impuretés dans l'autre phase (coefficient de partage favorable, extraction sélective) ; **volatile** (évaporation facile pour isoler le produit) ; **chimiquement inerte** vis-à-vis du soluté et des autres espèces ; peu toxique et peu coûteux.

### Q30
#### Solution
L'acide artémisinique possède **deux liaisons C=C** : une catalyse hétérogène (Ni, Pd, Pt…) n'est **pas sélective** — elle hydrogénerait les deux C=C, voire d'autres fonctions, sans aucun contrôle stéréochimique. Le complexe de ruthénium homogène associé au ligand chiral **(R)-dtbm-Segphos** (document 7a, rapport S/C substrat/catalyseur élevé) permet une hydrogénation **chimiosélective d'une seule liaison C=C et stéréosélective**, qui conduit au stéréoisomère voulu (le DHAA).

### Q31
#### Solution
Dans l'étape d'addition oxydante $\mathrm{L_nRu + H_2 \rightarrow L_{n-1}Ru(H)_2 + L}$ : le **ruthénium est oxydé** (son nombre d'oxydation augmente de +II) et les **deux atomes d'hydrogène sont réduits** ($\mathrm{H(0) \rightarrow 2\,H(-I)}$, ligands hydrure).

### Q32
#### Solution
Orbitales moléculaires de $\mathrm{H_2}$ : $\sigma(\mathrm{H-H})$ occupée et $\sigma^*(\mathrm{H-H})$ vacante. Le complexe de ruthénium, riche en électrons, possède une orbitale $d$ occupée qui **rétrodonne** vers $\sigma^*(\mathrm{H_2})$ (back-donation $d \rightarrow \sigma^*$), tandis que $\sigma(\mathrm{H_2})$ **donne** vers une orbitale vide du métal. Peupler $\sigma^*$ affaiblit la liaison H–H jusqu'à la rompre : la rupture de H–H résulte principalement de la rétrodonation vers $\sigma^*$.

### Q33
#### Solution
L'hydrogénation par un complexe portant un **ligand chiral** (Segphos) est stéréosélective : l'alcène se coordonne au ruthénium par une seule face (environnement chiral créé par le ligand) et le transfert des deux hydrures s'effectue de manière **syn** (du même côté de la C=C) → formation préférentielle d'un seul stéréoisomère (le DHAA de configuration voulue).

### Q34
#### Solution
Document 8 — alcène (a) : $\pi_{\mathrm{CC}} = -13{,}3$ eV, $\pi^*_{\mathrm{CC}} = +2{,}6$ eV ; alcène (b) : $\pi_{\mathrm{CC}} = -14{,}5$ eV, $\pi^*_{\mathrm{CC}} = -3{,}2$ eV ; $\mathrm{RuL_4^{2+}}$ : OM occupée (donneur) à $-12{,}3$ eV, OM vacante (accepteur) à $-17{,}6$ eV. Écarts énergétiques (recouvrements supposés analogues) :

- donation $\pi(a) \rightarrow \mathrm{Ru}$(vide) : $\Delta E = 4{,}3$ eV ; $\pi(b) \rightarrow \mathrm{Ru}$(vide) : $\Delta E = 3{,}1$ eV ;
- rétrodonation $\mathrm{Ru}$(occupée) $\rightarrow \pi^*(a)$ : $\Delta E = 14{,}9$ eV ; $\mathrm{Ru}$(occupée) $\rightarrow \pi^*(b)$ : $\Delta E = 9{,}1$ eV.

Les deux interactions sont **plus fortes pour (b)** (stabilisation $\sim 1/\Delta E$ à recouvrement égal) : le complexe se lie préférentiellement à la liaison C=C (b), dont la $\pi^*$ est abaissée par conjugaison avec le groupe carbonyle (meilleur accepteur). L'hypothèse « recouvrements analogues » revient à négliger les différences stériques ; elle est justifiée ici car c'est l'écart d'énergie sur $\pi^*$ (5,8 eV) qui domine. C'est la C=C (b) — la liaison conjuguée au carbonyle — qui est sélectivement coordinée puis hydrogénée, en accord avec la régiosélectivité observée. (Identification exacte des alcènes (a)/(b) sur la figure, image ; limite signalée dans la revue.)

## III.2 — De l'acide dihydroartémisinique (DHAA) à l'artémisinine

### Q35
#### Solution
Un anhydride d'acide est un **dérivé activé** : son carbonyle est plus électrophile et son groupe partant (un carboxylate, stabilisé par résonance) est meilleur que celui de l'acide. L'anhydride réagit avec l'alcool **rapidement, quasi irréversiblement, à froid**, tandis que l'acide carboxylique ne conduit à l'ester que par estérification de Fischer, lente et équilibrée, nécessitant une catalyse acide et du chauffage — et produisant de l'eau, dangereuse ici pour les espèces peroxydées.

### Q36
#### Solution
$\mathrm{K_2CO_3}$ est une **base faible** (pKa du couple $\mathrm{HCO_3^-/CO_3^{2-}} \approx 10{,}3$) : elle **déprotonne l'acide carboxylique** du DHAA (pKa ≈ 4–5) en carboxylate nucléophile, qui attaque le chloroformiate ; elle **piège le HCl** libéré ($\mathrm{KCl + CO_2 + H_2O}$), ce qui déplace l'équilibre. Conditions douces et anhydres, compatibles avec l'anhydride mixte formé.

### Q37
#### Solution
Schéma de Lewis du chloroformiate d'éthyle EtO–C(O)Cl : carbone carbonyle lié à Cl, à =O et à O–CH₂CH₃ (doublets non liants sur O et Cl) :

$$\mathrm{Cl - C(=O) - O - CH_2CH_3}$$

Mécanisme (addition-élimination) : le carboxylate du DHAA, $\mathrm{RCOO^-}$ (formé grâce à $\mathrm{K_2CO_3}$), attaque le carbone du carbonyle de EtO–C(O)Cl → **intermédiaire tétraédrique** → expulsion de $\mathrm{Cl^-}$ (meilleur groupe partant) → **anhydride mixte** :

$$\boxed{\mathrm{R{-}C(=O){-}O{-}C(=O){-}OEt + Cl^-}}$$

### Q38
#### Solution
Le lavage aqueux proposé élimine les **sels (KCl)**, l'excès de chloroformiate et de $\mathrm{K_2CO_3}$, ainsi que les impuretés hydrosolubles (DMF) ; l'anhydride mixte, peu hydrosoluble, reste en phase organique. Lavage bref et froid, car l'anhydride s'hydrolyse à l'eau (Q39).

### Q39
#### Solution
Hydrolyse de l'anhydride mixte :

$$\mathrm{R{-}C(=O){-}O{-}C(=O){-}OEt + H_2O \rightarrow R{-}COOH + HO{-}C(=O){-}OEt}$$

puis l'acide éthylcarbonique se décompose en éthanol et $\mathrm{CO_2}$ : $\mathrm{HO{-}C(=O){-}OEt \rightarrow EtOH + CO_2}$. Mécanisme (par analogie avec l'hydrolyse acide des esters) : attaque nucléophile de $\mathrm{H_2O}$ (ou $\mathrm{OH^-}$) sur le carbonyle, **intermédiaire tétraédrique**, expulsion de $^-\mathrm{O{-}C(=O){-}OEt}$ (stabilisé par résonance), transferts de protons → acide carboxylique + acide éthylcarbonique → éthanol + $\mathrm{CO_2}$.

### Q40
#### Solution
Le dioxygène fondamental $^3\mathrm{O_2}$ est un diradical peu réactif ; le **dioxygène singulet $^1O_2$** (généré par le photosensibilisateur TPP sous lumière, document 7a) est **électrophile** (orbitale $\pi^*$ basse et vacante). La liaison C=C de l'anhydride mixte, riche en électrons $\pi$ (**nucléophile**), attaque $^1\mathrm{O_2}$ : réaction **ene** — la liaison $\pi$ attaque un atome O de $^1\mathrm{O_2}$ pendant que l'autre atome O arrache un hydrogène allylique, avec déplacement de la double liaison → **hydroperoxyde allylique** (peroxyde linéaire $\mathrm{R-OOH}$) :

$$\mathrm{C=C + {^1O_2} \rightarrow C=C{-}C{-}OOH}$$

### Q41
#### Solution
Dans les trois dernières étapes du « mécanisme » de Hock (document 7b), les ions $\mathrm{H^+}$ jouent un rôle de **catalyseur acide** : (i) **protonation** de l'oxygène du hydroperoxyde, qui active le clivage hétérolytique de la liaison O–O (l'eau sert de groupe partant) et conduit à un **ion oxocarbénium** stabilisé par l'oxygène voisin ; (ii) **migration 1,2** d'une liaison C–C vers ce carbone (avec protonation éventuelle du carbonyle), qui forme le pont peroxo du cycle 1,2,4-trioxane ; (iii) **déprotonation** et **lactonisation** (l'acide carboxylique attaque le cation pour fermer la lactone), $\mathrm{H^+}$ étant régénéré en fin de séquence.

### Q42
#### Solution
Le schéma du document 7b ne représente que les **réactifs, les conditions et le produit** (flèches globales « → » avec les réactifs écrits au-dessus) : aucun intermédiaire, aucune flèche courbe décrivant le mouvement des électrons, aucune étape élémentaire. C'est un **schéma de transformation (bilan réactionnel)**, et non un mécanisme au sens strict : un mécanisme détaillerait chaque étape élémentaire (additions, départs, réarrangements) avec ses intermédiaires et ses états de transition.

## Bilan

- **Partie I (étude structurale)** : $[\alpha] = \alpha/(l\cdot c)$ avec c en g·100 mL⁻¹, unité ${}^{\circ}\!\cdot\!100\,\mathrm{mL}\cdot\mathrm{g}^{-1}\cdot\mathrm{dm}^{-1}$ ; chiralité (7 centres stéréogènes) → $[\alpha] \neq 0$ et $2^7 = 128$ stéréoisomères de configuration, descripteurs C3 = R et C12a = R (les deux carbones quaternaires du pont peroxo) ; $\mathrm{C_{15}}$ = 3 unités isoprène → sesquiterpène (n = 3, document 1) ; IR : $\nu(\mathrm{O-O}) \approx 860$ cm⁻¹ par le modèle de l'oscillateur harmonique, mais bande faible car $\Delta\mu \approx 0$ (les bandes fortes de la zone sont $\nu(\mathrm{C-O})$) ; RMN $^1$H : acétal O–CH–O à 5,86 ppm (s, 1H), CH₃–CH (d + dq), CH₃ sur C quaternaire (s, 3H) ; confirmation de structure par diffraction des rayons X.
- **Partie II (électrochimie du peroxyde)** : n.o.(O) = −I dans –O–O–, groupe à la fois oxydant et réducteur, liaison O–O fragile ; couples (1) $\mathrm{H_2O_2 + 2H^+ + 2e^- = 2H_2O}$ ($E^{\circ}_1 = 1{,}78$ V) et (2) $\mathrm{O_2 + 2H^+ + 2e^- = H_2O_2}$ ($E^{\circ}_2 = 0{,}695$ V), pente −59 mV/pH ; courbe (1) au-dessus de (2) → $\mathrm{H_2O_2}$ instable, $\Delta E^{\circ} = 1{,}085$ V, dismutation $\mathrm{2H_2O_2 \rightarrow 2H_2O + O_2}$ ; catalyse par $\gamma$-FeOOH via $\mathrm{Fe_3O_4}$ (couple (3) intermédiaire, deux équations couplées) ; montage à 3 électrodes + potentiostat (travail / référence SCE / contre-électrode) ; courbes de Tafel, potentiel d'abandon = croisement des branches (potentiel mixte, ≈ −0,10 V/SCE à pH 10,6), blocage cinétique de la dismutation ; ordre 1 en $\mathrm{H_2O_2}$, $j_{\text{dism}} = F\,k_s\,[\mathrm{H_2O_2}]$, $t_{1/2} = \ln 2/k$ ; l'environnement organique du peroxo affaiblit la liaison O–O (document 5) → décomposition facilitée par rapport à $\mathrm{H_2O_2}$.
- **Partie III (hémisynthèse)** : hémisynthèse (4 étapes depuis l'acide artémisinique obtenu par fermentation du glucose) bien plus avantageuse qu'une synthèse totale (rendement, coût, déchets) ; purification acido-basique de l'acide artémisinique (pKa ≈ 4–5 : forme acide en phase organique, carboxylate en phase aqueuse) ; hydrogénation chimio- et stéréosélective par Ru/(R)-dtbm-Segphos (addition oxydante de $\mathrm{H_2}$ : Ru oxydé, H réduit ; rupture de H–H par rétrodonation $d \rightarrow \sigma^*$ ; sélectivité expliquée par les écarts d'énergie des OM, document 8 : alcène à $\pi^*$ abaissée, conjugué au C=O) ; anhydride mixte formé avec le chloroformiate d'éthyle et $\mathrm{K_2CO_3}$ (base faible, piège HCl), hydrolysable en acide + éthanol + $\mathrm{CO_2}$ ; photooxydation par $^1\mathrm{O_2}$ (TPP) : réaction ene de la C=C (nucléophile) sur $^1\mathrm{O_2}$ (électrophile) → hydroperoxyde ; réarrangement de Hock catalysé par $\mathrm{H^+}$ (oxocarbénium, migration 1,2, lactonisation) ; le schéma du document 7b est un bilan, pas un mécanisme.
- **Limites** : les questions appuyées sur des figures non OCRisées (structure de l'artémisinine, spectres IR/RMN, diagramme E–pH, courbes de Tafel 4b–4g, schémas des documents 6–8) ont été traitées par la méthode, avec les réponses déductibles du texte ; les limites sont détaillées dans la revue.
