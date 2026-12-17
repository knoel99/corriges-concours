# Bac technologique STI2D — Bac STI2D ITEC 2023 - Métropole 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/00a7b6bc961cf4f8070a51bdc5af489a817f0fb9#diff-33bc6d5538d6827635d3282b753dd24e05bf2a6bc664803be9698cfc0e5258a6) |

## Présentation du sujet

**Nature de l'épreuve.** Épreuve écrite de l'enseignement de spécialité « Ingénierie, innovation et développement durable » (2I2D) du baccalauréat technologique STI2D, enseignement spécifique **Innovation technologique et éco-conception (ITEC)**, session 2023, Métropole (sujet 23-2D2IDITECME1 du mardi 21 mars 2023). Durée 4 h, calculatrice en mode examen autorisée. Deux parties indépendantes, rédigées sur des copies séparées ; tous les documents réponses (DR1 à DR6, DRS1 à DRS3) sont rendus, même vierges.

**Support.** Le vélodrome couvert Raymond Poulidor de Bonnac-la-Côte, près de Limoges : piste en béton de 250 m à virages relevés, puis dôme gonflable en double toile de 11 158 m², tenu par une surpression de 300 Pa que fournissent trois générateurs d'air chaud. Le fil conducteur est double : justifier les choix de conception (piste, structure, transmission) et maîtriser le confort et la sécurité d'usage (pression, condensation, évacuation, accessibilité).

**Découpage.**

- **Partie commune** (12 points, 2 h 30 indicatives, 20 questions) :
  - Partie 1 (Q1.1 à Q1.6) : analyse multicritère remblai ou ossature, piliers du développement durable, longueur de piste, vecteur vitesse, inclinaison des virages ;
  - Partie 2 (Q2.1 à Q2.3) : poids du dôme, résultante des forces de pression, perturbations du diagramme de contexte ;
  - Partie 3 (Q3.1 à Q3.5) : vitesse et débit des fuites, choix d'un générateur sur catalogue, fonctionnement d'un sas ;
  - Partie 4 (Q4.1 à Q4.3) : sondes Pt100, température de condensation (point de rosée), intérêt de plusieurs zones de mesure ;
  - Partie 5 (Q5.1 à Q5.3) : diagramme de blocs internes d'une roue déshydratante, algorigramme d'activation, marge de sécurité.
- **Partie spécifique ITEC** (8 points, 1 h 30 indicatives, 17 questions) :
  - Partie A (QA.1 à QA.6) : risque de contact de la pédale, frottement et cône de frottement, inclinaison du cycliste en virage ;
  - Partie B (QB.1 à QB.5) : sécurité des zones d'évacuation, comparaison de procédés, analyse de cycle de vie, coefficient de sécurité ;
  - Partie C (QC.1 à QC.6) : chaîne de puissance d'un monte-personne, réducteur, pignon-crémaillère, vérification d'une exigence.

**Notions du programme mobilisées.** Analyse multicritère pondérée ; trois piliers du développement durable ; trigonométrie dans le triangle rectangle ; mouvement circulaire et vecteur vitesse ; pression, poids et force de pression ; débit volumique ; lecture de documents SysML (diagramme de définition de blocs, diagramme de contexte, diagramme de blocs internes) ; capteur de température résistif ; lecture d'un tableau à double entrée ; algorigramme ; lois du frottement de Coulomb ; contrainte, limite d'élasticité et coefficient de sécurité ; analyse du cycle de vie ; chaîne de puissance et transmission de mouvement.

**Difficulté et gestion du temps.** Le sujet est accessible : beaucoup de calculs courts et de lectures de documents, peu de raisonnement long. La difficulté tient à la rigueur : unités (m³·s⁻¹ ou m³·h⁻¹, N·m⁻² ou MPa, tr/min ou rad·s⁻¹), bon choix de la surface (projetée ou réelle), bon sens de comparaison (sol plus froid que le point de rosée, contrainte inférieure à la limite). Compter environ 7 minutes par question dans la partie commune et 5 minutes dans la partie spécifique ; remplir les documents réponses au fur et à mesure.

**Questions à ne pas laisser passer.** Q1.1 à Q1.3, Q2.1, Q2.2, Q3.1 à Q3.3, Q4.1, Q4.2, Q5.2, QA.1, QA.3, QA.6, QB.4, QC.3 à QC.6 : calculs directs ou lectures simples.

**Limite de la source.** L'extraction texte du sujet ne contient ni les figures, ni les diagrammes SysML, ni plusieurs tableaux ; ils ont été lus sur les pages du PDF. Les lectures graphiques sont signalées comme telles.

## Partie commune — Partie 1 : le type de piste et les dimensions du vélodrome sont-ils justifiés ?

Cette partie valide la conception de la piste avant couverture : choix technologique par une grille de critères pondérés, puis vérification de la longueur au regard de la règle de la Fédération française de cyclisme (FFC) et de l'inclinaison au regard du DT2.

**Rappels de cours.**

- **Analyse multicritère pondérée** : chaque solution reçoit une note par critère ; le score est la somme des produits note × coefficient ; la solution retenue est celle du plus grand score, à condition qu'aucun critère éliminatoire ne soit violé.
- **Trois piliers du développement durable** : économique (coût, rentabilité), environnemental (ressources, émissions), social ou sociétal (santé, sécurité, cadre de vie, acceptabilité).
- **Trigonométrie** dans un triangle rectangle : sinus = côté opposé / hypoténuse, cosinus = côté adjacent / hypoténuse, tangente = côté opposé / côté adjacent.
- **Mouvement circulaire** : le vecteur vitesse d'un point est tangent à sa trajectoire, donc perpendiculaire au rayon ; sa norme se représente à l'échelle imposée.

### Q1.1

> [!INDICATION]
> Relisez le DT1 critère par critère : pour chacun, une seule des deux pistes est avantagée. Les notes déjà inscrites (prix, mise en œuvre) montrent la convention.

> [!INDICATION]
> Les avantages et inconvénients du DT1 portent sur le coût, le compactage, les espaces disponibles sous la piste, l'impact visuel et la quantité de béton. Calculez ensuite chaque total en pondérant par les coefficients.

#### Solution

Le DT1 indique que la piste **sur remblai** est plus économique et s'insère mieux dans le paysage, mais que sa mise en œuvre est rendue complexe par le compactage de la terre (tassements, fissures et affaissements si le remblai est mal compacté). La piste **sur ossature** libère des espaces sous la piste (vestiaires, sanitaires, stockage des vélos), mais son impact visuel gêne l'insertion dans l'environnement et le confort des riverains, et elle demande davantage de béton, matériau fortement émetteur de gaz à effet de serre.

DR1 complété (1 : solution avantageuse pour le critère ; 0 : solution désavantageuse) :

| Critères | Prix | Mise en œuvre | Vestiaires / stockage | Insertion dans le paysage | Bilan carbone | Total |
|---|---|---|---|---|---|---|
| Coefficient | 5 | 2 | 3 | 4 | 3 | 17 |
| Béton sur remblai | 1 | 0 | **0** | **1** | **1** | 1×5 + 0×2 + 0×3 + 1×4 + 1×3 = **12** |
| Béton sur ossature | 0 | 1 | **1** | **0** | **0** | 0×5 + 1×2 + 1×3 + 0×4 + 0×3 = **5** |

**La piste sur remblai totalise 12/17 contre 5/17 pour la piste sur ossature.** Elle l'emporte sur le prix (coefficient 5), l'insertion paysagère (4) et le bilan carbone (3), ce qui justifie son choix. Son point faible, le compactage, se maîtrise par une exécution soignée du remblai.

> [!METHODE]
> Dans une grille pondérée, vérifiez que la somme des coefficients vaut le total annoncé (ici 17) et rédigez la justification à partir des critères les plus lourds : c'est là que se joue la décision.

> [!PIEGE]
> Ne notez pas « à l'intuition » : la piste sur ossature n'est pas meilleure pour le bilan carbone parce qu'elle « utilise moins de terre » ; le DT1 dit au contraire qu'elle demande davantage de béton.

### Q1.2

> [!INDICATION]
> Rattachez chaque pilier à la question qu'il pose : combien cela coûte-t-il ? quel impact sur l'environnement ? quel effet sur les personnes et leur cadre de vie ?

#### Solution

- Pilier **économique** : le critère **prix** ;
- pilier **écologique** (environnemental) : le critère **bilan carbone** (quantité de béton mise en œuvre, émissions de gaz à effet de serre) ;
- pilier **sociétal** : le critère **insertion dans le paysage** (cadre de vie et confort des riverains).

> [!PIEGE]
> L'insertion paysagère n'est pas un critère « écologique » au sens du DT1 : le document la relie au confort de vie des riverains, c'est-à-dire au pilier sociétal.

### Q1.3

> [!INDICATION]
> Quelle distance parcourt-on en un demi-tour de la piste principale ? Le DT2 donne la longueur d'un tour complet.

#### Solution

Le DT2 donne une longueur de piste $L_g = 250$ m ; un demi-tour mesure donc 125 m. Pour parcourir $d = 1\,000$ m :

$$\begin{aligned}
N &= \frac{d}{L_g/2} \\
&= \frac{1\,000}{125}
\end{aligned}$$

$$\boxed{N = 8\ \text{demi-tours}}$$

**Le nombre de demi-tours est entier (8 demi-tours, soit 4 tours) : la longueur de 250 m respecte l'exigence de la Fédération française de cyclisme.**

> [!PIEGE]
> Diviser 1 000 m par 250 m donne un nombre de tours, pas de demi-tours.

### Q1.4

> [!INDICATION]
> Commencez par la longueur du vecteur à partir de l'échelle des vitesses.

> [!INDICATION]
> Dans un mouvement circulaire, quelle est la direction du vecteur vitesse par rapport au rayon ? Le sens se lit sur la flèche « Sens de parcours » du DR2.

#### Solution

Longueur du vecteur, avec l'échelle 1 cm pour 20 km·h⁻¹ :

$$\begin{aligned}
\ell &= \frac{85}{20} \\
&= 4{,}25\ \mathrm{cm}
\end{aligned}$$

Le mouvement étant circulaire de centre O, le vecteur $\overrightarrow{V}_{\text{cycliste/piste}}$ est **tangent à la trajectoire**, donc **perpendiculaire au rayon** [O, cycliste]. Tracé sur le DR2 :

- origine : le point « Cycliste », sur le cercle de rayon 27 m ;
- direction : perpendiculaire au rayon, qui est horizontal sur le DR2, donc **verticale** sur la feuille ;
- sens : celui de la flèche « Sens de parcours » (rotation dans le sens inverse des aiguilles d'une montre), donc **vers le haut de la feuille** ;
- longueur : **4,25 cm**.

```text
              ^
              |  V = 85 km/h (4,25 cm)
              |
   O +--------o Cycliste
     <- 27 m ->
```

> [!METHODE]
> Pour tracer ce vecteur vitesse, précisez son origine, sa direction, son sens et sa norme. Sur un document réponse, nommez le vecteur et rappelez l'échelle utilisée.

> [!PIEGE]
> Le vecteur vitesse n'est jamais dirigé vers le centre O : c'est la composante centripète de l'accélération qui l'est. Un vecteur tracé le long du rayon est faux, quelle que soit sa longueur.

### Q1.5

> [!INDICATION]
> Repérez sur la coupe du virage le triangle rectangle : quel côté mesure 7 m, quel côté mesure 4,5 m, et lequel est l'hypoténuse ?

> [!INDICATION]
> Choisissez la fonction trigonométrique qui relie le côté opposé à l'angle et l'hypoténuse, puis comparez aux deux angles limites du bloc « Piste » du DT2.

#### Solution

Dans la coupe du virage, la largeur de la piste (7 m) est l'hypoténuse du triangle rectangle et la hauteur du remblai (4,5 m) le côté opposé à l'angle $\alpha_p$ :

$$\begin{aligned}
\sin\alpha_p &= \frac{4{,}5}{7} \\
&\approx 0{,}643
\end{aligned}$$

$$\boxed{\alpha_p \approx 40{,}0^\circ}$$

Le DT2 impose une inclinaison comprise entre 39,39° (angle minimal) et 40,39° (angle maximal). **Avec 40,0°, l'inclinaison des virages est conforme.**

> [!PIEGE]
> La largeur de 7 m est mesurée **le long de la pente** : c'est l'hypoténuse, pas le côté horizontal. Utiliser la tangente donnerait un angle d'environ 32,7°, non conforme, et une conclusion fausse.

### Q1.6

> [!INDICATION]
> Reprenez les trois résultats de la partie (type de piste, longueur, inclinaison) et confrontez chacun à son critère ou à son exigence.

#### Solution

Les choix sont pertinents :

- le **type de piste** (béton sur remblai) est le meilleur compromis de l'analyse multicritère (12/17 contre 5/17) : moins cher, mieux intégré au paysage et moins émetteur de gaz à effet de serre ;
- la **longueur** de 250 m donne un nombre entier de demi-tours au kilomètre (8), comme l'exige la FFC ;
- l'**inclinaison** des virages (40,0°) est dans la plage imposée par le DT2, de 39,39° à 40,39°.

**Le type de piste et ses dimensions sont justifiés au regard des critères étudiés.**

> [!JURY]
> Une question « Conclure » attend une réponse explicite : rappeler les résultats chiffrés, les comparer aux exigences, puis trancher par oui ou par non sur la question posée dans le titre de la partie.

## Partie commune — Partie 2 : la pression intérieure est-elle suffisante pour soulever le dôme ?

On compare deux forces verticales : le poids de la toile et la poussée due à la surpression intérieure.

**Rappels de cours.**

- **Poids** : $P = m\,g$, en newtons, avec $m$ en kilogrammes et $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$. Une masse surfacique (kg·m⁻²) multipliée par une surface donne une masse.
- **Pression** : $p = F/S$, en pascals (1 Pa = 1 N·m⁻²). Sur le dôme soumis à une surpression uniforme, la résultante verticale des forces de pression vaut la surpression multipliée par la **surface projetée** sur un plan horizontal.

### Q2.1

> [!INDICATION]
> Cherchez dans le bloc « Dôme » du DT2 la masse surfacique et la surface, puis passez de la masse au poids.

#### Solution

Le DT2 donne une masse surfacique $\sigma = 2{,}17\ \mathrm{kg\cdot m^{-2}}$ et une surface $S = 11\,158\ \mathrm{m^2}$.

$$\begin{aligned}
m &= \sigma \times S \\
&= 2{,}17 \times 11\,158 \\
&\approx 24\,213\ \mathrm{kg}
\end{aligned}$$

$$\begin{aligned}
P_{\text{dôme}} &= m \times g \\
&= 24\,212{,}86 \times 9{,}81 \\
&\approx 237\,528\ \mathrm{N}
\end{aligned}$$

$$\boxed{P_{\text{dôme}} \approx 2{,}38 \times 10^{5}\ \mathrm{N}}$$

> [!PIEGE]
> La question demande un **poids** (une force, en newtons), pas une masse : s'arrêter à 24 213 kg ne répond pas.

### Q2.2

> [!INDICATION]
> Le DT3 donne la relation et la surface à utiliser : laquelle des deux surfaces du dôme intervient ?

> [!INDICATION]
> Pour conclure, comparez la force obtenue au poids calculé en Q2.1, par exemple en calculant leur rapport.

#### Solution

D'après le DT3, la résultante des forces de pression est verticale et vaut le produit de la pression relative intérieure $p = 300$ Pa par la surface du dôme projetée sur le plan horizontal, $S_p = 7\,200\ \mathrm{m^2}$ :

$$\begin{aligned}
F &= p \times S_p \\
&= 300 \times 7\,200
\end{aligned}$$

$$\boxed{F = 2{,}16 \times 10^{6}\ \mathrm{N}}$$

Comparaison avec le poids du dôme :

$$\begin{aligned}
\frac{F}{P_{\text{dôme}}} &\approx \frac{2{,}16 \times 10^{6}}{2{,}38 \times 10^{5}} \\
&\approx 9{,}1
\end{aligned}$$

**La force de pression vaut environ 9 fois le poids du dôme : les ventilateurs des générateurs peuvent soulever le dôme et le maintenir tendu en l'absence de perturbations extérieures**, avec une réserve importante pour compenser ces perturbations.

> [!PIEGE]
> Multiplier la pression par la surface de toile (11 158 m²) surestime la poussée : les forces de pression sont perpendiculaires à la toile et leurs composantes horizontales s'annulent. Seule la surface projetée donne la résultante verticale.

### Q2.3

> [!INDICATION]
> Dans le DT4, repérez les éléments reliés au bloc « Météo » et gardez ceux qui exercent un effort mécanique sur l'enveloppe.

#### Solution

Le bloc « Météo » du diagramme de contexte (DT4) regroupe la pression atmosphérique, le vent, la température extérieure, le soleil, la neige et la pluie. Deux perturbations qui exercent des efforts sur la toile et que la pression intérieure doit compenser :

- **le vent**, qui exerce sur l'enveloppe des efforts de pression et de dépression ;
- **la neige**, dont l'accumulation sur le dôme ajoute une charge verticale.

> [!METHODE]
> Un diagramme de contexte liste les éléments extérieurs qui interagissent avec le système, sans décrire ces interactions : c'est à vous d'expliquer en quoi chaque élément retenu agit sur le système.

## Partie commune — Partie 3 : comment sélectionner les générateurs d'air chaud ?

On dimensionne les générateurs : débit perdu par les fuites, débit total à fournir, choix sur catalogue, puis rôle des sas dans ce dimensionnement.

**Rappels de cours.**

- **Débit volumique** : $Q = V \times S$ (m³·s⁻¹), avec $V$ la vitesse moyenne d'écoulement et $S$ la section de passage. Une heure compte 3 600 s : pour passer des m³·s⁻¹ aux m³·h⁻¹, on multiplie la valeur numérique du débit par 3 600.
- La relation $V = \sqrt{2P/\rho_{\text{air}}}$, donnée par le sujet, traduit la conversion de la surpression en énergie cinétique de l'air qui s'échappe : plus la surpression est forte, plus l'air fuit vite.
- **Choix sur catalogue** : calculer le besoin, le répartir sur le nombre d'appareils imposé, puis retenir le plus petit modèle qui satisfait le besoin dans les conditions requises (ici 300 Pa).

### Q3.1

> [!INDICATION]
> Application directe de la relation donnée : attention à l'ordre des opérations (la racine porte sur tout le quotient).

#### Solution

$$\begin{aligned}
V &= \sqrt{\frac{2P}{\rho_{\text{air}}}} \\
&= \sqrt{\frac{2 \times 300}{1{,}25}} \\
&= \sqrt{480}
\end{aligned}$$

$$\boxed{V \approx 21{,}9\ \mathrm{m\cdot s^{-1}}}$$

soit environ 79 km·h⁻¹.

> [!JURY]
> Pour toute application numérique, la rédaction attendue enchaîne la relation littérale, le remplacement par les valeurs, puis le résultat avec son unité et un nombre de chiffres significatifs cohérent avec les données.

### Q3.2

> [!INDICATION]
> Utilisez la vitesse de Q3.1 et la surface équivalente des fuites, puis convertissez en pensant au nombre de secondes dans une heure.

#### Solution

$$\begin{aligned}
Q_{\text{fuites}} &= V \times S \\
&= \sqrt{480} \times 0{,}315 \\
&\approx 6{,}90\ \mathrm{m^3\cdot s^{-1}}
\end{aligned}$$

On conserve la valeur non arrondie pour la conversion en m³·h⁻¹, avec 3 600 s par heure.

$$\begin{aligned}
Q_{\text{fuites}} &= \sqrt{480} \times 0{,}315 \times 3\,600 \\
&\approx 24\,845\ \mathrm{m^3\cdot h^{-1}}
\end{aligned}$$

$$\boxed{Q_{\text{fuites}} \approx 2{,}48 \times 10^{4}\ \mathrm{m^3\cdot h^{-1}}}$$

> [!PIEGE]
> Pour passer des m³·s⁻¹ aux m³·h⁻¹, on **multiplie** par 3 600 (il s'écoule plus d'air en une heure qu'en une seconde). Diviser donne un débit absurde de 0,002 m³·h⁻¹.

### Q3.3

> [!INDICATION]
> Le débit de gonflage s'ajoute-t-il au débit des fuites ? Relisez la phrase « indépendamment des fuites ».

> [!INDICATION]
> Répartissez le débit total sur les trois générateurs, puis cherchez dans le DT5 le premier modèle dont le débit unitaire suffit.

#### Solution

Les générateurs doivent fournir le débit de gonflage et compenser les fuites :

$$\begin{aligned}
Q_{\text{total}} &\approx 60\,000 + 24\,845 \\
&= 84\,845\ \mathrm{m^3\cdot h^{-1}}
\end{aligned}$$

Répartition sur les trois générateurs :

$$\begin{aligned}
Q_{\text{unitaire}} &\approx \frac{84\,845}{3} \\
&\approx 28\,282\ \mathrm{m^3\cdot h^{-1}}
\end{aligned}$$

Tous les modèles du DT5 fonctionnent sous la pression relative requise de 300 Pa. Le PKE320K (21 800 m³·h⁻¹) est insuffisant ; le **PKE420K** (30 000 m³·h⁻¹) est le premier modèle suffisant ; le PKE550K (35 000 m³·h⁻¹) serait surdimensionné (16,48 kW absorbés au maximum contre 12,19 kW).

**Choix : trois générateurs PKE420K**, qui fournissent ensemble 90 000 m³·h⁻¹ pour un besoin de 84 845 m³·h⁻¹, soit une marge d'environ 6 %.

> [!METHODE]
> Justifier un choix sur catalogue, c'est montrer deux choses : le modèle retenu suffit, et le modèle immédiatement inférieur ne suffit pas. Le DT5 permet aussi de comparer les puissances électriques maximales. La consommation réelle dépend des conditions de fonctionnement.

> [!PIEGE]
> Comparer le débit total (84 845 m³·h⁻¹) au débit d'un seul générateur conduit à conclure qu'aucun modèle ne convient : le besoin se répartit sur trois appareils.

### Q3.4

> [!INDICATION]
> Pour chaque étape, regardez quelle porte est ouverte : le sas prend la pression du volume avec lequel il communique, et la garde quand il est refermé.

#### Solution

Les deux portes du sas ne sont jamais ouvertes en même temps (ouverture en différé). Niveaux de pression à indiquer dans le sas sur le DR3 :

| Étape | État des portes | Pression dans le sas |
|---|---|---|
| 2 — fermeture du sas technique | porte extérieure refermée, porte intérieure fermée | **pression extérieure** (« + ») : le sas, ouvert sur l'extérieur à l'étape 1, est resté à la pression atmosphérique |
| 3 — entrée dans le vélodrome | porte intérieure ouverte, porte extérieure fermée | **pression intérieure du dôme** (« + + + ») : le sas communique avec le dôme et se met à sa pression |
| 4 — fermeture du sas technique | les deux portes fermées | **pression intérieure du dôme** (« + + + ») : le sas refermé conserve la pression du dôme |

> [!PIEGE]
> Fermer la porte extérieure ne met pas le sas en surpression : aucun appareil ne le pressurise. Le changement de pression n'a lieu qu'à l'ouverture de la porte intérieure.

### Q3.5

> [!INDICATION]
> Imaginez le vélodrome sans sas : que se passerait-il, côté débit de fuite, à chaque ouverture de porte ? Comparez avec la capacité des générateurs choisis.

#### Solution

Les deux portes s'ouvrent en différé. L'échange d'air à chaque passage se limite ainsi au volume du sas et s'ajoute aux fuites permanentes modélisées par une ouverture de 0,315 m². Sans sas, une porte ouverte de 2 m² par exemple (valeur supposée, non donnée par le sujet) laisserait échapper à 300 Pa un débit de $21{,}9 \times 2 \approx 44\ \mathrm{m^3\cdot s^{-1}}$, soit environ 158 000 m³·h⁻¹, bien plus que les 90 000 m³·h⁻¹ des trois PKE420K. Si la porte restait ouverte, les générateurs ne pourraient plus maintenir les 300 Pa.

**Les sas limitent les pertes d'air lors des passages.** On peut ainsi retenir les trois PKE420K dimensionnés en Q3.3 sans avoir à compenser le débit d'une porte ouverte directement sur l'extérieur.

> [!METHODE]
> Un ordre de grandeur bâti sur une hypothèse annoncée (« pour une porte de 2 m² ») rend une conclusion qualitative beaucoup plus convaincante ; précisez toujours que la valeur est supposée.

## Partie commune — Partie 4 : comment évaluer le risque de condensation sur la piste ?

On exploite des mesures réelles : conversion d'une résistance en température, lecture du point de rosée, comparaison zone par zone.

**Rappels de cours.**

- **Sonde Pt100** : résistance de platine qui vaut 100 Ω à 0 °C et augmente d'environ 0,385 Ω par degré, d'où $R = 100 + 0{,}385\,\theta$, relation que le sujet inverse en $\theta = (R - 100)/0{,}385$.
- **Température de condensation** (point de rosée) : température à laquelle l'air, refroidi sans changer sa teneur en eau, devient saturé. Une surface plus froide que le point de rosée de l'air qui la touche se couvre de gouttelettes. Le point de rosée augmente avec la température de l'air et avec son humidité relative.

### Q4.1

> [!INDICATION]
> Appliquez la relation donnée aux résistances des zones 1 et 2. Contrôlez votre calcul sur une zone dont la température est déjà inscrite.

#### Solution

Avec $\theta = \dfrac{R - 100}{0{,}385}$ :

$$\begin{aligned}
\theta_1 &= \frac{102{,}7 - 100}{0{,}385} \\
&\approx 7{,}01\ ^\circ\mathrm{C}
\end{aligned}$$

$$\begin{aligned}
\theta_2 &= \frac{103{,}1 - 100}{0{,}385} \\
&\approx 8{,}05\ ^\circ\mathrm{C}
\end{aligned}$$

Ligne « Température sol » du DR4 complétée : **7,01 °C pour la zone 1** et **8,05 °C pour la zone 2** ; les valeurs données pour les zones 3 à 6 (7,01 ; 6,75 ; 7,01 ; 6,75 °C) se retrouvent par la même relation.

> [!PIEGE]
> À la calculatrice, taper 102,7 − 100 / 0,385 sans parenthèses donne 102,7 − 259,7 : il faut calculer la différence avant de diviser.

### Q4.2

> [!INDICATION]
> Le DT6 donne, pour chaque zone, la température et l'humidité relative de l'air ; le DT7 se lit à l'intersection de la ligne de température et de la colonne d'humidité.

> [!INDICATION]
> Il y a condensation quand le sol est plus froid que la température de condensation de l'air : comparez zone par zone.

#### Solution

Lecture du DT7 avec les mesures du DT6 :

- zone 1 : air à 20,2 °C, HR = 43 % : température de condensation **7,2 °C** ;
- zone 2 : air à 21 °C, HR = 42 % : température de condensation **7,6 °C**.

Il y a condensation lorsque la température du sol est inférieure à la température de condensation de l'air :

| | Zone 1 | Zone 2 | Zone 3 | Zone 4 | Zone 5 | Zone 6 |
|---|---|---|---|---|---|---|
| Température sol (°C) | 7,01 | 8,05 | 7,01 | 6,75 | 7,01 | 6,75 |
| Température de condensation (°C) | **7,2** | **7,6** | 7,4 | 7 | 7,4 | 7,2 |
| Condensation | **OUI** | **NON** | **OUI** | **OUI** | **OUI** | **OUI** |

> [!METHODE]
> Contrôlez votre lecture du tableau sur une valeur déjà fournie : la zone 3 (20,8 °C, 42 %) donne bien 7,4 °C. Pour une température absente du tableau (zone 4 à 20,3 °C), on interpole entre les deux lignes voisines.

### Q4.3

> [!INDICATION]
> Les six zones donnent-elles toutes la même conclusion ? Que se passerait-il si une seule sonde était installée, et où ?

#### Solution

Le risque n'est pas le même partout : la zone 2 reste sèche (sol à 8,05 °C pour une température de condensation de 7,6 °C) alors que les cinq autres zones condensent. La température et l'humidité de l'air, comme la température du sol, varient d'un endroit à l'autre du vélodrome (exposition au soleil ou au nord, proximité des entrées et des soufflages d'air). Une mesure unique, placée par exemple en zone 2, conclurait à tort à l'absence de condensation.

**Plusieurs zones de mesure sont donc nécessaires pour repérer les endroits où l'eau risque de se condenser sur la piste.** C'est en zone 6 que le sol est le plus froid par rapport au point de rosée local (6,75 − 7,2 = −0,45 °C). Le DR6 compare deux minima qui peuvent provenir de zones différentes.

## Partie commune — Partie 5 : comment éliminer le risque de condensation sur la piste ?

On étudie la solution retenue : une roue dessicante qui sèche une partie de l'air soufflé, pilotée par un algorigramme.

**Rappels de cours.**

- **Diagramme de blocs internes (ibd)** : il montre les blocs d'un système et les flux qui circulent entre leurs ports (matière, énergie, information). Repasser un flux, c'est suivre un trait de port en port, de la source à la destination.
- **Algorigramme** : un losange est un test, avec une sortie VRAI et une sortie FAUX ; les rectangles sont des actions.
- **Roue dessicante** : le matériau hygroscopique capte l'eau de l'air à traiter dans un secteur de la roue ; dans un autre secteur, de l'air chaud évapore cette eau et l'emporte vers l'extérieur ; la rotation lente de la roue enchaîne les deux phases.

### Q5.1

> [!INDICATION]
> Suivez dans le DT8 le trajet de l'air des étapes 1 et 2, puis celui des étapes 3 et 4, et retrouvez ces deux trajets sur le DR5 de port en port.

> [!INDICATION]
> Dans quel secteur la roue capte-t-elle l'humidité de l'air et dans quel secteur la restitue-t-elle ? Écartez les traits qui ne sont pas des flux d'air (électricité, gaz, commande, mécanique).

#### Solution

Le DR5 comporte deux circuits d'air qui traversent la roue dans deux secteurs différents (DT8) :

- **circuit de traitement** (étapes 1 et 2) : Air extérieur → Filtre → Roue déshydratante → Ventilateur2 → Dôme ;
- **circuit de régénération** (étapes 3 et 4) : Air extérieur → Réchauffeur (brûleur gaz) → Roue déshydratante → Ventilateur1 → Vers extérieur.

Repassage en deux couleurs :

| Couleur | Traits à repasser |
|---|---|
| **Air humide** (par exemple en bleu) | Air extérieur → Filtre → Roue (air extérieur avant séchage) ; Air extérieur → Réchauffeur → Roue (air extérieur chauffé, qui contient toujours son eau) ; Roue → Ventilateur1 → Vers extérieur (air chargé de l'humidité retirée à la roue) |
| **Air sec** (par exemple en rouge) | Roue → Ventilateur2 → Dôme |

Les liaisons électriques (Elec, variateurs), la ligne de gaz (Filtre à gaz → Régulateur de pression → Électrovanne → Électrovanne régulateur de débit → Réchauffeur), l'entraînement de la roue (Variateur → Moto-réducteur → Transmission poulie-courroie → Roue) et les sorties de la carte de contrôle ne sont pas des flux d'air : elles ne sont pas repassées.

> [!PIEGE]
> L'air chauffé par le réchauffeur n'est pas « sec » au sens de la question : son humidité relative baisse parce qu'il est chaud, mais il contient la même quantité d'eau que l'air extérieur, et il ressort chargé de l'eau de la roue.

### Q5.2

> [!INDICATION]
> Pour chaque cas, calculez d'abord « température minimale de condensation + 5 °C », puis évaluez le test du losange et suivez la branche correspondante.

#### Solution

La roue est **désactivée** si la température minimale du sol est supérieure à la température minimale de condensation augmentée de 5 °C (branche VRAI) ; elle est **activée** sinon (branche FAUX).

| | Cas 1 | Cas 2 | Cas 3 |
|---|---|---|---|
| Température_mini_sol | 14 °C | 14 °C | 10 °C |
| Température_mini_condensation + 5 °C | 20 °C | 13 °C | 13 °C |
| Test « sol > condensation + 5 °C » | FAUX | VRAI | FAUX |
| Activation de la roue déshydratante | **OUI** | **NON** | **OUI** |

> [!PIEGE]
> Ici, la branche VRAI mène à la **désactivation** : un test vrai ne veut pas dire « on active ». Lisez toujours l'action au bout de chaque branche.

### Q5.3

> [!INDICATION]
> Combien de temps faut-il pour que l'air sec remplace l'air du dôme ? Que se passerait-il si la roue ne démarrait qu'au moment où la condensation commence ?

> [!INDICATION]
> Appuyez-vous sur le cas 3 de Q5.2. Quelle décision prendrait l'automate avec une marge nulle ?

#### Solution

L'air du vélodrome n'est entièrement renouvelé qu'en 4 h environ. L'air sec soufflé abaisse donc progressivement la température de condensation. Attendre que le sol atteigne le point de rosée risquerait de laisser apparaître de l'eau sur la piste et de la rendre glissante. D'après le DTS2, le coefficient de frottement passe de 1 sur béton sec à 0,65 sur béton mouillé.

Dans le cas 3, la température minimale du sol (10 °C) dépasse de 2 °C la température minimale de condensation (8 °C). Sans marge, la roue resterait arrêtée. Avec la marge de 5 °C, elle démarre déjà. Ces deux minima ne suffisent pas à savoir si chaque zone est sèche.

Compte tenu du délai de renouvellement de l'air, **la marge de 5 °C permet d'anticiper le risque de condensation**, au prix d'un fonctionnement plus fréquent de la roue. Sans connaître l'évolution des températures et de l'humidité pendant ces 4 h, on ne peut pas garantir que 5 °C suffisent dans tous les cas.

> [!METHODE]
> Une marge de sécurité dans une commande se justifie par le **temps de réponse** du système commandé et par les **incertitudes** de mesure ; une bonne conclusion cite aussi son coût (ici, l'énergie consommée).

## Partie spécifique ITEC — Partie A : pourquoi relever les virages ?

On vérifie qu'un cycliste peut faire du « sur-place » dans la pente (pas de contact de la pédale, pas de glissement), puis on montre l'intérêt mécanique des virages relevés.

**Rappels de cours.**

- **Lois de Coulomb** : au contact de deux solides, l'action de contact $\overrightarrow{R}$ a une composante normale $N$ et une composante tangentielle $T$. Pour que l'adhérence soit possible, leurs intensités doivent vérifier $T \le f\,N$, où $f$ est le coefficient de frottement. L'égalité correspond à la limite d'adhérence.
- **Angle et cône de frottement** : $\tan\varphi = f$. Le cône de frottement a pour sommet le point de contact, pour axe la normale au contact et pour demi-angle $\varphi$ : la réaction nécessaire à l'équilibre doit se trouver dans le cône, frontière comprise.
- **Solide soumis à deux forces** : à l'équilibre, elles sont directement opposées (même droite d'action, même norme, sens contraires).
- **Inclinaison en virage** : pour un cycliste en virage à la vitesse $V_e$ sur un rayon $r$, la résultante du poids et de l'effet centrifuge fait avec la verticale l'angle $P$ tel que $\tan P = V_e^2/(g\,r)$ ; le cycliste s'aligne sur cette direction.

### QA.1

> [!INDICATION]
> Le tableau du DTS1 donne directement les deux encombrements ; vérifiez s'ils dépendent de la taille du vélo.

#### Solution

Le DTS1 donne, pour toutes les tailles de vélo :

$$\boxed{\mathrm{Lgp}_y = 135\ \mathrm{mm}}$$

$$\boxed{\mathrm{Lgp}_z = 175\ \mathrm{mm}}$$

Report sur le DRS1 : $\mathrm{Lgp}_y$ est la cote **horizontale** de 135 mm entre le point A (contact du pneu avec la piste) et le point B (extrémité basse et extérieure de la pédale en position basse) ; $\mathrm{Lgp}_z$ est la cote **verticale** de 175 mm entre l'horizontale passant par A et le point B.

### QA.2

> [!INDICATION]
> La droite limite passe par A et B : les deux cotes de QA.1 sont les côtés d'un triangle rectangle dont elle est l'hypoténuse.

> [!INDICATION]
> Une fois $\beta$ obtenu, imaginez la surface de la piste issue de A avec la pente $\alpha_P$ : passe-t-elle au-dessus ou au-dessous du point B ?

#### Solution

La droite limite de contact passe par A et B ; dans le triangle rectangle de côtés $\mathrm{Lgp}_y$ (horizontal) et $\mathrm{Lgp}_z$ (vertical) :

$$\begin{aligned}
\tan\beta &= \frac{\mathrm{Lgp}_z}{\mathrm{Lgp}_y} \\
&= \frac{175}{135} \\
&\approx 1{,}296
\end{aligned}$$

$$\boxed{\beta \approx 52{,}4^\circ}$$

La surface de la piste part de A avec la pente $\alpha_P = 40{,}39^\circ$. Comme $\beta$ est supérieur à $\alpha_P$, le point B, situé sur la droite limite, est **au-dessus** de la surface de la piste : **la pédale en position basse ne touche pas la piste**, avec une marge angulaire d'environ 12° (52,4° − 40,39°).

> [!PIEGE]
> Le premier contact se produit dès que l'inclinaison de la piste atteint l'angle de la droite limite. Un petit croquis (A, B, la piste) évite d'inverser la comparaison.

### QA.3

> [!INDICATION]
> Choisissez la bonne ligne du DTS2 (pneu en élastomère, piste en béton, état de surface du vélodrome couvert), puis utilisez la définition de l'angle de frottement.

#### Solution

Le DTS2 donne, pour un élastomère sur béton sec, $f = 1$.

$$\begin{aligned}
\varphi &= \arctan f \\
&= \arctan 1
\end{aligned}$$

$$\boxed{\varphi = 45^\circ}$$

Sur béton mouillé, $f = 0{,}65$ donnerait $\varphi \approx 33^\circ$.

> [!METHODE]
> Calculatrice en mode degrés : $\arctan(1) = 45^\circ$. En mode radians, on lirait 0,785, valeur juste mais inexploitable pour un tracé en degrés.

### QA.4

> [!INDICATION]
> Le cône de frottement s'articule autour de la normale à la piste au point de contact (droite en pointillés du DRS2), avec le demi-angle trouvé en QA.3.

> [!INDICATION]
> En sur-place, le cycliste est immobile : quelles actions mécaniques s'exercent sur l'ensemble cycliste et vélo ? Qu'en déduire sur la direction de l'action de la piste ?

#### Solution

Tracé sur le DRS2 : le cône de frottement a pour sommet le point de contact du pneu, pour axe la **normale à la piste** (droite en pointillés, inclinée de 40,39° par rapport à la verticale, vers l'intérieur du virage) et pour demi-angle au sommet $\varphi = 45^\circ$. Ses deux génératrices sont tracées à 45° de part et d'autre de la normale :

| Droite issue du point de contact | Angle avec la verticale |
|---|---|
| Génératrice côté haut de pente | 45° − 40,39° = 4,61°, de l'autre côté de la verticale par rapport à la normale |
| Verticale (axe vertical du DRS2) | 0° |
| Normale à la piste, axe du cône | 40,39° vers l'intérieur du virage |
| Génératrice côté intérieur du virage | 40,39° + 45° = 85,39°, soit 4,61° au-dessus de l'horizontale |

En « sur-place », le cycliste est immobile : l'ensemble cycliste et vélo n'est soumis qu'à son poids et à l'action de la piste, qui sont donc directement opposés. L'action de la piste $\overrightarrow{R}$ est **verticale**. Elle fait avec la normale un angle égal à $\alpha_P = 40{,}39^\circ$, inférieur à $\varphi = 45^\circ$ : $\overrightarrow{R}$ est **à l'intérieur du cône de frottement**.

**L'équilibre est possible : le pneu ne glisse pas et le cycliste peut faire du sur-place**, avec une faible marge (4,6°). Sur piste mouillée, l'angle de frottement (environ 33°) devient inférieur à 40,39° : $\overrightarrow{R}$ sortirait du cône et le vélo glisserait.

> [!METHODE]
> Pour un solide en équilibre sur un plan incliné d'un angle $\alpha$ sous l'effet de son poids et de la réaction du plan, cette réaction est verticale. L'adhérence est possible si $\alpha \le \varphi$.

> [!PIEGE]
> L'axe du cône est la **normale à la piste**, pas la verticale. Un cône centré sur la verticale contiendrait toujours $\overrightarrow{R}$ et ne prouverait rien.

### QA.5

> [!INDICATION]
> D'après la relation donnée après la question, comment l'angle d'inclinaison $P$ évolue-t-il quand la vitesse augmente ?

> [!INDICATION]
> Mesurez l'inclinaison de chaque silhouette par rapport à la verticale (pointillés verticaux), et non par rapport à la piste.

#### Solution

D'après la relation $\tan P = \dfrac{V_e^2}{g\,r}$, l'inclinaison du cycliste par rapport à la verticale augmente avec la vitesse :

- **position 3** : le cycliste est le plus penché vers l'intérieur du virage (au-delà de la perpendiculaire à la piste) : **vitesse la plus grande** ;
- **position 2** : le cycliste est le plus proche de la verticale : **vitesse la plus petite** ;
- position 1 : le cycliste est sensiblement perpendiculaire à la piste : vitesse intermédiaire.

### QA.6

> [!INDICATION]
> Que vaut la tangente de 45° ? La relation se simplifie alors beaucoup ; pensez à la conversion des m·s⁻¹ en km·h⁻¹.

> [!INDICATION]
> Pour l'intérêt des virages relevés, comparez la position de l'axe du cône de frottement sur une piste plate et sur une piste inclinée de 40,39°.

#### Solution

Pour $P = 45^\circ$, $\tan P = 1$, donc $V_e^2 = g\,r$ :

$$\begin{aligned}
V_e &= \sqrt{g\,r} \\
&= \sqrt{9{,}81 \times 19} \\
&\approx 13{,}65\ \mathrm{m\cdot s^{-1}}
\end{aligned}$$

$$\begin{aligned}
V_e &\approx 13{,}65 \times 3{,}6 \\
&\approx 49{,}1\ \mathrm{km\cdot h^{-1}}
\end{aligned}$$

$$\boxed{V_e \approx 49\ \mathrm{km\cdot h^{-1}}}$$

**Intérêt de relever les virages.** Sur un virage plat, la normale est verticale : l'action de la piste, alignée avec le cycliste, reste dans le cône de frottement tant que l'inclinaison ne dépasse pas 45°, soit une vitesse limite d'environ 49 km·h⁻¹. Incliner la piste de 40,39° incline d'autant l'axe du cône. Ses bords se situent alors à −4,6° et 85,4° par rapport à la verticale, les angles étant comptés positivement vers l'intérieur du virage. À titre d'exemple, pour 85 km·h⁻¹ (23,6 m·s⁻¹) et le rayon de 19 m de cette partie, on obtient

$$\begin{aligned}
\tan P &\approx \frac{23{,}6^2}{9{,}81 \times 19} \\
&\approx 2{,}99
\end{aligned}$$

soit $P \approx 71{,}5^\circ$, qui ne s'écarte de la normale à la piste que de 71,5° − 40,39° ≈ 31°, moins que 45° : pas de glissement.

**Relever les virages permet de les prendre à grande vitesse sans déraper, tout en autorisant l'arrêt en sur-place dans la pente**. La réaction normale de la piste est inclinée vers l'intérieur du virage. Elle fournit ainsi une partie de l'effort nécessaire pour tourner.

> [!PIEGE]
> Le rayon de la partie A (19 m, piste « allongée ») diffère de celui du DT2 (27 m) : chaque partie se traite avec ses propres données, et la question impose ici r = 19 m.

## Partie spécifique ITEC — Partie B : la solution utilisée pour soutenir la couverture est-elle optimale ?

On compare deux technologies de supports rigides (acier mécano-soudé, bois lamellé-collé) selon trois études : fabrication, environnement, résistance. La conclusion est un arbitrage entre critères.

**Rappels de cours.**

- **Contrainte de von Mises** : contrainte équivalente calculée par le logiciel de simulation en chaque point ; on la compare à la **limite d'élasticité** $R_e$ du matériau.
- **Coefficient de sécurité** : $s = R_e/\sigma_{max}$. La pièce reste dans le domaine élastique si $s > 1$ ; plus $s$ est grand, plus la réserve est grande (et plus la pièce est, en général, surdimensionnée). 1 MPa = 10⁶ N·m⁻².
- **Analyse du cycle de vie** : impacts évalués à chaque étape (production, construction, utilisation, fin de vie) et rapportés à une même unité de référence, ici 1 m³ de matériau.

### QB.1

> [!INDICATION]
> Que devient une structure gonflable quand la pression intérieure n'est plus maintenue ? Pensez aux personnes présentes sous la toile et aux sorties.

#### Solution

En cas de défaillance du système de pressurisation (panne des générateurs, coupure du secteur), la pression intérieure chute et l'enveloppe s'affaisse sur la piste et les tribunes. Risques pour les spectateurs :

- **être recouverts par la toile** (environ 24 t de toile au total, d'après Q2.1) : gêne respiratoire, risque d'asphyxie, blessures, perte de repères ;
- **ne plus pouvoir évacuer** : les issues de secours peuvent être obstruées par l'enveloppe ;
- **mouvements de panique et bousculades** pendant l'évacuation.

Le DTS3 prévoit une zone blanche de 30 m² par unité de passage. Les supports rigides maintiennent les issues accessibles et limitent ainsi le risque de panique pendant l'évacuation.

### QB.2

> [!INDICATION]
> Comparez les deux lignes du DTS6 colonne par colonne, en vous demandant quels critères comptent pour une petite série de supports qui doivent être réglables.

#### Solution

Comparaison du DTS6 :

| Critère | Mécano-soudure (acier) | Lamellé-collé (bois) |
|---|---|---|
| Série | du prototype à la grande série | unitaire ou petite série |
| Précision du procédé | faible | moyenne |
| Mise en œuvre | outillage propre au métier | outillage propre au métier et réalisation d'une matrice |
| Délai de réalisation | court, sans outillage spécifique | allongé par la matrice à réaliser |
| Coût | faible | élevé si la série n'est pas adaptée |
| Réglage | **possible** | **impossible** |

**La structure mécano-soudée est la solution optimale pour cette première étude** : coût faible, délai court, aucun outillage spécifique pour une petite série de supports, et surtout **réglage angulaire possible**, indispensable pour adapter chaque support à la position et à l'écartement de sa zone blanche. Le lamellé-collé n'a l'avantage que sur la précision, critère secondaire pour ces supports.

### QB.3

> [!INDICATION]
> Dans chaque graphique, la barre « Total cycle de vie » est la première de chaque groupe (voir le sens de lecture) : c'est elle qu'on compare d'un matériau à l'autre.

> [!INDICATION]
> Calculez des rapports acier/bois pour chaque indicateur, et repérez l'étape qui pèse le plus pour chaque matériau ; observez le signe de l'étape de production du bois.

#### Solution

Valeurs « total cycle de vie » pour 1 m³ de matériau (DTS7 et DTS8) :

| Indicateur | Acier S235 | Bois résineux (Douglas) | Rapport acier / bois |
|---|---|---|---|
| Réchauffement climatique (kg CO2 eq.) | 3,85 × 10³ | 70,1 | ≈ 55 |
| Pollution de l'air (m³) | 3,93 × 10⁵ | 2,06 × 10⁴ | ≈ 19 |
| Pollution de l'eau (m³) | 1,06 × 10³ | 79,1 | ≈ 13 |
| Utilisation nette d'eau douce (m³) | 6,90 × 10⁴ | 0,76 | ≈ 9 × 10⁴ |

Pour l'acier, l'étape de production domine (3,05 × 10³ kg CO2 eq. et 6,82 × 10⁴ m³ d'eau douce). Pour le bois, l'étape de production a un bilan carbone **négatif** (−695 kg CO2 eq.) grâce au carbone stocké par l'arbre pendant sa croissance, puis restitué en fin de vie (736 kg CO2 eq.).

**Pour 1 m³ de matériau, la solution bois est préférable sur les quatre indicateurs.** Pour comparer les structures complètes, il faudrait connaître les volumes de bois et d'acier mis en œuvre. Le rapport des limites d'élasticité ne donne pas le rapport de ces volumes.

> [!METHODE]
> Pour lire une ACV, comparez la somme des étapes au total affiché. Pour l'acier, les valeurs arrondies donnent 353 + 0 + 454 + 3 050 = 3 857 kg CO2 eq., soit un résultat proche des 3 850 kg CO2 eq. lus sur le DTS7. Interrogez ensuite l'unité de référence : comparer des m³ n'est pas comparer des supports de même résistance.

> [!PIEGE]
> La valeur négative du bois en production n'est pas une erreur de lecture : elle traduit le stockage de carbone par la forêt. Ne la transformez pas en valeur positive.

### QB.4

> [!INDICATION]
> La contrainte maximale est la valeur haute de chaque échelle de couleurs ; la limite d'élasticité est indiquée sous chaque légende. Ramenez tout en MPa.

> [!INDICATION]
> Formez pour chaque matériau le rapport entre la limite d'élasticité et la contrainte maximale.

#### Solution

Lecture des maxima des légendes du DTS10 :

- acier : contrainte de von Mises maximale $\sigma_{max} = 1{,}872 \times 10^{8}\ \mathrm{N\cdot m^{-2}}$, soit 187,2 MPa, pour une limite d'élasticité de 235 MPa ($2{,}350 \times 10^{8}\ \mathrm{N\cdot m^{-2}}$) ;
- bois : $\sigma_{max} = 4{,}65 \times 10^{6}\ \mathrm{N\cdot m^{-2}}$, soit 4,65 MPa, pour une limite d'élasticité de 24 MPa.

Coefficients de sécurité $s = R_e / \sigma_{max}$ :

$$\begin{aligned}
s_{\text{acier}} &= \frac{235}{187{,}2} \\
&\approx 1{,}26
\end{aligned}$$

$$\begin{aligned}
s_{\text{bois}} &= \frac{24}{4{,}65} \\
&\approx 5{,}16
\end{aligned}$$

Les deux coefficients sont supérieurs à 1 : les deux structures restent dans leur domaine élastique sous la charge simulée. **La structure bois présente le coefficient de sécurité le plus élevé (environ 5,2 contre 1,3) : elle est la plus optimale au regard de cette troisième étude**, la réserve de l'acier n'étant que de 26 %.

> [!PIEGE]
> Le coefficient de sécurité est $R_e/\sigma_{max}$. Le rapport inverse, voisin de 0,80 pour l'acier, signifie que la contrainte atteint environ 80 % de la limite d'élasticité. Dépasser cette limite indiquerait un risque de déformation permanente, sans impliquer nécessairement une rupture.

### QB.5

> [!INDICATION]
> Récapitulez la solution favorable de chaque étude, puis demandez-vous si l'une des exigences est éliminatoire pour l'une des deux technologies.

#### Solution

| Étude | Critère | Solution favorable |
|---|---|---|
| 1 (DTS6) | fabrication, coût, délai, réglage | acier mécano-soudé |
| 2 (DTS7, DTS8) | impact environnemental par m³ | bois lamellé-collé |
| 3 (DTS10) | coefficient de sécurité | bois (l'acier résiste aussi, s ≈ 1,26) |

Le bois l'emporte sur deux études sur trois, mais le **réglage angulaire** de chaque support, nécessaire pour adapter sa position à la zone blanche, est impossible avec la solution en lamellé-collé étudiée. La réalisation d'une matrice allonge le délai et le coût peut être élevé si la série est mal adaptée. L'acier mécano-soudé satisfait ce besoin, coûte peu, se réalise vite et résiste aux efforts (coefficient de sécurité supérieur à 1).

**Le choix de l'acier mécano-soudé se justifie par le réglage, le coût et le délai de fabrication.** Son impact environnemental par m³ reste plus élevé que celui du bois, même avec les sources recyclées et renouvelables prises en compte dans le DTS7.

> [!METHODE]
> Un choix de conception ne se décide pas « à la majorité des études » : une exigence fonctionnelle non satisfaite (ici le réglage) élimine une solution, quels que soient ses autres atouts.

## Partie spécifique ITEC — Partie C : le monte-personne répond-il aux exigences du cahier des charges ?

On remonte la chaîne de puissance du monte-personne pour calculer sa vitesse de déplacement et la comparer à l'exigence de 0,1 m·s⁻¹.

**Rappels de cours.**

- **Chaîne de puissance** : alimenter, distribuer (contacteur, variateur), convertir (moteur), transmettre ; le réducteur **adapte** la vitesse et le couple.
- **Vitesse angulaire** : $\omega = 2\pi N/60$, avec $N$ en tr/min et $\omega$ en rad·s⁻¹. Un réducteur de rapport $k$ donne $N_s = k\,N_e$.
- **Engrenages** : pas $p = \pi\,m$, diamètre primitif $D_p = m\,Z$. Pour un pignon-crémaillère, la vitesse de translation vaut $V = \omega\,r$, avec $r = D_p/2$ le rayon primitif.

### QC.1

> [!INDICATION]
> Observez la figure de la rampe : comment se déplace le monte-personne entre le niveau du sas et le niveau du vélodrome ?

> [!INDICATION]
> Pour justifier le pignon-crémaillère, pensez à la transformation de mouvement réalisée, au mode de transmission de l'effort (adhérence ou obstacle) et à la longueur de la course.

#### Solution

Le monte-personne se déplace le long de la rampe, guidé par le guide haut et le guide bas, selon une droite inclinée de $\alpha = 7{,}44^\circ$ sur l'horizontale : son mouvement par rapport au sol est une **translation rectiligne**.

Le système **pignon-crémaillère** est adapté :

- il **transforme** la rotation du moto-réducteur en translation ;
- il transmet l'effort **par obstacle** (engrènement des dents), ce qui évite le patinage en montée ;
- il permet une **grande course** le long de la rampe, dont la longueur vaut $\sqrt{11{,}1^2 + 1{,}450^2} \approx 11{,}2\ \mathrm{m}$ ;
- il assure un positionnement précis aux deux niveaux (sas et vélodrome), avec une solution simple et robuste : le pignon motorisé est embarqué sur le monte-personne et la crémaillère est fixée au guide.

> [!PIEGE]
> « Translation » ne suffit pas toujours : précisez **rectiligne** (le monte-personne suit une droite), par opposition à une translation circulaire.

### QC.2

> [!INDICATION]
> Suivez l'énergie de gauche à droite dans le DRS3 et associez à chaque bloc le verbe qui décrit ce qu'il fait de l'énergie ; chaque terme proposé sert une fois.

> [!INDICATION]
> Pour la nature des mouvements, regardez à quels liens pointent les deux cadres « Nature du mouvement » : un lien en sortie de moteur, un lien en sortie de pignon-crémaillère.

#### Solution

DRS3 complété :

| Bloc | Fonction |
|---|---|
| Disjoncteur sectionneur | Protéger (donné) |
| Contacteur | **Distribuer** : établit ou coupe l'alimentation du moteur |
| Moteur monophasé (230 V, 0,55 kW, 1 370 tr·min⁻¹) | **Convertir** : énergie électrique en énergie mécanique de rotation |
| Réducteur (rapport 0,019) | **Adapter** : réduit la vitesse de rotation et augmente le couple |
| Pignon-crémaillère | **Transmettre** : transmet l'énergie mécanique au monte-personne en transformant la rotation en translation |

Nature des mouvements :

- entre le moteur et le réducteur : **rotation** continue ;
- en sortie du pignon-crémaillère (déplacement du porte-personne) : **translation** rectiligne.

> [!METHODE]
> Les blocs « distribuer » et « convertir » se reconnaissent à leurs entrées et sorties : un contacteur a de l'énergie électrique en entrée et en sortie (il établit ou coupe le circuit), un moteur a de l'électricité en entrée et un mouvement en sortie.

### QC.3

> [!INDICATION]
> Appliquez le rapport du réducteur à la vitesse du moteur, puis convertissez des tr/min en rad·s⁻¹.

#### Solution

$$\begin{aligned}
N_s &= 0{,}019 \times N_{\text{moteur}} \\
&= 0{,}019 \times 1\,370 \\
&\approx 26{,}03\ \text{tr/min}
\end{aligned}$$

$$\begin{aligned}
\omega_s &= \frac{2\pi N_s}{60} \\
&= \frac{2\pi \times 26{,}03}{60}
\end{aligned}$$

$$\boxed{\omega_s \approx 2{,}73\ \mathrm{rad\cdot s^{-1}}}$$

> [!PIEGE]
> Un rapport de réduction inférieur à 1 se **multiplie** par la vitesse d'entrée : diviser 1 370 par 0,019 donnerait 72 105 tr/min, valeur absurde pour la sortie d'un réducteur.

### QC.4

> [!INDICATION]
> Le DTS9 relie le pas au module, puis le module au diamètre primitif ; le rayon est la moitié du diamètre.

#### Solution

D'après le DTS9, le pas vaut $p = \pi\,m$ et le diamètre primitif $D_p = m\,Z$ :

$$\begin{aligned}
m &= \frac{p}{\pi} \\
&= \frac{12}{\pi} \\
&\approx 3{,}82\ \mathrm{mm}
\end{aligned}$$

$$\begin{aligned}
D_p &= m \times Z_{\text{pignon}} \\
&= \frac{12}{\pi} \times 15 \\
&\approx 57{,}3\ \mathrm{mm}
\end{aligned}$$

$$\begin{aligned}
r_{\text{pignon}} &= \frac{D_p}{2} \\
&\approx 28{,}65\ \mathrm{mm}
\end{aligned}$$

$$\boxed{r_{\text{pignon}} \approx 28{,}6\ \mathrm{mm}}$$

> [!METHODE]
> Gardez la valeur exacte $m = 12/\pi$ jusqu'au bout du calcul : arrondir le module à 3,8 mm décale le rayon et la vitesse de QC.5.

### QC.5

> [!INDICATION]
> Le cercle primitif du pignon roule sans glisser sur la ligne de référence de la crémaillère. Quelle relation lie la vitesse de translation de l'axe au rayon et à la vitesse angulaire ?

> [!INDICATION]
> Mettez le rayon en mètres avant le calcul, puis contrôlez le résultat avec l'avance du pignon en un tour (nombre de dents multiplié par le pas).

#### Solution

Le cercle primitif du pignon roule sans glisser sur la ligne de référence de la crémaillère fixe. En un tour, l'axe du pignon, solidaire du monte-personne, avance de $2\pi r_{\text{pignon}}$. Il avance donc de $r_{\text{pignon}}$ par radian.

$$\begin{aligned}
V &= \omega_s \times r_{\text{pignon}} \\
&\approx 2{,}726 \times 0{,}02865 \\
&\approx 0{,}078\ \mathrm{m\cdot s^{-1}}
\end{aligned}$$

$$\boxed{V \approx 0{,}078\ \mathrm{m\cdot s^{-1}}}$$

Vérification : à chaque tour, le pignon avance de 15 dents au pas de 12 mm, soit 180 mm ; à 26,03 tr/min (0,434 tr/s), cela donne 0,434 × 0,180 ≈ 0,078 m·s⁻¹.

> [!PIEGE]
> Avec le rayon en millimètres, on trouve 78 mm·s⁻¹. Annoncer 78 m·s⁻¹ reviendrait à attribuer au monte-personne une vitesse de plus de 280 km·h⁻¹.

### QC.6

> [!INDICATION]
> Comparez la vitesse calculée à l'exigence du cahier des charges et concluez sur la transmission.

#### Solution

La vitesse obtenue, 0,078 m·s⁻¹, est inférieure à la vitesse maximale de 0,1 m·s⁻¹ imposée par le cahier des charges, avec une marge d'environ 22 %. À vitesse constante, le trajet le long de la rampe (environ 11,2 m) durerait à peu près 143 s.

**Le choix de la transmission (moteur à 1 370 tr/min, réducteur de rapport 0,019, pignon de 15 dents au pas de 12 mm) est validé : la vitesse de déplacement du monte-personne respecte l'exigence du cahier des charges.**

> [!JURY]
> Une vérification d'exigence se conclut en trois temps : valeur obtenue, valeur limite du cahier des charges, verdict explicite (exigence respectée ou non), éventuellement avec la marge.

## Bilan

**Résultats de référence.**

- Partie 1 : remblai 12/17 contre 5/17 ; prix, bilan carbone, insertion paysagère ; 8 demi-tours ; vecteur de 4,25 cm tangent, vers le haut du DR2 ; $\alpha_p \approx 40{,}0^\circ$, conforme.
- Partie 2 : poids de 2,38 × 10⁵ N, poussée de 2,16 × 10⁶ N (environ 9 fois plus) ; vent et neige.
- Partie 3 : 21,9 m·s⁻¹ ; 6,90 m³·s⁻¹, soit 2,48 × 10⁴ m³·h⁻¹ ; 28 282 m³·h⁻¹ par générateur, trois PKE420K ; sas : « + » à l'étape 2, « + + + » aux étapes 3 et 4.
- Partie 4 : 7,01 °C et 8,05 °C ; 7,2 °C et 7,6 °C ; condensation partout sauf en zone 2.
- Partie 5 : seul le tronçon roue → Ventilateur2 → dôme transporte de l'air sec ; roue activée, désactivée, activée ; marge de 5 °C justifiée par le renouvellement de l'air en 4 h.
- Partie A : 135 mm et 175 mm ; $\beta \approx 52{,}4^\circ$, pas de contact ; $\varphi = 45^\circ$ ; sur-place possible ; position 3 rapide, position 2 lente ; $V_e \approx 49$ km·h⁻¹.
- Partie B : risques d'ensevelissement et de panique ; acier pour la fabrication et le réglage, bois pour l'environnement à volume égal et la sécurité ($s$ de 5,16 contre 1,26) ; acier retenu.
- Partie C : translation rectiligne ; Distribuer, Convertir, Adapter, Transmettre ; 2,73 rad·s⁻¹ ; 28,6 mm ; 0,078 m·s⁻¹, exigence respectée.

**Méthodes à retenir.**

- Grille multicritère pondérée : justifier par les critères les plus lourds, sans oublier les critères éliminatoires (Q1.1, QB.5).
- Trigonométrie : identifier l'hypoténuse avant de choisir sinus, cosinus ou tangente (Q1.5, QA.2).
- Forces de pression : surface projetée pour la résultante (Q2.2).
- Dimensionnement : additionner les besoins, répartir, choisir le plus petit modèle suffisant (Q3.3).
- Adhérence : action de contact dans le cône de frottement, centré sur la normale (QA.4) ; virages relevés (QA.6).
- Résistance : $s = R_e/\sigma_{max}$, à comparer à 1 (QB.4).
- Transmission : rapport de réduction, conversion tr/min en rad·s⁻¹, $V = \omega\,r$ (QC.3 à QC.5).

**Prérequis à revoir.** Conversions d'unités (km·h⁻¹ et m·s⁻¹, m³·s⁻¹ et m³·h⁻¹, N·m⁻² et MPa, tr/min et rad·s⁻¹) ; lecture des diagrammes SysML ; lois de Coulomb ; vocabulaire de la chaîne de puissance.

**Questions classiques transposables.** Vitesse de fuite et débit par un orifice (Q3.1, Q3.2) ; choix d'un appareil sur catalogue (Q3.3) ; point de rosée et condensation (Q4.2) ; lecture d'algorigramme (Q5.2) ; cône de frottement sur plan incliné (QA.4) ; coefficient de sécurité (QB.4) ; vitesse d'un système pignon-crémaillère (QC.5).

**Limites.** Les figures, diagrammes et documents réponses absents de l'extraction texte ont été lus sur le PDF du sujet ; la lecture des positions de QA.5 et le sens de parcours du DR2 sont des lectures graphiques. Aucun rapport de jury ni élément de correction officiel n'a été utilisé : les encadrés « Jury » énoncent des exigences générales de rédaction.
