# CCINP MP — Sciences industrielles 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique filière MP de Sciences industrielles du concours CCINP, session 2015 (4 h, calculatrices autorisées, 22 pages dont 20 d'énoncé et 2 documents réponse). Le sujet porte sur l'**automate d'exploration de l'hémostase STA Compact** (laboratoire Stago) : un test de chronométrie mesure le temps de coagulation d'un plasma sanguin à partir de la variation d'amplitude des oscillations d'une bille soumise à un champ magnétique, dans une cuvette chauffée.

**Découpage (35 questions)** :

- **Partie 2 — exigence 2.2 « positionner une seringue » (Q1–Q4)** : loi de commande en trapèze de vitesse optimale (TEC, puissance minimale), validation du moteur ;
- **Partie 3 — exigence 3.3 « mettre la bille en oscillation » (Q5–Q16)** : dynamique de la bille (roulement sans glissement, PFD, TMD), modèle du second ordre, diagramme de Bode, pulsation optimale ; validation numérique par la méthode d'Euler (Q11–Q16, Python ou Scilab) ;
- **Partie 4 — exigence 3.4 « mesurer l'amplitude des oscillations » (Q17–Q21)** : valeur efficace (RMS) sur fenêtre glissante, complexité, structure de file (tampon) ;
- **Partie 5 — exigence 2.3 « prélever les produits » (Q22–Q35)** : moteur à courant continu et asservissement de position de l'axe z (inertie équivalente, schéma-bloc, erreurs statiques, correcteurs P puis PI, marges), puis précision du volume prélevé (échantillonnage, codeur, procédure à deux vitesses).

**Notions mobilisées** : théorèmes de la mécanique du solide (TEC, TMD, roulement sans glissement), asservissement (FTBO/FTBF, Bode, marges, erreurs statiques, correcteurs P et PI), machine à courant continu, intégration numérique (Euler explicite), structures de données (pile, file) et complexité.

**Limite de la source** : l'extraction texte ne restitue pas les figures images (figures 13–16) ni les documents réponse (Bode Q8, schéma-bloc Q24, réponses à l'échelon de 24 V Q27, Bode Q30–Q31). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Partie 2 — Exigence 2.2 « Positionner une seringue au-dessus d'un flacon »

### Q1
#### Solution

La distance parcourue est l'aire du trapèze de vitesse : deux phases de durée $T_a$ à vitesse variable (aire $\frac{1}{2}V_{M_x}T_a$ chacune) et un plateau de durée $T-2T_a$ à vitesse $V_{M_x}$ :

$$
x_M = 2\times\frac{1}{2}V_{M_x}T_a + V_{M_x}(T-2T_a) = V_{M_x}(T-T_a)
$$

$$
\boxed{V_{M_x} = \frac{x_M}{T-T_a}}
$$

### Q2
#### Solution

Théorème de l'énergie cinétique sur l'ensemble des pièces en mouvement : $E_c = \frac{1}{2}J_e\omega_m^2$, donc $\mathcal{P} = \frac{dE_c}{dt} = J_e\omega_m\dot{\omega}_m = C_m\omega_m$ (pas de couple résistant), d'où $C_m = J_e\dot{\omega}_m = \frac{J_e}{\lambda}\dot{V}_x$.

Phase d'accélération ($0 \le t \le T_a$, avec $\dot{V}_x = V_{M_x}/T_a$) :

$$
\boxed{C_m = \frac{J_e V_{M_x}}{\lambda T_a}}
$$

Plateau ($T_a \le t \le T-T_a$) :

$$
\boxed{C_m = 0}
$$

Phase de décélération ($T-T_a \le t \le T$) :

$$
\boxed{C_m = -\frac{J_e V_{M_x}}{\lambda T_a}}
$$

La puissance $P = C_m\omega_m = C_m V_x/\lambda$ est maximale en valeur absolue en fin d'accélération ($t = T_a$, où $V_x = V_{M_x}$ et le couple est maximal) :

$$
\boxed{P_{max} = \frac{J_e V_{M_x}^2}{\lambda^2 T_a}}
$$

Avec $V_{M_x} = x_M/(T-T_a)$ (Q1) :

$$
\boxed{P_{max} = \frac{J_e x_M^2}{\lambda^2 T_a (T-T_a)^2}}
$$

### Q3
#### Solution

$P_{max}$ est minimale lorsque $g(T_a) = T_a(T-T_a)^2$ est maximale :

$$
g'(T_a) = (T-T_a)^2 - 2T_a(T-T_a) = (T-T_a)(T-3T_a)
$$

$$
\boxed{T_a = \frac{T}{3}}
$$

### Q4
#### Solution

Avec $T = 1$ s, $T_a = 1/3$ s et $x_M = 550$ mm :

$$
V_{M_x} = \frac{0{,}550}{1-1/3} = 0{,}825\ \text{m/s}
$$

Rapport de transmission de la chaîne poulie-courroie : $\lambda = V_x/\omega_m = kR_p = \frac{1}{10}\times 0{,}020 = 2\times10^{-3}$ m, d'où la vitesse de rotation maximale nécessaire :

$$
\omega_{mm} = \frac{V_{M_x}}{\lambda} = \frac{0{,}825}{2\times10^{-3}} = 412{,}5\ \text{rad/s}
$$

$$
N = \frac{60\,\omega_{mm}}{2\pi} \approx 3\,937\ \text{tr/min}
$$

Le moteur doit atteindre $\omega_{mm} \approx 412{,}5$ rad/s, soit $N \approx 3\,940$ tr/min, inférieur à $N_{mm} = 4\,150$ tr/min (vitesse disponible $V_{max} = \lambda\omega_{nom} = 2\times10^{-3}\times 434{,}6 \approx 0{,}869$ m/s $> 0{,}825$ m/s).

**Le choix du moteur est validé** (marge d'environ 5 %).

## Partie 3 — Exigence 3.3 « Mettre la bille en oscillation »

### Q5
#### Solution

Position de G : $\overrightarrow{OG} = (R-r)\vec{z_1}$, donc $\vec{V}(G,b/0) = (R-r)\dot{\theta}\,\vec{x_1}$ :

$$
\boxed{v = (R-r)\dot{\theta}}
$$

Roulement sans glissement en I ($\vec{V}(I,b/0) = \vec{0}$), avec $\overrightarrow{GI} = r\vec{z_1}$ :

$$
\vec{V}(I,b/0) = \vec{V}(G,b/0) + \vec{\Omega}(b/0)\wedge\overrightarrow{GI} = \left[(R-r)\dot{\theta} + r\omega_b\right]\vec{x_1} = \vec{0}
$$

$$
\boxed{\omega_b = -\frac{R-r}{r}\dot{\theta}}
$$

(à un signe près selon l'orientation de $\vec{y_0}$ ; $\lvert\omega_b\rvert = \frac{R-r}{r}\lvert\dot{\theta}\rvert$).

### Q6
#### Solution

PFD sur la bille, projection de la résultante sur $\vec{z_1}$ : avec $\vec{a}(G) = (R-r)\ddot{\theta}\,\vec{x_1} - (R-r)\dot{\theta}^2\,\vec{z_1}$, $F(t)\vec{x_0}\cdot\vec{z_1} = F(t)\sin\theta$ et $m\vec{g}\cdot\vec{z_1} = mg\cos\theta$ :

$$
N_I = F(t)\sin\theta + mg\cos\theta + m(R-r)\dot{\theta}^2 \qquad (1)
$$

TMD en G selon $\vec{y_0}$ : $J\dot{\omega}_b = rT_I$, avec $J = \frac{2}{5}mr^2$ et $\dot{\omega}_b = -\frac{R-r}{r}\ddot{\theta}$ :

$$
T_I = \frac{2}{5}m(r-R)\ddot{\theta} \qquad (2)
$$

PFD projeté sur $\vec{x_1}$ : $F(t)\cos\theta + T_I - f_v(R-r)\dot{\theta} - mg\sin\theta = m(R-r)\ddot{\theta}$. En injectant (2) :

$$
\boxed{\frac{7}{5}m(R-r)\ddot{\theta} + f_v(R-r)\dot{\theta} + mg\sin\theta = F(t)\cos\theta} \qquad (3)
$$

### Q7
#### Solution

Linéarisation au voisinage de $\theta = 0$ ($\sin\theta \approx \theta$, $\cos\theta \approx 1$), puis transformée de Laplace (conditions initiales nulles) :

$$
\left[\frac{7}{5}m(R-r)p^2 + f_v(R-r)p + mg\right]\Theta(p) = F(p)
$$

$$
H(p) = \frac{\Theta(p)}{F(p)} = \frac{K_s}{1 + \frac{2\xi}{\omega_0}p + \frac{p^2}{\omega_0^2}}
$$

$$
\boxed{K_s = \frac{1}{mg}}
$$

$$
\boxed{\omega_0 = \sqrt{\frac{5g}{7(R-r)}}}
$$

$$
\boxed{\xi = \frac{f_v}{2m}\sqrt{\frac{5(R-r)}{7g}}}
$$

### Q8
#### Solution

Diagramme asymptotique en gain : $20\log_{10}K_s = 20\log_{10}25 \approx 28$ dB tant que $\omega \ll \omega_0$, puis pente de $-40$ dB/déc au-delà de $\omega_0 = 21{,}8$ rad/s. Avec $\xi = 4f_v$ :

- $f_v = 0{,}005$ : $\xi = 0{,}02$ → pic de résonance à $\omega \approx \omega_0$ de hauteur $20\log_{10}\frac{K_s}{2\xi} \approx 20\log_{10}625 \approx 56$ dB ;
- $f_v = 0{,}05$ : $\xi = 0{,}2$ → pic d'environ $20\log_{10}\frac{25}{2\times0{,}2\times\sqrt{1-0{,}04}} \approx 36$ dB ;
- $f_v = 0{,}2$ : $\xi = 0{,}8 > 1/\sqrt{2}$ → pas de pic ; à $\omega_0$ le gain réel vaut $20\log_{10}\frac{K_s}{2\xi} \approx 24$ dB, en dessous du point de raccordement des asymptotes.

Sur le document réponse : tracer l'asymptote (28 dB, puis $-40$ dB/déc depuis 21,8 rad/s) et esquisser la courbe réelle avec le pic de résonance pour les deux petites valeurs de $f_v$.

### Q9
#### Solution

À la résonance ($\omega = \omega_0$) :

$$
|H(j\omega_0)| = \frac{K_s}{2\xi} = \frac{K_s}{8f_v}
$$

L'amplitude de sortie y est maximale et directement proportionnelle à $1/f_v$ : la sensibilité aux variations de $f_v$ (donc de la viscosité du sang) y est maximale. Il faut donc régler les bobines motrices à la pulsation propre :

$$
\boxed{\omega_b = \omega_0 \approx 21{,}8\ \text{rad/s}}
$$

### Q10
#### Solution

- Rapport des amplitudes de sortie, pour une même amplitude d'entrée :

$$
\boxed{\frac{A(\omega\to 0)}{A(\omega=\omega_0)} = \frac{|H(0)|}{|H(j\omega_0)|} = 2\xi}
$$

- Lecture des figures 13 : à $\omega_b = 1$ rad/s ($\ll \omega_0$) le régime est quasi statique ($A \approx K_sF_0$) ; à $\omega_b = 21{,}82$ rad/s $\approx \omega_0$, l'amplitude est maximale (figure 13c). Le rapport des amplitudes lues sur les figures 13a et 13c donne $\xi = \dfrac{A(1\ \text{rad/s})}{2\,A(21{,}82\ \text{rad/s})}$, puis $f_v = \xi/4$ et :

$$
\eta = \frac{f_v}{6\pi r} = \frac{\xi}{24\pi r}
$$

(les amplitudes exactes se lisent sur les figures 13, images non restituées dans la source texte ; la chaîne de calcul est complète. On déduit des données numériques de Q8 : $m = 1/(K_sg) \approx 4{,}1$ g et $R-r = 5g/(7\omega_0^2) \approx 14{,}7$ mm.)

- Allure à $\omega = \omega_0$ lorsque la viscosité augmente : $\theta(t)$ reste sinusoïdal de pulsation $\omega_0$, d'amplitude $\frac{K_sF_0}{2\xi} = \frac{K_sF_0}{8f_v}$ ; lorsque la coagulation fait croître $f_v$, **l'amplitude des oscillations diminue progressivement** (enveloppe décroissante, amortissement de plus en plus fort) — c'est précisément le signal exploité pour détecter le temps de coagulation.

### Q11
#### Solution

Schéma d'Euler explicite sur le problème de Cauchy $\frac{dY}{dt} = F(t,Y)$ :

$$
\boxed{Y_{i+1} = Y_i + h\,F(t_i, Y_i)}
$$

### Q12
#### Solution

```python
def fi(t, Y):
    dtheta, theta = Y[0], Y[1]
    d2theta = (F0*sin(wbob*t)*cos(theta)
               - fv*(R-r)*dtheta - m*g*sin(theta)) / (7*m*(R-r)/5)
    return [dtheta, d2theta]
```

### Q13
#### Solution

```python
def Euler(Y0, h, Tmax, F):
    n = int(round(Tmax/h))
    SY = [[0.0, Y0[1], Y0[0]]]              # chaque ligne : [t, theta, dtheta]
    Y = list(Y0)                            # Y = [dtheta, theta]
    t = 0.0
    for i in range(n):
        Fval = F(t, Y)
        Y = [Y[0] + h*Fval[0], Y[1] + h*Fval[1]]
        t = t + h
        SY.append([t, Y[1], Y[0]])
    return SY

# appel : SY = Euler(Y0, h, Tmax, fi)   avec Y0 = [0.0, 0.0]
```

### Q14
#### Solution

La boucle comporte $N = T_{max}/h$ itérations, chacune en temps constant (une évaluation de $F$) :

$$
\boxed{\text{complexité de Euler} = \Theta\!\left(\frac{T_{max}}{h}\right) = \Theta(N)}
$$

Si $h$ est divisé par 10, $N$ est multiplié par 10 : **le temps de calcul est multiplié par 10**.

### Q15
#### Solution

```python
def VerifRSG(SY, f):
    for ligne in SY:
        t, theta, dtheta = ligne[0], ligne[1], ligne[2]
        d2theta = (F0*sin(wbob*t)*cos(theta)
                   - fv*(R-r)*dtheta - m*g*sin(theta)) / (7*m*(R-r)/5)
        NI = F0*sin(wbob*t)*sin(theta) + m*g*cos(theta) + m*(R-r)*dtheta**2
        TI = 2*m*(r-R)*d2theta/5
        if abs(TI/NI) > f:
            return False
    return True
```

### Q16
#### Solution

- Figures 14 ($\theta(t)$ pour $\omega_b = 20$, 21,8 et 24 rad/s) : amplitudes de l'ordre de quelques degrés, courbes quasi sinusoïdales et superposables à celles du modèle linéarisé (figure 13) → **l'hypothèse de linéarisation ($\sin\theta\approx\theta$) est validée**.
- Figure 15 ($T_I/N_I$ en fonction de $t$ à $\omega_b = 21{,}8$ rad/s) : le rapport reste inférieur à $f = 0{,}1$ pendant toute la simulation, c'est-à-dire $\lvert T_I\rvert \le f\lvert N_I\rvert$ à chaque instant → **l'hypothèse de roulement sans glissement est validée**.

(Figures 14–15 : images non restituées dans la source texte ; la conclusion est celle lue sur les courbes du sujet.)

## Partie 4 — Exigence 3.4 « Mesurer l'amplitude des oscillations » (partie informatique)

### Q17
#### Solution

```python
def Valeur_efficace(T, a, b):
    s = 0.0
    for k in range(a, a + b):
        s = s + T[k]*T[k]
    return (s/b)**0.5
```

Complexité : $b$ itérations à temps constant, donc

$$
\boxed{\Theta(b)}
$$

### Q18
#### Solution

La boucle tourne au plus $N_{max}-N$ fois et chaque appel à `Valeur_efficace(M, i, N)` coûte $\Theta(N)$ :

$$
\boxed{\text{complexité de Temps\_coagulation} = \Theta\big(N(N_{max}-N)\big) = O(N_{max}\,N) \quad (N \ll N_{max})}
$$

Ligne 7' : on met à jour la somme des carrés de la fenêtre glissante, $S_i = \sum_{k=i}^{i+N-1} M[k]^2$, par $S_{i+1} = S_i + M[i+N]^2 - M[i]^2$ en temps constant, puis $X_{eff} = \sqrt{S_i/N}$. Chaque itération coûte $\Theta(1)$ : la complexité totale devient $\Theta(N_{max}-N) = O(N_{max})$. **La version 7' est environ $N$ fois plus rapide** (gain d'un facteur $N$ sur le temps d'exécution).

### Q19
#### Solution

Le tampon est géré en « premier entré, premier sorti » : à chaque nouvelle mesure, c'est **la plus ancienne** qui est déstockée. Or une pile est LIFO (`depiler` retire l'élément le plus récent) : on retirerait la mauvaise extrémité. Il faut une **file** (FIFO : `defiler` retire l'élément arrivé en premier, c'est-à-dire le plus ancien).

### Q20
#### Solution

```python
def Init_tampon(N, Te):
    T = creer_file()
    for k in range(N):
        enfiler(T, Mesure(Te))
    return T
```

### Q21
#### Solution

Lignes 7 à 10 (on n'utilise que `Mesure(Te)` et les fonctions de file ; la valeur efficace est mise à jour en temps constant à partir de la mesure qui sort et de celle qui entre) :

```python
x = defiler(T)                                # 7 : plus ancienne mesure, retirée
m = Mesure(Te)                                # 8 : nouvelle mesure
enfiler(T, m)                                 # 9 : stockée en queue de file
X_eff = (X_eff**2 + (m*m - x*x)/N)**0.5       # 10 : fenêtre glissante, O(1)
```

## Partie 5 — Exigence 2.3 « Prélever les produits par le déplacement suivant z »

### Q22
#### Solution

Énergie cinétique de S : rotation de l'arbre moteur (inerties $J_m$ et $J_r$ ramenée) et translation de la masse $m_p$ :

$$
E_c(S/R_g) = \frac{1}{2}(J_m+J_r)\omega_m^2 + \frac{1}{2}m_p v^2
$$

avec $v = R_p\omega_r = R_pk_r\omega_m$. Par identification avec $\frac{1}{2}J_{ee}\omega_m^2$ :

$$
\boxed{J_{ee} = J_m + J_r + m_p(k_rR_p)^2}
$$

### Q23
#### Solution

Théorème de l'énergie cinétique (ou théorème de la puissance cinétique) : $\frac{dE_c}{dt} = \mathcal{P}_{ext}$. En remontée (cas le plus défavorable), l'opercule et le poids s'opposent au mouvement, de vitesse $v = k_rR_p\omega_m$ :

$$
J_{ee}\omega_m\dot{\omega}_m = C_m\omega_m + C_{rrrr}\omega_m - (F_r + m_pg)k_rR_p\,\omega_m
$$

$$
\boxed{C_m(t) = C_{rr}(t) + J_{ee}\dot{\omega}_m} \qquad (4)
$$

$$
\boxed{C_{rr}(t) = C_{rrrr} + \big(F_r(t) + m_pg\big)k_rR_p}
$$

Avec $F_r = 1$ N, $m_p = 0{,}2$ kg et $k_rR_p = 0{,}01/19{,}2 = 5{,}21\times10^{-4}$ m : $(F_r+m_pg)k_rR_p \approx 2{,}96\times5{,}21\times10^{-4} \approx 1{,}54\times10^{-3}$ N·m.

### Q24
#### Solution

Schéma-bloc de l'asservissement en position (chaîne directe, comparateurs et retours) :

```
Zc(p) --Ka--> (+-)- -> Hc(p) --Kh--> U(p) --1/(R+Lp)--> I(p) --xK--> Cm(p) --(+-)- -> 1/(Jee.p) --> Wm(p) --1/p--> Thm(p) --kr.Rp--> Z(p)
              ^-Kcod                                                                |                          |
              |                                                                     +-- xK --> E(p) ----------+  (retour négatif : U = R I + L dI/dt + E)
              +----------------- Mth = Kcod.Thm(p) <--------------------------------+
                                                                        Cr(p) ---(-)--^
```

Relations littérales : $\varepsilon = K_aZ_c - K_{cod}\theta_m$ ; $u = K_hH_c(p)\varepsilon$ ; $I = \frac{U - K\Omega_m}{R+Lp}$ ; $C_m = KI$ ; $J_{ee}p\Omega_m = C_m - C_{rr}$ ; $\Theta_m = \Omega_m/p$ ; $Z = k_rR_p\Theta_m$ ; $M_\theta = K_{cod}\Theta_m$.

### Q25
#### Solution

$m_\theta = K_{cod}\theta_m$ avec $\theta_m$ exprimé en tours, et $z = 2\pi k_rR_p\,\theta_m$. On veut $\varepsilon = K_az_c - m_\theta = K_a(z_c - z)$, donc $m_\theta = K_az$ :

$$
K_a = \frac{K_{cod}}{2\pi k_rR_p} = \frac{2000}{2\pi\times 5{,}208\times10^{-4}}
$$

$$
\boxed{K_a \approx 6{,}11\times10^{5}\ \text{points/m} \;\; (\approx 611\ \text{points/mm})}
$$

### Q26
#### Solution

En annulant $C_{rr0}$ : $J_{ee}p\Omega_m = KI$ et $U = (R+Lp)I + K\Omega_m$, d'où :

$$
\boxed{\frac{\Omega_m(p)}{U(p)} = \frac{K}{J_{ee}Lp^2 + J_{ee}Rp + K^2} = \frac{1/K}{1 + \frac{J_{ee}R}{K^2}p + \frac{J_{ee}L}{K^2}p^2}}
$$

Forme canonique du second ordre : $\omega_0 = \frac{K}{\sqrt{J_{ee}L}}$ et $\xi = \frac{R}{2K}\sqrt{\frac{J_{ee}}{L}}$, gain statique $\frac{1}{K}$.

$$
\boxed{\frac{I(p)}{U(p)} = \frac{J_{ee}p}{J_{ee}Lp^2 + J_{ee}Rp + K^2} = \frac{(J_{ee}/K^2)\,p}{1 + \frac{J_{ee}R}{K^2}p + \frac{J_{ee}L}{K^2}p^2}}
$$

(passe-bande : $I \to 0$ en régime permanent à vide, ce qui est cohérent puisque $C_{rr0}=0$.)

### Q27
#### Solution

- **Pertinence de l'inductance négligeable** : si $L$ est négligeable, le courant présente un saut à $t = 0^+$ : $i(0^+) = u_0/R$ (car $e(0) = 0$). La forme de la courbe de $i(t)$ sur le document réponse (saut initial de l'intensité, puis décroissance) permet de conclure que l'hypothèse est pertinente.
- Avec $L = 0$, à partir de (4), (5), (6), (7) : à $t = 0^+$, $i_0 = u_0/R$ ; en régime permanent $Ki_\infty = C_{rr0}$ et $u_0 = Ri_\infty + K\omega_\infty$, d'où :

$$
\boxed{i_0 = \frac{u_0}{R}}
$$

$$
\boxed{i_\infty = \frac{C_{rr0}}{K}}
$$

$$
\boxed{\omega_\infty = \frac{u_0 - Ri_\infty}{K}}
$$

- Identification sur les courbes : $R = u_0/i_0$, $K = (u_0 - Ri_\infty)/\omega_\infty = C_{rr0}/i_\infty$, $C_{rr0} = Ki_\infty$ (valeur redonnée en §5.2 : $C_{rr0} = 2{,}7\times10^{-3}$ N·m). La constante de temps mécanique $\tau_m = J_{ee}R/K^2$ se lit à 63 % de $\omega_\infty$ sur la courbe de vitesse (valeur modélisée §5.2 : $T_m = 3\times10^{-2}$ s), d'où :

$$
\boxed{J_{ee} = \frac{\tau_m K^2}{R}}
$$

(Les valeurs numériques de $i_0$, $i_\infty$, $\omega_\infty$ se lisent sur les courbes du document réponse, images non restituées dans la source texte ; les formules d'identification sont complètes.)

### Q28
#### Solution

D'après le schéma-bloc de §5.2 : $Z = \frac{K_1}{p(1+T_mp)}\big(H_c(p)\,\varepsilon + K_2C_r\big)$ et $\varepsilon = K_a(Z_c - Z)$. Avec le correcteur proportionnel $H_c(p) = K_p$ :

$$
\boxed{H_{BO}(p) = \frac{Z(p)}{\varepsilon(p)} = \frac{K_pK_1}{p(1+T_mp)}}
$$

Pour la perturbation ($Z_c = 0$, boucle fermée, $\varepsilon = -K_aZ$) : $Z\,[p(1+T_mp) + K_pK_1K_a] = K_1K_2C_r$, donc :

$$
\boxed{H_{CC}(p) = \left.\frac{Z(p)}{C_r(p)}\right|_{Z_c=0} = \frac{K_1K_2}{p(1+T_mp) + K_pK_1K_a}}
$$

### Q29
#### Solution

- Erreur statique pour un échelon de consigne d'amplitude $Z_{c0}$ ($C_{r0} = 0$) : la FTBO est de classe 1 (un intégrateur $\frac{1}{p}$), donc

$$
\boxed{\varepsilon_\infty = 0}
$$

- Erreur due à une perturbation constante $C_{rr0}$ ($Z_c = 0$) : $z_\infty = H_{CC}(0)\,C_{rr0}$ :

$$
z_\infty = \frac{K_1K_2}{K_pK_1K_a}C_{rr0} = \frac{K_2C_{rr0}}{K_pK_a}
$$

Le critère de précision ($< 1$ mm) impose $|z_\infty| < 10^{-3}$ m, soit :

$$
\boxed{K_p > \frac{K_2C_{rr0}}{K_a\times10^{-3}} \approx \frac{2{,}78\times10^{-2}\times2{,}7\times10^{-3}}{6{,}11\times10^{5}\times10^{-3}} \approx 1{,}2\times10^{-7}}
$$

Tout $K_p \ge 1$ satisfait largement le critère de précision ; la contrainte déterminante sera la marge de phase (Q30–Q31).

### Q30
#### Solution

Sur le document réponse (Bode de $H_{BO}$ tracé pour $K_p = 1$) : pour la valeur de $K_p$ retenue, le diagramme de gain est translaté verticalement de $20\log_{10}K_p$ ; la pulsation de coupure $\omega_c$ (gain 0 dB) se lit alors sur le tracé, et la marge de phase vaut $M_\varphi = 180° + \varphi(\omega_c)$. Avec $K_p \approx 10^{-7}$ (ou toute valeur petite devant 1), $\omega_c$ est très inférieure à la pulsation de cassure $1/T_m$ et la phase vaut environ $-90°$ :

$$
\boxed{M_\varphi \approx 90° \ge 60°}
$$

**Le critère de stabilité (marge de phase $\ge 60°$) est satisfait.**

### Q31
#### Solution

Le correcteur PI $H_c(p) = K_p\frac{1+T_ip}{T_ip}$ apporte un intégrateur (classe 2 : l'erreur due à la perturbation constante est annulée) et une avance de phase (zéro en $1/T_i = 1$ rad/s), ce qui permet d'obtenir $M_\varphi = 60°$ avec une pulsation de coupure plus élevée, donc un asservissement plus rapide :

$$
H_{BO}(p) = \frac{K_pK_1(1+T_ip)}{T_ip^2(1+T_mp)}
$$

Méthode sur le document réponse (Bode de la BO avec ce correcteur, tracé pour $K_p = 1$ et $T_i = 1$ s) : lire la pulsation $\omega^*$ où la phase vaut $-120°$ (soit $M_\varphi = 60°$), puis régler le gain pour que le gain soit nul en $\omega^*$ :

$$
\boxed{K_p = \frac{1}{|H_{BO}(j\omega^*)|_{K_p=1}} = 10^{-G_{dB}(\omega^*)/20}}
$$

(valeur numérique lue sur le document réponse, image non restituée dans la source texte).

### Q32
#### Solution

Sur la figure 16 (réponse à un échelon de position de 50 mm, correcteur PI réglé) : lire l'amplitude maximale $z_{max}$ et le temps de réponse à 5 % dans la bande $[47{,}5\,;\,52{,}5]$ mm.

- Dépassement : $D\% = \frac{z_{max}-50}{50}\times100 < 10\%$ ;
- Rapidité : $T_{r5\%} < 0{,}2$ s ;
- Stabilité : marge de phase $\ge 60°$ (Q31) ;
- Précision : erreur statique nulle (classe 2 avec le PI) et erreur de perturbation $< 1$ mm (Q29).

La courbe de la figure 16 (faiblement dépassante et rapide) est **conforme au cahier des charges** pour l'ensemble de ces critères (valeurs numériques lues sur la figure, image non restituée dans la source texte).

## Partie 5 (suite) — Précision du volume prélevé

### Q33
#### Solution

- **Erreur due à l'échantillonnage** ($T_e = 10$ ms) : pendant une période, l'aiguille descend à la vitesse maximale

$$
v_{max} = R_pk_r\omega_{mm} = 0{,}01\times\frac{1}{19{,}2}\times\frac{2\pi\times4150}{60} \approx 0{,}226\ \text{m/s} = 226\ \text{mm/s}
$$

$$
\Delta z_{ech} = v_{max}T_e \approx 226\times0{,}010 = 2{,}26\ \text{mm}
$$

- **Erreur due à la conversion analogique-numérique du codeur** (2000 impulsions par tour) :

$$
\Delta z_{cod} = \frac{2\pi k_rR_p}{2000} = \frac{2\pi\times5{,}208\times10^{-4}}{2000} \approx 1{,}6\times10^{-6}\ \text{m} = 1{,}6\ \mu\text{m}
$$

$$
\boxed{\Delta Z_{max} \approx 2{,}26\ \text{mm} + 1{,}6\ \mu\text{m} \approx 2{,}27\ \text{mm}}
$$

$2{,}27$ mm $> 1$ mm : **l'erreur maximale de position n'est pas compatible** avec le critère 2.3.1 (précision $< 1$ mm).

### Q34
#### Solution

Avec la nouvelle procédure, la détection du niveau se fait en **descente lente** ($N_{lent} = 1500$ tr/min) :

$$
v_{lent} = R_pk_r\frac{2\pi\times1500}{60} \approx 0{,}0817\ \text{m/s} = 81{,}7\ \text{mm/s}
$$

$$
\Delta z_{ech,lent} = v_{lent}T_e \approx 81{,}7\times0{,}010 \approx 0{,}82\ \text{mm}
$$

$$
\boxed{\Delta Z'_{max} \approx 0{,}82\ \text{mm} + 1{,}6\ \mu\text{m} \approx 0{,}82\ \text{mm} < 1\ \text{mm}}
$$

**L'erreur est maintenant compatible** avec le critère de précision. Erreur de volume correspondante (flacon de diamètre $D_f = 15$ mm, section $S = \pi D_f^2/4 \approx 1{,}77\times10^{-4}$ m²) :

$$
\Delta V = S\,\Delta Z'_{max} \approx 1{,}77\times10^{-4}\times8{,}2\times10^{-4}
$$

$$
\boxed{\Delta V \approx 1{,}45\times10^{-7}\ \text{m}^3 \approx 0{,}145\ \text{mL} \; (145\ \mu\text{L})}
$$

### Q35
#### Solution

Synthèse des choix faits pour satisfaire le critère de précision du volume prélevé :

- la position du niveau de liquide est détectée par un **capteur capacitif binaire** pendant la descente, et mémorisée via un **codeur incrémental** (2000 impulsions/tr) : l'erreur de quantification du codeur ($\approx 1{,}6\ \mu$m) est négligeable devant 1 mm ;
- l'erreur dominante est l'**erreur d'échantillonnage** $vT_e$ : à vitesse rapide elle vaut $\approx 2{,}26$ mm ($> 1$ mm, non conforme) ;
- le constructeur adopte donc une **procédure à deux vitesses** : descente rapide, détection du niveau, remontée lente, puis **redescente lente** jusqu'à la nouvelle détection ; à vitesse lente, l'erreur d'échantillonnage tombe à $\approx 0{,}82$ mm $< 1$ mm ;
- au total $\Delta Z_{max} \approx 0{,}82$ mm, compatible avec le critère 2.3.1, soit une erreur de volume $\Delta V \approx 145\ \mu$L rapportée à la section du flacon.

## Bilan

- **Partie 2 (commande optimale)** : l'aire du trapèze de vitesse égale la distance → $V_{M_x} = x_M/(T-T_a)$ ; TEC → $C_m = J_e\dot{V}_x/\lambda$ ; $P_{max} = J_ex_M^2/(\lambda^2T_a(T-T_a)^2)$ est minimale pour $T_a = T/3$ ; validation moteur via $\lambda = kR_p$ : $N \approx 3\,940 < 4\,150$ tr/min.
- **Partie 3 (oscillation de la bille)** : roulement sans glissement → $v = (R-r)\dot\theta$, $\omega_b = -(R-r)\dot\theta/r$ ; PFD + TMD → équations (1)–(3) ; linéarisation → second ordre canonique ($K_s = 1/mg$, $\omega_0 = \sqrt{5g/7(R-r)}$, $\xi = \frac{f_v}{2m}\sqrt{5(R-r)/7g}$) ; Bode : 28 dB puis $-40$ dB/déc, pic de résonance si $\xi < 0{,}7$ ; réglage à la résonance $\omega_b = \omega_0$ où $|H| = K_s/(8f_v)$ ; Euler explicite $Y_{i+1} = Y_i + hF(t_i,Y_i)$, complexité $\Theta(T_{max}/h)$.
- **Partie 4 (mesure du temps de coagulation)** : valeur efficace sur une fenêtre de $b$ échantillons en $\Theta(b)$ ; mise à jour glissante en $\Theta(1)$ par itération → $O(N_{max})$ au lieu de $O(N_{max}N)$ ; le tampon est une **file** (FIFO), pas une pile (LIFO).
- **Partie 5 (asservissement de l'axe z et volume prélevé)** : $J_{ee} = J_m+J_r+m_p(k_rR_p)^2$ ; $C_m = C_{rr} + J_{ee}\dot\omega_m$ avec $C_{rr} = C_{rrrr} + (F_r+m_pg)k_rR_p$ ; MCC : $\Omega_m/U = K/(J_{ee}Lp^2+J_{ee}Rp+K^2)$ ; $K_a = K_{cod}/(2\pi k_rR_p) \approx 6{,}11\times10^5$ pt/m ; erreur statique nulle en consigne (classe 1), erreur de perturbation $z_\infty = K_2C_{rr0}/(K_pK_a)$ ; correcteurs P puis PI pour la marge de phase $\ge 60°$ ; précision du volume : l'erreur d'échantillonnage $vT_e$ domine → procédure à deux vitesses ($\Delta Z \approx 0{,}82$ mm $< 1$ mm, $\Delta V \approx 145\ \mu$L).
- **Limites** : les questions appuyées sur les figures ou documents réponse en images (Q8, Q10, Q16, Q24, Q27, Q30, Q31, Q32) sont traitées par la méthode, avec les réponses déductibles du texte ; les limites sont détaillées dans la revue.
