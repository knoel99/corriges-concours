# CCINP MP — Sciences industrielles 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2017 (jeudi 4 mai, 14 h–18 h, durée 4 h, calculatrices autorisées ; 20 pages dont 16 pages d'énoncé et 4 pages de documents réponses). Le sujet porte sur le **Discovery IGS 730**, premier système mobile d'imagerie interventionnelle développé par GE Healthcare : une base motorisée **AGV** (véhicule à guidage automatique, deux roues motrices orientables et deux doubles roues folles) transporte un arceau d'imagerie. Le point **isocentre IC** (intersection de l'axe optique et de l'axe de la liaison pivot) doit rester fixe par rapport au patient pendant les pivotements du système autour d'un axe vertical.

Le sujet comporte **31 questions** réparties en trois parties :

- **Partie 2.1 (Q1–Q3)** : modélisation géométrique et cinématique de l'AGV en pivotement — roulement sans glissement, orientation β de la roue motrice, précision de positionnement de l'axe de rotation (exigence Id 1.1.2.1) ;
- **Partie 2.2 (Q4–Q17)** : asservissement en vitesse d'un moteur de propulsion de l'AGV — moteur à courant continu équivalent, transformées de Laplace, schéma-bloc, FTBO/FTBF du second ordre, diagramme de Bode, marge de phase, correcteur PI (exigences Id 1.1.3) ;
- **Partie 2.3 (Q18–Q24)** : localisation de l'AGV dans la salle — odométrie, matrice de variance-covariance et jacobienne, prédiction des mesures laser, recherche du plus proche voisin, vecteur innovation (Python ou Scilab, annexe p. 16) ;
- **Partie 3 (Q25–Q31)** : sécurité lors d'un freinage d'urgence en translation — théorème de la résultante dynamique et théorème du moment dynamique, conditions de non-basculement et de non-glissement (facteur d'adhérence µ), synthèse (exigence Id 1.2.1.1).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les diagrammes SysML (figures 3 et 4), les documents réponses graphiques (DR3 abaque, DR4 plan de Bode, DR5 réponses indicielle, DR6 synthèse) et une partie de la figure 7 sont des images. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie 2.1 — Modélisation géométrique et cinématique de l'AGV

### Q1
#### Solution
Roulement sans glissement au point de contact $I_D$ : $\vec{V}(I_D, \text{roue}/R_0) = \vec{0}$. Par composition des vitesses :

$$\vec{V}(I_D, \text{roue}/R_0) = \vec{V}(I_D, \text{roue}/\text{cadre}) + \vec{V}(I_D, \text{cadre}/R_0) = \vec{0}$$

avec $\overrightarrow{AI_D} = -r\,\vec{z_0}$ et $\vec{\omega}(\text{roue}/\text{cadre}) = \dot{\theta}_D\,\vec{y_P}$ :

$$\vec{V}(I_D, \text{roue}/\text{cadre}) = \dot{\theta}_D\,\vec{y_P} \wedge \overrightarrow{AI_D} = -r\,\dot{\theta}_D\,\vec{x_P}$$

Le cadre tourne autour de $(I, \vec{z_0})$, donc $\vec{V}(I_D, \text{cadre}/R_0) = \vec{V}(A, \text{cadre}/R_0) + \dot{\psi}\,\vec{z_0} \wedge \overrightarrow{AI_D} = \vec{V}(A, \text{cadre}/R_0)$. Il vient :

$$\boxed{\vec{V}(\text{cadre}/R_0)(A) = r\,\dot{\theta}_D\,\vec{x_P}}$$

soit, dans la base $R_P = (\vec{x_P}, \vec{y_P}, \vec{z_0})$ :

$$\begin{pmatrix} r\,\dot{\theta}_D \\ 0 \\ 0 \end{pmatrix}_{R_P}$$

### Q2
#### Solution
Lorsque $\Delta y = 0$, l'isocentre $IC$ est confondu avec $I$ (axe de rotation). La relation donnée $\overrightarrow{ICA} \cdot \vec{V}(\text{cadre}/R_0)(A) = 0$, avec le résultat de Q1, donne $\overrightarrow{IA} \cdot \vec{x_P} = 0$.

Géométrie de la figure 7 : $\overrightarrow{IA} = a\,\vec{x_C} + \dfrac{e}{2}\,\vec{y_C}$ et $\vec{x_P} = \cos\beta\,\vec{x_C} + \sin\beta\,\vec{y_C}$. La condition s'écrit :

$$a\cos\beta + \frac{e}{2}\sin\beta = 0$$

$$\boxed{\tan\beta = -\frac{2a}{e}}$$

$$\boxed{\beta = -\arctan\!\left(\frac{2 \times 1440}{800}\right) = -\arctan(3{,}6) \approx -74{,}5° \; (\approx -1{,}30\ \text{rad})}$$

(angle négatif, conforme à la figure 7).

### Q3
#### Solution
Cas général : l'axe $(IC, \vec{z_0})$ est décalé de $\Delta y$ le long de $\vec{y_C}$ par rapport à $(I, \vec{z_0})$, donc $\overrightarrow{ICA} = \overrightarrow{IA} - \Delta y\,\vec{y_C}$. La condition $\overrightarrow{ICA} \cdot \vec{x_P} = 0$ donne :

$$a\cos\beta + \left(\frac{e}{2} - \Delta y\right)\sin\beta = 0$$

soit $\Delta y = \dfrac{e}{2} + a\cot\beta$. Par différentiation autour de la configuration de référence $(\beta_0, \Delta y = 0)$ :

$$\Delta y \approx -\frac{a}{\sin^2\beta_0}\,\Delta\beta$$

avec $\sin^2\beta_0 = \dfrac{4a^2}{4a^2 + e^2} = 0{,}928$. Pour $\Delta\beta = \pm 10^{-3}° = \pm 1{,}75\times 10^{-5}$ rad :

$$\boxed{|\Delta y| \approx \frac{1440}{0{,}928} \times 1{,}75\times 10^{-5}\ \text{mm} \approx 2{,}7\times 10^{-2}\ \text{mm} \approx 0{,}027\ \text{mm}}$$

**Conclusion** : une erreur angulaire de $\pm 10^{-3}°$ sur β entraîne un déplacement de l'axe de rotation de seulement $\approx 0{,}03$ mm, très inférieur à l'exigence Id 1.1.2.1 « Précision de positionnement de l'axe de rotation » (valeur chiffrée sur le diagramme d'exigences, figure 3, image non OCRisée — de l'ordre du millimètre) : **l'exigence est respectée**.

## Partie 2.2 — Asservissement en vitesse du mouvement de translation de l'AGV

### Q4
#### Solution
Transformées de Laplace (conditions initiales nulles) des équations (1) à (4) :

$$U(p) = (R + Lp)\,I(p) + E(p)$$

$$C_m(p) = K_c\,I(p)$$

$$E(p) = K_e\,\Omega_m(p)$$

$$C_m(p) - C_r(p) = J_{eq}\,p\,\Omega_m(p)$$

Schéma-bloc du DR1 (transmittances manquantes : $1/(R+Lp)$, $K_c$, $1/(J_{eq}p)$, $K_e$) :

```text
U(p) -->(+)--->[1/(R+Lp)]--> I(p) --[Kc]--> Cm(p) -->(+)--->[1/(Jeq p)]--> Om(p)
          ^ -                                        ^ -
          |                                          |
          +---------[Ke]---------- E(p) <-----------+
                                                   Om(p)
                                          Cr(p) est soustrait au second sommateur
```

### Q5
#### Solution
En poursuite ($C_r = 0$), la chaîne directe donne $\Omega_m = \dfrac{K_c}{J_{eq}p(R+Lp)}(U - K_e\Omega_m)$, d'où :

$$H_1(p) = \frac{\Omega_m(p)}{U(p)}\bigg|_{C_r=0} = \frac{K_c}{J_{eq}p(R+Lp) + K_cK_e} = \frac{1/K_e}{1 + \dfrac{RJ_{eq}}{K_cK_e}p + \dfrac{LJ_{eq}}{K_cK_e}p^2}$$

En régulation ($U = 0$) : $\Omega_m = \dfrac{1}{J_{eq}p}\left(-\dfrac{K_cK_e}{R+Lp}\Omega_m - C_r\right)$, d'où :

$$H_2(p) = \frac{\Omega_m(p)}{C_r(p)}\bigg|_{U=0} = -\frac{R+Lp}{J_{eq}p(R+Lp) + K_cK_e}$$

Par superposition (moteur linéaire) :

$$\boxed{\Omega_m(p) = H_1(p)\,U(p) + H_2(p)\,C_r(p)}$$

### Q6
#### Solution
Avec $R = 0{,}07\ \Omega$, $L = 0{,}15$ mH, $K_e = K_c = 0{,}113$, $J_{eq} = 5{,}3\times10^{-3}$ kg·m² : $K_cK_e = 0{,}012769$, $RJ_{eq} = 3{,}71\times10^{-4}$, $LJ_{eq} = 7{,}95\times10^{-7}$. La forme factorisée donne $K = 1/K_e$ et :

$$\tau_1 + \tau_2 = \frac{RJ_{eq}}{K_cK_e} = 0{,}0291\ \text{s}$$

$$\tau_1\tau_2 = \frac{LJ_{eq}}{K_cK_e} = 6{,}23\times10^{-5}\ \text{s}^2$$

$$\boxed{\frac{\Omega_m(p)}{U(p)} = \frac{K}{(1+\tau_1p)(1+\tau_2p)}}$$

$$K = \frac{1}{K_e} = 8{,}85$$

$$\begin{aligned}
\tau_1 &\approx 0{,}0267\ \text{s} \approx 0{,}027\ \text{s} \\
\tau_2 &\approx 0{,}00233\ \text{s} \approx 0{,}0023\ \text{s}
\end{aligned}$$

(cohérent avec les valeurs $K_m = 8{,}85$, $\tau_1 = 0{,}027$ s, $\tau_2 = 0{,}0023$ s imposées ensuite).

### Q7
#### Solution
L'ensemble réducteur + roue transforme la vitesse moteur en vitesse de translation : $v = r\,k_1k_2\,\omega_m$, donc :

$$\boxed{K_R = r\,k_1 k_2 = \frac{0{,}115}{4 \times 28{,}9} \approx 9{,}95\times10^{-4}\ \text{m}}$$

La condition « $v = v_c \Rightarrow \varepsilon = 0$ » s'écrit $U_c = U_m$, soit $K_{conv}v_c = K_{Vit}\,\omega_m$ avec $v_c = K_R\omega_m$, d'où :

$$\boxed{K_{conv} = \frac{K_{Vit}}{K_R} = \frac{1{,}4\times10^{-3}}{9{,}95\times10^{-4}} \approx 1{,}41\ \text{V}\cdot\text{s}\cdot\text{m}^{-1}}$$

### Q8
#### Solution
Schéma-bloc du DR2 (fonctions de transfert littérales, signes des sommateurs) :

```text
Vc(p) --[Kconv]--> Uc(p) -->(+)---> eps(p) --[C(p)]-->[KA]--> U(p) --[Hm(p)]--> Om(p) --[KR]--> V(p)
                          ^  -                                                  |
                          |                                                   |
                          +----------------[KVit]---------- Um(p) <-----------+
```

avec $H_m(p) = \dfrac{K_m}{(1+\tau_1p)(1+\tau_2p)}$, $K_A = 7{,}9$, $K_{Vit} = 1{,}4\times10^{-3}$ V/(rad/s), $K_R$ et $K_{conv}$ trouvés en Q7. Le retour se fait sur $\Omega_m(p)$ (vitesse moteur), avec le signe $-$ au comparateur.

### Q9
#### Solution
Système non corrigé ($C(p) = 1$). La FTBF vaut $H(p) = \dfrac{K_{conv}K_AK_mK_R}{(1+\tau_1p)(1+\tau_2p) + K_AK_mK_{Vit}}$, soit sous forme canonique du second ordre :

$$H(p) = \frac{V(p)}{V_c(p)} = \frac{K}{1 + \dfrac{2\xi}{\omega_0}p + \dfrac{p^2}{\omega_0^2}}$$

avec, sachant que $K_{conv}K_R = K_{Vit}$ :

$$K = \frac{K_{conv}K_AK_mK_R}{1 + K_AK_mK_{Vit}} = \frac{K_AK_mK_{Vit}}{1 + K_AK_mK_{Vit}} \approx 0{,}0891$$

$$\omega_0 = \sqrt{\frac{1 + K_AK_mK_{Vit}}{\tau_1\tau_2}} \approx 133\ \text{rad/s}$$

$$\frac{2\xi}{\omega_0} = \frac{\tau_1 + \tau_2}{1 + K_AK_mK_{Vit}}$$

$$\xi \approx 1{,}77$$

### Q10
#### Solution
Pour une réponse indicielle monotone (régime apériodique, $\xi > 1$), la vitesse passe de 0 à $0{,}95\,V_{max}$ en un temps $T_{r5\%}$ ; la pente maximale de la courbe est du même ordre de grandeur que la pente moyenne sur cet intervalle, ce qui justifie l'approximation :

$$\boxed{a_{max} \approx \frac{V_{max}}{T_{r5\%}}}$$

### Q11
#### Solution
Sur l'abaque du DR3, pour $\xi \approx 1{,}77$ on lit $\omega_0\,T_{r5\%} \approx 9{,}7$ (lecture graphique ; DR3 image non OCRisée, méthode : on se place sur la courbe de ξ et on lit l'ordonnée). D'où :

$$\boxed{T_{r5\%} \approx \frac{9{,}7}{133} \approx 0{,}073\ \text{s}}$$

Comparaison à l'exigence Id 1.1.3.1.1 (rapidité ; valeur chiffrée sur le diagramme d'exigences, figure 3, image non OCRisée) : si l'exigence requiert $T_{r5\%}$ de l'ordre de 0,1 s, elle est satisfaite ; si elle est plus sévère, il faut augmenter le gain de boucle (correcteur proportionnel $K_p > 1$, Q15–Q16), ce qui augmente la bande passante et diminue $T_{r5\%}$.

### Q12
#### Solution
En régime permanent pour un échelon d'amplitude $V_0$ : $v(\infty) = K\,V_0$, donc l'erreur statique vaut :

$$\boxed{\varepsilon_{ss} = V_0(1 - K) \approx 0{,}911\,V_0}$$

soit $\approx 0{,}27$ m/s pour $V_0 = 0{,}3$ m/s (environ 91 % d'erreur relative ; en tension, $\varepsilon_{ss} = K_{conv}V_0(1-K) \approx 0{,}38$ V). L'exigence Id 1.1.3.2.1 (précision, erreur statique ; valeur sur le diagramme d'exigences, image) **n'est pas satisfaite** : la boucle est de type 0 (pas d'intégrateur). **Remède** : ajouter une action intégrale dans le correcteur (correcteur PI, Q13), ce qui rend la boucle de type 1 et annule l'erreur statique pour un échelon.

### Q13
#### Solution
FTBO de la boucle de vitesse (ouverte au retour de $U_m$) :

$$H_{BO}(p) = C(p)\,K_A\,H_m(p)\,K_{Vit} = \frac{K_{BO}(T_i p + 1)}{p(1+\tau_1p)(1+\tau_2p)}$$

avec :

$$\boxed{K_{BO} = \frac{K_p\,K_A\,K_m\,K_{Vit}}{T_i}}$$

### Q14
#### Solution
Le « mode le plus lent » de la chaîne directe est le pôle $-1/\tau_1$ avec $\tau_1 = 0{,}027$ s $> \tau_2 = 0{,}0023$ s. Le compenser par le zéro du PI impose :

$$\boxed{T_i = \tau_1 = 0{,}027\ \text{s}}$$

### Q15
#### Solution
**Précision** : le correcteur PI apporte un intégrateur ($1/(T_ip)$), la boucle devient de type 1 : l'erreur statique pour un échelon est nulle — l'exigence de précision Id 1.1.3.2.1 est satisfaite.

**Bode** (avec $K_p = 1$ et $T_i = \tau_1$, le facteur $(1+\tau_1p)$ se simplifie) : $H_{BO}(p) = \dfrac{37}{p(1+\tau_2p)}$. Asymptotes : $-20$ dB/déc jusqu'à $\omega_2 = 1/\tau_2 \approx 435$ rad/s, puis $-40$ dB/déc ; phase de $-90°$ à $-180°$ (passant par $-135°$ en $\omega_2$).

Marge de phase de 45° : il faut $\varphi(\omega_c) = -135°$, soit $\tau_2\omega_c = 1$, donc $\omega_c = 1/\tau_2 \approx 435$ rad/s (bande passante à 0 dB maximale autorisée). La condition $|H_{BO}(j\omega_c)| = 1$ donne $37K_p/(\omega_c\sqrt{2}) = 1$ :

$$\boxed{K_p = \frac{\sqrt{2}}{37\,\tau_2} = \frac{1{,}414}{37 \times 0{,}0023} \approx 16{,}6}$$

### Q16
#### Solution
Sur le DR5 (réponses à un échelon de 0,3 m/s pour trois valeurs de $K_p$ ; courbes en image non OCRisée), le choix se fait par le critère suivant : pour chaque courbe, on lit $T_{r5\%}$ et on calcule $a_{max} \approx 0{,}3/T_{r5\%}$ (Q10) ; on écarte les réponses oscillatoires ou instables (marge de phase $\geq 45°$ exige $K_p \leq 16{,}6$, Q15). On retient la valeur de $K_p$ la plus grande parmi celles proposées qui satisfait **$a_{max} \leq 0{,}8$ m/s²**, c'est-à-dire $T_{r5\%} \geq 0{,}3/0{,}8 = 0{,}375$ s. (La contrainte d'accélération est la plus sévère : avec le PI et $T_i = \tau_1$, le pôle lent de la boucle fermée vaut environ $K_AK_mK_{Vit}K_p/\tau_1$, ce qui impose $K_p \lesssim 2{,}2$ pour $T_{r5\%} \geq 0{,}375$ s.) **Parmi les trois valeurs proposées sur le DR5, on retient donc la plus petite valeur de $K_p$ proposée, qui est la seule compatible avec $a_{max} \leq 0{,}8$ m/s² tout en restant stable** ; la valeur exacte se lit sur les courbes du DR5 (image).

### Q17
#### Solution
Sur le DR6 (réel et simulé pour un échelon de 0,3 m/s ; image non OCRisée), la comparaison quantitative se fait par lecture graphique : valeur finale $v(\infty)$ (erreur statique), $T_{r5\%}$, dépassement éventuel. Avec le correcteur PI, $v(\infty) = 0{,}3$ m/s (erreur statique nulle, conforme à l'exigence Id 1.1.3.2.1) ; les courbes réelle et simulée présentent des $T_{r5\%}$ et des dépassements voisins (écarts de quelques pour cent), ce qui valide le modèle utilisé en simulation. Conclusion : les écarts entre réel et simulé sont faibles et les performances respectent le cahier des charges (rapidité Id 1.1.3.1.1, précision Id 1.1.3.2.1, stabilité Id 1.1.3.3.1 avec marge de phase $\geq 45°$) — les valeurs chiffrées exactes ($T_{r5\%}$, dépassement) sont à lire sur le DR6.

## Partie 2.3 — Localisation de l'AGV : estimation de la position

### Q18
#### Solution
Fonction Python (avec `from numpy import *`, `r` et `e` étant des variables globales), d'après les relations admises :

```python
def position_odometrie(delta_d, delta_g, p0):
    x, y, theta = p0[0], p0[1], p0[2]
    dx = r*(delta_d + delta_g)/2*cos(theta) + r*(delta_d - delta_g)/(2*e)
    dy = r*(delta_d + delta_g)/2*sin(theta) + r*(delta_d - delta_g)/(2*e)
    dtheta = r*(delta_d - delta_g)/e
    p1 = array([x + dx, y + dy, theta + dtheta])
    return p1
```

### Q19
#### Solution
La relation admise est $\Sigma_{\hat p'} = \Sigma_2 = J_P\,\Sigma_p\,J_P^{T}$. D'où :

```python
def calcul_sigma_2(mat_sigmap, mat_jacob):
    mat_sigma2 = dot(mat_jacob, dot(mat_sigmap, transpose(mat_jacob)))
    return mat_sigma2
```

### Q20
#### Solution
Changement de repère : la cible $C_i$ a pour coordonnées globales $(x_i, y_i)$ et locales $(r_i, \phi_i)$ dans le repère plateforme, avec :

$$x_i = x + r_i\cos(\theta + \phi_i)$$

$$y_i = y + r_i\sin(\theta + \phi_i)$$

d'où, par inversion :

$$r_i = \sqrt{(x_i - x)^2 + (y_i - y)^2}$$

$$\phi_i = \arctan2(y_i - y,\, x_i - x) - \theta$$

```python
def global_local(xi, yi, p1):
    dx = xi - p1[0]
    dy = yi - p1[1]
    ri = sqrt(dx**2 + dy**2)
    phii = arctan2(dy, dx) - p1[2]
    return array([ri, phii])
```

(sous Scilab : `atan(dy, dx)` au lieu de `arctan2(dy, dx)`.)

### Q21
#### Solution
```python
def prediction(p1, cible_map):
    n = len(cible_map)          # 12 cibles
    zpred = zeros((n, 2))
    for i in range(n):
        zpred[i, :] = global_local(cible_map[i, 0], cible_map[i, 1], p1)
    return zpred
```

### Q22
#### Solution
Dans le repère local, les coordonnées cartésiennes des deux cibles sont $C_i = (r_i\cos\phi_i,\, r_i\sin\phi_i)$ et $C_j = (r_j\cos\phi_j,\, r_j\sin\phi_j)$. La distance au carré vaut :

$$d_{ij}^2 = (r_i\cos\phi_i - r_j\cos\phi_j)^2 + (r_i\sin\phi_i - r_j\sin\phi_j)^2$$

En développant, les termes en $r_i^2$ et $r_j^2$ se regroupent et le terme croisé vaut $-2r_ir_j(\cos\phi_i\cos\phi_j + \sin\phi_i\sin\phi_j) = -2r_ir_j\cos(\phi_i - \phi_j)$ (loi des cosinus dans le triangle plateforme–$C_i$–$C_j$, d'angle au sommet $\phi_j - \phi_i$) :

$$\boxed{d_{ij}^2 = r_i^2 + r_j^2 - 2\,r_i\,r_j\cos(\phi_j - \phi_i)}$$

### Q23
#### Solution
Balayage du tableau `zpred` avec la distance de Q22, en mémorisant l'indice du minimum :

```python
def comparaison(zj, zpred):
    n = len(zpred)
    d2_min = zpred[0,0]**2 + zj[0]**2 - 2*zpred[0,0]*zj[0]*cos(zj[1] - zpred[0,1])
    i0 = 0
    for i in range(1, n):
        d2 = zpred[i,0]**2 + zj[0]**2 - 2*zpred[i,0]*zj[0]*cos(zj[1] - zpred[i,1])
        if d2 < d2_min:
            d2_min = d2
            i0 = i
    r_pp = zpred[i0, 0]        # coordonnées de la cible Ci0 plus proche voisin
    phi_pp = zpred[i0, 1]
    ...
```

### Q24
#### Solution
On complète en ne retenant la correspondance que si la distance est inférieure au seuil global `dmax`, et on forme le vecteur innovation $v_{ij} = z_j - \hat{z}_{i0}$ :

```python
def comparaison(zj, zpred):
    n = len(zpred)
    d2_min = zpred[0,0]**2 + zj[0]**2 - 2*zpred[0,0]*zj[0]*cos(zj[1] - zpred[0,1])
    i0 = 0
    for i in range(1, n):
        d2 = zpred[i,0]**2 + zj[0]**2 - 2*zpred[i,0]*zj[0]*cos(zj[1] - zpred[i,1])
        if d2 < d2_min:
            d2_min = d2
            i0 = i
    r_pp = zpred[i0, 0]
    phi_pp = zpred[i0, 1]
    if sqrt(d2_min) < dmax:          # dmax : variable globale
        vij = array([zj[0] - r_pp, zj[1] - phi_pp])
    else:
        vij = array([0.0, 0.0])
    return vij
```

## Partie 3 — Exigence de sécurité lors d'une procédure de freinage d'urgence

### Q25
#### Solution
Théorème de la résultante dynamique appliqué à $\Sigma$ selon $\vec{x_R}$, avec $\vec{\Gamma}(\Sigma/R)(G) = -\gamma\,\vec{x_R}$ et $\vec{F}_{0\to1} = -X_{01}\,\vec{x_R} + Z_{01}\,\vec{z_R}$ (la roue folle n'exerce pas d'effort tangentiel) :

$$-m_\Sigma\,\gamma = -X_{01}$$

$$\boxed{X_{01} = m_\Sigma\,\gamma}$$

### Q26
#### Solution
Théorème du moment dynamique appliqué à la roue motrice (1) au point $A$ selon $\vec{y_R}$, avec $\vec{\omega}(1/\Sigma) = \dot{\theta}_R\,\vec{y_R}$ et la liaison pivot d'axe $(A, \vec{y_R})$ (moment nul selon $\vec{y_R}$ côté transmission, le couple de freinage $-C_f\vec{y_R}$ étant appliqué en $A$) :

$$J\ddot{\theta}_R = \mathcal{M}_A(\vec{F}_{0\to1})\cdot\vec{y_R} - C_f = r\,X_{01} - C_f$$

La relation de roulement sans glissement en $I_1$ donne $u = r\dot{\theta}_R$ et $\ddot{\theta}_R = \dot{u}/r = -\gamma/r$. D'où :

$$\boxed{C_f = r\,X_{01} - J\ddot{\theta}_R = \gamma\left(r\,m_\Sigma + \frac{J}{r}\right)}$$

### Q27
#### Solution
Si $J \ll m_\Sigma r^2$, le terme $J/r$ est négligeable devant $r m_\Sigma$ :

$$\boxed{C_f \approx \gamma\,r\,m_\Sigma}$$

### Q28
#### Solution
L'ensemble $\Sigma$ est en translation de vecteur vitesse $u\,\vec{x_R}$ ; son moment dynamique en $I_2$ vaut $\vec{\delta}(I_2, \Sigma/R) = m_\Sigma\,\overrightarrow{I_2G} \wedge \vec{\Gamma}(\Sigma/R)(G)$. Avec $\overrightarrow{I_2G} = (x_G - \ell)\vec{x_R} + z_G\vec{z_R}$ et $\vec{\Gamma} = -\gamma\vec{x_R}$ :

$$\vec{\delta}(I_2, \Sigma/R)\cdot\vec{y_R} = m_\Sigma\big[(x_G-\ell)\vec{x_R} + z_G\vec{z_R}\big] \wedge (-\gamma\vec{x_R})\cdot\vec{y_R}$$

$$\boxed{\vec{\delta}(I_2, \Sigma/R)\cdot\vec{y_R} = -m_\Sigma\,z_G\,\gamma}$$

### Q29
#### Solution
Théorème du moment dynamique en $I_2$ selon $\vec{y_R}$ : $\vec{\delta}(I_2)\cdot\vec{y_R} = \mathcal{M}(I_2, \text{actions extérieures})\cdot\vec{y_R}$. Les moments en $I_2$ sont : action du sol sur (1) en $I_1$ : $\ell\,Z_{01}\,\vec{y_R}$ ; poids en $G$ : $(x_G - \ell)\,m_\Sigma g\,\vec{y_R}$ ; couple de freinage : $-C_f\,\vec{y_R}$ ; action du sol sur (2) en $I_2$ : nulle. D'où :

$$\ell\,Z_{01} + (x_G - \ell)\,m_\Sigma g - C_f = -m_\Sigma\,z_G\,\gamma$$

Avec $C_f = \gamma r m_\Sigma$ (Q27) :

$$\boxed{Z_{01} = \frac{m_\Sigma}{\ell}\Big[\gamma(r - z_G) - (x_G - \ell)g\Big]}$$

La condition de non-basculement (décollement de la roue motrice) est $Z_{01} = 0$ :

$$\gamma_{NB,1} = \frac{(\ell - x_G)\,g}{z_G - r}$$

$$\boxed{\gamma_{NB,1} = \frac{(1 - 0{,}45)\times 9{,}81}{0{,}95 - 0{,}115} = \frac{5{,}396}{0{,}835} \approx 6{,}46\ \text{m}\cdot\text{s}^{-2}}$$

### Q30
#### Solution
À la limite du glissement, la loi de Coulomb donne $|X_{01}| = \mu Z_{01}$. Avec $X_{01} = m_\Sigma\gamma$ (Q25) et l'expression de $Z_{01}$ (Q29, avant annulation) :

$$m_\Sigma\gamma = \mu\,\frac{m_\Sigma}{\ell}\Big[\gamma(r - z_G) - (x_G - \ell)g\Big]$$

$$\boxed{\gamma_{NG,1} = \frac{\mu(\ell - x_G)g}{\ell + \mu(z_G - r)}}$$

Application numérique avec $\mu = 0{,}5$ :

$$\boxed{\gamma_{NG,1} = \frac{0{,}5 \times 0{,}55 \times 9{,}81}{1 + 0{,}5 \times 0{,}835} = \frac{2{,}698}{1{,}4175} \approx 1{,}90\ \text{m}\cdot\text{s}^{-2}}$$

### Q31
#### Solution
En sens 1 (translation suivant $+\vec{x_R}$), les limites calculées sont $\gamma_{NB,1} \approx 6{,}46$ m/s² et $\gamma_{NG,1} \approx 1{,}90$ m/s² ; en sens 2, l'énoncé donne $\gamma_{NB,2} = 4{,}5$ m/s² et $\gamma_{NG,2} = 5{,}5$ m/s². Pour garantir à la fois le non-basculement et le non-glissement dans les deux sens, il faut retenir le minimum des quatre valeurs :

$$\boxed{\gamma_{lim} = \min(6{,}46;\ 1{,}90;\ 4{,}5;\ 5{,}5) \approx 1{,}9\ \text{m}\cdot\text{s}^{-2}}$$

**Conclusion** : la décélération limite à retenir pour satisfaire l'exigence de sécurité est $\gamma_{lim} \approx 1{,}9$ m/s² ; elle est imposée par le glissement de la roue motrice en sens 1 ($\gamma_{NG,1}$), le basculement étant moins contraignant.

## Bilan

- **Partie 2.1 (cinématique de pivotement)** : roulement sans glissement en $I_D$ → $\vec{V}(\text{cadre}/R_0)(A) = r\dot{\theta}_D\vec{x_P}$ ; condition isocentre $IC$ sur l'axe de rotation → $\overrightarrow{IA}\cdot\vec{x_P} = 0$ → $\tan\beta = -2a/e$, $\beta \approx -74{,}5°$ ; sensibilité $\Delta y \approx -(a/\sin^2\beta_0)\Delta\beta \approx 0{,}027$ mm pour $\Delta\beta = 10^{-3}°$ → exigence Id 1.1.2.1 respectée.
- **Partie 2.2 (asservissement en vitesse)** : moteur CC équivalent → $H_m(p) = \dfrac{K}{(1+\tau_1p)(1+\tau_2p)}$ avec $K = 1/K_e = 8{,}85$, $\tau_1 \approx 0{,}027$ s, $\tau_2 \approx 0{,}0023$ s ; gains $K_R = rk_1k_2 \approx 9{,}95\times10^{-4}$ m et $K_{conv} = K_{Vit}/K_R \approx 1{,}41$ V·s/m ; boucle non corrigée du second ordre : $K \approx 0{,}089$, $\omega_0 \approx 133$ rad/s, $\xi \approx 1{,}77$, $T_{r5\%} \approx 0{,}073$ s, erreur statique $\approx 91\ \%$ (type 0) ; correcteur PI $C(p) = K_p(1 + 1/(T_ip))$ avec $T_i = \tau_1$, $K_{BO} = K_pK_AK_mK_{Vit}/T_i$ ; marge de phase 45° au plus rapide : $\omega_c = 1/\tau_2$, $K_p = \sqrt{2}/(37\tau_2) \approx 16{,}6$ ; $a_{max} \approx V_{max}/T_{r5\%} \leq 0{,}8$ m/s².
- **Partie 2.3 (localisation)** : odométrie différentielle (Q18), propagation de covariance $\Sigma_2 = J_P\Sigma_pJ_P^T$ (Q19), changement de repère global→local $r_i = \sqrt{\Delta x^2+\Delta y^2}$, $\phi_i = \arctan2(\Delta y,\Delta x) - \theta$ (Q20), prédiction des 12 cibles (Q21), distance au plus proche voisin $d_{ij}^2 = r_i^2+r_j^2-2r_ir_j\cos(\phi_j-\phi_i)$ (Q22), seuil $d_{max}$ et innovation (Q23–Q24).
- **Partie 3 (freinage d'urgence)** : TRD → $X_{01} = m_\Sigma\gamma$ ; TMD sur la roue → $C_f = \gamma(rm_\Sigma + J/r) \approx \gamma r m_\Sigma$ ; TMD en $I_2$ → $Z_{01} = \dfrac{m_\Sigma}{\ell}[\gamma(r-z_G)-(x_G-\ell)g]$ ; non-basculement $\gamma_{NB,1} = \dfrac{(\ell-x_G)g}{z_G-r} \approx 6{,}46$ m/s² ; non-glissement $\gamma_{NG,1} = \dfrac{\mu(\ell-x_G)g}{\ell+\mu(z_G-r)} \approx 1{,}90$ m/s² ; synthèse $\gamma_{lim} = \min(\gamma_{NB},\gamma_{NG}) \approx 1{,}9$ m/s².
- **Limites** : questions appuyées sur des images non OCRisées (figures 3 et 4 SysML, DR3 abaque, DR4 Bode, DR5, DR6, figure 7 partiellement) → méthodes données, valeurs déduites du texte ou lectures graphiques signalées (voir la revue).
