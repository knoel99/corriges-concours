# CCINP MP — Sciences industrielles 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/33977f5e6e4be3cab0e7f4a6383cb1490a53f0ac#diff-05d4f0479eee95016503919dc6e1577fec2d84fd000e008ee8eba27e025d3c0a) |

## Présentation du sujet

Épreuve spécifique de Sciences industrielles du concours CCINP, filière MP, session 2019 (jeudi 2 mai, 14 h – 18 h, durée 4 h, calculatrices autorisées). Le sujet (16 pages, annexes en page 16, 4 pages de documents réponse) porte sur la **réplique terrestre du système InSIGHT** (mission CNES d'exploration de la structure interne de Mars) et plus précisément sur le sous-système **SEIS** (sismomètre) et son **système de déploiement DPL** : un bras articulé à deux segments (bras 1, avant-bras 2) actionné par deux moto-réducteurs pas à pas déploie la sphère SEIS, dont les trois pieds sont réglés en position par des vérins électriques asservis.

Le sujet comporte **sept parties indépendantes et 35 questions** :

- **Partie I — Positionnement (Q1–Q3)** : modèle géométrique direct du bras (deux segments de longueur L = 0,5 m), projection, inversion pour commander la position de la pince P par deux angles articulaires θ1, θ2 (exigence 002) ;
- **Partie II — Vitesse de la sphère (Q4–Q5)** : vitesse du point P, condition de translation circulaire de l'avant-bras 2, taux de rotation maximal Ω1/0 compatible avec l'exigence 003 (vitesse de la pince ≤ 20 mm/s) ;
- **Partie III — Capacité statique (Q6–Q7)** : couple statique du moto-réducteur M01 dans la position la plus défavorable, couple de maintien minimal du moteur pas à pas (réducteur de rapport λ = 82) ;
- **Partie IV — Capacités dynamiques (Q8–Q12)** : matrice d'inertie du bras 1 (plans de symétrie), théorème de Huygens, moment d'inertie de Σ = {1, 2, S} autour de (O, z0), équation du mouvement avec M02 arrêté à θ2 = 0 (théorème du moment cinétique), simplification au voisinage de la position la plus défavorable ;
- **Partie V — Vérin électrique des pieds (Q13–Q25)** : chaîne réducteur + vis-écrou + machine à courant continu, couple résistant ramené à l'arbre moteur, schémas-blocs de la MCC, identification d'une fonction de transfert du 1er ordre sur le DR2, asservissement en position (FTBO classe 1, diagrammes de Bode, marges de stabilité, temps de réponse à 5 %), réglage d'un correcteur proportionnel (exigences 004, 005, 006) ;
- **Partie VI — Loi de commande (Q26–Q30, informatique pour tous)** : fonctions Python/Arduino (consigne rapide/lente, impulsion de déclenchement, mesure de distance par capteur à ultrasons) ;
- **Partie VII — Base de données (Q31–Q34, informatique pour tous)** : clés primaires et requêtes SQL sur les tables Sismique, LargeBande, CourteBande ;
- **Synthèse globale (Q35)** : tableau de validation des exigences 002 à 008.

**Lectures graphiques** : les valeurs tirées du DR2 (Q18) et des courbes de la figure 13 (Q25) sont lues sur le sujet, à la précision d'une lecture de graduations ; les tracés à faire sur les documents réponse (DR1, DR3, DR5) sont décrits en texte et en tableaux.

## Partie I — Validation des capacités de positionnement du système de déploiement

### Q1
#### Solution
Fermeture géométrique de la chaîne O → Q → P : $\overrightarrow{OQ} = L\vec{x_1}$ (bras 1) et $\overrightarrow{QP} = L\vec{x_2}$ (avant-bras 2), tandis que $\overrightarrow{OP} = X_P\vec{x_0} + Y_P\vec{y_0}$ par définition de la position de P dans R0. D'où :

$$
\boxed{X_P\,\vec{x_0} + Y_P\,\vec{y_0} = L\,\vec{x_1} + L\,\vec{x_2}}
$$

### Q2
#### Solution
Avec $\theta_1 = (\vec{x_0},\vec{x_1})$ et $\theta_1+\theta_2 = (\vec{x_0},\vec{x_2})$ :

$$
\vec{x_1} = \cos\theta_1\,\vec{x_0} + \sin\theta_1\,\vec{y_0}
$$

$$
\vec{x_2} = \cos(\theta_1+\theta_2)\,\vec{x_0} + \sin(\theta_1+\theta_2)\,\vec{y_0}
$$

En projetant la relation de Q1 sur $\vec{x_0}$ puis sur $\vec{y_0}$ :

$$
\boxed{X_P = L\left[\cos\theta_1 + \cos(\theta_1+\theta_2)\right]}
$$

$$
\boxed{Y_P = L\left[\sin\theta_1 + \sin(\theta_1+\theta_2)\right]}
$$

### Q3
#### Solution
Par les formules de sommation, avec $\theta_1+\theta_2/2$ comme angle moyen :

$$
X_P = 2L\cos\frac{\theta_2}{2}\,\cos\left(\theta_1+\frac{\theta_2}{2}\right)
$$

$$
Y_P = 2L\cos\frac{\theta_2}{2}\,\sin\left(\theta_1+\frac{\theta_2}{2}\right)
$$

En élevant au carré et en sommant :

$$
X_P^2 + Y_P^2 = 4L^2\cos^2\frac{\theta_2}{2}
$$

$$
\boxed{\cos\frac{\theta_2}{2} = \frac{\sqrt{X_P^2+Y_P^2}}{2L}}
$$

$$
\boxed{\theta_2 = 2\arccos\frac{\sqrt{X_P^2+Y_P^2}}{2L}}
$$

(la condition $X_P^2+Y_P^2 \le 4L^2$ est la condition d'atteignabilité de P ; il existe de plus la branche symétrique $\theta_2 \to -\theta_2$, configuration « coude haut / coude bas »). Puis :

$$
\tan\left(\theta_1+\frac{\theta_2}{2}\right) = \frac{Y_P}{X_P}
$$

$$
\boxed{\theta_1 = \arctan\frac{Y_P}{X_P} - \frac{\theta_2}{2}}
$$

(arctan n'est défini qu'à π près : on retient la détermination compatible avec le signe de $X_P$, comme le fait atan2). **Conclusion** : la position $(X_P, Y_P)$ de la pince est entièrement déterminée par les deux variables angulaires $(\theta_1, \theta_2)$ : **l'exigence 002 est validée**.

## Partie II — Validation du non-dépassement de la vitesse de la sphère SEIS

### Q4
#### Solution
P appartient à l'avant-bras 2. Par dérivation de $\overrightarrow{OP} = L\vec{x_1} + L\vec{x_2}$ dans R0 (ou composition des vitesses) :

$$
\boxed{\vec{V}(P,2/R_0) = L\,\dot{\theta}_1\,\vec{y_1} + L\,(\dot{\theta}_1+\dot{\theta}_2)\,\vec{y_2}}
$$

### Q5
#### Solution
L'avant-bras 2 est en translation circulaire par rapport à R0 si et seulement si sa vitesse de rotation est nulle : $\vec{\Omega}(2/0) = (\dot{\theta}_1+\dot{\theta}_2)\vec{z_0} = \vec{0}$, soit $\dot{\theta}_2 = -\dot{\theta}_1$. Alors :

$$
\vec{V}(P,2/R_0) = L\,\dot{\theta}_1\,\vec{y_1}
$$

Tous les points de 2 (et la sphère S, solidaire de la pince à un mouvement de faible amplitude près) ont la même vitesse, de norme $L\,|\Omega_{1/0}|$. L'exigence 003 (vitesse de la pince $\le 20$ mm/s $= 0{,}02$ m/s) impose :

$$
L\,|\Omega_{1/0}| \le 0{,}02\ \text{m/s}
$$

$$
\boxed{|\Omega_{1/0}|_{\max} = \frac{0{,}02}{0{,}5} = 0{,}04\ \text{rad/s}}
$$

## Partie III — Validation de la capacité statique du système de déploiement

### Q6
#### Solution
**Système isolé** : $\Sigma = \{1, 2, S\}$. **Théorème utilisé** : théorème du moment statique en O autour de l'axe $(O,\vec{z_0})$ (somme des moments en O des actions extérieures nulle).

Actions extérieures à Σ : poids de 1 en $G_1$ ($\overrightarrow{OG_1} = \frac{L}{2}\vec{x_1}$), poids de 2 en $G_2$ ($\overrightarrow{OG_2} = L\vec{x_1} + \frac{L}{2}\vec{x_2}$), poids de S en $G_S$ ($\overrightarrow{OG_S} = L\vec{x_1} + L\vec{x_2} - R\vec{y_0}$), couple $C_{01}\vec{z_0}$ du moto-réducteur M01. Le couple de M02 est intérieur à Σ (1 et 2 appartiennent à Σ) ; la liaison pivot parfaite d'axe $(O,\vec{z_0})$ n'exerce aucun moment selon $\vec{z_0}$. Avec $\vec{g} = -g\vec{y_0}$, on a $\vec{x_1}\wedge\vec{y_0} = \cos\theta_1\,\vec{z_0}$ et $\vec{x_2}\wedge\vec{y_0} = \cos(\theta_1+\theta_2)\,\vec{z_0}$ (le terme en $-R\vec{y_0}$ ne contribue pas au moment). D'où :

$$
C_{01} = gL\left[\left(\frac{m_1}{2}+m_2+m_S\right)\cos\theta_1 + \left(\frac{m_2}{2}+m_S\right)\cos(\theta_1+\theta_2)\right]
$$

La position la plus défavorable maximise $|C_{01}|$ : $\cos\theta_1 = \cos(\theta_1+\theta_2) = 1$, soit **bras horizontal tendu** ($\theta_1 = \theta_2 = 0$, car $\vec{y_0}$ est vertical ascendant puisque $\vec{g} = -g\vec{y_0}$) :

$$
C_{01\max} = gL\left(\frac{m_1}{2}+\frac{3m_2}{2}+2m_S\right)
$$

$$
\boxed{C_{01\max} = 9{,}81 \times 0{,}5 \times (0{,}176+0{,}528+2{,}4) \approx 15{,}2\ \text{N·m}}
$$

### Q7
#### Solution
Le réducteur de rapport $\lambda = 82$ multiplie le couple (rendement supposé égal à 1) : $C_{01} = \lambda\,C_{m1}$. D'où :

$$
\boxed{C_{m1\min} = \frac{C_{01\max}}{\lambda} = \frac{15{,}2}{82} \approx 0{,}186\ \text{N·m}}
$$

## Partie IV — Validation des capacités dynamiques du système de déploiement

### Q8
#### Solution
Le plan $(\vec{x_1},G_1,\vec{y_1})$ est un plan de symétrie matérielle : à tout élément de masse en $(x,y,z)$ correspond un élément en $(x,y,-z)$, donc $I_{xz} = \sum m\,x\,z = 0$ et $I_{yz} = 0$. Le plan $(\vec{y_1},G_1,\vec{z_1})$ est aussi un plan de symétrie, donc $I_{xy} = 0$ et $I_{xz} = 0$. Les trois produits d'inertie sont nuls, la matrice est diagonale dans R1 :

$$
J(G_1,1) = \begin{pmatrix} I_1 & 0 & 0 \\ 0 & J_1 & 0 \\ 0 & 0 & K_1 \end{pmatrix}_{R_1}
$$

### Q9
#### Solution
Théorème de Huygens entre les axes parallèles $(G_1,\vec{z_1})$ et $(O,\vec{z_0})$, distants de $OG_1 = L/2$ :

$$
\boxed{K_{O1} = K_1 + m_1\left(\frac{L}{2}\right)^2 = K_1 + \frac{m_1L^2}{4}}
$$

### Q10
#### Solution
Additivité des moments d'inertie pour $\Sigma = \{1,2,S\}$ autour de $(O,\vec{z_0})$ :

$$
\boxed{K_{O\Sigma} = K_{O1} + K_{O2} + K_{OS} = K_1 + \frac{m_1L^2}{4} + K_{O2} + K_{OS}}
$$

($K_{O2}$ et $K_{OS}$ sont les notations données par l'énoncé.)

### Q11
#### Solution
**Système isolé** : $\Sigma = \{1,2,S\}$. **Théorème utilisé** : théorème du moment cinétique en O autour de l'axe fixe $(O,\vec{z_0})$. M02 étant à l'arrêt à $\theta_2 = 0$ (constant), Σ tourne rigide autour de O à la vitesse $\dot{\theta}_1$, donc $\vec{\sigma}(O,\Sigma/R_0)\cdot\vec{z_0} = K_{O\Sigma}\dot{\theta}_1$. Seuls $C_{01}$ et la pesanteur ont un moment non nul en O (le couple de M02 est intérieur à Σ) :

$$
K_{O\Sigma}\,\ddot{\theta}_1 = C_{01} - gL\left[\left(\frac{m_1}{2}+m_2+m_S\right)\cos\theta_1 + \left(\frac{m_2}{2}+m_S\right)\cos\theta_1\right]
$$

avec $\theta_2 = 0$, d'où :

$$
\boxed{C_{01} = K_{O\Sigma}\,\ddot{\theta}_1 + gL\left(\frac{m_1}{2}+\frac{3m_2}{2}+2m_S\right)\cos\theta_1}
$$

### Q12
#### Solution
Si $K_{O\Sigma}$ est négligeable, il reste $C_{01} \approx gL\left(\frac{m_1}{2}+\frac{3m_2}{2}+2m_S\right)\cos\theta_1$. Au voisinage de la position la plus défavorable ($\theta_1 \approx 0$, donc $\cos\theta_1 \approx 1$) :

$$
\boxed{C_{01} \approx gL\left(\frac{m_1}{2}+\frac{3m_2}{2}+2m_S\right) \approx 15{,}2\ \text{N·m}}
$$

(couple quasi statique, indépendant de la dynamique au voisinage de cette position).

## Partie V — Validation du positionnement du module SEIS

Données : $M = 1$ kg ; $r = 0{,}01$ ; $\eta_r = 0{,}95$ ; $p_{vis} = 12$ mm ; $\eta_v = 0{,}96$ ; $f = 0{,}002$ N·m·s/rad ; $J = 4\times10^{-5}$ kg·m² ; $R = 1$ Ω ; $L = 20$ µH ; $K_c = K_e = 0{,}35$ (N·m/A et V·s/rad) ; $K_H = 1{,}163$ ; $K_{capt} = 588$ impulsions/m.

### Q13
#### Solution
**Système isolé** : l'écrou. **Principe utilisé** : principe fondamental de la statique (résultante des forces nulle). Forces appliquées à l'écrou (la masse du système vis-écrou est négligeable) : le poids $\vec{P} = -Mg\,\vec{y_0}$ de la masse M à déplacer, qui s'applique sur l'écrou, et l'effort $\vec{F} = F\,\vec{y_0}$ développé par le vérin (action de la vis sur l'écrou, selon l'axe de la tige) :

$$
\vec{F} + \vec{P} = \vec{0}
$$

$$
\boxed{F = Mg = 1 \times 9{,}81 = 9{,}81\ \text{N}}
$$

### Q14
#### Solution
Bilan de puissance de la chaîne réducteur + vis-écrou (rendements $\eta_r$, $\eta_v$) : la puissance $C_r\omega_m$ fournie à l'arbre moteur se convertit, avec les pertes, en puissance de translation $F\,V$, avec $V = \frac{p_{vis}}{2\pi}\omega_{vis} = \frac{p_{vis}\,r}{2\pi}\omega_m$ :

$$
C_r\,\omega_m = \frac{F\,V}{\eta_v\,\eta_r} = \frac{Mg\,p_{vis}\,r\,\omega_m}{2\pi\,\eta_v\,\eta_r}
$$

$$
\boxed{C_r(t) = \frac{M\,g\,p_{vis}\,r}{2\pi\,\eta_v\,\eta_r}}
$$

$$
\boxed{C_r(t) = \frac{1 \times 9{,}81 \times 0{,}012 \times 0{,}01}{2\pi \times 0{,}96 \times 0{,}95} \approx 2{,}05\times10^{-4}\ \text{N·m}}
$$

### Q15
#### Solution
En Laplace (conditions d'Heaviside), à partir de $u = e + Ri + L\frac{di}{dt}$, $e = K_e\omega$, $C_m = K_c i$ :

- comparateur : $\varepsilon(p) = U(p) - E(p)$ ;
- bloc électrique : $I(p) = \dfrac{\varepsilon(p)}{R + Lp}$ ;
- retour de f.c.e.m. : $E(p) = K_e\,\Omega(p)$ ;
- bloc de couple : $C_m(p) = K_c\,I(p)$.

Schéma-bloc (DR1) :

```text
          E(p) = Ke·Ω(p)
            |
            v (entrée -)
U(p) --> (S) --> ε(p) --> [1/(R+Lp)] --> I(p) --> [Kc] --> Cm(p)
```

### Q16
#### Solution
**Théorème utilisé** : théorème du moment dynamique appliqué à l'ensemble en rotation ramené à l'arbre moteur (inertie équivalente $J$), en projection sur l'axe de rotation : $J\frac{d\omega}{dt} = C_m - C_r - f\omega$. En Laplace :

$$
(Jp + f)\,\Omega(p) = C_m(p) - C_r(p)
$$

Schéma-bloc (DR1, suite) : $C_m(p) \to$ comparateur $(\,-C_r(p)\,) \to \dfrac{1}{Jp+f} \to \Omega(p)$ :

```text
Cm(p) --> (S) --> [1/(Jp+f)] --> Ω(p)
            ^
            | (entrée -)
          Cr(p)
```

### Q17
#### Solution
Avec $C_r = 0$, la chaîne directe vaut $\dfrac{K_c}{(R+Lp)(Jp+f)}$ et la chaîne de retour (f.c.e.m.) vaut $K_e$ ; la formule de Black donne :

$$
F_{m1}(p) = \frac{K_c}{(R+Lp)(Jp+f) + K_eK_c}
$$

En développant, forme canonique du 2nd ordre :

$$
F_{m1}(p) = \frac{G}{1 + \dfrac{2\xi}{\omega_0}p + \dfrac{p^2}{\omega_0^2}}
$$

$$
G = \frac{K_c}{Rf + K_eK_c}
$$

$$
\omega_0 = \sqrt{\frac{Rf + K_eK_c}{LJ}}
$$

$$
\xi = \frac{RJ + Lf}{2\sqrt{LJ\,(Rf + K_eK_c)}}
$$

Valeurs numériques ($Rf + K_eK_c = 0{,}002 + 0{,}1225 = 0{,}1245$) :

$$
\boxed{F_{m1}(p) \approx \frac{2{,}81}{1 + 3{,}22\times10^{-4}\,p + 6{,}43\times10^{-9}\,p^2}}
$$

avec $\omega_0 \approx 1{,}25\times10^{4}$ rad/s et $\xi \approx 2{,}0$.

### Q18
#### Solution
Sur le DR2, la réponse à l'échelon de 12 V part avec une tangente à l'origine non nulle, sans dépassement ni oscillation, et tend vers une asymptote horizontale : c'est l'allure d'un **système du 1er ordre**.

Échelles du DR2 : une division verticale vaut 5 rad/s et une division horizontale vaut 0,6 ms (ce sont les deux repères cotés, pas des valeurs de la réponse). La vitesse monte d'environ 6,5 divisions, soit $\omega_\infty \approx 32$ rad/s pour un échelon $U_0 = 12$ V :

$$
\boxed{F_0 = \frac{\omega_\infty}{U_0} \approx \frac{32}{12} \approx 2{,}7\ (\text{rad/s})/\text{V}}
$$

$T_0$ est l'instant où $\omega$ atteint 63 % de $\omega_\infty$ (environ 20 rad/s, 4 divisions au-dessus du niveau initial). Ce point est atteint moins d'une demi-division après l'échelon : $T_0$ vaut au plus 0,3 ms environ. L'énoncé retient ensuite $T_0 = 0{,}28$ ms dans la FTBO donnée après Q20 ; on adopte cette valeur :

$$
\boxed{F_{m2}(p) = \frac{F_0}{1 + T_0 p} \approx \frac{2{,}7}{1 + 2{,}8\times10^{-4}p}}
$$

**Hypothèse simplificatrice** : l'inductance de l'induit est négligeable, $L\frac{di}{dt} \approx 0$. La constante de temps électrique $\tau_e = L/R = 20$ µs est très inférieure à la constante de temps mécanique : le pôle électrique, rapide, est négligeable devant le pôle dominant. Avec $L = 0$, $F_{m1}$ devient un 1er ordre :

$$
F_{m1}(p) \approx \frac{K_c}{R(Jp+f) + K_eK_c} = \frac{\dfrac{K_c}{Rf+K_eK_c}}{1 + \dfrac{RJ}{Rf+K_eK_c}\,p}
$$

de gain statique $\approx 2{,}81$ (rad/s)/V et de constante de temps $RJ/(Rf+K_eK_c) \approx 0{,}32$ ms, du même ordre que les valeurs relevées sur le DR2.

### Q19
#### Solution
$M(p)$ relie la vitesse linéaire de la tige $V(p)$ à sa position $D(p)$ : $D(p) = V(p)/p$, donc :

$$
\boxed{M(p) = \frac{1}{p}}
$$

Le gain de l'ensemble réducteur + vis-écrou vaut $K_{red} = \dfrac{r\,p_{vis}}{2\pi} = \dfrac{0{,}01 \times 0{,}012}{2\pi} \approx 1{,}91\times10^{-5}$ m/rad.

Le bloc $K_{adapt}$ est hors de la boucle : il convertit la consigne $d_c$ (en m) en une grandeur comparable à la mesure $K_{capt}\,d$ (en impulsions). L'écart vaut $\varepsilon(p) = K_{adapt}D_c(p) - K_{capt}D(p)$. Pour un bon asservissement, cet écart doit être nul exactement quand la position atteint la consigne ($D = D_c$), d'où :

$$
\boxed{K_{adapt} = K_{capt} = 588\ \text{impulsions/m}}
$$

On a alors $\varepsilon(p) = K_{capt}\,[D_c(p) - D(p)]$ : l'écart est l'image de l'erreur de position.

### Q20
#### Solution
Avec $C_0(p) = 1$, la FTBO est le produit des blocs de la boucle, de $\varepsilon$ à la sortie du capteur ($K_{adapt}$, hors boucle, n'y figure pas) :

$$
GBO(p) = K_H\,\frac{F_0}{1+T_0p}\,K_{red}\,\frac{1}{p}\,K_{capt}
$$

$$
\boxed{GBO(p) = \frac{K_{BO}}{p\,(1+T_0p)}}
$$

avec $K_{BO} = K_H\,F_0\,K_{red}\,K_{capt}$ (en $\text{s}^{-1}$). **Classe de la FTBO : 1** (un intégrateur pur, venant de $M(p) = 1/p$). **Précision** : la FTBO étant de classe 1 et $K_{adapt} = K_{capt}$, l'erreur statique de position en réponse à un échelon de consigne est nulle : **le système est précis en position** (exigence 005 satisfaite).

Valeurs numériques : l'énoncé donne ensuite $K_{BO} = 0{,}0112\ \text{s}^{-1}$ et $T_0 = 2{,}8\times10^{-4}$ s. Comme $K_{red}K_{capt} = 19{,}1\times10^{-6} \times 588 \approx 0{,}0112$, cette valeur correspond à $K_HF_0 \approx 1$. Avec $F_0 \approx 2{,}7$ lu au DR2, on trouverait $K_{BO} \approx 0{,}035\ \text{s}^{-1}$ : on signale cet écart et l'on utilise la valeur de l'énoncé pour la suite.

### Q21
#### Solution
Diagramme de Bode de $GBO(j\omega) = \dfrac{0{,}0112}{j\omega(1+j\tau\omega)}$ : gain $20\log_{10}\dfrac{0{,}0112}{\omega}$ à basse fréquence (pente −20 dB/décade), cassure à $\omega_1 = 1/\tau \approx 3571$ rad/s (pente −40 dB/décade au-delà) ; phase de −90° à basse fréquence tendant vers −180°. Repères pour le tracé : le gain asymptotique vaut −39 dB à 1 rad/s ($20\log_{10}0{,}0112$) et environ −110 dB à la cassure ; la courbe réelle y passe 3 dB sous les asymptotes et la phase y vaut −135°. La pulsation de coupure à 0 dB vérifie $0{,}0112 = \omega_c\sqrt{1+(\tau\omega_c)^2}$, et comme $\omega_c \ll \omega_1$ :

$$
\omega_c \approx 0{,}0112\ \text{rad/s}
$$

Marge de phase (lue sur le DR3 à $\omega_c$) :

$$
\Delta\varphi = 180° + \arg GBO(j\omega_c) = 180° - 90° - \arctan(\tau\omega_c)
$$

$$
\boxed{\Delta\varphi \approx 90° > 70°}
$$

**Exigence 006 validée** (marge de phase supérieure à 70° ; la marge de gain est infinie car la phase n'atteint jamais −180°).

### Q22
#### Solution
Comme $K_{adapt} = K_{capt}$, la boucle se ramène à un retour unitaire :

$$
GBF(p) = \frac{GBO(p)}{1+GBO(p)} = \frac{0{,}0112}{0{,}00028p^2 + p + 0{,}0112} = \frac{1}{1 + 89{,}3\,p + 0{,}025\,p^2}
$$

Forme canonique $\dfrac{1}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ : gain statique 1, ordre 2, et :

$$
\omega_0 = \sqrt{40} \approx 6{,}32\ \text{rad/s}
$$

$$
\frac{2\xi}{\omega_0} = 89{,}3
$$

$$
\xi \approx 282
$$

Puisque $\xi > \frac{1}{\sqrt{2}}$, le temps de réponse à 5 % vaut $t_{r5\%} \approx \dfrac{6\xi}{\omega_0}$ :

$$
\boxed{t_{r5\%} \approx \frac{6 \times 282}{6{,}32} \approx 268\ \text{s}}
$$

**Exigence 004** ($t_{r5\%} < 5$ s) **non respectée** avec $C_0 = 1$.

### Q23
#### Solution
Avec $C_0(p) = K_D$, $GBO_{K_D}(p) = \dfrac{0{,}0112\,K_D}{p(1+0{,}00028p)}$. Une marge de phase de 70° correspond à une phase de −110° à la pulsation de coupure, soit $\arctan(0{,}00028\,\omega_c) = 20°$ :

$$
\omega_c = \frac{\tan 20°}{0{,}00028} \approx 1300\ \text{rad/s}
$$

La condition $|GBO_{K_D}(j\omega_c)| = 1$ donne :

$$
\boxed{K_{D1} = \frac{\omega_c\sqrt{1+(0{,}00028\,\omega_c)^2}}{0{,}0112} \approx \frac{1300 \times 1{,}064}{0{,}0112} \approx 1{,}2\times10^{5}}
$$

(sur le DR3 : on lit la pulsation où la phase vaut −110°, puis le gain qui y manque pour atteindre 0 dB). Une marge supérieure à 70° impose donc $K_D \le 1{,}2\times10^5$ ; la figure 13 utilise $K_{D1} = 220\,000$, valeur plus forte (voir Q25). **Cette valeur n'est pas réaliste** : un gain de l'ordre de $10^5$ provoque la saturation du hacheur (tension bornée), des dépassements et une grande sensibilité au bruit.

### Q24
#### Solution
Avec le correcteur $K_D$ :

$$
GBF(p) = \frac{1}{\dfrac{0{,}025}{K_D}p^2 + \dfrac{89}{K_D}p + 1}
$$

soit $\omega_0 = \sqrt{\dfrac{K_D}{0{,}025}} = \sqrt{40K_D}$ et $\dfrac{2\xi}{\omega_0} = \dfrac{89}{K_D}$, donc $\xi = \dfrac{281}{\sqrt{K_D}}$ (condition $\xi > 1$ vérifiée tant que $K_D < 79\,200$). Avec $\xi > \frac{1}{\sqrt{2}}$, $t_{r5\%} \approx \dfrac{6\xi}{\omega_0}$ :

$$
t_{r5\%} \approx \frac{6 \times 281}{\sqrt{40}\,K_D} \approx \frac{267}{K_D}
$$

Pour $t_{r5\%} = 5$ s :

$$
\boxed{K_{D2} = \frac{267}{5} \approx 53}
$$

(vérification : $\xi = 281/\sqrt{53} \approx 39 > 1$, conforme à l'imposé).

### Q25
#### Solution
Figure 13 (échelon de consigne de 10 cm) :

- à gauche ($K_{D1} = 220\,000$), la sortie atteint 0,1 m en 1 ms environ et s'y stabilise vers 2 ms : $t_{r5\%}$ de l'ordre de 2 ms, très inférieur à 5 s (exigence 004 satisfaite), sans erreur statique (005). Mais la courbe présente un **dépassement d'environ 10 %** (maximum proche de 0,11 m) : l'exigence 006 (« pas de dépassement ») **n'est pas respectée**. C'est cohérent avec le calcul : ce gain, supérieur à la valeur trouvée en Q23, ne laisse qu'environ 59° de marge de phase ($\xi \approx 281/\sqrt{220\,000} \approx 0{,}6$ en boucle fermée). Le gain est en outre irréaliste (saturation du hacheur, sensibilité au bruit) ;
- à droite ($K_{D2} = 53$), la réponse est lente et apériodique, sans dépassement ($\xi > 1$), avec une marge de phase confortable ($\approx 90°$ : exigence 006 satisfaite) et sans erreur statique (005) ; elle atteint 95 % de la consigne (0,095 m) vers 5 s : exigence 004 atteinte à la limite.

**Le correcteur le plus pertinent est $K_{D2} = 53$** : gain réaliste, stabilité assurée (marge de phase > 70°), précision assurée (classe 1 → erreur statique nulle, exigence 005) et rapidité conforme à l'imposé ($t_{r5\%} = 5$ s).

## Partie VI — Analyse de la loi de commande (informatique pour tous)

### Q26
#### Solution
Les distances sont en cm ; le seuil de 10 mm vaut 1 cm. L'écart entre la tige du vérin et le sol est `distance - distance_verin` :

```python
def consigne(distance, distance_verin):
    ecart = distance - distance_verin   # écart entre la tige du vérin et le sol, en cm
    if ecart > 1.0:                     # 10 mm = 1 cm
        return rapide
    else:
        return lente
```

### Q27
#### Solution
Capteur 1 : broche 2 = Trig (sortie de la carte), broche 4 = Echo (entrée de la carte) ; on impose le niveau bas sur la sortie au repos :

```python
def setup():
    pinMode(2, OUTPUT)     # broche 2 : Trig du capteur 1, en sortie
    pinMode(4, INPUT)      # broche 4 : Echo du capteur 1, en entrée
    digitalWrite(2, LOW)   # niveau bas sur la sortie Trig
```

### Q28
#### Solution
Impulsion de niveau haut de 20 µs sur la broche S :

```python
def impulsion(S):
    digitalWrite(S, HIGH)
    time.sleep(20e-6)      # durée de l'impulsion : 20 µs
    digitalWrite(S, LOW)
```

### Q29
#### Solution
Commentaire du code DR4 de `calcul_distance(E)` :

- première boucle `while (digitalRead(E) == 0): pulse_start = time.time()` : on attend le front montant du signal Echo ; à la sortie de la boucle, `pulse_start` contient le dernier instant où le signal valait encore 0, c'est-à-dire l'instant du front montant (à une itération près) ;
- deuxième boucle `while (digitalRead(E) == 1): pulse_end = time.time()` : on attend le front descendant ; `pulse_end` est l'instant du front descendant ;
- `pulse_duration = pulse_end - pulse_start` est donc la durée $t_c$ du niveau haut de Echo, proportionnelle à la distance aller-retour de l'onde ultrasonore ;
- `distance = pulse_duration * 17150` : le coefficient 17150 vient de la vitesse du son 343 m/s = 34 300 cm/s divisée par 2 (aller-retour), d'où la distance en cm.

**Il faut choisir E = 4**, broche sur laquelle est lue la sortie Echo du capteur 1.

### Q30
#### Solution
```python
def mesure():
    impulsion(2)               # impulsion de déclenchement sur Trig (broche 2)
    mes = calcul_distance(4)   # lecture de la durée du niveau haut sur Echo (broche 4)
    return mes                 # distance mesurée, en cm
```

La variable `mes` est de type **float** (`time.time()` renvoie un float, et le produit par 17150 conserve ce type).

## Partie VII — Exploitation de la base de données du système de mesure (informatique pour tous)

### Q31
#### Solution
- table **Sismique** : clé primaire **Mesure** ;
- table **LargeBande** : clé primaire **Id_LB** ;
- table **CourteBande** : clé primaire **Id_CB**.

(chaque champ identifie de manière unique une ligne de sa table).

### Q32
#### Solution
`SELECT Date FROM CourteBande ORDER BY MCBx` trie les lignes par MCBx croissant (0,0014 ; 0,1525 ; 0,2805 ; 0,5824, soit les mesures 0004, 0001, 0002, 0003). Résultat :

| Date |
|---|
| 18.02.2019_09H52 |
| 15.02.2019_04H02 |
| 16.02.2019_15H15 |
| 16.02.2019_22H47 |

### Q33
#### Solution
```sql
SELECT MCBz FROM CourteBande WHERE MCBz > 0.2 ORDER BY Date;
```

Résultat (MCBz > 0,2 : mesures 0002 et 0004, classées par date croissante) : **0,8845** (16.02.2019_15H15) puis **0,8250** (18.02.2019_09H52).

### Q34
#### Solution
Il faut joindre LargeBande et Sismique sur le champ commun Date, puis filtrer sur la température :

```sql
SELECT MLBx, MLBy, MLBz
FROM LargeBande L JOIN Sismique S ON L.Date = S.Date
WHERE S.Température > -30;
```

Résultat : seule la date 15.02.2019_04H02 a une température supérieure à −30 °C (−22 °C ; l'autre date, à −38 °C, est exclue), soit **0,1480 ; 0,3412 ; 0,1835**.

## Synthèse globale de l'étude

### Q35
#### Solution
Tableau DR5 (les exigences 002 à 008 sont celles du diagramme de la figure 6) :

| Partie | 002 position | 003 vitesse | 004 rapidité | 005 précision | 006 stabilité | 007 lois de commande | 008 BDD |
|---|---|---|---|---|---|---|---|
| I | **validée** (Q3) | | | | | | |
| II | | **validée** (Q5 : $\lvert\Omega_{1/0}\rvert \le 0{,}04$ rad/s) | | | | | |
| III | — | — | — | — | — | — | — |
| IV | — | — | — | — | — | — | — |
| V | | | **validée** ($K_{D2}=53$, $t_{r5\%}=5$ s) | **validée** (classe 1, erreur statique nulle) | **validée** (marge $\approx 90° > 70°$) | | |
| VI | | | | | | **validée** (Q26–Q30) | |
| VII | | | | | | | **validée** (Q31–Q34) |

Les parties III et IV ne valident pas directement une exigence du diagramme 002–008 : elles dimensionnent les actionneurs en couple (statique puis dynamique), ce qui conditionne la faisabilité des exigences 002 et 003.

## Bilan

- **Partie I (positionnement)** : modèle direct $\overrightarrow{OP} = L\vec{x_1}+L\vec{x_2}$ ; équations scalaires $X_P = L[\cos\theta_1+\cos(\theta_1+\theta_2)]$, $Y_P = L[\sin\theta_1+\sin(\theta_1+\theta_2)]$ ; inversion $\theta_2 = 2\arccos\frac{\sqrt{X_P^2+Y_P^2}}{2L}$, $\theta_1 = \arctan\frac{Y_P}{X_P}-\frac{\theta_2}{2}$ → exigence 002 validée.
- **Partie II (vitesse)** : $\vec{V}(P,2/R_0) = L\dot\theta_1\vec{y_1}+L(\dot\theta_1+\dot\theta_2)\vec{y_2}$ ; translation circulaire $\Leftrightarrow \dot\theta_2=-\dot\theta_1$ ; vitesse de la pince $= L\lvert\Omega_{1/0}\rvert \le 20$ mm/s → $\lvert\Omega_{1/0}\rvert_{\max} = 0{,}04$ rad/s.
- **Partie III (statique)** : TMS en O sur $\Sigma=\{1,2,S\}$ → $C_{01} = gL[(\frac{m_1}{2}+m_2+m_S)\cos\theta_1+(\frac{m_2}{2}+m_S)\cos(\theta_1+\theta_2)]$, maximale à $\theta_1=\theta_2=0$ (bras horizontal tendu) : $C_{01\max}\approx 15{,}2$ N·m ; $C_{m1\min} = C_{01\max}/\lambda \approx 0{,}186$ N·m.
- **Partie IV (dynamique)** : plans de symétrie → matrice d'inertie diagonale ; Huygens $K_{O1} = K_1+m_1L^2/4$ ; $K_{O\Sigma} = K_{O1}+K_{O2}+K_{OS}$ ; TMC à $\theta_2=0$ : $C_{01} = K_{O\Sigma}\ddot\theta_1 + gL(\frac{m_1}{2}+\frac{3m_2}{2}+2m_S)\cos\theta_1$ ; si $K_{O\Sigma}$ négligeable, $C_{01}\approx 15{,}2$ N·m au voisinage de $\theta_1=0$.
- **Partie V (vérin asservi)** : $F = Mg = 9{,}81$ N ; $C_r = \frac{Mg\,p_{vis}r}{2\pi\eta_v\eta_r}\approx 2{,}05\times10^{-4}$ N·m ; MCC : $F_{m1}$ du 2nd ordre ($G\approx 2{,}81$, $\omega_0\approx 1{,}25\times10^4$ rad/s, $\xi\approx 2$), modèle expérimental du 1er ordre $F_{m2}\approx\frac{2{,}7}{1+2{,}8\times10^{-4}p}$ (DR2 : une division vaut 5 rad/s et 0,6 ms ; hypothèse $L$ négligeable, $\tau_e=20$ µs) ; $M(p)=1/p$, $K_{adapt}=K_{capt}$ ; $GBO=\frac{K_HF_0K_{red}K_{capt}}{p(1+T_0p)}$, donnée égale à $\frac{0{,}0112}{p(0{,}00028p+1)}$, classe 1 → erreur statique nulle (005 validée), marge de phase $\approx 90°$ (006 validée), mais $t_{r5\%}\approx 268$ s avec $C_0=1$ (004 non validée) ; $K_{D1}\approx 1{,}2\times10^5$ pour 70° (peu réaliste ; avec 220 000, dépassement d'environ 10 %, 006 non respectée) ; $t_{r5\%}\approx 267/K_D$ → $K_{D2}\approx 53$ pour $t_{r5\%}=5$ s avec $\xi>1$ ; on retient $K_{D2}$.
- **Partie VI (commande Arduino)** : consigne rapide/lente (seuil 10 mm = 1 cm), `setup()` (broches 2 en OUTPUT, 4 en INPUT, Trig à LOW), `impulsion(S)` (20 µs), `calcul_distance(E)` (boucles front montant/descendant, $t_c\times 17150$, E = 4), `mesure()` renvoie un float en cm.
- **Partie VII (SQL)** : clés primaires Mesure / Id_LB / Id_CB ; `ORDER BY MCBx`, `WHERE MCBz > 0.2 ORDER BY Date`, jointure LargeBande–Sismique sur Date avec `Température > -30`.
- **Synthèse** : 002 (I), 003 (II), 004/005/006 (V), 007 (VI), 008 (VII) validées ; III–IV = dimensionnement des actionneurs.
- **Lectures graphiques** : $F_0$ et $T_0$ (Q18) sont lus sur le DR2 (une division vaut 5 rad/s verticalement et 0,6 ms horizontalement) ; $\omega_c$ et $K_{D1}$ (Q21, Q23) sont calculés puis reportés sur le DR3 ; le commentaire de Q25 s'appuie sur les courbes de la figure 13.
