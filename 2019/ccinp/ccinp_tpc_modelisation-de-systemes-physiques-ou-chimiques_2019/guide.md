# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de **Modélisation** du concours CCINP, filière TPC, session 2019 (jeudi 2 mai, 8 h – 12 h, 4 h, calculatrices autorisées). **43 questions** en trois parties partiellement indépendantes, sur la **modélisation du mouvement d'une plateforme en mer** : oscillateur harmonique à un degré de liberté — masse $m = 110$ t (partie supérieure rigide de la plateforme), ressort de raideur $k$ (rigidité du support), amortisseur de constante $\gamma$ (effet de l'eau), excitation externe sinusoïdale $F_{exc}(t) = F_0\cos(\omega t)$ (vagues), mouvement selon $Ox$. Un aide-mémoire numpy est donné en annexe.

**Découpage et notions mobilisées** :

- **Partie I (Q1–Q20)** — résolution analytique : bilan des forces projeté sur $Ox$ (Q1–Q2), oscillateur libre : pulsation propre, amplitude/phase, énergie (Q3–Q7) ; oscillateur amorti : facteur de qualité $\zeta$, pseudo-pulsation, décrément logarithmique, identification de $k$, $\zeta$, $\gamma$ sur le relevé de la figure 2 (Q8–Q15) ; oscillateur forcé sinusoïdal : représentation complexe, facteur d'amplification $M(r)$, résonance (Q16–Q20). Notions : EDO linéaire du 2nd ordre à coefficients constants, régime sinusoïdal forcé.
- **Partie II (Q21–Q35)** — codage numpy : discrétisation en temps, tableaux, algorithme d'Euler (Q23–Q24), algorithme de Leapfrog à vitesses demi-décalées (Q25–Q29), fonctions `integration`, `force`, `force_exc` (Q30–Q33), erreur maximale absolue `ema` (Q34–Q35). Notions : schémas d'intégration explicite, évaluation de l'énergie.
- **Partie III (Q36–Q43)** — analyse d'un cas simple (sans amortissement ni excitation, $t_{max} = 10$ s, $x_0 = 0{,}02$ m, $v_0 = 0$, $k$ de Q15) : ordre de grandeur des $\Delta t$ et ordre des algorithmes via le tableau 2 (Q36–Q37), dérive d'énergie d'Euler (Q38), réversibilité en temps (Q39–Q41), erreur sur $x$ en longue durée (figure 5, Q42), choix de l'algorithme pour une simulation de plusieurs heures (Q43).

**Difficulté et gestion du temps** : 4 h pour 43 questions, moins de 6 minutes par question en moyenne. Les questions rapides et sûres : Q1–Q4, Q6, Q8, Q13, Q16, Q18, Q21–Q22, Q31–Q34, Q36–Q37. Les questions un peu plus longues mais très guidées : Q15 (identification, données fournies), Q25–Q30 (code), Q38–Q41 (calculs de reversibilité). Ne pas rester bloqué sur les tracés qualitatifs (Q5, Q7, Q11) : décrire les éléments demandés suffit.

**Limite de la source** : extraction textuelle sans OCR ; les schémas (figures 1, 3, 4), la courbe de la figure 2 et les courbes de la figure 5 sont des images. Les coordonnées des deux points de la figure 2 et le tableau 2 sont donnés en texte et utilisés tels quels ; pour la figure 5, la conclusion qualitative est déductible de l'analyse Q37–Q41.

## Partie I — Résolution analytique et détermination des paramètres pour la modélisation

**Rappel de cours** : pour un oscillateur harmonique, l'équation canonique est $\ddot{x} + \omega_0^2 x = 0$ (libre) ou $\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = f(t)$ (amorti/forcé), avec $\omega_0 = \sqrt{k/m}$ pulsation propre et $\zeta$ facteur de qualité (rapport de l'amortissement à l'amortissement critique). En régime sinusoïdal forcé, on utilise la représentation complexe $\underline{x} = X e^{i(\omega t - \varphi)}$ : dériver/integrer revient à multiplier par $i\omega$. L'énergie mécanique vaut $E = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$.

**I.1 — Ressort sans amortissement et sans excitation**

### Q1
> [!INDICATION]
> Quelles sont les directions du poids et de la réaction normale de la base horizontale ? Que vaut leur projection sur $Ox$ ?

#### Solution
Le poids $\vec{P} = -mg\,\vec{e_z}$ et la réaction normale $\vec{R_N} = R_N\,\vec{e_z}$ sont verticaux, donc perpendiculaires à $Ox$ :

$$\vec{P}\cdot\vec{e_x} = 0$$

$$\vec{R_N}\cdot\vec{e_x} = 0$$

**$\vec{P}$ et $\vec{R_N}$ n'interviennent pas dans le bilan des forces projeté sur $Ox$.**

### Q2
> [!INDICATION]
> Sans amortisseur ni excitation ni frottement solide, quelle est la seule force sur $Ox$ ? Appliquer le PFD selon $Ox$.

#### Solution
La force de rappel du ressort est $\vec{F_k} = -kx\,\vec{e_x}$. Le PFD selon $Ox$ donne :

$$m\ddot{x} = -kx$$

$$\boxed{m\ddot{x} + kx = 0}$$

### Q3
> [!INDICATION]
> Mettre l'équation sous la forme $\ddot{x} + \omega_0^2 x = 0$ : quelle expression de $\omega_0$ en fonction de $k$ et $m$ ?

> [!INDICATION]
> Exploiter les conditions initiales : évaluer $x(0)$ et $\dot{x}(0)$ sur la solution générale proposée.

#### Solution
$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$\omega_0$ est la **pulsation propre** (rad/s), de période propre $T_0 = 2\pi/\omega_0$.

Avec $x(t) = A_0\sin(\omega_0 t) + B_0\cos(\omega_0 t)$ et $x(0) = x_0$, $\dot{x}(0) = \dot{x}_0$ :

$$\boxed{A_0 = \frac{\dot{x}_0}{\omega_0}}$$

$$\boxed{B_0 = x_0}$$

### Q4
> [!INDICATION]
> Développer $R_0\cos(\omega_0 t - \varphi_0)$ avec la formule d'addition, et identifier avec $A_0\sin(\omega_0 t) + B_0\cos(\omega_0 t)$.

#### Solution
$R_0\cos(\omega_0 t - \varphi_0) = R_0\cos\varphi_0\cos(\omega_0 t) + R_0\sin\varphi_0\sin(\omega_0 t)$, donc $R_0\cos\varphi_0 = x_0$ et $R_0\sin\varphi_0 = \dot{x}_0/\omega_0$ :

$$\boxed{R_0 = \sqrt{x_0^2 + \left(\frac{\dot{x}_0}{\omega_0}\right)^2}}$$

$$\boxed{\tan\varphi_0 = \frac{\dot{x}_0}{\omega_0 x_0}}$$

(le quadrant de $\varphi_0$ est fixé par les signes de $x_0$ et $\dot{x}_0$).

> [!METHODE]
> Passage amplitude/phase : $A\sin\theta + B\cos\theta = R\cos(\theta - \varphi)$ avec $R = \sqrt{A^2+B^2}$ et $\tan\varphi = A/B$ — réflexe à avoir pour toutes les solutions d'EDO du 2nd ordre.

### Q5
> [!INDICATION]
> Sinusoïde de période $T_0 = 2\pi/\omega_0$ : placer sur le tracé l'amplitude $R_0$, la valeur initiale $x_0$ et la période.

#### Solution

```text
x
R0 |      ___
   |     /   \          ___
x0 |----*-----\--------/---\------
   |   /       \      /     \    /
 0 |--/---------\----/-------\--/---- t
   | 0          T0
```

### Q6
> [!INDICATION]
> Écrire $K(t)$ et $U(t)$, substituer la solution (3) et sa dérivée, et utiliser $m\omega_0^2 = k$.

#### Solution
$$K(t) = \frac{1}{2}m\dot{x}(t)^2$$

$$U(t) = \frac{1}{2}kx(t)^2$$

Avec $x(t) = R_0\cos(\omega_0 t - \varphi_0)$ et $\dot{x}(t) = -R_0\omega_0\sin(\omega_0 t - \varphi_0)$ :

$$E(t) = \frac{1}{2}mR_0^2\omega_0^2\sin^2(\omega_0 t - \varphi_0) + \frac{1}{2}kR_0^2\cos^2(\omega_0 t - \varphi_0)$$

Comme $m\omega_0^2 = k$ :

$$\boxed{E(t) = \frac{kR_0^2}{2}}$$

**Justification** : sans frottement, le système est conservatif ; $E$ est constante, égale au maximum de l'énergie potentielle (atteint aux élongations extrêmes $\pm R_0$).

### Q7
> [!INDICATION]
> $E$ est constante ; $K$ et $U$ sont des carrés de sinusoïdes : à quelle pulsation oscillent-elles, et quand chacune est-elle maximale ?

#### Solution
$E(t) = kR_0^2/2$ est une droite horizontale ; $K(t)$ et $U(t)$ oscillent à la pulsation $2\omega_0$ (période $T_0/2$), en opposition de phase, entre $0$ et $E$ :

```text
E |  E = kR0²/2  ----------------------
K,U|     /\      /\      /\
   |    /  \    /  \    /  \
 0 |---/----\--/----\--/----\---- t
```

$K$ maximale au passage à l'équilibre ($x = 0$, vitesse maximale), $U$ maximale aux extrema $\pm R_0$ (vitesse nulle).

**I.2 — Ressort avec amortissement et sans excitation**

### Q8
> [!INDICATION]
> La force de l'amortisseur est $\vec{F_d} = -\gamma\vec{v}$ ; projeter le PFD sur $Ox$ et identifier $2\zeta\omega_0$ au coefficient de $\dot{x}$.

#### Solution
$$m\ddot{x} = -kx - \gamma\dot{x}$$

$$\ddot{x} + \frac{\gamma}{m}\dot{x} + \omega_0^2 x = 0$$

avec $2\zeta\omega_0 = \gamma/m$ :

$$\boxed{\zeta = \frac{\gamma}{2m\omega_0} = \frac{\gamma}{2\sqrt{km}}}$$

et l'équation canonique :

$$\boxed{\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = 0}$$

### Q9
> [!INDICATION]
> Même démarche qu'en Q3 : écrire $x(0)$ et $\dot{x}(0)$ sur la forme (6) en dérivant le produit.

#### Solution
$x(0) = A_d = x_0$ et $\dot{x}(0) = -\zeta\omega_0 A_d + B_d\omega_d = \dot{x}_0$, donc :

$$\boxed{A_d = x_0}$$

$$\boxed{B_d = \frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d}}$$

avec $\omega_d = \omega_0\sqrt{1-\zeta^2}$.

> [!PIEGE]
> En dérivant $e^{-\zeta\omega_0 t}(\dots)$, ne pas oublier le terme de dérivée de l'exponentielle : d'où le $-\zeta\omega_0 A_d$ dans $\dot{x}(0)$.

### Q10
> [!INDICATION]
> Même identification qu'en Q4 sur $A_d\cos(\omega_d t) + B_d\sin(\omega_d t) = R_d\cos(\omega_d t - \varphi_d)$.

#### Solution
$$\boxed{R_d = \sqrt{x_0^2 + \left(\frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d}\right)^2}}$$

$$\boxed{\tan\varphi_d = \frac{\dot{x}_0 + \zeta\omega_0 x_0}{\omega_d x_0}}$$

### Q11
> [!INDICATION]
> Allure d'une sinusoïde amortie : tracer les deux enveloppes exponentielles $\pm R_d e^{-\zeta\omega_0 t}$, la valeur initiale $x_0$ et la pseudo-période $T_d = 2\pi/\omega_d$.

#### Solution

```text
x
+Rd|  .------------------------------  enveloppe +Rd e^(−ζω0 t)
x0 |----*--\        /\        /
  0 |------\------/--\------/--\---- t
-Rd|  '------------------------------  enveloppe −Rd e^(−ζω0 t)
         0  Td
```

### Q12
> [!INDICATION]
> $E(t) = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$ avec la solution (7). Que devient cette expression quand $\zeta = 0$ ? Et quand $\zeta = 1$ ($\omega_d = 0$) ?

#### Solution
$E(t) = \frac{1}{2}m\dot{x}(t)^2 + \frac{1}{2}kx(t)^2$ avec $x(t)$ donnée par (7) : en général $E$ dépend du temps (et décroît, Q13).

- $\zeta = 0$ : on retrouve $E = kR_0^2/2$ constante (Q6) ;
- $\zeta = 1$ (critique) : $\omega_d = 0$, $x(t) = e^{-\omega_0 t}[x_0 + (\dot{x}_0 + \omega_0 x_0)t]$, retour à l'équilibre sans osciller, $E \to 0$.

### Q13
> [!INDICATION]
> Dériver $E = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2$ par rapport au temps, factoriser par $\dot{x}$, et utiliser l'équation du mouvement (5).

#### Solution
$$\frac{dE}{dt} = m\dot{x}\ddot{x} + kx\dot{x} = \dot{x}(m\ddot{x} + kx)$$

L'équation (5) × $m$ donne $m\ddot{x} + kx = -\gamma\dot{x}$, donc :

$$\boxed{\frac{dE}{dt} = -\gamma\,\dot{x}^2 \leq 0}$$

$E$ est décroissante : l'énergie est **dissipée par le frottement visqueux** de l'amortisseur (puissance $\gamma\dot{x}^2$).

### Q14
> [!INDICATION]
> Avec $t_2 = t_1 + \tau_d$ et $\tau_d = 2\pi/\omega_d$, que vaut $\cos(\omega_d t_2 - \varphi_d)$ par rapport à $\cos(\omega_d t_1 - \varphi_d)$ ? Écrire le rapport $x_2/x_1$ avec (7), puis passer au logarithme et utiliser $\zeta \ll 1$.

#### Solution
$\cos(\omega_d t_2 - \varphi_d) = \cos(\omega_d t_1 - \varphi_d)$ car $\omega_d\tau_d = 2\pi$, donc :

$$\frac{x_2}{x_1} = e^{-\zeta\omega_0\tau_d} = e^{-2\pi\zeta/\sqrt{1-\zeta^2}}$$

Pour $\zeta \ll 1$ :

$$\boxed{\ln\frac{x_1}{x_2} \approx 2\pi\zeta}$$

> [!METHODE]
> C'est le **décrément logarithmique** : mesurer deux maxima successifs d'un oscillateur amorti suffit à déterminer $\zeta$.

### Q15
> [!INDICATION]
> Les deux points indiqués sont deux maxima successifs : $\tau_d = t_2 - t_1$, puis $\omega_d = 2\pi/\tau_d$ et $\zeta$ par le décrément logarithmique de Q14. En déduire $\omega_0 = \omega_d/\sqrt{1-\zeta^2}$, puis $k = m\omega_0^2$ et $\gamma = 2\zeta m\omega_0$ avec $m = 110$ t.

> [!INDICATION]
> Application numérique : $t_1 = 4{,}004004$ s, $x_1 = 0{,}014602$ m ; $t_2 = 8{,}008008$ s, $x_2 = 0{,}010661$ m ; $m = 1{,}1\times10^5$ kg.

#### Solution
$$\tau_d = 8{,}008008 - 4{,}004004 = 4{,}004004\ \text{s}$$

$$\omega_d = \frac{2\pi}{4{,}004004} \approx 1{,}5688\ \text{rad/s}$$

$$\ln\frac{x_1}{x_2} = \ln\frac{0{,}014602}{0{,}010661} \approx 0{,}3146 \approx 2\pi\zeta$$

$$\boxed{\zeta \approx 0{,}050}$$

$$\omega_0 = \frac{\omega_d}{\sqrt{1-\zeta^2}} \approx 1{,}5707\ \text{rad/s} \approx \frac{\pi}{2}$$

$$\boxed{k = m\omega_0^2 \approx 2{,}71\times10^5\ \text{N/m}}$$

$$\boxed{\gamma = 2\zeta m\omega_0 \approx 1{,}73\times10^4\ \text{N·s/m}}$$

**Influence de $\zeta$** : si $\zeta$ augmente ($< 1$), l'enveloppe $R_d e^{-\zeta\omega_0 t}$ décroît plus vite et la pseudo-période $T_d = 2\pi/(\omega_0\sqrt{1-\zeta^2})$ augmente légèrement ; pour $\zeta \geq 1$, plus d'oscillation (retour monotone à l'équilibre).

> [!PIEGE]
> $m = 110$ **tonnes** $= 1{,}1\times10^5$ kg : l'erreur d'unité (kg au lieu de t) fausse $k$ et $\gamma$ d'un facteur $10^3$.

**I.3 — Ressort avec amortissement et avec excitation**

### Q16
> [!INDICATION]
> Ajouter la force d'excitation $F_0\cos(\omega t)\,\vec{e_x}$ au PFD de Q8, puis diviser par $m$.

#### Solution
$$m\ddot{x} = -kx - \gamma\dot{x} + F_0\cos(\omega t)$$

$$\boxed{\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = \frac{F_0}{m}\cos(\omega t)}$$

### Q17
> [!INDICATION]
> En complexe, poser $\underline{x} = X e^{i(\omega t - \varphi)}$ ; remplacer $\ddot{x} \to -\omega^2\underline{x}$ et $\dot{x} \to i\omega\underline{x}$, puis identifier module et argument.

#### Solution
$$\left(-\omega^2 + 2i\zeta\omega_0\omega + \omega_0^2\right)X e^{-i\varphi} = \frac{F_0}{m}$$

Module :

$$\boxed{X = \frac{F_0}{m\sqrt{(\omega_0^2 - \omega^2)^2 + (2\zeta\omega_0\omega)^2}}}$$

Argument :

$$\boxed{\tan\varphi = \frac{2\zeta\omega_0\omega}{\omega_0^2 - \omega^2}}$$

### Q18
> [!INDICATION]
> $M = X/(F_0/k)$ ; utiliser $k = m\omega_0^2$ et poser $r = \omega/\omega_0$. Que représente $F_0/k$ ?

#### Solution
$$M = \frac{X}{F_0/k} = \frac{\omega_0^2}{\sqrt{(\omega_0^2-\omega^2)^2 + (2\zeta\omega_0\omega)^2}}$$

$$\boxed{M(r) = \frac{1}{\sqrt{(1-r^2)^2 + (2\zeta r)^2}}}$$

**Sens physique** : $F_0/k$ est la flèche statique produite par une force constante $F_0$ ; $M$ est le **facteur d'amplification dynamique**, rapport de l'amplitude $X$ de la réponse forcée à cette flèche statique.

### Q19
> [!INDICATION]
> $M$ maximale quand $(1-r^2)^2 + 4\zeta^2 r^2$ est minimal : dériver par rapport à $r$. Quelles conditions sur $\zeta$ pour que la racine existe ?

#### Solution
$$f'(r) = 4r(r^2 - 1 + 2\zeta^2) = 0$$

$$r^2 = 1 - 2\zeta^2$$

La résonance n'existe que si $\zeta < 1/\sqrt{2}$ :

$$\boxed{r_{res} = \sqrt{1-2\zeta^2}}$$

$$\boxed{\omega_{res} = \omega_0\sqrt{1-2\zeta^2}}$$

$$\boxed{M_{max} = \frac{1}{2\zeta\sqrt{1-\zeta^2}}}$$

### Q20
> [!INDICATION]
> Période des vagues $T = 8$ s → $\omega = 2\pi/8$ ; comparer $r = \omega/\omega_0$ (avec $\omega_0$ de Q15) à $r_{res} \approx 1$, puis calculer $M(r)$.

#### Solution
$$\omega = \frac{2\pi}{8} \approx 0{,}785\ \text{rad/s}$$

$$r = \frac{\omega}{\omega_0} \approx 0{,}50$$

La résonance est vers $r_{res} = \sqrt{1-2\zeta^2} \approx 1$ : **la fréquence des vagues est très en dessous de la résonance**.

$$M \approx \frac{1}{\sqrt{(1-0{,}25)^2 + (0{,}05)^2}} \approx 1{,}33$$

**Conclusion** : pas d'amplification résonante ; la plateforme oscille à la fréquence des vagues avec $X = M F_0/k \approx 1{,}33\,F_0/k$, du même ordre que la flèche statique — mouvement modéré.

#### Compléments de cours — Partie I (oscillateur harmonique, amorti, forcé)

**Oscillateur libre.** $\ddot{x} + \omega_0^2 x = 0$, $\omega_0 = \sqrt{k/m}$ ; solution $x = R_0\cos(\omega_0 t - \varphi_0)$ ; énergie $E = kR_0^2/2 = $ cste (système conservatif). $K$ et $U$ oscillent à $2\omega_0$ en opposition de phase.

**Oscillateur amorti** ($\vec{F_d} = -\gamma\vec{v}$). Forme canonique $\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = 0$, $\zeta = \gamma/(2\sqrt{km})$. Régime pseudo-périodique si $\zeta < 1$ : $x = R_d e^{-\zeta\omega_0 t}\cos(\omega_d t - \varphi_d)$, $\omega_d = \omega_0\sqrt{1-\zeta^2}$ ; décrément logarithmique $\ln(x_1/x_2) = 2\pi\zeta/\sqrt{1-\zeta^2} \approx 2\pi\zeta$ entre deux maxima successifs ; $dE/dt = -\gamma\dot{x}^2 \leq 0$. Critique ($\zeta = 1$) ou suramorti ($\zeta > 1$) : pas d'oscillation.

**Régime sinusoïdal forcé.** $\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = (F_0/m)\cos\omega t$ ; réponse permanente $x_{exc} = X\cos(\omega t - \varphi)$ avec, en complexe, $X = \frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2+(2\zeta\omega_0\omega)^2}}$, $\tan\varphi = \frac{2\zeta\omega_0\omega}{\omega_0^2-\omega^2}$. Facteur d'amplification $M(r) = \frac{X}{F_0/k} = \frac{1}{\sqrt{(1-r^2)^2+(2\zeta r)^2}}$, $r = \omega/\omega_0$ ; résonance si $\zeta < 1/\sqrt{2}$ à $r = \sqrt{1-2\zeta^2}$, $M_{max} = 1/(2\zeta\sqrt{1-\zeta^2})$ ; $M \to 1$ quand $r \to 0$ (régime quasi statique), $M \to 0$ quand $r \to \infty$.

## Partie II — Modélisation : codage

**Rappel de cours** : discrétisation $t_n = n\Delta t$, $n = 0 \dots N-1$, avec `N = int(tmax/dt)+1` points et `t = np.linspace(0, tmax, N)`. Schéma d'Euler (Taylor à l'ordre 1) : $x_{n+1} = x_n + v_n\Delta t$, $v_{n+1} = v_n + a_n\Delta t$ avec $a_n = (F_n - kx_n - \gamma v_n)/m$ — $x$ et $v$ évalués au même instant. Schéma de Leapfrog : les vitesses sont évaluées aux demi-pas $t_{n+1/2}$ ; on centre $v_n \approx (v_{n-1/2}+v_{n+1/2})/2$ dans l'accélération. Énergie : $E = \frac{1}{2}m v^2 + \frac{1}{2}k x^2$ — à n'évaluer que lorsque $x$ et $v$ sont à des instants compatibles. Aide-mémoire numpy : `np.zeros(n)`, `np.linspace(debut, fin, n)`, `tab[i]`, `tab[:k]`, `np.max(tab)`.

### Q21
> [!INDICATION]
> $N$ points espacés de $\Delta t$ couvrant $N-1$ pas sur la durée $t_{max}$.

#### Solution
```python
N = int(tmax/dt) + 1
```

### Q22
> [!INDICATION]
> Tableau de $N$ valeurs uniformément réparties entre $0$ et $t_{max}$ : voir l'aide-mémoire (`np.linspace`).

#### Solution
```python
t = np.linspace(0, tmax, N)
```

(équivalent à `t = dt*np.arange(N)` si $t_{max} = (N-1)\Delta t$).

### Q23
> [!INDICATION]
> Partir de $a_n = (F_n - kx_n - \gamma v_n)/m$ et écrire le schéma d'Euler (13) pour $x$ et $v$.

#### Solution
$$x_{n+1} = x_n + v_n\,\Delta t$$

$$\boxed{v_{n+1} = v_n + \frac{F_n - kx_n - \gamma v_n}{m}\,\Delta t}$$

### Q24
> [!INDICATION]
> Boucle `for i in range(N-1)` : calculer l'accélération intermédiaire, puis `x[i+1]`, `v[i+1]` et `E[i+1]` (pour Euler, $x$ et $v$ sont au même instant $(i+1)\Delta t$).

#### Solution
```python
for i in range(N-1):
    a = (F[i] - k*x[i] - gamma*v[i])/m
    x[i+1] = x[i] + v[i]*dt
    v[i+1] = v[i] + a*dt
    E[i+1] = 0.5*m*v[i+1]**2 + 0.5*k*x[i+1]**2
```

### Q25
> [!INDICATION]
> Écrire $v_{n+1/2} = v_{n-1/2} + a_n\Delta t$ avec $a_n = (F_n - kx_n - \gamma v_n)/m$ et l'approximation centrée $v_n \approx (v_{n-1/2}+v_{n+1/2})/2$ ; regrouper les termes en $v_{n+1/2}$ à gauche. Utiliser $\gamma/(2m) = \zeta\omega_0$ et $k/m = \omega_0^2$.

#### Solution
$$v_{n+1/2}\left(1 + \zeta\omega_0\Delta t\right) = v_{n-1/2}\left(1 - \zeta\omega_0\Delta t\right) - \omega_0^2\Delta t\,x_n + \frac{F_n}{m}\Delta t$$

$$\boxed{x_{n+1} = x_n + v_{n+1/2}\,\Delta t}$$

$$\boxed{v_{n+1/2} = \frac{(1-\zeta\omega_0\Delta t)\,v_{n-1/2} - \omega_0^2\Delta t\,x_n + \dfrac{F_n}{m}\Delta t}{1+\zeta\omega_0\Delta t}}$$

### Q26
> [!INDICATION]
> En Leapfrog, à l'indice $i+1$, à quels instants sont évalués $x[i+1]$ et $v[i+1]$ ? Que mélangerait $E[i+1] = \frac{1}{2}mv[i+1]^2 + \frac{1}{2}kx[i+1]^2$ ?

#### Solution
$x[i+1]$ est à $(i+1)\Delta t$ mais $v[i+1]$ à $(i+1/2)\Delta t$ : **$E[i+1]$ mélangerait une énergie cinétique et une énergie potentielle évaluées à deux instants différents**. On évalue donc plutôt $E[i]$.

### Q27
> [!INDICATION]
> Énergie mécanique du système masse-ressort, avec les tableaux `x[i]` et `v[i]`.

#### Solution
$$\boxed{E[i] = \frac{1}{2}m\,v[i]^2 + \frac{1}{2}k\,x[i]^2}$$

```python
E[i] = 0.5*m*v[i]**2 + 0.5*k*x[i]**2
```

### Q28
> [!INDICATION]
> Traduire la formule de Q25 en boucle : `fac1 = 1 - zeta*om0*dt`, `fac2 = 1/(1 + zeta*om0*dt)` ; dans le tableau `v`, l'indice `i+1` représente $v_{i+1/2}$.

#### Solution
```python
fac1 = 1 - zeta*om0*dt
fac2 = 1/(1 + zeta*om0*dt)
for i in range(N-1):
    v[i+1] = fac2*(fac1*v[i] - om0**2*dt*x[i] + F[i]*dt/m)
    x[i+1] = x[i] + v[i+1]*dt
```

### Q29
> [!INDICATION]
> Ajouter dans la boucle le calcul de l'énergie, à l'indice $i$ (voir Q26–Q27).

#### Solution
```python
fac1 = 1 - zeta*om0*dt
fac2 = 1/(1 + zeta*om0*dt)
for i in range(N-1):
    v[i+1] = fac2*(fac1*v[i] - om0**2*dt*x[i] + F[i]*dt/m)
    x[i+1] = x[i] + v[i+1]*dt
    E[i]   = 0.5*m*v[i]**2 + 0.5*k*x[i]**2
```

### Q30
> [!INDICATION]
> Une fonction `integration(F)` qui branche sur la variable globale `algo` (0 = Euler, 1 = Leapfrog) ; ne pas oublier d'initialiser les tableaux à $t = 0$ (conditions initiales et $E[0]$).

#### Solution
```python
def integration(F):
    x[0] = x0
    v[0] = v0                          # pour Leapfrog : v[0] ~ v(-dt/2)
    E[0] = 0.5*m*v[0]**2 + 0.5*k*x[0]**2
    if algo == 0:                      # Euler
        for i in range(N-1):
            a = (F[i] - k*x[i] - gamma*v[i])/m
            x[i+1] = x[i] + v[i]*dt
            v[i+1] = v[i] + a*dt
            E[i+1] = 0.5*m*v[i+1]**2 + 0.5*k*x[i+1]**2
    else:                              # Leapfrog
        fac1 = 1 - zeta*om0*dt
        fac2 = 1/(1 + zeta*om0*dt)
        for i in range(N-1):
            v[i+1] = fac2*(fac1*v[i] - om0**2*dt*x[i] + F[i]*dt/m)
            x[i+1] = x[i] + v[i+1]*dt
            E[i]   = 0.5*m*v[i]**2 + 0.5*k*x[i]**2
    return x, v, E
```

### Q31
> [!INDICATION]
> Équation (9) : $F_{exc}(t) = F_0\cos(\omega t)$ ; `from math import *` fournit `cos`.

#### Solution
```python
def force(F0, t, w):
    return F0*cos(w*t)
```

### Q32
> [!INDICATION]
> Boucle sur les $N$ instants ; si le booléen global `exc` est `True`, appeler `force(F0, t[i], w)`, sinon mettre `F[i] = 0`.

#### Solution
```python
def force_exc():
    for i in range(N):
        if exc:
            F[i] = force(F0, t[i], w)
        else:
            F[i] = 0.0
    return F
```

### Q33
> [!INDICATION]
> Assembler : imports, paramètres (avec $k$, $\zeta$ de Q15), tableaux `np.zeros`, `N`, `t`, puis `F = force_exc()` et `x, v, E = integration(F)`.

#### Solution
```python
from math import *
import numpy as np

tmax = 10.0; dt = 0.001
m  = 110e3
k  = 2.71e5                      # raideur (N/m), Q15
om0 = sqrt(k/m); zeta = 0.05     # Q15
gamma = 2*zeta*om0*m
x0 = 0.02; v0 = 0.0
F0 = 0.0; w = 0.0
algo = 0                         # 0 = Euler, 1 = Leapfrog
exc  = False

N = int(tmax/dt) + 1
t = np.linspace(0, tmax, N)
x = np.zeros(N); v = np.zeros(N); E = np.zeros(N); F = np.zeros(N)

F = force_exc()
x, v, E = integration(F)
```

### Q34
> [!INDICATION]
> Parcourir les `n = len(d)` éléments et garder le max de `|d[i]-dref[i]|`.

#### Solution
```python
def ema(d, dref):
    n = len(d)
    e = 0.0
    for i in range(n):
        if abs(d[i]-dref[i]) > e:
            e = abs(d[i]-dref[i])
    return e
```

(équivalent : `np.max(np.abs(np.array(d)-np.array(dref)))`).

### Q35
> [!INDICATION]
> Jusqu'à quel indice la boucle de Leapfrog remplit-elle `E` ? Quels indices sont communs aux deux algorithmes ? Donner un paramètre `n` à `ema` pour ne parcourir que ces indices.

#### Solution
La boucle Leapfrog tourne pour $i = 0 \dots N-2$ et remplit $E[i]$ : le dernier indice commun aux deux algorithmes est **$N-2$** (Euler initialise $E[0]$ à part puis remplit $E[1 \dots N-1]$). On réécrit :

```python
def ema(d, dref, n):
    e = 0.0
    for i in range(n):
        if abs(d[i]-dref[i]) > e:
            e = abs(d[i]-dref[i])
    return e
# appel : ema(E, E_ana, N-1)   -> indices 0 à N-2
```

#### Compléments de cours — Partie II (intégration numérique explicite)

**Discrétisation.** $t_n = n\Delta t$, $n = 0 \dots N-1$ ; `N = int(tmax/dt)+1`, `t = np.linspace(0, tmax, N)` ; tableaux `np.zeros(N)` indexés de 0 à $N-1$.

**Euler explicite.** $x_{n+1} = x_n + v_n\Delta t$ ; $v_{n+1} = v_n + a_n\Delta t$ avec $a_n = (F_n - kx_n - \gamma v_n)/m$ : $x$ et $v$ au même instant. Ordre 1, non réversible, énergie qui dérive (voir Partie III).

**Leapfrog (saute-mouton).** $x$ aux instants entiers, $v$ aux demi-instants : $x_{n+1} = x_n + v_{n+1/2}\Delta t$ ; $v_{n+1/2}$ par la formule de Q25, obtenue en centrant $v_n \approx (v_{n-1/2}+v_{n+1/2})/2$ dans l'amortissement. Ordre 2, réversible. Initialisation : `v[0]` représente $v_{-1/2} \approx v_0$. Énergie : évaluer $E[i] = \frac{1}{2}m v[i]^2 + \frac{1}{2}k x[i]^2$ (et non $E[i+1]$, qui mélangerait deux instants).

**Erreur maximale absolue (EMA).** `ema(d, dref[, n])` = max de $|d_i - d^{ref}_i|$ sur les indices parcourus ; se restreindre aux indices valides communs aux deux algorithmes.

## Partie III — Modélisation : analyse des résultats d'un cas simple

Cas étudié : $t_{max} = 10$ s, $m = 110$ t, $x_0 = 0{,}02$ m, $v_0 = 0$, $k$ de Q15, **sans amortissement ni excitation**. **Rappel de cours** : ordre d'une méthode = puissance de $\Delta t$ de l'erreur globale ; réversibilité en temps = un pas $+\Delta t$ suivi d'un pas $-\Delta t$ redonne l'état initial ; pour un système conservatif, une bonne méthode longue durée ne doit pas dériver en énergie.

### Q36
> [!INDICATION]
> Quelle est la période propre $T_0 = 2\pi/\omega_0$ (Q15) ? Exprimer les $\Delta t$ du tableau 2 en fraction de $T_0$.

#### Solution
$\omega_0 \approx 1{,}57$ rad/s donc $T_0 \approx 4{,}0$ s. Les $\Delta t$ de 0,05 s à 0,001 s correspondent à $T_0/80 \dots T_0/4000$, soit **80 à 4000 points par période** : $\Delta t \ll T_0$ (et $\Delta t \ll 1/\omega_0 \approx 0{,}64$ s), ce qui échantillonne bien l'oscillation.

### Q37
> [!INDICATION]
> Faire les rapports EMA/$\Delta t$ (Euler) et EMA/$\Delta t^2$ (Leapfrog) pour chaque ligne du tableau 2 : lequel de ces rapports est constant ?

> [!INDICATION]
> Tableau 2 : Euler — 128,0203160 ; 15,1373529 ; 7,1159053 ; 1,3556230. Leapfrog — 0,0837314 ; 0,0033484 ; 0,0008371 ; 0,0000335 (pour $\Delta t$ = 0,05 ; 0,01 ; 0,005 ; 0,001 s).

#### Solution
- Euler : EMA/$\Delta t$ $\approx 2{,}6\times10^3$, $1{,}5\times10^3$, $1{,}4\times10^3$, $1{,}4\times10^3$ J/s — même ordre, donc :

$$\boxed{\text{Euler : } \mathrm{EMA}(E) = \mathcal{O}(\Delta t)\ \text{(ordre 1)}}$$

- Leapfrog : EMA/$\Delta t^2$ $\approx 33{,}5$ constant sur les quatre lignes, donc :

$$\boxed{\text{Leapfrog : } \mathrm{EMA}(E) \approx 33{,}5\,\Delta t^2 = \mathcal{O}(\Delta t^2)\ \text{(ordre 2)}}$$

### Q38
> [!INDICATION]
> Cas simple : $x_{n+1} = x_n + v_n\Delta t$, $v_{n+1} = v_n - \omega_0^2 x_n\Delta t$. Calculer $E_{n+1} - E_n$ en développant les carrés ; les termes croisés se compensent-ils ?

#### Solution
$$E_{n+1} - E_n = \frac{1}{2}m(v_{n+1}^2 - v_n^2) + \frac{1}{2}k(x_{n+1}^2 - x_n^2)$$

$$E_{n+1} - E_n = \frac{1}{2}k\,\Delta t^2\left(\omega_0^2 x_n^2 + v_n^2\right) \geq 0$$

**$E$ augmente à chaque pas d'Euler** (dérive positive en $\Delta t^2$ par pas). Sur $N \approx t_{max}/\Delta t$ pas, la dérive totale est en $\mathcal{O}(\Delta t)$ : c'est l'ordre 1 du tableau 2.

> [!METHODE]
> Pour savoir si un schéma conserve l'énergie, calculer $E_{n+1} - E_n$ au premier ordre non nul en $\Delta t$ : ici strictement positif → dérive séculaire.

### Q39
> [!INDICATION]
> Dans le cas simple, quelles propriétés du système physique exact veut-on que le schéma numérique respecte sur les longues durées ?

#### Solution
Le système physique exact est **conservatif** ($E$ constante) et **réversible en temps** ($x(t)$ solution $\Rightarrow x(-t)$ solution). Un schéma destiné à des simulations longues (des heures) doit respecter cette réversibilité, sinon l'erreur s'accumule irrémédiablement (dérive séculaire) — c'est le défaut d'Euler que Q38 et la figure 5 illustrent. **La réversibilité en temps est un critère de qualité essentiel pour ce problème.**

### Q40
> [!INDICATION]
> Appliquer un pas $+\Delta t$ puis un pas $-\Delta t$ aux formules de chaque algorithme. Pour Euler : $\bar{x}_n = x_{n+1} - v_{n+1}\Delta t$ s'exprime en fonction de $a_n$ ; pour Leapfrog : $\bar{x}_n = x_{n+1} - v_{n+1/2}\Delta t$.

#### Solution
- **Euler** : $\bar{x}_n = x_{n+1} - v_{n+1}\Delta t = x_n - a_n\Delta t^2$, et dans le cas simple $a_n = -\omega_0^2 x_n$ :

$$\boxed{\bar{x}_n = x_n\left(1 + \omega_0^2\Delta t^2\right)}$$

Donc $\bar{x}_n \neq x_n$ : on peut déjà conclure, **Euler n'est pas réversible en temps**.

- **Leapfrog** : $\bar{x}_n = x_{n+1} - v_{n+1/2}\Delta t$ :

$$\boxed{\bar{x}_n = x_n}$$

exactement : on ne peut pas encore conclure (voir Q41 pour la vitesse).

### Q41
> [!INDICATION]
> Même test sur les vitesses : pour Euler, $\bar{v}_n = v_{n+1} + \omega_0^2 x_{n+1}\Delta t$ (pas $-\Delta t$) ; pour Leapfrog, $\bar{v}_{n-1/2} = v_{n+1/2} + \omega_0^2\Delta t\,\bar{x}_n$.

#### Solution
- **Euler** : $\bar{v}_n = v_n - \omega_0^2 x_n\Delta t + \omega_0^2(x_n + v_n\Delta t)\Delta t$ :

$$\boxed{\bar{v}_n = v_n\left(1 + \omega_0^2\Delta t^2\right)}$$

Donc $\bar{v}_n \neq v_n$ : **Euler non réversible**.

- **Leapfrog** : $\bar{v}_{n-1/2} = v_{n+1/2} + \omega_0^2\Delta t\,x_n = v_{n-1/2}$ :

$$\boxed{\bar{v}_n = v_n}$$

**Leapfrog est réversible en temps.**

> [!METHODE]
> Le test de réversibilité (pas $+\Delta t$ puis $-\Delta t$) est un crible rapide : un schéma non réversible dérive en énergie sur les longues durées.

### Q42
> [!INDICATION]
> Lire la tendance des deux courbes de la figure 5 ($\Delta t = 0{,}001$ s, $t$ jusqu'à 60 s) : laquelle croît avec le temps, laquelle reste bornée ? Relier à Q38 et Q40–Q41. (Les courbes sont une image dans l'extraction texte ; l'échelle des axes est lisible : $|e_x|$ jusqu'à $1{,}5\times10^{-3}$ m.)

#### Solution
On met en évidence que **l'erreur absolue sur $x$ d'Euler croît avec la durée de simulation** (dérive séculaire, de l'ordre de $10^{-3}$ m à 60 s sur l'échelle de la figure), **tandis que celle de Leapfrog reste très faible et bornée** (quasi nulle à cette échelle, sans croissance systématique). C'est cohérent avec la dérive d'énergie d'Euler (Q38), sa non-réversibilité (Q40–Q41), et le caractère borné de l'erreur de Leapfrog.

### Q43
> [!INDICATION]
> Peser pour chaque algorithme : ordre, réversibilité, dérive d'énergie, coût/complexité ; conclure pour une simulation de plusieurs heures.

#### Solution
- **Euler** : ordre 1, simple, mais non réversible et énergie qui **croît à chaque pas** → erreur qui s'accumule avec le temps (figure 5) ; inadapté aux simulations de plusieurs heures sans un $\Delta t$ prohibitif.
- **Leapfrog** : ordre 2, réversible, erreur d'énergie **bornée** (pas de dérive séculaire) ; à $\Delta t = 0{,}001$ s, EMA$(E) \approx 3{,}4\times10^{-5}$ J (tableau 2) contre $1{,}36$ J pour Euler. Inconvénients : vitesses aux demi-pas (initialisation de $v_{-1/2}$), facteurs `fac1`/`fac2`, énergie à l'indice $i$.
- **Conclusion** : pour une simulation de plusieurs heures, **choisir Leapfrog**, avec $\Delta t \ll T_0$ (par exemple $\Delta t \leq T_0/100 \approx 0{,}04$ s).

#### Compléments de cours — Partie III (ordre, dérive d'énergie, réversibilité)

**Ordre d'une méthode.** Si l'erreur globale (ici l'EMA sur $E$) est $\propto \Delta t^p$, la méthode est d'ordre $p$. Sur le tableau 2 : Euler $p = 1$ (EMA/$\Delta t$ ~ constant en ordre de grandeur), Leapfrog $p = 2$ (EMA/$\Delta t^2 \approx 33{,}5$ J/s² constant).

**Dérive d'énergie d'Euler.** Dans le cas conservatif, $E_{n+1} - E_n = \frac{1}{2}k\Delta t^2(\omega_0^2 x_n^2 + v_n^2) > 0$ : l'énergie augmente à chaque pas ; accumulée sur $t_{max}/\Delta t$ pas, la dérive totale est en $\mathcal{O}(\Delta t)$, ce qui explique l'ordre 1 et la croissance de $|e_x|$ sur la figure 5.

**Réversibilité en temps.** Test : pas $+\Delta t$ puis $-\Delta t$ depuis $(x_n, v_n)$ ; l'algorithme est réversible si l'on retrouve $(x_n, v_n)$. Euler : $\bar{x}_n = x_n(1+\omega_0^2\Delta t^2)$, $\bar{v}_n = v_n(1+\omega_0^2\Delta t^2)$ → non réversible. Leapfrog : $\bar{x}_n = x_n$, $\bar{v}_n = v_n$ → réversible (schéma symétrique). Un schéma réversible a une erreur d'énergie bornée, oscillante, sans dérive séculaire — décisif pour les longues durées.

## Bilan

**Méthodes à retenir** :

- Oscillateur harmonique : forme canonique $\ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = f(t)$, $\omega_0 = \sqrt{k/m}$, $\zeta = \gamma/(2\sqrt{km})$ ; solution libre $R_0\cos(\omega_0 t - \varphi_0)$ ; solution amortie $R_d e^{-\zeta\omega_0 t}\cos(\omega_d t - \varphi_d)$ avec $\omega_d = \omega_0\sqrt{1-\zeta^2}$ ; décrément logarithmique $\ln(x_1/x_2) \approx 2\pi\zeta$ entre maxima successifs (Q9, Q14–Q15) ; $dE/dt = -\gamma\dot{x}^2$ (Q13).
- Régime forcé : représentation complexe, $X = \frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2+(2\zeta\omega_0\omega)^2}}$, $M(r) = 1/\sqrt{(1-r^2)^2+(2\zeta r)^2}$, résonance à $r = \sqrt{1-2\zeta^2}$ si $\zeta < 1/\sqrt{2}$ (Q17–Q19) ; application : vagues de 8 s, $r \approx 0{,}5$, pas de résonance, $M \approx 1{,}33$ (Q20).
- Codage numpy : `N = int(tmax/dt)+1`, `t = np.linspace(0, tmax, N)`, `np.zeros(N)` ; Euler (ordre 1) et Leapfrog (ordre 2, vitesses aux demi-pas) ; fonctions `integration`, `force`, `force_exc`, `ema` (Q21–Q35).
- Analyse numérique : ordre lu sur les rapports EMA/$\Delta t^p$ (tableau 2) ; dérive d'énergie d'Euler $E_{n+1} - E_n = \frac{1}{2}k\Delta t^2(\omega_0^2 x_n^2 + v_n^2) > 0$ (Q38) ; test de réversibilité pas $+\Delta t$/$-\Delta t$ : Euler non réversible, Leapfrog réversible (Q40–Q41) ; longue durée : erreur d'Euler croissante, celle de Leapfrog bornée (Q42) → **Leapfrog pour les simulations de plusieurs heures** (Q43).

**Pré-requis à revoir** : EDO linéaires du 2nd ordre à coefficients constants et conditions initiales ; régime sinusoïdal forcé et représentation complexe ; bases de numpy (`zeros`, `linspace`, `arange`, `max`) ; schémas d'intégration explicite (Euler, Leapfrog), ordre, stabilité/réversibilité, conservation de l'énergie.

**Questions classiques transposables** : Q14–Q15 (décrément logarithmique et identification expérimentale), Q17–Q19 (amplification et résonance), Q25–Q29 (Leapfrog en code), Q37 (lecture d'ordre sur un tableau d'erreurs), Q38 (dérive d'énergie), Q40–Q41 (test de réversibilité).

**Limites** : la courbe de la figure 2 et les courbes de la figure 5 sont des images non OCRisées ; les coordonnées des deux points de la figure 2 et le tableau 2 sont en texte et ont été utilisés tels quels ; pour la figure 5 (Q42), la conclusion qualitative (croissance de l'erreur d'Euler, erreur bornée de Leapfrog) est déduite de Q37–Q41 et de l'échelle des axes, sans valeur de courbe inventée.
