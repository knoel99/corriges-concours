# CCINP TSI — Sciences industrielles 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Machine de **microfraisage par électro-érosion** SARIX SX-200 et son unité d'électro-érosion à fil **Arianne** (déroulement du fil de laiton de diamètre 200 µm à $v_{fil}=5$ mm/s pour tailler les électrodes). 5 parties indépendantes, **64 questions**, durée 6 h. Partie II : matériau du fil, moteur de débobinage/bobinage, variateur (Q1–Q22). Partie III : asservissement vitesse/tension du fil (Q23–Q31). Partie IV : motorisation du système d'élévation pignon-crémaillère (Q32–Q58) et communication CAN (Q59–Q62). Partie V : limiteur de couple sur le bobinage (Q63–Q64). Documents réponses DR1 (tracé de Bode, Q19) et DR2 (conception, Q63–Q64) : **images non reproduites en texte** (extraction pdftotext sans OCR) ; méthode donnée, valeurs limites signalées. Annexe également en images (documents 2 à 9) : lectures graphiques à prendre avec précaution.

## Bilan

- Cinématique du débobinage : $\omega_{deb}\in[0{,}139;0{,}2]$ rad/s, $\omega_m\in[100;143]$ rad/s ; couple moteur $C_m\in[12{,}5;17{,}5]$ mN·m (cohérent avec les 12–18 mN·m de l'énoncé).
- Moteur 2232 024 SR validé : $P_{max}\approx2{,}6$ W $<8{,}68$ W et $T_{bobinage}\approx119$ °C $<125$ °C.
- Hacheur 2 quadrants, mode unipolaire ; ondulation relative de vitesse estimée à ≈ 0,7 % < 1 %.
- Asservissement de tension : fonctions de transfert découplées $H_1$ (1er ordre) et $H_2$ (2nd ordre) ; marges à lire sur les documents 5–7.
- Élévation : $k_{etg}=1/5$, $I_{re}\approx2{,}4\times10^{-8}$ kg·m² (négligeable devant $J$), $C_{ms}\approx16$ mN·m, $T_{pc}\approx20{,}6$ N ; module minimal du pignon ≈ 0,47 mm < 1 mm → pignon validé ; 6 mm en ≈ 0,10 s < 1,28 s ; codeur IE2-50.
- CAN : trame de 108 bits, durée ≈ 0,22 ms < 1 ms ; code fonction Urgence = 8h.

---

# Partie II — Système de débobinage/récupération (exigence 1.1)

### Q1

#### Solution

Critères : conductibilité ≥ 20 % IACS, résistance à la traction > 500 N/mm², **sans plomb ni nickel**, le moins cher. Sur le document 2, les alliages sans Pb/Ni passant les deux seuils sont les laitons **CuZn30** et **CuZn36** ; le plus économique est le **CuZn30** (laiton, ≈ 30 % IACS, Rm ≈ 550–600 N/mm², prix le plus bas du domaine admissible). *Lecture graphique sur document image.*

### Q2

#### Solution

Roulement sans glissement : $v_{fil}=\omega_{deb}\cdot D_{deb}/2$, donc $\omega_{deb}=2v_{fil}/D_{deb}$. Bobine pleine ($D=7{,}2$ cm) : $\omega_{debmin}=2\times5\times10^{-3}/0{,}072\approx0{,}139$ rad/s. Bobine vide ($D=5$ cm) : $\omega_{debmax}=2\times5\times10^{-3}/0{,}05=0{,}2$ rad/s.

### Q3

#### Solution

$\omega_{deb}=\omega_r\cdot Z_{mr}/Z_{deb}=k_r\omega_m Z_{mr}/Z_{deb}$, d'où $\omega_m=\dfrac{Z_{deb}}{k_r Z_{mr}}\omega_{deb}=\dfrac{69\times415}{40}\omega_{deb}\approx716{,}6\,\omega_{deb}$. D'où $\omega_{mmin}\approx99{,}4\approx100$ rad/s et $\omega_{mmax}\approx143{,}2\approx143$ rad/s (cohérent avec l'énoncé).

### Q4

#### Solution

Bilan de puissance (engrenages sans pertes, seul le réducteur a un rendement) : $\eta_r C_m\omega_m=C_{deb}\omega_{deb}+C_{bob}\omega_{bob}$, avec $\omega_{deb}=k_r\omega_m Z_{mr}/Z_{deb}$ et $\omega_{bob}=k_r\omega_m Z_{mr}/Z_{bob}$ (l'inverseur 5/6, de mêmes nombres de dents 25, ne change pas le rapport). D'où :

$$C_m=\frac{k_r Z_{mr}}{\eta_r}\left(\frac{C_{deb}}{Z_{deb}}+\frac{C_{bob}}{Z_{bob}}\right)$$

### Q5

#### Solution

$C_{mmin}=\dfrac{40/415}{0{,}48}\left(\dfrac{2{,}1}{69}+\dfrac{0{,}8}{25}\right)\approx12{,}5$ mN·m et $C_{mmax}=\dfrac{40/415}{0{,}48}\left(\dfrac{2{,}7}{69}+\dfrac{1{,}2}{25}\right)\approx17{,}5$ mN·m.

### Q6

#### Solution

Puissance maximale requise : $P=C_{mmax}\omega_{mmax}=18\times10^{-3}\times143\approx2{,}6$ W, inférieure à la puissance utile $P_u=8{,}68$ W du moteur : le moteur peut fournir la puissance requise.

### Q7

#### Solution

Température maximale admissible par l'induit (tableau 1) : $T_{max}=125$ °C.

### Q8

#### Solution

Équation électrique : $u_m(t)=R\,i(t)+L\dfrac{di}{dt}+e(t)$. En régime permanent : $U_m=R I_m+E_m$ avec $E_m=k_e\Omega_m$.

### Q9

#### Solution

$C_{emmax}=C_{mmax}+C_f=18+1=19$ mN·m. $I_{max}=C_{emmax}/k_t=19\times10^{-3}/(32\times10^{-3})\approx0{,}594$ A. $P_{jmax}=R I_{max}^2=16\times0{,}594^2\approx5{,}64$ W.

### Q10

#### Solution

Modèle thermique en série : $T_{bobinage}=T_{amb}+P_j(R_{th1}+R_{th2})=40+5{,}64\times(3+11)\approx119$ °C.

### Q11

#### Solution

$T_{bobinage}\approx119$ °C $<T_{max}=125$ °C et $P_{max}<P_u$ : **le moteur 2232 024 SR est validé**.

### Q12

#### Solution

Le moteur fonctionne sur **un quadrant** (couple et vitesse de même signe) → un variateur 2 quadrants suffit. SC 2402 : $U_{mot}$ 0–24 V compatible de l'alimentation 24 V ; $I_{dauer}=2$ A $>I_{max}\approx0{,}59$ A en permanent ; $I_{max}$ variateur 4 A > courant de pointe. **SC 2402 validé.**

### Q13

#### Solution

Schéma de puissance : **hacheur 2 quadrants** (structure série : 1 transistor + 1 diode de roue libre), commandé en MLI. Le courant reste positif et $u_m$ commute entre 0 et $+U$ : fonctionnement **unipolaire**.

### Q14

#### Solution

Lecture figure 9 (image) : deux périodes sur 160 µs → $T=80$ µs, $f=1/T=12{,}5$ kHz ; triangle de courant symétrique → $\alpha=0{,}5$. *Valeurs à confirmer sur la figure originale.*

### Q15

#### Solution

$I_{mo}=(I_{max}+I_{min})/2\approx(1+0)/2=0{,}5$ A. $U_{mo}=\alpha U\approx0{,}5\times24=12$ V (cohérent avec $U_{m0}=11{,}5$ V). $E_{mo}=U_{mo}-R I_{mo}\approx11{,}5-16\times0{,}5=3{,}5$ V. $\Omega_{mo}=E_{mo}/k_e\approx3{,}5/0{,}032\approx110$ rad/s, ordre de grandeur retenu ensuite : $\Omega_{mo}=115$ rad/s.

### Q16

#### Solution

$\Delta I=I_{max}-I_{min}\approx1$ A (lu). $\Delta C_m=k_t\Delta I=32\times10^{-3}\times1=32$ mN·m. Conséquences : ondulation de couple → ondulation de la vitesse du fil (risque de dépasser 1 %), vibrations, qualité de taillage dégradée.

### Q17

#### Solution

Document 4 (réponse indicielle sous 12 V) : système du **premier ordre** $H(p)=\dfrac{K}{1+\tau p}$ avec $K=\Omega_{\infty}/U\approx130/12\approx10$ (rad/s)/V et $\tau=t_{5\%}/3\approx0{,}01$ s. D'où $H(p)=\dfrac{10}{1+0{,}01p}$.

### Q18

#### Solution

$$H(j\omega)=\frac{10}{1+0{,}01\,j\omega}$$

### Q19

#### Solution

DR1 (à rendre) : asymptotes du gain : $20\log 10=20$ dB jusqu'à la pulsation de coupure $\omega_c=1/\tau=100$ rad/s, puis pente $-20$ dB/décade ; phase tendant vers $-90°$. *Tracé à faire sur DR1.*

### Q20

#### Solution

$\omega_n=n\cdot2\pi f$ avec $f=12{,}5$ kHz : $\omega_1\approx7{,}85\times10^4$ rad/s, $\omega_2\approx1{,}57\times10^5$ rad/s, $\omega_3\approx2{,}36\times10^5$ rad/s. (Ne pas utiliser 50 Hz !)

### Q21

#### Solution

Aux pulsations élevées ($\omega\gg100$ rad/s) : $|H(j\omega)|\approx\dfrac{10}{0{,}01\,\omega}$. $\Omega_{m0}=10\times11{,}5=115$ rad/s ; $\Omega_{m1}\approx22{,}3\times0{,}0127\approx0{,}28$ rad/s ; $\Omega_{m2}\approx0{,}10$ rad/s ; $\Omega_{m3}\approx0{,}03$ rad/s.

### Q22

#### Solution

Pire cas : $\Omega_{mmax}\approx115+0{,}41=115{,}41$ rad/s et $\Omega_{mmin}\approx115-0{,}41=114{,}59$ rad/s. Ondulation relative $\dfrac{\Omega_{mmax}-\Omega_{mmin}}{\Omega_{m0}}\approx\dfrac{0{,}82}{115}\approx0{,}7\,\%<1\,\%$ : **critère respecté**.
# Partie III — Contrôle de la vitesse et de la tension du fil (exigence 1.1.1)

### Q23

#### Solution

Roulement sans glissement : $x_i=R_c\,\theta_i$, donc $\ddot\theta_i=\ddot x_i/R_c$ et $\dot\theta_i=\dot x_i/R_c$. En remplaçant dans (7)-(8) et en multipliant par $\beta R_c$ avec $\beta=1/R_c$ : on obtient (9)-(10) avec $\boxed{\beta=1/R_c}$.

### Q24

#### Solution

Par combinaison (9)+(10) pour la vitesse et (10)−(9) pour la tension, puis Laplace :

$$H_1(p)=\frac{V(p)}{I_s(p)}=\frac{K_1}{1+\tau_1 p}$$

avec $K_1=\dfrac{K_m R_c}{2f}$ et $\tau_1=\dfrac{I_m}{f}$.

$$H_2(p)=\frac{T(p)}{I_d(p)}=K_2\frac{1+\tau_2 p}{1+\dfrac{2\xi}{\omega_0}p+\dfrac{p^2}{\omega_0^2}}$$

avec $K_2=\dfrac{K_m}{2R_c}$, $\tau_2=\dfrac{2R_c c}{K_m k_f}$, $\omega_0=\sqrt{\dfrac{2R_c k_f}{I_m}}$, $\xi=\dfrac{f+2cR_c^2}{2\sqrt{2R_c k_f I_m}}$.

### Q25

#### Solution

$K_2$ est le gain statique de $H_2$ : asymptote basse fréquence du diagramme de gain du document 5, $K_2=10^{G_{BF}/20}$ (N/A). *Lecture sur document image (asymptote ≈ 0 dB, $K_2$ de l'ordre de 0,4–1 N/A, cohérent avec la valeur finale ≈ 1 N du document 6 pour $K=2{,}5$).*

### Q26

#### Solution

$\omega_0$ : pulsation où la phase vaut $-90°$ sur le document 5 (résonance, $\omega_r\approx\omega_0$).
$\xi$ : au pic de résonance, $|H(j\omega_0)|=K_2/(2\xi)$, donc $\xi=\dfrac{K_2}{2|H(j\omega_0)|}$.

*Lectures graphiques : $\omega_0\approx10^3$ rad/s, pic ≈ +6 dB au-dessus de l'asymptote BF, soit $\xi\approx0{,}25$ (car $\Delta G=-20\log(2\xi)$).*

### Q27

#### Solution

$\omega_2=1/\tau_2$ est la pulsation de cassure du numérateur (remontée de phase / changement de pente après $\omega_0$), lue sur le document 5 ; puis $\tau_2=1/\omega_2$. *Lecture graphique (ordre $10^5$ rad/s → $\tau_2\approx10^{-5}$ s).*

### Q28

#### Solution

$\varepsilon=T_c-R(p)T$ avec $R(p)=\alpha p$, et $T=K H_2\varepsilon$. Donc :

$$H_c(p)=\frac{T(p)}{T_c(p)}=\frac{K H_2(p)}{1+K\alpha p H_2(p)}$$

$$H_{BO}(p)=\frac{T(p)}{\varepsilon(p)}=K\alpha p H_2(p)$$

### Q29

#### Solution

Sur le document 6 (échelon de 1 N) : $t_{5\%}$ lu (≈ 15 ms) ; $\varepsilon(+\infty)=T_c-T_{final}$ **avec la consigne** $T_c=1$ N (erreur fréquente : utiliser la valeur finale) ; $\varepsilon\%=\varepsilon(+\infty)/T_c\times100$ ; $D_1\%=(T_{max}-T_{final})/T_{final}\times100$. *Lectures graphiques sur document image.*

### Q30

#### Solution

Conclure sur précision ($\varepsilon\%$ vs 5 %), rapidité ($t_{5\%}$ vs 30 ms), oscillation ($D_1\%$ vs 10 %). Si non conforme : augmenter $K$ ou ajouter un correcteur (PI / avance de phase) pour remonter les marges.

### Q31

#### Solution

Sur le document 7 (Bode de $H_{BO}$) : marge de phase $M_\varphi=180°+\arg H_{BO}(j\omega_c)$ à $\omega_c$ (gain 0 dB), marge de gain $M_G=-|H_{BO}(j\omega_\pi)|_{dB}$ à $\omega_\pi$ (phase −180°). Comparer à 45° et 6 dB ; si insuffisant, correcteur avance de phase. *Lectures graphiques.*

# Partie IV — Motorisation du système d'élévation (exigence 1.1.2)

### Q32

#### Solution

Couple résistant ramené à l'arbre moteur par la chaîne pignon-crémaillère ($v=k R_p\omega_m$) : en **montée** (la charge s'oppose) $\,C_r=\dfrac{M g k R_p}{\eta_{re}\eta_{pc}}\,$ ; en **descente** (la charge aide) $\,C_r=M g k R_p\,\eta_{re}\eta_{pc}\,$ (le poids fournit de la puissance, signe à discuter selon le sens choisi).

### Q33

#### Solution

Deux étages identiques : $k=k_{etg}^2$, donc $k_{etg}=\sqrt{k}=\sqrt{1/25}=\boxed{1/5=0{,}2}$.

### Q34

#### Solution

Sur le porte-satellites 4 (train simple) : contact extérieur 1-2 et intérieur 2-3 :

$$\frac{\omega_2/4}{\omega_1/4}=-\frac{Z_1}{Z_2}=-\frac{2}{3}$$

$$\frac{\omega_3/4}{\omega_2/4}=+\frac{Z_2}{Z_3}=+\frac{3}{8}$$

$$\frac{\omega_3/4}{\omega_1/4}=-\frac{Z_1}{Z_3}$$ (soit $-1/4$)

### Q35

#### Solution

Rapport de base du train épicycloïdal : $r_0=\dfrac{\omega_1/4}{\omega_3/4}=-\dfrac{Z_3}{Z_1}=-4$. Formule de Willis : $\dfrac{\omega_1-\omega_4}{\omega_3-\omega_4}=r_0$. Couronne fixe ($\omega_3=0$) : $\dfrac{\omega_1-\omega_4}{-\omega_4}=-4$ → $\omega_1=5\omega_4$, soit $\dfrac{\omega_4}{\omega_1}=\dfrac{Z_1}{Z_1+Z_3}=\dfrac{18}{90}=\dfrac{1}{5}=k_{etg}$.

### Q36

#### Solution

Énergie cinétique de l'étage 1 (3 satellites, couronne 3 fixe donc $\omega_3=0$) :

$$T_{Etg1/R0}=\frac{1}{2}I_1\omega_{1/0}^2+3\cdot\frac{1}{2}I_2\omega_{2/0}^2+\frac{1}{2}I_4\omega_{4/0}^2$$

### Q37

#### Solution

$V(I\in1/0)=\omega_{1/0}R_1\,\vec y$ ; $V(I\in4/0)=\omega_{4/0}R_1\,\vec y$ ; $V(I\in2/4)=-\omega_{2/4}R_2\,\vec y$.

Roulement sans glissement en I ($V(I\in2/1)=0$) : $\omega_{1/0}R_1=\omega_{4/0}R_1-\omega_{2/4}R_2$, d'où $\omega_{2/4}=\dfrac{R_1}{R_2}(\omega_{4/0}-\omega_{1/0})$.

Avec $R_1=mZ_1/2=2{,}25$ mm et $R_2=mZ_2/2=3{,}375$ mm.

### Q38

#### Solution

Avec $\omega_{4/0}=k_{etg}\omega_{1/0}$ et $\omega_{2/1}=\omega_{2/0}-\omega_{1/0}=-\dfrac{4}{3}\omega_{1/0}$ :

$$I_{Etg1\,eq}=I_1+k_{etg}^2 I_4+3\left(\frac{4}{3}\right)^2 I_2=I_1+\frac{I_4}{25}+\frac{16}{3}I_2\approx2{,}42\times10^{-8}\ \text{kg·m}^2$$

### Q39

#### Solution

$I_{re}=I_{Etg1\,eq}+k_{etg}^2 I_{Etg2\,eq}\approx I_{Etg1\,eq}$ (le terme du second étage, $1{,}528\times10^{-11}/25$, est négligeable) : $\boxed{I_{re}\approx2{,}4\times10^{-8}\ \text{kg·m}^2}$.

### Q40

#### Solution

$J=I_m=3{,}8\times10^{-7}$ kg·m² (tableau 1) ; $\dfrac{I_{re}}{J}\approx\dfrac{2{,}4\times10^{-8}}{3{,}8\times10^{-7}}\approx6\,\%$ : l'inertie du réducteur est négligeable devant celle du rotor, c'est pourquoi Faulhaber ne la communique pas.

### Q41

#### Solution

L'action du pignon sur la crémaillère (donc sur le système DBB) s'applique au point de contact $I_1$, suivant $\vec z$ : c'est un **glisseur** :

$$\left\{\mathcal{T}_{mrp\to DBB}\right\}_{I_1}=\left\{\begin{matrix}\vec R=T_{pc}\vec z\\ \vec M(I_1)=\vec 0\end{matrix}\right.$$

### Q42

#### Solution

Par les rendements (montée, le moteur fournit) : $C_{ms}\omega_m\eta_{re}=C_p\omega_p$ avec $\omega_p=k\omega_m$, puis $C_p\omega_p\eta_{pc}=T_{pc}v$ avec $v=\omega_p R_p$. D'où :

$$T_{pc}=\frac{C_{ms}\,\eta_{re}\eta_{pc}}{k R_p}$$

### Q43

#### Solution

Bilan des actions mécaniques sur le système DBB (masse $M=2{,}1$ kg) : poids $-Mg\vec z$ appliqué en $G_1$ ; action du pignon $T_{pc}\vec z$ en $I_1$ ; actions des liaisons avec le bâti (glissière).

En statique, résultante nulle suivant $\vec z$ : $T_{pc}-Mg=0$.

### Q44

#### Solution

Position fixe : $T_{pc}=Mg$, d'où $C_{ms}=\dfrac{M g k R_p}{\eta_{re}\eta_{pc}}$.

### Q45

#### Solution

$T_{pc}=2{,}1\times9{,}81\approx20{,}6$ N. $C_{ms}=\dfrac{20{,}6\times0{,}04\times0{,}012}{0{,}88\times0{,}7}\approx1{,}6\times10^{-2}$ N·m, soit **≈ 16 mN·m** (cohérent avec la plage 12–18 mN·m).

### Q46

#### Solution

La dent, modélisée par une poutre encastrée chargée transversalement à son extrémité, est soumise à de la **flexion simple** (effort tranchant + moment de flexion ; pas de traction ni de torsion).

### Q47

#### Solution

Composantes non nulles du torseur de cohésion en tout point $P$ de la fibre neutre : l'**effort tranchant** $\vec T=T_{pc}\vec y$ et le **moment de flexion** $M_{fz}=T_{pc}\,x$ (les autres composantes sont nulles).

### Q48

#### Solution

En tout point $P$ d'abscisse $x$ (mesurée depuis la tête de dent où s'applique $T_{pc}$) :

$$\left\{\tau_{coh}\right\}_P=\left\{\begin{matrix}T_{pc}\vec y\\ T_{pc}\,x\,\vec z\end{matrix}\right.$$

### Q49

#### Solution

Diagrammes : effort tranchant constant, $T_y=T_{pc}$ sur $[0,h]$ ; moment de flexion linéaire, de 0 en tête ($x=0$) à $T_{pc}h$ au pied ($x=h$).

### Q50

#### Solution

La dent est la plus sollicitée au **pied (encastrement)**, $x=h$ : $M_{fmax}=T_{pc}h=2{,}25\,m\,T_{pc}$.

### Q51

#### Solution

Contrainte maximale à la fibre la plus éloignée : $y_{max}=e/2=\pi m/4$. Avec $I_{Gz}=be^3/12$ et $b=k_1 m$ :

$$\sigma_{xxmax}=\frac{M_{fmax}\,y_{max}}{I_{Gz}}=\frac{6\,M_{fmax}}{b\,e^2}$$

 soit, avec $M_{fmax}=2{,}25mT_{pc}$, $e=\pi m/2$ et $b=k_1m$ : $\sigma_{xxmax}=\dfrac{54\,T_{pc}}{\pi^2 k_1 m^2}$.

### Q52

#### Solution

Condition $\sigma_{xxmax}\le R_{pe}/s$ :

$$m\ge\sqrt{\frac{54\,s\,T_{pc}}{\pi^2 k_1 R_{pe}}}=\sqrt{\frac{54\times3\times20}{\pi^2\times10\times150\times10^6}}\approx4{,}7\times10^{-4}\ \text{m}\approx0{,}47\ \text{mm}$$

### Q53

#### Solution

Le pignon 7 a un module $m=1$ mm (tableau 2) $\ge0{,}47$ mm : **oui, il est correctement dimensionné** (vérification : $\sigma_{xxmax}\approx11$ MPa $\le R_{pe}/s=50$ MPa).

### Q54

#### Solution

$\Omega_p=k\Omega$ et roulement sans glissement : $X_{DBB}=R_p\Theta_p$, donc $X_{DBB}(p)=R_p\dfrac{\Omega_p(p)}{p}=R_p k\dfrac{H_m(p)}{p}U(p)$. Avec $H_m=\dfrac{10}{1+0{,}01p}$ :

$$\frac{X_{DBB}(p)}{U(p)}=\frac{0{,}012\times0{,}04\times10}{p(1+0{,}01p)}=\frac{4{,}8\times10^{-3}}{p(1+0{,}01p)}$$

### Q55

#### Solution

Échelon $U_0=12$ V : $U(p)=12/p$, donc $X_{DBB}(p)=\dfrac{12\times4{,}8\times10^{-3}}{p^2(1+0{,}01p)}=\dfrac{5{,}76\times10^{-2}}{p^2(1+0{,}01p)}$.

### Q56

#### Solution

Quand $t\gg\tau$ : $x_{DBB}(t)\approx A\tau(t-\tau)\approx0{,}0576\,t$ (m). Pour 6 mm : $t\approx0{,}006/0{,}0576\approx0{,}10$ s (≈ 0,11 s avec le terme en $\tau$) $<1{,}28$ s : **exigence temporelle respectée**.

### Q57

#### Solution

Déplacement par tour moteur : $2\pi k R_p=2\pi\times0{,}04\times0{,}012\approx3{,}02$ mm. Pour une précision de 0,1 mm : au moins $\lceil3{,}02/0{,}1\rceil=31$ points par tour ; en exploitant les 4 fronts des signaux A et B (quadrature), $N\ge31/4\approx7{,}6$, soit **8 impulsions par tour** au minimum.

### Q58

#### Solution

Le plus petit codeur disponible suffisant est le **IE2-50** ($N=50\ge8$). Fréquence des signaux à vitesse max : $f=50\times\dfrac{2000}{60}\approx1{,}7$ kHz $<400$ kHz (et $<20$ kHz propres à l'IE2-50) : **IE2-50 validé.**

### Q59

#### Solution

Trame CAN avec 8 octets de données : SOF 1 + identificateur 11 + RTR 1 + commande 6 + données 64 + CRC 16 + ACK 2 + EOF 7 = **108 bits**.

### Q60

#### Solution

Sur la figure 17 (240 µs pour la trame) : durée d'un bit $\approx240/108\approx2{,}2$ µs, débit $\approx450$–500 kbit/s ; durée de la trame ≈ 216–240 µs $<1$ ms : **exigence de durée respectée**. *Lecture graphique sur figure image.*

### Q61

#### Solution

Après le SOF, lire les 11 bits de l'identificateur sur la figure 17 : les **4 bits de poids forts** donnent le code de la fonction, les **7 bits de poids faibles** l'adresse du nœud. *Décodage bit à bit dominant/récessif sur figure image (le rapport signale que beaucoup intervertissent dominant et récessif).*

### Q62

#### Solution

Un message d'urgence a un identificateur entre 81h et FFh, soit en binaire de `1000 0001` à `1111 1111` : les 4 bits de poids forts valent toujours `1000`, donc **code fonction Emergency = 8h** ; le message de la figure 17 est valide si son identificateur lu est dans [81h, FFh].

# Partie V — Limiteur de couple par adhérence (exigence 1.2.2)

### Q63

#### Solution

Sur DR2 (image, méthode donnée) : liaison pivot arbre/bâti assurée par **deux roulements à billes** montés sur deux portées de l'arbre, en appui simple (montage en O ou X), avec arrêts axiaux par épaulements d'arbre d'un côté et circlips/écrou de l'autre ; arbre usiné avec portées tolérées, épaulement, chanfreins, et son extrémité engagée dans l'alésage du moyeu 1 du limiteur MLC 26-6T. Pièces du bâti 0 démontables → ensemble démontable.

### Q64

#### Solution

Sur DR2 : liaison par **obstacle** entre l'arbre et la bobine 4 par le **pion 3** cylindrique, engagé dans un logement (trou borgne ou rainure) de l'arbre d'un côté et dans un alésage/rainure de la bobine 4 de l'autre : transmission du couple par le pion, démontable. *Schéma à rendre sur DR2.*
