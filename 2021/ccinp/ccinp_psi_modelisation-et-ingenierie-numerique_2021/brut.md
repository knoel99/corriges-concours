# CCINP PSI — Modélisation et ingénierie numérique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière PSI du concours CCINP, session 2021 (PSI3MO, durée 4 h, calculatrices interdites). Le sujet (15 pages, une annexe, documents réponse DR1 à DR4) porte sur la **régulation à 24 °C d'une pièce d'un bâtiment par climatisation à débit d'air variable (DAV)**. Il comporte cinq parties et 41 questions :

- **Partie II** (Q1–Q4) : contexte du bâtiment climatisé, renouvellement d'air et échangeur thermique ;
- **Partie III** (Q5–Q16) : bilan des échanges thermiques (occupants, climatiseur, échangeur à plaques) ;
- **Partie IV** (Q17–Q28) : schéma électrique équivalent de la pièce, représentation d'état, résolution numérique par la méthode d'Euler en Python, identification d'un modèle du premier ordre ;
- **Partie V** (Q29–Q34) : modélisation du registre à volets (loi débit-angle, loi angle moteur-angle volet, dichotomie, couple moteur) ;
- **Partie VI** (Q35–Q41) : asservissement de température par correcteur PI, compensation du pôle dominant, réglage et vérification du cahier des charges (tableau 1).

Notions mobilisées : premier principe en thermique, échangeur à plaques à contre-courant, analogie thermique-électrocinétique, équations différentielles et forme matricielle, méthode d'Euler explicite, programmation Python (`numpy`), fonctions de transfert, correcteur PI, marges de stabilité, saturation.

**Limite de la source** : les figures 2, 5, 7, 8, 10, les DR1 à DR4 et l'annexe sont des images non OCRisées dans le texte extrait. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée (voir la revue).

## Partie I — Introduction

Cette partie ne comporte pas de question : elle situe le problème (climatisation DAV d'un bâtiment, régulation de la température d'une pièce à 24 °C) et annonce le cahier des charges de l'asservissement (tableau 1 : temps de réponse à 5 % de 2 500 s pour une variation de 4 °C, dépassement D1 ≤ 35 %, écart statique ≤ 1 %, marge de phase ≥ 45°, marge de gain ≥ 12 dB).

## Partie II — Contexte et système étudié

### Q1
#### Solution
Deux solutions simples : **isoler thermiquement l'enveloppe du bâtiment** (murs, toiture, planchers bas, menuiseries performantes, traitement des ponts thermiques) ; **limiter les déperditions liées au renouvellement de l'air** (étanchéité à l'air du bâtiment et ventilation double flux avec échangeur de chaleur). On peut aussi citer la régulation ou la programmation du chauffage, ou les protections solaires estivales.

### Q2
#### Solution
Il faut renouveler constamment l'air intérieur pour évacuer le CO₂, la vapeur d'eau et les polluants émis par les occupants et les matériaux (COV, bio-effluents, odeurs), afin de maintenir une qualité d'air intérieur satisfaisante, le confort et la santé des personnes, et d'éviter les condensations et moisissures.

### Q3
#### Solution
L'échangeur thermique récupère la puissance thermique de l'air extrait du bâtiment pour préconditionner l'air neuf entrant (le refroidir en été, le réchauffer en hiver). La puissance que doit fournir le climatiseur est alors fortement réduite : c'est un gain d'énergie.

### Q4
#### Solution
Deux avantages : (1) n'apporter l'air conditionné qu'aux pièces qui en ont besoin (pièces occupées), ce qui économise l'énergie et adapte le confort à chaque pièce ; (2) en maintenant la pression constante dans les conduites, garantir et équilibrer le débit dans chaque branche (le registre crée une perte de charge variable qui répartit les débits).

## Partie III — Étude des principaux échanges thermiques

### Q5
#### Solution
Méthode : lire sur la figure 2 les quatre puissances à 24 °C et diviser chacune par la puissance totale. Point de calibration donné par l'énoncé à 10 °C (total 160 W) — rayonnement :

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
#### Solution
La figure 2 donne à 24 °C une puissance totale de 125 W par personne (cohérent avec la valeur η = 0,50 kW de la partie IV). Pour quatre personnes :

$$
P_{pers} = 4 \times 125\ \text{W}
$$

$$
\boxed{P_{pers} = 500\ \text{W} = 0{,}50\ \text{kW}}
$$

Ppers est supposée constante dans la plage de température considérée.

### Q7
#### Solution
Conversion en unités SI :

$$
D_{m,tot} = \frac{25\cdot 10^{3}\ \text{kg/h}}{3600\ \text{s/h}} = 6{,}94\ \text{kg}\cdot\text{s}^{-1}
$$

Relation (2) avec T = 24 °C et Tc = 20 °C :

$$
P_{clim,tot} = D_{m,tot}\, c_P\, (T - T_c) = 6{,}94 \times 10^{3} \times 4
$$

$$
\boxed{P_{clim,tot} \approx 2{,}78\cdot 10^{4}\ \text{W} \approx 27{,}8\ \text{kW}}
$$

### Q8
#### Solution
Efficacité maximale (températures absolues : Tc = 293 K, Te = 301 K) :

$$
e_{max} = \frac{T_c}{T_e - T_c} = \frac{293}{8} \approx 36{,}6
$$

La puissance mécanique minimale vaut Pclim,tot/emax, égale à la puissance électrique :

$$
\boxed{P_{el,min} = \frac{P_{clim,tot}}{e_{max}} \approx \frac{2{,}78\cdot 10^{4}}{36{,}6} \approx 7{,}6\cdot 10^{2}\ \text{W} \approx 0{,}76\ \text{kW}}
$$

### Q9
#### Solution
En pratique l'efficacité réelle e est inférieure à emax car la machine est irréversible : compression non isentropique, détente irréversible, échanges thermiques à différence de température finie dans les échangeurs, frottements mécaniques. Comme Pél = Pclim,tot/e, on a Pél > Pclim,tot/emax.

### Q10
#### Solution
Bilan enthalpique en régime permanent sur le flux d'air de renouvellement, entre la sortie de l'échangeur (température Te/p) et la sortie de la pièce (température T) : la pièce reçoit le flux enthalpique entrant et restitue le flux enthalpique sortant, et la puissance apportée est la différence des deux :

$$
\boxed{P_{ren} = d_m\, c_P\, (T_{e/p} - T)}
$$

### Q11
#### Solution
Premier principe appliqué à la tranche [x, x + dx] d'un flux sortant : il y a N paires de flux, chaque flux a le débit dm/N, et chaque flux sortant échange avec deux flux entrants voisins de sens opposés (effets de bord négligés). La tranche reçoit des deux côtés la puissance 2 Kth dx (TFS − TFE) :

$$
\frac{d_m}{N}\, c_P\, \frac{dT_{FS}}{dx} = 2 K_{th}\, (T_{FS} - T_{FE})
$$

Par comparaison avec l'équation (4) :

$$
\boxed{\lambda = \frac{d_m\, c_P}{2 N K_{th}}}
$$

### Q12
#### Solution
Même raisonnement sur une tranche [x, x + dx] du flux entrant, parcourue en sens inverse : ce flux cède aux deux flux sortants voisins la puissance 2 Kth dx (TFE − TFS), d'où le signe opposé dans l'équation (5).

### Q13
#### Solution
En soustrayant (4) et (5) :

$$
\frac{d}{dx}\bigl(T_{FE} - T_{FS}\bigr) = 0
$$

TFE − TFS est donc constant ; à l'extrémité côté pièce, TFS = T et TFE = Te/p, d'où :

$$
\boxed{T_{FE}(x) - T_{FS}(x) = T_{e/p} - T}
$$

### Q14
#### Solution
D'après Q13, l'équation (5) s'écrit dTFE/dx = −(Te/p − T)/λ = constante. Avec la condition à l'extrémité extérieure TFE(0) = Te :

$$
T_{FE}(x) = T_e - \frac{T_{e/p} - T}{\lambda}\, x
$$

À l'extrémité côté pièce (x = L, TFE(L) = Te/p), on obtient après résolution :

$$
T_{e/p} - T = \frac{T_e - T}{1 + \frac{L}{\lambda}}
$$

$$
\boxed{T_{e/p} - T = \frac{d_m\, c_P\, (T_e - T)}{d_m\, c_P + 2 N K_{th} L}}
$$

### Q15
#### Solution
En injectant le résultat de Q14 dans (3) :

$$
\boxed{P_{ren} = \frac{d_m\, c_P\, (T_e - T)}{1 + \dfrac{2 N K_{th} L}{d_m\, c_P}}}
$$

La puissance apportée est proportionnelle à l'écart (Te − T) : l'échangeur est équivalent à une résistance thermique Rth telle que Pren = (Te − T)/Rth, soit :

$$
\boxed{R_{th} = \frac{1 + \dfrac{2 N K_{th} L}{d_m\, c_P}}{d_m\, c_P} = \frac{1}{d_m\, c_P} + \frac{2 N K_{th} L}{(d_m\, c_P)^{2}}}
$$

### Q16
#### Solution
Quand N est grand, 2NKthL/(dm cP) ≫ 1, donc Te/p → T et Pren → 0 : l'air neuf pénètre dans la pièce à la température de la pièce, l'échangeur a récupéré la quasi-totalité de la puissance thermique. Frein à l'augmentation excessive de N (à volume occupé fixé) : les canaux entre plaques deviennent de plus en plus étroits, ce qui augmente fortement les pertes de charge — liées à la **viscosité de l'air** — et donc la puissance de ventilation ; la conduction thermique longitudinale de l'air dégrade aussi l'efficacité.

## Partie IV — Influence du débit d'air conditionné sur la température

### Q17
#### Solution
La fenêtre et l'échangeur sont traversés par le même flux de puissance thermique (air de renouvellement et déperditions par la fenêtre) : ils sont en association série, donc

$$
\boxed{R_4 = R_{fenêtre} + R_{échangeur}}
$$

### Q18
#### Solution
η est la **puissance thermique dégagée par les occupants** de la pièce (quatre personnes, Q6) :

$$
\boxed{\eta = P_{pers} = 0{,}50\ \text{kW} = 500\ \text{W}}
$$

C'est une source de courant car c'est une puissance (un flux thermique) injectée au nœud 3, supposée indépendante des températures du modèle.

### Q19
#### Solution
Pour une seule pièce, la relation (2) s'écrit Pclim = Dm cP (T − Tc), où Dm est le débit massique d'air conditionné injecté dans la pièce. Dans le schéma équivalent, la branche (Tc, R3) fournit au nœud de température T la puissance (T − Tc)/R3. Par identification :

$$
\frac{T - T_c}{R_3} = D_m\, c_P\, (T - T_c)
$$

$$
\boxed{R_3 = \frac{1}{D_m\, c_P}}
$$

R3 est variable parce que le système DAV règle le débit Dm par le registre à volets : R3 varie en 1/Dm.

### Q20
#### Solution
Loi des nœuds aux points 1, 2 et 3 (en notant gᵢ = 1/Rᵢ) :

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
#### Solution
En isolant les dérivées, on obtient Ẋ = A X + B U avec X = (T1, T2, T)ᵀ et U = (Te, Tc, η)ᵀ :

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

Cohérence avec le programme : g1/C1 = 4,2·10⁻⁶, g2/C2 = 2,95·10⁻⁵, g1/C3 = 2,6·10⁻³, g2/C3 = 4,7·10⁻⁴, (g1+g2+g3+g4)/C3 = 1,08·10⁻², g4/C3 = 3,2·10⁻⁵, g3/C3 = 7,74·10⁻³, 1/C3 = 7,9·10⁻⁶, et g3 = Dm cP avec Dm = 3,5·10³ kg/h (soit R3 = 1/(Dm cP) ≈ 1,03·10⁻³ K/W).

### Q22
#### Solution
Ligne 7 (Te = 28 °C, Tc = 20 °C, η = 0,50 kW = 500 W) :

```python
U = np.array([28, 20, 500])
```

### Q23
#### Solution
Ligne 10 (T1, T2, T initialisés à 28 °C) :

```python
X = np.array([28.0, 28.0, 28.0])
```

### Q24
#### Solution
Schéma d'Euler explicite :

$$
\boxed{X(t_{k+1}) = X(t_k) + \Delta t\, \bigl(A\, X(t_k) + B\, U\bigr)}
$$

L'approximation est justifiée si Δt est petit devant la plus petite constante de temps du système, c'est-à-dire devant 1/|λ|max(A) où les λi sont les valeurs propres de A (stabilité et précision de la méthode d'Euler explicite). Ici |λ|max ≈ 1,08·10⁻² s⁻¹, donc τmin ≈ 92 s ≫ Δt = 6 s : le pas de 6 s convient.

### Q25
#### Solution
Lignes 21 à 23 de la boucle (t en minutes, T en °C) :

```python
X = X + dt*(np.dot(A,X) + np.dot(B,U))
t.append((i+1)*dt/60)
T.append(X[2])
```

### Q26
#### Solution
- **DR1** (η en W en fonction du temps en min) : η = 0 avant t = 10 min ; η = 500 W de 10 min à 80 min (quatre personnes dans la pièce) ; η = 0 après 80 min. Tracé en échelons.
- **DR2** (Dm en kg/h) : Dm = 0 avant t = 40 min ; Dm = 3 500 kg/h de 40 min à 80 min (registre ouvert en grand) ; Dm = 0 après 80 min (climatisation coupée). Tracé en échelons.

### Q27
#### Solution
À t = 40 min, l'ouverture en grand du registre simule un échelon de débit Dm. Sur le DR3, la température décroît depuis sa valeur initiale avec une tangente horizontale à l'origine, puis tend de façon monotone vers une asymptote horizontale, sans dépassement ni oscillation : c'est la réponse indicielle caractéristique d'un **passe-bas du premier ordre**. Le modèle H(p) = H0/(1 + τp) est donc approprié.

### Q28
#### Solution
Méthode d'identification sur le DR3, en unités SI : l'échelon de débit vaut ΔDm = 3 500 kg/h = 0,972 kg/s.

Gain statique (régime permanent) :

$$
\boxed{H_0 = \frac{\Delta T(\infty)}{\Delta D_m}\ \text{en K·s/kg}}
$$

(signe négatif, car T diminue quand Dm augmente). Constante de temps : instant où ΔT(t) atteint 63 % de ΔT(∞) (ou τ = tr5%/3, ou intersection de la tangente à l'origine avec l'asymptote).

Limite : le DR3 est une image non lisible dans le texte extrait. Cohérence déductible du modèle matriciel (Q21) : à l'équilibre, T = [(g1/2 + g4)Te + g3 Tc + η]/(g1/2 + g3 + g4), ce qui donne environ 31,0 °C sans climatisation (η = 500 W) et 21,5 °C avec climatisation maximale, soit ΔT ≈ −9,4 °C pour ΔDm = 0,972 kg/s, d'où H0 ≈ −9,7 K·s/kg.

### Q29
#### Solution
Méthode : sur la figure 7, à la pression de fonctionnement choisie de 70 Pa, relever pour chaque inclinaison θ ∈ {0°, 15°, 30°, 45°, 60°} le débit du point de fonctionnement (intersection de la caractéristique du ventilateur et de celle de la conduite ; exemple donné : 3 000 tr/min et θ = 30° → 1 000 m³/h). Les deux ventilateurs doublent le débit. Convertir en débit massique (Dm = ρ Dv avec ρ ≈ 1,2 kg/m³), porter Dm = f(θ) sur le DR4, et modéliser par la droite affine :

$$
\boxed{D_m = K_R\, \theta + D}
$$

KR = pente de la droite, D = ordonnée à l'origine. Cohérence : registre fermé à θ = 90° → Dm = 0 → D = −90 KR. (Les valeurs numériques se lisent sur la figure 7, image non lisible dans le texte extrait : limite signalée dans la revue.)

## Partie V — Contrôle du débit d'air conditionné

### Q30
#### Solution
Fermeture géométrique de la boucle 0-1-4-3-0 : AB + BC + CD + DA = 0, avec AB = 1,3 x1, BC = 2,5 y0, CD = 2,8 x4 et DA = 1,8 x3 (paramétrage de l'annexe). Projection sur x0 et y0 :

$$
1{,}3\cos\theta_1 + 2{,}8\cos\theta_4 + 1{,}8\cos\theta_3 = 0
$$

$$
2{,}5 - 1{,}3\sin\theta_1 - 2{,}8\sin\theta_4 - 1{,}8\sin\theta_3 = 0
$$

Élimination de θ4 par somme des carrés (cos²θ4 + sin²θ4 = 1) :

$$
\boxed{f(\theta_1, \theta_3) = \bigl(1{,}3\cos\theta_1 + 1{,}8\cos\theta_3\bigr)^{2} + \bigl(2{,}5 - 1{,}3\sin\theta_1 - 1{,}8\sin\theta_3\bigr)^{2} - 2{,}8^{2} = 0}
$$

Cohérent avec la fonction f du tableau 4.

### Q31
#### Solution
Lignes 15 à 18 de la fonction dichotomie (a < b, f(a) et f(b) de signes contraires) :

```python
while b-a>eps :
    m=(a+b)/2
    if f(a)*f(m)>0 :
        a=m
    else :
        b=m
```

### Q32
#### Solution
La simulation (figure 8) donne une droite : θ = 90 + Kc θ1, avec θ et θ1 en degrés, et

$$
\boxed{K_c \approx -1 \quad\text{soit}\quad \theta \approx 90° - \theta_1}
$$

(car θm = 90 − θ1 pour les volets 1 et 2, θ = 45 + θ3 pour le volet 3, et la géométrie des biellettes donne θ3 ≈ 45° − θ1, donc θ ≈ θm).

### Q33
#### Solution
Système isolé : l'ensemble des pièces mobiles (les trois volets et les biellettes qui les relient). Bilan des puissances :

- **puissances extérieures** : action de l'air sur chaque volet (moments −MA(θm) z0 en A, −ME(θm) z0 en E, −MD(θ) z0 en D) et puissance motrice Pmoteur→1/0 = Cm θ̇m ;
- **puissances intérieures** : les liaisons sont parfaites, donc leur puissance est nulle.

$$
P_{ext} = C_m \dot{\theta}_m - M_A(\theta_m)\dot{\theta}_m - M_E(\theta_m)\dot{\theta}_m - M_D(\theta)\dot{\theta}
$$

$$
P_{int} = 0
$$

### Q34
#### Solution
Théorème de l'énergie cinétique : dEc/dt = Pext + Pint. Les faibles vitesses permettent de négliger l'énergie cinétique (Ec ≈ 0), donc Pext = 0 :

$$
C_m \dot{\theta}_m = M_A(\theta_m)\dot{\theta}_m + M_E(\theta_m)\dot{\theta}_m + M_D(\theta)\dot{\theta}
$$

Avec MA(θm) = ME(θm) = 0,4 θm et MD(θ) = 0,4 θ, et en prenant θm ≈ θ (donc θ̇m ≈ θ̇) :

$$
\boxed{C_m = f(\theta) = 1{,}2\, \theta}
$$

(θ en degrés, Cm en N·m). En linéarisant, la relation entrée-sortie du registre est :

$$
H_v(p) = \frac{\theta(p)}{C_m(p)} = \frac{1}{1{,}2} \approx 0{,}83\ °/(\text{N·m})
$$

$$
\boxed{H_v(p) \approx K_v = 0{,}8\ °/(\text{N·m})}
$$

Conclusion : le registre à volets se modélise par un gain pur Hv(p) = Kv, ce qui complète la chaîne de la figure 9.

## Partie VI — Régulation de la température

### Q35
#### Solution
Pour que le comparateur soustrait deux tensions de même échelle et que l'erreur soit nulle quand T = Tcons, l'adaptateur doit avoir le même gain que le capteur :

$$
\boxed{K_a = K_T = 0{,}05\ \text{V}/°\text{C}}
$$

Intérêt du correcteur PI : l'action proportionnelle accélère la réponse ; l'action intégrale annule l'écart statique, indispensable ici car les perturbations (T e = 28 °C, apports internes des occupants) laisseraient sinon une erreur permanente (exigence d'écart statique ≤ 1 %).

### Q36
#### Solution
Le pôle dominant de la FTBO est celui du bâtiment, 1 + τp. On pose Ti = τ (compensation du pôle dominant) :

$$
H_c(p)\, H(p) = \frac{K_i (1+\tau p)}{\tau p} \cdot \frac{H_0}{1+\tau p} = \frac{K_i H_0}{\tau p}
$$

La FTBO (sans les perturbations) vaut donc :

$$
\boxed{FTBO(p) = K_a K_T K_m K_v K_R \frac{K_i H_0}{\tau p} = \frac{K_{BO}}{p}}
$$

avec KBO = Ka KT Km Kv KR Ki H0/τ : forme canonique d'un intégrateur pur.

### Q37
#### Solution
FTBF = FTBO/(1 + FTBO) = KBO/(p + KBO) : unique pôle réel −KBO < 0, donc le système bouclé est **stable**. De plus, la FTBO = KBO/p offre une marge de phase de 90° et une marge de gain infinie, très supérieures aux exigences (45° et 12 dB).

### Q38
#### Solution
$$
\boxed{FTBF(p) = \frac{K_{BO}}{p + K_{BO}} = \frac{1}{1 + \dfrac{p}{K_{BO}}}}
$$

Forme canonique du premier ordre : gain statique 1, constante de temps 1/KBO.

### Q39
#### Solution
Pour un système du premier ordre en boucle fermée, tr5% ≈ 3/KBO. Le cahier des charges impose tr5% = 2 500 s :

$$
\frac{3}{K_{BO}} = 2500\ \text{s}
$$

$$
K_{BO} = 1{,}2\cdot 10^{-3}\ \text{s}^{-1}
$$

Avec KBO = 2·10⁻⁷ Ki :

$$
K_i = \frac{1{,}2\cdot 10^{-3}}{2\cdot 10^{-7}}
$$

$$
\boxed{K_i = 6{,}0\cdot 10^{3}}
$$

### Q40
#### Solution
Il faut ajouter un bloc de **saturation** [0 ; 90°] sur la voie θ (en sortie de Hv(p), ou sur la commande du moteur) pour modéliser la limitation θ ∈ [0, 90°]. Conséquence : dès que la commande exigerait θ hors de [0, 90°], le système n'est plus linéaire — la régulation est ralentie (temps de réponse allongé), un dépassement peut apparaître, et les critères de rapidité et d'amortissement du cahier des charges sont dégradés par rapport au modèle linéaire (avec aussi un risque d'emballement de l'action intégrale, « windup »).

### Q41
#### Solution
La simulation finale montre la température passer de 28 °C à 24 °C : écart statique nul grâce à l'action intégrale, temps de réponse à 5 % d'environ 2 500 s pour une variation de 4 °C (critère de rapidité réglé par Ki), dépassement limité (D1 ≤ 35 %), et marges de stabilité très supérieures aux exigences (marge de phase 90° ≥ 45°, marge de gain infinie ≥ 12 dB avec la compensation du pôle dominant). **Le cahier des charges de l'asservissement est respecté.** (La figure 10 étant une image non lisible dans le texte extrait, cette conclusion est fondée sur le modèle ; limite signalée dans la revue.)

## Bilan

- **Thermique du bâtiment** : premier principe en régime permanent sur un flux (Q10, Q11) ; échangeur à contre-courant modélisé par deux équations différentielles couplées, dont la différence est constante (Q13), ce qui donne Pren = dm cP (Te − T)/(1 + 2NKthL/(dm cP)) et une résistance thermique équivalente (Q15) ; efficacité de Carnot pour la machine ditherme (Q8).
- **Analogie électro-thermique** : loi des nœuds aux trois nœuds du schéma équivalent (Q20), mise sous forme Ẋ = A X + B U (Q21), avec R3 = 1/(Dm cP) variable (Q19) et η = Ppers (Q18).
- **Résolution numérique** : Euler explicite X(tk+1) = X(tk) + Δt(A X(tk) + B U), justifié si Δt ≪ τmin (Q24), complété en Python (Q22, Q23, Q25) ; identification d'un premier ordre par la réponse indicielle (Q27, Q28 : H0 = ΔT(∞)/ΔDm, τ à 63 %).
- **Registre à volets** : fermeture géométrique projetée puis élimination d'un angle (Q30), dichotomie (Q31), loi linéaire θ ≈ 90° − θ1 (Q32), bilan de puissances et TEC à vitesse négligeable donnant Cm = 1,2 θ et Hv(p) ≈ Kv = 0,8 °/(N·m) (Q33, Q34).
- **Asservissement** : adaptateur Ka = KT (Q35), correcteur PI avec Ti = τ pour compenser le pôle dominant → FTBO = KBO/p (Q36), FTBF du premier ordre stable (Q37, Q38), réglage tr5% ≈ 3/KBO = 2 500 s → Ki = 6,0·10³ (Q39), saturation [0 ; 90°] et ses conséquences (Q40), vérification du cahier des charges (Q41).
- **Limites** : questions appuyées sur des figures images non OCRisées (figures 2, 5, 7, 8, 10, DR1–DR4) traitées par la méthode et les réponses déductibles du texte (notamment η = 0,50 kW → 125 W/personne à 24 °C, et la cohérence des matrices A, B avec g3 = Dm cP) ; aucune valeur non déductible n'est inventée, les limites sont détaillées dans la revue.
