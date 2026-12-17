# CCINP PSI — Modélisation et ingénierie numérique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière PSI du concours CCINP, session 2021 (PSI3MO, durée 4 h, **calculatrices interdites**). Le sujet (15 pages, une annexe, documents réponse DR1 à DR4 à rendre) porte sur la **régulation à 24 °C d'une pièce d'un bâtiment par climatisation à débit d'air variable (DAV)** : un seul climatiseur alimente toutes les pièces à température constante Tc = 20 °C, et le débit injecté dans chaque pièce est réglé par un registre à volets.

**Découpage et notions mobilisées** — cinq parties, 41 questions :

- **Partie II — Contexte (Q1–Q4)** : questions qualitatives sur le renouvellement d'air, l'échangeur thermique et l'intérêt du contrôle de débit par pièce ;
- **Partie III — Échanges thermiques (Q5–Q16)** : puissances des occupants (lecture de courbe), machine ditherme et efficacité de Carnot, échangeur à plaques à contre-courant modélisé par un système de deux équations différentielles couplées (premier principe sur une tranche) ;
- **Partie IV — Modèle de la pièce (Q17–Q28)** : analogie thermique-électrocinétique (tableau 2), loi des nœuds, représentation d'état Ẋ = A X + B U, méthode d'Euler explicite en Python (`numpy`), identification d'un passe-bas du premier ordre sur la réponse indicielle ;
- **Partie V — Registre à volets (Q29–Q34)** : loi débit-angle (lecture de caractéristiques aéroliques), fermeture géométrique d'une boucle de solides, résolution par dichotomie, bilan des puissances et théorème de l'énergie cinétique ;
- **Partie VI — Régulation (Q35–Q41)** : schéma-bloc, correcteur PI, compensation du pôle dominant, FTBO/FTBF, réglage du gain par le critère de rapidité, saturation, bilan sur le cahier des charges (tableau 1).

**Difficulté et gestion du temps** : 4 h pour 41 questions, soit environ 5–6 minutes par question en moyenne. Les questions de calcul direct (Q6–Q8, Q19, Q21, Q24, Q36–Q39) et les questions de cours (Q2–Q4, Q10, Q12) rapportent vite des points : les aborder en priorité. Les questions appuyées sur un tracé à rendre (Q26, Q29) se préparent au brouillon. La partie V (géométrie + dichotomie) et la partie VI (asservissement) sont les plus calculatoires.

**Questions abordables à ne pas manquer** : Q1–Q4 (questions de bon sens), Q7–Q9 (calculs numériques directs), Q10–Q13 (premier principe, déphasage des équations), Q17–Q19 (analogie), Q22–Q25 (Python, lignes courtes), Q30–Q31 (géométrie + code), Q33–Q34 (bilan de puissances), Q36–Q39 (FTBO/FTBF et réglage).

**Limite de la source** : les figures 2, 5, 7, 8, 10, les DR1 à DR4 et l'annexe sont des images non OCRisées dans le texte extrait. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée (par exemple η = 0,50 kW pour quatre personnes, ou la cohérence des matrices A et B du programme avec g3 = Dm cP) ; la limite est signalée dans la revue et aucune valeur non déductible n'est inventée.

## Partie I — Introduction

Pas de question dans cette partie : elle situe le problème et annonce le cahier des charges de l'asservissement (tableau 1 : tr 5 % = 2 500 s pour une variation de 4 °C, D1 ≤ 35 %, écart statique ≤ 1 %, marge de phase ≥ 45°, marge de gain ≥ 12 dB). Ces cinq exigences seront vérifiées à la Q41.

## Partie II — Contexte et système étudié

**Rappel de cours** : un bâtiment perd de l'énergie par transmission à travers l'enveloppe (murs, toiture, vitrages) et par renouvellement d'air. Toute action qui réduit l'un de ces deux postes (isolation, étanchéité, récupération de chaleur sur l'air extrait) améliore le bilan énergétique. La ventilation reste nécessaire pour la qualité de l'air intérieur (CO₂, humidité, polluants).

### Q1
> [!INDICATION]
> Deux postes de déperdition dominants d'un bâtiment : les parois et le renouvellement d'air. Quelles solutions simples agissent sur chacun ?

#### Solution
Deux solutions simples : **isoler thermiquement l'enveloppe du bâtiment** (murs, toiture, planchers bas, menuiseries performantes, traitement des ponts thermiques) ; **limiter les déperditions liées au renouvellement de l'air** (étanchéité à l'air et ventilation double flux avec échangeur de chaleur). On peut aussi citer la régulation ou la programmation du chauffage, ou les protections solaires estivales.

### Q2
> [!INDICATION]
> Que produit l'occupation d'un local (respiration, activités, matériaux) et que devient-il sans renouvellement d'air ?

#### Solution
Il faut renouveler constamment l'air intérieur pour évacuer le CO₂, la vapeur d'eau et les polluants émis par les occupants et les matériaux (COV, bio-effluents, odeurs), afin de maintenir une qualité d'air intérieur satisfaisante, le confort et la santé des personnes, et d'éviter les condensations et moisissures.

### Q3
> [!INDICATION]
> L'air extrait du bâtiment est « préconditionné » avant d'être rejeté : à quoi sert l'échangeur placé entre l'air extrait et l'air neuf ?

#### Solution
L'échangeur thermique récupère la puissance thermique de l'air extrait pour préconditionner l'air neuf entrant (le refroidir en été, le réchauffer en hiver). La puissance que doit fournir le climatiseur est alors fortement réduite : c'est un gain d'énergie.

### Q4
> [!INDICATION]
> Le débit est réglé pièce par pièce tout en maintenant la pression constante dans les conduites. Penser confort/économie d'une part, équilibrage des débits d'autre part.

#### Solution
Deux avantages : (1) n'apporter l'air conditionné qu'aux pièces qui en ont besoin (pièces occupées), ce qui économise l'énergie et adapte le confort à chaque pièce ; (2) en maintenant la pression constante dans les conduites, garantir et équilibrer le débit dans chaque branche (le registre crée une perte de charge variable qui répartit les débits).

## Partie III — Étude des principaux échanges thermiques

**Rappel de cours** : en régime permanent, le premier principe appliqué à un écoulement de débit massique dm entre deux sections où règnent les températures T₁ et T₂ fait intervenir les flux enthalpiques dm cP T₁ et dm cP T₂. Pour une machine ditherme réversible entre sources froide Tc et chaude Te (températures absolues), l'efficacité maximale (machine frigorifique) vaut emax = Tc/(Te − Tc). Pour un échangeur à contre-courant, on écrit le bilan d'une tranche élémentaire de chaque flux.

### Q5
> [!INDICATION]
> Lire les quatre courbes de la figure 2 à l'abscisse 24 °C, puis diviser chaque valeur lue par la puissance totale. L'énoncé calibre la lecture à 10 °C (total 160 W).

> [!INDICATION]
> La cohérence avec la partie IV (η = 0,50 kW pour quatre personnes) fixe la puissance totale par personne à 24 °C.

#### Solution
Méthode : part du mode i = Pᵢ(24 °C)/Ptot(24 °C). Calibration à 10 °C donnée par l'énoncé (total 160 W) — rayonnement :

$$
\frac{73}{160} \approx 45{,}6\ \%
$$

conduction :

$$
\frac{20}{160} = 12{,}5\ \%
$$

convection :

$$
\frac{45}{160} \approx 28{,}1\ \%
$$

évapo-transpiration :

$$
\frac{22}{160} \approx 13{,}8\ \%
$$

À 24 °C, la puissance totale par personne vaut 125 W (cohérent avec η = 0,50 kW pour quatre personnes, partie IV) ; les quatre parts se lisent sur la figure 2 (image non lisible dans le texte extrait) : part = Pᵢ(24 °C)/125 W, la tendance étant une baisse du rayonnement et de la convection et une hausse de l'évapo-transpiration quand la température augmente. Limite signalée dans la revue.

### Q6
> [!INDICATION]
> Multiplier la puissance totale par personne lue à 24 °C par le nombre de personnes. La valeur de η de la partie IV sert de vérification.

#### Solution
$$
P_{pers} = 4 \times 125\ \text{W}
$$

$$
\boxed{P_{pers} = 500\ \text{W} = 0{,}50\ \text{kW}}
$$

Ppers est supposée constante dans la plage de température considérée (et cohérente avec η = 0,50 kW).

> [!PIEGE]
> Ne pas confondre la puissance totale (qui décroît quand la température de la pièce augmente) avec une constante universelle : elle dépend de la température ambiante.

### Q7
> [!INDICATION]
> Convertir le débit massique en kg/s, puis appliquer la relation (2) avec T = 24 °C et Tc = 20 °C.

#### Solution
$$
D_{m,tot} = \frac{25\cdot 10^{3}\ \text{kg/h}}{3600\ \text{s/h}} = 6{,}94\ \text{kg}\cdot\text{s}^{-1}
$$

$$
P_{clim,tot} = D_{m,tot}\, c_P\, (T - T_c) = 6{,}94 \times 10^{3} \times 4
$$

$$
\boxed{P_{clim,tot} \approx 2{,}78\cdot 10^{4}\ \text{W} \approx 27{,}8\ \text{kW}}
$$

### Q8
> [!INDICATION]
> emax se calcule avec des températures absolues (K), pas en °C. La puissance électrique minimale s'obtient en divisant la puissance extraite par emax.

#### Solution
$$
e_{max} = \frac{T_c}{T_e - T_c} = \frac{293}{8} \approx 36{,}6
$$

$$
\boxed{P_{el,min} = \frac{P_{clim,tot}}{e_{max}} \approx \frac{2{,}78\cdot 10^{4}}{36{,}6} \approx 7{,}6\cdot 10^{2}\ \text{W} \approx 0{,}76\ \text{kW}}
$$

> [!PIEGE]
> Dans emax = Tc/(Te − Tc), Seul le dénominateur est une différence (8 K = 8 °C) ; le numérateur Tc = 293 K doit être absolu.

### Q9
> [!INDICATION]
> emax est atteinte seulement pour un fonctionnement réversible. Quelles irréversibilités dans une machine réelle ?

#### Solution
En pratique e < emax car la machine est irréversible : compression non isentropique, détente irréversible, échanges thermiques à différence de température finie dans les échangeurs, frottements mécaniques. Comme Pél = Pclim,tot/e, on a Pél > Pclim,tot/emax.

### Q10
> [!INDICATION]
> Bilan enthalpique en régime permanent sur le flux de renouvellement, entre la sortie de l'échangeur (Te/p) et la sortie de la pièce (T) : flux enthalpique entrant moins flux enthalpique sortant.

#### Solution
La pièce reçoit le flux enthalpique dm cP Te/p et restitue dm cP T ; la puissance apportée est la différence :

$$
\boxed{P_{ren} = d_m\, c_P\, (T_{e/p} - T)}
$$

### Q11
> [!INDICATION]
> Appliquer le premier principe à la tranche [x, x+dx] d'un flux sortant. Combien de voisins entrants échange avec chaque flux sortant, et quelle est la conductance de la portion de plaque concernée ?

> [!INDICATION]
> Il y a N paires de flux, donc chaque flux a le débit dm/N. Identifier ensuite λ par comparaison avec l'équation (4).

#### Solution
Chaque flux sortant échange avec deux flux entrants voisins ; la portion de plaque entre x et x+dx a pour conductance Kth dx de chaque côté. Premier principe sur la tranche :

$$
\frac{d_m}{N}\, c_P\, \frac{dT_{FS}}{dx} = 2 K_{th}\, (T_{FS} - T_{FE})
$$

Par comparaison avec (4) :

$$
\boxed{\lambda = \frac{d_m\, c_P}{2 N K_{th}}}
$$

> [!METHODE]
> Dans un échangeur, écrire le premier principe sur une tranche élémentaire de chaque flux, avec la conductance de la paroi au prorata de dx, puis comparer avec l'équation donnée pour lire le paramètre.

### Q12
> [!INDICATION]
> Même bilan sur une tranche du flux entrant, parcourue en sens inverse : ce flux cède de la puissance aux deux flux sortants voisins.

#### Solution
Le flux entrant cède aux deux flux sortants voisins la puissance 2 Kth dx (TFE − TFS) ; le premier principe sur sa tranche donne l'équation (5), de signe opposé à (4) à cause du sens de parcours.

### Q13
> [!INDICATION]
> Soustraire les deux équations différentielles : que devient la dérivée de (TFE − TFS) ? Évaluer la constante aux limites côté pièce.

#### Solution
$$
\frac{d}{dx}\bigl(T_{FE} - T_{FS}\bigr) = 0
$$

TFE − TFS est constant ; à l'extrémité côté pièce (TFS = T, TFE = Te/p) :

$$
\boxed{T_{FE}(x) - T_{FS}(x) = T_{e/p} - T}
$$

### Q14
> [!INDICATION]
> Remplacer (TFE − TFS) par sa valeur constante dans (5) : TFE vérifie une équation à coefficients constants. Conditions aux limites : TFE = Te côté extérieur, TFE = Te/p côté pièce.

#### Solution
$$
T_{FE}(x) = T_e - \frac{T_{e/p} - T}{\lambda}\, x
$$

En x = L (TFE(L) = Te/p), après résolution :

$$
T_{e/p} - T = \frac{T_e - T}{1 + \frac{L}{\lambda}}
$$

$$
\boxed{T_{e/p} - T = \frac{d_m\, c_P\, (T_e - T)}{d_m\, c_P + 2 N K_{th} L}}
$$

### Q15
> [!INDICATION]
> Injecter le résultat de Q14 dans (3). Pour la résistance équivalente, écrire Pren = (Te − T)/Rth et identifier.

#### Solution
$$
\boxed{P_{ren} = \frac{d_m\, c_P\, (T_e - T)}{1 + \dfrac{2 N K_{th} L}{d_m\, c_P}}}
$$

La puissance est proportionnelle à l'écart (Te − T) : l'échangeur est équivalent à une résistance thermique :

$$
\boxed{R_{th} = \frac{1 + \dfrac{2 N K_{th} L}{d_m\, c_P}}{d_m\, c_P} = \frac{1}{d_m\, c_P} + \frac{2 N K_{th} L}{(d_m\, c_P)^{2}}}
$$

### Q16
> [!INDICATION]
> Que devient Te/p − T quand N → ∞ ? Et à volume d'échangeur fixé, que deviennent les canaux entre plaques et les pertes de charge ?

#### Solution
Quand N est grand, 2NKthL/(dm cP) ≫ 1, donc Te/p → T et Pren → 0 : l'air neuf pénètre à la température de la pièce, l'échangeur récupère la quasi-totalité de la puissance thermique. Frein à N excessif (à volume fixé) : les canaux entre plaques deviennent étroits → pertes de charge importantes, liées à la **viscosité de l'air** (puissance de ventilation croissante) ; la conduction thermique longitudinale de l'air dégrade aussi l'efficacité.

## Partie IV — Influence du débit d'air conditionné sur la température

**Rappel de cours** : analogie thermique-électrocinétique (tableau 2) — température ↔ potentiel, flux de puissance ↔ courant, résistance thermique R (K/W) ↔ résistance électrique, capacité thermique C (J/K) ↔ capacité électrique, source de puissance ↔ source de courant. Loi des nœuds : la somme des flux de puissance arrivant à un nœud est nulle. Pour un condensateur thermique, le flux est C dT/dt. Représentation d'état : Ẋ = A X + B U. Méthode d'Euler explicite : X(tk+1) = X(tk) + Δt Ẋ(tk), précise si Δt ≪ plus petite constante de temps.

### Q17
> [!INDICATION]
> Le même flux de puissance traverse la fenêtre et l'échangeur : quelle association de résistances correspond à deux éléments traversés par le même flux ?

#### Solution
Association série (les résistances s'ajoutent car le flux est le même) :

$$
\boxed{R_4 = R_{fenêtre} + R_{échangeur}}
$$

### Q18
> [!INDICATION]
> Quelle puissance thermique est injectée dans la pièce par les quatre personnes (Q6) ? Dans l'analogie, une puissance indépendante des températures se modélise par une source de courant.

#### Solution
$$
\boxed{\eta = P_{pers} = 0{,}50\ \text{kW} = 500\ \text{W}}
$$

Source de courant injectée au nœud 3 (la puissance des occupants est supposée indépendante des températures).

### Q19
> [!INDICATION]
> Écrire la relation (2) pour une seule pièce (débit Dm), et exprimer la puissance fournie par la branche (Tc, R3) au nœud T dans le schéma électrique. Identifier.

#### Solution
$$
\frac{T - T_c}{R_3} = D_m\, c_P\, (T - T_c)
$$

$$
\boxed{R_3 = \frac{1}{D_m\, c_P}}
$$

R3 est variable car le registre à volets règle Dm (système DAV) : R3 varie en 1/Dm.

### Q20
> [!INDICATION]
> Écrire la loi des nœuds en chacun des points 1, 2, 3 du schéma de la figure 4 : au nœud 1, les deux résistances R1 et la capacité C1 ; au nœud 2, R2 et C2 ; au nœud 3, R1, R2, R3, R4, C3 et la source de courant η.

#### Solution
Nœud 1 :

$$
g_1 (T_1 - T_e) + g_1 (T_1 - T) + C_1 \dot{T_1} = 0
$$

Nœud 2 :

$$
g_2 (T_2 - T) + C_2 \dot{T_2} = 0
$$

Nœud 3 :

$$
g_1 (T - T_1) + g_2 (T - T_2) + g_3 (T - T_c) + g_4 (T - T_e) + C_3 \dot{T} = \eta
$$

### Q21
> [!INDICATION]
> Isoler Ṫ1, Ṫ2, Ṫ dans les trois équations de Q20 et lire les coefficients de X = (T1, T2, T)ᵀ et de U = (Te, Tc, η)ᵀ.

#### Solution
$$
A = \begin{pmatrix}
-\dfrac{2g_1}{C_1} & 0 & \dfrac{g_1}{C_1} \\[2mm]
0 & -\dfrac{g_2}{C_2} & \dfrac{g_2}{C_2} \\[2mm]
\dfrac{g_1}{C_3} & \dfrac{g_2}{C_3} & -\dfrac{g_1+g_2+g_3+g_4}{C_3}
\end{pmatrix}
$$

$$
B = \begin{pmatrix}
\dfrac{g_1}{C_1} & 0 & 0 \\[2mm]
0 & 0 & 0 \\[2mm]
\dfrac{g_4}{C_3} & \dfrac{g_3}{C_3} & \dfrac{1}{C_3}
\end{pmatrix}
$$

Cohérence avec le programme : g1/C1 = 4,2·10⁻⁶, g2/C2 = 2,95·10⁻⁵, g1/C3 = 2,6·10⁻³, g2/C3 = 4,7·10⁻⁴, (g1+g2+g3+g4)/C3 = 1,08·10⁻², g4/C3 = 3,2·10⁻⁵, g3/C3 = 7,74·10⁻³, 1/C3 = 7,9·10⁻⁶, et g3 = Dm cP avec Dm = 3,5·10³ kg/h (R3 = 1/(Dm cP) ≈ 1,03·10⁻³ K/W).

### Q22
> [!INDICATION]
> Le vecteur U est (Te, Tc, η)ᵀ : recopier les valeurs de l'énoncé, avec η convertie en watts.

#### Solution
```python
U = np.array([28, 20, 500])
```

### Q23
> [!INDICATION]
> Initialiser les trois composantes de X à 28 °C.

#### Solution
```python
X = np.array([28.0, 28.0, 28.0])
```

### Q24
> [!INDICATION]
> Approximer Ẋ(tk) par (X(tk+1) − X(tk))/Δt et utiliser (7). La condition de validité fait intervenir les valeurs propres de A.

#### Solution
$$
\boxed{X(t_{k+1}) = X(t_k) + \Delta t\, \bigl(A\, X(t_k) + B\, U\bigr)}
$$

Justifié si Δt est petit devant la plus petite constante de temps du système, 1/|λ|max(A) (stabilité/précision d'Euler explicite). Ici τmin ≈ 92 s ≫ Δt = 6 s.

### Q25
> [!INDICATION]
> Trois lignes dans la boucle : mise à jour d'Euler (np.dot pour les produits matriciels), ajout du temps en minutes (dt = 6 s = 0,1 min), ajout de la troisième composante de X (température de la pièce).

#### Solution
```python
X = X + dt*(np.dot(A,X) + np.dot(B,U))
t.append((i+1)*dt/60)
T.append(X[2])
```

### Q26
> [!INDICATION]
> Relire le scénario de la partie IV.3 : qui entre à 10 min ? Qui ouvre le registre à 40 min ? Que se passe-t-il à 80 min ? Tracer des échelons.

#### Solution
- **DR1** (η en W, t en min) : η = 0 avant 10 min ; η = 500 W de 10 à 80 min ; η = 0 après 80 min.
- **DR2** (Dm en kg/h) : Dm = 0 avant 40 min ; Dm = 3 500 kg/h de 40 à 80 min ; Dm = 0 après 80 min.

### Q27
> [!INDICATION]
> Quels sont les trois signes caractéristiques d'une réponse indicielle de passe-bas du premier ordre (pente à l'origine, allure monotone, asymptote) ?

#### Solution
Tangente horizontale à l'origine, décroissance monotone sans dépassement vers une asymptote horizontale : réponse indicielle d'un passe-bas du premier ordre, d'où H(p) = H0/(1 + τp).

### Q28
> [!INDICATION]
> Gain statique = variation finale de T divisée par l'échelon de débit (attention : ΔDm en kg/s, unités SI). Constante de temps : méthode des 63 %, ou tr5%/3, ou tangente à l'origine.

#### Solution
ΔDm = 3 500 kg/h = 0,972 kg/s.

$$
\boxed{H_0 = \frac{\Delta T(\infty)}{\Delta D_m}\ \text{en K·s/kg}}
$$

(signe négatif). τ = instant où ΔT atteint 63 % de ΔT(∞). Limite : DR3 image non lisible dans le texte extrait. Cohérence déductible du modèle matriciel (Q21) : T équilibre = [(g1/2 + g4)Te + g3 Tc + η]/(g1/2 + g3 + g4), soit ≈ 31,0 °C sans climatisation et ≈ 21,5 °C avec climatisation max, d'où H0 ≈ −9,7 K·s/kg.

> [!PIEGE]
> H0 s'exprime en unités SI (K·s/kg), pas en °C par (kg/h) : convertir l'échelon de débit en kg/s.

## Partie V — Contrôle du débit d'air conditionné

**Rappel de cours** : fermeture géométrique d'une boucle de solides : somme des vecteurs de liaison = 0, à projeter sur une base fixe ; un angle est éliminé par cos² + sin² = 1. Dichotomie : sur un intervalle [a, b] où f change de signe, on coupe en deux et on garde le sous-intervalle où le changement de signe persiste. Théorème de l'énergie cinétique : dEc/dt = Pext + Pint ; à vitesse négligeable, Pext + Pint = 0.

### Q29
> [!INDICATION]
> À 70 Pa, chaque point de fonctionnement est l'intersection de la courbe du ventilateur et de la courbe de la conduite pour l'angle θ. Deux ventilateurs → débit doublé. Penser à convertir en débit massique.

#### Solution
Méthode : relever sur la figure 7, à 70 Pa, le débit des points de fonctionnement pour θ ∈ {0°, 15°, 30°, 45°, 60°} (exemple de l'énoncé : 3 000 tr/min, θ = 30° → 1 000 m³/h) ; doubler (deux ventilateurs) ; convertir (Dm = ρ Dv, ρ ≈ 1,2 kg/m³) ; porter Dm = f(θ) sur le DR4 et ajuster la droite affine :

$$
\boxed{D_m = K_R\, \theta + D}
$$

KR = pente, D = ordonnée à l'origine. Cohérence : θ = 90° (registre fermé) → Dm = 0 → D = −90 KR. (Valeurs sur la figure 7, image non lisible : limite signalée.)

### Q30
> [!INDICATION]
> Écrire AB + BC + CD + DA = 0 avec les vecteurs de l'annexe (AB = 1,3 x1, BC = 2,5 y0, CD = 2,8 x4, DA = 1,8 x3), projeter sur x0 et y0, puis éliminer θ4.

> [!INDICATION]
> Pour éliminer θ4 : exprimer 2,8 cosθ4 et 2,8 sinθ4, élever au carré et sommer.

#### Solution
Projections :

$$
1{,}3\cos\theta_1 + 2{,}8\cos\theta_4 + 1{,}8\cos\theta_3 = 0
$$

$$
2{,}5 - 1{,}3\sin\theta_1 - 2{,}8\sin\theta_4 - 1{,}8\sin\theta_3 = 0
$$

Élimination de θ4 (cos² + sin² = 1) :

$$
\boxed{f(\theta_1, \theta_3) = \bigl(1{,}3\cos\theta_1 + 1{,}8\cos\theta_3\bigr)^{2} + \bigl(2{,}5 - 1{,}3\sin\theta_1 - 1{,}8\sin\theta_3\bigr)^{2} - 2{,}8^{2} = 0}
$$

Cohérent avec la fonction f du tableau 4.

> [!METHODE]
> Fermeture de boucle = somme vectorielle nulle projetée sur une base fixe ; un angle s'élimine par l'identité cos² + sin² = 1. Le résultat doit être cohérent avec le code fourni.

### Q31
> [!INDICATION]
> Dichotomie : tant que l'intervalle est plus grand que eps, couper en deux au milieu m et garder le demi-intervalle où f change de signe (test f(a)·f(m)).

#### Solution
```python
while b-a>eps :
    m=(a+b)/2
    if f(a)*f(m)>0 :
        a=m
    else :
        b=m
```

### Q32
> [!INDICATION]
> La figure 8 donne θ en fonction de θ1 : c'est une droite. Quelle est son ordonnée à l'origine (θ1 = 0) et sa pente ? Relier à θm = 90 − θ1 et θ = 45 + θ3.

#### Solution
$$
\boxed{K_c \approx -1 \quad\text{soit}\quad \theta \approx 90° - \theta_1}
$$

(θ et θ1 en degrés ; car θm = 90 − θ1 et θ3 ≈ 45° − θ1, les volets étant solidaires : θ ≈ θm).

### Q33
> [!INDICATION]
> Isoler tous les solides mobiles. Quelles sont les actions extérieures (air sur chaque volet, moteur) ? Les liaisons étant parfaites, que valent les puissances intérieures ?

#### Solution
- Puissances extérieures : actions de l'air (−MA(θm) z0 en A, −ME(θm) z0 en E, −MD(θ) z0 en D) et puissance motrice Pmoteur→1/0 = Cm θ̇m.
- Puissances intérieures : nulles (liaisons parfaites).

$$
P_{ext} = C_m \dot{\theta}_m - M_A(\theta_m)\dot{\theta}_m - M_E(\theta_m)\dot{\theta}_m - M_D(\theta)\dot{\theta}
$$

$$
P_{int} = 0
$$

### Q34
> [!INDICATION]
> TEC avec Ec ≈ 0 : Pext = 0. Exprimer la puissance de l'air avec les vitesses angulaires de chaque volet. Puis utiliser MA = ME = 0,4 θm, MD = 0,4 θ et θm ≈ θ.

#### Solution
$$
C_m \dot{\theta}_m = M_A(\theta_m)\dot{\theta}_m + M_E(\theta_m)\dot{\theta}_m + M_D(\theta)\dot{\theta}
$$

$$
\boxed{C_m = f(\theta) = 1{,}2\, \theta}
$$

(θ en degrés, Cm en N·m). D'où, en linéarisant :

$$
H_v(p) = \frac{\theta(p)}{C_m(p)} = \frac{1}{1{,}2} \approx 0{,}83\ °/(\text{N·m})
$$

$$
\boxed{H_v(p) \approx K_v = 0{,}8\ °/(\text{N·m})}
$$

Conclusion : le registre se modélise par un gain pur Hv(p) = Kv, ce qui complète la chaîne de la figure 9.

> [!PIEGE]
> Les moments MA, ME, MD sont donnés avec l'angle en degrés (0,4 θ avec θ en ° donne des N·m cohérents avec Kv = 0,8 °/(N·m)) ; ne pas convertir en radians ici.

## Partie VI — Régulation de la température

**Rappel de cours** : FTBO = produit des blocs de la chaîne directe × retour ; FTBF = FTBO/(1 + FTBO). Correcteur PI : Hc(p) = Ki(1 + Ti p)/(Ti p) — l'intégrale annule l'écart statique, la proportionnelle accélère. Compensation d'un pôle : choisir Ti égal à la constante de temps du pôle à compenser. Premier ordre en boucle fermée : FTBF = 1/(1 + p/KBO), tr5% ≈ 3/KBO. Marges de stabilité : marge de phase et marge de gain lisibles sur le lieu de Nyquist de la FTBO.

### Q35
> [!INDICATION]
> Pour que ε = Uc − UT soit nulle quand T = Tcons, quelles doivent être les unités/échelles de Uc = Ka Tcons et UT = KT T ?

#### Solution
$$
\boxed{K_a = K_T = 0{,}05\ \text{V}/°\text{C}}
$$

Intérêt du PI : la proportionnelle accélère la réponse, l'intégrale annule l'écart statique (exigence ≤ 1 %), indispensable à cause des perturbations (Te = 28 °C, apports des occupants).

### Q36
> [!INDICATION]
> Le pôle dominant de la FTBO est 1 + τp (bloc H(p)). Poser Ti = τ : le facteur (1 + τp) se simplifie. Mettre la FTBO sous forme canonique et nommer KBO.

#### Solution
$$
H_c(p)\, H(p) = \frac{K_i (1+\tau p)}{\tau p} \cdot \frac{H_0}{1+\tau p} = \frac{K_i H_0}{\tau p}
$$

$$
\boxed{FTBO(p) = K_a K_T K_m K_v K_R \frac{K_i H_0}{\tau p} = \frac{K_{BO}}{p}}
$$

avec KBO = Ka KT Km Kv KR Ki H0/τ : intégrateur pur.

### Q37
> [!INDICATION]
> Calculer la FTBF = FTBO/(1 + FTBO) et conclure sur le signe du pôle. Quelles marges de stabilité offre un intégrateur pur en boucle ouverte ?

#### Solution
FTBF = KBO/(p + KBO) : unique pôle −KBO < 0 → **stable**. Marges : marge de phase 90° ≥ 45°, marge de gain infinie ≥ 12 dB.

### Q38
> [!INDICATION]
> Mettre KBO/(p + KBO) sous forme canonique du premier ordre (faire apparaître 1 + p/KBO).

#### Solution
$$
\boxed{FTBF(p) = \frac{K_{BO}}{p + K_{BO}} = \frac{1}{1 + \dfrac{p}{K_{BO}}}}
$$

Gain statique 1, constante de temps 1/KBO.

### Q39
> [!INDICATION]
> Pour un premier ordre, tr5% ≈ 3 × constante de temps = 3/KBO. Imposer 2 500 s, puis utiliser KBO = 2·10⁻⁷ Ki pour trouver Ki.

#### Solution
$$
\frac{3}{K_{BO}} = 2500\ \text{s}
$$

$$
K_{BO} = 1{,}2\cdot 10^{-3}\ \text{s}^{-1}
$$

$$
\boxed{K_i = \frac{1{,}2\cdot 10^{-3}}{2\cdot 10^{-7}} = 6{,}0\cdot 10^{3}}
$$

### Q40
> [!INDICATION]
> θ est borné à [0, 90°] : quel bloc non linéaire faut-il ajouter, et où ? Que devient le système quand ce bloc sature ?

#### Solution
Ajouter un bloc de **saturation** [0 ; 90°] sur la voie θ (après Hv(p) ou sur la commande moteur). Dès que la commande exigerait θ hors de [0, 90°], le système n'est plus linéaire : temps de réponse allongé, dépassement possible, critères de rapidité/amortissement dégradés, risque de windup de l'intégrale.

### Q41
> [!INDICATION]
> Reprendre chaque critère du tableau 1 et dire lequel des résultats précédents (Q36–Q40) le valide : écart statique, rapidité, amortissement, marges de stabilité.

#### Solution
Écart statique nul (action intégrale), tr5% ≈ 2 500 s pour 4 °C (réglage de Ki, Q39), dépassement D1 ≤ 35 %, marges de phase 90° ≥ 45° et de gain infinie ≥ 12 dB (Q37). **Le cahier des charges est respecté.** (Figure 10 image non lisible dans le texte extrait : conclusion fondée sur le modèle ; limite signalée dans la revue.)

## Bilan

**Méthodes à retenir** :

- **Thermique des écoulements** : premier principe en régime permanent sur une tranche élémentaire (flux enthalpique dm cP T, conductance Kth dx) ; échangeur à contre-courant → différence TFE − TFS constante (Q10–Q15) ; efficacité de Carnot avec températures absolues (Q8).
- **Analogie électro-thermique** : loi des nœuds, représentation d'état Ẋ = A X + B U (Q20–Q21), R3 = 1/(Dm cP), η = Ppers (Q17–Q19).
- **Schéma numérique** : Euler explicite X(tk+1) = X(tk) + Δt(A X + B U), condition Δt ≪ τmin (Q24–Q25) ; identification d'un premier ordre sur la réponse indicielle : H0 = ΔT(∞)/ΔDm (SI : kg/s), τ à 63 % (Q27–Q28).
- **Mécanisme du registre** : fermeture géométrique projetée, élimination d'angle par cos² + sin² = 1 (Q30) ; dichotomie (Q31) ; loi linéaire θ ≈ 90° − θ1 (Q32) ; TEC à vitesse négligeable → Cm = 1,2 θ, Hv(p) = Kv ≈ 0,8 °/(N·m) (Q33–Q34).
- **Asservissement** : Ka = KT (Q35) ; PI avec Ti = τ → FTBO = KBO/p (Q36) ; FTBF = 1/(1 + p/KBO), stable, marges excellentes (Q37–Q38) ; tr5% ≈ 3/KBO = 2 500 s → Ki = 6,0·10³ (Q39) ; saturation [0 ; 90°] et non-linéarité (Q40) ; bilan du cahier des charges (Q41).

**Pré-requis à revoir** : premier principe en système ouvert, échangeurs thermiques, analogie thermique-électrique, équations différentielles et matrices, méthode d'Euler et programmation Python (`numpy`), fermetures géométriques de mécanismes, dichotomie, torseurs et théorème de l'énergie cinétique, fonctions de transfert, correcteur PI, marges de stabilité, temps de réponse à 5 % du premier ordre.

**Questions classiques transposables à d'autres sujets** : Q7–Q9 (bilan de machine ditherme), Q11–Q15 (échangeur à contre-courant), Q21 (passage loi des nœuds → forme d'état), Q24–Q25 (Euler explicite en Python), Q28 (identification d'un premier ordre), Q30–Q31 (fermeture de boucle + dichotomie), Q34 (TEC à vitesse nulle), Q36–Q39 (compensation de pôle et réglage d'un PI par tr5%).

**Limites** : les questions appuyées sur des figures images non OCRisées (figures 2, 5, 7, 8, 10, DR1–DR4, annexe) ont été traitées par la méthode et les réponses déductibles du texte (η = 0,50 kW → 125 W/personne à 24 °C ; cohérence des matrices A, B avec g3 = Dm cP ; cohérence de f(θ1, θ3) avec le code du tableau 4) ; aucune valeur non déductible n'a été inventée, et la revue détaille ces limites.

**Grandeurs numériques de référence** (déduites du texte du sujet) : Ppers = 500 W ; Pclim,tot ≈ 27,8 kW ; emax ≈ 36,6 ; Pél,min ≈ 0,76 kW ; R3 = 1/(Dm cP) ; λ = dm cP/(2NKth) ; Cm = 1,2 θ ; Kv ≈ 0,8 °/(N·m) ; Ka = KT = 0,05 V/°C ; Ki = 6,0·10³ (avec KBO = 2·10⁻⁷ Ki et tr5% = 2 500 s).
