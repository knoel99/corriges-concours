# CCINP MP — Sciences industrielles 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique filière MP de Sciences industrielles du concours CCINP, session 2015 (4 h, calculatrices autorisées, 22 pages dont 20 d'énoncé et 2 documents réponse). Le sujet porte sur l'**automate d'exploration de l'hémostase STA Compact** (laboratoire Stago) : lors d'un test de chronométrie, une bille oscille dans une cuvette de plasma chauffée sous l'action de bobines motrices ; la mesure de l'amplitude de ses oscillations (par bobines émettrice/réceptrice) donne le temps de coagulation.

**Découpage et notions mobilisées** — 5 parties, **35 questions** :

- **Partie 2 — exigence 2.2 « positionner une seringue » (Q1–Q4)** : loi de commande en trapèze de vitesse, théorème de l'énergie cinétique, optimisation d'une puissance, validation d'un moteur (poulie-courroie) ;
- **Partie 3 — exigence 3.3 « mettre la bille en oscillation » (Q5–Q16)** : dynamique du solide en roulement sans glissement (PFD, TMD), modèle du second ordre, diagramme de Bode, pulsation de résonance ; puis validation numérique par la méthode d'Euler explicite (Python ou Scilab), complexité, vérification du roulement sans glissement ;
- **Partie 4 — exigence 3.4 « mesurer l'amplitude des oscillations » (Q17–Q21)** : valeur efficace (RMS) sur fenêtre glissante, complexité, structures de pile et de file (tampon circulaire) ;
- **Partie 5 — exigence 2.3 « prélever les produits » (Q22–Q35)** : inertie équivalente, moteur à courant continu, asservissement de position (schéma-bloc, FTBO/FTBF, erreurs statiques, correcteurs P puis PI, marges de phase), puis précision du volume prélevé (échantillonnage, codeur incrémental, procédure à deux vitesses) et synthèse.

**Difficulté et gestion du temps** : 4 h pour 35 questions, avec deux parties informatiques (Q11–Q16, Q17–Q21) qui rapportent vite si le cours (Euler, complexité, files) est connu. Questions abordables à ne pas manquer : Q1–Q3 (géométrie/énergie simples), Q5–Q7 (modèle du second ordre classique), Q11–Q14 (Euler et complexité, cours direct), Q17–Q20 (RMS et file), Q22–Q23, Q33–Q34 (calculs de vitesse). Les tracés de Bode (Q8, Q30, Q31) se préparent au brouillon sur le document réponse.

**Limite de la source** : extraction texte sans OCR des figures et documents réponse (figures 13–16, DR Q8, Q24, Q27, Q30–Q31). Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée dans la revue.

## Partie 2 — Exigence 2.2 « Positionner une seringue au-dessus d'un flacon »

Cette partie détermine la loi de commande en vitesse optimale (trapèze) des axes $x$ et $y$ de la tête de pipetage. **Rappel de cours** : pour un trapèze de vitesse symétrique (accélération et décélération de même durée $T_a$), la distance parcourue est l'aire du trapèze, $x_M = V_{M_x}(T-T_a)$. Le TEC sur un ensemble de pièces ramenées à l'arbre moteur s'écrit $E_c = \frac{1}{2}J_e\omega_m^2$ ; sans couple résistant, $\mathcal{P} = \frac{dE_c}{dt} = C_m\omega_m$, d'où $C_m = J_e\dot{\omega}_m$. Le rapport de transmission $\lambda = V_x/\omega_m$ relie translation et rotation.

### Q1
> [!INDICATION]
> La distance parcourue est l'aire du profil de vitesse ; un trapèze symétrique d'hauteur $V_{M_x}$, de grande base $T$ et de petite base $T-2T_a$ a pour aire $V_{M_x}(T-T_a)$.

#### Solution

Aire du trapèze : deux triangles de base $T_a$ et de hauteur $V_{M_x}$, plus le rectangle central de largeur $T-2T_a$ :

$$
x_M = 2\times\frac{1}{2}V_{M_x}T_a + V_{M_x}(T-2T_a) = V_{M_x}(T-T_a)
$$

$$
\boxed{V_{M_x} = \frac{x_M}{T-T_a}}
$$

### Q2
> [!INDICATION]
> Appliquer le TEC à l'ensemble des pièces en mouvement : $E_c = \frac{1}{2}J_e\omega_m^2$, sans couple résistant, donc $C_m\omega_m = \frac{dE_c}{dt}$. Exprimer $\omega_m$ et $\dot\omega_m$ à l'aide de $\lambda = V_x/\omega_m$.

> [!INDICATION]
> Pendant l'accélération, $\dot{V}_x = V_{M_x}/T_a$ est constant ; la puissance $P = C_mV_x/\lambda$ croît avec $V_x$ sur cette phase : son maximum est atteint en fin d'accélération.

#### Solution

TEC : $\mathcal{P} = \frac{d}{dt}\left(\frac{1}{2}J_e\omega_m^2\right) = J_e\omega_m\dot{\omega}_m = C_m\omega_m$, d'où $C_m = J_e\dot{\omega}_m = \frac{J_e}{\lambda}\dot{V}_x$.

Accélération ($0 \le t \le T_a$) :

$$
\boxed{C_m = \frac{J_e V_{M_x}}{\lambda T_a}}
$$

Plateau ($T_a \le t \le T-T_a$) :

$$
\boxed{C_m = 0}
$$

Décélération ($T-T_a \le t \le T$) :

$$
\boxed{C_m = -\frac{J_e V_{M_x}}{\lambda T_a}}
$$

Puissance maximale (à $t = T_a$, où $V_x = V_{M_x}$ et le couple vaut $\frac{J_eV_{M_x}}{\lambda T_a}$) :

$$
\boxed{P_{max} = \frac{J_e V_{M_x}^2}{\lambda^2 T_a}}
$$

Avec $V_{M_x} = x_M/(T-T_a)$ :

$$
\boxed{P_{max} = \frac{J_e x_M^2}{\lambda^2 T_a (T-T_a)^2}}
$$

> [!METHODE]
> TEC sur un arbre moteur : $C_m = J_e\dot{\omega}_m$ dès qu'il n'y a pas de couple résistant — le couple ne sert qu'à accélérer l'inertie équivalente.

### Q3
> [!INDICATION]
> $P_{max}$ dépend de $T_a$ par le produit $T_a(T-T_a)^2$ au dénominateur : minimiser $P_{max}$ revient à maximiser ce produit. Dériver par rapport à $T_a$.

#### Solution

$$
g(T_a) = T_a(T-T_a)^2 \quad\Rightarrow\quad g'(T_a) = (T-T_a)^2 - 2T_a(T-T_a) = (T-T_a)(T-3T_a)
$$

$$
\boxed{T_a = \frac{T}{3}}
$$

> [!PIEGE]
> Ne pas confondre : c'est le produit $T_a(T-T_a)^2$ qu'on maximise (et non $T_a$ seul) ; la solution $T_a = T/2$ annulerait le plateau et n'est pas l'optimum.

### Q4
> [!INDICATION]
> Avec $T_a = T/3$ et $T = 1$ s, calculer $V_{M_x}$. Le rapport de transmission de la chaîne complète vaut $\lambda = kR_p$ (réducteur $\times$ poulie). En déduire $\omega_{mm} = V_{M_x}/\lambda$ et comparer à la vitesse nominale du moteur.

#### Solution

$$
V_{M_x} = \frac{0{,}550}{1-1/3} = 0{,}825\ \text{m/s}
$$

$$\lambda = kR_p = \frac{1}{10}\times 0{,}020 = 2\times10^{-3}\ \text{m}$$

$$
\omega_{mm} = \frac{V_{M_x}}{\lambda} = \frac{0{,}825}{2\times10^{-3}} = 412{,}5\ \text{rad/s}
$$

$$
N = \frac{60\,\omega_{mm}}{2\pi} \approx 3\,937\ \text{tr/min} < N_{mm} = 4\,150\ \text{tr/min}
$$

**Le choix du moteur est validé** (la vitesse disponible $V_{max} = \lambda\omega_{nom} \approx 0{,}869$ m/s dépasse $0{,}825$ m/s, marge $\approx 5\%$).

#### Compléments de cours — Partie 2 (trapèze de vitesse, TEC)

**Profil de vitesse en trapèze.** Pour un déplacement de distance $x_M$ en durée $T$ avec des temps d'accélération et de décélération égaux à $T_a$, la vitesse maximale est $V_{M_x} = \frac{x_M}{T-T_a}$ (aire du trapèze). La puissance instantanée fournie par le moteur, nulle couple résistant, vaut $P = J_e\omega_m\dot\omega_m$ ; elle est maximale en fin de phase d'accélération. En posant $u = T_a/T$, $P_{max} \propto \frac{1}{u(1-u)^2}$, dont le minimum est atteint pour $u = 1/3$ : c'est la **loi du tiers** (un tiers du temps à accélérer, un tiers à vitesse constante, un tiers à décélérer).

**Rapport de transmission d'une poulie-courroie.** Si le réducteur a pour rapport $k = \omega_{sortie}/\omega_{moteur}$ et la poulie de rayon $R_p$, alors $V = R_p\omega_{sortie} = kR_p\omega_m$ : le rapport global translation/rotation vaut $\lambda = kR_p$ (en m/rad).

## Partie 3 — Exigence 3.3 « Mettre la bille en oscillation »

Cette partie modélise la bille (masse $m$, rayon $r$) roulant sans glisser sur le rail circulaire de rayon $R$ de la cuvette, excitée par la force sinusoïdale $F(t) = F_0\sin(\omega_b t)$ des bobines motrices, et amortie par le frottement visqueux de Stokes $f_v = 6\pi r\eta$. **Rappel de cours** : roulement sans glissement en I : $\vec{V}(I,b/0) = \vec{0}$ et $\vec{V}(I) = \vec{V}(G) + \vec{\Omega}\wedge\overrightarrow{GI}$ ; PFD pour la résultante, TMD en G pour le moment ; pour un solide sphérique $J_G = \frac{2}{5}mr^2$. Forme canonique du second ordre : $H(p) = \frac{K}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$, avec résonance à $\omega_0$ si $\xi < 1/\sqrt2$, et $|H(j\omega_0)| = \frac{K}{2\xi}$.

### Q5
> [!INDICATION]
> Exprimer $\vec{V}(G,b/0)$ à partir de $\overrightarrow{OG} = (R-r)\vec{z_1}$, puis écrire la condition de roulement sans glissement en I avec $\overrightarrow{GI} = r\vec{z_1}$.

#### Solution

$\vec{V}(G,b/0) = \frac{d}{dt}[(R-r)\vec{z_1}] = (R-r)\dot{\theta}\,\vec{x_1}$ :

$$
\boxed{v = (R-r)\dot{\theta}}
$$

Roulement sans glissement en I : $\vec{V}(I,b/0) = \vec{V}(G,b/0) + \vec{\Omega}(b/0)\wedge\overrightarrow{GI} = [(R-r)\dot{\theta} + r\omega_b]\vec{x_1} = \vec{0}$ :

$$
\boxed{\omega_b = -\frac{R-r}{r}\dot{\theta}}
$$

### Q6
> [!INDICATION]
> Projeter le PFD sur $\vec{z_1}$ (attention à la force centripète $m(R-r)\dot\theta^2$ dans $\vec{a}(G)$) pour obtenir $N_I$ ; appliquer le TMD en G selon $\vec{y_0}$ (seul le moment de $T_I$ y contribue, bras de levier $r$) pour obtenir $T_I$. Combiner avec la projection du PFD sur $\vec{x_1}$ pour éliminer $T_I$.

#### Solution

PFD sur $\vec{z_1}$, avec $\vec{a}(G) = (R-r)\ddot{\theta}\vec{x_1} - (R-r)\dot{\theta}^2\vec{z_1}$ :

$$
N_I = F(t)\sin\theta + mg\cos\theta + m(R-r)\dot{\theta}^2 \qquad (1)
$$

TMD en G selon $\vec{y_0}$ : $J\dot{\omega}_b = rT_I$ avec $J = \frac{2}{5}mr^2$ et $\dot{\omega}_b = -\frac{R-r}{r}\ddot{\theta}$ :

$$
T_I = \frac{2}{5}m(r-R)\ddot{\theta} \qquad (2)
$$

PFD sur $\vec{x_1}$ puis injection de (2) :

$$
\boxed{\frac{7}{5}m(R-r)\ddot{\theta} + f_v(R-r)\dot{\theta} + mg\sin\theta = F(t)\cos\theta} \qquad (3)
$$

> [!METHODE]
> Pour un solide en rotation autour d'un point fixe, le TMD au point de contact (ou en G avec le bras de levier) fournit directement la composante tangentielle de la réaction, sans passer par la résultante.

### Q7
> [!INDICATION]
> Linéariser (3) au voisinage de $\theta = 0$, passer en Laplace (CI nulles) et mettre sous forme canonique en divisant par le terme constant $mg$.

#### Solution

$\sin\theta \approx \theta$, $\cos\theta \approx 1$ :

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

> [!PIEGE]
> Le $7/5$ vient de $1 + 2/5$ (translation de G + rotation propre de la bille) : ne pas oublier le terme d'inertie de rotation dans l'équation du mouvement.

### Q8
> [!INDICATION]
> Asymptotes : gain constant $20\log_{10}K_s \approx 28$ dB jusqu'à $\omega_0 = 21{,}8$ rad/s, puis $-40$ dB/déc. Avec $\xi = 4f_v$, calculer le pic de résonance $20\log_{10}\frac{K_s}{2\xi\sqrt{1-\xi^2}}$ quand $\xi < 1/\sqrt2$.

#### Solution

- $f_v = 0{,}005$ → $\xi = 0{,}02$ : pic $\approx 20\log_{10}\frac{25}{0{,}04} \approx 56$ dB à $\omega \approx \omega_0$ ;
- $f_v = 0{,}05$ → $\xi = 0{,}2$ : pic $\approx 20\log_{10}\frac{25}{0{,}4\times0{,}98} \approx 36$ dB ;
- $f_v = 0{,}2$ → $\xi = 0{,}8 > 1/\sqrt2$ : pas de pic ; à $\omega_0$ le gain réel $\approx 20\log_{10}\frac{25}{1{,}6} \approx 24$ dB est sous l'asymptote.

Sur le DR : asymptote 28 dB puis $-40$ dB/déc depuis 21,8 rad/s, et allure réelle avec pic pour les deux petits $f_v$.

### Q9
> [!INDICATION]
> Pour observer au mieux l'évolution de $f_v$, se placer là où le gain varie le plus avec $\xi$ : à la résonance, où $|H(j\omega_0)| = K_s/(2\xi)$ exactement.

#### Solution

$$
|H(j\omega_0)| = \frac{K_s}{2\xi} = \frac{K_s}{8f_v}
$$

L'amplitude y est maximale et proportionnelle à $1/f_v$ : la sensibilité à la viscosité y est maximale.

$$
\boxed{\omega_b = \omega_0 \approx 21{,}8\ \text{rad/s}}
$$

### Q10
> [!INDICATION]
> Le rapport demandé vaut $|H(0)|/|H(j\omega_0)|$. Ensuite, sur les figures 13, comparer l'amplitude à $\omega_b = 1$ rad/s (régime quasi statique) à celle à $\omega_b = 21{,}82$ rad/s (résonance, figure 13c).

> [!INDICATION]
> Pour l'allure à $\omega_0$ quand $f_v$ augmente : repartir de $|H(j\omega_0)| = K_s/(8f_v)$.

#### Solution

$$
\boxed{\frac{A(\omega\to 0)}{A(\omega=\omega_0)} = \frac{|H(0)|}{|H(j\omega_0)|} = 2\xi}
$$

Lecture des figures 13 : $\xi = \dfrac{A(1\ \text{rad/s})}{2\,A(21{,}82\ \text{rad/s})}$, puis $f_v = \xi/4$ et

$$
\eta = \frac{f_v}{6\pi r} = \frac{\xi}{24\pi r}
$$

(amplitudes lues sur les figures, images non restituées en texte ; on déduit des données de Q8 : $m \approx 4{,}1$ g et $R-r \approx 14{,}7$ mm). À $\omega = \omega_0$, lorsque la coagulation fait croître $f_v$, $\theta(t)$ reste sinusoïdal de pulsation $\omega_0$ mais **son amplitude $\frac{K_sF_0}{8f_v}$ diminue progressivement** : enveloppe décroissante, c'est le signal de détection du temps de coagulation.

> [!METHODE]
> Mesurer un amortissement $\xi$ sur des réponses sinusoïdales : à la résonance, le rapport amplitude à $\omega_0$ / amplitude statique vaut $\frac{1}{2\xi}$.

### Q11
> [!INDICATION]
> Schéma d'Euler explicite : on approche la dérivée par un taux d'accroissement entre $t_i$ et $t_{i+1}$.

#### Solution

$$
\boxed{Y_{i+1} = Y_i + h\,F(t_i, Y_i)}
$$

### Q12
> [!INDICATION]
> $Y = (\dot\theta, \theta)$ ; la seconde composante de $F$ se lit directement dans l'équation (3) résolue en $\ddot\theta$.

#### Solution

```python
def fi(t, Y):
    dtheta, theta = Y[0], Y[1]
    d2theta = (F0*sin(wbob*t)*cos(theta)
               - fv*(R-r)*dtheta - m*g*sin(theta)) / (7*m*(R-r)/5)
    return [dtheta, d2theta]
```

### Q13
> [!INDICATION]
> Boucler sur les $N = T_{max}/h$ pas : à chaque pas, appeler $F(t, Y)$, avancer $Y$ et le temps, et stocker la ligne $[t, \theta, \dot\theta]$ dans le tableau résultat SY initialisé avec la condition initiale.

#### Solution

```python
def Euler(Y0, h, Tmax, F):
    n = int(round(Tmax/h))
    SY = [[0.0, Y0[1], Y0[0]]]              # lignes : [t, theta, dtheta]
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
> [!INDICATION]
> Compter les itérations de la boucle et le coût d'une itération (une évaluation de F en temps constant). Puis relier $N$ et $h$.

#### Solution

$N = T_{max}/h$ itérations à temps constant :

$$
\boxed{\text{complexité} = \Theta\!\left(\frac{T_{max}}{h}\right) = \Theta(N)}
$$

Si $h$ est divisé par 10, $N$ est multiplié par 10 : **le temps de calcul est multiplié par 10**.

### Q15
> [!INDICATION]
> Pour chaque ligne de SY, recalculer $\ddot\theta$ (équation (3)), puis $N_I$ et $T_I$ par (1) et (2), et tester $\lvert T_I/N_I\rvert \le f$. Renvoyer False dès qu'un instant viole le critère.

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
> [!INDICATION]
> Deux comparaisons : figures 14 (solution non linéaire) vs figure 13 (modèle linéarisé) pour la linéarisation ; figure 15 ($T_I/N_I$ vs $t$) vs le seuil $f = 0{,}1$ pour le roulement sans glissement.

#### Solution

- Figures 14 : amplitudes de quelques degrés, courbes superposables au modèle linéarisé → **linéarisation validée** ;
- Figure 15 : $\lvert T_I/N_I\rvert < f = 0{,}1$ à chaque instant → **roulement sans glissement validé**.

(Figures 14–15 : images non restituées dans la source texte ; conclusion lue sur les courbes du sujet.)

#### Compléments de cours — Partie 3 (dynamique de la bille, second ordre, Euler)

**Roulement sans glissement.** Au point de contact I, $\vec{V}(I,\text{solide}/\text{rail}) = \vec{0}$, ce qui relie la vitesse de translation de G et la vitesse de rotation propre : ici $v = (R-r)\dot\theta$ et $\omega_b = -\frac{R-r}{r}\dot\theta$. L'hypothèse n'est valable que si l'adhérence est suffisante : $\lvert T_I\rvert \le f\lvert N_I\rvert$ (loi de Coulomb), vérifiée a posteriori (Q15–Q16).

**Équation du mouvement et second ordre.** La combinaison PFD + TMD donne $\frac{7}{5}m(R-r)\ddot\theta + f_v(R-r)\dot\theta + mg\sin\theta = F(t)\cos\theta$ ; le facteur $\frac{7}{5}$ traduit l'inertie de rotation propre de la sphère ($J_G = \frac{2}{5}mr^2$) ajoutée à la translation de G. Après linéarisation, $H(p) = \frac{1/(mg)}{1 + \frac{f_v(R-r)}{mg}p + \frac{7(R-r)}{5g}p^2}$ : c'est un passe-bas du second ordre de gain $K_s = 1/(mg)$, de pulsation propre $\omega_0 = \sqrt{5g/7(R-r)}$ et d'amortissement $\xi = \frac{f_v}{2m}\sqrt{5(R-r)/7g}$.

**Résonance et mesure d'amortissement.** Pour $\xi < 1/\sqrt2$, le gain présente un pic à $\omega \approx \omega_0\sqrt{1-2\xi^2}$ ; exactement à $\omega_0$, $|H(j\omega_0)| = K_s/(2\xi)$. C'est pourquoi on excite à $\omega_b = \omega_0$ : l'amplitude $\propto 1/f_v$ y est maximale et directement sensible à la viscosité (Q9–Q10).

**Méthode d'Euler explicite.** Pour $\frac{dY}{dt} = F(t,Y)$, le schéma $Y_{i+1} = Y_i + hF(t_i,Y_i)$ est d'ordre 1, stable si $h$ est assez petit, et de complexité $\Theta(1)$ par pas, donc $\Theta(T_{max}/h)$ au total : diviser $h$ par 10 multiplie le temps de calcul par 10 (Q11–Q14).

## Partie 4 — Exigence 3.4 « Mesurer l'amplitude des oscillations » (partie informatique)

Cette partie écrit l'algorithme de calcul du temps de coagulation à partir des mesures échantillonnées (période $T_e$, tableau M de taille $N_{max}$). **Rappel de cours** : valeur efficace (RMS) sur $b$ échantillons à partir de l'indice $a$ : $X_{eff} = \sqrt{\frac{1}{b}\sum_{k=a}^{a+b-1} x_k^2}$ (dans l'algorithme, la fenêtre vaut toujours $N$, donc $b = N$). Complexité : une boucle de $b$ tours en temps constant vaut $\Theta(b)$. Structures : pile = LIFO (`depiler` retire le dernier entré), file = FIFO (`defiler` retire le premier entré) ; toutes les opérations de base sont en temps constant.

### Q17
> [!INDICATION]
> Une boucle de $a$ à $a+b-1$ qui accumule les carrés, puis racine de la moyenne. Le diviseur est $b$ (qui vaut $N$ dans l'algorithme).

#### Solution

```python
def Valeur_efficace(T, a, b):
    s = 0.0
    for k in range(a, a + b):
        s = s + T[k]*T[k]
    return (s/b)**0.5
```

$$
\boxed{\Theta(b)}
$$

### Q18
> [!INDICATION]
> La boucle principale tourne au plus $N_{max}-N$ fois ; chaque appel à Valeur\_efficace coûte $\Theta(N)$. Pour la ligne 7', remarquer que la fenêtre glisse d'un indice : la somme des carrés se met à jour en retirant le carré de l'élément qui sort et en ajoutant celui qui entre.

#### Solution

$$
\boxed{\Theta\big(N(N_{max}-N)\big) = O(N_{max}\,N)}
$$

Ligne 7' : $S_{i+1} = S_i + M[i+N]^2 - M[i]^2$ en $\Theta(1)$, puis $X_{eff} = \sqrt{S_i/N}$ : complexité totale $\Theta(N_{max}-N) = O(N_{max})$. **Gain d'un facteur $\approx N$ sur le temps d'exécution.**

> [!METHODE]
> Dès qu'une grandeur se calcule sur une fenêtre glissante, maintenir la somme (des carrés) plutôt que de tout recalculer : on passe de $\Theta(N)$ à $\Theta(1)$ par pas.

### Q19
> [!INDICATION]
> Relire la règle du tampon : « la plus ancienne mesure est déstockée ». Quelle structure retire l'élément le plus ancien ?

#### Solution

Le tampon est FIFO (premier entré, premier sorti) : c'est la **plus ancienne** mesure qui est retirée à chaque arrivée. Une pile est LIFO (`depiler` retire le **dernier** arrivé) : elle retirerait la mauvaise extrémité. Il faut une **file** (`defiler` retire le premier arrivé).

### Q20
> [!INDICATION]
> Créer une file vide, puis enfiler N mesures successives obtenues par Mesure(Te).

#### Solution

```python
def Init_tampon(N, Te):
    T = creer_file()
    for k in range(N):
        enfiler(T, Mesure(Te))
    return T
```

### Q21
> [!INDICATION]
> À chaque itération : retirer la plus ancienne mesure avec defiler, acquérir la nouvelle avec Mesure(Te), la stocker avec enfiler, et mettre à jour la valeur efficace en temps constant (carré de la mesure entrante moins carré de la mesure sortante).

#### Solution

```python
x = defiler(T)                                # 7 : plus ancienne mesure, retirée
m = Mesure(Te)                                # 8 : nouvelle mesure
enfiler(T, m)                                 # 9 : stockée en queue de file
X_eff = (X_eff**2 + (m*m - x*x)/N)**0.5       # 10 : fenêtre glissante, O(1)
```

#### Compléments de cours — Partie 4 (RMS, complexité, files)

**Valeur efficace sur fenêtre glissante.** $X_{eff}(i) = \sqrt{\frac{1}{N}\sum_{k=i}^{i+N-1}x_k^2}$ mesure l'amplitude du signal autour de l'instant $i$. La recalculer à chaque pas coûte $\Theta(N)$ ; en maintenant la somme des carrés $S_i$ et en la mettant à jour par $S_{i+1} = S_i + x_{i+N}^2 - x_i^2$, chaque pas coûte $\Theta(1)$ (Q17–Q18).

**Pile vs file.** Pile = LIFO (`empiler`/`depiler` sur la tête) : dernier entré, premier sorti. File = FIFO (`enfiler` en queue, `defiler` en tête) : premier entré, premier sorti. Un tampon circulaire de mesures, où la plus ancienne valeur est remplacée par la nouvelle, est une file (Q19–Q21). Toutes les opérations de base (créer, enfiler/empiler, defiler/depiler) sont en temps constant.

## Partie 5 — Exigence 2.3 « Prélever les produits par le déplacement suivant z »

Cette partie modélise puis asservit l'axe vertical (moteur à courant continu + réducteur + pignon-crémaillère), et règle la précision du volume prélevé. **Rappel de cours** : inertie équivalente ramenée à l'arbre moteur ($E_c = \frac{1}{2}J_{ee}\omega_m^2$) ; TEC ; équations du MCC ($u = Ri + L\frac{di}{dt} + e$, $e = K\omega_m$, $C_m = Ki$) ; asservissement : FTBO/FTBF, classe, erreur statique ($\varepsilon_\infty = \lim_{p\to0}p\varepsilon(p)$), marge de phase $M_\varphi = 180° + \varphi(\omega_c)$, correcteurs P et PI ; pignon-crémaillère : $v = R_p\omega_r$, $z = k_rR_p\theta_m$.

### Q22
> [!INDICATION]
> Écrire $E_c(S/R_g)$ comme somme de la partie rotation (arbre moteur, inerties $J_m$ et $J_r$) et de la partie translation ($m_p$, vitesse $v$), avec $v = R_pk_r\omega_m$, puis identifier à $\frac{1}{2}J_{ee}\omega_m^2$.

#### Solution

$$
E_c(S/R_g) = \frac{1}{2}(J_m+J_r)\omega_m^2 + \frac{1}{2}m_p v^2, \qquad v = R_pk_r\omega_m
$$

$$
\boxed{J_{ee} = J_m + J_r + m_p(k_rR_p)^2}
$$

### Q23
> [!INDICATION]
> En remontée (cas défavorable), TEC : $\frac{dE_c}{dt} = C_m\omega_m + C_{rrrr}\omega_m - (F_r + m_pg)v$. Exprimer $v$ en fonction de $\omega_m$ et identifier la forme $C_m = C_{rr} + J_{ee}\dot\omega_m$.

#### Solution

$$
J_{ee}\omega_m\dot{\omega}_m = C_m\omega_m + C_{rrrr}\omega_m - (F_r + m_pg)k_rR_p\,\omega_m
$$

$$
\boxed{C_m(t) = C_{rr}(t) + J_{ee}\dot{\omega}_m} \qquad (4)
$$

$$
\boxed{C_{rr}(t) = C_{rrrr} + \big(F_r(t) + m_pg\big)k_rR_p \approx C_{rrrr} + 1{,}54\times10^{-3}\ \text{N·m}}
$$

### Q24
> [!INDICATION]
> Suivre le signal : consigne $Z_c$ → adaptateur $K_a$ → comparateur avec la mesure du codeur → correcteur $H_c$ → hacheur $K_h$ → équations du moteur (5)–(7) → équation mécanique (4) → intégration $1/p$ → pignon-crémaillère $k_rR_p$ → position $z$. Ne pas oublier le retour de f.c.e.m. $e = K\omega_m$ sur l'équation électrique et le retour du couple résistant.

#### Solution

```
Zc(p) --Ka--> (+-)- -> Hc(p) --Kh--> U(p) --1/(R+Lp)--> I(p) --xK--> Cm(p) --(+-)- -> 1/(Jee.p) --> Wm(p) --1/p--> Thm(p) --kr.Rp--> Z(p)
              ^-Kcod                                                                |                          |
              |                                                                     +-- xK --> E(p) ----------+  (retour négatif : U = R I + L dI/dt + E)
              +----------------- Mth = Kcod.Thm(p) <--------------------------------+
                                                                        Cr(p) ---(-)--^
```

Relations : $\varepsilon = K_aZ_c - K_{cod}\theta_m$ ; $u = K_hH_c(p)\varepsilon$ ; $I = \frac{U-K\Omega_m}{R+Lp}$ ; $C_m = KI$ ; $J_{ee}p\Omega_m = C_m - C_{rr}$ ; $\Theta_m = \Omega_m/p$ ; $Z = k_rR_p\Theta_m$ ; $M_\theta = K_{cod}\Theta_m$.

### Q25
> [!INDICATION]
> Exprimer $m_\theta$ en fonction de $z$ (passer par $\theta_m$ en tours : $z = 2\pi k_rR_p\theta_m$), puis identifier $K_a$ pour que $\varepsilon = K_a(z_c - z)$.

#### Solution

$$
K_a = \frac{K_{cod}}{2\pi k_rR_p} = \frac{2000}{2\pi\times 5{,}208\times10^{-4}}
$$

$$
\boxed{K_a \approx 6{,}11\times10^{5}\ \text{points/m} \;\; (\approx 611\ \text{points/mm})}
$$

### Q26
> [!INDICATION]
> En annulant $C_{rr0}$, éliminer $I$ entre $U = (R+Lp)I + K\Omega_m$ et $J_{ee}p\Omega_m = KI$. Mettre sous forme canonique (diviser par $K^2$).

#### Solution

$$
\boxed{\frac{\Omega_m(p)}{U(p)} = \frac{K}{J_{ee}Lp^2 + J_{ee}Rp + K^2} = \frac{1/K}{1 + \frac{J_{ee}R}{K^2}p + \frac{J_{ee}L}{K^2}p^2}}
$$

avec $\omega_0 = \frac{K}{\sqrt{J_{ee}L}}$, $\xi = \frac{R}{2K}\sqrt{\frac{J_{ee}}{L}}$.

$$
\boxed{\frac{I(p)}{U(p)} = \frac{J_{ee}p}{J_{ee}Lp^2 + J_{ee}Rp + K^2} = \frac{(J_{ee}/K^2)p}{1 + \frac{J_{ee}R}{K^2}p + \frac{J_{ee}L}{K^2}p^2}}
$$

### Q27
> [!INDICATION]
> Si $L$ est négligeable, le courant saute à $t = 0^+$ à $i_0 = u_0/R$. En régime permanent, $Ki_\infty = C_{rr0}$ et $u_0 = Ri_\infty + K\omega_\infty$. Lire ces grandeurs sur les courbes du DR, puis en déduire $R$, $K$, $C_{rr0}$, et $J_{ee}$ via la constante de temps mécanique $\tau_m = J_{ee}R/K^2$ (lue à 63 % de $\omega_\infty$).

#### Solution

$$
\boxed{i_0 = \frac{u_0}{R}, \qquad i_\infty = \frac{C_{rr0}}{K}, \qquad \omega_\infty = \frac{u_0 - Ri_\infty}{K}}
$$

$R = u_0/i_0$, $K = (u_0 - Ri_\infty)/\omega_\infty = C_{rr0}/i_\infty$, $C_{rr0} = Ki_\infty = 2{,}7\times10^{-3}$ N·m (donné en §5.2) ;

$$
\boxed{J_{ee} = \frac{\tau_mK^2}{R}}
$$

(courbes du DR en images non restituées en texte ; formules d'identification complètes.)

> [!PIEGE]
> Ne pas oublier la f.c.e.m. dans la maille en régime permanent : $u_0 = Ri_\infty + K\omega_\infty$, et non $u_0 = Ri_\infty$.

### Q28
> [!INDICATION]
> Depuis le schéma de §5.2 : $Z = \frac{K_1}{p(1+T_mp)}(H_c\varepsilon + K_2C_r)$. La BO s'obtient avec $C_r = 0$ ; pour $H_{CC}$, poser $Z_c = 0$ (donc $\varepsilon = -K_aZ$) et résoudre en Z.

#### Solution

$$
\boxed{H_{BO}(p) = \frac{Z(p)}{\varepsilon(p)} = \frac{K_pK_1}{p(1+T_mp)}}
$$

$$
\boxed{H_{CC}(p) = \left.\frac{Z(p)}{C_r(p)}\right|_{Z_c=0} = \frac{K_1K_2}{p(1+T_mp) + K_pK_1K_a}}
$$

### Q29
> [!INDICATION]
> Erreur statique = limite de $p\varepsilon(p)$ quand $p\to0$ (théorème de la valeur finale). Noter la classe de la BO. Pour la perturbation, utiliser $H_{CC}(0)$ et traduire « précision < 1 mm » sur $z_\infty$.

#### Solution

La BO est de classe 1 → pour un échelon de consigne :

$$
\boxed{\varepsilon_\infty = 0}
$$

Perturbation constante : $z_\infty = H_{CC}(0)C_{rr0} = \frac{K_2C_{rr0}}{K_pK_a}$. Critère $|z_\infty| < 10^{-3}$ m :

$$
\boxed{K_p > \frac{K_2C_{rr0}}{K_a\times10^{-3}} \approx 1{,}2\times10^{-7}}
$$

Tout $K_p \ge 1$ convient : la contrainte déterminante est la marge de phase (Q30–Q31).

### Q30
> [!INDICATION]
> Sur le DR (Bode pour $K_p = 1$), un changement de $K_p$ translate le gain de $20\log_{10}K_p$ sans toucher à la phase : lire la nouvelle pulsation de coupure $\omega_c$, puis $M_\varphi = 180° + \varphi(\omega_c)$.

#### Solution

Avec $K_p \approx 10^{-7}$, $\omega_c \ll 1/T_m$, donc $\varphi(\omega_c) \approx -90°$ :

$$
\boxed{M_\varphi \approx 90° \ge 60°}
$$

**Critère de stabilité satisfait.**

### Q31
> [!INDICATION]
> Justifier le PI : intégrateur (classe 2, erreur de perturbation nulle) + avance de phase par le zéro $1/T_i$. Sur le DR (Bode pour $K_p = 1$, $T_i = 1$ s), trouver la pulsation $\omega^*$ où la phase vaut $-120°$, puis ajuster $K_p$ pour que le gain y soit nul.

#### Solution

$$
H_{BO}(p) = \frac{K_pK_1(1+T_ip)}{T_ip^2(1+T_mp)}
$$

$$
\boxed{K_p = 10^{-G_{dB}(\omega^*)/20}}
$$

avec $\omega^*$ lue sur le DR à $\varphi = -120°$ (image non restituée en texte).

### Q32
> [!INDICATION]
> Sur la figure 16, lire $z_{max}$ et le $T_{r5\%}$ (bande $[47{,}5; 52{,}5]$ mm) et confronter aux critères 2.3.1–2.3.4 du diagramme d'exigences (précision < 1 mm, $M_\varphi \ge 60°$, $T_{r5\%} < 0{,}2$ s, dépassement < 10 %).

#### Solution

$D\% = \frac{z_{max}-50}{50}\times100 < 10\%$, $T_{r5\%} < 0{,}2$ s, $M_\varphi \ge 60°$ (Q31), précision $< 1$ mm (Q29) : la courbe de la figure 16 est **conforme au cahier des charges** (lectures sur la figure, image non restituée en texte).

### Q33
> [!INDICATION]
> Erreur d'échantillonnage : pendant $T_e$, l'aiguille parcourt $v_{max}T_e$ avec $v_{max} = R_pk_r\omega_{mm}$. Erreur du codeur : un tour moteur vaut $2\pi k_rR_p$ en déplacement, divisé par 2000 impulsions.

#### Solution

$$v_{max} = R_pk_r\frac{2\pi\times4150}{60} \approx 226\ \text{mm/s} \quad\Rightarrow\quad \Delta z_{ech} = v_{max}T_e \approx 2{,}26\ \text{mm}$$

$$
\Delta z_{cod} = \frac{2\pi k_rR_p}{2000} \approx 1{,}6\ \mu\text{m}
$$

$$
\boxed{\Delta Z_{max} \approx 2{,}27\ \text{mm} > 1\ \text{mm} \;\Rightarrow\; \text{non compatible}}
$$

### Q34
> [!INDICATION]
> Même calcul à vitesse lente ($N_{lent} = 1500$ tr/min). L'erreur de volume s'obtient en multipliant $\Delta Z'_{max}$ par la section du flacon $S = \pi D_f^2/4$.

#### Solution

$$v_{lent} = R_pk_r\frac{2\pi\times1500}{60} \approx 81{,}7\ \text{mm/s} \quad\Rightarrow\quad \Delta z_{ech,lent} \approx 0{,}82\ \text{mm}$$

$$
\boxed{\Delta Z'_{max} \approx 0{,}82\ \text{mm} < 1\ \text{mm} \;\Rightarrow\; \text{compatible}}
$$

$$
\boxed{\Delta V = \frac{\pi D_f^2}{4}\Delta Z'_{max} \approx 1{,}45\times10^{-7}\ \text{m}^3 \approx 145\ \mu\text{L}}
$$

> [!METHODE]
> L'erreur d'échantillonnage $vT_e$ domine toujours l'erreur de quantification : pour la réduire, on agit sur la vitesse au moment de la détection (d'où la procédure à deux vitesses), pas sur le codeur.

### Q35
> [!INDICATION]
> Reprendre la chaîne de détection (capteur capacitif + codeur) et chiffrer chaque source d'erreur avant et après la procédure à deux vitesses.

#### Solution

Synthèse : détection du niveau par **capteur capacitif** pendant la descente et mémorisation par **codeur incrémental** (erreur de quantification $\approx 1{,}6\ \mu$m, négligeable) ; erreur dominante = **échantillonnage** $vT_e$ (2,26 mm à vitesse rapide, non conforme) ; adoption d'une **procédure à deux vitesses** (descente rapide, remontée lente, redescente lente jusqu'à la détection) qui ramène l'erreur à $\approx 0{,}82$ mm $< 1$ mm ; erreur de volume résultante $\Delta V \approx 145\ \mu$L.

#### Compléments de cours — Partie 5 (MCC, asservissement, précision)

**Inertie équivalente et TEC.** Toute l'énergie cinétique de la chaîne (rotations ramenées à l'arbre moteur + translation) s'écrit $\frac{1}{2}J_{ee}\omega_m^2$ avec $J_{ee} = J_m + J_r + m_p(k_rR_p)^2$ ; le TEC donne alors $C_m = C_{rr} + J_{ee}\dot\omega_m$, où le couple résistant ramené inclut l'opercule et le poids (Q22–Q23).

**Machine à courant continu.** $u = Ri + L\frac{di}{dt} + K\omega_m$, $C_m = Ki$. En régime permanent à vide ($C_{rr0}=0$) : $i_\infty = 0$, $\omega_\infty = u/K$. Les transferts $\Omega_m/U$ (passe-bas du second ordre, gain $1/K$) et $I/U$ (passe-bande) se mettent sous forme canonique (Q26–Q27).

**Asservissement de position.** Après adaptation ($K_a = K_{cod}/(2\pi k_rR_p)$, Q25), la FTBO vaut $H_{BO} = \frac{K_pK_1}{p(1+T_mp)}$ : classe 1, donc erreur statique nulle sur un échelon de consigne ; l'erreur due à une perturbation constante vaut $z_\infty = \frac{K_2C_{rr0}}{K_pK_a}$ (Q28–Q29). La marge de phase se règle par le gain $K_p$ (Q30) ; un correcteur PI ajoute un intégrateur (erreur de perturbation nulle) et une avance de phase qui permet $M_\varphi = 60°$ avec une bande passante plus grande (Q31–Q32).

**Précision d'une mesure échantillonnée.** L'erreur de position due à l'échantillonnage vaut au plus $vT_e$ (distance parcourue pendant une période) ; celle due au codeur vaut un pas de quantification $\frac{2\pi k_rR_p}{2000}$. Comme $vT_e \gg$ pas de codeur, c'est la vitesse au moment de la détection qu'il faut réduire : d'où la procédure à deux vitesses (Q33–Q35).

## Bilan

**Méthodes à retenir** :

- Trapèze de vitesse : aire = distance ($V_{M_x} = x_M/(T-T_a)$) ; TEC → $C_m = J_e\dot V_x/\lambda$ ; optimum de puissance pour $T_a = T/3$ (Q1–Q3) ; validation moteur via $\lambda = kR_p$ (Q4).
- Solide en roulement sans glissement : $\vec{V}(I)=\vec{0}$ → liaison entre $v$ et $\omega_b$ ; PFD + TMD → équations du mouvement ; linéarisation → second ordre canonique ($K_s$, $\omega_0$, $\xi$) ; Bode et résonance ($|H(j\omega_0)| = K_s/2\xi$) ; réglage de l'excitation à $\omega_0$ pour mesurer la viscosité (Q5–Q10).
- Euler explicite : $Y_{i+1} = Y_i + hF(t_i,Y_i)$, complexité $\Theta(T_{max}/h)$ (Q11–Q14) ; vérification du RSG par $\lvert T_I/N_I\rvert \le f$ (Q15–Q16).
- Valeur efficace sur fenêtre glissante : $\Theta(b)$ par recalcul, $\Theta(1)$ par mise à jour de la somme des carrés ; tampon = file (FIFO), pas une pile (Q17–Q21).
- Asservissement : inertie équivalente $J_{ee} = J_m+J_r+m_p(k_rR_p)^2$ ; MCC ($\Omega/U$, $I/U$) ; $K_a = K_{cod}/(2\pi k_rR_p)$ ; FTBO/FTBF, classe 1 → erreur statique nulle en consigne, erreur de perturbation $z_\infty = K_2C_{rr0}/(K_pK_a)$ ; correcteur P (stabilité) puis PI (marge de phase 60° + erreur de perturbation nulle) (Q22–Q32).
- Précision du volume : erreur d'échantillonnage $vT_e$ dominante → procédure à deux vitesses, $\Delta Z \approx 0{,}82$ mm, $\Delta V \approx 145\ \mu$L (Q33–Q35).

**Pré-requis à revoir** : TEC/TMD et roulement sans glissement, formes canoniques et Bode du second ordre, MCC et asservissement (erreurs statiques, marges, correcteurs P/PI), Euler explicite et complexité, piles/files.

**Questions classiques transposables** : Q2–Q3 (optimisation de trapèze), Q6–Q7 (modèle du second ordre d'un solide roulant), Q9–Q10 (mesure d'amortissement à la résonance), Q14/Q18 (complexité et fenêtre glissante), Q19–Q21 (file vs pile), Q29 (erreur statique et classe), Q33–Q34 (erreur d'échantillonnage et deux vitesses).

**Limites** : questions appuyées sur des images non OCRisées (figures 13–16, DR Q8, Q24, Q27, Q30–Q31) traitées par la méthode, avec les valeurs déduites du texte ; la revue détaille ces limites.
