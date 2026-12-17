# CCINP PSI — Modélisation et ingénierie numérique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1ae2a590fd7df6ed50d87510fcaffddaa7afbec2#diff-a7d82934a8ad5913ea23c6d1d700928c6553ded7f29ae1e6b729c7f01658d4b9) |

## Présentation du sujet

Épreuve spécifique de la filière PSI (code PSI3MO), session 2024 : **durée 4 h, calculatrices interdites** (les calculs numériques sont donc menés à la main ou par le raisonnement, et le Python du sujet sert à tracer des spectres, pas à remplacer le calcul). Sujet de 22 pages + 2 annexes : un formulaire (trigonométrie, valeurs moyennes de signaux périodiques, identité de Parseval) et un recueil de fonctions Python (`np.fft.rfft`, `np.abs`, `np.arange`, `np.dot`, `plt.plot`, `plt.xlim`…). **Trois parties et 42 questions** :

- **Partie I — Redresseur à capacité en tête (Q1–Q11)** : pont de Graetz à diodes idéales alimentant une charge RC ; spectre du courant de ligne calculé par FFT en Python ; puissance moyenne et développement en série de Fourier (D.S.F.) ; modélisation du réseau par une f.é.m. $e(t)$ série avec $r$ et $\lambda$ ; pertes en ligne $r\langle i^2\rangle$. Notions mobilisées : signaux périodiques, Parseval, orthogonalité des harmoniques, puissance moyenne, filtrage.
- **Partie II — Correcteur de facteur de puissance (Q12–Q23)** : hacheur survolteur (relations de récurrence sur $i_L$, rapport cyclique $\alpha$) ; commande du transistor par hystérésis avec des ALI (soustracteur + comparateur à hystérésis) ; spectre du courant asservi ; pertes par conduction et par commutation du transistor, modélisées thermiquement par des résistances thermiques. Notions : électronique de puissance, ALI idéal, thermique (analogie électrique).
- **Partie III — Contrôle par IA (Q24–Q42)** : installation domestique à 4 appareils à 3 modes ; perceptron multicouche 4–4–4–1, sigmoïde, inférence matricielle, rétropropagation de l'erreur, apprentissage supervisé (9 données d'entraînement, 5 de test). Notions : Python/numpy matriciel, descente de gradient, régression supervisée.

**Difficulté et gestion du temps** : 4 h pour 42 questions, soit environ 5–6 minutes par question en moyenne — il faut avancer sans se bloquer. Questions rapides à ne pas manquer : Q2, Q6, Q15, Q16, Q23, Q26, Q27, Q33–Q37 (calculs courts et directs). Pour les questions Python (Q3, Q33, Q36, Q40), vérifier les dimensions des tableaux et distinguer le produit matriciel du produit terme à terme.

## Partie I — Redresseur à capacité en tête

Cette partie fait le lien entre la forme du courant absorbé par un redresseur à capacité en tête (courant impulsionnel, figure 2) et les pertes en ligne qu'elle engendre.

**Rappels de cours**

Le D.S.F. d'un signal $T$-périodique est $x(t) = \langle x\rangle + \sum_{n\geq1} \hat X_n \cos(2\pi n f t + \varphi_n)$ avec Parseval $\langle x^2\rangle = \langle x\rangle^2 + \frac{1}{2}\sum \hat X_n^2$ ; deux cosinus de fréquences différentes sont orthogonaux en moyenne ; la puissance moyenne est $P = \langle v\,i\rangle$.

La TFD d'un signal échantillonné à $F_e$ (N échantillons) se calcule par `np.fft.rfft`, le spectre en amplitude s'obtient avec le facteur $2/N$, et les raies sont aux fréquences $n F_e/N$.

**I.1 — Présentation du montage.**

### Q1
> [!INDICATION]
> Quel couple de diodes conduit quand $v > 0$, lequel quand $v < 0$ ? Quelle est alors la tension aux bornes de la charge dans chaque cas ?

> [!INDICATION]
> Sur un même axe de temps, reporter les deux expressions obtenues. À quels instants la tension s’annule-t-elle et quand retrouve-t-elle son maximum ?

#### Solution
Si $v(t) > 0$ : D1 et D4 passantes, D2 et D3 bloquées → $u_{ch} = v$. Si $v(t) < 0$ : D2 et D3 passantes, D1 et D4 bloquées → $u_{ch} = -v$. Dans les deux cas :

$$\boxed{u_{ch}(t) = |v(t)| = \hat V\,|\cos(2\pi f t)|}$$

Allure : sinusoïde redressée double alternance, « bosses » de sinusoïde de période $T/2 = 10$ ms, entre 0 et $\hat V \simeq 325$ V, valeur moyenne $\frac{2\hat V}{\pi} \approx 207$ V.

```text
u_ch (V)
325 ┤──╮              ╭───╮              ╭──
    │   ╲            ╱     ╲            ╱
    │    ╲          ╱       ╲          ╱
    │     ╲        ╱         ╲        ╱
    │      ╲      ╱           ╲      ╱
    │       ╲    ╱             ╲    ╱
    │        ╲  ╱               ╲  ╱
    │         ╲╱                 ╲╱
  0 └─────────┴─────────┴─────────┴─────────► t (ms)
    0         5        10        15        20
```

> [!METHODE]
> Pont de Graetz = redresseur double alternance : retenir $u_{ch} = |v|$ et la période $T/2$.

### Q2
> [!INDICATION]
> Entre deux recharges, les diodes du pont sont bloquées. Quelle est la constante de temps de décharge du condensateur dans le résistor ?

> [!INDICATION]
> Pendant combien de temps le condensateur se décharge-t-il entre deux maximums de $u_{ch}$ ? Écrire que la variation relative de $u_{ch}$ pendant cet intervalle est négligeable.

#### Solution
Entre deux rechargements par le pont (durée voisine de $T/2$, période de $|v|$), le condensateur se décharge dans R avec $\tau = RC$ ; la variation relative vaut environ $\frac{\Delta U_{ch}}{U_{ch}} \approx \frac{T/2}{RC}$. La tension est quasi constante si :

$$\boxed{RC \gg \frac{T}{2}} \qquad \text{(soit } C \gg \frac{T}{2R}\text{)}$$

**I.2 — Spectre du courant de ligne.**

### Q3
> [!INDICATION]
> Lire l'annexe 2 : que renvoie `np.fft.rfft` (taille du tableau, fréquences associées) et quel facteur faut-il appliquer pour le spectre en amplitude ? `Fe` est la fréquence d'échantillonnage de l'oscilloscope (50 kHz) et `N` se déduit du tableau `courant`.

> [!INDICATION]
> Relever les limites et les légendes des deux axes de la figure 3. Dans quel ordre fournir les tableaux à `plt.plot` ?

#### Solution
```python
# Fréquence d’échantillonnage
Fe = 50e3
# Nombre d’échantillons
N = len(courant)
# Calcul de la transformée de Fourier discrète
fft_courant = np.fft.rfft(courant)
# Module de la transformée de Fourier discrète
mod_fft_courant = 2 / N * np.abs(fft_courant)
# Vecteur fréquence
freq = np.arange(N // 2 + 1) * Fe / N

# Tracé du spectre
plt.figure(1,figsize=(8,6))
plt.plot(freq,mod_fft_courant,color='gray',linewidth=2)
plt.xlim(0,700)
plt.xlabel('Fréquence (Hz)',fontsize=16)
plt.ylim(0,3.5)
plt.ylabel('Courant (A)',fontsize=16)
plt.tick_params(axis='both',labelsize=16)
plt.grid()
plt.show()
```

> [!PIEGE]
> `np.fft.rfft` renvoie $\lfloor N/2\rfloor + 1$ coefficients (fréquences $nF_e/N$) : le vecteur `freq` doit avoir la même taille que `mod_fft_courant`. Le facteur $2/N$ de l'annexe sert à retrouver les amplitudes du signal continu (ne pas oublier `np.abs` avant).

### Q4
> [!INDICATION]
> Chaque coefficient $\hat I_n$ du D.S.F. correspond à une raie du spectre en amplitude, à quelle fréquence ?

> [!INDICATION]
> Quelles raies observe-t-on sur la figure 3 ? La question suivante (Q5) expliquera pourquoi certaines raies manquent.

#### Solution
La hauteur de la raie à la fréquence $nf=50n$ Hz donne $\hat I_n$. On lit approximativement sur la figure 3 les valeurs suivantes.

$$
\begin{array}{c|rrrrrrr}
n & 1 & 3 & 5 & 7 & 9 & 11 & 13\\
nf\;(\mathrm{Hz}) & 50 & 150 & 250 & 350 & 450 & 550 & 650\\
\hat I_n\;(\mathrm{A}) & 3{,}0 & 1{,}3 & 0{,}55 & 0{,}42 & 0{,}30 & 0{,}11 & 0{,}11
\end{array}
$$

**Les harmoniques pairs sont nuls** : aucune raie à 100, 200, 300 Hz, …

### Q5
> [!INDICATION]
> Écrire le D.S.F. de $i(t)$ et celui de $i(t+T/2)$ ; utiliser $\cos(\theta + n\pi) = (-1)^n\cos\theta$.

> [!INDICATION]
> La symétrie de glissement $i(t+T/2) = -i(t)$ impose une condition sur $(-1)^n$ pour chaque raie non nulle.

#### Solution
$i(t+T/2) = \sum_{n\geq1} \hat I_n \cos(2\pi n f t + \varphi_n + n\pi) = \sum_{n\geq1} (-1)^n \hat I_n \cos(2\pi n f t + \varphi_n)$. Par orthogonalité des harmoniques, on peut identifier terme à terme cette somme à $-i(t) = \sum_{n\geq1} -\hat I_n \cos(2\pi n f t + \varphi_n)$ : il faut $(-1)^n = -1$ dès que $\hat I_n \neq 0$, donc $n$ impair :

$$\boxed{\hat I_n = 0 \text{ pour tout } n \text{ pair}}$$

> [!METHODE]
> Pour un signal de moyenne nulle, la symétrie de glissement équivaut à l'absence d'harmoniques pairs. Ici, elle concerne le courant côté réseau. La tension redressée de Q1, elle, se répète après $T/2$.

**I.3 — Puissance moyenne fournie par le réseau.**

### Q6
> [!INDICATION]
> $P = \langle v\, i\rangle$ : injecter le D.S.F. de $i$ et utiliser le formulaire (annexe 1) : que vaut la moyenne d'un produit de cosinus de fréquences différentes ? de $\cos(2\pi ft)\cos(2\pi ft+\varphi_1)$ ?

#### Solution
$P = \hat V \sum_{n\geq1} \hat I_n \langle \cos(2\pi f t)\cos(2\pi n f t+\varphi_n)\rangle$. Par orthogonalité (annexe 1), seul $n=1$ contribue, avec $\langle \cos(2\pi ft)\cos(2\pi ft+\varphi_1)\rangle = \frac{1}{2}\cos\varphi_1$ :

$$\boxed{P = \frac{\hat V \hat I_1}{2}\cos\varphi_1}$$

**Commentaire** : seule la composante fondamentale du courant fournit de la puissance active ; les harmoniques (n ≥ 2) ont une moyenne nulle en puissance — ils ne font qu'augmenter la valeur efficace, donc les pertes Joule en ligne (voir Q10–Q11).

### Q7
> [!INDICATION]
> Appliquer la formule de Q6 avec $\varphi_1 = 0$ et $\hat V \simeq 325$ V ; $\hat I_1$ se lit sur la figure 3.

#### Solution
Avec $\varphi_1=0$ et $\hat I_1\simeq 3{,}0$ A d'après la Q4, on obtient

$$\boxed{P = \frac{\hat V \hat I_1}{2} \simeq \frac{325 \times 3{,}0}{2}\,\mathrm{W} \simeq 4{,}9\times 10^2\,\mathrm{W}}$$

**I.4 — Modélisation du réseau.**

### Q8
> [!INDICATION]
> D'après la maille de la figure 4, dans quelle situation les chutes de tension internes s'annulent-elles sans qu'on ait besoin de connaître $r$ ni $\lambda$ ?

#### Solution
La loi des mailles du modèle de la figure 4 donne

$$e(t) = v(t) + r\,i(t) + \lambda\,\frac{di}{dt}.$$

On relève la tension **à vide**, le pont de Graetz étant déconnecté. Le courant est alors nul en permanence, donc les deux chutes de tension internes s'annulent. L'oscilloscope numérique, muni d'une sonde différentielle adaptée à la tension du réseau, enregistre ainsi $\boxed{v_{\text{à vide}}(t)=e(t)}$.

### Q9
> [!INDICATION]
> Comparer les fronts des impulsions de $e-v$ et de $i$. Quel signe prend $di/dt$ sur un front montant, puis sur un front descendant ?

> [!INDICATION]
> Si $e - v = r i$, comment évaluer $r$ à partir des amplitudes des deux chronogrammes ?

#### Solution
Les impulsions de $e-v$ et de $i$ sur la figure 5 ont sensiblement la même forme et leurs crêtes sont presque simultanées. Une contribution importante de $\lambda\,di/dt$ produirait des écarts surtout sur les fronts, de signes opposés à la montée et à la descente. En première approximation, on peut donc prendre **$\lambda\simeq 0$** et écrire $e-v\simeq ri$.

Vers $t=18{,}8$ ms, on lit environ $21$ V sur l'axe de gauche et $5{,}7$ A sur celui de droite. On en déduit

$$\boxed{r \simeq \frac{e-v}{i} \simeq \frac{21}{5{,}7}\,\Omega \simeq 3{,}7\,\Omega}$$

**I.5 — Pertes en ligne.**

### Q10
> [!INDICATION]
> $P_{pertes} = \langle e\, i\rangle - \langle v\, i\rangle$ : développer avec $e = v + ri + \lambda\, di/dt$. Que vaut $\langle i\, di/dt\rangle$ en régime périodique ?

> [!INDICATION]
> Exprimer $\langle i^2\rangle$ avec Parseval en fonction des $\hat I_n$ ; comment obtient-on alors 21 W ?

#### Solution
$P_{pertes} = \langle (v + ri + \lambda\, di/dt)\, i\rangle - P = r\langle i^2\rangle + \lambda\langle \frac{d(i^2/2)}{dt}\rangle$. En régime périodique le second terme est nul, et $\langle vi\rangle = P$. Avec Parseval ($\langle i^2\rangle = \sum_{n\geq1} \hat I_n^2/2$, pas de composante continue pour ce courant) :

$$\boxed{P_{pertes} = r\,\langle i^2\rangle = \frac{r}{2}\sum_{n\geq1} \hat I_n^2}$$

En sommant les carrés des sept amplitudes lues à la Q4, on trouve environ $11{,}3\,\mathrm{A}^2$. Les autres raies étant négligées, la résistance estimée à la Q9 donne bien

$$P_{pertes}\simeq \frac{3{,}7}{2}\times 11{,}3\,\mathrm{W}\simeq 21\,\mathrm{W}.$$

> [!METHODE]
> Pertes en ligne = résistance interne × valeur efficace au carré du courant ; Parseval relie la valeur efficace aux amplitudes du spectre.

### Q11
> [!INDICATION]
> À puissance $P$ fixée, que vaut l'amplitude $\hat I$ d'un courant sinusoïdal en phase ($P = \hat V\hat I/2$) ? Exprimer $P_{pertes,sin}$.

> [!INDICATION]
> Comparer $\sum_n \hat I_n^2$ et $\hat I_1^2$ : pourquoi un courant impulsionnel a-t-il une valeur efficace plus grande à puissance active égale ? Donner le pourcentage de réduction.

#### Solution
À $P$ fixée, $P = \frac{\hat V\hat I_1}{2}\cos\varphi_1$ ne fait intervenir que le fondamental ; mais $\langle i^2\rangle = \frac{1}{2}\sum_n \hat I_n^2$ reçoit la contribution de **toutes** les raies.

Comme $\cos\varphi_1\leq 1$, l'amplitude minimale du fondamental est $2P/\hat V$ et correspond à $\varphi_1=0$. Les pertes $r\langle i^2\rangle$ sont donc minimales quand le courant est sinusoïdal en phase (une seule raie). Avec $\hat I = 2P/\hat V$ :

$$P_{pertes,sin} = \frac{r\hat I^2}{2} = \frac{2rP^2}{\hat V^2}$$

Avec $\varphi_1=0$ comme à la Q7, le courant sinusoïdal a pour amplitude $\hat I=\hat I_1\simeq 3{,}0$ A. Les pertes tombent à environ $16{,}7$ W. En utilisant les mêmes lectures pour les deux courants, la réduction relative vaut

$$
\boxed{\frac{P_{pertes}-P_{pertes,sin}}{P_{pertes}}
= 1-\frac{\hat I_1^2}{\sum_{n\geq 1}\hat I_n^2}
\simeq 1-\frac{9}{11{,}3}\simeq 20\,\%}
$$

## Partie II — Correcteur de facteur de puissance

Cette partie construit le dispositif qui rend le courant de ligne sinusoïdal grâce à un **hacheur survolteur** dont le transistor est commandé par une boucle à hystérésis.

Une diode idéale conduit à tension nulle et se bloque sous tension inverse. La bobine impose la continuité de $i_L$. En régime périodique établi, $\langle u_L\rangle = 0$.

Pour un ALI idéal de gain infini, $v^+=v^-$ en régime linéaire. En comparateur, la sortie sature selon le signe de $v^+-v^-$. Les seuils dépendent du montage choisi sur la figure 8.

Dans l'analogie thermique, la température correspond au potentiel, le flux de chaleur au courant et la résistance thermique à la résistance électrique. La loi d'Ohm thermique s'écrit $T_A-T_B=R_{th}\,P$.

**II.1 — Hacheur survolteur.**

### Q12
> [!INDICATION]
> Tr fermé : que vaut $u_{Tr}$ ? En déduire $u_L$ par la maille d'entrée, puis $u_D$ ; conclure sur l'état de la diode (une diode idéale est bloquée si $u_D < 0$).

> [!INDICATION]
> Loi des nœuds au nœud entre L, Tr et D ; loi de la bobine $u_L = L\, di_L/dt$ pour la pente de $i_L$.

#### Solution
Tr fermé → $u_{Tr} = 0$. Maille : $U_0 = u_L + u_{Tr}$ donc $u_L = U_0$.

La diode voit $u_D = u_{Tr} - U_{ch} = -U_{ch} < 0$ : elle est **bloquée** (si elle était passante, $u_D = 0$ imposerait $u_{Tr} = U_{ch} > 0$, contradictoire avec Tr fermé). Donc $i_D = 0$, et par les nœuds $i_{Tr} = i_L$ :

$$
\begin{aligned}
u_L &= U_0\\
u_D &= -U_{ch}\\
i_D &= 0\\
i_{Tr} &= i_L
\end{aligned}
$$

$$\boxed{i_L(t) = I_{min} + \frac{U_0}{L}\,t \ \text{(pente } +U_0/L > 0\text{)}}$$

### Q13
> [!INDICATION]
> Tr ouvert : $i_{Tr} = 0$. La bobine interdit toute discontinuité de $i_L$ : qui doit conduire le courant $i_L(\alpha T_H) = I_{max} > 0$ ? En déduire l'état de D, $u_D$, puis $u_{Tr}$ et $u_L$.

#### Solution
Si D était bloquée, on aurait $i_L = i_{Tr} + i_D = 0$, impossible en conduction continue : D est **passante**, $u_D = 0$, $i_D = i_L$. Alors $u_{Tr} = U_{ch}$ et $u_L = U_0 - U_{ch} < 0$ (car $U_{ch} > U_0$) :

$$
\begin{aligned}
u_L &= U_0 - U_{ch}\\
u_{Tr} &= U_{ch}\\
u_D &= 0\\
i_{Tr} &= 0\\
i_D &= i_L
\end{aligned}
$$

$$\boxed{i_L(t) = I_{max} + \frac{U_0-U_{ch}}{L}(t-\alpha T_H) \ \text{(pente } (U_0-U_{ch})/L < 0\text{)}}$$

> [!PIEGE]
> Ne pas écrire $u_{Tr} = U_0$ quand Tr est ouvert : le nœud vaut $U_{ch}$ (diode passante). C'est $u_L = U_0 - U_{ch}$ qui est négative.

### Q14
> [!INDICATION]
> Superposer les résultats de Q12 et Q13 sur une période : allures de $u_{Tr}$, $u_D$, $u_L$, $i_L$, $i_{Tr}$, $i_D$.

#### Solution
On prend $\alpha=1/2$ pour le tracé. Les trois tensions et les trois courants ont le même axe de temps.

```text
               0   αTH  TH    → t
               ┊    ┊    ┊
uTr      Uch  ─┐    ┌────┐
           0   └────┘    └─

uD         0  ─┐    ┌────┐
        −Uch   └────┘    └─

uL        U0   ┌────┐    ┌─
      U0−Uch  ─┘    └────┘

iL      Imax        ●
                   ╱ ╲
                  ╱   ╲
                 ╱     ╲
                ╱       ╲
        Imin   ●         ●
           0   ···········

iTr     Imax        ●
                   ╱│
                  ╱ │
                 ╱  │
                ╱   │
        Imin   ●    │    ●
           0  ─┘    └────┘

iD      Imax        ●
                    │╲
                    │ ╲
                    │  ╲
                    │   ╲
        Imin   ●    │    ●
           0   └────┘    └─
               0   αTH  TH    → t
```

Les traits verticaux représentent les commutations. Le courant $i_L$ reste continu et strictement positif. Sa rampe montante, de pente $U_0/L$, passe dans le transistor. Sa rampe descendante, de pente $(U_0-U_{ch})/L$, passe dans la diode.

### Q15
> [!INDICATION]
> En régime établi, que vaut la valeur moyenne de $u_L$ sur une période (sinon $i_L$ dériverait) ? Écrire cette moyenne avec les deux intervalles.

#### Solution
La périodicité du courant donne $\langle u_L\rangle=L\big(i_L(T_H)-i_L(0)\big)/T_H=0$. En pondérant chaque tension par la fraction de période correspondante, on obtient

$$\alpha U_0 + (1-\alpha)(U_0 - U_{ch}) = 0$$

$$\boxed{U_{ch} = \frac{U_0}{1-\alpha}}$$

> [!METHODE]
> Hacheur survolteur en conduction continue : $U_{ch} = U_0/(1-\alpha) > U_0$. Le rapport cyclique règle la tension de sortie.

### Q16
> [!INDICATION]
> Exprimer l'ondulation $\Delta I = I_{max} - I_{min}$ avec la pente de montée de Q12 (ou de descente de Q13), puis isoler L.

#### Solution
Montée : $\Delta I = \frac{U_0}{L}\,\alpha\, T_H$, donc :

$$
\begin{aligned}
L &= \frac{U_0\,\alpha\, T_H}{\Delta I}\\
 &= \frac{80 \times 0{,}50 \times 1{,}0\times10^{-3}}{0{,}50}\\
 &= 8{,}0\times10^{-2}\ \text{H}
\end{aligned}
$$

$$\boxed{L = 80\ \text{mH}}$$

**II.2 — Commande du transistor.** Le réseau + pont de Graetz remplace $U_0$ (figure 7) ; on veut $i_L \approx |\hat I\cos(2\pi ft)|$. Consignes : $v_{iL,cons} = k\,i_{L,cons}$, $v_{iL,mes} = k\,i_L$, $k = 1{,}0$ V/A.

Loi à hystérésis de paramètre $\Delta$ ; $u_c = -V_{sat}$ → Tr passant, $+V_{sat}$ → Tr bloqué.

### Q17
> [!INDICATION]
> Relire la loi de commande : quel circuit délivre $+V_{sat}$ quand l'entrée dépasse $+\Delta$, $-V_{sat}$ quand elle passe sous $-\Delta$, et garde son état entre les deux ? (penser comparateur à hystérésis). Quelle grandeur faut-il d'abord former à partir de $v_{iL,mes}$ et $v_{iL,cons}$ ?

> [!INDICATION]
> Parmi les trois montages de la figure 8, lesquels réalisent ces deux fonctions ? Exprimer les seuils du Schmitt en fonction de ses deux résistances et de $V_{sat}$.

#### Solution
Le soustracteur du bas de la figure 8 reçoit $e_1=v_{iL,cons}$ et $e_2=v_{iL,mes}$. Sa sortie $\varepsilon=e_2-e_1$ alimente le **comparateur à hystérésis non inverseur** du haut.

L'entrée inverseuse est à la masse. L'entrée non inverseuse est reliée à $\varepsilon$ par $R_1$ et à la sortie $u_c$ par $R_2$. Au basculement, son potentiel passe par zéro. La loi des nœuds donne alors

$$\frac{\varepsilon}{R_1}+\frac{u_c}{R_2}=0.$$

En partant de $u_c=-V_{sat}$, la sortie bascule à $+V_{sat}$ quand $\varepsilon$ franchit $+\Delta$ en montant, ce qui bloque le transistor. En sens inverse, le franchissement de $-\Delta$ le rend passant. Entre les seuils, l'état est conservé, avec

$$\boxed{\Delta=\frac{R_1}{R_2}V_{sat}}$$

> [!PIEGE]
> Le seuil en $R_1/(R_1+R_2)$ appartient au montage inverseur du milieu de la figure 8. Pour l'utiliser, il faudrait permuter les entrées du soustracteur.

**II.3 — Mise en œuvre.**

### Q18
> [!INDICATION]
> Comparer les signes de $i(t)$ et de $v(t)$ sur chaque alternance de la figure 9. De quel côté du pont le courant est-il redressé ?

> [!INDICATION]
> La bande d'hystérésis a une largeur $2\Delta$ en tension ; avec $k = 1$ V/A, que vaut la demi-largeur de l'ondulation de courant ? Comment évolue cette bande de la figure 9 à la figure 11 ?

#### Solution
Sur la figure 9, le courant de ligne $i(t)$ change de signe avec $v(t)$. Il oscille autour d'une sinusoïde de 50 Hz, sensiblement en phase avec la tension. C'est le courant $i_L$ du côté redressé qui suit la valeur absolue de cette sinusoïde.

Les commutations maintiennent $i_L$ autour de sa consigne dans une bande de demi-largeur $\Delta/k$. Vers $20$ ms, la consigne varie peu et l'axe de droite donne un creux voisin de $2{,}3$ A et un sommet proche de $3{,}8$ A. Avec $k=1{,}0\,\mathrm{V/A}$, on estime

$$\boxed{\Delta_1 \simeq k\,\frac{3{,}8-2{,}3}{2}\,\mathrm{A}\simeq 0{,}75\,\mathrm{V}}$$

De la figure 9 à la figure 11, la bande se resserre : **le paramètre $\Delta$ diminue** et les commutations sont de plus en plus rapprochées.

### Q19
> [!INDICATION]
> Quelles raies « basses fréquences » reste-t-il par rapport à la sinusoïde idéale ? D'où vient le contenu « hautes fréquences » (penser à la fréquence de commutation) ?

> [!INDICATION]
> Quand $\Delta$ diminue, $f_{cm}$ augmente (figure 12) : quel effet sur chaque partie du spectre ?

#### Solution
**Basses fréquences.** La raie à 50 Hz domine et reste voisine de l'amplitude de consigne quand $\Delta$ diminue. Les éventuels harmoniques de bas rang restent faibles devant le fondamental.

**Hautes fréquences.** Les oscillations dues aux commutations se superposent au fondamental. De la figure 9 à la figure 11, elles sont plus rapides et de plus faible amplitude, car leur excursion est de l'ordre de $2\Delta/k$. Le contenu spectral correspondant se déplace donc vers des fréquences plus élevées et son amplitude globale diminue.

### Q20
> [!INDICATION]
> Qu'est-ce qui limite physiquement la vitesse de basculement d'un ALI réel ?

#### Solution
La **vitesse limite de balayage** $S$ de l'ALI borne la variation de sa tension de sortie par unité de temps. Pour passer d'une saturation à l'autre, le comparateur met au moins $2V_{sat}/S$. Quand $\Delta$ diminue, les commutations se rapprochent et l'ALI finit par ne plus pouvoir suivre.

**II.4 — Dissipation thermique.** $f_{cm} = K/T$, décroissante de $\Delta$ (figure 12) ; pertes $P_{cond}$ (conduction, fonction du courant efficace) et $P_{com} = E_{on/off}\,f_{cm}$ (commutation).

La régression donne $T_{dis} = a f_{cm} + b$, $a = 5{,}5$ °C/kHz, $b = 40$ °C ; $T_{air} = 20$ °C, $R_{th,Tr-dis} = 1{,}0$ SI, $R_{th,dis-air} = 4{,}0$ SI.

### Q21
> [!INDICATION]
> Le modèle affine est-il justifié a priori par la physique (voir Q22) ? Les points de la figure 13 sont-ils cohérents avec une droite, à la précision de mesure près (±1 °C) ?

#### Solution
**Oui** : la modélisation thermique de Q22 montre que $T_{dis}$ est affine de la puissance dissipée, donc de $f_{cm}$ ; et sur la figure 13 les points sont alignés à ±1 °C près, cohérents avec la droite de régression $T_{dis} = 5{,}5 f_{cm} + 40$ (en °C, $f_{cm}$ en kHz).

### Q22
> [!INDICATION]
> Analogie électrique : température ↔ tension, flux thermique ↔ courant. Quelles sont les « résistances » du chemin jonction → dissipateur → air ? Quelle est la « source de courant » (les pertes) ?

> [!INDICATION]
> Écrire la loi d'Ohm thermique entre la surface du dissipateur et l'air ambiant ; identifier a et b.

#### Solution
Schéma équivalent : source de courant $P_{cond} + E_{on/off}\,f_{cm}$ (pertes dans Tr) au nœud jonction $T_{Tr}$, résistance $R_{th,Tr-dis}$ vers le nœud surface $T_{dis}$, puis $R_{th,dis-air}$ vers l'air $T_{air}$ :

```text
       T_Tr                 T_dis                 T_air
        ●───[Rth,Tr-dis]──────●───[Rth,dis-air]─────●
        │                                           │
       (↑)  Pcond + Eon/off × fcm                   │
        └───────────────────────────────────────────┘
```

Loi d'Ohm thermique entre surface et air : $T_{dis} - T_{air} = R_{th,dis-air}\,(P_{cond} + E_{on/off}f_{cm})$, donc :

$$T_{dis} = T_{air} + R_{th,dis-air}\,P_{cond} + R_{th,dis-air}\,E_{on/off}\, f_{cm}$$

$$\boxed{a = R_{th,dis-air}\,E_{on/off}}$$

$$\boxed{b = T_{air} + R_{th,dis-air}\,P_{cond}}$$

($R_{th,Tr-dis}$ n'intervient que pour la température de jonction, pas pour $T_{dis}$.)

> [!PIEGE]
> Ne pas inclure $R_{th,Tr-dis}$ dans le calcul de $T_{dis}$ : la température de surface ne dépend que de la résistance thermique **dissipateur → air**.

### Q23
> [!INDICATION]
> Convertir $a = 5{,}5$ °C/kHz en °C/Hz (SI) ; appliquer les formules de Q22 avec $R_{th,dis-air} = 4{,}0$ K/W et $T_{air} = 20$ °C.

#### Solution
$a = 5{,}5\times10^{-3}$ °C/Hz :

$$
\begin{aligned}
E_{on/off} &= \frac{a}{R_{th,dis-air}}\\
 &= \frac{5{,}5\times10^{-3}}{4{,}0}\\
 &= 1{,}375\times10^{-3}\ \text{J}
\end{aligned}
$$

$$\boxed{E_{on/off} \approx 1{,}4\ \text{mJ par commutation}}$$

$$
\begin{aligned}
P_{cond} &= \frac{b - T_{air}}{R_{th,dis-air}}\\
 &= \frac{40-20}{4{,}0}\\
 &= 5{,}0\ \text{W}
\end{aligned}
$$

$$\boxed{P_{cond} = 5{,}0\ \text{W}}$$

## Partie III — Contrôle du correcteur par Intelligence Artificielle

Dernière partie : commander automatiquement le paramètre $\Delta$ à partir des modes des 4 appareils, via un perceptron multicouche entraîné sur le tableau 3. **Rappels de cours** : en dérivation, chaque récepteur reçoit la tension du réseau ; un récepteur résistif absorbe un courant sinusoïdal en phase avec la tension ; produit matriciel `np.dot(W, X)` avec $W$ (neurones × entrées) et $X$ (vecteur colonne).

Les questions 33 à 40 conduisent à dériver la sigmoïde, puis à appliquer la règle de la chaîne pour mettre les poids et les biais à jour par descente de gradient.

**III.1 — Présentation du problème.**

### Q24
> [!INDICATION]
> Quelle tension chaque appareil domestique doit-il recevoir ? Que se passe-t-il en série si un appareil s'éteint ?

#### Solution
Câblage **en dérivation** (parallèle) : chaque appareil reçoit la tension nominale 230 V du réseau ; en série, les tensions se partageraient et l'arrêt d'un appareil interromprait tout le circuit.

### Q25
> [!INDICATION]
> Loi d'Ohm pour un résistor : $i = v/R$. Quelle est la forme du courant si $v$ est sinusoïdale ?

#### Solution
Récepteur purement résistif : $i(t) = v(t)/R$, donc courant **sinusoïdal, 50 Hz, en phase avec $v(t)$** :

$$\boxed{i(t) = \frac{\hat V}{R}\cos(2\pi f t)}$$

### Q26
> [!INDICATION]
> Quelles puissances usuelles pour chauffer une pièce (radiateur) et un ballon d'eau chaude (chauffe-eau) dans un studio ?

#### Solution
Radiateur électrique : ordre de grandeur **1–2 kW** (1000–2000 W) ; chauffe-eau : **2–3 kW** (2000–3000 W).

### Q27
> [!INDICATION]
> Principe de dénombrement : 3 choix indépendants pour chacun des 4 éléments.

#### Solution
$$\boxed{3\times3\times3\times3 = 3^4 = 81 \text{ combinaisons}}$$

### Q28
> [!INDICATION]
> Si $x_1=x_2=0$, quels appareils peuvent encore fonctionner ? Quelle est la forme du courant absorbé et quelles pertes entraînerait la mise en service du correcteur ?

#### Solution
Box et éclairage éteints → il ne reste que radiateur et chauffe-eau, **purement résistifs** : le courant de ligne est déjà sinusoïdal en phase, les pertes en ligne sont déjà minimales. Le correcteur n'apporterait aucun gain mais dissiperait $P_{cond}$ (+ commutations) dans Tr :

$$\boxed{\Delta_{opt} = -1 \text{ (correcteur désactivé)}}$$

### Q29
> [!INDICATION]
> Pour (2,2,2,2), quelle part du courant total représentent les charges résistives (radiateur, chauffe-eau à fond) ? Le gain relatif du correcteur sur les pertes en ligne est-il grand ? Et ses propres pertes ?

#### Solution
Pour $(2,2,2,2)$, le radiateur et le chauffe-eau absorbent ensemble plusieurs kilowatts, contre $200+100=300$ W pour la box et l'éclairage (tableau 2). Les charges résistives dominent donc et le gain **relatif** sur les pertes en ligne est faible.

La correction ne peut économiser que les pertes dues à la déformation et au déphasage du courant. Le correcteur doit traiter la puissance de toute l'installation. Le courant efficace dans le transistor augmente, ce qui accroît ses pertes de conduction. Le choix empirique **$\Delta_{opt}=-1$** du tableau 3 indique que les pertes du correcteur l'emportent ici sur l'économie réalisable.

**III.2 — Contrôle du paramètre $\Delta$ avec un réseau de neurones.**

### Q30
> [!INDICATION]
> Quels moyens de communication entre objets domestiques connaissez-vous ? (aucun détail technique exigé)

#### Solution
Liaison sans fil courte portée — **Wi-Fi, Bluetooth, Zigbee** — ou **CPL (courant porteur en ligne)** sur le 230 V existant ; tout protocole de communication entre appareils connectés et contrôleur convient.

### Q31
> [!INDICATION]
> Peser le pour et le contre d'un modèle « boîte noire » appris sur des données : généralisation, temps réel, besoin en données, interprétabilité, convergence.

#### Solution
**Avantages** : apprend la relation entrées → $\Delta_{opt}$ sans modèle physique a priori ; inférence très rapide en temps réel une fois entraîné (produits matriciels) ; peut généraliser à des combinaisons non vues si les données sont suffisantes. **Inconvénients** : boîte noire non interprétable ; besoin de données fiables et nombreuses (ici 9 seulement) ; entraînement itératif coûteux, risque de convergence vers un minimum local, réglage empirique du taux d'apprentissage ; risque de surapprentissage ; prédictions approchées, comme le montre le cas de la box seule en veille (tableau 5).

### Q32
> [!INDICATION]
> Quelles données a-t-on à disposition (tableau 3) ? A-t-on la cible pour chaque entrée d'entraînement ? Cela correspond à quel type d'apprentissage ?

#### Solution
**Oui** : le tableau 3 fournit des paires $(X_\ell, t_\ell)$ avec la cible $t_\ell = \Delta_{opt}$ connue pour chaque entrée — c'est exactement le cadre de l'**apprentissage supervisé** (régression : minimiser $(t_\ell - \Delta_\ell)^2$).

**III.3 — Définition du perceptron.**

### Q33
> [!INDICATION]
> Dériver l'inverse de $1+e^{-x}$, puis chercher à exprimer les facteurs du résultat à l'aide de $f(x)$. Comment réutiliser la fonction du tableau 4 sur un tableau NumPy ?

#### Solution
$$f'(x) = \frac{e^{-x}}{(1+e^{-x})^2} = f(x)\,(1-f(x))$$

```python
def f_prime(x):
    return f(x) * (1 - f(x))
```

**III.4 — Phase d'inférence.**

### Q34
> [!INDICATION]
> Compter les neurones de chaque couche (figure 16) : couche d'entrée 4, couche cachée 4, sortie 1. Quelles dimensions pour que $W_2 f(W_1X+B_1)+B_2$ et $W_3(\dots)+b_3$ aient un sens ?

#### Solution
$W_2$ relie 4 entrées à 4 neurones, $W_3$ relie 4 entrées à 1 neurone ; les biais ont la dimension du vecteur de sortie de leur couche :

$$\boxed{W_2 : 4\times4, \quad W_3 : 1\times4, \quad B_2 : 4\times1, \quad b_3 : 1\times1 \ \text{(scalaire)}}$$

Le biais scalaire du dernier neurone s'ajoute **après** le produit par $W_3$, conformément à la figure 17. Il faut donc rectifier les parenthèses de la formule de la page 18 et lire

$$\Delta=f\!\left(W_3 f\!\left(W_2 f(W_1X+B_1)+B_2\right)+b_3\right).$$

### Q35
> [!INDICATION]
> Écrire la somme pondérée qui entre dans le neurone $i$ de la figure 17. Quel coefficient de la ligne $i$ multiplie l'entrée $x_j$ ?

#### Solution
D'après la figure 17, $y_i=\sum_{j=1}^4 w_{ij}x_j+b_i$. La ligne $i$ contient donc les quatre poids qui relient les entrées au neurone $i$.

$$
\boxed{W_1=\begin{pmatrix}
w_{11}&w_{12}&w_{13}&w_{14}\\
w_{21}&w_{22}&w_{23}&w_{24}\\
w_{31}&w_{32}&w_{33}&w_{34}\\
w_{41}&w_{42}&w_{43}&w_{44}
\end{pmatrix}}
$$

### Q36
> [!INDICATION]
> Dans quel ordre faut-il multiplier les matrices pour obtenir autant de composantes que de neurones ? À quel moment intervient le biais ?

#### Solution
```python
def inference_couche(X, W, B):
    Y = np.dot(W, X) + B
    A = f(Y)
    return A
```

### Q37
> [!INDICATION]
> Calculer d'abord $Y = WX$ (B = 0) : avec $X = (0,1,0,0)^T$, chaque $y_i$ est le produit de la ligne $i$ de W par X. Puis appliquer f terme à terme : $f(y) = 1/(1+e^{-y})$.

#### Solution
$X = (0,1,0,0)^T$, $B = 0$ :

$$Y = WX = \begin{pmatrix} 0{,}2 \\ -0{,}3 \\ 0{,}3 \\ -0{,}75 \end{pmatrix}$$

(par ex. $y_1 = 0{,}2\times1 = 0{,}2$, $y_2 = -0{,}3\times1 = -0{,}3$, $y_3 = 0{,}3$, $y_4 = -0{,}75$). Puis :

$$
\begin{aligned}
a_1 &= \frac{1}{1+e^{-0{,}2}} \approx 0{,}550\\
a_2 &= \frac{1}{1+e^{0{,}3}} \approx 0{,}426\\
a_3 &= \frac{1}{1+e^{-0{,}3}} \approx 0{,}574\\
a_4 &= \frac{1}{1+e^{0{,}75}} \approx 0{,}321
\end{aligned}
$$

$$\boxed{A \approx \begin{pmatrix} 0{,}550 \\ 0{,}426 \\ 0{,}574 \\ 0{,}321 \end{pmatrix}}$$

> [!PIEGE]
> Attention au signe dans l'exponentielle : $f(-0{,}3) = 1/(1+e^{+0{,}3})$, pas $1/(1+e^{-0{,}3})$.

**III.5 — Rétropropagation.**

### Q38
> [!INDICATION]
> Règle de la chaîne : $\frac{\partial L}{\partial w_{ij}} = \frac{\partial L}{\partial a_i}\frac{\partial a_i}{\partial w_{ij}}$ ; que vaut $\frac{\partial a_i}{\partial w_{ij}}$ avec $a_i = f(y_i)$ et $y_i = \sum_j w_{ij}x_j + b_i$ ?

#### Solution
Pour $k\ne i$, la sortie $a_k$ ne dépend pas de $w_{ij}$. Seul le terme d'indice $i$ subsiste donc dans la somme de la règle de la chaîne donnée page 20. Comme $\partial y_i/\partial w_{ij}=x_j$, on a $\partial a_i/\partial w_{ij}=f'(y_i)x_j$, d'où

$$\boxed{\frac{\partial L}{\partial w_{ij}} = \frac{\partial L}{\partial a_i}\, f'(y_i)\, x_j}$$

### Q39
> [!INDICATION]
> Assembler les dérivées de Q38 sous forme matricielle. On note $\odot$ le produit terme à terme. Comment combiner la colonne $\frac{\partial L}{\partial A}\odot f'(Y)$ et le vecteur $X$ pour obtenir la matrice des dérivées par rapport aux poids ?

> [!INDICATION]
> Remplacer $Y$ par $WX+B$ dans l'expression précédente ; et pour le biais ?

#### Solution
$$\boxed{\frac{\partial L}{\partial W} = \left(\frac{\partial L}{\partial A}\odot f'(Y)\right) X^T \ \text{(produit matriciel } 4\times1 \cdot 1\times4\text{)}}$$

Pour le biais, seul $y_i$ dépend de $b_i$ et sa dérivée par rapport à $b_i$ vaut 1. En remplaçant $Y$ par $WX+B$, on obtient

$$\boxed{\frac{\partial L}{\partial W} = \left(\frac{\partial L}{\partial A}\odot f'(WX+B)\right)X^T}$$

$$\boxed{\frac{\partial L}{\partial B} = \frac{\partial L}{\partial A}\odot f'(WX+B)}$$

> [!METHODE]
> Le vecteur $G=(\partial L/\partial A)\odot f'(Y)$ est le gradient par rapport à $Y$. Il sert à la fois pour les poids, pour les biais et pour la propagation du gradient vers la couche précédente.

### Q40
> [!INDICATION]
> Pour une entrée $x_j$, quels neurones dépendent de sa valeur ? Sommer leurs contributions au gradient, vérifier les dimensions, puis déterminer à quel moment mettre à jour les poids.

#### Solution
Posons $G=E_a\odot f'(Y)$, avec $E_a=\partial L/\partial A$. Chaque $x_j$ intervient dans **tous** les $y_i$, avec $\partial y_i/\partial x_j=w_{ij}$. La règle de la chaîne donne donc

$$\frac{\partial L}{\partial x_j}=\sum_i w_{ij}G_i.$$

Avec les vecteurs colonnes de l'énoncé, la formule de la page 21 doit se lire $\boxed{E_X=W^T G}$. Seul le calcul de $G$ utilise un produit terme à terme. On calcule $E_X$ avec les poids **avant** leur mise à jour.

Pour des vecteurs colonnes, `np.outer(G, X)` forme le tableau des produits $G_i x_j$, ce qui revient à écrire `np.dot(G, X.T)` avec les opérations de l’annexe 2.

```python
def retropropagation_couche(X, W, B, Ea, alpha):
    Y  = np.dot(W, X) + B
    G  = Ea * f_prime(Y)        # produit terme à terme : Ea ⊙ f'(Y)
    EW = np.outer(G, X)         # ∂L/∂W = G X^T
    EB = G                      # ∂L/∂B
    EX = np.dot(W.T, G)         # ∂L/∂X = W^T G
    W  = W - alpha * EW
    B  = B - alpha * EB
    return W, B, EX
```

**III.6 — Analyse des résultats.**

### Q41
> [!INDICATION]
> À partir de quelle itération le coût varie-t-il peu sur la figure 19 ? Dans le tableau 5, distinguer la décision de désactiver le correcteur et la précision de la tension quand il reste actif. La fonction de sortie donnée peut-elle produire toutes les valeurs du tableau ?

#### Solution
La figure 19 montre un coût déjà proche de zéro après une quinzaine d'itérations sur les 100 effectuées. Sur les neuf exemples d'entraînement du tableau 5, l'écart absolu maximal vaut $0{,}039$.

Sur les cinq exemples de test, les écarts absolus dans l'ordre du tableau sont respectivement $0{,}081$, $0{,}023$, $0{,}022$, $0{,}205$ et $0{,}008$. Si l'on interprète une sortie négative comme une désactivation, les cinq décisions sont correctes.

Pour $(2,2,1,0)$, la prédiction de $0{,}412$ V est proche des $0{,}42$ V attendus.

Pour $(1,0,0,0)$, le réseau propose seulement $0{,}015$ V au lieu de $0{,}22$ V, soit environ $93\,\%$ d'erreur. **Le réglage optimal n'est donc pas prédit de façon fiable dans tous les cas.**

**Incohérence de l'énoncé.** La sigmoïde de sortie impose $0<\Delta<1$. Elle ne peut produire les valeurs négatives du tableau 5. Pour chacune des six cibles d'entraînement égales à $-1$, l'erreur quadratique serait supérieure à 1, d'où $L_{tot}>6/9$, en contradiction avec la figure 19. Il faudrait par exemple un décodage de la sortie ou une autre activation finale. Le sujet ne précise pas comment ces valeurs ont été obtenues.

### Q42
> [!INDICATION]
> La figure 19 a-t-elle atteint un plateau ? Que se passe-t-il si on itère encore (risque de…) ? À quoi servent les données de test — apprennent-elles quelque chose au réseau ?

> [!INDICATION]
> Quel est le vrai levier pour améliorer les prédictions : combien de combinaisons existe-t-il, combien de données d'entraînement a-t-on ?

#### Solution
Des deux options, **seules des itérations supplémentaires peuvent modifier les poids et les biais**. Le plateau de la figure 19 laisse toutefois espérer peu de gain, avec un risque de surapprentissage. Ajouter des données de **test** permet de mieux évaluer la généralisation sans modifier le modèle.

Pour améliorer les prédictions, il faudrait d'abord rendre la sortie compatible avec le code de désactivation (Q41), puis enrichir les **données d'entraînement**, qui couvrent seulement 9 des 81 combinaisons.

## Bilan

**Méthodes à retenir** :

- **Signaux périodiques** : pont de Graetz → $u_{ch} = |v|$ (période $T/2$) ; filtrage si $RC \gg T/2$ ; spectre par FFT (`np.fft.rfft`, facteur $2/N$, raies à $nF_e/N$) ; symétrie de glissement $i(t+T/2) = -i(t)$ → harmoniques pairs nuls.
  La puissance moyenne vaut $P = \frac{\hat V\hat I_1}{2}\cos\varphi_1$ (orthogonalité des fréquences). Par Parseval, $\langle i^2\rangle = \frac{1}{2}\sum \hat I_n^2$. Les pertes en ligne valent $r\langle i^2\rangle$ et sont minimisées par un courant sinusoïdal en phase (Q1–Q11).
- **Hacheur survolteur** : deux intervalles par période, continuité de $i_L$ qui fixe l'état de la diode ; $\langle u_L\rangle = 0$ → $U_{ch} = U_0/(1-\alpha)$ ; ondulation $\Delta I = U_0\alpha T_H/L$ (Q12–Q16).
- **Commande à hystérésis** : soustracteur + Schmitt non inverseur, $\Delta = V_{sat}R_1/R_2$ ; compromis $\Delta$ ↓ → meilleur suivi mais $f_{cm}$ ↑ (Q17–Q20).
- **Thermique** : analogie électrique, $T_{dis} = T_{air} + R_{th,dis-air}(P_{cond}+E_{on/off}f_{cm})$, d'où $a = R_{th,dis-air}E_{on/off}$ et $b = T_{air}+R_{th,dis-air}P_{cond}$ → $E_{on/off} \approx 1{,}4$ mJ, $P_{cond} = 5{,}0$ W (Q21–Q23).
- **Réseau de neurones** : perceptron 4–4–4–1 ; sigmoïde $f' = f(1-f)$ ; inférence $A = f(WX+B)$ ; rétropropagation $\frac{\partial L}{\partial W} = (\frac{\partial L}{\partial A}\odot f'(Y))X^T$, $\frac{\partial L}{\partial X} = W^T(\frac{\partial L}{\partial A}\odot f'(Y))$ ; descente de gradient $W \leftarrow W - \alpha\,\partial L/\partial W$ ; apprentissage supervisé pertinent car cibles connues (Q24–Q42).

**Pré-requis à revoir** : D.S.F. et Parseval, puissance moyenne et facteur de puissance ; ponts de diodes et hacheurs (conduction continue) ; ALI (comparateur à hystérésis) ; analogie thermique ; numpy matriciel (`np.dot`, `np.outer`, `np.fft.rfft`) ; dérivation en chaîne et gradient d'un réseau de neurones.

**Questions classiques transposables** : Q3 (FFT d'un signal échantillonné), Q5 (symétrie de glissement → harmoniques impairs), Q6/Q10 (puissance moyenne et pertes Joule via Parseval), Q15–Q16 (rapport cyclique et ondulation d'un hacheur), Q17 (Schmitt et hystérésis), Q22–Q23 (analogie thermique), Q33/Q37 (sigmoïde et calcul matriciel), Q38–Q40 (rétropropagation matricielle), Q42 (données d'entraînement vs test vs itérations).
