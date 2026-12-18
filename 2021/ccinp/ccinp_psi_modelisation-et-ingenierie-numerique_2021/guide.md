# CCINP PSI — Modélisation et ingénierie numérique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/34197230ac9abfe0555dfb71dbb736d6ddd7dfdb#diff-3b144a58d243a3351e751dc3a994409e94c0fef565db04553c55372b003572f4) |

## Présentation du sujet

Épreuve spécifique de la filière PSI du concours CCINP, session 2021 (PSI3MO, durée 4 h, **calculatrices interdites**). Le sujet (15 pages, une annexe, documents réponse DR1 à DR4 à rendre) porte sur la **régulation à 24 °C d'une pièce d'un bâtiment par climatisation à débit d'air variable (DAV)** : un seul climatiseur alimente toutes les pièces à température constante Tc = 20 °C, et le débit injecté dans chaque pièce est réglé par un registre à volets.

**Découpage et notions mobilisées** — cinq parties, 41 questions :

- **Partie II — Contexte (Q1–Q4)** : questions qualitatives sur le renouvellement d'air, l'échangeur thermique et l'intérêt du contrôle de débit par pièce ;
- **Partie III — Échanges thermiques (Q5–Q16)** : puissances des occupants (lecture de courbe), machine ditherme et efficacité de Carnot, échangeur à plaques à contre-courant modélisé par un système de deux équations différentielles couplées (premier principe sur une tranche) ;
- **Partie IV — Modèle de la pièce (Q17–Q28)** : analogie thermique-électrocinétique (tableau 2), loi des nœuds, représentation d'état Ẋ = A X + B U, méthode d'Euler explicite en Python (`numpy`), identification d'un passe-bas du premier ordre sur la réponse indicielle ;
- **Partie V — Registre à volets (Q29–Q34)** : loi débit-angle (lecture de caractéristiques aéroliques), fermeture géométrique d'une boucle de solides, résolution par dichotomie, bilan des puissances et théorème de l'énergie cinétique ;
- **Partie VI — Régulation (Q35–Q41)** : schéma-bloc, correcteur PI, compensation du pôle dominant, FTBO/FTBF, réglage du gain par le critère de rapidité, saturation, bilan sur le cahier des charges (tableau 1).

**Difficulté et gestion du temps** : 4 h pour 41 questions, soit environ 5–6 minutes par question en moyenne. Les questions de calcul direct (Q6–Q8, Q19, Q21, Q24, Q36–Q39) et les questions de cours (Q2–Q4, Q10, Q12) rapportent vite des points : les aborder en priorité. Les questions appuyées sur un tracé à rendre (Q26, Q29) se préparent au brouillon. La partie V (géométrie + dichotomie) et la partie VI (asservissement) sont les plus calculatoires.

**Questions abordables à ne pas manquer** : Q1–Q4 (questions de bon sens), Q7–Q9 (calculs numériques directs), Q10–Q13 (premier principe sur une tranche, différence des deux équations), Q17–Q19 (analogie), Q22–Q25 (Python, lignes courtes), Q30–Q31 (géométrie + code), Q33–Q34 (bilan de puissances), Q36–Q39 (FTBO/FTBF et réglage).

**Lectures graphiques** : les questions Q5, Q6, Q28, Q29, Q32 et Q41 reposent sur des relevés de courbes (figures 2, 7, 8 et 10, DR3). Les valeurs lues sont données à quelques pour cent près : une copie qui s'en écarte légèrement reste juste si la démarche est la même. Sans calculatrice, des valeurs arrondies suffisent.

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
> Dans l'échangeur, l'air neuf qui entre croise l'air vicié qui sort, à la température de la pièce. Quel transfert s'y produit, et qu'y gagne le climatiseur ?

#### Solution
L'échangeur thermique récupère la puissance thermique de l'air extrait pour préconditionner l'air neuf entrant (le refroidir en été, le réchauffer en hiver). La puissance que doit fournir le climatiseur est alors fortement réduite : c'est un gain d'énergie.

### Q4
> [!INDICATION]
> Toutes les pièces n'ont pas les mêmes apports thermiques (occupation, ensoleillement) ni les mêmes besoins. Penser au confort d'une part, à la consommation d'autre part.

#### Solution
Deux avantages : (1) **confort** — la température de chaque pièce se règle indépendamment des autres, alors que les apports thermiques (occupants, ensoleillement) diffèrent d'une pièce à l'autre ; (2) **économie d'énergie** — chaque pièce ne reçoit que le débit d'air conditionné dont elle a besoin (débit réduit ou nul dans une pièce inoccupée), ce qui limite la puissance demandée au climatiseur et au ventilateur. Un seul climatiseur, soufflant partout un air à la même température Tc, suffit alors pour tout le bâtiment.

## Partie III — Étude des principaux échanges thermiques

**Rappel de cours** : en régime permanent, le premier principe appliqué à un écoulement de débit massique dm entre deux sections où règnent les températures T₁ et T₂ fait intervenir les flux enthalpiques dm cP T₁ et dm cP T₂. Pour une machine ditherme réversible entre sources froide Tc et chaude Te (températures absolues), l'efficacité maximale (machine frigorifique) vaut emax = Tc/(Te − Tc). Pour un échangeur à contre-courant, on écrit le bilan d'une tranche élémentaire de chaque flux.

### Q5
> [!INDICATION]
> Tester la lecture de la figure 2 sur l'exemple de l'énoncé à 10 °C (73, 20, 45 et 22 W, total 160 W) : les courbes donnent-elles la puissance de chaque mode, ou un cumul ?

> [!INDICATION]
> À 24 °C, la puissance d'un mode est l'écart vertical entre deux courbes successives. La part d'un mode est cette puissance divisée par le total, lu sur la courbe supérieure.

#### Solution
Les courbes de la figure 2 sont **cumulées** : la puissance d'un mode est l'écart vertical entre deux courbes successives. L'exemple de l'énoncé le confirme : à 10 °C, les courbes passent par 73 W, 93 W (73 + 20), 138 W (93 + 45) et 160 W (138 + 22).

À 24 °C, on lit de bas en haut environ 37 W, 46 W, 75 W et 122 W. La part de chaque mode est sa puissance divisée par le total de 122 W :

| Mode | Puissance à 24 °C | Part |
|---|---|---|
| Rayonnement | ≈ 37 W | ≈ 30 % |
| Conduction | 46 − 37 ≈ 9 W | ≈ 7 % |
| Convection | 75 − 46 ≈ 29 W | ≈ 24 % |
| Évapo-transpiration | 122 − 75 ≈ 47 W | ≈ 39 % |

La lecture se fait à 2 ou 3 W près, donc chaque part à un ou deux points près. Par rapport à 10 °C (46 %, 12,5 %, 28 % et 14 % d'après l'exemple de l'énoncé), le rayonnement, la conduction et la convection reculent, et l'évapo-transpiration devient le premier mode d'évacuation.

> [!PIEGE]
> Lire l'ordonnée de chaque courbe comme la puissance d'un mode donnerait 37, 46, 75 et 122 W, soit des parts dont la somme dépasse largement 100 %. Seule la courbe du bas (rayonnement) se lit directement.

### Q6
> [!INDICATION]
> Multiplier la puissance totale par personne lue à 24 °C par le nombre de personnes. La valeur de η de la partie IV sert de vérification.

#### Solution
La courbe supérieure de la figure 2 donne la puissance totale dégagée par une personne à 24 °C : environ 122 W (lecture comprise entre 120 et 125 W). Pour quatre personnes :

$$
P_{pers} = 4 \times 122\ \text{W}
$$

$$
\boxed{P_{pers} \approx 4{,}9\cdot 10^{2}\ \text{W} \approx 0{,}5\ \text{kW}}
$$

Cette valeur est cohérente avec la source η = 0,50 kW de la partie IV. Ppers est supposée constante dans la plage de température considérée.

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
> Dans emax = Tc/(Te − Tc), seul le dénominateur est une différence (8 K = 8 °C) ; le numérateur Tc = 293 K doit être une température absolue.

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
> Appliquer le premier principe à la tranche [x, x+dx] d'un flux sortant. Avec combien de flux entrants voisins échange-t-il, et quelle est la conductance de la portion de plaque concernée ?

> [!INDICATION]
> Il y a N paires de flux, donc chaque flux a le débit dm/N. Attention au sens de circulation du flux sortant : par quelle face de la tranche entre-t-il ? Identifier ensuite λ par comparaison avec l'équation (4).

#### Solution
L'axe x est orienté de l'extérieur (x = 0) vers la pièce (x = L). Il y a N flux sortants : chacun transporte le débit dm/N, dans le sens des x décroissants. On applique le premier principe, en régime stationnaire, à l'air contenu dans la tranche [x, x + dx] d'un flux sortant : il y entre en x + dx à la température TFS(x + dx) et en sort en x à la température TFS(x). À travers les deux plaques qui le séparent des deux flux entrants voisins (effets de bord négligés), de conductance Kth dx chacune, il reçoit la puissance 2 Kth dx (TFE − TFS). Le bilan enthalpique s'écrit :

$$
\frac{d_m}{N}\, c_P\, \bigl(T_{FS}(x) - T_{FS}(x+dx)\bigr) = 2 K_{th}\, dx\, \bigl(T_{FE}(x) - T_{FS}(x)\bigr)
$$

soit, en divisant par dx :

$$
\frac{dT_{FS}}{dx} = -\frac{2 N K_{th}}{d_m\, c_P}\, \bigl(T_{FE}(x) - T_{FS}(x)\bigr)
$$

C'est l'équation (4), avec :

$$
\boxed{\lambda = \frac{d_m\, c_P}{2 N K_{th}}}
$$

λ est homogène à une longueur.

> [!METHODE]
> Dans un échangeur, écrire le premier principe sur une tranche élémentaire de chaque flux, avec la conductance de la paroi au prorata de dx, puis comparer avec l'équation donnée pour lire le paramètre.

### Q12
> [!INDICATION]
> Même bilan sur une tranche d'un flux entrant. Deux choses changent par rapport à la Q11 : le sens de circulation et le signe de la puissance reçue. Qu'en résulte-t-il pour le second membre ?

#### Solution
On écrit le même bilan sur la tranche [x, x + dx] d'un flux entrant, de débit dm/N. Deux signes changent par rapport à la Q11 : ce flux circule dans le sens des x croissants (il entre en x et sort en x + dx), et la puissance qu'il reçoit de ses deux voisins sortants est l'opposée de la précédente, 2 Kth dx (TFS − TFE). Ces deux changements de signe se compensent : on obtient l'équation (5), qui a le même second membre que (4) et le même paramètre λ.

> [!PIEGE]
> Les équations (4) et (5) ont exactement le même second membre : ce n'est pas une coquille de l'énoncé. C'est ce qui rend leur différence constante à la Q13, propriété des échangeurs à contre-courant dont les deux flux ont le même débit.

### Q13
> [!INDICATION]
> Soustraire les deux équations différentielles : que devient la dérivée de (TFE − TFS) ? Évaluer la constante aux limites côté pièce.

#### Solution
Les équations (4) et (5) ont le même second membre : leur différence donne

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
D'après la Q13, l'équation (5) ne contient plus que TFE : dTFE/dx = −(Te/p − T)/λ, qui est une constante. Avec la condition à l'extrémité extérieure, TFE(0) = Te :

$$
T_{FE}(x) = T_e - \frac{T_{e/p} - T}{\lambda}\, x
$$

À l'extrémité côté pièce (x = L), TFE(L) = Te/p, soit Te/p = Te − (Te/p − T) L/λ. En retranchant T aux deux membres, (Te/p − T)(1 + L/λ) = Te − T, d'où :

$$
T_{e/p} - T = \frac{T_e - T}{1 + \frac{L}{\lambda}}
$$

$$
\boxed{T_{e/p} - T = \frac{d_m\, c_P\, (T_e - T)}{d_m\, c_P + 2 N K_{th} L}}
$$

En reportant dans l'expression de TFE(x), le profil de température du flux entrant est affine :

$$
\boxed{T_{FE}(x) = T_e - (T_e - T)\, \frac{x}{L + \lambda}}
$$

### Q15
> [!INDICATION]
> Injecter le résultat de Q14 dans (3). Pour la résistance équivalente, écrire Pren = (Te − T)/Rth et identifier.

#### Solution
En reportant le résultat de la Q14 dans (3), puis en divisant numérateur et dénominateur par dm cP :

$$
\boxed{P_{ren} = \frac{d_m\, c_P\, (T_e - T)}{1 + \dfrac{2 N K_{th} L}{d_m\, c_P}}}
$$

La puissance apportée est proportionnelle à l'écart (Te − T), comme le courant dans une résistance soumise à une tension : l'échangeur est équivalent à une résistance thermique Rth telle que Pren = (Te − T)/Rth, soit :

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
> La fenêtre et l'échangeur relient chacun la pièce (T) à l'extérieur (Te). Sont-ils traversés par la même puissance, ou soumis à la même différence de température ?

> [!INDICATION]
> Deux éléments soumis à la même différence de potentiel, dont les courants s'ajoutent : de quelle association s'agit-il ? La résistance de l'échangeur a été obtenue à la Q15.

#### Solution
La fenêtre et l'échangeur relient tous deux l'air de la pièce (température T) à l'extérieur (température Te). Ils sont soumis à la même différence de température Te − T, et les puissances qu'ils apportent à la pièce s'ajoutent : (Te − T)/Rfen à travers la fenêtre, et Pren = (Te − T)/Rth par le renouvellement d'air (Q15). Ce sont deux résistances en **parallèle** : leurs conductances s'ajoutent.

$$
\frac{1}{R_4} = \frac{1}{R_{\text{fen}}} + \frac{1}{R_{th}}
$$

$$
\boxed{R_4 = \frac{R_{\text{fen}}\, R_{th}}{R_{\text{fen}} + R_{th}}}
$$

Rfen désigne la résistance thermique de la fenêtre et Rth celle de l'échangeur (Q15). Le schéma de la figure 4 le confirme : R4 est branchée directement entre la source Te et le nœud 3.

> [!PIEGE]
> « Deux éléments, donc on additionne les résistances » : non. L'association série suppose que la même puissance traverse successivement les deux éléments, comme deux couches accolées d'une même paroi. Ici chaque watt passe soit par la fenêtre, soit par l'air de renouvellement.

### Q18
> [!INDICATION]
> Quelle puissance thermique est injectée dans la pièce par les quatre personnes (Q6) ? Dans l'analogie, une puissance indépendante des températures se modélise par une source de courant.

#### Solution
η est la **puissance thermique dégagée par les occupants** de la pièce (quatre personnes, Q6) :

$$
\boxed{\eta = P_{pers} \approx 0{,}50\ \text{kW}}
$$

C'est une source de courant car c'est une puissance (un flux thermique) injectée au nœud 3, indépendante des températures du modèle puisque Ppers est supposée constante (Q6).

### Q19
> [!INDICATION]
> Écrire la relation (2) pour une seule pièce (débit Dm), et exprimer la puissance que la branche (R3, Tc) prélève au nœud T dans le schéma électrique. Identifier.

#### Solution
Pour une seule pièce, la relation (2) s'écrit Pclim = Dm cP (T − Tc), où Dm est le débit massique d'air conditionné injecté dans cette pièce. Dans le schéma équivalent, la branche (R3, Tc) prélève au nœud de température T la puissance (T − Tc)/R3, qui est la puissance extraite de la pièce. Par identification :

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
Loi des nœuds aux points 1, 2 et 3, en notant gᵢ = 1/Rᵢ les conductances : la somme des puissances qui quittent chaque nœud, y compris celle que stocke sa capacité, est égale à la puissance injectée.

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
En isolant les dérivées dans les trois équations de la Q20, on obtient la forme (7), avec :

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
> Approximer Ẋ(tk) par (X(tk+1) − X(tk))/Δt et utiliser (7). Pour la condition de validité, comparer Δt aux temps caractéristiques d'évolution du système.

#### Solution
Méthode d'Euler explicite : on confond la dérivée en tk avec le taux d'accroissement sur un pas.

$$
\boxed{X(t_{k+1}) \approx X(t_k) + \Delta t\, \dot{X}(t_k)}
$$

soit, avec l'équation (7) :

$$
X(t_{k+1}) \approx X(t_k) + \Delta t\, \bigl(A\, X(t_k) + B\, U\bigr)
$$

L'approximation (développement limité à l'ordre 1) est justifiée si Δt est petit devant la plus petite constante de temps du système, 1/|λ|max(A), où les λi sont les valeurs propres de A (stabilité et précision d'Euler explicite). Ici |λ|max ≈ 1,08·10⁻² s⁻¹, donc τmin ≈ 92 s ≫ Δt = 6 s : le pas de 6 s convient.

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
- **DR1** (η en kW en fonction du temps en min) : η = 0 de 0 à 10 min ; η = 0,50 kW de 10 min à 80 min (quatre personnes dans la pièce) ; η = 0 de 80 à 120 min. Tracé en créneau.
- **DR2** (Dm en 10³ kg/h) : Dm = 0 de 0 à 40 min ; Dm = 3,5·10³ kg/h de 40 min à 80 min (registre ouvert en grand) ; Dm = 0 de 80 à 120 min (climatisation coupée). Tracé en créneau.

Ces deux créneaux expliquent la figure 5 : la température monte de 28 °C vers 29,3 °C à partir de 10 min, chute vers 22,7 °C à partir de 40 min, puis revient vers 28 °C après 80 min.

> [!PIEGE]
> Respecter les unités des axes des documents réponse : η se trace en kW (0,5 et non 500) et Dm en 10³ kg/h (3,5).

### Q27
> [!INDICATION]
> Quels sont les trois signes caractéristiques d'une réponse indicielle de passe-bas du premier ordre (pente à l'origine, allure monotone, asymptote) ?

#### Solution
À t = 40 min, l'ouverture en grand du registre impose un échelon de débit Dm. Sur le DR3, la température part avec une **pente non nulle** (rupture de pente nette à t = 40 min, sans tangente horizontale), puis décroît de façon monotone, sans dépassement ni oscillation, vers une asymptote horizontale. C'est l'allure exponentielle de la réponse indicielle d'un **passe-bas du premier ordre**, d'où H(p) = H0/(1 + τp).

Le modèle d'état est d'ordre 3, mais ses deux autres modes, liés aux murs et au mobilier, ont des constantes de temps de plusieurs heures (coefficients de A de l'ordre de 10⁻⁵ s⁻¹) : ils n'évoluent pratiquement pas pendant les dix minutes observées.

> [!PIEGE]
> Une tangente horizontale à l'origine est la signature d'un ordre 2 ou plus, pas d'un premier ordre : c'est justement la pente non nulle en t = 40 min qui permet de conclure.

### Q28
> [!INDICATION]
> Gain statique = variation finale de T divisée par l'échelon de débit (attention : ΔDm en kg/s, unités SI). Constante de temps : méthode des 63 %, ou tr5%/3, ou tangente à l'origine.

#### Solution
L'échelon de débit appliqué à t = 40 min vaut, en unités SI :

$$
\Delta D_m = \frac{3{,}5\cdot 10^{3}}{3600} \approx 0{,}97\ \text{kg}\cdot\text{s}^{-1}
$$

**Gain statique.** Sur le DR3, la température passe de 29,25 °C (palier avant 40 min) à 22,65 °C (asymptote) : ΔT(∞) ≈ −6,6 K. Le gain statique est le rapport des variations en régime permanent :

$$
H_0 = \frac{\Delta T(\infty)}{\Delta D_m} \approx \frac{-6{,}6}{0{,}97}
$$

$$
\boxed{H_0 \approx -6{,}8\ \text{K}\cdot\text{s}\cdot\text{kg}^{-1}}
$$

H0 est négatif : la température baisse quand le débit d'air conditionné augmente.

**Constante de temps.** Une réponse du premier ordre a parcouru 63 % de sa variation totale à l'instant 40 min + τ, c'est-à-dire quand T = 29,25 − 0,63 × 6,6 ≈ 25,1 °C. On lit cet instant à t ≈ 41,5 min, d'où :

$$
\boxed{\tau \approx 1{,}5\ \text{min} = 90\ \text{s}}
$$

Vérifications : la tangente à l'origine coupe l'asymptote au même instant (41,5 min) ; la température entre dans la bande à 5 % (22,65 + 0,05 × 6,6 ≈ 23,0 °C) vers 44,5 min, soit 3τ après l'échelon ; enfin le coefficient dominant de la matrice A (tableau 3), 1,08·10⁻² s⁻¹, correspond à une constante de temps de 93 s.

> [!METHODE]
> Identifier un premier ordre sur une réponse indicielle : le gain statique est le rapport variation finale de la sortie / amplitude de l'échelon, chacune dans son unité SI ; la constante de temps se lit à 63 % de la variation, et se recoupe par la tangente à l'origine ou par le temps de réponse à 5 % (3τ).

> [!PIEGE]
> H0 s'exprime en unités SI (K·s/kg), pas en °C par (kg/h) : convertir l'échelon de débit en kg/s.

## Partie V — Contrôle du débit d'air conditionné

**Rappel de cours** : fermeture géométrique d'une boucle de solides : somme des vecteurs de liaison = 0, à projeter sur une base fixe ; un angle est éliminé par cos² + sin² = 1. Dichotomie : sur un intervalle [a, b] où f change de signe, on coupe en deux et on garde le sous-intervalle où le changement de signe persiste. Théorème de l'énergie cinétique : dEc/dt = Pext + Pint ; à vitesse négligeable, Pext + Pint = 0.

### Q29
> [!INDICATION]
> On travaille à pression constante : sur la figure 7, suivre l'horizontale 70 Pa et relever le débit là où elle coupe la caractéristique de la conduite pour chaque angle θ.

> [!INDICATION]
> Reporter les points sur le DR4, tracer la droite qui passe au mieux par eux, lire sa pente et son ordonnée à l'origine. Deux ventilateurs : le débit double.

#### Solution
On travaille à la pression constante de 70 Pa : la vitesse du ventilateur s'adapte pour la maintenir. Sur la figure 7, on relève donc le débit pour lequel la caractéristique de la conduite, à chaque inclinaison, coupe l'horizontale 70 Pa :

| θ (°) | 15 | 30 | 45 | 60 |
|---|---|---|---|---|
| Débit d'un ventilateur (m³/h) | ≈ 1 100 | ≈ 840 | ≈ 600 | ≈ 500 |

La caractéristique θ = 0° n'atteint pas 70 Pa dans le domaine tracé (elle ne vaut que 30 Pa à 1 000 m³/h) : ce point n'est pas exploitable. Reportés sur le DR4, les quatre points sont à peu près alignés. La droite qui les approche au mieux joint presque les points extrêmes : sa pente vaut (500 − 1 100)/(60 − 15) ≈ −13 m³·h⁻¹ par degré, et son ordonnée à l'origine environ 1 300 m³/h.

Les deux ventilateurs doublent le débit. Le modèle affine Dm = KR θ + D (θ en degrés) a donc pour coefficients :

$$
\boxed{K_R \approx -27\ \text{m}^3\cdot\text{h}^{-1}\ \text{par degré}}
$$

$$
\boxed{D \approx 2{,}6\cdot 10^{3}\ \text{m}^3\cdot\text{h}^{-1}}
$$

KR est négatif : le débit diminue quand les volets se ferment. En débit massique (ρ ≈ 1,2 kg·m⁻³ pour l'air), KR ≈ −32 kg·h⁻¹ par degré ≈ −9·10⁻³ kg·s⁻¹ par degré, et D ≈ 3,1·10³ kg·h⁻¹ ≈ 0,87 kg·s⁻¹ : c'est l'ordre de grandeur du débit maximal de 3,5·10³ kg·h⁻¹ de la partie IV. Le modèle s'annule vers θ ≈ 97°, proche de la fermeture du registre (θ = 90°).

> [!PIEGE]
> Le DR4 est gradué en m³/h pour un seul ventilateur : ne pas oublier de doubler la pente et l'ordonnée à l'origine, et garder le signe négatif de KR, qui comptera dans le signe du gain de boucle (Q36).

### Q30
> [!INDICATION]
> Écrire AB + BC + CD + DA = 0 avec les vecteurs de l'annexe (AB = 1,3 l x1, BC = 2,8 l x4, CD = 1,8 l x3, AD = 2,5 l y0), projeter sur x0 et y0, puis éliminer θ4.

> [!INDICATION]
> Pour éliminer θ4 : isoler 2,8 cosθ4 et 2,8 sinθ4, élever au carré et sommer.

#### Solution
Fermeture géométrique de la boucle 0-1-4-3-0 : AB + BC + CD + DA = 0, avec (paramétrage de l'annexe) AB = 1,3 l x1, BC = 2,8 l x4, CD = 1,8 l x3 et DA = −AD = −2,5 l y0. Après division par l, la projection sur x0 et y0 donne :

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
Lignes 15 à 18 de la fonction dichotomie (a < b, f(a) et f(b) de signes contraires), en quatre lignes comme dans le tableau 4 :

```python
while b-a>eps :
    m=(a+b)/2
    if f(a)*f(m)<=0 : b=m
    else : a=m
```

À chaque tour, la racine reste encadrée par [a, b], dont la longueur est divisée par deux. La boucle s'arrête quand b − a ≤ eps ; la ligne 19 renvoie alors a, valeur approchée de la racine à eps près.

> [!PIEGE]
> Le tableau 4 ne laisse que quatre lignes (15 à 18) : le test et ses deux branches doivent tenir en deux lignes, comme le `if … : return None` de la ligne 14.

### Q32
> [!INDICATION]
> Sur la figure 8, lire θ aux deux extrémités de la plage utile, θ1 = 0 et θ1 = 90°. Le modèle demandé impose l'ordonnée à l'origine (90°) : il ne reste que la pente à choisir.

#### Solution
Sur la figure 8, θ décroît d'environ 92° pour θ1 = 0 jusqu'à environ 0° pour θ1 ≈ 90°. La courbe n'est pas exactement une droite (elle passe par θ ≈ 65° pour θ1 = 45°), mais le modèle imposé, θ = 90 + Kc θ1, part du bon point (θ ≈ 90° pour θ1 = 0). On choisit sa pente pour qu'il rejoigne aussi l'autre extrémité de la plage utile, θ ≈ 0° pour θ1 = 90° :

$$
\boxed{K_c \approx -1 \quad\text{soit}\quad \theta \approx 90° - \theta_1}
$$

(θ et θ1 en degrés, Kc sans dimension ; l'écart avec la courbe simulée atteint une vingtaine de degrés à mi-course). Comme θm = 90 − θ1, ce modèle revient à écrire θ ≈ θm : les trois volets tournent à peu près du même angle, ce que la Q34 utilise.

### Q33
> [!INDICATION]
> Isoler tous les solides mobiles. Quelles sont les actions extérieures (air sur chaque volet, moteur) ? Les liaisons étant parfaites, que valent les puissances intérieures ?

#### Solution
Système isolé : l'ensemble des pièces mobiles (les trois volets et les biellettes qui les relient). Bilan des puissances, dans le référentiel du bâti 0 :

- **puissances extérieures** : action de l'air sur chaque volet (moments −MA(θm) z0 en A, −ME(θm) z0 en E, −MD(θ) z0 en D), puissance motrice Pmoteur→1/0 = Cm θ̇m, et actions du bâti dans les liaisons pivots en A, E et D, de puissance nulle car ces liaisons sont parfaites et le bâti est fixe ;
- **puissances intérieures** : les liaisons entre pièces mobiles (articulations des biellettes) sont parfaites, donc leur puissance est nulle.

La puissance de l'air sur un volet est le comoment de son torseur d'action et du torseur cinématique du volet, par exemple −MA(θm) θ̇m pour le volet 1.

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
Théorème de l'énergie cinétique appliqué à l'ensemble mobile : dEc/dt = Pext + Pint. Les faibles vitesses permettent de négliger l'énergie cinétique (Ec ≈ 0), et Pint = 0 (Q33), donc Pext = 0 :

$$
C_m \dot{\theta}_m = M_A(\theta_m)\dot{\theta}_m + M_E(\theta_m)\dot{\theta}_m + M_D(\theta)\dot{\theta}
$$

Avec MA(θm) = ME(θm) = 0,4 θm et MD(θ) = 0,4 θ, et en prenant θm ≈ θ (donc aussi des vitesses angulaires égales), les trois moments s'ajoutent :

$$
\boxed{C_m = f(\theta) = 1{,}2\, \theta}
$$

(θ en degrés, Cm en N·m). La relation est linéaire, d'où la fonction de transfert du registre :

$$
H_v(p) = \frac{\theta(p)}{C_m(p)} = \frac{1}{1{,}2} \approx 0{,}83\ °/(\text{N·m})
$$

$$
\boxed{H_v(p) \approx K_v = 0{,}8\ °/(\text{N·m})}
$$

Conclusion : le registre à volets se modélise par un gain pur Hv(p) = Kv. Avec la loi débit-angle de la Q29, la chaîne couple moteur → angle des volets → débit s'écrit Dm = KR Kv Cm + D : ce sont les blocs Hv(p), KR et D(p) du schéma de la figure 9.

> [!PIEGE]
> Les moments MA, ME, MD sont donnés avec l'angle en degrés (0,4 θ avec θ en ° donne des N·m cohérents avec Kv = 0,8 °/(N·m)) ; ne pas convertir en radians ici.

## Partie VI — Régulation de la température

**Rappel de cours** : FTBO = produit des blocs de la chaîne directe × retour ; FTBF = FTBO/(1 + FTBO). Correcteur PI : Hc(p) = Ki(1 + Ti p)/(Ti p) — l'intégrale annule l'écart statique, la proportionnelle accélère. Compensation d'un pôle : choisir Ti égal à la constante de temps du pôle à compenser. Premier ordre en boucle fermée : FTBF = 1/(1 + p/KBO), tr5% ≈ 3/KBO. La FTBO ne contient que les blocs de la boucle : un bloc placé avant le comparateur, comme l'adaptateur, n'en fait pas partie. Marges de stabilité : marge de phase et marge de gain se lisent sur les diagrammes de Bode de la FTBO.

### Q35
> [!INDICATION]
> Pour que ε = Uc − UT soit nulle quand T = Tcons, quelles doivent être les unités/échelles de Uc = Ka Tcons et UT = KT T ?

#### Solution
L'écart vaut ε = Uc − UT = Ka Tcons − KT T. Pour qu'il soit nul quand T = Tcons, l'adaptateur doit avoir le même gain que le capteur :

$$
\boxed{K_a = K_T = 0{,}05\ \text{V}/°\text{C}}
$$

Intérêt du correcteur PI : l'action proportionnelle accélère la réponse ; l'action intégrale annule l'écart statique. Elle est indispensable ici : sans elle, la boucle ouverte ne contient aucune intégration (classe 0), et les perturbations constantes (terme D du débit, température extérieure de 28 °C, apports des occupants) laisseraient une erreur permanente, alors que l'écart statique exigé est ≤ 1 %.

### Q36
> [!INDICATION]
> Le pôle dominant de la FTBO vient du bloc H(p) (facteur 1 + τp). Quel choix de Ti permet au numérateur du correcteur de le simplifier ?

> [!INDICATION]
> Faire la liste des blocs de la boucle, du comparateur jusqu'au retour par le capteur. L'adaptateur Ka en fait-il partie ? Mettre la FTBO sous forme canonique et nommer KBO.

#### Solution
Le pôle dominant de la FTBO est celui du bâtiment, p = −1/τ (facteur 1 + τp de H(p)). On le compense par le zéro du correcteur en posant Ti = τ :

$$
H_c(p)\, H(p) = \frac{K_i (1+\tau p)}{\tau p} \cdot \frac{H_0}{1+\tau p} = \frac{K_i H_0}{\tau p}
$$

La FTBO (sans les perturbations) est le produit des blocs de la boucle, du comparateur jusqu'au retour par le capteur. L'adaptateur Ka, placé avant le comparateur, n'en fait pas partie :

$$
\boxed{FTBO(p) = K_T K_m K_v K_R\, \frac{K_i H_0}{\tau p} = \frac{K_{BO}}{p}}
$$

avec KBO = KT Km Kv KR Ki H0/τ : forme canonique d'un intégrateur pur. KBO est positif pour Ki > 0, car KR (Q29) et H0 (Q28) sont tous deux négatifs.

Ordre de grandeur avec les valeurs relevées : KBO/Ki ≈ 0,05 × 0,01 × 0,8 × 9·10⁻³ × 6,8/90 ≈ 2,7·10⁻⁷ s⁻¹, cohérent avec la valeur 2·10⁻⁷ fournie à la Q39 compte tenu de la précision des lectures.

> [!PIEGE]
> Ne pas glisser Ka dans la FTBO : il multiplie la consigne avant le comparateur et n'intervient que dans la FTBF, où Ka/KT = 1 donne un gain statique unitaire.

### Q37
> [!INDICATION]
> Quelle est la phase d'un intégrateur pur KBO/p, à toute pulsation ? En déduire les marges de phase et de gain. On peut aussi regarder le signe du pôle de la FTBF.

#### Solution
La FTBO = KBO/p, avec KBO > 0, a une phase constante de −90° : la marge de phase vaut 90° et la marge de gain est infinie (la phase n'atteint jamais −180°), très au-delà des exigences (45° et 12 dB). Le système bouclé est donc **stable**. On le retrouve sur la FTBF = KBO/(p + KBO) (Q38), dont l'unique pôle −KBO est réel négatif.

### Q38
> [!INDICATION]
> Avec Ka = KT, le schéma se ramène à un retour unitaire. Écrire FTBO/(1 + FTBO), puis faire apparaître la forme canonique du premier ordre (dénominateur 1 + p/KBO).

#### Solution
Comme Ka = KT (Q35), le schéma se ramène à un retour unitaire et FTBF = FTBO/(1 + FTBO) :

$$
\boxed{FTBF(p) = \frac{K_{BO}}{p + K_{BO}} = \frac{1}{1 + \dfrac{p}{K_{BO}}}}
$$

Gain statique 1, constante de temps 1/KBO.

### Q39
> [!INDICATION]
> Pour un premier ordre, tr5% ≈ 3 × constante de temps = 3/KBO. Imposer 2 500 s, puis utiliser KBO = 2·10⁻⁷ Ki pour trouver Ki.

#### Solution
La FTBF est un premier ordre de constante de temps 1/KBO (Q38), donc tr5% ≈ 3/KBO. Le cahier des charges impose tr5% = 2 500 s :

$$
\frac{3}{K_{BO}} = 2500\ \text{s}
$$

$$
K_{BO} = 1{,}2\cdot 10^{-3}\ \text{s}^{-1}
$$

Avec KBO = 2·10⁻⁷ Ki :

$$
\boxed{K_i = \frac{1{,}2\cdot 10^{-3}}{2\cdot 10^{-7}} = 6{,}0\cdot 10^{3}}
$$

### Q40
> [!INDICATION]
> θ est borné à [0, 90°] : quel bloc non linéaire faut-il ajouter, et où ? Que devient le système quand ce bloc sature ?

#### Solution
Ajouter un bloc de **saturation** [0 ; 90°] sur la voie θ (après Hv(p) ou sur la commande moteur). Dès que la commande exigerait θ hors de [0, 90°], le système n'est plus linéaire : temps de réponse allongé, dépassement possible, critères de rapidité et d'amortissement dégradés par rapport au modèle linéaire, risque d'emballement de l'action intégrale (« windup »). La précision n'est pas touchée : l'angle d'équilibre (une trentaine de degrés avec les valeurs des Q28 et Q29) reste dans la plage permise, et l'action intégrale annule toujours l'écart statique.

### Q41
> [!INDICATION]
> Reprendre un à un les critères du tableau 1 et les mesurer sur la figure 10 : valeur finale, instant d'entrée définitive dans la bande à ±5 % de la variation de 4 °C, valeur minimale atteinte.

> [!INDICATION]
> Le dépassement se rapporte à la variation totale : D1 = (écart maximal au-delà de la valeur finale)/(4 °C). Les marges de stabilité, elles, viennent du modèle linéaire (Q37).

#### Solution
Lecture de la figure 10 (la température passe de 28 °C à 24 °C, soit une variation de 4 °C) :

- **Précision** : la température se stabilise à 24 °C. L'écart statique est nul (action intégrale), donc inférieur à 1 % : critère respecté.
- **Rapidité** : la bande à ±5 % de la variation est 24 ± 0,2 °C. La température y entre définitivement vers t ≈ 2 000 s, quand elle repasse par 23,8 °C en remontant : tr5% ≈ 2 000 s < 2 500 s, critère respecté.
- **Amortissement** : la température descend jusqu'à environ 22,7 °C (vers t ≈ 350 s) avant de remonter, soit D1 ≈ (24 − 22,7)/4 ≈ 32 % < 35 % : critère respecté, de peu.
- **Stabilité** : la réponse converge sans oscillation entretenue, et le modèle linéaire donne une marge de phase de 90° et une marge de gain infinie (Q37) : critères respectés.

**Le cahier des charges de l'asservissement est respecté**, avec peu de marge sur le dépassement et sur la rapidité. Le dépassement n'est pas prévu par la FTBF du premier ordre de la Q38, établie sans les perturbations. Il s'explique par le terme constant D de la loi de débit et par la saturation : au départ le registre est grand ouvert (θ = 0), le débit D fait chuter la température avec la constante de temps de la pièce (τ ≈ 90 s), bien plus vite que la boucle ne réagit (1/KBO ≈ 830 s) ; l'action intégrale referme ensuite lentement les volets et ramène la température à 24 °C.

> [!PIEGE]
> Le temps de réponse à 5 % n'est pas le premier passage dans la bande (vers 100 s, en descendant) : c'est l'instant à partir duquel la courbe n'en sort plus.

## Bilan

**Méthodes à retenir** :

- **Thermique des écoulements** : premier principe en régime permanent sur une tranche élémentaire (flux enthalpique dm cP T, conductance Kth dx) ; échangeur à contre-courant → différence TFE − TFS constante (Q10–Q15) ; efficacité de Carnot avec températures absolues (Q8).
- **Analogie électro-thermique** : loi des nœuds, représentation d'état Ẋ = A X + B U (Q20–Q21), fenêtre et échangeur en parallèle pour R4, η = Ppers, R3 = 1/(Dm cP) (Q17–Q19).
- **Schéma numérique** : Euler explicite X(tk+1) = X(tk) + Δt(A X + B U), condition Δt ≪ τmin (Q24–Q25) ; identification d'un premier ordre sur la réponse indicielle (pente non nulle à l'origine) : H0 = ΔT(∞)/ΔDm (SI : kg/s), τ à 63 % (Q27–Q28).
- **Mécanisme du registre** : loi débit-angle affine relevée à pression constante (Q29) ; fermeture géométrique projetée, élimination d'angle par cos² + sin² = 1 (Q30) ; dichotomie (Q31) ; loi linéaire θ ≈ 90° − θ1 (Q32) ; TEC à vitesse négligeable → Cm = 1,2 θ, Hv(p) = Kv ≈ 0,8 °/(N·m) (Q33–Q34).
- **Asservissement** : Ka = KT (Q35) ; PI avec Ti = τ → FTBO = KBO/p, sans le gain Ka qui est hors de la boucle (Q36) ; FTBF = 1/(1 + p/KBO), stable, marges de 90° et infinie (Q37–Q38) ; tr5% ≈ 3/KBO = 2 500 s → Ki = 6,0·10³ (Q39) ; saturation [0 ; 90°] et non-linéarité (Q40) ; cahier des charges vérifié critère par critère sur la figure 10 (Q41).

**Pré-requis à revoir** : premier principe en système ouvert, échangeurs thermiques, analogie thermique-électrique, équations différentielles et matrices, méthode d'Euler et programmation Python (`numpy`), fermetures géométriques de mécanismes, dichotomie, torseurs et théorème de l'énergie cinétique, fonctions de transfert, correcteur PI, marges de stabilité, temps de réponse à 5 % du premier ordre.

**Questions classiques transposables à d'autres sujets** : Q7–Q9 (bilan de machine ditherme), Q11–Q15 (échangeur à contre-courant), Q21 (passage loi des nœuds → forme d'état), Q24–Q25 (Euler explicite en Python), Q28 (identification d'un premier ordre), Q30–Q31 (fermeture de boucle + dichotomie), Q34 (TEC à vitesse nulle), Q36–Q39 (compensation de pôle et réglage d'un PI par tr5%).

**Lectures graphiques** : les valeurs relevées sur les figures 2, 7, 8 et 10 et sur le DR3 (Q5, Q6, Q28, Q29, Q32, Q41) sont connues à quelques pour cent près ; la démarche compte plus que le dernier chiffre.

**Grandeurs numériques de référence** : Ppers ≈ 0,5 kW ; Pclim,tot ≈ 27,8 kW ; emax ≈ 36,6 ; Pél,min ≈ 0,76 kW ; λ = dm cP/(2NKth) ; R3 = 1/(Dm cP) ; H0 ≈ −6,8 K·s·kg⁻¹ ; τ ≈ 90 s ; KR ≈ −27 m³·h⁻¹ par degré et D ≈ 2,6·10³ m³·h⁻¹ (deux ventilateurs) ; Kc ≈ −1 ; Cm = 1,2 θ ; Kv ≈ 0,8 °/(N·m) ; Ka = KT = 0,05 V/°C ; Ki = 6,0·10³ (avec KBO = 2·10⁻⁷ Ki et tr5% = 2 500 s) ; sur la figure 10, tr5% ≈ 2 000 s et D1 ≈ 32 %.
