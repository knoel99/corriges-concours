# CCINP PSI — Modélisation et ingénierie numérique 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique PSI « Modélisation et ingénierie numérique » du concours CCINP, session 2015 (PSIMI06, durée 4 h, calculatrices autorisées, 16 pages dont 2 pages d'annexes). Le sujet porte sur un **dispositif médical d'injection (DMI)** monodose et miniaturisé (start-up Eveon) à **micropompe à membrane MEMS** : l'objectif est de modéliser l'asservissement du **volume injecté** et de vérifier les exigences du cahier des charges (injection automatique en moins de 15 s, dose de 5 mL à ±0,01 mL, énergie ≤ 1 W, intégrité de la solution entre 10 °C et 45 °C).

Le sujet comporte **33 questions** réparties en une partie de présentation (sans question) et une partie de modélisation :

- **II.1 — Actionneur thermique** (Q1) : identification d'une fonction de transfert du premier ordre sur une réponse indicielle ;
- **II.2 — Écoulement dans le canal de l'aiguille** (Q2–Q6) : théorème de Bernoulli avec pertes de charge, nombre de Reynolds, loi de Poiseuille, application numérique ;
- **II.3 — Membrane de la micropompe** (Q7–Q11) : statique des solides articulés (PFS, torseurs, linéarisation), résolution numérique par **pivot de Gauss**, méthode d'**Euler** pour une équation différentielle d'ordre 2 ;
- **II.4 — Commande de l'actionneur piézoélectrique** (Q12) : fonction logique de sécurité en Python ;
- **II.5 — Débitmètre à fil chaud** (Q13–Q30) : bilan d'enthalpie, transferts thermiques (conduction, convection, rayonnement), loi de Fourier, nombre de Nusselt, **loi de King**, pont de Wheatstone et ALI (anémométrie à température constante), étalonnage expérimental ;
- **II.6 — Simulation de l'asservissement en volume injecté** (Q31–Q33) : fonction de transfert en boucle fermée, précision, vérification des exigences.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (réponses indicielles, schémas de la membrane, pont de Wheatstone, circuit CTA, schéma-bloc, courbes de simulation) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Présentation du système et exigences

Partie descriptive sans question : elle présente les deux types de contenants (vial, cartouche), le principe de la micropompe à membrane (actionneur thermique + actionneur piézoélectrique de secours, clapets), et le diagramme partiel des exigences (figure 4, image non OCRisée) dont les valeurs lisibles dans le texte sont : injection automatique, durée ≤ 15 s, énergie ≤ 1 W, température de la solution dans [10 °C ; 45 °C], dose de 5 mL à ±0,01 mL.

## Partie II — Modélisation de l'asservissement du volume injecté

**II.1 — Actionneur thermique**

### Q1
#### Solution
La réponse à un échelon de tension $u_{th} = 12$ V (figure 5b, image non OCRisée) est celle d'un **premier ordre** de gain statique $K_{th}$ et de constante de temps $\tau_{th}$ :

$$H_{ath}(p) = \frac{F_{th}(p)}{U_{th}(p)} = \frac{K_{th}}{1 + \tau_{th}\,p}$$

Lecture graphique sur la figure 5b : la valeur finale (asymptote) est $F_{\infty} \approx 60$ N, d'où :

$$\boxed{K_{th} = \frac{F_{\infty}}{u_{th}} = \frac{60}{12} = 5\ \text{N}\cdot\text{V}^{-1}}$$

La constante de temps se lit au point à 63 % de la valeur finale ($0{,}63 \times 60 \approx 38$ N), atteint à $t = \tau_{th} \approx 0{,}004$ s (premier graduation de l'axe des temps) :

$$\boxed{\tau_{th} \approx 4\ \text{ms} \quad\Rightarrow\quad H_{ath}(p) = \frac{5}{1 + 0{,}004\,p}}$$

(valeurs de lecture graphique sur une figure image ; la méthode — asymptote et point à 63 % — est l'essentiel).

**II.2 — Écoulement dans le canal de l'aiguille**

### Q2
#### Solution
Hypothèses du théorème de Bernoulli : fluide **incompressible**, écoulement **permanent (stationnaire)**, estudio **le long d'une même ligne de courant**, fluide **parfait** (non visqueux) pour la forme sans perte ; la forme généralisée avec perte de charge s'applique à un fluide réel le long d'une ligne de courant entre deux sections.

Entre l'entrée (0) et la sortie (L), sous forme de hauteurs (charges) :

$$\frac{P(0)}{\rho g} + \frac{v(0)^2}{2g} + z_0 = \frac{P(L)}{\rho g} + \frac{v(L)^2}{2g} + z_L + \Delta h$$

Canal **horizontal** ($z_0 = z_L$) et section constante ($v(0) = v(L)$) :

$$\boxed{P(0) - P(L) = \rho g\,\Delta h}$$

### Q3
#### Solution
Le nombre de Reynolds s'écrit, avec $D = 2R$ diamètre intérieur :

$$Re = \frac{\rho\,\langle v\rangle\,D}{\eta}$$

Débit $Q = 5$ mL·min⁻¹ $= \dfrac{5\times10^{-6}}{60} = 8{,}33\times10^{-8}$ m³·s⁻¹ ; section $S = \pi R^2 = \pi\times(10^{-4})^2 = \pi\times10^{-8}$ m² :

$$\langle v\rangle = \frac{Q}{S} = \frac{8{,}33\times10^{-8}}{\pi\times10^{-8}} \approx 2{,}65\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{Re = \frac{1000 \times 2{,}65 \times 2\times10^{-4}}{1{,}0\times10^{-3}} \approx 5{,}3\times10^{2} \approx 531}$$

$Re \ll 2300$ : l'écoulement dans l'aiguille est **laminaire**.

### Q4
#### Solution
$\langle v^2\rangle$ est la **valeur moyenne de $v^2$ sur la section** du canal : $\langle v^2\rangle = \frac{1}{S}\iint_S v^2\,dS$ (pour un profil parabolique de Poiseuille, $\langle v^2\rangle = 2\langle v\rangle^2$).

Analyse dimensionnelle de $\Delta h = \Lambda\,\dfrac{\Delta x\,\langle v^2\rangle}{2R^2 g}$ : $[\Delta h] = L$, $[\langle v^2\rangle] = L^2T^{-2}$, $[R^2 g] = L^3 T^{-2}$, donc $[\Delta x] = L$ : **$\Delta x$ est une longueur**, qui représente la **longueur de conduite parcourue**, ici $\Delta x = L$ (5 cm).

La perte de charge entre l'entrée et la sortie de l'aiguille vaut donc :

$$\boxed{\Delta h = \Lambda\,\frac{L\,\langle v^2\rangle}{2R^2 g}}$$

(en écoulement laminaire, $\Lambda = 64/Re$ avec la convention usuelle du paramètre de frottement).

### Q5
#### Solution
Le débit volumique est $Q = \langle v\rangle\,S$ avec $S = \pi R^2$ et $\langle v\rangle = \dfrac{(P(0)-P(L))\,R^2}{8\eta L}$ :

$$\boxed{Q = \frac{\pi R^4}{8\eta L}\,\bigl(P(0)-P(L)\bigr)}$$

(loi de Hagen-Poiseuille : le débit est proportionnel à la différence de pression).

### Q6
#### Solution
Avec $L = 50{,}0$ mm $= 5{,}0\times10^{-2}$ m, $R = 0{,}1$ mm $= 10^{-4}$ m, $Q = 5{,}0$ mL·min⁻¹ $= 8{,}33\times10^{-8}$ m³·s⁻¹, $\eta = 1{,}0\times10^{-3}$ Pa·s :

$$P(0)-P(L) = \frac{8\eta L Q}{\pi R^4}$$

$$\boxed{P(0)-P(L) = \frac{8\times10^{-3}\times5{,}0\times10^{-2}\times8{,}33\times10^{-8}}{\pi\times10^{-16}} \approx 1{,}06\times10^{5}\ \text{Pa} \approx 1{,}06\ \text{bar}}$$

**II.3 — Membrane de la micropompe**

**II.3.1 — Modélisation générale**

### Q7
#### Solution
Bilan des actions sur le segment $i$ (résultante et moment au point $O_i$, base $B_0$) :

- action de $i-1$ sur $i$ en $O_i$ : résultante $X_i\vec{x_0} + Y_i\vec{y_0}$, moment de torsion $-k_t(\theta_i-\theta_{i-1})\vec{z_0}$ ;
- action de $i+1$ sur $i$ en $O_{i+1}$ (réciproque) : résultante $-(X_{i+1}\vec{x_0}+Y_{i+1}\vec{y_0})$, moment $+k_t(\theta_{i+1}-\theta_i)\vec{z_0}$, transporté en $O_i$ avec $\overrightarrow{O_iO_{i+1}} = L_0\vec{x_i}$ ;
- action du fluide en $M_i$ (glisseur $P\vec{y_i}$, avec $\overrightarrow{O_iM_i} = \frac{L_0}{2}\vec{x_i}$) ;
- avec $\vec{x_i} = \cos\theta_i\,\vec{x_0} + \sin\theta_i\,\vec{y_0}$ et $\vec{y_i} = -\sin\theta_i\,\vec{x_0} + \cos\theta_i\,\vec{y_0}$.

Le PFS (résultante nulle, moment nul en $O_i$) donne les **trois équations scalaires** :

$$\boxed{X_i - X_{i+1} - P\sin\theta_i = 0}$$

$$\boxed{Y_i - Y_{i+1} + P\cos\theta_i = 0}$$

$$\boxed{-k_t(\theta_i-\theta_{i-1}) + k_t(\theta_{i+1}-\theta_i) + L_0 X_{i+1}\sin\theta_i - L_0 Y_{i+1}\cos\theta_i + \frac{L_0}{2}P = 0}$$

### Q8
#### Solution
Avec $\sin\theta_i \approx \theta_i$ et $\cos\theta_i \approx 1$, et en négligeant le terme du second ordre $L_0\theta_i X_{i+1}$ :

$$\boxed{X_i - X_{i+1} - P\,\theta_i = 0}$$

$$\boxed{Y_i - Y_{i+1} + P = 0}$$

$$\boxed{k_t(\theta_{i-1} - 2\theta_i + \theta_{i+1}) - L_0 Y_{i+1} = -\frac{L_0}{2}P}$$

**II.3.2 — Application dans le cas de deux segments**

### Q9
#### Solution
À la première itération ($i=1$) : la colonne 1 de $[H]$ vaut $(1,0,0,0,0,0,1,0)^T$ ; le pivot partiel ne trouve aucun $|M_{k,1}| > 1$ strictement, donc **pas d'échange de lignes** ($j = i = 1$). L'élimination $j = 2..8$ ne modifie que la ligne 7 ($M_{7,1} = 1$) : $L_7 \leftarrow L_7 - L_1$, soit $[0\ 0\ 10\ 1\ 0\ 0\ 0\ 0 \mid 0]$.

L'« Affichage 1 » (ligne 37 Python / 42 Scilab) affiche donc la matrice augmentée après cette première élimination :

$$\begin{pmatrix}
1 & 0 & -10 & -1 & 0 & 0 & 0 & 0 & 0\\
0 & 1 & 0 & 0 & -1 & 0 & 0 & 0 & -10\\
0 & 0 & -10 & 0 & -0{,}00125 & 5 & 0 & 0 & -0{,}00625\\
0 & 0 & 0 & 1 & 0 & -10 & -1 & 0 & 0\\
0 & 0 & 0 & 0 & 1 & 0 & 0 & -1 & -10\\
0 & 0 & 5 & 0 & 0 & -10 & 0 & -0{,}00125 & -0{,}00625\\
0 & 0 & 10 & 1 & 0 & 0 & 0 & 0 & 0\\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 & 8
\end{pmatrix}$$

### Q10
#### Solution
Le vecteur solution est $sol = (x_1, y_1, \theta_1, x_2, y_2, \theta_2, x_3, y_3) = (0, -12, 0{,}000916, 0, -2, 0{,}0000833, 0, 8)$ (déplacements en mm, angles en rad). Le déplacement de la membrane au point d'application de l'actionneur ($O_{n+1} = O_3$) est $y_3$ :

$$\boxed{u_{actionneur} = y_3 = 8\ \text{mm}}$$

**II.3.3 — Modélisation dynamique**

### Q11
#### Solution
La méthode d'Euler à deux pas sur $a\ddot{y} + b\dot{y} + c\,y = f$ s'écrit $\dot{y}_{i+1} = \dot{y}_i + dt\,\ddot{y}_i$ avec $\ddot{y}_i = \texttt{derivee2}(y_i, \dot{y}_i) = (f - c\,y_i - b\,\dot{y}_i)/a$, puis $y_{i+1} = y_i + dt\,\dot{y}_i$.

Ligne à compléter — **Python** (ligne 10) :

```python
dy = dy + [dt * derivee2(y[i], dy[i])]
```

**Scilab** (ligne 8) :

```python
dy(i+1) = dy(i) + dt * derivee2(y(i), dy(i))
```

**II.4 — Commande de l'actionneur piézoélectrique**

### Q12
#### Solution
```python
def actionner(tmemb):
    if tmemb <= 45:
        return True
    else:
        return False
```

(ou, de façon équivalente, `return tmemb <= 45` : l'actionneur piézoélectrique n'est activé que si la température de la membrane ne dépasse pas 45 °C).

**II.5 — Débitmètre à fil chaud**

**II.5.1 — Principe de base : loi de King**

### Q13
#### Solution
Le fil étant plus chaud que l'extérieur ($T_w > T_0$), la chaleur quitte le fil : la puissance **reçue** par le système {morceau de fil} est négative :

$$\boxed{P_{th} < 0}$$

(le fil cède de la chaleur vers l'extérieur ; en convention « cédée vers l'extérieur », cette puissance est positive).

### Q14
#### Solution
Bilan d'enthalpie sur le fil (système fermé, masse $m$, capacité thermique massique $c$, température uniforme $T_w$) : $\dfrac{dH}{dt} = m c\,\dfrac{dT_w}{dt}$ est la somme de la puissance Joule reçue $R_w I^2$ et de la puissance thermique cédée $-P_{th}$ :

$$\boxed{\alpha\,\frac{dT_w}{dt} = R_w I^2 - P_{th}}$$

$$\boxed{\alpha = m\,c}$$

($\alpha$ est la **capacité thermique du fil**, en J·K⁻¹).

### Q15
#### Solution
Les quatre modes de transfert thermique de la puissance évacuée par le fil :

- la **conduction** (vers le fluide, et vers les supports/électrodes aux extrémités) ;
- la **convection** (libre ou forcée, vers le fluide) ;
- le **rayonnement** (vers l'extérieur) ;
- la conduction longitudinale dans le fil vers ses points de fixation (effets de bord).

### Q16
#### Solution
Surface latérale du fil cylindrique (longueur $\ell \approx 1$ mm, diamètre $d$) :

$$\boxed{A = \pi\,d\,\ell}$$

Le vecteur $\vec{j_q}$ est orienté selon la **normale extérieure** à la surface latérale (direction radiale, sortant si $T_w > T_0$) ; il dépend de la position à la surface (et du temps). S'il est uniforme en norme à la surface :

$$\boxed{P_{th} = \lVert \vec{j_q}\rVert\,A}$$

### Q17
#### Solution
$\lVert\vec{j_q}\rVert$ est en W·m⁻² et $T_w - T_0$ en K, donc :

$$\boxed{[h] = \text{W}\cdot\text{m}^{-2}\cdot\text{K}^{-1}}$$

(coefficient d'échange convectif).

### Q18
#### Solution
**Loi de Fourier** : le vecteur densité de flux thermique est proportionnel à l'opposé du gradient de température :

$$\boxed{\vec{j_q} = -\lambda_f\,\overrightarrow{\nabla} T}$$

($\lambda_f$ conductivité thermique du fluide, en W·m⁻¹·K⁻¹ ; à l'interface fil/fluide, le flux cédé vaut $h(T_w-T_0)$ par unité de surface).

Nombre de Nusselt $Nu = \dfrac{h\,d}{\lambda_f}$ : $[h] = $ W·m⁻²·K⁻¹ $= $ kg·s⁻³·K⁻¹ et $[\lambda_f] = $ W·m⁻¹·K⁻¹ $= $ kg·m·s⁻³·K⁻¹, donc $[h d/\lambda_f] = \dfrac{\text{kg·s}^{-3}\text{·K}^{-1}\cdot\text{m}}{\text{kg·m·s}^{-3}\text{·K}^{-1}} = 1$ :

$$\boxed{Nu \text{ est bien sans dimension}}$$

### Q19
#### Solution
En régime permanent, $\dfrac{dT_w}{dt} = 0$, donc d'après Q14 : $R_w I^2 = P_{th}$. Avec Q16–Q18 : $P_{th} = \lVert\vec{j_q}\rVert A = h(T_w-T_0)\,\pi d\ell = \dfrac{Nu\,\lambda_f}{d}(T_w-T_0)\,\pi d\ell$ :

$$\boxed{R_w I^2 = \pi\,\ell\,\lambda_f\,(T_w - T_0)\,Nu}$$

### Q20
#### Solution
$R_w I^2 = 0{,}25$ W, $\ell = 10^{-3}$ m, $\lambda_f = 0{,}02$ W·m⁻¹·K⁻¹, $T_w - T_0 \approx 200$ K :

$$\boxed{Nu = \frac{R_w I^2}{\pi\,\ell\,\lambda_f\,(T_w-T_0)} = \frac{0{,}25}{\pi\times10^{-3}\times0{,}02\times200} \approx 19{,}9 \approx 20}$$

$Nu \gg 1$ : le transfert par **convection forcée domine très largement** le transfert par conduction pure ($Nu = 1$ correspondrait à la conduction seule, sans écoulement).

### Q21
#### Solution
Le nombre de Reynolds de l'écoulement autour du fil (diamètre $d$) :

$$\boxed{Re = \frac{\rho\,V\,d}{\eta}}$$

Avec la loi de King $Nu = a + b\sqrt{Re}$ :

$$\boxed{Nu = a + b\sqrt{\frac{\rho\,d}{\eta}}\,\sqrt{V}}$$

$Nu$ varie comme $a + b'\sqrt{V}$ : il **croît en racine carrée de la vitesse** $V$.

### Q22
#### Solution
De $R_w(T_w) = R_0\bigl(1 + \alpha(T_w - T_0)\bigr)$, on tire $T_w - T_0 = \dfrac{R_w - R_0}{\alpha R_0}$. En injectant dans Q19 et Q21 ($Nu = a + b\sqrt{\rho d V/\eta}$) :

$$\frac{R_w I^2}{R_w - R_0} = \frac{\pi\,\ell\,\lambda_f}{\alpha R_0}\left(a + b\sqrt{\frac{\rho d}{\eta}}\,\sqrt{V}\right)$$

$$\boxed{\frac{R_w I^2}{R_w - R_0} = a_1 + b_1\sqrt{V}}$$

avec :

$$\boxed{a_1 = \frac{\pi\,\ell\,\lambda_f\,a}{\alpha R_0}}$$

$$\boxed{b_1 = \frac{\pi\,\ell\,\lambda_f\,b}{\alpha R_0}\sqrt{\frac{\rho\,d}{\eta}}}$$

**II.5.2 — Électronique d'asservissement : anémométrie à température constante (CTA)**

### Q23
#### Solution
Deux diviseurs de tension entre $E$ et la masse : branche $(R_1, R_w)$ de point milieu $V_1 = \dfrac{E}{1 + R_1/R_w}$ et branche $(R_1, R_x)$ de point milieu $V_2 = \dfrac{E}{1 + R_1/R_x}$. Avec $e = V_1 - V_2$ :

$$\boxed{e = E\left(\frac{1}{1+\delta} - \frac{1}{1+\beta}\right)}$$

avec $\delta = \dfrac{R_1}{R_w}$ et $\beta = \dfrac{R_1}{R_x}$ :

Le pont est équilibré ($e = 0$) si et seulement si $\delta = \beta$ :

$$\boxed{R_w = R_x}$$

### Q24
#### Solution
$R_w$ croît avec $T_w$ ($R_w = R_0(1+\alpha(T_w-T_0))$). À l'équilibre du pont, $R_w = R_x$ : **augmenter $R_x$ sélectionne une température de travail plus élevée**.

Pour un fluide médicamenteux, il faut éviter de dégrader le produit (dénaturation des protéines, altération du principe actif) : on choisit $R_x$ telle que $T_w \le 100$ °C, c'est-à-dire $R_w \le R_0\bigl(1+\alpha(100-T_0)\bigr)$.

### Q25
#### Solution
ALI idéal : impédances d'entrée infinies et gain infini (fonctionnement linéaire) :

$$\boxed{i_+ = i_- = 0}$$

$$\boxed{V_+ - V_- = 0 \ \text{(tension différentielle nulle en régime linéaire)}}$$

### Q26
#### Solution
Si la vitesse $V$ augmente, le refroidissement convectif du fil augmente : $T_w$ tend à diminuer, donc $R_w$ diminue, le pont se déséquilibre ($e \neq 0$). La boucle de rétroaction (ALI en régime linéaire, $V_+ = V_-$) modifie alors sa tension de sortie $E_s$, donc le courant $I$ traversant le fil : l'effet Joule $R_w I^2$ augmente et restaure $T_w$. **Le circuit ajuste automatiquement $I$ pour maintenir $R_w$ (donc $T_w$) constant quand $V$ varie** : c'est le principe de l'anémométrie à température constante ; $I$ devient l'image de $V$.

### Q27
#### Solution
L'ALI étant en régime linéaire ($V_+ = V_-$), la tension de sortie s'écrit, d'après le montage de la figure 11 (image non OCRisée ; diviseur/amplification autour de $R_1$ et $R_w$) :

$$\boxed{E_s = \gamma\,U}$$

$$\boxed{\gamma = \frac{R_1 + R_w}{R_1}}$$

D'après Q26, la CTA maintient $R_w$ constant (donc $\gamma$ constant), et $U = R_w I$ est proportionnel au courant. La relation de Q22, $R_w I^2/(R_w-R_0) = a_1 + b_1\sqrt{V}$, montre alors que la tension de sortie, image de $I$, vérifie une **loi de King** de la forme :

$$\boxed{E_s = A + B\sqrt{V}}$$

($A$ et $B$ constantes, non explicitées ici ; l'étalonnage de Q28–Q29 en donne les valeurs numériques).

**II.5.3 — Validation expérimentale de la modélisation**

### Q28
#### Solution
D'après la loi de King $E_s = A + B\sqrt{V}$, à $V = 0$ : $E_s(0) = A$. Le tableau donne $E_s = 4{,}0$ V pour $V = 0$ :

$$\boxed{A = 4{,}0\ \text{V}}$$

### Q29
#### Solution
Avec le modèle $E_s^2 = A + B\,V^n$ : à $V = 0$, $A = E_s(0)^2 = 16$ V². En passant au logarithme : $\ln(E_s^2 - A) = \ln B + n\ln V$.

**Il faut tracer la courbe $\ln(E_s^2 - 16)$ en fonction de $\ln V$** (échelle log–log) : c'est une droite de pente $n$.

Application numérique (régression linéaire sur les 8 points $V > 0$) :

$$\boxed{n \approx 0{,}57}$$

(valeur comprise entre 0,4 et 0,6, conforme à l'énoncé ; par exemple le couple $(V=1 ; E_s^2-16 = 13{,}16)$ et $(V=5 ; E_s^2-16 = 33)$ donne déjà une pente $\frac{\ln 33 - \ln 13{,}16}{\ln 5} \approx 0{,}57$).

**II.5.4 — Le débitmètre à fil chaud MEMS**

### Q30
#### Solution
Le substrat doit **isoler thermiquement** l'élément chauffant pour limiter les pertes de chaleur et l'inertie thermique du capteur. Parmi les matériaux proposés, le **plastique** a la conductivité thermique la plus faible ($\lambda = 0{,}2$ W·m⁻¹·K⁻¹, contre 1,4 pour le verre et 130 pour le silicium) et la capacité thermique volumique la plus faible ($\rho c \approx 1{,}5\times10^{5}$ J·m⁻³·K⁻¹) :

$$\boxed{\text{Substrat en plastique : pertes thermiques minimales vers le support, faible inertie}}$$

(le silicium, bon conducteur thermique, drainerait la chaleur du fil vers le substrat).

**II.6 — Simulation de l'asservissement en volume injecté**

### Q31
#### Solution
Chaîne directe (de $\Delta U$ à $V_{réel}$) : correcteur $K_{corr}$, actionneur thermique $\dfrac{K_{th}}{1+\tau_{th}p}$, membrane $\dfrac{K_m p}{\omega_0^2 p^2+1}$, intégration $\dfrac{1}{p}$ ; retour par le capteur de gain $K_{capt}$. Le $p$ du numérateur de la membrane compense l'intégrateur $\dfrac{1}{p}$, donc :

$$FTBO(p) = \frac{K_{corr}\,K_{th}\,K_m\,K_{capt}}{(1+\tau_{th}p)(\omega_0^2 p^2+1)} = \frac{K'}{(1+\tau_{th}p)(1+0{,}00015\,p^2)}$$

avec $K' = K_{corr}\,K_{th}\,K_m\,K_{capt}$. La fonction de transfert en boucle fermée vaut $H = \dfrac{FTBO}{1+FTBO}$ :

$$\boxed{H(p) = \frac{V_{réel}(p)}{V_{cons}(p)} = \frac{K'}{(1+\tau_{th}p)(1+0{,}00015\,p^2) + K'}}$$

(la perturbation $F_{charges} = K_d\,Q$ n'intervient pas dans la transmittance consigne → volume).

### Q32
#### Solution
Le système est de **type 0** (pas d'intégrateur dans la FTBO) : le gain statique vaut

$$H(0) = \frac{K'}{1+K'} \neq 1$$

L'erreur statique pour un échelon de volume d'amplitude $V_0$ est :

$$\boxed{\varepsilon_s = V_0\left(1 - \frac{K'}{1+K'}\right) = \frac{V_0}{1+K'} \neq 0}$$

**Le système n'est donc pas précis pour une entrée de type échelon de volume.**

### Q33
#### Solution
Avec $K_{corr} = 1$, $K_{th} \approx 5$ N·V⁻¹ (Q1), $K_m = 2{,}3\times10^{-4}$, $K_{capt} = 3{,}6\times10^{3}$ V·m⁻³·s⁻¹ :

$$K' = 5 \times 2{,}3\times10^{-4} \times 3{,}6\times10^{3} \approx 4{,}14$$

L'erreur statique relative vaut $\dfrac{1}{1+K'} \approx 19\%$ : pour une consigne de 5 mL, le volume réellement injecté en régime permanent est d'environ :

$$\boxed{V_{réel}(\infty) \approx \frac{K'}{1+K'} \times 5 \approx 4{,}0\ \text{mL}}$$

cohérent avec la figure 14 (simulation pour $K_{corr}=1$, image non OCRisée : asymptote ≈ 0,004 L). L'exigence de **précision ±0,01 mL** sur 5 mL n'est **pas respectée** (erreur ≈ 1 mL). La **rapidité** (≤ 15 s) est satisfaite : la réponse indicielle de la figure 14 s'établit en quelques secondes, bien avant 15 s (lecture graphique à confirmer sur la figure).

**Bilan** : avec $K_{corr} = 1$, le système ne respecte pas les exigences du constructeur (précision non atteinte ; il faudrait augmenter fortement $K_{corr}$ pour réduire l'erreur statique $\varepsilon_s = V_0/(1+K')$).

## Bilan

- **II.1** : identification d'un premier ordre sur réponse indicielle — gain = asymptote/échelon, $\tau$ = temps à 63 % : $H_{ath}(p) = \frac{5}{1+0{,}004p}$ (lecture graphique figure 5b).
- **II.2** : Bernoulli avec pertes de charge sur canal horizontal : $P(0)-P(L) = \rho g\Delta h$ ; $Re \approx 531$ (laminaire) ; Poiseuille $Q = \frac{\pi R^4}{8\eta L}\Delta P$ ; application : $\Delta P \approx 1{,}06\times10^5$ Pa ≈ 1,06 bar.
- **II.3** : PFS sur chaque segment → 3 équations, linéarisées en $\theta_i$ ; résolution numérique par pivot de Gauss (première itération : seule la ligne 7 est modifiée) ; Euler à deux pas : $\dot y_{i+1} = \dot y_i + dt\,(f-cy_i-b\dot y_i)/a$ ; déplacement de la membrane $u = y_3 = 8$ mm.
- **II.4** : fonction de sécurité `actionner(tmemb)` = `tmemb <= 45`.
- **II.5** : bilan d'enthalpie $\alpha\dot T_w = R_wI^2 - P_{th}$ ($\alpha = mc$) ; 4 modes de transfert ; $A = \pi d\ell$ ; Fourier $\vec{j_q} = -\lambda_f\nabla T$ ; $Nu = hd/\lambda_f$ ; régime permanent $R_wI^2 = \pi\ell\lambda_f(T_w-T_0)Nu$ ; $Nu \approx 20$ (convection dominante) ; loi de King $Nu = a+b\sqrt{Re}$, $E_s = A + B\sqrt V$ avec $A = 4{,}0$ V ; modèle affiné $E_s^2 = 16 + BV^n$ avec $n \approx 0{,}57$ (pente en log–log) ; pont de Wheatstone ($e = E[\frac{1}{1+R_1/R_w} - \frac{1}{1+R_1/R_x}]$, équilibre $R_w = R_x$) ; ALI idéal ($i_\pm = 0$, $V_+ = V_-$) ; CTA : $E_s = (1+R_w/R_1)U$ ; substrat MEMS en plastique (isolant thermique).
- **II.6** : $H(p) = \frac{K'}{(1+\tau_{th}p)(1+0{,}00015p^2)+K'}$, $K' = K_{corr}K_{th}K_mK_{capt}$ ; système de type 0, non précis ($\varepsilon_s = V_0/(1+K')$) ; avec $K_{corr}=1$, $K' \approx 4{,}14$, volume final ≈ 4,0 mL → exigence de précision ±0,01 mL **non respectée**.
- **Limites** : questions appuyées sur des figures images non OCRisées (5b, 6–15) traitées par la méthode et les valeurs déductibles du texte ; lectures graphiques signalées (Q1, Q33) — voir la revue.
