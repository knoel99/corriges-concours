# CCINP PSI — Modélisation et ingénierie numérique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1ae2a590fd7df6ed50d87510fcaffddaa7afbec2#diff-669ac636f06334b5ae6e5bcd5dc8ed06fe161999b0469b2dd76bc2707c5c1933) |

## Présentation du sujet

Épreuve spécifique PSI (PSI3MO), session 2024 : durée 4 h, **calculatrices interdites**, sujet de 22 pages + 2 annexes (formulaire de trigonométrie et de signaux périodiques, recueil de fonctions Python numpy/matplotlib). Trois parties :

- **Partie I — Redresseur à capacité en tête** (Q1–Q11) : pont de Graetz, spectre du courant de ligne par FFT (Python), puissance moyenne et développement en série de Fourier, modélisation du réseau (résistance interne r, inductance λ), pertes en ligne.
- **Partie II — Correcteur de facteur de puissance** (Q12–Q23) : hacheur survolteur (relations du premier ordre, rapport cyclique), commande par hystérésis à base d'ALI, pertes par conduction et par commutation du transistor, modélisation thermique (résistances thermiques, schéma électrique équivalent).
- **Partie III — Contrôle du correcteur par Intelligence Artificielle** (Q24–Q42) : installation domestique, perceptron multicouche 4–4–4–1, fonction sigmoïde, inférence matricielle, rétropropagation du gradient, apprentissage supervisé (données d'entraînement et de test).

Tension réseau modélisée par $v(t) = \hat V \cos(2\pi f t)$ avec $\hat V = \sqrt{2}\times 230 \simeq 325$ V et $f = 50$ Hz ($T = 20$ ms).

## Partie I — Redresseur à capacité en tête

**I.1 — Présentation du montage.** Pont de Graetz à quatre diodes idéales (figure 1) ; charge = résistor R, puis résistor R en parallèle du condensateur C.

### Q1
#### Solution
Si $v(t) > 0$ : D1 et D4 passantes, D2 et D3 bloquées, donc $u_{ch} = v$. Si $v(t) < 0$ : D2 et D3 passantes, D1 et D4 bloquées, donc $u_{ch} = -v$. D'où :

$$\boxed{u_{ch}(t) = |v(t)| = \hat V\,|\cos(2\pi f t)|}$$

Allure : sinusoïde **redressée double alternance**, de période $T/2 = 10$ ms, comprise entre 0 et $\hat V \simeq 325$ V, de valeur moyenne $\langle u_{ch}\rangle = \frac{2\hat V}{\pi} \approx 207$ V.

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

### Q2
#### Solution
Entre deux rechargements par le pont (intervalle de durée voisine de $T/2$), le condensateur se décharge dans R avec la constante de temps $\tau = RC$. La tension est quasi constante si la décharge est négligeable pendant $T/2$ :

$$\boxed{RC \gg \frac{T}{2}} \qquad \text{(soit } C \gg \frac{T}{2R}\text{)}$$

car alors $\frac{\Delta U_{ch}}{U_{ch}} \approx \frac{T}{2RC} \ll 1$.

**I.2 — Spectre du courant de ligne.**

### Q3
#### Solution
Programme complété (fréquence d'échantillonnage $F_e = 50$ kHz, facteur $2/N$ de l'annexe 2, fréquences des raies $n F_e/N$) :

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

### Q4
#### Solution
La hauteur de la raie à la fréquence $nf=50n$ Hz donne $\hat I_n$. On lit approximativement sur la figure 3 les valeurs suivantes.

$$
\begin{array}{c|rrrrrrr}
n & 1 & 3 & 5 & 7 & 9 & 11 & 13\\
nf\;(\mathrm{Hz}) & 50 & 150 & 250 & 350 & 450 & 550 & 650\\
\hat I_n\;(\mathrm{A}) & 3{,}0 & 1{,}3 & 0{,}55 & 0{,}42 & 0{,}30 & 0{,}11 & 0{,}11
\end{array}
$$

**Les harmoniques pairs sont nuls** ($\hat I_n = 0$ pour $n$ pair) : ils sont absents du spectre.

### Q5
#### Solution
La symétrie de glissement $i(t) = -i(t - T/2)$, soit $i(t + T/2) = -i(t)$, s'écrit sur le D.S.F. $i(t) = \sum_{n\geq 1} \hat I_n \cos(2\pi n f t + \varphi_n)$ :

$$i(t+T/2) = \sum_{n\geq1} \hat I_n \cos(2\pi n f t + \varphi_n + n\pi) = \sum_{n\geq1} (-1)^n \hat I_n \cos(2\pi n f t + \varphi_n)$$

Par orthogonalité des harmoniques de rangs différents, l'égalité $i(t+T/2) = -i(t)$ impose $(-1)^n = -1$ pour tout $n$ tel que $\hat I_n \neq 0$, donc :

$$\boxed{\hat I_n = 0 \text{ pour tout } n \text{ pair}}$$

**I.3 — Puissance moyenne fournie par le réseau.**

### Q6
#### Solution
Par définition, $P = \langle v(t)\, i(t)\rangle$. En injectant le D.S.F. de $i(t)$ et en utilisant l'orthogonalité des cosinus de fréquences différentes (annexe 1) :

$$P = \hat V \sum_{n\geq1} \hat I_n \langle \cos(2\pi f t)\cos(2\pi n f t + \varphi_n)\rangle$$

Seul le terme $n = 1$ est non nul, avec $\langle \cos(2\pi f t)\cos(2\pi f t+\varphi_1)\rangle = \frac{1}{2}\cos\varphi_1$ :

$$\boxed{P = \frac{\hat V \hat I_1}{2}\cos\varphi_1}$$

**Seule la composante fondamentale du courant contribue à la puissance active.** Pour chaque harmonique de rang $n\geq 2$, le produit de sa composante de courant par $v(t)$ a une moyenne nulle. Ces harmoniques augmentent cependant les pertes en ligne (Q10).

### Q7
#### Solution
Avec $\varphi_1=0$ et $\hat I_1\simeq 3{,}0$ A d'après la Q4, on obtient

$$\boxed{P = \frac{\hat V \hat I_1}{2} \simeq \frac{325 \times 3{,}0}{2}\,\mathrm{W} \simeq 4{,}9\times 10^2\,\mathrm{W}}$$

**I.4 — Modélisation du réseau.**

### Q8
#### Solution
La loi des mailles du modèle de la figure 4 donne

$$e(t) = v(t) + r\,i(t) + \lambda\,\frac{di}{dt}.$$

On relève la tension **à vide**, le pont de Graetz étant déconnecté. Le courant est alors nul en permanence, donc les deux chutes de tension internes s'annulent. L'oscilloscope numérique, muni d'une sonde différentielle adaptée à la tension du réseau, enregistre ainsi $\boxed{v_{\text{à vide}}(t)=e(t)}$.

### Q9
#### Solution
Les impulsions de $e-v$ et de $i$ sur la figure 5 ont sensiblement la même forme et leurs crêtes sont presque simultanées. Une contribution importante de $\lambda\,di/dt$ produirait des écarts surtout sur les fronts, de signes opposés à la montée et à la descente. En première approximation, on peut donc prendre **$\lambda\simeq 0$** et écrire $e-v\simeq ri$.

Vers $t=18{,}8$ ms, on lit environ $21$ V sur l'axe de gauche et $5{,}7$ A sur celui de droite. On en déduit

$$\boxed{r \simeq \frac{e-v}{i} \simeq \frac{21}{5{,}7}\,\Omega \simeq 3{,}7\,\Omega}$$

**I.5 — Pertes en ligne.**

### Q10
#### Solution
La puissance moyenne fournie par la source $e(t)$ vaut $\langle e\, i\rangle$, d'où :

$$
\begin{aligned}
P_{pertes} &= \langle e\,i\rangle-P\\
&= \left\langle \left(v+ri+\lambda\,\frac{di}{dt}\right)i\right\rangle-P\\
&= r\langle i^2\rangle+\lambda\left\langle\frac{d(i^2/2)}{dt}\right\rangle.
\end{aligned}
$$

Le second terme est nul en régime périodique, et $\langle v i\rangle = P$. Avec Parseval ($\langle i^2\rangle = \sum_{n\geq1} \hat I_n^2/2$, pas de composante continue) :

$$\boxed{P_{pertes} = r\,\langle i^2\rangle = \frac{r}{2}\sum_{n\geq1} \hat I_n^2}$$

En sommant les carrés des sept amplitudes lues à la Q4, on trouve environ $11{,}3\,\mathrm{A}^2$. Les autres raies étant négligées, la résistance estimée à la Q9 donne bien

$$P_{pertes}\simeq \frac{3{,}7}{2}\times 11{,}3\,\mathrm{W}\simeq 21\,\mathrm{W}.$$

### Q11
#### Solution
Pour une puissance moyenne $P$ fixée, seul le fondamental du courant contribue : $P = \frac{\hat V \hat I_1}{2}\cos\varphi_1$. Ainsi $\hat I_1\geq 2P/\hat V$, avec égalité pour $\varphi_1=0$.

La valeur efficace au carré, $\langle i^2\rangle = \sum_n \hat I_n^2/2$, augmente avec tous les harmoniques. Les pertes en ligne étant $P_{pertes} = r\langle i^2\rangle$, un courant **sinusoïdal en phase** (un seul terme dans la somme, $\varphi_1 = 0$) minimise $\langle i^2\rangle$ à $P$ égale, donc minimise les pertes en ligne.

Si le courant était sinusoïdal en phase avec $v$, d'amplitude $\hat I = 2P/\hat V$ (car $P = \hat V\hat I/2$), les pertes deviendraient :

$$P_{pertes,sin} = \frac{r\hat I^2}{2} = \frac{2rP^2}{\hat V^2}.$$

Avec $\varphi_1=0$ comme à la Q7, le courant sinusoïdal a pour amplitude $\hat I=\hat I_1\simeq 3{,}0$ A. Les pertes tombent à environ $16{,}7$ W. En utilisant les mêmes lectures pour les deux courants, la réduction relative vaut

$$
\boxed{\frac{P_{pertes}-P_{pertes,sin}}{P_{pertes}}
= 1-\frac{\hat I_1^2}{\sum_{n\geq 1}\hat I_n^2}
\simeq 1-\frac{9}{11{,}3}\simeq 20\,\%}
$$

## Partie II — Correcteur de facteur de puissance

**II.1 — Hacheur survolteur** (figure 6) : source de tension constante $U_0$, bobine L, transistor Tr commandé à la période $T_H$ (fermé sur $[0,\alpha T_H[$, ouvert sur $[\alpha T_H, T_H]$), diode D, charge de tension constante $U_{ch} > U_0$. Régime de conduction continue : $I_{min} \leq i_L \leq I_{max}$.

### Q12
#### Solution
Pour $t \in [0, \alpha T_H[$ : Tr fermé, donc $u_{Tr} = 0$. Maille d'entrée : $U_0 = u_L + u_{Tr}$, d'où :

$$u_L(t) = U_0$$

La diode est soumise à $u_D = u_{Tr} - U_{ch} = -U_{ch} < 0$ : elle est **bloquée** ($i_D = 0$) — sinon, si elle était passante, on aurait $u_D = 0$ donc $u_{Tr} = U_{ch} > 0$, contradictoire avec Tr fermé. Au point commun à la bobine, au transistor et à la diode, la loi des nœuds donne $i_L = i_{Tr} + i_D$. On obtient ainsi

$$
\begin{aligned}
i_{Tr}(t) &= i_L(t)\\
i_D(t) &= 0\\
u_D(t) &= -U_{ch}
\end{aligned}
$$

et la bobine impose $L\frac{di_L}{dt} = u_L = U_0 > 0$ :

$$\boxed{i_L(t) = I_{min} + \frac{U_0}{L}\, t \ \text{(croissance linéaire)}}$$

### Q13
#### Solution
Pour $t \in [\alpha T_H, T_H]$ : Tr ouvert, donc $i_{Tr} = 0$. La conduction continue ($i_L(\alpha T_H) = I_{max} > 0$) impose $i_D = i_L > 0$ : la diode est **passante** ($u_D = 0$) — si elle était bloquée, on aurait $i_L = i_{Tr} + i_D = 0$, impossible.

Alors $u_{Tr} = U_{ch}$ et :

$$
\begin{aligned}
u_L(t) &= U_0 - U_{ch} < 0\\
u_D(t) &= 0\\
i_{Tr}(t) &= 0\\
i_D(t) &= i_L(t)
\end{aligned}
$$

$$\boxed{i_L(t) = I_{max} + \frac{U_0 - U_{ch}}{L}\,(t - \alpha T_H) \ \text{(décroissance linéaire)}}$$

### Q14
#### Solution
Allures sur une période $T_H$, avec $\alpha=1/2$ pour le tracé.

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
#### Solution
En régime établi périodique, la valeur moyenne de $u_L$ est nulle (sinon $i_L$ divergerait) :

$$\alpha\, U_0 + (1-\alpha)(U_0 - U_{ch}) = 0$$

$$\boxed{U_{ch} = \frac{U_0}{1-\alpha}}$$

### Q16
#### Solution
L'ondulation vaut, d'après Q12, $\Delta I = I_{max} - I_{min} = \frac{U_0}{L}\,\alpha\, T_H$, donc :

$$L = \frac{U_0\, \alpha\, T_H}{\Delta I} = \frac{80 \times 0{,}50 \times 1{,}0\times10^{-3}}{0{,}50}$$

$$\boxed{L = 8{,}0\times10^{-2}\ \text{H} = 80\ \text{mH}}$$

**II.2 — Principe du correcteur et commande du transistor.** On remplace $U_0$ par le réseau + pont de Graetz (figure 7) ; on veut $i_L(t) \approx i_{L,cons}(t) = |\hat I \cos(2\pi f t)|$, avec $v_{iL,cons} = k\, i_{L,cons}$ et $v_{iL,mes} = k\, i_L$ ($k = 1{,}0$ V·A⁻¹).

Loi de commande à hystérésis de paramètre $\Delta > 0$ ; $u_c = -V_{sat}$ → Tr passant, $u_c = +V_{sat}$ → Tr bloqué.

### Q17
#### Solution
Le soustracteur du bas de la figure 8 reçoit $e_1=v_{iL,cons}$ et $e_2=v_{iL,mes}$. Sa sortie $\varepsilon=e_2-e_1$ alimente le **comparateur à hystérésis non inverseur** du haut.

L'entrée inverseuse est à la masse. L'entrée non inverseuse est reliée à $\varepsilon$ par $R_1$ et à la sortie $u_c$ par $R_2$. Au basculement, son potentiel passe par zéro. La loi des nœuds donne alors

$$\frac{\varepsilon}{R_1}+\frac{u_c}{R_2}=0.$$

En partant de $u_c=-V_{sat}$, la sortie bascule à $+V_{sat}$ quand $\varepsilon$ franchit $+\Delta$ en montant, ce qui bloque le transistor. En sens inverse, le franchissement de $-\Delta$ le rend passant. Entre les seuils, l'état est conservé, avec

$$\boxed{\Delta=\frac{R_1}{R_2}V_{sat}}$$

**II.3 — Mise en œuvre.**

### Q18
#### Solution
Sur la figure 9, le courant de ligne $i(t)$ change de signe avec $v(t)$. Il oscille autour d'une sinusoïde de 50 Hz, sensiblement en phase avec la tension. C'est le courant $i_L$ du côté redressé qui suit la valeur absolue de cette sinusoïde.

Les commutations maintiennent $i_L$ autour de sa consigne dans une bande de demi-largeur $\Delta/k$. Vers $20$ ms, la consigne varie peu et l'axe de droite donne un creux voisin de $2{,}3$ A et un sommet proche de $3{,}8$ A. Avec $k=1{,}0\,\mathrm{V/A}$, on estime

$$\boxed{\Delta_1 \simeq k\,\frac{3{,}8-2{,}3}{2}\,\mathrm{A}\simeq 0{,}75\,\mathrm{V}}$$

De la figure 9 à la figure 11, la bande se resserre : **le paramètre $\Delta$ diminue** (suivi plus fin de la consigne, au prix de commutations plus fréquentes).

### Q19
#### Solution
**Basses fréquences.** La raie à 50 Hz domine et reste voisine de l'amplitude de consigne quand $\Delta$ diminue. Les éventuels harmoniques de bas rang restent faibles devant le fondamental.

**Hautes fréquences.** Les oscillations dues aux commutations se superposent au fondamental. De la figure 9 à la figure 11, elles sont plus rapides et de plus faible amplitude, car leur excursion est de l'ordre de $2\Delta/k$. Le contenu spectral correspondant se déplace donc vers des fréquences plus élevées et son amplitude globale diminue.

### Q20
#### Solution
La **vitesse limite de balayage** $S$ de l'ALI borne la variation de sa tension de sortie par unité de temps. Pour passer d'une saturation à l'autre, le comparateur met au moins $2V_{sat}/S$. Quand $\Delta$ diminue, les commutations se rapprochent et l'ALI finit par ne plus pouvoir suivre.

**II.4 — Dissipation thermique dans le transistor.** Le transistor commute $K$ fois par période $T$, fréquence moyenne $f_{cm} = K/T$, fonction décroissante de $\Delta$ (figure 12).

Pertes par conduction $P_{cond}$ (fonction du courant efficace) et par commutation $P_{com} = E_{on/off}\, f_{cm}$ (énergie $E_{on/off}$ à chaque commutation).

Régression affine : $T_{dis} = a f_{cm} + b$ avec $a = 5{,}5$ °C·kHz⁻¹ et $b = 40$ °C ; précision ±1 °C.

Données : $T_{air} = 20$ °C, $R_{th,Tr-dis} = 1{,}0$ SI, $R_{th,dis-air} = 4{,}0$ SI.

### Q21
#### Solution
**Oui.** Les points de la figure 13 sont alignés à la précision de mesure près (±1 °C), ce qui est cohérent avec le modèle affine proposé ; de plus, la modélisation thermique de la Q22 montre a priori que $T_{dis}$ est affine de la puissance dissipée, donc de $f_{cm}$ (les pertes sont $P_{cond} + E_{on/off} f_{cm}$).

### Q22
#### Solution
Schéma électrique équivalent (régime permanent) : une **source de courant** égale aux pertes totales $P_{cond} + E_{on/off}\, f_{cm}$ injectée au nœud « jonction » à la température $T_{Tr}$, relié à la surface du dissipateur ($T_{dis}$) par $R_{th,Tr-dis}$, elle-même reliée à l'air ambiant ($T_{air}$) par $R_{th,dis-air}$ :

```text
       T_Tr                 T_dis                 T_air
        ●───[Rth,Tr-dis]──────●───[Rth,dis-air]─────●
        │                                           │
       (↑)  Pcond + Eon/off × fcm                   │
        └───────────────────────────────────────────┘
```

En régime permanent, le flux thermique traverse les deux résistances en série ; la surface du dissipateur vaut :

$$T_{dis} = T_{air} + R_{th,dis-air}\,(P_{cond} + E_{on/off}\, f_{cm})$$

Par identification avec $T_{dis} = a f_{cm} + b$ :

$$\boxed{a = R_{th,dis-air}\,E_{on/off}}$$

$$\boxed{b = T_{air} + R_{th,dis-air}\,P_{cond}}$$

($R_{th,Tr-dis}$ n'intervient que dans la température de jonction $T_{Tr} = T_{dis} + R_{th,Tr-dis}\,(P_{cond}+E_{on/off}f_{cm})$, pas dans $T_{dis}$.)

### Q23
#### Solution
Conversion : $a = 5{,}5$ °C/kHz $= 5{,}5\times10^{-3}$ °C/Hz. D'après Q22 :

$$
\begin{aligned}
E_{on/off} &= \frac{a}{R_{th,dis-air}}\\
 &= \frac{5{,}5\times10^{-3}}{4{,}0}\\
 &= 1{,}375\times10^{-3}\ \text{J}
\end{aligned}
$$

$$\boxed{E_{on/off} \approx 1{,}4\ \text{mJ} \text{ par commutation}}$$

$$P_{cond} = \frac{b - T_{air}}{R_{th,dis-air}} = \frac{40 - 20}{4{,}0}$$

$$\boxed{P_{cond} = 5{,}0\ \text{W}}$$

## Partie III — Contrôle du correcteur de facteur de puissance par Intelligence Artificielle

**III.1 — Présentation du problème.** Installation d'un studio (box Internet-télévision, éclairage, radiateur, chauffe-eau) derrière le correcteur (figure 14) ; chaque élément a 3 modes de fonctionnement $x_i \in \{0,1,2\}$ (tableau 2). On cherche le réglage $\Delta_{opt}$ qui minimise les pertes totales (pertes en ligne + pertes dans Tr) ; $\Delta_{opt} = -1$ signifie « désactiver le correcteur » (tableau 3, 14 combinaisons évaluées empiriquement).

### Q24
#### Solution
Les éléments sont câblés **en dérivation** (en parallèle) : chaque appareil doit recevoir la tension nominale du réseau (230 V) ; en série, les tensions se partageraient et l'arrêt (ou la panne) d'un seul appareil couperait tout le circuit.

### Q25
#### Solution
Un récepteur purement résistif ($i = v/R$) absorbe un courant **sinusoïdal, de même fréquence 50 Hz, et en phase avec la tension** $v(t)$ :

$$\boxed{i(t) = \frac{\hat V}{R}\cos(2\pi f t)}$$

### Q26
#### Solution
Ordres de grandeur usuels pour un studio : radiateur électrique $\approx 1$ à $2$ kW (1000–2000 W) ; chauffe-eau $\approx 2$ à $3$ kW (2000–3000 W).

### Q27
#### Solution
Chaque élément a 3 modes, il y a 4 éléments :

$$\boxed{3^4 = 81 \text{ combinaisons possibles}}$$

### Q28
#### Solution
Si $x_1 = 0$ et $x_2 = 0$, la box et l'éclairage sont éteints : il ne reste que le radiateur et le chauffe-eau, qui sont **purement résistifs**. Le courant de ligne est alors déjà sinusoïdal et en phase avec $v(t)$, donc les pertes en ligne sont déjà à leur minimum ; activer le correcteur n'apporterait **aucun gain** sur les pertes en ligne, mais ajouterait les pertes dissipées dans le transistor Tr ($P_{cond}$ et pertes de commutation). Il est donc préférable de connecter l'installation directement au réseau :

$$\boxed{\Delta_{opt} = -1 \text{ (correcteur désactivé)}}$$

### Q29
#### Solution
Pour $(2,2,2,2)$, le radiateur et le chauffe-eau absorbent ensemble plusieurs kilowatts, contre $200+100=300$ W pour la box et l'éclairage (tableau 2). Les charges résistives dominent donc et le gain **relatif** sur les pertes en ligne est faible.

La correction ne peut économiser que les pertes dues à la déformation et au déphasage du courant. Le correcteur doit traiter la puissance de toute l'installation. Le courant efficace dans le transistor augmente, ce qui accroît ses pertes de conduction. Le choix empirique **$\Delta_{opt}=-1$** du tableau 3 indique que les pertes du correcteur l'emportent ici sur l'économie réalisable.

**III.2 — Contrôle du paramètre $\Delta$ avec un réseau de neurones.** Le tableau 3 fournit des paires entrée/sortie $(X_\ell, t_\ell)$ avec $X_\ell = (x_1,x_2,x_3,x_4)$ et $t_\ell = \Delta_{opt}$ ; $N = 9$ données d'entraînement, 5 données de test.

### Q30
#### Solution
Les appareils transmettent leur mode $x_i$ au contrôleur par une liaison de communication courte portée : par exemple **Wi-Fi, Bluetooth ou Zigbee** (liaison domotique sans fil), ou **CPL (courant porteur en ligne)** sur le câblage 230 V existant. Aucun détail technique n'étant exigé, toute proposition de protocole de communication entre objets connectés convient.

### Q31
#### Solution
**Avantages** : le réseau de neurones apprend la relation $(x_1,\dots,x_4) \mapsto \Delta_{opt}$ directement à partir des données, sans modèle physique a priori ; une fois entraîné, l'inférence est très rapide (calcul matriciel), donc utilisable en temps réel ; il peut généraliser à des combinaisons non vues en entraînement.
**Inconvénients** : c'est une « boîte noire » (résultat non interprétable physiquement) ; il lui faut des données d'entraînement fiables et assez nombreuses (ici seulement 9 sur 81 combinaisons) ; l'entraînement est itératif, coûteux, avec risque de convergence vers un minimum local et réglage empirique du taux d'apprentissage ; risque de surapprentissage ; les prédictions sont approchées, comme le montre le cas de la box seule en veille (tableau 5).

### Q32
#### Solution
**Oui**, l'apprentissage supervisé est pertinent : le tableau 3 fournit exactement des paires (entrée $X_\ell$, cible $t_\ell = \Delta_{opt}$ connue) ; le réseau est entraîné à minimiser l'erreur quadratique $(t_\ell - \Delta_\ell)^2$ entre sa sortie et la cible — c'est le cadre classique de la **régression supervisée**. (Ce n'est ni du non-supervisé — les cibles sont connues — ni du renforcement.)

**III.3 — Définition du perceptron.** Réseau 4–4–4–1 (figure 16) : entrée $X = (x_1,x_2,x_3,x_4)^T$, deux couches cachées de 4 neurones, sortie $\Delta$ (1 neurone).

Notations : $w_{ij}$ poids entrée $j$ → neurone $i$, $b_i$ biais.

La fonction d'activation est la sigmoïde $f(x) = \frac{1}{1+e^{-x}}$, appliquée à $\sum_j w_{ij}x_j + b_i$.

### Q33
#### Solution
$$f'(x) = \frac{e^{-x}}{(1+e^{-x})^2} = f(x)\,(1 - f(x))$$

```python
def f_prime(x):
    return f(x) * (1 - f(x))
```

(`f` étant vectorisée par `np.exp`, `x` peut être un tableau numpy.)

**III.4 — Phase d'inférence.**

### Q34
#### Solution
La couche 2 (4 neurones) reçoit la couche 1 (4 neurones) ; la couche de sortie (1 neurone) reçoit la couche 2 (4 neurones) :

$$\boxed{W_2 : 4\times 4, \qquad W_3 : 1\times 4, \qquad B_2 : 4\times 1, \qquad b_3 : 1\times 1 \ \text{(scalaire)}}$$

Le biais scalaire du dernier neurone s'ajoute **après** le produit par $W_3$, conformément à la figure 17. Il faut donc rectifier les parenthèses de la formule de la page 18 et lire

$$\Delta=f\!\left(W_3 f\!\left(W_2 f(W_1X+B_1)+B_2\right)+b_3\right).$$

### Q35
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
#### Solution
```python
def inference_couche(X, W, B):
    Y = np.dot(W, X) + B
    A = f(Y)
    return A
```

### Q37
#### Solution
$B = 0$, donc $Y = WX$ ; avec $X = (0, 1, 0, 0)^T$ (seule $x_2 = 1$) :

$$Y = WX = \begin{pmatrix} 0{,}2 \\ -0{,}3 \\ 0{,}3 \\ -0{,}75 \end{pmatrix}$$

(chaque $y_i$ est le produit de la ligne $i$ de $W$ par $X$, par ex. $y_1 = 0{,}3\times0 + 0{,}2\times1 + 0{,}25\times0 - 0{,}04\times0 = 0{,}2$). Puis $A = f(Y)$ élément par élément :

$$
\begin{aligned}
a_1 &= \frac{1}{1+e^{-0{,}2}} \approx 0{,}550\\
a_2 &= \frac{1}{1+e^{0{,}3}} \approx 0{,}426\\
a_3 &= \frac{1}{1+e^{-0{,}3}} \approx 0{,}574\\
a_4 &= \frac{1}{1+e^{0{,}75}} \approx 0{,}321
\end{aligned}
$$

$$\boxed{A = f(Y) \approx \begin{pmatrix} 0{,}550 \\ 0{,}426 \\ 0{,}574 \\ 0{,}321 \end{pmatrix}}$$

**III.5 — Rétropropagation.** Pour une couche $A = f(WX+B) = f(Y)$ et un coût $L$, mises à jour $W \leftarrow W - \alpha\frac{\partial L}{\partial W}$, $B \leftarrow B - \alpha\frac{\partial L}{\partial B}$ (descente de gradient, taux $\alpha$).

### Q38
#### Solution
Pour $k\ne i$, la sortie $a_k$ ne dépend pas de $w_{ij}$. Seul le terme d'indice $i$ subsiste donc dans la somme de la règle de la chaîne donnée page 20. Comme $\partial y_i/\partial w_{ij}=x_j$, on a $\partial a_i/\partial w_{ij}=f'(y_i)x_j$, d'où

$$\boxed{\frac{\partial L}{\partial w_{ij}} = \frac{\partial L}{\partial a_i}\, f'(y_i)\, x_j}$$

### Q39
#### Solution
En notant $\odot$ le produit terme à terme, la relation matricielle s'écrit :

$$\boxed{\frac{\partial L}{\partial W} = \left(\frac{\partial L}{\partial A} \odot f'(Y)\right) X^{T}}$$

On remplace ensuite $Y$ par $WX+B$. Pour le biais, $\partial y_i/\partial b_i=1$ et les autres neurones sont indépendants de $b_i$, donc

$$\boxed{\frac{\partial L}{\partial W} = \left(\frac{\partial L}{\partial A} \odot f'(WX+B)\right) X^{T}}$$

$$\boxed{\frac{\partial L}{\partial B} = \frac{\partial L}{\partial A} \odot f'(WX+B)}$$

### Q40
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

**III.6 — Analyse des résultats.** Coût total $L_{tot} = \frac{1}{N}\sum_{\ell=1}^{N} (t_\ell - \Delta_\ell)^2$ ; figure 19 : évolution sur 100 itérations. Tableau 5 : 9 données d'entraînement + 5 données de test, avec les valeurs $\Delta$ calculées par le réseau.

### Q41
#### Solution
La figure 19 montre un coût déjà proche de zéro après une quinzaine d'itérations sur les 100 effectuées. Sur les neuf exemples d'entraînement du tableau 5, l'écart absolu maximal vaut $0{,}039$.

Sur les cinq exemples de test, les écarts absolus dans l'ordre du tableau sont respectivement $0{,}081$, $0{,}023$, $0{,}022$, $0{,}205$ et $0{,}008$. Si l'on interprète une sortie négative comme une désactivation, les cinq décisions sont correctes.

Pour $(2,2,1,0)$, la prédiction de $0{,}412$ V est proche des $0{,}42$ V attendus.

Pour $(1,0,0,0)$, le réseau propose seulement $0{,}015$ V au lieu de $0{,}22$ V, soit environ $93\,\%$ d'erreur. **Le réglage optimal n'est donc pas prédit de façon fiable dans tous les cas.**

**Incohérence de l'énoncé.** La sigmoïde de sortie impose $0<\Delta<1$. Elle ne peut produire les valeurs négatives du tableau 5. Pour chacune des six cibles d'entraînement égales à $-1$, l'erreur quadratique serait supérieure à 1, d'où $L_{tot}>6/9$, en contradiction avec la figure 19. Il faudrait par exemple un décodage de la sortie ou une autre activation finale. Le sujet ne précise pas comment ces valeurs ont été obtenues.

### Q42
#### Solution
Des deux options, **seules des itérations supplémentaires peuvent modifier les poids et les biais**. Le plateau de la figure 19 laisse toutefois espérer peu de gain, avec un risque de surapprentissage. Ajouter des données de **test** permet de mieux évaluer la généralisation sans modifier le modèle.

Pour améliorer les prédictions, il faudrait d'abord rendre la sortie compatible avec le code de désactivation (Q41), puis enrichir les **données d'entraînement**, qui couvrent seulement 9 des 81 combinaisons.

## Bilan

- **Partie I (redresseur à capacité en tête)** : pont de Graetz → $u_{ch} = |v|$, période $T/2$ ; condensateur de filtrage si $RC \gg T/2$ ; spectre par FFT (`np.fft.rfft`, facteur $2/N$, fréquences $nF_e/N$) ; symétrie de glissement $i(t+T/2) = -i(t)$ → harmoniques pairs nuls.
  La puissance moyenne vaut $P = \frac{\hat V \hat I_1}{2}\cos\varphi_1$ (seul le fondamental contribue).
  Les pertes en ligne valent $P_{pertes} = r\langle i^2\rangle = \frac{r}{2}\sum \hat I_n^2$ et sont minimisées par un courant sinusoïdal en phase.
- **Partie II (correcteur de facteur de puissance)** : hacheur survolteur en conduction continue → $U_{ch} = U_0/(1-\alpha)$, $\Delta I = U_0\alpha T_H/L$ ($L = 80$ mH) ; commande par hystérésis (soustracteur + Schmitt non inverseur, $\Delta = V_{sat}R_1/R_2$) ; compromis $\Delta$ petit → meilleur facteur de puissance mais $f_{cm}$ grand.
  Modèle thermique du dissipateur $T_{dis} = a f_{cm} + b$ avec $a = R_{th,dis-air}E_{on/off}$, $b = T_{air} + R_{th,dis-air}P_{cond}$ → $E_{on/off} \approx 1{,}4$ mJ, $P_{cond} = 5{,}0$ W.
- **Partie III (réseau de neurones)** : perceptron 4–4–4–1, sigmoïde $f'(x) = f(x)(1-f(x))$, inférence $A = f(WX+B)$, rétropropagation $\frac{\partial L}{\partial W} = (\frac{\partial L}{\partial A}\odot f'(Y))X^T$, $\frac{\partial L}{\partial X} = W^T(\frac{\partial L}{\partial A}\odot f'(Y))$ ; apprentissage supervisé pertinent (paires entrée/cible connues), 9 données d'entraînement + 5 de test, coût quadratique décroissant (plateau atteint) ; la généralisation reste à vérifier sur davantage de cas et le codage de la sortie doit permettre la désactivation.
