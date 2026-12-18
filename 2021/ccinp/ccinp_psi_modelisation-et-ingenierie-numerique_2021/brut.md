# CCINP PSI — Modélisation et ingénierie numérique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/34197230ac9abfe0555dfb71dbb736d6ddd7dfdb#diff-f5735a66a14407aeb7f1f27a43df4df7c1922a41cd960099d8a7103e79043ba0) |

## Présentation du sujet

Épreuve spécifique de la filière PSI du concours CCINP, session 2021 (PSI3MO, durée 4 h, calculatrices interdites). Le sujet (15 pages, une annexe, documents réponse DR1 à DR4) porte sur la **régulation à 24 °C d'une pièce d'un bâtiment par climatisation à débit d'air variable (DAV)**. Il comporte cinq parties et 41 questions :

- **Partie II** (Q1–Q4) : contexte du bâtiment climatisé, renouvellement d'air et échangeur thermique ;
- **Partie III** (Q5–Q16) : bilan des échanges thermiques (occupants, climatiseur, échangeur à plaques) ;
- **Partie IV** (Q17–Q28) : schéma électrique équivalent de la pièce, représentation d'état, résolution numérique par la méthode d'Euler en Python, identification d'un modèle du premier ordre ;
- **Partie V** (Q29–Q34) : modélisation du registre à volets (loi débit-angle, loi angle moteur-angle volet, dichotomie, couple moteur) ;
- **Partie VI** (Q35–Q41) : asservissement de température par correcteur PI, compensation du pôle dominant, réglage et vérification du cahier des charges (tableau 1).

Notions mobilisées : premier principe en thermique, échangeur à plaques à contre-courant, analogie thermique-électrocinétique, équations différentielles et forme matricielle, méthode d'Euler explicite, programmation Python (`numpy`), fonctions de transfert, correcteur PI, marges de stabilité, saturation.

**Lectures graphiques** : les questions Q5, Q6, Q28, Q29, Q32 et Q41 reposent sur des relevés de courbes (figures 2, 7, 8 et 10, DR3). Les valeurs lues sont données à quelques pour cent près : une copie qui s'en écarte légèrement reste juste si la démarche est la même.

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
Deux avantages : (1) **confort** — la température de chaque pièce se règle indépendamment des autres, alors que les apports thermiques (occupants, ensoleillement) diffèrent d'une pièce à l'autre ; (2) **économie d'énergie** — chaque pièce ne reçoit que le débit d'air conditionné dont elle a besoin (débit réduit ou nul dans une pièce inoccupée), ce qui limite la puissance demandée au climatiseur et au ventilateur. Un seul climatiseur, soufflant partout un air à la même température Tc, suffit alors pour tout le bâtiment.

## Partie III — Étude des principaux échanges thermiques

### Q5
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

### Q6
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
L'axe x est orienté de l'extérieur (x = 0) vers la pièce (x = L). Il y a N flux sortants : chacun transporte le débit dm/N, dans le sens des x décroissants. On applique le premier principe, en régime stationnaire, à l'air contenu dans la tranche [x, x + dx] d'un flux sortant : il y entre en x + dx à la température TFS(x + dx) et en sort en x à la température TFS(x). À travers les deux plaques qui le séparent des deux flux entrants voisins (effets de bord négligés), il reçoit la puissance 2 Kth dx (TFE − TFS). Le bilan enthalpique s'écrit :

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

### Q12
#### Solution
On écrit le même bilan sur la tranche [x, x + dx] d'un flux entrant, de débit dm/N. Deux signes changent par rapport à la Q11 : ce flux circule dans le sens des x croissants (il entre en x et sort en x + dx), et la puissance qu'il reçoit de ses deux voisins sortants est l'opposée de la précédente, 2 Kth dx (TFS − TFE). Ces deux changements de signe se compensent : on obtient l'équation (5), qui a le même second membre que (4) et le même paramètre λ.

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
La fenêtre et l'échangeur relient tous deux l'air de la pièce (température T) à l'extérieur (température Te). Ils sont soumis à la même différence de température Te − T, et les puissances qu'ils apportent à la pièce s'ajoutent : (Te − T)/Rfen à travers la fenêtre, et Pren = (Te − T)/Rth par le renouvellement d'air (Q15). Ce sont deux résistances en **parallèle** : leurs conductances s'ajoutent.

$$
\frac{1}{R_4} = \frac{1}{R_{\text{fen}}} + \frac{1}{R_{th}}
$$

$$
\boxed{R_4 = \frac{R_{\text{fen}}\, R_{th}}{R_{\text{fen}} + R_{th}}}
$$

Rfen désigne la résistance thermique de la fenêtre et Rth celle de l'échangeur (Q15). Le schéma de la figure 4 le confirme : R4 est branchée directement entre la source Te et le nœud 3.

### Q18
#### Solution
η est la **puissance thermique dégagée par les occupants** de la pièce (quatre personnes, Q6) :

$$
\boxed{\eta = P_{pers} \approx 0{,}50\ \text{kW}}
$$

C'est une source de courant car c'est une puissance (un flux thermique) injectée au nœud 3, indépendante des températures du modèle puisque Ppers est supposée constante (Q6).

### Q19
#### Solution
Pour une seule pièce, la relation (2) s'écrit Pclim = Dm cP (T − Tc), où Dm est le débit massique d'air conditionné injecté dans la pièce. Dans le schéma équivalent, la branche (R3, Tc) prélève au nœud de température T la puissance (T − Tc)/R3, qui est la puissance extraite de la pièce. Par identification :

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
Méthode d'Euler explicite : on confond la dérivée en tk avec le taux d'accroissement sur un pas.

$$
\boxed{X(t_{k+1}) \approx X(t_k) + \Delta t\, \dot{X}(t_k)}
$$

soit, avec l'équation (7) :

$$
X(t_{k+1}) \approx X(t_k) + \Delta t\, \bigl(A\, X(t_k) + B\, U\bigr)
$$

L'approximation (développement limité à l'ordre 1) est justifiée si Δt est petit devant la plus petite constante de temps du système, c'est-à-dire devant 1/|λ|max(A) où les λi sont les valeurs propres de A (stabilité et précision de la méthode d'Euler explicite). Ici |λ|max ≈ 1,08·10⁻² s⁻¹, donc τmin ≈ 92 s ≫ Δt = 6 s : le pas de 6 s convient.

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
- **DR1** (η en kW en fonction du temps en min) : η = 0 de 0 à 10 min ; η = 0,50 kW de 10 min à 80 min (quatre personnes dans la pièce) ; η = 0 de 80 à 120 min. Tracé en créneau.
- **DR2** (Dm en 10³ kg/h) : Dm = 0 de 0 à 40 min ; Dm = 3,5·10³ kg/h de 40 min à 80 min (registre ouvert en grand) ; Dm = 0 de 80 à 120 min (climatisation coupée). Tracé en créneau.

Ces deux créneaux expliquent la figure 5 : la température monte de 28 °C vers 29,3 °C à partir de 10 min, chute vers 22,7 °C à partir de 40 min, puis revient vers 28 °C après 80 min.

### Q27
#### Solution
À t = 40 min, l'ouverture en grand du registre impose un échelon de débit Dm. Sur le DR3, la température part avec une **pente non nulle** (rupture de pente nette à t = 40 min, sans tangente horizontale), puis décroît de façon monotone, sans dépassement ni oscillation, vers une asymptote horizontale. C'est l'allure exponentielle de la réponse indicielle d'un **passe-bas du premier ordre** ; une tangente horizontale à l'origine aurait signalé un ordre supérieur. Le modèle H(p) = H0/(1 + τp) est donc approprié.

Le modèle d'état est d'ordre 3, mais ses deux autres modes, liés aux murs et au mobilier, ont des constantes de temps de plusieurs heures (coefficients de A de l'ordre de 10⁻⁵ s⁻¹) : ils n'évoluent pratiquement pas pendant les dix minutes observées.

### Q28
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

## Partie V — Contrôle du débit d'air conditionné

### Q29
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

### Q30
#### Solution
Fermeture géométrique de la boucle 0-1-4-3-0 : AB + BC + CD + DA = 0, avec (paramétrage de l'annexe) AB = 1,3 l x1, BC = 2,8 l x4, CD = 1,8 l x3 et DA = −AD = −2,5 l y0. Après division par l, la projection sur x0 et y0 donne :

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
Lignes 15 à 18 de la fonction dichotomie (a < b, f(a) et f(b) de signes contraires), en quatre lignes comme dans le tableau 4 :

```python
while b-a>eps :
    m=(a+b)/2
    if f(a)*f(m)<=0 : b=m
    else : a=m
```

À chaque tour, la racine reste encadrée par [a, b], dont la longueur est divisée par deux. La boucle s'arrête quand b − a ≤ eps ; la ligne 19 renvoie alors a, valeur approchée de la racine à eps près.

### Q32
#### Solution
Sur la figure 8, θ décroît d'environ 92° pour θ1 = 0 jusqu'à environ 0° pour θ1 ≈ 90°. La courbe n'est pas exactement une droite (elle passe par θ ≈ 65° pour θ1 = 45°), mais le modèle imposé, θ = 90 + Kc θ1, part du bon point (θ ≈ 90° pour θ1 = 0). On choisit sa pente pour qu'il rejoigne aussi l'autre extrémité de la plage utile, θ ≈ 0° pour θ1 = 90° :

$$
\boxed{K_c \approx -1 \quad\text{soit}\quad \theta \approx 90° - \theta_1}
$$

(θ et θ1 en degrés, Kc sans dimension ; l'écart avec la courbe simulée atteint une vingtaine de degrés à mi-course). Comme θm = 90 − θ1, ce modèle revient à écrire θ ≈ θm : les trois volets tournent à peu près du même angle, ce que la Q34 utilise.

### Q33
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

Conclusion : le registre à volets se modélise par un gain pur Hv(p) = Kv. Avec la loi débit-angle de la Q29, la chaîne couple moteur → angle des volets → débit s'écrit Dm = KR Kv Cm + D : ce sont les blocs Hv(p), KR et D(p) du schéma de la figure 9.

## Partie VI — Régulation de la température

### Q35
#### Solution
Pour que le comparateur soustraie deux tensions de même échelle et que l'erreur soit nulle quand T = Tcons, l'adaptateur doit avoir le même gain que le capteur :

$$
\boxed{K_a = K_T = 0{,}05\ \text{V}/°\text{C}}
$$

Intérêt du correcteur PI : l'action proportionnelle accélère la réponse ; l'action intégrale annule l'écart statique. Elle est indispensable ici : sans elle, la boucle ouverte ne contient aucune intégration (classe 0), et les perturbations constantes (terme D du débit, température extérieure de 28 °C, apports des occupants) laisseraient une erreur permanente, alors que l'écart statique exigé est ≤ 1 %.

### Q36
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

### Q37
#### Solution
La FTBO = KBO/p, avec KBO > 0, a une phase constante de −90° : la marge de phase vaut 90° et la marge de gain est infinie (la phase n'atteint jamais −180°), très au-delà des exigences (45° et 12 dB). Le système bouclé est donc **stable**. On le retrouve sur la FTBF = KBO/(p + KBO) (Q38), dont l'unique pôle −KBO est réel négatif.

### Q38
#### Solution
Comme Ka = KT (Q35), le schéma se ramène à un retour unitaire et FTBF = FTBO/(1 + FTBO) :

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
Il faut ajouter un bloc de **saturation** [0 ; 90°] sur la voie θ (en sortie de Hv(p), ou sur la commande du moteur) pour modéliser la limitation θ ∈ [0, 90°]. Conséquence : dès que la commande exigerait θ hors de [0, 90°], le système n'est plus linéaire — la régulation est ralentie (temps de réponse allongé), un dépassement peut apparaître, et les critères de rapidité et d'amortissement du cahier des charges sont dégradés par rapport au modèle linéaire (avec aussi un risque d'emballement de l'action intégrale, « windup »). La précision n'est pas touchée : l'angle d'équilibre (une trentaine de degrés avec les valeurs des Q28 et Q29) reste dans la plage permise, et l'action intégrale annule toujours l'écart statique.

### Q41
#### Solution
Lecture de la figure 10 (la température passe de 28 °C à 24 °C, soit une variation de 4 °C) :

- **Précision** : la température se stabilise à 24 °C. L'écart statique est nul (action intégrale), donc inférieur à 1 % : critère respecté.
- **Rapidité** : la bande à ±5 % de la variation est 24 ± 0,2 °C. La température y entre définitivement vers t ≈ 2 000 s, quand elle repasse par 23,8 °C en remontant : tr5% ≈ 2 000 s < 2 500 s, critère respecté.
- **Amortissement** : la température descend jusqu'à environ 22,7 °C (vers t ≈ 350 s) avant de remonter, soit D1 ≈ (24 − 22,7)/4 ≈ 32 % < 35 % : critère respecté, de peu.
- **Stabilité** : la réponse converge sans oscillation entretenue, et le modèle linéaire donne une marge de phase de 90° et une marge de gain infinie (Q37) : critères respectés.

**Le cahier des charges de l'asservissement est respecté**, avec peu de marge sur le dépassement et sur la rapidité. Le dépassement n'est pas prévu par la FTBF du premier ordre de la Q38, établie sans les perturbations. Il s'explique par le terme constant D de la loi de débit et par la saturation : au départ le registre est grand ouvert (θ = 0), le débit D fait chuter la température avec la constante de temps de la pièce (τ ≈ 90 s), bien plus vite que la boucle ne réagit (1/KBO ≈ 830 s) ; l'action intégrale referme ensuite lentement les volets et ramène la température à 24 °C.

## Bilan

- **Thermique du bâtiment** : premier principe en régime permanent sur un flux (Q10, Q11) ; échangeur à contre-courant modélisé par deux équations différentielles couplées, dont la différence est constante (Q13), ce qui donne Pren = dm cP (Te − T)/(1 + 2NKthL/(dm cP)) et une résistance thermique équivalente (Q15) ; efficacité de Carnot pour la machine ditherme (Q8).
- **Analogie électro-thermique** : fenêtre et échangeur en parallèle pour R4 (Q17), loi des nœuds aux trois nœuds du schéma équivalent (Q20), mise sous forme Ẋ = A X + B U (Q21), avec R3 = 1/(Dm cP) variable (Q19) et η = Ppers (Q18).
- **Résolution numérique** : Euler explicite X(tk+1) = X(tk) + Δt(A X(tk) + B U), justifié si Δt ≪ τmin (Q24), complété en Python (Q22, Q23, Q25) ; identification d'un premier ordre sur la réponse indicielle du DR3 (Q27, Q28 : H0 = ΔT(∞)/ΔDm ≈ −6,8 K·s·kg⁻¹, τ ≈ 90 s lu à 63 %).
- **Registre à volets** : loi débit-angle affine relevée à 70 Pa, KR ≈ −27 m³·h⁻¹ par degré et D ≈ 2,6·10³ m³·h⁻¹ pour deux ventilateurs (Q29), fermeture géométrique projetée puis élimination d'un angle (Q30), dichotomie (Q31), loi linéaire θ ≈ 90° − θ1 (Q32), bilan de puissances et TEC à vitesse négligeable donnant Cm = 1,2 θ et Hv(p) ≈ Kv = 0,8 °/(N·m) (Q33, Q34).
- **Asservissement** : adaptateur Ka = KT (Q35), correcteur PI avec Ti = τ pour compenser le pôle dominant → FTBO = KBO/p avec KBO = KT Km Kv KR Ki H0/τ (Q36), FTBF du premier ordre stable (Q37, Q38), réglage tr5% ≈ 3/KBO = 2 500 s → Ki = 6,0·10³ (Q39), saturation [0 ; 90°] et ses conséquences (Q40), cahier des charges vérifié sur la figure 10 : écart statique nul, tr5% ≈ 2 000 s, D1 ≈ 32 % (Q41).
- **Lectures graphiques** : les valeurs relevées sur les figures 2, 7, 8 et 10 et sur le DR3 (Q5, Q6, Q28, Q29, Q32, Q41) sont connues à quelques pour cent près.
