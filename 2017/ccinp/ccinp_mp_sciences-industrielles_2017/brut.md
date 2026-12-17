# CCINP MP — Sciences industrielles 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2017 (jeudi 4 mai, 14 h–18 h, durée 4 h, calculatrices autorisées ; 20 pages dont 16 pages d'énoncé et 4 pages de documents réponses). Le sujet porte sur le **Discovery IGS 730**, premier système mobile d'imagerie interventionnelle développé par GE Healthcare : une base motorisée **AGV** (véhicule à guidage automatique, deux roues motrices orientables et deux doubles roues folles) transporte un arceau d'imagerie. Le point **isocentre $I_C$** (intersection de l'axe optique et de l'axe de la liaison pivot) doit rester fixe par rapport au patient pendant les pivotements du système autour d'un axe vertical.

Les **31 questions** portent sur les trois sous-parties de la partie 2 et sur la partie 3.

- **Partie 2.1 (Q1–Q3)** : modélisation géométrique et cinématique de l'AGV en pivotement — roulement sans glissement, orientation $\beta$ de la roue motrice, précision de positionnement de l'axe de rotation (exigence Id 1.1.2.1) ;
- **Partie 2.2 (Q4–Q17)** : asservissement en vitesse d'un moteur de propulsion de l'AGV — moteur à courant continu équivalent, transformées de Laplace, schéma-bloc, FTBO/FTBF du second ordre, diagramme de Bode, marge de phase, correcteur PI (exigences Id 1.1.3) ;
- **Partie 2.3 (Q18–Q24)** : localisation de l'AGV dans la salle — odométrie, matrice de variance-covariance et jacobienne, prédiction des mesures laser, recherche du plus proche voisin, vecteur innovation (Python ou Scilab, annexe p. 16) ;
- **Partie 3 (Q25–Q31)** : sécurité lors d'un freinage d'urgence en translation — théorème de la résultante dynamique et théorème du moment dynamique, conditions de non-basculement et de non-glissement (facteur d'adhérence µ), synthèse (exigence Id 1.2.1.1).

## Partie 2.1 — Modélisation géométrique et cinématique de l'AGV

### Q1
#### Solution
Roulement sans glissement au point de contact $I_D$ : $\vec{V}(I_D, \text{roue}/R_0) = \vec{0}$. Par composition des vitesses :

$$\vec{V}(I_D, \text{roue}/R_0) = \vec{V}(I_D, \text{roue}/\text{cadre}) + \vec{V}(I_D, \text{cadre}/R_0) = \vec{0}$$

La base de la roue et celle du pivot ont $\vec{y_P}$ en commun. La figure 7 et la définition de $\theta_D$ imposent donc l'axe $(A,\vec{y_P})$ pour la rotation propre de la roue. La mention de $\vec{x}_{R_D}$ comme axe de rotation page 6 est une coquille.

Le point $A$ est commun à la roue et au cadre. Avec $\overrightarrow{AI_D} = -r\,\vec{z_0}$, la composante $\dot{\beta}\,\vec{z_0}$ de $\vec{\omega}(\text{roue}/\text{cadre})$ a un produit vectoriel nul avec $\overrightarrow{AI_D}$. Seule la rotation propre intervient.

$$\vec{V}(I_D, \text{roue}/\text{cadre}) = \dot{\theta}_D\,\vec{y_P} \wedge \overrightarrow{AI_D} = -r\,\dot{\theta}_D\,\vec{x_P}$$

Le cadre tourne autour de $(I, \vec{z_0})$, donc $\vec{V}(I_D, \text{cadre}/R_0) = \vec{V}(A, \text{cadre}/R_0) + \dot{\psi}\,\vec{z_0} \wedge \overrightarrow{AI_D} = \vec{V}(A, \text{cadre}/R_0)$. Il vient :

$$\boxed{\vec{V}(\text{cadre}/R_0)(A) = r\,\dot{\theta}_D\,\vec{x_P}}$$

soit, dans la base $R_P = (\vec{x_P}, \vec{y_P}, \vec{z_0})$ :

$$\begin{pmatrix} r\,\dot{\theta}_D \\ 0 \\ 0 \end{pmatrix}_{R_P}$$

### Q2
#### Solution
En vue de dessus, la figure 7 donne $\overrightarrow{I_CA} = \frac{e}{2}\vec{x_C} + a\vec{y_C}$. Pour $\Delta y = 0$, $I$ et $I_C$ coïncident en projection. D'après Q1, en mouvement, la condition imposée devient $\overrightarrow{I_CA}\cdot\vec{x_P} = 0$.

En projetant sur $\vec{x_P} = \cos\beta\,\vec{x_C} + \sin\beta\,\vec{y_C}$, on obtient

$$\frac{e}{2}\cos\beta + a\sin\beta = 0.$$

Sur la branche $-\pi/2 < \beta < 0$ de la figure 7,

$$\boxed{\beta_0 = -\arctan\!\left(\frac{e}{2a}\right) \approx -15{,}52^\circ}$$

avec $e/2 = 400\ \text{mm}$ et $a = 1\,440\ \text{mm}$.

### Q3
#### Solution
On compte $\Delta y$ positivement de $I_C$ vers $I$ selon $\vec{y_C}$.

Le centre instantané de rotation est $I$. C'est donc $\overrightarrow{IA}$ qui est orthogonal à la vitesse de $A$.

$$\overrightarrow{IA} = \frac{e}{2}\vec{x_C} + (a-\Delta y)\vec{y_C}$$

$$\frac{e}{2}\cos\beta + (a-\Delta y)\sin\beta = 0$$

Il vient $\Delta y = a + \frac{e}{2}\cot\beta$. En linéarisant autour de $\beta_0$ et en exprimant l'écart angulaire en radians,

$$\Delta y \approx -\frac{e}{2\sin^2\beta_0}\,\Delta\beta.$$

Comme $\sin^2\beta_0 = e^2/(4a^2+e^2)$, le coefficient vaut $-5\,584\ \text{mm/rad}$. Pour $\Delta\beta = \pm 10^{-3}\,^\circ$,

$$\boxed{\Delta y \approx \mp 5\,584\times\frac{\pi}{180\,000}\ \text{mm} \approx \mp 0{,}0975\ \text{mm}}$$

L'écart absolu reste inférieur aux $5\ \text{mm}$ admis par la figure 3. **L'exigence 1.1.2.1 est respectée.**

## Partie 2.2 — Asservissement en vitesse du mouvement de translation de l'AGV

### Q4
#### Solution
Transformées de Laplace (conditions initiales nulles) des équations (1) à (4) :

$$U(p) = (R + Lp)\,I(p) + E(p)$$

$$C_m(p) = K_c\,I(p)$$

$$E(p) = K_e\,\Omega_m(p)$$

$$C_m(p) - C_r(p) = J_{eq}\,p\,\Omega_m(p)$$

Dans le DR1, `Om` désigne $\Omega_m(p)$. Les deux sommateurs forment respectivement $U-E$ et $C_m-C_r$.

```text
                                                    Cr
                                                    |
                                                    v (-)
U --> (+) --> [1/(R+Lp)] --> I --> [Kc] --> Cm --> (+) --> [1/(Jeq p)] --> Om
       ^ (-)                                                               |
       |                                                                   |
       +--------------------------<-- E <-- [Ke] --------------------------+
```

### Q5
#### Solution
En poursuite ($C_r = 0$), la chaîne directe donne $\Omega_m = \dfrac{K_c}{J_{eq}p(R+Lp)}(U - K_e\Omega_m)$, d'où :

$$\begin{aligned}
H_1(p) &= \left.\frac{\Omega_m(p)}{U(p)}\right|_{C_r=0}\\
&= \frac{K_c}{J_{eq}p(R+Lp) + K_cK_e}\\
&= \frac{1/K_e}{1+\dfrac{RJ_{eq}}{K_cK_e}p+\dfrac{LJ_{eq}}{K_cK_e}p^2}.
\end{aligned}$$

En régulation ($U = 0$) : $\Omega_m = \dfrac{1}{J_{eq}p}\left(-\dfrac{K_cK_e}{R+Lp}\Omega_m - C_r\right)$, d'où :

$$\begin{aligned}
H_2(p) &= \left.\frac{\Omega_m(p)}{C_r(p)}\right|_{U=0}\\
&= -\frac{R+Lp}{J_{eq}p(R+Lp)+K_cK_e}.
\end{aligned}$$

La forme canonique s’obtient en divisant par $K_cK_e$ et en isolant le gain statique.

$$H_2(p) = -\frac{R}{K_cK_e}\,
\frac{1+\dfrac{L}{R}p}{1+\dfrac{RJ_{eq}}{K_cK_e}p+\dfrac{LJ_{eq}}{K_cK_e}p^2}$$

Par superposition (moteur linéaire) :

$$\boxed{\Omega_m(p) = H_1(p)\,U(p) + H_2(p)\,C_r(p)}$$

### Q6
#### Solution
Avec $R = 0{,}07\ \Omega$, $L = 0{,}15$ mH, $K_e = K_c = 0{,}113$, $J_{eq} = 5{,}3\times10^{-3}$ kg·m², on obtient en unités SI

$K_cK_e = 0{,}012769$, $RJ_{eq} = 3{,}71\times10^{-4}$, $LJ_{eq} = 7{,}95\times10^{-7}$. La forme factorisée donne $K = 1/K_e$ et :

$$\tau_1 + \tau_2 = \frac{RJ_{eq}}{K_cK_e} \approx 0{,}0291\ \text{s}$$

$$\tau_1\tau_2 = \frac{LJ_{eq}}{K_cK_e} \approx 6{,}23\times10^{-5}\ \text{s}^2$$

$$\boxed{\frac{\Omega_m(p)}{U(p)} = \frac{K}{(1+\tau_1p)(1+\tau_2p)}}$$

$K = 1/K_e \approx 8{,}85\ \text{rad}\cdot\text{s}^{-1}\cdot\text{V}^{-1}$. En posant $S=\tau_1+\tau_2$ et $P=\tau_1\tau_2$, les deux constantes sont les racines de $t^2-St+P=0$, soit $(S\pm\sqrt{S^2-4P})/2$.

$$\begin{aligned}
\tau_1 &\approx 0{,}0267\ \text{s} \approx 0{,}027\ \text{s} \\
\tau_2 &\approx 0{,}00233\ \text{s} \approx 0{,}0023\ \text{s}
\end{aligned}$$

(cohérent avec les valeurs $K_m = 8{,}85$, $\tau_1 = 0{,}027$ s, $\tau_2 = 0{,}0023$ s imposées ensuite).

### Q7
#### Solution
L'ensemble réducteur + roue transforme la vitesse moteur en vitesse de translation : $v = r\,k_1k_2\,\omega_m$, donc :

$$\boxed{K_R = r\,k_1 k_2 = \frac{0{,}115}{4 \times 28{,}9} \approx 9{,}95\times10^{-4}\ \text{m}\cdot\text{rad}^{-1}}$$

La condition « $v = v_c \Rightarrow \varepsilon = 0$ » s'écrit $U_c = U_m$, soit $K_{conv}v_c = K_{Vit}\,\omega_m$ avec $v_c = K_R\omega_m$, d'où :

$$\boxed{K_{conv} = \frac{K_{Vit}}{K_R} = \frac{1{,}4\times10^{-3}}{9{,}95\times10^{-4}} \approx 1{,}41\ \text{V}\cdot\text{s}\cdot\text{m}^{-1}}$$

### Q8
#### Solution
Schéma-bloc du DR2 (fonctions de transfert littérales, signes des sommateurs) :

```text
Vc --> [Kconv] --> Uc --> (+) --> eps --> [C(p)] --> [KA] --> U --> [Hm(p)] --> Om --> [KR] --> V
                           ^ (-)                                                |
                           |                                                    |
                           +-----------------<-- Um <-- [KVit] -----------------+
```

avec $H_m(p) = \dfrac{K_m}{(1+\tau_1p)(1+\tau_2p)}$, $K_A = 7{,}9$, $K_{Vit} = 1{,}4\times10^{-3}$ V/(rad/s), $K_R$ et $K_{conv}$ trouvés en Q7.

Le retour se fait sur $\Omega_m(p)$ (vitesse moteur), avec le signe $-$ au comparateur.

### Q9
#### Solution
Système non corrigé ($C(p) = 1$). La FTBF vaut $H(p) = \dfrac{K_{conv}K_AK_mK_R}{(1+\tau_1p)(1+\tau_2p) + K_AK_mK_{Vit}}$, soit sous forme canonique du second ordre :

$$H(p) = \frac{V(p)}{V_c(p)} = \frac{K}{1 + \dfrac{2\xi}{\omega_0}p + \dfrac{p^2}{\omega_0^2}}$$

avec, sachant que $K_{conv}K_R = K_{Vit}$ :

$$K = \frac{K_{conv}K_AK_mK_R}{1 + K_AK_mK_{Vit}} = \frac{K_AK_mK_{Vit}}{1 + K_AK_mK_{Vit}} \approx 0{,}0892$$

$$\omega_0 = \sqrt{\frac{1 + K_AK_mK_{Vit}}{\tau_1\tau_2}} \approx 133\ \text{rad/s}$$

$$\frac{2\xi}{\omega_0} = \frac{\tau_1 + \tau_2}{1 + K_AK_mK_{Vit}}$$

$$\boxed{\xi = \frac{\tau_1+\tau_2}{2\sqrt{\tau_1\tau_2(1+K_AK_mK_{Vit})}} \approx 1{,}77}$$

### Q10
#### Solution
La réponse de Q9 est monotone ($\xi>1$). Au temps $T_{r5\%}$, elle atteint $0{,}95\,V_{max}$. La pente moyenne depuis le départ au repos vaut donc $0{,}95\,V_{max}/T_{r5\%}$. En assimilant la montée à une rampe et en remplaçant $0{,}95$ par $1$, on obtient l'estimation demandée

$$\boxed{a_{max}\approx a_{\mathrm{est}}=\frac{V_{max}}{T_{r5\%}}}$$

Cette estimation ne garantit pas le respect d'une limite instantanée. Le maximum réel est celui de la pente $\mathrm{d}v/\mathrm{d}t$.

### Q11
#### Solution
Sur le DR3, la verticale d'abscisse $\xi \approx 1{,}77$ coupe la branche croissante à l'ordonnée $\omega_0 T_{r5\%}\approx 10$, lue par projection horizontale.

$$\boxed{T_{r5\%}\approx \frac{10}{133}\ \text{s}\approx 0{,}075\ \text{s}}$$

Pour atteindre $0{,}3\ \text{m/s}$ avec une accélération limitée à $0{,}8\ \text{m/s}^2$, le critère de Q10 impose $T_{r5\%}\geq 0{,}3/0{,}8=0{,}375\ \text{s}$. Une montée jusqu'à la vitesse visée en $0{,}075\ \text{s}$ demanderait environ $4\ \text{m/s}^2$ selon cette estimation.

Le temps lu concerne en fait la valeur finale $K\,V_0$, qui ne vaut que $0{,}0267\ \text{m/s}$ pour la consigne $V_0=0{,}3\ \text{m/s}$. **L'exigence 1.1.3.1.1 n'est pas satisfaite.** Il faut assurer le suivi de la consigne et ralentir la montée, par exemple en réglant le gain du PI puis en limitant la pente de la consigne.

### Q12
#### Solution
En régime permanent pour un échelon d'amplitude $V_0$ : $v(\infty) = K\,V_0$, donc l'erreur statique vaut :

$$\boxed{e_{v,\infty} = V_0(1 - K) \approx 0{,}911\,V_0}$$

Pour $V_0 = 0{,}3\ \text{m/s}$, l'erreur de vitesse vaut $0{,}273\ \text{m/s}$, soit environ $91\,\%$ de la consigne. L'écart en tension du DR2 vaut $\varepsilon_\infty = K_{conv}e_{v,\infty}\approx 0{,}385\ \text{V}$.

La boucle de classe 0 ne satisfait pas **l'exigence 1.1.3.2.1 d'erreur permanente nulle**. Une action intégrale dans le correcteur (PI, Q13) porte la classe à 1 et annule cette erreur pour un échelon si la boucle fermée est stable.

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

Avec les valeurs de la figure 8, Q13 donnerait alors $K_{BO}\approx 3{,}63\,K_p\ \text{s}^{-1}$. Pour la suite, l'énoncé impose explicitement $K_{BO}=37\,K_p\ \text{s}^{-1}$.

### Q15
#### Solution
**Précision.** Après compensation, $H_{BO}(p)=37K_p/[p(1+\tau_2p)]$. Pour $K_p>0$, les racines de $\tau_2p^2+p+37K_p$ ont une partie réelle strictement négative. L'intégrateur assure donc une erreur permanente nulle en réponse à un échelon. **L'exigence 1.1.3.2.1 est satisfaite.**

**Tracé sur le DR4.** Pour $K_p=1$, les courbes réelles ont pour équations

$$\begin{aligned}
G_{\mathrm{dB}}(\omega)&=20\log_{10}\!\left(\frac{37}{\omega}\right)-10\log_{10}\!\left(1+(\tau_2\omega)^2\right),\\
\varphi(\omega)&=-\frac{\pi}{2}-\arctan(\tau_2\omega).
\end{aligned}$$

La première asymptote de gain passe par $(1\,\text{rad/s},31{,}4\,\text{dB})$ et descend de $20$ dB par décade. À $\omega_2=1/\tau_2\approx435\ \text{rad/s}$, elle atteint $-21{,}4$ dB. La deuxième part de ce point avec une pente de $-40$ dB par décade.

Les asymptotes de phase sont les horizontales à $-90^\circ$ puis $-180^\circ$, de part et d'autre de $\omega_2$.

Pour tracer les courbes réelles, relier les points suivants sur l'échelle logarithmique des pulsations.

$$\begin{array}{r|rr}
\omega\ (\text{rad/s}) & G_{\mathrm{dB}}\ (\text{dB}) & \varphi\ ({}^\circ)\\ \hline
1 & 31{,}4 & -90{,}1\\
10 & 11{,}4 & -91{,}3\\
37 & -0{,}03 & -94{,}9\\
100 & -8{,}9 & -103{,}0\\
435 & -24{,}4 & -135{,}0\\
1\,000 & -36{,}6 & -156{,}5\\
10\,000 & -75{,}9 & -177{,}5\\
100\,000 & -115{,}9 & -179{,}8
\end{array}$$

**Réglage.** Augmenter $K_p$ translate le gain de $20\log_{10}K_p$ dB vers le haut sans changer la phase. Celle-ci décroît avec $\omega$.

La plus grande pulsation de coupure à $0$ dB compatible avec une marge d'au moins $45^\circ$ vérifie donc $\varphi(\omega_c)=-135^\circ$, soit $\omega_c=1/\tau_2$. Il faut remonter le gain de $24{,}4$ dB, ce qui donne $37K_p/(\omega_c\sqrt{2})=1$.

$$\boxed{K_p = \frac{\sqrt{2}}{37\,\tau_2} = \frac{1{,}414}{37 \times 0{,}0023} \approx 16{,}6}$$

### Q16
#### Solution
Les trois gains sont positifs et inférieurs à $16{,}6$. Ils assurent donc tous la marge de phase demandée (Q15). Sur le DR5, tracer l'horizontale à $0{,}95\times0{,}3=0{,}285\ \text{m/s}$ et projeter ses intersections avec les courbes sur l'axe des temps. La verticale à $t=0{,}375\ \text{s}$ marque la limite de Q11.

$$\begin{array}{c|cc}
K_p & T_{r5\%}\ (\text{s}) & a_{\mathrm{est}}\ (\text{m/s}^2)\\ \hline
0{,}1 & 0{,}81 & 0{,}37\\
0{,}2 & 0{,}40 & 0{,}75\\
0{,}3 & 0{,}27 & 1{,}11
\end{array}$$

Avec l'approximation de Q10, les deux premiers gains conviennent. Le plus rapide des deux est **$K_p=0{,}2$**.

Si la limite porte strictement sur le pic d'accélération, tracer aussi la droite $v=0{,}8t$ issue de l'origine. À $0{,}10$ s, même la courbe la plus lente atteint environ $0{,}092\ \text{m/s}$, au-dessus de $0{,}080\ \text{m/s}$. La pente moyenne sur ce court intervalle dépasse déjà la limite. **Aucun des trois gains ne respecte le plafond instantané pour un échelon.**

### Q17
#### Solution
Sur le DR6, on relève l'entrée définitive dans la bande $[0{,}285\,;\,0{,}315]\ \text{m/s}$ et la vitesse en régime établi.

$$\begin{array}{l|cc}
 & \text{Système réel} & \text{Simulation}\\ \hline
v\ \text{en régime établi (m/s)} & 0{,}300\pm0{,}002 & 0{,}300\\
T_{r5\%}\ (\text{s}) & 0{,}55 & 0{,}40\\
a_{\mathrm{est}}\ (\text{m/s}^2) & 0{,}55 & 0{,}75
\end{array}$$

Aucun dépassement significatif n'apparaît. L'erreur permanente est nulle en simulation et indiscernable des fluctuations autour de la consigne sur le relevé réel (exigence 1.1.3.2.1). **Le système réel met environ $0{,}15$ s de plus que le modèle**, soit près de $38\,\%$ du temps simulé.

Selon Q10, les deux estimations restent sous $0{,}8\ \text{m/s}^2$. La simulation est plus proche de la durée minimale estimée de $0{,}375$ s.

Toutefois, à $0{,}10$ s, on lit déjà environ $0{,}13\ \text{m/s}$ en réel et $0{,}16\ \text{m/s}$ en simulation. Les pentes moyennes correspondantes, $1{,}3$ et $1{,}6\ \text{m/s}^2$, montrent que **la limite instantanée de l'exigence 1.1.3.1.1 est dépassée**. Ces réponses indicielles ne permettent pas de mesurer une marge de phase.

## Partie 2.3 — Localisation de l'AGV : estimation de la position

### Q18
#### Solution
Fonction Python (avec `from numpy import *`, `r` et `e` étant des variables globales), d'après les relations admises :

```python
def position_odometrie(delta_d, delta_g, p0):
    x, y, theta = p0[0], p0[1], p0[2]
    dtheta = r*(delta_d - delta_g)/e
    ds = r*(delta_d + delta_g)/2
    dx = ds*cos(theta + dtheta/2)
    dy = ds*sin(theta + dtheta/2)
    p1 = array([x + dx, y + dy, theta + dtheta])
    return p1
```

### Q19
#### Solution
La covariance totale vaut $\Sigma_{p'}=\Sigma_1+\Sigma_2$. Seule la contribution $\Sigma_2=J_P\Sigma_p J_P^T$ due à la position précédente est demandée.

```python
def calcul_sigma_2(mat_sigmap, mat_jacob):
    mat_sigma2 = dot(mat_jacob, dot(mat_sigmap, transpose(mat_jacob)))
    return mat_sigma2
```

### Q20
#### Solution
Sur la figure 9, $\theta$ repère l'axe longitudinal de la plateforme. L'angle $\phi_i$ est mesuré à partir de la demi-droite allant de $P$ vers la roue droite, d'angle $\theta-\pi/2$ avec $\vec{x_0}$.

La direction absolue de $\overrightarrow{PC_i}$ est donc $\theta-\pi/2+\phi_i$. On obtient ainsi les coordonnées globales.

$$\begin{aligned}
x_i &= x + r_i\cos(\theta-\pi/2+\phi_i),\\
y_i &= y + r_i\sin(\theta-\pi/2+\phi_i).
\end{aligned}$$

Par inversion, pour une cible distincte de $P$,

$$r_i = \sqrt{(x_i-x)^2+(y_i-y)^2}$$

$$\boxed{\phi_i \equiv \operatorname{atan2}(y_i-y,\,x_i-x)-\theta+\frac{\pi}{2}\pmod{2\pi}}$$

On choisit le représentant dans $[-\pi,\pi[$. La fonction `arctan2` de NumPy tient compte du quadrant.

```python
def global_local(xi, yi, p1):
    dx = xi - p1[0]
    dy = yi - p1[1]
    ri = sqrt(dx**2 + dy**2)
    phii = arctan2(dy, dx) - p1[2] + pi/2
    phii = (phii + pi) % (2*pi) - pi
    return array([ri, phii])
```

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

La distance est la racine positive ou nulle de cette expression.

$$\boxed{d_{ij}=\sqrt{r_i^2+r_j^2-2r_ir_j\cos(\phi_j-\phi_i)}}$$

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
    # La question 24 complète le traitement de cette cible.
```

### Q24
#### Solution
Si la distance est strictement inférieure au seuil global `dmax`, on forme $v_{i_0j}=z_j-\hat z_{i_0}$ en ramenant la différence angulaire dans $[-\pi,\pi[$. Ainsi deux directions voisines de part et d'autre de la coupure ne donnent pas un écart proche de $2\pi$. En cas de rejet, l'énoncé ne précise pas la valeur à renvoyer. On conserve par convention un tableau nul pour signifier qu'aucune correction n'est appliquée.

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
    if dmax > 0 and d2_min < dmax**2:
        ecart_phi = (zj[1] - phi_pp + pi) % (2*pi) - pi
        vij = array([zj[0] - r_pp, ecart_phi])
    else:
        vij = array([0.0, 0.0])
    return vij
```

## Partie 3 — Exigence de sécurité lors d'une procédure de freinage d'urgence

### Q25
#### Solution
On isole $\Sigma$ et on projette le théorème de la résultante dynamique sur l'axe fixe $\vec{x}$ de la salle. La roue folle ne transmet aucun effort tangentiel. Le poids et les réactions normales sont verticaux. Avec $\vec{\Gamma}(G)=-\gamma\vec{x}$, il reste

$$-m_\Sigma\,\gamma = -X_{01}$$

$$\boxed{X_{01} = m_\Sigma\,\gamma}$$

### Q26
#### Solution
On isole la roue motrice (1). La liaison pivot parfaite et le poids de la roue centrée en $A$ ne créent pas de moment selon $(A,\vec{y})$. Comme $\overrightarrow{AI_1}=-r\vec{z}$, le moment du sol est

$$(-r\vec{z})\wedge(-X_{01}\vec{x}+Z_{01}\vec{z})=rX_{01}\vec{y}.$$

Le frein exerce le couple $-C_f\vec{y}$. Le théorème du moment dynamique en $A$ projeté sur $\vec{y}$ donne

$$J\ddot{\theta}_R = r\,X_{01} - C_f.$$

La relation de roulement sans glissement en $I_1$ donne $u = r\dot{\theta}_R$ et $\ddot{\theta}_R = \dot{u}/r = -\gamma/r$. Avec Q25, on obtient

$$\boxed{C_f = r\,X_{01} - J\ddot{\theta}_R = \gamma\left(r\,m_\Sigma + \frac{J}{r}\right)}$$

### Q27
#### Solution
Si $J \ll m_\Sigma r^2$, le terme $J/r$ est négligeable devant $r m_\Sigma$ :

$$\boxed{C_f \approx \gamma\,r\,m_\Sigma}$$

### Q28
#### Solution
La roue motrice apporte en son centre le moment dynamique $J\ddot{\theta}_R\vec{y}$, négligé après Q27. La roue folle, supposée équilibrée, ne reçoit aucun moment autour de son axe (réaction normale passant par le centre, pivot parfait, résistance au roulement négligée). Les centres des roues et le cadre ont la même accélération. Il reste la contribution de translation de l'ensemble.

$$\overrightarrow{I_2G}=(x_G-\ell)\vec{x}+z_G\vec{z}$$

$$\begin{aligned}
\vec{\delta}(I_2,\Sigma/\mathcal R)
&\simeq \overrightarrow{I_2G}\wedge m_\Sigma(-\gamma\vec{x})\\
&=-m_\Sigma z_G\gamma\,\vec{y}.
\end{aligned}$$

### Q29
#### Solution
En $I_2$, l'action sur la roue folle a un moment nul. La force tangentielle en $I_1$ a sa droite d'action passant par $I_2$. Suivant $\vec{y}$, il reste $\ell Z_{01}$ pour l'action du sol et $(x_G-\ell)m_\Sigma g$ pour le poids.

**Bilan des moments.** La partie 3.1 énumère l'action du frein sur la roue sans préciser son ancrage. En comptant le couple $-C_f\vec{y}$ comme extérieur à $\Sigma$, le théorème du moment dynamique donne, avec Q28,

$$\ell\,Z_{01} + (x_G - \ell)\,m_\Sigma g - C_f = -m_\Sigma\,z_G\,\gamma$$

Avec $C_f = \gamma r m_\Sigma$ (Q27) :

$$\boxed{Z_{01} = \frac{m_\Sigma}{\ell}\Big[\gamma(r - z_G) - (x_G - \ell)g\Big]}$$

Le maintien du contact exige $Z_{01}>0$. Au seuil de décollement, $Z_{01}=0$, d'où

$$\gamma_{NB,1} = \frac{(\ell - x_G)\,g}{z_G - r}$$

$$\boxed{\gamma_{NB,1} = \frac{(1 - 0{,}45)\times 9{,}81}{0{,}95 - 0{,}115}\ \text{m/s}^2 \approx 6{,}46\ \text{m/s}^2}$$

**Portée du modèle.** Si le frein est solidaire du cadre (3), il exerce aussi sur celui-ci le couple opposé. Le freinage est alors interne à $\Sigma$ et les deux couples s'annulent dans son bilan, tout en laissant Q26 inchangée. Dans cette hypothèse, on obtient

$$Z_{01}=\frac{m_\Sigma}{\ell}\big[(\ell-x_G)g-z_G\gamma\big],$$

$$\gamma_{NB,1}=\frac{(\ell-x_G)g}{z_G}\approx 5{,}68\ \text{m/s}^2.$$

### Q30
#### Solution
À la limite du glissement, la loi de Coulomb donne $|X_{01}| = \mu Z_{01}$. Avec $X_{01} = m_\Sigma\gamma$ (Q25) et l'expression de $Z_{01}$ (Q29, avant annulation) :

$$m_\Sigma\gamma = \mu\,\frac{m_\Sigma}{\ell}\Big[\gamma(r - z_G) - (x_G - \ell)g\Big]$$

$$\boxed{\gamma_{NG,1} = \frac{\mu(\ell - x_G)g}{\ell + \mu(z_G - r)}}$$

Application numérique avec $\mu = 0{,}5$ :

$$\boxed{\gamma_{NG,1} = \frac{0{,}5 \times 0{,}55 \times 9{,}81}{1 + 0{,}5 \times 0{,}835}\ \text{m/s}^2 \approx 1{,}90\ \text{m/s}^2}$$

Avec un frein solidaire du cadre, la seconde expression de $Z_{01}$ de Q29 donne de même

$$\gamma_{NG,1}=\frac{\mu(\ell-x_G)g}{\ell+\mu z_G}\approx 1{,}83\ \text{m/s}^2.$$

### Q31
#### Solution
En sens 2, l'énoncé donne $\gamma_{NB,2}=4{,}5\ \text{m/s}^2$ et $\gamma_{NG,2}=5{,}5\ \text{m/s}^2$. Pour garantir à la fois le non-basculement et le non-glissement dans les deux sens, il faut rester sous la plus basse des quatre limites.

$$\gamma_{\mathrm{lim}}=\min(\gamma_{NB,1},\gamma_{NG,1},\gamma_{NB,2},\gamma_{NG,2})$$

Le **glissement de la roue motrice en sens 1** fixe la limite. Elle vaut $1{,}90\ \text{m/s}^2$ avec le couple compté comme extérieur et $1{,}83\ \text{m/s}^2$ avec un frein solidaire du cadre. Dans les deux cas, la décélération prescrite par la figure 3 (exigence 1.2.1.1) est inférieure à cette limite.

$$\boxed{\gamma_{\text{prescrite}}=1\,500\ \text{mm/s}^2=1{,}50\ \text{m/s}^2}$$

**L'exigence est compatible avec le non-basculement et le non-glissement dans les deux sens.**

## Bilan

- **Partie 2.1 (cinématique de pivotement).** Le roulement sans glissement donne $\vec{V}(\text{cadre}/R_0)(A) = r\dot{\theta}_D\vec{x_P}$. La condition $\overrightarrow{I_CA}\cdot\vec{x_P} = 0$ impose $\tan\beta_0 = -e/(2a)$, soit $\beta_0 \approx -15{,}52^\circ$. Pour une erreur de $\pm 10^{-3}\,^\circ$, on trouve $|\Delta y|\approx 0{,}0975\ \text{mm}$. L'exigence 1.1.2.1 est respectée.
- **Partie 2.2 (asservissement en vitesse).** Le moteur a pour gain $K_m=8{,}85$ en unités SI et pour constantes de temps $0{,}027$ s et $0{,}0023$ s. Les gains de la chaîne sont $K_R\approx 9{,}95\times10^{-4}$ m/rad et $K_{conv}\approx 1{,}41$ V·s/m.

  La boucle non corrigée a pour paramètres $K\approx 0{,}0892$, $\omega_0\approx 133$ rad/s et $\xi\approx 1{,}77$. Son temps de réponse à 5 % vaut environ $0{,}075$ s et son erreur relative atteint $91\,\%$.

  Le PI avec $T_i=\tau_1$ annule l'erreur statique. Avec le gain de boucle imposé, $K_p\approx 16{,}6$ donne une marge de phase de $45^\circ$. Sur le DR5, le critère approché de Q10 conduit à $K_p=0{,}2$. Aucun des trois gains ne limite le pic réel à $0{,}8\ \text{m/s}^2$ pour un échelon.
- **Partie 2.3 (localisation)** : odométrie différentielle (Q18), propagation de covariance $\Sigma_2 = J_P\Sigma_pJ_P^T$ (Q19), changement de repère global→local $r_i = \sqrt{\Delta x^2+\Delta y^2}$, $\phi_i \equiv \operatorname{atan2}(\Delta y,\Delta x)-\theta+\pi/2\pmod{2\pi}$ (Q20), prédiction des 12 cibles (Q21), distance au plus proche voisin $d_{ij}^2 = r_i^2+r_j^2-2r_ir_j\cos(\phi_j-\phi_i)$ (Q22), seuil $d_{max}$ et innovation (Q23–Q24).
- **Partie 3 (freinage d'urgence).** Le TRD donne $X_{01}=m_\Sigma\gamma$ et le TMD sur la roue donne $C_f=\gamma(rm_\Sigma+J/r)\approx\gamma r m_\Sigma$. Le glissement en sens 1 fixe la limite de décélération à $1{,}90\ \text{m/s}^2$ avec le couple de freinage compté comme extérieur ou à $1{,}83\ \text{m/s}^2$ si le frein est solidaire du cadre. La consigne de $1{,}50\ \text{m/s}^2$ est admissible dans les deux cas.
